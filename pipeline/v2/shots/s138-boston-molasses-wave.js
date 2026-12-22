/* The Boston molasses wave, 1919. Six sets, one camera. World scale: a person is 330 units tall, so 25 ft is about 1,470. */
const S = {}, BR = ['#8E2F22', '#A9552B', '#6E2A26', '#B9843A', '#5B4A3F', '#93402C'];
const word = (line, w) => TL.words.find(x => x.line === line && x.w.toLowerCase().replace(/\W/g, '').startsWith(w)).t0;
const line = i => TL.lines[i][0];
let CAP, A, B, C, D, E_, F_, G_;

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
function person(seed, phase, o = {}) { // running figure, faces right
  const coat = o.coat || ['#1E3A40', '#8E2F22', '#C98A2E', '#39324E', '#4B5B3A'][seed % 5], hat = seed % 3, a = Math.sin(phase * TAU), b = Math.cos(phase * TAU), still = o.still;
  return paper(230, 340, g => {
    g.lineCap = 'round'; g.lineJoin = 'round'; const L = (pts, w, c) => { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); };
    const hx = 108, hy = 206, sx = still ? 110 : 126, sy = 112, leg = (q, c) => { const k = still ? 0 : Math.sin(q * TAU), l = still ? 0 : Math.max(0, Math.cos(q * TAU)); const kx = hx + k * 44 + 8, ky = hy + 60 - l * 14, fx = kx + k * 26 - l * 46, fy = ky + 60 - l * 34; L([[hx, hy], [kx, ky], [fx, fy]], 27, c); L([[fx, fy + 2], [fx + 20, fy + 4]], 20, '#1a1210'); };
    const arm = (q, c) => { const k = still ? 0 : Math.sin(q * TAU); L([[sx, sy + 16], [sx - 4 - k * 38, sy + 62], [sx + 26 - k * 62 + (still ? -22 : 0), sy + (still ? 108 : 52 + k * 18)]], 24, c); g.fillStyle = '#E0AE85'; g.beginPath(); g.arc(sx + 26 - k * 62 + (still ? -22 : 0), sy + (still ? 112 : 50 + k * 18), 12, 0, TAU); g.fill(); };
    arm(phase + .5, '#2a1c18'); leg(phase + .5, '#241b1c');
    g.fillStyle = coat; g.beginPath(); g.moveTo(sx - 38, sy - 6); g.quadraticCurveTo(sx, sy - 24, sx + 34, sy); g.lineTo(hx + 46, hy + 34); g.lineTo(hx - 50 - (still ? 0 : 22), hy + 40 + a * 6); g.closePath(); g.fill();
    leg(phase, '#3A2B2A'); rr(g, hx - 30, hy - 14, 74, 12, 'rgba(0,0,0,.35)');
    g.fillStyle = '#E0AE85'; g.beginPath(); g.arc(sx + 12, sy - 48, 31, 0, TAU); g.fill(); g.fillStyle = '#2a1712'; g.beginPath(); g.arc(sx + 5, sy - 56, 30, Math.PI * .85, Math.PI * 1.9); g.fill();
    if (!still) { g.fillStyle = '#2a1712'; g.beginPath(); g.arc(sx + 28, sy - 50, 4, 0, TAU); g.ellipse(sx + 28, sy - 34, 6, 8, 0, 0, TAU); g.fill(); }
    g.fillStyle = hat === 1 ? '#5B3A22' : '#2B2A33'; if (hat === 2) { g.beginPath(); g.ellipse(sx + 8, sy - 68, 46, 9, -.1, 0, TAU); g.fill(); g.beginPath(); g.arc(sx + 6, sy - 72, 27, Math.PI, 0); g.fill(); } else { g.beginPath(); g.ellipse(sx + 6, sy - 74, 36, 17, -.12, 0, TAU); g.fill(); g.beginPath(); g.ellipse(sx + 34, sy - 66, 20, 7, .1, 0, TAU); g.fill(); }
    L([[sx - 16, sy - 12], [sx + 22, sy - 10]], 16, seed % 2 ? '#D9381E' : '#E9D7B0'); if (!still) L([[sx - 16, sy - 12], [sx - 52, sy - 20 + b * 10]], 13, seed % 2 ? '#D9381E' : '#E9D7B0');
  }, { rim: 6, res: 1.2, shadow: 14, grain: .4 });
}
const runner = (seed) => Array.from({ length: 8 }, (_, i) => person(seed, i / 8));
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
const cloud = (seed, w, col) => paper(w, w * .34, (g, w, h) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 7; i++) { const x = w * (.12 + i * .127), r = h * (.24 + .28 * Math.sin((i + .5) / 7 * Math.PI) + .08 * rnd(seed + i)); g.moveTo(x + r, h * .72); g.arc(x, h * .72, r, 0, TAU); } g.fill(); g.clearRect(0, h * .74, w, h); }, { rim: 4, res: .7, shadow: 18, light: .1 });
const barrel = () => paper(150, 200, g => { g.fillStyle = '#9A5A2A'; g.beginPath(); g.moveTo(22, 4); g.quadraticCurveTo(-14, 100, 22, 196); g.lineTo(128, 196); g.quadraticCurveTo(164, 100, 128, 4); g.fill(); g.strokeStyle = 'rgba(40,15,5,.5)'; g.lineWidth = 4; for (const x of [50, 75, 100]) { g.beginPath(); g.moveTo(x, 4); g.lineTo(x, 196); g.stroke(); } for (const y of [34, 150]) rr(g, 0, y, 150, 15, '#2B2422'); }, { rim: 6 });
const plank = (i) => paper(260, 34, g => { rr(g, 0, 0, 260, 34, ['#B47B41', '#8A5429', '#C99A5B'][i % 3]); g.strokeStyle = 'rgba(50,20,5,.4)'; g.lineWidth = 3; g.beginPath(); g.moveTo(10, 12); g.lineTo(240, 16); g.moveTo(30, 24); g.lineTo(200, 23); g.stroke(); }, { rim: 5 });
const wheel = () => paper(200, 200, g => { g.strokeStyle = '#5A3218'; g.lineWidth = 20; g.beginPath(); g.arc(100, 100, 86, 0, TAU); g.stroke(); g.lineWidth = 11; for (let i = 0; i < 5; i++) { const a = i * Math.PI / 5; g.beginPath(); g.moveTo(100 - 80 * Math.cos(a), 100 - 80 * Math.sin(a)); g.lineTo(100 + 80 * Math.cos(a), 100 + 80 * Math.sin(a)); g.stroke(); } g.fillStyle = '#C98A2E'; g.beginPath(); g.arc(100, 100, 21, 0, TAU); g.fill(); }, { rim: 5 });
const rivetHead = (g, x, y, r) => { g.fillStyle = 'rgba(20,6,3,.45)'; g.beginPath(); g.arc(x + r * .2, y + r * .3, r * 1.08, 0, TAU); g.fill(); g.fillStyle = '#A06A48'; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.fillStyle = 'rgba(255,225,180,.55)'; g.beginPath(); g.arc(x - r * .3, y - r * .34, r * .36, 0, TAU); g.fill(); };
function tankBody(w, h, o = {}) {
  return paper(w, h, g => {
    const l = g.createLinearGradient(0, 0, w, 0); [['#5A2A1C', 0], ['#9B5136', .25], ['#B7694A', .42], ['#84402A', .7], ['#46201A', 1]].forEach(([c, p]) => l.addColorStop(p, c));
    g.fillStyle = l; g.beginPath(); g.moveTo(0, h * .1); g.lineTo(0, h * .96); g.quadraticCurveTo(w / 2, h * 1.035, w, h * .96); g.lineTo(w, h * .1); g.fill();
    g.fillStyle = '#6B3626'; g.beginPath(); g.ellipse(w / 2, h * .1, w / 2, h * .06, 0, 0, TAU); g.fill(); g.fillStyle = '#7E4531'; g.beginPath(); g.moveTo(0, h * .1); g.quadraticCurveTo(w / 2, -h * .07, w, h * .1); g.quadraticCurveTo(w / 2, h * .155, 0, h * .1); g.fill();
    if (o.open) { g.save(); g.beginPath(); g.moveTo(w * .07, h * .17); g.quadraticCurveTo(w / 2, h * .215, w * .93, h * .17); g.lineTo(w * .93, h * .92); g.quadraticCurveTo(w / 2, h * .97, w * .07, h * .92); g.closePath(); g.lineWidth = 16; g.strokeStyle = RIM; g.stroke(); g.fillStyle = '#1d0f12'; g.fill(); g.restore(); return; }
    for (let r = 0; r < 6; r++) { const y = h * (.16 + r * .135); g.strokeStyle = 'rgba(30,8,4,.55)'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, y); g.quadraticCurveTo(w / 2, y + h * .06, w, y); g.stroke(); for (let i = 1; i < 30; i++) { const u = i / 30, x = w * (.5 - .5 * Math.cos(u * Math.PI)); rivetHead(g, x, y + h * .12 * u * (1 - u) + 12, 5); } for (let i = 0; i < 6; i++) { const u = (i + (r % 2 ? .5 : 0)) / 6; if (u <= .02) continue; const x = w * (.5 - .5 * Math.cos(u * Math.PI)); g.lineWidth = 4; g.beginPath(); g.moveTo(x, y + h * .12 * u * (1 - u)); g.lineTo(x, y + h * .135 + h * .12 * u * (1 - u)); g.stroke(); } }
  }, { rim: 9, res: .95, shadow: 40 });
}

