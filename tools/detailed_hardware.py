"""Generate self-contained Boundary B-reps by material. Dimensions in mm.
Run with uv run --python 3.12 --with cadquery==2.8.0 tools/detailed_hardware.py
All unspecified dimensions and finishes are illustrative, not toleranced drawings.
"""

from pathlib import Path
from collections import defaultdict
from io import BytesIO
import json, math, re, sys
import cadquery as cq

root = Path(__file__).resolve().parents[1] / "boundary"
out = root / "hardware"
library = json.loads((out / "boundary-library.json").read_text())
palette = {
    "steel": "a4a9ae",
    "stainless steel": "c3c6c9",
    "black oxide steel": "414853",
    "brass": "eab24d",
    "aluminum": "b4b9be",
    "black anodized aluminum": "303643",
    "rubber": "232730",
    "carbon fiber": "343942",
    "nylon": "ebe9da",
    "black polymer": "272933",
    "gold plated contact": "efc260",
    "copper": "cf7541",
    "red solder mask": "c82b35",
    "purple solder mask": "713995",
    "black solder mask": "242c38",
    "green marking": "30ac68",
    "green insulation": "128670",
    "green solder mask": "178164",
    "blue solder mask": "2079bb",
    "solder": "d3d7de",
    "capacitor sleeve": "204641",
    "gold marking": "c7ac54",
    "ceramic": "c8a67f",
    "orange lever": "ff751e",
    "polycarbonate": "b3c6d1",
    "yellow nylon": "ffba16",
    "red insulation": "dc3440",
    "blue insulation": "2273d9",
    "tan polymer": "c39d70",
    "zinc": "b9bcc0",
    "nickel": "a9a8a4",
    "black zinc": "2b2e33",
    "magenta label": "c22d7f",
    "brown insulation": "6e4429",
    "orange insulation": "f2862a",
    "yellow insulation": "f0c419",
    "white insulation": "e9e9e4",
    "purple insulation": "7b4fb0",
    "cardboard": "a8835a",
    "peach PLA": "f1b493",
    "mint PLA": "a6d8c2",
    "cream PLA": "f2e4c0",
    "clear blue vinyl": "4d8fe0",
    "black PET braid": "26282d",
    "black foam": "1d1f22",
    "blue film": "3e86c8",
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


# Ktehloy size table (listing photo 2): thread, L -> knurl Ø d1, pilot Ø d2.
KTEHLOY = {
    (2, 2): (3.2, 2.7), (2, 4): (3.2, 2.7), (2.5, 2.5): (3.5, 3.1), (2.5, 4): (3.5, 3.1),
    (3, 4): (5, 4.2), (3, 6): (5, 4.2), (3, 8): (5, 3.9), (4, 4): (6, 5.4), (4, 6): (6, 5.4),
    (4, 8): (6, 5.2), (5, 6): (7, 6.1), (5, 8): (7, 6.1), (5, 10): (7, 6.1), (6, 8): (8, 7.1),
    (6, 10): (8, 7.1),
}


def insert(key):
    if key.startswith("ruthex"):
        d, od, pilot, h = 4, 6.3, 5.4, 8.1
    else:
        d, h = (float(v) for v in re.match(r"ktehloy-m([\d.]+)x([\d.]+)", key).groups())
        d, h = (int(d) if d.is_integer() else d), (int(h) if h.is_integer() else h)
        od, pilot = KTEHLOY[(d, h)]
    # Plain pilot at the entry end, two opposed helical knurl bands above it.
    solid = bevel(ring(pilot, d, h), 0.08)
    core = (od + pilot) / 2
    for f, twist in [(0.3, 18), (0.67, -18)] if h >= 4 else [(0.42, 18)]:
        pts = []
        for i in range(36):
            r = od / 2 if i % 2 else core / 2
            a = i * math.pi / 18
            pts.append((r * math.cos(a), r * math.sin(a)))
        band = cq.Workplane().polyline(pts).close().twistExtrude(h * 0.3, twist).translate((0, 0, h * f))
        solid = solid.union(band.cut(disk(d, h + 1)))
    add(P, solid)


# Finishes come from the pack photos: one component id per finish.
FINISH = {
    "nut-m2.5": "stainless steel", "washer-m2.5": "stainless steel", "lock-m2.5": "stainless steel",
    "nut-m3": "black zinc", "washer-m3": "black zinc", "nut-m3-zinc": "zinc",
    "nut-m4": "stainless steel", "washer-m4": "stainless steel", "lock-m4": "stainless steel",
    "nut-m4-black": "black zinc", "nut-m4-zinc": "zinc", "washer-m5": "black zinc",
}
PREFIX_FINISH = [
    ("socket-m2.5x", "stainless steel"), ("socket-m3x", "black zinc"), ("socket-m4x", "stainless steel"),
    ("socket-m5x", "black zinc"), ("flat-", "black zinc"), ("tap-", "black zinc"), ("mount-", "zinc"),
]


def finish(key):
    if key in FINISH:
        return FINISH[key]
    for suffix, mat in (("-ss", "stainless steel"), ("-zinc", "zinc"), ("-black", "black zinc")):
        if key.endswith(suffix):
            return mat
    return next((mat for prefix, mat in PREFIX_FINISH if key.startswith(prefix)), S)


def cross(body, top, size, width):
    for w, t in [(size, width), (width, size)]:
        body = body.cut(box(w, t, size * 0.45, top - size * 0.4))
    return body


def fastener(key):
    kind, d, l = re.match(r"([a-z]+)-m([\d.]+)(?:x(\d+))?", key, re.I).groups()
    d = float(d)
    l = float(l) if l else {"mount": 6 if d == 3 else 12}.get(kind, 10)
    mat = finish(key)
    shank = disk(d, l).faces("<Z").chamfer(min(0.3, d * 0.1))
    if kind == "nut":
        w, h = {2.5: (5, 2), 3: (5.5, 2.4), 4: (7, 3.2), 5: (8, 4)}[d]
        add(mat, bevel(hexagon(w, h).cut(disk(d, h + 1)), 0.16))
    elif kind == "washer":
        od, bore, t = {2.5: (5, 2.7, 0.5), 3: (7, 3.2, 0.5), 4: (9, 4.3, 0.8), 5: (10, 5.3, 1)}[d]
        add(mat, bevel(ring(od, bore, t), 0.06))
    elif kind == "lock":
        # Split spring washer: square section, one diagonal cut.
        od, bore, t = {2.5: (4.9, 2.6, 0.6), 4: (7.6, 4.1, 0.9)}[d]
        split = box(0.5, od, t * 2, -t / 2, 0, od / 2).rotate((0, 0, 0), (0, 0, 1), 20)
        add(mat, ring(od, bore, t).cut(split))
    elif kind == "flat":
        # ISO 7046 countersunk Phillips, head flush at z = l.
        dk, k = {3: (5.5, 1.65), 4: (8.4, 2.7), 5: (9.3, 2.7)}[d]
        head = cq.Workplane().add(cq.Solid.makeCone(d / 2, dk / 2, k, cq.Vector(0, 0, l - k)))
        add(mat, cross(shank.union(head), l, dk * 0.5, dk * 0.12))
    elif kind == "csk":
        # ISO 10642 hex socket countersunk.
        dk, k, s = {3: (6, 1.7, 2), 4: (8, 2.3, 2.5), 5: (10, 2.8, 3)}[d]
        head = cq.Workplane().add(cq.Solid.makeCone(d / 2, dk / 2, k, cq.Vector(0, 0, l - k)))
        add(mat, shank.union(head).cut(hexagon(s, k, l - k * 0.85)))
    elif kind in ("button",) or (kind == "socket" and d == 5):
        # ISO 7380 button head.
        dk, k, s = {3: (5.7, 1.65, 2), 4: (7.6, 2.2, 2.5), 5: (9.5, 2.75, 3)}[d]
        head = disk(dk, k, l).faces(">Z").fillet(k * 0.9)
        add(mat, head.cut(hexagon(s, k, l + k * 0.35)).union(shank))
    elif kind == "mount":
        # Pan-head Phillips machine screw (photo: bright zinc).
        dk, k = {3: (5.6, 1.8), 4: (8, 2.4)}[d]
        head = disk(dk, k, l).faces(">Z").fillet(k * 0.6)
        add(mat, cross(head, l + k, dk * 0.55, dk * 0.12).union(shank))
    elif kind == "tap":
        # Washer-head Phillips tapping screw: Ø6 flange, low dome, pointed tip.
        flange = disk(6, 0.45, l)
        dome = disk(4.6, 1.15, l + 0.45).faces(">Z").fillet(0.9)
        tip = min(1.4, l * 0.3)
        body = disk(d, l - tip, tip).union(cq.Workplane().add(cq.Solid.makeCone(0.15, d / 2, tip)))
        add(mat, cross(flange.union(dome), l + 1.6, 3, 0.55).union(body))
    else:
        # ISO 4762 socket head cap screw.
        dk, s = {2.5: (4.5, 2), 3: (5.5, 2.5), 4: (7, 3), 5: (8.5, 4)}[d]
        head = bevel(disk(dk, d, l), 0.18)
        add(mat, head.cut(hexagon(s, d, l + d * 0.43)).union(shank))


def bracket(key):
    if key == "nema17-l":
        # Onyehn drawing. Local origin is the shaft centre on the motor face.
        face = box(51, 51, 3, 0, 0, -4.5).edges("|Z and >Y").chamfer(4).cut(disk(22, 4))
        foot = box(50, 3, 48, -48, 0, -28.5).edges("|Y and <Z").chamfer(4)
        for x in [-15.5, 15.5]:
            for y in [-15.5, 15.5]:
                face = face.cut(disk(3.5, 4, 0, x, y))
        for x in [-15, 15]:
            foot = foot.cut(
                cq.Workplane("XZ").center(x, -22).slot2D(34, 4.3, 90).extrude(32)
            )
        for x in [-25, 22]:
            face = face.union(
                cq.Workplane("YZ")
                .polyline([(-27, 0), (-9, 0), (-27, -18)])
                .close()
                .extrude(3)
                .translate((x, 0, 0))
            )
        add(B, face.union(foot))
        return
    if key == "nema23-l":
        # Seller drawing: 65 wide, 68.5 face and foot, Ø39 bore, Ø6 holes on
        # 47.14, 5 × 46.5 slots, 3 mm steel, axis 39 above the foot.
        face = box(65, 68.5, 3, 0, 0, -4.75).edges("|Z and >Y").chamfer(6).cut(disk(39, 4))
        for x in rows(2, 47.14):
            for y in rows(2, 47.14):
                face = face.cut(disk(6, 4, 0, x, y))
        foot = box(65, 3, 65.5, -65.5, 0, -37.5).edges("|Y and <Z").chamfer(6)
        for x in [-21, 21]:
            foot = foot.cut(cq.Workplane("XZ").center(x, -33).slot2D(46.5, 5, 90).extrude(40))
        for x in [-32.5, 30.5]:
            face = face.union(
                cq.Workplane("YZ").polyline([(-36, 0), (-14, 0), (-36, -22)]).close().extrude(2).translate((x, 0, 0))
            )
        add(B, face.union(foot))
        return
    # Ender 3 Z mount: black anodized CNC block (listing photos). Local origin
    # is the motor axis on the motor face; the 2040 bolts to the rear block.
    plate = box(50, 52, 5, 0, 0, 5).edges("|Z and <Y").chamfer(5)
    for x in (-15.5, 15.5):
        for y in (-15.5, 15.5):
            plate = plate.cut(disk(3.4, 6, 0, x, y))
    rear = box(50, 10, 22, 0, 0, 26)
    for x in (-18, 18):
        rear = rear.cut(disk(5.5, 23, 0, x, 26)).cut(
            cq.Workplane().add(cq.Solid.makeCone(2.75, 5.2, 2.6, cq.Vector(x, 26, 19.4)))
        )
    body = plate.union(rear)
    for x in (-15.5, 15.5):
        # Sloped gussets with Ø7 driver access to the rear motor screws.
        web = cq.Workplane("YZ").polyline([(-6, 5), (21, 5), (21, 22)]).close().extrude(9).translate((x - 4.5, 0, 0))
        body = body.union(web).cut(disk(7, 20, 5, x, 15.5)).cut(disk(3.4, 30, -1, x, 15.5))
    add("black anodized aluminum", body.cut(disk(23, 30, -1)))


def tnut(k):
    if k.startswith("t-nut-m5-slide"):
        # Taiss sliding nut: 9.63 × 10 × 4.1 with a 6 mm guide rib.
        body = box(9.63, 10, 2.6).edges("|Y and <Z").chamfer(0.9).union(box(6, 10, 1.5, 2.6))
    else:
        # Drop-in hammer nut: 10 × 6 neck, 4.4 tall, serrated shoulders.
        body = box(10, 6, 3).edges("|Y and <Z").chamfer(1.4).union(box(6, 6, 1.4, 3))
        body = body.edges("|Z").fillet(0.4)
        for side in (-1, 1):
            for i in range(4):
                body = body.cut(box(0.4, 6.2, 0.35, 2.7, side * (3.6 + i * 0.4)))
    add(finish(k) if k.endswith(("-zinc", "-ss")) else "black zinc", body.cut(disk(5, 6, -0.5)))


def board(key):
    if key == "unit-b0cm3c8kft":
        pcb = box(23, 23, 1.6).edges("|Z").fillet(1.6)
        for x in [-7.5, 7.5]:
            for y in [-7.5, 7.5]:
                pcb = pcb.cut(disk(2.7, 2, 0, x, y))
                add("solder", ring(4.1, 2.7, 0.05, 1.6).translate((x, y, 0)))
        for x, n in [(-9.5, 3), (9.5, 4)]:
            for y in rows(n, 2.54):
                pcb = pcb.cut(disk(1, 2, 0, x, y))
                add(G, ring(1.9, 1, 0.05, 1.6).translate((x, y, 0)))
        add(W, pcb)
        add(K, box(4, 5, 1, 1.6))
        for side in [-1, 1]:
            for y in rows(4, 1.27):
                add("solder", box(1, 0.4, 0.3, 1.6, side * 2.5, y))
            for x in rows(3, 2.5):
                add("ceramic", box(1, 2, 0.5, 1.6, x, side * 7.5))
        return
    esp = key == "unit-b08d5zd528"
    enc = key == "unit-b0cm3c8kft"
    drv = key == "unit-b0b3884kgs"
    w, l, n, pitch = (
        (28.3, 51.5, 15, 25.4)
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
        # DevKit V1 (51.5 × 28.3): WROOM-32 module on black FR4 with a
        # tin shield can, antenna overhanging the top edge, micro-USB,
        # EN/BOOT switches, AMS1117 and CP2102 at the bottom end.
        add(K, box(18, 25.5, 0.8, 1.6, 0, 14.5))
        add(S, box(16, 17.6, 2.4, 2.4, 0, 10.5).edges("|Z").fillet(0.6))
        for x in rows(5, 2.6):
            add(G, box(0.5, 4.5, 0.05, 2.4, x, 24.5))
        add(
            S,
            box(7.5, 5.6, 2.8, 1.6, 0, -23.6).cut(box(6.7, 5, 1.8, 2, 0, -24.2)),
        )
        for x in [-8, 8]:
            add(S, box(4, 3, 0.8, 1.6, x, -22.5))
            add(K, disk(2, 0.8, 2.4, x, -22.5))
        add(K, box(6.5, 3.5, 1.6, 1.6, -6, -12), box(5, 5, 0.9, 1.6, 4, -13))
        add("blue insulation", box(1.6, 0.8, 0.5, 1.6, 6, -18))
        add("red insulation", box(1.6, 0.8, 0.5, 1.6, -6, -18))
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


order_parts = {
    item["model"]: item
    for row in json.loads((root / "shop-orders.json").read_text()) if "model" in row
    for item in [row, *row.get("extraModels", [])]
}
order_notes = {key: row["detail"] for key, row in order_parts.items()}


def power_plug(family, female):
    # Z points toward the mating face. Dimensions from Amass XT30U and
    # XT90S drawings and the MR30 seller dimension sheet. Reliefs estimated.
    yellow = "yellow nylon"
    if family == "xt30":
        w, d, pitch, n = 10.2, 5.2, 5, 2
        length, tail, shoulder = (12.4 if female else 13.7), 3, 6.4
        pin, barrel = 2, 2.65
    elif family == "mr30":
        w, d, pitch, n = 11.9, 4.9, 3.5, 3
        # Black protective sleeve covers the solder cups (every listing photo).
        length, tail, shoulder = (15.4 if female else 14.4), 5.5, 8
        pin, barrel = 1.5, 2.2
    else:
        w, d, pitch, n = 20.8, 9.9, 11, 2
        length, tail, shoulder = 31.1, 7, 18
        pin, barrel = 4.5, 5.7

    def outline(width, depth, start, end):
        x, y = width / 2, depth / 2
        if family == "mr30":
            return box(width, depth, end-start, start).edges("|Z").fillet(y-.01)
        # Flat on one end, two keyed corners on the other.
        a = depth * .28
        shape = cq.Workplane().polyline([
            (-x,-y), (x-a,-y), (x,-y+a), (x,y-a), (x-a,y), (-x,y)
        ]).close().extrude(end-start).edges("|Z").fillet(depth*.085)
        return shape.translate((0,0,start))

    centers = rows(n, pitch)
    base = outline(w,d,tail,shoulder)
    if family == "xt30":
        # Recesses between the raised grip bands.
        for z in (3.5, 5.6):
            base = base.cut(outline(w,d,z,z+.32).cut(outline(w-.38,d-.38,z,z+.32)))
    else:
        cap = outline(w,d,0,tail)
        for x in centers:
            cap = cap.cut(disk(barrel+.65,tail,0,x))
        add(K if family == "mr30" else yellow, cap)

    wall = d*.087
    socket = outline(w-2*wall,d-2*wall,shoulder,length)
    if female:
        nose = outline(w-2*wall-.22,d-2*wall-.22,shoulder,length)
        # Two independently shrouded sockets with a thin joining web.
        lobes = box(w*.68,d*.23,length-shoulder,shoulder)
        for x in centers:
            lobes = lobes.union(disk(d*.82,length-shoulder,shoulder,x))
        if family == "xt30":
            # The outer flanks are flat with a single polarized end.
            for sign in (-1, 1):
                lobes = lobes.union(box(2, 4.1, length-shoulder, shoulder, sign*3.5))
        body = base.union(nose.intersect(lobes))
    else:
        body = base.union(outline(w,d,shoulder,length).cut(socket))

    for x in centers:
        body = body.cut(disk(barrel,length,0,x))
        # Open half cups at cable end and a solid stop between bores.
        start = 0 if family == "xt30" else 1
        cup = disk(barrel,shoulder-start,start,x).cut(
            disk(pin,tail-start+.8,start,x)
        ).cut(box(barrel,barrel,tail-start-.45,start,x,barrel/2))
        if female:
            contact = ring(barrel,pin+.08,length-shoulder-.35,shoulder).translate((x,0,0))
        else:
            contact = disk(pin,length-shoulder-.65,shoulder,x).faces(">Z").chamfer(.13)
            for angle in (0,90):
                slit = box(.14,pin+.2,length-shoulder,shoulder+1).rotate(
                    (0,0,0),(0,0,1),angle
                ).translate((x,0,0))
                contact = contact.cut(slit)
        add(G, cup.union(contact))
    if family == "xt90" and female:
        stripe = box(2,.1,7,9,-7,-d/2+.05).union(box(12,.1,2,9,0,-d/2+.05))
        body = body.cut(stripe)
        add("green marking", stripe)
    add(yellow,body)


def crimp_housing(count, pitch, depth, height, populated=False):
    width = count*pitch + 1
    shell = box(width,height,depth).edges("|Z").fillet(.16)
    for x in rows(count,pitch):
        slot = box(.76*pitch,height*.64,depth,0,x)
        shell = shell.cut(slot).cut(box(.52*pitch,height*.4,1.35,1.4,x,height*.4))
        if populated:
            terminal = box(pitch*.64,height*.53,depth-.7,.35,x)
            add(S, terminal.cut(box(pitch*.46,height*.37,depth,0,x)))
    for side in (-1,1):
        add(W,box(.45,.7,depth*.7,.35,side*(width/2+.225),height*.22))
    # Raised latch with clearance under the spring arm.
    latch = min(width*.63,6)
    add(W,shell,box(latch,.55,.9,.4,0,height/2+.275),
        box(latch,.36,depth*.7,1.3,0,height/2+.37),
        box(latch,.5,.65,depth*.62,0,height/2+.8))


def signal_cable(count, pitch, length, depth, height, colors):
    # Preserve the full cable length and reverse the far housing.
    crimp_housing(count,pitch,depth,height,True)
    original = {mat: list(parts) for mat,parts in bodies.items()}
    for mat,parts in original.items():
        for part in parts:
            bodies[mat].append(part.rotate((0,0,0),(0,1,0),180).translate((0,0,length)))
    for x, mat in zip(rows(count,pitch), colors):
        add(mat,disk(1.15,length-2*depth+.7,depth-.35,x))


def _pcb(w, d, color, holes, radius=1, center=(0, 0)):
    board = box(w, d, 1.6, 0, *center).edges("|Z").fillet(radius)
    points = [(x, y) for x, y, diam in holes]
    assert len(points) == len(set(points))
    for diam in sorted({p[2] for p in holes}):
        group = [(x, y) for x, y, bore in holes if bore == diam]
        board = board.faces(">Z").workplane().pushPoints(group).hole(diam)
    # Two circular edges per through hole, plus the filleted board corners.
    assert len(board.faces(">Z").wires().vals()) == len(holes) + 1
    add(color, board)


def _smd(x, y, w=1.6, d=0.8, mat="ceramic"):
    add(mat, box(w * 0.7, d, d * 0.6, 1.6, x, y))
    for sign in (-1, 1):
        add("solder", box(0.15 * w, d, 0.6 * d, 1.6, x + sign * w * 0.425, y))


def _screw(d, height, z, x=0, y=0, cross=False):
    head = bevel(disk(d, height, z, x, y), d * 0.06)
    for a in [0, 90] if cross else [0]:
        slot = box(d * 0.84, d * 0.15, height * 0.45, z + height * 0.6, x, y)
        head = head.cut(slot.rotate((x, y, 0), (x, y, 1), a + 25))
    return head


def _power_sink(x, y, width, height, depth, count, side, device_x, big=False):
    # Local y=0 is the device contact surface. Fins extend away from it.
    finish = "black anodized aluminum"
    z_bolt = 24 if big else 15.5

    def axial(shape):
        return shape.rotate((0, 0, 0), (1, 0, 0), -90 * side).translate(
            (device_x, y, z_bolt)
        )

    hole = axial(disk(3.25, 14, -9))
    plate = box(width, 2.4, height, 1.6, x, y + side * 1.2).cut(hole)
    add(finish, plate)
    for u in rows(count, (width - 1.35) / (count - 1)):
        fin = box(1.35, depth - 2.4, height, 1.6, x + u, y + side * (1.2 + depth / 2))
        fin = fin.edges("|Z").fillet(0.23)
        add(finish, fin)
    w, t, pitch = (15.9, 4.6, 5.45) if big else (10, 3.8, 2.54)
    base = 6 if big else 4
    top = z_bolt + 4 if big else z_bolt - 3.4
    tab = box(w, 1.1, z_bolt + 3.5 - base, base, device_x, y - side * 0.55)
    add("nickel", tab.edges("|Y").chamfer(0.45).cut(hole))
    body = box(w, t, top - base, base, device_x, y - side * (1.1 + t / 2))
    add(K, body.edges("|Y").chamfer(0.55).cut(hole))
    screw_depth = t + 1.1 if big else 1.1
    add(
        S,
        axial(disk(2.95, screw_depth + 2.4, -screw_depth)),
        axial(ring(6.5, 3, 0.5, -screw_depth - 0.5)),
    )
    head = _screw(5.6, 1.9, screw_depth + 0.5, cross=True).rotate(
        (0, 0, 0), (1, 0, 0), 180
    )
    add(B if big else S, axial(head))
    for u in rows(3, pitch):
        lead_y = y - side * 2.8
        add("nickel", box(0.9, 0.55, base + 1.2, -1.2, device_x + u, lead_y))
        add("solder", ring(1.95, 1.1, 0.5, -0.5).translate((device_x + u, lead_y, 0)))


def _boost_converter():
    # Long flanking extrusions, single four-way block at +X and 3296W at -X.
    mount = [(x, y, 3) for x in (-29.5, 29.5) for y in (-15, 15)]
    leads = [(1 + u, y, 1.25) for u in rows(3, 2.54) for y in (-11.2, 11.2)]
    _pcb(65, 36, "red solder mask", mount + leads)
    for x, y, d in mount:
        add("solder", ring(5.4, d, 0.1, 1.6).translate((x, y, 0)))
    for side in (-1, 1):
        _power_sink(0, side * 14, 49, 21, 10, 10, side, 1)
    for y in rows(4, 5):
        body = box(8, 4.98, 10, 1.6, 28.5, y).edges("|Y and >Z").chamfer(0.45)
        body = body.cut(disk(3.9, 3, 8.6, 28.5, y)).cut(box(6, 3.7, 4.2, 3, 30, y))
        add("blue insulation", body)
        add("nickel", box(4.95, 3.6, 4.1, 3, 29.5, y).cut(box(5, 3, 3.5, 3.3, 29.9, y)))
        add(S, _screw(3.6, 1.8, 8.6, 28.5, y))
    # Individual enamel turns in six separate groups on a dark ferrite core.
    core = cq.Solid.makeTorus(7.25, 3.6)
    add(B, cq.Workplane().add(core).translate((-12, 0, 5.82)))
    turn = cq.Solid.makeTorus(3.95, 0.25, (7.25, 0, 0), (0, 1, 0))
    for i in range(6):
        for a in (-15, -5, 5, 15):
            wire = turn.rotate((0, 0, 0), (0, 0, 1), 60 * i + a)
            add("copper", cq.Workplane().add(wire).translate((-12, 0, 5.82)))
    for y in (-5.7, 5.7):
        x = 15
        add("capacitor sleeve", bevel(disk(10, 16, 1.6, x, y), 0.32))
        add(
            "gold marking",
            ring(10.04, 10, 14, 2.6)
            .intersect(box(4, 3, 14, 2.6, 0, -5))
            .translate((x, y, 0)),
        )
        lid = disk(8.8, 0.25, 17.6, x, y)
        for a in (0, 90):
            lid = lid.cut(
                box(8, 0.22, 0.16, 17.72, x, y).rotate((x, y, 0), (x, y, 1), a + 45)
            )
        add(A, lid)
    add("blue insulation", bevel(box(4.8, 9.5, 10, 1.6, -28, 0), 0.18))
    add(P, _screw(2.25, 1.2, 11.6, -28, -3))
    for x in (6, 8.5, 21.8):
        for y in rows(5, 2):
            _smd(x, y)
    for y in (-10, 10):
        for x in (-22, -19, -5):
            _smd(x, y, 2.3, 1.2, K)


def _heatbed_switch():
    mount = [(x, y, 3.2) for x in (-26.5, 26.5) for y in (-21.5, 21.5)]
    _pcb(
        60, 50, "black solder mask", mount + [(-4 + u, 3.2, 1.3) for u in rows(3, 5.45)]
    )
    for x, y, d in mount:
        add("solder", ring(6.1, d, 0.1, 1.6).translate((x, y, 0)))
        add(W, ring(6.8, 6.4, 0.05, 1.6).translate((x, y, 0)))
    _power_sink(-4, 6, 32, 32, 17, 8, 1, -4, True)
    # Open barrier strips with raised dividers and captive clamp plates.
    for x in (-5.5, 14.1):
        add(K, box(19.5, 13, 4.5, 1.6, x, -13), box(19.5, 1.5, 10, 6.1, x, -7.25))
        for u in (-9.15, 0, 9.15):
            add(
                K, box(1.2, 11.5, 10, 6.1, x + u, -13.75).edges("|X and >Z").fillet(1.1)
            )
        for u in (-4.625, 4.625):
            add(
                "nickel", box(7.65, 9.5, 1.4, 6.1, x + u, -13.4).edges("|Z").fillet(0.6)
            )
            add(
                S,
                box(7.25, 7.25, 0.8, 7.5, x + u, -13.4).edges("|Z").fillet(0.5),
                _screw(6.3, 2.7, 8.3, x + u, -13.4, True),
            )
    x, y = -22, -10
    socket = box(7.4, 5.8, 7, 1.6, x, y).cut(box(6.15, 4.4, 6, 2.6, x, y))
    socket = socket.cut(box(3.2, 2, 4, 5, x, y - 2.6))
    add(W, socket)
    for u in (-1.25, 1.25):
        add("nickel", box(0.64, 0.64, 5, 2.6, x + u, y).faces(">Z").chamfer(0.12))
    _smd(-22, -3, 3.2, 1.6, "red insulation")
    for v in (0, 2, 4):
        _smd(-22, v, 2.2, 1.1, K)
    for v in (4, 8, 12, 16):
        _smd(16, v, 3.2, 1.6)
    for text, x, y in [
        ("HOT BED", -5.5, -22),
        ("+ DC IN -", 14.5, -22),
        ("CTRL", -22, -15),
    ]:
        add(
            W,
            cq.Workplane().text(text, 1.85, 0.04, font="Arial").translate((x, y, 1.6)),
        )


def _raspberry_pi(zero):
    """PCB datum is the lower left of the Raspberry Pi mechanical drawings.
    https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf
    https://datasheets.raspberrypi.com/rpizero/raspberry-pi-zero-mechanical-drawing.pdf
    Connector centers and outlines follow the drawings. Package detail is visual.
    """
    w, d = (65, 30) if zero else (85, 56)
    mounting = [(x, y, 2.75) for x in (3.5, 61.5) for y in (3.5, d - 3.5)]
    gpio = [(32.5 + x, d - 3.5 + y, 1.0) for x in rows(20, 2.54) for y in (-1.27, 1.27)]
    # The plated barrel occupies a 0.05 mm radial allowance in the substrate.
    drills = [(x, y, bore + .1) for x, y, bore in gpio]
    _pcb(w, d, "green solder mask", mounting + drills, 3, center=(w / 2, d / 2))
    for x, y, bore in mounting:
        for z in (-0.05, 1.6):
            add(G, ring(5.6, bore, 0.05, z).translate((x, y, 0)))
            add(W, ring(6.3, 6, 0.04, z).translate((x, y, 0)))
    for x, y, bore in gpio:
        for pad in (ring(1.8, bore, .05, -.05), ring(1.8, bore, .05, 1.6),
                    ring(bore + .1, bore, 1.6)):
            add(G, pad.translate((x, y, 0)))
        if not zero:
            add(
                K,
                box(2.52, 2.52, 2.4, 1.65, x, y)
                .edges("|Z")
                .chamfer(0.32)
                .cut(box(0.65, 0.65, 2.4, 1.65, x, y)),
            )
            add(G, box(0.64, 0.64, 11.5, -1.4, x, y).faces(">Z or <Z").chamfer(0.12))
            add("solder", ring(1.65, 1, 0.48, -0.53).translate((x, y, 0)))

    def socket(x, width, depth, height, radius, count):
        # Open along -Y, including an inset tongue and contact fingers.
        center = depth / 2 - 1.45
        skin = box(width, depth, height, 1.6, x, center).edges("|Y").fillet(radius)
        void = (
            box(width - 0.56, depth, height - 0.56, 1.88, x, center - 0.55)
            .edges("|Y")
            .fillet(radius - 0.25)
        )
        add(S, skin.cut(void))
        add(
            K,
            box(
                width - 1.4, depth - 1, 0.46, 1.6 + height / 2 - 0.23, x, center - 0.05
            ),
        )
        for u in rows(count, (width - 2.6) / count):
            add(G, box(0.19, 2.4, 0.06, 1.83 + height / 2, x + u, 1))
        for side in (-1, 1):
            add(
                "solder",
                box(0.45, 1.55, 0.32, 1.6, x + side * (width / 2 + 0.225), 1.05),
            )

    def ffc(x, y, length, n):
        add(W, box(2.9, length, 4.3, 1.6, x, y).cut(box(1.05, length - 2, 3, 3, x, y)))
        add(K, box(0.65, length, 1.3, 5.9, x - 0.98, y))
        for v in rows(n, (length - 3) / n):
            add(G, box(0.9, 0.38, 0.23, 1.6, x + 1.9, y + v))

    def ic(x, y, width, depth, mat=K, h=1.45):
        add(mat, bevel(box(width, depth, h, 1.6, x, y), 0.17))
        add(
            "nickel",
            disk(0.48, 0.04, 1.6 + h, x - width / 2 + 0.7, y + depth / 2 - 0.7),
        )

    def parts(x, y, n):
        for i in range(n):
            _smd(x, y + i * 1.1, 1.3, 0.64, K if i % 3 == 1 else "ceramic")

    # Shielded microSD socket, top on the Zero W, underside on Pi 4.
    z, y = (1.6, 16.9) if zero else (-1.65, 28)
    cage = box(13, 12, 1.65, z, 6.5, y).cut(box(12.8, 10.9, 1.1, z + 0.28, 6.1, y))
    for v in rows(3, 3):
        cage = cage.cut(box(4, 1.2, 2, z, 7, y + v))
    add(S, cage)
    for v in rows(8, 1.1):
        add(G, box(4, 0.6, 0.15, z + 0.35, 10, y + v))

    if zero:
        socket(12.4, 11.3, 7.5, 3.25, 0.65, 12)
        for x in (41.4, 54):
            socket(x, 7.8, 5.8, 2.85, 0.82, 5)
        ffc(63, 15, 16, 22)
        ic(30, 13, 12, 12)
        ic(48.4, 14.5, 5.8, 5.8)
        ic(18.3, 17, 4.1, 4.1, B)
        ic(55.7, 15, 4, 3.5)
        for x, y, n in [
            (15, 11, 3),
            (21.8, 8, 12),
            (38, 9, 12),
            (40, 10, 10),
            (43, 10, 8),
            (50, 7, 3),
            (56, 9, 3),
            (52, 18, 3),
            (19, 7, 5),
        ]:
            parts(x, y, n)
        for x in (26, 29, 32, 35):
            _smd(x, 21.5, 2.1, 1.1)
        for x in (18, 21, 24, 27, 30, 33):
            add(G, disk(1.4, 0.08, -0.08, x, 4))
    else:
        socket(11.2, 8.9, 7.8, 3.2, 1.5, 12)
        for x in (26, 39.5):
            socket(x, 6.55, 7.85, 3, 0.75, 10)
        # Twin stacked USB-A housings. Each socket opens on +X.
        for y, color in ((9, K), (27, "blue insulation")):
            shell = box(17.5, 13.3, 16, 1.6, 79, y).edges("|X").fillet(0.48)
            for z in (3, 11):
                shell = shell.cut(box(15, 12.35, 5.65, z, 81, y))
                add(color, box(11.2, 11.6, 1.38, z + 3.7, 79.1, y))
                for v in rows(4, 2.5):
                    add(G, box(7, 0.68, 0.12, z + 3.58, 80, y + v))
                for v in (-3, 3):
                    shell = shell.cut(box(3, 1.5, 1.5, z + 5.5, 83, y + v))
            add(S, shell)
        y = 45.75
        jack = box(21.2, 15.9, 13.5, 1.6, 77.15, y).edges("|X").fillet(0.3)
        jack = jack.cut(box(17, 12.2, 7.5, 3.1, 80, y)).cut(
            box(17, 6, 2.7, 10.6, 80, y)
        )
        add(S, jack)
        for v in rows(8, 1.02):
            add(G, box(9, 0.35, 0.34, 3.1, 78, y + v))
        for v, mat in [(-5.5, "yellow nylon"), (5.5, "green insulation")]:
            add(mat, box(0.35, 2.8, 1.6, 12.25, 87.925, y + v))
        # 3.5 mm AV socket, the two ribbon connectors and PoE header.
        add(
            K,
            box(7, 12.5, 6, 1.6, 54, 6.25).cut(
                disk(3.55, 11).rotate((0, 0, 0), (1, 0, 0), -90).translate((54, 0, 4.6))
            ),
            ring(6, 3.55, 2.5)
            .rotate((0, 0, 0), (1, 0, 0), -90)
            .translate((54, -2.5, 4.6)),
        )
        ffc(4, 24.5, 21, 15)
        ffc(46.5, 11, 21, 15)
        for x in (60, 62.54):
            for y in (44.5, 47.04):
                add(K, box(2.5, 2.5, 2.4, 1.6, x, y))
                add(G, box(0.64, 0.64, 6.1, 4, x, y).faces(">Z").chamfer(0.13))
        ic(29.25, 32.5, 15, 15, A, 2.4)
        ic(44.9, 32.5, 11.6, 15)
        ic(12.5, 42.5, 10.5, 11, S, 1.8)
        ic(59, 24, 8, 8)
        ic(58, 38, 6, 6)
        ic(10, 12, 5, 5)
        for x, y, n in [
            (19.2, 25, 12),
            (39, 15, 6),
            (52, 21, 15),
            (64, 12, 11),
            (66.4, 13, 18),
            (68.8, 14, 17),
            (58.8, 12, 5),
            (54, 30, 10),
            (20, 10, 6),
            (32, 10, 8),
            (34.4, 10, 8),
            (15, 19, 8),
            (9, 21, 9),
            (42, 42, 5),
            (55, 44, 4),
            (7.5, 31, 4),
        ]:
            parts(x, y, n)
        for x, y in ((8.6, 17), (13, 17), (17.3, 14), (26, 14), (56.2, 17), (10, 32)):
            ic(x, y, 3.4, 3.4, B, 2)
        for x in (2.4, 5):
            _smd(x, 9, 2, 1, "green insulation" if x < 3 else "red insulation")
    # Preserve the shop convention of centered board outlines.
    for name, shapes in bodies.items():
        bodies[name] = [s.translate((-w / 2, -d / 2, 0)) for s in shapes]


def catalog_electronics(k):
    """Photo-based layout models in mm. Local PCB top is z=1.6."""
    green, blue, red = "green solder mask", "blue solder mask", "red solder mask"
    black = "black solder mask"

    def pcb(w, d, color, inset=0, radius=1.6):
        plate = box(w,d,1.6).edges("|Z").fillet(radius)
        if inset:
            for x in rows(2,w-2*inset):
                for y in rows(2,d-2*inset):
                    plate = plate.cut(disk(3,1.6,0,x,y))
                    add(G,ring(4.4,3,.06,1.6).translate((x,y,0)))
        add(color,plate)

    def pins(n, x, y, female=False):
        if female:
            strip = box(2.54,n*2.54,8.5,1.6,x,y)
            for v in rows(n,2.54):
                strip = strip.cut(box(1.25,1.25,5,5.1,x,v+y))
            add(K,strip)
        else:
            add(K,box(2.54,n*2.54,2.54,1.6,x,y))
            for v in rows(n,2.54):
                add(G,box(.64,.64,11,-1,x,v+y).faces(">Z").chamfer(.12))

    def chip(x,y,w,d,n):
        add(K,bevel(box(w,d,1.6,1.8,x,y),.15))
        for v in rows(n,d/(n+.5)):
            for u in (x-w/2-.5,x+w/2+.5):
                add("solder",box(1,.35,.6,1.6,u,v+y))

    def terminal(x,y,n,side,pitch=5,mat="green insulation",w=8,h=10):
        # Rising-clamp screw terminal: wire entry faces +/-X (side), screw on top.
        block = box(w,n*pitch,h,1.6,x,y)
        for v in rows(n,pitch):
            block = block.cut(disk(pitch*.73,3,h-1.4,x,y+v))
            block = block.cut(box(w*.62,pitch*.73,h*.4,3,x+side*w*.25,y+v))
            add(S,disk(pitch*.64,1.4,h-1.4,x,y+v).cut(box(pitch*.7,.65,.6,h-.6,x,y+v)))
            add("nickel",box(.4,pitch*.7,h*.39,3,x+side*.1,y+v))
        add(mat,block)

    def port(x,y,w,d,h,z=1.6):
        add(S,box(w,d,h,z,x,y).cut(box(w+1,d-1,h-1,z+.5,x,y)))
        add(K,box(w-1,d-2,.65,z+1,x,y))

    def sink(x,y,w,d,h):
        add(B,box(w,d,2,2,x,y))
        for u in rows(7,(w-1.3)/6):
            add(B,box(1.25,d,h-2,4,x+u,y))

    if k == "ssr-4ch":
        pcb(71,62,blue,3)
        for y in rows(4,13):
            add(K,bevel(box(24,6.8,20,1.6,-9,y),.45))
            add(S,box(19,4,.15,21.6,-9,y))
            terminal(-31,y,2,-1)
            chip(9,y,4,5,2)
            add(red,box(3,1.7,1.1,1.6,18,y))
            for x in (14,22):
                add("ceramic",box(2,1.2,.8,1.6,x,y))
        terminal(31,0,8,1)
    elif k == "ft232rl":
        pcb(36,18,red)
        port(-14.5,0,9,8,4)
        chip(-.5,0,6,10,14)
        add(K,box(2.54,15.24,2.54,1.6,16))
        for y in rows(6,2.54):
            add(G,box(11,.64,.64,2.5,20,y))
        pins(3,10,0)
        add("yellow nylon",box(2.8,5,4.5,4.15,10,1.27))
        for y in (-6,0,6):
            add(W,box(1.5,2.5,1,1.6,-7,y))
    elif k == "heatbed-mosfet":
        _heatbed_switch()
    elif k in ("nodemcu-esp8266","esp32s-38","esp32-wrover"):
        esp = k != "nodemcu-esp8266"
        w,d,n = (25.4,55,19) if esp else (25.4,49,15)
        if k == "esp32-wrover":
            w,d,n = 28,66,20
        pcb(w,d,black)
        for x in rows(2,w-2.54):
            pins(n,x,0)
        add(black,box(18,25,1,1.6,0,d/2-12.5))
        add(S,bevel(box(16,17,2.5,2.6,0,d/2-15),.3))
        for x in rows(6,2.4):
            add(G,box(.5,4,.08,2.6,x,d/2-3))
        port(0,-d/2+2,8,6,3)
        chip(0,-d/2+11,5,5,5)
        for x in (-7,7):
            add(S,box(4,3,1.5,1.6,x,-d/2+3))
            add(K,disk(2,1,3.1,x,-d/2+3))
        if k=="esp32-wrover":
            add(K,box(11,11,4,1.6,0,-4),disk(8,5,5.6,0,-4))
            add("polycarbonate",disk(5,.5,10.6,0,-4))
    elif k=="esp32-breakout":
        # KeeYees 38-pin breakout: female headers 25.4 apart for the ESP32S,
        # one 3.5 mm screw terminal per pin along both long edges.
        pcb(58,74,green,3)
        for x in (-12.7,12.7):
            pins(19,x,0,True)
        for side in (-1,1):
            terminal(side*24,0,19,side,3.5,"green insulation",7,8.5)
        add(red,box(1.6,.8,.5,1.6,0,33))
        add(W,box(8,4,.05,1.6,0,-34))
    elif k in ("pi-zero-w","pi4-4gb","pi4-8gb"):
        _raspberry_pi(k=="pi-zero-w")
    elif k == "buck-5v":
        pcb(22,17,green,2.4,.8)
        add(B,box(7,7,3,1.6,3))
        chip(-4,0,3,5,3)
        for x in (-4,3):
            add("ceramic",box(3,1.6,1.3,1.6,x,-5))
    elif k == "boost-150w":
        _boost_converter()
    elif k in ("ir-rx","ir-tx"):
        pcb(17,25,black,3)
        for x in rows(3,2.54):
            add(G,box(.64,10,.64,2,x,-15))
        add(K,box(8,2.54,2.54,1.6,0,-11))
        chip(0,-3,4,4,3)
        if k=="ir-rx":
            add(K,box(7,4,7,1.6,0,8),disk(4,2,8.6,0,8))
        else:
            add("polycarbonate",disk(5,7,1.6,0,8).union(cq.Workplane().sphere(2.5).translate((0,8,8.6))))
    elif k in ("ir-led","ir-detector"):
        add(K if k=="ir-detector" else "polycarbonate",
            disk(5.8,1).union(disk(5,5,1)).union(cq.Workplane().sphere(2.5).translate((0,0,6))))
        for x,l in [(-1.27,20),(1.27,22)]:
            add(S,box(.5,.5,l,-l,x))
    elif k=="axial-resistor":
        add(S,disk(.55,24,-24),disk(.55,24,6))
        # 1% metal film: blue body, five bands.
        add("blue insulation",bevel(disk(2.3,6),.35))
        for z,mat in zip((.9,1.7,2.5,3.3,4.9),("brown insulation",K,K,"brown insulation","brown insulation")):
            add(mat,ring(2.34,2.3,.4,z))
    elif k.startswith("jumper-"):
        length = 100 if k=="jumper-10cm" else 200
        add("red insulation",disk(1.3,length-24,12))
        for z in (0,length-12):
            add(K,box(2.54,2.54,12,z).cut(box(1.2,1.2,12,z)))
            add(S,box(1,1,11,z+.5).cut(box(.7,.7,11,z+.5)))
    elif k=="inline-5x20":
        add(K,bevel(disk(11,35,-17.5),.7))
        for z in (-8,2):
            add(K,ring(13,11,6,z))
        for sign in (-1,1):
            add("red insulation",disk(3,85,17.5 if sign>0 else -102.5))
    elif k=="blxa-5x20":
        add(K,box(26,9,3),box(25,8,10,3).edges("|X and >Z").fillet(2).cut(box(23,6,9,3)))
        for x in (-10,10):
            add(S,box(.5,2,4,-4,x),box(2,5,7,3,x).cut(box(2,4,6,4,x)))
    elif k in ("starter-breadboard","pi-kit-breadboard"):
        count = 63 if k=="starter-breadboard" else 30
        length=count*2.54+4
        add(W,box(length,54,6).edges("|Z").fillet(1))
        # Repeated recessed contact banks around the center channel.
        for side in (-1,1):
            for y in (9,22):
                tracks=5 if y==9 else 2
                bank=box(length,tracks*2.54,2,6,0,side*y)
                pts=[(x,side*y+v) for x in rows(count,2.54) for v in rows(tracks,2.54)]
                holes=cq.Workplane().pushPoints(pts).rect(1.1,1.1).extrude(2).translate((0,0,6))
                add(W,bank.cut(holes))
            add(red if side>0 else blue,box(length-2,.45,.1,8,0,side*24))
    elif k=="microbit-breakout":
        pcb(58,32,black,3)
        add(K,box(52,6,12,1.6,0,9).cut(box(50,2,9,5,0,9)))
        for x in rows(25,2.0):
            add(G,box(1,3,.2,1.6,x,4))
        for y in (-9,-6,-3):
            add(K,box(45,2.54,2.5,1.6,0,y))
            for x in rows(17,2.54):
                add(G,box(.64,.64,6,4.1,x,y))
    elif k in ("micro-rover","mecanum-pico"):
        rover=k=="micro-rover"
        w,d=(66,79) if rover else (100,165)
        pcb(w,d,black,5,5)
        for side in (-1,1):
            for y in ([0] if rover else [-52,52]):
                x=side*(w/2+10)
                def wheel(shape):
                    return shape.rotate((0,0,0),(0,1,0),90).translate((x,y,-8))
                radius=15 if rover else 26
                add(K,wheel(ring(radius*2,radius*1.45,16,-8)))
                add(W,wheel(disk(radius*1.45,14,-7)))
                add("yellow nylon",box(16,26,13,-13,side*(w/2-10),y))
                if not rover:
                    for j in range(8):
                        roller=disk(9,23,-11.5).rotate((0,0,0),(0,1,0),side*40).translate((0,27,0))
                        add(B,wheel(spin(roller,j,8)))
        if rover:
            add(black,box(52,42,1.6,14))
            for x in rows(5,5):
                for y in rows(5,5):
                    add(red,box(2,2,1,15.6,x,y))
            for x in rows(4,40):
                if abs(x)<30:
                    add(P,ring(5,2.5,12.4,1.6).translate((x,0,0)))
        else:
            add(green,box(21,51,1.6,8))
            add(K,box(8,8,1,9.6))
            for x in (-9,9):
                add(K,box(2.54,50,6.4,1.6,x))
        add(blue,box(45,2,20,2,0,d/2-3))
        for x in (-13,13):
            add(A,ring(16,13,12).rotate((0,0,0),(1,0,0),-90).translate((x,d/2-2,12)))
    else:
        raise ValueError(k)


def eagle_board(k):
    """Use EAGLE dimension-layer curves, holes, pad patterns and placements.

    Package bodies approximate the installed parts. Coordinates stay in the
    board's native XY frame, with +Z on the component side.
    """
    import xml.etree.ElementTree as ET
    import re
    file = root / ".product-cache" / (k + ".brd")
    board = ET.parse(file).find(".//board")
    edges = []
    for line in board.findall('./plain/wire[@layer="20"]'):
        a,b = [cq.Vector(float(line.get("x"+i)),float(line.get("y"+i)),0) for i in "12"]
        angle = math.radians(float(line.get("curve",0)))
        if angle:
            chord = b-a
            mid = (a+b)*.5 + cq.Vector(chord.y,-chord.x,0)*(.5*math.tan(angle/4))
            edges.append(cq.Edge.makeThreePointArc(a,mid,b))
        else:
            edges.append(cq.Edge.makeLine(a,b))
    outline = cq.Wire.assembleEdges(edges)
    pcb = cq.Solid.extrudeLinear(outline,[],cq.Vector(0,0,1.6))
    drills = [disk(float(h.get("drill")),2,-.2,float(h.get("x")),float(h.get("y"))).val()
              for h in board.findall("./plain/hole")]
    packages = {(lib.get("name"),pkg.get("name")):pkg for lib in board.findall("./libraries/library")
                for pkg in lib.findall("./packages/package")}
    for element in board.findall("./elements/element"):
        key = element.get("package")
        pkg = packages[element.get("library"),key]
        rot = element.get("rot","R0")
        angle = float(rot.split("R")[-1])
        bottom = "M" in rot
        x,y = float(element.get("x")),float(element.get("y"))

        def position(obj):
            if bottom:
                obj = obj.rotate((0,0,0),(0,1,0),180)
            return obj.rotate((0,0,0),(0,0,1),angle).translate((x,y,0 if bottom else 1.6))

        def place(mat,*objects):
            add(mat,*(position(o) for o in objects))

        for land in pkg:
            if land.tag not in ("hole","pad","smd"):
                continue
            u,v = float(land.get("x")),float(land.get("y"))
            if land.tag=="smd":
                dx,dy = float(land.get("dx")),float(land.get("dy"))
                if land.get("rot","") in ("R90","R270"):
                    dx,dy = dy,dx
                place(G if "PAD" in key else "solder",box(dx,dy,.045,0,u,v))
            else:
                drill = float(land.get("drill"))
                drills.append(position(disk(drill,2,-1.8,u,v)).val())
                diameter = float(land.get("diameter",drill+.65))
                if diameter>drill:
                    place(G,ring(diameter,drill,.06).translate((u,v,0)))
        passive = re.match(r"(?:C|R|M|LED)(0402|0603|0805|1206|1210)",key)
        if passive:
            w,d = {"0402":(1,.5),"0603":(1.6,.8),"0805":(2,1.25),
                   "1206":(3.2,1.6),"1210":(3.2,2.5)}[passive[1]]
            mat = "ceramic" if key.startswith("C") else W if key.startswith("LED") else K
            place(mat,box(w,d,min(d,1.6),.045))
        elif key.startswith("JST_"):
            n = int(key[5])
            pitch = 2 if "PH" in key else 1.5
            width = n*pitch+2
            if key[4]=="S":
                housing = box(width,7,5).cut(box(width-1,6,3.8,.6,0,1))
                place(W,housing)
                for u in rows(n,pitch):
                    place(G,box(.45,5,.45,2,u,.3))
            else:
                place(W,box(width,4.6,6).cut(box(width-1,3.6,5,1)))
                for u in rows(n,pitch):
                    place(G,box(.5,.5,4,1,u))
        elif key=="XT30P":
            shape = box(10.2,5.2,10).edges("|Z").chamfer(.55)
            for u in (-2.5,2.5):
                shape = shape.cut(disk(3,10,0,u))
                place(G,ring(3,2,9.7).translate((u,0,0)))
            place("yellow nylon",shape)
        elif key in ("XT30PW_MALE","XT90PW-M"):
            large = key=="XT90PW-M"
            w,h,p,l = (21,10,10.9,22) if large else (13.3,5,5,14)
            shell = box(w,l-2,h,0,0,l/2+1).cut(box(w-1.5,l*.62,h-1.1,.55,0,l*.72))
            place("yellow nylon",shell.edges("|Y").chamfer(.35))
            for u in rows(2,p):
                place(G,disk(4 if large else 2,l-1).rotate((0,0,0),(1,0,0),-90).translate((u,0,h/2)))
        elif key=="2X20FLIP":
            header = box(50.8,5.08,8.5)
            for u in rows(20,2.54):
                for v in (-1.27,1.27):
                    header = header.cut(box(1,1,5,3.5,u,v))
            place(K,header)
        elif key.startswith(("M2.5","SHORT","1X")) or "PAD" in key or "NOPASTE" in key:
            continue
        else:
            pads = pkg.findall("./smd")
            if not pads:
                continue
            xs = [float(p.get("x")) for p in pads]
            ys = [float(p.get("y")) for p in pads]
            w = max(1.1,max(xs)-min(xs))
            d = max(1.1,max(ys)-min(ys))
            if "QFN50P700" in key:
                w=d=7
            elif key=="SOP_ADVANCE_8":
                w,d=5,6
            elif key=="SOIC8":
                w,d=4.9,3.9
            elif key.startswith("IND_"):
                w=d=10 if "10165" in key else 4
            h = 2 if key.startswith("IND_") else 1.15
            place(K,bevel(box(w,d,h,.05),.1))
    bodies["black solder mask"].append(pcb.cut(*drills))


def order_model(k):
    if k == "mj5208":
        # MJ5208.stp, copyright 2021 Rüdiger Koch-Kukies, Apache-2.0.
        # Keep the full assembly, including individual windings and bearings.
        import hashlib
        source = root / ".product-cache/MJ5208.stp"
        if not source.exists():
            source = Path.home() / "Downloads/MJ5208.stp"
        assert hashlib.sha256(source.read_bytes()).hexdigest() == "f26041477da8875f1ccbda5b4c2b0d22303fa121b8ce0edb8fd3d230037399a9"
        solids = cq.importers.importStep(str(source)).solids().vals()
        assert len(solids) == 242
        for i, solid in enumerate(solids):
            mat = S
            if i in (0, 237):
                mat = "black anodized aluminum"
            elif 25 <= i < 217:
                mat = "copper"
            elif i in (217, 218, 238):
                mat = B
            elif i >= 239:
                mat = K
            bodies[mat].append(solid)
    elif k == "moteus-c1":
        solids = cq.importers.importStep(str(root / ".product-cache/moteus-c1-populated.step")).solids().vals()
        assert len(solids) == 320
        for i,solid in enumerate(solids):
            b = solid.BoundingBox()
            if i in (6,7) and not solid.isValid():
                # Heal the two XT30 contact bends from the KiCad STEP export.
                repaired = solid.fix()
                assert repaired.isValid() and repaired.Volume() > 0
                bodies[G].append(repaired.translate((-150,100,0)))
                continue
            mat = S
            if i == 319:
                mat = "black solder mask"
            elif i == 8:
                mat = "yellow nylon"
            elif i in range(2,8):
                mat = G
            elif b.zlen > 2.5 and b.xlen > 3:
                mat = W
            elif b.zlen > .7:
                mat = "ceramic" if max(b.xlen,b.ylen)<3.5 else K
            bodies[mat].append(solid.translate((-150,100,0)))
    elif "pcbUrl" in order_parts[k]:
        eagle_board(k)
    elif "stepUrl" in order_parts[k]:
        import hashlib
        row = order_parts[k]
        path = root / ".product-cache" / row.get("stepFile", row["stepUrl"].split("/")[-1])
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"Run python3 tools/cache-shop-orders.py to restore {path.name}")
        solids = cq.importers.importStep(str(path)).solids().vals()
        # Seeed photos: machined aluminium output face, black anodized housing.
        # Solids starting above this plane form the output flange and rotor.
        flange = {"robstride-02": -6.5, "robstride-03": 20, "robstride-05": 18.5}.get(k)
        if k == "robstride-02":
            # Single-solid export: split at the flange line. The split also
            # rebuilds two unorientable planar faces.
            original = solids[0]
            solids = original.split(cq.Face.makePlane(400, 400, basePnt=(0, 0, -6))).Solids()
            assert all(s.isValid() for s in solids)
            assert len(solids) == 2
            assert math.isclose(sum(s.Volume() for s in solids), original.Volume(), rel_tol=1e-6)
        for solid in solids:
            size = solid.BoundingBox()
            material = "black anodized aluminum" if size.xlen > 40 else S
            if flange is not None:
                material = (
                    "stainless steel" if solid.Volume() < 300
                    else A if size.zmin >= flange
                    else "black anodized aluminum"
                )
            if row["supplier"] == "mjbots":
                material = "black polymer"
                solid = solid.rotate((0,0,0), (1,0,0), 90)
            bodies[material].append(solid)
    elif k in ("xt30u-f", "xt30u-m"):
        power_plug("xt30", k.endswith("-f"))
    elif k == "gh-wire-20cm":
        add("red insulation", disk(1, 192, 4))
        add(S, disk(.35, 4), box(.8,.7,4,196).cut(box(.52,.46,4,196.5)))
    elif k == "gh7":
        crimp_housing(7,1.25,5,3.35)
    elif k == "ph3-30cm":
        signal_cable(3,2,300,7,4.5,[K,"blue insulation","green insulation"])
    elif k == "ga12-n20":
        def can(z, height):
            return disk(12, height, z).intersect(box(13, 10, height, z))
        add(K, can(0, 2))
        add(S, can(2, 15), disk(5, 1, 26))
        add(S, disk(3, 9.3, 27).cut(box(4, 1, 8.3, 28, 0, 1.5)))
        for x in (-4.5, 4.5):
            add("copper", box(.4, 2, 3, -3, x))
            add(P, disk(1.6, 6, 18.5, x, 2.8))
        for z in (17, 24.5):
            plate = box(12, 10, 1.5, z).edges("|Z").fillet(.8)
            for x in (-4.5, 4.5):
                plate = plate.cut(disk(1.6, 2, z, x))
            add(P, plate)
        for i, x in enumerate((-2, 1.8, -1.5, 0)):
            add(P, disk(6.2, 1.15, 18.5 + 1.5*i, x))
            add(S, disk(2, .35, 19.65 + 1.5*i, x))
    elif k == "mg90s":
        for z,h in [(0,3),(3.1,14.9),(18.1,3.9)]:
            add(K, box(22,12,h,z).edges("|Z").fillet(.8))
        for sign in (-1,1):
            x=sign*14
            add(K, box(5,12,2,16,sign*13.5).cut(disk(2.3,2,16,x)).cut(box(2,1,2,16,sign*15)))
            for y in (-4.4,4.4):
                add(S,disk(1.8,.25,-.25,sign*9.6,y))
        add(K,disk(11.8,6,22,-5).union(disk(5.6,6,22,1)))
        add(P,ring(4,1.8,4,28).translate((-5,0,0)))
        for i in range(20):
            add(P,spin(box(.25,.3,3.8,28.1,2.12),i,20).translate((-5,0,0)))
        # Beffkkip label wrap, single-arm horn (one of three supplied) and the
        # brown/red/orange lead, drawn 60 mm (listed 250 mm) to a 3-pin Dupont.
        add("magenta label",box(22.2,12.2,8,6))
        horn = disk(7,1.6,32,-5).union(box(4,16,1.6,32,-5,8).edges("|Z").fillet(1.9))
        add(W,horn.cut(disk(1,2,32,-5,13)))
        for y,mat in zip(rows(3,1.1),("brown insulation","red insulation","orange insulation")):
            add(mat,disk(1,60).rotate((0,0,0),(0,1,0),90).translate((11,y,4)))
        add(K,box(14,7.6,2.54,4-1.27,78,0).rotate((78,0,4),(78,1,4),0))
    elif k in ("coin-1020", "coin-1030"):
        h = 2 if k=="coin-1020" else 3
        # Black coated steel can, foam adhesive pad, red/blue leads.
        add(B,bevel(disk(10,h-.35,.35),.14))
        add("black foam",disk(9.8,.35))
        add(K,box(1.4,2.4,.8,.4,5.7))
        for y,mat in [(-.45,"blue insulation"),(.45,"red insulation")]:
            for x,d,l,m in [(6.4,.6,11,mat),(17.4,.3,2,"copper")]:
                add(m,disk(d,l).rotate((0,0,0),(0,1,0),90).translate((x,y,.8)))
    elif k == "drv8833":
        pcb=box(16,18,1.6)
        for y in (-7.62,7.62):
            for x in rows(6,2.54):
                pcb=pcb.cut(disk(1.6,1.6,0,x,y))
                add(G,ring(1.6,1,1.7,-.05).translate((x,y,0)))
        add(K,pcb)
        add(K,bevel(box(6,4.4,1.2,1.7),.15))
        for sign in (-1,1):
            for x in rows(8,.65):
                add("solder",box(.3,1.1,.35,1.6,x,sign*2.75))
            for y in (-3,0,3):
                add("ceramic",box(2,1.3,.85,1.6,sign*6,y))
    elif k == "rgb-led-5mm":
        add("polycarbonate",disk(5.8,1).union(disk(5,5,1)).union(cq.Workplane().sphere(2.5).translate((0,0,6))))
        for x,l in zip(rows(4,1.27),(15,17,14,13)):
            add(S,box(.45,.45,l,-l,x))
    elif k == "rubycon-1000uf":
        add(K,bevel(disk(12.5,19.6,.2),.4))
        add(A,disk(11,.2,19.8).cut(box(10,.2,.15,19.9)).cut(box(.2,10,.15,19.9)))
        add("rubber",disk(10,.2))
        for x,l in [(-2.5,8),(2.5,11)]:
            add(S,disk(.6,l,-l,x))
        add(W,ring(12.55,12.5,18,1).intersect(box(4,3,18,1,-6)))
    elif k in ("fuse-f5al","fuse-t2al"):
        # Nickel-plated caps, glass tube. Fast-blow: straight wire;
        # slow-blow: wire spiral on a fibre core.
        add("nickel",bevel(disk(5,5),.15),bevel(disk(5,5,15),.15))
        add("polycarbonate",ring(4.5,3.7,10,5))
        if k=="fuse-f5al":
            add("copper",disk(.18,10,5))
        else:
            add("tan polymer",disk(.9,10,5))
            add("copper",cq.Workplane("XZ").center(.55,5.2).circle(.12).sweep(
                cq.Workplane().add(cq.Wire.makeHelix(.8,9.4,.55).translate((0,0,5.2))),isFrenet=True))
    else:
        catalog_electronics(k)


def generate(k):
    if kit_parts(k):
        return
    if k in order_notes:
        return order_model(k)
    if k == "17hs4401":
        motor()
    elif k.startswith(("ruthex", "ktehloy")):
        insert(k)
    elif k.startswith(("nut-", "washer-", "lock-", "flat-", "socket-", "tap-", "mount-", "csk-", "button-")):
        fastener(k)
    elif k.startswith("t-nut-m5"):
        tnut(k)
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


# Interface facts shown under each component in the shop, ahead of the
# finish and the overall CAD size. Sources: listing drawings and photos.
NOTES = {
    "nema17-l": "31 mm M3 pattern, Ø22 bore, 30 mm axis height · 2 × 4.3 × 34 mm slots 30 mm apart · 3 mm steel",
    "nema23-l": "47.14 mm pattern, Ø6 holes, Ø39 bore, 39 mm axis height · 2 × 5 × 46.5 mm slots 42 mm apart · 3 mm steel",
    "ender-mount": "31 mm M3 pattern, Ø23 bore · 2 × Ø5.5 countersunk holes 36 mm apart in a 22 mm rear block · Ø7 driver access",
    "17hs4401": "31 mm M3 pattern, Ø22 × 2 boss, Ø5 D-shaft 24 mm · 6-pin PH2.0 socket",
    "buck-5v": "22 × 17 PCB, 4 corner pads",
    "esp32-breakout": "2 × 19 female headers 25.4 mm apart · 2 × 19 screw terminals, 3.5 mm pitch · 4 × Ø3 holes",
    "unit-b08d5zd528": "51.5 × 28.3 PCB · 2 × 15 pins, 2.54 pitch, rows 25.4 apart · micro-USB · EN/BOOT",
    "esp32s-38": "2 × 19 pins, rows 22.86 apart · micro-USB",
    "unit-b07bnd65c8": "StepStick 15.24 × 20.32 · 2 × 8 pins, rows 12.7 apart",
    "unit-b0b3884kgs": "StepStick 15.24 × 20.32 · 2 × 8 pins, rows 12.7 apart",
    "stepstick-heatsink": "9 × 9 base, 4 fins · adhesive thermal pad",
    "unit-b0cm3c8kft": "23 × 23 PCB, 4 × Ø2.7 holes on 15 · 3 + 4 pads, 2.54 pitch",
    "encoder-magnet": "Diametrically magnetised disc",
    "unit-b06xcwhy1b": "6.35 × 0.8 mm tab receptacle · 16-14 AWG · fully insulated",
    "unit-b096f1bj7c": "One 7.1 g segment, 19 × 12 × 3 mm, on 0.8 mm foam tape",
    "gt2-spring": "0.8 mm wire, Ø6 coil, 16 mm legs with hooked tips",
    "gt2-pulley": "20T, 16 mm flanges, 5 mm bore, 2 × M3 set screws",
    "gt2-idler": "20T toothed idler, 5 mm bore",
    "gt2-belt": "2 mm pitch, 6 mm wide",
    "t-nut-m5": "Drop-in hammer nut for 6 mm slot",
    "t-nut-m5-zinc": "Drop-in hammer nut for 6 mm slot",
    "t-nut-m5-slide": "Slide-in nut, 6 mm guide rib",
    "unit-b08sk2lnnv": "Ø14 × 7, 8 mm bore · M4 cup-point set screw",
    "pivot-shaft": "Ø8 h6 hardened",
    "608-2rs": "8 × 22 × 7 · rubber seals",
    "terminal-2": "5.0 mm pitch, 10 mm tall",
    "terminal-3": "5.0 mm pitch, 10 mm tall",
    "header-male": "40 pins, 2.54 pitch · tinned",
    "header-female": "40 sockets, 2.54 pitch, 8.5 mm tall · tinned",
    "stepper-lead": "PH2.0 6-pin to XH2.54 4-pin, black/green/red/blue",
    "xh2-lead": "XH2.54 2-pin to tinned ends",
    "unit-b087n4gy8z": "GH1.25 crimp one end, Dupont female crimp the other",
    "jumper-10cm": "Male pin to female socket, 2.54 Dupont",
    "jumper-20cm": "Male pin to female socket, 2.54 Dupont",
    "B0747MW9RX-male": "MR30 · 3 poles, 3.5 mm pitch · black rear sleeve",
    "B0747MW9RX-female": "MR30 · 3 poles, 3.5 mm pitch · black rear sleeve",
    "B0893CGLP7-male": "XT90-S anti-spark · Ø4.5 bullets, 11 mm pitch",
    "B0893CGLP7-female": "XT90-S · Ø4.5 sockets, 11 mm pitch · green stripe",
    "fuse-f5al": "5 × 20 mm · 5 A fast-blow, 125 V",
    "fuse-t2al": "5 × 20 mm · 2 A slow-blow, 250 V",
    "gt2-clamp": "Single centre hole, toothed grip at both ends",
    "unit-b0bghm898b": "50 × 50 × 6 plate · 4 × Ø15 V-wheels · 26.5 mm overall height",
    "rail-2040": "Project STEP V-slot profile",
}
for n in range(2, 11):
    NOTES[f"gh{n}"] = f"{n} poles, 1.25 mm pitch"
for v, n in (("412", 2), ("413", 3), ("415", 5)):
    NOTES[f"wago-{v}"] = f"{n} ports, 0.2-4 mm² · levers on top"
NOTES["wago-2401"] = "Inline splice, 1 lever per side, 0.2-4 mm²"
HEADS = {"socket": "ISO 4762 socket head", "button": "ISO 7380 button head", "csk": "ISO 10642 countersunk",
         "flat": "ISO 7046 countersunk Phillips", "mount": "pan-head Phillips", "tap": "Ø6 washer-head Phillips, tapping"}


def describe(k):
    """Finish · interface facts · overall CAD size, e.g. for the shop subtitle."""
    shapes = [s for parts in bodies.values() for s in parts]
    bb = cq.Compound.makeCompound(shapes).BoundingBox()
    size = " × ".join(f"{v:.1f}".removesuffix(".0") for v in sorted((bb.xlen, bb.ylen, bb.zlen), reverse=True))
    main = max(bodies, key=lambda m: sum(s.Volume() for s in bodies[m]))
    fact = NOTES.get(k, "")
    m = re.match(r"([a-z]+)-m([\d.]+)(?:x(\d+))?", k, re.I)
    if m and m.group(1).lower() in HEADS and not fact:
        fact = HEADS[m.group(1).lower()] + (f", {m.group(3)} mm under head" if m.group(3) else "")
        if m.group(1) == "button" or (m.group(1) == "socket" and m.group(2) == "5"):
            fact = HEADS["button"] + f", {m.group(3)} mm under head"
    if k in order_notes:
        note = order_notes[k].rstrip(".")
        return f"{note} · {size} mm overall"
    if k.startswith("rail-") and k != "rail-2040":
        fact = "Seekliny packing-list photo, nominal slot hardware"
    return " · ".join(x for x in (main[0].upper() + main[1:], fact, size + " mm overall") if x)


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
        rec["note"] = describe(k)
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
    if kit_parts(k):
        return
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
            # Belt tensioner torsion spring: 0.8 mm wire, 2.5 turns of Ø6 OD,
            # two 16 mm legs about 70 degrees apart, hooked tips grip the belt.
            wire = 0.8
            coil = cq.Workplane("XZ").center(2.6, 0).circle(wire / 2).sweep(
                cq.Workplane().add(cq.Wire.makeHelix(1.0, 2.5, 2.6)), isFrenet=True
            )
            add(S, coil)
            for z, angle in [(0, -35), (2.5, 35)]:
                leg = disk(wire, 16).rotate((0, 0, 0), (0, 1, 0), 90).translate((0, 0, 0))
                hook = disk(wire, 2.2).translate((16, 0, 0))
                add(S, leg.union(hook).translate((2.6, 0, z)).rotate((0, 0, 0), (0, 0, 1), angle))
        else:
            # Zeelo kit photo: one screw between opposing 2 mm pitch grip zones.
            plate = box(40, 9, 2).edges("|Z").fillet(0.25).cut(disk(4.5, 3))
            plate = plate.cut(cq.Solid.makeCone(2.25, 2.5, 0.25, (0, 0, 1.75)))
            for side in [-1, 1]:
                for i in range(7):
                    tooth = (
                        box(1.1, 9, 0.65, 2, side * (7 + i * 2))
                        .edges("|Y and >Z")
                        .fillet(0.24)
                    )
                    plate = plate.union(tooth)
            add(A, plate)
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
    elif k.startswith(("B0893CGLP7-", "B0747MW9RX-")):
        power_plug("xt90" if k.startswith("B089") else "mr30", k.endswith("female"))
    elif k.startswith("B08H7WZJND-"):
        female = k.endswith("female")
        crimp_housing(2,2,7,4,female)
        for x,mat in zip(rows(2,2),[K,"red insulation"]):
            add(mat,disk(1.1,65,7,x))
            if not female:
                add(S,box(.55,.55,9,-2,x))
        if not female:
            add(W,box(5,4,3,-3).cut(box(4.25,3.25,3,-3)))
    elif k.endswith(("-male", "-female")):
        female = k.endswith("female")
        h = 8 if female else 2.5
        body = box(40*2.54+.1,2.54,h).edges("|Z").chamfer(.38)
        for x in rows(40,2.54):
            body = body.cut(box(.95,.95,h+1,0,x))
            add("solder",box(.64,.64,5 if female else 12,-3,x).faces(">Z").chamfer(.14))
        add(K,body)
    elif k == "dupont":
        block = box(10.16,2.54,7)
        for x in rows(4,2.54):
            block = block.cut(box(1.6,1.55,7,0,x))
            add(G,box(1.3,1.3,5,1,x).cut(box(.9,.9,5,1,x)))
        add(K,block)
    elif k in ("jst-xh", "unit-b0dkbg1hp1"):
        if k == "jst-xh":
            crimp_housing(4,2.5,7,5)
        else:
            crimp_housing(4,1.25,5,3.35)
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
            add("nickel", box(0.5, 3, 5, -5, x))
    elif k == "unit-b0bghm898b":
        qwork()
    elif k == "unit-b08sk2lnnv":
        add(
            "stainless steel",
            bevel(ring(14, 8, 7), 0.3).cut(
                cq.Workplane("XZ").center(0, 3.5).circle(2).extrude(8)
            ),
        )
        add(
            B,
            disk(4, 3)
            .cut(hexagon(2, 2, 1.5))
            .rotate((0, 0, 0), (1, 0, 0), 90)
            .translate((0, -4, 3.5)),
        )
    elif k == "encoder-magnet":
        # Nickel-plated diametric NdFeB disc.
        add("nickel", bevel(disk(5, 2), 0.08))
    elif k == "unit-b096f1bj7c":
        # One ¼ oz segment (7.1 g zinc-coated steel, 3 mm thick); strips of 12
        # share black foam tape and a blue peel liner.
        add("zinc", bevel(box(19, 12, 3, 0.9), 0.35))
        add("black foam", box(19.5, 12, 0.8, 0.1))
        add("blue film", box(19.5, 12, 0.1, 0))
    elif k.startswith("filament"):
        # SUNLU: black plastic spool. COMTREE refill: brown cardboard spool.
        # ZIRO Cool Daybreak: clear spool, matte peach/mint/cream colour shift.
        spool = {"filament-b07xg3rm58": K, "filament-b0glz1l676": "cardboard", "filament-b0dpmcptwb": "polycarbonate"}[k]
        add(spool, ring(200, 52, 3), ring(200, 52, 3, 60), ring(94, 52, 57, 3))
        mats = {
            "filament-b07xg3rm58": ["black PLA"],
            "filament-b0glz1l676": ["black ABS"],
            "filament-b0dpmcptwb": ["peach PLA", "cream PLA", "mint PLA", "cream PLA"],
        }[k]
        add(mats[0], ring(181, 94, 57, 3))
        for i in range(32):
            add(mats[i * len(mats) // 32], bevel(ring(184, 181, 1.74, 3 + i * 1.75), 0.45))
    elif k == "unit-b06xcwhy1b":
        # Fully insulated female disconnect for a 6.35 × 0.8 tab, 16-14 AWG:
        # brass receptacle with two rolled lips inside a translucent blue sleeve.
        add(P, box(7.2, 0.4, 8, 0, 0, 0))
        for x in (-3.1, 3.1):
            add(P, box(1, 1.6, 8, 0, x, 1).edges("|Z").fillet(0.45))
        add(P, ring(3.6, 2.9, 6.5, 8.4))
        sleeve = box(8.4, 4.4, 9.5, -0.6, 0, 0.8).edges("|Z").fillet(1.2).cut(box(7.4, 3.4, 9.6, -0.7, 0, 0.8))
        barrel = cq.Workplane().add(cq.Solid.makeCone(3.0, 3.4, 4, cq.Vector(0, 0, 8.9))).union(disk(6.8, 8.6, 12.9))
        add("clear blue vinyl", sleeve.union(barrel).cut(disk(3.1, 13, 8.9)))
    elif k == "unit-b00ijfumuq":
        add(
            "tan polymer",
            cq.Workplane().add(cq.Solid.makeCone(6, 3, 22)).cut(disk(4.8, 15)),
        )
        for x in [-6, 6]:
            add("tan polymer", box(4, 2, 8, 0, x))
    elif k == "unit-b07rzxsjbm":
        # Black expandable PET braid: ribbed to read as woven, Ø8 nominal.
        add("black PET braid", ring(8, 7.2, 55))
        for z in rows(36, 1.5):
            add("black PET braid", ring(8.4, 7.6, 0.7, 27.5 + z))
    elif k == "unit-b0bg6v4hv4":
        # 2:1 polyolefin assortment: one 40 mm piece of each colour and size class.
        for i, (od, mat) in enumerate([(1.5, K), (2.5, "red insulation"), (3.5, "blue insulation"), (5, "yellow insulation"), (7, "green insulation"), (10, "polycarbonate"), (13, K)]):
            add(mat, ring(od, od - 0.5, 40).translate((sum([1.5, 2.5, 3.5, 5, 7, 10, 13][:i]) + 3 * i, 0, 0)))
    else:
        # Hookup wire: one 40 mm sample per colour in the pack, 3-4 mm
        # stripped tinned ends. Core Ø, insulation OD, colours from listings.
        core, od, colours = WIRES[k]
        for x, mat in zip(rows(len(colours), od + 1), colours):
            add("solder", disk(core, 40, 0, x))
            add(mat, ring(od, core, 33, 3).translate((x, 0, 0)))


RAINBOW = ["red insulation", K, "yellow insulation", "green insulation", "blue insulation", "white insulation"]
WIRES = {
    "unit-b08d6d1tkh": (0.25, 0.58, ["green insulation", "red insulation", "white insulation", "blue insulation", "yellow insulation", K]),
    "unit-b0bj86d1q3": (0.25, 0.56, ["red insulation", "orange insulation", "yellow insulation", "green insulation", "blue insulation", "purple insulation", "white insulation", K]),
    "unit-b07hgt44xy": (0.64, 1.7, ["red insulation", K]),
    "unit-b01kcpl3z8": (1.02, 2.3, ["red insulation", K]),
    "wire-16": (1.29, 3.0, ["red insulation", K]),
    "wire-16-kit": (1.29, 3.0, RAINBOW + ["orange insulation", "purple insulation"]),
}


def crimp_pin(kind, z=0, flip=False):
    """Bare tin-plated crimp terminal along +Z from z. Returns the solid."""
    w, l = {"gh": (0.8, 4.2), "xh": (1.6, 7.5), "dupont-f": (1.35, 7.2), "dupont-m": (1.35, 7.2)}[kind]
    body = box(w, w, l * 0.55, 0).cut(box(w - 0.3, w - 0.3, l * 0.55, 0.15))
    barrel = box(w * 1.2, w * 0.8, l * 0.45, l * 0.55).cut(box(w, w * 0.6, l * 0.45, l * 0.55, 0, w * 0.12))
    pin = body.union(barrel)
    if kind == "dupont-m":
        pin = pin.union(box(0.64, 0.64, 6, -6))
    if flip:
        pin = pin.rotate((0, 0, 0), (1, 0, 0), 180)
    return pin.translate((0, 0, z))


def kit_parts(k):
    """Pack accessories added from listing photos. Returns True if handled."""
    if k == "stepstick-heatsink":
        # 9 × 9 × 5 aluminium pin-fin sink with thermal tape.
        add(A, box(9, 9, 1.2, 0.2))
        for x in rows(4, 2.3):
            add(A, box(1.1, 9, 3.8, 1.4, x))
        add("blue film", box(9, 9, 0.2))
    elif re.fullmatch(r"header-m\d+", k):
        n = int(k[8:])
        add(K, box(n * 2.54, 2.54, 2.5).edges("|Z").chamfer(0.3))
        for x in rows(n, 2.54):
            add("solder", box(0.64, 0.64, 11.5, -3, x).faces(">Z or <Z").chamfer(0.12))
    elif re.fullmatch(r"gh\d+", k):
        crimp_housing(int(k[2:]), 1.25, 5, 3.35)
    elif k in ("gh-terminal", "xh-terminal", "dupont-terminal"):
        add("solder", crimp_pin({"gh-terminal": "gh", "xh-terminal": "xh", "dupont-terminal": "dupont-f"}[k]))
    elif k == "unit-b087n4gy8z":
        # Pre-crimped 20 cm silicone lead: GH1.25 terminal one end, 2.54 Dupont
        # female terminal the other. Housings ship loose.
        add("solder", crimp_pin("gh", -4.2), crimp_pin("dupont-f", 200, True).translate((0, 0, 7.2)))
        add("red insulation", disk(0.95, 196, 2))
    elif k.startswith("jumper-"):
        # 22 AWG ribbon jumper, male pin one end, female socket the other.
        length = 100 if k == "jumper-10cm" else 200
        add("red insulation", disk(1.3, length - 28, 14))
        for z, male in ((0, True), (length - 14, False)):
            add(K, box(2.54, 2.54, 14, z).cut(box(1.3, 1.3, 14.2, z - 0.1)))
            add("solder", crimp_pin("dupont-m" if male else "dupont-f", z + 3.5))
    elif k == "xh2-lead":
        # Control lead: XH2.54 2-pin plug to tinned ends, red/black, 30 cm.
        crimp_housing(2, 2.5, 7, 5, True)
        for x, mat in zip(rows(2, 2.5), ("red insulation", K)):
            add(mat, disk(1.3, 290, 7, x))
            add("solder", disk(0.6, 4, 297, x))
    elif k == "power-lead-fork":
        # Bed/PSU lead: 18 AWG red and black, insulated fork lugs one end,
        # tinned ends the other, 30 cm.
        for x, mat, lug in ((-2, "red insulation", "red insulation"), (2, K, "blue insulation")):
            add(mat, disk(2.3, 290, 0, x))
            add("solder", disk(1, 5, 290, x))
            fork(lug, x, 0)
    elif k in ("fork-lug-red", "fork-lug-blue"):
        fork("red insulation" if k.endswith("red") else "blue insulation", 0, 0)
    elif k == "stepper-lead":
        # 17HS4401 lead: PH2.0 6-pin motor plug (4 populated) to XH2.54 4-pin,
        # black/green/red/blue, 1 m.
        crimp_housing(6, 2, 6, 4.5, True)
        before = {mat: len(parts) for mat, parts in bodies.items()}
        crimp_housing(4, 2.5, 7, 5, True)
        for mat, parts in bodies.items():
            parts[before.get(mat, 0):] = [
                p.rotate((0, 0, 0), (0, 1, 0), 180).translate((0, 0, 1000)) for p in parts[before.get(mat, 0):]
            ]
        for x, mat in zip(rows(4, 2), (K, "green insulation", "red insulation", "blue insulation")):
            add(mat, disk(1.1, 1000 - 13, 6, x))
    else:
        return False
    return True


def fork(mat, x, z):
    # Insulated fork lug for #6/M3.5 studs, opening toward -Z.
    tongue = box(6, 0.8, 9, z - 9, x).cut(box(3.6, 1, 5, z - 9.1, x)).edges("|Y").fillet(0.4)
    add("solder", tongue)
    add(mat, cq.Workplane().add(cq.Solid.makeCone(2.3, 2.9, 8, cq.Vector(x, 0, z))).cut(disk(2.4, 8.2, z - 0.1, x)))


if __name__ == "__main__":
    build()
    import subprocess
    subprocess.run(["bun", str(Path(__file__).with_name("sync-motors.ts")), *sys.argv[1:]], check=True)
