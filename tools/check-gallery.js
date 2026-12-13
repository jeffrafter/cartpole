// Run in the local shop browser console or with page.evaluate() in Playwright.
(async () => {
  const dialog = document.querySelector('#photos')
  const image = dialog.querySelector('.large img')
  let checked = 0
  for (const article of document.querySelectorAll('article')) {
    const buttons = article.querySelectorAll('.gallery button')
    for (const button of buttons) {
      button.click()
      try {
        await image.decode()
        if (!dialog.open || !image.offsetWidth || !image.offsetHeight ||
            image.currentSrc !== button.querySelector('img').src)
          throw Error('Hidden or incorrect product image ' + image.src)
        if (buttons.length > 1) {
          dialog.querySelector('.next').click()
          await image.decode()
          if (image.currentSrc !== (button.nextElementSibling ?? buttons[0]).querySelector('img').src)
            throw Error('Incorrect next image ' + image.src)
        }
        checked++
      } finally {
        dialog.close()
      }
    }
  }
  if (!checked) throw Error('No gallery photos found')
  return checked
})()
