"""Tiny worlds: slabs of land cut out like cake, with real grass blades, leaves, animals, and relief maps from measured heights."""
import os
from town import *; from stone import *; from film import *
SAND = np.array((.52, .30, .125)); GRASS = np.array((.115, .20, .032)); EARTH = [(.0, (.20, .105, .050)), (.25, (.30, .155, .070)), (.45, (.17, .085, .042)), (.7, (.25, .150, .085)), (1.0, (.115, .068, .042))]
def studio(r, c=(.40, .64, .80), k=.50, sun=4.4, at=(-9, -13, 20), warm=(1, .88, .72)):
    """Even studio sky, a warm key light, and a paper backdrop"""
    w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (*c, 1); w[1].default_value = k; bpy.context.scene.view_settings.exposure = 1.0; bpy.context.scene.view_settings.look = 'AgX - Punchy'; light('SUN', at, (0, 0, 0), sun, warm, .06).parent = r
def back(r, c0=(.17, .56, .84), c1=(.010, .13, .50), z0=-12, z1=22, y=26, e=.9):
    m = Mat('back', (0, 0, 0), rough=1); g = m.n.new('ShaderNodeMapRange'); x = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(m.tc.outputs['Object'], x.inputs[0]); m.l.new(x.outputs[2], g.inputs[0]); g.inputs[1].default_value = z0; g.inputs[2].default_value = z1; m.l.new(m.ramp(g.outputs[0], [(0, c0), (1, c1)]), m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = e; m.b.inputs['Specular IOR Level'].default_value = 0; o = obj('back', np.array([(-90, y, -260), (90, y, -260), (90, y, 90), (-90, y, 90)], float), np.array([[0, 1, 2, 3]]), m.m, parent=r); o.visible_diffuse = o.visible_glossy = o.visible_shadow = False; return o
def smooth(a, b, x): q = np.clip((x - a) / (b - a), 0, 1); return q * q * (3 - 2 * q)
def landm(): m = Mat('land', rough=.95, attr=True); m.mul(m.ramp(m.noise(2.2, 5, .7), [(.32, (.72, .68, .64)), (.64, (1.14, 1.12, 1.08))])); m.bump(m.noise(7, 5, .7), .5, .05); m.bump(m.noise(55, 3, .7), .5, .010); return m.m
def earthm():
    m = Mat('earth', rough=.95, attr=True); m.mul(m.ramp(m.noise(3, 5, .7), [(.32, (.62, .58, .55)), (.66, (1.2, 1.15, 1.1))])); m.bump(m.noise(3, 5, .7), .8, .10); m.bump(m.noise(22, 4, .7), .7, .03); return m.m
def slab(par, H, C, S=8, D=2.6, n=240, seed=1, stones=70):
    """Top from the height function H(x, y) and colour C(x, y, z); sides show the layers of the ground"""
    q = np.linspace(-S, S, n); X, Y = np.meshgrid(q, q, indexing='ij'); Z = H(X, Y); i = np.arange(n * n).reshape(n, n); V = np.stack([X, Y, Z], 2).reshape(-1, 3); obj('top', V, np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), mat('land', landm), C(X, Y, Z).reshape(-1, 3), parent=par)
    edge = np.concatenate([V[i[:, 0]], V[i[-1, 1:]], V[i[::-1, -1][1:]], V[i[0, ::-1][1:]]]); m, k = len(edge), 46; t = np.linspace(0, 1, k); P_ = np.repeat(edge[:, None], k, 1); bot = -D; P_[..., 2] = edge[:, None, 2] * (1 - t) + bot * t; nr = np.where(np.abs(edge[:, :1]) >= S - 1e-6, np.sign(edge[:, :1]), 0), np.where(np.abs(edge[:, 1:2]) >= S - 1e-6, np.sign(edge[:, 1:2]), 0); p = P_.reshape(-1, 3); b = (.12 * noise3(p, .9, seed) + .06 * noise3(p, 3, seed + 1)).reshape(m, k) * np.clip(t * 12, 0, 1); P_[..., 0] += nr[0] * b; P_[..., 1] += nr[1] * b
    dp = np.clip((edge[:, None, 2] - P_[..., 2]) / (D + .3) + .035 * noise3(p, .7, seed + 5).reshape(m, k), 0, 1); col = np.stack([np.interp(dp, [e[0] for e in EARTH], [e[1][j] for e in EARTH]) for j in range(3)], 2); tc = C(edge[:, 0], edge[:, 1], edge[:, 2]); g = smooth(.075, .03, dp)[..., None]; col = col * (1 - g) + tc[:, None] * g; j = np.arange(m * k).reshape(m, k); obj('side', P_.reshape(-1, 3), np.stack([j[:-1, :-1], j[:-1, 1:], j[1:, 1:], j[1:, :-1]], -1).reshape(-1, 4), mat('earthm', earthm), col.reshape(-1, 3), parent=par)
    v, f = block((2 * S - .1, 2 * S - .1, .3), 3, 12, .03, .06); obj('bot', v + (0, 0, -D + .05), f, mat('earthm', earthm), np.tile(EARTH[-1][1], (len(v), 1)), parent=par); R = np.random.RandomState(seed); VV, FF, CC = [], [], []; b, f = ico(1, 3)
    for s in range(stones): a = R.randint(4); u = R.uniform(-S + .3, S - .3); z = -R.uniform(.7, D - .2); p = [(u, -S), (S, u), (u, S), (-S, u)][a]; r_ = R.uniform(.05, .20); v = b * r_ * R.uniform(.7, 1.2, 3) * (1 + .15 * noise3(b, 2, s))[:, None]; VV.append(v + (p[0], p[1], z)); FF.append(f + s * len(b)); CC.append(np.tile(np.array((.42, .36, .29)) * R.uniform(.5, 1.2), (len(b), 1)))
    obj('stones', np.concatenate(VV), np.concatenate(FF), mat('earthm', earthm), np.concatenate(CC), parent=par)
