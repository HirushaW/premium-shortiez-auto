/* Paper-diorama kit: cut-paper sprites with real depth, a multiplane camera, cut-out lettering and spoken captions.
   Everything is a pure function of time, so frames can be rendered in any order and in parallel. */
const W = 1080, H = 1920;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, p) => a + (b - a) * p;
const prog = (t, a, b) => clamp((t - a) / (b - a));
const inOut = p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2;
const outCubic = p => 1 - (1 - p) ** 3;
const inCubic = p => p ** 3;
const outBack = p => 1 + 2.4 * (p - 1) ** 3 + 1.4 * (p - 1) ** 2;
const rnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const twos = t => Math.floor(t * 12 + 1e-6) / 12;               // stop-motion clock: things move at 12 fps, the camera at 30
const TAU = Math.PI * 2;
const RIM = '#F6EDDA';

function cv(w, h) { const c = document.createElement('canvas'); c.width = Math.max(1, Math.ceil(w)); c.height = Math.max(1, Math.ceil(h)); return c; }

/* ---------- paper texture ---------- */
const GRAIN = (() => {
  const n = 512, c = cv(n, n), g = c.getContext('2d'), im = g.createImageData(n, n); let s = 7;
  for (let i = 0; i < n * n; i++) { s = (s * 16807) % 2147483647; const v = 128 + ((s / 2147483647) - .5) * 74; im.data.set([v, v, v, 255], i * 4); }
  g.putImageData(im, 0, 0);
  for (let i = 0; i < 420; i++) { // fibres
    g.strokeStyle = rnd(i) > .5 ? 'rgba(255,255,255,.16)' : 'rgba(0,0,0,.14)'; g.lineWidth = .8 + rnd(i + 9);
    const x = rnd(i + 1) * n, y = rnd(i + 2) * n, a = rnd(i + 3) * TAU, l = 8 + rnd(i + 4) * 26;
    g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * .5 + 5, y + Math.sin(a) * l * .5, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
  }
  return c;
})();
const _tex = {};
function tex(color, amt = .55) { // paper-textured fill for shapes drawn live
  const k = color + amt; if (_tex[k]) return _tex[k];
  const c = cv(512, 512), g = c.getContext('2d'); g.fillStyle = color; g.fillRect(0, 0, 512, 512);
  g.globalCompositeOperation = 'overlay'; g.globalAlpha = amt; g.drawImage(GRAIN, 0, 0);
  return _tex[k] = g.createPattern(c, 'repeat');
}

