"""Kit for Saint-Pierre, Martinique, May 1902, made for wood.py: the green cone of Mount Pelee with the notch above the town, the town with its red roofs and the cathedral with two towers, ships, the burning cloud, the stone cell with one barred opening in the door, streets under ash, snakes, a newspaper, ruins, a circus ring."""
from lost import *; import lost
from keep import courses, stonecol
SKC = (.215, .098, .050); LINEN = (.62, .54, .40); STONE_ = (.40, .37, .30)
def cyp(par, mood, arms, hands, legs=1, rot=(0, 0, 0), gaze=(0, 0), ash=0, **who):
    """Ludger Sylbaris (Cyparis), 25 or 27, a labourer: dark skin, short black hair, a plain linen shirt"""
    c = tuple(np.array(LINEN) * (1 - .45 * ash) + np.array((.20, .20, .20)) * .45 * ash); return chap(par, mood, arms, hands, legs, rot, gaze, c, (.16, .15, .15), None, None, 0, **{**dict(skin=SKC, iris=(.055, .030, .016), hair=(.34, .10, .034, 2400), hcol=(.012, .010, .010), brd=(.16, 700), who=dict(age=.25, nose=1.0, nosew=1.25, skin=SKC)), **who})
def quads(v, f):
    """Triangles written as quads with one corner twice get a point in the middle of a side"""
    v = [np.asarray(q, float) for q in v]; o = []
    for q in np.asarray(f):
        a, b, c, d = q
        if len(set(q)) == 4: o.append(q); continue
        a, b, c = [x for i, x in enumerate(q) if x not in q[:i]]; v.append((v[a] + v[b]) / 2); o.append((a, len(v) - 1, b, c))
    return np.array(v), np.array(o)
def joinc(L):
    L = [(*(quads(v, f) if len(f) < 40 and any(len(set(q)) < 4 for q in np.asarray(f).tolist()) else (v, f)), c) for v, f, c in L]; V, F_, C = [], [], []; [(V.append(v), F_.append(f + sum(len(q) for q in V[:-1])), C.append(np.broadcast_to(np.asarray(c, float), (len(v), 3)))) for v, f, c in L]; return np.concatenate(V), np.concatenate(F_), np.concatenate(C)
# ---------------------------------------------------------------- the mountain
PK = (-4, 150)
def pel(x, y, H_=62, burst=0):
    dx, dy = (x - PK[0]) * 1.0, y - PK[1]; d = np.hypot(dx, dy * .9); a = np.arctan2(dx, -dy); g = .5 + .5 * np.cos(a * 17 + 1.2 * np.sin(a * 5 + d * .05)); h = H_ * np.exp(-(d / 62) ** 1.05); h = h - (1.2 + .07 * h) * g * np.clip(d / 24, 0, 1) * np.clip(h / 9, 0, 1); top = H_ * .80; h = np.where(h > top, top + (h - top) * .18, h); nt = np.exp(-((a - .16) / .22) ** 2) * np.clip((40 - d) / 30, 0, 1); return h - nt * (9 + 7 * burst)
def mount(r, ash=0, burst=0, y0=62):
    def col(X, Y, Z):
        n = noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .10, 4).reshape(X.shape); k = Z + 5 * n; c = np.where((k > 40)[..., None], (.20, .17, .155), np.where((k > 31)[..., None], (.27, .235, .17), np.where((n > .12)[..., None], (.105, .215, .085), (.070, .160, .075)))); return c * (1 - .75 * ash) + np.array((.36, .34, .32)) * .75 * ash
    return ground(r, lambda x, y: pel(x, y, burst=burst) - .5, col, (-120, 120), (y0, 235), (520, 330), 'mount', 1.0)
def smoke(r, t, n=34, s=1., at=(-3, 146, 46), c=(.36, .35, .36), rise=46, w=1., glow_=0):
    """The plume over the summit, always climbing"""
    b, f = ico(1, 4); L = []; R = np.random.RandomState(5)
    for i in range(n):
        k = (i / n + t * .035) % 1; q = R.rand(3) - .5; v = b * (1 + .22 * np.abs(noise3(b, 2.1, i)) + .10 * noise3(b, 5, i))[:, None]; cc = np.array(c) * (.72 + .5 * k); L.append((v * s * lerp(3.2, 11, k ** .8) * min(1, (1 - k) * 9) + (at[0] + 26 * k ** 1.5 * w + q[0] * 13 * k, at[1] + q[1] * 8, at[2] + rise * k + q[2] * 5), f, cc))
    v, f, c = joinc(L); return obj('plume', v, f, vcol('plume', 1), c, parent=r)
