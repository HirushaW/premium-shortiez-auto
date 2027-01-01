"""Kit for the Phineas Gage film (Vermont 1848, Chile 1850s): the tamping iron, Gage before and after, a human skull, autumn hills, the railway cutting, an ox cart, a porch, a sickroom, a coffin, a stagecoach with six horses, the Andes. Painted over with oil.py afterwards."""
from mary import *
from viking import vcow, many
from stone import cliff
from london import horse, cart, wheel, candle, beard
from pirate import paint_body
SHIRT, VEST, TROU = (.60, .55, .44), (.20, .105, .050), (.15, .125, .095); COAT = (.045, .055, .080); LINW = (.72, .67, .56)
GW = dict(nose=1.02, nosew=.95, jaw=1.14, chin=1.15, age=.30); GH = (.050, .028, .014)
DOWN = [((-1.62, -.35, -5.35), (-.6, .7, -.3)), ((1.62, -.35, -5.35), (.6, .7, -.3))]; DH = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
LG = [((-.62, 0, -10.2), (0, -1, 0)), ((.62, 0, -10.2), (0, -1, 0))]; SIT = [((-.66, -2.5, -7.8), (0, -1, .8)), ((.66, -2.5, -7.8), (0, -1, .8))]
IN, OUT = np.array((.68, -.44, -.74)), np.array((.10, -.20, 1.08)); AX = unit(OUT - IN)   # the way of the iron through the head
def mo(m, u=0, bl=()): return blink(F(m) if isinstance(m, str) else m, u, bl)
def steel(): return mat('tamp', lambda: Mat('tamp', (.115, .125, .145), rough=.42, metal=.55).m)
def iron(par, L=8.8, R=.165):
    """The tamping iron, 3 feet 7 inches long, 1 1/4 inches thick, drawn out to a point at the top. Middle at 0, point at +z"""
    z = np.linspace(-L / 2, L / 2 - 2.6, 24); p = [(.001, -L / 2), (R * .93, -L / 2)] + [(R, a) for a in z[1:]] + [(R * (1 - .80 * q ** 1.1), L / 2 - 2.6 + 2.6 * q) for q in np.linspace(.1, 1, 12)] + [(.001, L / 2 + .02)]
    v, f = lathe(p, 28); return obj('iron', np.array(v, float), f, steel(), parent=par)
def along(par, a, b): e = empty(par, tuple((np.array(a, float) + np.array(b, float)) / 2)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Vector(tuple(np.array(b, float) - np.array(a, float))).to_track_quat('Z', 'Y'); return e
def torso(v): return (v[:, 2] < -1.55) & (v[:, 2] > -5.05) & ((v[:, 0] / 1.20) ** 2 + ((v[:, 1] - .10) / 1.02) ** 2 < 1.12)
def waistcoat(c0, col, w=.34, low=-4.9):
    def fn(v, c):
        on = torso(v) & (np.abs(c[:, :3] - np.array(c0)).max(1) < .12); front = v[:, 1] < .05; gap = w * np.clip((v[:, 2] + 3.55) / 1.5, 0, 1); k = np.where(front, np.clip((np.abs(v[:, 0]) - gap) / .05 + .5, 0, 1), 1.) * on; c[:, :3] += (np.array(col) - c[:, :3]) * k[:, None]; ed = on * front * (v[:, 2] < -1.9) * np.exp(-((np.abs(v[:, 0]) - gap - .03) / .035) ** 2) * (w > 0); c[:, :3] *= (1 - .5 * ed)[:, None]
    return fn
def hdcol(g, fn):
    o = [q for q in g.children if q.name.startswith('head')][0].data; n = len(o.vertices); v = np.empty(n * 3, np.float32); o.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = o.color_attributes[0]; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); fn(v, c); a.data.foreach_set('color', c.ravel())
def spot(c, v, at, r0, r1, col, k=1.): d = np.linalg.norm(v - np.array(at), axis=1) + .05 * noise3(v, 7, 3); w = (np.clip((r1 - d) / (r1 - r0), 0, 1) * k)[:, None]; c[:, :3] += (np.array(col) - c[:, :3]) * w
def scars(g, k=1.):   # healed: a pale mark on the left cheek, one on the forehead
    def fn(v, c): spot(c, v, (.60, -.62, -.62), .03, .15, (.66, .36, .30), .8 * k); [spot(c, v, (.20 + .05 * q, -.78 + .10 * q, .50 + .36 * q), .02, .09, (.70, .42, .35), .75 * k) for q in np.linspace(0, 1, 7)]; [spot(c, v, (.295 + .15 * q, -.80 + .05 * q * q, -.065 - .035 * (1 - q * q)), .012, .05, (.05, .025, .02), .9 * k) for q in np.linspace(-1, 1, 9)]
    hdcol(g, fn)
