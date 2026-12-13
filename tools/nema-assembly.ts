import { configureIdGenerator } from '../../../boundary/client/src/renderer/src/model/idGenerator'
import { isIdentityComponentPlacement } from '../../../boundary/client/src/renderer/src/model/assembly'
// Run after tools/nema-drive.py. Retain the linked carriage and pole from the first assembly.
import { join, resolve, basename } from 'node:path'
import {
  parseDocument,
  createEmptyDocumentModel,
} from '../../../boundary/client/src/renderer/src/model/document'
import {
  insertLinkedPart,
  linkedPartFeatures,
  linkedMaterials,
} from '../../../boundary/client/src/renderer/src/model/linkedComponents'
import {
  initGeometryKernel,
  computeGeometry,
} from '../../../boundary/client/src/renderer/src/worker/geometry.shared'
import { indexLibrary } from '../../../boundary/client/src/main/componentLibrary'
import type { ComponentPlacement } from '../../../boundary/client/src/renderer/src/model/assembly'
configureIdGenerator('nema-drive')
const root = resolve(import.meta.dir, '../boundary')
const file = join(root, 'Cartpole NEMA.bdy')
if (
  (await Bun.file(file + '.assets').exists()) ||
  (!process.argv.includes('--replace') && (await Bun.file(file).exists()))
)
  throw Error('Save edits elsewhere before rebuilding with --replace')
const template = parseDocument(await Bun.file(join(root, 'Cartpole Assembly.bdy')).text())
const drive = await indexLibrary([join(root, 'nema-drive')])
if (drive.warnings.length) throw Error(drive.warnings.join())
const parts = new Set(drive.items.map((c) => basename(c.path, '.bdy')))
let assembly = createEmptyDocumentModel()
type Rotation = ComponentPlacement['rotation']
const h = Math.SQRT1_2
const I: Rotation = [0, 0, 0, 1],
  down: Rotation = [1, 0, 0, 0],
  reverse: Rotation = [0, 0, 1, 0],
  forward: Rotation = [h, 0, 0, h],
  back: Rotation = [-h, 0, 0, h]
const cache = new Map()
async function add(id: string, label: string, x: number, y: number, z: number, rotation: Rotation = I) {
  const custom = parts.has(id)
  const path = join(root, custom ? 'nema-drive' : 'hardware', id + '.bdy')
  if (!cache.has(path)) {
    const fs = linkedPartFeatures(await Bun.file(path).text())
    const geo = linkedMaterials(fs)
    if (!geo) throw Error('No material bodies: ' + id)
    cache.set(path, geo)
  }
  assembly = insertLinkedPart(
    assembly,
    path,
    cache.get(path),
    [0, 0, 0],
    custom ? undefined : '@hardware/' + id
  )
  const c = assembly.assemblyComponents.at(-1)!
  c.name = assembly.groups.at(-1)!.name = label
  assembly.assemblyPlacements.push({ componentId: c.id, placement: { translation: [x, y, z], rotation } })
}
const poleY = -169.8
const tubeTop = -4.1
// The holder extends 32 mm below its origin. Its lower edge is flush with the tube.
const holderZ = tubeTop - 600 + 32
const retain = [
  'cart-base',
  'bearing-mount',
  '608-2rs',
  'pivot-shaft',
  'pole-mount',
  'pole-tube',
  'pole-weight',
]
const source = new Map()
for (const c of template.assemblyComponents) {
  const fs = template.features.filter((f) => c.featureIds?.includes(f.id))
  const rootFeature = fs.find((f) => f.id === c.rootFeatureId)
  if (rootFeature?.type !== 'imported_step' || !rootFeature.linkedPartPath) throw Error(c.name)
  const id = basename(rootFeature.linkedPartPath, '.bdy')
  source.set(id, fs)
  if (!retain.includes(id)) continue
  const p = template.assemblyPlacements.find((p) => p.componentId === c.id)!
  p.placement.translation[0] += 420
  if (id === 'pivot-shaft') p.placement.translation[1] = -31.5
  // The clamp is flush with the end of the 150 mm shaft. Rotate the pendulum about Y.
  if (id === 'pole-mount')
    p.placement = { translation: [567, poleY - 0.075, 7], rotation: [0.5, 0.5, -0.5, -0.5] }
  if (id === 'pole-tube') p.placement = { translation: [560, poleY, tubeTop], rotation: down }
  if (id === 'pole-weight') p.placement = { translation: [560, poleY + 21.05, holderZ], rotation: I }
  assembly.features.push(...fs)
  assembly.assemblyComponents.push(c)
  assembly.assemblyPlacements.push(p)
  assembly.groups.push(...template.groups.filter((g) => g.componentId === c.id))
}
function printed(id: string, title: string, x: number, y: number, z: number, rotation: Rotation) {
  const f = source.get(id)[0]
  assembly = insertLinkedPart(assembly, f.linkedPartPath, f.content)
  const c = assembly.assemblyComponents.at(-1)!
  assembly.groups.at(-1)!.name = c.name = title
  assembly.assemblyPlacements.push({ componentId: c.id, placement: { translation: [x, y, z], rotation } })
}
async function anchor(side: string, x: number, y: number) {
  await add('t-nut-m5', side + ' · slot nut', x, y, 5.6, [0, 0, h, h])
  await add('washer-m5', side + ' · rail washer', x, y, 15)
  await add('socket-m5x10', side + ' · rail screw', x, y, 6)
}
// QWORK's wheel side faces the rail. The base is flush with the rear of the printed plate.
await add('rail-2040', 'Seekliny · black anodized 2040', 60, 14, 0, [0, h, 0, h])
await add('unit-b0bghm898b', 'QWORK · mini V-wheel carriage', 560, -12.5, 0, back)
for (const x of [545, 575])
  for (const z of [-15.16, 15.95]) {
    await add('ruthex-m4-81', 'Bearing block · threaded insert', x, -21.5, z, back)
    await add('socket-m4x30', 'Bearing block · M4 bolt', x, -16.5, z, forward)
  }
