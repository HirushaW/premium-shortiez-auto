"""Stone Age kit: hair and beards in clay strands, fur, hide clothes, rock shelter, fire, flint, teeth big enough to walk on."""
from film import *
from scipy.spatial import cKDTree
GEO = {}
def geo(k, fn):   # shapes that never change are worked out once
    if k not in GEO: GEO[k] = fn()
    return GEO[k]
def unit(a): return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
def tubes(P_, R_, n=6):
    """Many tapered strands in one mesh. P_: (strands, points, 3), R_: (strands, points)"""
    N, K, _ = P_.shape; T = unit(np.gradient(P_, axis=1)); ref = unit(np.cross(T[:, :1], np.array([.31, .74, .59]))); ref = np.repeat(ref, K, 1); A = unit(ref - T * (ref * T).sum(-1, keepdims=True)); B = np.cross(T, A)
    a = np.arange(n) * 2 * np.pi / n; V = P_[:, :, None] + R_[:, :, None, None] * (A[:, :, None] * np.cos(a)[None, None, :, None] + B[:, :, None] * np.sin(a)[None, None, :, None]); i = np.arange(N * K * n).reshape(N, K, n); j = np.roll(i, -1, 2)
    f = np.stack([i[:, :-1], j[:, :-1], j[:, 1:], i[:, 1:]], -1).reshape(-1, 4); return V.reshape(-1, 3), f
def hair_mat(c, name='lock'):
    m = Mat(name, c, rough=.48); m.mul(m.ramp(m.noise(3.5, 4), [(.3, (.55, .52, .50)), (.7, (1.5, 1.4, 1.3))])); m.bump(m.noise(26, 3, stretch=(1, 1, .25)), .35, .01); return m.m
def scalp(n, seed=1, front=.70, side=-.30):
    """Even points on the part of the skull that carries hair"""
    r = np.random.RandomState(seed); d = unit(r.normal(0, 1, (n * 6, 3))); c, s = np.array((0, .10, .26)), np.array((.80, .95, .84)); p = c + d * s
    line = np.interp(p[:, 1], [-.85, -.62, -.40, -.12, .10, .3], [front, front - .03, front - .24, .0, -.22, -.62]) + .03 * np.sin(p[:, 0] * 23); ok = (p[:, 2] > line) & (p[:, 2] > -.62); return p[ok][:n], d[ok][:n]
def locks(style, seed=1):
    """Strands that lie on the skull and then hang. style: length, side parting, wildness, thickness"""
    L, wild, th, n = style; p, d = scalp(n, seed); r = np.random.RandomState(seed + 7); N = len(p); K = 11; c = np.array((0, .12, .24)); s = np.array((.86, 1.02, .90)); q = p - d * .03; out = [q]; l = L * r.uniform(.72, 1.15, N)[:, None] / (K - 1)
    part = .16; fl = np.stack([np.clip((p[:, 0] - part) / .30, -1, 1) * (.75 + .5 * r.rand(N)), 1.25 + .2 * p[:, 1], np.full(N, .1)], 1); w = r.normal(0, wild, (N, 3))
    ph = r.rand(N) * 6.28
    for k in range(1, K):
        t = k / (K - 1); g = fl * (1 - t) ** 1.2 + np.array((0, .08, -1.7)) * t ** .7 + w + np.stack([np.sin(ph + k * .9), np.cos(ph + k * .8), 0 * ph], 1) * wild * .9; g[:, 1] += np.clip(-(q[:, 1] + .05), 0, 1) * 1.5 * (q[:, 2] < .75); q = q + unit(g) * l
        e = (q - c) / s; m = np.linalg.norm(e, axis=1)[:, None]; lift = 1.0 + .10 * np.clip(r.rand(N)[:, None] * .3 + .7 * (np.arange(N)[:, None] % 7) / 7, 0, 1); q = np.where((m < lift) & (q[:, 2:] > -.75), c + e / m * lift * s, q)
        nk = q[:, :2] - np.array((0, .18)); nn = np.linalg.norm(nk, axis=1)[:, None]; low = np.clip((-.55 - q[:, 2:]) / .3, 0, 1); q[:, :2] = np.where((nn < .60) & (q[:, 2:] < -.55), q[:, :2] + nk / nn * (.60 - nn) * low, q[:, :2]); out.append(q)
    P_ = np.stack(out, 1); t = np.linspace(0, 1, K); R_ = th * r.uniform(.7, 1.25, N)[:, None] * (np.clip(t / .12, .5, 1) * (1 - .82 * t ** 2.2))[None]; return tubes(P_, R_)
def cap_(col): v, f, _ = P.coif(col=col, up=.30); return v, f
def nap(th, n=2600, seed=3):
    """Short strands lying on the cap, combed back, so that short hair has no smooth patch"""
    v, f = cap_((0, 0, 0)); d = P_normals(v, f); c = np.array((0, .10, .26)); o = np.where(((v - c) * d).sum(1) > .3)[0]; r = np.random.RandomState(seed); I = r.choice(o, n); p, d = v[I] * (1.012, 1.012, 1.0), d[I]; K = 6; l = r.uniform(.22, .36, n)[:, None] / (K - 1); w = r.normal(0, .22, (n, 3)); q = p - d * .012; out = [q]
    g = np.stack([0 * p[:, 0], 1.0 + 0 * p[:, 0], -.45 - .5 * np.clip(p[:, 1], 0, 1)], 1) + w; g = unit(g - d * (g * d).sum(1, keepdims=True))
    for k in range(1, K): e = (q + g * l - c) / (.845, .997, .89); m = np.linalg.norm(e, axis=1)[:, None]; q = c + e / m * (1.012 + .012 * k / K) * (.845, .997, .89); out.append(q)
    t = np.linspace(0, 1, K); return tubes(np.stack(out, 1), th * .72 * r.uniform(.7, 1.2, n)[:, None] * (np.clip(t / .2, .6, 1) * (1 - .8 * t ** 2))[None], 5)
