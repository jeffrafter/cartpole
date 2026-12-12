import { readFileSync, existsSync } from 'node:fs'
import { resolve } from 'node:path'
import library from '../boundary/hardware/boundary-library.json'
import catalog from '../boundary/bom-catalog.json'
const root = resolve(import.meta.dir, '../boundary')
const cache = resolve(root, '.product-cache')
const renders = resolve(root, 'hardware/thumbnails')
type Product = {
  name: string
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
const products = new Set(catalog.parts.map((p) => p.sku))
const models = new Map(library.components.map((c) => [c.id, c]))
const esc = (s: string) =>
  s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;')
function media(sku: string): Media | undefined {
  if (!products.has(sku)) return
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
  const m = path.match(/^\/media\/(B[A-Z0-9]{9})\/(\d+)\.jpg$/)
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
.copy p{white-space:pre-line;max-height:220px;overflow:auto}
h3{font-size:12px;letter-spacing:1.2px;text-transform:uppercase;margin:20px 0 8px}
.unit{border-top:1px solid #e3ebe6;padding:9px 0}.unit img{width:58px;height:58px;padding:4px;object-fit:contain;border-radius:10px;background:#f1f4f6}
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
#photos.single .stage button,#photos.single footer{display:none}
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
      const text = [...(d?.bullets ?? []), d?.description]
        .filter((s) => typeof s === 'string' && s.trim())
        .join('\n\n')
      const units =
        p.contents
          ?.map((c) => {
            const id = c.id.slice('@hardware/'.length)
            const model = models.get(id)
            const image = `<img loading="lazy" alt="" src="/renders/${esc(id)}.png">`
            const preview = `type="button" data-cad="${esc(id)}" data-title="${esc(c.name)}"`
            return `<div class="unit">${model?.file ? `<button ${preview} aria-label="Preview ${esc(c.name)}">${image}<strong>CAD</strong></button>` : image}<span>${model?.file ? `<button class="part-name" ${preview}>${esc(c.name)}</button>` : esc(c.name)}<small>${model?.file ? esc(model.note || 'simplified model') : 'Illustration · no CAD'} · <a href="/shop?parts=${encodeURIComponent(c.id)}">Find sources</a></small></span><b>${c.quantity === null ? 'Qty ?' : '× ' + c.quantity}</b></div>`
          })
          .join('') ?? ''
      const gallery = photos
        .map(
          (path, i) =>
            `<button type="button" aria-haspopup="dialog"><img src="${path}" loading="lazy" alt="Product view ${i + 1}"></button>`
        )
        .join('')
      return `<article><details ${keys.length ? 'open' : ''}><summary>${photos.length ? '<button class="cover-link" type="button" aria-haspopup="dialog"><img class="cover" loading="lazy" alt="Preview photos" src="' + photos[0] + '"></button>' : ''}<span class="title">${esc(p.description)}<span class="meta">${p.contents?.length ?? 0} component type${p.contents?.length === 1 ? '' : 's'} · ${photos.length} photo${photos.length === 1 ? '' : 's'} · ${sku}</span></span></summary>
 <div class="inside"><div class="actions"><a target="_blank" rel="noreferrer" href="${esc(listing.url)}">View on Amazon ↗</a><small>${esc(d?.source || 'Amazon product photos')}</small></div>
 <div class="gallery">${gallery}</div>
 ${d ? '<details class="copy"><summary>Listing description</summary><p>' + esc(d.title + '\n\n' + text) + '</p></details>' : ''}
 <h3>Components</h3>${units}</div></details></article>`
    })
    .join('')
  return new Response(
    `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hardware · bom.shop</title><style>${style}</style><main><header><a href="/shop"><strong>bom.shop</strong></a><small>LOCAL CATALOG</small></header><h1>Hardware</h1><p>${selected.length} product${selected.length === 1 ? '' : 's'} · Expand a pack to see its contents. Click a component name or CAD thumbnail to preview it. <a href="/shop">All products</a></p>${rows || 'No matching listings'}</main>
<dialog id="preview" aria-labelledby="part-title"><header><div><small>STEP PREVIEW</small><h2 id="part-title"></h2><small class="dimensions"></small><small> · Approximate model bounds</small></div><button class="close" aria-label="Close preview">✕</button></header>
<div class="stage"><canvas aria-label="Interactive CAD model"></canvas><output></output><button class="reset">Reset view</button><small>Drag to rotate · Scroll to zoom · Right-drag to pan</small></div>
<footer><a download>Download STEP</a><form method="post"><button>Open in Boundary</button></form></footer></dialog>
<dialog id="photos" aria-labelledby="photo-title">
<header><div><small>PRODUCT PHOTOS</small><h2 id="photo-title"></h2></div><output aria-live="polite"></output><button class="close" aria-label="Close photos">✕</button></header>
<div class="stage"><button type="button" class="large" title="Cmd-click to open original"><img alt=""></button>
<button class="prev" aria-label="Previous image">‹</button><button class="next" aria-label="Next image">›</button></div>
<footer><div class="strip"></div></footer></dialog>
<script defer src="/shop-photos.js"></script><script type="module" src="/viewer.js"></script></html>`,
    {
      headers: {
        'content-type': 'text/html; charset=utf-8',
        'Content-Security-Policy':
          "default-src 'none'; img-src 'self'; script-src 'self'; connect-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'",
      },
    }
  )
}
