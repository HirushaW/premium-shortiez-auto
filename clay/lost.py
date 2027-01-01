"""Kit for the drowned country (North Sea, 10,000 years ago and 1931), made for wood.py: smooth shapes and flat colours. A sailing trawler, a net, peat with a barbed antler point in it, marsh, birches, red deer, reed huts, log boats, an ice front, the real sea floor of the North Sea with the sea at any height, the Storegga slope, a flood wave, a mammoth tooth."""
from deep import *; import deep
DG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dogger')
def pr(**k): sys.modules['__main__'].KW = k      # how this shot is printed: fog=(colour, from, to, amount), line, far, tone
def sun(r, e=3.6, at=(-9, -11, 13), c=(1, .97, .92), k=.55): world((.8, .85, 1), k); light('SUN', at, (0, 0, 0), e, c, .03).parent = r
def sky(r, st, z0=0, z1=60, y=150):
    """Printed gradient: st = [(height 0..1, colour)]"""
    o = tall(back(r, st[0][1], st[-1][1], z0, z1, y, 1.0)); m = Mat('sky', (0, 0, 0), rough=1); g = m.n.new('ShaderNodeMapRange'); x = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(m.tc.outputs['Object'], x.inputs[0]); m.l.new(x.outputs[2], g.inputs[0]); g.inputs[1].default_value = z0; g.inputs[2].default_value = z1; m.l.new(m.ramp(g.outputs[0], st), m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 1; m.b.inputs['Specular IOR Level'].default_value = 0; o.data.materials.clear(); o.data.materials.append(m.m); return o
NIGHT = [(0, (.16, .27, .33)), (.35, (.045, .11, .20)), (1, (.010, .028, .085))]; DUSK = [(0, (.78, .42, .25)), (.30, (.62, .44, .33)), (.62, (.16, .27, .36)), (1, (.030, .085, .19))]; DAY = [(0, (.80, .70, .48)), (.40, (.42, .56, .55)), (1, (.060, .22, .38))]; DAWN = [(0, (.80, .52, .36)), (.4, (.74, .60, .44)), (.75, (.25, .42, .50)), (1, (.06, .18, .33))]; GREY = [(0, (.42, .45, .42)), (.45, (.20, .27, .32)), (1, (.035, .065, .12))]
RED, MOON, FOAM, CREAM = (.62, .050, .022), (.86, .80, .58), (.80, .78, .66), (.70, .60, .40)
def disc(r, x, z, R_, c=RED, y=146): v, f = ico(R_, 5); lit(obj('sun', v * (1, .01, 1) + (x, y, z), f, glow(c, 1.0), parent=r))
def cloud(r, L, c=(.80, .72, .56), y=140):
    """Long bands of mist with round ends, as printed clouds are: (x, z, length, thickness)"""
    P_ = [np.stack([np.linspace(x - l / 2, x + l / 2, 8), np.full(8, y - .5 * i), np.full(8, z)], 1) for i, (x, z, l, w) in enumerate(L)]; V = []
    for p, (x, z, l, w) in zip(P_, L):
        a = np.linspace(-np.pi / 2, np.pi / 2, 16); q = np.concatenate([np.stack([x + l / 2 + w * np.cos(a), z + w * np.sin(a)], 1), np.stack([x - l / 2 - w * np.cos(a), z - w * np.sin(a)], 1)]); q = np.concatenate([[[x, z]], q]); n = len(q) - 1; V.append((np.stack([q[:, 0], np.full(n + 1, p[0, 1]), q[:, 1]], 1), np.array([[0, i + 1, (i + 1) % n + 1] for i in range(n)])))
    lit(many(r, 'cloud', V, glow(c, 1.0)))
# ---------------------------------------------------------------- water
S1, S2, S3 = np.array((.020, .085, .165)), np.array((.035, .16, .25)), np.array((.115, .31, .36))
def wsea(r, t, z=0, y0=-14, y1=140, w=110, rows=26, amp=.55, c=(S1, S2, S3), foam=FOAM, x0=0, n=520, seed=4, streak=1, cut=None, shore=0):
    """The sea in three printed blues, with a cream line along the crests"""
    def H(x, y): p = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); return (amp * (.55 * np.sin(x * .33 + t * .9 + y * .21) + .40 * np.sin(x * .71 - t * 1.2 + y * .5)) + amp * .6 * noise3(p + (t * .5, 0, 0), .5, 3).reshape(np.shape(x))) * np.clip(1.3 - (y - y0) / 160, .35, 1) * (np.clip((y - y0 - .5) / shore, 0, 1) if shore else 1)
    yy = y0 + (y1 - y0) * np.linspace(0, 1, 620) ** 1.8; X, Y = np.meshgrid(np.linspace(-1, 1, n), yy, indexing='ij'); X = x0 + X * np.minimum(w, 13 + (Y - y0) * .85); Z = H(X, Y); q = Z / amp + .35 * noise3(np.stack([X.ravel() * .25, Y.ravel(), 0 * X.ravel()], 1), 1.1, 8).reshape(X.shape); C = np.where((q > .42)[..., None], c[2], np.where((q > -.18)[..., None], c[1], c[0])); v, f = grid(X, Y, z + Z); obj('sea', v, f, vcol('wsea', .9), C.reshape(-1, 3), parent=r)
    if streak:
        P_, R_ = [], []; rs = np.random.RandomState(seed)
        for i, y in enumerate(y0 + 2 + (y1 - y0) * np.linspace(0, 1, rows) ** 1.9):
            d = max(4, y - y0 + 10)
            for k in range(3): a = rs.uniform(-1, 1) * d * .55 + x0; l = d * rs.uniform(.05, .17); x = np.linspace(a - l, a + l, 30); P_.append(np.stack([x, 0 * x + y, z + H(x, 0 * x + y) + .05], 1)); R_.append((.0024 * d + .010) * np.sin(np.linspace(.12, 3.02, 30)))
        lit(lines(r, P_, R_, glow(foam, 1.0), 4, 'waves'))
    return H
