import { test, expect } from 'bun:test'
import { handleRegistry } from './bom-registry'
import catalog from '../boundary/motors.json'
import { linkedPartFeatures } from '../../../boundary/client/src/renderer/src/model/linkedComponents'
import { readMotors } from '../../../boundary/client/src/renderer/src/model/motorStep'
import { resolveDrive } from '../../../boundary/client/src/renderer/src/model/motor'
for (const [id, spec] of Object.entries(catalog))
  test('catalog → assembly → STEP ' + id, async () => {
    const raw = await Bun.file('boundary/hardware/' + id + '.bdy').text()
    let source
    linkedPartFeatures(raw, null, (s) => {
      source = s
    })
    expect(source).toEqual(spec)
    const step = await Bun.file('boundary/hardware/cad/' + id + '.step').text()
    expect(readMotors(step)[0].simulation.motorSpec).toEqual(spec)
    const parts = await handleRegistry(new Request('http://localhost/api/components?q=' + id)).json()
    expect(parts[0].motor).toEqual(spec)
    const c = JSON.parse(raw).snapshot.assemblyComponents[0]
    const drive = resolveDrive(
      { sourceId: c.id, mode: 'electrical', busV: id === '17hs4401' ? 12 : 48, pulleyTeeth: 20, pitchMm: 2 },
      [c],
      id === '17hs4401'
    )
    if ('ratedNm' in spec) expect(drive.limit).toEqual(spec.ratedNm)
    else expect(drive.scale).toBeCloseTo((2 * Math.PI) / 0.04)
  })
test('shop and supplier pack expose motor specifications', async () => {
  const html = await handleRegistry(new Request('http://localhost/shop?parts=@hardware/robstride-03')).text()
  expect(html).toContain('Rated torque (N·m)')
  const listing = await handleRegistry(new Request('http://localhost/api/parts/%40seeed%2F100081690')).json()
  expect(listing.contents[0].motor.ratedNm).toBe(20)
})
