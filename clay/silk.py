"""Kit for the Thunderbird film (Pacific coast, 26 January 1700), made for folk.py: silk stitches on dark cloth. Thunderbird with real wings (primaries, secondaries, coverts), a humpback whale, cedar plank houses, canoes, cedar-bark clothes. The bird and the patterns are our own drawing: no crest or formline design of any family is copied."""
from lost import *
def pr(**k): sys.modules['__main__'].KW = k
def thr(o, a):
    """Lay the stitches: a = (across, along) for every point"""
    q = o.data.attributes.new('thr', 'FLOAT_COLOR', 'POINT'); a = np.asarray(a, np.float32); q.data.foreach_set('color', np.concatenate([a, np.full((len(a), 1), -500, np.float32), np.ones((len(a), 1), np.float32)], 1).ravel()); return o
SKY = [(0, (.115, .050, .150)), (.30, (.055, .024, .115)), (.65, (.026, .012, .070)), (1, (.012, .006, .038))]
TURQ, REDD, GOLD, CRM, RUST, PLUM, BLUE = (.030, .36, .34), (.42, .030, .035), (.78, .36, .045), (.80, .62, .36), (.24, .070, .028), (.13, .020, .060), (.030, .10, .32)
mixc = lambda a, b, k: np.asarray(a) * (1 - np.asarray(k)[..., None]) + np.asarray(b) * np.asarray(k)[..., None]
def moonlight(r, e=3.4, at=(-9, -11, 13), c=(.92, .90, 1), k=.60): world((.55, .50, .85), k); light('SUN', at, (0, 0, 0), e, c, .05).parent = r
def stars(r, n=130, seed=1, y=148, x=(-60, 60), z=(14, 112), c=(.86, .72, .44), tw=0):
    """Stitched stars: crosses of three and four stitches"""
    R = np.random.RandomState(seed); P_, W_ = [], []
    for i in range(n):
        p = np.array((R.uniform(*x), y, R.uniform(*z))); s = R.choice([.30, .5, .85], p=[.55, .32, .13]) * (1 + .25 * math.sin(tw * 2 + i)); m = 4 if s > .7 else 3 if s > .4 else 2
        for j in range(m): a = j * math.pi / m + .3 * (i % 3); d = np.array((math.cos(a), 0, math.sin(a))) * s; P_.append(np.stack([p - d, p, p + d])); W_.append(np.array([.03, .12, .03]) * (1 if s < .7 else 1.4))
    lit(lines(r, P_, W_, glow(c, 1.0), 4, 'stars'))
def swirl(c, R_, turns=1.6, sg=1, tail=2.2, y=0, n=70, flat_=.8):
    """A curl of cloud or foam: a spiral with a long tail"""
    a = np.linspace(0, turns * 2 * np.pi, n); q = R_ * (.10 + .90 * a / a[-1]); p = np.stack([c[0] + sg * q * np.cos(a - turns * 2 * np.pi - np.pi / 2), 0 * a + c[1] + y, c[2] + flat_ * q * np.sin(a - turns * 2 * np.pi - np.pi / 2)], 1); k = np.linspace(0, 1, 26)[1:]; e = p[-1]; t = np.stack([e[0] + sg * tail * R_ * k, 0 * k + e[1], e[2] - .10 * R_ * np.sin(k * np.pi) + .16 * R_ * k ** 2], 1); return np.concatenate([p, t])
def clouds(r, L, y=130, c=((.20, .11, .30), (.33, .21, .42)), t=0):
    if not L: return
    """Rows of curls, each drawn by three threads: (x, z, size, side)"""
    for j, col in enumerate(c):
        P_, W_ = [], []
        for i, (x, z, s, sg) in enumerate(L):
            for k in range(2): q = swirl((x + .25 * s * math.sin(t * .4 + i), y - j - .1 * i, z), s * (1 - .20 * k - .10 * j), 1.45, sg, 3.0 + k); P_.append(q); W_.append(np.interp(np.linspace(0, 1, len(q)), [0, .3, .75, 1], [.25, 1, .8, .08]) * s * (.13 if j == 0 else .045))
        lit(lines(r, P_, W_, glow(col, 1.0), 5, 'curl%d' % j))
# ---------------------------------------------------------------- feathers and Thunderbird. Faces -y, up z, wings along x
SEAB = [(0, (.008, .040, .085)), (.4, (.016, .085, .150)), (1, (.040, .20, .26))]
def feath(L, W, tip=.75, n=26, m=9, cup=.10, bend=.0):
    """One feather along +x from its root, broad side facing -y. Gives points, (k along, s across)"""
    k = np.linspace(0, 1, n); s = np.linspace(-1, 1, m); K, S = np.meshgrid(k, s, indexing='ij'); w = W * np.interp(k, [0, .08, .3, tip, .92, 1], [.16, .42, .86, 1, .60, .04]) ** .9; X = K * L; Zz = S * w[:, None] + bend * L * K ** 2; Y = cup * W * (S ** 2 - .6) - .05 * W * np.exp(-(S / .12) ** 2); return np.stack([X.ravel(), Y.ravel(), Zz.ravel()], 1), K.ravel(), S.ravel(), (n, m)
def fgrid(n, m): i = np.arange(n * m).reshape(n, m); return np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def feathers(par, name, L):
    """L = [(root, direction, normal, length, width, colours (base, band, tip), bend)]: all in one mesh, threads run as barbs"""
    V, Fc, C, T = [], [], [], []; o = 0
    for j, (p, d, nn, ln, w, co, bd) in enumerate(L):
        v, k, s, (n, m) = feath(ln, w, bend=bd); d = np.asarray(d, float); d = d / np.linalg.norm(d); nn = np.asarray(nn, float); nn = nn - d * (nn @ d); nn /= np.linalg.norm(nn); z = np.cross(nn, d) * -1; q = np.asarray(p, float) + v[:, :1] * d - v[:, 1:2] * nn + v[:, 2:] * z
        c = mixc(co[0], co[1], np.clip((k - .52) / .03, 0, 1) * np.clip((.74 - k) / .03, 0, 1)); c = mixc(c, co[2], np.clip((k - .80 + .05 * np.abs(s)) / .03, 0, 1)); c = mixc(c, np.array(co[2]) * .8, .85 * np.exp(-(s / .11) ** 2) * (k < .8)); V.append(q); C.append(c); Fc.append(fgrid(n, m) + o); o += len(q); T.append(np.stack([k * ln - np.abs(s) * w * .9 + j * 3.17, np.abs(s) * w + np.sign(s) * 9], 1))
    if not V: return
    ob_ = obj(name, np.concatenate(V), np.concatenate(Fc), vcol('feather', .55), np.concatenate(C), parent=par); return thr(ob_, np.concatenate(T))