def nuee(par, L, t, seed=0, hot=1., fine=1):
    """The burning cloud: L = [(x, y, z, radius)], every lobe a cauliflower that keeps turning, with fire in the folds"""
    b, f = ico(1, 5); O = []
    for i, (x, y, z, s) in enumerate(L):
        a = t * 1.3 + i; p = b * 1.7 + (0, .2 * a, -.55 * a); n = np.abs(noise3(p, 1.25, seed + i % 7)); m = np.abs(noise3(p, 3.1, seed + 3 + i % 5)); h = np.abs(noise3(p, 6.4, seed + 9)); d = .60 * n + .24 * m + .10 * h * fine; v = b * (.80 + .62 * d)[:, None]
        c = np.where((d < .080 * hot)[:, None], (.80, .20, .030), np.where((d < .165)[:, None], (.085, .055, .055), np.where((d < .34)[:, None], (.235, .165, .140), (.42, .33, .275)))); O.append((v * s + (x, y, z), f, c))
    v, f, c = joinc(O); return obj('nuee', v, f, vcol('nuee', 1), c, parent=par)
# ---------------------------------------------------------------- the town
WALLS = [(.70, .58, .40), (.66, .45, .30), (.60, .62, .54), (.74, .64, .50), (.44, .52, .50), (.70, .50, .42)]; TILE = (.50, .13, .055)
def house(w, d, h, c, seed=0, ash=0, wins=1, z=0, roof=TILE):
    """Stone house with shutters and a tiled roof; front to -y. Gives [(v, f, colour)]"""
    R = np.random.RandomState(seed); L = []; q = lambda s, at, cc: L.append(((lambda v, f: (v * s + at, f, cc))(*CUBE))); c = np.array(c) * (1 - .4 * ash); q((w, d, h), (0, 0, z + h / 2), c); rh = w * .30; v = np.array([(-w / 2 - .3, -d / 2 - .4, h), (w / 2 + .3, -d / 2 - .4, h), (w / 2 + .3, d / 2 + .4, h), (-w / 2 - .3, d / 2 + .4, h), (-w / 2 - .3, 0, h + rh), (w / 2 + .3, 0, h + rh)], float) + (0, 0, z); rc = np.array(roof) * (.8 + .4 * R.rand()) * (1 - .8 * ash) + np.array((.40, .385, .37)) * .8 * ash; L.append((v, np.array([(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3, 3), (1, 2, 5, 5)]), rc))
    if wins:
        n = max(2, int(w / 2.6)); fl = max(1, int(h / 4.2)); sh = [(.10, .22, .24), (.16, .25, .12), (.32, .10, .06)][seed % 3]
        for j in range(fl):
            for i in range(n):
                x = -w / 2 + w * (i + .5) / n; zz = z + h * (j + .52) / fl; hh = h / fl * .52; door = j == 0 and i == seed % n; q((w / n * .25, .3, hh * (1.35 if door else 1)), (x, -d / 2 - .02, zz - (hh * .22 if door else 0)), (.035, .040, .055)); [q((w / n * .11, .34, hh), (x + s * w / n * .19, -d / 2 - .06, zz), np.array(sh) * (1 - .4 * ash)) for s in (-1, 1) if not door]
    return L
