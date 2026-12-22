"""Randomized step tracking for the two-joint NEMA model. No hardware I/O."""

from dataclasses import dataclass, asdict
import copy
import random
import json
import math
from pathlib import Path
import re
import mujoco as mj
import numpy as np

ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Limits:
    travel: float
    speed: float
    accel: float
    slew: float
    dt: float
    force: float
    guard: float
    pulse: float
    alpha: float
    beta: float
    effort_scale: list
    latency_ms: list
    uncertainty: dict

    @classmethod
    def load(cls, path, model):
        links = json.loads(Path(str(path) + ".json").read_text())["links"]
        cart = next(link for link in links if link.get("jointName") == "Cart_travel")
        drive = cart["drive"]
        ctrl = cart["policy"]["controller"]
        cal = json.loads((ROOT / "calibration.json").read_text())
        sketch = (ROOT / "limits.txt").read_text()

        def constant(name):
            match = re.search(
                r"^const \w+\s+"
                + name
                + r"\s*=\s*([\d.]+)f?\s*(\*\s*DIV_PER_STEP)?\s*;",
                sketch,
                re.M,
            )
            if not match:
                raise ValueError(f"Check firmware constant {name}")
            return float(match[1]) * (div if match[2] else 1)

        div = constant("DIV_PER_STEP")
        mm = drive["resolution"]["mmPerPulse"]
        if not (
            div == drive["microsteps"] == cal["microsteps"]
            and math.isclose(mm, cal["mm_per_pulse"])
            and math.isclose(
                mm * constant("STP_STEPS_PER_ROT"),
                drive["pitchMm"] * drive["pulleyTeeth"] / drive["reduction"],
            )
        ):
            raise ValueError("Check pulley, stepping and homing calibration")
        pulse = mm / 1000
        dt = constant("ANGLE_EVERY_MS") / 1000
        if not math.isclose(ctrl["rateHz"] * dt, 1):
            raise ValueError("Boundary rate differs from firmware")
        lo, hi = cart["range"]
        if (
            not np.allclose(model.jnt_range[0], (lo, hi))
            or not model.actuator_ctrllimited[0]
            or model.actuator_gear[0, 0] != 1
        ):
            raise ValueError("Check XML joint range, motor and sidecar")
        left, right = model.actuator_ctrlrange[0]
        limits = cls(
            min(-lo, hi, (cal["width_pulses"] / 2 - constant("SOFT_MARGIN")) * pulse),
            min(cart["velocity"], ctrl["speed"], constant("STP_MAX_SPEED") * pulse),
            min(
                ctrl["acceleration"],
                constant("MAX_CONTROL_ACCEL") * pulse,
                constant("STP_ACCELERATION") * pulse,
            ),
            min(constant("MAX_ACCEL_STEP") * pulse, (ctrl["jerk"] or math.inf) * dt),
            dt,
            float(min(-left, right, cart["effort"])),
            math.radians(constant("GUARD_HALF_WIDTH")),
            pulse,
            constant("AB_ALPHA"),
            constant("AB_BETA"),
            ctrl["ranges"]["effortScale"],
            ctrl["ranges"]["latencyMs"],
            dict(
                json.loads((ROOT / "uncertainty.json").read_text()),
                pivot=json.loads((ROOT / "pivot.json").read_text()),
            ),
        )
        if not 0 <= min(limits.latency_ms) <= max(limits.latency_ms) <= dt * 1000:
            raise ValueError("Latency must fit within one tick")
        if (
            min(
                limits.travel,
                limits.speed,
                limits.accel,
                limits.slew,
                dt,
                limits.force,
                limits.guard,
            )
            <= 0
        ):
            raise ValueError("Invalid motion limits")
        print(
            f"CAD ±{min(-lo, hi) * 1000:g} mm, {cart['velocity']} m/s. Training ±{limits.travel * 1000:g} mm, {limits.speed:g} m/s, {limits.accel:g} m/s², Δa {limits.slew:g} m/s² per {dt * 1000:g} ms, {limits.force:g} N cap."
        )
        return limits


def load_policy(path, limits):
    saved = json.loads(path.read_text())
    if saved.get("acceleration_limits") != asdict(limits):
        raise ValueError(f"Retrain {path.name} with current limits")
    return saved


