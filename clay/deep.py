"""Kit for the coelacanth film (South Africa 1938): the fish alive and as a fossil, a steam trawler, a sea of glowing wave lines, a taxi, a tyrannosaur, a sea cave. Made for neon.py: smooth shapes, clear colours, dark rooms."""
from mary import *; import mary
Mat.bump = lambda s, *a, **k: s; _mul = Mat.mul; Mat.mul = lambda s, sock, amt=1: _mul(s, sock, amt * .25)   # no grain: every bump would become a line
def flat(name, c, rough=.6): return mat('fl%s%s' % (name, c), lambda: Mat(name, c, rough=rough).m)
def vcol(name='vcol', rough=.5): return mat('v' + name, lambda: Mat(name, rough=rough, attr=True).m)
def glow(c, e=2.0): return mat('gl%s%s' % (c, e), lambda: labm(c, e))
def lit(o): o.visible_shadow = False; o.visible_diffuse = o.visible_glossy = False; return o
def lines(par, P_, r, m, n=5, name='ln'):
    """Glowing or solid strokes: a list of (points, 3) arrays"""
    V = []
    for i, p in enumerate(P_): p = np.asarray(p, float); q = np.interp(np.linspace(0, 1, max(4, len(p))), np.linspace(0, 1, len(p)), np.arange(len(p))); R_ = np.full((1, len(p)), r if np.isscalar(r) else r[i]); V.append(tubes(p[None], R_, n))
    return many(par, name, V, m)
def dark(r, sun=3.2, at=(-9, -12, 14), c=(1, .92, .82), sky=(.25, .40, .70), k=.35, rim=1500):
    world(sky, k); light('SUN', at, (0, 0, 0), sun, c, .06).parent = r
    if rim: light('AREA', (8, 9, 14), (0, 0, 6), rim, (.35, .60, 1), 3).parent = r
def tall(o):
    for q in o.data.vertices: q.co.x *= 3; q.co.z = 400 if q.co.z > 0 else q.co.z
    return o
def night(r, c0=(.004, .010, .030), c1=(.001, .002, .010), z0=0, z1=40, y=120, n=140, seed=1, e=1.0):
    tall(back(r, c0, c1, z0, z1, y, e)); R = np.random.RandomState(seed); b, f = ico(1, 1); lit(many(r, 'stars', [(b * R.choice([.10, .16, .26]) * y / 110 + (R.uniform(-.42, .42) * y, y - 2, z0 + 4 + R.uniform(0, 1) ** .8 * y * .75), f) for _ in range(n)], glow((.75, .88, 1), 2.2)))
def motes(r, n, u, box_=((-9, 9), (-6, 14), (-14, 14)), seed=2, s=.035, up=.35, c=(.35, .75, 1), e=1.2):
    R = np.random.RandomState(seed); q = R.rand(n, 3); lo, hi = np.array(box_, float).T; p = lo + (hi - lo) * q; p[:, 2] = lo[2] + (p[:, 2] - lo[2] + u * up) % (hi[2] - lo[2]); p[:, 0] += .25 * np.sin(u * .8 + q[:, 1] * 20); b, f = ico(1, 1); lit(many(r, 'motes', [(b * s * (.5 + k[0]) + a, f) for a, k in zip(p, R.rand(n, 1))], glow(c, e)))
def sea(r, t, z=0, y0=-12, y1=110, w=90, rows=30, amp=.5, c=(.05, .42, .75), e=.9, hole=None):
    """Night sea: dark water, and one stroke of light along each row of waves"""
    def H(x, y): p = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); return (amp * (.6 * np.sin(x * .33 + t * .9 + y * .21) + .45 * np.sin(x * .71 - t * 1.2 + y * .5)) + amp * .5 * noise3(p + (t * .5, 0, 0), .55, 3).reshape(np.shape(x)))
    yy = y0 + (y1 - y0) * np.linspace(0, 1, rows * 4) ** 1.9; X, Y = np.meshgrid(np.linspace(-w, w, 260), yy, indexing='ij'); obj('sea', *grid(X, Y, z + H(X, Y)), flat('sea', (.004, .018, .045), .25), parent=r); P_, R_ = [], []; rs = np.random.RandomState(6)
    for i, y in enumerate(y0 + (y1 - y0) * np.linspace(0, 1, rows) ** 1.9):
        d = max(4, y - y0 + 10); x = np.linspace(-1, 1, 150) * min(w, d * .75); 
        for k in range(2):
            a, b = sorted(rs.uniform(-1, 1, 2)); a, b = (a - .35, b + .35) if b - a < .6 else (a, b); m = x[(x > a * abs(x[0])) & (x < b * abs(x[0]))]
            if len(m) > 6: yk = y + k * (y1 - y0) * .004; P_.append(np.stack([m, 0 * m + yk, z + H(m, 0 * m + yk) + .03], 1)); R_.append(.0016 * d + .006)
    lit(lines(r, P_, R_, glow(c, e), 4, 'waves')); return H