def _cube(): v = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]); return v, np.array([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
CUBE = _cube()
def cathedral(at, s=1, ash=0):
    L = []; c = (.72, .64, .50); [L.extend([(v * s + at, f, q) for v, f, q in house(5, 5, 17, c, 1, ash, 0)] if 0 else [((CUBE[0] * (4.4, 4.4, 17) + (x, 0, 8.5)) * s + at, CUBE[1], c), ((CUBE[0] * (5, 5, .7) + (x, 0, 17.2)) * s + at, CUBE[1], np.array(c) * 1.15), ((CUBE[0] * (3.2, 3.2, 4) + (x, 0, 19.4)) * s + at, CUBE[1], c), ((lambda v: v)(np.array([(-1.9, -1.9, 21.3), (1.9, -1.9, 21.3), (1.9, 1.9, 21.3), (-1.9, 1.9, 21.3), (0, 0, 24.2)]) + (x, 0, 0)) * s + at, np.array([(0, 1, 4, 4), (1, 2, 4, 4), (2, 3, 4, 4), (3, 0, 4, 4)]), (.16, .20, .24)), ((CUBE[0] * (1.3, .3, 3) + (x, -2.25, 12)) * s + at, CUBE[1], (.04, .045, .06)), ((CUBE[0] * (1.1, .3, 1.8) + (x, -1.65, 19.4)) * s + at, CUBE[1], (.04, .045, .06))]) for x in (-5.4, 5.4)]
    L += [((CUBE[0] * (6.6, 4, 12) + (0, .6, 6)) * s + at, CUBE[1], c), ((CUBE[0] * (2.4, .3, 5) + (0, -1.5, 2.5)) * s + at, CUBE[1], (.05, .045, .05)), ((np.array([(-3.3, -1.4, 12), (3.3, -1.4, 12), (0, -1.4, 15), (-3.3, 2.6, 12), (3.3, 2.6, 12), (0, 2.6, 15)], float)) * s + at, np.array([(0, 1, 2, 2), (3, 5, 4, 4), (0, 2, 5, 3), (1, 4, 5, 2)]), c)]; return L
def town(r, ash=0, seed=2, y=46, rows=5, x=(-46, 46), z0=1.2, church=1, ruin=0):
    def go():
        R = np.random.RandomState(seed); L = []
        for j in range(rows):
            X = x[0] - 4 + R.rand() * 3
            while X < x[1] + 4:
                w = R.uniform(4.2, 7.2); h = R.uniform(4.6, 9.0) * (1 + .06 * j); zz = z0 + 2.6 * j
                if not (church and j in (1, 2) and abs(X + w / 2 - 9) < 9): L += [(v + (X + w / 2, y + 6.4 * j, 0), f, c) for v, f, c in house(w, 5, h, WALLS[R.randint(6)], R.randint(99), ash, j < 4, zz)]
                X += w + R.uniform(.05, .7)
        if church: L += cathedral((9, y + 8.5, z0 + 2.2), .92, ash)
        return joinc(L)
    v, f, c = geo(('town', ash, seed, y, rows, x, church), go); obj('town', v, f, vcol('town', .95), c, parent=r)
def quay(r, y=44, z=1.2, x=(-70, 70)): box(r, (0, y + 20, z / 2 - .5), (150, 44, z + 1), flat('quay', (.50, .42, .29), .95), 1, .05)
def palm(par, at, h=9, seed=1, t=0):
    q = np.linspace(0, 1, 12); R = np.random.RandomState(seed); g = empty(par, at, (0, 0, seed * 50)); lines(g, [np.stack([1.4 * q ** 2, 0 * q, h * q], 1)], .20, flat('trunk', (.34, .235, .13)), 7); P_ = []; e = np.array((1.4, 0, h))
    for i in range(9): a = i * .7 + R.rand() * .3; l = h * .42 * R.uniform(.85, 1.1); d = .10 * math.sin(t * 1.6 + i); P_.append(e + np.stack([l * q * np.cos(a), l * q * np.sin(a), l * (.55 * q - 1.05 * q ** 2) + d * q], 1))
    V = []
    for p in P_: s = np.stack([-(p[-1] - p[0])[1] * np.ones(12), (p[-1] - p[0])[0] * np.ones(12), 0 * q], 1); s = s / np.linalg.norm(s[0]) * (.62 * np.sin(np.pi * (q * .92 + .05)) ** .6)[:, None]; v, f = grid(*np.stack([p - s, p + (0, 0, .28), p + s], 1).transpose(2, 0, 1)); V.append((v, f))
    many(g, 'frond', V, flat('frond', (.10, .235, .075), .9))
def ship(par, at, s=1, t=0, seed=0):
    """Three masted ship at anchor, sails furled"""
    g = empty(par, at, (0, 1.2 * math.sin(t * 1.1 + seed), seed * 20 - 10)); g.scale = (s,) * 3; (v, f), u, b, z, x = hullg(16, 2.4, 1.8, .8); obj('hull', v, f, flat('hull', (.055, .055, .075)), parent=g); obj('dk', *grid(np.stack([x, x], 1), np.stack([-b * .9, b * .9], 1), np.stack([z, z], 1) - .15), flat('deck', (.50, .36, .19)), parent=g); lines(g, [np.stack([x, s_ * b, z], 1) for s_ in (-1, 1)], .12, flat('rail', (.66, .55, .34)), 5); W_ = flat('spar', (.30, .19, .10))
    for mx, h in ((-4.4, 11), (.4, 12.5), (4.8, 10)):
        beam(g, (mx, 0, 0), (mx, 0, h), .22, m=W_, n=6)
        for q in (.45, .68, .88): l = h * .30 * (1.25 - q * .6); beam(g, (mx, -l, h * q), (mx, l, h * q), .14, m=W_, n=6); beam(g, (mx - .1, -l * .85, h * q - .22), (mx - .1, l * .85, h * q - .22), .26, m=flat('furl', (.70, .64, .50)), n=6)
        lines(g, [np.array([(mx, 0, h), (mx + d, s_ * 1.1, .6)]) for d in (-1.1, 1.1) for s_ in (-1, 1)], .035, flat('rig', (.10, .08, .07)), 3)
# ---------------------------------------------------------------- the cell: a vault of thick stone, its door towards the sea (-y)
CW, CH, CD = 13.0, 11.0, 26.0; DW, DZ = 3.9, 14.0; GW, GZ = 2.0, (9.75, 12.75)
def topz(x): return CH + 9.0 * np.sqrt(np.clip(1 - (x / CW) ** 2, 0, 1)) * .92
def cellgeo(ash, moss, cut):
    L = []; base = STONE_
    def sheet(X, Z, fn, keep, seed):
        e, i, i2 = courses(X.ravel(), Z.ravel(), 1.9, 3.3, seed, .13); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1); v, f = grid(*fn(X, Z, .30 * e.reshape(X.shape))); c = np.array(base) * (.72 + .52 * np.asarray(i))[:, None]; c = np.where((e < .35)[:, None], (.13, .115, .10), c); n = noise3(p, .35, 3)
        if moss: c = np.where((n > .30)[:, None], (.16, .25, .085), c)
        if ash: c = c * .62 + np.array((.28, .27, .26)) * .38
        f = f[keep(v[f].mean(1), X, Z)] if keep else f; L.append((v, f, c))
    U, B = np.meshgrid(np.linspace(-CW, CW, 330), np.linspace(0, 1, 260), indexing='ij'); Z = B * topz(U); sheet(U, Z, lambda X, Z_, e: (X, -e, Z_), lambda m, X, Z_: ~((np.abs(m[:, 0]) < DW) & (m[:, 2] < DZ)), 3)
    A, Y = np.meshgrid(np.linspace(0, 1, 420), np.linspace(0, CD, 220), indexing='ij'); s_ = A * (2 * CH + 34); xx = np.linspace(-CW, CW, 4001); zz = topz(xx); al = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xx), np.diff(zz)))]); tot = al[-1] + 2 * CH; s_ = A * tot; mid = np.clip(s_ - CH, 0, al[-1]); px = np.interp(mid, al, xx); pz = np.interp(mid, al, zz); pz = np.where(s_ < CH, s_, np.where(s_ > CH + al[-1], tot - s_, pz)); th = np.arctan2(pz - CH, px); nx = np.where(pz >= CH, np.cos(th), np.sign(px)); nz = np.where(pz >= CH, np.sin(th), 0); sheet(Y, s_, lambda X, Z_, e: (px + .3 * e * nx, X, pz + .3 * e * nz), None if cut is None else lambda m, X, Z_: m[:, 0] < cut, 5); return joinc(L)
