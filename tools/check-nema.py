"""Compare projected fastener and bore centers in the assembled NEMA drive (mm)."""

import json, math, os

d = json.load(open("boundary/Cartpole.bdy"))["snapshot"]


def transform(c, v):
    p = next(
        b["placement"] for b in d["assemblyPlacements"] if b["componentId"] == c["id"]
    )
    x, y, z, w = p["rotation"]
    a, b, e = v
    return [
        t + q
        for t, q in zip(
            p["translation"],
            [
                (1 - 2 * y * y - 2 * z * z) * a
                + 2 * (x * y - z * w) * b
                + 2 * (x * z + y * w) * e,
                2 * (x * y + z * w) * a
                + (1 - 2 * x * x - 2 * z * z) * b
                + 2 * (y * z - x * w) * e,
                2 * (x * z - y * w) * a
                + 2 * (y * z + x * w) * b
                + (1 - 2 * x * x - 2 * y * y) * e,
            ],
        )
    ]


def points(name, *vs):
    return [
        transform(c, v)
        for c in d["assemblyComponents"]
        if name in c["name"]
        for v in (vs or [(0, 0, 0)])
    ]


def match(a, b, dim=2, *, along_y=False):
    if along_y:
        a, b = ([(x, z) for x, y, z in group] for group in (a, b))
    assert a and len(a) == len(b), (a, b)
    dist = max(min(math.dist(p[:dim], q[:dim]) for q in b) for p in a)
    assert dist < 0.05, dist
    print(len(a), "pairs, max offset", round(dist, 3))


match(points("foot screw"), points("foot insert"))
match(
    points("foot insert"),
    points("mounting plate", *[(-15, y, z) for y in [-10, 10] for z in [939, 969]]),
)
match(points("slot nut"), points("rail screw"))
match(
    points("slot nut"),
    points("mounting plate", *[(-15, y, z) for y in [-10, 10] for z in [921]])
    + points("stop carrier", (8, -10, 30), (8, 10, 30)),
)
match(points("clamp insert"), points("Cart Base", (0, 4.5, 45)))
match(points("lower clamp"), points("upper clamp"))
match(points("lower clamp"), points("center screw"))
match(
    points("foot insert"),
    points("NEMA 17 bracket", *[(x, -30, z) for x in [-15, 15] for z in [-10, -30]]),
)
assert all(os.path.isfile(f["linkedPartPath"]) for f in d["features"] if "linkedPartPath" in f)

match(points("roller switch", (-4.5, 0, 3), (4.5, 0, 3)), points("switch screw"))
match(
    points("GT2 · return idler"),
    points("Return · NEMA 17 bracket", (-15.5, -15.5, 15.5), (15.5, 15.5, 15.5)),
    3,
)
match(points("Pole clamp", (0.075, 7, 7)), [(560, -169.8, 0)], 3)
assert not points("Pole cap")
match(
    points("Carbon tube", (0, 0, 600)),
    points("Bored pole weight holder", (0, -21.05, -32)),
    3,
)

match(
    points("Bearing block · threaded insert"),
    points("Bearing block · M4 bolt"),
    along_y=True,
)
match(
    points("Rear plate · threaded insert"), points("Gantry · rear bolt"), along_y=True
)
match(
    points(
        "AS5600 · pivot encoder", *[(x, y, 0) for x in [-7.5, 7.5] for y in [-7.5, 7.5]]
    ),
    points("Encoder · post screw"),
    along_y=True,
)
match(points("Pivot shaft"), points("AS5600 · press-fit magnet"), 3)
match(points("Pivot · magnet cap", (0, 0, 3)), points("Pivot shaft"), 3)
# Compare physical weight centers (including adhesive) with the five outward pocket centers.
match(
    points("Bored pole weight holder", *((0, -33.6, z) for z in (-12, -6, 0, 6, 12))),
    points("Ballast", (0, 0, 1.625)),
    3,
)

match(
    points("black anodized 2040", (0, 0, 0), (0, 0, 1000)),
    [(60, 14, 0), (1060, 14, 0)],
    3,
)
match(points("Inner lock collar", (0, 0, 7)), points("Pivot · magnet cap"), 3)
match(points("Outer lock collar", (0, 0, 7)), [(560, -71.5, 0)], 3)