# ---------------------------------------------------------------- the coelacanth. Head to -x, 10.3 long = 1.5 m next to our people
BLU, SPOT = np.array((.022, .085, .30)), np.array((.70, .82, .95))
HX = [-5.0, -4.85, -4.5, -4.0, -3.2, -2.2, -1.0, .2, 1.4, 2.4, 3.2, 3.9, 4.6]; HZ = [.16, .42, .80, 1.12, 1.38, 1.50, 1.50, 1.40, 1.20, .98, .74, .46, .18]
def coelbody():
    f = P.Field([-5.3, -1.15, -1.8], [5.0, 1.15, 1.8], .034); X, Y, Z = f.x, f.y, f.z; x = X.ravel(); from scipy.interpolate import PchipInterpolator as PI; hz = PI(HX, HZ)(np.clip(x, -5, 4.6))[:, None, None]; wy = hz * np.interp(x, [-5, -4, -2, 1, 3, 4.6], [.85, .66, .58, .52, .40, .32])[:, None, None]; zc = np.interp(x, [-5, -4.2, -3, 4.6], [-.10, -.02, .0, .02])[:, None, None]
    f.d = np.maximum((np.sqrt((Y / wy) ** 2 + ((Z - zc) / hz) ** 2) - 1) * wy * .8, np.maximum(-5.0 - X, X - 4.6)).astype(np.float32); f.c = np.broadcast_to(np.float32(BLU), f.d.shape + (3,)).copy(); f.has = True
    for s in (-1, 1):
        f.add(f.path([(-4.86, s * .20, -.30), (-4.4, s * .56, -.62), (-3.75, s * .72, -.80), (-3.3, s * .66, -.66)], [.12, .15, .16, .10]), .10); f.cut(f.path([(-5.02, s * .10, -.10), (-4.6, s * .60, -.30), (-4.1, s * .84, -.46), (-3.72, s * .92, -.44)], [.030, .035, .035, .015]), .05, (.004, .010, .03))   # the wide mouth
        f.add(f.path([(-3.0, s * .62, .95), (-2.45, s * .80, .35), (-2.35, s * .84, -.25), (-2.75, s * .74, -.88)], [.08, .13, .14, .08]), .10); f.cut(f.path([(-2.82, s * .70, 1.05), (-2.22, s * .92, .38), (-2.12, s * .94, -.30), (-2.6, s * .80, -1.02)], [.02, .045, .045, .02]), .05, (.006, .02, .07))   # gill cover
        f.add(f.ell((-4.12, s * .60, .34), (.36, .22, .34)), .12); f.cut(f.ell((-4.12, s * .80, .34), (.27, .14, .27)), .03, (.01, .02, .05)); f.cut(f.ell((-4.72, s * .34, .16), (.05, .06, .05)), .03)
    v, q, c = f.mesh(); R = np.random.RandomState(11); th = np.arctan2(v[:, 2], np.abs(v[:, 1]) * 1.7 + 1e-4) ; side = v[:, 1] > 0
    sc = (v[:, 0] > -2.15); u = v[:, 0] / .30; w = th / .22; ro = np.floor(w); uu = u + .5 * (ro % 2); fx = uu - np.floor(uu); fw = w - ro; ring = np.exp(-((np.hypot((fx - .15) / .85, (fw - .5) / .62) - .80) / .10) ** 2); c = c * (1 + (1.9 * ring * sc * np.clip((np.abs(v[:, 1]) - .08) / .1, 0, 1))[:, None])   # scales
    m = np.zeros(len(v))
    for i in range(95):
        x0, t0, s0 = R.uniform(-4.4, 4.0), R.uniform(-1.2, 1.25), R.rand() < .5; r0 = R.choice([.07, .11, .17, .23], p=[.3, .35, .22, .13]); h_ = np.interp(x0, HX, HZ)
        if np.hypot(x0 + 4.12, h_ * math.sin(t0) - .34) < .62 or (x0 < -3.6 and t0 < 0): continue
        d = np.hypot(v[:, 0] - x0, (th - t0) * h_ * .8) + r0 * (.10 * np.sin(2 * (q_ := np.arctan2((th - t0) * h_ * .8, v[:, 0] - x0)) + i) + .08 * np.sin(3 * q_ + 2 * i)); m = np.maximum(m, np.clip((r0 - d) / .05 + .5, 0, 1) * (side == s0))
    c = c * (1 - m[:, None]) + SPOT * m[:, None]; return v, q, c
def fingeo(lobe, L, n, spread, r0=.42, back_=0, seed=0):
    """One fin in its own plane: it grows along +x, spreads in z. lobe = length of the fleshy limb"""
    def go():
        out = []; A = np.linspace(-spread, spread, n)
        if lobe: f = P.Field([-.35, -.40, -.75], [lobe + .35, .40, .75], .035); f.add(f.path([(-.15, 0, 0), (lobe * .5, 0, 0), (lobe * .92, 0, 0)], [r0 * .72, r0 * .9, r0 * .55]), .05, BLU); f.d = np.maximum(f.d, np.abs(f.y) - .20).astype(np.float32); v, q, c = f.mesh(); w = v[:, 0] / .22 + .5 * (np.floor(v[:, 2] / .2) % 2); c = c * (1 + 1.6 * np.exp(-(((w % 1) - .5) / .14) ** 2))[:, None]; m = np.exp(-(np.hypot(v[:, 0] - lobe * .45, v[:, 2] - .1) / .11) ** 4)[:, None]; out.append((v, q, c * (1 - m) + SPOT * m))
        else: out.append(None)
        k = np.linspace(0, 1, 14); E_ = lobe * .55 if lobe else -.10; ra, me = [], []
        for i, a in enumerate(A):
            q = abs(i / (n - 1) * 2 - 1); ln = L * (1 - .42 * q ** 1.8) * (1 + .05 * math.sin(i * 5 + seed)); b = np.array((E_ * (1 - .35 * q) if lobe else -.1, 0, (r0 * .85 if lobe else L * .42) * math.sin(a) / max(.4, math.sin(spread)))); p = b + np.stack([np.cos(a * (.75 + .25 * k)), 0 * k, np.sin(a * (.75 + .25 * k))], 1) * (k * ln)[:, None] + np.stack([back_ * k ** 2, 0 * k, 0 * k], 1); ra.append(p)
        ra = np.array(ra); i = np.arange(n * 14).reshape(n, 14); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); out.append(ra); out.append(f); return out
    return geo(('fin', lobe, L, n, spread, r0, back_, seed), go)
