"""Tune balance for low motion after a catch, preserving the calibrated policy."""

import argparse
import csv
import json
import math
import numpy as np
from rail import Edge
from swingup import ROOT, NAMES, dynamics, episode, load_policy

BASE = ROOT / "rail-policy.json"
OUT = ROOT / "quiet-policy.json"


def weights(policy):
    return [policy["swing"][key] for key in NAMES] + policy["balance"] + policy["rail"]


def train(model, limits, base):
    rng = np.random.default_rng(19)
    initial = np.array(base["balance"])
    mean = initial.copy()
    spread = np.array([2.0, 1.2, 5.0, 0.9])

    def cost(gains):
        costs = []
        for i in range(6):
            side = (-1, 1)[i % 2]
            x = [0.04, 0.1, 0.16][i // 2] * side
            edge = Edge(0.0, i // 2, [(1.8, side * 0.065)])
            trace = []

            def record(d):
                trace.append((d.qpos[0], d.qvel[0], d.qpos[1] - math.pi, d.qacc[0]))
                return True

            result = episode(
                model,
                limits,
                weights(dict(base, balance=gains.tolist())),
                start=(math.pi - 0.03 * side, x),
                edge=edge,
                seed=2100 + i,
                horizon=7,
                draw=record,
            )
            if result.held < 3 or result.centered < 1 or result.elapsed < 6.99:
                return 1e6
            pos, v, angle, a = np.array(trace).T
            # Penalize excursions during recovery, then heavily weight residual motion.
            late = slice(round(4 / limits.dt), None)
            costs.append(
                np.mean((pos / 0.1) ** 2 + (v / 0.35) ** 2 + (angle / 0.1) ** 2)
                + np.mean(
                    (pos[late] / 0.003) ** 2
                    + (v[late] / 0.01) ** 2
                    + (a[late] / 0.25) ** 2
                )
                + (np.ptp(pos[late]) / 0.01) ** 2
            )
        return float(np.mean(costs) + 0.3 * max(costs))

    best = initial
    score = cost(best)
    print("baseline cost", score, flush=True)
    for gen in range(6):
        batch = np.maximum(0.1, rng.normal(mean, spread, (9, 4)))
        costs = np.array([cost(k) for k in batch])
        elite = batch[np.argsort(costs)[:3]]
        mean = elite.mean(axis=0)
        spread = np.maximum(elite.std(axis=0), [0.5, 0.35, 1.5, 0.3])
        if costs.min() < score:
            best = batch[costs.argmin()]
            score = float(costs.min())
        print(gen, best, score, flush=True)
    if score >= 1e6:
        raise ValueError("No stable candidate")
    saved = {k: base[k] for k in ("acceleration_limits", "swing", "rail")}
    saved.update(balance=best.tolist(), quiet_cost=score, rail=[0.080, base["rail"][1]])
    OUT.write_text(json.dumps(saved, indent=2) + "\n")


def compare(model, limits, base, candidate):
    # Paired on both sides, with 0-20 ms extra actuation delay.
    with (ROOT / "quiet-comparison.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "policy",
                "seed",
                "initial_x_m",
                "delay_ms",
                "pass",
                "min_x_mm",
                "max_x_mm",
                "late_span_mm",
                "late_rms_x_mm",
                "late_rms_speed_mm_s",
            ]
        )
        for label, policy in [("installed", base), ("candidate", candidate)]:
            runs = []
            for i in range(100):
                seed = 135000 + i
                side = (-1, 1)[i % 2]
                delay = (i // 2) % 5
                start = ((i // 10 % 5 - 2) * 0.025, side * (0.02 if i < 50 else 0.05))
                trace = []

                def record(d):
                    trace.append((d.qpos[0], d.qvel[0]))
                    return True

                r = episode(
                    model,
                    limits,
                    weights(policy),
                    start,
                    edge=Edge(0.0, delay, []),
                    seed=seed,
                    horizon=20,
                    draw=record,
                )
                pos, v = np.array(trace).T * 1000
                tail = slice(-round(5 / limits.dt), None)
                ok = r.held >= 5 and r.centered >= 2 and r.elapsed > 19.99
                metrics = (
                    [
                        np.ptp(pos[tail]),
                        np.sqrt(np.mean(pos[tail] ** 2)),
                        np.sqrt(np.mean(v[tail] ** 2)),
                    ]
                    if ok
                    else [np.nan] * 3
                )
                runs.append([ok, min(pos), max(pos), *metrics])
                writer.writerow([label, seed, start[1], delay * 5, *runs[-1]])
            data = np.array(runs)
            print(
                label,
                "passed",
                sum(data[:, 0]),
                "left/right mm",
                min(data[:, 1]),
                max(data[:, 2]),
                "median span, RMS position and speed",
                np.nanmedian(data[:, 3:], axis=0),
                flush=True,
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train", action="store_true")
    args = parser.parse_args()
    model, limits = dynamics(ROOT / "Cartpole_NEMA.xml")
    base = load_policy(BASE, limits)
    if args.train:
        train(model, limits, base)
    compare(model, limits, base, load_policy(OUT, limits))