def beard(who, L=.55, n=700, seed=5, mous=1, th=.024):
    """Roots on the resting face, once; they ride on the jaw later"""
    v, f, _ = P.head(P.face('neutral'), who, dirt=0, h=.030); r = np.random.RandomState(seed); x, y, z = v.T
    side = (np.abs(x) > .42) & (z < -.22) & (y < -.02) & (z > -1.3) & (np.abs(z + .62) > 0) & ~((y < -.45) & (z > -.50)); chin = (z < -.80) & (z > -1.32) & (y < -.20); mu = (np.abs(z + .515) < .045) & (np.abs(x) < .36) & (y < -.72) if mous else np.zeros(len(v), bool)
    N = P_normals(v, f); ok = np.where(side | chin)[0]; w_ = np.clip((-.18 - z[ok]) / (.75 if L < .3 else .35), 0, 1) * np.clip((.02 - y[ok]) / .3, .05, 1); t_ = np.clip((-.28 - y[ok]) / .25, 0, 1); w_ = w_ * (1 - t_ + t_ * np.clip((-.52 - z[ok]) / .32, 0, 1)); w_ = w_ / w_.sum(); I = np.concatenate([r.choice(ok, n, p=w_), r.choice(np.where(mu)[0], n // 6)] if mous else [r.choice(ok, n, p=w_)]); p = v[I]; d = N[I]; m = np.arange(len(I)) >= n; return p, d, m, L, seed, th
from stage import normals as P_normals
def grow(b, jd, tree, tv):
    p, d, m, L, seed, th = b; r = np.random.RandomState(seed + 1); n = len(p); w = np.clip((-.56 - p[:, 2]) / .22, 0, 1); q = p + np.stack([0 * w, 0 * w, -jd * w], 1); q = tv[tree.query(q)[1]]; K = 8; out = [q - d * .02]; l = np.where(m, .17, L * r.uniform(.6, 1.15, n) * np.where(p[:, 2] < -.75, 1, .55))[:, None] / (K - 1); w = r.normal(0, .22, (n, 3)); ph = r.rand(n) * 6.3; q = out[0]
    for k in range(1, K):
        t = k / (K - 1); g = d * (.9 - .75 * t) + np.array((0, -.42, -1.)) * (.45 + 1.1 * t) + w * .8 + np.stack([np.sin(ph + k), 0 * ph, 0 * ph], 1) * .22; mg = d * .35 + np.stack([np.sign(p[:, 0]) * 1.2, 0 * ph + .05, -.10 - .55 * t + 0 * ph], 1) + w * .3; q = q + unit(np.where(m[:, None], mg, g)) * l; out.append(q)
    P_ = np.stack(out, 1); t = np.linspace(0, 1, K); return tubes(P_, th * r.uniform(.7, 1.2, n)[:, None] * np.where(m, .8, 1)[:, None] * (1 - .80 * t ** 1.8)[None], 5)
def fur_mat(c, name='fur'):
    m = Mat(name, c, rough=.75); m.b.inputs['Sheen Weight'].default_value = .4; m.mul(m.ramp(m.noise(1.6, 5), [(.32, (.40, .34, .30)), (.66, (1.5, 1.4, 1.25))])); return m.m
def pelt(v, f, mask, n, L, R_, seed=1, dn=(0, 0, -1)):
    p, d = roots(v, f, mask, n, seed); r = np.random.RandomState(seed); K = 5; l = L * r.uniform(.6, 1.25, n)[:, None] / (K - 1); w = r.normal(0, .28, (n, 3)) + .5 * np.stack([noise3(p, 3, 1), noise3(p, 3, 2), 0 * p[:, 0]], 1); q = p - d * .02; out = [q]
    for k in range(1, K): t = k / (K - 1); q = q + unit(d * (.80 - .60 * t) + np.array(dn) * (.70 + .7 * t) + w) * l; out.append(q)
    t = np.linspace(0, 1, K); return tubes(np.stack(out, 1), R_ * r.uniform(.7, 1.3, n)[:, None] * (1 - .9 * t ** 1.5)[None], 4)
def mantle_geo(seed):
    f = P.Field([-2.2, -1.9, -3.4], [2.2, 1.9, -1.0], .035); E = f.ell; f.add(E((0, .14, -2.12), (1.74, 1.10, .82)), .1, (0, 0, 0)); f.add(f.path([(-.66, .32, -1.70), (0, .80, -1.52), (.66, .32, -1.70), (.56, -.50, -2.02), (0, -.80, -2.22), (-.56, -.50, -2.02), (-.66, .32, -1.70)], [.30, .36, .30, .26, .25, .26, .30]), .22); a = np.arctan2(f.x, -(f.y - .1)); f.cut(-(f.z + 2.72 + .10 * np.sin(a * 4 + seed) + .05 * np.sin(a * 9)) * -1, .05); f.cut(f.ell((0, .14, -2.85), (1.60, .98, .80)), .08); f.d = (f.d + .03 * np.sin(a * 9 + seed)).astype(np.float32); v, q, _ = f.mesh(); p = pelt(v, q, lambda s: (s[:, 2] > -2.85) & (np.hypot(s[:, 0], s[:, 1] - .15) > .42), 30000, .44, .0115, seed); return (v, q), p
def mantle(par, col, seed=1):
    (v, f), (a, b) = geo('mantle%d' % seed, lambda: mantle_geo(seed)); m = mat('fur%s' % (col,), lambda: fur_mat(col)); obj('mantle', v, f, mat('hide', lambda: fur_mat((.045, .028, .018))), parent=par); obj('fur', a, b, m, parent=par)
def caveman(par, mood, arms, hands, legs=None, who={}, hair=(2.0, .16, .034, 900), hcol=(.030, .017, .010), brd=None, skin=P.SKIN, iris=(.10, .16, .14), cloth=(.20, .115, .06), furc=(.13, .075, .040), headkw={}, body={}, seed=1, fur=1, extra=None):
    """A person in sewn hides with their own hair. Returns the head's empty"""
    who = dict(who, skin=skin); p = P.face(mood) if not isinstance(mood, dict) else mood; hk = dict(dict(hood=0, coif=0, hair=hcol, stubble=0, who=who, iris=iris, dirt=.35), **headkw); g = person(par, p, arms, legs, hands, cloth, hk, dict(dict(patches=0, sleeve=.62, hose=(.15, .085, .045), purse=0, belt=(.10, .05, .025)), **body), skin)
    H = mat('lock%s' % (hcol,), lambda: hair_mat(hcol)); a, b = geo('cap', lambda: cap_((0, 0, 0))); obj('cap', a * (1.012, 1.012, 1.0), b, H, parent=g); a, b = geo('locks%s%d' % (hair, seed), lambda: locks(hair, seed)); obj('locks', a, b, H, parent=g)
    if hair[0] < 1.1: a, b = geo('nap%s' % (hair,), lambda: nap(hair[2])); obj('nap', a, b, H, parent=g)   # short hair: no bare cap at the temples
    if brd:
        root = geo('beard%s%s' % (sorted(who.items()), brd), lambda: beard(who, *brd)); hm = [o for o in g.children if o.name.startswith('head')][0].data; tv = np.empty(len(hm.vertices) * 3, np.float32); hm.vertices.foreach_get('co', tv); tv = tv.reshape(-1, 3); a, b = grow(root, p['open'] * .24 + p['jaw'] * .1, cKDTree(tv), tv); obj('beard', a, b, H, parent=g)
    if fur: mantle(par, furc, seed)
    return g
def necklace(par, z=-2.35, n=26, cols=((.05, .33, .36), (.70, .62, .50), (.03, .06, .28), (.70, .62, .50)), y0=-.98, w=.92, r=.075):
    for i in range(n):
        a = math.pi * (i + .5) / n; x = -w * math.cos(a); d = math.sin(a) ** .8; v, f = lathe([(.02, -.05), (r, -.045), (r * 1.05, 0), (r, .045), (.02, .05)], 14); c = cols[i % len(cols)]; e = empty(par, (x, lerp(-.10, y0, d ** .7), z + .62 - .82 * d), (0, 90, math.degrees(math.atan2(math.cos(a) * -.8, 1)))); obj('bead', v, f, mat('bead%s' % (c,), lambda: Mat('bead', c, rough=.35).m), parent=e)
# ---- places
def rockm(name='rock', c=(.30, .245, .185)):
    m = Mat(name, c, rough=.92); m.mul(m.ramp(m.noise(.45, 6, .65), [(.30, (.42, .38, .36)), (.52, (.95, .92, .88)), (.70, (1.35, 1.28, 1.15))])); m.mul(m.ramp(m.noise(.9, 5, .6, 1.5, stretch=(.35, .35, 3)), [(.36, (.62, .56, .52)), (.60, (1.1, 1.08, 1.05))]), .8); m.bump(m.noise(1.6, 5, .7), .7, .22); m.bump(m.noise(8, 5, .7), .55, .05); m.bump(m.noise(40, 3, .7), .35, .012); return m.m
def cliff(par, w, h, seed=0, amp=1.0, n=(170, 230), over=0, name='rock', c=(.30, .245, .185)):
    """Limestone in beds, broken into blocks. Faces -y, bottom at z=0; over = how far the top leans out"""
    def go():
        x, z = np.meshgrid(np.linspace(-w / 2, w / 2, n[0]), np.linspace(0, h, n[1]), indexing='ij'); p = np.stack([x.ravel(), 0 * x.ravel(), z.ravel()], 1); q = p + (0, seed * 5.3, 0); bed = z.ravel() * .62 + .5 * noise3(q, .33, seed); k = np.floor(bed); u = bed - k; R = np.random.RandomState(seed); off = R.uniform(-1, 1, 200)[k.astype(int) % 200]; xb = x.ravel() * .30 + 3.1 * off + .35 * noise3(q, .8, 2); kb = np.floor(xb); ub = xb - kb; ob = np.sin(kb * 12.9 + k * 78.2) * .5
        y = -.55 * off - .75 * ob + .42 * np.exp(-(np.minimum(u, 1 - u) / .07) ** 2) + .34 * np.exp(-(np.minimum(ub, 1 - ub) / .05) ** 2) - .5 * noise3(q, .28, 1) - .22 * noise3(q, 1.3, 4) - .08 * noise3(q, 4.1, 6); p[:, 1] = y * amp - over * np.clip((z.ravel() / h - .55) / .45, 0, 1) ** 1.6; i = np.arange(n[0] * n[1]).reshape(n); return p, np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    v, f = geo(('cliff', w, h, seed, amp, n, over), go); return obj('cliff', v, f, mat(name, lambda: rockm(name, c)), parent=par)
def soilm(name='soil', c=(.105, .066, .040)):
    m = Mat(name, c, rough=.95); m.mul(m.ramp(m.noise(.8, 6, .7), [(.32, (.5, .46, .42)), (.66, (1.4, 1.32, 1.2))])); m.bump(m.noise(2.5, 5, .7), .6, .09); m.bump(m.noise(14, 5, .75), .7, .03); m.bump(m.noise(60, 3, .7), .5, .008); return m.m
def land(par, w, d, fn, n=180, m=None, key=None):
    def go():
        x, y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-d / 2, d / 2, n), indexing='ij'); p = np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1); p[:, 2] = fn(p); i = np.arange(n * n).reshape(n, n); return p, np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    v, f = geo(key, go) if key else go(); return obj('land', v, f, m or mat('soil', soilm), parent=par)