def leafm(name='leaf', rough=.6): m = Mat(name, rough=rough, attr=True); m.b.inputs['Subsurface Weight'].default_value = .0; m.b.inputs['Sheen Weight'].default_value = .2; return m.m
def grass(par, H, dens, n=42000, S=7.9, L=.42, seed=3, wind=0, c0=(.075, .15, .020), c1=(.26, .36, .060), w=.017):
    """Blades of grass; dens(x, y) in 0..1 = how far each one has grown"""
    R = np.random.RandomState(seed); x, y = R.uniform(-S, S, (2, n)); u = R.rand(n); g = dens(x, y) ; h = np.clip((g - u * .55) / .45, 0, 1); k = h > .02; x, y, h = x[k], y[k], h[k]; m = len(x)
    if m == 0: return
    r = np.random.RandomState(seed + 1); rr = r.rand(n)[k], r.rand(n)[k], r.rand(n)[k]; a = rr[0] * 6.283; l = L * (.45 + .9 * rr[1]) * h; q = np.linspace(0, 1, 5)[None]; ln = (.35 + .7 * rr[2])[:, None]; d = np.stack([np.cos(a), np.sin(a)], 1); sw = .22 * np.sin(wind * 2.6 + x * .9 + y * .5) + .10 * np.sin(wind * 5.1 + x * 2.3); C = np.stack([x[:, None] + (d[:, :1] * ln * q ** 2 + (.15 + sw)[:, None] * q ** 2) * l[:, None], y[:, None] + d[:, 1:] * ln * q ** 2 * l[:, None], (H(x, y) - .02)[:, None] + l[:, None] * q * (1 - .18 * q)], 2); s = np.stack([-d[:, 1], d[:, 0], 0 * a], 1)[:, None] * (w * (1 - q ** 1.6) + .0015)[..., None] * (.8 + .6 * rr[1])[:, None, None]
    V = np.concatenate([C - s, C + s], 1).reshape(-1, 3); b = np.arange(m)[:, None] * 10; F_ = np.concatenate([np.stack([b[:, 0] + i, b[:, 0] + i + 1, b[:, 0] + i + 6, b[:, 0] + i + 5], 1) for i in range(4)]); t = np.concatenate([q, q], 1)[..., None]; tn = (.7 + .5 * rr[2])[:, None, None]; col = (np.array(c0) * (1 - t) + np.array(c1) * t) * tn; dry = (rr[0] > .93)[:, None, None]; col = np.where(dry, col * (1.9, 1.35, 1.0), col); obj('grass', V, F_, mat('blade', lambda: leafm('blade')), col.reshape(-1, 3), parent=par)
def leaves(p, d, L, W, seed, c0, c1, droop=.2):
    """Little folded leaves at points p, pointing along d"""
    n = len(p); R = np.random.RandomState(seed); d = unit(d + R.normal(0, .45, (n, 3))); s = unit(np.cross(d, R.normal(0, 1, (n, 3)))); u = np.cross(s, d); l = L * R.uniform(.6, 1.25, n)[:, None]; w = W * R.uniform(.7, 1.2, n)[:, None]; mid = p + d * l * .5; V = np.stack([p, mid + s * w + u * w * .35, p + d * l - (0, 0, 1) * l * droop, mid - s * w + u * w * .35, mid], 1).reshape(-1, 3); b = np.arange(n) * 5; F_ = np.concatenate([np.stack(q, 1) for q in ((b, b + 1, b + 4), (b + 1, b + 2, b + 4), (b + 2, b + 3, b + 4), (b + 3, b, b + 4))]); t = R.rand(n)[:, None]; c = np.array(c0) * (1 - t) + np.array(c1) * t; return V, F_, np.repeat(c, 5, 0)
def barkm(): m = Mat('bark', (.20, .13, .08), rough=.95); m.mul(m.ramp(m.noise(4, 5, .7, stretch=(2.5, 2.5, .6)), [(.32, (.45, .4, .36)), (.64, (1.2, 1.15, 1.1))])); m.bump(m.noise(9, 5, .75, stretch=(2.5, 2.5, .5)), .9, .04); return m.m
def limb(pts, rs, n=9): pts = np.array(pts, float); t = np.linspace(0, 1, len(pts)); q = np.linspace(0, 1, 16); P_ = np.stack([np.interp(q, t, pts[:, j]) for j in range(3)], 1); P_ = np.array([P_[max(0, i - 1):i + 2].mean(0) for i in range(16)]); P_[0], P_[-1] = pts[0], pts[-1]; return tubes(P_[None], np.interp(q, t, rs)[None], n)
def join(L):
    V, F_, o = [], [], 0
    for v, f in L: V.append(v); F_.append(f + o); o += len(v)
    return np.concatenate(V), np.concatenate(F_)
def acacia_geo(seed, h=3.0):
    R = np.random.RandomState(seed); T = []; tips = []; top = np.array((R.normal(0, .15), R.normal(0, .15), h * .42)); T.append(limb([(0, 0, -.1), (top[0] * .4, top[1] * .4, h * .2), tuple(top)], [.17, .12, .10]))
    for i in range(6):
        a = i * 1.047 + R.uniform(-.3, .3); r1 = R.uniform(.55, 1.0) * h * .40; e = top + np.array((np.cos(a) * r1, np.sin(a) * r1, h * R.uniform(.38, .46))); mid = (top + e) / 2 + (np.cos(a) * .12, np.sin(a) * .12, -.04); T.append(limb([tuple(top), tuple(mid), tuple(e)], [.085, .06, .032], 7))
        for j in range(3): b = a + R.uniform(-.9, .9); e2 = e + np.array((np.cos(b) * .35, np.sin(b) * .35, .16)) * h / 3; T.append(limb([tuple((mid + e) / 2), tuple((e + e2) / 2), tuple(e2)], [.04, .028, .014], 5)); tips.append(e2)
        tips.append(e)
    tips = np.array(tips); n = 7000; k = R.randint(len(tips), size=n); o = R.normal(0, 1, (n, 3)) * (.27, .27, .065) * h / 3; p = tips[k] + o; p[:, 2] = np.maximum(p[:, 2], tips[k][:, 2] - .05) + .06; d = unit(o * (1, 1, 1.5) + (0, 0, .25)); return join(T), leaves(p, d, .13, .032, seed, (.050, .105, .016), (.17, .27, .045))
