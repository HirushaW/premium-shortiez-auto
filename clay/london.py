"""London in 1665: clothes, hats, a house front with a real door, a room, animals, the dead cart."""
import os
from town import *; from stone import *; from film import *
LINEN = (.56, .51, .42)
# ---------------------------------------------------------------- people
def collar_geo(w=1.0, big=0):
    """A falling band: a flat linen collar over the shoulders, open in front"""
    f = P.Field([-1.7, -1.35, -2.75], [1.7, 1.45, -1.25], .026); X, Y, Z = f.x, f.y, f.z; a = np.arctan2(X, -(Y - .14)); f.add(f.ell((0, .15, -2.72), (1.335 * w, .885, 1.12)), .1, LINEN); f.add(f.path([(-.55, .22, -1.80), (0, .62, -1.70), (.55, .22, -1.80), (.42, -.36, -2.00), (0, -.56, -2.10), (-.42, -.36, -2.00), (-.55, .22, -1.80)], [.17] * 7), .12)
    hem = -(Z + 2.42 + .16 * big - .10 * np.cos(a) + .012 * np.sin(a * 40)); f.d = P.smax(f.d, hem, .03); f.d = P.smax(f.d, np.abs(X) - 1.12 * w, .06).astype(np.float32); inn = f.ell((0, .15, -2.80), (1.27 * w, .83, 1.10)); f.cut(inn, .03); f.cut(f.cap((0, .16, -1.2), (0, .16, -2.3), .50, .53), .03); f.cut(f.path([(0, -.55, -2.02), (0, -1.0, -2.75)], [.02, .13]), .03); f.d = (f.d + .006 * np.sin(a * 21 + 3 * np.sin(Z * 4))).astype(np.float32); return f.mesh()
def hatm(c): m = Mat('felt', c, rough=.95); m.b.inputs['Sheen Weight'].default_value = .5; m.mul(m.ramp(m.noise(1.6, 5, .65), [(.32, (.6, .56, .5)), (.66, (1.15, 1.12, 1.1))])); m.bump(m.noise(40, 4, .7), .35, .012); m.bump(m.noise(2.5, 3), .3, .05); return m.m
def hat(par, c=(.030, .024, .020), tall=1.75, brim=1.72, tilt=(-4, 0, 0), feather=None):
    """The tall felt hat of the time, with a ribbon and a buckle"""
    g = empty(par, (0, .13, .50), tilt); H = mat('felt%s' % (c,), lambda: hatm(c)); v, f = lathe([(.93, -.02), (1.0, .02), (brim, .06), (brim + .05, .10), (brim, .15), (1.06, .13), (1.03, .18), (.98, .6), (.86, tall * .8), (.80, tall * .97), (.70, tall), (.3, tall + .03), (.001, tall + .02)], 72); v = np.array(v, float); r = np.hypot(v[:, 0], v[:, 1]); a = np.arctan2(v[:, 1], v[:, 0]); v[:, 2] += np.clip((r - 1.0) / (brim - 1), 0, 1) ** 1.5 * (.16 * np.cos(2 * a) + .05 * np.sin(3 * a + 1)); v[:, 1] *= 1.10; v = v + (.03 * noise3(v, 1.7, 3))[:, None] * (1, 1, .6); obj('hat', v, f, H, parent=g)
    v, f = lathe([(1.045, .20), (1.075, .22), (1.045, .50), (1.02, .52)], 72); obj('band', v * (1, 1.10, 1), f, mat('ribbon', lambda: Mat('ribbon', (.010, .009, .010), rough=.35).m), parent=g)
    for a, b in (((-.17, .20), (.17, .20)), ((.17, .20), (.17, .52)), ((.17, .52), (-.17, .52)), ((-.17, .52), (-.17, .20))): beam(g, (a[0], -1.17 + .05 * (a[1] - .2), a[1]), (b[0], -1.17 + .05 * (b[1] - .2), b[1]), .05, m=mat('brass', brass), n=5)
    return g
def darkm(): m = Mat('dark', (.001, .0008, .0006), rough=1); m.b.inputs['Specular IOR Level'].default_value = 0; return m.m
def brass(): m = Mat('brass', (.62, .42, .14), rough=.32, metal=1); m.mul(m.ramp(m.noise(6, 5, .7), [(.36, (.45, .36, .24)), (.6, (1, 1, 1))])); m.bump(m.noise(18, 4), .3, .006); return m.m
def gown(par, col, hem=-10.45, seed=0):
    def go():
        n, k = 160, 30; a = np.linspace(0, 2 * np.pi, n, endpoint=False); z = np.linspace(-4.35, hem, k); q = (np.linspace(0, 1, k))[None]; r = 1.06 + 1.45 * q ** .75; fold = (.13 * np.sin(a * 11 + seed) + .07 * np.sin(a * 17 + 2 + seed) + .05 * np.sin(a * 5 + seed * 2))[:, None] * np.clip(q * 3, 0, 1) * (.55 + .6 * q); r = r + fold; X = r * np.sin(a)[:, None]; Y = .12 - r * .90 * np.cos(a)[:, None]; V = np.stack([X, Y, np.broadcast_to(z, X.shape)], 2).reshape(-1, 3); i = np.arange(n * k).reshape(n, k); j = np.roll(i, -1, 0); return V, np.stack([i[:, :-1], i[:, 1:], j[:, 1:], j[:, :-1]], -1).reshape(-1, 4)
    v, f = geo(('gown', hem, seed), go); return obj('gown', v, f, mat('gown%s' % (col,), lambda: cloth_mat('gown', col, 40)), parent=par)
