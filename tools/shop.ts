import { motorFor } from './package-contents'
import { readFileSync, existsSync } from 'node:fs'
import { resolve } from 'node:path'
import library from '../boundary/hardware/boundary-library.json'
import orders from '../boundary/shop-orders.json'
import catalog from '../boundary/bom-catalog.json'
const root = resolve(import.meta.dir, '../boundary')
const cache = resolve(root, '.product-cache')
const renders = resolve(root, 'hardware/thumbnails')
type Product = {
  name: string
  keywords?: string[]
  description: string
  contents?: { id: string; name: string; quantity: number | null }[]
  listings: { sku: string; url: string }[]
}
type Media = {
  id: string
  title: string
  cached: string[]
  bullets: string[]
  description?: string
  source?: string
}
const products = new Set([...catalog.parts, ...orders].map((p) => p.sku))
const references = new Map(orders.map((row) => [row.sku, row]))
const models = new Map(library.components.map((c) => [c.id, c]))
const notes = new Map(
  [...catalog.parts, ...orders].flatMap((p) => ('detail' in p && p.detail ? [[p.sku, p.detail as string]] : []))
)
const esc = (s: string) =>
  s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;')
// Scraped listing copy: drop decorative glyphs and bracket labels, fold
// fullwidth forms, and restore the spaces lost where paragraphs were joined.
const acronym = /^(PLA|ABS|PETG|TPU|PCB|USB|AWG|LED|RGB|DC|AC|CNC|PWM|IIC|I2C|SPI|UART|CAN|GPIO|ADC|JST|XH|PH|GH|NEMA|ESP32|UL|PA66|RC|IR|SSR|MOSFET|DIY|3D|RAMPS|PC|PVC|PET|CPU|ID|HD|II|V2|V3|FDM|AMS|RFID|M\d[\w.]*|\d.*)$/
export function tidy(s: string) {
  return s
    .normalize('NFKC')
    .replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}●•★☆✔✓➤►▶◆◇■□]/gu, ' ')
    .replace(/【\s*([^】]*?)\s*】\s*[:-]?\s*/g, (_, label) => (label ? label + ': ' : ''))
    .replace(/-{3,}/g, ': ')
    .replace(/([a-z0-9)%°\]])([.:;,!?])(?=[A-Z])/g, '$1$2 ')
    .replace(/([a-z)])([A-Z][A-Za-z]{0,12}:)/g, '$1 · $2')
    .replace(/([a-z])(\d+\s?(?:pcs|x)\b)/gi, '$1 · $2')
    .replace(/^\s*\d+[.)]\s*/, '')
    .replace(/\s+/g, ' ')
    .trim()
}
const sentenceCase = (label: string) =>
  /[a-z]/.test(label)
    ? label
    : label
        .split(' ')
        .map((w, i) => (acronym.test(w) ? w : i ? w.toLowerCase() : w[0] + w.slice(1).toLowerCase()))
        .join(' ')