def wound(g, k=1.):
    def fn(v, c): spot(c, v, (.62, -.58, -.64), .10, .22, (.10, .012, .010), k); spot(c, v, (.56, -.60, -.50), .1, .50, (.10, .075, .065), .45 * k); [spot(c, v, (.62 - .02 * i, -.56, -.74 - .11 * i), .02, .09, (.20, .020, .016), .9 * k) for i in range(5)]
    hdcol(g, fn)
def linen_(): return mat('bandm', lambda: cloth_mat('bandm', LINW, 60, .35))
def bandage(g, cheek=0, n=3):
    """Strips of linen round the head, one under the jaw over the left cheek"""
    def ring(rx, ry, w, tilt, loc):
        a = np.linspace(0, 2 * np.pi, 90, endpoint=False); q = np.linspace(-1, 1, 7); A, Q = np.meshgrid(a, q, indexing='ij'); rr = 1 + .035 * (1 - Q ** 4) + .010 * np.sin(A * 7 + Q * 3); X, Y, Z = rx * rr * np.sin(A), -ry * rr * np.cos(A), Q * w + .02 * np.sin(A * 5); X = X * (1 - .30 * np.clip(Y / ry, 0, 1) ** 1.2 * (tilt[0] == 90)) if 0 else X * (1 - .30 * np.clip(-Y * (1 if tilt[0] == 90 else 0) / ry, 0, 1)); i = np.arange(A.size).reshape(A.shape); j = np.roll(i, -1, 0)
        e = empty(g, loc, tilt); obj('bnd', np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1), np.stack([i[:, :-1], j[:, :-1], j[:, 1:], i[:, 1:]], -1).reshape(-1, 4), linen_(), parent=e)
    b, f = ico(1, 5); v = b * (1.02, 1.13, .98) * (1 + .018 * np.sin(b[:, 0] * 9 + b[:, 1] * 5) + .02 * noise3(b, 2.5, 3))[:, None] + (0, .12, .34); f = np.asarray(f); obj('bcap', v, f[(v[f][:, :, 2] > .48).all(1)], linen_(), parent=g)
    for i in range(n): ring(1.02 - .03 * i, 1.15 - .03 * i, .17, ((-7, 9, 5)[i], (5, -9, 2)[i], 0), (0, .10, .46 + .13 * i))
    if cheek: ring(.95, 1.20, .20, (90, 0, 0), (0, -.20, -.02))
def gage(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, look='work', rot=(0, 0, 0), gaze=(0, 0), wrap=0, hurt=0, shut=None, **kw):
    """Phineas Gage, 25, strong and dark-haired. look: work (shirt and waistcoat), bed (nightshirt), after (coat and cravat, left eye shut, scars)"""
    p = dict(mo(mood, u, bl)); p['shutL'] = (1. if look == 'after' else 0.) if shut is None else shut; cl = COAT if look == 'after' else SHIRT; hs = [(None if k is None else dict(k, dirt=.15 if look == 'work' else 0, lines=0), q) for k, q in hands]
    g = londoner(par, p, arms, hs, legs, who=GW, hair=(.26 if wrap else .52, .13, .034, 1700), hcol=GH, iris=(.10, .15, .20), cloth=cl, hose=TROU if look != 'after' else (.20, .17, .13), band=0, cuffs=0, buttons=0, belt=None, stubble=900 if look == 'work' else 0, headkw=dict(rot=rot, gaze=gaze, dirt=.10 if look == 'work' else 0), body=dict(sleeve=.90 if look == 'after' else .74, skirt=0), **kw)
    if look == 'work': paint_body(par, waistcoat(SHIRT, VEST))
    if look == 'after': tailcoat(par, COAT, cravat=(.20, .030, .035)); paint_body(par, lapel); scars(g)
    if wrap: bandage(g)
    if hurt: wound(g, hurt)
    return g
def lapel(v, c):   # waistcoat and shirt in the opening of the coat
    on = torso(v) & (v[:, 1] < 0) & (np.abs(c[:, :3] - np.array(COAT)).max(1) < .05); w = .50 * np.clip((v[:, 2] + 5.6) / 2.2, .25, 1) * np.clip((-1.5 - v[:, 2]) / .9, .45, 1); q = on & (np.abs(v[:, 0]) < w); k = np.clip((w - np.abs(v[:, 0])) / .05 + .5, 0, 1) * on; c[:, :3] += (np.array((.36, .25, .11)) - c[:, :3]) * k[:, None]; e = np.exp(-((np.abs(v[:, 0]) - w) / .04) ** 2) * on; c[:, :3] *= (1 - .7 * e)[:, None]
    for z in np.arange(-2.95, -4.9, -.42): b = np.clip((.10 - np.hypot(v[:, 0], v[:, 2] - z)) / .05, 0, 1) * q; c[:, :3] += (np.array((.70, .56, .28)) - c[:, :3]) * b[:, None]