def fin(par, at, ax, up, lobe, L, n=9, spread=.6, sway=0, r0=.42, seed=0, M=None, wave=0):
    """ax = direction it grows, up = direction it spreads; sway = soft bending of the rays to one side"""
    a = Vector(ax).normalized(); z = Vector(up); z = (z - a * z.dot(a)).normalized(); e = empty(par, at); e.rotation_euler = Matrix((a, z.cross(a), z)).transposed().to_euler(); b, ra, f = fingeo(lobe, L, n, spread, r0, 0, seed); m_ = M or vcol('coel', .4)
    if b: obj('lobe', b[0], b[1], m_, b[2], parent=e)
    p = ra.copy(); k = np.linspace(0, 1, 14)[None] ** 1.6; p[..., 1] += k * (sway + .10 * np.sin(wave + np.arange(len(p))[:, None] * .5)); obj('memb', p.reshape(-1, 3), f, m_, np.tile(BLU * .8, (p.size // 3, 1)), parent=e); obj('rays', *tubes(p, np.tile(np.linspace(.030, .012, 14), (len(p), 1)), 5), flat('ray', (.10, .42, .85)), parent=e)
def coel(par, t=0, s=1, speed=1, sway=1, gape=0, eyec=(.55, 1.0, .75), eyee=.9):
    """The living fish: the paired fins move like legs, front left together with back right"""
    g = empty(par); g.scale = (s,) * 3; v, f, c = geo('coel', coelbody); w = t * 1.7 * speed; D = lambda x: sway * (.02 + .22 * np.clip((x + 1.5) / 6.5, 0, 1) ** 1.6) * np.sin(w * 1.1 - x * .42); q = np.array(v, float); q[:, 1] += D(q[:, 0]); obj('coel', q, f, vcol('coel', .4), c, parent=g)
    for k in (-1, 1):
        e = empty(g, (-4.12, k * .60, .34)); b, bf = ico(1, 4); b = b / np.linalg.norm(b, axis=1)[:, None]; a = np.degrees(np.arccos(np.clip(k * b[:, 1], -1, 1))); col = np.where((a < 30)[:, None], (.004, .01, .02), np.array(eyec) * .55); obj('eye', b * .27, bf, vcol('eyec', .15), col, parent=e); x = np.linspace(0, 2 * np.pi, 26); lit(lines(e, [np.stack([.145 * np.cos(x), 0 * x + k * .232, .145 * np.sin(x)], 1)], .016, glow(tuple(eyec), eyee * 1.6)))
        ph = w * 1.15 + (0 if k < 0 else math.pi); a1, a2 = .55 * math.sin(ph) * sway, .55 * math.sin(ph + math.pi) * sway
        fin(g, (-1.95, k * .72, -.62), (.62 - .5 * a1, k * .62, -.72 - .25 * a1), (.75, 0, .55 + .5 * a1), .95, 1.75, 11, .62, .25 * math.cos(ph) * k, .40, 1, wave=ph); fin(g, (.15, k * .36, -1.18), (.55 - .45 * a2, k * .42, -.80 - .2 * a2), (.80, 0, .5 + .4 * a2), .80, 1.35, 10, .60, .2 * math.cos(ph + 3.1) * k, .34, 2, wave=ph)
    y = lambda x: float(D(np.array(x, float))); m = .30 * math.sin(w * 1.15) * sway
    fin(g, (-1.0, y(-1.0), 1.38), (.62, 0, .85), (-.8, 0, .6), 0, 1.75, 8, .55, .08 * math.sin(w), seed=3); fin(g, (1.35, y(1.35), 1.02), (.70, m, .72), (-.7, 0, .7), .72, 1.25, 10, .62, m * .5, .34, 4, wave=w); fin(g, (1.75, y(1.75), -.92), (.70, -m, -.72), (.7, 0, .7), .72, 1.25, 10, .62, -m * .5, .34, 5, wave=w)
    P_, R_ = [], []   # tail: two even fans and a small third lobe between them
    for sg in (-1, 1):
        fan = []
        for i in range(17): x0 = 2.35 + .135 * i; z0 = sg * float(np.interp(x0, HX, HZ)) * .92; L = 1.35 - .35 * abs(i / 16 - .35) - .012 * i; a = math.radians(62 - 2.6 * i); k = np.linspace(0, 1, 10); x = x0 + L * k * math.cos(a) * 1.0; z = z0 + sg * L * k * math.sin(a); fan.append(np.stack([x, D(x0) + .10 * sway * k * np.sin(w * 1.1 - x * .42), z], 1))
        fan = np.array(fan); i = np.arange(170).reshape(17, 10); obj('memb', fan.reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), vcol('coel', .4), np.tile(BLU * .8, (170, 1)), parent=g); P_ += list(fan)
    for i in range(7): a = math.radians(-40 + 80 * i / 6); k = np.linspace(0, 1, 10); x = 4.5 + .85 * k * math.cos(a); P_.append(np.stack([x, D(4.6) + .12 * sway * k * np.sin(w * 1.1 - 2.1), .55 * k * math.sin(a)], 1))
    obj('rays', *tubes(np.array(P_), np.tile(np.linspace(.030, .012, 10), (len(P_), 1)), 5), flat('ray', (.10, .42, .85)), parent=g); return g
def bones():
    """The same fish as strokes in the xz plane: outline, head plates, hollow spines, rays. In drawing order"""
    x = np.linspace(-5, 4.5, 60); from scipy.interpolate import PchipInterpolator as PI; h = PI(HX, HZ)(np.clip(x, -5, 4.6)); T_ = lambda a, b, c: np.stack([a, 0 * a, b], 1); S = [T_(x, h, 0), T_(x, -h, 0)]; q = np.linspace(0, 2 * np.pi, 24); S.append(T_(-4.12 + .27 * np.cos(q), .34 + .27 * np.sin(q), 0)); p2 = lambda L, n=16: (lambda a: T_(*[np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(a)), a[:, i]) for i in (0, 1)], 0))(np.array(L, float))
    S += [p2([(-5, -.12), (-4.6, -.30), (-4.1, -.46), (-3.6, -.44)]), p2([(-2.82, 1.25), (-2.3, .5), (-2.15, -.25), (-2.6, -1.35)]), p2([(-3.6, 1.2), (-3.45, .4), (-3.5, -.4), (-3.9, -1.0)]), p2([(-4.6, .75), (-3.9, .75), (-3.2, .85), (-2.7, 1.0)]), p2([(-3.5, -.1), (-2.9, -.2), (-2.2, -.2)]), p2([(-2.1, .16), (4.4, .10)], 40), p2([(-2.1, -.10), (4.4, -.08)], 40)]
    for i in range(30): a = -1.95 + i * .205; k = np.linspace(0, 1, 8); H_ = float(np.interp(a + .45, HX, HZ)) * .88; S.append(T_(a + .5 * k, .16 + (H_ - .16) * k, 0)); S.append(T_(a + .5 * k, -.10 - (H_ - .10) * k, 0))
    def fan(at, ang, sp, L, n, b=.25):
        for i in range(n): a = math.radians(ang + sp * (i / (n - 1) * 2 - 1)); k = np.linspace(0, 1, 8); l = L * (1 - .3 * abs(i / (n - 1) * 2 - 1) ** 2); S.append(T_(at[0] + (b + l * k) * math.cos(a), at[1] + (b + l * k) * math.sin(a), 0))
    fan((-1.0, 1.35), 52, 32, 1.5, 8, .1); fan((1.35, 1.1), 45, 34, 1.35, 9, .55); fan((1.75, -1.0), -45, 34, 1.35, 9, .55); fan((-1.95, -.75), -48, 34, 1.6, 10, .7); fan((.15, -1.3), -50, 34, 1.3, 9, .6)
    for sg in (1, -1):
        for i in range(16): x0 = 2.4 + .14 * i; z0 = sg * float(np.interp(x0, HX, HZ)); a = math.radians(60 - 2.6 * i); k = np.linspace(0, 1, 8); S.append(T_(x0 + 1.2 * k * math.cos(a), z0 + sg * 1.2 * k * math.sin(a), 0))
    fan((4.45, 0), 0, 40, .8, 6, .05); return S
