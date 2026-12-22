"""Compare the unchanged swing-up policy with and without measured pivot losses."""

import csv
import math
import numpy as np
import mujoco as mj
from free_swing import cycle_data, coefficients, fit, read
from train import ROOT, dynamics
from hardware import load_policy


def joint_fit():
    model, _ = dynamics(ROOT / "Cartpole_NEMA.xml")
    data = mj.MjData(model)
    mj.mj_forward(model, data)
    column = np.zeros(2)
    mj.mj_mulM(model, data, column, np.array([0.0, 1.0]))
    inertia = float(column[1])
    recordings = {
        name: read(ROOT.parent / "data" / name) for name in ("swing.csv", "swing175.csv")
    }
    cycles = [cycle_data(t, q, inertia) for t, q in recordings.values()]
    pivot = coefficients(
        np.vstack([c[-2] for c in cycles]), np.concatenate([c[-1] for c in cycles])
    )
    print("Pooled viscous, dry, quadratic", pivot)
    for name, (t, q) in recordings.items():
        result = fit(t, q, inertia, pivot)[0]
        print(
            name,
            "held-out peak RMSE (degrees)",
            round(result["held_out_peak_rmse_deg"], 3),
        )
    return pivot


def main():
    from swingup import POLICY, NAMES, episode

    model, limits = dynamics(ROOT / "Cartpole_NEMA.xml")
    saved = load_policy(POLICY, limits)
    weights = [saved["swing"][key] for key in NAMES] + saved["balance"]
    pivot = joint_fit()
    with (ROOT / "pivot-comparison.csv").open("w") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "model",
                "seed",
                "initial_angle_rad",
                "initial_x_m",
                "duration_s",
                "max_angle_deg",
                "peak_x_m",
                "final_hold_s",
                "centered_s",
            ]
        )
        for label, losses in [("baseline", None), ("measured", pivot)]:
            angles = []
            success = 0
            stops = 0
            for i in range(101):
                seed = 12345 if not i else 100000 + i
                start = (
                    (0.0, 0.0)
                    if not i
                    else ((((i - 1) // 5) % 5 - 2) * 0.02, ((i - 1) % 5 - 2) * 0.01)
                )
                r = episode(
                    model, limits, weights, start, horizon=30, seed=seed, pivot=losses
                )
                angle = math.degrees(math.acos(1 - 2 * r.height))
                writer.writerow(
                    [
                        label,
                        seed,
                        *start,
                        r.elapsed,
                        angle,
                        r.peak_cart,
                        r.held,
                        r.centered,
                    ]
                )
                if not i:
                    print(label, "from rest", angle, r.held, r.peak_cart, flush=True)
                    continue
                angles.append(angle)
                success += int(r.held >= 5 and r.centered >= 2)
                stops += int(r.elapsed < 29.99)
            print(
                label,
                success,
                "/100 successes,",
                stops,
                "early stops, min/median/max degrees",
                np.percentile(angles, [0, 50, 100]),
                flush=True,
            )


if __name__ == "__main__":
    main()