def man_(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, coat=(.10, .085, .07), vest=(.30, .20, .10), hose=(.10, .09, .08), top=0, cap=None, rot=(0, 0, 0), gaze=(0, 0), **who):
    who = dict(dict(hcol=(.09, .055, .03), skin=(.60, .38, .27), hair=(.50, .15, .034, 1300), iris=(.09, .13, .16), seed=5, who=dict(age=.6)), **who); hs = [(None if k is None else dict(k, dirt=.05, lines=0), q) for k, q in hands]
    g = londoner(par, mo(mood, u, bl), arms, hs, legs, cloth=coat, hose=hose, band=0, cuffs=0, buttons=0, belt=None, headkw=dict(rot=rot, gaze=gaze, dirt=0), body=dict(skirt=0, sleeve=.9), **who); vest and paint_body(par, waistcoat(coat, vest, .0, -4.9) if vest and cap else (lambda v, c: None)); tailcoat(par, coat) if not cap else None
    if top: tophat(g)
    if cap:
        v, f = lathe([(.98, 0), (1.10, .05), (1.24, .20), (1.16, .42), (.80, .60), (.3, .68), (.001, .69)], 60); v = np.array(v, float) * (1, 1.12, 1); v += (.05 * noise3(v, 1.6, 4))[:, None]; e = empty(g, (0, .12, .52), (-6, 0, 0)); C = mat('capm%s' % (cap,), lambda: cloth_mat('capm', cap, 40)); obj('capt', v, f, C, parent=e); a = np.linspace(-1.05, 1.05, 30); b = np.linspace(0, 1, 8); A, B = np.meshgrid(a, b, indexing='ij'); rr = 1.0 + .55 * B * np.cos(A * 1.35).clip(0); obj('peak', *grid(np.sin(A) * rr, -np.cos(A) * rr * 1.12, .06 - .16 * B), C, parent=e)
    return g
WORK = [dict(coat=(.16, .19, .22), vest=(.10, .07, .045), cap=(.10, .075, .05), hcol=(.28, .10, .035), who=dict(age=.5, nose=1.1)), dict(coat=(.30, .13, .07), vest=(.07, .065, .06), cap=(.05, .055, .07), hcol=(.03, .02, .014), who=dict(age=.8, jaw=1.1), brd=(.40, 800)), dict(coat=(.34, .32, .25), vest=(.12, .14, .08), cap=(.20, .15, .09), hcol=(.22, .14, .06), who=dict(age=.2, nose=.9))]
HARLOW = dict(coat=(.030, .032, .045), hcol=(.14, .075, .035), who=dict(age=.4, nose=1.0), brd=(.30, 700), skin=(.64, .42, .31)); WILL = dict(coat=(.055, .045, .040), hcol=(.07, .045, .03), who=dict(age=.25, nose=1.1, jaw=.95), skin=(.64, .42, .31)); CHILE = dict(coat=(.11, .10, .085), hcol=(.045, .03, .02), who=dict(age=.7, nose=1.05), brd=(.55, 1000), skin=(.58, .36, .25))
# ---------------------------------------------------------------- the skull
def skull(par, hole=1):
    """A man's skull with the iron's way cut through: in under the left cheekbone, out at the top"""
    def go():
        f = P.Field([-1.15, -1.35, -1.65], [1.15, 1.25, 1.25], .026); E = f.ell; C = tuple(BONE * 1.25); D = tuple(BONED * .55)
        f.add(E((0, .16, .30), (.80, .96, .80)), .1, C); f.add(E((0, -.50, .36), (.62, .38, .46)), .18, C); f.add(E((0, .45, .05), (.68, .62, .55)), .2, C); f.add(E((0, -.60, -.40), (.34, .30, .34)), .16, C)
        for s in (-1, 1):
            f.add(f.path([(s * .08, -.90, .20), (s * .32, -.90, .27), (s * .58, -.68, .16)], [.075, .085, .08]), .09, C); f.add(f.path([(s * .30, -.84, -.25), (s * .52, -.72, -.22), (s * .74, -.35, -.14), (s * .76, .05, -.10)], [.09, .12, .065, .05]), .07, C); f.add(f.path([(s * .60, -.64, .12), (s * .62, -.64, -.15)], [.07, .08]), .05, C)
            f.cut(E((s * .30, -.86, .00), (.215, .34, .195)), .05, D); f.cut(E((s * .72, -.20, .06), (.10, .34, .24)), .10, D); f.add(f.path([(s * .60, .06, -.30), (s * .58, -.06, -.88), (s * .40, -.50, -1.10), (s * .12, -.78, -1.14)], [.07, .12, .13, .14]), .07, C)
        f.cut(f.path([(0, -.95, -.10), (0, -.98, -.30)], [.055, .11]), .04, D); f.add(f.cap((-.14, -.80, -1.14), (.14, -.80, -1.14), .15), .08, C)
        for i in range(-5, 6): a = i * .155; x, y = .36 * math.sin(a * 1.25), -.40 - .47 * math.cos(a * 1.1); f.add(E((x, y, -.68), (.040, .055, .10)), .012, tuple(BONE * 1.55)); f.add(E((x * .95, y + .03, -.89), (.038, .05, .095)), .012, tuple(BONE * 1.5))
        if hole: f.cut(f.cap(tuple(IN - AX * .5), tuple(OUT + AX * .5), .20), .03, D); f.cut(E(tuple(OUT + (0, 0, -.05)), (.30, .36, .22)), .04, D)
        v, q, c = f.mesh(); n = np.clip(.80 + .5 * noise3(v, 1.4, 3) + .2 * noise3(v, 6, 4), .5, 1.15)[:, None]; return v, q, c * n
    v, q, c = geo(('hskull', hole), go); return obj('hskull', v, q, bonem(), c, parent=par)