def ripples(r, c, n, u, R0=.6, sp=.8, col=FOAM, z=.06, sq=1.0):
    P_, R_ = [], []; a = np.linspace(0, 2 * np.pi, 60)
    for i in range(n): k = (u * .35 + i / n) % 1; q = R0 + sp * n * k; P_.append(np.stack([c[0] + q * np.cos(a), c[1] + q * sq * np.sin(a), 0 * a + c[2] + z], 1)); R_.append(.05 * (1 - k) + .004)
    lit(lines(r, P_, R_, glow(col, 1.0), 4, 'rip'))
def spray(par, n, at, spread, u, seed=1, up=5, c=FOAM, r=.12, life=1.1):
    R = np.random.RandomState(seed); b, f = ico(1, 2); q = R.rand(n, 5); k = (q[:, 3] + u / life) % 1; T_ = k * life; p = np.array(at, float) + np.stack([(q[:, 0] - .5) * spread[0] * (1 + k), (q[:, 1] - .5) * spread[1], up * (.5 + .7 * q[:, 2]) * T_ - 6 * T_ ** 2], 1); many(par, 'spray', [(b * r * (.5 + q[i, 4]) * (1 - .5 * k[i]) + p[i], f) for i in range(n)], glow(c, 1))
# ---------------------------------------------------------------- the sailing trawler of 1931
def sail(par, P_, bulge=1.2, c=(.42, .105, .040), n=22, seams=4):
    """Four corners (three: repeat one): peak, throat, tack, clew"""
    a, b, d, e = [np.array(p, float) for p in P_]; U, V = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n), indexing='ij'); U, V = U[..., None], V[..., None]; p = (b * (1 - U) + a * U) * (1 - V) + (d * (1 - U) + e * U) * V; p = p + np.array((0, -1, 0)) * bulge * (np.sin(np.pi * U) * np.sin(np.pi * np.clip(V * .85 + .1, 0, 1))); k = np.tile(np.array(c), (n * n, 1)); s_ = np.abs(((U[..., 0] * seams) % 1) - .5).ravel() > .46; k[s_] *= .55; v, f = grid(p[..., 0], p[..., 1], p[..., 2]); obj('sail', v, f, vcol('sail', .9), k, parent=par); q = np.concatenate([p[:, 0], p[-1, 1:], p[::-1, -1][1:], p[0, ::-1][1:]]); lines(par, [q], .05, flat('rope', (.30, .20, .10)), 4)
def smack(par, t=0, name='COLINDA', sails=1):
    """Sailing trawler, bow to -x, 28 long, deck at z = 0"""
    (v, f), u, b, z, x = hullg(28, 7.2, 4.0, 1.7); c = np.where(v[:, 2:3] < -1.7, np.array((.36, .045, .028)), np.array((.030, .036, .050))); c = np.where(np.abs(v[:, 2:3] - np.interp(v[:, 0], x, z)[:, None] + .50) < .13, np.array((.62, .52, .30)), c); obj('hull', v, f, vcol('hull', .8), c, parent=par); H = lambda q: (np.interp(q, x, b), np.interp(q, x, z)); obj('deck', *grid(np.stack([x, x], 1), np.stack([-b, b], 1), np.stack([z, z], 1) - .55), flat('deck', (.36, .22, .10)), parent=par); lines(par, [np.stack([x, s * b, z + .06], 1) for s in (-1, 1)], .15, flat('rail', (.52, .40, .22)), 6)
    M_ = flat('mast', (.46, .29, .13)); beam(par, (-4.5, 0, -.5), (-4.7, 0, 19), .46, m=M_, n=8); beam(par, (8.2, 0, -.5), (8.4, 0, 14.5), .36, m=M_, n=8); beam(par, (-11.8, 0, 1.2), (-19.0, 0, 2.6), .30, m=M_, n=6)
    beam(par, (-4.4, -.2, 2.5), (6.6, -.8, 3.2), .28, m=M_, n=6); beam(par, (-4.4, -.2, 12.8), (3.4, -.9, 17.4), .24, m=M_, n=6); beam(par, (8.5, -.2, 2.6), (15.4, -.6, 3.2), .22, m=M_, n=6); beam(par, (8.5, -.2, 9.6), (13.0, -.6, 12.6), .2, m=M_, n=6)
    if sails: b_ = 1.3 + .2 * math.sin(t * 1.3); sail(par, [(3.3, -.9, 17.2), (-4.4, -.2, 12.7), (-4.4, -.2, 2.8), (6.4, -.8, 3.4)], b_); sail(par, [(12.8, -.6, 12.4), (8.6, -.2, 9.5), (8.6, -.2, 2.9), (15.2, -.6, 3.4)], b_ * .8, seams=3); sail(par, [(-4.9, 0, 15.6), (-4.9, 0, 15.6), (-11.9, 0, 1.8), (-5.3, -.4, 3.2)], b_ * .7, (.48, .13, .05), seams=3); sail(par, [(-5.2, 0, 17.0), (-5.2, 0, 17.0), (-18.6, 0, 2.8), (-9.4, -.4, 3.4)], b_ * .7, (.48, .13, .05), seams=3)
    lines(par, [np.array(q, float) for q in ([(-4.7, 0, 18.4), (-19, 0, 2.6)], [(-4.7, 0, 16.0), (-1.5, -3.5, .5)], [(-4.7, 0, 16.0), (-3.0, -3.5, .5)], [(-4.7, 0, 18.6), (8.4, 0, 14)], [(8.4, 0, 13), (10.2, -2.9, .7)], [(8.4, 0, 13), (13.6, 0, 1.2)])], .045, flat('rope', (.20, .14, .08)), 4); box(par, (2.4, 0, .5), (3.4, 2.6, 1.7), flat('cab', (.50, .36, .17)), 1, .1)
    for i, q in enumerate(name): a = -11.4 + i * .80; text(par, q, (a, -float(H(a)[0]) - .10, float(H(a)[1]) - 1.25), .95, (.80, .72, .50), (90, 0, -math.degrees(math.atan2(float(H(a + .3)[0] - H(a - .3)[0]), .6))))
    return H