function setup() {
  CAP = captionGroups(TL.caps);
  A = [0, line(1) - .1]; B = [A[1], line(2) - .12]; C = [B[1], line(3) - .1]; D = [C[1], line(4) - .02]; E_ = [D[1], line(5) - .12]; F_ = [E_[1], line(6) - .12]; G_ = [F_[1], TL.duration];
  // A: the street
  S.skyA = sky('#4E8C8B', '#F0D9A4', { rays: [540, 900] }); S.sun = paper(300, 300, g => { g.fillStyle = '#F6C65B'; g.beginPath(); g.arc(150, 150, 150, 0, TAU); g.fill(); }, { rim: 8, shadow: 30 });
  S.cl = [0, 1, 2].map(i => cloud(i, 620, ['#F3E8CF', '#E6D6B2', '#F7EFDC'][i]));
  const signs = ['GROCERY', 'CIGARS', 'HARDWARE', 'BAKERY', 'TAILOR', 'COFFEE'];
  S.st = [1500, 2100, 2900, 4000, 5400].flatMap((z, i) => [-1, 1].map((sd, k) => ({ z: z + k * 60, sd, s: building(i * 2 + k + 1, 860 + 120 * rnd(i + k), 2050 + 420 * rnd(i * 3 + k), { sign: signs[(i * 2 + k) % 6], awn: ['#2F6A66', '#D9381E', '#C98A2E'][(i + k) % 3], haze: i * .09, res: i < 2 ? .8 : .55, cols: 3 }) })));
  S.gr = [1150, 1500, 2100, 2900, 4000, 5400].map((z, i) => ({ z: z - 20, s: strip(700, ['#8F7F68', '#9A8A70', '#A69679', '#B3A386', '#C0B192', '#CBBD9E'][i], { cobble: 1, snow: 1, haze: i * .05 }) }));
  S.run = [0, 1, 2, 3, 4, 5, 6].map(runner); S.barrel = barrel(); S.plank = [0, 1, 2].map(plank); S.wheel = wheel();
  // B, C: the tank by the harbour
  S.skyB = sky('#5F9A9B', '#F3DFB2', { rays: [800, 700] }); S.tank = tankBody(1000, 1180); S.tankOpen = tankBody(1000, 1180, { open: 1 });
  S.sea = ['#2C6A70', '#3B8085', '#24565E'].map((c, k) => paper(2600, 260, g => { g.fillStyle = c; g.beginPath(); g.moveTo(0, 260); for (let x = 0; x <= 2600; x += 10) g.lineTo(x, 26 - 18 * Math.abs(Math.sin(x * .021 + k))); g.lineTo(2600, 260); g.fill(); }, { rim: 5, res: .6, shadow: 16, light: 0 }));
  S.ship = paper(520, 420, g => { g.fillStyle = '#26262E'; g.beginPath(); g.moveTo(0, 270); g.lineTo(520, 250); g.lineTo(455, 410); g.lineTo(60, 410); g.fill(); rr(g, 30, 340, 455, 16, '#C2402A'); rr(g, 130, 190, 230, 76, '#EBDDBE'); for (let i = 0; i < 5; i++) rr(g, 148 + i * 42, 212, 24, 26, '#2C3F47'); rr(g, 190, 60, 62, 132, '#C2402A'); rr(g, 190, 60, 62, 28, '#26262E'); rr(g, 60, 40, 8, 230, '#5B3A22'); rr(g, 430, 70, 8, 190, '#5B3A22'); }, { rim: 7, shadow: 18 });
  S.puff = [0, 1, 2].map(i => paper(120, 110, g => { g.fillStyle = ['#EFE6D2', '#D8CDB8', '#C5BBA8'][i]; g.beginPath(); for (let k = 0; k < 5; k++) { const a = k * TAU / 5; g.moveTo(60 + 26 * Math.cos(a) + 30, 55 + 22 * Math.sin(a)); g.arc(60 + 26 * Math.cos(a), 55 + 22 * Math.sin(a), 30, 0, TAU); } g.fill(); }, { rim: 4, shadow: 8 }));
  S.bB = [0, 1, 2, 3].map(i => building(i + 3, 420, 620 + 120 * (i % 2), { floors: 3, cols: 3, haze: .28, res: .7 }));
  S.gB = strip(900, '#9A8A70', { cobble: 1, snow: 1 }); S.gB2 = strip(1700, '#6F6353', { snow: 1, cobble: 1 });
  S.el = paper(2600, 760, g => { rr(g, 0, 40, 2600, 70, '#24333A'); rr(g, 0, 110, 2600, 16, '#17242A'); for (let x = 90; x < 2600; x += 620) { rr(g, x, 110, 54, 650, '#24333A'); g.strokeStyle = '#24333A'; g.lineWidth = 22; g.beginPath(); g.moveTo(x + 27, 330); g.quadraticCurveTo(x + 40, 130, x + 250, 120); g.moveTo(x + 27, 330); g.quadraticCurveTo(x + 14, 130, x - 196, 120); g.stroke(); for (let y = 150; y < 740; y += 44) rivetHead(g, x + 27, y, 7); } for (let x = 20; x < 2600; x += 46) rr(g, x, 26, 22, 16, '#5B3A22'); }, { rim: 7, res: .7, shadow: 30, blur: 3 });
  S.train = paper(900, 230, g => { rr(g, 0, 30, 900, 170, '#8E2F22'); rr(g, 0, 18, 900, 26, '#E9D7B0'); for (let i = 0; i < 11; i++) rr(g, 26 + i * 79, 66, 52, 62, i % 4 ? '#F3B743' : '#2C3F47'); rr(g, 0, 152, 900, 10, '#E9D7B0'); for (const x of [90, 200, 690, 800]) { g.fillStyle = '#17171C'; g.beginPath(); g.arc(x, 200, 27, 0, TAU); g.fill(); } }, { rim: 7, shadow: 14 });
  S.gull = [0, 1, 2].map(i => paper(150, 90, g => { const u = [-30, 0, 26][i]; g.strokeStyle = '#FBF7EE'; g.lineWidth = 15; g.lineJoin = g.lineCap = 'round'; g.beginPath(); g.moveTo(12, 44 + u); g.quadraticCurveTo(48, 28 + u * .3, 75, 48); g.quadraticCurveTo(102, 28 + u * .3, 138, 44 + u); g.stroke(); g.fillStyle = '#C9BFA9'; g.beginPath(); g.ellipse(75, 50, 19, 11, 0, 0, TAU); g.fill(); }, { rim: 3, rimColor: '#7c8a88', shadow: 10 }));
  S.man = [person(0, 0, { still: 1 }), person(4, 0, { still: 1 })];
  S.date = paper(430, 470, g => { rr(g, 0, 0, 430, 470, '#FBF5E6'); rr(g, 0, 0, 430, 118, '#B3301C'); g.textAlign = 'center'; g.fillStyle = '#FFF4DC'; g.font = '82px "Rozha One"'; g.fillText('JANUARY', 215, 88, 380); g.fillStyle = '#231512'; g.font = '262px "Rozha One"'; g.fillText('15', 215, 330); g.font = '92px "Rozha One"'; g.fillStyle = '#B3301C'; g.fillText('1919', 215, 438); }, { rim: 5, shadow: 26 });
  S.ruler = paper(120, 1060, g => { rr(g, 0, 0, 120, 1060, '#F2C14E'); g.fillStyle = '#231512'; for (let i = 0; i <= 50; i++) { const y = 1050 - i * 20.8; g.fillRect(0, y, i % 10 ? 34 : 66, i % 10 ? 4 : 8); if (i % 10 === 0 && i) { g.font = '40px "Rozha One"'; g.fillText(i, 70, y + 32); } } }, { rim: 6, shadow: 20 });
  S.dig = Array.from({ length: 10 }, (_, i) => { const c = cv(104, 156), g = c.getContext('2d'); g.fillStyle = '#FBF5E6'; g.fillRect(0, 0, 104, 156); g.fillStyle = '#231512'; g.font = '140px "Rozha One"'; g.textAlign = 'center'; g.fillText(i, 52, 128); return c; });
  S.odo = paper(1000, 230, g => { rr(g, 0, 0, 1000, 230, '#8E2F22'); rr(g, 14, 14, 972, 202, '#6E1F15'); }, { rim: 8, shadow: 30 });
  // D: the plates
  S.plate = [0, 1, 2, 3, 4, 5].map(i => paper(600, 700, g => { const l = g.createLinearGradient(0, 0, 600, 700); l.addColorStop(0, '#A85F42'); l.addColorStop(1, '#6E3524'); g.fillStyle = l; g.fillRect(0, 0, 600, 700); g.fillStyle = 'rgba(30,10,4,.16)'; for (let k = 0; k < 16; k++) { g.beginPath(); g.ellipse(rnd(k + i * 7) * 600, rnd(k + 9 + i) * 700, 20 + 70 * rnd(k), 8 + 22 * rnd(k + 3), 1.4, 0, TAU); g.fill(); } g.strokeStyle = 'rgba(25,8,4,.6)'; g.lineWidth = 10; g.strokeRect(5, 5, 590, 690); }, { rim: 5, rimColor: '#D9A07A', shadow: 34, light: .3 }));
  S.riv = paper(84, 84, g => { rivetHead(g, 40, 40, 36); g.strokeStyle = 'rgba(40,12,6,.5)'; g.lineWidth = 4; g.beginPath(); g.arc(40, 40, 24, .3, 2); g.stroke(); }, { rim: 0, shadow: 14, res: 4 });
  S.hole = paper(60, 60, g => { g.fillStyle = '#170806'; g.beginPath(); g.arc(30, 30, 27, 0, TAU); g.fill(); }, { rim: 4, rimColor: '#5A2A1C', shadow: 0 });
  // E: the chase
  S.skyE = sky('#3F7C80', '#F2CE8C', { rays: [300, 1050] }); S.bE = Array.from({ length: 7 }, (_, i) => building(i + 1, 560 + 90 * (i % 2), 900 + 230 * rnd(i + 4), { sign: signs[i % 6], awn: ['#D9381E', '#2F6A66', '#C98A2E'][i % 3], floors: 3, cols: 3 }));
  S.bF = Array.from({ length: 6 }, (_, i) => building(i + 2, 480, 900 + 300 * rnd(i), { haze: .42, res: .5, floors: 4 })); S.gE = strip(700, '#8F7F68', { cobble: 1, snow: 1 });
  S.stub = paper(600, 90, g => { rr(g, 0, 20, 600, 70, '#6B6257'); for (let i = 0; i < 12; i++) rr(g, i * 50 + 3, 4 + rnd(i) * 26, 44, 80, ['#8C8274', '#756B5E', '#9C917F'][i % 3]); }, { rim: 6, shadow: 14 });
  S.lamp = paper(120, 560, g => { rr(g, 52, 70, 16, 490, '#1C2529'); rr(g, 34, 520, 52, 40, '#1C2529'); g.fillStyle = '#F6C65B'; g.beginPath(); g.moveTo(34, 20); g.lineTo(86, 20); g.lineTo(76, 84); g.lineTo(44, 84); g.fill(); rr(g, 28, 8, 64, 14, '#1C2529'); }, { rim: 5, shadow: 16 });
  S.dial = paper(520, 300, g => { g.fillStyle = '#FBF5E6'; g.beginPath(); g.arc(260, 270, 258, Math.PI, 0); g.lineTo(518, 298); g.lineTo(2, 298); g.fill(); g.lineWidth = 34; [['#2F6A66', 0, .4], ['#E6A93E', .4, .68], ['#C2351C', .68, 1]].forEach(([c, a, b]) => { g.strokeStyle = c; g.beginPath(); g.arc(260, 270, 214, Math.PI * (1 + a), Math.PI * (1 + b)); g.stroke(); }); g.fillStyle = '#231512'; g.textAlign = 'center'; g.font = '44px "Rozha One"'; [0, 10, 20, 30, 40].forEach((v, i) => { const a = Math.PI * (1 + i / 4 * .92 + .04); g.fillText(v, 260 + 158 * Math.cos(a), 276 + 158 * Math.sin(a)); }); }, { rim: 7, shadow: 30 });
  S.needle = paper(16, 190, g => { g.fillStyle = '#231512'; g.beginPath(); g.moveTo(8, 0); g.lineTo(16, 190); g.lineTo(0, 190); g.fill(); }, { rim: 3, shadow: 8 });
  // F: the lights
  S.skyF = sky('#0E1630', '#33486B'); S.bN = Array.from({ length: 5 }, (_, i) => paper(420, 700 + 260 * rnd(i + 2), (g, w, h) => { rr(g, 0, 30, w, h, '#1A2442'); rr(g, -6, 20, w + 12, 22, '#26345A'); for (let y = 90; y < h - 100; y += 130) for (let x = 46; x < w - 60; x += 118) rr(g, x, y, 58, 78, rnd(x + y + i * 5) > .9 ? '#E6A93E' : '#101833'); }, { rim: 4, rimColor: '#5D74A0', res: .6, shadow: 26 }));
  S.gN = strip(900, '#1C2645', { haze: 0 }); S.lan = paper(96, 150, g => { rr(g, 12, 24, 72, 108, '#2a1a14'); rr(g, 22, 36, 52, 84, '#FFD36B'); rr(g, 45, 36, 6, 84, '#2a1a14'); rr(g, 4, 130, 88, 16, '#2a1a14'); g.fillStyle = '#2a1a14'; g.beginPath(); g.moveTo(8, 26); g.lineTo(48, 0); g.lineTo(88, 26); g.fill(); }, { rim: 4, rimColor: '#F6D9A0', shadow: 14 });
  S.lanOff = paper(96, 150, g => { rr(g, 12, 24, 72, 108, '#141a30'); rr(g, 22, 36, 52, 84, '#25304f'); rr(g, 45, 36, 6, 84, '#141a30'); rr(g, 4, 130, 88, 16, '#141a30'); g.fillStyle = '#141a30'; g.beginPath(); g.moveTo(8, 26); g.lineTo(48, 0); g.lineTo(88, 26); g.fill(); }, { rim: 4, rimColor: '#4b5f8a', shadow: 14 });
  // G: the spoon
  S.skyG = sky('#F2C14E', '#F7DDA0', { rays: [540, 620] }); S.spoon = paper(760, 300, g => { const l = g.createLinearGradient(0, 0, 0, 300); l.addColorStop(0, '#F2EEE4'); l.addColorStop(1, '#8D9698'); g.fillStyle = l; g.beginPath(); g.ellipse(190, 160, 186, 112, 0, 0, TAU); g.fill(); g.beginPath(); g.moveTo(350, 130); g.quadraticCurveTo(560, 90, 756, 20); g.lineTo(760, 74); g.quadraticCurveTo(560, 150, 350, 190); g.fill(); g.fillStyle = '#4A1D0B'; g.beginPath(); g.ellipse(186, 146, 150, 74, 0, 0, TAU); g.fill(); g.strokeStyle = 'rgba(255,226,160,.8)'; g.lineWidth = 12; g.lineCap = 'round'; g.beginPath(); g.arc(180, 190, 130, Math.PI * 1.2, Math.PI * 1.45); g.stroke(); }, { rim: 9, shadow: 34, res: 1.2 });
  S.jar = paper(420, 520, g => { rr(g, 40, 90, 340, 430, '#6B2C12'); rr(g, 60, 0, 300, 90, '#2F6A66'); rr(g, 40, 220, 340, 190, '#FBF5E6'); g.fillStyle = '#7a1e14'; g.textAlign = 'center'; g.font = '66px "Rozha One"'; g.fillText('MOLASSES', 210, 336, 300); g.fillStyle = 'rgba(255,226,160,.4)'; g.fillRect(62, 104, 18, 400); }, { rim: 8, shadow: 34 });
}

