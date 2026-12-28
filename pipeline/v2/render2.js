// node render2.js <id> <timeline.json> <audio> <out.mp4> [pages] [cover.jpg]   full render; the cover becomes the first 3 frames
// node render2.js <id> <timeline.json> --stills <dir> t1 t2 ...       check frames only
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright');
const [id, tlPath, a3, a4, ...rest] = process.argv.slice(2);
const TYPES = { '.js': 'text/javascript', '.html': 'text/html', '.png': 'image/png', '.woff2': 'font/woff2', '.otf': 'font/otf' };
(async () => {
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  const own = fs.existsSync(path.join(__dirname, 'shots', id + '.js')); // hand-made scenes win over the library
  const html = `<!doctype html><meta charset=utf-8><style>@font-face{font-family:"Rozha One";src:url(/fonts/rozha-one-latin-400-normal.woff2)}@font-face{font-family:"Inter Display";font-weight:900;src:url(/fonts/InterDisplay-Black.otf)}</style><canvas id=c width=1080 height=1920></canvas><script>window.TL=${JSON.stringify(tl)}</script><script src=/kit.js></script><script src=/parts.js></script>${own ? `<script src=/shots/${id}.js></script>` : '<script src=/actors.js></script><script src=/cast.js></script><script src=/scenes.js></script>'}`;
  const srv = http.createServer((q, r) => {
    const u = decodeURIComponent(q.url); if (u === '/') { r.setHeader('content-type', 'text/html'); return r.end(html); }
    const f = path.normalize(u.startsWith('/cut/') ? path.join(__dirname, '../lib', u) : path.join(__dirname, u));
    if (!f.startsWith(path.join(__dirname, '..')) || !fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
    r.setHeader('content-type', TYPES[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r);
  }).listen(0, '127.0.0.1'); await new Promise(r => srv.on('listening', r));
  const browser = await chromium.launch();
  const open = async () => {
    const p = await browser.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => { console.error('PAGE', e.stack || e); process.exitCode = 1; });
    await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.evaluate(() => Promise.all([document.fonts.load('80px "Rozha One"'), document.fonts.load('900 80px "Inter Display"')])); await p.evaluate(() => setup()); return p;
  };
  const shot = (p, f) => p.evaluate(f => { const c = document.getElementById('c'); window._g = window._g || c.getContext('2d', { willReadFrequently: true }); draw(_g, f / TL.fps); return c.toDataURL('image/jpeg', .93).slice(23); }, f).then(s => Buffer.from(s, 'base64'));
  const t0 = Date.now();
  if (a3 === '--stills') {
    const p = await open(); console.log('setup', Date.now() - t0, 'ms');
    for (const s of rest) { const q = Date.now(), b = await shot(p, Math.round(parseFloat(s) * tl.fps)); fs.writeFileSync(`${a4}/${s}.jpg`, b); console.log(s, Date.now() - q, 'ms'); }
  } else {
    const cover = rest[1] && fs.existsSync(rest[1]) ? fs.readFileSync(rest[1]) : null;
    const N = parseInt(rest[0] || '2'), pages = await Promise.all(Array.from({ length: N }, open));
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(tl.fps), '-c:v', 'mjpeg', '-i', '-', ...(cover ? ['-itsoffset', '0.1'] : []), '-i', a3, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-vf', 'scale=in_range=full:out_range=tv', ...(cover ? ['-af', 'aresample=async=1:first_pts=0', '-c:a', 'aac', '-b:a', '192k'] : ['-c:a', 'copy']), '-t', ((tl.frames + (cover ? 3 : 0)) / tl.fps).toFixed(3), '-movflags', '+faststart', a4], { stdio: ['pipe', 'inherit', 'inherit'] });
    if (cover) for (let i = 0; i < 3; i++) ff.stdin.write(cover);
    const done = new Map(); let next = 0, written = 0, wake = [];
    const flush = async () => { while (done.has(written)) { const b = done.get(written); done.delete(written++); if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r)); } wake.splice(0).forEach(r => r()); };
    let q = Promise.resolve();
    await Promise.all(pages.map(async p => { while (next < tl.frames) { const f = next++; while (f - written > 60) await new Promise(r => wake.push(r)); done.set(f, await shot(p, f)); q = q.then(flush); await q; } }));
    await q; ff.stdin.end(); const code = await new Promise(r => ff.on('close', r)); if (code) process.exitCode = code;
    console.log(`${tl.frames} frames in ${((Date.now() - t0) / 1000).toFixed(1)} s`);
  }
  await browser.close(); srv.close();
})();
