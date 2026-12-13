"""Restore public reference photos and pinned vendor CAD for shop-orders.json."""

from pathlib import Path
import hashlib
import json
import urllib.request
import subprocess
import tempfile
import re
from urllib.parse import quote

root = Path(__file__).resolve().parents[1] / "boundary"
cache = root / ".product-cache"
cache.mkdir(exist_ok=True)


def fetch(url, dest, valid):
    if dest.exists() and valid(dest.read_bytes()):
        return
    with urllib.request.urlopen(url, timeout=45) as response:
        data = response.read()
    if not valid(data):
        raise ValueError(f"Unexpected content for {dest.name}")
    dest.write_bytes(data)


def restore_pcb(row):
    """Recreate manufacturing sources used in preference to envelope STEP files."""
    model = row["model"]
    url = row["pcbUrl"]

    def matches(data):
        return hashlib.sha256(data).hexdigest() == row["pcbHash"]

    if model != "moteus-c1":
        fetch(url, cache / (model + ".brd"), matches)
        return

    target = cache / "moteus-c1-populated.step"
    if target.exists():
        return
    # r1.2 uses the shared component library in hw/c1/3d. Resolve all
    # KIPRJMOD references within the temporary project, never in the caller's.
    kicad = Path("/Applications/KiCad/KiCad.app/Contents")
    library = kicad / "SharedSupport/3dmodels"
    with tempfile.TemporaryDirectory() as tmp:
        board = Path(tmp) / "moteus_c1.kicad_pcb"
        fetch(url, board, matches)
        text = board.read_text()
        models = Path(tmp) / "3d"
        models.mkdir()
        for name in set(
            re.findall(r'\$\{KIPRJMOD\}/3d/([^/"]+\.(?:step|stp))"', text, re.I)
        ):
            source = url.split("/r1.2/")[0] + "/3d/" + quote(name)
            fetch(source, models / name, lambda d: d.startswith(b"ISO-10303-21"))
        board.write_text(
            text.replace("${KICAD6_3DMODEL_DIR}", str(library)).replace(
                '.wrl"', '.step"'
            )
        )
        output = Path(tmp) / "mjc1.step"
        subprocess.run(
            [kicad / "MacOS/kicad-cli", "pcb", "export", "step", "-o", output, board],
            check=True,
        )
        target.write_bytes(output.read_bytes())


for row in json.loads((root / "shop-orders.json").read_text()):
    if row.get("pcbUrl"):
        restore_pcb(row)
    elif url := row.get("stepUrl"):
        fetch(
            url,
            cache / row.get("stepFile", url.split("/")[-1]),
            lambda data: hashlib.sha256(data).hexdigest() == row["sha256"],
        )

for row in json.loads((root / "shop-orders.json").read_text()):
    if url := row.get("galleryPdf"):
        # Seeed embeds its original gallery and dimensional drawing in the
        # product PDF. Extract by image index, skipping logos and duplicates.
        images = row["referenceImages"]
        if all((cache / (i + ".jpg")).exists() for i in images):
            continue
        pdf = cache / (row["sku"] + ".pdf")
        fetch(url, pdf, lambda data: data.startswith(b"%PDF"))
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["pdfimages", "-png", pdf, Path(tmp) / "view"], check=True)
            for image, index in zip(images, row["galleryPages"], strict=True):
                subprocess.run(
                    [
                        "magick",
                        Path(tmp) / f"view-{index:03d}.png",
                        "-quality",
                        "95",
                        cache / (image + ".jpg"),
                    ],
                    check=True,
                )
        continue
    for image in row.get("referenceImages", []):
        try:
            fetch(
                row.get("imageUrls", {}).get(
                    image, f"https://m.media-amazon.com/images/I/{image}.jpg"
                ),
                cache / (image + ".jpg"),
                lambda data: data.startswith(b"\xff\xd8")
                and data.endswith(b"\xff\xd9"),
            )
        except (OSError, ValueError) as exc:
            print(row["sku"], exc)