def lamp(par, at, s=1, e=500, c=(1, .70, .32)):
    g = empty(par, at); g.scale = (s,) * 3; v, f = lathe([(.001, 0), (.46, 0), (.46, .16), (.34, .22)], 24); obj('lb', v, f, flat('ir', (.05, .05, .06)), parent=g); v, f = lathe([(.34, .22), (.42, .55), (.34, .92)], 24); lit(obj('lg', v, f, glow((1.0, .72, .28), 1.1), parent=g)); v, f = lathe([(.40, .92), (.26, 1.12), (.12, 1.18), (.001, 1.2)], 24); obj('lt', v, f, flat('ir', (.05, .05, .06)), parent=g); a = np.linspace(0, np.pi, 20); lines(g, [np.stack([.36 * np.cos(a), 0 * a, 1.05 + .62 * np.sin(a)], 1)], .035, flat('ir', (.05, .05, .06)))
    if e: light('POINT', (0, 0, .6), e=e, col=c, size=.4).parent = g
    return g
# ---------------------------------------------------------------- peat, and the point
PEAT = np.array((.070, .036, .017)); ANT = np.array((.66, .47, .24))
def pointgeo(L=6.0):
    """The barbed point: a slim, slightly bent rod of antler with small barbs along one side. Base at 0, tip at +x; barbs towards -z"""
    def go():
        f = P.Field([-.25, -.30, -.62], [L + .15, .30, .60], .022); q = np.linspace(0, 1, 9); cz = lambda x: .16 * np.sin(np.pi * x / L) ; w = np.interp(q, [0, .1, .5, .85, 1], [.17, .27, .30, .20, .02]); f.add(f.path([(a * L, 0, cz(a * L)) for a in q], list(w)), .04, ANT); f.d = np.maximum(f.d, np.abs(f.y) - .17).astype(np.float32)
        n = 14
        for i in range(n):
            x = L * (.26 + .66 * i / n); wd = np.interp(x / L, q, w); z = cz(x) - wd * .92; f.add(f.path([(x - .05, 0, z + .06), (x - .17, 0, z - .07), (x - .30, 0, z - .13)], [.075, .055, .018]), .03); f.cut(f.cap((x + .03, -.4, z - .03), (x - .10, .4, z + .04), .045), .02, tuple(ANT * .45))
        for x in (.35, .55, .75): f.cut(f.path([(x, -.30, -.3), (x + .05, -.18, .3)], [.018, .018]), .02, tuple(ANT * .5))
        v, F_, c = f.mesh(); g = .5 + .5 * noise3(v * (.5, 3, 3), 1.5, 2); c = c * (.80 + .34 * np.clip(g * 1.5 - .2, 0, 1))[:, None]; return v, F_, c
    return geo(('pt', L), go)
def point(par, L=6.0, k=1): v, f, c = pointgeo(L); return obj('point', v, f, vcol('point', .6), c * k, parent=par)
def lumpgeo(half=0, seed=3, R_=(3.6, 2.6, 2.5)):
    """A block of peat; half = -1/1: one side of it after it broke in two, the broken face near x = 0"""
    def go():
        m = np.array(R_) + .5; f = P.Field(-m, m, .07); X, Y, Z = f.x, f.y, f.z; q = (np.abs(X / R_[0]) ** 3 + np.abs(Y / R_[1]) ** 3 + np.abs(Z / R_[2]) ** 3) ** (1 / 3); p = np.stack(np.broadcast_arrays(X, Y, Z), -1).reshape(-1, 3); n = noise3(p, .55, seed).reshape(f.d.shape); n2 = noise3(p, 1.7, seed + 1).reshape(f.d.shape); d = (q - 1) * min(R_) + .42 * n + .16 * n2
        if half: d = np.maximum(d, -half * X + .30 * n2 + .22 * n)
        f.d = d.astype(np.float32); f.c = np.broadcast_to(np.float32(PEAT), f.d.shape + (3,)).copy(); f.has = True; v, F_, c = f.mesh(); b = np.sin(v[:, 2] * 5.2 + 1.3 * noise3(v, .8, 5)) ; c = np.where((b > .55)[:, None], PEAT * 1.9, np.where((b < -.75)[:, None], PEAT * .55, c)); R = np.random.RandomState(seed)
        for i in range(26): a = v[R.randint(len(v))]; dr = unit(R.normal(0, 1, 3) * (1, 1, .25)); w = v - a; l = w @ dr; dd = np.linalg.norm(w - l[:, None] * dr, axis=1); c[(np.abs(l) < R.uniform(.25, .7)) & (dd < .055)] = (.50, .36, .16)   # bits of reed and wood in it
        return v, F_, c
    return geo(('lump', half, seed, R_), go)
def lump(par, half=0, seed=3, R_=(3.6, 2.6, 2.5)): v, f, c = lumpgeo(half, seed, R_); return obj('peat', v, f, vcol('peat', .95), c, parent=par)
def planks(r, x0, x1, y0, y1, w=2.2, c=(.40, .25, .115), z=0):
    P_ = []; 
    for i, y in enumerate(np.arange(y0, y1, w)): v, f = block((x1 - x0, w - .10, .5), i, 6, .05, .01); k = .82 + .30 * ((i * 7) % 5) / 5; obj('plk', v + ((x0 + x1) / 2, y + w / 2, z - .25), f, flat('plk%d' % ((i * 7) % 5), tuple(np.array(c) * k)), parent=r); lines(r, [np.array([(a, y + w * (.3 + .4 * ((j * 3 + i) % 2)) + .12 * math.sin(a * .7 + j), z + .012) for a in np.linspace(s_, s_ + 5, 14)]) for j, s_ in enumerate(np.arange(x0 + (i * 3) % 5, x1 - 5, 7))], .018, flat('grain', tuple(np.array(c) * .45)), 3)