def acacia(par, seed=1, s=1, h=3.0):
    if s <= .02: return
    (a, b), (v, f, c) = geo(('acacia', seed, h), lambda: acacia_geo(seed, h)); g = empty(par); g.scale = (s,) * 3; obj('trunk', a, b, mat('bark', barkm), parent=g); obj('leaf', v, f, mat('leaf', leafm), c, parent=g); return g
def palm_geo(seed, h=3.4):
    R = np.random.RandomState(seed); b = R.uniform(-.5, .5, 2); q = np.linspace(0, 1, 60); P_ = np.stack([b[0] * q ** 1.6, b[1] * q ** 1.6, h * q - .1], 1); r = .125 - .04 * q + .02 * np.abs(np.sin(q * 48)); T = tubes(P_[None], r[None], 12); top = P_[-1]; L = []; S_ = []; n = 15
    for i in range(n):
        a = i * 2.4 + R.uniform(-.2, .2); up = R.uniform(.15, 1.0); ln = R.uniform(1.25, 1.65); s = np.linspace(0, 1, 34); rx = s * ln * (.9 - .15 * up); rz = up * .85 * s - (1.0 + .5 * up) * s ** 2 * .95; C = top + np.stack([np.cos(a) * rx, np.sin(a) * rx, rz], 1); S_.append(tubes(C[None], (.026 * (1 - .8 * s))[None], 5)); t = np.gradient(C, axis=0); t = unit(t); side = unit(np.cross(t, (0, 0, 1)))
        for sg in (-1, 1): m = s > .10; p = np.repeat(C[m], 2, 0) + np.tile([[0, 0, 0]], (m.sum() * 2, 1)) + np.repeat(t[m], 2, 0) * np.tile([0, .022], m.sum())[:, None]; ll = np.repeat(.42 * np.sin(np.pi * (s[m] * .86 + .12)) + .05, 2); d = np.repeat(side[m] * sg + t[m] * .75, 2, 0) + (0, 0, -.18); d = unit(d); e = p + d * ll[:, None] - (0, 0, 1) * (ll ** 2 * .55)[:, None]; w = np.repeat(t[m], 2, 0) * .017; mid = (p + e) / 2 + (0, 0, .015); L.append(np.stack([p, mid + w, e, mid - w], 1).reshape(-1, 3))
    V = np.concatenate(L); k = len(V) // 4; F_ = np.arange(k * 4).reshape(k, 4); u = np.repeat(R.rand(k)[:, None], 4, 0); c = np.array((.065, .125, .018)) * (1 - u) + np.array((.19, .28, .045)) * u; return T, join(S_), (V, F_, c)
def palm(par, seed=1, s=1, h=3.4):
    if s <= .02: return
    (a, b), (e, f), (v, q, c) = geo(('palm', seed, h), lambda: palm_geo(seed, h)); g = empty(par); g.scale = (s,) * 3; obj('trunk', a, b, mat('bark', barkm), parent=g); obj('stalk', e, f, mat('stalk', lambda: Mat('stalk', (.24, .27, .07), rough=.6).m), parent=g); obj('frond', v, q, mat('leaf', leafm), c, parent=g); return g
def jungle_geo(seed, h=3.6):
    R = np.random.RandomState(seed); T = [limb([(0, 0, -.1), (R.normal(0, .06), R.normal(0, .06), h * .35), (R.normal(0, .12), R.normal(0, .12), h * .72)], [.15, .10, .07])]; C = []
    for i in range(8): a = i * .785 + R.uniform(-.3, .3); r = R.uniform(.35, .75); e = np.array((np.cos(a) * r, np.sin(a) * r, h * R.uniform(.66, .92))); T.append(limb([(0, 0, h * .55), tuple(e * (.5, .5, .85)), tuple(e)], [.06, .04, .02], 5)); C.append((e, R.uniform(.38, .55)))
    C.append((np.array((0, 0, h * .98)), .52)); P_, D = [], []
    for e, r in C: d = unit(R.normal(0, 1, (900, 3)) + (0, 0, .35)); P_.append(e + d * r * R.uniform(.72, 1.02, 900)[:, None] * (1.1, 1.1, .8)); D.append(d + (0, 0, -.2))
    return join(T), leaves(np.concatenate(P_), np.concatenate(D), .19, .052, seed, (.9, .9, .9), (1.6, 1.5, 1.3), .3)
def jungle(par, seed=1, s=1, col=(.055, .135, .022), h=3.6):
    (a, b), (v, f, c) = geo(('jungle', seed, h), lambda: jungle_geo(seed, h)); g = empty(par); g.scale = (s,) * 3; obj('trunk', a, b, mat('bark', barkm), parent=g); return g, v, f, c * np.array(col)