def floor(par, w=26, d=24, seed=0, stones=60, amp=.16):
    land(par, w, d, lambda p: amp * (noise3(p, .5, seed) + .6 * noise3(p, 1.4, seed + 2) + .3 * noise3(p, 3.7, seed + 4)), key=('floor', w, d, seed, amp)); R = np.random.RandomState(seed + 1)
    for i in range(stones): s = R.uniform(.12, .5) ** 1.3; v, f = block((s * R.uniform(1, 1.7), s * R.uniform(.9, 1.5), s), R.randint(99), 9, s * .46, s * .26); obj('st', v + (R.uniform(-w / 2, w / 2) * .8, R.uniform(-d / 2, d / 2) * .8, s * .12), f, mat('rock', rockm), parent=par)
def fire(par, t, s=1, e=900):
    """A hearth: ring of stones, crossed logs, clay flames that lick"""
    R = np.random.RandomState(3)
    for i in range(11): a = i * 6.283 / 11; v, f = block((.62, .50, .44), i, 8, .13, .07); o = obj('ring', v, f, mat('rock', rockm), parent=par); o.location = (1.25 * s * math.cos(a), 1.25 * s * math.sin(a), .14); o.rotation_euler = (0, 0, a + 1.57)
    char = mat('char', lambda: wood_mat('char', (.022, .014, .010), .9, (5, 5, 1)))
    for i in range(6): a = i * 1.05 + .3; beam(par, (.95 * s * math.cos(a), .95 * s * math.sin(a), .16), (-.12 * math.cos(a), -.12 * math.sin(a), .62), .24, m=char, seed=i, n=8)
    def fl(k): m = Mat('fl%d' % k, (0, 0, 0), rough=1); m.b.inputs['Specular IOR Level'].default_value = 0; m.b.inputs['Emission Color'].default_value = ((1, .19, .004, 1), (1, .38, .015, 1), (1, .66, .12, 1))[k]; m.b.inputs['Emission Strength'].default_value = (.75, 1.5, 3.2)[k]; return m.m
    for i in range(13):
        k = 0 if i < 6 else 1 if i < 10 else 2; a = R.rand() * 6.28; rr = (.62, .36, .14)[k] * s * (.6 + .4 * R.rand()); h = (1.0, 1.35, .95)[k] * s * (.8 + .25 * math.sin(t * (7 + R.rand() * 5) + R.rand() * 6) + .12 * math.sin(t * 17 + i)); q = np.linspace(0, 1, 11); wd = (.21, .19, .15)[k] * s; pts = np.stack([rr * math.cos(a) * (1 - .5 * q) + .13 * s * q * np.sin(q * 4 - t * 9 + i), rr * math.sin(a) * (1 - .5 * q) + .10 * s * q * np.cos(q * 4 - t * 8 + i), .15 + h * q], 1); v, f = tubes(pts[None], (wd * (np.sin(np.pi * np.clip(q * .86 + .14, 0, 1)) ** .8 + .002))[None], 12); o = obj('flame', v, f, mat('fl%d' % k, lambda: fl(k)), parent=par); o.visible_shadow = False
    def em(): m = Mat('ember', (1, .3, .05)); m.b.inputs['Emission Color'].default_value = (1, .30, .04, 1); m.b.inputs['Emission Strength'].default_value = 22; return m.m
    for i in range(12): c = (t * (.30 + .2 * R.rand()) + R.rand()) % 1; a = R.rand() * 6.28; v, f = ico(.022 * s * (1 - c * .7), 1); obj('ember', v + (.35 * s * math.cos(a) + .5 * c * math.sin(a * 3 + t * 2), .35 * s * math.sin(a), .8 + 3.6 * c * s), f, mat('ember', em), parent=par)
    l = light('POINT', (0, 0, 1.15 * s), e=e * flick(t), col=(1, .46, .16), size=.42 * s); l.parent = par