# ---------------------------------------------------------------- the marsh and the wood
def reeds(par, L, t=0, c=((.20, .29, .075), (.42, .40, .12)), h=5, seed=1, tails=1):
    """Clumps of reed: L = [(x, y, z, size, how many)]"""
    R = np.random.RandomState(seed); V = [[], []]; T_ = []; ST = []
    for x, y, z, s, n in L:
        for i in range(n):
            a = R.uniform(-.38, .38); l = h * s * R.uniform(.6, 1.1); b = np.array((x + R.normal(0, .5) * s, y + R.normal(0, .4) * s, z - .1)); q = np.linspace(0, 1, 9); sw = .10 * math.sin(t * 1.3 + x * .5) ; bx = b[0] + l * (a * q + (.35 * a + sw * .4) * q ** 2.2); bz = b[2] + l * (q - .22 * abs(a) * q ** 3); w = .085 * s * (1 - q ** 1.8) + .004; p = np.concatenate([np.stack([bx - w, 0 * q + b[1], bz], 1), np.stack([bx + w, 0 * q + b[1], bz], 1)]); V[i % 2].append((p, np.array([[k, k + 1, k + 10, k + 9] for k in range(8)])))
            if tails and i % 6 == 0: e = np.stack([bx * 1.0, 0 * q + b[1] - .03, bz + l * .18 * q], 1); ST.append(e); T_.append(np.array([(e[-1, 0], e[-1, 1], e[-1, 2] - .1), (e[-1, 0], e[-1, 1], e[-1, 2] + .9 * s)]))
    for i in (0, 1): many(par, 'reed', V[i], flat('reed%d' % i, c[i], .9))
    if T_: lines(par, ST, .035, flat('reed0', c[0], .9), 4); lines(par, T_, .15, flat('tail', (.23, .10, .035), .9), 8)
def pads(par, L, c=((.10, .25, .085), (.17, .33, .11))):
    for i, (x, y, z, r_) in enumerate(L): a = np.linspace(.25, 2 * np.pi - .25, 40) + i * 1.7; v = np.concatenate([[[x, y, z]], np.stack([x + r_ * np.cos(a), y + r_ * .9 * np.sin(a), z + 0 * a], 1)]); obj('pad', v, np.array([[0, k + 1, k + 2] for k in range(39)]), flat('pad%d' % (i % 2), c[i % 2], .9), parent=par)
def birchgeo(seed, h):
    R = np.random.RandomState(seed); ln = R.normal(0, .05) * h; q = np.linspace(0, 1, 12); T_ = np.stack([ln * q ** 1.5 + .012 * h * np.sin(q * 5 + seed), 0 * q, h * q], 1); r_ = .026 * h * (1 - .72 * q); tr = tubes(T_[None], r_[None], 14); br, puf = [], []
    for i in range(9): k = R.uniform(.42, .95); a = i * 2.4; b = np.array([np.interp(k, q, T_[:, j]) for j in range(3)]); l = h * .24 * (1.25 - k * .7); e = b + (l * np.cos(a), l * .7 * np.sin(a), l * .75); br.append((b, e)); puf.append((e, h * R.uniform(.075, .115)))
    puf.append((T_[-1], h * .10)); br_ = tubes(np.array([np.linspace(a, b, 6) for a, b in br]), np.tile(.007 * h * np.linspace(1, .4, 6), (len(br), 1)), 6); b, f = ico(1, 5); L = []
    for i, (p, s) in enumerate(puf): v = b * s * (1.35, 1.0, .78); v = v * (1 + .20 * noise3(b, 2.6, i + seed) + .11 * noise3(b, 6, i))[:, None]; L.append((v + p, f))
    v, F_ = join(L); up = .7 * noise3(v, 14 / h, seed) + 1.5 * noise3(v * (1, 1, 1.6), 52 / h, seed + 1) + 1.2 * (np.concatenate([b[:, 2]] * len(puf))); c = np.where((up > .55)[:, None], (.42, .47, .12), np.where((up > -.35)[:, None], (.20, .31, .075), (.085, .175, .060)))
    n = 26; mk = []
    for i in range(n): k = R.uniform(.03, .85); a = R.uniform(np.pi, 2 * np.pi); b_ = np.array([np.interp(k, q, T_[:, j]) for j in range(3)]); rr = np.interp(k, q, r_) * 1.02; g_ = np.linspace(a - .5 * R.uniform(.4, 1.2), a + .5 * R.uniform(.4, 1.2), 7); mk.append(np.stack([b_[0] + rr * np.cos(g_), b_[1] + rr * np.sin(g_), b_[2] + .02 * h * .1 * np.cos(g_ * 3)], 1))
    return tr, br_, (v, F_, c), mk
def birch(par, at, h=16, seed=1, aut=0):
    tr, br, (v, f, c), mk = geo(('birch', seed, h), lambda: birchgeo(seed, h)); g = empty(par, at); obj('bt', *tr, flat('bark', (.72, .68, .56), .9), parent=g); obj('bb', *br, flat('twig', (.20, .13, .09), .9), parent=g); obj('bl', v, f, vcol('leafy', .95), c, parent=g); lines(g, mk, .0022 * h, flat('mark', (.05, .045, .05)), 4); return g
def pine(par, at, h=12, seed=1, c=(.045, .125, .070)):
    def go():
        R = np.random.RandomState(seed); L = []; b, f = ico(1, 4)
        for i in range(6): k = i / 5; s = h * (.20 - .13 * k); v = b * (s * 1.25, s, s * .42); v = v * (1 + .16 * noise3(b, 3, i + seed))[:, None]; L.append((v + (R.normal(0, .02) * h, 0, h * (.36 + .60 * k)), f))
        return join(L)
    v, f = geo(('pine', seed, h), go); g = empty(par, at); obj('pl', v, f, flat('pine', c, .95), parent=g); beam(g, (0, 0, -.3), (0, 0, h * .5), .05 * h, m=flat('twig', (.20, .13, .09), .9), n=8); return g
