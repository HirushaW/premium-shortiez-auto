"""Rome around AD 150: tunics and togas, a public toilet with its marble bench, a street, the sewer, sponge, octopus, a wall painting."""
from london import *
CREAM, POMP, OCH = (.60, .49, .33), (.34, .035, .022), (.55, .30, .06); TOGA = (.62, .56, .45)
def world(c, k): w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (*c, 1); w[1].default_value = k
def box(f, c, s, r=.05):
    q = [np.abs(a - b) - (h - r) for a, b, h in zip((f.x, f.y, f.z), c, s)]; return (np.sqrt(sum(np.maximum(a, 0) ** 2 for a in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - r).astype(np.float32)
# ---------------------------------------------------------------- people
def toga_geo(legs, seed=0):
    """The heavy fold from the left shoulder to the right hip, and the cloth over the lap down to the shins"""
    f = P.Field([-2.1, -3.6, -9.6], [2.2, 1.7, -1.2], .05); X, Y, Z = f.x, f.y, f.z; f.add(f.path([(1.15, 1.0, -2.6), (1.05, .35, -1.72), (.80, -.62, -2.35), (.15, -.98, -3.35), (-.65, -.90, -4.15), (-1.12, -.25, -4.55), (-1.05, .6, -4.6)], [.36, .40, .46, .52, .50, .44, .36]), .1, TOGA); f.add(f.path([(1.15, .2, -2.0), (1.42, -.05, -2.9), (1.45, -.25, -3.9)], [.55, .58, .55]), .2)
    K = [(np.array([s * .55, .12, -4.9]), P.elbow(np.array([s * .55, .12, -5.0]), a[0], a[1], 2.75, 2.65), np.array(a[0], float)) for s, a in zip((-1, 1), legs)]
    for q in np.linspace(0, 1, 8): a, b = (k[0] + (k[1] - k[0]) * q + (0, 0, .12) for k in K); f.add(f.cap(a + (-.12, 0, 0), b + (.12, 0, 0), .52 - .04 * q), .2)
    for q in np.linspace(0, .80, 8): a, b = (k[1] + (k[2] - k[1]) * q + (0, -.10, .08) for k in K); f.add(f.cap(a + (-.10 - .1 * q, 0, 0), b + (.10 + .1 * q, 0, 0), .46), .2)
    w = (X * .72 + (Z + 3.2) * .69 - .25 * np.abs(Y)); up = np.clip((Z + 4.9) / .5, 0, 1) * np.clip(1.25 - X, 0, 1); f.d = (f.d + up * (.055 * np.sin(w * 15 + seed + 1.2 * np.sin(X * 2)) + .02 * np.sin(w * 31)) + (1 - up) * (.050 * np.sin(X * 6.5 + 1.6 * np.sin(Z * .9 + Y * .8 + seed)) + .02 * np.sin(X * 15 + 2 * np.sin(Z * 1.7)))).astype(np.float32); f.cut(f.ell((0, .15, -2.75), (1.05, .66, .9)), .05); f.cut(f.cap((0, .18, -1.0), (0, .18, -2.5), .50, .55), .04); return f.mesh()[:2]
def roman(par, mood, arms, hands, legs, who={}, hair=(.40, .16, .030, 900), hcol=(.030, .017, .010), brd=None, skin=P.SKIN, iris=(.10, .07, .03), cloth=(.07, .17, .24), clavi=(.30, .03, .05), belt=(.10, .052, .024), shoe=(.115, .058, .026), toga=0, headkw={}, body={}, seed=1, fat=0, stubble=0, thigh=.90):
    sit = legs[0][0][2] > -8.5; hands = [(None if k is None else dict(k, dirt=.10), q) for k, q in hands]; g = londoner(par, mood, arms, hands, legs, who=who, hair=hair, hcol=hcol, brd=brd, skin=skin, iris=iris, cloth=cloth, hose=skin, band=0, cuffs=0, buttons=0, belt=belt, seed=seed, stubble=stubble, fat=fat, headkw=dict(dict(dirt=.05), **headkw), body=dict(dict(sleeve=.06, thigh=thigh if sit else .5, lap=1 if sit else 0), **body))
    me = [o for o in par.children if o.name.startswith('body')][-1].data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); at_ = me.color_attributes[0]; c = np.empty(n * 4, np.float32); at_.data.foreach_get('color', c); c = c.reshape(-1, 4); cl = np.abs(c[:, :3] - np.array(cloth)).max(1) < .03; k = np.clip((.105 - np.abs(np.abs(v[:, 0]) - .60)) / .02, 0, 1) * cl * (v[:, 1] > -1.35) * (v[:, 2] > -6.7) * (np.abs(v[:, 0]) < .9); c[:, :3] += (np.array(clavi) - c[:, :3]) * k[:, None]
    rr = np.hypot(v[:, 0], v[:, 1] - .14) + .30 * np.clip(-1.9 - v[:, 2], 0, 1); nk = (v[:, 2] > -2.25) & (np.abs(c[:, :3] - np.array(cloth)).max(1) < .25); e_ = np.clip((.72 - rr) / .03, 0, 1) * nk; c[:, :3] += (np.array(clavi) * .8 - c[:, :3]) * e_[:, None]; e_ = np.clip((.63 - rr) / .03, 0, 1) * nk; c[:, :3] += (np.array(skin) * .92 - c[:, :3]) * e_[:, None]
    for q, _ in legs: w = np.abs(c[:, :3] - np.array((.032, .020, .013))).max(1) < .004; c[w, :3] = shoe
    at_.data.foreach_set('color', c.ravel())
    if toga: a, b = geo(('toga', tuple(map(str, legs)), seed), lambda: toga_geo(legs, seed)); obj('toga', a, b, mat('toga', lambda: cloth_mat('toga', TOGA, 60, .30)), parent=par)
    return g
def face_to(g, rot=None, gaze=None):   # moves the head and eyes of somebody who is already sitting there
    if rot is not None: g.parent.rotation_euler = [math.radians(a) for a in rot]
    if gaze is not None:
        for e in g.children:
            if e.name.startswith('eye'): e.rotation_euler = (math.radians(gaze[1]), 0, math.radians(gaze[0]))
# ---------------------------------------------------------------- the public toilet
def marble(name='marble', c=(.62, .58, .51), warm=1):
    m = Mat(name, rough=.30, attr=True); m.mul(m.ramp(m.noise(.55, 5, .62, 2.2), [(.40, (1.04, 1.03, 1.02)), (.485, (.62, .61, .62)), (.50, (.45, .45, .48)), (.515, (.70, .69, .69)), (.60, (1.05, 1.04, 1.02))]), .75); m.mul(m.ramp(m.noise(1.6, 5, .7), [(.32, (.80, .74, .66)), (.60, (1.05, 1.04, 1.03))])); m.b.inputs['Subsurface Weight'].default_value = .10; m.b.inputs['Subsurface Radius'].default_value = (.12, .10, .08); m.rough(m.ramp(m.noise(1.1, 4), [(.38, (.22,) * 3), (.66, (.52,) * 3)])); m.bump(m.noise(1.8, 4), .25, .05); m.bump(m.noise(30, 4, .7), .16, .006); return m.m
MARB = (.64, .60, .53); SP = 3.3; TOP = 2.95
def seat_geo(h=.042):
    """One seat of the bench: round hole, slot to the front, opening in the front slab. Tiles along x"""
    f = P.Field([-SP / 2, -.36, -.1], [SP / 2, 4.3, 3.1], h); X, Y, Z = f.x, f.y, f.z; f.add(box(f, (0, 2.1, TOP - .22), (9, 2.32, .22), .09), .02, MARB); f.add(box(f, (0, .20, 1.2), (9, .19, 1.5), .04), .02)
    hole = np.hypot(X, Y - 1.95) - .60 - .10 * np.clip((Z - TOP + .16) / .16, 0, 1) ** 2; f.cut(np.maximum(hole, -(Z - 2.2)).astype(np.float32), .05, (.40, .31, .20)); sl = np.maximum(np.maximum(np.abs(X) - .20 - .06 * np.clip((Z - TOP + .14) / .14, 0, 1) ** 2, Y - 1.95), -(Z - 1.2)); f.cut(np.maximum(sl, -.0 - 9 * (Z < -5)).astype(np.float32), .05, (.40, .31, .20)); f.cut(np.maximum(np.hypot(X, Z - 1.35) - .34, np.abs(Y - .2) - .5).astype(np.float32), .05, (.36, .27, .17)); f.tint(np.minimum(hole, sl).astype(np.float32), (.44, .34, .21), .55, .45); return f.mesh()
def bench(par, xs):
    v, f, c = geo('seat', seat_geo); M_ = mat('marble', marble); me = None
    if len(xs) > 1: v_, f_ = block((max(xs) - min(xs) + SP, .04, 2.42), 1, 3, 0, 0); obj('dk', v_ + ((max(xs) + min(xs)) / 2, .33, 1.21), f_, mat('dark', darkm), parent=par)
    for x in xs:
        if me is None: o = obj('seat', v, f, M_, c, parent=par); me = o.data
        else: o = bpy.data.objects.new('seat', me); bpy.context.collection.objects.link(o); o.parent = par
        o.location = (x, 0, 0)
def stucco():
    m = Mat('stucco', rough=.82, attr=True); m.mul(m.ramp(m.noise(.35, 5, .7), [(.32, (.66, .62, .56)), (.62, (1.10, 1.08, 1.04))])); m.mul(m.ramp(m.noise(2.6, 5, .75), [(.36, (.80, .76, .72)), (.60, (1.06, 1.05, 1.04))]), .8); m.bump(m.noise(.9, 5, .7), .45, .08); m.bump(m.noise(11, 4, .7), .30, .02); return m.m
def painted(par, w, h, z0=0, dado=9.6, n=(600, 460), seed=1, panel=4.4, key='w'):
    """A plastered wall, painted the Pompeian way: black foot, red panels with thin yellow frames, cream above. Faces -y at y=0"""
    def go():
        x, z = np.meshgrid(np.linspace(-w / 2, w / 2, n[0]), np.linspace(0, h, n[1]), indexing='ij'); X, Z = x.ravel(), z.ravel(); p = np.stack([X, 0 * X, Z], 1); nn = noise3(p + (0, seed * 3, 0), .5, seed); p[:, 1] = -.06 * nn - .02 * noise3(p, 1.9, seed); wb = 0 * X; c = np.tile(np.array(CREAM), (len(X), 1)); c[Z < dado + wb] = POMP; c[Z < 3.6 + wb] = (.035, .026, .022); u = np.abs((X + panel / 2) % panel - panel / 2); lz = lambda a, t: np.abs(Z + wb - a) < t; ed = panel / 2 - u
        c[(Z < dado) & (Z > 3.6) & (ed < .30)] = (.24, .115, .025); inn = (Z > 4.35) & (Z < dado - .75) & (ed > .72); ln = inn & ((np.abs(ed - .80) < .055) | (np.abs(Z - 4.43) < .055) | (np.abs(Z - dado + .83) < .055)); c[ln] = (.66, .47, .17)
        c[lz(dado, .13)] = (.70, .60, .42); c[lz(dado + .34, .12)] = (.05, .20, .19); c[lz(dado + .62, .05)] = POMP; c[lz(3.6, .07)] = (.70, .60, .42)
        q = noise3(p, .75, seed + 5) + .5 * noise3(p, 2.7, seed + 6) + .25 * noise3(p, 7, 2); off = np.clip((q - .92) / .06, 0, 1)[:, None]; c = c * (1 - off) + np.array((.50, .42, .31)) * off; p[:, 1] += .05 * off[:, 0]; i = np.arange(n[0] * n[1]).reshape(n); return p, np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), c
    v, f, c = geo(('painted', w, h, seed, key, dado), go); o = obj('wall', v, f, mat('stucco', stucco), c, parent=par); o.location = (0, 0, z0); return o