def strokes(par, upto=1, r=.05, m=None, s=1, simple=0):
    """bones(), drawn as far as upto"""
    S = geo('bones', bones); S = S if not simple else S[:3] + S[3:5] + S[6:7] + [p for i, p in enumerate(S[70:]) if i % 2 == 0]; L = np.array([np.linalg.norm(np.diff(p, axis=0), axis=1).sum() for p in S]); c = np.concatenate([[0], np.cumsum(L)]) / L.sum(); Q = []; tip = S[0][0]
    for p, a, b in zip(S, c[:-1], c[1:]):
        if upto <= a: break
        k = min(1, (upto - a) / (b - a)); i = np.linspace(0, k * (len(p) - 1), max(3, int(len(p) * k) + 1)); p = np.stack([np.interp(i, np.arange(len(p)), p[:, j]) for j in range(3)], 1); Q.append(p * s); tip = p[-1] * s
    if Q: lines(par, Q, r, m or flat('bone', (.62, .36, .10)), 5, 'bones')
    return tip
def rock(par, w=12.6, h=6.6, d=1.2, seed=3, c=(.115, .070, .045), bones_=1):
    """A slab of stone with the fossil in it. Faces -y"""
    def go():
        n = 150; X, Z = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n), indexing='ij'); a = np.arctan2(Z, X); r_ = np.maximum(np.abs(X), np.abs(Z)); k = 1 + .05 * np.sin(a * 5 + seed) + .035 * np.sin(a * 11 + 2 * seed) + .02 * np.sin(a * 23); x, z = X * w / 2 * k, Z * h / 2 * k; p = np.stack([x.ravel(), 0 * x.ravel(), z.ravel()], 1); e = np.clip((1 - r_) / .06, 0, 1); y = (1 - e) ** 2 * d - .10 * noise3(p, .5, seed).reshape(X.shape) * e; l = np.exp(-(((z * 1.3 + .3 * np.sin(x * .5 + seed) + .15 * noise3(p, .6, 5).reshape(X.shape)) % 1 - .5) / .06) ** 2); v, f = grid(x, y, z); return v, f, np.array(c) * (1 + .55 * l.ravel())[:, None]
    v, f, col = geo(('rock', w, h, seed), go); obj('rock', v, f, vcol('rock', .9), col, parent=par)
    if bones_: strokes(empty(par, (0, -.14, 0)), 1, .042)