/* A / end: the wave in the street. u 0..1 = how far it has come */
function streetScene(g, t, u, o = {}) {
  const T = twos(t), cam = new Cam({ y: -560 + 40 * u, z: 40 + 170 * u, cy: 985, f: 1060 }), GY = 0;
  cam.shake(t, 2 + 9 * u ** 2); cam.begin(g);
  g.drawImage(S.skyA, 0, 0); const wz = lerp(3150, 1080, u ** 1.35);
  put(g, S.sun, 760, 700, { ay: .5 }); S.cl.forEach((c, i) => put(g, c, [180, 900, 480][i] + t * 9, [560, 500, 330][i], { ay: .5, sc: .8 }));
  const it = [];
  S.gr.forEach((q) => it.push({ z: q.z + 30, d: () => cam.put(g, q.s, 0, GY + 0, q.z, { ay: 0, sh: .3 }) }));
  S.st.forEach((b, i) => it.push({ z: b.z, d: () => { const hit = prog(b.z - wz, -140, 700), [jx] = jig(t, i, .8); cam.put(g, b.s, b.sd * (700 + 430) + jx, GY + 30, b.z, { rot: b.sd * hit * .16, sh: .5 }); } }));
  const wh = 1650 * lerp(1, 1.1, u);
  it.push({ z: wz, d: () => cam.at(g, 0, GY + 60, wz, (g) => {
    liquidWall(g, t, 3600, wh, { layers: 5 });
    for (let i = 0; i < 9; i++) { const x = (rnd(i + 3) - .5) * 1700, k = (T * (.5 + rnd(i) * .5) + rnd(i + 8)) % 1, y = -wh * (.16 + .5 * rnd(i + 21)) - Math.sin(k * TAU) * 40; put(g, i % 3 === 0 ? S.barrel : i % 3 === 1 ? S.plank[i % 3] : S.wheel, x, y, { ay: .5, rot: Math.sin(T * 2 + i) * .7 + i, sc: 1.05 }); }
  }) });
  [[-330, 1720, 0, 1], [250, 1560, 1, -1], [-90, 1420, 2, 1], [390, 1950, 3, -1], [-470, 2150, 4, 1], [70, 2250, 5, -1], [150, 1300, 6, 1]].forEach(([x, z, k, d]) => { const zz = z - 560 * u; it.push({ z: zz, d: () => { const f = S.run[k][((Math.floor(T * 12 + k * 3) % 8) + 8) % 8]; cam.put(g, f, x + d * 260 * u, GY + 14 - Math.abs(Math.sin(T * 9 + k)) * 16, zz, { sx: d, sc: 1.12 }); } }); });
  byDepth(it); glow(g, 540, 500, 900, '255,190,90', .16); g.restore();
  flakes(g, t, 40, { a: .8 });
}

