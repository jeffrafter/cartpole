"""Tune earlier braking against off-center pushes without replacing the deployed policy."""

import argparse
import json
import math
import random
from typing import NamedTuple
from swingup import ROOT, POLICY, NAMES, dynamics, episode, load_policy

CANDIDATE = ROOT / "rail-policy.json"


class Edge(NamedTuple):
    speed: float
    delay_ticks: int
    events: list


def scenarios(seed, count):
    rng = random.Random(seed)
    for i in range(count):
        side = (-1, 1)[i % 2]
        start = (
            math.pi + side * rng.uniform(-0.04, 0.04),
            side * rng.uniform(0.20, 0.28),
        )
        sign = side if i % 4 < 2 else -side
        events = [
            (0.0, sign * rng.uniform(0.06, 0.18)),
            (0.45, -sign * rng.uniform(0.3, 0.55)),
            (1.1, side * rng.uniform(-0.2, 0.2)),
        ]
        yield (
            start,
            Edge(side * rng.uniform(0, 0.30), rng.randrange(5), events),
            seed + i,
        )


def evaluate(model, limits, weights, cases, horizon):
    hits = failed = passed = 0
    peak = total = 0.0
    for start, edge, seed in cases:
        r = episode(
            model, limits, weights, start, horizon=horizon, seed=seed, edge=edge
        )
        hits += int(r.peak_cart >= limits.travel)
        failed += int(r.elapsed < horizon - 0.001)
        passed += int(r.held >= 5 and r.centered >= 2 and r.pushes == 3)
        peak = max(peak, r.peak_cart)
        total += (
            min(r.centered, 4)
            + min(r.held, 6)
            - 100 * max(0, r.peak_cart - (limits.travel - 0.02))
        )
    print(
        f"{weights[10:]}  centered {passed}/{len(cases)}  soft crossings {hits}  early stops {failed}  peak {peak * 1000:.1f} mm",
        flush=True,
    )
    return (-hits, -failed, passed, total)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train", action="store_true")
    parser.add_argument("--trials", type=int, default=250)
    parser.add_argument("--seed", type=int, default=90000)
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("Choose at least one trial")
    model, limits = dynamics(ROOT / "Cartpole_NEMA.xml")
    base = load_policy(POLICY, limits)
    weights = [base["swing"][k] for k in NAMES] + base["balance"]
    original = [0.012, 0.035]
    if args.train:
        cases = list(scenarios(80000, 24))
        options = [original] + [
            [r, t] for r in (0.016, 0.024, 0.032) for t in (0.035, 0.055, 0.075)
        ]
        best = max(
            options, key=lambda pair: evaluate(model, limits, weights + pair, cases, 17)
        )
        CANDIDATE.write_text(json.dumps(dict(base, rail=best), indent=2) + "\n")
    candidate = load_policy(CANDIDATE, limits)
    if candidate["balance"] != base["balance"] or candidate["swing"] != base["swing"]:
        parser.error("Base policy changed. Run --train.")
    cases = list(scenarios(args.seed, args.trials))
    print("Held-out baseline and candidate")
    for params in [original, candidate["rail"]]:
        evaluate(model, limits, weights + params, cases, 25)


if __name__ == "__main__":
    main()
