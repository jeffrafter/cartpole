# Cartpole parts

The cart-pole's own parts. Each file opens on its own in Boundary. [Cartpole.bdy](../Cartpole.bdy) links to the installed ones: `cart-base`, `bearing-mount`, `pole-mount`, `pole-weight`, `outer-cap` and `end-stop-mount`. The others are alternatives or come from the earlier belt drive.

After editing a part, run `bun tools/link.ts` from the project root to update the assembly.

The motor, controller, bracket, rail, gantry and pulley from the earlier MJ5208 design are in the backup folder, along with the merged assemblies they came from.

## Check on the physical machine

Dimensions are millimeters. The shaft and tube use uncut 150 and 600 mm stock. The nominal 22 mm bearings sit in approximately 21.9 mm modeled pockets. Verify fit, clamp clearances, travel and finished lengths before relying on the layout.
