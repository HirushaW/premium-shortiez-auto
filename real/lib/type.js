// Documentary lettering for the "Real Places" look: one sans family, thin rules, no boxes.
const F = '"Barlow Condensed"';
export async function fonts() {
  for (const w of [500, 600, 700]) { const f = new FontFace('Barlow Condensed', `url(/node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-${w}-normal.woff2)`, { weight: String(w) }); document.fonts.add(await f.load()); }
}
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ss = (a, b, x) => { const u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u); };
export const lerp = (a, b, u) => a + (b - a) * u;
export function text(g, s, x, y, size, { w = 600, a = 1, color = '#fff', align = 'left', track = 0, shadow = .75 } = {}) {
  if (a <= 0) return 0;
  g.save(); g.globalAlpha *= a; g.font = `${w} ${size}px ${F}`; g.letterSpacing = track + 'px'; g.textAlign = align; g.textBaseline = 'alphabetic';
  g.shadowColor = `rgba(0,0,0,${shadow})`; g.shadowBlur = size * .28; g.fillStyle = color; g.fillText(s, x, y); const m = g.measureText(s).width; g.restore(); return m;
}
// title block at the top left: a small line and a large one
export function head(g, small, big, a, { y = 300, size = 150, x = 84, rise = 0, color = '#fff' } = {}) {
  if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(0, (1 - a) * 18 + rise);
  g.fillStyle = '#e8b04a'; g.fillRect(x, y - size - 62, 74, 6);
  if (small) text(g, small, x, y - size + 10, 50, { w: 500, track: 1.5 }); 
  big.split('\n').forEach((l, i) => text(g, l, x, y + 14 + i * size * .92, size, { w: 700, color })); g.restore();
}
// spoken words, two or three at a time, one quiet highlight
export function captions(g, caps, t, y = 1500) {
  const groups = captions.c || (captions.c = group(caps)); const i = groups.findIndex((q, k) => t >= q[0].t0 - .06 && t < (groups[k + 1]?.[0].t0 ?? 1e9) - .06); const q = groups[i];
  if (!q || t > q.at(-1).t1 + .5) return;
  g.save(); g.font = `700 74px ${F}`; const sp = 19, ws = q.map((c) => g.measureText(c.w).width), W = ws.reduce((a, b) => a + b, 0) + sp * (q.length - 1); let x = 540 - W / 2;
  q.forEach((c, k) => { text(g, c.w, x, y, 74, { w: 700, color: t >= c.t0 - .03 ? '#fff' : 'rgba(255,255,255,.5)', shadow: .95 }); x += ws[k] + sp; }); g.restore();
}
function group(caps) {
  const out = []; let q = [];
  caps.forEach((c, i) => { q.push(c); const len = q.map((x) => x.w).join(' ').length, nx = caps[i + 1]; if (/[.,!?]$/.test(c.w) || !nx || nx.line !== c.line || len + nx.w.length > 23) { out.push(q); q = []; } });
  return out;
}
export function credit(g, s, a = .72) { text(g, s, 84, 1846, 27, { w: 500, a, track: .4 }); }
let grain; export function film(g, t) {
  if (!grain) { grain = [0, 1, 2].map(() => { const c = new OffscreenCanvas(540, 960), q = c.getContext('2d'), d = q.createImageData(540, 960); let s = 7 + Math.random() * 0; for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807 + i) % 2147483647; const v = s % 256; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } q.putImageData(d, 0, 0); return c; }); }
  g.save(); g.globalCompositeOperation = 'overlay'; g.globalAlpha = .075; g.drawImage(grain[Math.floor(t * 15) % 3], 0, 0, 1080, 1920); g.restore();
  g.save(); const v = g.createRadialGradient(540, 900, 620, 540, 960, 1250); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.42)'); g.fillStyle = v; g.fillRect(0, 0, 1080, 1920);
  const s = g.createLinearGradient(0, 0, 0, 560); s.addColorStop(0, 'rgba(4,8,14,.62)'); s.addColorStop(1, 'rgba(4,8,14,0)'); g.fillStyle = s; g.fillRect(0, 0, 1080, 560);
  const b = g.createLinearGradient(0, 1300, 0, 1920); b.addColorStop(0, 'rgba(4,8,14,0)'); b.addColorStop(.45, 'rgba(4,8,14,.42)'); b.addColorStop(1, 'rgba(4,8,14,.6)'); g.fillStyle = b; g.fillRect(0, 1300, 1080, 620); g.restore();
}