# ---------------------------------------------------------------- outdoors
def grassm(): return attrm('grassy', .95, (3, .6, .10), (22, .5, .03))
def field(r, H, x=(-70, 70), y=(-20, 130), road=None, rock=None, c0=(.20, .22, .060), c1=(.42, .36, .12), n=(300, 340), name='field'):
    X, Y = np.meshgrid(np.linspace(*x, n[0]), y[0] + (y[1] - y[0]) * np.linspace(0, 1, n[1]) ** 1.8, indexing='ij'); Z = H(X, Y); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); q = np.clip(.5 + .7 * noise3(p, .12, 2) + .35 * noise3(p, .7, 3), 0, 1).reshape(X.shape); c = np.array(c0) * (1 - q[..., None]) + np.array(c1) * q[..., None]
    if road is not None: k = np.clip((road[1] - np.abs(road[0](X, Y)) + .5 * (q - .5)) / .7, 0, 1)[..., None]; c = c * (1 - k) + np.array((.34, .235, .135)) * (.72 + .5 * q[..., None]) * k; Z = Z - .12 * k[..., 0]
    if rock: bl = np.floor(Z * .55 + .5 * noise3(p, .3, 8).reshape(X.shape)); u_ = Z * .55 + .5 * noise3(p, .3, 8).reshape(X.shape) - bl; yb = Y * .22 + 2.7 * np.sin(bl * 7.1); w_ = yb - np.floor(yb); g_ = np.exp(-(np.minimum(u_, 1 - u_) / .09) ** 2) + np.exp(-(np.minimum(w_, 1 - w_) / .05) ** 2); k = (np.clip((np.abs(X) - rock[0]) / .5, 0, 1) * np.clip((rock[1] - np.abs(X)) / .6, 0, 1)); X = X + np.sign(X) * k * (.9 * np.sin(np.floor(yb) * 12.9 + bl * 78.2) * .6 + .5 * np.minimum(g_, 1)); c = c * (1 - k[..., None]) + np.array((.36, .345, .335)) * (1 - .55 * np.minimum(g_, 1)[..., None]) * (.8 + .4 * q[..., None]) * k[..., None]
    return ob(name, grid(X, Y, Z + .10 * noise3(p, .9, 5).reshape(X.shape)), c.reshape(-1, 3), grassm(), r)
LEAF = [(.62, .15, .030), (.72, .30, .035), (.70, .46, .06), (.42, .085, .030), (.30, .30, .06)]
def trees(r, H, spots, seed=1, cols=LEAF):
    """Autumn maples: (x, y, height)"""
    V, F_, C, n, T = [], [], [], 0, []; R = np.random.RandomState(seed); b, f = ico(1, 4); f = np.asarray(f)
    for i, (x, y, h) in enumerate(spots):
        z = float(H(np.array(float(x)), np.array(float(y)))); col = np.array(cols[R.randint(len(cols))]); a, g = lathe([(.05 * h, -1), (.032 * h, .15 * h), (.022 * h, .5 * h), (.001, .55 * h)], 9); T.append((np.array(a, float) + (x, y, z), g))
        for j in range(7):
            q = R.normal(0, 1, 3) * (.15, .12, .10) + (0, 0, .60); s = h * R.uniform(.15, .24) * (1.2 if j == 0 else 1); v = b * (1 + .30 * noise3(b, 2.2, i * 7 + j) + .16 * noise3(b, 6, j))[:, None]; w = np.clip(.62 + .35 * b[:, 2] + .35 * noise3(b, 5, j + 3), .25, 1.25)[:, None]; V.append(v * s + np.array((x, y, z)) + q * h); F_.append(f + n); C.append(np.clip(col * w * R.uniform(.85, 1.15), 0, 1)); n += len(v)
    obj('trees', np.concatenate(V), np.concatenate(F_), attrm('leaf', .9, (8, .8, .08), (30, .5, .02)), np.concatenate(C), parent=r); many(r, 'trunks', T, wood2())
