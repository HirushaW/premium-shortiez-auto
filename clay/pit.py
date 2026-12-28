"""The cesspit: rubble walls, slime, ladder, tub, lantern."""
from man import *
def noise3(p, s, seed=0):
    x, y, z = (p * s + seed * 3.7).T; return (np.sin(x * 1.3 + 1.7 * np.sin(y * 1.1 + z)) + np.sin(y * 1.7 + 1.9 * np.sin(z * 1.3 + x * .7)) + np.sin(z * 1.5 + 1.6 * np.sin(x * 1.2 - y))) / 3
def stone_mat():
    m = Mat('stone', rough=.8, attr=True); m.mul(m.ramp(m.noise(1.1, 8, .7), [(.3, (.38, .36, .33)), (.65, (1.15, 1.12, 1.08))])); m.rough(m.ramp(m.noise(.8, 5), [(.38, (.24,) * 3), (.62, (.9,) * 3)])); m.bump(m.noise(3, 8, .7), .7, .08); m.bump(m.noise(26, 5, .75), .5, .02); return m.m
def wood_mat(name='wood', c=(.13, .075, .04), rough=.7, st=(14, 14, 1.0)):
    m = Mat(name, c, rough=rough); m.mul(m.ramp(m.noise(1.6, 7, .65, 1.2, stretch=st), [(.3, (.35, .32, .30)), (.7, (1.25, 1.2, 1.15))])); m.bump(m.noise(1.6, 7, .65, 1.2, stretch=st), .7, .03); m.bump(m.noise(30, 4), .25, .01); return m.m
def iron_mat(): m = Mat('iron', (.09, .085, .08), rough=.5, metal=.85); m.mul(m.ramp(m.noise(4, 7, .7), [(.4, (1, .5, .28)), (.62, (1, 1, 1))])); m.bump(m.noise(14, 6, .7), .5, .02); return m.m
def block(sz, seed, sub=9, rnd=.16, lump=.07):   # a stone: rounded cube, knocked about
    g = np.linspace(-1, 1, sub); V, F_ = [], []
    for ax in range(3):
        for s in (-1, 1):
            a, b = np.meshgrid(g, g, indexing='ij'); p = np.zeros((sub * sub, 3)); p[:, ax] = s; p[:, (ax + 1) % 3] = a.ravel(); p[:, (ax + 2) % 3] = b.ravel(); k = len(V) * sub * sub; V.append(p); i = np.arange(sub * sub).reshape(sub, sub); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4) + k; F_.append(q if s > 0 else q[:, ::-1])
    v = np.concatenate(V) * np.array(sz) / 2; c = np.clip(v, -(np.array(sz) / 2 - rnd), np.array(sz) / 2 - rnd); d = v - c; n = np.linalg.norm(d, axis=1)[:, None]; v = c + d / np.maximum(n, 1e-6) * np.minimum(n, rnd); v += (v / (np.linalg.norm(v, axis=1)[:, None] + 1e-6)) * (lump * noise3(v, 1.6, seed) + lump * .5 * noise3(v, 4.3, seed + 5))[:, None]; return v, np.concatenate(F_)
def wall(par, w, h, seed=0, rows=9, base=(.21, .175, .135), depth=.8, slime=None, ratio=(1.0, 2.3), mortar=(.045, .036, .026), mw=2):
    """Rubble courses in one mesh, dark mortar behind. Faces -y; bottom at z=0"""
    r = np.random.RandomState(seed); V, F_, C = [], [], []; k = 0; z = 0
    while z < h:
        rh = h / rows * r.uniform(.75, 1.25); x = -w / 2 - r.uniform(0, 1)
        while x < w / 2:
            L = rh * r.uniform(*ratio); v, f = block((L - .07, depth * r.uniform(.8, 1.2), rh - .07), r.randint(999)); v = v + (x + L / 2, r.uniform(-.09, .09), z + rh / 2); c = np.array(base) * r.uniform(.62, 1.25) * np.array([1, r.uniform(.94, 1.03), r.uniform(.85, 1.05)]); c = np.tile(c, (len(v), 1))
            if slime is not None: t = np.clip((slime + .7 * noise3(v, .9, 3) - v[:, 2]) / 1.2, 0, 1)[:, None]; c = c * (1 - t) + np.array([.055, .045, .016]) * t
            V.append(v); F_.append(f + k); C.append(c); k += len(v); x += L
        z += rh
    o = obj('wall', np.concatenate(V), np.concatenate(F_), mat('stone', stone_mat), np.concatenate(C), parent=par); m = Mat('mortar', mortar, rough=1).m; v, f = block((w + mw, .3, h + 1 if mw > 0 else h), 1, 2, .01, 0); obj('mortar', v + (0, .28, h / 2), f, m, parent=par); return o