class Drive:
    def __init__(self, model, data, limits, seed):
        # Isolate each trial so neither the reference model nor later trials drift.
        model = copy.copy(model)
        self.rng = random.Random(seed)
        sample = self.rng.uniform
        cfg = limits.uncertainty
        for body in model.jnt_bodyid:
            mass = sample(*cfg["mass_scale"])
            model.body_mass[body] *= mass
            model.body_inertia[body] *= mass * sample(*cfg["inertia_scale"])
        model.dof_damping[0] += sample(*cfg["cart_damping_Ns_m"])
        # Preserve the original random sequence for paired trials.
        sample(*cfg["pivot_damping_Nms_rad"])
        fitted = cfg["pivot"]
        model.dof_damping[1] = fitted["viscous"]
        self.dry = fitted["dry"]
        self.drag = fitted["quadratic"]
        model.dof_frictionloss[1] = 0.0
        # Passive forces are already included in the inverse dynamics.
        model.opt.disableflags |= int(mj.mjtDisableBit.mjDSBL_EULERDAMP)
        mj.mj_setConst(model, mj.MjData(model))
        self.effort = sample(*limits.effort_scale)
        self.loss = sample(*cfg["force_loss_at_max_speed"])
        self.delay = sample(*limits.latency_ms) / 1000 / limits.dt
        self.last = None
        self.angle = None
        self.omega = self.offset = 0.0
        self.noise = cfg["encoder_noise_std_counts"]
        self.miss = cfg["miss_probability_per_pulse"]
        self.model, self.data = model, data
        self.limits = limits
        self.prev = self.peak_speed = self.peak_accel = 0.0
        self.peak_force = self.peak_slew = 0.0
        self.column = np.empty(2)
        self.axis = np.array([0.0, 1.0])
        mj.mj_forward(model, data)
        mj.mj_mulM(model, data, self.column, np.array([1.0, 0.0]))
        self.mass = float(self.column[0])
        # Reserve velocity for ramping acceleration back to zero at the slew limit.
        self.ramp = [
            (1 / (i * self.limits.dt), (i - 1) * self.limits.slew / 2)
            for i in range(1, math.ceil(self.limits.accel / self.limits.slew) + 1)
        ]

    def observe(self):
        # Interpolate the delayed sample, then quantize and filter as on the ESP32.
        d = self.data
        lim = self.limits
        current = (float(d.qpos[0]) + self.offset, float(d.qvel[0]), float(d.qpos[1]))
        x, v, t = (
            a + self.delay * (b - a) for a, b in zip(current, self.last or current)
        )
        if self.last:
            t = current[2] + self.delay * math.remainder(
                self.last[2] - current[2], math.tau
            )
        self.last = current
        tick = math.tau / 4096
        raw = round(t / tick + self.rng.gauss(0, self.noise)) * tick
        if self.angle is None:
            self.angle = raw
        predicted = self.angle + self.omega * lim.dt
        residual = math.remainder(raw - predicted, math.tau)
        self.angle = predicted + lim.alpha * residual
        self.omega += lim.beta * residual / lim.dt
        return (
            round(x / lim.pulse) * lim.pulse,
            round(v / lim.pulse) * lim.pulse,
            self.angle,
            self.omega,
        )

    def step(self, request):
        m, d, limits = self.model, self.data, self.limits
        v = float(d.qvel[0])
        request *= self.effort
        a = min(
            self.prev + limits.slew,
            limits.accel,
            max(self.prev - limits.slew, -limits.accel, float(request)),
        )
        for factor, offset in self.ramp:
            a = min(
                (limits.speed - v) * factor + offset,
                max(-(limits.speed + v) * factor - offset, a),
            )
        # Solve M qdd + bias = passive + [F, 0] for a passive hinge.
        # Preserve any external push. Viscous damping is already passive.
        external = float(d.qfrc_applied[1])
        w = float(d.qvel[1])
        d.qfrc_applied[1] = (
            external - self.drag * w * abs(w) - self.dry * math.tanh(w / 0.01)
        )
        mj.mj_step1(m, d)
        mj.mj_mulM(m, d, self.column, self.axis)
        cross, inertia = self.column
        angular = (
            d.qfrc_applied[1] + d.qfrc_passive[1] - d.qfrc_bias[1] - cross * a
        ) / inertia
        force = self.mass * a + cross * angular + d.qfrc_bias[0] - d.qfrc_passive[0]
        cap = limits.force * self.effort
        if v * force > 0:
            cap *= 1 - self.loss * min(1, abs(v) / limits.speed)
        d.ctrl[0] = min(cap, max(-cap, force))
        mj.mj_step2(m, d)
        d.qfrc_applied[1] = external
        speed = float(d.qvel[0])
        # Open-loop pulse count can drift from the real carriage position.
        pulses = abs(speed) * limits.dt / limits.pulse
        if self.rng.random() < 1 - (1 - self.miss) ** pulses:
            self.offset += math.copysign(limits.pulse, speed)
        actual = (speed - v) / limits.dt
        self.peak_speed = max(self.peak_speed, abs(speed))
        self.peak_accel = max(self.peak_accel, abs(actual))
        self.peak_slew = max(self.peak_slew, abs(actual - self.prev))
        self.peak_force = max(self.peak_force, abs(float(d.ctrl[0])))
        self.prev = actual
        return (
            max(abs(d.qpos[0]), abs(d.qpos[0] + self.offset)) <= limits.travel
            and self.peak_speed <= limits.speed + 1e-8
            and self.peak_accel <= limits.accel + 1e-8
            and self.peak_slew <= limits.slew + 1e-8
        )
