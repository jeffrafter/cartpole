const filter = document.querySelector('#filter')
const products = [...document.querySelectorAll('article[data-search]')]
function filterProducts() {
  const terms = filter.value.trim().toLowerCase().split(/\s+/)
  let count = 0
  for (const product of products) {
    product.hidden = !terms.every((term) => product.dataset.search.includes(term))
    if (!product.hidden) count++
  }
  document.querySelector('#matches').textContent = count + ' product' + (count === 1 ? '' : 's')
  document.querySelector('#empty').hidden = count !== 0
}
filter.addEventListener('input', filterProducts)
window.addEventListener('pageshow', filterProducts)