function harbour(g, t, o) { // shared by B and C so the camera can push from one to the other
  const { x, y, z, open = 0, level = 0, rail = 1 } = o, T = twos(t), cam = new Cam({ x, y, z, cy: 960 }); cam.begin(g); g.drawImage(S.skyB, 0, 0);
  S.cl.forEach((c, i) => cam.put(g, c, [-900, 700, -100][i] * 2.2 + t * 60, [-1900, -2500, -3000][i], 4600, { ay: .5, sc: 2.6 }));
  S.sea.forEach((s, i) => { cam.put(g, s, Math.sin(T * 1.1 + i * 2) * 50, -330 + i * 120, 3300 - i * 330, { ay: 0, sc: 1.5 }); if (i === 0) { cam.put(g, S.ship, -820 + t * 26, -190 + Math.sin(T * 1.6) * 12, 3050, { rot: Math.sin(T * 1.2) * .02, sc: 1.35 }); for (let k = 0; k < 6; k++) { const q = ((T * .33 + k / 6) % 1); cam.put(g, S.puff[k % 3], -850 + t * 26 - q * 420, -710 - q * 330, 3040, { sc: .7 + q * 1.5, a: 1 - q, ay: .5, rot: q * 2 }); } } });
  S.bB.forEach((b, i) => cam.put(g, b, [-1250, -860, 1010, 1420][i], 0, 2300 + i * 40, { sc: 1.35 }));
  cam.put(g, S.gB, 0, -20, 2150, { ay: 0 });
  for (let i = 0; i < 5; i++) { const k = i * 1.7, q = cam.p(-700 + ((t * 120 + i * 370) % 1900), -1500 - i * 130 + Math.sin(T * 2 + k) * 40, 2000); put(g, S.gull[[0, 1, 2, 1][Math.floor(T * 7 + i) % 4]], q.x, q.y, { sc: q.s * 1.1, ay: .5 }); }
  const q = cam.p(120, 40, 1900);
  if (!open) put(g, S.tank, q.x, q.y, { sc: q.s * 1.5, sh: .55 });
  else { // cut-away: the liquid inside
    put(g, S.tankOpen, q.x, q.y, { sc: q.s * 1.5, sh: .55 }); g.save(); g.translate(q.x, q.y); g.scale(q.s * 1.5, q.s * 1.5); g.translate(-500, -1180);
    const clip = new Path2D(); clip.moveTo(78, 208); clip.quadraticCurveTo(500, 254, 922, 208); clip.lineTo(922, 1080); clip.quadraticCurveTo(500, 1138, 78, 1080); clip.closePath(); g.clip(clip);
    [0, 1, 2, 3].forEach(i => { const p = new Path2D(), top = lerp(1180, 300, level) + i * 46; p.moveTo(60, 1200); for (let X = 60; X <= 940; X += 20) p.lineTo(X, top + 16 * Math.sin(X * .012 + T * (2 + i * .5) + i * 2)); p.lineTo(940, 1200); p.closePath(); cut(g, p, LIQ[3 - i] || LIQ[0], { dy: -12, dx: 0, sh: .5, rim: i ? 0 : 4, rimColor: '#F0C98A' }); });
    for (let i = 0; i < 9; i++) { const k = (T * .35 + rnd(i)) % 1, by = lerp(1100, lerp(1180, 330, level), k); g.fillStyle = 'rgba(240,170,70,.35)'; g.beginPath(); g.arc(140 + rnd(i + 5) * 720, by, 6 + 13 * rnd(i + 2), 0, TAU); g.fill(); }
    const pour = 1 - prog(level, .9, 1); if (pour > 0) { const p = new Path2D(), w = 46 * pour; bot = lerp(1180, 300, level) + 26; p.moveTo(500 - w, 150); for (let Y = 150; Y < bot; Y += 15) p.lineTo(500 - w + 7 * Math.sin(Y * .02 + T * 9), Y); p.quadraticCurveTo(500, bot + 60, 500 + w, bot); for (let Y = bot; Y > 150; Y -= 15) p.lineTo(500 + w + 7 * Math.sin(Y * .02 + T * 9 + 1), Y); p.closePath(); cut(g, p, LIQ[4], { sh: .3 }); }
    g.restore();
  }
  cam.put(g, S.man[0], -700, 74, 1800); cam.put(g, S.man[1], -590, 80, 1790, { sx: -1 });
  if (o.ruler > 0) { const r = cam.p(-770 + 60, 40, 1880); g.save(); g.beginPath(); g.rect(-200, r.y - 1160 * r.s * 1.52 * o.ruler - 10, 1500, 2600); g.clip(); put(g, S.ruler, r.x + 30, r.y, { sc: r.s * 1.5 }); g.restore(); }
  cam.put(g, S.gB2, 0, 150, 1500, { ay: 0 });
  if (rail) { cam.put(g, S.train, -1500 + (t - B[0]) * 620, -395, 980); cam.put(g, S.el, 200, 330, 960, {}); }
  g.restore(); return cam;
}