def beam(par, a, b, w, d=None, m=None, seed=0, n=14):
    """A hewn timber from a to b"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); v, f = block((w, d or w, L), seed, 10, min(w, d or w) * .22, .018); v = v + np.c_[noise3(v, .7, seed), noise3(v, .6, seed + 9), v[:, 2] * 0] * .04
    o = obj('beam', v, f, m or mat('wood', wood_mat), parent=par); o.location = (a + b) / 2; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(b - a).to_track_quat('Z', 'Y'); return o
def muck_mat():
    m = Mat('muck', (.050, .027, .010), rough=.3); m.b.inputs["Specular IOR Level"].default_value = .32; m.mul(m.ramp(m.noise(1.3, 8, .7), [(.3, (.45, .42, .35)), (.7, (1.6, 1.45, 1.1))])); m.rough(m.ramp(m.noise(1.5, 6), [(.40, (.22,) * 3), (.65, (.65,) * 3)])); m.bump(m.noise(3.5, 8, .7), .5, .06); m.bump(m.noise(22, 5, .7), .4, .015); return m.m
def muck(par, w, d, t=0, seed=0, rings=(), n=150, lumps=.10, hug=()):
    x, y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-d / 2, d / 2, n), indexing='ij'); p = np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1)
    z = lumps * (noise3(p + (.10 * t, .05 * t, 0), 1.1, seed) + .55 * np.abs(noise3(p, 2.7, seed + 2)) + .3 * noise3(p, 6.1, seed + 4))
    for (cx, cy, amp, ph) in rings: r = np.hypot(p[:, 0] - cx, p[:, 1] - cy); z += amp * np.sin(r * 4.2 - ph) * np.exp(-r * .55) + amp * .9 * np.exp(-((r - 1.25 - .25 * noise3(p, 1.7, 3)) / .30) ** 2) * (1 + .7 * noise3(p, 2.3, 8))
    for (cx, cy, rx, ry) in hug:   # it clings to whatever stands in it
        e = np.maximum((np.hypot((p[:, 0] - cx) / rx, (p[:, 1] - cy) / ry) - 1) * min(rx, ry), 0); z = z * (1 - .6 * np.exp(-e / .3)) + (.20 + .10 * noise3(p, 2.1, 5) + .06 * noise3(p, 6.3, 6)) * np.exp(-(e / .26) ** 1.3) - .07 * np.exp(-((e - .62) / .22) ** 2)
    p[:, 2] = z; i = np.arange(n * n).reshape(n, n); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); return obj('muck', p, f, mat('muck', muck_mat), parent=par)
def lathe(prof, n=40, wob=0, seed=0):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); P = np.array(prof, float); v = np.stack([np.outer(P[:, 0], np.cos(a)), np.outer(P[:, 0], np.sin(a)), np.repeat(P[:, 1:], n, 1)], -1).reshape(-1, 3); m = len(P); f = np.array([(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)])
    if wob: v += (wob * noise3(v, 1.5, seed))[:, None] * v / (np.linalg.norm(v, axis=1)[:, None] + 1e-6)
    return v, f
def tub(par, r0=.72, r1=.92, h=1.5, full=.86, n=13, seed=0, bulge=0, ears=1):
    """A coopered tub: staves, iron hoops, filled with muck"""
    g = empty(par); R = np.random.RandomState(seed); th = .10
    for i in range(n):
        a = 2 * np.pi * i / n; hh = h * R.uniform(1 - .045 / h, 1 + .045 / h) + (.32 if ears and i in (0, n // 2) else 0); q = np.linspace(0, 1, 9); u = np.linspace(-1, 1, 5) * (np.pi / n) * .955; V = []
        for s in (0, th):
            for z in q: rr = r0 + (r1 - r0) * z * hh / h + bulge * (1 - (2 * z - 1) ** 2) - s; V += [(rr * np.cos(a + k), rr * np.sin(a + k), z * hh) for k in u]
        V = np.array(V); I = np.arange(90).reshape(2, 9, 5); F_ = []
        for s in (0, 1):
            f = np.stack([I[s, :-1, :-1], I[s, :-1, 1:], I[s, 1:, 1:], I[s, 1:, :-1]], -1).reshape(-1, 4); F_.append(f if s == 0 else f[:, ::-1])
        for e, fl in ((0, 0), (4, 1)): f = np.stack([I[0, :-1, e], I[0, 1:, e], I[1, 1:, e], I[1, :-1, e]], -1); F_.append(f if not fl else f[:, ::-1])
        F_.append(np.stack([I[0, 8, :-1], I[0, 8, 1:], I[1, 8, 1:], I[1, 8, :-1]], -1)); obj('stave', V + (.008 * noise3(V, 3, i))[:, None], np.concatenate(F_), mat('wood%d' % (i % 3), lambda: wood_mat('w%d' % i, ((.15, .085, .042), (.115, .065, .034), (.17, .10, .055))[i % 3])), smooth=False, parent=g)
    hw = .07 if h < 4 else .15
    for z in ((.16, .70) if h < 4 else (.05, .13, .30, .70, .87, .95)): rr = r0 + (r1 - r0) * z + bulge * (1 - (2 * z - 1) ** 2) + .012; v, f = lathe([(rr, h * z - hw), (rr + .035, h * z - hw + .01), (rr + .035, h * z + hw - .01), (rr + .004, h * z + hw)], 48); obj('hoop', v, f, mat('iron', iron_mat), parent=g)
    if full:
        rr = r0 + (r1 - r0) * full + bulge * (1 - (2 * full - 1) ** 2) - th * .9; k = np.linspace(0, 1, 14); v, f = lathe([(rr * q, h * full + .16 * (1 - q ** 2.5)) for q in k], 40); v[:, 2] += .10 * np.abs(noise3(v, 3.4, seed)) + .04 * noise3(v, 8, seed); obj('fill', v, f, mat('muck', muck_mat), parent=g)
    v, f = lathe([(0, .08), (r0 - .02, .08)], n); obj('floor', v, f, mat('wood', wood_mat), parent=g); return g
def drip(par, a, b, r=.05, seed=0):
    P_ = np.linspace(0, 1, 12); prof = [(r * (1.3 - .9 * q + .9 * np.exp(-((q - .96) / .06) ** 2)), 0) for q in P_]; a, b = np.array(a, float), np.array(b, float); v = []; k = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    for q, (rr, _) in zip(P_, prof): c = a + (b - a) * q + (.02 * np.sin(q * 6 + seed), 0, 0); v += [c + (rr * np.cos(x), rr * np.sin(x), 0) for x in k]
    f = [(i * 8 + j, (i + 1) * 8 + j, (i + 1) * 8 + (j + 1) % 8, i * 8 + (j + 1) % 8) for i in range(11) for j in range(8)]; return obj('drip', np.array(v), np.array(f), mat('muck', muck_mat), parent=par)
def lantern(par, s=1, e=60, flick=1):
    """Medieval lantern: wooden frame, thin horn panes, tallow candle"""
    g = empty(par); g.scale = (s,) * 3; w = .42; W = mat('wood', wood_mat)
    for x in (-w, w):
        for y in (-w, w): beam(g, (x, y, -.62), (x, y, .62), .09, m=W)
    for z in (-.66, .66): v, f = block((1.05, 1.05, .12), 3, 6, .03, .01); obj('l', v + (0, 0, z), f, W, parent=g)
    v, f = lathe([(.42, .72), (.36, .92), (.10, 1.05), (.02, 1.10)], 20); obj('cap', v, f, mat('iron', iron_mat), parent=g)
    t = np.linspace(0, np.pi, 14); 
    for a, b in zip(t[:-1], t[1:]): beam(g, (.30 * np.cos(a), 0, 1.0 + .5 * np.sin(a)), (.30 * np.cos(b), 0, 1.0 + .5 * np.sin(b)), .045, m=mat('iron', iron_mat))
    def horn():
        m = Mat('horn', (.85, .45, .14), rough=.45); m.b.inputs['Emission Color'].default_value = (1, .42, .09, 1); m.b.inputs['Emission Strength'].default_value = 1.6; m.b.inputs['Alpha'].default_value = .55; return m.m
    for ax in (0, 1):
        for q in (-w, w): v = np.array([(-w, 0, -.6), (w, 0, -.6), (w, 0, .6), (-w, 0, .6)], float); v = v[:, [1, 0, 2]] if ax else v; v[:, 0 if ax else 1] += q; o = obj('pane', v, np.array([[0, 1, 2, 3]]), mat('horn', horn), parent=g); o.visible_shadow = False
    v, f = lathe([(.0, -.1), (.10, -.1), (.11, -.6)], 14); obj('candle', v, f, mat('tallow', lambda: Mat('tallow', (.7, .55, .3), sss=.4).m), parent=g)
    def fl(): m = Mat('flame', (1, .6, .2)); m.b.inputs['Emission Color'].default_value = (1, .55, .16, 1); m.b.inputs['Emission Strength'].default_value = 28; return m.m
    v, f = lathe([(.002, -.10), (.05, -.02), (.055, .06), (.03, .18), (.002, .30 * flick)], 12); o = obj('flame', v, f, mat('flame', fl), parent=g); o.visible_shadow = False
    l = light('POINT', (0, 0, .05), e=e * flick, col=(1, .52, .20), size=.12); l.parent = g; return g
def ladder(par, x, y, z0, z1, w=1.7, gap=1.25, lean=0):
    g = empty(par, (x, y, 0), (lean, 0, 0))
    for s in (-1, 1): beam(g, (s * w / 2, 0, z0), (s * w / 2, 0, z1), .24, seed=s + 3)
    z = z0 + .6; i = 0
    while z < z1: beam(g, (-w / 2 - .15, -.03, z), (w / 2 + .15, -.03, z + .05 * math.sin(i * 3)), .17, seed=i, m=mat('wood2', lambda: wood_mat('w2', (.17, .10, .055)))); z += gap; i += 1
    return g
def spade(par, L=8.2):
    """Medieval spade: wooden shaft and blade in one, iron shoe. Origin = middle of the shaft, blade down (-z)"""
    g = empty(par); beam(g, (0, 0, -L * .45), (0, 0, L * .5), .21, seed=2); beam(g, (-.42, 0, L * .5), (.42, 0, L * .5), .22, seed=4)
    v, f = block((1.25, .20, 1.9), 5, 10, .09, .02); obj('blade', v + (0, 0, -L * .45 - .8), f, mat('wood', wood_mat), parent=g); v, f = block((1.38, .26, .75), 7, 10, .1, .02); obj('shoe', v + (0, 0, -L * .45 - 1.65), f, mat('iron', iron_mat), parent=g); return g
def splat(par, pts, seed=0):   # lumps of muck
    for i, (p, r) in enumerate(pts): v, f = ico(1, 3); v = v * r * (1 + .28 * noise3(v, 1.9, seed + i))[:, None] * (1, 1, .85); obj('lump', v + p, f, mat('muck', muck_mat), parent=par)
def fly(par, p, a, t):
    def wing(): m = Mat('wing', (.6, .6, .6), rough=.2); m.b.inputs['Alpha'].default_value = .30; return m.m
    g = empty(par, p, (0, 0, a)); g.scale = (.72,) * 3; v, f = ico(1, 2); obj('fly', v * (.028, .055, .028), f, mat('flybody', lambda: Mat('fb', (.01, .01, .012), rough=.35).m), parent=g)
    for s in (-1, 1): k = .5 * math.sin(t * 40 + s); obj('wing', v * (.055, .024, .003) + (s * .055, .015, .03 + .02 * k), f, mat('wing', wing), parent=g)
def flies(par, n, t, c, r):
    R = np.random.RandomState(9)
    for i in range(n): a = R.rand(4) * 6.28; q = t * (1.6 + R.rand() * 1.5); fly(par, (c[0] + r[0] * math.sin(q + a[0]) * math.cos(q * .43 + a[1]), c[1] + (2.6 if i % 3 else -.5) + r[1] * .5 * math.sin(q * .8 + a[2]), c[2] + r[2] * math.sin(q * 1.3 + a[3])), q * 57 % 360, t)
