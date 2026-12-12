"""Generate self-contained Boundary B-reps by material. Dimensions in mm.
Run with uv run --python 3.12 --with cadquery==2.8.0 tools/detailed_hardware.py
All unspecified dimensions and finishes are illustrative, not toleranced drawings.
"""

from pathlib import Path
from collections import defaultdict
from io import BytesIO
import json, math, sys
import cadquery as cq

root = Path(__file__).resolve().parents[1] / "boundary"
out = root / "hardware"
library = json.loads((out / "boundary-library.json").read_text())
palette = {
    "steel": "a2afbf",
    "stainless steel": "c1ccd6",
    "black oxide steel": "414853",
    "brass": "eab24d",
    "aluminum": "c7cdd3",
    "black anodized aluminum": "303643",
    "rubber": "232730",
    "carbon fiber": "343942",
    "nylon": "ebe9da",
    "black polymer": "272933",
    "gold plated contact": "efc260",
    "copper": "cf7541",
    "red solder mask": "c82b35",
    "purple solder mask": "713995",
    "green solder mask": "178164",
    "blue solder mask": "2079bb",
    "solder": "d3d7de",
    "ceramic": "c8a67f",
    "orange lever": "ff751e",
    "polycarbonate": "ccdce3",
    "yellow nylon": "ffba16",
    "red insulation": "dc3440",
    "blue insulation": "2273d9",
    "tan polymer": "c39d70",
    "zinc": "a5aab1",
    "black PLA": "34363a",
    "black ABS": "222632",
    "gradient PLA": "b168cb",
    "PET": "454959",
    "polyolefin": "323841",
    "silicone": "ce2938",
}
S, A, B, K, P, W, G = (
    "steel",
    "aluminum",
    "black oxide steel",
    "black polymer",
    "brass",
    "nylon",
    "gold plated contact",
)


def box(x, y, z, h=0, u=0, v=0):
    return (
        cq.Workplane().box(x, y, z, centered=(True, True, False)).translate((u, v, h))
    )


def disk(d, z, h=0, u=0, v=0):
    return cq.Workplane().center(u, v).circle(d / 2).extrude(z).translate((0, 0, h))


def ring(d, b, z, h=0):
    return cq.Workplane().circle(d / 2).circle(b / 2).extrude(z).translate((0, 0, h))


def hexagon(w, z, h=0):
    return (
        cq.Workplane().polygon(6, 2 * w / math.sqrt(3)).extrude(z).translate((0, 0, h))
    )


def bevel(body, r):
    return body.edges("not |Z").chamfer(r)


def add(mat, *objects):
    for obj in objects:
        bodies[mat].extend(obj.solids().vals())


def spin(obj, i, n):
    return obj.rotate((0, 0, 0), (0, 0, 1), 360 * i / n)


def rows(n, p):
    return [(i - (n - 1) / 2) * p for i in range(n)]


def motor():
    for z, h, w, cut, mat in [(0, 8, 42, 4, B), (8, 22, 41.6, 5, B), (30, 8, 42, 4, A)]:
        block = box(w, w, h, z).edges("|Z").chamfer(cut)
        block = bevel(block, 0.35)
        if z == 30:
            for x in [-15.5, 15.5]:
                for y in [-15.5, 15.5]:
                    block = block.cut(disk(3, 6, 33, x, y)).cut(
                        disk(3.55, 0.45, 37.6, x, y)
                    )
            block = block.cut(disk(10, 5, 34))
        if z == 0:
            block = block.cut(disk(9, 2, -0.2))
            for x in [-15.5, 15.5]:
                for y in [-15.5, 15.5]:
                    block = block.cut(disk(5, 2, -0.1, x, y))
                    add(S, disk(4.6, 1.6, 0.3, x, y).cut(box(3, 0.7, 0.6, 0.2, x, y)))
        add(mat, block)
    add(B, bevel(ring(22, 10, 2, 38), 0.22))
    add(
        S,
        ring(9.9, 5, 2, 34),
        disk(5, 24, 36).faces(">Z").chamfer(0.32).cut(box(6, 2, 17, 44, 0, -3)),
    )
    add(W, box(16, 5, 6, 1, 0, 23.5).cut(box(14, 5, 4, 2, 0, 24.3)))
    for x in rows(6, 2):
        add(G, box(0.55, 4, 0.55, 3.7, x, 23.8))


