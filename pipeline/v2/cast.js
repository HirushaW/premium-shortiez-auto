/* People with real proportions and faces that act, and the sets built around them. Loaded after actors.js; every name here is a moving actor (LIVE).
   figure(o) draws one adult, about 7 heads tall: feet at (0, 0), head top at y = -905, one drawing unit = 1/900 of the height. */
const SKIN = { base: '#D99B73', lit: '#EDB98F', dark: '#A8643F', line: '#5A2A1C' };
const grad = (g, x0, y0, x1, y1, ...c) => { const q = g.createLinearGradient(x0, y0, x1, y1); c.forEach((k, i) => q.addColorStop(i / (c.length - 1), k)); return q; };
const trace = (g, pts) => { g.beginPath(); pts.forEach((p, i) => i ? (p.length === 2 ? g.lineTo(...p) : p.length === 4 ? g.quadraticCurveTo(...p) : g.bezierCurveTo(...p)) : g.moveTo(...p)); };
const stroke = (g, pts, w, c) => { trace(g, pts); g.lineCap = g.lineJoin = 'round'; g.lineWidth = w; g.strokeStyle = c; g.stroke(); };
function limb(g, pts, widths, fill, shade) { // a tapered arm or leg through its joints, darker along one side
  const n = pts.map((p, i) => { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)], d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [-(b[1] - a[1]) / d, (b[0] - a[0]) / d]; });
  const side = (s, f = 1) => pts.map((p, i) => [p[0] + n[i][0] * widths[i] * s * f, p[1] + n[i][1] * widths[i] * s * f]);
  const form = q => { g.beginPath(); g.moveTo(...q[0]); for (let i = 1; i < q.length; i++) { const p = q[i - 1], c = q[i]; if (i < q.length - 1) g.quadraticCurveTo(...c, (c[0] + q[i + 1][0]) / 2, (c[1] + q[i + 1][1]) / 2); else g.lineTo(...c); } };
  for (const [k, c] of [[1, fill], [-1, shade]]) { const A = side(k === 1 ? 1 : -.25), B = side(k === 1 ? -1 : -1).reverse(); g.fillStyle = c; form(A); B.forEach((p, i) => { if (!i) g.lineTo(...p); else if (i < B.length - 1) g.quadraticCurveTo(...p, (p[0] + B[i + 1][0]) / 2, (p[1] + B[i + 1][1]) / 2); else g.lineTo(...p); }); g.closePath(); g.fill(); }
  pts.forEach((p, i) => { if (i && i < pts.length - 1) return; disc(g, ...p, widths[i], fill); });
}
function hand(g, x, y, a, open) { // the wrist is at x, y and the fingers point along angle a
  g.save(); g.translate(x, y); g.rotate(a); g.lineCap = 'round';
  if (open) for (const [r, l, w] of [[-.42, 58, 14], [-.14, 67, 15], [.13, 64, 15], [.4, 52, 13]]) { const e = [22 + l * Math.cos(r), l * Math.sin(r) * .95], b = [24, 24 * Math.sin(r)]; stroke(g, [b, e], w + 3, SKIN.dark); stroke(g, [b, e], w, SKIN.lit); }
  if (open) { stroke(g, [[12, 13], [30, 38], [46, 46]], 17, SKIN.dark); stroke(g, [[12, 12], [30, 36], [46, 44]], 14, SKIN.lit); }
  g.fillStyle = grad(g, 0, -24, 0, 26, SKIN.lit, SKIN.base); g.beginPath(); g.roundRect(-6, -21, open ? 48 : 56, 43, 17); g.fill();
  if (!open) { for (let i = 0; i < 3; i++) stroke(g, [[26, -10 + i * 11], [47, -10 + i * 11]], 3.5, SKIN.dark); stroke(g, [[12, -14], [32, -21], [42, -14]], 12, SKIN.lit); } else stroke(g, [[8, 7], [20, 13], [31, 11]], 3, SKIN.dark);
  g.restore();
}
/* mood: calm, startled, strain, fear, relief. look = [x, y] of the eyes, -1..1 */
function face(g, mood, look = [0, 0], blink = 0) {
  const F = { calm: [0, 0, 1, 'flat'], startled: [-13, 5, 1.32, 'oh'], strain: [11, -10, .5, 'teeth'], fear: [-10, 13, 1.3, 'cry'], relief: [-4, 5, .82, 'smile'] }[mood]; if (!F) throw new Error('unknown face ' + mood); const [lift, slant, wide, mouth] = F, hair = '#3B2018', open = mouth === 'cry' ? 12 : mouth === 'oh' ? 7 : 0;
  // hair behind, ears, neck
  blob(g, [[-74, -96], [-30, -140], [38, -138], [76, -92], [78, -20], [60, 30], [-58, 32], [-78, -18]], '#2A1510');
  g.fillStyle = grad(g, 0, 10, 0, 92, SKIN.dark, SKIN.base); g.beginPath(); g.moveTo(-31, 20); g.lineTo(31, 20); g.quadraticCurveTo(32, 66, 52, 92); g.lineTo(-52, 92); g.quadraticCurveTo(-32, 66, -31, 20); g.fill();
  for (const s of [-1, 1]) { g.fillStyle = s < 0 ? SKIN.base : SKIN.dark; g.beginPath(); g.ellipse(s * 60, -34, 12, 20, s * .15, 0, TAU); g.fill(); stroke(g, [[s * 60, -45], [s * 66, -36, s * 60, -26]], 3, SKIN.line); }
  // head
  const head = [[-59, -72], [-62, -20, -52, 8], [-40, 38 + open, -15, 48 + open], [0, 53 + open, 15, 48 + open], [40, 38 + open, 52, 8], [62, -20, 59, -72], [48, -122, 0, -124], [-48, -122, -59, -72]];
  g.save(); trace(g, head); g.fillStyle = grad(g, -60, -90, 62, 40, SKIN.lit, SKIN.base, '#C07E55'); g.fill(); g.clip();
  g.fillStyle = 'rgba(120,52,28,.3)'; trace(g, [[30, -120], [40, -40, 26, 0], [18, 30, 6, 60], [80, 60], [80, -120]]); g.fill();
  for (const s of [-1, 1]) { g.fillStyle = `rgba(206,82,52,${mood === 'strain' ? .5 : .24})`; g.beginPath(); g.ellipse(s * 36, 0, 17, 12, 0, 0, TAU); g.fill(); g.fillStyle = 'rgba(110,48,26,.28)'; g.beginPath(); g.ellipse(s * 27, -36, 20, 14, 0, 0, TAU); g.fill(); }
  g.restore();
  // eyes
  for (const s of [-1, 1]) { const x = s * 26, y = -34, h = 9.6 * wide * (1 - .92 * blink); g.save(); g.beginPath(); g.moveTo(x - 17, y + 1); g.quadraticCurveTo(x, y - h * 1.7, x + 17, y); g.quadraticCurveTo(x, y + h * 1.4, x - 17, y + 1); g.fillStyle = '#FFF9EE'; g.fill(); g.save(); g.clip(); const ex = x + look[0] * 6, ey = y + look[1] * 4; disc(g, ex, ey, 8.8, '#4B3320'); disc(g, ex, ey, 4.6, '#140A08'); disc(g, ex - 3, ey - 3.4, 2.6, '#FFFFFF'); g.fillStyle = 'rgba(60,20,10,.25)'; g.fillRect(x - 20, y - 24, 40, 24 - h * .5); g.restore(); stroke(g, [[x - 18, y + 1], [x, y - h * 1.8, x + 18, y - 1]], 5, '#2A1510'); if (mood === 'fear' || mood === 'strain') stroke(g, [[x - 12, y + 14], [x, y + 18, x + 12, y + 13]], 2.6, 'rgba(120,52,28,.7)'); g.restore();
    g.fillStyle = '#2F1710'; const by = -57 + lift; trace(g, [[s * 9, by - slant * .55 + 4], [s * 28, by - 11 + slant * .1, s * 48, by + slant * .75], [s * 28, by - 2 + slant * .1, s * 10, by - slant * .55 + 11]]); g.fill(); }
  if (mood === 'strain' || mood === 'fear') for (const y of [-74, -83]) stroke(g, [[-16, y], [0, y - 4, 16, y]], 2.8, 'rgba(120,52,28,.6)'); if (mood === 'strain') for (const s of [-1, 1]) stroke(g, [[s * 5, -52], [s * 6, -42]], 3, SKIN.line);
  // nose
  g.fillStyle = 'rgba(150,76,44,.42)'; trace(g, [[3, -34], [13, -12], [16, -4, 7, 0], [-8, 0], [2, -8, 3, -34]]); g.fill(); stroke(g, [[-10, -2], [-5, 3, 0, 0], [5, 3, 10, -2]], 3, SKIN.dark);
  // mouth
  if (mouth === 'flat') { stroke(g, [[-16, 21], [0, 24, 17, 20]], 5, '#8E3B2C'); stroke(g, [[-7, 32], [0, 34, 8, 32]], 3, 'rgba(120,52,28,.5)'); }
  if (mouth === 'smile') { trace(g, [[-23, 15], [0, 24, 24, 13], [16, 38, 0, 38], [-17, 37, -23, 15]]); g.fillStyle = '#6A1E1B'; g.fill(); trace(g, [[-19, 18], [0, 26, 20, 16], [14, 27, 0, 28], [-13, 28, -19, 18]]); g.fillStyle = '#FFF9EE'; g.fill(); for (const s of [-1, 1]) stroke(g, [[s * 27, 2], [s * 33, 10, s * 28, 19]], 3, 'rgba(120,52,28,.6)'); }
  if (mouth === 'teeth') { trace(g, [[-25, 13], [0, 8, 25, 13], [29, 24, 22, 31], [0, 36, -22, 31], [-29, 24, -25, 13]]); g.fillStyle = '#6A1E1B'; g.fill(); trace(g, [[-21, 15], [0, 11, 21, 15], [24, 23, 19, 28], [0, 32, -19, 28], [-24, 23, -21, 15]]); g.fillStyle = '#FFF9EE'; g.fill(); stroke(g, [[-22, 22], [0, 21, 22, 22]], 2.6, '#8A6A5A'); for (let i = -2; i < 3; i++) stroke(g, [[i * 8, 14], [i * 8, 29]], 1.8, 'rgba(110,70,60,.65)'); }
  if (mouth === 'oh' || mouth === 'cry') { const w = mouth === 'cry' ? 24 : 15, h = mouth === 'cry' ? 25 : 18, y = 26; g.fillStyle = '#8E3B2C'; g.beginPath(); g.ellipse(0, y, w + 4, h + 3, 0, 0, TAU); g.fill(); g.save(); g.beginPath(); g.ellipse(0, y, w, h, 0, 0, TAU); g.clip(); g.fillStyle = '#4A1216'; g.fillRect(-40, -10, 80, 90); g.fillStyle = '#FFF9EE'; g.fillRect(-40, y - h - 4, 80, 13); g.fillStyle = '#C6564C'; g.beginPath(); g.ellipse(0, y + h, w * .8, h * .55, 0, 0, TAU); g.fill(); g.restore(); }
  // hair: a swept fringe with strands
  trace(g, [[-68, -30], [-74, -92, -40, -126], [0, -150, 42, -128], [76, -98, 68, -30], [60, -60, 52, -82], [26, -88, 6, -106], [-16, -82, -52, -76], [-62, -58, -68, -30]]); g.fillStyle = grad(g, -60, -140, 60, -40, '#6A3D28', hair, '#24110C'); g.fill();
  for (let i = 0; i < 9; i++) stroke(g, [[-4 + i * 2, -134 + i], [-36 + i * 11, -126 + i * 2, -56 + i * 14, -82 + 6 * Math.sin(i * 2)]], 2.4, i % 2 ? 'rgba(20,8,5,.5)' : 'rgba(190,125,85,.42)');
}
/* pose = { l: [elbow, wrist], r: [elbow, wrist], legs: [[knee, ankle], [knee, ankle]], open, tilt, nod }: points in figure units */
const POSES = {
  walk: { l: [[-128, -606], [-112, -478]], r: [[126, -612], [172, -500]], legs: [[[-54, -262], [-96, -30]], [[62, -268], [52, -30]]], tilt: .03 },
  hold: { l: [[-168, -640], [-250, -720]], r: [[170, -640], [254, -716]], legs: [[[-58, -262], [-62, -30]], [[62, -262], [66, -30]]], open: 1, tilt: 0 },
  up: { l: [[-180, -700], [-222, -842]], r: [[182, -704], [220, -848]], legs: [[[-58, -262], [-64, -30]], [[62, -262], [68, -30]]], open: 1, tilt: 0 },
  pull: { l: [[-172, -636], [-84, -592]], r: [[176, -632], [92, -580]], legs: [[[-58, -262], [-66, -30]], [[78, -300], [84, -80]]], tilt: .1, nod: 16 },
  lie: { l: [[-172, -830], [-206, -950]], r: [[186, -640], [262, -536]], legs: [[[-56, -262], [-80, -34]], [[62, -262], [88, -34]]], open: 1, tilt: 0 },
};
function figure(name, mood, o = {}) {
  const P = POSES[name], s = o.swing || 0, W0 = 960, H0 = 1160; if (!P) throw new Error('unknown pose ' + name);
  return paper(W0, H0, g => {
    g.translate(W0 / 2, H0 - 70); const add = (p, x, y) => [p[0] + x, p[1] + y], coat = ['#F0803A', '#D9571E', '#A33A12'], jean = ['#3C5C86', '#2B466B', '#1C3150'];
    // legs and boots
    P.legs.forEach(([k, a], i) => { const d = i ? 1 : -1, kk = add(k, d * -s * 26, 0), an = add(a, d * s * 46, 0); limb(g, [[d * 40, -478], kk, an], [58, 44, 33], jean[i ? 1 : 0], jean[2]); stroke(g, [add(kk, -26, -8), [kk[0], kk[1] + 6, kk[0] + 26, kk[1] - 6]], 4, 'rgba(10,20,40,.45)'); const [x, y] = an; trace(g, [[x - 36, y - 62], [x + 36, y - 62], [x + 36, y - 10], [x + 62 * (i ? 1 : .5) + 12, y + 8, x + 60 * (i ? 1 : .5) + 10, y + 30], [x - 40 - (i ? 0 : 18), y + 30], [x - 48 - (i ? 0 : 14), y - 6, x - 36, y - 62]]); g.fillStyle = grad(g, x - 40, y - 60, x + 50, y + 30, '#8A5A34', '#5B3420'); g.fill(); rr(g, x - 46 - (i ? 0 : 16), y + 22, 104 + (i ? 14 : 0), 15, '#2A1812'); for (let n = 0; n < 3; n++) stroke(g, [[x - 14, y - 46 + n * 16], [x + 18, y - 40 + n * 16]], 4, '#E9C98A'); rr(g, x - 38, y - 70, 76, 14, '#D8CDB8'); });
    // backpack behind the shoulders
    g.fillStyle = grad(g, -130, -760, 130, -480, '#4E8A78', '#2C5A50'); g.beginPath(); g.roundRect(-124, -768, 248, 262, 44); g.fill();
    // coat
    trace(g, [[-44, -776], [-104, -762, -122, -716], [-112, -600, -92, -540], [-98, -484, -100, -446], [0, -424, 102, -446], [100, -490, 94, -540], [112, -600, 122, -716], [104, -762, 44, -776], [0, -752, -44, -776]]); g.fillStyle = grad(g, -120, -760, 120, -460, ...coat); g.fill();
    g.save(); g.clip(); g.fillStyle = 'rgba(90,20,5,.28)'; trace(g, [[50, -780], [30, -600, 56, -420], [150, -420], [150, -780]]); g.fill(); for (const q of [[[-92, -640], [-50, -620, -24, -634]], [[-88, -548], [-40, -528, -14, -540]], [[94, -610], [58, -590, 26, -606]], [[88, -520], [50, -500, 20, -512]]]) stroke(g, q, 6, 'rgba(90,25,5,.35)'); rr(g, -4, -760, 8, 330, '#6A230C'); for (let y = -740; y < -440; y += 16) rr(g, -6, y, 12, 5, '#F2C48E'); for (const x of [-72, 40]) { rr(g, x, -522, 34, 9, '#7A2A0E'); } rr(g, -110, -462, 220, 10, 'rgba(90,20,5,.45)'); g.restore();
    for (const d of [-1, 1]) stroke(g, [[d * 60, -764], [d * 84, -690, d * 76, -600]], 20, '#2C5A50'), stroke(g, [[d * 57, -764], [d * 80, -690, d * 72, -600]], 5, '#7DB3A0');
    // head and collar
    g.save(); g.translate(0, -828 + (P.nod || 0)); g.rotate((P.tilt || 0) + (o.tilt || 0)); face(g, mood, o.look, o.blink); g.restore();
    trace(g, [[-66, -768], [-46, -796, -34, -790], [0, -742, 34, -790], [48, -796, 68, -766], [36, -724, 0, -718], [-36, -724, -66, -768]]); g.fillStyle = grad(g, -60, -790, 60, -720, '#F79A58', '#B8431A'); g.fill(); stroke(g, [[-60, -764], [-30, -732, 0, -728], [30, -732, 60, -764]], 4, 'rgba(90,20,5,.5)');
    // arms in front
    [['l', -1], ['r', 1]].forEach(([k, d]) => { const [e, w] = P[k], ee = add(e, 0, s * d * 14), ww = add(w, s * d * 10, s * d * 26); limb(g, [[d * 98, -722], ee, ww], [38, 32, 25], d < 0 ? coat[0] : coat[1], coat[2]); const a = Math.atan2(ww[1] - ee[1], ww[0] - ee[0]); g.save(); g.translate(...ww); g.rotate(a); rr(g, -14, -27, 17, 54, '#7A2A0E'); g.restore(); hand(g, ww[0] + 4 * Math.cos(a), ww[1] + 4 * Math.sin(a), a, P.open); });
  }, { rim: 7, res: o.res || 1, shadow: 24, grain: .3, light: .12 });
}
const _fig = {}, fig = (name, mood, o = {}) => _fig[name + mood + JSON.stringify(o)] ||= figure(name, mood, o);