def ground(r, fn, c, x=(-60, 60), y=(-16, 120), n=(420, 380), name='gr', p=1.9):
    """Land: height fn(x, y), colour c(x, y, z)"""
    q_ = np.linspace(-1, 1, n[0]); X, Y = np.meshgrid((x[0] + x[1]) / 2 + (x[1] - x[0]) / 2 * np.sign(q_) * np.abs(q_) ** 1.7, y[0] + (y[1] - y[0]) * np.linspace(0, 1, n[1]) ** p, indexing='ij'); Z = fn(X, Y); v, f = grid(X, Y, Z); return obj(name, v, f, vcol('ground', .95), np.asarray(c(X, Y, Z)).reshape(-1, 3), parent=r)
GR1, GR2, GR3 = np.array((.155, .245, .070)), np.array((.275, .345, .100)), np.array((.46, .42, .17))
def meadow(X, Y, Z, s=.25, seed=3): q = noise3(np.stack([X.ravel(), Y.ravel() * .6, 0 * X.ravel()], 1), s, seed).reshape(X.shape); return np.where((q > .30)[..., None], GR3, np.where((q > -.12)[..., None], GR2, GR1))
def tufts(r, fn, n=90, x=(-26, 26), y=(-10, 45), seed=2, c=(.085, .16, .050), h=.9):
    R = np.random.RandomState(seed); P_ = []; X, Y = R.uniform(*x, n), R.uniform(*y, n)
    for a, b in zip(X, Y): z = float(fn(np.array([[a]]), np.array([[b]]))[0, 0]); [P_.append(np.array([(a, b, z - .05), (a + d * .22 * h, b, z + .6 * h), (a + d * .5 * h, b, z + h)])) for d in (-1, -.3, .5, 1.1)]
    lines(r, P_, np.linspace(.055, .012, 4) if 0 else .035, flat('tuft', c), 3)
# ---------------------------------------------------------------- red deer. Looks to -x, back at 8.4
DC, DB = np.array((.36, .155, .055)), np.array((.62, .44, .24))
def deergeo(ph, nod, stag, eat):
    f = P.Field([-6.4, -1.9, -.1], [4.4, 1.9, 11.4], .075); f.add(f.path([(-2.4, 0, 7.0), (-.6, 0, 7.0), (1.4, 0, 7.15), (2.7, 0, 7.2)], [1.38, 1.30, 1.22, 1.12]), .3, DC); hd = np.array((-4.7, 0, 10.0 + .15 * nod)) if not eat else np.array((-5.0, 0, 3.4 + .2 * nod)); f.add(f.path([(-2.6, 0, 7.4), (-3.5, 0, 8.6 if not eat else 6.0), tuple(hd + (.35, 0, -.25))], [1.05, .74, .52]), .5)
    dn = np.array((-.95, 0, -.32)) if not eat else np.array((-.55, 0, -.85)); f.add(f.path([tuple(hd), tuple(hd + dn * .8), tuple(hd + dn * 1.55)], [.56, .40, .27]), .2); f.add(f.ell(tuple(hd + dn * 1.72), (.17, .20, .17)), .05, (.03, .022, .02)); up = np.array((0, 0, 1.)) if not eat else np.array((-.5, 0, .85))
    for s in (-1, 1):
        f.add(f.path([tuple(hd + (.22, s * .35, .30)), tuple(hd + (.55, s * .85, .62)), tuple(hd + (.70, s * 1.15, .66))], [.12, .22, .06]), .06, DC * .8); f.add(f.ell(tuple(hd + dn * .22 + (0, s * .43, .12)), (.12, .07, .12)), .02, (.012, .009, .01))
        for k, (x, o) in enumerate(((-2.2, 0), (2.5, math.pi * .85))):
            w = math.sin(ph + o + (s > 0) * math.pi); l_ = max(0, math.cos(ph + o + (s > 0) * math.pi)); kn = (x - .55 * w + (.10 if k else -.1), s * .72, 3.4 + .3 * l_); hk = (x - 1.0 * w + (.45 if k else 0) * .6, s * .72, 1.7 + .5 * l_); ft = (x - 1.55 * w, s * .72, .28 + .7 * l_); f.add(f.path([(x, s * .62, 6.0), kn], [.92 if k else .72, .40]), .3, DC); f.add(f.path([kn, hk, ft], [.36, .24, .20]), .1, DC * .7); f.add(f.path([ft, (ft[0] - .18, ft[1], max(.14, ft[2] - .2))], [.21, .17]), .03, (.03, .022, .02))
    f.add(f.path([(3.75, 0, 7.6), (4.05, 0, 6.9)], [.26, .14]), .1, DB); f.tint(f.ell((3.85, 0, 7.1), (.75, .95, .95)), DB, .12); f.tint(np.maximum(f.z - 6.15, np.abs(f.x) - 2.6), DB, .25, .8); f.tint(f.path([(-3.0, 0, 7.4), (-3.7, 0, 8.5)], [.5, .3]) if stag and not eat else f.z + 9, DC * .55, .2, .0); v, q, c = f.mesh(); an = []
    if stag:
        for s in (-1, 1):
            b = hd + (.18, s * .22, .45); mb = np.array([b, b + (.65, s * .75, 1.1), b + (.75, s * 1.35, 2.3), b + (.25, s * 1.45, 3.4), b + (-.15, s * 1.2, 4.0)]); an.append(limb(mb, [.15, .13, .115, .09, .03], 9)); [an.append(limb([p, p + np.array(d) * .55 + (0, 0, .1), p + np.array(d)], [.10, .075, .02], 7)) for p, d in ((mb[0] + (.03, 0, .12), (-1.15, s * .15, .55)), (mb[1], (-1.05, s * .25, .60)), (mb[2], (-.95, s * .10, .85)), (mb[3], (.65, s * .25, .85)))]
    return v, q, c, (join(an) if an else None)
def deer(par, ph=0, nod=0, stag=1, eat=0):
    i = int(round(ph / 6.2832 * 16)) % 16; j = int(round(nod * 4)); v, f, c, a = geo(('deer', i, j, stag, eat), lambda: deergeo(i * 6.2832 / 16, j / 4, stag, eat)); obj('deer', v, f, vcol('deer', .8), c, parent=par)
    if a: obj('ant', a[0], a[1], flat('antl', (.60, .47, .28)), parent=par)