# ---------------------------------------------------------------- tyrannosaur, about 24 long and 12 high, looks to -x
REX = (.34, .15, .035)
def rexbody():
    f = P.Field([-6.2, -2.4, -.3], [15.5, 2.4, 12.5], .10); f.add(f.path([(-4.6, 0, 9.9), (-2.8, 0, 8.6), (0, 0, 7.6), (3, 0, 7.3), (6.5, 0, 7.4), (11, 0, 7.7), (15, 0, 8.3)], [.95, 1.25, 1.75, 1.55, .95, .50, .10]), .5, REX); f.add(f.ell((.2, 0, 7.0), (2.6, 1.35, 1.9)), .6)
    for s, k in ((-1, .9), (1, -1.1)): f.add(f.path([(1.9, s * .95, 7.2), (.7 + k * .5, s * 1.25, 4.9), (2.3 + k * .9, s * 1.2, 2.5), (1.1 + k * 1.1, s * 1.2, .55)], [1.45, .85, .46, .36]), .35); [f.add(f.path([(1.1 + k * 1.1, s * 1.2, .5), (-.2 + k * 1.1, s * 1.2 + j, .25), (-1.0 + k * 1.1, s * 1.2 + 1.5 * j, .12)], [.34, .26, .10]), .15) for j in (-.5, 0, .5)]
    for s in (-1, 1): f.add(f.path([(-2.1, s * 1.05, 7.2), (-2.6, s * 1.35, 6.4), (-3.3, s * 1.3, 6.3)], [.32, .20, .13]), .15); [f.add(f.path([(-3.3, s * 1.3, 6.3), (-3.75, s * 1.3 + j, 6.05)], [.09, .04]), .05) for j in (-.12, .12)]
    v, q, c = f.mesh(); st = np.clip(np.sin(v[:, 0] * 1.9 + .8 * np.sin(v[:, 2] * 1.4)) * 3, 0, 1) * np.clip((v[:, 2] - 7.4) / 1.2, 0, 1); return v, q, c * (1 - .6 * st[:, None])
def rexhead(jaw):
    f = P.Field([-4.4, -1.2, -1.9], [1.5, 1.2, 1.5], .06)
    if not jaw:
        f.add(f.path([(.6, 0, -.1), (-1.0, 0, .25), (-2.6, 0, .05), (-3.6, 0, -.10)], [1.0, .95, .66, .48]), .25, REX); f.cut(f.z + .32 - .05 * f.x * 0, .06)
        for s in (-1, 1): f.add(f.ell((-1.05, s * .72, .85), (.42, .20, .20)), .12); f.cut(f.ell((-3.75, s * .30, .18), (.12, .10, .08)), .04); f.cut(f.ell((-1.9, s * .85, .22), (.42, .18, .28)), .1); f.add(f.ell((-1.0, s * .80, .52), (.17, .10, .17)), .02, (1., .75, .1)); f.tint(f.ell((-1.0, s * .90, .52), (.06, .08, .12)), (0, 0, 0), .02); [f.add(f.cap((-.7 - .30 * i, s * (.70 - .035 * i), -.22), (-.68 - .30 * i, s * (.68 - .035 * i), -.62 - .13 * math.sin(i * 1.3)), .085, .02), .02, (.72, .66, .50)) for i in range(10)]
    else:
        f.add(f.path([(.4, 0, -.7), (-1.4, 0, -.92), (-3.3, 0, -.86)], [.60, .42, .32]), .2, tuple(np.array(REX) * .85)); [f.add(f.cap((-.9 - .30 * i, s * (.42 - .02 * i), -.62), (-.92 - .30 * i, s * (.40 - .02 * i), -.30), .07, .02), .02, (.72, .66, .50)) for i in range(8) for s in (-1, 1)]
    return f.mesh()
def rex(par, roar=0, nod=0):
    v, f, c = geo('rexb', rexbody); obj('rex', v, f, vcol('rex'), c, parent=par); h = empty(par, (-4.9, 0, 10.4), (0, nod, 0)); v, f, c = geo('rexh', lambda: rexhead(0)); obj('rexh', v, f, vcol('rex'), c, parent=h); j = empty(h, (0, 0, -.2), (0, -26 * roar, 0)); v, f, c = geo('rexj', lambda: rexhead(1)); obj('rexj', v + (0, 0, .2), f, vcol('rex'), c, parent=j)
# ---------------------------------------------------------------- boats
def hullg(L, B, D, sheer=1.6, n=60, m=20, fine=.55):
    u = np.linspace(-1, 1, n); w = np.linspace(-1, 1, 2 * m + 1); U, W_ = np.meshgrid(u, w, indexing='ij'); b = B / 2 * (1 - np.abs(U) ** (2.4 if fine else 3)) ** .6 * np.where(U > 0, 1 - .15 * U, 1); a = np.abs(W_); y = np.sign(W_) * b * a ** .55; z = -D * (1 - a ** 2.2) + sheer * np.abs(U) ** 2.2 * np.where(U < 0, 1.35, .8) * a ** 1.5; x = U * L / 2 - .10 * L * np.where(U < 0, U ** 2, 0) * a ** 2 * .6; return grid(x, y, z), u, b[:, -1], z[:, -1], x[:, -1]