def waterm2(): m = Mat('rwater', (.020, .055, .050), rough=.05); m.b.inputs['Coat Weight'].default_value = .5; m.b.inputs['IOR'].default_value = 1.33; return m.m
def water(par, w, d, t=0, amp=.03, sc=2.2, rings=(), nx=200, ny=40, m=None, flow=1.2):
    x, y = np.meshgrid(np.linspace(-w / 2, w / 2, nx), np.linspace(-d / 2, d / 2, ny), indexing='ij'); p = np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1); z = amp * (noise3(p + (flow * t, 0, .5 * t), sc, 1) + .5 * noise3(p + (-.7 * flow * t, 0, .8 * t), sc * 2.3, 2))
    for cx, cy, a, ph in rings: r = np.hypot(p[:, 0] - cx, p[:, 1] - cy); z += a * np.sin(r * 7 - ph) * np.exp(-r * 1.1)
    p[:, 2] = z; i = np.arange(nx * ny).reshape(nx, ny); return obj('water', p, np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), m or mat('rwater', waterm2), parent=par)
def paver(): m = Mat('paver', rough=.6, attr=True); m.mul(m.ramp(m.noise(.7, 5, .7), [(.32, (.62, .58, .52)), (.62, (1.10, 1.08, 1.05))])); m.rough(m.ramp(m.noise(.8, 4), [(.40, (.28,) * 3), (.62, (.75,) * 3)])); m.bump(m.noise(2.4, 5, .7), .4, .05); m.bump(m.noise(18, 4, .7), .3, .012); return m.m
def slabs(par, x0, x1, y0, y1, seed=0, s=(3.0, 2.2), z=0, c=(.30, .26, .20), thick=.5):
    R = np.random.RandomState(seed); V, F_, C, k = [], [], [], 0; ny = max(1, round((y1 - y0) / s[1])); dy = (y1 - y0) / ny
    for j in range(ny):
        x = x0; first = 1
        while x < x1 - .02: L = s[0] * R.uniform(.7, 1.35) * (R.uniform(.35, 1) if first else 1); first = 0; L = x1 - x if x1 - x - L < .5 else L; v, f = block((L - .05, dy - .05, thick), R.randint(999), 14, .07, .025); V.append(v + (x + L / 2, y0 + (j + .5) * dy, z - thick / 2 + R.uniform(-.02, .02))); F_.append(f + k); C.append(np.tile(np.array(c) * R.uniform(.78, 1.18) * (1, R.uniform(.96, 1.03), R.uniform(.9, 1.06)), (len(v), 1))); k += len(v); x += L
    obj('slabs', np.concatenate(V), np.concatenate(F_), mat('paver', paver), np.concatenate(C), parent=par)