FC = [(RUST, TURQ, CRM), (PLUM, GOLD, CRM), (BLUE, REDD, CRM), (REDD, GOLD, TURQ)]
def wing(par, sd, lift=18, flap=0, hand=0, spread=1., S=(1.35, .25, 1.55), key='w'):
    """sd = side (-1, 1). lift raises the arm in the picture plane, flap swings it towards -y, hand bends the outer half further"""
    A1, A2 = 4.2, 4.6; l, f = math.radians(lift), math.radians(flap); h = math.radians(hand)
    def fr(l, f): u = np.array((math.cos(l) * math.cos(f), -math.sin(f), math.sin(l) * math.cos(f))); c = np.array((math.sin(l), 0, -math.cos(l))); n = np.cross(u, c); n = n if n[1] < 0 else -n; return u, c, n
    u1, c1, n1 = fr(l + .30, f * .75); u2, c2, n2 = fr(l - .10, f); u3, c3, n3 = fr(l + .16 + .3 * h, f + h); sh = np.array((abs(S[0]), S[1], S[2])); el = sh + u1 * A1 * spread; wr = el + u2 * A2 * spread; tip = wr + u3 * 2.2; L = []; m = np.array((sd, 1, 1))
    def add(p, d, n, ln, w, co, bd=0, y=0): L.append((( p + n * y) * m, d * m, n * m, ln, w, co, bd * sd))
    for i in range(10):   # primaries, spread like fingers
        k = i / 9; a = lerp(1.45, -.12, k ** .80) * (.55 + .45 * spread); d = u3 * math.cos(a) + c3 * math.sin(a); add(wr + u3 * 2.2 * k, d, n3, lerp(5.8, 8.6, math.sin(k * 2.1)), lerp(.66, .46, k), FC[1] if i % 2 else FC[0], -.03, -.10 - .035 * i)
    for i in range(12):   # secondaries
        k = i / 11; p = lerp(sh + u1 * .6, el, k / .45) if k < .45 else lerp(el, wr, (k - .45) / .55); a = lerp(1.75, 1.46, k); q = lerp(0, 1, k); u, c, n = (u1, c1, n1) if k < .45 else (u2, c2, n2); add(p, u * math.cos(a) + c * math.sin(a), n, lerp(4.2, 5.5, k), .60, FC[0] if i % 2 else FC[1], 0, -.02 * i)
    for r_, (nf, ln, w, co, y) in enumerate(((17, 3.0, .50, FC[2], .16), (21, 2.0, .42, FC[3], .30), (25, 1.15, .34, (TURQ, CRM, GOLD), .42))):   # coverts, row over row
        for i in range(nf):
            k = i / (nf - 1); p = lerp(sh, el, k / .36) if k < .36 else lerp(el, wr, (k - .36) / .36) if k < .72 else lerp(wr, tip, (k - .72) / .28); u, c, n = (u1, c1, n1) if k < .36 else (u2, c2, n2) if k < .72 else (u3, c3, n3); a = lerp(1.70, 1.35, min(1, k / .72)) if k < .72 else lerp(1.35, .45, (k - .72) / .28); add(p, u * math.cos(a) + c * math.sin(a), n, ln * (1 - .2 * abs(k - .5)), w, co, 0, y + .004 * i)
    feathers(par, 'wing%d' % sd, L); q = np.array([sh - u1 * .5, sh + u1 * .8, lerp(sh, el, .6), el, lerp(el, wr, .5), wr, lerp(wr, tip, .6), tip + u3 * .4]) * m; q[:, 1] -= .42; lines(par, [q], [np.array([.62, .66, .58, .52, .46, .42, .30, .10])], flat('armw', TURQ), 14, 'arm%d' % sd)
def birdhead(op=0):
    def go():
        f = P.Field([-1.25, -2.9, -1.6], [1.25, 1.3, 1.5], .034); f.add(f.ell((0, 0, .18), (.92, 1.08, .92)), .05, RUST); f.add(f.path([(0, .3, -.4), (0, .5, -1.5)], [.80, .95]), .3, RUST); f.add(f.path([(0, -.9, .28), (0, -1.5, .30), (0, -2.05, .10), (0, -2.42, -.36), (0, -2.46, -.72)], [.50, .44, .33, .19, .05]), .16, GOLD)
        f.add(f.path([(0, -.7, -.32 - .15 * op), (0, -1.4, -.40 - .55 * op), (0, -1.95, -.42 - .85 * op)], [.34, .25, .08]), .05, (.62, .26, .035)); f.cut(f.path([(0, -2.3, -.20 - .3 * op), (0, -1.6, -.14 - .22 * op), (0, -.75, -.12)], [.03 + .16 * op, .035 + .17 * op, .02]), .03, (.16, .015, .02))
        for s in (-1, 1): f.add(f.path([(s * .30, -1.12, .72), (s * .74, -.62, .74), (s * .92, .10, .52)], [.12, .17, .10]), .10, (.13, .030, .016)); f.cut(f.ell((s * .80, -.55, .36), (.24, .33, .29)), .06, (.05, .012, .012)); f.cut(f.ell((s * .33, -1.45, .40), (.10, .13, .05)), .03, (.10, .03, .01))
        f.tint(f.ell((0, -.9, -.1), (1.2, .55, .9)), GOLD, .08, .0); return f.mesh()
    return geo(('bh', round(op, 1)), go)
def talon(par, at, rot, grip=0, s=1.0):
    """A foot with three toes in front, one behind; the claws are curved"""
    e = empty(par, at, rot); e.scale = (s,) * 3; P_, W_, K_, KW_ = [], [], [], []
    for i, (az, ln) in enumerate(((-28, 1.25), (0, 1.45), (28, 1.25), (180, 1.05))):
        a = math.radians(az); d = np.array((math.sin(a), -math.cos(a), 0)); g = grip; q = [np.zeros(3), d * ln * .45 + (0, 0, -.10 + .10 * (1 - g)), d * ln * (.95 - .12 * g) + (0, 0, -.28 - .45 * g)]; P_.append(np.array(q)); W_.append(np.array([.30, .27, .20])); t = q[-1]; K_.append(np.array([t, t + d * .34 + (0, 0, -.10 - .12 * g), t + d * (.52 - .16 * g) + (0, 0, -.48 - .16 * g), t + d * (.42 - .34 * g) + (0, 0, -.90 - .18 * g)])); KW_.append(np.array([.20, .18, .12, .015]))
    sm = lambda p: np.stack([np.interp(np.linspace(0, len(p) - 1, 14), np.arange(len(p)), p[:, j]) for j in range(3)], 1); wi = lambda w: np.interp(np.linspace(0, len(w) - 1, 14), np.arange(len(w)), w)
    lines(e, [sm(p) for p in P_], [wi(w) for w in W_], flat('toe', GOLD), 12, 'toe'); lines(e, [sm(p) for p in K_], [wi(w) for w in KW_], flat('claw', (.055, .035, .060), .3), 12, 'claw'); return e
