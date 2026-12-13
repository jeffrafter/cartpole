# Cartpole parts

Open [Cartpole Assembly.bdy](../Cartpole%20Assembly.bdy) in Boundary. Rescan the existing boundary library folder to find the parts by searching for “cartpole”. Each file in this directory can also open independently.

The parent document stores the solids and their placements. Edit the source part and use Refresh linked components in the assembly to update its cached geometry. The source paths are absolute. Keep this checkout in place for refresh. The original project files are untouched.

## Source choices

- The motor, controller, bracket, rail, gantry, pulley, belt and drive mounts come from cart-pole-5.bdy, with their saved transforms. The three member directories contain individual imports in their original local coordinate systems. The assembly links to the complete motor, gantry and pulley files. Edits to the separate member copies do not propagate into those three files.
- The installed cart base with sensor posts and bearing block come from cart.bdy. The v5 base is available separately. External sketch references were frozen at their saved geometry when separating the parts.
- The clamp, cap and two instances of the same end-stop mount come from standalone native designs. The installed weight holder uses the bored pole-lead-weight.step. The short cap, other weight holder and bearing test block are library alternatives.
- The two 608 bearings, pivot shaft and tube link to the existing hardware library. These are representative parts. The assembly is a static layout with no simulation joints, electronics harness or exhaustive fastener set.

## Check on the physical machine

Dimensions are millimeters. The shaft and tube use uncut 150 and 600 mm stock. The upright pole, stop positions at X = 100 and 930, bearing seating, shaft extension, cap insertion and weight height are inferred. The nominal 22 mm bearings sit in approximately 21.9 mm modeled pockets. Verify the fit, clamp clearances, travel and finished lengths before relying on the layout.

## Rebuilding

From the cartpole repository run `bun tools/cartpole-parts.ts` with the sibling Boundary client installed. It looks for cart-pole-5.bdy.assets beside the source or beside an identical copy in Downloads. The generated assembly can open without that original sidecar. Back up any edits first. Passing `--replace` regenerates the parts and assembly and resets placements.
