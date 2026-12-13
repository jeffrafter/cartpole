# bom.shop catalog audit — CAD, materials, descriptions

Audit date: 2026-12-12. Scope: all 92 products served at `http://127.0.0.1:8794/shop`
(`tools/bom-registry.ts` → `tools/shop.ts`), components in
`boundary/hardware/boundary-library.json`, geometry from `tools/detailed_hardware.py`,
photos in `boundary/.product-cache/`.

Method: for each product, the cached listing photos were placed next to the
rendered thumbnail of every component in its pack (`boundary/hardware/thumbnails/*.png`)
and compared by eye. The listing text was then checked for dimensions, counts and finishes.

Severity: **P1** = wrong part or wrong colour that someone would notice at a glance ·
**P2** = right part, wrong or missing feature, finish, or pack contents ·
**P3** = polish.

## 0. Implementation status (2026-12-12)

Done in `tools/hardware.py`, `tools/detailed_hardware.py`, `tools/shop.ts`, `boundary/shop-orders.json`
and `boundary/bom-catalog.json`, then regenerated (library, B-reps, STEP/GLB, thumbnails):

- **Finish per pack.** New ids where packs disagree: `nut-m4-zinc` + `mount-m3`/`mount-m4` (Onyehn),
  `nut-m4-black`, `t-nut-m5-zinc`, `*-ss` Ender hardware. `FINISH`/`PREFIX_FINISH` in
  `detailed_hardware.py` set M2.5 + M4 kits to 304 stainless, M3/M5/countersunk/tapping to black zinc,
  and Onyehn screws to zinc. Metal colours are now neutral greys (steel no longer renders light blue).
- **Head styles.** ISO 4762 socket, ISO 7380 button, ISO 10642 hex countersunk, ISO 7046 Phillips
  countersunk, pan-head Phillips, and Ø6 washer-head tapping screws, each sized from the ISO tables.
- **Exact pack counts** from the listing size tables: Ktehloy (15 sizes, 400), Hapric M3 (8 lengths +
  200 nuts + 200 washers), Fgruh M4 (7 lengths; m4x30 was not in the box), Taiss M5 (hammer + sliding
  nuts), Hapric M2.5 (8 lengths + nuts, flat and lock washers), LBY (10 sizes × 100), WAGO, headers,
  ESP32 ×3, NEMA23 + 16 screws, Onyehn per-bracket fixings, MOSFET ×2.
- **Rebuilt geometry:** heated-bed MOSFET, 150 W boost, Ender mount (CNC block + hardware), NEMA23
  bracket (seller drawing), ESP32 breakout terminals, ESP32 DevKit V1 details, GT2 torsion spring,
  female spade, wheel-weight segment, PET braid, heat-shrink set, filaments (cardboard refill, ZIRO
  pastel on clear spool), coin motors, MG90S (label, horn, lead), fuses (nickel caps, slow-blow spiral),
  MR30 rear sleeve, resistor (blue metal film), tinned headers and wire ends, multi-colour wire kits,
  GH→Dupont lead, M-F jumpers, RobStride machined-aluminium output faces.
- **New pack accessories:** StepStick heatsinks, 6/7-pin headers, GH 2-10P housings + terminal,
  Dupont/XH terminals, 17HS4401 1 m lead, MOSFET leads and fork lugs, split lock washers, M2.5/M3 washers.
- **Component notes** are generated: main finish · interface facts (`NOTES`) · overall CAD size.
- **Listing copy** is normalised at render time (`listingCopy` in `shop.ts`): no glyphs or 【】,
  restored spaces at joins, sentence-cased ALL-CAPS labels, bullets as a list, duplicate description
  sentences dropped, dash-separated specs as a list, curated notes shown first, empty listings hidden.

- **Remaining "Qty ?"** (20 rows): spools, assortments and kit parts whose listing gives no per-item
  count (wire spools, heat-shrink, sleeving, Dupont/XH crimp kit, GH housings in the lead kit, jumpers).

- **Kept for existing links:** `boundary/Cartpole NEMA.bdy` links `tap-M2.6` and `socket-m4x30`.
  `tap-M2.6` is now the LBY M2.6 × 10 entry. `socket-m4x30` has **no source**, because the Fgruh box
  stops at 25 mm, so the NEMA design needs another M4 × 30 source or a shorter bolt.

