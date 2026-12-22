"""Learn swing-up, then catch with the existing upright controller."""

import argparse
from collections import deque
from hardware import Drive, load_policy, asdict
import json
import math
from itertools import count
import time
from typing import NamedTuple
from pathlib import Path

import mujoco as mj
import numpy as np

from train import ROOT, POLICY as BALANCE, dynamics

POLICY = ROOT / "swingup-policy.json"
# Pole radians from hanging, cart metres from center.
STARTS = [
    (0.0, 0.0),
    (-0.035, -0.017),
    (-0.035, 0.017),
    (0.035, -0.017),
    (0.035, 0.017),
]
HORIZON = 12.0
LOW = np.array([0.3, 0.5, 5, 1, 0, 0.1])
HIGH = np.array([1.6, 3.5, 35, 5, 0.6, 0.345])
NAMES = ["pump", "center", "brake", "kick", "margin", "angle_gate"]


class Result(NamedTuple):
    score: float
    held: float
    peak_cart: float
    height: float
    elapsed: float
    drive: Drive
    centered: float
    pushes: int
    falls: int


def gravity_scale(model):
    """Gravity torque / pivot inertia with the pole horizontal and cart fixed."""
    data = mj.MjData(model)
    data.qpos[1] = math.pi / 2
    mj.mj_forward(model, data)
    column = np.zeros(2)
    mj.mj_mulM(model, data, column, np.array([0.0, 1.0]))
    scale = data.qfrc_bias[1] / column[1]
    if scale <= 0:
        raise ValueError("Expected zero angle to point down")
    return float(scale)