def trawler(par, t=0, name='NERINE'):
    """A steam trawler, bow to -x, 28 long, deck at z = 0"""
    (v, f), u, b, z, x = hullg(28, 6.4, 3.6); c = np.where(v[:, 2:3] < -1.9, np.array((.30, .030, .025)), np.array((.03, .045, .075))); obj('hull', v, f, vcol('hull'), c, parent=par); H = lambda q: (np.interp(q, x, b), np.interp(q, x, z)); dk = grid(np.stack([x, x], 1), np.stack([-b, b], 1), np.stack([z, z], 1) - .5); obj('deck', *dk, flat('deck', (.16, .09, .04)), parent=par); lines(par, [np.stack([x, s * b, z + .1], 1) for s in (-1, 1)], .11, flat('rail', (.75, .62, .35)))
    W_, G_ = flat('cream', (.62, .55, .40)), glow((1, .72, .30), 1.6)
    box(par, (5.2, 0, 1.4), (7.5, 4.0, 3.4), W_, 1, .15); box(par, (3.0, 0, 4.6), (3.2, 3.6, 3.2), W_, 2, .15); box(par, (3.0, 0, 6.35), (4.0, 4.2, .3), flat('red', (.45, .05, .03)), 3, .08)
    for q in (2.2, 3.05, 3.9): lit(box(par, (q, -1.82, 5.0), (.62, .06, .95), G_, 1, .05))
    for q in (3.6, 5.2, 6.8): v, f = lathe([(.001, 0), (.32, 0), (.32, .05), (.001, .05)], 20); lit(obj('port', v[:, [0, 2, 1]] * (1, -1, 1) + (q, -2.02, 1.7), f, G_, parent=par))
    v, f = lathe([(1.0, 0), (.95, 4.4), (1.05, 4.5), (.8, 4.5), (.8, 3)], 30); obj('funnel', v + (6.6, 0, 3), f, flat('fun', (.50, .28, .04)), parent=par); v, f = lathe([(1.02, 3.0), (1.02, 3.9)], 30); obj('band', v + (6.6, 0, 3), f, flat('red', (.45, .05, .03)), parent=par)
    M_ = flat('mast', (.42, .24, .10)); beam(par, (-6.5, 0, -.5), (-6.9, 0, 14), .34, m=M_, n=6); beam(par, (10.6, 0, 0), (10.9, 0, 10), .28, m=M_, n=6); beam(par, (-6.7, 0, 3), (-1.0, 0, 9.5), .24, m=M_, n=6); R_ = [((-6.9, 0, 14), (-13.4, 0, 1.8)), ((-6.9, 0, 14), (10.9, 0, 10)), ((-6.9, 0, 14), (-1, 0, 9.5)), ((-6.8, 0, 12), (-9, -2.4, .6)), ((-6.8, 0, 12), (-4.5, -2.9, .2)), ((10.9, 0, 10), (13.4, 0, 1.0)), ((10.9, 0, 9), (8.8, -2.3, .3))]; lines(par, [np.linspace(a, b_, 8) for a, b_ in R_], .035, flat('rope', (.60, .55, .42)))
    for p, cc in (((-6.95, -.3, 11.5), (1, .85, .5)), ((-7, 0, 14.2), (1, .95, .8)), ((3, -1.9, 6.0), (.2, 1, .4))): v, f = ico(.28, 2); lit(obj('lamp', v + p, f, glow(cc, 3.2), parent=par))
    bx, bz = -10.4, .35; o = text(par, name, (bx + .3, -float(H(bx)[0]) - .12, bz - .15), 1.0, (.80, .78, .70), (90, 0, -17)); return g_smoke(par, t)
def g_smoke(par, t):
    P_ = []
    for i in range(4): k = np.linspace(0, 1, 40); P_.append(np.stack([6.6 + 11 * k ** 1.2 + .3 * i, .2 * i + 0 * k, 7.6 + (4.5 + i * .8) * k ** .7 + .55 * k * np.sin(k * 9 - t * 2.2 + i * 1.4)], 1))
    lit(lines(par, P_, .05, glow((.40, .45, .62), .55)))
def netting(par, c, R_, h, t=0, n=16, m=11, r=.028):
    """A bag of net hanging from a rope at the top"""
    P_ = []; S = lambda a, z: np.array(c) + np.stack([R_[0] * np.interp(z, [0, .10, .28, .7, 1], [.06, .62, .98, .75, .03]) * np.cos(a), R_[1] * np.interp(z, [0, .10, .28, .7, 1], [.06, .62, .98, .75, .03]) * np.sin(a), h * z], -1)
    for i in range(n):
        for s in (-1, 1): z = np.linspace(0, 1, 34); P_.append(S(2 * np.pi * i / n + s * z * 1.9 + .03 * np.sin(z * 9 + t * 3), z))
    lines(par, P_, r, flat('net', (.70, .50, .18))); return P_
def canoe(par):
    """Outrigger canoe of the Comoros, 26 long"""
    (v, f), u, b, z, x = hullg(24, 2.3, 1.9, 1.0, fine=1); c = np.tile((.36, .17, .06), (len(v), 1)); obj('canoe', v, f, vcol('hull'), c, parent=par); lines(par, [np.stack([x, s * b, z], 1) for s in (-1, 1)], .09, flat('rail', (.75, .62, .35))); M_ = flat('mast', (.42, .24, .10))
    for q in (-4, 4): beam(par, (q, -5.2, .5), (q, 1.6, .5), .22, m=M_, n=6); beam(par, (q, -5.2, .6), (q, -5.2, -1.2), .2, m=M_, n=6)
    beam(par, (-7.5, -5.2, -1.4), (7.5, -5.2, -1.4), .42, m=M_, n=8)