def cotton(par, seed=1, s=1, c=(.78, .80, .83), fuzz=1):
    """A cloud of cotton wool"""
    def go():
        R = np.random.RandomState(seed); f = P.Field([-3.1, -1.7, -1.1], [3.1, 1.7, 1.7], .07); f.add(f.ell((0, 0, 0), (2.0, .95, .55)), .1, (.8, .8, .8))
        for i in range(13): x = R.uniform(-1.9, 1.9); r = R.uniform(.42, .85) * (1.15 - abs(x) / 3.6); f.add(f.ell((x, R.uniform(-.5, .5), R.uniform(0, .55) * (1.2 - abs(x) / 2.4)), (r, r * .95, r * .9)), .16)
        v, q, _ = f.mesh(); v = v + (.09 * noise3(v, 2.6, seed) + .05 * noise3(v, 6, seed))[:, None] * unit(v); return (v, q), pelt(v, q, lambda p: p[:, 2] > -9, 9000, .22, .0055, seed, (0, 0, 0))
    (v, f), (a, b) = geo(('cotton', seed), go); g = empty(par); g.scale = (s,) * 3; k = tuple(round(q, 2) for q in c); M_ = mat('cotton%s' % (k,), lambda: Mat('cotton', k, rough=1).m); 
    obj('cloud', v, f, M_, parent=g)
    if fuzz: obj('fuzz', a, b, M_, parent=g)
    return g
def rain(par, x0, x1, y0, y1, z0, z1, t, n=420, a=1, seed=5):
    if a <= .01: return
    R = np.random.RandomState(seed); n = int(n * a); x, y, p = R.uniform(x0, x1, n), R.uniform(y0, y1, n), R.rand(n); sp = 13 + 3 * R.rand(n); z = z1 - ((p * (z1 - z0) + t * sp) % (z1 - z0)); q = np.linspace(0, 1, 3)[None]; P_ = np.stack([np.repeat(x[:, None], 3, 1), np.repeat(y[:, None], 3, 1), z[:, None] + .42 * q], 2); v, f = tubes(P_, np.tile([[.010, .018, .003]], (n, 1)), 5); m = lambda: Mat('rain', (.55, .75, .92), rough=.1).m; o = obj('rain', v, f, mat('rain', m), parent=par); o.visible_shadow = False
def waterm(c=(.020, .135, .155), sc=1.3): m = Mat('water', c, rough=.07); m.b.inputs['Coat Weight'].default_value = .6; m.mul(m.ramp(m.noise(.5, 3), [(.3, (.75, .85, .9)), (.7, (1.25, 1.15, 1.1))])); m.bump(m.noise(sc, 3, .5), .22, .10); m.bump(m.noise(sc * 4, 2, .5), .12, .03); return m.m
# ---------------------------------------------------------------- animals
def hidem(name='hide', sc=1, wr=.6): m = Mat(name, rough=.8, attr=True); m.mul(m.ramp(m.noise(2.2 * sc, 5, .7), [(.32, (.62, .58, .56)), (.66, (1.18, 1.14, 1.1))])); m.bump(m.noise(7 * sc, 5, .72, stretch=(1, 1, 2.2)), wr, .05); m.bump(m.noise(28 * sc, 3, .7), wr * .8, .012); return m.m
def steps(ph, off): w = math.sin(ph + off); return w, max(0, math.cos(ph + off))
def frame(ph, k=16): i = int(round(ph / (2 * math.pi) * k)) % k; return i, i * 2 * math.pi / k
GR = (.215, .200, .190)
def elephant(par, ph=0, trunk=0, ear=0, h=.07):
    """Facing -y, back at about 6; trunk = phase of its swing"""
    i, a = frame(ph); j, tr = frame(trunk, 12); e_, er = frame(ear, 8)
    def go():
        f = P.Field([-2.7, -5.6, -.1], [2.7, 3.6, 6.9], h); E = f.ell; f.add(E((0, .3, 4.1), (1.50, 2.25, 1.60)), .1, GR); f.add(E((0, 1.5, 3.95), (1.38, 1.15, 1.45)), .4); f.add(E((0, -1.1, 4.45), (1.22, 1.1, 1.35)), .4); hd = np.array((0, -2.65, 4.85)); f.add(E(tuple(hd), (.98, .92, 1.10)), .35)
        for s in (-1, 1): f.add(E(tuple(hd + (s * .36, .05, .66)), (.52, .62, .52)), .25)
        sw = .35 * math.sin(tr); f.add(f.path([tuple(hd + (0, -.62, -.25)), tuple(hd + (sw * .15, -1.18, -1.05)), tuple(hd + (sw * .5, -1.38, -2.15)), tuple(hd + (sw * .9, -1.30, -3.15)), tuple(hd + (sw * 1.2, -1.62 - .1 * math.cos(tr), -3.75))], [.50, .38, .29, .215, .165]), .22); f.d = (f.d + .022 * np.sin(f.z * 17) * np.clip((-3.1 - f.y) / .3, 0, 1) * np.clip((4.6 - f.z), 0, 1)).astype(np.float32); f.add(E(tuple(hd + (0, -.45, -.95)), (.34, .42, .34)), .2)
        for s in (-1, 1):
            q = math.radians(28 + 16 * math.sin(er)); 
            pts = [tuple(hd + (s * (.80 + r * math.cos(q)), .30 + r * math.sin(q), z)) for r, z in ((.05, .35), (.75, .55), (1.25, .10), (1.15, -.75), (.55, -1.15), (.15, -.55))]; c = np.mean(pts, 0); n = np.array((-s * math.sin(q), math.cos(q), 0)); D = np.abs((f.x - c[0]) * n[0] + (f.y - c[1]) * n[1]) - .075; u = ((f.x - hd[0]) * s - .80) * math.cos(q) + (f.y - hd[1] - .30) * math.sin(q); w = f.z - hd[2] + .22; rr = np.sqrt(((u - .52) / .88) ** 2 + ((w + .10 * (u - .5)) / (1.02 - .22 * np.clip(-w, 0, 1))) ** 2) - 1; f.add(np.maximum(D, rr * .8).astype(np.float32), .10)
            f.add(f.path([tuple(hd + (s * .46, -.62, -.72)), tuple(hd + (s * .60, -1.20, -1.30)), tuple(hd + (s * .62, -1.85, -1.32))], [.125, .10, .03]), .03, (.72, .64, .50)); f.add(E(tuple(hd + (s * .78, -.50, .10)), (.10, .13, .11)), .015, (.012, .009, .008)); f.add(E(tuple(hd + (s * .79, -.52, .20)), (.12, .19, .06)), .05)
            for y, o in ((-1.25, 0), (1.75, math.pi / 2)): w_, lf = steps(a, o + (s > 0) * math.pi); f.add(f.path([(s * .78, y, 3.3), (s * .80, y - .28 * w_ - .15 * lf, 1.75 + .1 * lf), (s * .80, y - .62 * w_, .35 + .30 * lf)], [.70, .50, .46]), .25); f.add(E((s * .80, y - .62 * w_ - .05, .22 + .30 * lf), (.53, .56, .24)), .08); [f.add(E((s * .80 + dx, y - .62 * w_ - .55 + abs(dx) * .35, .16 + .30 * lf), (.11, .06, .10)), .01, (.42, .37, .30)) for dx in (-.27, 0, .27)]
        f.add(f.path([(0, 2.5, 4.6), (.05, 2.85, 3.6), (0, 2.8, 2.6)], [.13, .07, .06]), .1); f.d = (f.d + .018 * np.sin(f.z * 8 + 2.5 * np.sin(f.y * 2.2 + f.x)) * np.sin(f.y * 6 + 2 * np.sin(f.z * 2))).astype(np.float32); f.tint(f.z - .55, (.15, .12, .10), .4, .5); return f.mesh()
    v, f, c = geo(('ele', i, j, e_, h), go); return obj('elephant', v, f, mat('hide', lambda: hidem('hide', 1, .8)), c, parent=par)
