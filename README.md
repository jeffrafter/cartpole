# cartpole

A cart-pole balancing robot: a NEMA 17 belt drive on a 1 m 2040 rail, an ESP32 controller and an AS5600 pole encoder.

This is a [boms.bot](https://boms.bot) project. The parts list, supplier packs and shared hardware models live there, and `bom.json` lists what this robot uses.

```sh
bom install          # shared hardware models → boundary/hardware/
bom install --cad    # also STEP and GLB
bom build            # resolve parts to supplier packs → bom.lock
bom shop             # open the parts list on boms.bot
```

Get the CLI from the boms repo (`cd bom/cli && bun link`). Run `bom install` before opening the assemblies in `boundary/`, since they link to `boundary/hardware/*.bdy`.

| | |
|---|---|
| `boundary/` | Boundary assemblies and the cart-pole's own printed parts |
| `tools/` | assembly, drive and controller scripts (`cad.py` holds the CadQuery helpers) |
| `simulation/`, `gym/` | MuJoCo model, training and policy export |
| `kicad/`, `schematic/` | wiring |
| `sketches/` | ESP32 firmware |
