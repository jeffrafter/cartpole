"""Export colored STEP assemblies and tessellate the saved STEP for the shop."""

import json
import sys
from io import BytesIO
from pathlib import Path
import cadquery as cq

root = Path(__file__).resolve().parents[1] / "boundary/hardware"
out = root / "cad"
out.mkdir(exist_ok=True)
for rec in json.loads((root / "boundary-library.json").read_text())["components"]:
    key = rec["id"]
    if len(sys.argv) > 1 and key not in sys.argv[1:]:
        continue
    model = cq.Assembly(name=key)
    for f in json.loads((root / rec["file"]).read_text())["snapshot"]["features"]:
        rgb = f["stepMetadata"]["colors"][0]["rgb"]
        body = cq.Shape.importBrep(BytesIO(f["content"].encode()))
        model.add(body, name=f["name"], color=cq.Color(*rgb, 1.0, True))
    step = out / (key + ".step")
    model.export(str(step))
    saved = cq.Assembly.load(str(step))
    assert len(saved.toCompound().Solids()) == len(model.toCompound().Solids()), key
    saved.export(
        str(out / (key + ".glb")),
        exportType="GLTF",
        tolerance=0.09 if key == "mj5208" else 0.025,
        angularTolerance=0.42 if key == "mj5208" else 0.13,
    )
    print(key, flush=True)

import subprocess
subprocess.run(["bun", str(Path(__file__).with_name("sync-motors.ts")), *sys.argv[1:]], check=True)