def doorleaf(par, door=0, grate=1):
    g = empty(par, (-DW + .1, .9, 0), (0, 0, -door)); W_ = [flat('dr%d' % i, c_) for i, c_ in enumerate([(.24, .135, .065), (.29, .165, .080), (.20, .110, .055)])]; ir = flat('iron', (.060, .064, .080), .5); w = 2 * DW - .2
    for i in range(6):
        x0 = w * (i + .5) / 6; mid = abs(x0 - w / 2) < GW + .1; [box(g, (x0, 0, (a + b_) / 2), (w / 6 - .06, .55, b_ - a), W_[i % 3], i, .04) for a, b_ in (((.2, GZ[0]), (GZ[1], DZ - .2)) if mid else ((.2, DZ - .2),))]
    for z in (2.6, 7.6): box(g, (w / 2, -.36, z), (w - .3, .22, .85), ir, 2, .03); many(g, 'stud', [(ico(1, 2)[0] * .17 + (w * (k + .5) / 6, -.52, z), ico(1, 2)[1]) for k in range(6)], ir)
    for z in GZ: box(g, (w / 2, -.12, z), (2 * GW + .7, .95, .38), ir, 2, .03)
    for s_ in (-1, 1): box(g, (w / 2 + s_ * (GW + .12), -.12, sum(GZ) / 2), (.38, .95, GZ[1] - GZ[0]), ir, 2, .03)
    if grate: [beam(g, (w / 2 + x, -.15, GZ[0]), (w / 2 + x, -.15, GZ[1]), .24, m=ir, n=8) for x in (-1.12, 1.12)]
    ring = np.linspace(0, 2 * np.pi, 24); lines(g, [np.stack([w * .88 + .5 * np.cos(ring), -.55 + 0 * ring, 6.0 + .5 * np.sin(ring)], 1)], .10, ir, 6)
