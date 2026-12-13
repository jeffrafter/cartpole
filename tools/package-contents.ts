import motors from '../boundary/motors.json'
export const motorFor=(id:string)=>Object.hasOwn(motors,id)?motors[id as keyof typeof motors]:undefined
import graph from '../boundary/hardware-packages.json'
import library from '../boundary/hardware/boundary-library.json'
export type Packages = Record<string, { ref: string; quantity: number | null }[]>
const components = new Map(library.components.map((c) => [c.id, c]))
export function contents(root: string, packages: Packages = graph.packages) {
  const visiting = new Set<string>()
  const units = new Map<string, number | null>()
  function visit(id: string, multiplier: number | null) {
    if (visiting.has(id)) throw Error('Package cycle at ' + id)
    if (components.has(id)) {
      const prev = units.get(id)
      units.set(id, prev === null || multiplier === null ? null : (prev ?? 0) + multiplier)
      return
    }
    if (!Object.hasOwn(packages, id)) throw Error('Unknown component ' + id)
    visiting.add(id)
    for (const { ref, quantity } of packages[id]) {
      if (quantity !== null && (!Number.isSafeInteger(quantity) || quantity < 1))
        throw Error('Invalid count in ' + id)
      visit(ref, quantity === null || multiplier === null ? null : multiplier * quantity)
    }
    visiting.delete(id)
  }
  visit(root, 1)
  return Array.from(units, ([id, quantity]) => ({
    id: '@hardware/' + id,
    name: components.get(id)!.name,
    ...(motorFor(id) ? { motor: motorFor(id) } : {}),
    quantity,
  }))
}
export const bySku = new Map(Object.entries(graph.products).map(([sku, key]) => [sku, contents(key)]))
export function sources(id: string) {
  return Array.from(bySku, ([sku, parts]) => ({ sku, component: parts.find((p) => p.id === id) }))
    .filter((p) => p.component)
    .map((p) => ({ sku: p.sku, perPack: p.component!.quantity }))
}
