// node render.js <spec.json> <outdir>   -> outdir/1.jpg, 2.jpg ... (1080x1350) and outdir/sheet.jpg to look at. Exits 1 if any text does not fit.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [specPath, out] = process.argv.slice(2), V2 = path.join(__dirname, '../v2'), ROOT = path.join(__dirname, '../..');
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2', '.otf': 'font/otf' };
(async () => {
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8')), n = spec.slides.length; fs.mkdirSync(out, { recursive: true });
  const html = `<!doctype html><meta charset=utf-8><link rel=stylesheet href=/page.css><body><script>window.POST=${JSON.stringify(spec).replace(/</g, '\\u003c')}</script>${['v2/kit.js', 'v2/parts.js', 'v2/actors.js', 'v2/scenes.js', 'cast.js', 'page.js'].map(f => `<script src=/${f}></script>`).join('')}`;
  const srv = http.createServer((q, r) => {
    const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') { r.setHeader('content-type', 'text/html'); return r.end(html); }
    const f = u === '/brand.png' ? path.join(ROOT, 'brand/youtube-avatar-800x800.png') : path.normalize(u.startsWith('/cut/') ? path.join(V2, '../lib', u) : u.startsWith('/v2/') ? path.join(V2, u.slice(4)) : path.join(__dirname, u));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
    r.setHeader('content-type', TYPES[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r);
  }).listen(0, '127.0.0.1'); await new Promise(r => srv.on('listening', r));
  const browser = await chromium.launch(); let bad = 0;
  try {
    const p = await browser.newPage({ viewport: { width: 1080, height: 1350 } }); p.on('pageerror', e => { console.error('PAGE', e.stack || e); bad = 1; });
    await p.goto(`http://127.0.0.1:${srv.address().port}/`);
    await p.evaluate(() => Promise.all(['80px "Rozha One"', '900 80px "Inter Display"', '500 40px "Zilla Slab"', '700 40px "Zilla Slab"'].map(f => document.fonts.load(f))));
    for (const q of await p.evaluate(() => build())) { console.error('FIX', q); bad = 1; }
    for (let i = 1; i <= n; i++) await p.locator('#s' + i).screenshot({ path: `${out}/${i}.jpg`, type: 'jpeg', quality: 90 });
    const c = Math.min(n, 3), w = 540; await p.setViewportSize({ width: c * w, height: Math.ceil(n / c) * 675 });
    await p.setContent(`<body style="margin:0;display:flex;flex-wrap:wrap">${Array.from({ length: n }, (_, i) => `<img width=${w} height=675 src="data:image/jpeg;base64,${fs.readFileSync(`${out}/${i + 1}.jpg`).toString('base64')}">`).join('')}`);
    await p.screenshot({ path: `${out}/sheet.jpg`, type: 'jpeg', quality: 85 });
  } finally { await browser.close(); srv.close(); }
  console.log(bad ? 'NOT OK' : 'OK', spec.id, `${n} slide(s)`); process.exitCode = bad;
})().catch(e => { console.error(e); process.exit(1); });
