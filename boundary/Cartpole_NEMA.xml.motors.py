"""Boundary motor runtime. Call step(commands) once per physics step.

Use policy_step(actions) for saved controller profiles and reset(seed) for randomization.
Raw step commands are joint efforts in N or Nm, except electrical steppers which
take cumulative microstep counts. Reset after resetting MuJoCo data.
"""

import json
import math
from pathlib import Path


def clip(x, limit):
    return max(-limit, min(limit, x))


def envelope(spec, rpm):
    points = spec.get("curve")
    if points:
        if rpm <= points[0][0]:
            return points[0][1]
        for (a, u), (b, v) in zip(points, points[1:]):
            if rpm <= b:
                return u + (v - u) * (rpm - a) / (b - a)
        return 0.0
    torque = spec.get("ratedNm", spec.get("holdingNm"))
    speed = spec.get("noLoadRpm")
    return torque * (max(0, 1 - rpm / speed) if speed else 1)


def winding(i, volts, emf, r, inductance, dt, limit):
    # Exact RL update at constant back EMF over the substep.
    return clip(
        i + ((volts - emf) / r - i) * (-math.expm1(-dt * r / inductance)), limit
    )


def sample_profiles(manifest, count=1, seed=0):
    """Sample reproducible independent controller parameters for each environment."""
    import random

    rng = random.Random(seed)
    for _ in range(count):
        profiles = {}
        for link in manifest["links"]:
            policy = link.get("policy")
            if not policy:
                continue
            c = dict(policy["controller"])
            for key, bounds in sorted(c["ranges"].items()):
                c[key] = rng.uniform(*bounds)
            profiles[link["jointName"]] = c
        yield profiles


