"""CadQuery helpers for the cart-pole's own parts. Dimensions in mm.
Shared hardware comes from boms.bot via `bom install`; its generators live in boms/bom/registry/tools.
"""

from pathlib import Path
from io import BytesIO
import math
import cadquery as cq

root = Path(__file__).resolve().parents[1] / "boundary"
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