def elk(*a, **k): return deer(*a, **k)
# ---------------------------------------------------------------- people and what they made
def hut(par, at, R_=9.5, h=13, seed=1, turn_=0, door=1):
    """Round hut of poles and reed thatch, as the post holes at Star Carr and Howick suggest"""
    def go():
        A, B = np.meshgrid(np.linspace(0, 2 * np.pi, 240), np.linspace(0, 1, 60), indexing='ij'); r_ = R_ * (1 - B) ** .82 * (1 + .012 * np.sin(A * 40 + 3 * np.sin(A * 7)) + .03 * np.sin(A * 3 + seed)); st = (B * 5.2 + .05 * np.sin(A * 23) + .03 * np.sin(A * 61)) % 1; r_ = r_ + .28 * (1 - st) * (B < .93); c = np.where((st < .10)[..., None], (.15, .095, .040), np.where((np.sin(A * 57 + B * 9) > .55)[..., None], (.36, .25, .095), (.50, .36, .15))); v, f = grid(r_ * np.cos(A), r_ * np.sin(A), h * B); return v, f, c.reshape(-1, 3)
    g = empty(par, at, (0, 0, turn_)); v, f, c = geo(('hut', R_, h, seed), go); obj('hut', v, f, vcol('thatch', .95), c, parent=g); M_ = flat('pole', (.30, .19, .09), .9)
    for i in range(7): a = i * .9 + .2; beam(g, (-.9 * math.cos(a), -.9 * math.sin(a), h * .90), (1.3 * math.cos(a), 1.3 * math.sin(a), h * 1.13), .24, m=M_, n=6)
    if door:
        n = 24; a = np.linspace(0, np.pi, n); w, hh = R_ * .27, h * .42; x = w * np.cos(a); z = hh * np.sin(a) ** .7; y = -R_ * (1 - np.clip(z / h, 0, 1)) ** .82 - .42; v = np.concatenate([[[0, -R_ * .9, 0]], np.stack([x, y, z], 1)]); obj('dr', v, np.array([[0, i + 1, i + 2] for i in range(n - 1)]), flat('dk', (.020, .016, .022)), parent=g); lines(g, [np.stack([x, y - .05, z], 1)], .2, M_, 8)
    return g
SK = (.165, .078, .042); HIDE = [(.40, .215, .085), (.27, .135, .062), (.47, .29, .13), (.20, .105, .06)]
def folk(par, mood, arms=None, hands=None, legs=1, rot=(0, 0, 0), gaze=(0, 0), k=0, hair=(1.9, .13, .036, 900), woman=0, kid=0, **who):
    """People of the North Sea plain: dark skin, light eyes (as in Cheddar Man, Britain, 10,000 years ago), sewn hides"""
    D = [((-1.5, -.45, -5.3), (-.6, .7, -.3)), ((1.5, -.45, -5.3), (.6, .7, -.3))]; arms = arms or D; hands = hands or [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]; lg = [((-.6, 0, -10.2), (0, -1, 0)), ((.6, 0, -10.2), (0, -1, 0))] if legs == 1 else legs
    w = dict(dict(age=.35, nose=.95, nosew=1.12), **who); g = caveman(par, mood, arms, [(None if q is None else dict(q, dirt=0, lines=0), a) for q, a in hands], lg, w, (2.7, .10, .036, 1100) if woman else hair, (.014, .010, .010), None if woman or kid else (.55, 900), SK, (.10, .24, .36), HIDE[k % 4], headkw=dict(dirt=0, rot=rot, gaze=gaze), body=dict(hose=HIDE[(k + 1) % 4], sleeve=.62, skirt=1), seed=1 + k % 3, fur=0)
    if woman or kid: soften(g, .7)
    b, f = ico(1, 2); a = np.linspace(-1.15, 1.15, 19); many(par, 'beads', [(b * (.085 if i % 3 else .12) + (.88 * math.sin(q), .05 - .92 * math.cos(q) - .10 * (1 - abs(q)), -2.02 - .62 * math.cos(q) ** 2), f) for i, q in enumerate(a)], flat('bead', (.74, .64, .42)))
    z = np.linspace(-2.75, -4.2, 9); C_ = tuple(np.array(HIDE[k % 4]) * .28); lines(par, [np.array([(-.13, -.74 - .05 * i / 9, q), (.13, -.74 - .05 * i / 9, q - .12)]) for i, q in enumerate(z)], .03, flat('st%d' % (k % 4), C_), 4); return g
def logboat(par, L=26): (v, f), u, b, z, x = hullg(L, 3.6, 2.2, .7, fine=1); obj('log', v, f, vcol('hull', .9), np.tile((.33, .185, .075), (len(v), 1)), parent=par); obj('in', *grid(np.stack([x, x], 1), np.stack([-b * .8, b * .8], 1), np.stack([z, z], 1) - .5), flat('in', (.10, .055, .028)), parent=par); lines(par, [np.stack([x, s * b, z], 1) for s in (-1, 1)], .15, flat('rim', (.48, .30, .13)), 6)
def spear(par, a, b): beam(par, a, b, .16, m=flat('shaft', (.46, .30, .13)), n=8); a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); lines(par, [np.array([b, b + d * 1.4])], [np.linspace(.13, .02, 4)] if 0 else .09, flat('tip', tuple(ANT)), 6)
def runner(par, mood, ph, k=0, woman=0, rot=(0, 0, 0), gaze=(0, 0), **w):
    """Somebody running towards -y; ph = phase of the stride"""
    a, c = math.sin(ph), math.cos(ph); L = lambda q, l: (0, -2.6 * q, -9.5 + 2.4 * max(0, l)); f1, f2 = L(a, c), L(-a, -c); lg = [((-.5, f1[1] + .6, f1[2]), (0, -1, .1)), ((.5, f2[1] + .6, f2[2]), (0, -1, .1))]
    return folk(par, mood, [((-1.35, -.9 + 1.5 * a, -3.4 + .5 * a), (-.5, 1, -.4)), ((1.35, -.9 - 1.5 * a, -3.4 - .5 * a), (.5, 1, -.4))], [(FIST, aim((.1, -.9, .5), (1, 0, 0))), (FIST, aim((-.1, -.9, .5), (-1, 0, 0)))], lg, rot, gaze, k, woman=woman, **w)