def bird(par, lift=18, flap=0, hand=0, spread=1., head=(0, 0), op=0, legs='hang', grip=0, tail=1., t=0, blink_=0):
    """Thunderbird, about 26 wide with open wings"""
    def bodyg():
        f = P.Field([-2.5, -2.3, -4.2], [2.5, 2.2, 3.9], .05); f.add(f.path([(0, 0, 2.7), (0, -.05, 1.7), (0, -.15, .5), (0, 0, -1.2), (0, .1, -2.9)], [1.0, 1.55, 1.95, 1.60, .75]), .2, RUST); [f.add(f.path([(s * .75, -.15, -1.5), (s * .95, -.35, -2.7), (s * .95, -.25, -3.5)], [.72, .60, .34]), .25, RUST) for s in (-1, 1)]; return f.mesh()
    v, f, c = geo('bbody', bodyg); obj('bbody', v, f, vcol('bbody', .6), c, parent=par); from scipy.spatial import cKDTree
    def breast():
        n = P_normals(v, f); n = n * np.sign((n * (v - v.mean(0))).sum()); T = cKDTree(v); L = []
        for r_ in range(17):
            z = -3.1 + r_ * .36; m = 15
            for i in range(m):
                a = (i + .5 * (r_ % 2) - (m - 1) / 2) * .235
                if abs(a) > 1.75: continue
                rr = 4.0; j = T.query((rr * math.sin(a), -rr * math.cos(a), z))[1]; nn = n[j]; d = np.array((0, 0, -1.)) - nn * (-nn[2]); d = d / (np.linalg.norm(d) + 1e-6) + nn * .10; co = [(RUST, REDD, CRM), (RUST, TURQ, GOLD), (PLUM, GOLD, CRM)][(i + r_) % 3]; L.append((v[j] + nn * (.10 + .012 * r_), d, nn, 1.0, .27, co, 0))
        return L
    feathers(par, 'breast', geo('bbreast', breast)); [wing(par, s, lift, flap, hand, spread) for s in (-1, 1)]; L = []
    for i in range(11): k = i / 10 * 2 - 1; a = k * .62 * tail; L.append(((k * .55, .35 + .02 * abs(i - 5), -2.5), (math.sin(a), .10, -math.cos(a)), (0, -1, 0), 5.0 - .9 * abs(k), .52, FC[i % 2], 0))
    for i in range(9): k = i / 8 * 2 - 1; a = k * .60 * tail; L.append(((k * .6, .12, -2.3), (math.sin(a), .05, -math.cos(a)), (0, -1, 0), 2.6, .44, FC[2 + i % 2], 0))
    feathers(par, 'tail', L); h = empty(par, (0, -.20, 3.75), (head[1], 0, head[0])); h.scale = (1.22,) * 3; v, f, c = birdhead(op); obj('bhead', v, f, vcol('bhead', .45), c, parent=h); b, q = ico(1, 4); L = []
    for s in (-1, 1): e = empty(h, (s * .66, -.60, .36), (0, 0, s * 42)); obj('beye', b * .235, q, flat('byel', (.95, .55, .06), .25), parent=e); obj('bpup', b * (.115, .10, .125) + (0, -.17, 0), q, flat('bpup', (.004, .003, .006), .15), parent=e); lit(obj('bgli', b * .04 + (-.05, -.265, .07), q, glow((1, 1, .95), 1.2), parent=e))
    for i in range(9): k = i / 8 * 2 - 1; L.append(((k * .42, -.35 + .5 * (1 - k * k) * 0 + .1, .98 - .22 * k * k), (k * .55, .75, 1.0), (0, -1, .4), 2.0 - .5 * abs(k), .24, ((REDD, GOLD, CRM), (TURQ, CRM, GOLD))[i % 2], .10))
    for r_ in range(4):   # collar of small feathers
        for i in range(17): a = (i - 8 + .5 * (r_ % 2)) * .24; L.append(((.92 * math.sin(a) * (1 + .13 * r_), -.92 * math.cos(a) * (1 + .13 * r_) + .15, -.55 - .32 * r_), (.35 * math.sin(a), -.35 * math.cos(a), -1), (math.sin(a), -math.cos(a), .3), .75, .22, ((GOLD, REDD, CRM), (BLUE, TURQ, CRM))[r_ % 2], 0))
    def hf():
        v, f, c = birdhead(0); n = P_normals(v, f); n = n * np.sign((n * (v - v.mean(0))).sum()); T = cKDTree(v); L = []
        for r_ in range(7):
            for i in range(13):
                a = (i - 6 + .5 * (r_ % 2)) * .27 + math.pi; p = np.array((1.6 * math.sin(a), -1.6 * math.cos(a) + .1, .98 - r_ * .26)); j = T.query(p)[1]
                if v[j][1] < -.30 or np.hypot(v[j][1] + .55, v[j][2] - .36) < .46: continue
                nn = n[j]; d = np.array((0, .35, -1.)); d = d - nn * (d @ nn); L.append((v[j] + nn * (.03 + .004 * (7 - r_)), d + nn * .10, nn, .56, .17, (RUST, (.36, .13, .04), GOLD if (i + r_) % 2 else CRM), 0))
        return L
    L = L + geo('bheadf', hf)
    feathers(h, 'crest', L)
    for s in (-1, 1):
        ft = {'hang': (s * 1.0, -.4, -5.0), 'reach': (s * 1.05, -2.4, -4.6), 'tuck': (s * .9, .4, -4.0)}[legs]; lines(par, [np.array([(s * .95, -.25, -3.1), (np.array((s * .95, -.25, -3.3)) + ft) / 2 + (0, -.1, 0), ft])], [np.array([.36, .27, .24])], flat('toe', GOLD), 12, 'shank'); talon(par, ft, (0 if legs != 'reach' else -25, 0, 0), grip, 1.25)
P_normals = P_normals if 'P_normals' in globals() else normals

# ---------------------------------------------------------------- Whale: a humpback, head to -x, 30 long
WD, WB = (.020, .075, .175), (.70, .62, .46)
def whalegeo():
    def go():
        from scipy.interpolate import PchipInterpolator as PI
        f = P.Field([-15.6, -4.2, -4.4], [14.6, 4.2, 4.2], .11); X = f.x.ravel(); kx = [-15.2, -14.2, -12, -9, -5, 0, 5, 9, 12, 13.6]; top = PI(kx, [.1, .75, 1.25, 1.75, 2.35, 2.55, 1.95, 1.25, .72, .5])(np.clip(X, -15.2, 13.6)); bot = PI(kx, [-.5, -1.45, -2.35, -3.05, -3.25, -2.75, -1.75, -1.05, -.62, -.45])(np.clip(X, -15.2, 13.6)); wd = PI(kx, [.35, 1.35, 2.15, 2.75, 3.05, 2.75, 1.85, 1.05, .52, .30])(np.clip(X, -15.2, 13.6)); zc = ((top + bot) / 2)[:, None, None]; hz = ((top - bot) / 2)[:, None, None]; wy = wd[:, None, None]
        q = np.sqrt((np.abs(f.y) / wy) ** 2.2 + (np.abs(f.z - zc) / hz) ** 2.2); f.d = np.maximum((q - 1) * np.minimum(wy, hz) * .85, np.maximum(-15.2 - f.x, f.x - 13.6)).astype(np.float32); f.c = np.broadcast_to(np.float32(WD), f.d.shape + (3,)).copy(); f.has = True
        a = np.arctan2(f.y / wy, -(f.z - zc) / hz); belly = np.clip((1.12 - np.abs(a)) / .06, 0, 1) * np.clip((2.5 - f.x) / 1.2 + .3 * np.cos(a * 3), 0, 1); f.c = f.c * (1 - belly[..., None]) + np.float32(WB) * belly[..., None]; gr = np.cos(a * 17) ** 8 * belly * (f.x > -14.6); f.d = f.d + (.13 * gr).astype(np.float32); f.c = f.c * (1 - .72 * gr[..., None]) + np.float32((.10, .055, .10)) * .72 * gr[..., None]
        for s in (-1, 1):   # the line of the mouth, bumps on the snout, the lid of the eye
            f.cut(f.path([(-14.9, s * .6, -.40), (-13.2, s * 1.70, -.30), (-11, s * 2.42, -.45), (-9.4, s * 2.70, -.95), (-8.7, s * 2.78, -1.45)], [.10, .11, .11, .10, .06]), .06, (.045, .015, .035)); f.add(f.ell((-8.3, s * 2.62, -.55), (.52, .32, .38)), .15, WD)
            for i in range(9): x = -14.4 + i * .72; f.add(f.ell((x, s * lerp(.75, 1.9, i / 8), lerp(.35, 1.05, i / 8)), (.20, .20, .17)), .07, (.045, .15, .27))
        for i in range(7): f.add(f.ell((-14.1 + i * .95, 0, .85 + .11 * i), (.20, .20, .17)), .07, (.045, .15, .27))
        f.add(f.path([(3.8, 0, 1.9), (4.9, 0, 2.7), (5.9, 0, 2.75)], [.75, .42, .10]), .35, WD); return f.mesh()
    return geo('whale', go)
def paddlegeo(L, W, tail=0):
    """Flipper or half of the tail fluke, growing along +x, leading edge towards +y with knobs"""
    def go():
        k = np.linspace(0, 1, 60); s = np.linspace(-1, 1, 15); K, S = np.meshgrid(k, s, indexing='ij'); w = W * (np.interp(k, [0, .1, .35, .7, .93, 1], [.55, .85, 1, .78, .42, .04]) if not tail else np.interp(k, [0, .2, .5, .8, 1], [1, 1, .74, .36, .03])); kn = .07 * W * np.sin(k * 40) ** 2 * (k < .95); sw = (-.16 * L * k ** 2) if not tail else (-.42 * L * k ** 1.6); y = S * w[:, None] + sw[:, None] + (S > .8) * kn[:, None] + (0 if not tail else (S < -.8) * (.10 * W * np.sin(k * 26))[:, None]); th_ = .22 * W * np.sqrt(np.clip(1 - S ** 2, 0, 1)) * (1 - .8 * K); x = K * L
        a = np.stack([x.ravel(), y.ravel(), th_.ravel()], 1); b = a * (1, 1, -1); f = fgrid(60, 15); T = np.stack([(y - .35 * x).ravel(), x.ravel()], 1); return np.concatenate([a, b]), np.concatenate([f, f[:, ::-1] + len(a)]), np.concatenate([S.ravel(), S.ravel()]), np.concatenate([K.ravel(), K.ravel()]), np.concatenate([T, T])
    return geo(('pad', L, W, tail), go)
