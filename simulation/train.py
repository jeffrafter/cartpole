"""Learn upright balance by cross-entropy search. Simulation only."""

import argparse
from hardware import Drive, Limits, load_policy, asdict
import json
import math
from pathlib import Path
import time
import xml.etree.ElementTree as ET

import mujoco as mj
import numpy as np

ROOT = Path(__file__).resolve().parent
POLICY = ROOT / "balance-policy.json"
TESTS = [(0.14, 0.0), (-0.09, 0.05), (0.055, -0.06)]
HORIZON = 6.0


def dynamics(path):
    # Boundary exports explicit inertias. Omit the visual meshes for fast trials.
    xml = ET.parse(path)
    for parent in xml.iter():
        for child in list(parent):
            if child.tag in ("asset", "geom"):
                parent.remove(child)
    model = mj.MjModel.from_xml_string(ET.tostring(xml.getroot(), encoding="unicode"))
    if (
        (model.nq, model.nv, model.nu) != (2, 2, 1)
        or model.joint(0).name != "Cart_travel"
        or model.joint(1).name != "Pole_pivot"
    ):
        raise ValueError(
            "Use the Cartpole NEMA export with cart travel and pole pivot."
        )
    limits = Limits.load(path, model)
    model.opt.timestep = limits.dt
    return model, limits


def episode(
    model, limits, weights, start, draw=None, horizon=HORIZON, seed=12345, push=0.0
):
    data = mj.MjData(model)
    angle, x = start
    data.qpos[:] = [x, math.pi + angle]
    dt = model.opt.timestep
    drive = Drive(model, data, limits, seed)
    a, b, c, d = weights
    total = 0.0
    for _ in range(round(horizon / dt)):
        x, v, theta, w = drive.observe()
        error = theta - math.pi
        if abs(data.qpos[1] - math.pi) > limits.guard:
            break
        u = a * x + b * v + c * error + d * w
        data.qfrc_applied[1] = push if 2.5 <= data.time < 2.6 else 0.0
        if not drive.step(u):
            break
        total += 1.0 - 16 * x * x - 1.5 * error * error - 0.001 * u * u

        if draw and not draw(data):
            break
    return total * dt, data.time


def train(model, limits, generations, show=None):
    rng = np.random.default_rng(7)
    mean = np.array([6.48, 5.35, 34.77, 5.28])
    std = np.array([3.0, 2.0, 6.0, 1.5])

    def evaluate(k):
        runs = [
            episode(
                model, limits, k, start, seed=100 + i, push=(0.075 if i % 2 else -0.075)
            )
            for i, start in enumerate(TESTS * 2)
        ]
        return np.mean([r[0] for r in runs]), min(r[1] for r in runs)

    best = mean.copy()
    score, seconds = evaluate(best)
    for gen in range(generations + 1):
        if gen:
            candidates = np.abs(rng.normal(mean, std, (6, 4)))
            results = [evaluate(k) for k in candidates]
            rank = np.argsort([r[0] for r in results])
            elite = candidates[rank[-2:]]
            mean = elite.mean(axis=0)
            std = np.maximum(elite.std(axis=0), [1.0, 1.0, 3.0, 1.0])
            winner = rank[-1]
            if results[winner][0] > score:
                score, seconds = results[winner]
                best = candidates[winner].copy()
        print(
            f"Round {gen:2d}   shortest balance {seconds:.2f} / {HORIZON:.0f} s   reward {score:.3f}",
            flush=True,
        )
        if gen:
            POLICY.write_text(
                json.dumps(
                    dict(
                        acceleration_limits=asdict(limits),
                        weights=best.tolist(),
                        reward=float(score),
                        balance_s=seconds,
                    ),
                    indent=2,
                )
                + "\n"
            )
        if show and not show(best, gen == generations):
            break
    return best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xml", type=Path, default=ROOT / "Cartpole_NEMA.xml")
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--rounds", type=int, default=10)
    args = parser.parse_args()
    if args.rounds < 1:
        parser.error("Choose at least one round.")
    model, limits = dynamics(args.xml)
    if args.replay:
        if not POLICY.exists():
            parser.error("Run training once before replay.")
        saved = load_policy(POLICY, limits)["weights"]
    if args.headless:
        best = saved if args.replay else train(model, limits, args.rounds)
        print(
            "Longer balance test (seconds)",
            round(episode(model, limits, best, TESTS[0], horizon=30)[1], 2),
        )
        return
    from mujoco import viewer

    visual = mj.MjModel.from_xml_path(str(args.xml))
    if not visual.ngeom:
        parser.error("Export with Dynamics only unchecked.")
    display = mj.MjData(visual)
    with viewer.launch_passive(visual, display) as window:
        window.cam.lookat[:] = [0.56, -0.1, 0.29]
        window.cam.distance = 1.65
        window.cam.azimuth = 90
        window.cam.elevation = -8

        def show(k, final):
            start = time.monotonic()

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
                time.sleep(max(0, start + state.time - time.monotonic()))
                return True

            episode(model, limits, k, TESTS[0], draw, 12.0 if final else 2.0)
            time.sleep(0.35)
            return window.is_running()

        if args.replay:
            show(saved, True)
        else:
            train(model, limits, args.rounds, show)


if __name__ == "__main__":
    main()
