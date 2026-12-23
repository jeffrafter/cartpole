# From Boundary to a balancing cartpole

Keep the existing controller working throughout. Build two versions of the same machine from one assembly. The detailed view answers “does it fit?” and the training model answers “how does it move?” Start training once the moving groups and drive response are credible. Wiring and cosmetic detail can proceed independently.

## 1. Link the CAD files in Boundary

- [x] Resolve a small, versioned assembly manifest beside the CAD files. Use relative paths, stable occurrence IDs and nested groups. Load each source once per refresh. Distinguish Save As copies even when document IDs match. Report missing files and reference cycles. Run the check described below.
- [ ] In Boundary, add Insert linked document and a tree with Open source, Refresh, Replace and Make local. Use the existing native document loader and assembly placements. Keep geometry shared and transforms independent. Scope internal feature and joint IDs by occurrence. Persist links with the parent, never edit the child during placement. Preview changed content hashes before accepting updates. Keep the last good geometry marked stale on failure and block export until resolved.
- [ ] Test by placing one end-stop mount twice. Move one, save, reopen, edit the source and refresh both. Verify joint anchors survive reload and broken anchors get a repair prompt. Support portable project bundles and named library roots for shared motors, screws, connectors and standard stock.
- [ ] Inspect cart-pole-5.bdy for existing components before adding anything. Identify the installed cart and pole variants against the rig. Build frame, carriage and pole groups with measured origins. Ground the frame, slide the carriage and hinge the pole. Scrub the full travel and rotation. Check clearances and count each physical item once.

## 2. Complete the detailed view in parallel

Read kicad/cartpole.kicad_sch and its project through a KiCad netlist export. Map symbol IDs and pins to component occurrences and connector anchors. Store physical routing, slack and wire gauge in Boundary. Flag missing endpoints and changed nets on reimport. Compare one sensor cable end to end with the rig before routing the rest.

Use schematic/index.html as the visual reference. Drive the preview from the same joint coordinates as the exporter. Show wiring, motion limits, sensor readings and optional center-of-mass markers. Replay a recorded run before adding live control.

## 3. Generate repeatable physics models

Revisit Boundary's model/assembly.ts and model/urdf.ts. Share the body and joint calculations across exporters. Use MJCF directly for MuJoCo and retain URDF for other consumers. Avoid a lossy format round trip.

- Record dimensions, material density or measured mass, local center of mass and inertia. Combine rigid parts in a common frame using the parallel-axis theorem. Account for screws, leads and moving cables once. Check totals on a scale and the pole balance point by hand.
- Convert to SI at export. Test axes and angle signs against balancing-plan.md. Record measured travel, joint damping, friction, drive lag and limits. Fit from free swings and carriage logs. Keep controller logic in the environment with versioned settings.
- Generate detailed visual meshes and a training profile with primitive collisions and merged fixed parts. Preserve masses, inertias, joint frames and travel. Record input hashes and settings. Rebuild twice and compare outputs. Load both in MuJoCo, verify two moving degrees of freedom and compare free swing and driven trajectories with held-out real logs.

## 4. Train on the Mac

Start with CPU MuJoCo, Gymnasium and Stable-Baselines3 PPO. Learn balance near upright, then recovery, then swing-up if desired. Match the sketch's nominal 5 ms tick, angle filter, step units, acceleration slew and speed limits. Expose only firmware observations. Reward upright time and centering, penalize excessive commands and terminate at travel limits. Evaluate across unseen seeds and measured variation in friction, timing, sensor noise and load. Compare upright time, peak travel and command saturation with the existing controller.

## 5. Deploy incrementally

Export deterministic actor weights, normalization and action scaling to a C++ header. Compare Python and ESP32 outputs on identical traces, measure worst-case loop time and run in shadow mode first. Keep homing, independent travel protection, stale-sensor stop and manual fallback. Start with reduced authority near upright. Review logs before expanding the operating range.

## First check

From the cartpole repository with the sibling Boundary checkout installed, run

```sh
bun ../../boundary/client/scripts/check-assembly.ts boundary/cartpole.assembly.json
```

The manifest is a reference test, not a fitted assembly. It contains no placements yet. The two mount occurrences exercise reuse. The pole files exercise nested references and duplicate document IDs. Confirm physical variants before using this list for a bill of materials.

## Native linked component milestone

The demo is now in the backup folder (boundary/linked-stops-demo.bdy). It has two copies of end-stop-mount.bdy with a 150 mm example offset along X. The offset is for inspection only.

Use File → Insert Linked Component twice to reproduce this in a blank document. Both instances start at the source origin. Move one using the assembly controls and save the parent under its own name. After saving edits to the source, reopen the parent and choose File → Refresh Linked Components. Save again to keep the refreshed solids. As with Import, these commands reset local undo history.

Native links currently store absolute paths and a cached BREP per instance. The manifest experiment is separate. Native links accept self-contained parts without joints or nonidentity assembly placements. If any source is unavailable, refresh leaves the parent unchanged. Next verify viewport movement and joint anchors interactively, then add portable paths, relinking and nested assemblies.

## Component library and distribution

Open File → Component Library (⌘⇧L), add the boundary folder and search for “limit switch”. Select End-stop mount and insert at zero. Repeat with X set to 150 mm. Full paths also work without adding a folder. Rescan updates the catalog. Refresh Linked Components updates geometry in the current document.

The optional boundary/boundary-library.json example names a local package and labels three sibling files. Its version is illustrative. Other .bdy files remain discoverable by filename. A search hit does not guarantee that a file is a self-contained part.

### Proposed hosted workflow

1. Let one repository ship several related components. Give each a stable ID independent of its label and path. Bundle native files, required sidecars, optional STEP equivalents, thumbnails, units and licensing metadata. Require a complete, validated package before publishing.
2. Use GitHub releases for the first immutable package archives. Record each version's archive digest in a searchable catalog. Initially distribute a static index. Add a Cloudflare search service when ranking, access control or catalog size warrants it. Keep registry adapters separate so an npm package can carry the same data without requiring install scripts.
3. Resolve a component ID and version to a verified local cache entry. Persist exact version, component ID and digest in the parent document. Keep source edits on local links separate from package updates. Preserve cached solids offline. Test opening the same assembly on a second machine.
4. Preview upgrades with mass, dimensions, joint anchors and broken references before accepting them. Retain the previous version for rollback. Record the resolved versions in simulation exports.