def cell(par, door=0, ash=0, moss=0, cut=None, frame=1, grate=1, closed=1):
    """Cell; foot at z = 0, front at y = 0. door: degrees open"""
    v, f, c = geo(('cell', ash, moss, cut), lambda: cellgeo(ash, moss, cut)); obj('cell', v, f, vcol('cell', .95), c, parent=par); D_ = flat('hole', (.012, .012, .020)); T = 3.6
    for x in (-DW, DW): box(par, (x, T / 2, DZ / 2), (.10, T, DZ), flat('jamb', (.17, .155, .14), .95), 1, .02)
    box(par, (0, T / 2, DZ), (2 * DW, T, .10), flat('jamb', (.17, .155, .14), .95), 1, .02)
    box(par, (0, 9, DZ / 2 + 1), (24, .2, DZ + 5), D_, 1, .02); box(par, (0, 5.5, .02), (24, 7, .1), D_, 1, .02)
    if frame: box(par, (0, -.35, DZ + .75), (2 * DW + 3.0, 1.3, 1.9), flat('lintel', (.47, .43, .35), .95), 3, .12); [box(par, (s_ * (DW + .62), -.30, DZ / 2), (1.25, 1.0, DZ), flat('lintel', (.47, .43, .35), .95), 4, .10) for s_ in (-1, 1)]
    if closed: doorleaf(par, door, grate)
    return par
def room(r, light_=1, w=11.5, d=20, y=0):
    """Inside the cell, looked at from the back towards the door is `flip`; this is the wall behind him"""
    def go():
        U, Z = np.meshgrid(np.linspace(-26, 26, 420), np.linspace(-1, 34, 300), indexing='ij'); e, i, i2 = courses(U.ravel(), Z.ravel(), 2.1, 3.9, 8, .13); c = np.array((.27, .245, .215)) * (.72 + .50 * np.asarray(i))[:, None]; c = np.where((e < .35)[:, None], (.075, .068, .065), c); v, f = grid(U, -.35 * e.reshape(U.shape), Z); return v, f, c
    v, f, c = geo('roomwall', go); obj('wall', v + (0, y, 0), f, vcol('cell', .95), c, parent=r)
    g = np.stack(np.meshgrid(np.linspace(-26, 26, 200), np.linspace(-22, 0, 90), indexing='ij'), -1); n = noise3(np.stack([g[..., 0].ravel(), g[..., 1].ravel(), 0 * g[..., 0].ravel()], 1), .5, 4).reshape(g.shape[:2]); v, f = grid(g[..., 0], g[..., 1] + y, .22 * n); obj('dirt', v, f, vcol('ground', .95), np.where((n > .25)[..., None], (.21, .165, .115), np.where((n > -.2)[..., None], (.165, .125, .088), (.125, .095, .070))).reshape(-1, 3), parent=r)