def woods(n, x, y, h=(7, 12), seed=1, gap=0): R = np.random.RandomState(seed); L = [(R.uniform(*x), R.uniform(*y), R.uniform(*h)) for _ in range(n)]; return [q for q in L if abs(q[0]) > gap]
def vermont(r, **k): bpy.context.scene.cycles.transparent_max_bounces = 64; day(r, 3.6, (-10, -11, 12), (1, .84, .62)); heaven(r, (.90, .74, .52), (.24, .42, .64), cover=.5)
def rollh(x, y): return .012 * np.maximum(0, y - 22) ** 1.45 * (1 + .25 * np.sin(x * .07 + 1)) + .5 * np.sin(x * .09) * np.clip(y / 20, 0, 1)
def cutting(r, holes=1):
    """The bed of the new railway blasted through rock. No rails yet"""
    vermont(r); H = lambda x, y: np.clip((np.abs(x) - 9.5) * 2.4, 0, 11) + rollh(x, y); field(r, H, road=(lambda x, y: x, 8.6), rock=(9.0, 14.3), n=(620, 420))
    trees(r, H, woods(34, (-52, 52), (26, 70), (9, 15), 3, 11)); R = np.random.RandomState(6); many(r, 'rub', [(lambda v, f: (v + (x, y, .25 * s), f))(*block((s, s * .8, s * .7), i, 4, .06, .05)) for i, (x, y, s) in enumerate(zip(R.uniform(-9, 9, 60) , R.uniform(4, 34, 60), R.uniform(.4, 1.7, 60)))], plain('rubm', (.36, .35, .34)))
# ---------------------------------------------------------------- things
def wood1(): return mat('w1', lambda: wood_mat('w1', (.26, .15, .075), .6, (6, 6, .6)))
def wood2(): return mat('w2', lambda: wood_mat('w2', (.13, .075, .038), .55, (6, 6, .6)))
def chair(par, h=2.3, w=1.9):
    for x in (-1, 1): beam(par, (x * w / 2, -.9, 0), (x * w / 2, -.9, h), .2, m=wood2(), n=6); beam(par, (x * w / 2, .9, 0), (x * w / 2 * .95, 1.25, h + 3.3), .2, m=wood2(), n=8)
    box(par, (0, 0, h), (w + .3, 2.1, .2), wood1(), 2, .05); [beam(par, (-w / 2, .98 + .06 * i, h + .9 + .85 * i), (w / 2, .98 + .06 * i, h + .9 + .85 * i), .16, .42, wood2(), i, 6) for i in range(3)]
def ox(par, step=0, x=0, key='ox', c=(.30, .125, .045)):
    g = empty(par, (x, 0, 0)); g.scale = (1.62,) * 3; vcow(g, 0, c, (.10, .045, .02), key, 0, .35, None, 1); return g
def oxcart(par, t, ph, load=1):
    """A farm cart behind two yoked oxen; goes towards -y"""
    c = empty(par, (0, 0, 0)); cart(c, math.degrees(ph) * .5, 0, 6.2, 10.5)
    for i, s in enumerate((-1, 1)): g = ox(par, 0, s * 2.15, 'ox', ((.33, .135, .045), (.24, .095, .035))[i]); g.location = (s * 2.15, -12.6, .12 * abs(math.sin(ph + i * 1.3))); g.rotation_euler = (math.radians(1.4 * math.sin(ph * 2 + i)), 0, math.radians(1.5 * math.sin(ph + i)))
    beam(par, (-4.0, -14.2, 7.6), (4.0, -14.2, 7.6), .55, m=wood1(), n=12); beam(par, (0, -14.4, 7.0), (0, .6, 3.4), .36, m=wood1(), n=12)
    for s in (-1, 1): a = np.linspace(0, 2 * np.pi, 30); v, f = tubes(np.stack([s * 2.15 + 1.15 * np.cos(a), 0 * a - 14.2, 6.2 + 1.55 * np.sin(a)], 1)[None], np.full((1, 30), .12), 7); obj('bow', v, f, wood2(), parent=par)
def porch(r, lit=0):
    """A white clapboard inn with a porch"""
    field(r, lambda x, y: 0 * x - .4, y=(-34, 1)); W = mat('clap', lambda: wood_mat('clap', (.66, .62, .52), .7, (.6, 6, 6))); D = plain('shut', (.045, .11, .085), .6); G_ = mat('pane', lambda: Mat('pane', (.05, .07, .09), rough=.12).m)
    many(r, 'cl', [timber_((-26, 6 - .05 * (i % 2), .5 + i * .78), (26, 6 - .05 * (i % 2), .5 + i * .78), .80, .22, i) for i in range(24)], W); box(r, (0, 1.5, .25), (54, 9.5, .5), wood1(), 2, .05); box(r, (0, -3.6, .1), (54, 1.2, .25), wood1(), 3, .05)
    for x in (-8.4, 8.4):
        box(r, (x, 5.75, 8.2), (3.8, .3, 7), G_, 1, .03); [box(r, (x + dx, 5.5, 8.2), (.22, .25, 7), W, 1, .03) for dx in (-1.9, 0, 1.9)]; [box(r, (x, 5.5, 8.2 + dz), (3.9, .25, .22), W, 1, .03) for dz in (-3.5, 0, 3.5)]; [box(r, (x + s * 3.0, 5.55, 8.2), (1.7, .2, 7.2), D, 4, .03) for s in (-1, 1)]
    box(r, (0, 5.7, 6.0), (4.6, .3, 11), D, 5, .05); [box(r, (s * 1.05, 5.5, z), (1.5, .12, 3.2), plain('shut2', (.06, .145, .11), .6), 5, .05) for s in (-1, 1) for z in (3.2, 8.2)]
    for x in (-13, 13): beam(r, (x, -2.6, .4), (x, -2.6, 17), .8, m=W, n=14)
    beam(r, (-27, -2.6, 17), (27, -2.6, 17), 1.1, m=W, n=20)