def insert(key):
    d = float(key.split("-m")[1].split("-")[0])
    od, h = (
        (6.3, 8.1)
        if key.startswith("ruthex")
        else {
            2: (3.5, 4),
            2.5: (4, 5),
            3: (4.6, 5),
            4: (6, 6),
            5: (7, 8),
            6: (8.5, 10),
        }[d]
    )
    core = (od + d) / 2
    solid = bevel(ring(core, d, h), 0.08)
    for f, twist in [(0.09, 18), (0.55, -18)]:
        pts = []
        for i in range(36):
            r = od / 2 if i % 2 else core / 2 + 0.08
            a = i * math.pi / 18
            pts.append((r * math.cos(a), r * math.sin(a)))
        band = (
            cq.Workplane()
            .polyline(pts)
            .close()
            .twistExtrude(h * 0.37, twist)
            .translate((0, 0, h * f))
        )
        solid = solid.union(band.cut(disk(core - 0.1, h + 1)))
    add(P, solid)


def fastener(key):
    d, l = (
        map(float, key.split("-m")[1].split("x"))
        if "x" in key
        else (float(key.lower().split("-m")[1]), 10)
    )
    if key.startswith("nut"):
        w, h = {2.5: (5, 2), 3: (5.5, 2.4), 4: (7, 3.2), 5: (8, 4)}[d]
        add(S, bevel(hexagon(w, h).cut(disk(d, h + 1)), 0.16))
    elif key.startswith("washer"):
        add(S, bevel(ring(2 * d, d + 0.4, 1), 0.09))
    elif key.startswith("flat"):
        head = cq.Solid.makeCone(2, 4, 2, (0, 0, l - 2))
        body = disk(4, l - 2).union(head)
        for w, t in [(4, 1), (1, 4)]:
            body = body.cut(box(w, t, 1.4, l - 1))
        add(S, body.faces("<Z").chamfer(0.2))
    elif key.startswith("tap"):
        body = (
            disk(d, 8, 2)
            .union(cq.Solid.makeCone(0.1, d / 2, 2))
            .union(disk(2 * d, 1.6, 10).faces(">Z").fillet(0.8))
        )
        for w, t in [(3, 0.7), (0.7, 3)]:
            body = body.cut(box(w, t, 1, 10.8))
        add(B, body)
    else:
        head = bevel(disk({2.5: 4.5, 3: 5.5, 4: 7, 5: 8.5}[d], d, l), 0.18)
        drive = hexagon({2.5: 2, 3: 2.5, 4: 3, 5: 4}[d], d, l + d * 0.43)
        add(B, head.cut(drive).union(disk(d, l).faces("<Z").chamfer(0.23)))


def bracket(key):
    big = key == "nema23-l"
    w, p, b = (66, 47.14, 39) if big else (50, 31, 22.5)
    base = box(w, w, 3).edges("|Z").fillet(2).cut(disk(b, 4))
    for x in rows(2, p):
        for y in rows(2, p):
            base = base.cut(disk(5 if big else 3.5, 4, 0, x, y))
    wall = box(w, 3, w - 8, 3, 0, 1.5 - w / 2).edges("|Y and >Z").fillet(3)
    for x in rows(2, p):
        slot = (
            cq.Workplane("XZ").center(x, w * 0.45).slot2D(w * 0.5, 5.5, 90).extrude(w)
        )
        wall = wall.cut(slot)
    for x in [-w / 2 + 2, w / 2 - 4]:
        wall = wall.union(
            cq.Workplane("YZ")
            .polyline([(3 - w / 2, 3), (-4, 3), (3 - w / 2, w * 0.52)])
            .close()
            .extrude(2)
            .translate((x, 0, 0))
        )
    add(B, base.union(wall))