class Servo:
    """Host-side SI controller. No CAN or device writes."""

    def __init__(self, profile, link, position):
        from collections import deque

        self.c, self.link = profile, link
        self.actions = link["policy"]["actions"]
        self.queue = deque()
        self.next_update = 0.0
        self.received = None
        self.command = None
        self.target = self.q = position
        self.v = self.ref_speed = self.accel = self.integral = self.u = 0.0
        self.last_update = None
        self.stepper = (link.get("drive") or {}).get("mode") == "electrical" and link[
            "drive"
        ]["spec"]["kind"] == "stepper"

    def submit(self, now, action):
        if isinstance(action, dict):
            if set(action) != set(self.actions):
                raise ValueError("Expected " + str(self.actions))
            values = [action[k] for k in self.actions]
        else:
            values = (
                [action]
                if len(self.actions) == 1 and not hasattr(action, "__len__")
                else list(action)
            )
        if len(values) != len(self.actions) or not all(
            math.isfinite(float(v)) for v in values
        ):
            raise ValueError("Invalid policy action for " + str(self.actions))
        self.queue.append(
            (
                now + self.c["latencyMs"] / 1000,
                dict(zip(self.actions, map(float, values))),
            )
        )

    def update(self, now, q, v):
        c = self.c
        if now + 1e-10 < self.next_update:
            return
        period = 1 / c["rateHz"]
        self.next_update += period
        dt = period if self.last_update is None else now - self.last_update
        self.last_update = now
        alpha = 1 - math.exp(-dt * 1000 / c["filterMs"]) if c["filterMs"] else 1
        self.q += (q - self.q) * alpha
        self.v += (v - self.v) * alpha
        while self.queue and self.queue[0][0] <= now + 1e-10:
            self.received, self.command = self.queue.popleft()
        if self.received is None or (
            c["watchdogMs"] and (now - self.received) * 1000 >= c["watchdogMs"] - 1e-8
        ):
            self.u = self.integral = self.ref_speed = self.accel = 0.0
            self.target = self.q
            self.command = None
            return
        a = self.command
        mode = c["mode"]
        if mode == "effort":
            self.u = a["effort"] + c["feedforward"]
            return
        bounds = self.link.get("range")

        def bounded(x):
            return min(bounds[1], max(bounds[0], x)) if bounds else x

        ref = bounded(a.get("position", self.target))
        delta = ref - self.target
        # A braking-distance envelope bounds the motion of the requested setpoint.
        desired = a.get("velocity", 0.0)
        if mode != "velocity":
            desired = math.copysign(
                min(abs(delta) / dt, math.sqrt(2 * c["acceleration"] * abs(delta))),
                delta,
            )
        speed = min(c["speed"], self.link.get("velocity") or c["speed"])
        accel = clip((clip(desired, speed) - self.ref_speed) / dt, c["acceleration"])
        self.accel = (
            self.accel + clip(accel - self.accel, c["jerk"] * dt)
            if c["jerk"]
            else accel
        )
        self.ref_speed = clip(self.ref_speed + self.accel * dt, speed)
        self.start_position = self.target
        self.target = bounded(self.target + self.ref_speed * dt)
        if self.target == self.start_position and bounds and self.target in bounds:
            self.ref_speed = self.accel = 0.0
        if self.stepper:
            return
        kp = max(0.0, min(c["maxKp"], a.get("kp", c["kp"])))
        kd = max(0.0, min(c["maxKd"], a.get("kd", c["kd"])))
        error = self.target - self.q
        error = math.copysign(max(0.0, abs(error) - c["backlash"] / 2), error)
        if abs(error) <= c["deadband"]:
            error = 0.0
        desired_v = (
            clip(a["velocity"], speed)
            if mode in ("impedance", "adaptive")
            else (self.ref_speed if mode == "velocity" else 0.0)
        )
        if mode == "velocity":
            error = desired_v - self.v
            feedback = kp * error
        else:
            feedback = kp * error + kd * (desired_v - self.v)
        self.integral = clip(self.integral + c["ki"] * error * dt, self.link["effort"])
        self.u = feedback + self.integral + c["feedforward"] + a.get("feedforward", 0.0)

    def output(self, now, dt):
        if not self.stepper:
            return self.u
        # Distribute cumulative pulses across the control interval at physics rate.
        d = self.link["drive"]
        fraction = min(1.0, (now + dt - self.last_update) * self.c["rateHz"])
        pos = self.start_position + (self.target - self.start_position) * fraction
        return round(
            pos
            * d["scale"]
            * d.get("microsteps", 1)
            * 180
            / (math.pi * d["spec"]["stepDeg"])
        )

    def limit(self, temperature):
        c = self.c
        cap = self.link["effort"]
        if (
            c["holdLimit"]
            and c["mode"] != "effort"
            and abs(self.ref_speed) < 1e-8
            and abs(self.v) < 1e-5
        ):
            cap = min(cap, c["holdLimit"])
        if c["derateStop"]:
            cap *= max(
                0.0,
                min(
                    1.0,
                    (c["derateStop"] - temperature)
                    / (c["derateStop"] - c["derateStart"]),
                ),
            )
        return cap * c["effortScale"]


def response_metrics(times, positions, step):
    """Rise 10–90%, settling within 2%, final error and first-peak damping estimate."""
    if not step or len(times) < 2 or len(times) != len(positions):
        raise ValueError("Supply a nonzero step and a sampled trajectory")
    norm = [(x - positions[0]) / step for x in positions]

    def crossing(y):
        return next((t for t, x in zip(times, norm) if x >= y), None)

    a, b = crossing(0.1), crossing(0.9)
    last = max(i for i, x in enumerate(norm) if abs(x - 1) > 0.02)
    peak = max(0.0, max(norm) - 1)
    zeta = (
        -math.log(peak) / math.hypot(math.pi, math.log(peak)) if 0 < peak < 1 else None
    )
    return {
        "riseMs": None if b is None else (b - a) * 1000,
        "settlingMs": times[last + 1] * 1000
        if times[-1] - times[last] > 0.05
        else None,
        "overshootPct": peak * 100,
        "steadyError": abs(positions[-1] - positions[0] - step),
        "dampingRatio": zeta,
    }