# ---- tools
def flintm(k=1):
    m = Mat('flint', (.135, .122, .105), rough=.40); m.mul(m.ramp(m.noise(2.4 * k, 5, .6, .8), [(.32, (.55, .52, .50)), (.55, (1.1, 1.05, 1)), (.70, (2.3, 2.05, 1.7))])); m.bump(m.noise(5 * k, 2, .5, .6, stretch=(1, 1, .45)), .35, .03 / k); m.bump(m.noise(46, 3, .6), .10, .004); return m.m
def blade(par, L=1.0, W=.20, T=.075, seed=1, m=None):
    """A slim backed flint point (microgravette): one edge razor thin, the other blunted by tiny chips. Tip at +z, base at 0"""
    def go():
        K = 46; z = np.linspace(0, 1, K); R = np.random.RandomState(seed); nz = np.interp(z, np.linspace(0, 1, 19), R.uniform(-1, 1, 19)); half = np.interp(z, [0, .05, .22, .55, .80, .93, 1], [.55, .80, 1, .98, .66, .30, .012]); back = -half * .92 + .05 * np.where(z < .97, nz, 0) - .06 * np.abs(np.sin(z * 34)) * (z < .97); cut = half * 1.0 + .03 * np.sin(z * 31 + 1) * (z < .95); th = np.interp(z, [0, .1, .6, .9, 1], [.7, 1, .95, .55, .05]); rg = back * .30 + cut * .02 + .03 * np.sin(z * 5); r2 = back * .55
        r1 = lerp(back, cut, .34 + .05 * np.sin(z * 7)); r2 = lerp(back, cut, .56 + .06 * np.sin(z * 9 + 2)); X = np.stack([back, back, r1, r2, cut, rg * .2], 1) * W; Y = np.stack([-th * .02, -th * .45, -th * 1.25, -th * 1.2, 0 * th, th * .16], 1) * T; V = np.stack([X, Y, np.repeat(z[:, None], 6, 1) * L], -1).reshape(-1, 3); i = np.arange(K * 6).reshape(K, 6); j = np.roll(i, -1, 1); f = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); f = np.concatenate([f, [[0, 5, 4, 3], [0, 3, 2, 1]], [[i[-1, 0], i[-1, 1], i[-1, 2], i[-1, 3]], [i[-1, 0], i[-1, 3], i[-1, 4], i[-1, 5]]]]); return V, f
    v, f = geo(('blade', L, W, T, seed), go); return obj('blade', v, f, m or mat('flint', flintm), smooth=False, parent=par)