def londoner(par, mood, arms, hands, legs=None, who={}, hair=(1.7, .10, .032, 1500), hcol=(.045, .022, .010), brd=None, skin=P.SKIN, iris=(.10, .16, .14), cloth=(.08, .10, .13), hose=(.20, .18, .15), hat_=None, coif=0, band=1, cuffs=1, buttons=1, skirt=None, belt=(.035, .022, .014), headkw={}, body={}, seed=1, stubble=0, fat=0):
    """A Londoner of 1665. Returns the head's empty. hair None = all under the coif"""
    who = dict(who, skin=skin); p = P.face(mood) if not isinstance(mood, dict) else mood; hk = dict(dict(hood=0, coif=coif, hair=hcol, stubble=stubble, who=who, iris=iris, dirt=.10), **headkw)
    g = person(par, p, arms, legs, hands, cloth, hk, dict(dict(patches=0, sleeve=.86, hose=hose, purse=0, belt=belt, fat=fat), **body), skin); H = mat('lock%s' % (hcol,), lambda: hair_mat(hcol))
    if hair:
        a, b = geo('cap', lambda: cap_((0, 0, 0))); obj('cap', a * (1.012, 1.012, 1.0), b, H, parent=g); a, b = geo('locks%s%d' % (hair, seed), lambda: locks(hair, seed)); obj('locks', a, b, H, parent=g)
        if hair[0] < 1.1: a, b = geo('nap%s' % (hair,), lambda: nap(hair[2])); obj('nap', a, b, H, parent=g)
    if brd:
        root = geo('beard%s%s' % (sorted(who.items()), brd), lambda: beard(who, *brd)); hm = [o for o in g.children if o.name.startswith('head')][0].data; tv = np.empty(len(hm.vertices) * 3, np.float32); hm.vertices.foreach_get('co', tv); tv = tv.reshape(-1, 3); a, b = grow(root, p['open'] * .24 + p['jaw'] * .1, cKDTree(tv), tv); obj('beard', a, b, H, parent=g)
    L = mat('band', lambda: cloth_mat('band', LINEN, 80, .25))
    if band: v, f, c = geo(('collar', band, fat), lambda: collar_geo(1 + .35 * fat, band - 1)); obj('collar', v, f, L, parent=par)
    if cuffs:
        for s, (w, hint), (kw, _) in zip((-1, 1), arms, hands):
            if kw is None: continue
            S = np.array([s * 1.22 * (1 + .35 * fat), .15, -2.25]); w = np.array(w, float); e = P.elbow(S, w, hint); u = unit(w - e); c = w - u * .30; v, f = lathe([(.24, .24), (.36, .25), (.47, .14), (.555, -.30), (.56, -.38), (.50, -.39), (.38, -.05), (.24, .14)], 40); v = np.array(v, float); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1 + .035 * np.sin(a * 9))[:, None]; q = empty(par, tuple(c)); q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = Vector(tuple(u)).to_track_quat('Z', 'X'); obj('cuff', v, f, L, parent=q)
    if buttons:
        bm = [o for o in par.children if o.name.startswith('body')][-1].data; tv = np.empty(len(bm.vertices) * 3, np.float32); bm.vertices.foreach_get('co', tv); tv = tv.reshape(-1, 3); tv = tv[(np.abs(tv[:, 0]) < .10) & (tv[:, 1] > -1.12)]; bv, bf = ico(.075, 3)
        for z in np.arange(-2.78, -4.25, -.27): q = tv[np.abs(tv[:, 2] - z) < .08]; y = q[:, 1].min() if len(q) else -.7; o = obj('button', bv * (1, .7, 1), bf, mat('brass', brass), parent=par); o.location = (0, y - .02, z)
    if legs and not skirt:   # leather shoes
        me = [o for o in par.children if o.name.startswith('body')][-1].data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); at = me.color_attributes[0]; c = np.empty(n * 4, np.float32); at.data.foreach_get('color', c); c = c.reshape(-1, 4)
        for q, _ in legs: w = (v[:, 2] < q[2] + .62 + .05 * np.sin(v[:, 0] * 9)) & (np.linalg.norm(v - np.array(q), axis=1) < 1.6); c[w, :3] = (.032, .020, .013)
        at.data.foreach_set('color', c.ravel())
    if skirt: gown(par, skirt if isinstance(skirt, tuple) else cloth, seed=seed)
    if hat_ is not None: hat(g, **hat_)
    return g
# ---------------------------------------------------------------- the house front
def ironm2(): return mat('iron', iron_mat)
def redm(): m = Mat('red', (.50, .022, .014), rough=.34, attr=False); m.b.inputs['Coat Weight'].default_value = .5; m.mul(m.ramp(m.noise(2.4, 5, .7), [(.32, (.55, .5, .5)), (.62, (1.15, 1.1, 1.1))])); m.bump(m.noise(9, 4, .7, stretch=(1, 1, .16)), .7, .03); return m.m
def stroke(par, a, b, w, k=1, seed=0, y=-.05):
    """One brush stroke of thick paint, from a to b, painted up to k. Flat on the door (x, z)"""
    if k <= 0: return
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); u = (b - a) / L; n = np.array([-u[1], u[0]]); N, W = 90, 26; s = np.linspace(0, k, N) * L; t = np.linspace(-1, 1, W); S, T = np.meshgrid(s, t, indexing='ij'); e = w * (1 + .07 * np.sin(S * 3 + seed) + .05 * np.sin(S * 9 + 2 * seed)) ; rag = .16 * np.abs(np.sin(T * 9 + seed)) + .08 * np.sin(T * 23 + seed); S2 = np.where(S > k * L - .4, S + rag * np.clip((S - k * L + .4) / .4, 0, 1), S); S2 = S2 - rag * np.clip((.3 - S) / .3, 0, 1); q = a[None, None] + S2[..., None] * u + (T * e)[..., None] * n
    h = .055 * (1 - np.abs(T) ** 5) * np.clip(np.minimum(S, k * L - S + .02) / .10, 0, 1) + .012 * np.sin(T * 31 + 1.5 * np.sin(S * 2)) * (1 - T ** 4); V = np.stack([q[..., 0], y - np.maximum(h, -.01), q[..., 1]], 2).reshape(-1, 3); i = np.arange(N * W).reshape(N, W); F_ = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); obj('paint', V, F_, mat('red', redm), parent=par)
def run_(par, x, z, l, r=.05, y=-.07):   # a run of paint
    if l <= 0: return
    q = np.linspace(0, 1, 14); P_ = np.stack([x + .02 * np.sin(q * 6 + x * 9), np.full(14, y), z - l * q], 1); v, f = tubes(P_[None], (r * (.55 + .2 * q + .7 * np.exp(-((q - .93) / .07) ** 2)))[None], 10); obj('run', v * (1, 1, 1), f, mat('red', redm), parent=par)
def paperm(): m = Mat('paper', (.62, .53, .37), rough=.85); m.mul(m.ramp(m.noise(1.4, 6, .7), [(.30, (.72, .62, .48)), (.6, (1.05, 1.04, 1.0))])); m.bump(m.noise(3, 4), .35, .03); m.bump(m.noise(60, 3), .2, .004); return m.m
def text(par, s, loc, size, col=(.018, .013, .010), rot=(90, 0, 0), ext=.001):
    c = bpy.data.curves.new('t', 'FONT'); c.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'IMFell.ttf'), check_existing=True); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.space_line = .92; c.extrude = ext; o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; c.materials.append(mat('ink%s' % (col,), lambda: Mat('ink', col, rough=.7).m)); return o
def bill(par, x, z, w=3.0, h=1.75, y=-.10):
    """The printed prayer nailed over the cross"""
    g = empty(par, (x, y, z), (0, 0, 0)); q = np.linspace(-1, 1, 24); X, Z = np.meshgrid(q, q, indexing='ij'); c = .10 * np.clip(np.abs(X) - .7, 0, 1) * (Z < 0) * -Z ; V = np.stack([X * w / 2 * (1 + .008 * np.sin(Z * 21)), -c, Z * h / 2 * (1 + .012 * np.sin(X * 17))], 2).reshape(-1, 3); i = np.arange(576).reshape(24, 24); obj('paper', V, np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), mat('paper', paperm), parent=g); text(g, 'Lord have mercy\nupon us', (0, -.022, .02), .46)
    for s in (-1, 1): v, f = ico(.055, 2); obj('nail', v + (s * w * .46, -.05, h * .42), f, ironm2(), parent=g)
