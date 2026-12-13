# Cartpole hardware

[Open the parts list](PARTS.md) or search for `ruthex` in Boundary’s component library. The catalog lives beside the CAD files in [boundary/bom-catalog.json](boundary/bom-catalog.json). The library and the local bom.shop preview read the same file. The preview only serves public listing fields.

## Assemble individual components

Open Component Library (⌘⇧L) in the updated Boundary client and rescan the cartpole boundary folder. Components is the default view. Try `ruthex`, `M4x12`, `nut`, `608`, or `NEMA 17`. Select an entry with CAD, drag its preview to orbit, scroll to zoom and insert it. Repeat for additional occurrences. Records marked No CAD describe known items that still need models.

File → Export Hardware Components writes components.json. Each linked hardware feature contributes one unit keyed by its library identity. Only hardware inserted through the updated linker has that identity. Ordinary local features, unlinked parts, and components hidden inside arbitrary imported geometry cannot be counted automatically. This export is scoped to the open model. It does not infer pack quantities, cut lengths or consumable usage.

From the cartpole checkout, run `bun tools/source-components.ts /path/to/components.json` to list supplier options and known units per pack. A box can cover multiple needs. Review shared contents before choosing packs.

The [component manifest](boundary/hardware/boundary-library.json) describes 102 self-contained Boundary models with named material finishes. The [package graph](boundary/hardware-packages.json) maps product SKUs to nested groups of units. A null count is unknown. Groups for insert sizes are organizational and do not imply separate physical bags. The extrusion’s included T-nuts are kept distinct from the Taiss M5 kit until their dimensions are known. Filament and wire are stock references, with no installed length calculation.

The Seekliny packing-list image shows four rails, eight inside connectors, eight gusseted brackets, sixteen each of the set screws, button screws and T-nuts, and two keys. The accessories collection photo shows other products sold separately. The kit hardware dimensions are estimates. QWORK's drawing gives a 50 × 50 × 6 mm plate, 15 mm wheels, 30 mm transverse wheel spacing, 8.5 × 2.5 mm slots and 26.5 mm assembled height. Verify the longitudinal spacing, hole details and spacer geometry against the purchased unit.

[The ruthex layout envelope](https://asked3d.com/answers/m4-heat-set-insert-hole-size) uses a 6.3 mm outside diameter and 8.1 mm length. Relief shapes, nut and screw details, bracket geometry and T-nut dimensions are illustrative. The rail uses the project STEP. Verify actual mating dimensions and masses before manufacturing or simulation. To regenerate the generated hardware files, run `python3 tools/hardware.py` with Bun, uv, and the Boundary client installed in the sibling checkout. This builds the colored B-reps, exports STEP assemblies, reopens each STEP to create a browser mesh, and rebuilds the thumbnails. This overwrites generated models, so keep custom edits in separate files.

## Make a procurement BOM

1. In Boundary open Component Library with ⌘⇧L. Add the cartpole boundary folder if needed. Use Rescan after catalog changes.
2. Select Supplier packs. Search by name, alias, supplier, or SKU. Select a BOM row to see its evidence and copy the product link. All 48 current listings appear in the order export. Search for `nema mount`, `filament`, `heat insets`, `M4 screws` or `connectors`. See the shortlist for fit checks and alternatives.
3. Enter the number of supplier packs you want. Set a quantity to zero to remove the line. Review the BOM and export bom.json before closing the library or inserting CAD. The selection lives only in this window.
4. Save to a new folder for the build. Export writes a new list and does not merge an existing file. The CLI uses `parts` with `@supplier/sku` keys, quantity and version. The older Hopscotch example uses a different field.

Each selected listing is one purchasing unit. A 275-piece assortment may supply several screw sizes. A BOM for two kits orders two kits. It cannot establish how many M4 screws the carriage uses. BOM rows have no CAD geometry yet.

## Local registry

From this checkout run `bun tools/bom-registry.ts`. The [shop preview](http://127.0.0.1:8794/shop) is local. In a second shell, from the folder containing your exported bom.json, run

```sh
export BOM_API_URL=http://127.0.0.1:8794/api
export BOM_WEB_URL=http://127.0.0.1:8794
cli="$HOME/Code/boms/bom/cli/src/index.ts"
bun "$cli" search GT2
bun "$cli" build
bun "$cli" list
bun "$cli" shop
```

The bundled fixture version 0.1.0 describes the catalog. It carries no supplier revision, price or availability guarantee. The current CLI displays unknown stock as unavailable. Build rewrites bom.lock and skips entries without listings. The CLI's shop URL passes part IDs only. Review pack quantities in bom.json. Nothing here places an order.

## Orders

For the Amazon data export, run `python3 tools/purchase-report.py "/path/to/Your Orders.zip"`. The private HTML report is created alongside the archive. It includes shipped USD line totals before refunds and keeps possible electronics matches separate. Keep the archive and report outside the repository.

Run `python3 tools/hardware-orders.py "/path/to/Amazon export folder"` against Orders.csv and Items.csv. The script creates a private Hardware orders.html alongside the exports and refuses to overwrite it. Each order contributes at most one total. Mixed baskets are shown separately. Without invoice lines, order-level prices cannot establish what one component cost. Do not publish these files. The mock registry never reads the order exports.

For another source, point a supplier package at an existing component ID. To browse shared products, expand a product in /shop and select a component name. The API also supports /api/components?q=ruthex. Product counts refer to nominal kit contents. They do not reveal remaining stock.

## Photos and component renders

The local shop reads Amazon galleries, titles and available feature text from the ignored directory `boundary/.product-cache`. Expand a pack, open a photo for the full image, or expand Listing description. Boundary’s Supplier packs view uses the main photo. Select a nested component to jump to its library entry. Click a CAD thumbnail to orbit, zoom, download STEP, or open the native part in Boundary. The displayed dimensions are model bounds. Material names describe approximate finishes and do not assign measured densities. Threads are simplified, wire and belt lengths are samples, and items with missing dimensions use estimated profiles.

To cache missing products, open an Amazon.com product tab in Foundation Dev with MCP enabled and run `python3 tools/cache-products.py TAB_ID` with its tab ID. The script checks the returned ASIN before storing listing text and downloads gallery JPEGs only from Amazon’s media host. A changed ASIN is skipped. The 8 × 6 × 600 mm tube uses the order image because the product page returned a different variant. The cache is local to this checkout. Existing complete entries are reused.

After changing models or pack contents, run `bun tools/component-thumbnails.ts` with the sibling Boundary client installed. This recreates PNGs and the pack index under `boundary/hardware/thumbnails`. CAD thumbnails come from Boundary tessellation. For new geometry, regenerate STEP and GLB assets with `uv run --python 3.12 --with cadquery==2.8.0 tools/step_previews.py` before rebuilding thumbnails. Rescan in Boundary after regenerating.