function draw(g, t) {
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; const T = twos(t);
  if (t < A[1]) {
    const u = prog(t, 0, A[1]); streetScene(g, t, u);
    board(g, '25-FT WAVE', 540, 330, t, { size: 205, maxW: 900, out: A[1] - .75, seed: 2 }); board(g, 'OF MOLASSES', 540, 500, t, { size: 150, maxW: 820, fill: '#FFC23C', side: '#5a1a08', out: A[1] - .7, seed: 3 });
    flood(g, t, prog(t, A[1] - .5, A[1]));
  } else if (t < B[1]) {
    const u = prog(t, B[0], B[1]), e = inOut(prog(t, B[0], word(1, 'fifty') + .2)); harbour(g, t, { x: lerp(-420, 0, e), y: lerp(-420, -900, e) - 40 * u, z: lerp(-240, 120, e) + 60 * u, ruler: outCubic(prog(t, word(1, 'fifty') - .1, word(1, 'fifty') + .75)) });
    const d0 = word(1, 'january') - .05, dq = prog(T, d0, d0 + .3), out = inCubic(prog(t, word(1, 'fifty') - .3, word(1, 'fifty') + .1));
    if (dq > 0) { const [jx, jy, jr] = jig(t, 5, 1.4); put(g, S.date, 300 + jx, lerp(-300, 480, outBack(dq)) + jy - out * 1000, { ay: .5, rot: -.07 + (1 - dq) * .5 + jr, sc: 1.05 }); }
    board(g, '50 FT TALL', 540, 380, t, { size: 200, maxW: 900, at: word(1, 'fifty') - .05, seed: 4 });
    lift(g, t, prog(t, B[0], B[0] + .95)); flakes(g, t, 34);
  } else if (t < C[1]) {
    const u = prog(t, C[0], C[1]), e = inOut(prog(t, C[0], C[0] + .9)), s0 = word(2, 'two') - .1, lv = inOut(prog(t, C[0] + .2, word(2, 'gallons') + .3));
    harbour(g, t, { x: lerp(0, 120, e), y: lerp(-940, -960, e) - 60 * u, z: lerp(180, 700, e) + 90 * u, open: t > C[0] + .12, level: lv * .97, rail: e < .5, ruler: 0 });
    const f = prog(t, C[0], C[0] + .22); if (f < 1) { g.fillStyle = `rgba(255,244,215,${.8 * (1 - f)})`; g.fillRect(0, 0, W, H); }
    const q = clamp((T - C[0] - .25) / .3); if (q > 0) { const e2 = outBack(q); g.save(); g.translate(540, lerp(-200, 420, e2)); g.rotate(-.015); put(g, S.odo, 0, 0, { ay: .5 });
      const val = 2300000 * outCubic(prog(t, s0, word(2, 'gallons') + .1)); let x = -472; for (let i = 6; i >= 0; i--) { const p10 = 10 ** i, raw = val / p10, dv = i === 0 ? raw % 10 : (Math.floor(raw) % 10) + clamp(((raw % 1) - .99) * 100); g.save(); g.beginPath(); g.rect(x, -78, 116, 156); g.clip(); const d = Math.floor(dv), fr = dv - d; g.drawImage(S.dig[d], x + 6, -78 - fr * 156); g.drawImage(S.dig[(d + 1) % 10], x + 6, 78 - fr * 156); g.fillStyle = 'rgba(40,10,5,.16)'; g.fillRect(x, -78, 116, 26); g.fillRect(x, 52, 116, 26); g.restore(); x += 116; if (i === 6 || i === 3) { g.fillStyle = '#FFC23C'; g.font = '120px "Rozha One"'; g.fillText(',', x + 6, 58); x += 44; } } g.restore(); }
    board(g, 'GALLONS', 540, 640, t, { size: 165, maxW: 760, fill: '#FFC23C', side: '#5a1a08', at: word(2, 'gallons') - .05, seed: 5 });
  } else if (t < D[1]) {
    const tb = word(3, 'burst') + .06, r0 = word(3, 'rivets') - .02, u = prog(t, D[0], tb), bl = t - tb, cam = new Cam(); cam.shake(t, bl < 0 ? 1 + 13 * u ** 3 : 34 * Math.exp(-bl * 3)); cam.begin(g);
    const z = lerp(1, 1.16, u); g.save(); g.translate(540, 900); g.scale(z, z); g.translate(-540, -900);
    rr(g, -200, -200, W + 400, H + 400, '#1d0906');
    const PL = [[270, 330], [820, 330], [270, 1000], [820, 1000], [270, 1670], [820, 1670]], gap = bl < 0 ? 10 + 26 * u ** 4 : 0;
    if (bl < 0) glow(g, 545, 900, 700, '230,130,30', .25 + .5 * u ** 2);
    if (bl > 0) { // blast of liquid behind the flying plates
      const R = outCubic(clamp(twos(bl) / .9)) * 1500 + 120; [[1.25, 2], [1, 3], [.74, 4], [.5, 2], [.3, 1]].forEach(([k, c], i) => splat(g, 545, 900, R * k, i * 17 + 3, LIQ[c], { rim: i ? 0 : 8, rimColor: '#F0C98A', sh: .5, dx: 0, dy: 16, n: 24 - i * 2 }));
    }
    PL.forEach(([x, y], i) => { const dx = Math.sign(x - 545), dy = Math.sign(y - 1000) || (i % 2 ? .25 : -.25), k = Math.max(0, bl), a = bl > 0 ? clamp(1.6 - bl * 1.5) : 1; const [, , jr] = jig(t, i, bl < 0 ? .3 + u * 1.6 : 0); put(g, S.plate[i], x + dx * (gap + k * 1500), y + dy * (gap * .7 + k * 1300) + k * k * 500, { ay: .5, rot: jr + dx * k * (1.1 + rnd(i)), sc: 1 + k * 1.9, a }); });
    if (bl < 0) for (let i = 0; i < 7; i++) { const s0 = D[0] + .3 + i * .3, p = prog(t, s0, tb); if (p <= 0) continue; const vx = i % 3 !== 1, x = vx ? 545 + (rnd(i) - .5) * 8 : 80 + rnd(i + 4) * 860, y = vx ? 330 + rnd(i + 2) * 1100 : (i % 2 ? 665 : 1335), L = 90 + 620 * p * rnd(i + 7) + 60, w = 11 + 15 * p, q = new Path2D(); q.moveTo(x - w, y); q.bezierCurveTo(x - w, y + L * .6, x - w * 1.5, y + L * .8, x - w * 1.5, y + L); q.arc(x, y + L, w * 1.5, Math.PI, 0, true); q.bezierCurveTo(x + w * 1.5, y + L * .8, x + w, y + L * .6, x + w, y); q.closePath(); cut(g, q, LIQ[i % 2 ? 3 : 2], { sh: .4 }); g.fillStyle = 'rgba(255,226,160,.6)'; g.beginPath(); g.ellipse(x - w * .5, y + L - 6, 4, 12, 0, 0, TAU); g.fill(); }
    const pops = [r0, word(3, 'shot') - .05, word(3, 'shot') + .16, word(3, 'out'), word(3, 'out') + .22, word(3, 'and'), word(3, 'and') + .16, word(3, 'tank'), word(3, 'tank') + .12]; let n = 0; const order = [9, 21, 4, 26, 14, 30, 1, 18, 11];
    if (bl < .02) { const R = []; for (let i = 0; i < 15; i++) { R.push([507, 60 + i * 128], [583, 60 + i * 128]); } for (let i = 0; i < 6; i++) { R.push([60 + i * 80, 630], [640 + i * 80, 630], [60 + i * 80, 1370], [640 + i * 80, 1370]); }
      const fly = []; R.forEach(([x, y], i) => { const o = order.indexOf(i), p = o >= 0 ? t - pops[o] : -1; if (p <= 0) put(g, S.riv, x, y, { ay: .5, sc: .74, rot: o >= 0 && p > -.35 ? Math.sin(t * 70) * .12 : 0 }); else { put(g, S.hole, x, y, { ay: .5 }); if (p < .75) fly.push([x, y, p, o]); } });
      fly.forEach(([x, y, p, o]) => { const a = [2.6, .5, 3.6, 5.7, 1.9, 4.2, .1, 3.1, 5.1][o], k = twos(p); glow(g, x, y, 190 * (1 - p), '255,200,110', 1 - p * 2.2); put(g, S.riv, x + Math.cos(a) * 2300 * k, y + Math.sin(a) * 1900 * k + 1500 * k * k, { ay: .5, sc: .8 + k * 13, rot: k * 14 }); }); }
    g.restore(); g.restore();
    if (bl > 0 && bl < .16) { g.fillStyle = `rgba(255,236,190,${.95 * (1 - bl / .16)})`; g.fillRect(0, 0, W, H); }
    if (bl < 0) board(g, '12:30 PM', 540, 400, t, { size: 190, maxW: 800, at: D[0] + .3, seed: 6, out: r0 - .2 }); else board(g, 'BOOM', 540, 760, t, { size: 380, maxW: 980, fill: '#FFC23C', side: '#5a1a08', at: tb - .1, stagger: .02, seed: 7, out: D[1] - .3 });
    flood(g, t, prog(t, D[1] - .42, D[1]));
  } else if (t < E_[1]) chase(g, t);
  else if (t < F_[1]) {
    const u = prog(t, F_[0], F_[1]), cam = new Cam({ y: -760, z: 40 + 130 * u, cy: 555 }); cam.begin(g); g.drawImage(S.skyF, 0, 0);
    S.bN.forEach((b, i) => cam.put(g, b, [-900, -480, 0, 500, 930][i], 0, 2300 - (i % 2) * 120, { sc: 1.9 })); cam.put(g, S.gN, 0, -10, 2000, { ay: 0 });
    [[1850, LIQ[1]], [1450, LIQ[0]]].forEach(([z, c], k) => cam.at(g, 0, 60, z, g => { const p = new Path2D(); p.moveTo(-1500, 2400); for (let x = -1500; x <= 1500; x += 30) p.lineTo(x, 60 * k + 14 * Math.sin(x * .004 + t * .5 + k)); p.lineTo(1500, 2400); p.closePath(); cut(g, p, c, { sh: .4, dy: -10, rim: 3, rimColor: '#8A5A2E' }); }));
    const n0 = F_[0] + .15; for (let r = 0; r < 3; r++) for (let i = 0; i < 7; i++) { const k = r * 7 + i, on = prog(t, n0 + k * .075, n0 + k * .075 + .25), z = 1800 - r * 230, x = (i - 3) * (195 - r * 8) + (r % 2 ? 30 : 0), y = 90 + r * 62 + Math.sin(T * 1.3 + k) * 5, q = cam.p(x, y, z); if (on > 0) { const fl = .85 + .15 * Math.sin(Math.floor(t * 10) * 2.3 + k); g.save(); g.globalAlpha = .34 * on; g.globalCompositeOperation = 'lighter'; g.fillStyle = '#D9791E'; g.beginPath(); g.ellipse(q.x, q.y + 26 * q.s, 60 * q.s, 13 * q.s, 0, 0, TAU); g.fill(); g.restore(); put(g, S.lan, q.x, q.y, { sc: q.s }); glow(g, q.x, q.y - 72 * q.s, 150 * q.s, '255,170,70', .62 * on * fl); } else put(g, S.lanOff, q.x, q.y, { sc: q.s }); }
    g.restore(); flakes(g, t, 60, { speed: 55, color: '#DCE6F7', a: .8 }); const m = word(5, 'about') - .08;
    board(g, '21', 540, 430, t, { size: 380, maxW: 700, at: F_[0] + .15, seed: 8, fill: '#FFE9B8', side: '#7a3a10', out: m - .15 }); board(g, 'LIVES LOST', 540, 700, t, { size: 130, maxW: 760, at: F_[0] + .5, seed: 9, side: '#22345c', out: m - .15 });
    board(g, '150', 540, 430, t, { size: 340, maxW: 800, at: m, seed: 10, side: '#22345c' }); board(g, 'HURT', 540, 700, t, { size: 150, maxW: 700, at: m + .3, seed: 11, side: '#22345c' });
    const a = Math.max(1 - prog(t, F_[0], F_[0] + .35), 0); if (a) { g.fillStyle = `rgba(12,8,20,${a})`; g.fillRect(0, 0, W, H); }
  } else {
    const tw = word(6, 'that') - .1, w = prog(t, tw, tw + .42);
    if (w < 1) spoon(g, t, w);
    if (w > 0) { g.save(); g.translate(0, (1 - inOut(w)) * H); if (w < 1) { g.beginPath(); g.rect(0, 0, W, H); g.clip(); } const left = TL.duration - t; streetScene(g, -left, 0); board(g, '25-FT WAVE', 540, 330, t, { size: 205, maxW: 900, at: word(6, 'it') - .1, seed: 2 }); board(g, 'OF MOLASSES', 540, 500, t, { size: 150, maxW: 820, fill: '#FFC23C', side: '#5a1a08', at: word(6, 'wasn') - .1, seed: 3 }); g.restore(); }
  }
  vignette(g, .85); captions(g, CAP, t);
}