def door(par, ang=0, cross=1, paper=1, lock=1, W=5.2, H=11.6, runs=1, ring=1):
    """Hinged at the left post; ang > 0 opens inwards. Planks, straps, nails; the cross is a foot long"""
    g = empty(par, (-W / 2, 0, 0), (0, 0, ang)); n = 5; D = mat('door', lambda: wood_mat('door', (.105, .058, .030), .75, (9, 9, .7)))
    for i in range(n): beam(g, ((i + .5) * W / n, .2, .12), ((i + .5) * W / n, .2, H), W / n * .975, .36, D, i, 16)
    v = np.array([(.05, .34, .1), (W - .05, .34, .1), (W - .05, .34, H), (.05, .34, H)], float); obj('back', v, np.array([[0, 1, 2, 3]]), mat('dark', lambda: darkm()), parent=g)
    for z in (H * .16, H * .86):
        v, f = block((W * .86, .10, .46), 5, 12, .04, .015); obj('strap', v + (W * .43, -.03, z), f, ironm2(), parent=g)
        for i in range(n): v, f = ico(.105, 3); obj('nail', v * (1, .7, 1) + ((i + .5) * W / n - .02, -.10, z), f, ironm2(), parent=g)
    if ring:
        q = np.linspace(0, 2 * np.pi, 40); v, f = tubes(np.stack([W * .86 + .30 * np.sin(q), -.16 - .04 * np.cos(q), H * .47 - .30 + .30 * np.cos(q)], 1)[None], np.full((1, 40), .055), 10); obj('ring', v, f, ironm2(), parent=g); v, f = ico(.17, 3); obj('boss', v * (1, .7, 1) + (W * .86, -.05, H * .47 + .02), f, ironm2(), parent=g)
    if cross:
        cz = H * .575; cx = W / 2; stroke(g, (cx, cz + 1.28), (cx, cz - 1.28), .26, min(1, cross * 2), 1); stroke(g, (cx - .92, cz + .36), (cx + .92, cz + .36), .25, min(1, cross * 2 - 1), 4, -.07)
        if runs and cross >= .5: k = min(1, (cross - .5) * 2) if cross < 1 else 1; run_(g, cx + .08, cz - 1.25, .75 * k * runs); run_(g, cx - .12, cz - 1.25, .38 * k * runs, .04)
        if runs and cross >= 1: run_(g, cx - .72, cz + .14, .50 * runs, .042); run_(g, cx + .62, cz + .14, .30 * runs, .038)
    if paper: bill(g, W / 2, H * .575 + 2.55)
    if lock: v, f = block((1.5, .12, .34), 8, 10, .04, .012); obj('hasp', v + (W - .35, -.08, H * .36), f, ironm2(), parent=g); padlock(empty(g, (W - .15, -.20, H * .36)), 0)
    return g
def padlock(par, op=0, key=0, s=1.0):
    """Iron padlock hanging from its staple; op = how far the shackle is up"""
    g = empty(par); g.scale = (s,) * 3; I = ironm2()
    def body_():
        f = P.Field([-.75, -.35, -1.55], [.75, .35, .1], .03); X, Y, Z = f.x, f.y, f.z; w = .50 - .13 * np.clip((-Z - .75) / .7, 0, 1) ** 2; q = P.smax(P.smax(np.abs(X) - w, np.abs(Z + .85) - .52, .12), np.abs(Y) - .19, .08); f.d = q.astype(np.float32); f.c = np.broadcast_to(np.float32((.1, .1, .1)), f.d.shape + (3,)).copy(); f.has = True; f.add(f.ell((0, -.17, -.82), (.17, .07, .24)), .02); f.cut(f.cap((0, -.40, -.78), (0, .0, -.78), .045), .01); f.cut(f.path([(0, -.3, -.80), (0, -.3, -.92)], [.028, .028]), .01); return f.mesh()[:2]
    v, f = geo('padlock', body_); obj('lock', v, f, I, parent=g); q = np.linspace(0, np.pi, 26); x = .29 * np.cos(q); z = -.12 + .30 * np.sin(q) + op * .34; pts = np.concatenate([[(.29, 0, -.5 + op * .30)], np.stack([x, 0 * x, z], 1), [(-.29, 0, -.42 + op * .34)]]); v, f = tubes(pts[None], np.full((1, 28), .075), 12); e = empty(g, (0, 0, 0)); obj('shackle', v, f, I, parent=e)
    if key: k = empty(g, (0, -.30 - .5 * (1 - min(key, 1)), -.80), (0, 90 * max(0, key - 1), 0)); keyshape(k)
    return g
def keyshape(g):
    I = mat('brass', brass); beam(g, (0, .25, 0), (0, -.95, 0), .10, m=I, n=8); q = np.linspace(0, 2 * np.pi, 30); v, f = tubes(np.stack([.24 * np.cos(q), -1.17 + .24 * np.sin(q), 0 * q], 1)[None], np.full((1, 30), .055), 10); obj('bow', v, f, I, parent=g); beam(g, (0, .12, 0), (0, .12, -.22), .07, .16, m=I, n=4)
def lattice(par, w, h, lit=0, y=-.12):
    """Small leaded panes"""
    def gl(): m = Mat('glass', (.05, .07, .075), rough=.12); m.bump(m.noise(1.5, 3), .5, .06); return m.m
    v = np.array([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], float); obj('pane', v, np.array([[0, 1, 2, 3]]), mat('glow', glow) if lit else mat('glass', gl), parent=par); I = mat('lead', lambda: Mat('lead', (.06, .06, .065), rough=.5, metal=.6).m); n = int(w / .55); d = w / n
    for i in range(-int(h / d) - 1, n + 1):
        for s in (-1, 1):
            a = np.array([(-w / 2 + i * d) * s, -h / 2]); L = [q for q in np.linspace(0, h, 40) if abs(a[0] + s * q) <= w / 2 + 1e-6]
            if len(L) > 1: beam(par, (a[0] + s * L[0], -.02, -h / 2 + L[0]), (a[0] + s * L[-1], -.02, -h / 2 + L[-1]), .05, m=I, n=3)
