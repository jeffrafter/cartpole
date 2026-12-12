// Produce a sourcing worksheet from a Boundary component export. Never place orders.
import { sources } from './package-contents'
import catalog from '../boundary/bom-catalog.json'
import library from '../boundary/hardware/boundary-library.json'
const file = process.argv[2]
if (!file) throw Error('Pass the path to an exported components.json')
const data = await Bun.file(file).json()
if (data.name !== 'boundary-components' || !data.parts) throw Error('Expected a Boundary component export')
const rows = Object.entries(data.parts).map(([key, entry]) => {
  const component = library.components.find((c) => '@hardware/' + c.id === key)
  const quantity = (entry as { quantity: number }).quantity
  if (!Number.isSafeInteger(quantity) || quantity < 1) throw Error('Invalid quantity for ' + key)
  return {
    key,
    component: component?.name ?? key,
    installed: quantity,
    options: sources(key).map((s) => {
      const listing = catalog.parts.find((p) => p.sku === s.sku)!
      return {
        product: listing.name,
        supplier: listing.supplier,
        sku: s.sku,
        perPack: s.perPack,
        url: 'https://www.amazon.com/dp/' + s.sku,
      }
    }),
  }
})
console.log(JSON.stringify(rows, null, 2))
