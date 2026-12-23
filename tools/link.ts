// Keep boundary/Cartpole.bdy as references only, and build its geometry cache from the linked parts.
//
//   bun tools/link.ts
//
// Run after `bom install`, after editing a linked part, and before committing a save from Boundary.
// Cartpole.bdy keeps links, placements, joints and motor settings. Solids go to the git-ignored
// Cartpole.bdy.assets. Boundary makes the meshes when it opens the file.
import { join, relative, resolve } from 'node:path'
import {
  parseAssetFile,
  serializeAssetFile,
} from '../../../boundary/client/src/renderer/src/model/documentAssetFile'
import { linkedMaterials, linkedPartFeatures } from '../../../boundary/client/src/renderer/src/model/linkedComponents'
import {
  exportBrepContent,
  initGeometryKernel,
  resetGeometrySession,
} from '../../../boundary/client/src/renderer/src/worker/geometry.shared'

const root = resolve(import.meta.dir, '../boundary')
const file = join(root, 'Cartpole.bdy')
const doc = JSON.parse(await Bun.file(file).text())
const byId = new Map<string, any>(doc.snapshot.features.map((f: any) => [f.id, f]))
const encoder = new TextEncoder()
const assets = new Map<string, Uint8Array>()
const parts = new Map<string, string[]>()

await initGeometryKernel()
async function solids(path: string) {
  if (!(await Bun.file(path).exists())) throw Error(`Missing ${path}. Run bom install.`)
  const sidecar = Bun.file(path + '.assets')
  const features = linkedPartFeatures(
    await Bun.file(path).text(),
    (await sidecar.exists()) ? await sidecar.arrayBuffer() : null
  )
  const materials = linkedMaterials(features)
  if (materials) return materials.map((m) => m.content)
  if (features.length === 1 && features[0].type === 'imported_step') return [features[0].content]
  resetGeometrySession({ clearCaches: true })
  const brep = await exportBrepContent(features)
  if (!brep?.length) throw Error('No solid in ' + path)
  return [brep]
}

const linked = new Set<string>()
for (const component of doc.snapshot.assemblyComponents) {
  const members = (component.featureIds ?? [component.rootFeatureId])
    .map((id: string) => byId.get(id))
    .filter((f: any) => f?.type === 'imported_step')
  const path = members[0]?.linkedPartPath
  if (!path || members.some((f: any) => f.linkedPartPath !== path))
    throw Error(`${component.name} is not a linked part`)
  if (!parts.has(path)) parts.set(path, await solids(path))
  const source = parts.get(path)!
  if (source.length !== members.length)
    throw Error(`${component.name}: ${path} has ${source.length} bodies, expected ${members.length}. Use Refresh Linked Components.`)
  members.forEach((f: any, i: number) => {
    const asset = relative(root, path) + '#' + i
    const bytes = encoder.encode(source[i])
    assets.set(asset, bytes)
    f.content = ''
    f.contentRef = { asset, length: bytes.byteLength }
    linked.add(f.id)
  })
}
const embedded = doc.snapshot.features.filter((f: any) => f.type === 'imported_step' && !linked.has(f.id))
if (embedded.length) throw Error('Not linked: ' + embedded.map((f: any) => f.name).join(', '))

// Everything below can be rebuilt from the links.
delete doc.geometryArtifacts
delete doc.loro

const cache = serializeAssetFile([...assets].map(([id, bytes]) => ({ id, bytes })))
if (parseAssetFile(cache)?.assets.size !== assets.size) throw Error('Bad geometry cache')
await Bun.write(file + '.assets', cache)
await Bun.write(file, JSON.stringify(doc, null, 2) + '\n')
console.log(`${doc.snapshot.assemblyComponents.length} components from ${parts.size} linked parts`)
