/* Reusable drawn pieces shared by every Short: houses, people, ground, sky, clouds, crates. */
const BR = ['#8E2F22', '#A9552B', '#6E2A26', '#B9843A', '#5B4A3F', '#93402C'];
const word = (line, w) => TL.words.find(x => x.line === line && x.w.toLowerCase().replace(/\W/g, '').startsWith(w)).t0;
const line = i => TL.lines[i][0];
const rr = (g, x, y, w, h, f) => { g.fillStyle = f; g.fillRect(x, y, w, h); };
function building(seed, w, h, o = {}) {
  const col = o.col || BR[seed % BR.length], floors = o.floors || 4, cols = o.cols || 3, trim = o.trim || '#E9D7B0';
  return paper(w, h, g => {
    rr(g, 0, 26, w, h - 26, col);
    g.fillStyle = 'rgba(0,0,0,.13)'; for (let y = 40; y < h; y += 17) for (let x = (y / 17 | 0) % 2 * 22; x < w; x += 44) if (rnd(x * 3 + y + seed) > .55) g.fillRect(x, y, 40, 13);
    rr(g, -4, 14, w + 8, 34, trim); g.fillStyle = 'rgba(60,20,10,.35)'; for (let x = 8; x < w; x += 30) g.fillRect(x, 48, 14, 16);
    const shop = h * .2, fh = (h - 80 - shop) / floors, cw = w / cols;
    for (let f = 0; f < floors; f++) for (let c = 0; c < cols; c++) {
      const ww = cw * .46, wh = fh * .62, x = c * cw + (cw - ww) / 2, y = 84 + f * fh, lit = rnd(seed * 9 + f * 5 + c) > .62;
      rr(g, x - 9, y - 11, ww + 18, wh + 24, trim); rr(g, x, y, ww, wh, lit ? '#F3B743' : '#2C3F47'); rr(g, x + ww / 2 - 3, y, 6, wh, trim); rr(g, x, y + wh / 2 - 3, ww, 6, trim);
      g.fillStyle = 'rgba(255,255,255,.16)'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + ww * .5, y); g.lineTo(x, y + wh * .6); g.fill(); rr(g, x - 9, y + wh + 7, ww + 18, 7, '#FBF6EC');
    }
    const y = h - shop; rr(g, 0, y, w, shop, '#33211B'); rr(g, w * .07, y + shop * .3, w * .36, shop * .52, '#E6A93E'); rr(g, w * .56, y + shop * .26, w * .24, shop * .74, '#1C1512');
    const n = 8; for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? '#F2E6CC' : (o.awn || '#2F6A66'); g.beginPath(); g.moveTo(i * w / n, y - 6); g.lineTo((i + 1) * w / n, y - 6); g.lineTo((i + 1) * w / n, y + shop * .2); g.arc((i + .5) * w / n, y + shop * .2, w / n / 2, 0, Math.PI); g.fill(); }
    if (o.sign) { rr(g, w * .08, y - 74, w * .84, 58, '#1E3A40'); g.fillStyle = '#F4DFA8'; g.font = '46px "Rozha One"'; g.textAlign = 'center'; g.fillText(o.sign, w / 2, y - 30, w * .76); }
  }, { rim: 7, res: o.res || .9, haze: o.haze || 0, hazeColor: '#D9C9A2', shadow: 26, blur: o.blur || 0 });
}
const ERA = { // clothes per period: coats, legs, hats (0 flat cap, 1 brown cap, 2 bowler, 3 none, 4 straw), scarf
  victorian: { coat: ['#1E3A40', '#8E2F22', '#C98A2E', '#39324E', '#4B5B3A'], leg: ['#241b1c', '#3A2B2A'], hats: [0, 1, 2], scarf: 1 },
  stone: { coat: ['#8A5A34', '#6F4526', '#A5713F', '#7B5A3E', '#94673C'], leg: ['#B98258', '#C98F63'], hats: [3], scarf: 0, fur: 1 },
  ancient: { coat: ['#EFE5CB', '#C2532F', '#E2C98E', '#2F6A66', '#D9BE8E'], leg: ['#B98258', '#C98F63'], hats: [3], scarf: 0 },
  medieval: { coat: ['#5C6B3C', '#7A4A2B', '#8E2F22', '#4C5A7A', '#A07A3C'], leg: ['#4A3524', '#5B4430'], hats: [3, 4], scarf: 0 },
  modern: { coat: ['#2F6A8E', '#D9571E', '#3E8A5C', '#7A4A8A', '#D9A32B'], leg: ['#22304A', '#2B3A58'], hats: [3], scarf: 0 },
};
function person(seed, phase, o = {}) { // running figure, faces right
  const E = ERA[o.era || 'victorian']; if (!E) throw new Error('unknown era ' + o.era);
  const coat = o.coat || E.coat[seed % 5], hat = E.hats[seed % E.hats.length], a = Math.sin(phase * TAU), b = Math.cos(phase * TAU), still = o.still;
  return paper(230, 340, g => {
    g.lineCap = 'round'; g.lineJoin = 'round'; const L = (pts, w, c) => { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); };
    const hx = 108, hy = 206, sx = still ? 110 : 126, sy = 112, leg = (q, c) => { const k = still ? 0 : Math.sin(q * TAU), l = still ? 0 : Math.max(0, Math.cos(q * TAU)); const kx = hx + k * 44 + 8, ky = hy + 60 - l * 14, fx = kx + k * 26 - l * 46, fy = ky + 60 - l * 34; L([[hx, hy], [kx, ky], [fx, fy]], 27, c); L([[fx, fy + 2], [fx + 20, fy + 4]], 20, '#1a1210'); };
    const arm = (q, c) => { const k = still ? 0 : Math.sin(q * TAU); L([[sx, sy + 16], [sx - 4 - k * 38, sy + 62], [sx + 26 - k * 62 + (still ? -22 : 0), sy + (still ? 108 : 52 + k * 18)]], 24, c); g.fillStyle = '#E0AE85'; g.beginPath(); g.arc(sx + 26 - k * 62 + (still ? -22 : 0), sy + (still ? 112 : 50 + k * 18), 12, 0, TAU); g.fill(); };
    arm(phase + .5, E.fur ? '#B98258' : '#2a1c18'); leg(phase + .5, E.leg[0]);
    g.fillStyle = coat; g.beginPath(); g.moveTo(sx - 38, sy - 6); g.quadraticCurveTo(sx, sy - 24, sx + 34, sy); g.lineTo(hx + 46, hy + 34); g.lineTo(hx - 50 - (still ? 0 : 22), hy + 40 + a * 6); g.closePath(); g.fill();
    leg(phase, E.leg[1]); rr(g, hx - 30, hy - 14, 74, 12, 'rgba(0,0,0,.35)');
    g.fillStyle = '#E0AE85'; g.beginPath(); g.arc(sx + 12, sy - 48, 31, 0, TAU); g.fill(); g.fillStyle = '#2a1712'; g.beginPath(); g.arc(sx + 5, sy - 56, 30, Math.PI * .85, Math.PI * 1.9); g.fill();
    g.fillStyle = '#2a1712'; g.beginPath(); g.arc(sx + 28, sy - 50, 4, 0, TAU); if (!still) g.ellipse(sx + 28, sy - 34, 6, 8, 0, 0, TAU); g.fill(); if (still) L([[sx + 22, sy - 33], [sx + 34, sy - 35]], 4, '#2a1712');
    if (E.fur) { g.beginPath(); for (let i = 0; i < 9; i++) { g.moveTo(hx - 56 + i * 12, hy + 30); g.lineTo(hx - 50 + i * 12, hy + 52); g.lineTo(hx - 44 + i * 12, hy + 30); } g.fillStyle = coat; g.fill(); g.beginPath(); g.fillStyle = '#2a1712'; g.arc(sx + 12, sy - 34, 26, .1, Math.PI * .8); g.fill(); }
    g.fillStyle = hat === 1 ? '#5B3A22' : '#2B2A33'; if (hat === 3) { g.fillStyle = seed % 2 ? '#2a1712' : '#5B3218'; g.beginPath(); g.arc(sx + 8, sy - 62, 30, Math.PI * .95, Math.PI * 2.02); g.fill(); } else if (hat === 4) { g.fillStyle = '#D9B15A'; g.beginPath(); g.ellipse(sx + 8, sy - 66, 54, 10, -.05, 0, TAU); g.fill(); g.beginPath(); g.arc(sx + 8, sy - 68, 28, Math.PI, 0); g.fill(); } else if (hat === 2) { g.beginPath(); g.ellipse(sx + 8, sy - 68, 46, 9, -.1, 0, TAU); g.fill(); g.beginPath(); g.arc(sx + 6, sy - 72, 27, Math.PI, 0); g.fill(); } else { g.beginPath(); g.ellipse(sx + 6, sy - 74, 36, 17, -.12, 0, TAU); g.fill(); g.beginPath(); g.ellipse(sx + 34, sy - 66, 20, 7, .1, 0, TAU); g.fill(); }
    if (E.scarf) L([[sx - 16, sy - 12], [sx + 22, sy - 10]], 16, seed % 2 ? '#D9381E' : '#E9D7B0'); if (E.scarf && !still) L([[sx - 16, sy - 12], [sx - 52, sy - 20 + b * 10]], 13, seed % 2 ? '#D9381E' : '#E9D7B0');
  }, { rim: 6, res: 1.2, shadow: 14, grain: .4 });
}
const runner = (seed, o = {}) => Array.from({ length: 8 }, (_, i) => person(seed, i / 8, o));
const strip = (h, col, o = {}) => paper(3600, h, g => { // ground: a long torn board
  g.fillStyle = col; g.beginPath(); g.moveTo(0, h); g.lineTo(0, 14); for (let x = 0; x <= 3600; x += 18) g.lineTo(x, 9 + rnd(x + h) * 9); g.lineTo(3600, h); g.fill();
  if (o.cobble) for (let y = 34; y < Math.min(h, 420); y += 26 + y * .05) for (let x = (y % 2) * 30; x < 3600; x += 62) { g.fillStyle = rnd(x + y) > .5 ? 'rgba(255,240,210,.10)' : 'rgba(0,0,0,.14)'; g.beginPath(); g.ellipse(x + rnd(x + y) * 14, y, 25, 9, 0, 0, TAU); g.fill(); }
  if (o.snow) { g.fillStyle = '#F7F1E4'; for (let k = 0; k < 24; k++) { const x = rnd(k + h) * 3600, w = 80 + rnd(k + 5) * 220; g.beginPath(); g.ellipse(x, 14 + rnd(k) * 12, w, 12 + rnd(k + 2) * 10, 0, 0, TAU); g.fill(); } }
}, { rim: 5, res: .5, shadow: 20, light: 0, haze: o.haze || 0, hazeColor: '#D9C9A2' });
function sky(top, bot, o = {}) {
  const c = cv(W, H), g = c.getContext('2d'), l = g.createLinearGradient(0, 0, 0, H); l.addColorStop(0, top); l.addColorStop(.62, bot); g.fillStyle = l; g.fillRect(0, 0, W, H);
  if (o.rays) { g.save(); g.translate(o.rays[0], o.rays[1]); for (let i = 0; i < 26; i++) { g.rotate(TAU / 26); g.fillStyle = i % 2 ? 'rgba(255,240,200,.13)' : 'rgba(0,0,0,0)'; g.beginPath(); g.moveTo(0, 0); g.lineTo(2200, -270); g.lineTo(2200, 270); g.fill(); } g.restore(); }
  g.globalCompositeOperation = 'overlay'; g.globalAlpha = .4; g.fillStyle = g.createPattern(GRAIN, 'repeat'); g.fillRect(0, 0, W, H); return c;
}
const cloud = (seed, w, col) => paper(w, w * .34, (g, w, h) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 7; i++) { const x = w * (.12 + i * .127), r = h * (.24 + .28 * Math.sin((i + .5) / 7 * Math.PI) + .08 * rnd(seed + i)); g.moveTo(x + r, h * .72); g.arc(x, h * .72, r, 0, TAU); } g.fill(); g.clearRect(-60, h * .74, w + 120, h); }, { rim: 4, res: .7, shadow: 18, light: .1 });
const barrel = () => paper(150, 200, g => { g.fillStyle = '#9A5A2A'; g.beginPath(); g.moveTo(22, 4); g.quadraticCurveTo(-14, 100, 22, 196); g.lineTo(128, 196); g.quadraticCurveTo(164, 100, 128, 4); g.fill(); g.strokeStyle = 'rgba(40,15,5,.5)'; g.lineWidth = 4; for (const x of [50, 75, 100]) { g.beginPath(); g.moveTo(x, 4); g.lineTo(x, 196); g.stroke(); } for (const y of [34, 150]) rr(g, 0, y, 150, 15, '#2B2422'); }, { rim: 6 });
const plank = (i) => paper(260, 34, g => { rr(g, 0, 0, 260, 34, ['#B47B41', '#8A5429', '#C99A5B'][i % 3]); g.strokeStyle = 'rgba(50,20,5,.4)'; g.lineWidth = 3; g.beginPath(); g.moveTo(10, 12); g.lineTo(240, 16); g.moveTo(30, 24); g.lineTo(200, 23); g.stroke(); }, { rim: 5 });
const wheel = () => paper(200, 200, g => { g.strokeStyle = '#5A3218'; g.lineWidth = 20; g.beginPath(); g.arc(100, 100, 86, 0, TAU); g.stroke(); g.lineWidth = 11; for (let i = 0; i < 5; i++) { const a = i * Math.PI / 5; g.beginPath(); g.moveTo(100 - 80 * Math.cos(a), 100 - 80 * Math.sin(a)); g.lineTo(100 + 80 * Math.cos(a), 100 + 80 * Math.sin(a)); g.stroke(); } g.fillStyle = '#C98A2E'; g.beginPath(); g.arc(100, 100, 21, 0, TAU); g.fill(); }, { rim: 5 });
const rivetHead = (g, x, y, r) => { g.fillStyle = 'rgba(20,6,3,.45)'; g.beginPath(); g.arc(x + r * .2, y + r * .3, r * 1.08, 0, TAU); g.fill(); g.fillStyle = '#A06A48'; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.fillStyle = 'rgba(255,225,180,.55)'; g.beginPath(); g.arc(x - r * .3, y - r * .34, r * .36, 0, TAU); g.fill(); };
