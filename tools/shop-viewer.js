import { boardView } from './shop-views.js'
import * as T from '../../../boundary/client/node_modules/three/build/three.module.js'
import { OrbitControls } from '../../../boundary/client/node_modules/three/examples/jsm/controls/OrbitControls.js'
import { GLTFLoader } from '../../../boundary/client/node_modules/three/examples/jsm/loaders/GLTFLoader.js'

const dialog = document.querySelector('#preview')
const canvas = dialog.querySelector('canvas')
const status = dialog.querySelector('output')
const scene = new T.Scene()
const camera = new T.OrthographicCamera(-1, 1, 1, -1, 0.01, 100)
const controls = new OrbitControls(camera, canvas)
controls.minZoom = 0.35
controls.maxZoom = 24
let renderer, model, request
const key = new T.DirectionalLight(0xfff7ec, 2.25)
key.position.set(4, 7, 3)
const rim = new T.DirectionalLight(0xcde1ff, 1.65)
rim.position.set(-4, 2, -4)
scene.add(new T.HemisphereLight(0xffffff, 0xa3acbd, 1.9), key, rim)
function draw() {
  if (renderer && dialog.open) renderer.render(scene, camera)
}
function fit() {
  if (!dialog.open || !renderer) return
  const w = canvas.clientWidth,
    h = canvas.clientHeight
  const aspect = w / h
  camera.right = Math.max(1, aspect)
  camera.left = -camera.right
  camera.top = Math.max(1, 1 / aspect)
  camera.bottom = -camera.top
  camera.updateProjectionMatrix()
  renderer.setSize(w, h, false)
  draw()
}
function reset() {
  camera.zoom = 1
  const [x, y, z] = boardView(dialog.dataset.component) ?? [-4, 6, 4.8]
  camera.position.set(x, z, -y)
  controls.target.set(0, 0, 0)
  controls.update()
  fit()
}
function release(obj) {
  obj?.traverse((child) => {
    if (child.isMesh) {
      child.geometry.dispose()
      child.material.dispose()
    }
  })
  obj?.removeFromParent()
}
controls.addEventListener('change', draw)
new ResizeObserver(fit).observe(canvas)
dialog.querySelector('.reset').onclick = reset
dialog.querySelector('.close').onclick = () => dialog.close()
dialog.addEventListener('close', () => {
  request?.abort()
  release(model)
  model = null
})
document.addEventListener('click', async (e) => {
  const button = e.target.closest('[data-cad]')
  if (!button) return
  const id = button.dataset.cad
  dialog.dataset.component = id
  const path = '/cad/' + encodeURIComponent(id)
  dialog.querySelector('h2').textContent = button.dataset.title
  dialog.querySelector('form').action = '/open-component/' + encodeURIComponent(id)
  dialog.querySelector('a').href = path + '.step'
  status.textContent = 'Loading STEP preview…'
  dialog.querySelector('.dimensions').textContent = ''
  dialog.showModal()
  const controller = (request = new AbortController())
  try {
    renderer ??= new T.WebGLRenderer({ canvas, alpha: true, antialias: true })
    renderer.setPixelRatio(Math.min(devicePixelRatio, 2))
    fit()
    const res = await fetch(path + '.glb', { signal: controller.signal })
    if (!res.ok) throw Error()
    const { scene: object } = await new GLTFLoader().parseAsync(await res.arrayBuffer(), '')
    if (controller.signal.aborted) {
      release(object)
      return
    }
    model = object
    model.traverse((child) => {
      if (!child.isMesh) return
      const metal = /steel|aluminum|brass|gold|zinc|copper|solder$/i.test(child.name)
      child.material.metalness = metal ? 0.32 : 0.02
      child.material.roughness = metal ? 0.34 : 0.62
    })
    const bounds = new T.Box3().setFromObject(model, true)
    const size = bounds.getSize(new T.Vector3())
    // CadQuery GLB retains millimetres with Y up. Display the original CAD axes in mm.
    dialog.querySelector('.dimensions').textContent =
      [size.x, size.z, size.y].map((v) => Number(v.toFixed(2))).join(' × ') + ' mm'
    const group = new T.Group()
    model.position.sub(bounds.getCenter(new T.Vector3()))
    group.add(model)
    group.scale.setScalar(1.78 / size.length())
    model = group
    scene.add(model)
    status.textContent = ''
    reset()
  } catch {
    if (!controller.signal.aborted)
      status.textContent = 'Preview unavailable. Download the STEP file or open it in Boundary.'
  }
})
