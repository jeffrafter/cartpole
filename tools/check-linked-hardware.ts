import {
  initGeometryKernel,
  computeGeometry,
} from '../../../boundary/client/src/renderer/src/worker/geometry.shared'
import {
  linkedMaterials,
  linkedPartFeatures,
  insertLinkedPart,
} from '../../../boundary/client/src/renderer/src/model/linkedComponents'
import { createEmptyDocumentModel } from '../../../boundary/client/src/renderer/src/model/document'
await initGeometryKernel()
for (const key of ['17hs4401', 'unit-b07bnd65c8', 'ruthex-m4-81']) {
  const path = process.cwd() + '/boundary/hardware/' + key + '.bdy'
  const parts = linkedMaterials(linkedPartFeatures(await Bun.file(path).text()))
  const doc = insertLinkedPart(createEmptyDocumentModel(), path, parts, [0, 0, 0], '@hardware/' + key)
  const r = await computeGeometry(doc.features, undefined, undefined, doc.assemblyComponents)
  console.log(
    key,
    doc.assemblyComponents.length,
    r.meshParts?.map((p) => p.material?.name)
  )
  if (r.meshParts?.length !== parts.length || r.meshParts.some((p) => !p.material?.color)) throw Error(key)
}