def walk_legs(ph): a, c = math.sin(ph), math.cos(ph); return [((-.5, -1.7 * a, -10.15 + .8 * max(0, c)), (0, -1, 0)), ((.5, 1.7 * a, -10.15 + .8 * max(0, -c)), (0, -1, 0))]
def ghost(par, k):
    """Turn everything under par into one flat pale shape; k = 1 clear .. 0 gone into the water"""
    m = glow(tuple(round(float(q), 3) for q in lerp(np.array((.045, .17, .25)), np.array((.34, .55, .52)), k)), 1.0)
    for o in par.children_recursive:
        if o.type == 'MESH': o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('material_index', np.zeros(len(o.data.polygons), np.int32)); lit(o)
def bore(r, t, yf, H_=24, x=(-60, 60), seed=2, fs=1.):
    """The flood: a wall of water with a torn, foaming front that runs towards -y"""
    X, Q = np.meshgrid(np.linspace(*x, 900), np.concatenate([np.linspace(-1, 6, 220), np.linspace(6.3, 70, 50)]), indexing='ij'); p = np.stack([X.ravel(), Q.ravel() * 0 + t * 1.2, 0 * X.ravel()], 1); w = (3.0 * noise3(p, .10, seed) + 1.3 * noise3(p, .32, seed + 1)).reshape(X.shape); hh = H_ * (1 + .16 * noise3(p, .13, seed + 4).reshape(X.shape)); s_ = np.clip((Q + 1) / 7, 0, 1); Z = hh * np.where(s_ < 1, np.sin(s_ * np.pi / 2) ** .62, 1) - 1; Y = yf + w + Q * 1.0 - 2.6 * np.sin(s_ * np.pi) * (s_ > .3) * (s_ - .3) * 2; Z = Z + (Q > 6) * (.8 * np.sin(Q * .5 - t * 2 + X * .2))
    b = np.sin(s_ * 17 + 2.2 * noise3(np.stack([X.ravel() * .16, s_.ravel() * 2, 0 * X.ravel()], 1), 1.0, 9).reshape(X.shape) + X * .10 - t * 5); C = np.where((b > .62)[..., None], np.array(FOAM), np.where((b > -.15)[..., None], S3 * 1.05, np.where((b > -.72)[..., None], S2, S1 * 1.1))); C = np.where((Q > 6)[..., None], S2, C); v, f = grid(X, Y, Z); obj('bore', v, f, vcol('wsea', .9), C.reshape(-1, 3), parent=r)
    R = np.random.RandomState(seed); b_, f_ = ico(1, 2); n = int(420 / fs ** 1.6); xs = R.uniform(*x, n); p = np.stack([xs, 0 * xs + t * 1.2, 0 * xs], 1); yw = yf + 3.0 * noise3(p, .10, seed) + 1.3 * noise3(p, .32, seed + 1); hh = H_ * (1 + .16 * noise3(p, .13, seed + 4)); L = []
    for i in range(n):
        if fs < 1 and i % 3 == 0: continue
        if i % 3 == 0: ph = (R.rand() + t * .9) % 1; q = (xs[i], yw[i] - 1 - 5.5 * ph, hh[i] * (.98 + .20 * ph - .55 * ph ** 2)); s = R.uniform(.35, .85) * (1 - .4 * ph)
        elif i % 3 == 1: q = (xs[i], yw[i] + R.uniform(1.0, 5.0), hh[i] * R.uniform(.90, 1.02)); s = R.uniform(.9, 2.0)
        else: q = (xs[i], yw[i] - 1.2 + R.uniform(-1.6, .8), R.uniform(0, 2.4)); s = R.uniform(.8, 1.8)
        L.append((b_ * s * fs * (1.15, 1, .85) + q, f_))
    many(r, 'froth', L, flat('froth', FOAM, .9))
# ---------------------------------------------------------------- the map: true heights and depths
def nsea():
    if 'ns' not in GEO: q = np.load(os.path.join(DG, 'northsea.npz')); GEO['ns'] = (q['h'].astype(np.float32), q['lon'], q['lat'])
    return GEO['ns']
MX = lambda lon, lat, s=2.0: ((np.asarray(lon) - 3) * s * .5446, (np.asarray(lat) - 56) * s)
def nmap(par, level, s=2.0, box_=(-7.9, 13.9, 49.1, 67.9), step=2, low=1, over=None):
    """Map of the North Sea with the water standing `level` metres from where it is today. 1 degree of latitude = s"""
    h, lo, la = nsea(); I = np.where((lo >= box_[0]) & (lo <= box_[1]))[0][::step]; J = np.where((la >= box_[2]) & (la <= box_[3]))[0][::step]; h = geo(('nh', box_, step), lambda: gauss(h[J][:, I], .8)); LO, LA = np.meshgrid(lo[I], la[J]); X, Y = MX(LO, LA, s); q = geo(('nq', box_, step), lambda: (noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), 1.3, 3) + .6 * noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), 4, 4)).reshape(X.shape)); lev = level(LO, LA) if callable(level) else level; d = h - lev; dry = d > 0
    C = np.where((q > .35)[..., None], (.21, .29, .085), (.29, .36, .125)); C = np.where((h > 260 + 90 * q)[..., None], (.42, .35, .20), C); C = np.where((h > 1000 + 200 * q)[..., None], (.66, .60, .48), C); new = (h <= 0) & dry; C = np.where(new[..., None], np.where((q > .2)[..., None], (.70, .47, .16), (.62, .40, .13)) if low else C, C)
    W_ = np.where((d > -9)[..., None], (.26, .46, .46), np.where((d > -34)[..., None], (.115, .31, .38), np.where((d > -170)[..., None], (.050, .185, .29), (.025, .105, .21)))); C = np.where(dry[..., None], C, W_); C = over(C, d, X, Y) if over else C; Z = np.where(dry, .10 + .012 * np.sqrt(np.maximum(gauss(d, 2.5), 0)), 0); v, f = grid(X.T, Y.T, Z.T); obj('map', v, f, vcol('map', .95), C.transpose(1, 0, 2).reshape(-1, 3), parent=par); return d