# ---- teeth, 1 unit = 5 mm
ENAMEL = (.74, .64, .47); DENT = (.52, .34, .16); ROT = (.045, .022, .010); ROOT = (.60, .46, .28)
def toothm(name='tooth', old=0):
    m = Mat(name, rough=.30 if not old else .5, sss=.28 if not old else .1, attr=True); m.b.inputs['Coat Weight'].default_value = .35 if not old else .10; m.b.inputs['Coat Roughness'].default_value = .16; m.mul(m.ramp(m.noise(1.7, 5, .6), [(.3, (.80, .75, .68) if not old else (.60, .50, .40)), (.65, (1.08, 1.06, 1.04))]), .8); m.bump(m.noise(2.2, 3), .16, .05); m.bump(m.noise(11, 4, .7), .14 if not old else .4, .012); m.rough(m.ramp(m.noise(6, 4), [(.35, (.22,) * 3 if not old else (.40,) * 3), (.7, (.42,) * 3 if not old else (.75,) * 3)])); return m.m
def molar(seed=1, sz=(1.10, 1.02), cav=None, h=.026, wear=.5, roots_=0, depth=1, scr=0, drill=None):
    """Lower molar, chewing surface at z about 0, neck at -1.15. cav=(x, y, rx, ry, depth): a hole in the chewing surface"""
    def go():
        f = P.Field([-1.32, -1.32, -3.6 if roots_ else -1.75], [1.32, 1.32, .42], h); X, Y, Z = f.x, f.y, f.z; R = np.random.RandomState(seed); a, b = sz; q = np.clip((Z + 1.2) / 1.0, 0, 1); w = .80 + .20 * np.sin(np.clip(q, 0, 1) * 2.1); rr = .46; bx, by = a * w - rr, b * w - rr; d = np.sqrt(np.maximum(np.abs(X) - bx, 0) ** 2 + np.maximum(np.abs(Y) - by, 0) ** 2) - rr; d = np.maximum(d, -(Z + 1.9)) if not roots_ else np.maximum(d, -(Z + 1.55)); top = Z + .16
        k = .16; e = P.smax(d, top, .34); f.d = e.astype(np.float32); f.c = np.broadcast_to(np.array(ENAMEL, np.float32), f.d.shape + (3,)).copy(); f.has = True
        cu = [(-.50, -.52), (.50, -.50), (-.52, .06), (-.48, .54), (.50, .48)]
        for i, (x, y) in enumerate(cu): x, y = x * a + R.uniform(-.05, .05), y * b + R.uniform(-.05, .05); f.add(f.ell((x, y, -.30), (.43, .40, .43 - .13 * wear + R.uniform(-.02, .03))), .13)
        wob = lambda s, t: .07 * np.sin(s * 5 + t) + .03 * np.sin(s * 13 + t * 2); g = np.minimum(np.minimum(np.abs(X - wob(Y, 1 + seed)), np.abs(Y + .20 * b + wob(X, 2)) + .35 * np.clip((X - .55) / .5, 0, 1)), np.abs(Y - .30 * b + wob(X, 3)) + .6 * np.clip(X / .4, 0, 1)); on = np.clip((Z + .45) / .15, 0, 1); gd = np.clip(1 - np.maximum(np.abs(X) / a, np.abs(Y) / b) ** 4, 0, 1); f.d = (f.d + on * gd * (1 - .5 * wear) * (.095 * np.exp(-(g / .075) ** 2) + .065 * np.exp(-(g / .22) ** 2))).astype(np.float32); s = (on * gd * np.exp(-(g / .035) ** 2) * .75)[..., None]; f.c += (np.array((.16, .085, .04), np.float32) - f.c) * s.astype(np.float32)
        if wear:   # chewing on gritty food ground the tips flat; the softer core shows
            for i, (x, y) in enumerate(cu): f.tint(f.ell((x * a, y * b, .06), (.19, .16, .16)), DENT, .08, .75 * wear)
        f.c += (np.array(ROOT, np.float32) - f.c) * (np.clip((-1.02 - Z + .06 * np.sin(X * 4) + .05 * np.sin(Y * 5)) / .10, 0, 1) * .9 + np.clip((-.55 - Z) / .5, 0, 1) * .25)[..., None].clip(0, 1).astype(np.float32)
        if roots_:
            for y in (-.42, .42): f.add(f.path([(0, y, -1.2), (.05, y * 1.15, -2.2), (.10, y * .95 + .15, -3.4)], [.60, .42, .13]), .20, ROOT)
        if cav:
            x, y, rx, ry, dp = cav; n = .07 * np.sin(X * 9 + 2 * np.sin(Z * 6)) * np.sin(Y * 11 + 1) + .035 * np.sin(X * 21 + Z * 17) * np.sin(Y * 19); n = n * (.35 if scr else 1); tp = .50 if scr else .28; taper = 1 - tp * np.clip(-Z / dp, 0, 1); rad = (np.sqrt(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2) / taper - 1) * min(rx, ry) + n; bot = -(Z + dp - .12 * (1 - ((X - x) / rx) ** 2) + n); hole = P.smax(rad, bot, .16)
            lines = []
            if scr:   # V-shaped cuts left by the stone point, levered down the wall
                for i, (an, z0, z1, tw, dd) in enumerate(scr): 
                    s0 = 1 - tp * min(1, -z0 / dp); p0 = np.array((x + rx * s0 * math.cos(an), y + ry * s0 * math.sin(an), z0)); s_ = 1 - tp * min(1, -z1 / dp); p1 = np.array((x + rx * s_ * math.cos(an + tw), y + ry * s_ * math.sin(an + tw), z1)); mid = (p0 + p1) / 2; hole = np.minimum(hole, f.path([p0, mid, p1], [dd * .35, dd, dd * .15])); lines.append((p0, mid, p1, dd))
            de = np.clip(-Z / dp, 0, 1); f.cut(hole.astype(np.float32), .02 if scr else .05); rim = np.clip(1 - np.abs(hole) / .16, 0, 1); c_in = np.array((.30, .17, .075) if scr else (.16, .075, .030), np.float32); dk = np.array((.10, .05, .022) if scr else ROT, np.float32); col = c_in * (1 - de[..., None]) + dk * de[..., None]; near = np.clip(1.15 - np.maximum(hole, 0) / .07, 0, 1)[..., None]; f.c += (col.astype(np.float32) - f.c) * near.astype(np.float32); f.tint(np.maximum(rad, -Z - .5), (.36, .21, .09), .34, .55)
            for a_, b_, c_, dd in lines: f.tint(f.path([a_, b_, c_], [dd * .5, dd * 1.1, dd * .3]) - .004, (.66, .49, .28), .022, .8)
        if drill: 
            for (x, y, r, dp) in drill: f.cut(np.maximum(np.sqrt((X - x) ** 2 + (Y - y) ** 2) - r * np.clip(1 + (Z + .1) * .25, .3, 1.1), -(Z + dp)).astype(np.float32), .025, (.34, .22, .11))
        return f.mesh()
    return geo(('molar', seed, sz, cav, h, wear, roots_, tuple(scr) if scr else 0, tuple(drill) if drill else 0), go)
