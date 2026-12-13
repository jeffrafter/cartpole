// Build the linked assembly from the project's latest complete drive and carriage designs.
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { homedir } from 'node:os'
import { resolve, join } from 'node:path'
import { parseAssetFile } from '../../../boundary/client/src/renderer/src/model/documentAssetFile'
import {
  parseDocument,
  createEmptyDocumentModel,
} from '../../../boundary/client/src/renderer/src/model/document'
import {
  linkedPartFeatures,
  linkedMaterials,
  insertLinkedPart,
} from '../../../boundary/client/src/renderer/src/model/linkedComponents'
import {
  splitImportedStepContent,
  exportBrepContent,
  initGeometryKernel,
  resetGeometrySession,
  computeGeometry,
} from '../../../boundary/client/src/renderer/src/worker/geometry.shared'
import type { Feature } from '../../../boundary/client/src/renderer/src/model/features'
import { indexLibrary } from '../../../boundary/client/src/main/componentLibrary'
const root = resolve(import.meta.dir, '../boundary')
const out = join(root, 'cartpole-parts')
const assemblyPath = join(root, 'Cartpole Assembly.bdy')
if (
  !process.argv.includes('--replace') &&
  ((await Bun.file(assemblyPath).exists()) || (await Bun.file(join(out, 'boundary-library.json')).exists()))
)
  throw Error('Generated documents already exist. Back up your edits before rebuilding with --replace.')