def skym(): m = Mat('skyw', (0, 0, 0)); m.b.inputs['Emission Color'].default_value = (.62, .80, 1, 1); m.b.inputs['Emission Strength'].default_value = 2.6; return m.m
def windowr(par, x, z, w=1.7, h=1.3, y=-.02):
    """A small high window with an iron grille"""
    v = np.array([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], float); obj('sky', v + (x, y - .10, z), np.array([[0, 1, 2, 3]]), mat('skyw', skym), parent=par); T = mat('trav', travm)
    for a, b in (((-w / 2 - .15, -h / 2 - .15), (w / 2 + .15, -h / 2 - .15)), ((-w / 2 - .15, h / 2 + .15), (w / 2 + .15, h / 2 + .15)), ((-w / 2 - .15, -h / 2 - .3), (-w / 2 - .15, h / 2 + .3)), ((w / 2 + .15, -h / 2 - .3), (w / 2 + .15, h / 2 + .3))): beam(par, (x + a[0], y - .12, z + a[1]), (x + b[0], y - .12, z + b[1]), .34, .5, T, 3, 8)
    for q in (-.28, 0, .28): beam(par, (x + q * w, y - .2, z - h / 2), (x + q * w, y - .2, z + h / 2), .08, m=ironm2(), n=5)
def travm(): m = Mat('trav', (.50, .42, .30), rough=.75); m.mul(m.ramp(m.noise(.8, 5, .7, stretch=(1, 1, 3)), [(.32, (.66, .62, .56)), (.62, (1.1, 1.08, 1.05))])); m.bump(m.noise(4, 5, .8, stretch=(1, 1, 2.5)), .5, .04); return m.m
def oillamp(par, t, s=1, e=200):
    """A small clay lamp with a flame at its spout (towards -y)"""
    g = empty(par); g.scale = (s,) * 3
    def go():
        f = P.Field([-.7, -1.05, -.05], [.7, .95, .6], .028); f.add(f.ell((0, 0, .22), (.52, .52, .22)), .05, (.36, .15, .07)); f.add(f.path([(0, -.3, .22), (0, -.80, .26)], [.22, .13]), .12); f.cut(f.ell((0, 0, .50), (.34, .34, .15)), .04); f.cut(f.cap((0, -.78, .3), (0, -.78, .6), .07), .02, (.02, .015, .01)); q = np.linspace(-.6, 3.6, 12); f.add(f.path([(0, .60 + .20 * np.cos(a), .30 + .20 * np.sin(a)) for a in q], [.05] * 12), .04); return f.mesh()
    v, f, c = geo('lamp', go); obj('lamp', v, f, mat('body2', lambda: terram()), c, parent=g)
    def fl(): m = Mat('flame', (1, .6, .2)); m.b.inputs['Emission Color'].default_value = (1, .55, .16, 1); m.b.inputs['Emission Strength'].default_value = 22; return m.m
    k = flick(t); v, f = lathe([(.002, 0), (.055, .08), (.06, .16), (.035, .30), (.002, .46 * k)], 14); v = np.array(v, float); v[:, 0] += .03 * math.sin(t * 7) * (v[:, 2] / .5) ** 2; o = obj('flame', v + (0, -.80, .36), f, mat('flame', fl), parent=g); o.visible_shadow = False; l = light('POINT', (0, -.9, .75), e=e * k, col=(1, .56, .24), size=.12); l.parent = g; return g
def terram(): m = Mat('terra', rough=.7, attr=True); m.mul(m.ramp(m.noise(2.2, 5, .7), [(.32, (.66, .60, .56)), (.62, (1.12, 1.1, 1.06))])); m.bump(m.noise(5, 4), .3, .03); m.bump(m.noise(40, 3), .25, .006); return m.m
def hall(r, xs, W=26, t=0, seed=1, fres=0, win=((-5.6, 14.0), (5.6, 14.0)), n=(760, 600)):
    """The back wall with its bench; water runs in a channel in front of the feet"""
    painted(empty(r, (0, 4.22, 0)), W, 25, seed=seed, n=n); bench(r, xs); slabs(r, -W / 2, W / 2, -1.95, .05, 3, (3.4, 2.0)); slabs(r, -W / 2, W / 2, -20, -3.0, 5, (3.4, 2.6)); obj('chan', np.array([(-W / 2, -3.05, -.42), (W / 2, -3.05, -.42), (W / 2, -1.9, -.42), (-W / 2, -1.9, -.42)], float), np.array([[0, 1, 2, 3]]), mat('dark', darkm), parent=r)
    v, f = block((W, 4, .3), 2, 8, .02, .02); obj('under', v + (0, 2.2, .0), f, mat('dark', darkm), parent=r)
    for x, z in win: windowr(empty(r, (0, 4.15, 0)), x, z)
def hallwater(r, t, W=26): water(empty(r, (0, -2.47, -.16)), W, 1.1, t, .022, 2.4, nx=420, ny=26)
def halllight(r, k=1):
    world((.16, .20, .28), .38); light('AREA', (-9, -13, 17), (0, 0, 6), 1500 * k, (1, .86, .66), 2.4).parent = r; light('AREA', (9, -12, 9), (0, 0, 6), 520 * k, (.55, .70, 1), 4).parent = r; light('AREA', (0, 2.6, 17), (0, 1.5, 7), 380 * k, (.70, .84, 1), 2.5).parent = r