for (const [x, z] of [
  [550, 0],
  [570, 0],
  [560, -10],
  [560, 10],
]) {
  await add('short-insert', 'Rear plate · threaded insert', x, -12.5, z, forward)
  await add('socket-m4x10', 'Gantry · rear bolt', x, -16.5, z, back)
}
await add('unit-b0cm3c8kft', 'AS5600 · pivot encoder', 560, -25.5, 0, forward)
for (const x of [552.5, 567.5])
  for (const z of [-7.5, 7.5]) await add('tap-M2.6', 'Encoder · post screw', x, -17.1, z, forward)
await add('unit-b08sk2lnnv', 'Inner lock collar', 560, -41.5, 0, back)
await add('unit-b08sk2lnnv', 'Outer lock collar', 560, -78.5, 0, back)
await add('magnet-seat', 'Pivot · magnet cap', 560, -34.5, 0, back)
await add('encoder-magnet', 'AS5600 · press-fit magnet', 560, -31.5, 0, back)
// Outward (-Y) pockets are 17 mm deep. Center the 3.6 mm weight and its 0.35 mm backing.
for (let slot = -2; slot <= 2; slot++)
  await add(
    'unit-b096f1bj7c',
    'Ballast · ¼ oz ' + (slot + 3),
    560,
    poleY - 21.05 + 8.5,
    holderZ + slot * 6 - 1.625
  )
for (const sign of [-1, 1]) {
  const side = sign === 1 ? 'Drive' : 'Return'
  const center = 560 + 459 * sign,
    stop = 560 + 390 * sign
  // Both curved ends face out. The closed cap wall begins at local Z=995.
  printed(
    'outer-cap',
    side + ' · mounting plate',
    center - 954 * sign,
    14,
    0,
    sign === 1 ? [0, h, 0, h] : [-h, 0, h, 0]
  )
  printed('end-stop-mount', side + ' · stop carrier', stop, 14, -15, sign === 1 ? I : reverse)
  await add('nema17-l', side + ' · NEMA 17 bracket', center, -6, 45, forward)
  for (const y of [4, 24]) {
    await anchor(side, center - 33 * sign, y)
    await anchor(side, stop + 8 * sign, y)
    for (const dx of [-15, 15]) {
      await add('short-insert', side + ' · foot insert', center + dx, y, 10.6)
      await add('socket-m4x8', side + ' · foot screw', center + dx, y, 10)
    }
    for (const dx of [12.5, 36.6])
      await add('short-insert', side + ' · underside insert', center + sign * dx, y, -15)
  }
  // One switch over the two belt-side posts, roller toward the moving cart.
  await add(
    'roller-stop',
    side + ' · roller switch',
    stop - sign * 3,
    0.5,
    22.25,
    sign === 1 ? [0.5, -0.5, -0.5, 0.5] : [-0.5, 0.5, -0.5, 0.5]
  )
  for (const y of [-4, 5]) await add('tap-M2.6', side + ' · switch screw', stop - sign * 6, y, 15.5)
}
await add('17hs4401', '17HS4401 · NEMA 17 motor', 1019, 32, 45, forward)
await add('gt2-pulley', 'GT2 · 20T drive pulley', 1019, -12.25, 45, forward)
for (const dx of [-15.5, 15.5])
  for (const dz of [-15.5, 15.5])
    await add('socket-m3x8', 'Motor flange screw', 1019 + dx, -1, 45 + dz, forward)