def whale(par, t=0, bend=1., sp=2.0, arch=0, blink_=0, flip=(20, -20), roll=0):
    """Swims by moving the tail up and down. arch bends the whole back"""
    def D(x): k = np.clip((np.asarray(x, float) + 9) / 22, -.3, 1.3); return bend * 1.7 * np.sign(k) * np.abs(k) ** 1.7 * np.sin(sp * t - np.asarray(x) * .16) + arch * (np.asarray(x) / 14.) ** 2 * -3.2
    def ang(x): return math.degrees(math.atan2(float(D(x + .3) - D(x - .3)), .6))
    v, f, c = whalegeo(); v2 = v + np.stack([0 * v[:, 0], 0 * v[:, 0], D(v[:, 0])], 1); o = obj('whale', v2, f, vcol('whale', .35), c, parent=par); thr(o, np.stack([v[:, 2] + .25 * np.abs(v[:, 1]), v[:, 0]], 1)); m = vcol('whale', .35); b, q = ico(1, 4)
    for s in (-1, 1):
        e = empty(par, (-8.3, s * 2.86, -.52 + float(D(-8.3))), (0, 0, 0)); obj('weye', b * (.27, .12, .24), q, flat('weye', (.80, .55, .16), .2), parent=e); obj('wpup', b * (.15, .10, .16) + (0, s * .06, 0), q, flat('bpup', (.004, .003, .006), .15), parent=e); lit(obj('bgli', b * .05 + (-.07, s * .15, .09), q, glow((1, 1, .95), 1.2), parent=e)); lines(par, [np.stack([np.linspace(-8.9, -7.7, 9), np.full(9, s * 2.92), -.52 + .34 * np.sin(np.linspace(.15, 3.0, 9)) + float(D(-8.3))], 1)], .055, flat('wlid', CRM), 6)
        v, f, S, K, T = paddlegeo(9.2, 1.25); g = empty(par, (-5.6, s * 2.65, -1.5 + float(D(-5.6))), (0, 0, 0)); a = math.radians(flip[0 if s < 0 else 1] + 7 * math.sin(sp * t + s)); X = np.array((.55, s * .62 * math.cos(a), -.62 * math.cos(a) + math.sin(a) * .8)); X /= np.linalg.norm(X); Y = np.array((-1., 0, 0)); Y = Y - X * (X @ Y); Y /= np.linalg.norm(Y); Zz = np.cross(X, Y); w = v[:, :1] * X + v[:, 1:2] * Y + v[:, 2:] * Zz + (0, 0, 1) * (-.9 * K ** 2 * math.sin(sp * t + 1))[:, None]; thr(obj('flip', w, f, m, mixc(np.tile(WD, (len(v), 1)), WB, np.clip((K - .30) / .1, 0, 1) * np.clip((.45 + .5 * np.sin(K * 17 + S * 2) - np.abs(S + .2)) / .1, 0, 1)), parent=g), T)
        v, f, S, K, T = paddlegeo(5.6, 1.9, 1); g = empty(par, (12.7, s * .10, float(D(12.7))), (0, -ang(12.7), 0)); w = np.stack([-v[:, 1] + .3, s * v[:, 0], v[:, 2] + .25 * v[:, 0] ** 1.3 * .12 * math.sin(sp * t - 2.8) * bend], 1); thr(obj('fluke', w, f, m, mixc(np.tile(WD, (len(v), 1)), WB, np.clip((.32 - np.hypot((K - .42) / .9, (S + .1) / 1.6)) / .05, 0, 1)), parent=g), T)
    from scipy.spatial import cKDTree
    V0, _, _ = whalegeo(); TR = [geo(('wt', q), lambda: (lambda w: (cKDTree(w[:, [0, 2]]), w))(V0[V0[:, 1] * (1 if q else -1) > .25])) for q in (0, 1)]
    def on(x, z, s): T_, w = TR[int(s > 0)]; d, j = T_.query(np.stack([np.ravel(x), np.ravel(z)], 1)); return w[j][:, 1]
    # sewn ornament along the side: rows of running stitches and small flowers, our own
    for s in (-1, 1):
        P_, W_ = [], []
        for j, z in enumerate((1.05, .62)):
            for i in range(46): x = -6.8 + i * .38; tp = np.interp(x, [-5, 0, 5, 9, 12], [1, 1, .72, .42, .2]); xx = np.array([x, x + .12, x + .23]); zz = np.full(3, z * tp + .12); P_.append(np.stack([xx, on(xx, zz, s) + s * .04, zz + D(xx)], 1)); W_.append(np.array([.03, .062, .03]))
        lines(par, P_, W_, flat('run', CRM), 5, 'run'); L = []
        for x0, R_ in ((-3.6, .85), (-.6, .68), (2.1, .52)):
            h_ = float(on(x0, -.32, s)[0]); g = empty(par, (x0, h_ + s * .10, -.32 + float(D(x0))), (0, -ang(x0), 0)); L = [((.16 * R_ * math.cos(a), 0, .16 * R_ * math.sin(a)), (math.cos(a), -s * .10, math.sin(a)), (0, s, 0), R_, R_ * .27, (REDD, GOLD, CRM) if i % 2 else (TURQ, CRM, GOLD), 0) for i, a in enumerate(np.linspace(0, 2 * np.pi, 11)[:-1])]; feathers(g, 'flower', L); obj('fdot', b * (R_ * .2, .07, R_ * .2) + (0, s * .05, 0), q, flat('fdot', GOLD), parent=g)
def bubbles(par, L, r=1):
    b, f = ico(1, 3); [lit(lines(par, [np.stack([x + q * np.cos(a), 0 * a + y, z + q * np.sin(a)], 1) for x, y, z, q in L for a in [np.linspace(0, 2 * np.pi, 24)]], [.10 * q for *_, q in L], glow((.45, .72, .74), 1.0), 5, 'bub'))]