/* ---------- sprites: draw once, get rim + grain + soft shadow, then place cheaply ---------- */
function silhouette(c, color) { const o = cv(c.width, c.height), g = o.getContext('2d'); g.drawImage(c, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = color; g.fillRect(0, 0, o.width, o.height); return o; }
function paper(w, h, draw, o = {}) {
  const { rim = 6, rimColor = RIM, res = 1, grain = .5, haze = 0, hazeColor = '#C9D3C4', blur = 0, shadow = 12, light = .22 } = o;
  const p = Math.ceil(rim + blur * 3 + 6), cw = (w + 2 * p) * res, ch = (h + 2 * p) * res;
  const a = cv(cw, ch), g = a.getContext('2d'); g.scale(res, res); g.translate(p, p); draw(g, w, h);
  g.setTransform(1, 0, 0, 1, 0, 0);
  g.globalCompositeOperation = 'source-atop';
  if (light) { const lg = g.createLinearGradient(0, 0, cw * .35, ch); lg.addColorStop(0, `rgba(255,240,205,${light})`); lg.addColorStop(.5, 'rgba(255,240,205,0)'); lg.addColorStop(1, `rgba(25,8,20,${light * 1.2})`); g.fillStyle = lg; g.fillRect(0, 0, cw, ch); }
  let out = a;
  if (rim) {
    const s = silhouette(a, rimColor); out = cv(cw, ch); const q = out.getContext('2d');
    for (let i = 0; i < 20; i++) { const r = rim * res * (.86 + .2 * rnd(i + w)); q.drawImage(s, Math.cos(i / 20 * TAU) * r, Math.sin(i / 20 * TAU) * r); }
    q.drawImage(a, 0, 0);
  }
  const q = out.getContext('2d'); q.globalCompositeOperation = 'source-atop';
  if (haze) { q.globalAlpha = haze; q.fillStyle = hazeColor; q.fillRect(0, 0, cw, ch); }
  // grain, kept inside the shape
  if (grain) { const m = cv(cw, ch), mg = m.getContext('2d'); mg.drawImage(out, 0, 0); mg.globalCompositeOperation = 'overlay'; mg.globalAlpha = grain; mg.fillStyle = mg.createPattern(GRAIN, 'repeat'); mg.fillRect(0, 0, cw, ch); mg.globalCompositeOperation = 'destination-in'; mg.globalAlpha = 1; mg.drawImage(out, 0, 0); q.globalCompositeOperation = 'copy'; q.globalAlpha = 1; q.drawImage(m, 0, 0); }
  if (blur) { const b = cv(cw, ch), bg = b.getContext('2d'); bg.filter = `blur(${blur * res}px)`; bg.drawImage(out, 0, 0); out = b; }
  let sh = null;
  if (shadow) { const k = .25, pad = 14; sh = cv(cw * k / res + pad * 2, ch * k / res + pad * 2); const sg = sh.getContext('2d'); sg.filter = `blur(${shadow * k * .8}px)`; sg.drawImage(silhouette(out, '#1a0a06'), pad, pad, cw * k / res, ch * k / res); sh.pad = pad / k; }
  return { c: out, sh, w, h, p, res, shadow };
}
function put(g, s, x, y, o = {}) {
  const { sc = 1, sx = 1, rot = 0, ax = .5, ay = 1, a = 1, sh = .42, sdx = .5, sdy = .9 } = o;
  if (a <= 0 || sc <= 0) return;
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(sc * sx, sc); g.globalAlpha *= a;
  const X = -ax * s.w - s.p, Y = -ay * s.h - s.p, cw = s.c.width / s.res, ch = s.c.height / s.res;
  if (s.sh && sh) { const ga = g.globalAlpha; g.globalAlpha = ga * sh; g.drawImage(s.sh, X - s.sh.pad + s.shadow * sdx, Y - s.sh.pad + s.shadow * sdy, s.sh.width * 4, s.sh.height * 4); g.globalAlpha = ga; }
  g.drawImage(s.c, X, Y, cw, ch); g.restore();
}
/* shape drawn live (liquid, smoke): offset shadow + light cut edge + textured fill */
function cut(g, path, color, o = {}) {
  const { rim = 0, rimColor = RIM, sh = .3, dx = 7, dy = 12, amt } = o;
  if (sh) { g.save(); g.translate(dx, dy); g.fillStyle = `rgba(24,8,2,${sh * .55})`; g.fill(path); g.translate(dx * .7, dy * .7); g.fillStyle = `rgba(24,8,2,${sh * .4})`; g.fill(path); g.restore(); }
  if (rim) { g.lineJoin = 'round'; g.strokeStyle = rimColor; g.lineWidth = rim * 2; g.stroke(path); }
  g.fillStyle = tex(color, amt); g.fill(path);
}
const jig = (t, seed, amp = 1.6) => { const k = Math.floor(t * 8); return [(rnd(seed + k) - .5) * amp * 2, (rnd(seed + k + 50) - .5) * amp * 2, (rnd(seed + k + 90) - .5) * .008 * amp]; };

/* ---------- multiplane camera ---------- */
class Cam {
  constructor(o = {}) { Object.assign(this, { x: 0, y: 0, z: 0, f: 1000, cx: W / 2, cy: H / 2, roll: 0 }, o); }
  p(X, Y, Z) { const s = this.f / Math.max(1, Z - this.z); return { x: this.cx + (X - this.x) * s, y: this.cy + (Y - this.y) * s, s, d: Z - this.z }; }
  put(g, s, X, Y, Z, o = {}) { const q = this.p(X, Y, Z); if (q.d < 90) return; put(g, s, q.x, q.y, { ...o, sc: (o.sc ?? 1) * q.s }); }
  at(g, X, Y, Z, fn) { const q = this.p(X, Y, Z); if (q.d < 90) return; g.save(); g.translate(q.x, q.y); g.scale(q.s, q.s); fn(g, q); g.restore(); }
  shake(t, amp) { const k = Math.floor(t * 24); this.cx = W / 2 + (rnd(k) - .5) * 2 * amp; this.cy += (rnd(k + 33) - .5) * 2 * amp; this.roll += (rnd(k + 77) - .5) * amp * .0012; }
  begin(g) { g.save(); g.translate(W / 2, H / 2); g.rotate(this.roll); g.scale(1 + Math.abs(this.roll) * 1.9, 1 + Math.abs(this.roll) * 1.9); g.translate(-W / 2, -H / 2); }
}
const byDepth = (items, g) => items.sort((a, b) => b.z - a.z).forEach(i => i.d(g));

/* ---------- lettering cut from board ---------- */
const _letters = {};
function letter(ch, size, fill, side, font) {
  const k = [ch, size, fill, side, font].join('|'); if (_letters[k]) return _letters[k];
  const m = cv(4, 4).getContext('2d'); m.font = `${size}px "${font}"`; const w = m.measureText(ch).width;
  const dep = Math.max(5, size * .06);
  return _letters[k] = Object.assign(paper(w + dep, size * 1.02 + dep, g => {
    g.font = `${size}px "${font}"`; g.textBaseline = 'alphabetic'; g.lineJoin = 'round';
    for (let i = Math.ceil(dep); i > 0; i--) { g.fillStyle = side; g.fillText(ch, i, size * .84 + i); }
    g.strokeStyle = side; g.lineWidth = size * .11; g.strokeText(ch, 0, size * .84);
    g.strokeStyle = g.fillStyle = fill; g.lineWidth = size * .022; g.strokeText(ch, 0, size * .84); g.fillText(ch, 0, size * .84); // hairlines thickened
  }, { rim: size * .03, shadow: size * .12, res: 1.25, light: .12, grain: .4 }), { adv: w });
}
/* o: size (max), maxW, fill, side, at (start time), out, stagger. at=-1 -> already standing (finished first frame) */
function board(g, str, cx, y, t, o = {}) {
  const { maxW = 960, fill = '#F6EDDA', side = '#5E140C', font = 'Rozha One', at = -1, stagger = .045, seed = 1, out = 1e9, tilt = .02, track = .06 } = o;
  let size = o.size ?? 200; const m = cv(4, 4).getContext('2d'); m.font = `${size}px "${font}"`;
  const ww = m.measureText(str).width + track * size * (str.length - 1); if (ww > maxW) size = Math.floor(size * maxW / ww);
  const L = [...str].map(c => c === ' ' ? null : letter(c, size, fill, side, font));
  const adv = L.map(l => (l ? l.adv : size * .26) + track * size); let x = cx - (adv.reduce((a, b) => a + b, 0) - track * size) / 2;
  L.forEach((l, i) => {
    if (l) {
      const p = at < 0 ? 1 : clamp((twos(t) - at - i * stagger) / .3), q = clamp((t - out - i * .02) / .22);
      if (p > 0 && q < 1) {
        const [jx, jy, jr] = jig(t, seed * 31 + i, 1.2), e = outBack(p);
        put(g, l, x + l.adv / 2 + jx, y + jy - (1 - e) * 170 + inCubic(q) * 500, { ax: .46, ay: .5, sc: lerp(1.5, 1, e), rot: (rnd(seed * 7 + i) - .5) * tilt * 4 + (1 - e) * (i % 2 ? .5 : -.5) + jr + q * (i % 2 ? .6 : -.6), a: clamp(p * 4) * (1 - q) });
      }
    }
    x += adv[i];
  });
  return size;
}

/* ---------- captions: 2-4 spoken words at a time, current word lit ---------- */
function captionGroups(words) {
  const out = []; let cur = [];
  for (const w of words) {
    const len = cur.reduce((a, x) => a + x.w.length + 1, 0) + w.w.length;
    if (cur.length && (len > 17 || cur[0].line !== w.line || cur.length >= 4)) { out.push(cur); cur = []; }
    cur.push(w); if (/[.,!?:]$/.test(w.w)) { out.push(cur); cur = []; }
  }
  if (cur.length) out.push(cur); return out;
}
function captions(g, groups, t, y = 1452) {
  const i = groups.findIndex((q, k) => t < (groups[k + 1] ? groups[k + 1][0].t0 : q[q.length - 1].t1 + .25)); if (i < 0) return;
  const q = groups[i]; if (t < q[0].t0 - .08) return;
  let size = 76; g.save(); g.textBaseline = 'alphabetic'; const set = () => g.font = `900 ${size}px "Inter Display"`; set();
  const tx = q.map(w => w.w.replace(/[.,:]$/, '').toUpperCase()); let sp = size * .34;
  let wid = tx.map(s => g.measureText(s).width), tot = wid.reduce((a, b) => a + b, 0) + sp * (tx.length - 1);
  if (tot > 880) { size *= 880 / tot; set(); sp = size * .34; wid = tx.map(s => g.measureText(s).width); tot = wid.reduce((a, b) => a + b, 0) + sp * (tx.length - 1); }
  const pop = outBack(clamp((t - q[0].t0 + .08) / .16)); g.translate(W / 2, y); g.scale(lerp(.86, 1, pop), lerp(.86, 1, pop)); let x = -tot / 2; g.lineJoin = 'round';
  tx.forEach((s, k) => {
    const on = t >= q[k].t0 - .03 && t < (q[k + 1] ? q[k + 1].t0 - .03 : 1e9);
    g.strokeStyle = 'rgba(22,8,3,.96)'; g.lineWidth = size * .26; g.strokeText(s, x, 5); g.strokeText(s, x, 0); x += wid[k] + sp;
  });
  x = -tot / 2; tx.forEach((s, k) => { const on = t >= q[k].t0 - .03 && t < (q[k + 1] ? q[k + 1].t0 - .03 : 1e9); g.fillStyle = on ? '#FFC23C' : '#FFF8E8'; g.fillText(s, x, 0); x += wid[k] + sp; });
  g.restore();
}

/* ---------- light ---------- */
const VIG = (() => { const c = cv(W / 4, H / 4), g = c.getContext('2d'), r = g.createRadialGradient(W / 8, H / 8 * .95, H / 14, W / 8, H / 8, H / 6.4); r.addColorStop(0, 'rgba(20,6,10,0)'); r.addColorStop(.6, 'rgba(20,6,10,.10)'); r.addColorStop(1, 'rgba(20,6,10,.62)'); g.fillStyle = r; g.fillRect(0, 0, c.width, c.height); return c; })();
const vignette = (g, a = 1) => { g.save(); g.globalAlpha = a; g.drawImage(VIG, 0, 0, W, H); g.restore(); };
const _glow = {};
function glow(g, x, y, r, color, a = 1) {
  if (!_glow[color]) { const c = cv(128, 128), q = c.getContext('2d'), rg = q.createRadialGradient(64, 64, 0, 64, 64, 64); rg.addColorStop(0, `rgba(${color},1)`); rg.addColorStop(.35, `rgba(${color},.42)`); rg.addColorStop(1, `rgba(${color},0)`); q.fillStyle = rg; q.fillRect(0, 0, 128, 128); _glow[color] = c; }
  g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = clamp(a); g.drawImage(_glow[color], x - r, y - r, r * 2, r * 2); g.restore();
}
function flakes(g, t, n, o = {}) { // paper snow / dust with depth
  const { color = '#FFFaf0', speed = 90, wind = 25, a = .85, min = 3, max = 9 } = o; g.save(); g.fillStyle = color;
  for (let i = 0; i < n; i++) { const d = rnd(i + 5), s = lerp(min, max, d), y = ((rnd(i) * 2000 + t * speed * (.5 + d)) % 2000 + 2000) % 2000 - 40, x = ((rnd(i + 70) * 1300 + t * wind * (.5 + d) + Math.sin(t * 1.3 + i) * 22) % 1200 + 1200) % 1200 - 60; g.globalAlpha = a * (.35 + .65 * d); g.beginPath(); g.ellipse(x, y, s, s * .75, i + t, 0, TAU); g.fill(); }
  g.restore();
}

/* ---------- thick liquid ---------- */
const LIQ = ['#2B0F07', '#4A1D0B', '#743312', '#A5551A', '#D98A26'];
const fingers = (x, t, seed, gap, len) => { let v = 0; const k0 = Math.floor(x / gap); for (let k = k0 - 1; k <= k0 + 1; k++) { const c = (k + .5 + (rnd(k + seed) - .5) * .6) * gap, w = gap * (.17 + .13 * rnd(k + seed + 3)), L = len * (.25 + .95 * rnd(k + seed + 7)) * (.85 + .25 * Math.sin(t * 1.6 + k * 2.1)); v = Math.max(v, L * Math.exp(-(((x - c) / w) ** 4))); } return v; };
/* wall of liquid seen from the front: base at y=0, w wide, h high */
function liquidWall(g, t, w, h, o = {}) {
  const T = twos(t), n = o.layers ?? 5, st = 22;
  const crest = (x, i) => { const u = x / w; return -h * (1 - i * .175) * (1 - .34 * Math.abs(u * 1.5) ** 2.4) - h * .05 * Math.sin(x * .0052 + T * (1.7 + i * .4) + i * 2.2) - h * .035 * Math.sin(x * .013 - T * (2.3 - i * .3) + i); };
  for (let i = 0; i < n; i++) {
    const p = new Path2D(); p.moveTo(-w / 2, 40); for (let x = -w / 2; x <= w / 2; x += st) p.lineTo(x, crest(x, i)); p.lineTo(w / 2, 40); p.closePath();
    cut(g, p, LIQ[Math.min(i, 3)], { rim: i ? 0 : 7, rimColor: '#F0C98A', sh: .55, dx: 0, dy: -13 });
    // overhanging lip with drips
    const lip = new Path2D(), th = h * .055; lip.moveTo(-w / 2, crest(-w / 2, i)); for (let x = -w / 2; x <= w / 2; x += st) lip.lineTo(x, crest(x, i) - 5);
    for (let x = w / 2; x >= -w / 2; x -= 9) lip.lineTo(x, crest(x, i) + th + fingers(x, T, i * 13 + 2, h * .13, h * .2)); lip.closePath();
    cut(g, lip, LIQ[Math.min(i + 1, 4)], { sh: .5, dx: 3, dy: 12 });
    // gloss
    g.save(); g.strokeStyle = 'rgba(255,226,160,.75)'; g.lineWidth = h * .009; g.lineCap = 'round'; g.beginPath();
    for (let k = -8; k < 8; k++) { const x0 = (k + rnd(k + i * 9)) * w / 16, l = w * (.012 + .03 * rnd(k + i + 40)); for (let s = 0; s <= 6; s++) { const x = x0 + l * s / 6, y = crest(x, i) + th * .42; s ? g.lineTo(x, y) : g.moveTo(x, y); } } g.stroke(); g.restore();
  }
  return crest;
}
/* full-screen liquid wipe. flood: rises from the bottom until it covers the frame. lift: goes on up like a curtain, dripping */
function flood(g, t, k) {
  if (k <= 0) return; g.save(); g.translate(0, lerp(H + 120, -560, k * (.55 + .45 * k)));
  [2, 1, 0].forEach((c, i) => { const p = new Path2D(); p.moveTo(-20, 3000); for (let x = -20; x <= W + 20; x += 18) p.lineTo(x, i * 130 + 70 * Math.sin(x * .008 + i * 2 + twos(t) * 6)); p.lineTo(W + 20, 3000); p.closePath(); cut(g, p, LIQ[c], { dy: -16, dx: 0, sh: .5, rim: i ? 0 : 6, rimColor: '#F0C98A' }); }); g.restore();
}
function lift(g, t, k) {
  if (k >= 1) return; const y0 = lerp(H + 60, -620, inOut(k) * .6 + k * .4);
  [[150, 2, 11], [70, 1, 5], [0, 0, 0]].forEach(([d, c, s]) => { const p = new Path2D(); p.moveTo(-20, -900); for (let x = -20; x <= W + 20; x += 10) p.lineTo(x, y0 + d + 26 * Math.sin(x * .007 + s) + fingers(x, t, s + 4, 150, 380)); p.lineTo(W + 20, -900); p.closePath(); cut(g, p, LIQ[c], { sh: .5, dx: 4, dy: 16, rim: c === 2 ? 5 : 0, rimColor: '#F0C98A' }); });
}
/* a splat of thick liquid: round fingers and flying drops. R = reach */
function splat(g, x, y, R, seed, color, o = {}) {
  const n = o.n || 22, p = new Path2D(); p.moveTo(x + R * .5, y); p.ellipse(x, y, R * .5, R * .58, 0, 0, TAU);
  for (let i = 0; i < n; i++) { const a = (i + rnd(i + seed) * .8) / n * TAU, L = R * (.62 + .42 * rnd(i * 3 + seed)), w = R * (.035 + .045 * rnd(i + seed * 2)), c = Math.cos(a), s = Math.sin(a) * 1.15, px = Math.sin(a), py = -Math.cos(a), b = w * 3.2;
    p.moveTo(x + c * R * .4 + px * b, y + s * R * .4 + py * b); p.quadraticCurveTo(x + c * R * .56 + px * w, y + s * R * .56 + py * w, x + c * L + px * w, y + s * L + py * w); p.lineTo(x + c * L - px * w, y + s * L - py * w); p.quadraticCurveTo(x + c * R * .56 - px * w, y + s * R * .56 - py * w, x + c * R * .4 - px * b, y + s * R * .4 - py * b); p.closePath();
    p.moveTo(x + c * L + w * 1.5, y + s * L); p.arc(x + c * L, y + s * L, w * 1.5, 0, TAU);
    if (i % 2) { const m = R * (1.1 + .3 * rnd(i + 60 + seed)), r = w * (.6 + .6 * rnd(i + 80)); p.moveTo(x + c * m + r, y + s * m); p.arc(x + c * m, y + s * m, r, 0, TAU); } }
  cut(g, p, color, o);
}
