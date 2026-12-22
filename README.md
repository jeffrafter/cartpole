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
| `sketches/` | ESP32 firmware. Needs the CartpolePolicy library, see below |
| `simulation/` | MuJoCo model, training and policy export. Start with [QUICKSTART](simulation/QUICKSTART.md) |
| `simulation/calibrated/` | Self-contained version trained with the measured pivot friction |
| `data/` | Free swing and rail map recordings from the rig, with their fits |
| `boundary/` | Boundary assemblies and the cart-pole's own printed parts |
| `step/`, `bambu/` | STEP exports and print projects |
| `kicad/`, `schematic/` | wiring |
| `tools/` | assembly, drive and controller scripts (`cad.py` holds the CadQuery helpers) |
| `gym/` | first Gymnasium cart-pole experiments |
| `docs/` | balancing and assembly plans |

The cart-pole's own CAD is in git. `boundary/hardware/` is not: treat it like `node_modules` and restore it with `bom install`. Open `boundary/Cartpole NEMA.bdy` for the full assembly.

Boundary stores absolute paths for linked parts, so Refresh Linked Components needs this repo at the path where the assembly was last saved.

## Firmware

In Arduino IDE choose **Sketch → Include Library → Add .ZIP Library…** and pick `simulation/calibrated/quiet-export/CartpolePolicy.zip`, then upload `sketches/cartpole`.