def giraffe(par, ph=0, nod=0, h=.07):
    """Facing -y, about 11 high"""
    i, a = frame(ph); BC, PT = (.58, .42, .22), (.235, .090, .028)
    def go():
        f = P.Field([-1.5, -5.0, -.1], [1.5, 3.2, 11.9], h); E = f.ell; f.add(E((0, .4, 5.5), (.98, 1.75, 1.10)), .1, BC); f.add(E((0, -.8, 5.95), (.88, .95, 1.15)), .4); nk = [(0, -1.2, 6.5), (0, -2.1, 8.2), (0, -2.7, 9.7), (0, -2.95, 10.6)]; f.add(f.path(nk, [.80, .52, .40, .36]), .35); hd = np.array((0, -3.15, 10.75)); f.add(f.path([tuple(hd + (0, .2, .05)), tuple(hd + (0, -.55, -.15)), tuple(hd + (0, -1.25, -.45))], [.38, .30, .20]), .15)
        for s in (-1, 1):
            f.add(f.path([tuple(hd + (s * .17, .12, .30)), tuple(hd + (s * .20, .20, .72))], [.09, .075]), .05, (.20, .10, .05)); f.add(f.path([tuple(hd + (s * .30, .25, .18)), tuple(hd + (s * .85, .38, .30))], [.13, .05]), .06); f.add(E(tuple(hd + (s * .30, -.25, .12)), (.08, .13, .12)), .012, (.010, .007, .006))
            for y, o in ((-1.0, 0), (1.55, math.pi / 2)): w_, lf = steps(a, o + (s > 0) * math.pi); f.add(f.path([(s * .50, y, 4.9), (s * .52, y - .40 * w_ - .30 * lf, 2.55 + .2 * lf), (s * .52, y - .95 * w_, .35 + .45 * lf)], [.46, .23, .16]), .25); f.add(E((s * .52, y - .95 * w_ - .04, .20 + .45 * lf), (.20, .25, .20)), .04, (.05, .035, .025))
        f.add(f.path([(0, 2.0, 5.9), (0, 2.45, 4.9), (0, 2.4, 3.7)], [.10, .05, .09]), .08); v, q, c = f.mesh(); R = np.random.RandomState(4); lo, hi = v.min(0), v.max(0); sd = R.uniform(lo, hi, (900, 3)); from scipy.spatial import cKDTree as K; d, _ = K(sd / (1, 1, 1)).query(v, k=2); e = d[:, 1] - d[:, 0]; pt = smooth(.05, .13, e) * smooth(1.9, 2.6, v[:, 2]) * np.where(v[:, 1] < -3.35, smooth(-3.9, -3.3, v[:, 1]), 1); pt = np.where(v[:, 2] > 10.4, pt * .55, pt)
        base = np.abs(c - np.array(BC)).max(1) < .06; c = np.where(base[:, None], c * (1 - pt[:, None]) + np.array(PT) * pt[:, None], c); return v, q, c
    v, f, c = geo(('gir', i, h), go); g = empty(par); q = np.linspace(0, 1, 260); b = np.stack([np.random.RandomState(2).normal(0, .03, 260), np.interp(q, [0, .5, 1], [-1.45 + .75, -1.75, -2.6]) + .0, np.interp(q, [0, .5, 1], [7.05, 8.6, 10.55])], 1); s = np.linspace(0, 1, 4)[None, :, None]; P_ = b[:, None] + np.array((0, .30, .10)) * s; a_, b_ = tubes(P_, .020 * (1 - .7 * s[..., 0]).repeat(260, 0), 4); obj('mane', a_, b_, mat('mane', lambda: hair_mat((.14, .055, .018), 'mane')), parent=g); obj('giraffe', v, f, mat('hide2', lambda: hidem('hide2', 1.6, .3)), c, parent=g); return g