# ---------------------------------------------------------------- snakes (the lancehead of Martinique): olive brown with dark cross bands
def snake(par, at, a, t, L=9, s=1, seed=0):
    n, m = 110, 14; q = np.linspace(0, 1, n); x = 1.05 * np.sin(q * 11 - t * 6 + seed) * (.35 + .65 * np.sin(np.pi * np.clip(q * 1.1, 0, 1))); p = np.stack([x, -L * (1 - q), 0 * q], 1); R_ = .44 * np.clip(np.sin(np.pi * np.clip(q * .5 + .02, 0, 1)) ** .7, 0, 1) * (.42 + .58 * np.clip(np.sin(np.pi * np.clip(q, .02, .72) / .72), 0, 1) ** .5); hd = np.clip((q - .0) / .001, 0, 1); R_ = np.where(q < .075, .30 + .20 * np.sin(np.pi * q / .075), np.where(q < .10, .30, R_)); R_ = R_ * np.clip((1 - q) / .25, .06, 1)
    p[:, 1] = -L * (1 - q); p = p * (1, 1, 1); A = np.linspace(0, 2 * np.pi, m); d = np.gradient(p, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; sd = np.stack([d[:, 1], -d[:, 0], 0 * q], 1); X = p[:, None] + sd[:, None] * (R_[:, None] * np.cos(A)[None])[..., None] + np.array((0, 0, 1)) * (R_[:, None] * (.85 * np.sin(A)[None] + .85))[..., None]; bd = np.sin(q * 64) > .15; C = np.where(bd[:, None, None] & (np.sin(A)[None, :, None] > -.35), (.085, .062, .038), (.36, .285, .115)); C = np.where((np.sin(A)[None, :, None] < -.35), (.55, .47, .25), C); C = np.where((q < .06)[:, None, None], (.29, .215, .085), C); v, f = grid(X[..., 0], X[..., 1], X[..., 2]); g = empty(par, at, (0, 0, a)); g.scale = (s,) * 3; obj('snake', v, f, vcol('snake', .6), np.broadcast_to(C, X.shape).reshape(-1, 3), parent=g)
    b, bf = ico(1, 3); h = p[3]; obj('snh', b * (.50, .82, .33) + p[4] + (0, 0, .42), bf, flat('snh', (.29, .215, .085), .6), parent=g); many(g, 'eye', [(b * .085 + h + (s_ * .37, -.18, .62), bf) for s_ in (-1, 1)], flat('eye', (.70, .48, .05), .3)); k = .5 + .5 * math.sin(t * 13 + seed)
    if k > .3: hh = p[0] + (0, -.25, 0); lines(g, [np.array([hh + (0, 0, .36), hh + (0, -.55 * k, .34), hh + (s_ * .16 * k, -.85 * k, .36)]) for s_ in (-1, 1)], .035, flat('tongue', (.42, .03, .03)), 3)
def ashfall(r, t, n=260, box_=((-22, 22), (-14, 30), (0, 34)), v=5, s=.10, c=(.74, .70, .62), seed=3):
    R = np.random.RandomState(seed); q = R.rand(n, 4); b, f = ico(1, 1); z = box_[2][0] + ((q[:, 2] * 1.0 - t * v / (box_[2][1] - box_[2][0]) * (.6 + .6 * q[:, 3])) % 1) * (box_[2][1] - box_[2][0]); x = box_[0][0] + q[:, 0] * (box_[0][1] - box_[0][0]) + .8 * np.sin(t * 1.5 + q[:, 3] * 9); y = box_[1][0] + q[:, 1] * (box_[1][1] - box_[1][0]); lit(many(r, 'ash', [(b * s * (.6 + .9 * w) + (a, e, g), f) for a, e, g, w in zip(x, y, z, q[:, 3])], glow(c, 1.0)))

# ---------------------------------------------------------------- the street, the ruins, the paper, the ring
def street(r, ash=1., ruin=0, seed=4, y1=62):
    """A street of the town running up towards the mountain"""
    def go():
        R = np.random.RandomState(seed); L = []
        for sd in (-1, 1):
            y = -9.
            while y < y1:
                w = R.uniform(8, 12); h = R.uniform(12, 18); H = house(w, 9, h, WALLS[R.randint(6)], R.randint(99), ash, 1, 0)
                for v, f, c in H: q = v.copy(); q[:, 0], q[:, 1] = sd * (13.4 + v[:, 1] + 0), y + w / 2 + sd * v[:, 0] * 1.0; L.append((np.stack([sd * (13.6 - 0 * v[:, 0]) + sd * v[:, 1], y + w / 2 + v[:, 0], v[:, 2]], 1), f, c))
                y += w + .25
        return joinc(L)
    v, f, c = geo(('street', ash, seed), go); obj('town', v, f, vcol('town', .95), c, parent=r)
    def col(X, Y, Z): e, i, i2 = courses(X.ravel(), Y.ravel(), 1.3, 1.9, 5, .12); k = np.where((e < .4)[:, None], np.array((.16, .15, .14)), np.array((.40, .385, .36)) * (.8 + .35 * np.asarray(i))[:, None]); n = noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .3, 6); return np.where((n + ash * .9 > .55)[:, None], (.50, .48, .45), k)
    ground(r, lambda x, y: .25 * noise3(np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1), .3, 6).reshape(x.shape) * ash, col, (-10, 10), (-14, 90), (260, 420))