# ---------------------------------------------------------------- the sponge
def spongem():
    m = Mat('sponge', rough=.9, attr=True); m.b.inputs['Subsurface Weight'].default_value = .15; m.b.inputs['Subsurface Radius'].default_value = (.08, .05, .02); m.mul(m.ramp(m.noise(4, 5, .7), [(.32, (.70, .62, .52)), (.62, (1.12, 1.08, 1.02))])); m.bump(m.noise(16, 3, .5, kind='ShaderNodeTexVoronoi'), .7, .03); m.bump(m.noise(48, 3, .7), .6, .012); return m.m
def sponge_geo():
    f = P.Field([-1.05, -1.05, -.95], [1.05, 1.05, 1.15], .024); X, Y, Z = f.x, f.y, f.z; R = np.random.RandomState(4); f.add(f.ell((0, 0, .08), (.80, .74, .84)), .1, (.62, .40, .13))
    for i in range(9): d = unit(R.normal(0, 1, 3)); f.add(f.ell(tuple(d * .55 + (0, 0, .08)), (.34,) * 3), .12)
    n = 150; i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** .5) * i; D = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1) + R.normal(0, .06, (n, 3))
    for d in D: d = unit(d); r = R.uniform(.030, .085); f.cut(f.cap(tuple(d * .62 + (0, 0, .08)), tuple(d * 1.15 + (0, 0, .08)), r * .8, r * 1.25), .03, (.20, .10, .025))
    return f.mesh()
def sponge(par, L=4.6, t=0, wet=0, dr=0):
    """Origin at the sponge, the stick runs along -z"""
    g = empty(par); v, f, c = geo('sponge', sponge_geo); obj('sponge', v, f, mat('sponge', spongem), c, parent=g); woodstick(g, (0, 0, .2), (0, 0, -L), .13, .11, (.26, .15, .075), 'sstick', wob=.25)
    q = np.linspace(0, 1, 160); a = q * 6.283 * 6; obj('bind', *tubes(np.stack([.17 * np.cos(a), .17 * np.sin(a), -.72 - q * .34], 1)[None], np.full((1, 160), .034), 7), mat('rope', lambda: Mat('rope', (.36, .26, .14), rough=.9).m), parent=g); return g
def dropm(): m = Mat('dropm', (.55, .68, .70), rough=.04); m.b.inputs['Coat Weight'].default_value = 1; m.b.inputs['Transmission Weight'].default_value = .75; m.b.inputs['IOR'].default_value = 1.33; return m.m
def drops(par, p, u, n=9, rate=.42, fall=4.5, spread=.45, seed=1, r=.055):
    """Drops that let go of a wet thing at p (world) and fall"""
    R = np.random.RandomState(seed); M_ = mat('dropm', dropm)
    for i in range(n):
        x, y = R.uniform(-spread, spread, 2); q = (u / rate / 1.6 + R.rand()) % 1 * 1.6 * rate * 2; z = 4.9 * 2.1 * 1.6 * q * q
        if z > fall: continue
        v, f = ico(r * R.uniform(.6, 1.2), 3); v = v * (1, 1, 1 + min(1.2, 2.2 * q)); o = obj('drop', v, f, M_, parent=par); o.location = (p[0] + x, p[1] + y, p[2] - z)
# ---------------------------------------------------------------- the street
def tilem(): m = Mat('tile', rough=.8, attr=True); m.mul(m.ramp(m.noise(1.1, 5, .7), [(.32, (.60, .52, .46)), (.62, (1.15, 1.1, 1.05))])); m.bump(m.noise(6, 4, .7), .4, .03); return m.m
def eaves(par, w, y0, y1, z0, z1, seed=0):
    """A roof edge of flat tiles with half-round ones over the joints"""
    R = np.random.RandomState(seed); V, F_, C, k = [], [], [], 0; n = int(w / 1.1); a = np.linspace(0, np.pi, 9)
    for i in range(n + 1):
        x = -w / 2 + i * w / n
        for j in range(3):
            q0, q1 = j / 3, (j + 1.12) / 3; A, B = np.array((x, lerp(y0, y1, q0), lerp(z0, z1, q0) + .12)), np.array((x, lerp(y0, y1, q1), lerp(z0, z1, q1) + .06)); rr = (.25, .21); v = np.concatenate([np.stack([p[0] + r * np.cos(a), np.full(9, p[1]), p[2] + r * np.sin(a)], 1) for p, r in ((A, rr[0]), (B, rr[1]))] + [np.stack([A[0] + .16 * np.cos(a), np.full(9, A[1]), A[2] + .16 * np.sin(a)], 1)]); f = [(b, b + 1, b + 10, b + 9) for b in range(8)] + [(b + 1, b, b + 18, b + 19) for b in range(8)]; V.append(v + R.normal(0, .015, 3)); F_.append(np.array(f) + k); C.append(np.tile(np.array((.42, .15, .065)) * R.uniform(.7, 1.25), (27, 1))); k += 27
    obj('tiles', np.concatenate(V), np.concatenate(F_), mat('tile', tilem), np.concatenate(C), parent=par); v = np.array([(-w / 2, y0, z0), (w / 2, y0, z0), (w / 2, y1, z1), (-w / 2, y1, z1), (-w / 2, y0, z0 - .2), (w / 2, y0, z0 - .2)], float); obj('flat', v, np.array([[0, 1, 2, 3], [4, 5, 1, 0]]), mat('tile', tilem), np.tile((.36, .13, .06), (6, 1)), parent=par)