# ---------------------------------------------------------------- people of the coast: robes of woven cedar bark, dark hair
BARK = [(.40, .20, .070), (.30, .13, .050), (.47, .28, .11), (.24, .105, .055)]; CSK = (.47, .245, .135); BLK = (.012, .010, .014)
DROP = [((-1.5, -.45, -5.3), (-.6, .7, -.3)), ((1.5, -.45, -5.3), (.6, .7, -.3))]; DH = lambda: [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
STAND = [((-.6, 0, -10.2), (0, -1, 0)), ((.6, 0, -10.2), (0, -1, 0))]
def ring(par, z, r, c, w=.07, name='ring', y=.12, k=.90, zig=0, n=120, a0=-np.pi, a1=np.pi): a = np.linspace(a0, a1, n); return lines(par, [np.stack([r * np.sin(a), y - r * k * np.cos(a), z + zig * np.abs((a * 9) % 2 - 1)], 1)], w, flat(name, c), 6, name)
def conehat(g, c=(.60, .40, .17), band=REDD):
    v, f = lathe([(2.02, -.36), (2.06, -.30), (1.4, .20), (.80, .78), (.42, 1.22), (.30, 1.34), (.001, 1.38)], 80); e = empty(g, (0, .12, .72), (-7, 0, 0)); o = obj('hat', np.array(v, float), f, flat('hatb', c), parent=e); v = np.array(v, float); thr(o, np.stack([np.hypot(v[:, 0], v[:, 1]), np.arctan2(v[:, 1], v[:, 0]) * 1.2], 1)); [ring(e, z, r, q, .055, 'hatr%d' % i, 0, 1) for i, (z, r, q) in enumerate(((-.10, 1.80, band), (.03, 1.66, TURQ), (.62, .98, band)))]; return e
PAT = [(REDD, CRM, TURQ), (TURQ, CRM, REDD), (BLUE, GOLD, CRM), (REDD, GOLD, CRM)]
def cape(par, k=0, low=1.0):
    """A cape of woven cedar bark: fur at the neck, a sewn border of lozenges along the edge"""
    from mary import shawl; o = shawl(par, BARK[(k + 2) % 4], low); n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); f = np.empty(n and len(o.data.polygons) * 4, np.int32); o.data.polygons.foreach_get('vertices', f); bpy.data.objects.remove(o); m = n // 2; A, K = np.meshgrid(np.linspace(-np.pi, np.pi, 150), np.linspace(0, 1, 34), indexing='ij'); p, q_, r_ = PAT[k % 4]; c = np.array(BARK[(k + 2) % 4]); lz = np.abs((A * 5.1) % 2 - 1) + np.abs(K - .74) / .13; C = np.tile(c, A.shape + (1,)); C = np.where((np.abs(K - .74) < .19)[..., None], np.array(p), C); C = np.where((lz < .92)[..., None], q_, C); C = np.where((lz < .48)[..., None], r_, C); C = np.where(((np.abs(K - .55) < .022) | (np.abs(K - .935) < .022))[..., None], q_, C); C = np.where((K < .13)[..., None], (.085, .045, .040), C); C = C.reshape(-1, 3); ob_ = obj('cape', v, f.reshape(-1, 4), vcol('cape', .9), np.concatenate([C, C]), parent=par); L = np.stack([K.ravel() * 2.9, A.ravel() * 1.5], 1); return thr(ob_, np.concatenate([L, L]))
def coast(par, mood, arms=None, hands=None, k=0, legs=STAND, rot=(0, 0, 0), gaze=(0, 0), old=0, man=0, kid=0, hem=None, hat=0, robe=1, low=1.0, **who):
    """k = colour of the robe; old = grey hair; kid = a child"""
    c = BARK[k % 4]; c2 = tuple(np.array(BARK[(k + 2) % 4]) * .9); hc = (.52, .50, .50) if old else BLK; h = (.85, .10, .034, 1500) if kid else (2.5 if not man else 1.5, .11, .034, 1700)
    w = dict(hair=h, hcol=hc, skin=CSK, iris=(.050, .026, .014), who=dict(nose=.95 if man else .75, nosew=1.05, jaw=1.0 if man else .85, chin=.9, age=1.0 if old else .1, brow=.75 if man else .5), seed=3 + k % 4); w.update(who)
    g = lady(par, mood, arms or DROP, hands or DH(), c, None, 0, kid, legs, hem or (-8.6 if man else -9.9), dict(rot=rot, gaze=gaze, dirt=0), low, **w); hz_ = hem or (-8.6 if man else -9.9); q = lambda z: 1.06 + 1.45 * np.clip((z + 4.35) / (hz_ + 4.35), 0, 1) ** .75
    if robe: cape(par, k, low)
    if hz_ < -6.5: [ring(par, hz_ + d, q(hz_ + d) + .13, cc, .075, 'hemr%d%d' % (i, k)) for i, (d, cc) in enumerate(((.55, REDD), (.95, CRM), (1.35, TURQ)))]
    if hat: conehat(g)
    return g
def sit(par, mood, arms, hands, k=0, rot=(0, 0, 0), gaze=(0, 0), **kw):
    """Sitting on a mat, robe over the folded legs"""
    g = coast(par, mood, arms, hands, k, None, rot, gaze, hem=-5.6, **kw); c = BARK[k % 4]
    def go(): b, f = ico(1, 6); v = b * (2.35, 2.25, 1.95); v[:, 2] = np.maximum(v[:, 2], -.75); v = v * (1 + .05 * np.sin(np.arctan2(b[:, 1], b[:, 0]) * 13) * (1 - np.abs(b[:, 2])))[:, None]; v += (np.exp(-((v[:, 0] - 1.5) ** 2 + (v[:, 1] + 1.1) ** 2) / .9) + np.exp(-((v[:, 0] + 1.5) ** 2 + (v[:, 1] + 1.1) ** 2) / .9))[:, None] * (0, -.25, .45); return v + (0, -.50, -5.25), f, np.arccos(np.clip(b[:, 2], -1, 1)), np.arctan2(b[:, 1], b[:, 0])
    v, f, m_, az = geo('lap', go); p, q_, r_ = PAT[k % 4]; lz = np.abs((az * 5.1) % 2 - 1) + np.abs(m_ - 1.42) / .16; C = np.where((np.abs(m_ - 1.42) < .22)[:, None], np.array(p), np.array(c)); C = np.where((lz < .9)[:, None], q_, C); C = np.where((lz < .45)[:, None], r_, C); C = np.where((np.abs(np.abs(m_ - 1.42) - .26) < .03)[:, None], q_, C); o = obj('lap', v, f, vcol('cape', .9), C, parent=par); thr(o, np.stack([m_ * 2.1, az * 2], 1)); return g
# ---------------------------------------------------------------- houses, canoes, trees, fire
PLK = [(.30, .165, .085), (.25, .130, .070), (.35, .205, .110), (.21, .110, .068)]
def plankgeo(W=44, eave=17, ridge=21.5, D=46, seed=1, door=(5.2, 9.5)):
    def go():
        R = np.random.RandomState(seed); Q = [[] for _ in range(4)]; rl = lambda x: eave + (ridge - eave) * (1 - abs(x) / (W / 2)); z = 0; j = 0
        while z < ridge - .3:   # wall boards lie flat, one over the other, tied between poles
            h = R.uniform(2.2, 3.1); lim = W / 2 if z + h * .5 < eave else W / 2 * (1 - (z + h * .5 - eave) / (ridge - eave)); x = -lim
            while x < lim - .4:
                l = R.uniform(9, 17); x1 = min(lim, x + l); x1 = lim if lim - x1 < 3 else x1; segs = [(x, x1)]
                if z < door[1] - .8: segs = [(a, b) for a, b in ((x, min(x1, -door[0] / 2)), (max(x, door[0] / 2), x1)) if b - a > .3]
                for a, b in segs: v, f = block((b - a - .06, .34, h + .30), j + seed * 31, 4, .10, .035); Q[R.randint(4)].append((v + ((a + b) / 2, .10 * (j % 2) - .10, z + h / 2), f)); j += 1
                x = x1
            z += h * .96
        S = []
        for x in np.linspace(-W / 2 + .6, W / 2 - .6, 7):
            if abs(x) < 3: x = 3.4 * (1 if x >= 0 else -1)
            S.append(timber((x, -.55, -.5), (x, -.55, rl(x) + .9), .42, .42, j, 5)); j += 1
        for s in (-1, 1):   # roof boards down the slope, weighed down with poles and stones
            for y in np.arange(-1.6, D, 2.1): v, f = timber((0, y, ridge + .55 + .16 * (j % 2)), (s * (W / 2 + 1.8), y, eave - .15 + .16 * (j % 2)), 2.3, .34, j, 5); Q[R.randint(4)].append((v, f)); j += 1
            for k in (.30, .72): S.append(timber((s * W / 2 * k, -2.4, ridge - (ridge - eave) * k + 1.15), (s * W / 2 * k, D, ridge - (ridge - eave) * k + 1.15), .45, .45, j, 9)); j += 1
        b, f = ico(1, 3); ST = [(b * R.uniform(.5, .95) * (1.2, 1, .75) * (1 + .1 * noise3(b, 1.2, i))[:, None] + (lambda x: (x, R.uniform(-1.4, D * .5), rl(x) + 1.35))(R.uniform(-W * .46, W * .46)), f) for i in range(22)]; return Q, S, ST
    return geo(('phouse', W, eave, ridge, D, seed, door), go)