def rubble(r, n=240, x=(-40, 40), y=(-6, 60), seed=3, s=(.4, 1.9), keep_=None):
    R = np.random.RandomState(seed); L = []
    for i in range(n):
        a, b_ = R.uniform(*x), R.uniform(*y)
        if keep_ and not keep_(a, b_): continue
        q = R.uniform(*s); an = R.rand() * 3; v = CUBE[0] * (q * 1.5, q, q * .8); v = v @ np.array([(math.cos(an), math.sin(an), .25), (-math.sin(an), math.cos(an), .15), (-.2, .1, 1)]); L.append((v + (a, b_, q * .28), CUBE[1], np.array((.30, .285, .27)) * R.uniform(.6, 1.25)))
    v, f, c = joinc(L); obj('rub', v, f, vcol('town', .95), c, parent=r)
def broken(r, L):
    """What is left of the houses: walls with a torn top and empty windows. L = [(x, y, width, height, seed)]"""
    O = []
    for x, y, w, h, sd in L:
        X, B = np.meshgrid(np.linspace(-w / 2, w / 2, 90), np.linspace(0, 1, 60), indexing='ij'); R = np.random.RandomState(sd); top = h * np.clip(.62 + .38 * np.sin(X / w * R.uniform(4, 9) + sd) + .10 * noise3(np.stack([X.ravel() * .8, 0 * X.ravel(), 0 * X.ravel()], 1), 1.4, sd).reshape(X.shape) * 2, .12, 1.1); Z = B * top; e, i, i2 = courses(X.ravel(), Z.ravel(), 1.1, 2.0, sd, .08); c = np.array((.34, .315, .29)) * (.62 + .6 * np.asarray(i))[:, None]; c = np.where((e < .35)[:, None], (.12, .11, .11), c)
        nw = max(1, int(w / 4)); hole = np.zeros(X.size, bool)
        for k in range(nw):
            for zz in (h * .24, h * .62): hole |= (np.abs(X.ravel() - (-w / 2 + w * (k + .5) / nw)) < .85) & (np.abs(Z.ravel() - zz) < h * .115)
        v, f = grid(X, 0 * X, Z); f = f[~hole[f].any(1)]; n = len(v); O += [(v + (x, y, 0), f, c), (v + (x, y + .9, 0), f, c * .5)]; t_ = np.arange(90) * 60 + 59; O.append((np.concatenate([v[t_], v[t_] + (0, .9, 0)]) + (x, y, 0), np.array([(k, k + 1, k + 91, k + 90) for k in range(89)]), (.42, .40, .37)))
    v, f, c = joinc(O); obj('ruin', v, f, vcol('cell', .95), c, parent=r)
def ashground(r, fn=lambda x, y: 0 * x, c0=(.33, .315, .30), x=(-70, 70), y=(-20, 130)):
    def col(X, Y, Z): n = noise3(np.stack([X.ravel(), Y.ravel() * .5, 0 * X.ravel()], 1), .22, 6); return np.where((n > .25)[:, None], np.array(c0) * 1.25, np.where((n > -.2)[:, None], c0, np.array(c0) * .72))
    return ground(r, lambda x_, y_: fn(x_, y_) + .35 * noise3(np.stack([x_.ravel(), y_.ravel(), 0 * x_.ravel()], 1), .25, 3).reshape(x_.shape), col, x, y)