function spoon(g, t, w) {
  const u = prog(t, G_[0], word(6, 'that')), T = twos(t); g.save(); g.translate(0, -inOut(w) * H); g.drawImage(S.skyG, 0, 0); g.translate(540, 900); g.scale(1 + .09 * u, 1 + .09 * u); g.translate(-540, -900);
  put(g, S.jar, 800, 1560, { sc: 1.15, rot: .03 }); rr(g, -100, 1540, 1300, 700, '#8E2F22'); g.fillStyle = tex('#8E2F22'); g.fillRect(-100, 1540, 1300, 700); g.fillStyle = RIM; g.fillRect(-100, 1532, 1300, 9);
  const x = 360, y0 = 930, L = 60 + 430 * inCubic(clamp(u * 1.05)) + 120 * u, r = 48, q = new Path2D(); q.moveTo(x - 60, y0 - 70); q.bezierCurveTo(x - 20, y0, x - 13, y0 + L * .4, x - 15, y0 + L * .62); q.bezierCurveTo(x - 17, y0 + L * .8, x - r, y0 + L * .86, x - r, y0 + L); q.arc(x, y0 + L, r, Math.PI, 0, true); q.bezierCurveTo(x + r, y0 + L * .86, x + 17, y0 + L * .8, x + 15, y0 + L * .62); q.bezierCurveTo(x + 13, y0 + L * .4, x + 20, y0, x + 60, y0 - 70); q.closePath();
  const [jx, jy, jr] = jig(t, 3, 1); put(g, S.spoon, 540 + jx, 960 + jy, { ay: .8, rot: .02 + jr }); cut(g, q, '#4A1D0B', { sh: .3 });
  g.strokeStyle = 'rgba(255,226,160,.85)'; g.lineWidth = 10; g.lineCap = 'round'; g.beginPath(); g.arc(x, y0 + L, 30, Math.PI * .85, Math.PI * 1.25); g.stroke();
  board(g, 'SO', 330, 380, t, { size: 220, at: word(6, 'being') - .1, seed: 12 }); board(g, 'SLOW', 620, 580, t, { size: 260, maxW: 800, at: word(6, 'slow') - .12, stagger: .13, seed: 13 }); g.restore();
}