def hippo(par, ph=0, jaw=0, h=.06):
    i, a = frame(ph); j = round(jaw * 8) / 8; C = (.185, .125, .118); PK = (.42, .20, .17)
    def go():
        f = P.Field([-1.9, -4.7, -.1], [1.9, 2.9, 4.3], h); E = f.ell; f.add(E((0, .2, 2.0), (1.45, 2.2, 1.42)), .1, C); f.add(E((0, -1.3, 2.15), (1.18, 1.1, 1.20)), .4); hd = np.array((0, -2.6, 2.45)); f.add(E(tuple(hd), (.86, .95, .80)), .3); f.add(E(tuple(hd + (0, -1.05, -.05)), (.92, .74, .52)), .2)
        lw = hd + np.array((0, -.80, -.55 - .55 * j)); f.add(f.path([tuple(hd + (0, -.05, -.45)), tuple(lw), tuple(lw + (0, -.45, .12 * j))], [.55, .56, .52]), .15 * (1 - j) + .05)
        if j > 0: f.cut(E(tuple(hd + (0, -1.0, -.42 - .25 * j)), (.70, .80, .10 + .26 * j)), .06, PK)
        for s in (-1, 1):
            f.add(E(tuple(hd + (s * .42, -1.52, .30)), (.17, .17, .13)), .10); f.cut(E(tuple(hd + (s * .42, -1.68, .36)), (.065, .07, .06)), .03, (.02, .01, .01)); f.add(E(tuple(hd + (s * .50, -.20, .66)), (.19, .21, .19)), .10); f.add(E(tuple(hd + (s * .64, -.26, .69)), (.085, .10, .09)), .01, (.010, .007, .006)); f.add(E(tuple(hd + (s * .62, .35, .72)), (.13, .06, .17)), .05, PK)
            for y, o in ((-1.0, 0), (1.35, math.pi / 2)): w_, lf = steps(a, o + (s > 0) * math.pi); f.add(f.path([(s * .75, y, 1.5), (s * .78, y - .28 * w_, .75), (s * .78, y - .42 * w_, .22 + .2 * lf)], [.55, .40, .36]), .2); f.add(E((s * .78, y - .42 * w_ - .08, .13 + .2 * lf), (.40, .44, .14)), .06)
        f.tint(np.maximum(f.z - 1.35, -(f.z + 9)), PK, .8, .45); f.tint(np.maximum(f.y + 3.1, f.z - 2.35), PK, .4, .5); f.d = (f.d + .014 * np.sin(f.y * 6 + 2 * np.sin(f.z * 3)) * np.sin(f.z * 7)).astype(np.float32); return f.mesh()
    v, f, c = geo(('hip', i, j, h), go); return obj('hippo', v, f, mat('hide3', lambda: hidem('hide3', 1.3, .35)), c, parent=par)
def camel(par, ph=0, h=.06):
    i, a = frame(ph); C = (.40, .235, .105)
    def go():
        f = P.Field([-1.3, -5.0, -.1], [1.3, 2.9, 7.6], h); E = f.ell; f.add(E((0, .2, 3.9), (.95, 1.85, 1.05)), .1, C); f.add(f.path([(0, .35, 4.6), (0, .35, 5.65)], [.95, .32]), .5); f.add(f.path([(0, -1.3, 4.1), (0, -2.5, 3.9), (0, -3.15, 5.0), (0, -3.3, 6.2)], [.72, .50, .36, .33]), .3); hd = np.array((0, -3.45, 6.45)); f.add(f.path([tuple(hd), tuple(hd + (0, -.6, -.12)), tuple(hd + (0, -1.1, -.32))], [.37, .30, .23]), .12)
        for s in (-1, 1):
            f.add(f.path([tuple(hd + (s * .22, .2, .25)), tuple(hd + (s * .36, .28, .52))], [.10, .04]), .05); f.add(E(tuple(hd + (s * .28, -.25, .14)), (.07, .11, .09)), .012, (.010, .007, .006))
            for y, o in ((-1.05, 0), (1.45, math.pi / 2)): w_, lf = steps(a, o + (s > 0) * math.pi); f.add(f.path([(s * .48, y, 3.4), (s * .50, y - .35 * w_ - .25 * lf, 1.85 + .2 * lf), (s * .50, y - .85 * w_, .3 + .4 * lf)], [.44, .21, .145]), .22); f.add(E((s * .50, y - .85 * w_ - .08, .13 + .4 * lf), (.23, .30, .13)), .06)
        f.add(f.path([(0, 1.95, 4.3), (0, 2.25, 3.4), (0, 2.2, 2.7)], [.10, .05, .08]), .08); return f.mesh()
    v, f, c = geo(('cam', i, h), go); obj('camel', v, f, mat('goat', goatm), c, parent=par); a_, b_ = geo('camfur', lambda: pelt(v, f, lambda s: (s[:, 2] > 3.6) | (s[:, 1] < -2), 9000, .22, .010, 3, (0, .3, -.8))) if 0 else (None, None); return par
# ---------------------------------------------------------------- maps from measured heights
DEM = {}
from scipy.ndimage import gaussian_filter as gauss, zoom, label, binary_dilation
def dem(k):
    if not DEM: q = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'green', 'dem.npz')); DEM.update({a: q[a].astype(np.float32) for a in q.files})
    return DEM[k]