Decided against / not possible:
- **mjbots connector STEPs** (`XT30PW-M`, `Amass_XT30UPB-F`, `XT90PW-M`, `SM07B-GHS`, `S3B-PH`) are PCB
  and right-angle variants or headers, not the solder-cup plugs and crimp housings in these packs.
  Swapping them in would make the CAD *less* accurate, so they stay as dimension references.
- **moteus c1** keeps the populated KiCad export: it has more detail than the mechanical STEP
  (`mjb7.step`). For r4.11, `pcbUrl` takes precedence, so the r4.5 `stepUrl` is never imported.
- **Raspberry Pi boards.** The public Zero W candidate contained only a PCB and a fitted
  header. The Pi 4 candidate omitted most surface packages. The shop uses the
  [Pi 4B drawing](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf)
  and [Zero drawing](https://datasheets.raspberrypi.com/rpizero/raspberry-pi-zero-mechanical-drawing.pdf)
  for outlines, hole patterns and port centers. The two Pi 4 RAM variants share one layout.
  The Zero W has 40 open plated holes. All three show the board only. Connector internals,
  wireless parts and small component placements are illustrative.
- **Board checks.** Run `uv run --python 3.12 --with cadquery==2.8.0 tools/check-shop-boards.py`
  after rebuilding these Pi boards and the two power modules. It verifies board centering,
  drill sizes and positions, solid validity and interference between modeled parts.
- **WAGO and Omron** vendor CAD sits behind their download portals and was not fetched.
- The thumbnail renderer has no transparency, so water-clear LED lenses still read as milky.

---

## 1. Systemic problems (fix these first; each one clears many rows below)

### 1.1 Finish is decided by size, not by product (P1)
`fastener()` hard-codes `"zinc" if d == 4 else B`, and `flat-*` is always `S`.
Each component id has one material, and several packs share ids:

| Component | Current finish | Packs that use it and what their photos show |
|---|---|---|
| `socket-m2.5`, `nut-m2.5` | black oxide / steel | B0DPX1WG4R: **304 stainless** |
| `mount-m3` | black oxide | B07D7P2DC3: **bright zinc/silver** |
| `socket-m3x*`, `nut-m3` | black oxide | B0D3X5CT2J: black zinc ✔ · B07D7P2DC3 nut: silver |
| `socket-m4x*`, `nut-m4`, `washer-m4` | "zinc" | B0FG2D92BV: **304 stainless** (close) · B0CCPJTVL1 nut: **black** |
| `flat-m4x*` | steel | B0CCPJTVL1: **black** |
| `tap-M2.3`, `tap-M2.6` | zinc | B08QF455PJ: **black** |

**Fix:** derive the finish from the pack. Either (a) add a material suffix to the ids
(`nut-m4-ss`, `nut-m4-black`) and point each pack at its own variant, or
(b) add a `finish` override to the `hardware-packages.json` edges and let the
generator emit one file per (id, finish) pair. (a) is simpler and keeps one STEP per id.

### 1.2 Pack contents stop at the "hero" part (P2)
Accessories that appear in the photos and packing lists are missing:
washers, lock washers, heatsinks, header strips, set screws, cables, lugs, horns.
They matter in assemblies because they change stack heights and clearances.
See the per-product rows below for each one.

### 1.3 "Qty ?" where the listing states the count (P2)
30 packs have a `null` quantity. The counts appear in the photos or bullets for these:
B0CLKDPN65 (size table), B0FG2D92BV (30/25/20/20/20/10/10/10 + 130 nuts + 140 + 140 washers),
B0DZHKXHL5 (40 × M5×8, 40 × M5×10, 25 × M5×12, 65 washers, 40 silver + 25 black T-nuts, 40 sliding nuts),
B0CCPJTVL1 (25 per length, 125 nuts), B0D3X5CT2J, B0DPX1WG4R, B08QF455PJ (100 per size),
B0BN6MBR7X (25/25/25/15), B01MQ48T2V (10 + 10), B07C4V3DCB (2 boards per pack), B09ZQFWRJJ.

### 1.4 Generic component subtitles (P3)
89 of 150 components have the note `Illustrative dimensions · verify before fabrication · <material>`.
The L-bracket's note is the model to follow: `Steel · 31 mm pattern, Ø22 opening, 30 mm axis height`.
Every note should give the finish, the key interface dimensions, and the overall height.

### 1.5 Description formatting (P2)
In `shop.ts`, `text = bullets + description` goes into one `<p style="white-space:pre-line">`. The scraped text has these problems:
- **Missing spaces at joins**: `Features:The`, `popularchoices`, `3.3VGND: Power GroundOut:`
  (B08SMFM3Z6, B0CM3C8KFT, B08D5ZD528, …: 13 listings with run-on text)
- **Description repeats the bullets** word for word (B0CM3C8KFT, B0BG6V4HV4, B0893CGLP7)
- **Marketing glyphs**: `💎【…】：`, `🌟`, fullwidth `，：Ｍ` (B07D7P2DC3, B0CM3C8KFT, B0CLKDPN65, B07XG3RM58, …)
- **ALL-CAPS lead-ins** (B096F1BJ7C: `PRECISE 1/4 OZ SEGMENTS:`)
- **Empty** listings: B07FZBZGZD (Omron SS-5GL2) and B0FX9SN3NG (carbon tube) show the
  disclosure but nothing in it
- Curated `detail` (shop-orders.json) is shown only when there is no Amazon cache, so the
  useful engineering note is hidden for every Amazon item that has one

**Fix (in `shop.ts`, at render time; leave the cache files raw):**
1. `normalize(s)`: strip emoji (`\p{Extended_Pictographic}`), turn `【X】：` into `X:`,
   NFKC-fold fullwidth characters, add a space after `[.:;,]` when it is followed by a capital letter,
   and collapse repeated whitespace.
2. Split each bullet at its first `:`. Render the part before it as `<b>Label</b>` in sentence case,
   and lowercase it when the whole lead-in is uppercase.
3. Render bullets as a `<ul>`. Split the description into sentences and drop any sentence
   that already appears in a bullet. Show the description only if anything is left.
4. Put the curated `detail` first, as a "Notes" line above the listing text.
5. Hide the "Listing description" disclosure when it would be empty.

### 1.6 Vendor CAD available but not used (P2)
| Product | Vendor source | Status |
|---|---|---|
| moteus c1 | `mjbots/moteus hw/c1/r1.2/20240305-moteus-c1-r1_2.step` (linked from mjbots.com product page) | Fetched as `mjb7.step` but **unused**; generator imports a local `moteus-c1-populated.step`. Decide which is canonical; prefer the official file and keep the populated one only if it has more detail. |
| moteus r4.11 | No r4.11 STEP published. `stepUrl` points at **r4.5** mechanical STEP; the model is built from r4.11 `controller.brd` | OK. Remove or relabel the r4.5 `stepUrl` so nobody mistakes it for the r4.11 board. |
| power_dist r4.5b | Only r4.3b mechanical STEP exists | OK (EAGLE r4.5b). |
| pi3hat r4.5 | Google Drive STEP (mjb6) + EAGLE | OK. |
| **XT30U-M / XT30PW-M** | `mjbots/moteus hw/c1/3d/XT30PW-M.step` | Hand-modelled today. Use the vendor STEP for the PCB variant. |
| **XT30U-F** | `mjbots/moteus hw/mjpower-ss/3d/Amass_XT30UPB-F.step` | Same. Note that it is the PCB-mount body; the solder-cup U-F differs only in its contacts. |
| **XT90 male** | `mjbots/moteus hw/mjpower-ss/3d/XT90PW-M.step` | Use it as the reference for the B0893CGLP7 body proportions. |
| **JST GH 7-pin** | `mjbots/moteus hw/c1/3d/SM07B-GHS-TB…STEP` (header). Housing GHR-07V-S from jst.com | Hand-modelled `gh7`. |
| **JST PH 3-pin** | `hw/c1/3d/S3B-PH-SM4-TB…step` (header) | Use it for the `ph3-30cm` cable ends. |
| RobStride 02/03/05 | Seeed STEP already imported | **Material mapping is wrong**; see §2. |
| MJ5208 | Community STEP (Apache-2.0), already imported | The mjbots.com page was rate-limited (HTTP 429); re-check it for an official file. |
| Raspberry Pi 4 / Zero W | Raspberry Pi mechanical drawings | Detailed board models with approximate packages. |
| WAGO 221-412/413/415/2401 | wago.com product pages have STEP | Hand-modelled; housing finish is also wrong. |
| Omron SS-5GL2 | omron components site has CAD | Hand-modelled, fine. Low priority. |

Generator hook: everything above fits the existing `stepUrl` + `sha256` path in
`order_model()`. For Amazon packs, add the same keys to `bom-catalog.json` rows (or a
`vendorStep` map) and teach `cache-shop-orders.py` to fetch them.

### 1.7 Tooling note
No Foundation MCP was connected in this session. This audit used the server code,
`/renders/*.png` (the same files the site serves) and the cached photos. A live UI check
(dialog bounds text, CAD viewer orientation) still needs doing in Foundation.

---

## 2. Per-product findings

✔ = matches the photos well enough · items in **bold** are what to change.

### Mechanical
| SKU | Product | Findings | Sev |
|---|---|---|---|
| B07D7P2DC3 | Onyehn NEMA17 L-bracket | Bracket matches the drawing (51 × 51 face, 31 pattern, Ø22, slots 4.3 × 34 at ±15, 9 from end, 3 mm). **`mount-m3` should be zinc/silver, not black.** **Add the triangular side gussets/welds shown in photo 3.** Qty: 4 screws + 4 nuts per bracket (verify). Description has 🌟 glyphs. | P1 |
| B09QMGVX45 | Ender 3 Z metal mount | **Wrong part.** The CAD is a sheet L-bracket; the product is a **black-anodized CNC aluminium block**: a 42 × 42 motor face with a Ø22 boss bore and 31 mm M3 pattern, sitting on a thick base with a chamfered lower face that bolts flat to 2040 with M5. **Add the included M3 socket/countersunk screws, M5 countersunk screws and M5 drop-in T-nuts.** | P1 |
| B0CCJC73D5 | NEMA23 L-bracket ×4 | Shape ✔ (drawing 65 × 65, Ø38 bore, 47.14 pattern, 2.6 in slot). **Add 4 × M5 screws per bracket** (photo shows 16). | P2 |
| B0DY7FKZSV | Seekliny 2040 | ✔ (vendor drawings already used) | – |
| B0BGHM898B | QWORK V-wheel plate | ✔ (50 × 50 × 6, 15 mm wheels) | – |
| B08SMFM3Z6 | Zeelo GT2 set | **Pulleys/idlers render white.** Use aluminium and darken the render so machined Al does not read as nylon. **`gt2-spring` is the wrong shape:** it is a C-clip, and the photos show a **wire torsion spring** (two coil turns, 2 legs with hooks, ~0.8 mm wire). Clamp ✔. Description is 1.6 k chars of run-on text. | P1 |
| B0BNL57QGL | 8 × 150 shaft | ✔ | – |
| B09PKD8QZZ | 608-2RS | ✔ (black rubber seals) | – |
| B08SK2LNNV | 8 mm collars | **Finish is nickel/stainless (warm silver).** **Add an M4 × 4 black cup-point set screw seated in the radial hole.** Ø14 × 7 per drawing ✔. | P3 |
| B0FX9SN3NG | Carbon tube 8 × 6 × 600 | ✔ shape. **Empty listing text**; write a `detail`. | P3 |
| B0CXP6992R | Carbon rod 8 × 300 | ✔ | – |
| B096F1BJ7C | Wheel weights | **Single slab.** Model a **strip of 12 × ¼ oz segments** (each ~19 × 12 × 3 mm, with a 1 mm V-groove between segments) on a 0.8 mm black foam adhesive layer and a blue peel tab. Finish: zinc-coated steel. | P2 |
| B07RZXSJBM | PET braided sleeving | **Renders as a translucent tube.** It should be a black PET braid: model it as a tube with a diamond knurl, or at least as a black/`PET` colour. | P1 |
| B0BG6V4HV4 | Heat-shrink 900 pcs | **One clear tube.** The kit is 12 sizes in black/red/blue/yellow/green/clear. Make it a representative set of 6 colours × 3 diameters, or keep one tube and make it black. | P2 |
| Filaments ×3 | SUNLU / COMTREE / ZIRO | SUNLU ✔ (black spool). **COMTREE is a refill on a brown cardboard spool**, not the black plastic flanged spool shown. **ZIRO "Cool Daybreak" is pastel peach/mint/cream** on a **clear/white spool**; the CAD is solid purple. | P1 |

### Fasteners and inserts
| SKU | Product | Findings | Sev |
|---|---|---|---|
| B07YSV66Y5 | ruthex M4 × 8.1 | ✔ | – |
| B0CLKDPN65 | Ktehloy 400 | Shape ✔. Fill in the quantities from the size table. Description has 【】. | P2 |
| B0DZHKXHL5 | Taiss M5 T-nut kit | Button heads ✔. **Two T-nut types:** drop-in "hammer" nuts (silver 40 + black 25) **and** sliding rectangular nuts (40); only one is modelled. | P2 |
| B0FG2D92BV | Fgruh M4 stainless | **Stainless, not zinc** (see 1.1). **Add spring lock washer `lock-m4`.** The title says 535 pcs but the name says 490. **Sizes on the box are 6/8/10/12/16/20/25**; the pack lists **m4x30**, which the box does not show. Verify. | P2 |
| B0CCPJTVL1 | M4 countersunk Phillips | **All black** (screws and nuts). The current CAD is bright steel. | P1 |
| B0D3X5CT2J | Hapric M3 black | ✔ colour. **Add `washer-m3` (200 pcs).** | P2 |
| B0DPX1WG4R | Hapric M2.5 stainless | **Screws render black and should be stainless.** Only 1 length is modelled; the box has 4/5/6/8/10/12/16/20 (8 sizes). **Add flat and lock washers.** | P1 |
| B08QF455PJ | LBY M2.3/M2.6 self-tapping | **Head style and colour are wrong.** The title says *truss / wafer / pan-washer head*, and the photos show **black** flanged pan heads. CAD is a bright pan head with no flange. Lengths: 4/6/8/10/12 for each diameter (from the bullets). | P1 |

### Connectors, wire, crimp
| SKU | Product | Findings | Sev |
|---|---|---|---|
| B0BN6MBR7X | WAGO 221 | **Housing should be transparent polycarbonate**; the CAD is opaque white. On the 412/413/415 the levers sit up and hinge on the wire-entry side, and the test-probe slots are on top. The **2401 is an inline splice**: 1 lever at each end, entries opposite. | P1 |
| B0C6PM9KGY | Dupont + JST-XH crimp kit | Housings ✔. **Add the female/male Dupont crimp terminals and the XH crimp terminal** (they set the plug length). The tool can stay out of CAD. | P3 |
| B087N4GY8Z | GH1.25 → Dupont leads | **A single red wire with two black ends.** Should be a 20 cm wire with a **white GH 1.25 terminal (bare crimp) at one end** and a **black 1-pin Dupont housing with female 2.54 socket** at the other. The kit also has 2–6P GH housings (white) and 1–6P Dupont housings (black), in 6 colours. | P1 |
| B0DKBG1HP1 | GH1.25 housings | Shape ✔ (white). Check scale: GH pitch 1.25, housing depth 4.25, height 3.0. The render looks XH-like. **Add the crimp terminal.** | P2 |
| B01MQ48T2V | 2.54 headers | **Pins are tinned silver** in the photos; CAD is gold. Qty 10 + 10. | P3 |
| B07H5G7GC6 | KeeYees 5 mm terminals | ✔ (blue, 5.0 pitch; photo drawing gives 1.5 × 1.0 × 0.7 cm for the 2-pole, so check the CAD height against 10 mm). | – |
| B08H7WZJND | Molex 51005/51006 | ✔ | – |
| B06XCWHY1B | Female spade 16–14 AWG | **Wrong part.** The CAD is a yellow block. The product is a **fully insulated blue female quick-disconnect for a 6.35 × 0.8 mm tab** (body ~22 mm long, Ø6.5 insulated barrel, nylon/vinyl translucent blue). | P1 |
| B0893CGLP7 | XT90-S | Shapes are close. The **male (anti-spark) has a green stripe** on the female housing ✔, and the male is plain. Use the `XT90PW-M.step` proportions (21.2 × 10.6 body, Ø4.5 bullets). | P3 |
| B0747MW9RX | MR30 | **Missing the black rear shroud/cap** (every photo shows it). Housing is a 3-pin D-shape. Use the drawing in photo 2 (15.40/13.45 dims). | P2 |
| B00IJFUMUQ | IDEAL Twister | ✔ | – |
| B09ZQFWRJJ | Hosyond Dupont jumpers | **Single red wire.** These are 40-way **rainbow ribbon** jumpers (M-M, M-F, F-F). At minimum, model each variant's end genders correctly. | P2 |
| B08D6D1TKH | Treedix 30 AWG | **Tinned (silver) conductor**, 0.58 mm OD; the CAD has copper ends. 6 colours. | P3 |
| B0BJ86D1Q3 | Jessinie wire-wrap | **8-colour rainbow on one spool**, tinned. | P3 |
| B07HGT44XY / B01KCPL3Z8 / B01MCRY7OT / B01M7NWX7A | BNTECHGO silicone | ✔ red. Ends should be **tinned**. B01M7NWX7A is a multi-colour kit. | P3 |
| jst-ph3-cable-30cm | mjbots PH3 cable | Wires are **black/blue/green twisted**; the CAD is one teal wire. | P3 |
| xt30u-f / xt30u-m / gh7 / gh-wire-20cm | mjbots | ✔ shapes. Swap in the vendor STEP (§1.6). | P3 |

### Electronics
| SKU | Product | Findings | Sev |
|---|---|---|---|
| **B07C4V3DCB** | **FYSETC heated-bed MOSFET** | **See §3.1.** Heatsink should be **black finned**, not aluminium. Model the **TO-247 MOSFET bolted to the sink**. Terminals should be **two black high-current 2-pos screw blocks** on one long edge ("HOT BED" / "+DC IN −"); the CAD has green ones on the short ends. Add a **white XH2.54 2-pin "Control In"** and 4 corner holes. **Pack = 2 boards + 2 XH leads + 4 power leads + 4 fork lugs.** | P1 |
| B08D5ZD528 | ESP32 DevKit V1 (30-pin) | **The module can renders light blue** and should be silver. **Missing micro-USB, EN/BOOT buttons, and blue/red LEDs.** Size 51.5 × 28.3, height with pins 15. | P1 |
| B07BND65C8 | A4988 | ✔ board. **Add 5 aluminium heatsinks** (9 × 9 × 5 finned, silver). | P2 |
| B0B3884KGS | DRV8825 | ✔. **Add the heatsinks**, which appear in the photos. | P2 |
| B0CM3C8KFT | AS5600 | Board ✔. **The magnet is a nickel 6 × 2.5 diametric disc** and reads silver, not white plastic. **Add the 7-pin header**. | P2 |
| B07FZBZGZD | Omron SS-5GL2 | ✔ shape. **Lugs should be silver-plated.** **Empty listing text.** | P3 |
| B088B756MY | 17HS4401 | ✔. **Add the 6-pin JST-PH-to-XH lead** (red in the photos, 1 m). | P3 |
| B0BFRR3Y4G | GA12-N20 | ✔ | – |
| B01JY3H4MA | MG90S | **Missing the magenta label wrap, the 3-wire brown/red/orange lead (25 cm) and its Dupont 3-pin, and the horn set.** | P2 |
| B073YFR5WR / B07Q1ZV4MJ | Coin vibration motors | **Top is black**, not silver. Leads are **red/blue**. | P1 |
| B07S4FVY9M | DRV8833 (HW-627) | Board is **rectangular, not square** (~18.5 × 16). **Add the 2 × 6-pin header strips**. | P2 |
| B07QV5VS5W / B0CFF4ZKPS | Freenove rovers | Representative ✔. | – |
| B00L3HXG00 | Resistor kit | **Metal-film 1% has a blue body**; the CAD is tan (carbon). | P2 |
| B005VMDROS | RGB LED | **Water-clear lens**; the CAD is diffused. | P3 |
| B0079WI37Y | SainSmart SSR | ✔ | – |
| B00IJXZQ7C | FT232RL | ✔ | – |
| B081CSJV2V | NodeMCU ESP8266 | **The ESP-12E can should be silver** (the CAD is light blue). | P2 |
| B01MATM4XF / B06W54L7B5 / B081GHXJ57 / B09BC1N9LL | Starter kits | Representative component only. Fine, but say so in the note. | P3 |
| **B09PYW1HC9** | **KeeYees ESP32 38-pin breakout** | **Missing the 2 × 19 green 3.5 mm screw terminals** along both long edges (the main feature). Female headers ✔. Add 4 × M3 corner holes and the power LED. | P1 |
| B07QCP2451 | ESP32S 38-pin | ✔ | – |
| B0748MPQT4 | Pi Zero W kit | Updated Zero W board with unpopulated GPIO, mini HDMI, micro USB, camera connector and microSD. Accessories excluded. | P3 |
| B07V5JTMV9 / B08957PMS2 | Pi 4 kits | Updated Pi 4B board with stacked USB, Ethernet, headers and edge connectors. Accessories excluded. | P3 |
| B08Y674Z6F | 5 V buck | ✔ | – |
| B08X2MFS6S | IR modules | ✔ layout. **The transmitter LED is water-clear.** | P3 |
| B06XYNDRGF | EK8460 | ✔ | – |
| B0FVG77HZV | Rubycon 1000 µF | ✔ | – |
| B01GRIQBRY | 150 W boost | **See §3.2.** PCB should be **red, not blue**. **Black finned heatsinks**, not grey blocks. Blue four-position block at one end. Add the **blue 3296 multi-turn trimmer** and a **yellow-taped toroid**. | P1 |
| B071G1L98V | Inline 5 × 20 holder | ✔ | – |
| B093FK3GB1 | BLX-A | ✔ | – |
| B07V5MYBL1 / B07X3GFV8K | 5 × 20 fuses | **Caps should be nickel silver** (they render blue-grey). The glass is fine. The T2AL should show a **spiral slow-blow element** and the F5AL a straight wire. | P3 |
| 100064875 / 100081690 / 100035437 | RobStride 02/03/05 | Vendor STEP ✔, but **`material = black anodized if xlen > 40` paints the machined aluminium output flange black**. Every photo shows a **bright aluminium output face** and black housing. Assign materials by face (output disk = `aluminum`, housing = `black anodized`). For RS-03, also check the rear cover connector (white/yellow XT30 + CAN). | P1 |
| power_dist-r4-5b / pi3hat-r4.5 / moteus-c1 / r4.11 devkit | mjbots | ✔ (EAGLE/KiCad). Devkit: the stand and aluminium plate are not modelled (note says so). The MJ5208 rotor photo is **silver/grey aluminium**, but the CAD uses `black anodized` on solids 0 and 237. Check which is right. | P2 |

---

## 3. Second pass — detail specs for the highest-value rebuilds

Dimensions marked ≈ come from photos or common clones and need checking with calipers.
All origins: PCB bottom at z = 0, board centred on XY.

### 3.1 FYSETC heated-bed MOSFET (heatbed-mosfet)
- PCB: black, ≈ 60 × 50 × 1.6. Four Ø3.2 holes ≈ 3.5 mm in from each corner, with white silkscreen rings.
- MOSFET: TO-247 (15.9 × 20.8 × 5.0 body, 3 legs through PCB), standing vertical on the
  short edge **opposite the terminals**. Its tab is bolted with an M3 screw through the heatsink.
- Heatsink: black anodized, ≈ 25 × 23 base, 34 tall, 6–7 fins on the side away from the FET.
- Power terminals: 2 × black 2-position high-current screw blocks, ≈ 9.5 mm pitch,
  ≈ 15 tall, wire entry facing the board edge, M3 slotted screws on top.
  Silk "HOT BED" and "+DC IN −".
- Control: JST XH 2-pin vertical, white, on the edge next to the FET, silk "Control In".
- 1 status LED and 2 SMD resistors near the XH connector.
- Pack (`hardware-packages.json`): `heatbed-mosfet` × 2; XH 2-pin to bare lead × 2;
  2-wire power lead (red/black) with fork lugs × 4; loose fork lugs (2 red, 2 blue) × 4.
- Note: `Black PCB · 60 × 50 · 4 × Ø3.2 corner holes · 2 × screw terminals 9.5 mm · XH2.54 control · ≈ 36 mm tall`

### 3.2 150 W boost converter (boost-150w)
- PCB: red, ≈ 65 × 36 × 1.6. 4 × Ø3 corner holes.
- Two long black finned extrusions along the PCB sides with bolted TO-220 packages. The illustrated overhang is estimated.
- Dark toroid with grouped copper turns. 2 × electrolytics Ø10 × 16.
- Blue 3296W trimmer (9.5 × 4.8 × 10) beside the toroid.
- One blue four-position 5 mm screw block at the short end opposite the trimmer, as shown in the Gowoops photo.
- Height ≈ 24.

### 3.3 Ender-3 Z metal mount (ender-mount)
- Black anodized 6061. The motor plate is 42 wide × ≈ 45 tall × 5 thick, with a Ø22 bore and 4 × Ø3.4 on 31 × 31.
- The base block bolts flat to the 2040 face with 2 × Ø5.5 countersunk holes on 20 mm centres.
  It has the stepped/chamfered underside shown in photo 6, and its "installation hole height"
  sets the motor axis ≈ 21 mm off the extrusion face.
- Pack: M3 × 8 socket × 4, M3 × 25 long × 2, M5 × 8 countersunk × 2, M5 drop-in T-nut × 2.

### 3.4 ESP32 38-pin breakout (esp32-breakout)
- Green PCB ≈ 72 × 60. 2 × 19-pin female headers 25.4 mm apart (fits ESP32S 38-pin).
- 2 × 19-way green 3.5 mm pitch screw terminals along the long edges, ≈ 7 × 8.5 × 7 each pole,
  wire entry facing outward.
- 4 × Ø3 corner holes. Power LED. 5 V/3V3/GND silk.

### 3.5 ESP32 DevKit V1 (unit-b08d5zd528)
- Black PCB 51.5 × 28.3. 2 × 15 male pins, 2.54 pitch, rows 25.4 apart, pins 11 below the board.
- WROOM-32 module 18 × 25.5 with a silver shield can 16 × 17.5 × 3.1. The antenna end overhangs the PCB edge, and its PCB is black with a gold trace.
- Micro-USB at the opposite end. EN/BOOT tact switches (3 × 4) on either side of the USB.
  AMS1117 (SOT-223) and CP2102 (QFN 5 × 5).
- Height over the pins: 15 (from the listing drawing, 0.59 in).

### 3.6 Coin motors, fasteners, sleeving: colour-only fixes
After §1.1, these are palette or material swaps only:
`coin-1020/1030` top → `black polymer`; `flat-m4*`, `tap-*`, `nut-m4` (black variant) →
`black oxide steel`; `socket-m2.5`, `nut-m2.5`, the stainless M4 set → `stainless steel`;
`mount-m3` → `zinc`; sleeving → `PET`; resistor body → `blue insulation`.

### 3.7 GT2 torsion spring (gt2-spring)
- 0.8 mm spring wire, 2 coils of Ø6 OD, 2 straight legs of 16 mm at ≈ 90°, each ending in a hook
  that grips a belt tooth. Finish: steel.

### 3.8 Female spade (unit-b06xcwhy1b)
- Brass receptacle for a 6.35 × 0.8 tab: 2 rolled lips, 7.2 wide, 8 long.
- Insulated barrel: translucent blue nylon, Ø6.8 OD at the wire end, 21.5 long overall,
  wire entry Ø3.0 (16–14 AWG).

### 3.9 RobStride material map
Use per-solid bounding boxes from the vendor STEP.
- The solid whose top face is coplanar with the output side **and** that contains the bolt circle → `aluminum`.
- The largest-volume shell → `black anodized aluminum`.
- Screws → `black oxide steel` (RS-05 shows silver screws on the output face, so use `stainless`).
- Connector housings → `yellow nylon` / `black polymer`.

---

## 4. Suggested order of work

1. **Description normaliser** in `shop.ts` (§1.5). Self-contained; fixes 40+ listings.
2. **Material variants** (§1.1) + colour-only swaps (§3.6). This clears about 12 P1 rows with no new geometry.
3. **Wrong-part rebuilds**: heatbed MOSFET, Ender mount, female spade, ESP32 breakout terminals,
   GH→Dupont lead, gt2-spring, boost converter, WAGO transparency, RobStride materials.
4. **Vendor STEP swaps**: XT30 ×2, XT90, GH7/PH3 headers, Pi 4 / Zero, WAGO, moteus-c1 canonical file.
5. **Pack completeness + quantities** (§1.2, §1.3): washers, heatsinks, headers, set screws, leads.
6. **Component notes** (§1.4): rewrite with finish · interface dims · height.
7. Regenerate (`uv run --python 3.12 --with cadquery==2.8.0 tools/detailed_hardware.py`,
   then `tools/component-thumbnails.ts`). Re-run the contact sheets, compare against photos, and click through in Foundation.
