import {
  initGeometryKernel,
  splitImportedStepContent,
} from '../../../boundary/client/src/renderer/src/worker/geometry.shared'
import { resolve } from 'node:path'
await initGeometryKernel()
const path = resolve(import.meta.dir, '../boundary/hardware/rail-2040.bdy')
const doc = await Bun.file(path).json()
const feature = doc.snapshot.features[0]
const { components } = await splitImportedStepContent(feature.content, null)
if (components.length !== 1 || components[0].contentFormat !== 'brep') throw Error('Expected one rail solid')
feature.contentFormat = 'brep'
feature.content = components[0].content
await Bun.write(path, JSON.stringify(doc, null, 2) + '\n')