zf = lambda h: np.where(h > 0, .0034 * np.sqrt(np.maximum(h, 0)) ** 1.12, -.12)   # low land shows, mountains stay in the frame
def n2(x, y, s, k=0): return noise3(np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1), s, k).reshape(x.shape)
def biome(lon, lat, h, g=0):
    """Colour of the land: rain forest, savanna, desert (g = how green the Sahara is), high ground, ice"""
    w = 1.6 * n2(lon, lat, .16, 1) + .8 * n2(lon, lat, .5, 2); la = lat + w; lo = lon + w; L = lambda a, b: smooth(a, b, la)
    des = L(14.5, 17.5) * (1 - L(31.5, 35.5)) * smooth(-20, -14, lo) * (1 - smooth(58, 64, lo)); gob = L(37, 41) * (1 - L(45, 49)) * smooth(55, 62, lo) * (1 - smooth(108, 114, lo)); ir = L(25, 28) * (1 - L(34, 38)) * smooth(44, 48, lo) * (1 - smooth(70, 75, lo)); kal = (1 - L(-19, -16.5)) * L(-31, -28) * smooth(11, 12, lo) * (1 - smooth(20, 24, lo)); aus = (1 - L(-20, -17)) * L(-32, -29) * smooth(116, 121, lo) * (1 - smooth(138, 144, lo)); usa = L(26, 30) * (1 - L(36, 41)) * smooth(-119, -116, lo) * (1 - smooth(-106, -101, lo)); hornA = L(3, 5) * (1 - L(12, 15)) * smooth(42, 45, lo) * (1 - smooth(52, 56, lo)); ata = (1 - L(-19, -17)) * L(-29, -26) * smooth(-72, -71, lo) * (1 - smooth(-68.5, -67, lo))
    sah = des * (1 - smooth(34, 37, lo) * .0); D = np.clip(np.maximum.reduce([sah * (1 - g * (1 - smooth(33, 38, lo) * .35)), gob, ir * (1 - .3 * g), kal, aus, usa, hornA * (1 - .5 * g), ata]), 0, 1)
    fo = np.maximum(smooth(6, 2, np.abs(la)) * np.maximum(smooth(8, 11, lo) * (1 - smooth(28, 31, lo)), (1 - smooth(-52, -48, lo)) * smooth(-80, -76, lo)), smooth(9, 4, np.abs(la)) * smooth(94, 98, lo) * (1 - smooth(142, 150, lo))); fo = np.maximum(fo, smooth(10.5, 7, np.abs(la + 4)) * smooth(-79, -75, lo) * (1 - smooth(-52, -48, lo)))
    sv = np.array((.21, .235, .055)); fr = np.array((.045, .125, .028)); ds = np.array((.60, .37, .16)); tp = np.array((.115, .185, .045)); tr = smooth(20, 30, np.abs(la))[..., None]; c = sv * (1 - tr) + tp * tr; gs = (sah * g)[..., None]; c = c * (1 - gs) + np.array((.16, .245, .045)) * gs; c = c * (1 - fo[..., None]) + fr * fo[..., None]; dd = ds * (1 + .16 * n2(lon, lat, .45, 7) + .10 * n2(lon, lat, 1.6, 8))[..., None]; c = c * (1 - D[..., None]) + dd * D[..., None]
    hi = smooth(1500, 3600, h)[..., None] * .6 * (1 - fo[..., None]); c = c * (1 - hi) + np.array((.27, .20, .14)) * hi; ice = np.maximum(np.maximum(smooth(-62, -66, la), smooth(60, 66, la) * smooth(-60, -52, lo) * (1 - smooth(-20, -12, lo))), smooth(72, 78, la))[..., None]; ice = np.maximum(ice, smooth(4300, 5200, h)[..., None] * .8); c = c * (1 - ice) + np.array((.80, .84, .88)) * ice; return c, np.clip(1 - D, 0, 1) * (1 - ice[..., 0]), fo
def rough(sh, s, seed=4): q = gauss(np.random.RandomState(seed).normal(0, 1, sh), s); return np.clip(q / q.std() * .5, -1, 1)
def relief(par, lon0, lon1, lat0, lat1, sc, g=0, step=1, key='m'):
    """Relief map; 1 degree = sc units; centre at the origin, north = +y. Returns the function (lon, lat) -> x, y"""
    a = dem('atl'); lons, lats = np.arange(-100, 75, .125), np.arange(50, -45, -.125); I = np.where((lons >= lon0) & (lons <= lon1))[0][::step]; J = np.where((lats >= lat0) & (lats <= lat1))[0][::step]; h = a[J][:, I]; h = np.where(h > 0, np.maximum(gauss(np.maximum(h, 0), 1.3 / step), 1), h); lo, la = np.meshgrid(lons[I], lats[J]); xy = lambda o, p: ((o - (lon0 + lon1) / 2) * sc, (p - (lat0 + lat1) / 2) * sc); X, Y = xy(lo, la)
    base = geo(('relief', key), lambda: (biome(lo, la, h, 0), biome(lo, la, h, 1), n2(lo, la, 1.1, 4), rough(lo.shape, 1.5))); gg = g(lo, la)[..., None] if callable(g) else g; (c0, l0, f0), (c1, l1, _), na, nb = base; c = c0 * (1 - gg) + c1 * gg; lu = l0 * (1 - (gg[..., 0] if callable(g) else g)) + l1 * (gg[..., 0] if callable(g) else g); Z = zf(h) + np.where(h > 0, lu * .030 * (1 + na) + f0 * .055 * (1 + nb), 0); sea = h <= 0; c = np.where(sea[..., None], np.array((.03, .16, .24)), c * (1 + .12 * nb)[..., None]); n, m = X.shape; i = np.arange(n * m).reshape(n, m); obj('relief', np.stack([X, Y, Z], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), mat('mapm', mapm), c.reshape(-1, 3), parent=par); return xy