def episode(
    model,
    limits,
    weights,
    start=STARTS[0],
    draw=None,
    horizon=HORIZON,
    seed=12345,
    disturb=False,
    manual=None,
    edge=None,
    pivot=None,
):
    data = mj.MjData(model)
    data.qpos[:] = [start[1], start[0]]
    pump, center, brake, kick, margin, angle_gate, a, b, c, g = weights[:10]
    reserve, lead = weights[10:] if len(weights) > 10 else (0.012, 0.035)
    if edge:
        data.qvel[0] = edge.speed
        pending = deque([0.0] * edge.delay_ticks)
    total = held = height_max = peak = 0.0
    drive = Drive(model, data, limits, seed, pivot)
    dt = limits.dt
    scale = gravity_scale(model)
    caught = False
    history = []
    trim = 0.0
    previous_error = None
    centered = 0.0
    pushes = falls = 0
    push_end = -1.0
    torque = 0.0
    direction = 1 if seed % 2 else -1
    severity = 0.85 + (seed % 17) * 0.3 / 16
    kick_start = 0.0
    resting = 0.0
    for _ in range(round(horizon / dt)) if math.isfinite(horizon) else count():
        x, v, theta, w = drive.observe()
        # The firmware filter lags at high swing speeds. Estimate energy from
        # a shorter window of filtered angles until the balance handoff.
        history.append(theta)
        if len(history) > 5:
            slope = (theta - history.pop(0)) / (5 * dt)
            swing_w = 0.85 * slope + 0.15 * w
        else:
            swing_w = w
        # Either direction of rotation is valid.
        error = math.remainder(theta - math.pi, 2 * math.pi)
        cos = math.cos(theta)
        true_error = math.remainder(data.qpos[1] - math.pi, math.tau)
        height = (1 - math.cos(data.qpos[1])) * 0.5
        height_max = max(height_max, height)
        if (
            abs(error) < min(angle_gate, limits.guard)
            and abs(swing_w + math.sqrt(scale) * error) < 0.65
        ):
            caught = True
        if caught and abs(error) > limits.guard:
            caught = False
            held = centered = 0.0
            if pushes == 2:
                falls += 1
            if draw:
                print("Lost balance, retrying swing-up")
        if edge and pushes < len(edge.events) and data.time >= edge.events[pushes][0]:
            torque = edge.events[pushes][1]
            push_end = data.time + 0.1
            pushes += 1
            held = centered = 0.0
        if disturb and pushes < 2 and centered > 0.75 and held > 2:
            torque = direction * severity * (0.075 if pushes == 0 else -0.55)
            pushes += 1
            push_end = data.time + 0.1
            held = centered = 0.0
            if draw:
                print(f"Push {pushes} ({torque:.2f} N m for 100 ms)")
        if manual and data.time >= push_end:
            torque = manual.popleft()
            push_end = data.time + 0.1
            held = centered = 0.0
            if draw:
                print(f"Manual push {torque:+.3f} N m")
        data.qfrc_applied[1] = torque if data.time < push_end else 0.0
        # A fast pass through upright needs less energy on the next approach.
        if caught:
            trim = 0.0
        elif previous_error is not None:
            if error * previous_error < 0 and abs(error) < 0.1:
                trim = min(0.25, trim + 0.065)
            elif abs(error) < 1.2 and abs(swing_w) < 0.15:
                trim = max(0.0, trim - 0.01)
        previous_error = error
        if caught:
            request = a * x + b * v + c * error + g * w
        else:
            # Normalized energy gap to upright plus a margin for the catch.
            gap = 1 + cos - swing_w * swing_w / (2 * scale) + margin - trim
            target = pump * math.sin(theta) * gap - center * x
            request = brake * (target - v)
            resting = (
                resting + dt
                if cos > 0.99 and abs(swing_w) < 0.15 and abs(v) < 0.03
                else 0.0
            )
            if resting > 0.4:
                kick_start = data.time
                resting = 0.0
            if data.time - kick_start < 0.1:
                request += kick
        # Leave room for velocity reversal, including the acceleration ramp.
        if (
            x * v > 0
            and abs(x) + v * v / (2 * limits.accel) + abs(v) * lead
            > limits.travel - reserve
        ):
            request = -math.copysign(limits.accel * 2, v)
        if edge:
            pending.append(request)
            request = pending.popleft()
        valid = drive.step(request)
        held = (
            held + dt
            if caught and abs(true_error) < 0.15 and abs(data.qvel[1]) < 1
            else 0.0
        )
        centered = centered + dt if held and abs(data.qpos[0]) < 0.02 else 0.0
        total += dt * (
            height**3
            + 2 * (held > 0)
            - (12 if caught else 0.8) * x * x
            - 0.0003 * data.ctrl[0] ** 2
        )

        peak = max(peak, abs(data.qpos[0]))
        if draw and not draw(data):
            break
        if not valid:
            return Result(
                total + height_max - 2,
                0.0,
                peak,
                height_max,
                data.time,
                drive,
                0.0,
                pushes,
                falls,
            )
    return Result(
        total + height_max + held,
        held,
        peak,
        height_max,
        data.time,
        drive,
        centered,
        pushes,
        falls,
    )