/* Wet sand cut open, with a walker in it. Origin = the surface, 1 unit = 1 screen pixel at h 0.47 and z mid.
   from, to = how deep the walker stands (520 = waist); pose, mood (or moods: [before, after] at half way); packed: true shows grains locked round the boots;
   water: [from, to] = height of the tide over the sand; tip: [from, to] = lean back in radians; wiggle: true = kicking slowly; walkon: true = strides in */
Object.assign(LIVE, {
  mire: (g, t, k, o) => {
    const T = twos(t), d = lerp(o.from ?? 520, o.to ?? 520, k), mood = o.moods ? o.moods[k < (o.turn ?? .5) ? 0 : 1] : o.mood || 'calm', x0 = o.fx || 0, S = 1500;
    const step = i => o.walkon || o.wiggle ? [-1, -.5, 0, .5, 1, .5, 0, -.5][((Math.floor(T * (o.wiggle ? 5 : 7)) + i) % 8 + 8) % 8] : 0, blink = (T * 12 | 0) % 37 === 3 ? 1 : 0;
    // dry-looking crust behind the hole
    const back = o._b ||= paper(2 * S, 1500, g => { g.fillStyle = grad(g, 0, 0, 0, 1500, '#C79A5E', '#9C6B3C', '#5E3A22', '#3A2117'); g.beginPath(); g.moveTo(0, 1500); for (let x = 0; x <= 2 * S; x += 16) g.lineTo(x, 26 + 9 * Math.sin(x * .013) + 5 * rnd(x)); g.lineTo(2 * S, 1500); g.fill(); g.globalCompositeOperation = 'source-atop'; for (let i = 0; i < 900; i++) { g.fillStyle = i % 2 ? 'rgba(255,232,180,.22)' : 'rgba(40,18,6,.24)'; g.beginPath(); g.ellipse(rnd(i) * 2 * S, 30 + rnd(i + 5000) ** 1.4 * 1440, 3 + 7 * rnd(i + 8), 2 + 4 * rnd(i + 3), 0, 0, TAU); g.fill(); } for (let r = 0; r < 7; r++) { g.strokeStyle = r % 2 ? 'rgba(255,225,170,.17)' : 'rgba(45,20,8,.2)'; g.lineWidth = 9; g.beginPath(); for (let x = 0; x <= 2 * S; x += 24) g.lineTo(x, 190 + r * 170 + 24 * Math.sin(x * .004 + r * 2)); g.stroke(); } }, { rim: 7, shadow: 26, light: 0 });
    put(g, back, 0, -26, { ay: 0, sh: .3 });
    // the wet, loose part: a bowl of darker soup
    const bw = o.wide || 0, bowl = new Path2D(); bowl.moveTo(x0 - 420, 6); bowl.bezierCurveTo(x0 - 400, 460, x0 - 250, 760, x0 + bw / 2, 770); bowl.bezierCurveTo(x0 + 250 + bw, 760, x0 + 400 + bw, 460, x0 + 420 + bw, 6); bowl.closePath(); cut(g, bowl, '#8A5E36', { sh: 0, rim: 5, rimColor: 'rgba(60,30,12,.55)' });
    const tip = lerp(...(o.tip || [0, 0]), k), F = fig(o.pose || 'hold', mood, { swing: step(0), blink, look: o.look || [0, 0] }), shiver = mood === 'strain' ? (rnd(T * 12) - .5) * 9 : 0, bobY = o.walkon ? -10 * Math.abs(step(0)) : 0;
    const body = () => { g.save(); g.translate(x0 + shiver, d - 480 + bobY); g.rotate(tip); put(g, F, 0, 480 + 70, { ay: 1, sh: .35 }); g.restore(); }; body();
    // the sand lies over whatever is below the surface: seen dimly through it
    g.save(); g.beginPath(); g.rect(-S, 0, 2 * S, 1500); g.clip(); g.save(); g.clip(bowl); g.fillStyle = 'rgba(122,80,44,.5)'; g.fillRect(-S, 0, 2 * S, 1500); const pack = o.packed ? k : 0;
    for (let i = 0; i < 460; i++) { const a = rnd(i) * TAU, r0 = 60 + (380 + bw / 2) * Math.sqrt(rnd(i + 300)), side = i % 2 ? 72 : -72, rr1 = Math.sqrt(rnd(i + 9)), tx = x0 + side * 1.1 + 150 * rr1 * Math.cos(a), ty = d - 70 + 150 * rr1 * Math.sin(a), fx = x0 + r0 * Math.cos(a) + 12 * Math.sin(T * 1.1 + i), fy = 380 + r0 * .95 * Math.sin(a) + 10 * Math.cos(T * .9 + i), q = i % 5 ? inOut(clamp(pack * 1.5 - rnd(i + 70) * .5)) : 0, r = 6 + 7 * rnd(i + 4); disc(g, lerp(fx, tx, q) + 2, lerp(fy, ty, q) + 3, r, 'rgba(50,22,8,.5)'); disc(g, lerp(fx, tx, q), lerp(fy, ty, q), r, ['#E9C98A', '#C99A5B', '#B07F48', '#F3DDAA'][i % 4]); }
    if (o.wiggle) for (let i = 0; i < 40; i++) { const u = (rnd(i) + T * (.22 + .2 * rnd(i + 5))) % 1, x = x0 + (i % 2 ? 1 : -1) * (70 + 130 * rnd(i + 2)) + 18 * Math.sin(T * 3 + i), y = 20 + 560 * u; g.fillStyle = 'rgba(150,215,225,.85)'; g.beginPath(); g.ellipse(x, y, 7, 17, 0, 0, TAU); g.fill(); disc(g, x - 2, y - 5, 2.5, '#FFFFFF'); }
    g.restore(); g.restore();
    // lip of wet sand hugging the body, with ripples
    const wob = Math.abs(step(0)) * 6 + (mood === 'strain' ? 8 : 3); for (let i = 3; i > 0; i--) { g.strokeStyle = i % 2 ? 'rgba(255,236,190,.65)' : 'rgba(70,36,14,.5)'; g.lineWidth = 7; g.beginPath(); g.ellipse(x0, 8, 120 + i * 62 + wob * Math.sin(T * 5 + i), 10 + i * 6, 0, 0, Math.PI); g.stroke(); }
    if (!o.walkon || d > 40) { const lip = new Path2D(); lip.moveTo(x0 - 210, 12); lip.bezierCurveTo(x0 - 150, -12, x0 - 120, 14, x0, 13); lip.bezierCurveTo(x0 + 120, 14, x0 + 150, -14, x0 + 210, 12); lip.bezierCurveTo(x0 + 130, 48, x0 - 130, 48, x0 - 210, 12); cut(g, lip, '#B98A52', { sh: .3, rim: 3, rimColor: '#E9CB94' }); }
    if (o.water) { const h = lerp(...o.water, k); [[0, 'rgba(62,140,150,.62)', 0], [16, 'rgba(30,92,112,.62)', 2]].forEach(([dy, c, ph]) => { const top = x => -h + dy + 9 * Math.sin(x * .012 + T * 2.4 + ph) + 5 * Math.sin(x * .031 - T * 3); g.beginPath(); g.moveTo(-S, 24); for (let x = -S; x <= S; x += 18) g.lineTo(x, Math.min(24, top(x))); g.lineTo(S, 24); g.closePath(); g.fillStyle = c; g.fill(); if (!dy) { g.beginPath(); for (let x = -S; x <= S; x += 18) g.lineTo(x, Math.min(24, top(x))); g.strokeStyle = '#F4FBF6'; g.lineWidth = 9; g.stroke(); } }); for (let i = 0; i < 26; i++) { const x = ((rnd(i) * 3000 + T * 90) % 3000) - 1500, y = -h * rnd(i + 40) + 16; if (h > 30) stroke(g, [[x, y], [x + 32, y - 9, x + 66, y]], 5, 'rgba(235,250,248,.4)'); } }
  },
  // a family car hanging from a crane hook. k lifts it by o.rise units
  hungcar: (g, t, k, o) => { const T = twos(t); g.save(); g.translate(0, -(o.rise || 0) * k); g.rotate(.03 * Math.sin(T * 1.6)); const C = o._c ||= paper(820, 520, g => {
    for (const [x, y] of [[170, 236], [650, 236]]) stroke(g, [[410, 60], [x, y]], 9, '#4A4038'); stroke(g, [[410, -60], [410, 40]], 14, '#4A4038'); stroke(g, [[410, 34], [436, 44], [440, 74, 408, 78], [384, 76, 386, 54]], 14, '#D9A32B');
    const y = 200; trace(g, [[30, y + 170], [26, y + 110, 60, y + 92], [120, y + 78, 186, y + 76], [250, y + 6, 320, y], [500, y - 4, 540, y + 4], [612, y + 40, 652, y + 82], [740, y + 90, 786, y + 122], [800, y + 160, 790, y + 200], [40, y + 206], [26, y + 200, 30, y + 170]]); g.fillStyle = grad(g, 0, y, 0, y + 210, '#5FA8B8', '#2F7488', '#1B4C5E'); g.fill();
    trace(g, [[214, y + 78], [268, y + 24, 326, y + 20], [402, y + 18], [402, y + 80]]); g.fillStyle = grad(g, 214, y, 402, y + 80, '#DCEFF0', '#6F9AA8'); g.fill(); trace(g, [[422, y + 18], [500, y + 16, 530, y + 22], [584, y + 48, 612, y + 82], [422, y + 80]]); g.fill();
    stroke(g, [[206, y + 90], [212, y + 160, 236, y + 186]], 4, 'rgba(10,40,55,.55)'); stroke(g, [[412, y + 20], [412, y + 188]], 5, 'rgba(10,40,55,.6)'); stroke(g, [[610, y + 92], [600, y + 160]], 4, 'rgba(10,40,55,.5)'); rr(g, 356, y + 106, 38, 9, '#E8F2F0'); rr(g, 560, y + 106, 38, 9, '#E8F2F0'); stroke(g, [[60, y + 124], [400, y + 108, 770, y + 132]], 5, 'rgba(220,245,245,.45)');
    trace(g, [[758, y + 104], [790, y + 122], [792, y + 146], [752, y + 134]]); g.fillStyle = '#FFE7A8'; g.fill(); rr(g, 28, y + 112, 22, 40, '#C2351C'); rr(g, 40, y + 192, 752, 14, '#173644');
    for (const x of [186, 640]) { g.fillStyle = '#122B36'; g.beginPath(); g.arc(x, y + 200, 80, Math.PI, 0); g.fill(); disc(g, x, y + 222, 66, '#221A19'); disc(g, x, y + 222, 40, '#B9B4A8'); for (let i = 0; i < 5; i++) stroke(g, [[x, y + 222], [x + 34 * Math.cos(i * TAU / 5), y + 222 + 34 * Math.sin(i * TAU / 5)]], 9, '#6E6A62'); disc(g, x, y + 222, 10, '#3A3530'); } }, { rim: 7, shadow: 28, light: .16, grain: .35 }); stroke(g, [[0, -1500], [0, -300]], 12, '#4A4038'); put(g, C, 0, 0, { ay: .5 }); g.restore(); },
});