def front(par, lit=0, ang=0, W=5.2, H=11.6, **kw):
    """House front with the door at x = 0: oak frame, plaster, a window, a step, cobbles"""
    r = par; D = mat('dark', lambda: darkm()); v, f = block((9, .3, 16), 1, 4, 0, .01); obj('bk', v + (0, 9, 7), f, D, parent=r); [obj('bk', *((lambda a: (a[0] + (x, 5, 7), a[1]))(block((.3, 9, 16), 1, 4, 0, .01))), D, parent=r) for x in (-4.3, 4.3)]; v, f = block((9, 9, .3), 1, 4, 0, .01); obj('bk', v + (0, 5, 12.6), f, D, parent=r); obj('bk', v + (0, 5, -.05), f, D, parent=r)
    O = mat('oak', oak); pm = mat('plaster', lambda: plaster(0))
    for x0, x1, z0, z1, k in ((-16, -W / 2 - .5, 0, 19, 1), (W / 2 + .5, 16, 0, 19, 2), (-W / 2 - .5, W / 2 + .5, H + .6, 19, 3)): v, f = block((x1 - x0, 1.2, z1 - z0), k, 30, .05, .10); obj('pl', v + ((x0 + x1) / 2, .75, (z0 + z1) / 2), f, pm, parent=par)
    for s in (-1, 1): beam(par, (s * (W / 2 + .48), .05, 0), (s * (W / 2 + .48), .05, 19), 1.0, .9, O, 3 + s, 24)
    beam(par, (-W / 2 - .9, 0, H + .55), (W / 2 + .9, 0, H + .55), 1.05, 1.0, O, 7, 16); beam(par, (-16, .0, 16.2), (16, .0, 16.2), 1.2, 1.0, O, 8, 40)
    for x in (-8.6, 8.6, -14, 14): beam(par, (x, .05, 0), (x, .05, 19), .95, .8, O, int(x) + 20, 24)
    for a, b in (((-7.9, 5.3), (-3.6, 5.3)), ((3.6, 5.3), (7.9, 5.3)), ((3.6, .3), (8.0, 5.0)), ((-8.0, .3), (-3.6, 5.0)), ((-13.4, 6.3), (-9, 6.3)), ((9, 6.3), (13.4, 6.3))): beam(par, (a[0], .1, a[1]), (b[0], .1, b[1]), .8, .7, O, int(abs(a[0] * 3)), 14)
    lattice(empty(par, (-5.85, .10, 9.0)), 3.3, 4.6, lit); 
    for x in (-7.6, -4.1): beam(par, (x, -.02, 6.5), (x, -.02, 11.5), .45, .5, O, 5, 10)
    for z in (6.55, 11.4): beam(par, (-7.9, -.05, z), (-3.8, -.05, z), .45, .6, O, 6, 10)
    v, f = block((W + 2.6, 2.6, .8), 41, 22, .16, .07); obj('step', v + (0, -1.0, .1), f, mat('stone', stone_mat), np.tile((.17, .155, .135), (len(v), 1)), parent=par); v, f = block((60, 40, .4), 3, 12, .01, .05); obj('earth2', v + (0, -14, -.30), f, mat('earth', lambda: Mat('earth', (.018, .013, .009), rough=.6).m), parent=par); cobbles(par, -15, 15, -16, -1.0, 5, dip=0, sub=3); return door(par, ang, W=W, H=H, **kw)
# ---------------------------------------------------------------- the room
def room(par, w=20, d=16, h=15, shutter=1):
    """Inside: floorboards, plaster between posts, a low ceiling with beams. Back wall at y = 0, open to the front"""
    O = mat('oak', oak); pm = mat('plaster2', lambda: plaster(1)); B = [mat('fl%d' % i, lambda: wood_mat('fl%d' % i, ((.12, .068, .036), (.095, .052, .028), (.14, .080, .042))[i], .7, (9, .7, 9))) for i in range(3)]
    for i in range(int(w / 1.5) + 1): x = -w / 2 + i * 1.5; beam(par, (x, -d, -.2), (x, .2, -.2), 1.46, .4, B[(i * 7) % 3], i, 14)
    v, f = block((w, 1, h), 1, 34, .05, .10); obj('pl', v + (0, .5, h / 2), f, pm, parent=par)
    for s in (-1, 1): v, f = block((1, d, h), 2 + s, 30, .05, .10); obj('pl', v + (s * (w / 2 + .5), -d / 2, h / 2), f, pm, parent=par)
    for x in (-w / 2 + .4, -w / 6, w / 6, w / 2 - .4): beam(par, (x, -.05, 0), (x, -.05, h), 1.0, .7, O, int(x * 3) + 40, 20)
    for z in (.4, h * .52, h - .6): beam(par, (-w / 2, -.1, z), (w / 2, -.1, z), .85, .6, O, int(z) + 9, 26)
    for y in np.arange(-d + 1, 0, 3.4): beam(par, (-w / 2, y, h - .4), (w / 2, y, h - .4), .95, 1.0, O, int(-y) + 3, 24)
    v, f = block((w, d, .4), 9, 20, .03, .05); obj('ceil', v + (0, -d / 2, h + .3), f, pm, parent=par)
def candle(par, t, s=1, e=260, h=1.1, sh=.12):
    g = empty(par); g.scale = (s,) * 3; v, f = lathe([(.001, .02), (.52, .02), (.58, .09), (.50, .10), (.16, .10), (.15, .36), (.19, .38), (.19, .30)], 30); obj('stick', v, f, mat('brass', brass), parent=g); v, f = lathe([(.15, .1), (.145, h), (.11, h + .05), (.001, h - .02)], 20); v = np.array(v, float); obj('wax', v * (1, 1, 1) + (.012 * noise3(v, 5, 1))[:, None] * (1, 1, 0), f, mat('wax', lambda: Mat('wax', (.78, .66, .42), rough=.4, sss=.6).m), parent=g); beam(g, (0, 0, h), (.01, 0, h + .13), .025, m=mat('ink', lambda: Mat('ink', (.01, .01, .01)).m), n=3)
    def fl(): m = Mat('flame', (1, .6, .2)); m.b.inputs['Emission Color'].default_value = (1, .55, .16, 1); m.b.inputs['Emission Strength'].default_value = 26; return m.m
    k = flick(t); w = .03 * math.sin(t * 7); v, f = lathe([(.002, .04), (.055, .12), (.06, .20), (.035, .34), (.002, .50 * k)], 14); v = np.array(v, float); v[:, 0] += w * (v[:, 2] / .5) ** 2; o = obj('flame', v + (0, 0, h), f, mat('flame', fl), parent=g); o.visible_shadow = False; l = light('POINT', (w, -.02, h + .30), e=e * k, col=(1, .56, .24), size=sh); l.parent = g; return g
def table(par, w=6, d=3, h=4.2):
    B = mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (.7, 9, 9)))
    for i in range(3): beam(par, (-w / 2, (i - 1) * d / 3, h), (w / 2, (i - 1) * d / 3, h), d / 3 * .985, .30, B, i + 3, 16)
    for x in (-1, 1):
        for y in (-1, 1): v, f = lathe([(.26, 0), (.30, .1), (.20, .5), (.32, 1.4), (.20, 2.4), (.30, 3.2), (.30, h - .15)], 20); obj('leg', v + (x * (w / 2 - .5), y * (d / 2 - .4), 0), f, B, parent=par)
def stool(par, h=2.9):
    B = mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (.7, 9, 9))); v, f = lathe([(.001, h), (1.0, h), (1.06, h - .08), (1.0, h - .30), (.001, h - .30)], 30); obj('seat', v, f, B, parent=par)
    for a in (.5, 2.6, 4.7): beam(par, (.62 * math.cos(a), .62 * math.sin(a), h - .2), (1.0 * math.cos(a), 1.0 * math.sin(a), 0), .22, m=B, n=8)
def smokem():
    m = Mat('smoke', (.80, .76, .70), rough=1); lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; r = m.ramp(lw.outputs['Facing'], [(.15, (.36,) * 3), (.85, (0,) * 3)]); at = m.n.new('ShaderNodeObjectInfo'); x = m.n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; m.l.new(r, x.inputs[0]); m.l.new(at.outputs['Alpha'], x.inputs[1]); m.l.new(x.outputs[0], m.b.inputs['Alpha']); m.b.inputs['Emission Color'].default_value = (.5, .42, .34, 1); m.b.inputs['Emission Strength'].default_value = .10; return m.m
def puff(par, p, s, a=1, seed=0, t=0):
    """A soft ball of smoke; a = how thick"""
    v, f = ico(1, 4); v = v * (1 + .22 * noise3(v + (0, 0, t * .3), 1.6, seed) + .08 * noise3(v, 4, seed))[:, None]; o = obj('smoke', v * s, f, mat('smoke', smokem), parent=par); o.location = p; o.color = (1, 1, 1, a); o.visible_shadow = False; return o
