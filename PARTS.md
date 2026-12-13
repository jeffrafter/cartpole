# Cartpole parts from Amazon orders

These are candidate parts from 481 order lines across 271 orders. Each listing appears once. Canceled lines are excluded. The order history identifies supplier packs, not installed quantities or remaining stock. The links use public product IDs.

Start with the June 17–18 cluster. The encoder, end switches, rail, gantry plate, belt, shaft, bearings, collars, tube and T-slot hardware were ordered together or a day apart. The August motor and driver match the [schematic](kicad/cartpole.kicad_sch).

## Motor mounts

The SIMAX3D motor is listed as 42 × 42 × 38 mm. Check bolt spacing, shaft opening and pulley alignment before choosing the model.

| Listing | Cartpole use or fit check |
|---|---|
| [Onyehn 42 mm stepper L-brackets with M3 hardware · 5](https://www.amazon.com/dp/B07D7P2DC3) | Best NEMA 17 candidate. Check the hole pattern. |
| [Ender 3 Z-axis metal stepper mount for 2040 extrusion](https://www.amazon.com/dp/B09QMGVX45) | Alternative for the 20 × 40 rail. Verify shaft orientation. |
| [NEMA 23 steel stepper motor mounting brackets · 4](https://www.amazon.com/dp/B0CCJC73D5) | Different motor frame. Keep out of the NEMA 17 assembly. |

## Filament

The [Bambu project](bambu/pole-mount.3mf) assigns the pole mount, cap and weight model to slot 1, blue Bambu PLA Basic. None of these orders identifies that exact spool. The project also lists black PLA, black ABS and translucent PETG profiles. The black ELEGOO PLA order was canceled.

| Listing | Cartpole use or fit check |
|---|---|
| [SUNLU black PLA · 1.75 mm, 1 kg](https://www.amazon.com/dp/B07XG3RM58) | Two order entries. Candidate for printed parts. |
| [COMTREE black ABS refill · 1.75 mm, 1 kg](https://www.amazon.com/dp/B0GLZ1L676) | Spool-less refill with RFID. |
| [ZIRO Cool Daybreak matte gradient PLA · 1.75 mm, 1 kg](https://www.amazon.com/dp/B0DPMCPTWB) | Another PLA option. |

## Heat-set inserts

Match the insert length and outside geometry to the printed hole. The same thread size can use different holes.

| Listing | Cartpole use or fit check |
|---|---|
| [ruthex RX-M4x8.1 brass heat-set inserts · 50](https://www.amazon.com/dp/B07YSV66Y5) | Most specific M4 listing for a reusable CAD model. |
| [Ktehloy brass heat-set insert assortment · 400](https://www.amazon.com/dp/B0CLKDPN65) | M2, M2.5, M3, M4, M5 and M6. Check each size separately. |

## Screws, nuts and rail hardware

The Taiss kit contains sliding T-nuts. I found no explicit T-stop listing. The two M4 kits use different head profiles.

| Listing | Cartpole use or fit check |
|---|---|
| [Taiss M5 sliding T-nuts, bolts and washers · 275](https://www.amazon.com/dp/B0DZHKXHL5) | 2020 extrusion kit with 8, 10 and 12 mm bolts. Check the 2040 slot. |
| [Fgruh M4 stainless socket-head screws, nuts and washers · 490](https://www.amazon.com/dp/B0FG2D92BV) | 6, 8, 10, 12, 16, 20, 25 and 30 mm. |
| [M4 countersunk Phillips screws and hex nuts · 275](https://www.amazon.com/dp/B0CCPJTVL1) | 6, 10, 12, 16, 18 and 20 mm. Check for countersinks. |
| [M3 black zinc socket screws, nuts and bolts · 600](https://www.amazon.com/dp/B0D3X5CT2J) | 6, 8, 10, 12, 16, 20, 25 and 30 mm. Motor bracket candidates. |
| [M2.5 stainless socket screws and nuts · 740](https://www.amazon.com/dp/B0DPX1WG4R) | Possible PCB mounting hardware. |
| [LBY M2.3 and M2.6 self-tapping screws · 1,000](https://www.amazon.com/dp/B08QF455PJ) | For compatible plastic bosses. |

## Connectors

Look for matching pin count, pitch and housing. Pack sizes describe what the listing contains.

| Listing | Cartpole use or fit check |
|---|---|
| [WAGO 221 lever connectors · 90](https://www.amazon.com/dp/B0BN6MBR7X) | 221-2401, 412, 413 and 415 splices. |
| [Taiss Dupont and JST XH crimp kit](https://www.amazon.com/dp/B0C6PM9KGY) | 600 Dupont and 560 XH pieces plus tool. |
| [JST GH-compatible 1.25 mm to Dupont 2.54 mm leads](https://www.amazon.com/dp/B087N4GY8Z) | 20 cm pre-crimped cables. |
| [JST GH-compatible 1.25 mm housings and terminals](https://www.amazon.com/dp/B0DKBG1HP1) | Small removable harnesses. |
| [OCR 2.54 mm breakaway headers · 20](https://www.amazon.com/dp/B01MQ48T2V) | 40-pin male and female strips. |
| [KeeYees 5 mm PCB screw terminals · 60](https://www.amazon.com/dp/B07H5G7GC6) | 50 two-pin and 10 three-pin blocks. |
| [OliYin Molex 51005/51006 2 mm leads · 10 pairs](https://www.amazon.com/dp/B08H7WZJND) | Two-pin harnesses. |
| [Female spade terminals · 16–14 AWG](https://www.amazon.com/dp/B06XCWHY1B) | Check tab dimensions. |
| [Amass XT90-S plugs · 5 pairs](https://www.amazon.com/dp/B0893CGLP7) | Power connector alternative. |
| [Amass MR30 plugs · 10 pairs](https://www.amazon.com/dp/B0747MW9RX) | Three-contact connector option. |
| [Ideal Tan Twister 30-341P · 100](https://www.amazon.com/dp/B00IJFUMUQ) | General splice supplies. Low confidence for this build. |

## Electronics and motion control

The references below come from KiCad. The [firmware](sketches/cartpole/cartpole.ino) reads the AS5600 and two end switches and commands a stepper through STEP, DIR and ENABLE.

| Listing | Cartpole use or fit check |
|---|---|
| [ESP-WROOM-32 ESP32 development board](https://www.amazon.com/dp/B08D5ZD528) | U1 candidate. Verify the DevKit V1 footprint and pins. |
| [HiLetgo A4988 StepStick drivers with heatsinks · 5](https://www.amazon.com/dp/B07BND65C8) | U2 model match. |
| [WWZMDiB AS5600 magnetic encoders · 4](https://www.amazon.com/dp/B0CM3C8KFT) | U3 model match. Verify magnet and board dimensions. |
| [Omron SS-5GL2 roller microswitches · 5](https://www.amazon.com/dp/B07FZBZGZD) | SW1 and SW2. Two required by the schematic. |
| [SIMAX3D NEMA 17 17HS4401 stepper motors · 5](https://www.amazon.com/dp/B088B756MY) | M1 candidate. Four wires, 1.5 A, 42 × 42 × 38 mm. |
| [EC Buying DRV8825 StepStick drivers · 5](https://www.amazon.com/dp/B0B3884KGS) | Alternative driver. KiCad specifies A4988. |

## Rail, transmission and pole

The rail matches the [STEP model](step/V-Slot%2020x40x1000%20Linear%20Rail.step). The grouped 8 mm hardware is consistent with a pivot assembly.

| Listing | Cartpole use or fit check |
|---|---|
| [Seekliny 2040 V-slot extrusion · 1,000 mm, 4 pack](https://www.amazon.com/dp/B0DY7FKZSV) | 20 × 40 × 1,000 mm rail. |
| [QWORK 2020 V-wheel plates · 2](https://www.amazon.com/dp/B0BGHM898B) | Check wheel spacing against the 2040 rail. |
| [Zeelo GT2 belt · 5 m × 6 mm, 20T pulleys and idlers](https://www.amazon.com/dp/B08SMFM3Z6) | Check 5 mm pulley bore and installed tooth count. |
| [8 × 150 mm hardened shafts · 2](https://www.amazon.com/dp/B0BNL57QGL) | Pivot shaft candidate. |
| [SHKI 608-2RS ball bearings · 20](https://www.amazon.com/dp/B09PKD8QZZ) | 8 × 22 × 7 mm. |
| [Zeberoxyz 8 mm shaft collars · 10](https://www.amazon.com/dp/B08SK2LNNV) | Axial retention candidate. |
| [FOCMKEAS carbon fiber tubes · 8 × 6 × 600 mm, 2 pack](https://www.amazon.com/dp/B0FX9SN3NG) | Likely pole stock. Measure the finished length. |
| [MECCANIXITY carbon fiber rods · 8 × 300 mm, 2 pack](https://www.amazon.com/dp/B0CXP6992R) | Shorter alternative. Check cross section before mass calculations. |
| [EASYBERG adhesive wheel weights · ¼ oz, 720 pcs](https://www.amazon.com/dp/B096F1BJ7C) | Possible ballast. The pole weight CAD name alone cannot establish the material. |

## Wiring and finishing

Possible supplies for the wiring harness. The order history does not establish the installed gauges or lengths.

| Listing | Cartpole use or fit check |
|---|---|
| [Alex Tech PET braided sleeving](https://www.amazon.com/dp/B07RZXSJBM) | ¼ and ½ inch cable sleeve. |
| [Heat-shrink tubing · 900 pcs](https://www.amazon.com/dp/B0BG6V4HV4) | 2:1 assortment. |
| [Treedix 30 AWG solid hookup wire](https://www.amazon.com/dp/B08D6D1TKH) | Five colors. |
| [JESSINIE 30 AWG solid wire](https://www.amazon.com/dp/B0BJ86D1Q3) | Eight colors. |
| [BNTECHGO 22 AWG silicone wire](https://www.amazon.com/dp/B07HGT44XY) | Red and black. |
| [BNTECHGO 18 AWG silicone wire](https://www.amazon.com/dp/B01KCPL3Z8) | Red and black. |
| [BNTECHGO 16 AWG silicone wire](https://www.amazon.com/dp/B01MCRY7OT) | Red and black. |
| [BNTECHGO 16 AWG silicone wire kit](https://www.amazon.com/dp/B01M7NWX7A) | Ten colors. |

## Schematic gaps

No exact order title matched J1 (24 V, 1 A), C1 (100 µF), R1 (10 kΩ), or R2 and R3 (2 kΩ each). The 1,000 µF Rubycon capacitor has a different value. Confirm these against the working rig.

[Boundary library and BOM workflow](BOM.md)
