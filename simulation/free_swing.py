"""Capture AS5600 data and estimate fixed-cart pivot losses from turning points."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import time

ROOT = Path(__file__).resolve().parent


def capture(path, port, seconds):
    import serial

    if not port:
        ports = list(Path("/dev").glob("cu.usb*")) + list(Path("/dev").glob("cu.SLAB*"))
        if len(ports) != 1:
            raise ValueError("Connect the board or specify --port /dev/cu.…")
        port = str(ports[0])
    with serial.Serial(port, 115200, timeout=0.25) as device:
        start = time.monotonic()
        while True:
            line = device.readline().strip()
            if re.fullmatch(rb"\d+,\d+", line):
                break
            if time.monotonic() - start > 10:
                raise ValueError(
                    "No timestamped samples. Check FreeSwing, port and AS5600."
                )
        with path.open("x") as out:
            out.write("time_us,rawAngle\n")
            print("Recording. Release the pole from horizontal now.", flush=True)
            start = time.monotonic()
            count = 0
            while time.monotonic() - start < seconds:
                if re.fullmatch(rb"\d+,\d+", line):
                    out.write(line.decode() + "\n")
                    count += 1
                line = device.readline().strip()
            print(f"Saved {count} samples to {path}")


def read(path):
    import numpy as np

    with path.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if len(rows) < 200 or not {"time_us", "rawAngle"} <= rows[0].keys():
        raise ValueError("Expected timestamped time_us,rawAngle CSV")
    t = np.array([int(r["time_us"]) for r in rows], dtype=float)
    raw = np.array([int(r["rawAngle"]) for r in rows])
    delta = np.diff(t)
    delta[delta < -(2**31)] += 2**32
    if np.any(delta <= 0) or max(delta) > 50000 or np.median(delta) > 15000:
        raise ValueError("Bad timing or gaps over 50 ms. Re-record at 200 Hz.")
    if raw.min() < 0 or raw.max() > 4095:
        raise ValueError("Expected 12-bit encoder counts")
    t = np.r_[0.0, delta.cumsum() * 1e-6]
    return t, np.unwrap(raw * math.tau / 4096)


def turns(t, q):
    import numpy as np

    # Smooth only to find extrema. Refit each peak on the original timestamps.
    grid = np.arange(0, t[-1], 0.005)
    y = np.convolve(np.interp(grid, t, q), np.ones(21) / 21, "valid")
    times = grid[10:-10]
    peaks = []
    for i in np.where(np.diff(np.sign(np.diff(y))) != 0)[0] + 1:
        if i < 50 or i >= len(y) - 50:
            continue
        window = y[i - 50 : i + 51]
        if y[i] != max(window) and y[i] != min(window):
            continue
        if min(abs(y[i] - window[0]), abs(y[i] - window[-1])) < 0.013:
            continue
        if peaks and times[i] - peaks[-1][0] < 0.35:
            continue
        dt = t - times[i]
        use = abs(dt) < 0.075
        a, b, c = np.polyfit(dt[use], q[use], 2)
        if abs(a) < 0.05 or abs(b / (2 * a)) > 0.05:
            continue
        peaks.append((times[i] - b / (2 * a), c - b * b / (4 * a)))
    if len(peaks) < 12:
        raise ValueError(
            "Need at least six full swings. Record longer from near horizontal."
        )
    return np.array(peaks).T


def cycle_data(t, q, inertia):
    import numpy as np

    pt, p = turns(t, q)
    # Skip initial handling until consecutive peaks alternate across equilibrium.
    # Use the late swings for a provisional center only.
    center = np.median((p[-12:-1] + p[-11:]) / 2)
    start = 0
    while start + 1 < len(pt) and (
        (p[start] - center) * (p[start + 1] - center) >= 0
        or pt[start + 1] - pt[start] > 2.8
    ):
        start += 1
    pt, p = pt[start:], p[start:]
    if len(pt) < 12:
        raise ValueError("Too few alternating peaks after release")
    # Opposing peaks bracket the equilibrium. Interpolate away slow amplitude decay.
    train = p[: int(0.7 * len(pt))]
    zero = np.median((train[1:-1] + (train[:-2] + train[2:]) / 2) / 2)
    amp = abs(p - zero)
    if (
        max(amp) >= math.pi
        or np.any(np.diff(pt) > 2.8)
        or np.any((p[:-1] - zero) * (p[1:] - zero) >= 0)
    ):
        raise ValueError("Irregular turning points. Use one uninterrupted free swing.")
    if amp[-1] > 0.95 * amp[0] or np.max(np.diff(amp)) > 0.025:
        raise ValueError("Insufficient decay or external disturbance. Record longer.")
    split = int(0.7 * len(pt))
    # Nonlinear pendulum half period = pi / (sqrt(k) * AGM(1,cos(A/2))).
    mean = (amp[1:] + amp[:-1]) / 2
    u, v = np.ones_like(mean), np.cos(mean / 2)
    for _ in range(6):
        u, v = (u + v) / 2, np.sqrt(u * v)
    k = float(np.median((math.pi / (np.diff(pt)[: split - 1] * u[: split - 1])) ** 2))
    # Energy at a turning point is I*k*(1-cos(A)). Integrate omega² and
    # absolute travel between peaks to separate viscous and Coulomb losses.
    grid = np.arange(0, t[-1], 0.005)
    smooth = np.convolve(np.interp(grid, t, q), np.ones(9) / 9, "valid")
    velocity = np.gradient(smooth, 0.005)
    integral = np.interp(pt, grid[4:-4], np.cumsum(velocity**2) * 0.005)
    cubic = np.interp(pt, grid[4:-4], np.cumsum(abs(velocity) ** 3) * 0.005)
    X = np.column_stack((np.diff(integral), amp[1:] + amp[:-1], np.diff(cubic)))
    loss = inertia * k * np.diff(np.cos(amp))
    # Use full cycles to reduce bias from alternating encoder offsets.
    A = X[: split - 2] + X[1 : split - 1]
    b = loss[: split - 2] + loss[1 : split - 1]
    return pt, amp, split, k, A, b


def coefficients(A, b):
    import numpy as np

    # Enumerate nonnegative least-squares solutions on the three active terms.
    choices = []
    for mask in range(8):
        active = [i for i in range(3) if mask & (1 << i)]
        c = np.zeros(3)
        if active:
            c[active] = np.linalg.lstsq(A[:, active], b, rcond=None)[0]
        if np.all(c >= 0):
            choices.append(c)
    return min(choices, key=lambda c: np.linalg.norm(A @ c - b))


def fit(t, q, inertia, shared=None):
    import numpy as np

    pt, amp, split, k, A, b = cycle_data(t, q, inertia)
    visc, dry, drag = coefficients(A, b) if shared is None else shared
    # Forward prediction from the first peak. No later measurements feed back.
    pred = [amp[0]]
    for _ in pt[1:]:
        angle = pred[-1]
        rate = 0.0
        for step in range(3000):
            rate += 0.001 * (
                -k * math.sin(angle) + (dry - visc * rate + drag * rate**2) / inertia
            )
            if rate >= 0:
                break
            angle += 0.001 * rate
        pred.append(max(0.0, -angle))
    errors = np.degrees(np.array(pred)[split:] - amp[split:])
    report = dict(
        inertia_kg_m2=inertia,
        gravity_scale_s2=k,
        viscous_Nm_s_rad=float(visc),
        coulomb_Nm=float(dry),
        quadratic_Nm_s2_rad2=float(drag),
        first_peak_s=float(pt[0]),
        first_peak_deg=float(np.degrees(amp[0])),
        turns=len(pt),
        fit_turns=split,
        held_out_peak_rmse_deg=float(np.sqrt(np.mean(errors**2))),
    )
    if amp[split - 1] > 0.75 * amp[0] or report["held_out_peak_rmse_deg"] > 3:
        report["warning"] = (
            "Weak separation or poor prediction. Repeat with more decay before using the coefficients."
        )
    return report, pt, np.degrees(amp), np.degrees(pred)


def analyze(path):
    import mujoco as mj
    import numpy as np
    from train import dynamics

    model, _ = dynamics(ROOT / "Cartpole_NEMA.xml")
    d = mj.MjData(model)
    mj.mj_forward(model, d)
    col = np.zeros(2)
    mj.mj_mulM(model, d, col, np.array([0.0, 1.0]))
    report, t, a, p = fit(*read(path), float(col[1]))
    out = path.with_suffix(".fit.json")
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(out.read_text())

    def line(y, color):
        pts = " ".join(
            f"{50 + 700 * x / t[-1]:.1f},{330 - 270 * z / max(a):.1f}"
            for x, z in zip(t, y)
        )
        return (
            f'<polyline points="{pts}" stroke="{color}" fill="none" stroke-width="2"/>'
        )

    boundary = 50 + 700 * t[report["fit_turns"]] / t[-1]
    path.with_suffix(
        ".svg"
    ).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="390">
<rect width="100%" height="100%" fill="white"/><rect x="{boundary}" y="50" width="{750 - boundary}" height="280" fill="#eef2f5"/>
<g font-family="sans-serif" font-size="15"><text x="50" y="28" fill="#145190">Measured peaks</text><text x="230" y="28" fill="#c44b17">Predicted peaks</text><text x="{boundary}" y="45">Held out</text>
<path d="M50 50V330H750" stroke="#667" fill="none"/><text x="5" y="65">{max(a):.0f}°</text><text x="15" y="330">0°</text><text x="50" y="355">0 s</text><text x="700" y="355">{t[-1]:.1f} s</text>
{line(a, "#145190")}{line(p, "#c44b17")}</g></svg>''')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--capture", action="store_true")
    parser.add_argument("--port")
    parser.add_argument("--seconds", type=int, default=60)
    args = parser.parse_args()
    try:
        if args.capture:
            if args.csv.exists():
                parser.error("Choose a new recording filename")
            capture(args.csv, args.port, args.seconds)
        else:
            analyze(args.csv)
    except (ValueError, OSError) as e:
        parser.error(str(e))