def lab(par, s, lon, lat, size=.9, sc=2.0, bg=CREAM, c=(.035, .038, .065), z=1.6, k=1, w=None, tilt=0):
    """Name on a small paper label"""
    if k <= .02: return
    x, y = MX(lon, lat, sc); g = empty(par, (float(x), float(y), z), (tilt, 0, 0)); g.scale = (k,) * 3; w = w or len(s) * size * .66 + size * .7; box(g, (0, 0, -.06), (w, size * 1.6, .10), flat('lb%s' % (bg,), bg, .95), 1, .02); o = text(g, s, (0, -size * .06, .02), size, c, (0, 0, 0)); o.data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'InterDisplay-Black.otf'), check_existing=True); return g
def label_(par, s, at, size=1, bg=CREAM, c=(.035, .038, .065), rot=(90, 0, 0), k=1):
    if k <= .02: return
    g = empty(par, at, rot); g.scale = (k,) * 3; w = len(s) * size * .66 + size * .7; box(g, (0, 0, -.06), (w, size * 1.6, .10), flat('lb%s' % (bg,), bg, .95), 1, .02); o = text(g, s, (0, -size * .06, .02), size, c, (0, 0, 0)); o.data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'InterDisplay-Black.otf'), check_existing=True); return g
def fishes(par, L, c=(.60, .42, .16)):
    V = {0: [], 1: []}; 
    for i, (p, a, s) in enumerate(L): v, f, _ = mary_fish(i % 2) if ('fsh', i % 2) not in GEO else GEO[('fsh', i % 2)]; GEO[('fsh', i % 2)] = (v, f, _); M_ = np.array(Matrix.Rotation(math.radians(a), 3, 'Z')); V[i % 2].append((v * s @ M_.T + np.array(p, float), f))
    for i in V: V[i] and many(par, 'fish', V[i], flat('fis%d' % i, (c, (.36, .42, .42))[i], .7))
# ---------------------------------------------------------------- mammoth tooth
def molar_():
    """Mammoth molar: a deep block of cement-covered plates; worn on top, each plate shows as a long flat loop of enamel. Crown up, 4.4 long at scale 1"""
    def go():
        f = P.Field([-2.7, -1.15, -2.9], [2.7, 1.15, 1.0], .032); X, Y, Z = f.x, f.y, f.z; ct = .45 - .09 * X ** 2; hw = .86 * np.sqrt(np.clip(1 - np.abs(X / 2.4) ** 3.2, 0, 1)); bot = -1.75 + .42 * X * .5; d = np.maximum(np.maximum((np.abs(Y + .05 * X ** 2 - .10) - hw * (1 - .16 * np.clip(-Z, 0, 2) ** 1.2)) * .8, Z - ct), np.maximum(bot - Z, np.abs(X - .16 * Z) - 2.15)); f.d = d.astype(np.float32); f.c = np.broadcast_to(np.float32((.36, .22, .10)), f.d.shape + (3,)).copy(); f.has = True
        f.d = (f.d + .020 * np.cos((X - .30 * Z) * 14.5) * (Z < ct - .10)).astype(np.float32)
        from scipy.ndimage import gaussian_filter; f.d = gaussian_filter(f.d, 1.6); [f.add(f.path([(x, y, -1.35 + .2 * x), (x * 1.02 + .08, y * 1.05, -1.95 + .24 * x), (x * 1.0 + .25, y * .9, -2.45 + .30 * x)], [.42, .32, .15]), .22, (.46, .31, .15)) for x, y in ((-1.5, 0), (-.6, .28), (-.5, -.28), (.45, .22), (.5, -.25), (1.4, 0))]
        f.d = (f.d - .030 * np.clip(1.2 - np.abs(np.abs(((X - .30 * Z) * 14.5 / 6.2832) % 1 - .5) - .27) / .10, 0, 1) * (np.abs(Z - ct) < .16) * (np.abs(Y + .05 * X ** 2 - .10) < hw * .84)).astype(np.float32); v, q, c = f.mesh(); x, y, z = v.T; ctv = .45 - .09 * x ** 2; top = z > ctv - .07; hwv = .86 * np.sqrt(np.clip(1 - np.abs(x / 2.4) ** 3.2, 0, 1)); u = ((x - .30 * z) * 14.5 / 6.2832) % 1 - .5; w = np.abs(y + .05 * x ** 2 - .10) / (hwv * .80 + .01); r_ = np.sqrt((u / .30) ** 2 + np.clip(w, 0, 9) ** 6)
        c[top] = (.27, .155, .070); c[top & (r_ < 1.22)] = (.80, .71, .48); c[top & (r_ < .72)] = (.46, .30, .13); return v, q, c
    return geo('mol', go)
def mtooth(par): v, f, c = molar_(); return obj('molar', v, f, vcol('molar', .5), c, parent=par)
def flint(par, L=1.8, W=.7, seed=1, c=(.10, .115, .14)):
    def go(): b, f = ico(1, 5); n = unit(np.random.RandomState(seed).normal(0, 1, (60, 3)) * (1, 1, 1.6)); q = unit(b); Q_ = 1 / np.clip(q @ n.T, .2, 1); s = Q_.min(1); id_ = Q_.argmin(1); v = q * s[:, None] * .82 * (L, W, .42 * W); v[:, 1] *= np.interp(v[:, 0], [-L, L], [1.0, .55]); return v, f, np.array(c) * (.62 + .30 * (id_ % 4))[:, None]
    v, f, k = geo(('fl', L, W, seed), go); return obj('flint', v, f, vcol('flintv', .4), k, parent=par, smooth=False)