def house(par, at=(0, 0, 0), rot=0, s=1, seed=1, light_=1, t=0, W=44, eave=17, ridge=21.5, D=46, tilt=0):
    e = empty(par, at, (0, tilt, rot)); e.scale = (s,) * 3; Q, S, ST = plankgeo(W, eave, ridge, D, seed); [many(e, 'plank%d' % i, q, flat('plank%d' % i, PLK[i], .9)) for i, q in enumerate(Q) if q]; many(e, 'poles', S, flat('poles', (.17, .085, .050), .9)); many(e, 'rst', ST, flat('rst', (.24, .24, .30), .9)); v = np.array([(-W / 2 + .4, 1.0, 0), (W / 2 - .4, 1.0, 0), (W / 2 - .4, 1.0, eave - .5), (0, 1.0, ridge - .5), (-W / 2 + .4, 1.0, eave - .5)], float); obj('hin', v, np.array([[0, 1, 2], [0, 2, 3], [0, 3, 4]]), glow(tuple(np.array((1.0, .42, .075)) * light_) if light_ else (.02, .012, .03), 1.0), parent=e, smooth=False)
    for x in (-1, 1): v, f = timber((x * W / 2, 0, eave * .5), (x * W / 2, D, eave * .5), eave * .98, .5, 3, 7, (1, 0, .01)); obj('hside', v, f, flat('plank1', PLK[1], .9), parent=e)
    return e
def canoegeo(L):
    def go():
        u = np.linspace(-1, 1, 110); w = np.linspace(-1, 1, 41); U, W_ = np.meshgrid(u, w, indexing='ij'); a = np.abs(W_); b = 2.35 * (1 - np.abs(U) ** 3.2) ** .75 + .10; bow = np.clip((-U - .55) / .45, 0, 1); st = np.clip((U - .72) / .28, 0, 1); top = 1.9 + 3.3 * bow ** 1.6 + 2.3 * st ** 1.8; keel = -.9 + 1.5 * bow ** 2.4 + 1.4 * st ** 2.2
        z = keel + (top - keel) * a ** 1.9; y = np.sign(W_) * b * np.clip(a * 1.25, 0, 1) ** .62 * (1 + .10 * a); x = U * L / 2 - (3.4 * bow ** 1.3 * a ** 1.4) + 1.2 * st * a; return np.stack([x, y, z], 2)
    return geo(('canoe', L), go)
def ncanoe(par, L=34, k=0):
    """West coast dugout: cut from one cedar, a high bow like a wolf's or a dog's head, black outside and red inside. Bow to -x"""
    q = canoegeo(L); n, m, _ = q.shape; f = fgrid(n, m); o = obj('canoe', q.reshape(-1, 3), f, flat('cano', (.050, .034, .055), .5), parent=par); thr(o, np.stack([q[..., 2].ravel() * 1.0, q[..., 0].ravel()], 1)); i = q * (1, .86, 1) + (0, 0, .16); obj('canoi', i.reshape(-1, 3), f[:, ::-1], flat('canoi', (.34, .045, .035), .8), parent=par)
    for s in (0, m - 1): lines(par, [q[:, s] + (0, 0, .08)], .17, flat('rim_', CRM), 6, 'crim'); lines(par, [q[:, s + (3 if s == 0 else -3)] + (0, -.10 if s == 0 else .10, 0)], .09, flat('rim2', TURQ), 5, 'crim2')
    for x in (-.35, 0, .35, .6): j = int((x + 1) / 2 * (n - 1)); beam(par, tuple(q[j, 4] * (1, .8, 1)), tuple(q[j, m - 5] * (1, .8, 1)), .42, .2, flat('thw', (.36, .20, .09)), 2, 6)
def cedar(par, at, h=40, seed=1, c=(.030, .135, .085), c2=(.055, .21, .115), sway=0):
    """Tall western red cedar or spruce: hanging branches, tier over tier"""
    def go():
        R = np.random.RandomState(seed); V, F_, C, T = [], [], [], []; o = 0
        for i in range(15):
            k = i / 14; z = h * (.13 + .84 * k); r = h * (.155 * (1 - k) ** .85 + .008); m = int(9 + 6 * (1 - k))
            for j in range(m):
                a = 2 * np.pi * (j + R.rand() * .5 + .5 * (i % 2)) / m; v, kk, s, (n_, m_) = feath(r * R.uniform(.92, 1.15), r * .30 + h * .010, .5, 12, 7, .25); d = np.array((math.cos(a), math.sin(a), -.42)); d /= np.linalg.norm(d); nn = np.array((math.cos(a) * .42, math.sin(a) * .42, 1.)); nn = nn - d * (nn @ d); nn /= np.linalg.norm(nn); zz = np.cross(nn, d); q = v[:, :1] * d + v[:, 1:2] * -nn + v[:, 2:] * zz; q[:, 2] -= .20 * r * kk ** 2; V.append(q + (0, 0, z)); F_.append(fgrid(n_, m_) + o); o += len(q); C.append(mixc(np.tile(c, (len(q), 1)), c2, np.clip((kk - .55) / .1, 0, 1) * (R.rand() < .75))); T.append(np.stack([kk * r - np.abs(s) * r * .35, s * r], 1))
        v, f = ico(1, 2); return np.concatenate(V), np.concatenate(F_), np.concatenate(C), np.concatenate(T)
    v, f, c_, T = geo(('cedar', seed, h, c), go); e = empty(par, at); v = v + np.stack([sway * (v[:, 2] / h) ** 2, 0 * v[:, 0], 0 * v[:, 0]], 1) if sway else v; thr(obj('cedar', v, f, vcol('leaf_', .9), c_, parent=e), T); lines(e, [np.array([(0, 0, -1), (.3 * sway, 0, h * .6), (sway, 0, h * .99)])], [np.array([.030, .017, .003]) * h], flat('ctr', (.19, .080, .050)), 9, 'ctrunk'); return e
def fire(par, t, s=1, e=1500, logs=1):
    L = []
    for i in range(11): a = i * 2.39; q = .55 * s * (i % 4) / 3; h = s * (2.3 - .5 * (i % 4)) * (1 + .22 * math.sin(t * 7 + i * 1.9)); w = .15 * math.sin(t * 5 + i); L.append(((q * math.cos(a), q * math.sin(a), .25 * s), (w + .16 * math.cos(a), .1 * math.sin(a), 1), (0, -1, 0), h, .30 * s, None, w * .1))
    P0 = {0: [], 1: [], 2: []}
    for i, (p, d, nn, ln, w, _, bd) in enumerate(L):
        for j, (k, sc) in enumerate(((1, 1), (.72, .72), (.42, .45))): v, kk, ss_, (n, m) = feath(ln * k, w * sc, .30, bend=bd); v = v.copy(); v[:, 2] = ss_ * w * sc * 1.25 * np.sin(np.pi * np.clip(kk, 0, 1) ** .62) ** .9 * (1 - .25 * kk) + .16 * w * np.sin(kk * 7 + t * 9 + i) * kk; d_ = np.array(d, float); d_ /= np.linalg.norm(d_); x = np.cross((0, 1, 0), d_); P0[j].append((np.array(p) + v[:, :1] * d_ + v[:, 2:] * x + (0, -.06 * j - .02 * i, 0), fgrid(n, m)))
    for j, c in enumerate(((.62, .070, .020), (.95, .32, .03), (1.0, .72, .22))): lit(many(par, 'flame%d' % j, P0[j], glow(c, 1.0)))
    if logs: [beam(par, (1.5 * s * math.cos(a), 1.2 * s * math.sin(a), .12 * s), (-.2 * s * math.cos(a), -.2 * s * math.sin(a), .5 * s), .36 * s, m=flat('log_', (.16, .070, .045)), n=6) for a in (.3, 1.7, 2.9, 4.1, 5.3)]; b, f = ico(1, 3); many(par, 'hst', [(b * .42 * s * (1.1, 1, .7) + (1.75 * s * math.cos(a), 1.55 * s * math.sin(a), .15), f) for a in np.linspace(0, 2 * np.pi, 13)[:-1]], flat('rst', (.24, .24, .30), .9))
    if e: light('POINT', (0, -.6 * s, 1.9 * s), None, e * (1 + .08 * math.sin(t * 13) + .06 * math.sin(t * 7.3)), (1, .50, .20), .6 * s).parent = par