def timber_(a, b, w, d, seed): a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); v, f = block((L, d, w), seed, 16, .04, .015); return v + (a + b) / 2, f
def sickroom(r, t=0, win=1, e=520):
    """A bedroom at the inn by candle: plaster, wainscot, a window with night outside"""
    world((.06, .08, .14), .35); wl = plain('pl48', (.44, .36, .25), .95); box(r, (0, 8, 9), (44, .6, 26), wl, 1, .05); box(r, (-15, 0, 9), (.6, 30, 26), wl, 2, .05); many(r, 'wn', [timber_((-22, 7.6, z), (22, 7.6, z), .9, .25, i) for i, z in enumerate(np.arange(.5, 5.2, .92))], wood2()); [beam(r, (x, -14, -.2), (x, 8, -.2), 1.5, .4, wood1(), i, 12) for i, x in enumerate(np.arange(-15, 16, 1.55))]
    if win: box(r, (6.5, 7.6, 11), (4.4, .3, 6), mat('night', lambda: labm_((.05, .09, .20), 1.2)), 1, .03); [box(r, (6.5 + a, 7.4, 11 + b), (w, .3, h), wood2(), 1, .03) for a, b, w, h in ((-2.2, 0, .3, 6.2), (2.2, 0, .3, 6.2), (0, 0, .2, 6), (0, 3, 4.7, .3), (0, -3, 4.9, .4), (0, 0, 4.4, .2))]
def labm_(c, e): m = Mat('lab', (0, 0, 0)); m.b.inputs['Emission Color'].default_value = (*c, 1); m.b.inputs['Emission Strength'].default_value = e; return m.m
def bed(par, quilt=(.17, .25, .30), body=1, low=0):
    """A bed along y with the head end at +y; mattress top at 3.0"""
    for x in (-3.1, 3.1): beam(par, (x, 5.6, 0), (x, 5.6, 7.6), .5, m=wood2(), n=10); beam(par, (x, -6.4, 0), (x, -6.4, 4.8), .5, m=wood2(), n=8); beam(par, (x, -6.4, 2.0), (x, 5.6, 2.0), .3, .8, wood2(), 2, 12)
    box(par, (0, 5.6, 5.2), (6.2, .35, 3.6), wood2(), 3, .08); box(par, (0, -6.4, 3.4), (6.2, .35, 1.9), wood2(), 4, .08); box(par, (0, -.4, 2.5), (5.9, 11.6, 1.1), plain('matt', (.66, .60, .48), .95), 5, .25)
    b, f = ico(1, 5); v = np.sign(b) * np.abs(b) ** .62 * (2.3, 1.25, .62); obj('pillow', v * (1 + .05 * noise3(b, 2, 2))[:, None] + (0, 4.1, 3.45), f, linen_(), parent=par)
    X, Y = np.meshgrid(np.linspace(-3.5, 3.5, 150), np.linspace(-6.3, 1.1 - low, 170), indexing='ij'); h = 3.12 + body * (1.15 * np.exp(-((X / 1.5) ** 4)) * np.clip((Y + 6.1) / 1.0, 0, 1) * (.80 + .20 * np.sin(Y * .7 + 1))) ; h = np.where(np.abs(X) > 2.95, h - (np.abs(X) - 2.95) * 3.2, h); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); h = h + (.14 * noise3(p, .9, 4) + .05 * noise3(p, 2.5, 5)).reshape(X.shape)
    ck = ((np.floor(X / .9) + np.floor(Y / .9)) % 2)[..., None]; fold = (Y > .5 - low)[..., None]; c = np.where(ck > 0, np.array(quilt), np.array((.52, .40, .22))); c = np.where(fold, np.array(LINW), c); ob('quilt', grid(X, Y, h + .12 * fold[..., 0]), c.reshape(-1, 3), attrm('quiltm', .95, (5, .5, .05), (45, .5, .01)), par)