def mapm(): m = Mat('mapm', rough=.92, attr=True); m.mul(m.ramp(m.noise(3, 5, .7), [(.32, (.82, .80, .78)), (.66, (1.12, 1.1, 1.08))])); m.bump(m.noise(26, 4, .7), .5, .018); return m.m
def sea(par, w, d, z=.012, D=1.2):
    n = 60; v = np.array([(-w / 2, -d / 2, z), (w / 2, -d / 2, z), (w / 2, d / 2, z), (-w / 2, d / 2, z)], float); obj('sea', v, np.array([[0, 1, 2, 3]]), mat('seam', lambda: waterm((.022, .175, .235), 1.6)), parent=par); v, f = block((w + .02, d + .02, D), 3, 20, .05, .02); obj('seaside', v + (0, 0, z - D / 2 - .03), f, mat('seaside', lambda: Mat('seaside', (.020, .13, .19), rough=.35).m), parent=par)

def lake(par, xy, box, seed, level, z, sc=1, key='chad', at=None, m=None):
    """The water that stands below a level, joined to one point: its true outline from measured heights"""
    def go():
        a = dem('atl'); lons, lats = np.arange(-100, 75, .125), np.arange(50, -45, -.125); I = np.where((lons >= box[0]) & (lons <= box[1]))[0]; J = np.where((lats >= box[2]) & (lats <= box[3]))[0]; return zoom(gauss(a[J][:, I], .7), 5, order=1), np.linspace(lons[I[0]], lons[I[-1]], 5 * len(I)), np.linspace(lats[J[0]], lats[J[-1]], 5 * len(J))
    h, lo, la = geo(('lakeh', key), go); L, _ = label(h < level); k = L[np.argmin(np.abs(la - seed[1])), np.argmin(np.abs(lo - seed[0]))]
    if k == 0: return None
    q = L == k; f = gauss(q.astype(np.float32), 1.2); ys, xs = np.where(f > .5); n, m_ = h.shape; LO, LA = np.meshgrid(lo, la); X, Y = xy(LO, LA) if at is None else at(LO, LA); e = np.clip((f - .5) * 2, 0, 1); V = np.stack([X, Y, z + .035 * np.sqrt(e)], 2).reshape(-1, 3); i = np.arange(n * m_).reshape(n, m_); F_ = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1)[(f[:-1, :-1] > .5) & (f[1:, :-1] > .5) & (f[1:, 1:] > .5) & (f[:-1, 1:] > .5)]
    if not len(F_): return None
    u, inv = np.unique(F_, return_inverse=True); return obj('lake', V[u], inv.reshape(-1, 4), m or mat('lakem', lambda: waterm((.018, .20, .30), 6)), parent=par)
def label3(par, s, loc, size, col=(.85, .80, .66), rot=(58, 0, 0), k=1):
    if k <= .02: return
    c = bpy.data.curves.new('t', 'FONT'); c.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Rozha.ttf'), check_existing=True); c.body = s; c.size = size; c.align_x = 'CENTER'; c.extrude = .035 * size / .5; c.bevel_depth = .008; o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; o.scale = (k,) * 3; c.materials.append(mat('lab%s' % (col,), lambda: labm(col))); return o
def pop(a, b, t):   # grows a little past its size, then settles
    q = min(1, max(0, (t - a) / (b - a))); return 0 if q <= 0 else 1 + 2.4 * (q - 1) ** 3 + 1.4 * (q - 1) ** 2
def globe(par, R=4, g=0, key='globe'):
    """Earth from measured heights; g = how green the Sahara is"""
    def go():
        h = dem('world')[::2, ::2]; h = gauss(h, .6); lo, la = np.meshgrid(np.arange(-180, 180, .5), np.linspace(85, -85, 341)); return h, lo, la, biome(lo, la, h, 0)[0], biome(lo, la, h, 1)[0], n2(lo, la, .5, 5)
    h, lo, la, c0, c1, nb = geo(key, go); c = (c0 * (1 - g) + c1 * g) * (1 + .12 * nb)[..., None]; ice = la < -62; r = R * (1 + np.where((h > 0) | ice, .008 + .00030 * np.sqrt(np.maximum(h, 0)), -.004)); a, b = np.radians(lo), np.radians(la); V = np.stack([r * np.cos(b) * np.sin(a), -r * np.cos(b) * np.cos(a), r * np.sin(b)], 2).reshape(-1, 3); n, m = h.shape; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); obj('globe', V, np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4), mat('mapm', mapm), c.reshape(-1, 3), parent=par); v, f = ico(R, 6); obj('ocean', v / np.linalg.norm(v, axis=1)[:, None] * R, f, mat('seam', lambda: waterm((.012, .085, .19), 1.6)), parent=par)
def ongl(par, lon, lat, R):   # a place on the globe: z points away from the ground
    a, b = math.radians(lon), math.radians(lat); p = Vector((math.cos(b) * math.sin(a), -math.cos(b) * math.cos(a), math.sin(b))); e = empty(par, tuple(p * R)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = p.to_track_quat('Z', 'X'); return e

def fillw(par, H, lv, S, m, w=.02):
    """The cut side of a body of water: from the surface down to the ground, on all four sides"""
    q = np.linspace(-S, S, 160)
    for X, Y in ((q, 0 * q - S - w), (q, 0 * q + S + w), (0 * q - S - w, q), (0 * q + S + w, q)):
        h = H(np.clip(X, -S, S), np.clip(Y, -S, S)); L = lv(X, Y) if callable(lv) else 0 * q + lv; V = np.concatenate([np.stack([X, Y, L], 1), np.stack([X, Y, np.minimum(h, L) - .03], 1)]); i = np.where((h[:-1] < L[:-1]) | (h[1:] < L[1:]))[0]
        if len(i): obj('side', V, np.stack([i, i + 1, i + 161, i + 160], 1), m, parent=par)

def labm(c): m = Mat('lab', c, rough=.6); m.b.inputs['Emission Color'].default_value = (*c, 1); m.b.inputs['Emission Strength'].default_value = 1.5; return m.m