# ---------------------------------------------------------------- a taxi of the 1930s, bonnet to -x, 29 long, 12 high
def carbody():
    f = P.Field([-15, -5.4, 1.0], [15, 5.4, 12.6], .12); B_ = rome_box; C = (.015, .055, .11)
    f.add(B_(f, (4.0, 0, 5.0), (10.2, 4.1, 2.6), 1.1), .1, C); f.add(B_(f, (3.9, 0, 9.0), (6.6, 3.7, 2.9), 1.7), .5); f.add(B_(f, (-8.2, 0, 5.2), (5.2, 2.5, 2.4), 1.2), .5)
    for s in (-1, 1):
        f.add(f.path([(-14, s * 3.9, 3.6), (-12.6, s * 3.9, 5.4), (-9.8, s * 3.9, 6.0), (-7.0, s * 3.9, 4.8), (-4.6, s * 3.9, 2.7), (4, s * 4.0, 2.4)], [.55, .85, .95, .85, .55, .42]), .3); f.add(f.path([(4.6, s * 3.9, 2.8), (6.6, s * 3.9, 5.2), (9.4, s * 3.9, 6.0), (12.2, s * 3.9, 5.0), (13.6, s * 3.9, 3.0)], [.6, .9, .95, .85, .5]), .3)
        for x in (-9.8, 9.3): f.cut(f.cap((x, s * 2.6, 2.9), (x, s * 7, 2.9), 2.45), .1)
    for a, b in ((-1.7, 2.9), (4.0, 8.2)): f.cut(B_(f, ((a + b) / 2, 0, 9.3), ((b - a) / 2, 6, 1.45), .5), .08)
    f.cut(B_(f, (3.6, 0, 8.4), (6.0, 3.25, 3.0), 1.2), .05); f.cut(B_(f, (-3, 0, 9.4), (2.0, 2.9, 1.3), .4), .08); return f.mesh()
from rome import box as rome_box
def taxi(par, roll=0, lamp=1):
    v, f, c = geo('car', carbody); obj('car', v, f, vcol('car', .25), c, parent=par); C_ = flat('chrome', (.72, .78, .85), .3)
    for x in (-9.8, 9.3):
        for s in (-1, 1): e = empty(par, (x, s * 4.05, 2.35), (0, roll, 0)); v, f = lathe([(.001, -.45), (1.5, -.45), (2.25, -.5), (2.4, -.2), (2.4, .2), (2.25, .5), (1.5, .45), (.001, .45)], 48); obj('tyre', v[:, [0, 2, 1]], f, flat('tyre', (.02, .02, .025)), parent=e); a = np.linspace(0, 2 * np.pi, 40); lines(e, [np.stack([1.45 * np.cos(a), 0 * a + s * .52, 1.45 * np.sin(a)], 1)] + [np.stack([np.linspace(.3, 1.45, 5) * math.cos(q), np.full(5, s * .52), np.linspace(.3, 1.45, 5) * math.sin(q)], 1) for q in np.arange(10) * .628], .07, C_)
    for s in (-1, 1): v, f = ico(1, 3); obj('hl', v * (.55, .75, .75) + (-12.9, s * 2.2, 6.4), f, C_, parent=par); lit(obj('hlg', v * (.12, .6, .6) + (-13.4, s * 2.2, 6.4), f, glow((1, .85, .5), 3), parent=par))
    for z in np.linspace(3.6, 7.0, 7): lines(par, [np.array([(-13.5, y, z) for y in np.linspace(-1.3, 1.3, 5)])], .06, C_)
    lines(par, [np.array([(x, -4.15, 7.35) for x in np.linspace(-13, 13.4, 12)])], .06, C_); lines(par, [np.array([(x, s * 3.4, 3.0) for s, x in ((-1, -14.6), (0, -15.0), (1, -14.6))])], .22, C_); lines(par, [np.array([(3.4, -4.18, z) for z in np.linspace(3.2, 7.2, 5)])], .035, C_); text(par, 'TAXI', (-.2, -4.22, 5.4), 1.9, (.95, .70, .12))
# ---------------------------------------------------------------- places and people
def cave(par, seed=2):
    """Looking into a hollow in the lava, 40 deep"""
    def go(): a, y = np.meshgrid(np.linspace(0, 2 * np.pi, 220), np.linspace(0, 1, 90), indexing='ij'); p = np.stack([np.cos(a).ravel() * 2, y.ravel() * 5, np.sin(a).ravel() * 2], 1); n_ = (.16 * noise3(p, 1.3, seed) + .09 * noise3(p, 3.1, seed + 1)).reshape(a.shape); r = (1.0 + n_) * (1 - .25 * y ** 2) * np.sqrt(np.clip(1.0 - y ** 6, 0, 1)); led = .05 * np.sign(np.sin(y * 34 + 2 * n_ * 9)); r = r * (1 + led * .6); v, f = grid(9.5 * r * np.cos(a), 44 * y - 8, 13.5 * r * np.sin(a)); return v, f
    v, f = geo('cave', go); obj('cave', v, f, flat('cave', (.075, .045, .16)), parent=par, smooth=True)
def wallr(r, c=(.05, .06, .12), y=6, w=40, h=30, fl=(.05, .045, .06), tiles=None):
    obj('wall', np.array([(-w / 2, y, 0), (w / 2, y, 0), (w / 2, y, h), (-w / 2, y, h)], float), np.array([[0, 1, 2, 3]]), flat('wl', c, .9), parent=r); obj('floor', np.array([(-w / 2, -30, 0), (w / 2, -30, 0), (w / 2, y, 0), (-w / 2, y, 0)], float), np.array([[0, 1, 2, 3]]), flat('fl', fl, .9), parent=r); L = [np.array([(x, y - .02, z) for x in np.linspace(-w / 2, w / 2, 4)]) for z in (() if tiles is None else tiles)]
    if L: lines(r, L, .05, flat('tl', tuple(np.array(c) * 3)))