def coffin(par, lid=0, c=(.30, .17, .075)):
    """Plain pine coffin standing on its foot, 13 high, open side towards -y"""
    o = [(-1.15, 0), (-1.95, 9.4), (-1.1, 13), (1.1, 13), (1.95, 9.4), (1.15, 0)]; W = mat('pineb', lambda: wood_mat('pineb', c, .65, (6, 6, .5))); n = len(o)
    def plate(y, s=1): V = np.array([(x * s, y + d, 6.5 + (z - 6.5) * s) for d in (-.12, .12) for x, z in o]); return V, [(0, i, i + 1) for i in range(1, n - 1)] + [(n, n + i + 1, n + i) for i in range(1, n - 1)] + [t for i in range(n) for t in ((i, n + i, n + (i + 1) % n), (i, n + (i + 1) % n, (i + 1) % n))]
    v, f = plate(1.0); obj('back', v + (0, 1.0, 0), f, W, smooth=False, parent=par); O = np.array(o); I = O * (.90, 1) + np.where(O[:, 1:] < 1, .2, np.where(O[:, 1:] > 12, -.2, 0)) * (0, 1); V = np.array([(x, y, z) for y in (-1.1, 1.0) for L_ in (O, I) for x, z in L_]); Q_ = []
    for i in range(n): j = (i + 1) % n; Q_ += [(i, j, n + j, n + i), (2 * n + i, 3 * n + i, 3 * n + j, 2 * n + j), (i, 2 * n + i, 2 * n + j, j), (n + i, n + j, 3 * n + j, 3 * n + i)]
    obj('side', V, Q_, W, smooth=False, parent=par)
    if lid: v, f = plate(-1.1, 1.02); obj('lid', v, f, W, smooth=False, parent=par)
def coach(par, ph=0, c=(.40, .045, .030)):
    """A stagecoach, goes towards -y; the driver sits high in front"""
    R_ = plain('coachc', c, .45); Y_ = plain('coachy', (.66, .44, .10), .5); K = plain('coachk', (.035, .025, .020), .5)
    f_ = lambda: coachgeo(); v, f, k = geo('coachb', f_); obj('cbody', v, f, attrm('coachp', .45, (4, .3, .01), (30, .2, .003), coat=.3), np.where(k[:, None] > .5, np.array(c), np.array((.60, .40, .10))) * np.where(k[:, None] < -.5, .05, 1.), parent=par)
    for y, rr in ((-4.6, 2.35), (4.3, 3.0)):
        for s in (-1, 1): wheel(empty(par, (s * 3.25, y, rr)), rr, math.degrees(ph) * 3 / rr, 12)
        beam(par, (-3.2, y, rr), (3.2, y, rr), .36, m=Y_, n=6)
    for s in (-1, 1): beam(par, (s * 1.3, -6.4, 2.9), (s * 1.3, 5.4, 3.3), .34, .5, Y_, 2, 12)
    box(par, (0, -5.0, 6.7), (3.9, 1.9, .35), K, 3, .1); box(par, (0, -6.5, 4.6), (3.8, .3, 2.2), K, 4, .08).rotation_euler = (-.25, 0, 0); box(par, (0, -4.2, 5.6), (3.6, .3, 2.2), K, 4, .08)
    for i, (x, y, w, d, h) in enumerate(((-.9, 1.4, 2.0, 2.8, 1.2), (1.2, .4, 1.6, 2.0, .9), (.8, 2.9, 2.2, 1.5, 1.4))): box(par, (x, y, 10.1 + h / 2), (w, d, h), (wood2(), plain('trk', (.30, .17, .08)), plain('trk2', (.12, .14, .09)))[i], i, .12)
def coachgeo():
    f = P.Field([-2.6, -3.9, 2.9], [2.6, 4.9, 10.5], .07); X, Y, Z = f.x, f.y, f.z; cy = (Y - .5); w = 2.0 + .30 * np.sin(np.clip((Z - 3.4) / 6.2, 0, 1) * 3.14); l = 3.3 + .55 * np.clip((Z - 3.4) / 6, 0, 1); d = np.maximum(np.maximum(np.abs(X) - w, np.abs(cy) - l), np.maximum(3.6 + .05 * cy ** 2 - Z, Z - 9.7 + .05 * X ** 2)); f.add((d - .12).astype(np.float32), .1, (1, 1, 1)); k = 1.
    roof = np.maximum(np.maximum(np.abs(X) - 2.45, np.abs(cy) - 4.1), np.abs(Z - 9.85 + .05 * X ** 2) - .14); f.add(roof.astype(np.float32), .05, (0, 0, 0))
    for y in (-1.9, .5, 2.9): f.cut(np.maximum(np.maximum(np.abs(Y - y) - .85, np.abs(Z - 7.9) - 1.0), 1.75 - np.abs(X)).astype(np.float32), .05, (-2, -2, -2))
    f.cut(np.maximum(np.abs(np.maximum(np.abs(Y - .5) - .95, np.abs(Z - 6.9) - 2.6)) - .05, 2.0 - np.abs(X)).astype(np.float32), .03, (-2, -2, -2)); v, q, c = f.mesh(); return v, q, c[:, 0]
