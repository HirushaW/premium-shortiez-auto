// node render.js <htmlDir> <outDir> id1 id2 ... : renders <id>.html to <id>.jpg (1080x1920), shrinking hook strips that overflow
const {chromium} = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [, , hdir, odir, ...ids] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1920}});
  for (const id of ids) {
    await p.setContent(fs.readFileSync(path.join(hdir, id + '.html'), 'utf8'), {waitUntil: 'load'});
    await p.evaluate(() => { const box = document.querySelector('.words'); if (!box) return;
      for (const w of document.querySelectorAll('.w')) { let s = parseFloat(w.style.fontSize);
        while (w.getBoundingClientRect().width > box.clientWidth && s > 40) { s -= 4; w.style.fontSize = s + 'px'; } } });
    await p.waitForTimeout(80);
    await p.screenshot({path: path.join(odir, id + '.jpg'), type: 'jpeg', quality: 88});
    console.log(id);
  }
  await b.close();
})();