def board(key):
    esp = key == "unit-b08d5zd528"
    enc = key == "unit-b0cm3c8kft"
    drv = key == "unit-b0b3884kgs"
    w, l, n, pitch = (
        (28, 52, 15, 25.4)
        if esp
        else (23, 23, 4, 17.78)
        if enc
        else (15.24, 20.32, 8, 12.7)
    )
    pcb = box(w, l, 1.6).edges("|Z").fillet(0.5)
    for x in rows(2, pitch):
        for y in rows(n, 2.54):
            pcb = pcb.cut(disk(1.05, 2, 0, x, y))
            add("solder", ring(1.8, 1, 0.22, 1.6).translate((x, y, 0)))
            add(G, box(0.65, 0.65, 10, -7.5, x, y).faces("<Z").chamfer(0.13))
            add(
                K,
                box(2.35, 2.5, 2, -2, x, y)
                .edges("|Z")
                .chamfer(0.28)
                .cut(box(0.67, 0.67, 2, -2, x, y)),
            )
    add(K, box(5, 7 if drv else 5, 1, 1.62).edges("|Z").fillet(0.22))
    if esp:
        add(
            S,
            box(16, 17, 2.4, 1.6, 0, 13).edges("|Z").fillet(1),
            box(8, 6, 3, 1.6, 0, -24).cut(box(6, 5, 2, 2, 0, -25)),
        )
        for x in [-8, 8]:
            add(K, box(4, 5, 2, 1.6, x, -21))
    if enc:
        for x in rows(2, 17):
            for y in rows(2, 16):
                pcb = pcb.cut(disk(3, 2, 0, x, y))
    add(
        K
        if esp
        else "green solder mask"
        if enc
        else "purple solder mask"
        if drv
        else "red solder mask",
        pcb,
    )
    for sign in [-1, 1]:
        for y in rows(8, 0.58):
            add("solder", box(0.75, 0.31, 0.25, 1.6, sign * 2.9, y))
        for y in rows(5, 1.75):
            add("ceramic", box(0.86, 1.1, 0.6, 1.6, sign * 4.3, y))
            for t in [-0.64, 0.64]:
                add("solder", box(0.9, 0.18, 0.63, 1.6, sign * 4.3, y + t))
    if not esp and not enc:
        add(S, disk(3, 1.3, 1.6, -2, 7).cut(box(2, 0.55, 0.55, 2.5, -2, 7)))
        for x in [-2.2, 1.2]:
            add("ceramic", box(2.7, 1.8, 1.2, 1.6, x, -7))
        for y in [-8.7, -5, 5, 8.7]:
            add("solder", box(1.7, 0.28, 0.05, 1.6, 3.7, y))


def seekliny(k):
    # Packing-list photos establish shape and counts only. Nominal slot hardware.
    if k == "rail-angle":
        body = box(18, 20, 3).union(box(18, 3, 17, 3, 0, 8.5))
        for x in (-9, 7):
            web = (
                cq.Workplane("YZ")
                .polyline([(-10, 3), (7, 3), (7, 20)])
                .close()
                .extrude(2)
            )
            body = body.union(web.translate((x, 0, 0)))
        side = (
            cq.Workplane("XZ").center(0, 11).slot2D(8, 5.6, 90).extrude(12, both=True)
        )
        base = cq.Workplane().center(0, -1).slot2D(8, 5.6, 90).extrude(4)
        add("black anodized aluminum", body.cut(base).cut(side))
    elif k == "rail-inside":
        body = box(6, 27, 5).union(box(6, 5, 22, 5, 0, 11))
        side = cq.Workplane("XZ").center(0, 17).circle(2.1).extrude(16, both=True)
        add(B, body.edges("|X").fillet(0.45).cut(disk(4.2, 6, 0, 0, -4)).cut(side))
    elif k == "rail-button-screw":
        cap = disk(9.5, 2.8, 8).faces(">Z").fillet(2.2)
        add(B, disk(5, 8).faces("<Z").chamfer(0.35).union(cap).cut(hexagon(3, 3, 9)))
    elif k == "rail-set-screw":
        add(B, bevel(disk(5, 5), 0.35).cut(hexagon(2.5, 3, 2.6)).cut(disk(3, 0.5)))
    elif k == "rail-key":
        path = (
            cq.Workplane("YZ")
            .moveTo(-20, 0)
            .lineTo(-4, 0)
            .radiusArc((0, 4), -4)
            .lineTo(0, 55)
        )
        add(
            B,
            cq.Workplane("XZ", origin=(0, -20, 0))
            .polygon(6, 3 * 2 / math.sqrt(3))
            .sweep(path),
        )
    elif k == "rail-t-nut":
        add(
            "zinc",
            box(10, 10, 3)
            .edges("|Y and <Z")
            .chamfer(1.5)
            .union(box(5.8, 10, 1.4, 3))
            .cut(disk(5, 5)),
        )
    else:
        raise ValueError(k)