def gumm():
    m = Mat('gum', rough=.27, attr=True, sss=.35); m.b.inputs['Coat Weight'].default_value = .5; m.b.inputs['Coat Roughness'].default_value = .12; m.mul(m.ramp(m.noise(1.6, 5, .6), [(.3, (.78, .66, .66)), (.68, (1.15, 1.1, 1.1))])); m.bump(m.noise(4, 4), .30, .06); m.bump(m.noise(26, 3, .6), .28, .010); return m.m
GUM = (.50, .135, .115)
def gumrow(ys, half, xw=1.0, z=-1.10, h=.045, back=None, key='g'):
    """Gum along a row of teeth standing on the y axis at ys, with a scallop round each tooth"""
    def go():
        lo, hi = ys[0] - half - 2.6, ys[-1] + half + 2.8; f = P.Field([-2.7, lo, -3.6], [2.7, hi, .9], h); X, Y, Z = f.x, f.y, f.z; f.add(f.path([(0, lo - 1, z - 1.12), (0, ys[-1] + .8, z - 1.12), (0, hi + 1, z - 1.12 + (0 if back is None else back))], [1.36, 1.36, 1.5]), .1, GUM)
        for a, b in zip(ys[:-1], ys[1:]):
            for s in (-1, 1): f.add(f.ell((s * .62, (a + b) / 2, z + .02), (.42, .30, .50)), .28)
        if back is not None: f.add(f.ell((.1, ys[-1] + half + 1.1, z + .10), (1.25, 1.35, .9)), .5)
        for y in ys: d = np.sqrt((X / (xw + .10)) ** 2 + ((Y - y) / (half + .02)) ** 2) - 1; f.add((np.sqrt((d * .95) ** 2 + (Z - z + .10 + .13 * np.cos(np.arctan2(X, Y - y) * 2)) ** 2) - .17).astype(np.float32), .16)
        f.tint(np.maximum(np.abs(X) - 1.2, z - .25 - Z).astype(np.float32), (.56, .20, .165), .5, .6); return f.mesh()
    return geo(('gum', key), go)
def tonguem():
    m = Mat('tongue', (.42, .115, .10), rough=.38, sss=.35); m.b.inputs['Coat Weight'].default_value = .4; m.bump(m.noise(9, 2, .5, kind='ShaderNodeTexVoronoi'), .5, .05); m.bump(m.noise(2, 3), .4, .08); return m.m
def cloth_arm(par, a, b, r0, r1, col, seed=0, key=None):
    """A sleeve from a (wrist) to b, with folds"""
    a, b = np.array(a, float), np.array(b, float); f = P.Field(np.minimum(a, b) - r1 - .2, np.maximum(a, b) + r1 + .2, .032); f.add(f.path([a, (a + b) / 2, b], [r0, (r0 + r1) / 2, r1]), .1, col); u = unit(b - a); s = f.x * u[0] + f.y * u[1] + f.z * u[2]; f.d = (f.d + .025 * np.sin(s * 8 + 2 * np.sin(f.x * 4 + f.z * 3 + seed))).astype(np.float32); f.cut(f.cap(a - u * .4, a + u * .12, r0 * .64), .05); v, q, c = f.mesh(); return obj('sleeve', v, q, mat('body', body_mat), c, parent=par)