const name = 'cart-pole-5.bdy'
const raw = await readFile(join(root, name))
let assets = join(root, name + '.assets')
if (!(await Bun.file(assets).exists())) {
  const original = join(homedir(), 'Downloads', name)
  if (!raw.equals(await readFile(original))) throw Error('Source and Downloads copy differ')
  assets = original + '.assets'
}
const doc = parseDocument(raw.toString(), parseAssetFile(await Bun.file(assets).arrayBuffer())!.assets)
const cart = parseDocument(await Bun.file(join(root, 'cart.bdy')).text())
const manifest = {
  name: '@local/cartpole-parts',
  version: '1.0.0',
  components: [] as { file: string; name: string; keywords: string[]; note: string }[],
}
async function save(path: string, data: unknown) {
  if (path.endsWith('.bdy') && (await Bun.file(path + '.assets').exists()))
    throw Error('Refusing to overwrite an edited document with sidecar assets: ' + path)
  await writeFile(path, JSON.stringify(data, null, 2) + '\n')
}
function native(id: string, snapshot: object) {
  return {
    format: 'boundary',
    version: 1,
    documentId: 'document:cartpole:' + id,
    savedAt: new Date().toISOString(),
    metadata: { app: 'boundary', canonicalState: 'loro' },
    snapshot: {
      version: 4,
      features: [],
      parameters: [],
      groups: [],
      assemblyComponents: [],
      assemblyPlacements: [],
      assemblyJoints: [],
      ...snapshot,
    },
  }
}
await mkdir(out, { recursive: true })
await initGeometryKernel()
const generated = new Map<string, Parameters<typeof insertLinkedPart>[2]>()
async function part(
  id: string,
  title: string,
  features: Feature[],
  source: string,
  parameters: typeof doc.parameters = []
) {
  const fs = structuredClone(features)
  const ids = new Set(fs.map((f) => f.id))
  for (const f of fs) {
    if (f.type === 'sketch') {
      if (f.plane.kind === 'face' && !ids.has(f.plane.ref.featureId)) f.plane.referenceMode = 'snapshot'
      for (const e of f.elements)
        if (e.externalRef && e.externalRef.kind !== 'origin') e.externalRef.referenceMode = 'snapshot'
    }
    if (f.type === 'imported_step') {
      if (!f.content) throw Error('Missing ' + f.name)
      delete f.contentRef
      f.sourcePath = null
      if (f.contentFormat === 'step') {
        const split = await splitImportedStepContent(f.content, null)
        if (split.components.length !== 1 || split.components[0].contentFormat !== 'brep')
          throw Error('Expected one STEP solid for ' + id)
        f.content = split.components[0].content
        f.contentFormat = 'brep'
      }
    }
  }
  const file = id + '.bdy'
  const data = native(id, { features: fs, parameters })
  const parsed = linkedPartFeatures(JSON.stringify(data))
  const material = linkedMaterials(parsed)
  resetGeometrySession({ clearCaches: true })
  const geometry =
    material ??
    (parsed.length === 1 && parsed[0].type === 'imported_step'
      ? parsed[0].content
      : await exportBrepContent(parsed))
  if (!geometry?.length) throw Error('Missing geometry ' + id)
  await save(join(out, file), data)
  generated.set(id, geometry)
  manifest.components.push({ file, name: title, keywords: ['cartpole', id], note: source })
  console.log(id, geometry.length)
}
const sourceIndices = (a: number, b: number) => doc.features.slice(a, b + 1)
const names = [
  'controller-bracket',
  'moteus-r45',
  'mj5208',
  'rail',
  'mini-v-gantry',
  'timing-pulley-mount',
  'gt2-16t',
  'extrusion-cap',
  'motor-base',
  'belt',
  'outer-cap',
]
for (const [i, c] of doc.assemblyComponents.entries()) {
  const subset = doc.features.filter(
    (f) =>
      c.featureIds?.includes(f.id) &&
      (i !== 4 || f.type === 'imported_step') &&
      (i !== 3 || f.type === 'imported_step')
  )
  await part(names[i], c.name, subset, name, doc.parameters)
}
await part('cart-base-v5', 'Cart base · v5 alternative', sourceIndices(80, 89), name, doc.parameters)
for (const [i, id] of [
  [0, 'cart-base'],
  [2, 'bearing-mount'],
] as const) {
  const c = cart.assemblyComponents[i]
  await part(
    id,
    c.name,
    cart.features.filter((f) => c.featureIds?.includes(f.id)),
    'cart.bdy',
    cart.parameters
  )
}
for (const id of [
  'end-stop-mount',
  'pole-cap',
  'pole-cap-short',
  'pole-mount',
  'pole-lead-weight-mount',
  'three-hole-bearing-test',
]) {
  const source = id + '.bdy'
  const d = parseDocument(await Bun.file(join(root, source)).text())
  await part(id, id.replaceAll('-', ' '), d.features, source, d.parameters)
}
// The small native weight-holder is a different revision without the tube bore.
await part(
  'pole-weight',
  'Bored pole weight holder',
  [
    {
      type: 'imported_step',
      name: 'Bored weight holder',
      id: 'feature:weight',
      sourcePath: null,
      contentFormat: 'step',
      content: await Bun.file(join(root, '../step/pole-lead-weight.step')).text(),
    },
  ],
  'pole-lead-weight.step'
)
await save(join(out, 'boundary-library.json'), manifest)
// Expose the original individual solid members too, in their parent coordinates.
for (const id of ['mj5208', 'mini-v-gantry', 'gt2-16t']) {
  const dir = join(out, id + '-members')
  await mkdir(dir, { recursive: true })
  const members = linkedPartFeatures(await Bun.file(join(out, id + '.bdy')).text())
  const components = []
  for (const [i, f] of members.entries()) {
    if (f.type !== 'imported_step') throw Error(id)
    const slug = String(i + 1).padStart(2, '0') + '-' + f.name.toLowerCase().replace(/[^a-z0-9]+/g, '-')
    const file = slug + '.bdy'
    components.push({
      file,
      name: f.name,
      keywords: ['cartpole', id],
      note: 'Original member in ' + id + ' coordinates',
    })
    await save(join(dir, file), native(id + '-' + slug, { features: [f] }))
  }
  await save(join(dir, 'boundary-library.json'), {
    name: '@local/' + id + '-members',
    version: '1.0.0',
    components,
  })
}
const index = await indexLibrary([out])
if (index.warnings.length || index.items.length !== manifest.components.length + 61)
  throw Error(JSON.stringify(index.warnings))