class Motors:
    def __init__(self, model, data, xml_path):
        self.model, self.data = model, data
        manifest = json.loads(Path(str(xml_path) + ".json").read_text())
        self.path, self.manifest = xml_path, manifest
        self.axes = {}
        for link in manifest["links"]:
            if link["motor"]:
                name = link["jointName"]
                self.axes[name] = (model.actuator(name).id, link)
        self.reset()

    def reset(self, seed=None):
        self.currents = {key: [0.0, 0.0] for key in self.axes}
        self.temperatures = {key: 25.0 for key in self.axes}
        self.epoch = self.data.time
        self.profiles = (
            next(sample_profiles(self.manifest, seed=seed))
            if seed is not None
            else {
                k: dict(link["policy"]["controller"])
                for k, (_, link) in self.axes.items()
                if link.get("policy")
            }
        )
        self.servos = {
            k: Servo(c, self.axes[k][1], float(self.data.joint(k).qpos[0]))
            for k, c in self.profiles.items()
        }

    def observations(self):
        result = {}
        for name, (idx, link) in self.axes.items():
            servo = self.servos.get(name)
            joint = self.data.joint(name)
            q, v = float(joint.qpos[0]), float(joint.qvel[0])
            fields = dict(
                position=q,
                velocity=v,
                effort=float(self.data.ctrl[idx]),
                target=servo.target if servo else q,
                error=servo.target - q if servo else 0.0,
                temperature=self.temperatures[name],
            )
            keys = servo.c["observations"] if servo else ["position", "velocity"]
            result[name] = {key: fields[key] for key in keys}
        for link in self.manifest["links"]:
            if link["kind"] != "fixed" and not link["motor"]:
                j = self.data.joint(link["jointName"])
                result[link["jointName"]] = dict(
                    position=float(j.qpos[0]), velocity=float(j.qvel[0])
                )
        return result

    def policy_step(self, actions, temperatures=None):
        """Advance one physics tick. An omitted profiled action is held until watchdog expiry."""
        import mujoco

        now = float(self.data.time) - self.epoch
        if now < -1e-9:
            raise ValueError("Call Motors.reset after resetting the environment")
        if (
            not set(actions).issubset(self.axes)
            or (self.axes.keys() - self.servos.keys()) - actions.keys()
        ):
            raise ValueError("Check actuator names and supply all unprofiled actions")
        for name, temp in (temperatures or {}).items():
            if name not in self.axes or not math.isfinite(temp):
                raise ValueError("Invalid temperature input")
            self.temperatures[name] = temp
        for name, (idx, link) in self.axes.items():
            joint = self.data.joint(name)
            q, v = float(joint.qpos[0]), float(joint.qvel[0])
            servo = self.servos.get(name)
            if servo:
                if name in actions:
                    servo.submit(now, actions[name])
                servo.update(now, q, v)
                if servo.command is None:
                    self.data.ctrl[idx] = 0.0
                    self.currents[name] = [0.0, 0.0]
                    continue
                command, limit = (
                    servo.output(now, self.model.opt.timestep),
                    servo.limit(self.temperatures[name]),
                )
            else:
                command, limit = float(actions[name]), link["effort"]
            if not math.isfinite(command):
                raise ValueError("Nonfinite action")
            self.data.ctrl[idx] = clip(self.effort(name, link, command, q, v), limit)
        mujoco.mj_step(self.model, self.data)
        return self.observations()

    def step_response(self, name, duration=2.0, seed=None):
        """Test on separate MuJoCo data so live training state stays unchanged."""
        import mujoco

        data = mujoco.MjData(self.model)
        test = Motors(self.model, data, self.path)
        test.reset(seed)
        c = test.profiles[name]
        if c["mode"] not in ("position", "impedance", "adaptive"):
            raise ValueError(
                "Select a position or impedance profile for a position step"
            )
        q0 = float(data.joint(name).qpos[0])
        target = q0 + c["stepSize"]
        bounds = test.axes[name][1].get("range")
        if bounds and not bounds[0] <= target <= bounds[1]:
            raise ValueError("Step exceeds joint limits")
        values = dict(
            position=target, velocity=0.0, feedforward=0.0, kp=c["kp"], kd=c["kd"]
        )
        commands = {k: 0.0 for k in test.axes if k not in test.servos}
        commands[name] = {k: values[k] for k in test.servos[name].actions}
        times, positions = [0.0], [q0]
        for _ in range(round(duration / self.model.opt.timestep)):
            test.policy_step(commands)
            times.append(float(data.time))
            positions.append(float(data.joint(name).qpos[0]))
        metrics = response_metrics(times, positions, c["stepSize"])
        passed = {
            k: None
            if val is None
            else (val >= c[k] if k == "dampingRatio" else val <= c[k])
            for k, val in metrics.items()
        }
        return dict(times=times, positions=positions, metrics=metrics, passed=passed)

    def step(self, commands):
        import mujoco

        if commands.keys() != self.axes.keys():
            raise ValueError("Supply one command per actuator: " + str(list(self.axes)))
        for name, (idx, link) in self.axes.items():
            value = float(commands[name])
            if not math.isfinite(value):
                raise ValueError("Nonfinite motor command")
            joint = self.data.joint(name)
            effort = self.effort(
                name, link, value, float(joint.qpos[0]), float(joint.qvel[0])
            )
            self.data.ctrl[idx] = clip(effort, link["effort"])
        mujoco.mj_step(self.model, self.data)

    def effort(self, name, link, cmd, q, v):
        d = link.get("drive")
        if not d or d["mode"] == "ideal":
            return cmd
        s, scale = d["spec"], d["scale"]
        ratio = scale * d.get("efficiency", 1)
        speed = v * scale
        if d["mode"] == "transmission":
            # Speed envelope applies while motoring. Braking uses the static cap.
            rpm = abs(speed) * 30 / math.pi if cmd * v > 0 else 0
            cap = envelope(s, rpm)
            if (
                s["kind"] == "stepper"
                and not s.get("curve")
                and rpm
                and all(
                    k in s
                    for k in ("stepDeg", "inductanceH", "ktNmPerA", "resistanceOhm")
                )
                and d.get("currentA")
                and d.get("busV")
            ):
                # Approximate sinusoidal current capability under back EMF and winding impedance.
                omega = abs(speed)
                reactance = omega * 90 / s["stepDeg"] * s["inductanceH"]
                available = max(0.0, d["busV"] - s["ktNmPerA"] * omega)
                amps = min(
                    d["currentA"], available / math.hypot(s["resistanceOhm"], reactance)
                )
                cap = min(cap, amps * s["ktNmPerA"])
            return clip(cmd, cap * ratio)
        dt = self.model.opt.timestep
        r, inductance = s["resistanceOhm"], s["inductanceH"]
        kt, bus, limit = s["ktNmPerA"], d["busV"], d["currentA"]
        state = self.currents[name]
        if s["kind"] == "stepper":
            # Two-phase sinusoidal microstepping. One full step spans pi/2 electrical.
            phase = cmd * math.pi / (2 * d.get("microsteps", 1))
            rotor = q * scale * 90 / s["stepDeg"]
            torque = 0.0
            for k, target, factor in [
                (0, math.cos(phase), -math.sin(rotor)),
                (1, math.sin(phase), math.cos(rotor)),
            ]:
                emf = kt * speed * factor
                voltage = clip(r * limit * target + emf, bus)
                state[k] = winding(state[k], voltage, emf, r, inductance, dt, limit)
                torque += kt * factor * state[k]
            return torque * ratio
        # Balanced three-phase RMS equivalent. Published Kt is output Nm/Arms.
        # Assume a wye winding, line-to-line R and equivalent phase L.
        target = clip(cmd / (ratio * kt), limit)
        emf = kt * speed / 3
        voltage = clip(target * r / 2 + emf, bus / math.sqrt(6))
        state[0] = winding(state[0], voltage, emf, r / 2, inductance, dt, limit)
        return kt * state[0] * ratio