def incisor(w=.86, d=.70, hole=0, h=.02, seed=0):
    """Upper front tooth worn almost flat: thin enamel rim round soft brown dentine. hole = radius of the opening into the pulp"""
    def go():
        f = P.Field([-1.1, -1.0, -2.1], [1.1, 1.0, .25], h); X, Y, Z = f.x, f.y, f.z; k = .86 + .14 * np.clip((Z + 1.6) / 1.4, 0, 1); q = (np.abs(X / (w * k)) ** 2.7 + np.abs(Y / (d * k) + .10 * (X / w) ** 2) ** 2.4 + 1e-9) ** (1 / 2.5); r = (q - 1) * min(w, d); top = Z + .02 - .05 * X + .06 * Y + .025 * np.sin(X * 6 + seed) + .05 * np.clip(-r / .4, 0, 1); f.d = (P.smax(np.maximum(r, -(Z + 2.0)), top, .09) + .010 * np.sin(Z * 14 + 2 * np.sin(X * 3)) * np.clip(-Y * 4, 0, 1)).astype(np.float32); f.c = np.broadcast_to(np.array(ENAMEL, np.float32), f.d.shape + (3,)).copy(); f.has = True
        up = np.clip((top + .09) / .05, 0, 1) * np.clip((-r - .075) / .035, 0, 1); f.c += (np.array((.46, .27, .115), np.float32) - f.c) * (up * .95)[..., None].astype(np.float32); f.c += (np.array(ROOT, np.float32) - f.c) * (np.clip((-1.0 - Z) / .25, 0, 1) * .8)[..., None].astype(np.float32)
        if hole: n = .010 * np.sin(np.arctan2(Y - .02, X) * 5 + 1) + .012 * np.sin(np.arctan2(Y, X) * 11 + Z * 8) + .012 * np.sin(Z * 46); f.cut(np.maximum(np.hypot(X, (Y - .02) * .95) - hole * (1 - .22 * np.clip(-Z, 0, 1)) + n, -(Z + 1.05)).astype(np.float32), .035, (.13, .065, .03)); f.tint(np.maximum(np.hypot(X, Y - .02) - hole - .02, -(Z + .3)).astype(np.float32), (.26, .14, .06), .12, .6)
        return f.mesh()
    return geo(('inc', w, d, hole, h, seed), go)
def woodstick(par, a, b, r0, r1, c=(.20, .12, .06), key='stick', seed=1, wob=.6):
    a, b = np.array(a, float), np.array(b, float); q = np.linspace(0, 1, 24)[:, None]; p = a + (b - a) * q; p = p + wob * r0 * np.c_[np.sin(q * 5 + seed), np.cos(q * 4 + seed), 0 * q]; v, f = tubes(p[None], (r0 + (r1 - r0) * q[:, 0])[None] * (1 + .06 * np.sin(q[:, 0] * 40 + seed)), 14); return obj('stick', v, f, mat(key, lambda: wood_mat(key, c, .7, (6, 6, .8))), parent=par)
def sinew(): m = Mat('sinew', (.62, .47, .29), rough=.6, sss=.15); m.bump(m.noise(60, 3, stretch=(1, 1, .2)), .5, .004); return m.m
def bowdrill(par, x, zb=1.15, L=2.3, ang=None, tip=.17):
    """Shaft standing on its flint tip at the origin, turned by the string of a bow that slides along x. 1 = 10.5 cm"""
    r = .042; ang = x / r if ang is None else ang; g = empty(par, (0, 0, 0), (0, 0, math.degrees(ang) % 360)); S = mat('sinew', sinew)
    woodstick(g, (0, 0, tip * .62), (0, 0, L), r * 1.0, r * .92, (.26, .15, .07), 'shaft', wob=.04)
    def fl():   # a narrow drill bit chipped on both long sides
        K = 20; z = np.linspace(0, 1, K); w = np.interp(z, [0, .06, .35, .6, 1], [.10, .24, .34, .62, .70]) * r * (1 + .10 * np.sin(z * 37)); t = w * .72; V = np.stack([np.stack([w * a, t * b, z * tip * 1.05], 1) for a, b in ((-1, 0), (-.35, -1), (.45, -.9), (1, .05), (.35, .95), (-.4, .9))], 1).reshape(-1, 3); i = np.arange(K * 6).reshape(K, 6); j = np.roll(i, -1, 1); return V, np.concatenate([np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4), [[0, 5, 4, 3], [0, 3, 2, 1]]])
    v, f = geo(('bit', tip), fl); obj('bit', v, f, mat('flint', flintm), smooth=False, parent=g)
    q = np.linspace(0, 1, 420); a = q * 7 * 6.283; e_ = np.clip(np.minimum(q, 1 - q) / .035, 0, 1) ** .6; w = (r * 1.10 + .003) - .022 * (1 - e_); obj('bind', *tubes(np.stack([w * np.cos(a), w * np.sin(a), tip * .66 + q * .13], 1)[None], .0105 * (.35 + .65 * e_)[None], 12), S, parent=g)   # both ends go under, into the shaft
    b = empty(par, (x, 0, zb)); H = 1.75; yb = -.30; t = np.linspace(-1, 1, 40); p = np.stack([H * 1.08 * t, yb * .35 - .62 * (1 - np.abs(t) ** 2.2), .02 * np.sin(t * 5)], 1); obj('bow', *tubes(p[None], (.052 - .018 * np.abs(t) ** 2)[None], 12), mat('bow', lambda: wood_mat('bow', (.17, .085, .04), .55, (3, 14, 14))), parent=b)
    ys = yb * .35 - .62 * (1 - .93 ** 2.2); e0 = np.array((-H * 1.0 , ys, 0)); e1 = -e0 * (1, -1, 1); c = np.array((-x, 0, 0.)); rr = r + .010; hs = np.linspace(0, 1, 60); a = -1.57 - .35 + hs * (6.283 * 2 + .7) ; hx = np.stack([rr * np.cos(a) + c[0], rr * np.sin(a), (hs - .5) * .07], 1); path = np.concatenate([e0 + (hx[0] - e0) * np.linspace(0, .97, 14)[:, None], hx, hx[-1] + (e1 - hx[-1]) * np.linspace(.03, 1, 14)[:, None]]); obj('string', *tubes(path[None], np.full((1, len(path)), .0115), 7), S, parent=b)
    for s in (-1, 1): h_ = np.linspace(0, 1, 40); a = h_ * 6.283 * 4; obj('knot', *tubes(np.stack([s * H + (h_ - .5) * .09, ys + .055 * np.cos(a), .055 * np.sin(a)], 1)[None], np.full((1, 40), .011), 6), S, parent=b)
    return g, b
