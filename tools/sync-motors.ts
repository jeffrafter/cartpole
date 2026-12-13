// Update only catalog fields. Keep instance calibration and source geometry intact.
import { resolve } from 'node:path'
import { existsSync, readFileSync, writeFileSync, renameSync } from 'node:fs'
import motors from '../boundary/motors.json'
import { checkSpec } from '../../../boundary/client/src/renderer/src/model/motor'
import { embedMotors, readMotors } from '../../../boundary/client/src/renderer/src/model/motorStep'

const root = resolve(import.meta.dir, '../boundary/hardware')
const keys = process.argv.slice(2)
const write = (path: string, data: string) => {
  const tmp = path + '.motor.tmp'
  writeFileSync(tmp, data, { flag: 'wx' })
  renameSync(tmp, path)
}
for (const [id, spec] of Object.entries(motors)) {
  if (keys.length && !keys.includes(id)) continue
  checkSpec(spec as Parameters<typeof checkSpec>[0])
  const file = resolve(root, id + '.bdy')
  const doc = JSON.parse(readFileSync(file, 'utf8'))
  if (doc.documentId !== 'document:hardware:' + id || doc.loro)
    throw Error('Unexpected hardware document: ' + id)
  const s = doc.snapshot
  const cid = 'component:hardware:' + id
  if (!s.assemblyComponents.length) {
    s.assemblyComponents.push({
      id: cid,
      name: spec.model,
      rootFeatureId: s.features[0].id,
      sourceMeshPartId: 'component-body:' + cid,
      featureIds: s.features.map((f: { id: string }) => f.id),
    })
  }
  if (s.assemblyComponents.length !== 1) throw Error('Expected one motor component')
  const c = s.assemblyComponents[0]
  c.robotExport ??= {}
  c.robotExport.simulation ??= {}
  c.robotExport.simulation.motorSpec = spec
  write(file, JSON.stringify(doc, null, 2) + '\n')
  const path = resolve(root, 'cad', id + '.step')
  if (!existsSync(path)) continue
  const step = readFileSync(path, 'utf8')
  const records = [{ id: c.id, name: c.name, simulation: c.robotExport.simulation }]
  if (JSON.stringify(readMotors(step)) !== JSON.stringify(records)) {
    const clean = step.replace(
      /#\d+ = PROPERTY_DEFINITION\('Boundary motor properties','',#\d+\);\n(?:#\d+ = [^\n]+;\n){4}(?=ENDSEC;)/,
      ''
    )
    const data = embedMotors(clean, records)
    if (JSON.stringify(readMotors(data)) !== JSON.stringify(records))
      throw Error('Motor STEP round trip failed')
    write(path, data)
  }
  console.log(spec.model)
}
