"""Capture a RailMap scan or rebuild the upright table from a saved CSV."""

import argparse
import csv
import math
from pathlib import Path
import time
import numpy as np

POINTS = list(range(-24000, 24001, 6000))
VISITS = POINTS + POINTS[::-1]
COLUMNS = ["width_pulses", "visit", "x_pulses", "elapsed_ms", "rawAngle"]


def empty_capture(path):
    if not path.exists():
        return True
    with path.open("rb") as f:
        return f.read(128) in (
            b"",
            (",".join(COLUMNS) + "\r\n").encode(),
            (",".join(COLUMNS) + "\n").encode(),
        )


def capture(path, port):
    import serial

    if not empty_capture(path):
        raise ValueError("Choose a new CSV filename")
    if not port:
        ports = list(Path("/dev").glob("cu.usb*")) + list(Path("/dev").glob("cu.SLAB*"))
        if len(ports) != 1:
            raise ValueError("Use --port /dev/cu.… to select the ESP32")
        port = str(ports[0])
    with serial.Serial(port, 115200, timeout=0.08, write_timeout=0.25) as board:
        time.sleep(2)
        board.reset_input_buffer()
        board.write(b"?")
        until = time.monotonic() + 4
        while board.readline().strip() != b"RAILMAP1":
            if time.monotonic() > until:
                raise ValueError("No RailMap handshake. Verify sketch and reset board.")
        if (
            input(
                "Cart will home and scan both ways. Clear the rail and pole. Type START to move: "
            )
            != "START"
        ):
            raise ValueError("Cancelled")
        if not empty_capture(path):
            raise ValueError("Choose a new CSV filename")
        with path.open("a", newline="") as out:
            writer = csv.writer(out)
            if out.tell() == 0:
                writer.writerow(COLUMNS)
            width = None
            try:
                board.write(b"G")
                last = 0
                start = time.monotonic()
                while time.monotonic() - start < 260:
                    if time.monotonic() - last > 0.15:
                        board.write(b".")
                        last = time.monotonic()
                    line = board.readline().decode("ascii", errors="replace").strip()
                    if not line:
                        continue
                    fields = line.split(",")
                    if fields[0] == "ERROR":
                        raise ValueError(line)
                    if line == "DONE":
                        return
                    if fields[0] == "WIDTH":
                        width = int(fields[1])
                        print(f"Width {width} pulses")
                    elif fields[0] == "POINT":
                        out.flush()
                        print(
                            f"Point {int(fields[1]) + 1}/18 at {int(fields[2]) / 80:+g} mm",
                            flush=True,
                        )
                    elif fields[0] == "DATA" and width is not None:
                        writer.writerow([width, *fields[1:]])
                    else:
                        print(line)
                raise ValueError("Scan timed out")
            finally:
                board.write(b"!")


def estimate(ms, raw):
    # Remove residual free swing around equilibrium. Use the measured small-angle
    # frequency and allow the amplitude and phase to change slowly.
    if (
        len(ms) < 500
        or ms[0] > 2100
        or ms[-1] < 7850
        or np.any(np.diff(ms) <= 0)
        or max(np.diff(ms)) > 100
    ):
        raise ValueError("Missing samples or invalid timing")
    if min(raw) < 0 or max(raw) > 4095:
        raise ValueError("Invalid AS5600 reading")
    y = np.unwrap(raw * math.tau / 4096) * 4096 / math.tau
    t = (ms - ms.mean()) / 1000
    c = np.cos(t * math.sqrt(17.79))
    s = np.sin(t * math.sqrt(17.79))
    A = np.column_stack((np.ones_like(t), s, c, t * s, t * c))
    coeff = np.linalg.lstsq(A, y, rcond=None)[0]
    rms = float(np.sqrt(np.mean((A @ coeff - y) ** 2)))
    if rms > 2 or np.ptp(y) > 240:
        raise ValueError(f"Excess motion/noise (residual {rms:.2f} counts)")
    return float(coeff[0] % 4096), rms


def table(path):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    if not rows or set(rows[0]) != set(COLUMNS):
        raise ValueError("Expected a RailMap CSV")
    widths = {int(r["width_pulses"]) for r in rows}
    if len(widths) != 1 or not 52000 <= next(iter(widths)) <= 54000:
        raise ValueError("Invalid width")
    groups = [[] for _ in VISITS]
    for row in rows:
        i = int(row["visit"])
        if not 0 <= i < len(groups) or int(row["x_pulses"]) != VISITS[i]:
            raise ValueError("Unexpected position")
        groups[i].append((int(row["elapsed_ms"]), int(row["rawAngle"])))
    visits = []
    for i, group in enumerate(groups):
        if not group:
            raise ValueError(f"Missing visit {i + 1}")
        try:
            visits.append(estimate(*np.array(group).T))
        except ValueError as e:
            raise ValueError(f"Visit {i + 1}: {e}") from e
    result = []
    for i, x in enumerate(POINTS):
        a, ra = visits[i]
        b, rb = visits[-1 - i]
        diff = math.remainder(b - a, 4096)
        down = (a + 0.5 * diff) % 4096
        result.append((x, x / 80, down, (down + 2048) % 4096, diff, max(ra, rb)))
    return result


def analyze(path):
    points = table(path)
    with path.with_suffix(".points.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "x_pulses",
                "x_mm",
                "down_raw",
                "upright_raw",
                "return_minus_out_counts",
                "max_residual_counts",
            ]
        )
        for row in points:
            writer.writerow([round(v, 4) for v in row])
            print(
                f"{row[1]:+5g} mm   down {row[2]:8.2f}   upright {row[3]:8.2f}   repeat difference {row[4]:+.2f}"
            )
    if max(abs(row[4]) for row in points) > 2:
        raise ValueError(
            "Repeat readings differ by over two counts. Review points and repeat. Header not updated."
        )
    raw = (
        np.unwrap(np.array([row[3] for row in points]) * math.tau / 4096)
        * 4096
        / math.tau
    )
    if np.ptp(raw) > 100:
        raise ValueError(
            "Unexpected tilt range. Check pole and magnet. Header not updated."
        )
    values = ", ".join(f"{v:.4f}f" for v in raw)
    path.with_suffix(".h").write_text(f"""#pragma once
#include <math.h>
// Centered 1/16-step pulses, positive right. End values clamp outside ±300 mm.
// Upright inferred from the hanging encoder angle plus half a revolution.
namespace RailMap {{
constexpr float upright[9] = {{{values}}};
inline float uprightRaw(long x) {{
  if (x <= -24000) return upright[0];
  if (x >= 24000) return upright[8];
  int i = (x + 24000) / 6000;
  float fraction = (x + 24000 - 6000*i) / 6000.0f;
  return upright[i] + fraction * (upright[i+1] - upright[i]);
}}
// Current sketch convention for ANGLE_SIGN = -1. Apply exactly once.
inline float errorDeg(long x, int rawAngle) {{
  return remainderf(rawAngle - uprightRaw(x), 4096.0f) * (360.0f / 4096.0f);
}}
}}
""")
    print("Saved", path.with_suffix(".points.csv"), "and", path.with_suffix(".h"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--capture", action="store_true")
    parser.add_argument("--port")
    args = parser.parse_args()
    try:
        if args.csv.suffix.lower() != ".csv":
            parser.error("Use a .csv filename")
        if args.capture:
            capture(args.csv, args.port)
        analyze(args.csv)
    except KeyboardInterrupt:
        parser.exit(1, "Scan interrupted\n")
    except (ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
