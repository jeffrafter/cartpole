"""Check substrate placement, holes and material collisions in the five shop boards.

Run with the same CadQuery environment as detailed_hardware.py.
"""

import json
from io import BytesIO
from itertools import combinations
from pathlib import Path

import cadquery as cq

root = Path(__file__).resolve().parents[1] / "boundary/hardware"
# Outline, left mounting center, pitch, drill and finish.
BOARDS = {
    "pi-zero-w": (65, 30, 3.5, 58, 23, 2.75, "green solder mask"),
    "pi4-4gb": (85, 56, 3.5, 58, 49, 2.75, "green solder mask"),
    "pi4-8gb": (85, 56, 3.5, 58, 49, 2.75, "green solder mask"),
    "heatbed-mosfet": (60, 50, 3.5, 53, 43, 3.2, "black solder mask"),
    "boost-150w": (65, 36, 3, 59, 30, 3, "red solder mask"),
}


def check(key):
    doc = json.loads((root / (key + ".bdy")).read_text())
    w, d, start, pitch, span, drill, finish = BOARDS[key]
    pieces = []
    for feature in doc["snapshot"]["features"]:
        body = cq.Shape.importBrep(BytesIO(feature["content"].encode()))
        assert body.isValid(), (key, feature["name"])
        for solid in body.Solids():
            pieces.append((feature["name"], solid, solid.BoundingBox()))
    pcb = next(s for mat, s, _ in pieces if mat == finish)
    bb = pcb.BoundingBox()
    for actual, target in zip(
        (bb.xmin, bb.ymin, bb.zmin, bb.xlen, bb.ylen, bb.zlen),
        (-w / 2, -d / 2, 0, w, d, 1.6),
    ):
        assert abs(actual - target) < 0.001, (key, actual, target)
    holes = {
        (round(e.arcCenter().x, 3), round(e.arcCenter().y, 3), round(2 * e.radius(), 3))
        for e in pcb.Edges()
        if e.geomType() == "CIRCLE" and e.IsClosed()
    }
    for x in (start - w / 2, start + pitch - w / 2):
        for y in (-span / 2, span / 2):
            assert (x, y, drill) in holes, (key, x, y, drill)
    if key.startswith("pi"):
        assert len([h for h in holes if h[2] == 1.1]) == 40, key

    for (m, u, a), (n, v, b) in combinations(pieces, 2):
        if (
            min(
                a.xmax - b.xmin,
                b.xmax - a.xmin,
                a.ymax - b.ymin,
                b.ymax - a.ymin,
                a.zmax - b.zmin,
                b.zmax - a.zmin,
            )
            < 0.001
        ):
            continue
        volume = u.intersect(v).Volume()
        assert volume < 0.001, (key, m, n, volume)
    print(key, len(pieces), "solids OK", flush=True)


if __name__ == "__main__":
    for key in BOARDS:
        check(key)