const key = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, '')
// Dash-separated spec dumps read better as a list.
const paragraph = (text: string) => {
  const parts = text.split(/\s+-\s+/)
  return parts.length > 3
    ? `<p>${esc(parts[0])}</p><ul>${parts.slice(1).map((p) => `<li>${esc(p)}</li>`).join('')}</ul>`
    : `<p>${esc(text)}</p>`
}
export function listingCopy(title: string, bullets: string[], description = '', note = '') {
  const items = bullets.map(tidy).filter(Boolean)
  const seen = key(title + items.join(''))
  const rest = tidy(description)
    .split(/(?<=[.!?])\s+(?=[A-Z0-9])/)
    .filter((s) => key(s).length > 2 && !seen.includes(key(s)))
  const body = [
    note && `<p class="note"><b>Notes</b> ${esc(note)}</p>`,
    items.length &&
      '<ul>' +
        items
          .map((b) => {
            const m = b.match(/^([^:]{2,60}?):\s+(.+)$/)
            return '<li>' + (m ? `<b>${esc(sentenceCase(m[1]))}</b> ${esc(m[2])}` : esc(b)) + '</li>'
          })
          .join('') +
        '</ul>',
    rest.length && paragraph(rest.join(' ')),
  ].filter(Boolean)
  return body.length
    ? `<details class="copy"><summary>Listing description</summary><div class="listing"><p class="lead">${esc(tidy(title))}</p>${body.join('')}</div></details>`
    : ''
}
function media(sku: string): Media | undefined {
  if (!products.has(sku)) return
  const reference = references.get(sku)
  if (reference && !existsSync(resolve(cache, sku + '.json'))) {
    return {
      id: sku,
      title: reference.name,
      cached: (reference.referenceImages ?? []).filter((id) => existsSync(resolve(cache, id + '.jpg'))),
      bullets: [],
      description: reference.detail,
      source: reference.supplier === 'seeed' ? 'Seeed Studio · product photos and drawing' : reference.supplier === 'mjbots' ? 'mjbots product photos' : 'Reference photos · variants may differ',
    }
  }
  try {
    const d = JSON.parse(readFileSync(resolve(cache, sku + '.json'), 'utf8'))
    if (d.id !== sku || typeof d.title !== 'string' || !Array.isArray(d.cached)) return
    d.cached = d.cached.filter(
      (id: unknown) =>
        typeof id === 'string' && /^[A-Za-z0-9+_-]{5,40}$/.test(id) && existsSync(resolve(cache, id + '.jpg'))
    )
    return d
  } catch {
    return
  }
}
export function asset(path: string) {
  const cad = path.match(/^\/cad\/([\w.-]+)\.(step|glb)$/)
  if (cad && models.get(cad[1])?.file === cad[1] + '.bdy') {
    const filename = cad[1] + '.' + cad[2]
    const file = resolve(root, 'hardware/cad', filename)
    if (existsSync(file))
      return new Response(Bun.file(file), {
        headers: {
          'Content-Type': cad[2] === 'step' ? 'model/step' : 'model/gltf-binary',
          'Content-Disposition':
            (cad[2] === 'step' ? 'attachment' : 'inline') + '; filename="' + filename + '"',
          'Cache-Control': 'private, no-cache',
          'X-Content-Type-Options': 'nosniff',
        },
      })
  }
  const m = path.match(/^\/media\/([A-Za-z0-9_.-]+)\/(\d+)\.jpg$/)
  const thumbnail = path.match(/^\/renders\/([\w.-]+)\.png$/)
  const photo = m && media(m[1])?.cached[Number(m[2])]
  const file = photo
    ? resolve(cache, photo + '.jpg')
    : thumbnail && models.has(thumbnail[1])
      ? resolve(renders, thumbnail[1] + '.png')
      : undefined
  if (!file || !existsSync(file)) return new Response(null, { status: 404 })
  return new Response(Bun.file(file), {
    headers: { 'Cache-Control': 'private, no-cache', 'X-Content-Type-Options': 'nosniff' },
  })
}
const style = `
*{box-sizing:border-box}body{font:15px/1.5 system-ui;color:#203734;margin:0;background:#f4f6f4}
main{max-width:950px;margin:auto;padding:38px 24px 90px}header,summary,.unit,.actions{display:flex;align-items:center;gap:16px}
header{justify-content:space-between}h1{letter-spacing:-1.2px;font-size:32px;margin:10px 0 4px}small,.meta{color:#667977;font-size:12px}
#filter{width:100%;border:1px solid #ccdad4;background:white;border-radius:12px;padding:13px 16px;font:inherit;color:inherit;margin-bottom:12px}
#filter:focus{outline:2px solid #126751;outline-offset:1px}
header>a{color:inherit}header strong{font-size:20px;letter-spacing:-.8px}a{color:#126751;text-decoration:none}a:hover{text-decoration:underline}
p{margin:0 0 22px;color:#596e6a}article{border:1px solid #dce4e0;background:white;border-radius:15px;margin:12px 0;overflow:hidden}
summary{padding:16px 20px;cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}
summary:hover{background:#fafffc}summary:after{content:'+';font-size:24px;color:#50766a}details[open]>summary:after{content:'−'}
.cover{width:96px;height:86px;object-fit:contain;background:white;border-radius:8px}
.title{flex:1;min-width:0;font-size:17px;line-height:1.35;font-weight:600}
.meta{display:block;margin-top:7px;font-weight:450}
.inside{padding:0 20px 18px}.actions{justify-content:space-between;flex-wrap:wrap;padding:8px 0}
.gallery{display:flex;gap:8px;overflow:auto;padding:8px 0}
.gallery img{width:92px;height:86px;object-fit:contain;border:1px solid #dee6e3;border-radius:8px}
.gallery button:hover img{border-color:#126751}
.copy{font-size:14px;color:#50615d}.copy summary{padding:10px 0;justify-content:space-between}.copy summary:after{font-size:17px}
.listing{max-height:300px;overflow:auto;padding-right:6px}.listing p{margin:0 0 10px}.listing .lead{font-weight:600;color:#36554e}
.listing ul{margin:0 0 10px;padding-left:18px}.listing li{margin:0 0 6px}.listing b{color:#36554e}.note{background:#edf6f2;border-radius:8px;padding:8px 10px}
h3{font-size:12px;letter-spacing:1.2px;text-transform:uppercase;margin:20px 0 8px}
.unit{border-top:1px solid #e3ebe6;padding:9px 0}.unit img{width:58px;height:58px;padding:4px;object-fit:contain;border-radius:10px;background:#f1f4f6}
.motor dl{display:grid;grid-template-columns:1fr auto;gap:6px 14px;font-size:13px}
.motor dd{margin:0;font-variant-numeric:tabular-nums;text-align:right;color:#154436}
.unit a{font-size:12px}.unit .part-name{display:inline;background:none;border:0;padding:0;font:inherit;letter-spacing:normal;text-align:left;color:#126751}.unit .part-name:hover{background:none;text-decoration:underline}.unit button{color:#126751;background:#edf6f2;border:1px solid #cee3da;border-radius:8px;padding:7px 10px;cursor:pointer;font:600 12px system-ui}.unit button:hover{background:#d9ede5}.unit span{flex:1}.unit small{display:block}.unit b{color:#36554e;font-variant-numeric:tabular-nums}
button{font:inherit;cursor:pointer;color:inherit;border:0;border-radius:9px;background:#edf2f0;padding:8px 13px}
.unit button{display:grid;place-items:center;gap:2px;padding:3px 3px 5px;font-size:10px;letter-spacing:1px}
dialog{width:min(790px,94vw);padding:0;color:#203734;border:0;border-radius:18px;box-shadow:0 20px 60px #142b3344}
dialog::backdrop{background:#11282688;backdrop-filter:blur(4px)}
dialog header,dialog footer{padding:16px 20px;gap:13px;display:flex;align-items:center;flex-wrap:wrap}
dialog header div{flex:1}dialog h2{font-size:18px;margin:3px 0}
dialog footer form{margin-left:auto}dialog footer button{background:#126751;color:white;font-weight:600}
.cover-link{display:flex;cursor:zoom-in}
.gallery button,.cover-link,#photos .large{padding:0;background:transparent;cursor:zoom-in}
#photos .stage .large{position:static;transform:none;border-radius:0;display:block;width:100%;height:auto;background:white;cursor:default;box-shadow:none;padding:0}
.large img{display:block;width:100%;height:min(54vh,500px);object-fit:contain}
#photos .stage button:not(.large){position:absolute;top:50%;transform:translateY(-50%);font-size:24px;border-radius:50%;width:40px;height:40px;padding:0;box-shadow:0 2px 10px #132d3220}
.prev{left:10px}.next{right:10px}
#photos footer{flex-wrap:nowrap;border-top:1px solid #edf2f0}
.strip{display:flex;overflow-x:auto;gap:6px;padding:3px}
.strip button{padding:3px;background:white;border:2px solid transparent}
.strip button[aria-current]{border-color:#126751}
.strip img{width:48px;height:48px;object-fit:contain;display:block}
#photos.single .prev,#photos.single .next,#photos.single footer{display:none}
#photos output{font-size:13px;color:#667977}
dialog button:hover{filter:brightness(.93)}
.stage{position:relative;background:radial-gradient(ellipse at center,#fafbfb,#e7eeef);isolation:isolate}
.stage canvas{display:block;width:100%;height:min(54vh,500px);cursor:grab;touch-action:none}
.stage canvas:active{cursor:grabbing}
.stage output{position:absolute;top:45%;left:10%;width:80%;text-align:center;pointer-events:none}
.stage .reset{position:absolute;top:12px;right:14px;background:white;font-size:13px}
.stage small{position:absolute;bottom:10px;left:16px;pointer-events:none}
@media(max-width:560px){main{padding:22px 12px}.cover{width:65px;height:65px}summary{gap:10px;padding:12px}.title{font-size:14px}.unit{font-size:13px;gap:10px}}
`
const motorLabels: Record<string, string> = {
  ratedNm: 'Rated torque (N·m)', peakNm: 'Peak torque (N·m)', holdingNm: 'Holding torque (N·m)',
  noLoadRpm: 'No-load speed (rpm)', ktNmPerA: 'Output torque constant (N·m/A)',
  massKg: 'Mass (kg)', ratio: 'Reduction', ratedVoltageV: 'Rated voltage (V)',
  minVoltageV: 'Minimum voltage (V)', maxVoltageV: 'Maximum voltage (V)',
  ratedPhaseApk: 'Rated phase current (A peak)', peakPhaseApk: 'Maximum phase current (A peak)',
  phaseCurrentA: 'Phase current (A)', resistanceOhm: 'Resistance (Ω)', inductanceH: 'Inductance (H)',
  stepDeg: 'Step angle (°)',
}
function motorDetails(motor: NonNullable<ReturnType<typeof motorFor>>) {
  const rows = Object.entries(motor).flatMap(([key, value]) =>
    typeof value === 'number' && motorLabels[key]
      ? [`<dt>${esc(motorLabels[key])}</dt><dd>${Number(value.toPrecision(6))}</dd>`]
      : [])
  return `<details class="copy motor"><summary>Motor properties · ${esc(motor.model)}</summary>
    <dl>${rows.join('')}</dl><p>${esc(motor.note)}</p>
    <a href="${esc(motor.source)}" target="_blank" rel="noopener">Specification source</a></details>`
}
export function shop(url: URL, parts: Product[]) {
  const keys = (url.searchParams.get('parts') ?? '').split(',').filter(Boolean)
  const selected = parts.filter(
    (p) => !keys.length || keys.includes(p.name) || p.contents?.some((c) => keys.includes(c.id))
  )
  const rows = selected
    .map((p) => {
      const listing = p.listings[0],
        sku = listing.sku,
        d = media(sku)
      const photos = d?.cached.map((_, i) => '/media/' + sku + '/' + i + '.jpg') ?? []
      const note = notes.get(sku) ?? ''
      const copy = d
        ? listingCopy(d.title, d.bullets, d.description, d.description === note ? '' : note)
        : ''
      const units =
        p.contents
          ?.map((c) => {
            const id = c.id.slice('@hardware/'.length)
            const model = models.get(id)
            const motor = motorFor(id)
            const specs = motor ? motorDetails(motor) : ''
            const image = `<img loading="lazy" alt="" src="/renders/${esc(id)}.png">`
            const preview = `type="button" data-cad="${esc(id)}" data-title="${esc(c.name)}"`
            return `<div class="unit">${model?.file ? `<button ${preview} aria-label="Preview ${esc(c.name)}">${image}<strong>CAD</strong></button>` : image}<span>${model?.file ? `<button class="part-name" ${preview}>${esc(c.name)}</button>` : esc(c.name)}<small>${model?.file ? esc(model.note || 'simplified model') : 'Illustration · no CAD'} · <a href="/shop?parts=${encodeURIComponent(c.id)}">Find sources</a></small>${specs}</span><b>${c.quantity === null ? 'Qty ?' : '× ' + c.quantity}</b></div>`
          })
          .join('') ?? ''
      const gallery = photos
        .map(
          (path, i) =>
            `<button type="button" aria-haspopup="dialog"><img src="${path}" loading="lazy" alt="Product view ${i + 1}"></button>`
        )
        .join('')
      const search = [
        p.description,
        references.get(sku)?.detail ?? "",
        p.name,
        sku,
        ...(p.keywords ?? []),
        ...(p.contents ?? []).flatMap((c) => [c.name, c.id, ...(models.get(c.id.slice(10))?.keywords ?? [])]),
      ]
        .join(' ')
        .toLowerCase()
      return `<article data-search="${esc(search)}"><details ${keys.length ? 'open' : ''}><summary>${photos.length ? '<button class="cover-link" type="button" aria-haspopup="dialog"><img class="cover" loading="lazy" alt="Preview photos" src="' + photos[0] + '"></button>' : p.contents?.length && references.has(sku) ? `<img class="cover" alt="CAD preview" src="/renders/${esc(p.contents[0].id.slice(10))}.png">` : ''}<span class="title">${esc(p.description)}<span class="meta">${p.contents?.length ? `${p.contents.length} component type${p.contents.length === 1 ? '' : 's'}` : 'Listing only'} · ${photos.length} photo${photos.length === 1 ? '' : 's'} · ${sku}</span></span></summary>
 <div class="inside"><div class="actions"><a target="_blank" rel="noreferrer" href="${esc(listing.url)}">View on ${references.get(sku)?.supplier === 'seeed' ? 'Seeed Studio' : references.get(sku)?.supplier === 'mjbots' ? 'mjbots' : 'Amazon'} ↗</a><small>${esc(d?.source || 'Amazon product photos')}</small></div>
 <div class="gallery">${gallery}</div>
 ${copy}
 ${units ? '<h3>Components</h3>' + units : ''}</div></details></article>`
    })
    .join('')
  return new Response(
    `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hardware · bom.shop</title><style>${style}</style><main><header><a href="/shop"><strong>bom.shop</strong></a><small>LOCAL CATALOG</small></header><h1>Hardware</h1><input type="search" id="filter" aria-label="Search products and components" placeholder="Search products, parts, sizes or ASIN…" autocomplete="off"><p><span id="matches" aria-live="polite">${selected.length} product${selected.length === 1 ? '' : 's'}</span> · Expand a pack to see its contents. Click a component name or CAD thumbnail to preview it. <a href="/shop">All products</a></p><p id="empty" hidden>No matches. Try a part name or size.</p>${rows}</main>
<dialog id="preview" aria-labelledby="part-title"><header><div><small>STEP PREVIEW</small><h2 id="part-title"></h2><small class="dimensions"></small><small> · Approximate model bounds</small></div><button class="close" aria-label="Close preview">✕</button></header>
<div class="stage"><canvas aria-label="Interactive CAD model"></canvas><output></output><button class="reset">Reset view</button><small>Drag to rotate · Scroll to zoom · Right-drag to pan</small></div>
<footer><a download>Download STEP</a><form method="post"><button>Open in Boundary</button></form></footer></dialog>
<dialog id="photos" aria-labelledby="photo-title">
<header><div><small>PRODUCT PHOTOS</small><h2 id="photo-title"></h2></div><output aria-live="polite"></output><button class="close" aria-label="Close photos">✕</button></header>
<div class="stage"><button type="button" class="large" title="Cmd-click to open original"><img alt=""></button>
<button class="prev" aria-label="Previous image">‹</button><button class="next" aria-label="Next image">›</button></div>
<footer><div class="strip"></div></footer></dialog>
<script defer src="/shop-search.js"></script><script defer src="/shop-photos.js"></script><script type="module" src="/viewer.js"></script></html>`,
    {
      headers: {
        'content-type': 'text/html; charset=utf-8',
        'Content-Security-Policy':
          "default-src 'none'; img-src 'self'; script-src 'self'; connect-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'",
      },
    }
  )
}
