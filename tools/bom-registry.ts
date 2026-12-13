import { lstatSync, existsSync } from 'node:fs'
import { resolve } from 'node:path'
import { shop, asset } from './shop'
// Offline fixture for the current boms/bom/cli API. The catalog describes
// supplier packs. A listing says nothing about stock or the installed count.
import { bySku, sources, motorFor } from './package-contents'
import library from '../boundary/hardware/boundary-library.json'
import orders from '../boundary/shop-orders.json'
import catalog from '../boundary/bom-catalog.json'

const parts = [...catalog.parts, ...orders].map(({ supplier, sku, name, keywords }) => ({
  name: '@' + supplier + '/' + sku,
  version: '0.1.0',
  description: name,
  contents: bySku.get(sku),
  keywords,
  listings:
    supplier === 'local'
      ? []
      : [
          {
            supplier,
            sku,
            url: orders.find((row) => row.sku === sku)?.url ?? 'https://www.amazon.com/dp/' + sku,
          },
        ],
}))

function launchBoundary(path: string) {
  const client = resolve(import.meta.dir, '../../../boundary/client')
  const electron = resolve(client, 'node_modules/electron/dist/Electron.app/Contents/MacOS/Electron')
  if (!existsSync(resolve(client, 'out/main/index.js'))) throw new Error('Missing build')
  const child = Bun.spawn([electron, client, '--boundary-cad=' + path], {
    cwd: client,
    stdin: 'ignore',
    stdout: 'ignore',
    stderr: 'ignore',
  })
  child.unref()
}

export function openComponent(request: Request, launch = launchBoundary) {
  const url = new URL(request.url)
  if (request.method !== 'POST') return new Response(null, { status: 405 })
  if (!['127.0.0.1', 'localhost'].includes(url.hostname) || request.headers.get('Origin') !== url.origin)
    return new Response(null, { status: 403 })
  const id = url.pathname.match(/^\/open-component\/([a-zA-Z0-9.-]+)$/)?.[1]
  const model = library.components.find((c) => c.id === id)
  if (!model?.file || model.file !== id + '.bdy') return new Response(null, { status: 404 })
  const path = resolve(import.meta.dir, '../boundary/hardware', model.file)
  if (!lstatSync(path, { throwIfNoEntry: false })?.isFile()) return new Response(null, { status: 404 })
  try {
    launch(path)
    return new Response(null, { status: 204 })
  } catch {
    return new Response('Could not launch Boundary. Check the local Boundary client build.', { status: 503 })
  }
}

export function handleRegistry(request: Request) {
  const url = new URL(request.url)
  if (url.pathname.startsWith('/open-component/')) return openComponent(request)
  if (request.method !== 'GET') return new Response(null, { status: 405 })
  if (url.pathname === '/shop-photos.js' || url.pathname === '/shop-search.js')
    return new Response(Bun.file(resolve(import.meta.dir, url.pathname.slice(1))), {
      headers: { 'Content-Type': 'text/javascript', 'Cache-Control': 'no-store' },
    })
  if (url.pathname === '/api/components') {
    const query = url.searchParams.get('q')?.toLowerCase() ?? ''
    return Response.json(
      library.components
        .filter((c) => [c.name, c.id, ...c.keywords].join(' ').toLowerCase().includes(query))
        .map((c) => ({ ...c, motor:motorFor(c.id), id: '@hardware/' + c.id, sources: sources('@hardware/' + c.id) }))
    )
  }
  if (url.pathname === '/shop') return shop(url, parts)
  if (
    url.pathname.startsWith('/cad/') ||
    url.pathname.startsWith('/media/') ||
    url.pathname.startsWith('/renders/')
  )
    return asset(url.pathname)
  if (url.pathname === '/api/search') {
    const words = (url.searchParams.get('q') ?? '').toLowerCase().split(/\s+/)
    return Response.json(
      parts.filter((p) => {
        const text = [p.name, p.description, ...p.keywords, ...(p.contents ?? []).flatMap((c) => [c.id, c.name])].join(' ').toLowerCase()
        return words.every((word) => text.includes(word))
      })
    )
  }
  const match = url.pathname.match(/^\/api\/parts\/([^/]+)$/)
  if (match) {
    let key
    try {
      key = decodeURIComponent(match[1])
    } catch {
      return new Response(null, { status: 400 })
    }
    const part = parts.find((p) => p.name === key)
    const version = url.searchParams.get('version')
    if (part && (!version || version === 'latest' || version === part.version)) return Response.json(part)
  }
  return new Response(null, { status: 404 })
}

if (import.meta.main) {
  const bundle = await Bun.build({
    entrypoints: [resolve(import.meta.dir, 'shop-viewer.js')],
    target: 'browser',
    minify: true,
  })
  if (!bundle.success) throw new AggregateError(bundle.logs, 'Shop viewer failed to bundle')
  const server = Bun.serve({
    hostname: '127.0.0.1',
    port: Number(process.env.PORT ?? 8794),
    fetch(request) {
      if (request.method === 'GET' && new URL(request.url).pathname === '/viewer.js')
        return new Response(bundle.outputs[0], {
          headers: { 'Content-Type': 'text/javascript', 'Cache-Control': 'no-cache' },
        })
      return handleRegistry(request)
    },
  })
  console.log('BOM_API_URL=' + server.url + 'api')
}
