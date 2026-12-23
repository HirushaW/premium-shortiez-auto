/* Daily designed posts: one 1080x1350 picture per slide, in the same paper style as the Shorts.
   The scene, lettering and paper come from pipeline/v2 (kit, parts, actors, scenes); the words sit on top as normal text.
   POST = the spec. Layouts: scene, depth, article, versus. See README.md. */
const PW = 1080, PH = 1350, T0 = 2, FEET = 1334; // FEET: where a mid-distance actor stands in the 1920 high scene
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const rich = s => esc(s).replace(/\*(.+?)\*/g, '<b>$1</b>');
const problems = [];

/* a sheet with slightly wavy scissor edges, drawn behind an element */
function sheet(g, x, y, w, h, color, o = {}) {
  const s = Math.round(x + y * 3 + w), e = o.edge ?? 5;
  const sp = paper(w, h, q => {
    q.fillStyle = color; q.beginPath(); const n = 9, P = [];
    for (let i = 0; i < n; i++) P.push([w * i / n, e * rnd(s + i)]); for (let i = 0; i < n; i++) P.push([w - e * rnd(s + i + 20), h * i / n]);
    for (let i = 0; i < n; i++) P.push([w - w * i / n, h - e * rnd(s + i + 40)]); for (let i = 0; i < n; i++) P.push([e * rnd(s + i + 60), h - h * i / n]);
    P.forEach((p, i) => i ? q.lineTo(...p) : q.moveTo(...p)); q.fill();
  }, { rim: o.rim ?? 5, rimColor: o.rimColor, shadow: o.shadow ?? 22, light: o.light ?? .08, grain: .35 });
  put(g, sp, x + w / 2, y + h / 2, { ay: .5, rot: (o.rot || 0) * Math.PI / 180, sh: .5 });
}
/* add a text block; its paper is cut to the size of the text */
function note(sl, html, box, o = {}) {
  const d = document.createElement('div'); d.className = 'note ' + (o.cls || ''); d.innerHTML = html;
  Object.assign(d.style, { left: box.x + 'px', width: box.w + 'px', color: o.ink || '#231512', transform: `rotate(${o.rot || 0}deg)` }); if (box.h) d.style.height = box.h + 'px';
  if (o.size) d.style.fontSize = o.size + 'px'; if (box.top != null) d.style.top = box.top + 'px';
  sl.el.append(d); if (box.bottom != null) d.style.top = box.bottom - d.offsetHeight + 'px';
  const r = { x: d.offsetLeft, y: d.offsetTop, w: d.offsetWidth, h: d.offsetHeight };
  if (r.y < 24 || r.y + r.h > PH - 24 || d.scrollWidth > d.clientWidth + 2 || d.scrollHeight > d.clientHeight + (['headline', 'big'].includes(o.cls) ? 60 : 16)) problems.push(`slide ${sl.n}: text does not fit: "${d.textContent.slice(0, 50)}"`);
  if (o.max && r.h > o.max) problems.push(`slide ${sl.n}: too many words (${r.h}px high, at most ${o.max}): "${d.textContent.slice(0, 50)}"`);
  if (!sl.page) for (const q of sl.boxes) if (r.x < q.x + q.w - 8 && q.x < r.x + r.w - 8 && r.y < q.y + q.h - 8 && q.y < r.y + r.h - 8) problems.push(`slide ${sl.n}: "${d.textContent.slice(0, 40)}" covers "${q.t}"`);
  sl.boxes.push({ ...r, t: d.textContent.slice(0, 40) }); if (o.paper) sl.late.push(() => sheet(sl.g, r.x, r.y, r.w, r.h, o.paper, o)); return r;
}
/* head lines in cut-out letters; returns the y under them */
function head(sl, lines, y, side, o = {}) {
  lines.forEach((s, k) => { const gold = k % 2 === 1, h = board(sl.g, s, PW / 2, y + (o.size || (k ? 170 : 200)) * .5, T0, { size: o.size || (k ? 170 : 200), maxW: 960, fill: gold ? '#FFC23C' : '#F6EDDA', side: gold ? '#5a1a08' : side, seed: k + 3 + sl.n * 5 }); for (const q of sl.boxes) if (y + h * .15 < q.y + q.h - 8 && q.y < y + h * .85 - 8) problems.push(`slide ${sl.n}: "${q.t}" covers the big letters "${s}"`); sl.boxes.push({ x: 60, w: 960, y: y + h * .15, h: h * .7, t: s }); y += h * .92 + 14; }); return y;
}
function rope(g, a, b, sag = 40) { for (const [w, c, d] of [[13, 'rgba(24,8,2,.3)', 7], [11, '#6B4A26', 0], [6, '#D9B477', 0]]) { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(a[0] + d, a[1] + d); g.quadraticCurveTo((a[0] + b[0]) / 2 + d, (a[1] + b[1]) / 2 + sag + d, b[0] + d, b[1] + d); g.stroke(); } }
function theatre(g, i, crop, ropes = []) { const sh = SH[i]; g.save(); g.translate(0, -crop); stage(g, sh, T0, .5); ropes.forEach(([a, b, k]) => rope(g, [540 + a[0] * 540, a[1] * H], [540 + b[0] * 540, b[1] * H], k)); g.restore(); }