def facade(par, w=26, h=20, arches=((0, 2.4, 9.5),), wins=(), c=CREAM, dado=(5.0, POMP), seed=0, res=.13, shut=(.06, .16, .17), roof=1, depth=1.6, inside=0):
    """A plastered house front with arched openings. Faces -y at y=0"""
    def go():
        f = P.Field([-w / 2, -.5, -.1], [w / 2, depth + .2, h], res); X, Y, Z = f.x, f.y, f.z; f.add(box(f, (0, depth / 2, h / 2), (w, depth / 2, h), .05), .02, c)
        for x, a, H in arches: op = np.where(Z > H - a, np.hypot(X - x, Z - H + a) - a, np.abs(X - x) - a); f.cut(np.broadcast_to(op, f.d.shape).astype(np.float32), .06); rim = np.maximum(np.maximum(np.abs(op + .0) - .55, Y - .1), -(Y + .20)); f.add(np.broadcast_to(np.maximum(rim, -op - .02), f.d.shape).astype(np.float32), .05, (.54, .45, .32))
        for x, z, a, b in wins: f.cut(np.broadcast_to(np.maximum(np.abs(X - x) - a, np.abs(Z - z) - b), f.d.shape).astype(np.float32), .05)
        g = f.mesh(); v, q, k = g; n = noise3(v, .7, seed); low = (v[:, 2] < dado[0] + .05 * n) & (np.abs(k - np.array(c)).max(1) < .02); k[low] = dado[1]; ln = np.abs(v[:, 2] - dado[0] - .3) < .11; k[ln & ~low] = tuple(np.array(OCH) * .8); o_ = np.clip((noise3(v, .55, seed + 3) + .5 * noise3(v, 2.1, seed) + .22 * noise3(v, 6, 1) - .86) / .06, 0, 1)[:, None]; br = np.where(((v[:, 2] * 2.6) % 1 < .16)[:, None], (.34, .28, .20), (.36, .13, .06)); k = k * (1 - o_) + br * o_; v = v + (.05 * n)[:, None] * (0, 1, 0); return v, q, k
    v, q, k = geo(('fac', w, h, arches, wins, c, dado, seed, res), go); obj('facade', v, q, mat('stucco', stucco), k, parent=par); D = mat('dark', darkm); bv, bf = block((w - .4, .3, h + 2), 1, 3, 0, 0)
    if not inside: obj('in', bv + (0, depth + 1.9, h / 2 - 1.2), bf, D, parent=par)
    S = mat('shut%s' % (shut,), lambda: wood_mat('shut', shut, .8, (8, 8, .8)))
    for x, z, a, b in wins:
        for s_ in (-1, 1):
            for j in range(3): beam(par, (x + s_ * (a * 1.5 + (j - 1) * a * .62), -.16, z - b), (x + s_ * (a * 1.5 + (j - 1) * a * .62), -.16, z + b), a * .60, .14, S, j, 8)
            for zz in (-.6, .6): beam(par, (x + s_ * (a * .62), -.27, z + zz * b), (x + s_ * (a * 2.4), -.27, z + zz * b), .20, .10, S, 4, 6)
        beam(par, (x - a - .25, -.15, z - b - .15), (x + a + .25, -.15, z - b - .15), .30, .6, mat('trav', travm), 2, 8)
    beam(par, (-w / 2, -.15, h * .56), (w / 2, -.15, h * .56), .55, .8, mat('trav', travm), 5, 30)
    if roof: eaves(par, w + 1, -2.0, 4.5, h + .1, h + 2.6, seed)