function chase(g, t) {
  const T = twos(t), t0 = E_[0], u = t - t0, dur = E_[1] - t0, front = -700 + 900 * u, cam = new Cam({ x: front + 90 + 110 * Math.sin(u * .8), y: -640, z: 0, cy: 1010, f: 1000 }), zz = inOut(prog(t, word(4, 'knocked') - .15, word(4, 'knocked') + .55)); cam.f = 1000 + 330 * zz; cam.x += 150 * zz; cam.y -= 110 * zz; cam.shake(t, 5 + 4 * zz); cam.roll += .012 * Math.sin(u * 1.5); cam.begin(g);
  g.drawImage(S.skyE, 0, 0); S.cl.forEach((c, i) => put(g, c, ((i * 520 - u * 40) % 1500 + 1500) % 1500 - 200, 420 + i * 130, { ay: .5 }));
  const it = [], bw = 780, i0 = Math.floor((front - 1700) / bw), i1 = i0 + 7; for (let i = Math.floor((front * 1 - 3000) / 640); i < Math.floor((front + 3000) / 640); i++) it.push({ z: 2300, d: () => cam.put(g, S.bF[((i % 6) + 6) % 6], i * 640, 40, 2300, { sc: 1.25 }) });
  it.push({ z: 2200, d: () => cam.put(g, S.gE, Math.round(front / 1200) * 1200, 0, 2150, { ay: 0 }) }); it.push({ z: 1450, d: () => cam.put(g, S.gE, Math.round(front / 1500) * 1500, 0, 1350, { ay: 0 }) });
  for (let i = i0; i <= i1; i++) { const x0 = i * bw + 200, hit = Math.max(0, (front + 60 - x0 + 300) / 900); // seconds since the wave reached this house
    if (hit > 0) it.push({ z: 1301, d: () => { cam.put(g, S.stub, x0, 40, 1301); for (let j = 0; j < 5; j++) { const v = hit, r = rnd(i * 5 + j); if (v < 1.1) cam.put(g, S.plank[j % 3], x0 + 300 + v * (500 + 700 * r), -60 - v * (900 + 700 * rnd(j + i)) + 1300 * v * v, 1290, { ay: .5, rot: v * (4 + 5 * r) * (j % 2 ? 1 : -1) }); } } });
    it.push({ z: 1300, d: () => { const k = Math.min(hit, 2.4), q = outCubic(clamp(hit / .8)), [jx, , jr] = jig(t, i, hit > 0 ? 3 : .5); cam.put(g, S.bE[((i % 7) + 7) % 7], x0 + Math.min(k, 1.1) * 760 + Math.max(0, k - 1.1) * 200 + jx, 30 - 210 * q + 60 * Math.sin(T * 3 + i) * q + 260 * clamp(hit - 1.2), 1300, { rot: .3 * q + .1 * Math.sin(T * 2.2 + i) * q + .18 * clamp(hit - .9) + jr, sh: .5 }); } }); }
  const wave = (sc, k0, z, dz) => it.push({ z, d: () => cam.at(g, front + dz, 70, z, g => sideWave(g, t, sc, k0)) }); wave(1, 0, 1270, -40);
  for (let i = 0; i < 4; i++) it.push({ z: 1150 - i * 14, d: () => { const gx = front + 330 + i * 150 + 60 * Math.sin(u * 1.4 + i), f = S.run[i][Math.floor(T * 14 + i * 3) % 8]; cam.put(g, f, gx, 60 + i * 10 - Math.abs(Math.sin(T * 10 + i)) * 20, 1150 - i * 14); } });
  wave(.62, 2, 1080, -260);
  for (let i = i0; i <= i1; i++) it.push({ z: 900, d: () => { const x0 = i * bw * 1.1, h = clamp((front - 120 - x0) / 260); cam.put(g, S.lamp, x0 + h * 200, 150, 900, { rot: h * 1.35, sc: 1.55 }); } });
  it.push({ z: 740, d: () => cam.put(g, S.gB2, Math.round(front / 1500) * 1500, 190, 740, { ay: 0 }) }); byDepth(it); g.restore();
  // speed streaks + dial
  g.save(); g.strokeStyle = 'rgba(255,244,215,.35)'; g.lineCap = 'round'; for (let i = 0; i < 9; i++) { const k = (T * 2.2 + rnd(i)) % 1; g.lineWidth = 3 + 4 * rnd(i + 3); g.beginPath(); const y = 700 + rnd(i + 11) * 620, x = lerp(W + 300, -400, k); g.moveTo(x, y); g.lineTo(x + 180 + 160 * rnd(i), y); g.stroke(); } g.restore();
  const a = word(4, 'thirty') - .75, q = clamp((T - a) / .3), off = word(4, 'knocked') - .25, z = inCubic(prog(t, off, off + .25)); if (q > 0 && z < 1) { g.save(); g.translate(540, lerp(-300, 600, outBack(q)) - z * 900); put(g, S.dial, 0, 20, {}); const v = 35 * outBack(prog(t, a + .25, word(4, 'thirty') + .25)) + Math.sin(t * 40) * .5; put(g, S.needle, 0, -8, { rot: -Math.PI / 2 + Math.PI * (.04 + v / 40 * .92) }); g.fillStyle = '#231512'; g.beginPath(); g.arc(0, -8, 24, 0, TAU); g.fill(); g.restore(); }
  board(g, '35 MPH', 540, 760, t, { size: 210, maxW: 820, at: word(4, 'thirty') - .1, seed: 14, out: off, fill: '#FFC23C', side: '#5a1a08' });
  board(g, 'OFF THEIR', 540, 380, t, { size: 170, maxW: 800, at: word(4, 'off') - .1, seed: 15 }); board(g, 'FOUNDATIONS', 540, 560, t, { size: 170, maxW: 920, at: word(4, 'foundations') - .1, seed: 16, fill: '#FFC23C', side: '#5a1a08' });
  lift(g, t, prog(t, t0, t0 + .8));
  const c = prog(t, E_[1] - .3, E_[1]); if (c > 0) { g.fillStyle = `rgba(12,8,20,${c})`; g.fillRect(0, 0, W, H); }
}
function sideWave(g, t, sc, k0) { // the front of the flood from the side, curling to the right
  const T = twos(t), h = 1250 * sc; for (let i = 0; i < 4; i++) {
    const s = 1 - i * .19, H_ = h * s, w = (a, b) => a * Math.sin(T * 5 + b + i * 1.7), ox = -i * 150 * sc, p = new Path2D(); p.moveTo(ox + 170 * s * sc, 30);
    p.bezierCurveTo(ox - 60 * sc, -H_ * .12, ox - 260 * sc, -H_ * .38 + w(8, 0), ox - 130 * sc, -H_ * .62 + w(8, 1)); p.bezierCurveTo(ox - 70 * sc, -H_ * .72, ox + 40 * sc, -H_ * .72, ox + 100 * sc, -H_ * .58 + w(12, 2));
    // fingers on the lip
    for (let k = 0; k < 4; k++) { const a = [100, 168, 214, 226][k] * sc + ox, b = -H_ * [.58, .63, .71, .81][k], L = (74 + 40 * Math.sin(T * 6 + k * 2 + i)) * sc; p.quadraticCurveTo(a + 6, b + L, a + 34 * sc, b + L * .72); p.quadraticCurveTo(a + 50 * sc, b + L * .2, a + 46 * sc, b - 18 * sc); }
    p.bezierCurveTo(ox + 250 * sc, -H_ * .95 + w(8, 3), ox + 30 * sc, -H_ * 1.04 + w(10, 1), ox - 260 * sc, -H_ * .96 + w(12, 0)); for (let k = 1; k <= 7; k++) { const x = ox - 260 * sc - k * 330 * sc; p.quadraticCurveTo(x + 165 * sc, -H_ * (.96 - k * .045) - 60 * sc + w(16, k), x, -H_ * (.94 - k * .05) + w(16, k * 2)); } p.lineTo(-3600, 30); p.closePath();
    cut(g, p, LIQ[Math.min(4, i + (k0 ? 1 : 0))], { rim: i ? 0 : 8, rimColor: '#F0C98A', sh: .5, dx: 10, dy: -10 });
    g.strokeStyle = 'rgba(255,226,160,.7)'; g.lineWidth = 11 * sc; g.lineCap = 'round'; g.beginPath(); g.moveTo(ox + 170 * sc, -H_ * .9 + w(8, 3)); g.quadraticCurveTo(ox + 40 * sc, -H_ * .985 + w(9, 1), ox - 170 * sc, -H_ * .93 + w(10, 0)); g.moveTo(ox - 420 * sc, -H_ * .9 + w(14, 1)); g.lineTo(ox - 560 * sc, -H_ * .88 + w(14, 1)); g.stroke();
  }
}
