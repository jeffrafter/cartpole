import { test, expect } from 'bun:test'
import { handleRegistry, openComponent } from './bom-registry'
const get = (route: string) => handleRegistry(new Request('http://localhost/api/' + route))
test('lookup by scoped supplier key, without personal order data or invented prices', async () => {
  const listing = await get('parts/%40amazon%2FB08SMFM3Z6?version=latest').json()
  expect(listing.listings).toEqual([
    { supplier: 'amazon', sku: 'B08SMFM3Z6', url: 'https://www.amazon.com/dp/B08SMFM3Z6' },
  ])
  expect(listing.evidence).toBeUndefined()
  expect(get('parts/%40amazon%2FB08SMFM3Z6?version=9').status).toBe(404)
})
test('search aliases and reject writes', async () => {
  expect(
    (await get('search?q=timing+belt').json()).some((p: { name: string }) => p.name === '@amazon/B08SMFM3Z6')
  ).toBe(true)
  expect(handleRegistry(new Request('http://localhost/api/search', { method: 'POST' })).status).toBe(405)
})
test('shop filters to the CLI selection', async () => {
  const page = await handleRegistry(new Request('http://localhost/shop?parts=%40amazon%2FB08SMFM3Z6')).text()
  expect(page).toContain('<header><a href="/shop"><strong>bom.shop</strong></a>')
  expect(page).toContain('Zeelo')
  expect(page).not.toContain('Treedix')
})

import { contents, sources, bySku } from './package-contents'
test('nested packages multiply known counts and preserve unknown quantities', () => {
  expect(
    contents('test', { test: [{ ref: 'pair', quantity: 5 }], pair: [{ ref: 'nut-m4', quantity: 2 }] })[0]
      .quantity
  ).toBe(10)
  expect(sources('@hardware/ruthex-m4-81')).toEqual([{ sku: 'B07YSV66Y5', perPack: 50 }])
  expect(sources('@hardware/mount-m4')).toEqual([
    { sku: 'B07D7P2DC3', perPack: 20 },
    { sku: 'B0CCJC73D5', perPack: 16 },
  ])
  const inserts = bySku.get('B0CLKDPN65')!
  expect(inserts).toHaveLength(15)
  expect(inserts.reduce((n, p) => n + p.quantity!, 0)).toBe(400)
  expect(bySku.get('B0C6PM9KGY')!.every((p) => p.quantity === null)).toBe(true)
  expect(() => contents('loop', { loop: [{ ref: 'loop', quantity: 1 }] })).toThrow('cycle')
})
test('component selection finds packs without converting installed counts to purchases', async () => {
  const r = await get('components?q=ruthex').json()
  expect(r[0].sources[0].perPack).toBe(50)
  const html = await handleRegistry(new Request('http://localhost/shop?parts=%40hardware%2Fmount-m4')).text()
  expect(html).toContain('Onyehn')
  expect(html).toContain('NEMA 23 steel')
  expect(html).not.toContain('Zeelo')
})
test('every catalog component has a local PNG, with no arbitrary file routes', async () => {
  const components = await get('components').json()
  for (const c of components) {
    const res = handleRegistry(new Request('http://localhost/renders/' + c.id.slice(10) + '.png'))
    expect(res.status).toBe(200)
    expect([...new Uint8Array(await res.arrayBuffer()).slice(0, 4)]).toEqual([137, 80, 78, 71])
  }
  for (const path of ['renders/unknown.png', 'media/B123456789/0.jpg', 'media/B07D7P2DC3/999.jpg']) {
    expect(handleRegistry(new Request('http://localhost/' + path)).status).toBe(404)
  }
})
test('shop expands components and offers CAD previews', async () => {
  const html = await handleRegistry(new Request('http://localhost/shop?parts=%40amazon%2FB07D7P2DC3')).text()
  expect(html).toContain('/renders/nema17-l.png')
  expect(html.match(/data-cad="nema17-l"/g)).toHaveLength(2)
  expect(html).toContain('href="/shop?parts=%40hardware%2Fnema17-l">Find sources</a>')
  expect(html).toContain('/renders/nut-m4-zinc.png')
})