console.log('Library', index.items.length)
let assembly = createEmptyDocumentModel()
type Placement = { translation: [number, number, number]; rotation: [number, number, number, number] }
async function place(id: string, placement?: Placement, label?: string) {
  const stock = !generated.has(id)
  const path = join(stock ? join(root, 'hardware') : out, id + '.bdy')
  const geo = generated.get(id) ?? linkedMaterials(linkedPartFeatures(await Bun.file(path).text()))
  if (!geo) throw Error('No solid for ' + id)
  assembly = insertLinkedPart(assembly, path, geo, [0, 0, 0], stock ? '@hardware/' + id : undefined)
  const c = assembly.assemblyComponents.at(-1)!
  const title = label ?? manifest.components.find((m) => m.file === id + '.bdy')?.name ?? id
  assembly.groups.at(-1)!.name = c.name = title
  if (placement) assembly.assemblyPlacements.push({ componentId: c.id, placement })
}
const xyz = (x: number, y: number, z: number, rotation: Placement['rotation'] = [0, 0, 0, 1]): Placement => ({
  translation: [x, y, z],
  rotation,
})
for (const [i, c] of doc.assemblyComponents.entries()) {
  await place(names[i], doc.assemblyPlacements.find((p) => p.componentId === c.id)?.placement)
}
const h = Math.SQRT1_2
// Wheel plate occupies y = -12.5 .. -6.5. Seat the cart's 9 mm base against it.
const carriage = doc.assemblyPlacements.find((p) => p.componentId === doc.assemblyComponents[4].id)!.placement
const x = carriage.translation[0],
  face = carriage.translation[1] - 15
await place('cart-base', xyz(x, face, 0))
await place('bearing-mount', xyz(x, face, 0))
for (const [pos, label] of [
  [face - 50, 'Outer'],
  [face - 27, 'Inner'],
] as const)
  await place('608-2rs', xyz(x, pos, 0, [-h, 0, 0, h]), label + ' 608 bearing')
await place('pivot-shaft', xyz(x, face - 20, 0, [h, 0, 0, h]), 'Pivot shaft · 150 mm stock')
// Local X is the shaft axis, Y is the tube axis. Rotate onto world Y and Z.
const poleY = face - 70
await place('pole-mount', xyz(x - 7, poleY - 0.075, -7, [0.5, 0.5, 0.5, 0.5]), 'Pole clamp')
await place('pole-tube', xyz(x, poleY, 4.1), 'Carbon tube · 600 mm stock')
await place('pole-weight', xyz(x, poleY + 21.05, 564))
await place('pole-cap', xyz(x, poleY, 605.1, [1, 0, 0, 0]), 'Pole cap')
for (const [pos, label] of [
  [100, 'Left'],
  [930, 'Right'],
] as const)
  await place('end-stop-mount', xyz(pos, 14, -12.5), label + ' stop mount')
const body = native('assembly', assembly)
const reopened = parseDocument(JSON.stringify(body))
if (
  reopened.assemblyComponents.length !== assembly.assemblyComponents.length ||
  reopened.assemblyPlacements.length !== assembly.assemblyPlacements.length
)
  throw Error('Placement loss')
await save(assemblyPath, body)
console.log('Saved', assemblyPath, reopened.features.length, reopened.assemblyComponents.length)
resetGeometrySession({ clearCaches: true })
const result = await computeGeometry(reopened.features, undefined, undefined, reopened.assemblyComponents)
const missing = reopened.features.filter(
  (f) => !result.meshParts?.some((p) => p.featureIds.includes(f.id) && p.mesh.indices.length)
)
if (missing.length) throw Error('Missing: ' + missing.map((f) => f.id).join(', '))
console.log('Verified', result.meshParts?.length, 'mesh parts')
