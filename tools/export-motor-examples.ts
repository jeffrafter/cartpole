import { parseAssetFile } from '../../../boundary/client/src/renderer/src/model/documentAssetFile'
import { parseDocument } from '../../../boundary/client/src/renderer/src/model/document'
import { buildAssemblyMeshParts } from '../../../boundary/client/src/renderer/src/model/assemblyMeshParts'
import { buildUrdfExport } from '../../../boundary/client/src/renderer/src/model/urdf'
import { reconcileAssemblyComponents } from '../../../boundary/client/src/renderer/src/model/assembly'
import {
  computeGeometry,
  initGeometryKernel,
} from '../../../boundary/client/src/renderer/src/worker/geometry.shared'
import { resolve } from 'node:path'
const root = resolve(import.meta.dir, '..')
const path = resolve(root, 'boundary/Cartpole NEMA.bdy')
const sidecar = Bun.file(path + '.assets')
const assets = (await sidecar.exists()) ? parseAssetFile(await sidecar.arrayBuffer())?.assets : null
const d = parseDocument(await Bun.file(path).text(), assets)
if (d.features.some((f) => f.type === 'imported_step' && !f.content))
  throw Error('Missing STEP assets for ' + path)
const sim = d.assemblyComponents.find((c) => c.name === 'Cart Base')!.robotExport!.simulation!
if (!sim.drive) throw Error('Link the motor to Cart Base before exporting')
await initGeometryKernel()
const r = await computeGeometry(d.features, undefined, undefined, d.assemblyComponents)
const parts = buildAssemblyMeshParts(r.meshParts, r.mesh, d.features, d.assemblyComponents)!
for (const mode of ['ideal', 'transmission', 'electrical'] as const) {
  sim.drive.mode = mode
  for (const mujoco of [true, false]) {
    const result = buildUrdfExport({
      robotName: 'Cartpole',
      components: reconcileAssemblyComponents(d.assemblyComponents, parts),
      placements: d.assemblyPlacements,
      joints: d.assemblyJoints,
      meshParts: parts,
      axisEntryByFeatureId: new Map(r.axes.axes.map((a) => [a.featureId, a])),
      mujoco,
      training: true,
      omitGeometry: true,
    })
    const file = resolve(
      root,
      'simulation/',
      (mode === 'ideal' ? 'training' : mode) + (mujoco ? '.xml' : '.urdf')
    )
    const model = JSON.parse(result.metadata)
    if (model.dof !== 2 || model.links.filter((l: any) => l.motor).length !== 1)
      throw Error('Unexpected cartpole topology')
    await Bun.write(file, result.content)
    await Bun.write(file + '.json', result.metadata)
    console.log(file, model.links.find((l: any) => l.motor).drive.mode)
  }
}
await Bun.write(
  resolve(root, 'simulation/boundary_motor.py'),
  Bun.file(resolve(root, '../../boundary/client/src/main/boundary_motor.py'))
)
