// Draws the README pictures from pictures.html. Run: node docs/images/src/draw.js
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.join(__dirname, 'pictures.html')); await p.evaluate(() => document.fonts.ready);
  for (const [id, name] of [['hero', 'hero'], ['how', 'how-it-works'], ['posts', 'picture-posts']])
    await p.locator('#' + id).screenshot({ path: path.join(__dirname, '..', name + '.jpg'), type: 'jpeg', quality: 88 });
  await b.close();
})();