def printed(par, w, h, L, bg=(.74, .68, .54), z=0):
    """A printed sheet facing -y, middle at the origin. L = [(words, x, z, size, colour, font)]"""
    v, f = block((w, .06, h), 2, 20, .02, .01); obj('sheet', v, f, flat('sheet%s' % (bg,), bg, .95), parent=par)
    for s_, x, zz, size, c, fo in L: o = text(par, s_, (x, -.06, zz), size, c); o.data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', fo), check_existing=True)
def bars_(par, L, c=(.10, .09, .09)): many(par, 'type', [(CUBE[0] * (w, .02, h) + (x, -.05, z), CUBE[1]) for x, z, w, h in L], flat('type', c))

def tent_(r, e=1):
    """Inside a circus tent: striped canvas, lamps, a ring of sawdust, people on the benches"""
    A, B = np.meshgrid(np.linspace(-1.25, 1.25, 500), np.linspace(0, 1, 60), indexing='ij'); R_ = 58 * (1 - .86 * np.clip((B - .32) / .68, 0, 1)); Z = np.where(B < .32, B / .32 * 17, 17 + 40 * ((B - .32) / .68) ** .85); v, f = grid(R_ * np.sin(A), R_ * np.cos(A) + 2, Z); k = np.floor(A.ravel() / .105).astype(int) % 2; kf = k[f[:, 0]] > 0; dz = v[f[:, 0], 2] > 30; [lit(obj('canvas', v, f[m], glow(c, 1.0), parent=r)) for m, c in ((kf & ~dz, (.50, .055, .032)), (~kf & ~dz, (.70, .60, .42)), (kf & dz, (.30, .030, .025)), (~kf & dz, (.46, .37, .25)))]
    ground(r, lambda x, y: 0 * x, lambda X, Y, Z: (lambda n: np.where((n > .2)[:, None], (.66, .47, .23), (.55, .375, .175)))(noise3(np.stack([X.ravel(), Y.ravel() * .5, 0 * X.ravel()], 1), .4, 2)), (-60, 60), (-30, 70)); a = np.linspace(-1.75, 1.75, 90); v, f = tubes(np.stack([24 * np.sin(a), 24 * np.cos(a) - 2, 0 * a + .8], 1)[None], np.full((1, 90), 1.0), 10); obj('ring', v, f, flat('ringc', (.60, .055, .030)), parent=r); lines(r, [np.stack([24 * np.sin(a), 24 * np.cos(a) - 3.0, 0 * a + 1.35], 1)], .16, flat('gold', (.72, .50, .12)), 6)
    R = np.random.RandomState(4); b, f = ico(1, 3); H, S, C = [], [], []
    for j in range(5):
        for a in np.arange(-1.0, 1.0, .078): q = a + R.uniform(-.012, .012) + .035 * (j % 2); d = 29 + 4 * j; p = np.array((d * math.sin(q), d * math.cos(q), 3.4 + 2.3 * j)); H.append((b * (.92, .92, 1.1) + p + (0, 0, 1.7), f, [(.62, .37, .25), (.50, .29, .19), (.66, .42, .31)][R.randint(3)])); S.append((b * (1.55, 1.0, 1.7) + p + (0, 0, -.9), f, [(.09, .10, .14), (.17, .12, .10), (.10, .17, .19), (.24, .20, .16)][R.randint(4)])); C.append((b * (1.02, 1.02, .55) + p + (0, 0, 2.55), f, [(.05, .045, .05), (.13, .085, .05), (.30, .24, .15)][R.randint(3)]))
    v, f, c = joinc(H + S + C); obj('crowd', v, f, vcol('crowd', .95), c, parent=r)
def drum(par, h=2.2, w=4.2): v, f = lathe([(.001, 0), (w, 0), (w, .3), (w - .25, .35), (w - .25, h - .35), (w, h - .3), (w, h), (.001, h)], 60); a = np.arctan2(np.array(v)[:, 1], np.array(v)[:, 0]); z = np.array(v)[:, 2]; c = np.where(((z < .34) | (z > h - .34))[:, None], (.72, .50, .12), np.where((np.floor(a * 14 / np.pi / 2 * 2).astype(int) % 2 > 0)[:, None], (.10, .20, .42), (.74, .66, .50))); obj('drum', v, f, vcol('drum', .8), c, parent=par)
