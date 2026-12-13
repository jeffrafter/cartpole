// Repeatable single-axis experiments with the same 0.02 kg m² test load.
import { resolve } from 'node:path'
import { preset } from '../../../boundary/client/src/renderer/src/model/controller'
import { buildUrdfExport } from '../../../boundary/client/src/renderer/src/model/urdf'
import { parseDocument } from '../../../boundary/client/src/renderer/src/model/document'
import type { AssemblyComponent } from '../../../boundary/client/src/renderer/src/model/assembly'
const root = resolve(import.meta.dir, '..')
for (const id of ['robstride-02', 'robstride-03', 'robstride-05', 'moteus-c1']) {
  const rs = id.startsWith('robstride')
  const label = rs ? 'RobStride' : 'moteus C1'
  const catalog = rs
    ? parseDocument(await Bun.file(resolve(root, 'boundary/hardware/' + id + '.bdy')).text())
        .assemblyComponents[0].robotExport!.simulation!.motorSpec
    : undefined
  const controller = {
    ...preset(label),
    ranges: {
      kp: [8, 12] as [number, number],
      kd: [0.6, 0.84] as [number, number],
      latencyMs: [0, 3] as [number, number],
      effortScale: [0.9, 1] as [number, number],
    },
  }
  const components: AssemblyComponent[] = [
    {
      id: 'fixture',
      rootFeatureId: null,
      name: 'fixture',
      sourceMeshPartId: 'fixture',
      robotExport: {
        baseLink: true,
        massKg: 1,
        includeVisual: false,
        collisionMode: 'none',
        simulation: { motorSpec: catalog, comMm: [0, 0, 0], inertia: [0.01, 0, 0, 0.01, 0, 0.01] },
      },
    },
    {
      id: 'load',
      rootFeatureId: null,
      name: 'load',
      sourceMeshPartId: 'load',
      robotExport: {
        massKg: 1,
        includeVisual: false,
        collisionMode: 'none',
        simulation: {
          controller,
          drive: rs ? { sourceId: 'fixture', mode: 'transmission' } : undefined,
          joint: 'hinge',
          axis: [0, 0, 1],
          effort: catalog?.ratedNm ?? 2,
          velocity: 4,
          comMm: [0, 0, 0],
          inertia: [0.015, 0, 0, 0.015, 0, 0.02],
          metadata: { description: 'Synthetic bench load, simulation only', controller: id },
        },
      },
    },
  ]
  const result = buildUrdfExport({
    components,
    placements: [],
    meshParts: [],
    joints: [],
    axisEntryByFeatureId: new Map(),
    robotName: id,
    mujoco: true,
    omitGeometry: true,
  })
  const out = resolve(root, 'simulation/controllers/' + id + '.xml')
  await Bun.write(out, result.content)
  await Bun.write(out + '.json', result.metadata)
}