def qwork():
    # Listing dimension drawing, wheel side up. Bore depths and spacing along
    # the rail are estimated from the underside photo.
    plate = box(50, 50, 6).edges("|Z").fillet(3)
    for x, y in [(0, 0), (0, 10), (0, -10), (10, 0), (-10, 0)]:
        plate = plate.cut(disk(4.5, 7, 0, x, y)).cut(disk(5, 0.5, 5.5, x, y))
    for side in [-1, 1]:
        slot = cq.Workplane().center(0, side * 21.5).slot2D(8.5, 2.5).extrude(7)
        plate = plate.cut(slot).cut(box(6, 5, 2, 0, 0, side * 23.5))
    for x in [-15, 15]:
        for y in [-15, 15]:
            plate = plate.cut(disk(5.2, 7, 0, x, y)).cut(
                disk(11.8 if x < 0 else 10, 2.8, 0, x, y)
            )

            def at(shape):
                return shape.translate((x, y, 0))

            spacer = hexagon(9, 6) if x < 0 else disk(10, 6)
            add(A, at(spacer.cut(disk(5, 7)).translate((0, 0, 6))))
            head = bevel(disk(8, 2.5, 0.3), 0.18).cut(hexagon(3, 1.9))
            add(B, at(head.union(disk(5, 23.7, 2.8).faces(">Z").chamfer(0.28))))
            add(K, at(bevel(disk(15, 8, 12.5), 1.6).cut(disk(10, 9, 12))))
            add(P, at(ring(8, 5, 0.5, 12)))
            add(
                S,
                at(ring(10, 5, 8, 12.5)),
                at(ring(9, 5, 0.7, 20.5)),
                at(bevel(hexagon(8, 3.5, 21.2).cut(disk(5, 4, 21)), 0.32)),
                at(ring(7.6, 5.9, 1, 24.7)),
            )
            add("blue insulation", at(ring(5.9, 5, 0.8, 24.7)))
    add("black anodized aluminum", plate)


def generate(k):
    if k == "17hs4401":
        motor()
    elif k.startswith(("ruthex", "ktehloy")):
        insert(k)
    elif k.startswith(("nut-", "washer-", "flat-", "socket-", "tap-", "mount-")):
        fastener(k)
    elif k in ["nema17-l", "nema23-l", "ender-mount"]:
        bracket(k)
    elif k in [
        "unit-b07bnd65c8",
        "unit-b0b3884kgs",
        "unit-b08d5zd528",
        "unit-b0cm3c8kft",
    ]:
        board(k)
    elif k in ["pivot-shaft", "short-rod", "pole-tube"]:
        add(
            S if k == "pivot-shaft" else "carbon fiber",
            bevel(
                ring(8, 6, 600)
                if k == "pole-tube"
                else disk(8, 150 if k == "pivot-shaft" else 300),
                0.18,
            ),
        )
    elif k == "rail-2040":
        add(
            "black anodized aluminum",
            cq.importers.importStep(
                str(root.parent / "step/V-Slot 20x40x1000 Linear Rail.step")
            ),
        )
    elif k.startswith("rail-"):
        seekliny(k)
    elif k == "t-nut-m5":
        add(
            "zinc",
            box(10, 6, 2).edges("|Z").chamfer(1).union(box(6, 6, 2, 2)).cut(disk(5, 5)),
        )
    elif k == "608-2rs":
        add(S, bevel(ring(22, 18, 7), 0.28), bevel(ring(12, 8, 7), 0.28))
        for z in [0.45, 5.95]:
            add("rubber", bevel(ring(18, 12, 0.6, z), 0.09))
        for i in range(10):
            add(S, spin(cq.Workplane().sphere(1.49).translate((7.5, 0, 3.5)), i, 10))
    else:
        accessories(k)


def feature(k, i, mat, body):
    buf = BytesIO()
    assert body.isValid() and body.Volume() > 0, (k, mat)
    body.exportBrep(buf)
    col = dict(id="color", name=mat, rgb=[v / 255 for v in bytes.fromhex(palette[mat])])
    metadata = dict(
        header=dict(schemaIdentifiers=[]),
        colors=[col],
        appearances=[dict(id="finish", name=mat, styleIds=[], color=col)],
        styleNames=[mat],
        uncertainties=[],
        definitions=[],
    )
    return dict(
        type="imported_step",
        id=f"feature:{k}-{i}",
        name=mat,
        sourcePath=None,
        contentFormat="brep",
        content=buf.getvalue().decode(),
        stepMetadata=metadata,
    )


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def build():
    global bodies
    for rec in library["components"]:
        k = rec["id"]
        if len(sys.argv) > 1 and k not in sys.argv[1:]:
            continue
        bodies = defaultdict(list)
        generate(k)
        fs = [
            feature(k, i, m, cq.Compound.makeCompound(shapes))
            for i, (m, shapes) in enumerate(bodies.items())
        ]
        assert fs, k
        rec["file"] = k + ".bdy"
        rec["note"] = (
            "Illustrative dimensions · verify before fabrication · " + ", ".join(bodies)
        )
        if k == "unit-b0bghm898b":
            rec["note"] = (
                "50 × 50 × 6 mm plate · Ø15 mm wheels · 26.5 mm overall · verify hole and spacer details"
            )
        if k.startswith("rail-") and k != "rail-2040":
            rec["note"] = "Photo-based estimate · verify size and fit · " + ", ".join(
                bodies
            )
        snap = dict(
            version=4,
            features=fs,
            parameters=[],
            groups=[],
            assemblyComponents=[],
            assemblyPlacements=[],
            assemblyJoints=[],
        )
        write(
            out / rec["file"],
            dict(
                format="boundary",
                version=1,
                documentId="document:hardware:" + k,
                savedAt="2026-12-12T00:00:00Z",
                metadata={"app": "boundary", "canonicalState": "loro"},
                snapshot=snap,
            ),
        )
        print(k, len(fs), flush=True)
    write(out / "boundary-library.json", library)