for (const [x, z] of [
  [85.5, 29.5],
  [116.5, 60.5],
]) {
  await add('gt2-idler', 'GT2 · return idler', x, -21.5, z, back)
  await add('idler-axle', 'Return · axle', x, -21.5, z, back)
  await add('idler-spacer', 'Return · spacer', x, -12, z, back)
  await add('idler-nut', 'Return · lock nut', x, -6, z, back)
}
await add('short-insert', 'Cart · clamp insert', 560, -17, 40.6)
await add('gt2-clamp', 'GT2 · lower clamp jaw', 560, -17, 45)
await add('gt2-clamp', 'GT2 · upper clamp jaw', 560, -17, 50.9, down)
await add('socket-m4x10', 'GT2 · center screw', 560, -17, 40.9)
await add('belt-run', 'GT2 · 6 mm belt', 0, 0, 0)
// Unmounted electronics are loose bench items. Heights follow the board stack.
await add('breadboard', 'Bench · breadboard', 900, 176, -15)
await add('unit-b07bnd65c8', 'Bench · A4988', 900, 176, -4)
await add('heat-sink', 'Bench · driver heat sink', 900, 176, -1.38)
await add('capacitor', 'Bench · electrolytic capacitor', 915, 216, -6)
await add('esp-breakout', 'Bench · screw terminal breakout', 790, 176, -15)
await add('unit-b08d5zd528', 'Bench · ESP32', 790, 176, -3.4)
for (const f of assembly.features) {
  if (
    f.type !== 'imported_step' ||
    !f.linkedPartPath?.includes('/cartpole-parts/') ||
    !['cart-base', 'bearing-mount', 'outer-cap', 'end-stop-mount', 'pole-weight', 'pole-mount'].includes(
      basename(f.linkedPartPath, '.bdy')
    )
  )
    continue
  const component = assembly.assemblyComponents.find((c) => c.rootFeatureId === f.id)
  if (!component) throw Error('Missing print component: ' + f.name)
  component.robotExport = { ...component.robotExport, density: 1.24 } // PLA, g/cm³
  const color = { id: 'blue', name: 'Blue print', rgb: [0.095, 0.54, 0.86] as [number, number, number] }
  f.stepMetadata = {
    header: { schemaIdentifiers: [] },
    colors: [color],
    appearances: [{ id: 'print', name: color.name, styleIds: [], color }],
    styleNames: [],
    uncertainties: [],
    definitions: [],
  }
}
assembly.assemblyPlacements = assembly.assemblyPlacements.filter(
  (p) => !isIdentityComponentPlacement(p.placement)
)
const data = JSON.stringify(
  {
    format: 'boundary',
    version: 1,
    documentId: 'document:cartpole:nema',
    savedAt: new Date().toISOString(),
    metadata: { app: 'boundary', canonicalState: 'loro' },
    snapshot: { version: 4, ...assembly },
  },
  null,
  2
)
const doc = parseDocument(data)
if (
  doc.assemblyComponents.length !== assembly.assemblyComponents.length ||
  doc.assemblyPlacements.length !== assembly.assemblyPlacements.length
)
  throw Error('Placement loss')
console.log(doc.assemblyComponents.length, 'components', doc.features.length, 'features')
await initGeometryKernel()
const result = await computeGeometry(doc.features, undefined, undefined, doc.assemblyComponents)
const missing = doc.features.filter(
  (f) => !result.meshParts?.some((p) => p.featureIds.includes(f.id) && p.mesh.indices.length)
)
if (missing.length) throw Error('Missing geometry: ' + missing.map((f) => f.id).join(', '))
await Bun.write(file, data + '\n')
console.log(file, result.meshParts?.length, 'meshes verified')
