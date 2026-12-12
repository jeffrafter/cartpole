;(async () => {
  if (location.hostname !== 'www.amazon.com') return {}
  const sku = 'SKU'
  const r = await fetch('/dp/' + sku)
  const html = await r.text()
  const d = new DOMParser().parseFromString(html, 'text/html')
  const q = (s) => d.querySelector(s),
    all = (s) => [...d.querySelectorAll(s)],
    txt = (e) => e?.textContent.trim().replace(/\s+/g, ' ')
  const main = q('#landingImage,#imgBlkFront')
  const raw = html.match(
    /colorImages['"]\s*:\s*\{\s*['"]initial['"]\s*:\s*(?:A\.\$\.parseJSON\(')?(\[.*?\}\])(?:'\)|\s*\})/s
  )?.[1]
  let gallery = []
  if (raw)
    gallery = raw
      .split('"hiRes":')
      .slice(1)
      .map((item) => item.match(/^"([^"]+)"/)?.[1] || item.match(/"large":"([^"]+)"/)?.[1])
      .filter(Boolean)
  const photos = [
    ...(gallery.length
      ? gallery
      : [
          main?.getAttribute('data-old-hires') || main?.src,
          ...all('#altImages li.imageThumbnail img')
            .slice(1)
            .map((i) => i.src),
        ]),
  ].filter(Boolean)
  const ids = [
    ...new Set(
      photos
        .map(
          (p) =>
            p.match(
              /https:\/\/m\.media-amazon\.com\/(?:images\/W\/[^/]+\/)?images\/I\/([a-zA-Z0-9+_-]+)\./
            )?.[1]
        )
        .filter(Boolean)
    ),
  ]
  return {
    galleryVersion: 3,
    status: r.status,
    id: q('#ASIN')?.value,
    title: txt(q('#productTitle')),
    images: ids,
    bullets: all('#feature-bullets li .a-list-item').map(txt).filter(Boolean).slice(0, 12),
    description: txt(q('#productDescription'))?.slice(0, 6000),
  }
})()
