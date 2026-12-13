const photos = document.querySelector('#photos')
const large = photos.querySelector('.large')
const strip = photos.querySelector('.strip')
let current = 0
function showPhoto(index) {
  const count = strip.children.length
  current = (index + count) % count
  const selected = strip.children[current]
  large.firstElementChild.src = selected.querySelector('img').src
  large.firstElementChild.alt = photos.querySelector('h2').textContent + ', view ' + (current + 1)
  photos.querySelector('output').textContent = current + 1 + ' of ' + count
  strip.querySelector('[aria-current]')?.removeAttribute('aria-current')
  selected.setAttribute('aria-current', 'true')
  selected.scrollIntoView({ block: 'nearest', inline: 'nearest' })
}
photos.querySelector('.close').onclick = () => photos.close()
photos.querySelector('.prev').onclick = () => showPhoto(current - 1)
photos.querySelector('.next').onclick = () => showPhoto(current + 1)
photos.addEventListener('keydown', (e) => {
  if (e.metaKey || e.ctrlKey || e.altKey || !['ArrowLeft', 'ArrowRight'].includes(e.key)) return
  e.preventDefault()
  showPhoto(current + (e.key === 'ArrowRight' ? 1 : -1))
})
document.addEventListener('click', (e) => {
  const link = e.target.closest('.gallery button, .cover-link, #photos .large, #photos .strip button')
  if (!link || e.button !== 0) return
  e.preventDefault()
  if (e.metaKey || e.ctrlKey) {
    window.open(link.querySelector('img').src, '_blank', 'noopener')
    return
  }
  if (link === large) return
  if (strip.contains(link)) {
    showPhoto([...strip.children].indexOf(link))
    return
  }
  const article = link.closest('article')
  const links = [...article.querySelectorAll('.gallery button')]
  photos.querySelector('h2').textContent = article.querySelector('.title').firstChild.textContent
  photos.classList.toggle('single', links.length === 1)
  strip.replaceChildren(
    ...links.map((item) => {
      const button = document.createElement('button')
      const thumb = item.querySelector('img').cloneNode()
      thumb.loading = 'eager'
      button.append(thumb)
      return button
    })
  )
  photos.showModal()
  showPhoto(Math.max(0, links.indexOf(link)))
})