def boards(r, x0, x1, z0, z1, y, seed=1, h=2.6):
    def go():
        R = np.random.RandomState(seed); Q = [[] for _ in range(4)]; z = z0; j = 0
        while z < z1:
            x = x0 - R.uniform(0, 8)
            while x < x1: l = R.uniform(10, 18); v, f = block((l - .06, .34, h + .3), j + seed * 17, 4, .1, .035); Q[R.randint(4)].append((v + (x + l / 2, y + .1 * (j % 2), z + h / 2), f)); x += l; j += 1
            z += h * .96
        return Q
    [many(r, 'plank%d' % i, q, flat('plank%d' % i, PLK[i], .9)) for i, q in enumerate(geo(('boards', x0, x1, z0, z1, y, seed), go)) if q]
def matt(r, at, w, d, c=(.46, .27, .10), st=REDD, rot=0):
    """Woven cedar-bark mat with coloured stripes"""
    e = empty(r, at, (0, 0, rot)); X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, 90), np.linspace(-d / 2, d / 2, 60), indexing='ij'); q = np.abs(X) / (w / 2); C = np.where((np.abs(q - .80) < .045)[..., None], st, np.where((np.abs(q - .62) < .03)[..., None], TURQ, np.where((((X * 1.6).astype(int) + (Y * 1.6).astype(int)) % 2 == 0)[..., None], c, np.array(c) * .80))); obj('mat', *grid(X, Y, .06 + .02 * np.sin(X * 3)), vcol('matt', .9), C.reshape(-1, 3), parent=e); return e
def chest(r, at, s=1, c=(.40, .20, .08), rot=0): e = empty(r, at, (0, 0, rot)); e.scale = (s,) * 3; v, f = block((3.4, 2.6, 2.7), 4, 8, .1, .02); obj('chest', v + (0, 0, 1.4), f, flat('chest', c), parent=e); v, f = block((3.7, 2.9, .5), 5, 8, .1, .02); obj('lid', v + (0, 0, 2.95), f, flat('lid', REDD), parent=e); [lines(e, [np.array([(-1.5, -1.36, z), (1.5, -1.36, z)])], .07, flat('st%d' % i, q), 5) for i, (z, q) in enumerate(((.5, TURQ), (2.35, TURQ), (.8, CRM), (2.05, CRM)))]; [lines(e, [np.array([(x - .38, -1.36, 1.42), (x, -1.36, 1.85), (x + .38, -1.36, 1.42), (x, -1.36, 1.0), (x - .38, -1.36, 1.42)])], .06, flat('st2', CRM), 5) for x in (-.95, 0, .95)]
def salmon(r, L):
    """Split salmon drying on poles under the roof"""
    b, f = ico(1, 3); V = [(b * (.62, .16, 1.35) * (1 - .25 * (b[:, 2:3] < -.3)) + p, f) for p in L]; many(r, 'salm', V, flat('salm', (.62, .16, .07))); many(r, 'salt', [(b * (.42, .10, .30) + np.array(p) + (0, 0, -1.5), f) for p in L], flat('salt', (.30, .13, .10)))
def inside(r, W=30, H=19, depth=17, seed=3):
    """Inside a plank house: boards, posts, sleeping benches, chests, drying salmon"""
    boards(r, -W, W, 0, H + 8, depth, seed); X, Y = np.meshgrid(np.linspace(-W, W, 40), np.linspace(-24, depth, 40), indexing='ij'); obj('dirt', *grid(X, Y, .05 * np.sin(X * 1.7) * np.sin(Y * 1.3)), flat('dirt', (.150, .070, .060), .95), parent=r); P_ = flat('post', (.33, .165, .075), .9)
    for x in (-W * .33, W * .33): v, f = lathe([(1.35, 0), (1.25, 4), (1.2, H)], 24); obj('post', np.array(v, float) + (x, depth - 1.6, 0), f, P_, parent=r); [ring(empty(r, (x, depth - 1.6, 0)), z, 1.30, q, .11, 'pr%d' % i, 0, 1) for i, (z, q) in enumerate(((3, REDD), (3.6, CRM), (11.4, CRM), (12, REDD)))]
    beam(r, (-W, depth - 1.6, H), (W, depth - 1.6, H), 2.2, m=P_, n=16); beam(r, (-W, depth - 6, H - 3.6), (W, depth - 6, H - 3.6), .42, m=flat('poles', (.17, .085, .050), .9), n=8); salmon(r, [(x, depth - 6, H - 5.3) for x in np.arange(-W * .6, W * .6, 1.75)]); v, f = block((W * 2, 5.4, .5), 8, 20, .1, .03); obj('bench', v + (0, depth - 3.6, 2.6), f, flat('plank2', PLK[2], .9), parent=r); [beam(r, (x, depth - 6, 0), (x, depth - 6, 2.6), .5, m=P_, n=4) for x in np.arange(-W + 2, W, 6)]
# ---------------------------------------------------------------- the sea
B1, B2, B3 = np.array((.018, .050, .160)), np.array((.022, .125, .270)), np.array((.040, .30, .36))
def silksea(r, t, z=0, y0=-14, y1=140, w=110, amp=.6, curls=26, seed=4, rows=24, x0=0, c=(B1, B2, B3), foam=CRM):
    H = wsea(r, t, z, y0, y1, w, rows, amp, c, foam, x0, seed=seed); R = np.random.RandomState(seed); P_, W_ = [], []
    for i in range(curls):
        y = y0 + 3 + (min(y1, 70) - y0) * ((i + .5) / curls) ** 1.6; d = y - y0 + 9; x = x0 + R.uniform(-.55, .55) * d; s = .030 * d * R.uniform(.8, 1.3); zz = z + float(H(np.array([x]), np.array([y]))[0]); 
        for k in range(2): q = swirl((x, y - .05 * k, zz + s * .75), s * (1 - .34 * k), 1.25, 1 if i % 2 else -1, 2.4); P_.append(q); W_.append(np.interp(np.linspace(0, 1, len(q)), [0, .5, 1], [.10, .13, .01]) * s)
    lit(lines(r, P_, W_, glow(foam, .9), 5, 'seacurl')); return H