/* a finished picture (art/<name>.webp, 1080x1350), cut from the clean scenes of the animated series */
const ART = {}; const loadArt = s => s.art && !ART[s.art] && (ART[s.art] = Object.assign(new Image(), { src: `/art/${s.art}.webp` }));
const LAYOUT = {
  /* art of a series with words in the look of that playlist (POST.look: deep, wood, folk, tiny, clay, oil): big letters on top, a panel below */
  art(sl, s, i) {
    sl.g.drawImage(ART[s.art], 0, 0, PW, PH); const dk = sl.g.createLinearGradient(0, PH - 170, 0, PH); dk.addColorStop(0, 'rgba(10,6,20,0)'); dk.addColorStop(1, 'rgba(10,6,20,.62)'); sl.g.fillStyle = dk; sl.g.fillRect(0, PH - 170, PW, 170); sl.el.classList.add('look-' + POST.look); let bottom = PH - 100, y = 44;
    if (s.choice) s.choice.forEach((c, k) => note(sl, `<i>${'AB'[k]}</i>${rich(c)}`, { x: 60 + k * 490, w: 470, bottom }, { cls: 'pick p' + 'ab'[k], max: 120, size: Math.min(52, 640 / c.length) }));
    if (s.choice) bottom -= 118; if (s.say) bottom = note(sl, rich(s.say).replace(/\n/g, '<br>'), { x: 60, w: 960, bottom }, { cls: 'panel', max: 330 }).y;
    if (!i) y = note(sl, esc(POST.series), { x: 60, w: 960, top: y }, { cls: 'series' }).h + y + 12;
    if (s.head) {
      const d = document.createElement('div'); d.className = 'note big'; d.style.visibility = 'hidden'; d.innerHTML = s.head.map(l => `<span>${esc(l)}</span>`).join(''); d.style.width = '1040px'; sl.el.append(d);
      const sizes = [...d.children].map(e => { e.style.width = 'fit-content'; let z = s.size || (i ? 124 : 176); do e.style.fontSize = (z -= 2) + 'px'; while (z > 40 && e.offsetWidth > 960); if (z < 74) problems.push(`slide ${sl.n}: head line too long: "${e.textContent}"`); return z; }); d.remove();
      note(sl, s.head.map((l, k) => `<span style="font-size:${sizes[k]}px">${esc(l)}</span>`).join(''), { x: 20, w: 1040, top: y }, { cls: 'big', max: 520 });
    }
  },
  /* full picture, big letters on top, one paper note at the bottom, optional A/B choice */
  scene(sl, s, i) {
    let bottom = PH - 104;
    if (s.choice) { const w = 460; s.choice.forEach((c, k) => note(sl, `<i>${'AB'[k]}</i>${rich(c)}`, { x: 60 + k * (w + 40), w, bottom }, { cls: 'choice', paper: k ? '#D9381E' : '#2F6A66', ink: '#FFF4DC', rot: k ? 1.2 : -1.2, max: 170 })); bottom -= 160; }
    if (s.say) bottom = note(sl, rich(s.say), { x: 64, w: 952, bottom }, { cls: 'say', paper: '#FBF5E6', rot: i % 2 ? .5 : -.5, max: 330 }).y;
    theatre(sl.g, i, s.crop ?? ((SH[i].actors || []).some(a => a.y == null) ? clamp(FEET + 26 - bottom, 200, 570) : 300), s.ropes); sl.g.drawImage(VIG, 0, 0, PW, PH); // people and objects stand just above the note
    if (s.head) head(sl, s.head, s.headY ?? 60, SH[i].m.side);
  },
  /* things hanging down from (or standing on) one line, all on one true scale */
  depth(sl, s) {
    const g = sl.g, up = s.dir === 'up', max = Math.max(...s.items.map(q => q.value)), top = up ? 575 : 440, bot = up ? 1130 : 1035, k = (bot - top) / max, base = up ? bot : top;
    g.drawImage(sky(...(s.sky || ['#4E8C8B', '#F0D9A4'])), 0, 0);
    if (!up) ['#A97B42', '#8F6536', '#74492B', '#5F3A26', '#4B2C22', '#38201C'].forEach((c, i) => { const y = top + i * (PH - top) / 6; put(g, once('st' + i, () => paper(1300, 1000, q => { q.fillStyle = c; q.beginPath(); q.moveTo(0, 1000); for (let x = 0; x <= 1300; x += 14) q.lineTo(x, i ? 10 + 9 * Math.sin(x * .008 + i * 2) + 5 * rnd(x + i) : 6 + 5 * rnd(x)); q.lineTo(1300, 1000); q.fill(); q.globalCompositeOperation = 'source-atop'; for (let j = 0; j < 40; j++) { q.fillStyle = j % 3 ? 'rgba(0,0,0,.16)' : 'rgba(255,230,180,.16)'; q.beginPath(); q.ellipse(rnd(j + i) * 1300, 30 + rnd(j + i + 50) * 150, 8 + 22 * rnd(j), 5 + 9 * rnd(j + 4), rnd(j) * 3, 0, TAU); q.fill(); } }, { rim: 5, shadow: 24, light: 0 })), PW / 2, y, { ay: 0 }); });
    const n = s.items.length, step = 800 / n;
    // the scale at the left edge
    const tick = s.tick, un = s.unit || ''; g.font = '700 30px "Zilla Slab"'; g.textAlign = 'left';
    for (let v = 0; v <= max; v += tick) { const y = base + (up ? -1 : 1) * v * k; g.fillStyle = 'rgba(255,244,220,.75)'; g.fillRect(0, y - 2, 34, 4); if (v) g.fillText(v.toLocaleString('en-US'), 44, y + 10); }
    s.items.forEach((q, i) => {
      const x = 215 + step * (i + .5), h = q.value * k, y = up ? base - h : base, P = new Path2D(), col = q.color || ['#7FA6A8', '#2B7F93', '#231512', '#C98A2E'][i % 4];
      if (q.shape === 'peak') { const w = step * .47; P.moveTo(x - w, base); [[-.78, .14], [-.62, .36], [-.5, .42], [-.34, .64], [-.2, .74], [-.1, .93], [0, 1], [.12, .86], [.2, .7], [.36, .6], [.46, .42], [.64, .3], [.8, .12]].forEach(([a, b]) => P.lineTo(x + a * w, base + (up ? -1 : 1) * h * b)); P.lineTo(x + w, base); P.closePath(); }
      else if (q.shape === 'trench') { const w = step * .46; P.moveTo(x - w, base); P.quadraticCurveTo(x - w * .3, base + h * .35, x - w * .12, base + h); P.lineTo(x + w * .12, base + h); P.quadraticCurveTo(x + w * .3, base + h * .35, x + w, base); P.closePath(); }
      else if (q.shape === 'none') P.rect(0, 0, 0, 0);
      else if (q.shape === 'wave') { const w = step * .5, Y = v => base - h * v; P.moveTo(x - w, base); P.bezierCurveTo(x - w * .55, base, x - w * .45, Y(.72), x - w * .08, Y(.94)); P.bezierCurveTo(x + w * .18, Y(1.06), x + w * .52, Y(.9), x + w * .5, Y(.66)); P.bezierCurveTo(x + w * .36, Y(.8), x + w * .12, Y(.78), x + w * .16, Y(.5)); P.bezierCurveTo(x + w * .22, Y(.2), x + w * .6, base, x + w, base); P.closePath(); }
      else { const w = q.width || step * .3; P.rect(x - w / 2, y, w, h); }
      if (q.shape !== 'none') cut(g, P, col, { rim: 6, sh: .5 });
      if (q.shape === 'peak') { g.save(); g.clip(P); g.fillStyle = '#FBF7EE'; g.beginPath(); const e = base + (up ? -1 : 1) * h * .72, z = base + (up ? -1 : 1) * h * 1.02; g.moveTo(x - step, z); for (let k = 0; k <= 12; k++) g.lineTo(x - 60 + k * 10, e + (k % 2 ? 16 : -16)); g.lineTo(x + step, z); g.fill(); g.restore(); }
      if (q.shape === 'drill') { const b = new Path2D(), by = base + h; b.moveTo(x - 30, by - 34); b.lineTo(x + 30, by - 34); b.lineTo(x, by + 22); b.closePath(); cut(g, b, '#FFC23C', { rim: 5, sh: .5 }); }
      const ly = up ? base - h - 18 : q.shape === 'drill' ? base + h * .45 : base + h + 16, lw = q.labelW || step + 6;
      note(sl, `<strong>${esc(q.text || q.value.toLocaleString('en-US') + un)}</strong>${rich(q.label)}`, up ? { x: x - lw / 2, w: lw, bottom: ly } : { x: x - lw / 2, w: lw, top: ly }, { cls: 'tag', paper: q.main ? '#FFC23C' : '#FBF5E6', rot: [-1, 1][i % 2], shadow: 14 });
    });
    if (s.on) s.on.forEach(q => put(g, piece(q.what, q), q.item == null ? PW / 2 + (q.x || 0) * 540 : 215 + step * (q.item + .5), base + 8, { sc: q.px / piece(q.what, q).h }));
    g.drawImage(VIG, 0, 0, PW, PH); head(sl, s.head, 44, up ? '#1F4257' : '#1E3A40'); if (s.say) note(sl, rich(s.say), { x: 64, w: 952, bottom: PH - 92 }, { cls: 'say small', paper: '#FBF5E6', rot: -.4, max: 150 });
  },
  /* a magazine page: headline, a framed picture, two columns */
  article(sl, s, i) {
    const g = sl.g; g.drawImage(once('desk', () => sky('#3A2230', '#1D1420')), 0, 0); sl.page = 1; sheet(g, 74, 60, 940, 1192, '#D9CBA8', { rot: 1.6 }); sheet(g, 66, 50, 948, 1198, '#F7EFDC', { rot: -.5, shadow: 30 });
    note(sl, `<span>${esc(s.kicker || POST.series || 'The true story behind the strange')}</span><span>${esc(s.date || '')}</span>`, { x: 108, w: 864, top: 82 }, { cls: 'kicker' });
    const tr = document.createElement('div'); tr.className = 'note headline'; tr.style.width = '864px'; tr.textContent = s.title; sl.el.append(tr); let z = 132; do tr.style.fontSize = (z -= 4) + 'px'; while (z > 76 && (tr.offsetHeight > z * 2.1 || tr.scrollWidth > 866)); tr.remove(); // largest size that fits on two lines
    const h = note(sl, esc(s.title), { x: 108, w: 864, top: 138 }, { cls: 'headline', size: z, max: 260 }), st = note(sl, rich(s.stand), { x: 108, w: 864, top: h.y + h.h + 12 }, { cls: 'stand', max: 150 });
    const y = st.y + st.h + 24, ph = s.picH || 400; sheet(g, 108, y, 864, ph, '#FBF5E6', { rim: 0, shadow: 12 });
    g.save(); g.beginPath(); g.rect(120, y + 12, 840, ph - 24); g.clip(); g.translate(120, y + 12); g.scale(840 / 1080, 840 / 1080); s.art ? g.drawImage(ART[s.art], 0, -(s.crop ?? 330)) : theatre(g, i, s.crop ?? 640); g.restore();
    note(sl, s.body.map(p => `<p>${rich(p)}</p>`).join(''), { x: 108, w: 864, top: y + ph + 22, h: 1222 - (y + ph + 22) }, { cls: 'body' });
  },
  /* the legend on the left, the evidence on the right */
  versus(sl, s, i) {
    const g = sl.g; theatre(g, i, s.crop ?? 300); g.fillStyle = 'rgba(18,10,24,.38)'; g.fillRect(0, 0, PW, PH); g.drawImage(VIG, 0, 0, PW, PH);
    let y = head(sl, s.head, 50, SH[i].m.side, { size: 150 }) + 44; const [a, b] = s.sides || ['The legend', 'The evidence'];
    note(sl, esc(a), { x: 60, w: 440, top: y }, { cls: 'side', ink: '#FFF4DC', paper: '#8E2F22', rot: -1 }); const r = note(sl, esc(b), { x: 540, w: 480, top: y }, { cls: 'side', ink: '#FFF4DC', paper: '#2F6A66', rot: .8 }); y += r.h + 26;
    let size = 54, rows, gap; do { size -= 2; rows = s.rows.map(p => Math.max(...p.map((t, k) => { const d = document.createElement('div'); d.className = 'note row'; d.style.width = (k ? 480 : 440) + 'px'; d.style.fontSize = size + 'px'; d.innerHTML = rich(t); sl.el.append(d); const z = d.offsetHeight; d.remove(); return z; }))); gap = (PH - 110 - y - rows.reduce((p, q) => p + q, 0)) / rows.length; } while (size > 36 && gap < 30);
    if (gap < 14) problems.push(`slide ${sl.n}: too many words in the rows`); gap = Math.min(gap, 60);
    s.rows.forEach(([p, q], k) => { note(sl, rich(p), { x: 60, w: 440, top: y, h: rows[k] }, { cls: 'row old', size, paper: '#E3CFA2', rot: [-.8, .6, -.5][k % 3] }); note(sl, rich(q), { x: 540, w: 480, top: y, h: rows[k] }, { cls: 'row', size, paper: '#FBF5E6', rot: [.6, -.5, .7][k % 3] }); y += rows[k] + gap; });
  },
};

async function build() {
  window.TL = { duration: 1e4, fps: 30, lines: [], words: [], caps: [], shots: POST.slides.map((s, i) => ({ set: 'rays', cam: 'hold', wipe: 'cut', at: i * 10, clouds: false, ...(s.scene || {}) })) };
  await setup(); POST.slides.forEach(loadArt); await Promise.all(Object.values(ART).map(a => a.decode()));
  POST.slides.forEach((s, i) => {
    const el = document.createElement('section'); el.id = 's' + (i + 1); const c = cv(PW, PH); el.append(c); document.body.append(el);
    const sl = { el, g: c.getContext('2d'), n: i + 1, boxes: [], late: [] }; if (!LAYOUT[s.layout]) throw new Error('unknown layout ' + s.layout); LAYOUT[s.layout](sl, s, i); sl.late.forEach(f => f());
    const m = document.createElement('div'); m.className = 'mark' + (s.layout === 'article' ? ' onpage' : ''); m.innerHTML = '<img src="/brand.png">Premium Shortiez' + (i + 1 < POST.slides.length ? '<em>swipe</em>' : ''); el.append(m);
  });
  await Promise.all([...document.images].map(im => im.decode())); return problems;
}