def pipe(par, L=2.5):
    """White clay pipe; mouthpiece at the origin, stem along -y"""
    C = mat('pipeclay', lambda: Mat('pipeclay', (.68, .62, .52), rough=.45, sss=.15).m); f = P.Field([-.4, -L - .6, -.3], [.4, .1, .75], .022); f.add(f.path([(0, 0, 0), (0, -L * .5, -.02), (0, -L, 0)], [.045, .055, .075]), .1, (0, 0, 0)); f.add(f.path([(0, -L - .02, .02), (0, -L - .10, .28), (0, -L - .16, .52)], [.12, .19, .17]), .08); f.cut(f.cap((0, -L - .12, .32), (0, -L - .19, .75), .115, .125), .015); v, q, c = geo(('pipe', L), f.mesh); obj('pipe', v, q, C, parent=par)
    def em(): m = Mat('ember', (.05, .02, .01)); m.b.inputs['Emission Color'].default_value = (1, .22, .03, 1); m.l.new(m.ramp(m.noise(14, 4), [(.42, (.0,) * 3), (.62, (6,) * 3)]), m.b.inputs['Emission Strength']); return m.m
    v, q = ico(.115, 3); obj('ember', v * (1, 1, .4) + (0, -L - .155, .50), q, mat('ember', em), parent=par)
def shroud_geo(seed=0, tied=1):
    f = P.Field([-1.9, -1.5, -.2], [1.9, 12.2, 2.0], .06); C, E = f.cap, f.ell; f.add(E((0, 10.4, .80), (.80, 1.0, .82)), .1, LINEN); f.add(E((0, 7.4, .85), (1.45, 2.1, .85)), .6); f.add(f.path([(0, 7, .8), (0, 4.5, .75), (0, 1.2, .60)], [1.15, 1.05, .62]), .5); f.add(E((0, .35, .85), (.55, .5, .85)), .4); f.add(f.path([(0, 11.0, .8), (0, 11.7, .75)], [.35, .45]), .25)
    X, Y, Z = f.x, f.y, f.z; W = Y * .55 + X * .8 + .9 * np.sin(Y * .9 + X * 1.1 + seed) + .5 * np.sin(Y * 2.1 - X * 1.7 + 2 * seed); f.d = (f.d + .040 * np.abs(np.sin(W * 2.6)) ** .6 + .018 * np.sin(W * 7 + 1.5 * np.sin(X * 3))).astype(np.float32)
    if tied:   # gathers run out from every cord
        for y in (9.1, 4.7, 1.15): f.d = (f.d + .035 * np.sin(np.arctan2(X, Z - .8) * 13 + seed) * np.exp(-((Y - y) / .55) ** 2)).astype(np.float32)
    if tied:
        for y in (9.1, 4.7, 1.15): f.d = (f.d + .15 * np.exp(-((Y - y) / .16) ** 2)).astype(np.float32)
    f.cut(Z - .02, .05); return f.mesh()[:2]
def shroud(par, seed=0, cord=1):
    """A body sewn into its sheet, feet at the origin, lying along +y"""
    v, f = geo(('shroud', seed), lambda: shroud_geo(seed)); o = obj('shroud', v, f, mat('sheet', lambda: cloth_mat('sheet', (.52, .47, .38), 34, .35)), parent=par)
    if cord:
        for y in (9.1, 4.7, 1.15):
            q = v[np.abs(v[:, 1] - y) < .07]; c = q.mean(0); a = np.linspace(0, 2 * np.pi, 40); r = [np.max((q[:, [0, 2]] - c[[0, 2]]) @ np.array([np.cos(b), np.sin(b)])) for b in a]; pts = np.stack([c[0] + np.array(r) * np.cos(a), np.full(40, y) + .03 * np.sin(a * 2), c[2] + np.array(r) * np.sin(a)], 1); w, g = tubes(pts[None], np.full((1, 40), .055), 8); obj('cord', w, g, mat('rope', lambda: Mat('rope', (.26, .18, .10), rough=.9).m), parent=par)
    return o
# ---------------------------------------------------------------- animals
def eyes(par, pts, r, iris, gaze=(0, 0), slit=0):
    """Animal eyes: the iris fills nearly the whole opening"""
    for i, p in enumerate(pts):
        v, f = ico(1, 5); v = v / np.linalg.norm(v, axis=1)[:, None]; a = np.degrees(np.arccos(np.clip(-v[:, 1], -1, 1))); th = np.arctan2(v[:, 2], v[:, 0]); c = np.array(iris) * (.6 + .5 * np.abs(np.sin(th * 15)) + .3 * (a / 60))[:, None]; pu = np.degrees(np.hypot(v[:, 0] * (2.6 if slit else 1), v[:, 2])) < (26 if slit else 24); c = np.where((pu & (v[:, 1] < 0))[:, None], .002, c); c = np.where((a > 55)[:, None], .012, c)
        def em(): m = Mat('aeye', rough=.12, attr=True); m.b.inputs['Coat Weight'].default_value = 1; m.b.inputs['Coat Roughness'].default_value = .02; return m.m
        o = obj('eye', v * r, f, mat('aeye', em), c, parent=par); o.location = p; o.rotation_euler = (math.radians(gaze[1]), 0, math.radians(gaze[0] + (14 if p[0] > 0 else -14)))