test('CAD launch requires a local form and a known model', async () => {
  const origin = 'http://127.0.0.1:8794'
  const html = await handleRegistry(new Request(origin + '/shop?parts=%40amazon%2FB07D7P2DC3')).text()
  expect(html).toContain('data-cad="nut-m4-zinc"')
  expect(html).not.toContain('data-cad="unknown"')
  const paths: string[] = []
  const post = (id: string, source = origin) =>
    openComponent(
      new Request(origin + '/open-component/' + id, { method: 'POST', headers: { Origin: source } }),
      (path) => {
        paths.push(path)
      }
    ).status
  expect(post('nut-m4-zinc', 'https://example.com')).toBe(403)
  expect(post('..%2Fother')).toBe(404)
  expect(post('unknown')).toBe(404)
  expect(handleRegistry(new Request(origin + '/open-component/nut-m4-zinc')).status).toBe(405)
  expect(post('nut-m4-zinc')).toBe(204)
  expect(paths).toHaveLength(1)
  expect(paths[0]).toEndWith('/boundary/hardware/nut-m4-zinc.bdy')
})

test('every library model has colored Boundary geometry and a STEP-derived viewer asset', async () => {
  const catalog = await get('components').json()
  for (const c of catalog) {
    const id = c.id.slice(10)
    const doc = await Bun.file(import.meta.dir + '/../boundary/hardware/' + c.file).json()
    expect(doc.snapshot.features.length).toBeGreaterThan(0)
    const step = handleRegistry(new Request('http://localhost/cad/' + id + '.step'))
    expect(step.headers.get('content-type')).toBe('model/step')
    expect((await step.text()).includes('COLOUR_RGB')).toBe(true)
    const glb = handleRegistry(new Request('http://localhost/cad/' + id + '.glb'))
    const data = Buffer.from(await glb.arrayBuffer())
    expect(data.toString('ascii', 0, 4)).toBe('glTF')
    const model = JSON.parse(data.toString('utf8', 20, 20 + data.readUInt32LE(12)))
    for (const f of doc.snapshot.features) {
      const rgb = f.stepMetadata.colors[0].rgb
      expect(
        model.materials.some((m) =>
          rgb.every(
            (v, i) =>
              Math.abs(
                (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4) -
                  m.pbrMetallicRoughness.baseColorFactor[i]
              ) < 0.001
          )
        )
      ).toBe(true)
    }
  }
  for (const path of ['unknown.step', 'nut-m3.bdy', '..%2Fsecret.glb']) {
    expect(handleRegistry(new Request('http://localhost/cad/' + path)).status).toBe(404)
  }
})

test('Seekliny includes the packing-list kit and QWORK supplies two assembled plates', () => {
  const kit = bySku.get('B0DY7FKZSV')!
  expect(Object.fromEntries(kit.map((c) => [c.id, c.quantity]))).toEqual({
    '@hardware/rail-2040': 4,
    '@hardware/rail-inside': 8,
    '@hardware/rail-angle': 8,
    '@hardware/rail-set-screw': 16,
    '@hardware/rail-button-screw': 16,
    '@hardware/rail-t-nut': 16,
    '@hardware/rail-key': 2,
  })
  expect(sources('@hardware/unit-b0bghm898b')).toEqual([{ sku: 'B0BGHM898B', perPack: 2 }])
})