def team(par, ph, n=3, gap=9.6, y0=-13.2):
    """Pairs of horses in front of the coach, walking or trotting"""
    for i in range(n):
        for s in (-1, 1): g = empty(par, (s * 1.95, y0 - i * gap, .16 * abs(math.sin(ph * 1. + i * 1.7 + s)))); g.scale = (.98,) * 3; horse(g, 0, (ph + i * 2.1 + s * .9) % (2 * math.pi), 0, 'horse')
        beam(par, (-3.0, y0 - i * gap + 3.4, 4.4), (3.0, y0 - i * gap + 3.4, 4.4), .22, m=wood1(), n=6)
    beam(par, (0, -6.3, 3.0), (0, y0 - (n - 1) * gap - 2.6, 5.4), .30, m=wood1(), n=16)
def reins(par, hand, n=3, gap=9.6, y0=-13.2):
    for i in range(n):
        for s in (-1, 1): a, b = np.array(hand, float), np.array((s * 1.95, y0 - i * gap - 6.6, 8.0)); q = np.linspace(0, 1, 26)[:, None]; v, f = tubes((a + (b - a) * q - np.array((0, 0, 1)) * (.5 + .3 * i) * 4 * q * (1 - q) * (1 if i == 0 else .9))[None], np.full((1, 26), .055), 5); obj('rein', v, f, plain('rein', (.05, .03, .018), .6), parent=par)
def andes(r, road=None):
    """Chile: dry gold hills, snow on the Andes behind"""
    bpy.context.scene.cycles.transparent_max_bounces = 64; day(r, 3.8, (-10, -9, 12), (1, .88, .70)); heaven(r, (.86, .78, .62), (.20, .42, .68), cover=.35, z1=75)
    H = lambda x, y: 1.4 * np.sin(x * .05 + 1) * np.clip(y / 30, 0, 1) + .010 * np.maximum(0, y - 30) ** 1.5; field(r, H, y=(-34, 130), c0=(.40, .30, .13), c1=(.56, .44, .20), road=road)
    X, Y = np.meshgrid(np.linspace(-130, 130, 420), np.linspace(85, 148, 130), indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); rg = (1 - np.abs(noise3(p, .030, 7))) ** 2 * 1.0 + .45 * (1 - np.abs(noise3(p, .085, 8))) ** 2 + .16 * noise3(p, .25, 9); Z = rg.reshape(X.shape) * 30 * np.clip((Y - 85) / 34, 0, 1) * (1 + .3 * np.sin(X * .035 + 2)) + 4; q = Z + 3.5 * noise3(p, .12, 10).reshape(X.shape); c = np.where((q > 30)[..., None], np.array((.84, .86, .90)), np.array((.27, .26, .33)) * (.8 + .012 * Z[..., None])); ob('andes', grid(X, Y, Z), c.reshape(-1, 3), attrm('rocky', .95, (.25, .5, .6), (1.2, .4, .1)), r)
def book(par, k=1., w=5.2, h=7.4, end=1):
    """An open book lying towards the viewer; k = 1 open, 0 shut"""
    PG = mat('pg', lambda: Mat('pg', (.70, .62, .46), rough=.9).m); LT = plain('bkc', (.22, .035, .025), .6)
    for s in (-1, 1):
        if s > 0 and 0: pass
        a = (1 - k) * (1 if s > 0 else 0) * math.pi; up = .80 * math.sin(a / 2); e = empty(par, (0, 0, up), (0, -math.degrees(a), 0)); up > .05 and box(par, (.06, 0, up / 2 - .08), (.16, h + .35, up + .14), LT, 2, .04); box(e, (s * w / 2, 0, -.10), (w + .3, h + .35, .14), LT, 2, .04); s > 0 and end and text(e, 'THE END', (w * .5, -h * .20, .36), .56, rot=(0, 0, 0))
        x = np.linspace(0, 1, 40); X, Y = np.meshgrid(x, np.linspace(-.5, .5, 12), indexing='ij'); Z = .30 * np.sin((.12 + .80 * X) * np.pi) ** .6 + .04; obj('page', *grid(s * X * w, Y * h, Z), PG, parent=e)
        for i in range(13):
            if s < 0 and i > 11: break
            y = h * (.40 - .062 * i); l = (.84 if i % 5 < 4 else .5); xs = np.linspace(.12, .12 + .76 * l, 24); zs = .30 * np.sin((.12 + .80 * xs) * np.pi) ** .6 + .065; v, f = tubes(np.stack([s * xs * w, 0 * xs + y, zs], 1)[None], np.full((1, 24), .035), 5)
            if s < 0 or (end and i < 6): obj('ln', v, f, mat('inkl', lambda: Mat('inkl', (.05, .035, .025)).m), parent=e)
