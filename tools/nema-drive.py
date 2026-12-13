"""Drive-specific solids. Run with CadQuery 2.8, then bun tools/nema-assembly.ts."""

from detailed_hardware import box, disk, ring, hexagon, bevel, feature, root, B, S, P
import json, math, cadquery as cq

out = root / "nema-drive"
out.mkdir(exist_ok=True)
items = []


def part(id, title, mat, obj):
    solids = [(mat, obj)] if mat else obj
    fs = [
        feature(id, i, m, cq.Compound.makeCompound(shape.solids().vals()))
        for i, (m, shape) in enumerate(solids)
    ]
    data = dict(
        format="boundary",
        version=1,
        documentId="document:drive:" + id,
        metadata={"app": "boundary", "canonicalState": "loro"},
        snapshot=dict(
            version=4,
            features=fs,
            parameters=[],
            groups=[],
            assemblyComponents=[],
            assemblyPlacements=[],
            assemblyJoints=[],
        ),
    )
    (out / (id + ".bdy")).write_text(json.dumps(data, indent=2) + "\n")
    items.append(
        dict(
            file=id + ".bdy",
            name=title,
            keywords=["cartpole", "drive"],
            note="Estimated fit · verify against installed hardware",
        )
    )


# Short inserts stay inside the cap's 4.5 mm wall. Nominal interference at the knurl tips.
pts = [
    (
        (2.9 if i % 2 else 2.64) * math.cos(i * math.pi / 18),
        (2.9 if i % 2 else 2.64) * math.sin(i * math.pi / 18),
    )
    for i in range(36)
]
body = bevel(ring(5.2, 4, 4.4), 0.12)
for z in [0.25, 2.45]:
    band = cq.Workplane().polyline(pts).close().extrude(1.65).translate((0, 0, z))
    body = body.union(band.cut(disk(5.1, 5)))
part("short-insert", "M4 short brass insert · 4.4 mm", P, body)


# Bolt origin at the underside of the head, positive Z into the joint.
def screw(d, length, head, h, key):
    return (
        disk(d, length)
        .faces(">Z")
        .chamfer(0.18)
        .union(disk(head, h, -h).faces("<Z").fillet(0.55))
        .cut(hexagon(key, h * 0.62, -h))
    )


part("bracket-bolt", "M4 × 7 bracket screw", B, screw(4, 7, 7, 2.6, 2.5))
part("rail-bolt", "M5 × 9 rail screw", B, screw(5, 9, 9, 2.8, 3))
part("clamp-bolt", "M4 × 12 clamp screw", B, screw(4, 12, 7, 2.7, 2.5))
part(
    "idler-axle",
    "Idler shoulder screw",
    S,
    screw(5, 12.5, 8, 2.2, 3).union(disk(3, 9, 12.5)),
)
part("idler-spacer", "Idler spacer", S, ring(8, 5, 3))
part("idler-nut", "M3 idler lock nut", S, bevel(hexagon(5.5, 3).cut(disk(3, 4)), 0.15))
# Open, smooth 6 mm GT2 belt. Offsetting the two tangent paths produces
# continuous cylindrical bends with no extra belt across the clamp screw.
a, b, c = (85.5, 29.5), (116.5, 60.5), (1019, 45)
left, right = (540, 47.95), (580, 47.95)
r = 7.25


def angle(center, point):
    return math.atan2(point[1] - center[1], point[0] - center[0])


lo = angle(a, left) - math.acos(r / math.dist(a, left))
diagonal = angle(a, b) + math.pi / 2
hi = angle(b, c) + math.pi / 2
end = angle(c, right) + math.acos(r / math.dist(c, right)) - 2 * math.pi


def curve(rad):
    def p(o, t):
        return (o[0] + rad * math.cos(t), o[1] + rad * math.sin(t))

    def offset(o, t):
        return (o[0] + (rad - r) * math.cos(t), o[1] + (rad - r) * math.sin(t))

    return [
        (553, 47.95 - (rad - r)),
        offset(left, lo),
        p(a, lo),
        p(a, (lo + diagonal - 2 * math.pi) / 2),
        p(a, diagonal),
        p(b, diagonal),
        p(b, (diagonal + hi) / 2),
        p(b, hi),
        p(c, hi),
        p(c, (hi + end) / 2),
        p(c, end),
        offset(right, end),
        (567, 47.95 - (rad - r)),
    ]


