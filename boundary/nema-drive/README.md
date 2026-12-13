# Cartpole NEMA revision

Open [Cartpole NEMA.bdy](../Cartpole%20NEMA.bdy). This static layout uses the earlier assembly for the printed pieces, bearings, shaft and pole. The black Seekliny rail and QWORK carriage come from the bom.shop hardware library. The motor and belt hardware are separate linked parts. The carriage is shown at mid travel. Moving it does not regenerate the open belt.

- The long printed outer cap is used at both ends, mirrored by rotating the left instance. Its closed face seats against the rail end. Each end has a separate printed switch carrier centered on the rail. The old motor base, housing, MJ5208, moteus board and 16-tooth transmission are omitted.
- The right bracket holds the 17HS4401 with a 20-tooth GT2 drive pulley. The two return idlers are on the lower outer and upper inner bracket holes, as photographed. Their centers are offset by 31 mm horizontally and vertically. The open belt follows the common external tangent between them. Check their actual bolt sizes, spacing and belt alignment before fabrication.
- One roller switch sits on each carrier, with the other two posts exposed. The switch bodies use the modeled 9 mm post spacing. The visible inner pair of rail bolts is installed on each end plate, leaving the outer holes open. Switch actuation and travel have not been verified.
- The bracket slots, plate bores, inserts and T-nut axes align in the model. A short M4 insert is assumed for the thin walls. Fastener lengths, insert fits and the 40 × 9 mm clamp envelope are estimates. The smooth belt represents a tensioned path with simplified tooth engagement.
- The linked GT2 jaws each have a central hole and two grip zones. The two ends of the belt enter from opposite sides of the shared screw.

The blue pole clamp sits at the exposed end of the shaft. The pole hangs down in this pose. The modeled tube length is 600 mm. The loose breadboard, heat sink, A4988, capacitor, ESP32 and breakout follow the photos for general placement. The contact pattern is illustrative. No wiring, table or temporary workholding is modeled.

Run tools/nema-drive.py with CadQuery 2.8 for the drive-specific parts, then bun tools/nema-assembly.ts and python3 tools/check-nema.py from the project root. Back up edits before regeneration. The Python generator replaces these local drive parts. The assembly generator requires --replace for an existing assembly.

## Inspecting the assembly

The 125 components include Taiss button heads and washers, small round-head self-tapping screws on the switch posts, silver M4 socket screws, four bearing-block inserts and four rear inserts with wheel-side bolts. The M4 finish approximates zinc visually. The Fgruh listing describes stainless steel.

The two shaft collars straddle the bearing holder. The inner end of the shaft reaches into the magnet cap. A nominal 5 × 2 mm magnet faces the AS5600 with an estimated 1.4 mm gap. Five quarter-ounce weights sit in the outward-facing slots (negative Y). The holder ends flush with the tube, with no bottom cap. Check the actual magnet fit, post spacing, weight thickness, rear bolt head clearance against the extrusion and insert bore sizes before fabrication. Axis checks do not test solid interference.

Click the four-way arrow beside a component name to edit its local offset in millimeters. Use Explode or Shift+X to separate parts temporarily and again to reassemble them. This view does not change saved offsets.
