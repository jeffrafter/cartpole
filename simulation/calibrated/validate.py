"""Replay the calibrated policy on paired starts, then stress-test recovery."""

import argparse
import csv
import math
from swingup import ROOT, NAMES, POLICY, dynamics, episode, load_policy
from rail import scenarios


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", default=POLICY, type=type(POLICY))
    parser.add_argument("--count", type=int, default=100)
    args = parser.parse_args()
    model, limits = dynamics(ROOT / "Cartpole_NEMA.xml")
    saved = load_policy(args.policy, limits)
    weights = (
        [saved["swing"][k] for k in NAMES] + saved["balance"] + saved.get("rail", [])
    )
    starts = [
        (((i // 5) % 5 - 2) * 0.02, (i % 5 - 2) * 0.01) for i in range(args.count)
    ]
    with (ROOT / (args.policy.stem + "-validation.csv")).open("w") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "scenario",
                "seed",
                "angle_rad",
                "x_m",
                "elapsed_s",
                "peak_angle_deg",
                "peak_cart_m",
                "final_hold_s",
                "centered_s",
                "pushes",
                "falls_after_second_push",
                "pass",
            ]
        )
        for name, horizon, cases in [
            ("swing", 30, [(s, None, 100001 + i) for i, s in enumerate(starts)]),
            ("push", 35, [(s, None, 70000 + i) for i, s in enumerate(starts)]),
            ("edge", 25, scenarios(90000, args.count)),
        ]:
            passed = stops = falls = 0
            peak = 0.0
            for start, edge, seed in cases:
                r = episode(
                    model,
                    limits,
                    weights,
                    start,
                    horizon=horizon,
                    seed=seed,
                    disturb=name == "push",
                    edge=edge,
                )
                ok = (
                    r.held >= 5
                    and r.centered >= 2
                    and r.pushes == dict(swing=0, push=2, edge=3)[name]
                )
                passed += int(ok)
                stops += int(r.elapsed < horizon - 0.001)
                falls += int(r.falls > 0)
                peak = max(peak, r.peak_cart)
                writer.writerow(
                    [
                        name,
                        seed,
                        *start,
                        r.elapsed,
                        math.degrees(math.acos(1 - 2 * r.height)),
                        r.peak_cart,
                        r.held,
                        r.centered,
                        r.pushes,
                        r.falls,
                        ok,
                    ]
                )
            print(
                name,
                passed,
                "/",
                args.count,
                "early stops",
                stops,
                "peak mm",
                round(1000 * peak, 2),
                "falls",
                falls,
                flush=True,
            )
            file.flush()


if __name__ == "__main__":
    main()
