"""Search swing gains for first-pass catches in either direction."""

import csv
import json
import math
import argparse
from multiprocessing import Pool
import numpy as np
from quiet import OUT as BASE, weights
from swingup import ROOT, LOW, HIGH, NAMES, episode, dynamics, load_policy
from rail import Edge

OUT = ROOT / "catch-policy.json"


class Probe:
    def __init__(self, bias):
        self.bias = bias
        self.sign = self.entries = self.turns = self.brakes = 0
        self.active = False
        self.entry_x = self.entry_v = self.entry_w = 0.0
        self.last_top = None

    def observe(self, d, error, braking):
        if abs(error) < math.radians(15) and not self.active:
            self.active = True
            self.entries += 1
            top = round((d.qpos[1] - math.pi) / math.tau)
            if self.last_top is not None:
                self.turns += abs(top - self.last_top)
            self.last_top = top
            if self.entries == 1:
                self.sign = 1 if d.qvel[1] > 0 else -1
                self.entry_x = abs(float(d.qpos[0]))
                self.entry_v = abs(float(d.qvel[0]))
                self.entry_w = abs(float(d.qvel[1]))
        if abs(error) > math.radians(20):
            self.active = False
        if self.entries and braking:
            self.brakes += 1


def init():
    global model, limits
    model, limits = dynamics(ROOT / "Cartpole_NEMA.xml")


def trial(job):
    gains, seed, side, horizon = job
    rng = np.random.default_rng(seed)
    start = (side * rng.uniform(-0.065, 0.065), side * rng.uniform(-0.035, 0.035))
    delay = seed % 5
    probe = Probe(math.radians(rng.uniform(-0.18, 0.18)))
    w = gains.copy()
    w[3] *= side
    r = episode(
        model,
        limits,
        w,
        start,
        seed=seed,
        horizon=horizon,
        edge=Edge(0.0, delay, []),
        probe=probe,
    )
    stopped = r.elapsed < horizon - 0.001
    success = not stopped and r.held >= 3 and r.centered >= 1
    first = success and probe.entries == 1 and probe.active
    score = (
        40 * first
        + 20 * success
        - 100 * stopped
        - 4 * probe.turns
        - 0.08 * probe.brakes
        - 12 * probe.entry_x
        - 4 * probe.entry_v
        - probe.entry_w
        + min(r.held, 6)
        - 6 * r.peak_cart
    )
    return dict(
        seed=seed,
        kick=side,
        delay_ms=delay * 5,
        approach=probe.sign,
        first=bool(first),
        success=bool(success),
        turns=probe.turns,
        brake_ticks=probe.brakes,
        x=probe.entry_x,
        v=probe.entry_v,
        w=probe.entry_w,
        peak=r.peak_cart,
        stopped=bool(stopped),
        score=score,
    )


def evaluate(pool, batch, seeds, horizon=12):
    cases = [(s, d) for s in seeds for d in (1, -1)]
    runs = pool.map(
        trial, [(k, s, d, horizon) for k in batch for s, d in cases], chunksize=2
    )
    return [runs[i : i + len(cases)] for i in range(0, len(runs), len(cases))]


def rank(rows):
    return np.mean([r["score"] for r in rows]) + 0.25 * min(r["score"] for r in rows)


def train(pool, base):
    rng = np.random.default_rng(22)
    initial = weights(base)
    mean = initial[:6]
    sigma = np.array([0.13, 0.25, 1.6, 0.45, 0.035, 0.035])
    finalists = [initial]
    for gen in range(5):
        batch = [
            list(k) + initial[6:]
            for k in np.clip(rng.normal(mean, sigma, (10, 6)), LOW, HIGH)
        ]
        runs = evaluate(pool, batch, range(31000, 31005))
        order = np.argsort([rank(rows) for rows in runs])
        elite = np.array(batch)[order[-3:], :6]
        mean = elite.mean(axis=0)
        sigma = np.maximum(elite.std(axis=0), [0.025, 0.05, 0.3, 0.12, 0.008, 0.008])
        finalists.extend(batch[i] for i in order[-2:])
        print(
            "generation",
            gen + 1,
            "best first passes",
            sum(r["first"] for r in runs[order[-1]]),
            "/10",
            flush=True,
        )
    tests = evaluate(pool, finalists, range(32000, 32015), 15)
    k = finalists[int(np.argmax([rank(t) for t in tests]))]
    result = {key: base[key] for key in ("acceleration_limits", "balance", "rail")}
    result["swing"] = dict(zip(NAMES, k[:6]))
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train", action="store_true")
    args = parser.parse_args()
    init()
    base = load_policy(BASE, limits)
    with Pool(4, initializer=init) as pool:
        candidate = train(pool, base) if args.train else load_policy(OUT, limits)
        runs = evaluate(
            pool, [weights(base), weights(candidate)], range(41000, 41100), 20
        )
    with (ROOT / "catch-comparison.csv").open("w") as out:
        writer = csv.DictWriter(out, fieldnames=["policy", *runs[0][0]])
        writer.writeheader()
        for name, rows in zip(("quiet", "catch"), runs):
            writer.writerows(dict(policy=name, **r) for r in rows)
            for sign in (-1, 0, 1):
                group = [r for r in rows if r["approach"] == sign]
                if group:
                    print(
                        name,
                        sign,
                        len(group),
                        {
                            k: sum(r[k] for r in group)
                            for k in ("first", "success", "turns", "stopped")
                        },
                    )


if __name__ == "__main__":
    main()