def beast(par, key, build, cols, L, n, R_=.010, white=None, dn=(0, .4, -.8), keep=None):
    """Body from build() -> Field; fur in one or two colours. keep(points) = where hair may grow"""
    def go():
        f = build(); v, q, c = f.mesh(); m = keep or (lambda s: s[:, 2] > .12); out = [(v, q, c)]; w = white or (lambda s: np.zeros(len(s), bool)); a = lambda s: m(s) & ~w(s); b = lambda s: m(s) & w(s); out.append(pelt(v, q, a, n, L, R_, 1, dn)); out.append(pelt(v, q, b, n // 2, L, R_, 2, dn) if w(v).sum() > 60 else None); return out
    (v, q, c), a, b = geo(('beast', key), go); obj(key, v, q, mat('hide' + key, lambda: Mat('hide', rough=.8, attr=True).m), c, parent=par); obj('fur', a[0], a[1], mat('fur%s' % (cols[0],), lambda: fur_mat(cols[0])), parent=par)
    if b: obj('fur', b[0], b[1], mat('fur%s' % (cols[1],), lambda: fur_mat(cols[1])), parent=par)
def dog(par, droop=0, look_=(0, 0), wag=0, key='dog'):
    """A small spaniel, sitting, seen from the front (-y). About 4 high"""
    T, W = (.23, .105, .042), (.62, .55, .45); hd = np.array((0, -.55, 3.05))
    def bd():
        f = P.Field([-1.5, -1.8, -.1], [1.5, 2.6, 3.4], .045); E = f.ell; f.add(E((0, .75, .95), (1.05, 1.1, .95)), .1, T); f.add(f.path([(0, .6, 1.1), (0, .05, 1.8), (0, -.25, 2.5)], [.88, .74, .52]), .35)
        for s in (-1, 1): f.add(E((s * .82, .35, .62), (.42, .85, .62)), .2); f.add(f.path([(s * .85, -.3, .25), (s * .88, -.75, .16)], [.22, .20]), .12); f.add(f.path([(s * .36, -.15, 1.7), (s * .38, -.55, .85), (s * .38, -.62, .2)], [.32, .20, .17]), .18); f.add(E((s * .38, -.78, .15), (.21, .28, .15)), .08)
        f.add(f.path([(0, 1.7, .5), (.5, 2.3, .4), (1.0, 2.4, .5)], [.22, .17, .08]), .15); f.tint(np.maximum(np.abs(f.x) - .42, f.y - .1), W, .15); f.tint(f.z - .7, W, .3); return f
    beast(par, key + 'b', bd, (T, W), .32, 26000, .012, lambda s: (((np.abs(s[:, 0]) < .42) & (s[:, 1] < .1)) | (s[:, 2] < .7)), dn=(0, .15, -1)); g = empty(par, tuple(hd), (look_[1], 0, look_[0]))
    def hdf():
        f = P.Field([-1.0, -1.5, -.95], [1.0, .95, .95], .03); E = f.ell; f.add(E((0, 0, .15), (.62, .66, .58)), .1, T); f.add(f.path([(0, -.45, -.08), (0, -.98, -.16)], [.36, .27]), .18); f.add(E((0, -.42, -.35), (.30, .52, .16)), .12)
        for s in (-1, 1): f.cut(E((s * .27, -.68, .17), (.13, .12, .12)), .06); f.add(E((s * .27, -.52, .36), (.16, .14, .08)), .10)
        f.cut(f.path([(-.24, -1.0, -.34), (0, -1.24, -.28), (.24, -1.0, -.34)], [.02, .018, .02]), .03, (.03, .015, .012)); f.add(E((0, -1.22, -.04), (.155, .10, .11)), .03, (.012, .010, .010)); f.tint(np.maximum(np.abs(f.x) - .12, -(f.z + .2)), W, .1); f.tint(np.maximum(f.y + .55, np.abs(f.z + .2) - .3), W, .2); f.tint(E((0, -1.22, -.04), (.18, .13, .13)), (.012, .010, .010), .02); return f
    beast(g, key + 'h', hdf, (T, W), .12, 9000, .010, lambda s: (np.abs(s[:, 0]) < .12) & (s[:, 2] > -.1) | (s[:, 1] < -.62), dn=(0, .9, -.3), keep=lambda s: ~((np.abs(s[:, 0]) < .19) & (s[:, 1] < -1.10) & (s[:, 2] > -.2)) & (np.hypot(np.abs(s[:, 0]) - .27, s[:, 2] - .17) > .15)); eyes(g, [(s * .27, -.545, .17) for s in (-1, 1)], .115, (.085, .036, .010), (0, 4))
    def ear():
        f = P.Field([-.45, -.6, -1.35], [.5, .6, .3], .03); f.add(f.path([(0, 0, .1), (.14, 0, -.35), (.13, -.03, -.85)], [.15, .30, .24]), .1, tuple(np.array(T) * .8)); f.d = np.maximum(f.d, np.abs(f.x - .16 * np.clip(-f.z, 0, .5) / .5) - .10).astype(np.float32); return f
    for s in (-1, 1): e = empty(g, (s * .56, .02, .42), (0, 0, 0)); e.scale = (s, 1, 1); q = empty(e, (0, 0, 0), (0, -12 + 10 * droop, 0)); beast(q, key + 'e', ear, (tuple(np.array(T) * .75), W), .26, 3500, .012, dn=(0, 0, -1), keep=lambda s: s[:, 2] < 5)
    return g
def cat(par, look_=(0, 0), ears=0, tail=0, key='cat'):
    """A tabby, sitting, front to -y. About 3 high"""
    T, W = (.115, .095, .075), (.60, .56, .49); hd = np.array((0, -.35, 2.42))
    def bd():
        f = P.Field([-1.2, -1.4, -.1], [1.9, 2.0, 2.7], .04); E = f.ell; f.add(E((0, .5, .72), (.80, .88, .74)), .1, T); f.add(f.path([(0, .4, .9), (0, .0, 1.4), (0, -.2, 1.95)], [.64, .50, .34]), .3)
        for s in (-1, 1): f.add(E((s * .60, .25, .48), (.32, .62, .48)), .15); f.add(E((s * .62, -.38, .12), (.17, .30, .12)), .1); f.add(f.path([(s * .22, -.1, 1.3), (s * .23, -.42, .6), (s * .23, -.45, .15)], [.22, .13, .115]), .14); f.add(E((s * .23, -.55, .11), (.14, .20, .11)), .05)
        f.add(f.path([(.2, 1.2, .3), (.9, 1.0, .18), (1.15, .3, .15), (.95, -.35, .15), (.5, -.72, .14)], [.17, .15, .14, .13, .10]), .08); st = np.sin(f.z * 9 + 1.5 * np.sin(f.y * 3)); f.tint((.35 - st) * .2, (.030, .024, .020), .1, .85); f.tint(np.maximum(np.abs(f.x) - .27, f.y + .05), W, .12); f.tint(f.z - .22, W, .1); return f
    beast(par, key + 'b', bd, (T, W), .15, 28000, .008, lambda s: ((np.abs(s[:, 0]) < .27) & (s[:, 1] < -.05)) | (s[:, 2] < .22), dn=(0, .25, -1)); g = empty(par, tuple(hd), (look_[1], 0, look_[0]))
    def hdf():
        f = P.Field([-.8, -.95, -.65], [.8, .75, 1.0], .024); E = f.ell; f.add(E((0, 0, .08), (.52, .48, .44)), .1, T)
        for s in (-1, 1): f.add(E((s * .13, -.44, -.14), (.17, .14, .12)), .06); f.add(E((s * .30, -.26, -.10), (.20, .20, .17)), .12); f.cut(E((s * .205, -.50, .10), (.115, .10, .09)), .04); q = np.array((s * .34, .06 + .08 * ears, .40)); f.add(f.path([tuple(q), tuple(q + (s * .08 + s * .12 * ears, .02, .36 - .10 * ears))], [.20, .035]), .07); f.cut(f.path([tuple(q + (0, -.17, .05)), tuple(q + (s * .07 + s * .12 * ears, -.07, .27 - .1 * ears))], [.11, .02]), .03, (.40, .20, .16))
        f.add(E((0, -.46, -.27), (.13, .10, .07)), .05); f.add(E((0, -.565, -.055), (.050, .035, .034)), .015, (.45, .16, .13)); st = np.sin(np.arctan2(f.x, f.z - .1) * 13); f.tint(np.maximum((.3 - st) * .2, .15 - f.z), (.030, .024, .020), .06, .85); f.tint(np.maximum(f.y + .30, np.abs(f.z + .25) - .22), W, .1); f.tint(E((0, -.565, -.055), (.055, .04, .036)), (.45, .16, .13), .015); return f
    beast(g, key + 'h', hdf, (T, W), .085, 9000, .007, lambda s: (s[:, 1] < -.30) & (np.abs(s[:, 2] + .25) < .22), dn=(0, .8, -.2), keep=lambda s: (np.hypot(np.abs(s[:, 0]) - .205, s[:, 2] - .10) > .105) & ~((np.abs(s[:, 0]) < .06) & (s[:, 1] < -.53) & (np.abs(s[:, 2] + .055) < .05)) & (s[:, 2] < .62)); eyes(g, [(s * .205, -.365, .10) for s in (-1, 1)], .108, (.30, .30, .05), (0, 4), 1); W_ = []
    for s in (-1, 1):
        for i in range(5): q = np.linspace(0, 1, 8); W_.append(np.stack([s * (.17 + .95 * q), -.55 + .10 * q, -.13 - .035 * i + (.10 - .06 * i) * q - .10 * q ** 2], 1))
    v, f = tubes(np.array(W_), .007 * (1 - .75 * np.linspace(0, 1, 8))[None].repeat(10, 0), 4); obj('whisk', v, f, mat('whisk', lambda: Mat('whisk', (.75, .72, .66), rough=.5).m), parent=g); return g
def rat(par, t=0, seed=0, run=1, key='rat'):
    """A black rat running to -y, about 2 long"""
    ph = t * 26 + seed * 2.1; k = 6; i = int(round(ph / (2 * math.pi) * k)) % k if run else 0; a = i * 2 * math.pi / k; C = (.045, .034, .027)
    def bd():
        f = P.Field([-.65, -1.35, -.05], [.65, 1.15, 1.05], .026); E = f.ell; h = .05 * math.sin(a) * run; f.add(E((0, .35, .48 + h), (.36, .60, .36)), .1, C); f.add(E((0, -.28, .44 - h), (.29, .48, .29)), .2); f.add(f.path([(0, -.65, .46 - h), (0, -.95, .40 - h), (0, -1.20, .32 - h)], [.21, .155, .055]), .10)
        for s in (-1, 1):
            f.add(E((s * .17, -.72, .66 - h), (.115, .045, .125)), .02, (.30, .15, .12)); w = math.sin(a + (s > 0) * math.pi) * run
            f.add(f.path([(s * .24, .45, .35), (s * .27, .45 + .24 * w, .15), (s * .27, .32 + .30 * w, .05 + .05 * max(0, w))], [.17, .08, .055]), .06); f.add(E((s * .27, .24 + .30 * w, .05 + .05 * max(0, w)), (.06, .15, .035)), .02, (.40, .22, .18)); f.add(f.path([(s * .18, -.38, .30), (s * .20, -.45 - .22 * w, .06 + .05 * max(0, -w))], [.10, .045]), .05); f.add(E((s * .20, -.52 - .22 * w, .05 + .05 * max(0, -w)), (.05, .11, .03)), .02, (.40, .22, .18)); f.add(E((s * .105, -.93, .47 - h), (.038, .042, .042)), .005, (.004, .004, .004))
        f.tint(E((0, -1.22, .33 - h), (.06, .06, .05)), (.42, .20, .17), .02); return f
    beast(par, '%s%d' % (key, i if run else 9), bd, (C, C), .125, 12000, .0062, dn=(0, 2.4, -.35), keep=lambda s: (s[:, 2] > .16) & (s[:, 1] > -1.1) & ~((np.abs(np.abs(s[:, 0]) - .105) < .05) & (np.abs(s[:, 1] + .93) < .07) & (s[:, 2] > .40)) & ~((np.abs(s[:, 1] + .72) < .06) & (s[:, 2] > .62)))
    hh = .05 * math.sin(a) * run
    for s_ in (-1, 1): v, f = ico(.052, 3); obj('reye', v + (s_ * .125, -.93, .48 - hh), f, mat('reye', lambda: Mat('reye', (.004, .003, .003), rough=.06).m), parent=par)
    q = np.linspace(0, 1, 24); P_ = np.stack([.16 * np.sin(q * 4 + ph * .5) * q, .90 + 1.55 * q, .42 - .30 * np.clip(q * 2.4, 0, 1) + .03 * np.sin(q * 5 + ph)], 1); v, f = tubes(P_[None], (.055 * (1 - .82 * q))[None], 8); obj('tail', v, f, mat('rtail', lambda: Mat('rtail', (.30, .17, .14), rough=.6).m), parent=par)
def horse(par, t=0, step=0, nod=0, key='horse'):
    """An old cart horse facing -y, back at 8.6. step = phase of the walk"""
    C = (.085, .048, .026); k = 12; i = int(round(step / (2 * math.pi) * k)) % k; a = i * 2 * math.pi / k; hd = np.array((0, -6.2, 9.0))
    def bd():
        f = P.Field([-1.9, -7.9, -.2], [1.9, 4.6, 10.8], .085); E = f.ell; f.add(E((0, -.2, 6.7), (1.45, 3.1, 1.65)), .1, C); f.add(E((0, 2.2, 7.0), (1.35, 1.5, 1.5)), .4); f.add(E((0, -2.6, 6.9), (1.2, 1.2, 1.6)), .4); f.add(f.path([(0, -3.0, 7.6), (0, -4.5, 8.8), (0, -5.7, 9.5)], [1.15, .85, .62]), .5); f.add(f.path([(0, -5.7, 9.5), (0, -6.6, 8.6), (0, -7.25, 7.65)], [.62, .50, .37]), .25); f.add(E((0, -6.1, 8.85), (.42, .62, .5)), .2)
        for s in (-1, 1):
            f.add(f.path([(s * .30, -5.55, 10.0), (s * .38, -5.6, 10.55)], [.17, .05]), .08); f.cut(E((s * .22, -7.55, 7.60), (.09, .08, .12)), .04, (.02, .012, .01)); f.add(E((s * .47, -6.05, 9.15), (.10, .17, .15)), .02, (.008, .006, .005))
            for y, o in ((-2.4, 0), (2.4, math.pi / 2)):
                w = math.sin(a + o + (s > 0) * math.pi); lf = max(0, math.cos(a + o + (s > 0) * math.pi)); kn = (s * .72, y - .55 * w - .45 * lf, 3.0 + .35 * lf); ft = (s * .72, y - 1.35 * w + .35 * lf, .5 + .75 * lf); f.add(f.path([(s * .75, y, 5.7), kn, ft], [.75, .40, .30]), .3); f.add(E(ft, (.36, .40, .32)), .15); f.add(E((ft[0], ft[1] - .12, ft[2] - .38), (.40, .46, .26)), .06, (.03, .022, .016))
        f.d = (f.d + .04 * np.sin(f.y * 2.2 + f.z) * np.sin(f.z * 2.5)).astype(np.float32); f.tint(f.z - 2.3, (.030, .020, .014), 1.0, .85); f.tint(np.maximum(np.abs(f.x) - .16, np.maximum(f.y + 5.9, 8.0 - f.z)), (.62, .56, .47), .1); f.tint(f.y + 7.2, (.05, .035, .03), .5, .7); return f
    v, f, c = geo((key, i), lambda: bd().mesh()); obj('horse', v, f, mat('horsem', goatm), c, parent=par); R = np.random.RandomState(4); n = 420; u = R.rand(n); q = np.linspace(0, 1, 9)[None, :, None]; b = np.stack([0 * u + R.normal(0, .05, n), -2.9 - 2.75 * u, 8.75 + 1.5 * u ** .9], 1); sd = np.where(R.rand(n) < .72, -1, 1); d = np.stack([sd * (.95 + .3 * R.rand(n)), -.15 + .3 * R.rand(n), -1.5 - .8 * R.rand(n)], 1); P_ = b[:, None] + d[:, None] * np.concatenate([q ** .75, q, q ** 1.4], 2); v, f = tubes(P_, .035 * (1 - .8 * q[..., 0] ** 2).repeat(n, 0), 5); M_ = mat('mane', lambda: hair_mat((.018, .012, .009), 'mane')); obj('mane', v, f, M_, parent=par)
    u = R.rand(90); b = np.stack([R.normal(0, .12, 90), -5.75 + .1 * u, 10.15 + 0 * u], 1); d = np.stack([R.normal(0, .22, 90), -.75 + 0 * u, -1.0 - .4 * u], 1); v, f = tubes(b[:, None] + d[:, None] * np.concatenate([q, q ** .6, q ** 1.5], 2).repeat(1, 0), .032 * (1 - .8 * q[..., 0] ** 2).repeat(90, 0), 5); obj('mane', v, f, M_, parent=par); G = mat('strap', lambda: Mat('strap', (.035, .020, .012), rough=.55).m)
    def ringat(c, r, w, tilt, rz=1.0): a_ = np.linspace(0, 2 * np.pi, 40); e = empty(par, c, (tilt, 0, 0)); v, f = tubes(np.stack([r * np.cos(a_), 0 * a_, r * rz * np.sin(a_)], 1)[None], np.full((1, 40), w), 8); obj('tack', v, f, G, parent=e)
    ringat((0, -3.75, 8.0), 1.22, .24, -42, 1.12); ringat((0, -6.85, 8.32), .53, .06, 52); ringat((0, -5.95, 9.2), .70, .06, 25, 1.05); return par
# ---------------------------------------------------------------- the cart
def wheel(par, r=3.0, rot=0, n=10):
    g = empty(par, (0, 0, 0), (0, 0, 0)); e = empty(g, (0, 0, 0), (rot, 0, 0)); W = mat('cartw', lambda: wood_mat('cartw', (.115, .066, .036), .8, (6, 6, 6))); a = np.linspace(0, 2 * np.pi, 61); ring = lambda R, w, m: obj('rim', *tubes(np.stack([0 * a, R * np.cos(a), R * np.sin(a)], 1)[None], np.full((1, 61), w), 8), m, parent=e); ring(r - .16, .20, W); ring(r + .02, .085, ironm2())
    for i in range(n): q = i * 2 * math.pi / n; beam(e, (0, .3 * math.cos(q), .3 * math.sin(q)), (0, (r - .2) * math.cos(q), (r - .2) * math.sin(q)), .20, m=W, seed=i, n=6)
    v, f = lathe([(.001, -.5), (.34, -.5), (.42, 0), (.34, .5), (.001, .5)], 20); obj('hub', np.array(v)[:, [2, 0, 1]], f, W, parent=e)
def cart(par, roll=0, load=5, w=5.4, L=9.5):
    """Two-wheeled dead cart; shafts point to -y"""
    W = mat('cartw', lambda: wood_mat('cartw', (.115, .066, .036), .8, (6, 6, 6))); z = 3.5
    for s in (-1, 1): wheel(empty(par, (s * (w / 2 + .55), L * .55, 3.05)), 3.0, roll); beam(par, (s * w / 2 * .72, -8.6, 4.9), (s * w / 2 * .92, L * .4, z), .32, m=W, seed=s + 2, n=14)
    beam(par, (-w / 2 - .6, L * .55, 3.05), (w / 2 + .6, L * .55, 3.05), .36, m=W, n=8)
    for i in range(6): beam(par, (-w / 2 + (i + .5) * w / 6, 0, z), (-w / 2 + (i + .5) * w / 6, L, z), w / 6 * .96, .25, W, i, 10)
    for s in (-1, 1):
        for q in range(2): beam(par, (s * w / 2, 0, z + .6 + q * 1.0), (s * w / 2, L, z + .6 + q * 1.0), .18, .85, W, q + 5, 12)
        for y in (.3, L * .5, L - .3): beam(par, (s * (w / 2 + .15), y, z - .2), (s * (w / 2 + .15), y, z + 2.4), .28, m=W, n=6)
    for q in range(1): beam(par, (-w / 2, .05, z + .6), (w / 2, .05, z + .6), .18, .85, W, 9, 8)
    for i, (x, y, h, r_, tl) in enumerate(((-1.35, -.8, .1, 2, 0), (1.35, -.6, .1, -3, 0), (0, -1.4, .55, 1, 2), (-.9, -1.9, 1.55, -5, 3), (1.0, -1.2, 1.6, 6, 2))[:load]): shroud(empty(par, (x, y, z + h), (tl, 0, r_)), i % 3)
def handbell(par, sw=0):
    g = empty(par, (0, 0, 0), (0, sw, 0)); v, f = lathe([(.001, .10), (.22, .08), (.30, -.02), (.36, -.38), (.46, -.72), (.62, -.92), (.60, -.96), (.52, -.90), (.40, -.70), (.30, -.35), (.001, -.1)], 40); obj('bell', v, f, mat('brass', brass), parent=g); beam(g, (0, 0, .05), (0, 0, 1.0), .17, m=mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (9, 9, .7))), n=6); v, f = ico(.12, 2); obj('clap', v + (.10 * math.sin(sw * .1), 0, -.88), f, ironm2(), parent=g); return g
