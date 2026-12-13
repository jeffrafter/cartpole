import { boardView } from './shop-views.js'
// Orthographic catalog views. Geometry for entries without CAD is illustrative only.
import { GLTFLoader } from '../../../boundary/client/node_modules/three/examples/jsm/loaders/GLTFLoader.js'
import * as T from '../../../boundary/client/node_modules/three/build/three.module.js'
import {
  initGeometryKernel,
  computeGeometry,
  resetGeometrySession,
} from '../../../boundary/client/src/renderer/src/worker/geometry.shared'
import { linkedPartFeatures } from '../../../boundary/client/src/renderer/src/model/linkedComponents'
import { bySku } from './package-contents'
import library from '../boundary/hardware/boundary-library.json'
import { resolve } from 'node:path'
import { mkdirSync } from 'node:fs'
import { deflateSync, crc32 } from 'node:zlib'
const dir = resolve(import.meta.dir, '../boundary/hardware')
mkdirSync(dir + '/thumbnails', { recursive: true })
const V = T.Vector3,
  steel = 0x93a5b7,
  dark = 0x384754,
  gold = 0xe3a64b,
  orange = 0xfc9139,
  blue = 0x348aae
let pieces: { g: T.BufferGeometry; color: number }[] = []
function add(g: T.BufferGeometry, col = steel, x = 0, y = 0, z = 0) {
  g.translate(x, y, z)
  pieces.push({ g, color: col })
}
function box(w: number, h: number, d: number, col = steel, x = 0, y = 0, z = 0) {
  add(new T.BoxGeometry(w, h, d), col, x, y, z)
}
function cylinder(r: number, h: number, col = steel, x = 0, y = 0, z = 0, top = r) {
  add(new T.CylinderGeometry(top, r, h, 48).rotateX(Math.PI / 2), col, x, y, z)
}
function ring(r: number, bore: number, h: number, col = steel, z = 0) {
  const s = new T.Shape()
  s.absarc(0, 0, r, 0, 2 * Math.PI, false)
  const hole = new T.Path()
  hole.absarc(0, 0, bore, 0, 2 * Math.PI, true)
  s.holes.push(hole)
  add(new T.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: 36 }), col, 0, 0, z - h / 2)
}
function illustrative(id: string, name: string) {
  if (id.startsWith('ktehloy')) {
    ring(3, 1.7, 6, gold)
    for (const z of [-2, 2]) ring(3.35, 2.99, 1.8, gold, z)
  } else if (/^(flat-|mount-m|socket-|tap-)/.test(id)) {
    const l = Number(id.split('x')[1]) || 10
    cylinder(2, l, dark)
    cylinder(2, 2.4, steel, 0, 0, l / 2 + 1.2, 4)
    for (let i = 0; i < 2; i++) box(i ? 1 : 5, i ? 5 : 1, 0.05, dark, 0, 0, l / 2 + 2.4)
  } else if (id === 'rail-t-nut') {
    box(10, 6, 2)
    box(6, 6, 2, steel, 0, 0, 2)
    cylinder(2, 0.1, dark, 0, 0, 3)
  } else if (id.endsWith('mount') || id === 'nema23-l') {
    box(10, 10, 0.65, dark)
    box(10, 0.65, 8, dark, 0, 4.7, 4)
    cylinder(2.6, 0.08, steel, 0, 0, 0.35)
    for (const x of [-3.5, 3.5]) for (const y of [-3.5, 3.5]) cylinder(0.48, 0.1, 0x171f26, x, y, 0.35)
  } else if (id === 'gt2-belt' || id.startsWith('filament') || /AWG/.test(name)) {
    const filament = id.startsWith('filament')
    if (filament) for (const z of [-2.3, 2.3]) ring(6, 1.6, 0.4, dark, z)
    for (let i = 0; i < 10; i++)
      ring(
        5,
        filament ? 1.6 : 4.2,
        0.41,
        filament
          ? id.endsWith('ctwb')
            ? 0xb66fc2
            : dark
          : id === 'gt2-belt'
            ? dark
            : i < 5
              ? dark
              : 0xdc4a39,
        -1.9 + 0.42 * i
      )
  } else if (id === 'gt2-spring') {
    const points = Array.from(
      { length: 241 },
      (_, i) => new V(2 * Math.cos(i * 0.22), 2 * Math.sin(i * 0.22), i / 24)
    )
    add(new T.TubeGeometry(new T.CatmullRomCurve3(points), 250, 0.23, 10, false))
  } else if (id === 'gt2-clamp' || id === 'unit-b096f1bj7c') {
    box(8, 5, 1.6)
    if (id === 'gt2-clamp') for (let x = -3; x <= 3; x++) box(0.5, 5, 0.6, dark, x, 0, 1)
  } else if (id === 'gt2-pulley' || id === 'gt2-idler' || id === 'unit-b08sk2lnnv') {
    ring(4, 1.7, 5)
    if (id.startsWith('gt2')) for (const z of [-2.6, 2.6]) ring(4.8, 1.7, 0.5, steel, z)
    if (id === 'gt2-pulley')
      for (let i = 0; i < 20; i++)
        cylinder(0.38, 5, steel, 4 * Math.cos((i * Math.PI) / 10), 4 * Math.sin((i * Math.PI) / 10))
  } else if (id === 'unit-b0bghm898b') {
    box(12, 10, 1, dark)
    for (const x of [-5, 5])
      for (const y of [-4, 4]) {
        cylinder(2, 2, dark, x, y, 1.6)
        cylinder(0.7, 2, steel, x, y, 2)
      }
  } else if (id === 'unit-b07fzbzgzd') {
    box(10, 3, 5, dark)
    box(9, 1, 0.4, steel, 1, 0, 3)
    cylinder(1, 2, steel, 5, 0, 4)
    for (const x of [-4, 0, 4]) box(1, 0.3, 2, gold, x, 0, -3.5)
  } else if (/ESP32|encoder|driver/.test(name)) {
    const esp = name.includes('ESP32')
    box(esp ? 14 : 9, 7, 0.6, esp ? dark : 0x16816b)
    box(4, 4, 1, esp ? steel : dark, 0, 0, 0.8)
    for (const y of [-2.9, 2.9]) for (let i = -3; i <= 3; i++) box(0.33, 0.33, 2.8, gold, i * 1.12, y, -0.3)
    if (esp) box(2, 3, 1.2, steel, 6.5, 0, 1)
  } else if (id.startsWith('wago-') || id.startsWith('terminal-')) {
    const n = id.endsWith('2401') ? 2 : Number(id.slice(-1))
    for (let i = 0; i < n; i++) {
      box(2.8, 5, 3, id.startsWith('wago') ? steel : blue, i * 3)
      box(1.6, 0.1, 1.6, dark, i * 3, -2.5)
      if (id.startsWith('wago')) box(1.8, 4, 0.5, orange, i * 3, 0, 1.7)
      else cylinder(0.85, 0.4, steel, i * 3, 0, 1.6)
    }
  } else if (/sleeve|shrink|spade|Twister/.test(name)) {
    if (name.includes('Twister')) cylinder(3, 7, 0xb98d6a, 0, 0, 0, 1.4)
    else ring(2, 1.5, 10, name.includes('spade') ? blue : dark)
  } else {
    const n = id.includes('header') ? 8 : name.includes('MR30') ? 3 : 2
    const female = id.includes('female') || name.includes('housing')
    const color = /XT90|MR30/.test(name) ? orange : /GH|JST|Molex/.test(name) ? 0xd6dce0 : dark
    box(n * 2, 2.6, 3, color)
    for (let i = 0; i < n; i++) {
      const x = 2 * i - n + 1
      cylinder(female ? 0.64 : 0.34, female ? 0.08 : 3, female ? dark : gold, x, 0, female ? 1.5 : 2.8)
      cylinder(0.32, 2, steel, x, 0, -2.4)
    }
  }
}
function word(n: number) {
  const b = Buffer.alloc(4)
  b.writeUInt32BE(n >>> 0)
  return b
}
function chunk(type: string, data: Buffer) {
  const raw = Buffer.concat([Buffer.from(type), data])
  return Buffer.concat([word(data.length), raw, word(crc32(raw))])
}
function rasterize(id: string) {
  const size = 320,
    scale = 3,
    N = size * scale
  const z = new Float32Array(N * N).fill(-Infinity),
    pixels = new Uint32Array(N * N)
  const [x, y, zEye] = boardView(id) ?? [4, -6, 4.8]
  const view = new T.Matrix4().lookAt(new V(x, y, zEye), new V(), new V(0, 0, 1)).invert()
  const bounds = new T.Box3()
  for (const { g } of pieces) {
    g.applyMatrix4(view)
    g.computeBoundingBox()
    bounds.union(g.boundingBox!)
  }
  const mid = bounds.getCenter(new V()),
    span = bounds.getSize(new V())
  const k = (0.84 * N) / Math.max(span.x, span.y)
  for (const { g, color } of pieces) {
    const points = g.attributes.position
    const verts = Array.from({ length: points.count }, (_, i) =>
      new V()
        .fromBufferAttribute(points, i)
        .sub(mid)
        .multiplyScalar(k)
        .add(new V(N / 2, N / 2, 0))
    )
    const index = g.index?.array ?? verts.map((_, i) => i)
    for (let i = 0; i < index.length; i += 3) {
      const a = verts[index[i]],
        b = verts[index[i + 1]],
        c = verts[index[i + 2]]
      const u = b.clone().sub(a),
        v = c.clone().sub(a)
      const n = u.clone().cross(v),
        area = n.z
      if (Math.abs(area) < 0.000001) continue
      n.normalize()
      if (n.z < 0) n.negate()
      const light =
        0.52 + 0.62 * Math.max(0, n.dot(new V(-0.43, 0.75, 0.5))) + 0.33 * Math.max(0, n.x) + 0.21 * n.z
      const shine = Math.pow(Math.max(0, n.dot(new V(-0.293, 0.48, 0.827))), 16) * 70
      const ch = (shift: number) => Math.min(255, Math.round(((color >> shift) & 255) * light + shine))
      const rgb = (ch(16) << 16) | (ch(8) << 8) | ch(0)
      for (let y = Math.ceil(Math.min(a.y, b.y, c.y)); y <= Math.max(a.y, b.y, c.y); y++) {
        for (let x = Math.ceil(Math.min(a.x, b.x, c.x)); x <= Math.max(a.x, b.x, c.x); x++) {
          const t = ((x - a.x) * v.y - (y - a.y) * v.x) / area,
            s = ((y - a.y) * u.x - (x - a.x) * u.y) / area
          if (t < 0 || s < 0 || s + t > 1) continue
          const depth = a.z + t * u.z + s * v.z,
            pos = (N - y - 1) * N + x
          if (depth > z[pos]) {
            z[pos] = depth
            pixels[pos] = rgb
          }
        }
      }
    }
  }
  const bytes = Buffer.alloc(size * (size * 4 + 1))
  let off = 0
  for (let y = 0; y < size; y++) {
    off++
    for (let x = 0; x < size; x++) {
      let count = 0,
        r = 0,
        g = 0,
        b = 0
      for (let i = 0; i < scale; i++)
        for (let j = 0; j < scale; j++) {
          const col = pixels[(y * scale + i) * N + x * scale + j]
          if (col) {
            r += col >> 16
            g += (col >> 8) & 255
            b += col & 255
            count++
          }
        }
      bytes[off++] = r / count
      bytes[off++] = g / count
      bytes[off++] = b / count
      bytes[off++] = (255 * count) / scale ** 2
    }
  }
  return Buffer.concat([
    Buffer.from('89504e470d0a1a0a', 'hex'),
    chunk('IHDR', Buffer.concat([word(size), word(size), Buffer.from([8, 6, 0, 0, 0])])),
    chunk('IDAT', deflateSync(bytes)),
    chunk('IEND', Buffer.alloc(0)),
  ])
}
await initGeometryKernel()
for (const c of library.components) {
  if (process.argv.length > 2 && !process.argv.slice(2).includes(c.id)) continue
  pieces = []
  if (c.id.startsWith('robstride-') || ['mj5208', 'moteus-c1', 'pi-zero-w', 'pi4-4gb', 'pi4-8gb', 'heatbed-mosfet', 'boost-150w'].includes(c.id)) {
    // Reuse the STEP tessellation for detailed vendor assemblies.
    const data = await Bun.file(resolve(dir, 'cad', c.id + '.glb')).arrayBuffer()
    const { scene } = await new GLTFLoader().parseAsync(data, '')
    scene.updateMatrixWorld(true)
    scene.traverse((node: T.Object3D) => {
      if (!(node as T.Mesh).isMesh) return
      const mesh = node as T.Mesh<T.BufferGeometry, T.MeshStandardMaterial>
      const geometry = mesh.geometry.clone().applyMatrix4(mesh.matrixWorld).rotateX(Math.PI / 2)
      add(geometry, mesh.material.color.getHex())
    })
  } else if (c.file) {
    resetGeometrySession({ clearCaches: true })
    const f = linkedPartFeatures(await Bun.file(resolve(dir, c.file)).text())
    const r = await computeGeometry(f)
    const parts = r.meshParts?.length ? r.meshParts : [{ mesh: r.mesh, material: undefined }]
    console.log(
      c.id,
      parts.length,
      parts.map((p) => p.material?.name)
    )
    for (const { mesh, material } of parts) {
      if (!material?.color || !mesh?.indices.length) throw Error(c.id)
      const g = new T.BufferGeometry()
      g.setAttribute('position', new T.BufferAttribute(mesh.positions, 3))
      g.setIndex(new T.BufferAttribute(mesh.indices, 1))
      if (['nema17-l', 'ender-mount', 'nema23-l', '17hs4401'].includes(c.id)) g.rotateZ(Math.PI)
      if (/^gh\d+$/.test(c.id) || c.id === 'jst-xh') g.rotateZ(Math.PI)
      if (['ph3-30cm', 'gh-wire-20cm', 'B08H7WZJND-female', 'B08H7WZJND-male'].includes(c.id))
        g.rotateY(Math.PI / 2)
      add(g, material?.color?.reduce((v, c) => v * 256 + Math.round(c * 255), 0) ?? steel)
    }
  } else illustrative(c.id, c.name)
  await Bun.write(resolve(dir, 'thumbnails', c.id + '.png'), rasterize(c.id))
}
console.log('Rendered', library.components.length)

await Bun.write(
  resolve(dir, 'thumbnails/packs.json'),
  JSON.stringify(Object.fromEntries(bySku), null, 2) + '\n'
)