def basalt(par, x0, x1, y0, y1, seed=0, s=2.3):
    """Big polygonal paving stones with worn, rounded tops"""
    def cm(): m = Mat('basalt', rough=.55, attr=True); m.mul(m.ramp(m.noise(.8, 5, .7), [(.34, (.66, .60, .54)), (.62, (1.12, 1.1, 1.06))])); m.bump(m.noise(2.4, 5, .7), .5, .05); m.bump(m.noise(16, 4), .3, .012); return m.m
    from scipy.spatial import Voronoi
    R = np.random.RandomState(seed); P_ = np.array([(x + (j % 2) * s / 2 + R.normal(0, .24), y + R.normal(0, .24)) for j, y in enumerate(np.arange(y0 - 2 * s, y1 + 2 * s, s * .86)) for x in np.arange(x0 - 2 * s, x1 + 2 * s, s)]); vo = Voronoi(P_); V, F_, C, k = [], [], [], 0; N = 36; th = np.linspace(0, 2 * np.pi, N, endpoint=False); D = np.stack([np.cos(th), np.sin(th)], 1); rs = np.array([1, .97, .90, .75, .4, .004]); hz = np.array([-.42, -.10, .0, .05, .075, .08])
    for i, p in enumerate(P_):
        if not (x0 < p[0] < x1 and y0 < p[1] < y1): continue
        g = vo.regions[vo.point_region[i]]
        if -1 in g or not g: continue
        q = vo.vertices[g] - p; e = np.roll(q, -1, 0) - q; nn = np.stack([e[:, 1], -e[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1)[:, None]; dd = (q * nn).sum(1); nn = np.where(dd[:, None] < 0, -nn, nn); dd = np.abs(dd) - .075; a = nn @ D.T; rr = np.where(a > 1e-3, dd[:, None] / np.maximum(a, 1e-3), 9).min(0); rr = -np.log(np.exp(-rr[None] * 6 + 0).sum(0)) / 6; ring = [np.c_[p + D * (rr * r_)[:, None], np.full(N, h_)] for r_, h_ in zip(rs, hz)]; v = np.concatenate(ring); v[:, 2] += R.uniform(-.04, .04); f = [(j * N + b, j * N + (b + 1) % N, (j + 1) * N + (b + 1) % N, (j + 1) * N + b) for j in range(5) for b in range(N)]; V.append(v); F_.append(np.array(f) + k); C.append(np.tile(np.array((.16, .145, .13)) * R.uniform(.72, 1.35), (len(v), 1))); k += len(v)
    obj('basalt', np.concatenate(V), np.concatenate(F_)[:, :4], mat('basalt', cm), np.concatenate(C), parent=par); v, f = block((x1 - x0 + 4, y1 - y0 + 4, .3), 1, 12, .01, .04); obj('earth', v + ((x0 + x1) / 2, (y0 + y1) / 2, -.34), f, mat('soil', soilm), parent=par)
def column(par, x, y, h=16, r=1.0, base=0):
    T = mat('marblec', lambda: marble('marblec')); n = 96; a = np.linspace(0, 2 * np.pi, n, endpoint=False); fl = 1 - .055 * np.abs(np.sin(a * 10)) ** .7; z = np.linspace(0, 1, 26); R_ = r * (1 - .14 * z ** 1.5); V = np.stack([np.outer(R_, np.cos(a) * fl), np.outer(R_, np.sin(a) * fl), np.repeat(z[:, None] * h, n, 1)], -1).reshape(-1, 3); i = np.arange(26 * n).reshape(26, n); j = np.roll(i, -1, 1); g = empty(par, (x, y, base)); C = np.array(MARB) * (1.02, .97, .88); obj('col', V, np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4), T, np.tile(C, (len(V), 1)), parent=g)
    for prof in ([(r * 1.45, -.9), (r * 1.45, -.5), (r * 1.30, -.42), (r * 1.36, -.25), (r * 1.12, -.05), (r * 1.02, .08)], [(r * .88, h - .1), (r * 1.0, h + .1), (r * 1.25, h + .5), (r * 1.55, h + .7), (r * 1.55, h + 1.2), (.01, h + 1.2)]): v, f = lathe(prof, 48); obj('cap', v, f, T, np.tile(C, (len(v), 1)), parent=g)
def temple(par, w=22, h=15, n=6):
    T = mat('marblec', lambda: marble('marblec')); C = np.array(MARB) * (1.02, .97, .88)
    for i in range(5): v, f = block((w + 4 - i * .8, 3 + 9 - i * .8, .9), i, 10, .05, .02); obj('st', v + (0, 4, .4 + i * .8), f, T, np.tile(C, (len(v), 1)), parent=par)
    for i in range(n): column(par, -w / 2 + 1.2 + i * (w - 2.4) / (n - 1), 0, h, 1.0, 5.1)
    v, f = block((w + 1.4, 3, 2.0), 7, 14, .08, .02); obj('ent', v + (0, .6, h + 7.4), f, T, np.tile(C, (len(v), 1)), parent=par); H = h + 8.4; q = w / 2 + 1.1
    for s_ in (-1, 1): beam(par, (s_ * q, 0, H), (0, 0, H + 4.6), 1.0, 3.0, mat('trav', travm), 4, 14)
    v, f = block((1.5, 3.0, 1.3), 5, 8, .12, .02); obj('apex', v + (0, 0, H + 4.45), f, mat('trav', travm), parent=par)
    v = np.array([(-q, .4, H), (q, .4, H), (0, .4, H + 4.4)], float); obj('tymp', v, np.array([[0, 1, 2]]), T, np.tile(C * .85, (3, 1)), parent=par); v, f = block((w - 3, .5, h + 2), 3, 14, .05, .04); obj('cella', v + (0, 4.5, 5 + h / 2), f, mat('dark2', lambda: Mat('dark2', (.12, .09, .065), rough=.9).m), parent=par)
def amphora(par, h=1, broken=0, seed=0):
    def go():
        f = P.Field([-1.25, -1.25, -.1], [1.25, 1.25, 5.2], .045); X, Y, Z = f.x, f.y, f.z; r = np.interp(Z.ravel(), [0, .25, .8, 2.0, 3.0, 3.5, 3.8, 4.7, 4.85, 5.0], [.16, .20, .62, 1.0, .98, .66, .34, .30, .42, .42])[None, None]; q = np.hypot(X, Y); d = np.maximum((q - r) * .8, np.abs(Z - 2.5) - 2.5); f.d = d.astype(np.float32); f.c = np.broadcast_to(np.float32((.46, .24, .12)), f.d.shape + (3,)).copy(); f.has = True
        for s_ in (-1, 1): f.add(f.path([(s_ * .32, 0, 4.65), (s_ * .72, 0, 4.6), (s_ * .84, 0, 4.1), (s_ * .78, 0, 3.4)], [.09, .10, .10, .10]), .06)
        f.cut(np.maximum(q - np.maximum(r - .13, .02), .35 - Z).astype(np.float32), .02, (.20, .09, .045))
        if broken: a = np.arctan2(X, -Y); f.cut((3.05 + .28 * np.sign(np.sin(a * 3.5 + seed)) * np.abs(np.sin(a * 3.5 + seed)) ** .5 + .16 * np.sin(a * 8 + 1) - Z).astype(np.float32) * -1 * -1 * -1, .02, (.42, .20, .10))
        f.d = (f.d + .010 * np.sin(Z * 26)).astype(np.float32); return f.mesh()
    v, f, c = geo(('amph', broken, seed), go); return obj('amphora', v, f, mat('body2', terram), c, parent=par)
def fishm(): m = Mat('fish', rough=.25, attr=True, metal=.25); m.b.inputs['Coat Weight'].default_value = .5; m.bump(m.noise(20, 2, .5, kind='ShaderNodeTexVoronoi', stretch=(1, 1, 1)), .4, .01); return m.m
def fish(par, bend=0, seed=0):
    """Lies along x, about 2 long, belly down"""
    def go():
        f = P.Field([-1.3, -.42, -.55], [1.35, .42, .55], .022); X, Y, Z = f.x, f.y, f.z; b = .16 * bend * X ** 2; hz = np.interp(X.ravel(), [-1.05, -.85, -.35, .25, .8, .98], [.03, .18, .31, .29, .10, .07])[:, None, None]; f.d = ((np.sqrt((Y / (hz * .55)) ** 2 + ((Z - b) / hz) ** 2) - 1) * hz * .6).astype(np.float32); f.d = np.maximum(f.d, np.abs(X) - 1.04).astype(np.float32); f.c = np.broadcast_to(np.float32((.42, .47, .50)), f.d.shape + (3,)).copy(); f.has = True
        zb = b; tail = np.maximum(np.abs(Y) - .03, np.maximum(np.maximum(.86 - X, X - 1.30), np.abs(Z - zb) - (X - .78) * .72)); f.add(np.maximum(tail, .13 - np.abs(Z - zb) - (1.24 - X) * 1.1).astype(np.float32), .04, (.26, .30, .33)); f.add(np.maximum(np.abs(Y) - .025, np.maximum(np.abs(X + .05) - .38, Z - zb - .46 + .12 * (X + .4))).astype(np.float32) + 9 * (Z < zb), .03, (.24, .28, .31)); f.tint(-(Z - zb - .10), (.07, .13, .19), .2, .85); f.tint((Z - zb + .10), (.66, .66, .62), .16, .8)
        for s_ in (-1, 1): f.add(f.ell((-.80, s_ * .115, .055 + .16 * bend * .64), (.062, .035, .062)), .01, (.62, .55, .25)); f.tint(f.ell((-.80, s_ * .15, .055 + .16 * bend * .64), (.032, .03, .032)), (.003, .003, .003), .01)
        return f.mesh()
    v, f, c = geo(('fish', bend), go); return obj('fish', v, f, mat('fish', fishm), c, parent=par)
# ---------------------------------------------------------------- the octopus
OCT = (.44, .13, .065)
def octom():
    m = Mat('octo', rough=.30, attr=True, sss=.18); m.b.inputs['Coat Weight'].default_value = .45; m.b.inputs['Coat Roughness'].default_value = .15; m.mul(m.ramp(m.noise(1.6, 5, .7), [(.32, (.50, .42, .42)), (.50, (.95, .92, .90)), (.66, (1.45, 1.35, 1.15))])); m.bump(m.noise(5, 3, .5, kind='ShaderNodeTexVoronoi'), .30, .05); m.bump(m.noise(18, 4, .7), .4, .02); return m.m
def octobody():
    f = P.Field([-1.5, -1.6, -1.2], [1.5, 2.6, 2.9], .035); E = f.ell; f.add(E((0, 1.0, 1.45), (.98, 1.15, 1.05)), .1, OCT); f.add(E((0, .1, .55), (.78, .74, .62)), .45); f.add(E((0, -.05, -.1), (1.05, .95, .55)), .35)
    for s_ in (-1, 1): f.add(E((s_ * .58, -.30, .92), (.36, .36, .34)), .16); f.cut(E((s_ * .70, -.66, .95), (.20, .16, .11)), .05); f.add(f.path([(s_ * .42, -.62, 1.10), (s_ * .70, -.66, 1.17), (s_ * .95, -.42, 1.10)], [.05, .075, .05]), .06)
    f.d = (f.d + .02 * noise3(np.stack([a.ravel() for a in np.broadcast_arrays(f.x, f.y, f.z)], 1), 3.1, 2).reshape(f.d.shape)).astype(np.float32); return f.mesh()
def octarm(par, pts, r0=.42, suck=1, under=(0, 0, -1), nm='arm'):
    """One arm through the points; two rows of suckers on the side of `under`"""
    from scipy.interpolate import CubicSpline
    pts = np.array(pts, float); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; cs = CubicSpline(s_ / s_[-1], pts); q = np.linspace(0, 1, 90); C = cs(q); r = r0 * (1 - q) ** .85 + .035; v, f = tubes(C[None], r[None], 18); M_ = mat('octo', octom); T = unit(np.gradient(C, axis=0)); und = np.array(under, float); und = np.broadcast_to(und, C.shape) if und.ndim == 1 else und; N = unit(und - T * (und * T).sum(1, keepdims=True)); col = np.tile(np.array(OCT), (len(v), 1)); d = ((v - np.repeat(C, 18, 0)) * np.repeat(N, 18, 0)).sum(1) / np.repeat(r, 18); w = np.clip((d - .2) / .5, 0, 1)[:, None]; col = col * (1 - w) + np.array((.70, .46, .36)) * w; obj(nm, v, f, M_, col, parent=par)
    if suck:
        L = s_[-1]; k = 0; at_ = []; x = .02
        while x < .97: rr = np.interp(x, q, r); at_.append((x, rr, k % 2)); x += rr * .62 / L + .002; k += 1
        bv, bf = lathe([(1.0, -.25), (1.05, .10), (.90, .30), (.62, .22), (.45, -.05), (.001, -.12)], 14); bv = np.array(bv); V, F_ = [], []
        for i, (x, rr, sd) in enumerate(at_): c = cs(x); j = int(x * 89); n = N[j]; b = np.cross(T[j], n); p = c + n * rr * .86 + b * rr * (.36 if sd else -.36); nn = unit(p - c); a = unit(np.cross(nn, T[j])); e = np.cross(nn, a); V.append(p + (bv[:, :1] * a + bv[:, 1:2] * e + bv[:, 2:] * nn) * rr * .33); F_.append(bf + i * len(bv))
        obj('suck', np.concatenate(V), np.concatenate(F_), mat('suck', lambda: suckm()), parent=par)
def suckm(): m = Mat('suckm', (.72, .50, .40), rough=.3, sss=.2); m.b.inputs['Coat Weight'].default_value = .4; return m.m
def octohead(par, gaze=(0, 0), breathe=0):
    v, f, c = geo('octo', octobody); w = np.clip((v[:, 2] - .8) / 1.2, 0, 1)[:, None] * np.clip((v[:, 1] - .2) / .8, 0, 1)[:, None]; v = v + (v - np.array((0, 1.0, 1.45))) * w * .07 * breathe; obj('octobody', v, f, mat('octo', octom), c, parent=par)
    for s_ in (-1, 1):
        a, b = ico(1, 5); a = unit(a); an = np.degrees(np.arccos(np.clip(-a[:, 1], -1, 1))); col = np.tile(np.array((.62, .42, .10)), (len(a), 1)) * (.7 + .5 * np.abs(np.sin(np.arctan2(a[:, 2], a[:, 0]) * 12)))[:, None]; pu = (np.abs(a[:, 0]) < .56) & (np.abs(a[:, 2]) < .13 + .03 * np.cos(a[:, 0] * 5)) & (a[:, 1] < 0); col[pu] = .003; col[an > 58] = (.05, .02, .012)
        def em(): m = Mat('oeye', rough=.08, attr=True); m.b.inputs['Coat Weight'].default_value = 1; return m.m
        o = obj('eye', a * .235, b, mat('oeye', em), col, parent=par); o.location = (s_ * .66, -.49, .95); o.rotation_euler = (math.radians(gaze[1]), 0, math.radians(gaze[0] + s_ * 16))
# ---------------------------------------------------------------- the wall painting
def fresco_img(W=420, H=640):
    """Fortuna: crown, long dress, a ship's rudder in one hand, the horn of plenty in the other"""
    from PIL import Image, ImageDraw, ImageFilter
    S = 3; im = Image.new('RGB', (W * S, H * S), (226, 205, 160)); d = ImageDraw.Draw(im); 
    from scipy.interpolate import splprep, splev
    def sp(p, close=1, n=200): p = np.array(p, float) * S; p = np.r_[p, p[:1]] if close else p; t, _ = splprep(p.T, s=0, per=close, k=min(3, len(p) - 1)); return [tuple(q) for q in np.stack(splev(np.linspace(0, 1, n), t), 1)]
    def fill(p, c): d.polygon(sp(p), fill=c)
    def line(p, c, w): q = sp(p, 0); d.line(q, fill=c, width=int(w * S), joint='curve'); [d.ellipse((a - w * S / 2, b - w * S / 2, a + w * S / 2, b + w * S / 2), fill=c) for a, b in q[::3]]
    d.rectangle((0, 0, W * S, H * S), fill=(233, 214, 172))
    for k, c, w in ((10, (128, 28, 20), 12), (26, (196, 140, 50), 4)): d.rectangle((k * S, k * S, (W - k) * S, (H - k) * S), outline=c, width=w * S)
    d.rectangle((32 * S, 560 * S, (W - 32) * S, 608 * S), fill=(150, 140, 84)); line([(34, 562), (140, 556), (260, 563), (386, 558)], (104, 104, 60), 5)
    R = np.random.RandomState(2)   # garlands
    for x0, x1 in ((34, 210), (210, 386)):
        for q in np.linspace(0, 1, 46): x = x0 + (x1 - x0) * q; y = 46 + 46 * 4 * q * (1 - q); a, b = R.uniform(-9, 9, 2); d.ellipse(((x + a - 8) * S, (y + b - 4) * S, (x + a + 8) * S, (y + b + 4) * S), fill=[(70, 100, 52), (96, 126, 62), (52, 80, 46)][R.randint(3)])
        for q in (.2, .4, .6, .8): x = x0 + (x1 - x0) * q; y = 48 + 46 * 4 * q * (1 - q); d.ellipse(((x - 7) * S, (y - 7) * S, (x + 7) * S, (y + 7) * S), fill=(178, 44, 32))
    # rudder (her right hand, on our left)
    line([(112, 250), (120, 380), (128, 520)], (92, 56, 28), 9); fill([(112, 430), (150, 440), (166, 510), (158, 566), (112, 566), (98, 500)], (134, 84, 42)); line([(118, 440), (130, 500), (134, 560)], (92, 56, 28), 3); line([(140, 446), (150, 500), (148, 560)], (92, 56, 28), 3)
    # globe at her feet
    d.ellipse((286 * S, 512 * S, 344 * S, 570 * S), fill=(88, 124, 140)); d.arc((286 * S, 512 * S, 344 * S, 570 * S), 200, 320, fill=(190, 212, 214), width=4 * S); line([(287, 546), (315, 536), (343, 538)], (212, 178, 86), 3)
    # dress and mantle
    fill([(176, 232), (210, 222), (246, 232), (262, 300), (268, 400), (276, 556), (214, 570), (156, 558), (164, 420), (162, 310)], (74, 126, 134))
    for x0, x1 in ((180, 172), (196, 190), (212, 212), (228, 234), (244, 256)): line([(x0, 330), ((x0 + x1) / 2 + 3, 430), (x1, 556)], (44, 86, 98), 4)
    for x0, x1 in ((188, 181), (220, 224), (236, 246)): line([(x0, 340), ((x0 + x1) / 2 + 3, 440), (x1, 552)], (128, 172, 172), 3)
    fill([(250, 236), (262, 262), (246, 330), (204, 388), (160, 420), (156, 372), (196, 330), (226, 280)], (198, 148, 52)); fill([(158, 372), (170, 420), (166, 486), (146, 500), (140, 430)], (184, 132, 44))
    for k in (0, 12, 24): line([(250 - k * .4, 256 + k), (222, 318 + k), (166, 382 + k)], (140, 92, 26), 3)
    line([(176, 292), (210, 298), (250, 290)], (150, 40, 28), 7)
    SK, SH = (226, 172, 126), (178, 116, 78)
    fill([(192, 196), (228, 196), (240, 236), (210, 252), (182, 238)], SK); line([(198, 214), (212, 222), (226, 212)], SH, 2.5)
    line([(182, 244), (150, 286), (118, 300)], SH, 23); line([(182, 243), (150, 284), (117, 298)], SK, 18); d.ellipse((104 * S, 286 * S, 130 * S, 314 * S), fill=SK)
    # horn of plenty
    fill([(262, 356), (252, 330), (268, 290), (286, 236), (274, 206), (336, 200), (334, 246), (312, 306), (288, 348)], (206, 164, 78)); line([(276, 212), (304, 220), (336, 206)], (142, 98, 36), 7); line([(272, 300), (290, 306), (312, 300)], (142, 98, 36), 3); line([(284, 256), (306, 262), (330, 252)], (142, 98, 36), 3)
    for x, y, r, c in ((284, 196, 14, (172, 40, 34)), (308, 186, 16, (206, 160, 44)), (330, 194, 13, (92, 128, 58)), (296, 176, 12, (112, 56, 110)), (318, 172, 12, (176, 44, 34)), (306, 162, 9, (112, 56, 110)), (278, 182, 9, (92, 128, 58))): d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=c); d.ellipse(((x - r * .5) * S, (y - r * .6) * S, (x) * S, (y - r * .1) * S), fill=tuple(min(255, int(a * 1.35 + 30)) for a in c))
    line([(244, 246), (280, 300), (274, 320)], SH, 23); line([(243, 245), (279, 298), (272, 318)], SK, 18); d.ellipse((258 * S, 306 * S, 288 * S, 334 * S), fill=SK)
    # head
    fill([(170, 160), (178, 116), (210, 98), (242, 116), (250, 160), (238, 196), (182, 196)], (92, 48, 22)); fill([(194, 176), (226, 176), (229, 200), (240, 222), (210, 236), (180, 222), (191, 200)], SK); fill([(196, 186), (224, 186), (216, 202), (204, 202)], (196, 134, 92)); line([(196, 214), (210, 221), (224, 214)], (198, 148, 52), 2.5); fill([(186, 152), (190, 128), (210, 120), (230, 128), (234, 152), (228, 180), (210, 194), (192, 180)], SK); fill([(222, 126), (234, 146), (228, 180), (214, 192), (224, 164)], (204, 146, 100))
    line([(184, 146), (194, 124), (210, 116)], (120, 66, 30), 7); line([(236, 146), (226, 124), (210, 116)], (76, 38, 18), 7); fill([(184, 104), (188, 76), (232, 76), (236, 104), (210, 110)], (214, 172, 66)); 
    for x in (194, 204, 216, 226): line([(x, 80), (x, 92), (x, 104)], (150, 104, 34), 3)
    for x in (200, 221): line([(x - 7, 143), (x, 139), (x + 7, 143)], (78, 40, 20), 3); d.ellipse(((x - 6) * S, 146 * S, (x + 6) * S, 154 * S), fill=(248, 238, 220)); d.ellipse(((x - 3) * S, 146.5 * S, (x + 3) * S, 153.5 * S), fill=(44, 26, 16)); line([(x - 7, 149), (x, 145), (x + 7, 149)], (58, 30, 16), 2)
    line([(211, 148), (208, 164), (213, 166)], SH, 3); line([(203, 176), (210, 179), (218, 175)], (166, 52, 40), 4)
    im = im.filter(ImageFilter.GaussianBlur(S * .5)).resize((W, H), Image.LANCZOS); return np.asarray(im, float)[::-1] / 255
def fresco(par, w=6.3):
    def go():
        a = fresco_img(); H, W = a.shape[:2]; h = w * H / W; x, z = np.meshgrid(np.linspace(-w / 2, w / 2, W), np.linspace(0, h, H)); p = np.stack([x.ravel(), 0 * x.ravel(), z.ravel()], 1); c = (a.reshape(-1, 3) ** 2.2) * .80; n = noise3(p, 1.3, 3) + .5 * noise3(p, 4.1, 5) + .3 * noise3(p, 11, 6); fade = np.clip((n - .72) / .10, 0, 1)[:, None] * .75; c = c * (1 - fade) + np.array((.54, .44, .31)) * fade; cr = np.abs(noise3(p + (.4 * noise3(p, 2.2, 1))[:, None], .55, 9)); c *= (1 - .6 * np.exp(-(cr / .012) ** 2))[:, None]; p[:, 1] = -.03 * noise3(p, 1.1, 1) + .02 * fade[:, 0]; i = np.arange(H * W).reshape(H, W); return p, np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4), c
    v, f, c = geo(('fresco', w), go); return obj('fresco', v, f, mat('stucco', stucco), c, parent=par)