def sign(r, s, at, w, h, c=(.92, .95, 1), bg=(.03, .10, .20), size=1.6, rim=(.35, .75, 1)):
    box(r, at, (w, .3, h), flat('sg', bg), 2, .08); x, y, z = at; q = np.array([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2), (-w / 2, -h / 2)]); lit(lines(r, [np.array([(x + a[0] * (1 - k) + b[0] * k, y - .2, z + a[1] * (1 - k) + b[1] * k) for k in np.linspace(0, 1, 6)]) for a, b in zip(q[:-1], q[1:])], .07, glow(rim, 1.5))); num(r, s, (x, y - .2, z), size, c, 1.1)
def num(r, s, at, size, c=(1, .85, .5), e=1.6, rot=(90, 0, 0)): o = text(r, s, at, size, (.9, .9, .9), rot); o.data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Rozha.ttf'), check_existing=True); o.data.materials.clear(); o.data.materials.append(glow(c, e)); return lit(o)
MJ = dict(hair=(.74, .11, .034, 1700), hcol=(.034, .014, .008), skin=(.70, .42, .30), iris=(.10, .16, .10), seed=4, who=dict(nose=.62, nosew=.80, jaw=.82, chin=.74, age=0, brow=.6))
def marj(par, mood, arms, hands, legs=1, rot=(0, 0, 0), gaze=(0, 0), dress=(.52, .035, .085), hem=-7.7, coat=None):
    """Marjorie Courtenay-Latimer, 31, in a red summer dress"""
    lg = [((-.55, .05, -10.2), (0, -1, 0)), ((.55, .05, -10.2), (0, -1, 0))] if legs == 1 else legs
    w = MJ; g = londoner(par, mood, arms, [(None if k is None else dict(k, dirt=0, lines=0), q) for k, q in hands], lg, cloth=dress, hose=w['skin'], band=1, cuffs=0, buttons=1, belt=(.75, .70, .60), fat=-.14, headkw=dict(dirt=0, rot=rot, gaze=gaze), body=dict(skirt=0, sleeve=.12), **w); gown(par, dress, hem, 2); soften(g, .75); return g
def chap(par, mood, arms, hands, legs=1, rot=(0, 0, 0), gaze=(0, 0), coat=(.10, .09, .07), hose=(.10, .09, .08), tie=(.05, .12, .30), cap=None, skirt=0, **who):
    lg = [((-.6, 0, -10.2), (0, -1, 0)), ((.6, 0, -10.2), (0, -1, 0))] if legs == 1 else legs; w = {**dict(hair=(.42, .12, .028, 1300), hcol=(.10, .055, .025), skin=(.62, .37, .25), iris=(.10, .15, .2), seed=7, who=dict(age=.5, nose=1.0)), **who}
    g = londoner(par, mood, arms, [(None if k is None else dict(k, dirt=0, lines=0), q) for k, q in hands], lg, cloth=coat, hose=hose, band=0, cuffs=0, buttons=1, belt=coat, headkw=dict(dirt=0, rot=rot, gaze=gaze), body=dict(sleeve=.90, skirt=skirt), **w)
    if tie: f = P.Field([-1.0, -1.35, -3.6], [1.0, .9, -1.2], .04); f.add(f.path([(-.55, -.05, -1.62), (0, -.42, -1.78), (.55, -.05, -1.62), (.35, .45, -1.60), (-.35, .45, -1.60), (-.55, -.05, -1.62)], [.17] * 6), .1, (.75, .75, .70)); f.add(f.path([(0, -.60, -1.80), (0, -.80, -2.3), (0, -.86, -3.2)], [.13, .11, .17]), .04, tie); v, q, c = f.mesh(); obj('tie', v, q, vcol('tie'), c, parent=par)
    if cap: v, f = lathe([(.98, 0), (1.10, .05), (1.24, .20), (1.16, .42), (.80, .60), (.3, .68), (.001, .69)], 60); C = flat('cap', cap); e = empty(g, (0, .12, .52), (-6, 0, 0)); obj('capt', np.array(v) * (1, 1.12, 1), f, C, parent=e); A, B = np.meshgrid(np.linspace(-1.05, 1.05, 30), np.linspace(0, 1, 8), indexing='ij'); rr = 1.0 + .55 * B * np.cos(A * 1.35).clip(0); obj('peak', *grid(np.sin(A) * rr, -np.cos(A) * rr * 1.12, .06 - .16 * B), C, parent=e)
    return g
TINT = ((.10, .42, .40), (.55, .22, .10), (.50, .40, .10), (.40, .10, .30), (.16, .30, .16), (.36, .38, .42))
def shoal(par, L):
    """Many ordinary fish: (position, rotation in degrees, size, colour number)"""
    for b in (0, 1): fish_ = geo(('fsh', b), lambda: mary_fish(b)); 
    G_ = {}
    for i, (p, a, s, c) in enumerate(L): v, f, col = geo(('fsh', i % 2), None); M_ = np.array(Matrix.Rotation(math.radians(a[2]), 3, 'Z') @ Matrix.Rotation(math.radians(a[1]), 3, 'Y') @ Matrix.Rotation(math.radians(a[0]), 3, 'X')); q = v * s @ M_.T + np.array(p, float); G_.setdefault(c, []).append((q, f, col))
    for c, q in G_.items(): n = 0; V, F_, C = [], [], []; [(V.append(v), F_.append(f + sum(map(len, V[:-1]))), C.append(np.array(TINT[c]) * (.35 + 1.5 * k.mean(1, keepdims=True)))) for v, f, k in q]; obj('fish', np.concatenate(V), np.concatenate(F_), vcol('fishes', .35), np.concatenate(C), parent=par)
def mary_fish(b):
    import rome; e = empty(); n = set(bpy.data.objects); o = rome.fish(e, b * .8); g = GEO[('fish', b * .8)]; [bpy.data.objects.remove(x) for x in (o, e)]; return g
