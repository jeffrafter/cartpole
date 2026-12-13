// Create a standalone copy that Boundary will remesh on open.
import { readFile, writeFile } from 'node:fs/promises'
import { parseAssetFile } from '../../../boundary/client/src/renderer/src/model/documentAssetFile'

const [source, destination] = process.argv.slice(2)
if (!source || !/\.bdy$/i.test(source) || (destination && !/\.bdy$/i.test(destination)))
  throw Error('Usage: bun tools/rebuild.ts input.bdy [output.bdy]')
const output = destination ?? source.replace(/\.bdy$/i, ' Rebuilt.bdy')
const doc = JSON.parse(await readFile(source, 'utf8'))
if (doc.format !== 'boundary' || !Array.isArray(doc.snapshot?.features))
  throw Error('Expected a Boundary document with a feature snapshot')

const imports = doc.snapshot.features.filter((f: any) => f.type === 'imported_step' && f.contentRef)
if (imports.length) {
  const assets = parseAssetFile(await Bun.file(source + '.assets').arrayBuffer())?.assets
  const decoder = new TextDecoder('utf-8', { fatal: true })
  for (const feature of imports) {
    const bytes = assets?.get(feature.contentRef.asset)
    if (!bytes?.length || bytes.length !== feature.contentRef.length)
      throw Error('Missing or incomplete STEP data for ' + feature.name)
    feature.content = decoder.decode(bytes)
    delete feature.contentRef
  }
}
delete doc.geometryArtifacts
if (await Bun.file(output + '.assets').exists()) throw Error('Choose an output without an existing sidecar')
await writeFile(output, JSON.stringify(doc, null, 2), { flag: 'wx' })
console.log('Open in Boundary to rebuild:', output)