def accessories(k):
    if k.startswith("gt2-"):
        if k in ["gt2-idler", "gt2-pulley"]:
            for z in [0, 8.5]:
                add(A, bevel(ring(16, 5, 1, z), 0.12))
            add(A, ring(11, 5, 7.5, 1))
            for i in range(20):
                add(A, spin(box(1, 1, 7.5, 1, 5.94).edges("|Z").fillet(0.18), i, 20))
            if k == "gt2-pulley":
                hub = ring(16, 5, 6, 9.5)
                for i in range(2):
                    hub = hub.cut(
                        spin(
                            cq.Workplane("XZ").center(0, 12.5).circle(1.6).extrude(10),
                            i,
                            4,
                        )
                    )
                add(A, hub)
        elif k == "gt2-belt":
            add("rubber", box(60, 6, 0.85))
            for x in rows(30, 2):
                add(
                    "rubber", box(1.1, 6, 0.75, 0.85, x).edges("|Y and >Z").fillet(0.34)
                )
        elif k == "gt2-spring":
            add(S, ring(9, 6, 2).cut(box(5, 6, 3, 0, 0, -4)))
            for x in [-3.7, 3.7]:
                add(S, box(1.4, 8, 2, 0, x, -4), box(4, 1.5, 2, 0, 1.27 * x, -8))
        else:
            plate = box(28, 10, 3).edges("|Z").fillet(1)
            for x in [-10, 10]:
                plate = plate.cut(disk(3.4, 4, 0, x))
            add(A, plate)
            for x in rows(7, 2):
                add(A, box(1, 8, 1, 3, x))
    elif k.startswith("wago"):
        n = 1 if k.endswith("2401") else int(k[-1])
        l = 34 if n == 1 else 18
        block = box(n * 5.6 + 1, l, 7).edges("|Z").fillet(1)
        for x in rows(n, 5.6):
            block = block.cut(
                cq.Workplane("XZ").center(x, 3.5).circle(1.8).extrude(l, both=True)
            )
            add("steel", box(3, l - 2, 0.45, 2.55, x))
            for y in [-8, 8] if n == 1 else [0]:
                add("orange lever", box(4.9, 14, 1.9, 7, x, y).edges("|X").fillet(0.7))
                for j in range(3):
                    add("orange lever", box(4, 0.4, 0.24, 8.9, x, y - 4 + j))
        add("polycarbonate", block)
    elif k.startswith("terminal"):
        n = int(k[-1])
        body = box(n * 5, 8, 10).edges("|X and >Z").chamfer(0.8)
        for x in rows(n, 5):
            body = body.cut(disk(4, 4, 7, x)).cut(box(4, 6, 4, 1, x, -2))
            add(
                P,
                box(3.7, 4, 3.8, 1.1, x, -1.6).cut(box(3, 6, 3, 1.5, x, -1.6)),
                box(0.85, 0.85, 4, -4, x),
            )
            add(S, disk(3.7, 2.4, 7, x).cut(box(4, 0.8, 0.9, 8.7, x)))
        add("blue insulation", body)
    elif k.endswith(("-male", "-female")):
        header = k.startswith("header")
        xt = k.startswith("B089")
        mr = k.startswith("B074")
        female = k.endswith("female")
        n, p, h = (
            (40, 2.54, 8 if female else 2.5)
            if header
            else (2, 10, 19)
            if xt
            else (3, 3.5, 10)
            if mr
            else (2, 2, 6)
        )
        d = p * (0.65 if xt else 0.55)
        body = (
            box(n * p + 0.1, p * 1.35 if not header else p, h)
            .edges("|Z")
            .chamfer(p * 0.15)
        )
        for x in rows(n, p):
            if header:
                body = body.cut(box(0.95, 0.95, h + 1, 0, x))
                add(
                    G,
                    box(0.64, 0.64, 5 if female else 12, -3, x)
                    .faces(">Z")
                    .chamfer(0.14),
                )
            else:
                body = body.cut(disk(d, h + 1, 0, x))
                add(
                    G,
                    ring(d, d * 0.66, h * 0.95, -h * 0.1).translate((x, 0, 0))
                    if female
                    else disk(d * 0.92, h * 1.36, -h * 0.1, x).faces(">Z").chamfer(0.1),
                )
        add(K if header else "yellow nylon" if xt or mr else W, body)
    elif k in ["dupont", "jst-xh", "unit-b0dkbg1hp1"]:
        p = 1.25 if k.startswith("unit") else 2.54
        block = box(4 * p + 1, 2 * p, 7)
        for x in rows(4, p):
            block = block.cut(box(0.7 * p, p, 8, 0, x))
            add(G, box(0.55, 0.6, 5, 0, x))
        add(K if k == "dupont" else W, block, box(2 * p, 0.9, 1, 4, 0, p + 0.4))
    elif k == "unit-b07fzbzgzd":
        block = box(20, 6.5, 10).edges("|Y").fillet(0.7)
        for x in [-5, 5]:
            block = block.cut(
                cq.Workplane("XZ").center(x, 3).circle(1.1).extrude(8, both=True)
            )
        add(
            K, block, disk(5, 4).rotate((0, 0, 0), (1, 0, 0), 90).translate((10, 2, 15))
        )
        add(S, box(18, 4, 0.45, 10).rotate((-8, 0, 10), (-8, 1, 10), -10))
        for x in rows(3, 7):
            add(P, box(0.5, 3, 5, -5, x))
    elif k == "unit-b0bghm898b":
        qwork()
    elif k == "unit-b08sk2lnnv":
        add(
            S,
            bevel(ring(16, 8, 8), 0.35).cut(
                cq.Workplane("XZ").center(0, 4).circle(2).extrude(9)
            ),
        )
    elif k == "unit-b096f1bj7c":
        add("zinc", bevel(box(18, 12, 4), 0.6))
        add(W, box(18, 12, 0.8, -0.8))
    elif k.startswith("filament"):
        add(K, ring(200, 52, 3), ring(200, 52, 3, 60), ring(94, 52, 57, 3))
        mat = {
            "filament-b07xg3rm58": "black PLA",
            "filament-b0glz1l676": "black ABS",
            "filament-b0dpmcptwb": "gradient PLA",
        }[k]
        add(mat, ring(181, 94, 57, 3))
        for i in range(32):
            add(mat, bevel(ring(184, 181, 1.74, 3 + i * 1.75), 0.45))
    elif k == "unit-b06xcwhy1b":
        add(P, box(6, 10, 0.5), ring(4, 3, 7, 0.5))
        for x in [-2.6, 2.6]:
            add(P, box(0.6, 9, 2, 0.5, x), box(1.5, 9, 0.5, 2.5, x * 0.8))
    elif k == "unit-b00ijfumuq":
        add(
            "tan polymer",
            cq.Workplane().add(cq.Solid.makeCone(6, 3, 22)).cut(disk(4.8, 15)),
        )
        for x in [-6, 6]:
            add("tan polymer", box(4, 2, 8, 0, x))
    elif k in ["unit-b07rzxsjbm", "unit-b0bg6v4hv4"]:
        add("PET" if k.endswith("jbm") else "polyolefin", bevel(ring(8, 7, 55), 0.1))
    else:
        d = {
            "unit-b087n4gy8z": 0.4,
            "unit-b08d6d1tkh": 0.25,
            "unit-b0bj86d1q3": 0.25,
            "unit-b07hgt44xy": 0.64,
            "unit-b01kcpl3z8": 1.02,
            "wire-16": 1.29,
        }[k]
        add("copper", disk(d, 40))
        add("silicone", ring(2 * d + 0.4, d, 33, 3))
        if k == "unit-b087n4gy8z":
            add(
                K,
                box(2.54, 2.54, 8, -5).cut(box(1, 1, 8, -5)),
                box(2, 2, 6, 36).cut(box(1, 1, 6, 36)),
            )


if __name__ == "__main__":
    build()