def halberd(par, L=13.5):
    """Origin at the foot, standing up"""
    beam(par, (0, 0, 0), (0, 0, L - 2.2), .20, m=mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (9, 9, .7))), n=20); f = P.Field([-1.5, -.3, -2.9], [1.5, .3, 1.7], .035); X, Y, Z = f.x, f.y, f.z; f.add(f.path([(0, 0, -2.7), (0, 0, -.2), (0, 0, .4), (0, 0, 1.6)], [.15, .15, .13, .012]), .05, (0, 0, 0)); bl = np.maximum(np.hypot(X + .35, Z + .95) - .98, -(np.hypot(X + 1.75, Z + .95) - .86)); bl = np.maximum(np.maximum(np.hypot(X - .15, Z + .95) - 1.32, X + .05), -(X + 1.12)); bl = np.maximum(bl, np.maximum(-(np.hypot(X + .45, Z - .10) - .42), -(np.hypot(X + .45, Z + 2.0) - .42))); bl = np.maximum(bl, np.abs(Y) - .06 * np.clip((X + 1.2) / .7, .12, 1)); f.add(bl.astype(np.float32), .03); f.add(f.path([(0, 0, -.95), (.62, 0, -.85), (1.15, 0, -1.25)], [.12, .09, .012]), .05); v, q, _ = geo('halb', f.mesh); e = empty(par, (0, 0, L - 1.8)); obj('blade', v, q, mat('steel', lambda: steelm()), parent=e)
def steelm(): m = Mat('steel', (.42, .43, .45), rough=.30, metal=1); m.mul(m.ramp(m.noise(4, 6, .7), [(.34, (.45, .38, .32)), (.58, (1, 1, 1))])); m.bump(m.noise(22, 4), .3, .006); return m.m