test('shop search indexes component names and serves the local filter', async () => {
  const html = await handleRegistry(new Request('http://localhost/shop')).text()
  expect(html).toContain('id="filter"')
  expect(html).toContain('src="/shop-search.js"')
  const rows = Array.from(html.matchAll(/<article data-search="([^"]+)"/g), (m) => m[1])
  for (const term of ['screw', 'bolt', 'socket-m4x8']) {
    const count = rows.filter((row) => row.includes(term)).length
    expect(count).toBeGreaterThan(0)
    expect(count).toBeLessThan(rows.length)
  }
  expect(handleRegistry(new Request('http://localhost/shop-search.js')).status).toBe(200)
})

test('shop listings have unique supplier keys and small motors are searchable', async () => {
  const all = await get('search').json()
  expect(new Set(all.map((p: { name: string }) => p.name)).size).toBe(all.length)
  const motors = await get('search?q=small+motor').json()
  expect(motors.map((p: { name: string }) => p.name)).toEqual(
    expect.arrayContaining(['B0BFRR3Y4G', 'B01JY3H4MA', 'B073YFR5WR', 'B07Q1ZV4MJ'].map(sku => '@amazon/' + sku))
  )
})

test('Seeed actuators link to vendor listings and use single-unit packs', async () => {
  const matches = await get('search?q=robstride').json()
  expect(matches).toHaveLength(3)
  for (const p of matches) {
    expect(p.name).toMatch(/^@seeed\/\d{9}$/)
    expect(p.listings[0].url).toStartWith('https://www.seeedstudio.com/')
    expect(p.contents[0].quantity).toBe(1)
    const page = await handleRegistry(new Request('http://localhost/shop?parts=' + encodeURIComponent(p.name))).text()
    expect(page).toContain('View on Seeed Studio')
    expect(page).toContain('data-cad="robstride-')
    expect(page).not.toContain('View on Amazon')
  }
})

test('MJ5208 is sourced through the mjbots kit with one motor and one controller', async () => {
  const matches = await get('search?q=mj5208').json()
  const kit = matches.find((p: { name: string }) => p.name === '@mjbots/moteus-r4-11-devkit')
  expect(kit.listings[0].url).toBe('https://mjbots.com/products/moteus-r4-11-developer-kit')
  expect(kit.contents.map((c: { id: string; quantity: number }) => [c.id, c.quantity])).toEqual([
    ['@hardware/moteus-r411', 1],
    ['@hardware/mj5208', 1],
  ])
  const html = await handleRegistry(new Request('http://localhost/shop?parts=%40hardware%2Fmj5208')).text()
  expect(html).toContain('View on mjbots')
  expect(html).toContain('data-cad="mj5208"')
})

test('every shop listing resolves to local CAD including nested kits', async () => {
  const products = await get('search').json()
  const components = new Set((await get('components').json()).filter((c: { file?: string }) => c.file).map((c: { id: string }) => c.id))
  for (const product of products) {
    expect(product.contents?.length, product.name).toBeGreaterThan(0)
    for (const item of product.contents) expect(components.has(item.id), item.id).toBe(true)
  }
  const page = await handleRegistry(new Request('http://localhost/shop')).text()
  expect(page).not.toContain('Listing only')
})

import { listingCopy } from './shop'
test('listing copy drops glyphs, restores joins and skips repeated sentences', () => {
  const html = listingCopy(
    'Kit',
    ['💎【Supply Voltage】：3.3 V', 'PRECISE 1/4 OZ SEGMENTS: Each weighs 1/4 oz.'],
    'Supply Voltage: 3.3 V. Features:The belt fits. Package: - M3x6: 100pcs - M3x8: 100pcs - M3x10: 100pcs - M3x12: 100pcs'
  )
  expect(html).toContain('<li><b>Supply Voltage</b> 3.3 V</li>')
  expect(html).toContain('<b>Precise 1/4 oz segments</b>')
  expect(html).toContain('Features: The belt fits.')
  expect(html.match(/Supply Voltage/g)).toHaveLength(1)
  expect(html).toContain('<li>M3x12: 100pcs</li>')
  expect(html).not.toContain('💎')
  expect(listingCopy('Empty', [], '')).toBe('')
})