def learn(model, limits, balance, rounds, show=None):
    rng = np.random.default_rng(8)
    mean = np.array([1.12, 2.6, 8.0, 4.65, 0.075, 0.301])
    std = np.array([0.17, 0.36, 2, 0.65, 0.05, 0.04])
    best = None
    best_score = -math.inf
    finalists = []
    for gen in range(rounds + 1):
        if gen:
            batch = np.clip(rng.normal(mean, std, (14, 6)), LOW, HIGH)
        else:
            batch = np.array(
                [
                    mean,
                    [
                        1.0870853651097125,
                        2.075034779145864,
                        7.866047735076682,
                        4.933662612714171,
                        0.08160251950856902,
                        0.3218912922142938,
                    ],
                ]
            )
        scores = []
        for candidate in batch:
            weights = np.r_[candidate, balance]
            runs = [
                episode(model, limits, weights, s, seed=200 + i)
                for i, s in enumerate(STARTS)
            ]
            score = 0.5 * min(r.score for r in runs) + 0.5 * np.mean(
                [r.score for r in runs]
            )
            # Search for successful catches first. Prefer room on the rail
            # when selecting a policy to keep across generations.
            scores.append(score)
            score -= 50 * max(0, max(r.peak_cart for r in runs) - 0.265)
            if min(r.held for r in runs) > 2:
                finalists.append((score, weights.copy()))
            if score > best_score:
                best_score = score
                best = weights.copy()
                best_runs = runs
        if gen:
            elite = batch[np.argsort(scores)[-4:]]
            mean = elite.mean(axis=0)
            std = np.maximum(elite.std(axis=0), 0.025 * (HIGH - LOW))
        if gen == rounds and finalists:
            # Reject fragile fast catches on a separate randomized training set.
            pool = sorted(finalists, key=lambda pair: -pair[0])[:12]
            best_score = -math.inf
            for _, weights in pool:
                trials = []
                for i in range(35):
                    start = ((i % 5 - 2) * 0.02, ((i // 5 + i) % 5 - 2) * 0.01)
                    result = episode(model, limits, weights, start, seed=500 + i)
                    trials.append(result)
                    if result.held < 2 and best_score > 0:
                        break
                if len(trials) < 35:
                    continue
                score = (
                    min(r.held for r in trials)
                    + np.mean([r.held for r in trials])
                    - 10 * max(r.peak_cart for r in trials)
                    - 50 * sum(r.held < 2 for r in trials)
                )
                if score > best_score:
                    best_score, best, best_runs = score, weights, trials
        shortest = min(r.held for r in best_runs)
        print(
            f"Round {gen:2d}  height {best_runs[0].height:5.1%}  shortest final hold {shortest:4.2f}s  score {best_score:.2f}",
            flush=True,
        )
        if show and not show(best, gen == rounds):
            return None
    POLICY.write_text(
        json.dumps(
            dict(
                acceleration_limits=asdict(limits),
                swing=dict(zip(NAMES, best[:6])),
                balance=best[6:].tolist(),
                score=best_score,
                shortest_hold_s=shortest,
            ),
            indent=2,
        )
        + "\n"
    )
    return best


def run(model, limits, args, show=None):
    if args.replay:
        saved = load_policy(args.policy, limits)
        best = (
            [saved["swing"][name] for name in NAMES]
            + saved["balance"]
            + saved.get("rail", [])
        )
        if show:
            show(best, True)
    else:
        best = learn(
            model, limits, load_policy(BALANCE, limits)["weights"], args.rounds, show
        )
    if best is not None:
        if args.check:
            starts = [
                (a, x)
                for a in [-0.04, -0.02, 0, 0.02, 0.04]
                for x in [-0.02, -0.01, 0, 0.01, 0.02]
            ]
            peaks = dict.fromkeys(
                ("peak_speed", "peak_accel", "peak_slew", "peak_force"), 0.0
            )
            failed = []
            knocked = returned = 0
            peak = 0.0
            for i in range(args.trials):
                start = starts[i % len(starts)]
                trial = episode(
                    model,
                    limits,
                    best,
                    start,
                    horizon=35 if args.pushes else 20,
                    seed=args.seed + i,
                    disturb=args.pushes,
                    pivot=args.pivot,
                )
                peak = max(peak, trial.peak_cart)
                for key in peaks:
                    peaks[key] = max(peaks[key], getattr(trial.drive, key))
                knocked += trial.falls > 0
                returned += trial.falls > 0 and trial.held >= 5 and trial.centered >= 2
                if (
                    trial.held < 5
                    or trial.centered < 2
                    or (args.pushes and trial.pushes < 2)
                ):
                    failed.append((args.seed + i, start))
            print(
                f"Final hold ≥5 s and within 20 mm for final 2 s: {args.trials - len(failed)}/{args.trials}. Worst peak displacement: {peak:.4f} m."
            )
            for key, value in peaks.items():
                print(key, round(value, 5))
            if args.pushes:
                print(f"Recovered after second push: {returned}/{knocked} falls")
            if failed:
                print("First failed seeds and starts", failed[:10])
                raise SystemExit(1)
        r = episode(
            model, limits, best, horizon=30, disturb=args.pushes, pivot=args.pivot
        )
        print(
            f"30 s check from rest: peak angle {math.degrees(math.acos(1-2*r.height)):.1f}° from hanging, upright for final {r.held:.2f}s, peak cart displacement {r.peak_cart:.3f} m"
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--policy", type=Path, default=POLICY, help="Policy for replay or validation"
    )
    parser.add_argument("--xml", type=Path, default=ROOT / "Cartpole_NEMA.xml")
    parser.add_argument(
        "--pushes",
        action="store_true",
        help="Apply a gentle and then a strong push during balance",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Replay with manual pushes until the window closes",
    )
    parser.add_argument(
        "--calibrated", action="store_true", help="Replay with joint free-swing fit"
    )
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--replay", action="store_true")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check the saved policy across 25 starts without opening the viewer.",
    )
    parser.add_argument("--seed", type=int, default=30000, help="First validation seed")
    parser.add_argument("--trials", type=int, default=250)
    parser.add_argument("--rounds", type=int, default=4)
    args = parser.parse_args()
    if args.interactive:
        if args.headless or args.check or args.pushes:
            parser.error("Use --interactive on its own")
        args.replay = True
    if args.check:
        args.replay = args.headless = True
    if args.trials < 1:
        parser.error("Choose at least one trial")
    if args.rounds < 1:
        parser.error("Choose at least one round.")
    if args.replay and not args.policy.exists():
        parser.error("Train swing-up before replay.")
    if not args.replay and not BALANCE.exists():
        parser.error("Run train.py --headless first.")
    if args.calibrated:
        if not args.replay:
            parser.error("Use --calibrated with --replay or --check")
        from compare_pivot import joint_fit

        args.pivot = joint_fit()
    else:
        args.pivot = None
    model, limits = dynamics(args.xml)
    if args.headless:
        run(model, limits, args)
        return
    from mujoco import viewer

    visual = mj.MjModel.from_xml_path(str(args.xml))
    if not visual.ngeom:
        parser.error("Export with Dynamics only unchecked.")
    display = mj.MjData(visual)
    manual = deque(maxlen=1)
    keys = {ord("J"): -0.075, ord("L"): 0.075, ord("U"): -0.55, ord("O"): 0.55}

    def on_key(key):
        if args.interactive and key in keys:
            manual.append(keys[key])

    if args.interactive:
        print("J/L gentle pushes, U/O strong pushes. Close viewer to finish.")
    with viewer.launch_passive(visual, display, key_callback=on_key) as window:
        window.cam.lookat[:] = [0.56, -0.1, 0.0]
        window.cam.distance = 1.95
        window.cam.azimuth = 90
        window.cam.elevation = -5

        def show(weights, final):
            start = time.monotonic()
            speed = 1 if final else 2

            def draw(state):
                if not window.is_running():
                    return False
                with window.lock():
                    display.qpos[:] = state.qpos
                    display.qvel[:] = state.qvel
                    display.ctrl[:] = state.ctrl
                    display.time = state.time
                    mj.mj_forward(visual, display)
                window.sync()
                time.sleep(max(0, start + state.time / speed - time.monotonic()))
                return True

            episode(
                model,
                limits,
                weights,
                draw=draw,
                horizon=math.inf
                if args.interactive
                else (30 if args.pushes else 16)
                if final
                else HORIZON,
                manual=manual,
                pivot=args.pivot,
                disturb=final and args.pushes,
            )
            time.sleep(0.35)
            return window.is_running()

        run(model, limits, args, show)


if __name__ == "__main__":
    main()