def bigwave(r, t, y, H_=22, x=(-60, 60), curl=1., seed=1):
    """A long wave that runs towards -y: bands of blue thread, a crest that rolls over in curls of foam"""
    pr_ = [(16, 0), (9, .42), (4.5, .80), (1.2, .985), (-1.6 * curl, 1.0), (-3.2 * curl, .90), (-3.4 * curl, .78), (-1.7, .70), (.4, .52), (.9, .30), (-.6, .12), (-3.2, 0), (-9, -.04)]; q = np.array(pr_, float); u = np.linspace(0, len(q) - 1, 150); from scipy.interpolate import CubicSpline as CS; g = CS(np.arange(len(q)), q)(u); X = np.linspace(*x, 300); n1 = noise3(np.stack([X, 0 * X + t * .8, 0 * X], 1), .09, seed); n2_ = noise3(np.stack([X, 0 * X + t * .9, 0 * X], 1), .30, seed + 3); hh = H_ * (1 + .13 * n1 + .05 * n2_); yy = y + 3.0 * n1 + 1.0 * n2_
    XX = np.repeat(X[:, None], 150, 1); Y = yy[:, None] + g[None, :, 0] * H_ / 16; Z = hh[:, None] * g[None, :, 1]; s_ = np.concatenate([[0], np.cumsum(np.hypot(np.diff(g[:, 0]), np.diff(g[:, 1] * 16)))])
    b = np.sin(s_[None] * .92 - t * 3.2 + .8 * n2_[:, None] + XX * .05); C = np.where((b > .80)[..., None], CRM, np.where((b > .15)[..., None], B3, np.where((b > -.55)[..., None], B2, B1))); fo = (u > 3.2) & (u < 6.0); C = np.where(fo[None, :, None] & (b > -.2)[..., None], np.array(CRM), C); o = obj('wave', *grid(XX, Y, Z), vcol('wave_', .5), C.reshape(-1, 3), parent=r); thr(o, np.stack([np.repeat(s_[None], 300, 0).ravel() * H_ / 16, XX.ravel()], 1))
    P_, W_ = [], []; R = np.random.RandomState(seed)
    for i in range(int((x[1] - x[0]) / (H_ * .16))):
        xx = x[0] + (i + .5) * H_ * .16; j = int(np.clip((xx - x[0]) / (x[1] - x[0]) * 299, 0, 299)); s = H_ * R.uniform(.075, .135); w_ = .5 + .5 * math.sin(t * 2.4 + i * 1.7); c = (xx, yy[j] - 3.6 * curl * H_ / 16 - .3 - (i % 3) * .4, hh[j] * (.90 - .10 * (i % 3) + .03 * w_))
        for k in range(2): a = swirl((c[0], c[1] - .1 * k, c[2]), s * (1 - .36 * k), 1.35, 1 if i % 2 else -1, 1.0); P_.append(a); W_.append(np.interp(np.linspace(0, 1, len(a)), [0, .5, 1], [.13, .17, .03]) * s)
    lit(lines(r, P_, W_, glow(CRM, 1.0), 6, 'foamc')); b_, f_ = ico(1, 2); L = []
    for i in range(120): ph = (R.rand() + t * .8) % 1; xx = R.uniform(*x); j = int((xx - x[0]) / (x[1] - x[0]) * 299); L.append((b_ * R.uniform(.12, .34) * H_ / 16 * (1 - .5 * ph) + (xx, yy[j] - (3.6 + 5 * ph) * H_ / 16, hh[j] * (.95 + .30 * ph - .75 * ph ** 2)), f_))
    lit(many(r, 'drops', L, glow(CRM, 1.0)))
# ---------------------------------------------------------------- maps
TH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thunder')
def cmap(par, s=1.6, lat0=45.6, lon0=-125.2, drop=0, over=None):
    """The coast from Vancouver Island to California, from measured heights; 1 degree of latitude = s"""
    if 'csn' not in GEO: q = np.load(os.path.join(TH, 'casc.npz')); GEO['csn'] = (gauss(q['h'].astype(np.float32), 1.2), q['lon'], q['lat'])
    h, lo, la = GEO['csn']; h = h[::2, ::2]; lo, la = lo[::2], la[::2]; LO, LA = np.meshgrid(lo, la); X, Y = (LO - lon0) * s * .70, (LA - lat0) * s; q = geo('csq', lambda: (noise3(np.stack([LO.ravel() * .7, LA.ravel(), 0 * LO.ravel()], 1), 2.2, 3)).reshape(LO.shape)); L = h > 0
    C = np.where((q > .2)[..., None], (.050, .22, .105), (.030, .155, .090)); C = np.where((h > 900 + 250 * q)[..., None], (.17, .20, .11), C); C = np.where((h > 1700 + 250 * q)[..., None], (.42, .30, .20), C); C = np.where((h > 2300 + 200 * q)[..., None], CRM, C); W_ = np.where((h > -220)[..., None], (.040, .26, .33), np.where((h > -1500)[..., None], (.025, .14, .28), np.where((h > -2600)[..., None], (.018, .075, .20), (.014, .045, .145)))); C = np.where(L[..., None], C, W_); C = over(C, LO, LA) if over else C; Z = np.where(L, .10 + .0050 * np.sqrt(np.maximum(h, 0)), 0) ; o = obj('cmap', *grid(X.T, Y.T, Z.T), vcol('cmap', .9), C.transpose(1, 0, 2).reshape(-1, 3), parent=par); return lambda o_, a_: ((np.asarray(o_) - lon0) * s * .70, (np.asarray(a_) - lat0) * s)
TRENCH = np.array([(-127.9, 49.6), (-127.0, 48.7), (-126.0, 47.8), (-125.5, 46.8), (-125.3, 45.5), (-125.2, 44.2), (-125.2, 42.8), (-125.1, 41.5), (-124.8, 40.4)])   # the foot of the slope, where one plate goes under the other
def sglobe(par, R_=6):
    def go():
        h = gauss(dem('world')[::2, ::2], .6); lo, la = np.meshgrid(np.arange(-180, 180, .5), np.linspace(85, -85, 341)); a, b = np.radians(lo), np.radians(la); q = n2(lo, la, .18, 5); C = np.where((q > .2)[..., None], (.050, .23, .105), (.030, .165, .090)); C = np.where(((np.abs(np.abs(la) - 24) < 8) & (q > -.3))[..., None], (.48, .28, .10), C); C = np.where(((h > 2200) | (la > 72) | (la < -62))[..., None], CRM, C); wv_ = np.sin(la * .55 + 1.2 * q); L = (h > 0) | (la < -62); W_ = np.where((wv_ > .82)[..., None], (.030, .20, .32), (.018, .085, .22)); C = np.where(L[..., None], C, W_); r = np.where(L, 1.012 + .0004 * np.sqrt(np.maximum(h, 0)), 1.); return a, b, r, C
    a, b, r, C = geo('sglobe', go); V = np.stack([r * np.cos(b) * np.sin(a), -r * np.cos(b) * np.cos(a), r * np.sin(b)], 2).reshape(-1, 3) * R_; n, m = a.shape; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); obj('globe', V, np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4), vcol('globe', .8), C.reshape(-1, 3), parent=par)
def onsph(lon, lat, R_): a, b = np.radians(lon), np.radians(lat); return np.stack([np.cos(b) * np.sin(a), -np.cos(b) * np.cos(a), np.sin(b)], -1) * R_
def arc_(p, q, R_, n=60, lift=.10): a, b = onsph(*p, 1.), onsph(*q, 1.); w = math.acos(float(a @ b)); k = np.linspace(0, 1, n)[:, None]; return (np.sin((1 - k) * w) * a + np.sin(k * w) * b) / math.sin(w) * R_ * (1.02 + lift * np.sin(k * np.pi))
def ringon(lon, lat, ang, R_, n=140):
    """A ring on the globe, ang degrees from a place"""
    c = onsph(lon, lat, 1.); u = np.cross(c, (0, 0, 1)); u /= np.linalg.norm(u); v = np.cross(c, u); a = np.linspace(0, 2 * np.pi, n)[:, None]; g = math.radians(ang); return (math.cos(g) * c + math.sin(g) * (np.cos(a) * u + np.sin(a) * v)) * R_
def tag(par, s, at, size=1, k=1, rot=(90, 0, 0), bg=CRM, c=(.055, .020, .075), font='InterDisplay-Black.otf', w=None):
    """A sewn-on label"""
    if k <= .02: return
    g = empty(par, at, rot); g.scale = (k,) * 3; w = w or len(s) * size * .66 + size * .8; box(g, (0, 0, -.08 * size), (w, size * 1.7, .12 * size), flat('tag%s' % (bg,), bg, .95), 1, .04 * size); o = text(g, s, (0, -size * .06, .02 * size), size, c, (0, 0, 0)); o.data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', font), check_existing=True); return g
