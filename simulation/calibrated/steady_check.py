"""Probe sustained balance at fixed command delays, independent of launch."""

import csv
import math
import numpy as np
from quiet import BASE, OUT, ROOT, weights
from rail import Edge
from swingup import dynamics, episode, load_policy


def main():
    model, limits = dynamics(ROOT / "Cartpole_NEMA.xml")
    with (ROOT / "steady-check.csv").open("w") as out:
        writer = csv.writer(out)
        writer.writerow(
            [
                "policy",
                "delay_ms",
                "seed",
                "held_s",
                "final_span_mm",
                "peak_mm",
                "continuous_balance",
            ]
        )
        for path in [BASE, OUT]:
            k = weights(load_policy(path, limits))
            for ticks in range(0, 10):
                spans = []
                for i in range(10):
                    trace = []

                    def record(d):
                        trace.append(
                            (float(d.qpos[0]), abs(float(d.qpos[1]) - math.pi))
                        )
                        return trace[-1][1] < limits.guard

                    r = episode(
                        model,
                        limits,
                        k,
                        (math.pi + 0.015 * (-1) ** i, 0.0),
                        seed=155000 + i,
                        edge=Edge(0.0, ticks, []),
                        draw=record,
                        horizon=20,
                    )
                    ok = r.elapsed > 19.99 and max(v[1] for v in trace) < limits.guard
                    span = np.ptp([v[0] for v in trace[-1000:]]) * 1000 if ok else None
                    if ok:
                        spans.append(span)
                    writer.writerow(
                        [
                            path.stem,
                            5 * ticks,
                            i + 155000,
                            r.held,
                            span,
                            r.peak_cart * 1000,
                            ok,
                        ]
                    )
                print(
                    path.stem,
                    5 * ticks,
                    len(spans),
                    round(float(np.median(spans)), 2) if spans else "-",
                    flush=True,
                )


if __name__ == "__main__":
    main()