def path(w, v):
    return (
        w.lineTo(*v[1])
        .lineTo(*v[2])
        .threePointArc(v[3], v[4])
        .lineTo(*v[5])
        .threePointArc(v[6], v[7])
        .lineTo(*v[8])
        .threePointArc(v[9], v[10])
        .lineTo(*v[11])
        .lineTo(*v[12])
    )


outer, inner = curve(r + 0.7), curve(r - 0.7)[::-1]
w = path(cq.Workplane("XZ", origin=(0, -14, 0)).moveTo(*outer[0]), outer)
part(
    "belt-run",
    "GT2 · open belt between clamp jaws",
    "rubber",
    path(w.lineTo(*inner[0]), inner).close().extrude(6),
)
# Switch spacing taken from the printed carrier. Local X runs toward the belt.
case = box(20, 6.5, 10).edges("|Y").fillet(0.6)
for x in [-4.5, 4.5]:
    case = case.cut(cq.Workplane("XZ").center(x, 3).circle(1.25).extrude(8, both=True))
roller = disk(4.5, 4).rotate((0, 0, 0), (1, 0, 0), 90).translate((12, 2, 14))
lever = box(21, 3.6, 0.45, 10, 0.5).rotate((-10, 0, 10), (-10, 1, 10), -10)
contacts = cq.Compound.makeCompound([box(0.5, 3, 4, -4, x).val() for x in [-7, 0, 7]])
part(
    "roller-stop",
    "Roller microswitch · carrier fit",
    None,
    [
        ("black polymer", case.union(roller)),
        (S, lever),
        (P, cq.Workplane().add(contacts)),
    ],
)

# Bench electronics silhouettes and connector rails. No electrical net assignments.
sink = box(8, 8, 1)
for i in [-3, -1, 1, 3]:
    sink = sink.union(box(0.8, 8, 4, 1, i))
part("heat-sink", "StepStick heat sink", "aluminum", sink)
part(
    "capacitor",
    "Electrolytic capacitor",
    None,
    [
        ("black polymer", disk(12, 21).faces(">Z").fillet(0.4)),
        (
            "aluminum",
            disk(10, 0.2, 21).cut(box(8, 0.3, 0.2, 21.1)).cut(box(0.3, 8, 0.2, 21.1)),
        ),
    ],
)


def compound(objects):
    return cq.Workplane().add(cq.Compound.makeCompound([o.val() for o in objects]))


deck = box(55, 165, 9).edges("|Z").fillet(1).cut(box(4, 164, 3, 7))
# Recessed contact rows, represented as dark pads to avoid hundreds of through cuts.
pads = compound(
    [
        box(1.1, 1.1, 0.05, 9, side * col * 2.54, row * 2.54)
        for side in [-1, 1]
        for col in [2, 3, 4, 5, 6, 8, 9]
        for row in range(-31, 32)
        if col < 8 or (abs(row) < 30 and row % 6 != 0)
    ]
)
part(
    "breadboard",
    "Solderless breadboard",
    None,
    [
        ("nylon", deck),
        ("black polymer", pads),
        ("red insulation", compound([box(0.5, 158, 0.08, 9, x) for x in [-25, 18]])),
        ("blue insulation", compound([box(0.5, 158, 0.08, 9, x) for x in [-18, 25]])),
    ],
)
board = box(60, 74, 1.6).edges("|Z").fillet(2)
for x in [-26, 26]:
    for y in [-33, 33]:
        board = board.cut(disk(3, 2, 0, x, y))
blocks = compound([box(8, 60, 9, 1.6, x) for x in [-23, 23]])
pins = compound(
    [disk(2.6, 0.25, 10.6, x, y * 4) for x in [-23, 23] for y in range(-7, 8)]
)
part(
    "esp-breakout",
    "ESP32 terminal breakout",
    None,
    [
        ("green solder mask", board),
        ("green solder mask", blocks),
        (S, pins),
        ("black polymer", compound([box(2.54, 39, 8, 1.6, x) for x in [-12.7, 12.7]])),
    ],
)
# Shaft cap based on the pole cap with a 5 mm pocket facing the encoder.
part(
    "magnet-seat",
    "Shaft cap · magnet pocket",
    "blue insulation",
    bevel(disk(14, 5), 0.22).cut(disk(8.1, 3)).cut(disk(5, 2.05, 3)),
)
(out / "boundary-library.json").write_text(
    json.dumps(
        dict(name="@local/nema-drive", version="1.0.0", components=items), indent=2
    )
    + "\n"
)