def goat(par, col, t=0, seed=0, graze=0):
    def go():
        f = P.Field([-1.5, -4.6, -.2], [1.5, 3.6, 7.6], .07); E, C = f.ell, f.cap; hd = np.array((0, -3.4, 5.6)) if not graze else np.array((0, -3.5, 1.35)); f.add(E((0, 0, 3.5), (1.0, 2.1, 1.12)), .1, col); f.add(E((0, -1.5, 3.6), (.85, .9, 1.0)), .3); f.add(f.path([(0, -1.9, 3.9), tuple((np.array((0, -1.9, 3.9)) + hd) / 2 + (0, -.25, .1)), tuple(hd + (0, .3, 0))], [.68, .46, .40]), .3); f.add(f.path([tuple(hd + (0, .25, .1)), tuple(hd + (0, -.45, -.25)), tuple(hd + (0, -1.0, -.62))], [.42, .34, .22]), .15); f.add(C(tuple(hd + (0, -.75, -.75)), tuple(hd + (0, -.62, -1.35)), .11, .03), .1, (.05, .03, .02))
        for s in (-1, 1):
            for y in (-1.35, 1.45): f.add(f.path([(s * .52, y, 2.9), (s * .55, y + .12, 1.5), (s * .55, y, .3)], [.42, .21, .15]), .2); f.add(E((s * .55, y - .05, .14), (.20, .25, .17)), .05, (.03, .02, .015))
            f.add(f.path([tuple(hd + (s * .35, .22, .25)), tuple(hd + (s * .95, .30, .02))], [.15, .06]), .08); f.add(f.path([tuple(hd + (s * .17, .10, .40)), tuple(hd + (s * .26, .35, 1.0)), tuple(hd + (s * .40, .95, 1.35)), tuple(hd + (s * .55, 1.45, 1.2))], [.13, .11, .08, .03]), .03, (.13, .095, .06)); f.add(E(tuple(hd + (s * .33, -.12, .12)), (.07, .09, .08)), .01, (.01, .008, .006))
        f.add(f.path([(0, 2.0, 4.1), (0, 2.6, 4.5)], [.22, .10]), .15); f.d = (f.d + .03 * np.sin(f.z * 9 + 3 * np.sin(f.y * 3 + seed)) * np.sin(f.y * 7)).astype(np.float32); f.tint(f.z - 1.3, tuple(np.array(col) * .35), .8, .8); return f.mesh()
    v, f, c = geo(('goat', col, seed, graze), go); return obj('goat', v, f, mat('goat', goatm), c, parent=par)
def goatm(): m = Mat('goat', rough=.85, attr=True); m.mul(m.ramp(m.noise(1.2, 5, .7), [(.35, (.6, .55, .5)), (.65, (1.2, 1.15, 1.1))])); m.bump(m.noise(9, 4, .7, stretch=(1, 1, .3)), .8, .06); m.bump(m.noise(30, 3), .4, .015); return m.m
def mudm(): m = Mat('mud', rough=.97, attr=True); m.mul(m.ramp(m.noise(.7, 6, .7), [(.3, (.70, .66, .62)), (.66, (1.15, 1.1, 1.05))])); m.bump(m.noise(2.2, 6, .7), .6, .07); m.bump(m.noise(18, 4, .7), .6, .02); return m.m
BR = dict(ratio=(2.5, 3.6), mortar=(.25, .165, .098), mw=-.5)
def hut(par, w, d, h, seed=0, door=0):
    """A flat-roofed house of long sun-dried bricks"""
    MATS['stone'] = mat('mud', mudm); R = np.random.RandomState(seed); base = (.40, .265, .155)
    wall(par, w, h, seed + 1, int(h / .62), base, .7, **BR); 
    for s in (-1, 1): wall(empty(par, (s * w / 2, d / 2, 0), (0, 0, s * 90)), d, h, seed + 5 + s, int(h / .62), base, .7, **BR)
    v, f = block((w + .9, d + .9, .55), seed, 24, .14, .07); obj('roof', v + (0, d / 2, h + .1), f, mat('mud', mudm), np.tile(np.array((.44, .30, .18)), (len(v), 1)), parent=par)
    for i in range(int(w / 1.7)): x = -w / 2 + 1 + i * 1.7; beam(par, (x, -1.15 - .4 * R.rand(), h - .45), (x, 1, h - .45), .34, m=mat('pole', lambda: wood_mat('pole', (.16, .095, .05))), seed=i, n=8)
    if door: v, f = block((2.9, .5, 7.2), 3, 12, .35, .05); obj('door', v + (door, -.38, 3.5), f, mat('dark', lambda: Mat('dark', (.010, .007, .005), rough=.9).m), parent=par); beam(par, (door - 2.1, -.6, 7.3), (door + 2.1, -.6, 7.3), .5, m=mat('pole', lambda: 0), seed=5, n=10)
