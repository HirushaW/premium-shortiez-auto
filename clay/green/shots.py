"""What if the Sahara turned green: tiny worlds. Facts: Drake 2015 (Lake Mega-Chad about 361,000 km2; here the real outline from measured heights at the old shoreline, 325 m), Yu 2015 / NASA (about 27.7 million tons of Sahara dust reach the Amazon a year), African Humid Period about 11,000 to 5,000 years ago."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from tiny import *
S = 5.2
def trees(e, H, L, k):
    """L = (kind, x, y, seed, height); k(x, y, i) = how far grown"""
    for i, (kd, x, y, sd, h) in enumerate(L):
        q = k(x, y, i)
        if q > .02: (acacia if kd == 'a' else palm)(empty(e, (x, y, float(H(np.array([x]), np.array([y]))[0]) - .02)), sd, q, h)
TA = [('a', -3.6, 2.9, 1, 3.0), ('p', -4.2, -1.0, 1, 3.0), ('a', -1.4, 3.8, 2, 2.6), ('p', -2.0, -3.7, 2, 2.5), ('p', -.6, .9, 3, 3.3), ('a', 2.0, 3.6, 3, 2.9), ('p', 4.2, 1.6, 4, 2.7), ('a', 3.9, -3.8, 4, 2.3), ('p', 1.2, -4.3, 5, 2.2)]
DUNE = lambda x, y: .38 * np.sin(x * .55 + .35 * y + .8) + .24 * np.sin(y * .8 - .3 * x) + .35
def rip(H): return lambda x, y: H(x, y) + .022 * np.sin(8.5 * x + 3 * y + 1.6 * np.sin(y * .9) + 1.2 * np.sin(x * .7))
def mix_(a, b, g): return a * (1 - g[..., None]) + b * g[..., None]
def sandc(x, y): return SAND * (1 + .10 * np.sin(8.5 * x + 3 * y + 1.6 * np.sin(y * .9) + 1.2 * np.sin(x * .7)))[..., None]
class A:   # what if the Sahara turned green
    d = (0, 2.0)
    def set(s, r): studio(r); back(r); s.r = r
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.3), (0, 0, 33 - 5 * u)); fr = lerp(-7.5, 8.5, ss(.30, 1.75, u)); H = rip(DUNE); wv = lambda x, y: x + .55 * np.sin(y * 1.1) + .30 * np.sin(y * 2.7 + 1); G = lambda x, y: smooth(1.1, -1.1, wv(x, y) - fr); slab(e, H, lambda x, y, z: mix_(sandc(x, y), GRASS, G(x, y)), S, 2.0); grass(e, H, G, 34000, S - .06, .40, wind=t); trees(e, H, TA[:8], lambda x, y, i: pop(0, 2.6, fr - (x + .55 * math.sin(y * 1.1))))
        c = empty(e, (1.9, -1.2, float(H(np.array([1.9]), np.array([-1.2]))[0]) - .02), (0, 0, -62)); c.scale = (.40,) * 3; camel(c, .6)
        cotton(empty(r, (-3.2 + .3 * u, 5, 5.0)), 1, .75); cotton(empty(r, (3.4 + .2 * u, 7, 5.9)), 2, .62); cam((0, lerp(-32.5, -31, u / 2), 13.6), (0, 0, .75), 50, 2.6, (0, -2, .5))
class B:   # rain, grass, trees
    d = (2.0, 6.65)
    def set(s, r): studio(r, sun=3.4); back(r); s.r = r
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.3), (0, 0, 30 - 3 * u)); k = ss(.0, .75, u); off = ss(3.4, 4.3, u); wet = ss(.7, 1.8, u) * (1 - .5 * off); gr = lerp(0, 9.5, ss(1.9, 3.4, u)); H = rip(DUNE); P0 = np.array([(-3, 1), (2.5, -2.5), (1.5, 3.4)]); dd = lambda x, y: np.minimum.reduce([np.hypot(x - a, y - b) for a, b in P0]) + .4 * np.sin(x * 1.7) * np.sin(y * 1.9); G = lambda x, y: smooth(.9, -.9, dd(x, y) - gr + 1.2) if gr > 0 else 0 * x
        slab(e, H, lambda x, y, z: mix_(sandc(x, y) * (1 - .42 * wet), GRASS, G(x, y)), S, 2.0); grass(e, H, G, 34000, S - .06, .40, wind=t); trees(e, H, TA, lambda x, y, i: pop(3.5 + i * .075, 4.05 + i * .075, u))
        dk = 1 - .42 * k * (1 - off); cc = tuple(np.array((.78, .80, .83)) * dk); rise = 5.5 * off
        for i, (x, y, z, sz) in enumerate(((-3.0, 0, 6.6, 1.0), (2.6, 1.2, 7.2, 1.05), (.2, -1.6, 7.7, .95), (-.4, 3.0, 6.4, 1.0))): cotton(empty(r, (x + (1 - k) * (-11 if x < 0 else 11) + (-1 if x < 0 else 1) * rise * 1.6 + .15 * math.sin(t + i), y, z + rise * .15), (0, 0, i * 50)), i % 3 + 1, sz, cc, 0)
        rain(r, -4.6, 4.6, -4.4, 4.4, -.7, 6.4, t, 900, ss(.55, 1.1, u) * (1 - ss(3.0, 3.5, u))); light('AREA', (0, -16, 14), (0, 0, 0), 500 * (1 - off), (.62, .76, 1), 6).parent = r; cam((0, lerp(-33, -31, u / 4.6), 13.2), (0, 0, 1.35), 48, 2.6, (0, -2, .5))
VAL = lambda x, y: 1.9 * smooth(1.1, 3.4, np.abs(x + .9 * np.sin(y * .55))) + .22 * n2(x, y, .8, 3) + .10 * n2(x, y, 2.4, 5) - .55
class C:   # dry valleys turn into rivers
    d = (6.65, 8.95)
    def set(s, r): studio(r); back(r)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.4), (0, 0, 24 - 5 * u)); k = ss(.55, 1.75, u); lv = lerp(-1.0, .32, k); H = VAL; ter = lambda z: (.12 * np.sin(z * 11))[..., None]; G = lambda x, y: smooth(.25, 1.0, k * 1.7 - .35 * np.abs(H(x, y) - .1)) * smooth(-.1, .25, H(x, y) - lv + .15) * smooth(2.0, 1.2, H(x, y)); slab(e, H, lambda x, y, z: mix_(np.array((.44, .22, .09)) * (1 + ter(H(x, y))), GRASS, .9 * G(x, y)), S, 2.4, 260); grass(e, H, G, 26000, S - .06, .32, wind=t)
        n = 90; q = np.linspace(-S + .02, S - .02, n); X, Y = np.meshgrid(q, q, indexing='ij'); Z = lv + .025 * np.sin(Y * 3.2 + t * 6 + 1.3 * np.sin(X * 2)) + .012 * np.sin(Y * 7 + t * 9 + X * 3); hh = H(X, Y); i = np.arange(n * n).reshape(n, n); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1); ok = (hh < lv + .25); ok = ok[:-1, :-1] | ok[1:, :-1] | ok[1:, 1:] | ok[:-1, 1:]
        if ok.any() and lv > -.85: obj('river', np.stack([X, Y, Z], 2).reshape(-1, 3), f[ok], mat('water', waterm), parent=e); fillw(e, H, lambda X, Y: lv + .025 * np.sin(Y * 3.2 + t * 6 + 1.3 * np.sin(X * 2)) + .012 * np.sin(Y * 7 + t * 9 + X * 3), S, mat('water', waterm))
        TV = [('p', -3.5, -2.5, 1, 2.4), ('a', 3.3, 2.6, 2, 2.5), ('p', 2.7, -3.2, 3, 2.3), ('a', -4.0, 2.0, 1, 2.4), ('p', 4.2, -.4, 4, 2.0), ('p', -2.9, 4.2, 5, 2.1)]; trees(e, H, TV, lambda x, y, i: pop(1.35 + i * .09, 1.85 + i * .09, u)); cotton(empty(r, (3 - .3 * u, 6, 7.2)), 1, .7); cam((0, lerp(-32, -30, u / 2.3), 15.4), (0, 0, .5), 50, 2.6, (0, -2, .5))
class D:   # Lake Chad fills up, almost the size of the Caspian Sea
    d = (8.95, 13.75)
    def set(s, r): studio(r, sun=4.0, at=(-10, 9, 13)); back(r, y=40, z0=-30, z1=30); s.r = empty(r); sea(s.r, 11.9, 12.2)
    def act(s, r, u, t):
        k = ss(.75, 2.3, u); m = empty(r); s.xy = relief(m, -19, 53, -36, 38, .165, lerp(.10, .95, ss(.2, 2.6, u)), 1, 'af'); lk = s.xy(15.5, 14.3); lake(m, s.xy, (8, 24, 8, 20), (14.4, 13.0), lerp(277, 325, k), .19)
        j = ss(2.55, 3.35, u); cz = .20 + 2.2 * (1 - j) ** 2
        if j > 0:   # the Caspian Sea at the same scale: degrees of longitude shrink with the latitude
            cx, cy = lk[0] + 1.95, lk[1] - .05; at = lambda o, p: (cx + (o - 50.7) * .165 * .747 / .97, cy + (p - 41.7) * .165); lake(empty(m, ((1 - j) * 3.0, 0, 0)), None, (45, 56, 36, 48), (51, 40), -27.5, cz, key='casp', at=at, m=mat('casp', lambda: waterm((.42, .16, .035), 6)))
        label3(m, 'Lake Chad', (lk[0] - .1, lk[1] - 1.05, .36), .36, (1, .97, .88), k=pop(1.3, 1.7, u)); label3(m, 'Caspian Sea', (lk[0] + 2.0, lk[1] - 1.38, .36), .36, (1, .72, .30), k=pop(3.0, 3.4, u)); q = ss(.2, 1.9, u); fx = lerp(0, lk[0] + 1.02 * ss(2.3, 3.2, u), q); fy = lerp(.4, lk[1] - .2, q); D_ = lerp(24, 10.6, q) + 1.6 * ss(2.3, 3.2, u) - .5 * ss(3.2, 4.8, u); cam((fx, fy - D_ * .60, D_ * .80), (fx, fy + .25 * q, 0), 50, 3.2)
POND = np.array((2.6, -2.1)); SAV = lambda x, y: .22 * np.sin(x * .6 + .5) + .16 * np.sin(y * .75 + 1) + .25 - .62 * np.exp(-((np.hypot((x - POND[0]) / 1.75, (y - POND[1]) / 1.45)) ** 4))
class E:   # elephants, giraffes, hippos
    d = (13.75, 17.25)
    TS = [('a', -3.9, 3.7, 1, 3.3), ('a', 3.6, 3.9, 2, 3.0), ('p', 4.5, .4, 4, 2.7), ('a', .4, 4.4, 3, 2.6), ('p', -4.6, -.6, 1, 2.6)]
    def set(s, r): studio(r); back(r)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.4), (0, 0, 22 - 2.5 * u)); H = SAV; wet = lambda x, y: np.hypot((x - POND[0]) / 1.75, (y - POND[1]) / 1.45); G = lambda x, y: smooth(.92, 1.15, wet(x, y)); slab(e, H, lambda x, y, z: mix_(np.tile(np.array((.16, .10, .05)), x.shape + (1,)), GRASS, G(x, y)), S, 2.0); grass(e, H, G, 34000, S - .06, .36, wind=t); trees(e, H, s.TS, lambda x, y, i: 1); a = np.linspace(0, 2 * np.pi, 90, endpoint=False); v = np.concatenate([[(*POND, .13)], np.stack([POND[0] + 1.80 * np.cos(a), POND[1] + 1.48 * np.sin(a), 0 * a + .13], 1)]); obj('pond', v, np.stack([0 * a.astype(int), 1 + np.arange(90), 1 + (np.arange(90) + 1) % 90], 1), mat('water', waterm), parent=e)
        hz = lambda x, y: float(H(np.array([x]), np.array([y]))[0])
        w = min(1, max(0, (u - .05) / 1.55)); w = w * (2 - w) * .55 + w * .45; x, y = lerp(-3.5, -1.3, w), lerp(-2.2, -1.6, w); g = empty(e, (x, y, max(hz(max(x, -S), y), -.2) - .04 + .7 * (1 - ss(-7.4, -4.6, x)) * 0), (0, 0, 78 + 18 * w)); g.scale = (.45 * max(.02, pop(-.25, .30, u)),) * 3
        if x > -5.6 or True: elephant(g, 2.6 * w * (1 if w < 1 else 0) + .6, t * 2.2, t * 3)
        w2 = min(1, max(0, (u - 1.15) / 1.3)); w2 = w2 * (2 - w2)
        if w2 > 0: x, y = lerp(3.0, .9, w2), lerp(2.0, 1.7, w2); g = empty(e, (x, y, hz(min(x, S), y) - .04), (0, 0, -80 - 10 * w2)); g.scale = (.43 * max(.02, pop(1.15, 1.6, u)),) * 3; giraffe(g, 2.6 * w2 + .7)
        h = ss(2.25, 2.75, u); hp = empty(e, (POND[0] - .15, POND[1] + .1, lerp(-1.55, -.42, h) + .02 * math.sin(t * 3)), (0, 0, -28)); hp.scale = (.42,) * 3
        if h > 0: hippo(hp, 0, ss(2.65, 2.95, u) * (1 - .35 * ss(3.2, 3.5, u)))
        cotton(empty(r, (-3 + .2 * u, 6, 7.4)), 2, .72); cotton(empty(r, (3.6 + .1 * u, 7, 6.6)), 1, .55); cam((0, lerp(-32.5, -30.5, u / 3.5), 12.0), (0, 0, .95), 50, 2.8, (0, -2, .5))
class F_:   # dust from the Sahara feeds the Amazon
    d = (17.25, 24.25)
    def set(s, r): studio(r, sun=4.0, at=(-10, 9, 13)); back(r, y=60, z0=-30, z1=30); s.m = empty(r); s.xy = relief(s.m, -84, 38, -34, 40, .13, 0, 1, 'atl'); sea(s.m, 15.9, 9.7)
    def act(s, r, u, t):
        R = np.random.RandomState(8); n = 5200; a, b = np.array(s.xy(17, 17.5)), np.array(s.xy(-60, -4)); ph = R.rand(n); t0 = 1.25; T = 3.1; q = (u - t0) / T - ph * 1.6; q = np.where(q > 1, q % 1.0, q) if u > t0 + 1 else q; ok = (q > 0) & (q < 1); q = q[ok]; w = np.stack([R.normal(0, 1, n), R.normal(0, 1, n), R.normal(0, 1, n), R.uniform(.5, 1.5, n)], 1)[ok]; sp = .34 + .75 * np.sin(np.pi * q) ** .8 + .45 * q; x = a[0] + (b[0] - a[0]) * q + w[:, 0] * .55; y = a[1] + (b[1] - a[1]) * (q ** 1.35) + w[:, 1] * sp * .62 + .16 * np.sin(q * 9 + u * 2 + w[:, 0]); z = .25 + 1.35 * np.sin(np.pi * np.clip(q, 0, 1)) ** .8 + .16 * w[:, 2] * sp; z = np.maximum(z, .2)
        if len(q): bv, bf = ico(1, 1); sz = lerp(.017, .034, ss(4.0, 5.4, u)) * w[:, 3] * np.clip(q * 12, 0, 1) * np.clip((1 - q) * 10, 0, 1); m = len(bv); V = (bv[None] * sz[:, None, None] + np.stack([x, y, z], 1)[:, None]).reshape(-1, 3); obj('dust', V, (bf[None] + (np.arange(len(q)) * m)[:, None, None]).reshape(-1, 3), mat('dust', lambda: Mat('dust', (.72, .40, .13), rough=.9).m), parent=r)
        am = s.xy(-60, -5); sh = s.xy(9, 29); p = ss(2.1, 3.5, u); b_ = ss(4.0, 5.4, u); fx = lerp(lerp(sh[0], am[0] + .5, p), lerp(a[0], b[0], .50) - .75, b_); fy = lerp(lerp(sh[1] - .5, am[1], p), .55, b_); D_ = lerp(lerp(12.0, 11.0, p), 31, b_); label3(r, 'Sahara', (sh[0] - .2, sh[1] + .15, .36), .60, (1, .93, .78), k=pop(1.0, 1.4, u) * (1 + .5 * ss(4.0, 5.4, u))); label3(r, 'Amazon', (am[0] + .15, am[1] - .75, .36), .60, (.80, 1, .55), k=pop(2.95, 3.35, u) * (1 + .5 * ss(4.0, 5.4, u))); cam((fx, fy - D_ * .60, D_ * .80), (fx, fy, 0), 50, 3.2)
class G_:   # less dust: the forest slowly loses its fertiliser
    d = (24.25, 29.40)
    def set(s, r):
        studio(r, sun=4.2); back(r); R = np.random.RandomState(6); s.p = []
        while len(s.p) < 46:
            x, y = R.uniform(-S + .5, S - .5, 2); 
            if abs(x - .9 * math.sin(y * .6) - .3) < 1.05 or any(math.hypot(x - a, y - b) < .92 for a, b, *_ in s.p): continue
            s.p.append((x, y, R.randint(1, 5), R.uniform(.72, 1.05), R.rand(), R.uniform(0, 6)))
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.5), (0, 0, 28 - 4 * u)); H = lambda x, y: .30 + .12 * n2(x, y, .8, 2) - .85 * np.exp(-((x - .9 * np.sin(y * .6) - .3) / .62) ** 4); k = .38 * ss(2.3, 4.9, u); G = lambda x, y: smooth(.05, .22, H(x, y)); slab(e, H, lambda x, y, z: mix_(np.tile(np.array((.13, .075, .035)), x.shape + (1,)), np.array((.075, .115, .025)) * (1 - .5 * k) + np.array((.22, .15, .05)) * .5 * k, G(x, y)), S, 2.0); grass(e, H, G, 14000, S - .06, .30, wind=t, c0=(.05, .10, .015), c1=tuple(lerp(np.array((.14, .24, .04)), np.array((.34, .28, .08)), k)))
        q = np.linspace(-S + .02, S - .02, 60); X, Y = np.meshgrid(q, q, indexing='ij'); i = np.arange(3600).reshape(60, 60); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1); ok = (H(X, Y) < .12); ok = ok[:-1, :-1] | ok[1:, :-1] | ok[1:, 1:] | ok[:-1, 1:]; obj('river', np.stack([X, Y, .02 + .015 * np.sin(Y * 4 + t * 4 + X)], 2).reshape(-1, 3), f[ok], mat('water', waterm), parent=e); fillw(e, H, lambda X, Y: .02 + .015 * np.sin(Y * 4 + t * 4 + X), S, mat('water', waterm))
        for x, y, sd, sc, rn, a in s.p:
            kk = min(1, max(0, k * 1.9 - rn * .55)); c = lerp(np.array((.050, .135, .020)) * (1.25 - .5 * rn), np.array((.30, .215, .050)) * (.8 + .4 * rn), kk * .85); g, v, f, cc = jungle(empty(e, (x, y, .28), (1.4 * math.sin(t * 1.3 + a), 1.4 * math.sin(t * 1.1 + a), a * 57)), sd, sc, c, 3.3); obj('leaf', v, f, mat('leaf', leafm), cc, parent=g)
        R = np.random.RandomState(3); n = 900; am = (1 - .93 * ss(.3, 2.0, u)); ph = R.rand(n); x, y, w = R.uniform(-4.8, 4.8, n), R.uniform(-4.8, 4.8, n), R.uniform(.5, 1.5, n); z = 8.2 - ((ph * 8 + u * (.9 + .5 * w)) % 8.0); ok = R.rand(n) < am; bv, bf = ico(1, 1); m = len(bv); x, y, z, w = (q[ok] for q in (x + .3 * np.sin(z * 1.3 + ph * 6), y, z, w)); V = (bv[None] * (.026 * w)[:, None, None] + np.stack([x, y, z], 1)[:, None]).reshape(-1, 3); 
        if len(x): obj('dust', V, (bf[None] + (np.arange(len(x)) * m)[:, None, None]).reshape(-1, 3), mat('dust', lambda: Mat('dust', (.80, .46, .14), rough=.8).m), parent=e)
        cam((0, lerp(-33, -31, u / 5.1), 14.8), (0, 0, .8), 50, 2.8, (0, -2, 1))
OCH = [(.20, .032, .014), (.24, .045, .018), (.15, .022, .012)]
def flat(fn): v, f, *_ = fn(); return v, f
def ochre(c, a): 
    m = Mat('ochre', c, rough=.95); r = m.ramp(m.noise(5, 5, .75), [(.30, (.25,) * 3), (.55, (1,) * 3)]); x = m.n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; m.l.new(r, x.inputs[0]); x.inputs[1].default_value = a; m.l.new(x.outputs[0], m.b.inputs['Alpha']); return m.m
def silh(par, kind, x, z, s, face=1, k=1, al=1, c=0):
    """An animal painted flat on the rock; k = how much of it is painted, from left to right"""
    if k <= 0: return
    if kind not in s_: 
        h = empty(None, (0, 500, 0)); n0 = set(bpy.data.objects); {'e': lambda: elephant(h, .7, .8, 2, .11), 'g': lambda: giraffe(h, .8, 0, .11), 'h': lambda: hippo(h, .5, 0, .10), 'o': lambda: goat(h, (.3, .2, .1))}[kind](); best = None
        for o in set(bpy.data.objects) - n0:
            if o.type == 'MESH' and o.name.split('.')[0] in ('elephant', 'giraffe', 'hippo', 'goat'): me = o.data; me.calc_loop_triangles(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); f = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', f); best = v.reshape(-1, 3), f.reshape(-1, 3)
        for o in set(bpy.data.objects) - n0: bpy.data.objects.remove(o)
        # the outline as a clean flat picture: rasterised, then one thin sheet
        v, f = best; y, zz = v[:, 1], v[:, 2]; px = .045; lo = np.array((y.min() - .2, zz.min() - .2)); W = ((np.array((y.max(), zz.max())) + .2 - lo) / px).astype(int) + 1; from PIL import Image, ImageDraw; im = Image.new('L', tuple(int(q) for q in W), 0); dr = ImageDraw.Draw(im); pp = (np.stack([y, zz], 1) - lo) / px
        for q in pp[f]: dr.polygon([tuple(w) for w in q], fill=255)
        M_ = gauss(np.asarray(im, np.float32).T / 255, 1.0) > .5; i, j = np.where(M_); n = len(i); b = np.arange(n) * 4; o = np.array([(0, 0), (1, 0), (1, 1), (0, 1)]); V = (np.stack([i, j], 1)[:, None] + o[None]).reshape(-1, 2) * px + lo; s_[kind] = V, b[:, None] + np.arange(4)
    V, f = s_[kind]; w = V[:, 0]; t = (w.max() - w) / (w.max() - w.min()) if face > 0 else (w - w.min()) / (w.max() - w.min()); ok = (t[f].max(1) + .05 * np.sin(V[f[:, 0], 1] * 5)) <= k * 1.06; X = -face * V[:, 0] * s + x; Z = V[:, 1] * s + z
    if ok.any(): obj('paint', np.stack([X, 0 * X, Z], 1), f[ok], mat('ochre%d%.2f' % (c, al), lambda: ochre(OCH[c], al)), smooth=False, parent=par)
s_ = {}
def man_(par, x, z, s, k=1, al=1, bow=1):
    if k <= 0: return
    L = [[(0, 0, .95), (0, 0, 1.6)], [(0, 0, .95), (-.28, 0, .5), (-.40, 0, 0)], [(0, 0, .95), (.25, 0, .5), (.22, 0, 0)], [(0, 0, 1.5), (.30, 0, 1.35), (.62, 0, 1.45)], [(0, 0, 1.5), (-.25, 0, 1.3), (-.1, 0, 1.05)]] + ([[(.62, 0, .85), (.80, 0, 1.45), (.62, 0, 2.0)]] if bow else [])
    J = [limb([tuple(np.array(p) * s) for p in q], [.075 * s] * len(q), 6) for q in L[:max(1, int(round(k * len(L))))]]; a, b = ico(.17 * s, 2); b = np.concatenate([b, b[:, 2:]], 1); J.append((a + (0, 0, 1.82 * s), b)); v, f = join(J); v = v * (1, .05, 1) + (x, 0, z); obj('paint', v, f, mat('ochre%d%.2f' % (0, al), lambda: ochre(OCH[0], al)), parent=par)
WALL = ((-2.3, 'e', 2.45, .33, 1, 0), (.55, 'g', 2.22, .24, -1, 1), (2.6, 'h', 3.35, .27, 1, 0), (-2.35, 'o', 1.0, .19, 1, 1), (-.95, 'o', .92, .19, 1, 2), (.5, 'o', .88, .19, 1, 0))
class H_:   # nine thousand years ago the Sahara really was green
    d = (29.40, 37.60)
    def set(s, r):
        studio(r, sun=4.2, at=(-9, -15, 15)); back(r); s.e = empty(r, (0, 0, -1.6))
        def rock():
            v, f = block((9.0, 2.2, 5.6), 2, 90, .55, 0); n = v / (np.abs(v).max(0) + 1e-6); p = v.copy(); d = .50 * noise3(p, .45, 1) + .26 * noise3(p, 1.2, 4) + .08 * noise3(p, 3.3, 6); q = np.where(v[:, 1:2] < -.9, .16, 1.0); v = v + np.c_[d * .7, d * .55, d * .5] * q; v[:, 2] += .5 * np.sin(v[:, 0] * .8 + 1) * smooth(-.6, 2.4, v[:, 2]); return v, f
        v, f = rock(); g = np.clip((v[:, 2] + 2.8) / 5.6, 0, 1); st = .10 * np.sin(v[:, 2] * 7 + .8 * np.sin(v[:, 0])); s.rk = obj('rock', v + (0, 3.1, 3.05), f, mat('rockt', lambda: Mat('rockt', rough=.95, attr=True).mul(Mat.ramp.__get__(0) if 0 else None).m if 0 else rockt()), np.array((.50, .265, .125)) * (1 + st)[:, None], parent=s.e)
    def act(s, r, u, t):
        e = s.e; e.rotation_euler[2] = math.radians(lerp(17, 5, ss(0, 8.2, u))); e = empty(e); gk = ss(2.25, 3.9, u); fr = lerp(-7.5, 8.5, gk); H = lambda x, y: .20 + .10 * np.sin(x * .7) + .06 * np.sin(y * 1.1 + x) + .012 * np.sin(8 * x + 3 * y); wv = lambda x, y: x + .5 * np.sin(y * 1.1); G = lambda x, y: smooth(1, -1, wv(x, y) - fr) if gk > 0 else 0 * x; slab(e, H, lambda x, y, z: mix_(sandc(x, y), GRASS, G(x, y)), S, 2.0); grass(e, H, G, 30000, S - .06, .34, wind=t); trees(e, H, [('a', 4.4, -.4, 2, 2.7), ('p', 4.4, -3.6, 4, 2.0), ('a', -4.7, -4.6, 3, 1.4)], lambda x, y, i: pop(0, 2.2, fr - x))
        w = empty(e, (0, 1.93, .05)); old = 1 - ss(2.2, 2.7, u)
        if old > .02:
            for x, kd, z, sc, fc, c in WALL: silh(w, kd, x, z, sc, fc, 1, round(.55 * old, 1), c)
            for i in range(3): man_(w, 1.85 + i * .62, .95, .50, 1, round(.55 * old, 1), i < 2)
        else:
            for i, (x, kd, z, sc, fc, c) in enumerate(WALL): a = 5.75 + i * .30; silh(w, kd, x, z, sc, fc, ss(a, a + .42, u), .92, c)
            for i in range(3): man_(w, 1.85 + i * .62, .95, .50, ss(7.35 + i * .1, 7.6 + i * .1, u), .92, i < 2)
        pk = min(1, max(0, (u - 3.75) / 1.7)); pk = pk * (1.6 - .6 * pk)
        if pk > 0:   # the painter walks up to the rock, and paints
            x, y = lerp(-1.9, -3.75, pk), lerp(-4.3, .35, pk); ph = pk * 13; wk = math.sin(ph) * (1 - ss(.9, 1, pk)); pt = ss(5.5, 5.8, u); m = empty(e, (x, y, 2.90), (3, 0, lerp(202, 158, ss(.7, 1, pk)))); m.scale = (.262 * max(.02, pop(3.75, 4.1, u)),) * 3; sw = .45 * math.sin(u * 6.5) * pt; LG = lambda k: ((k * .5, -1.2 * wk * -k, -10.2 + .5 * max(0, math.cos(ph) * k) * (1 - ss(.9, 1, pk))), (0, -1, 0)); caveman(m, 'neutral', [((-1.5, -.7, -4.0), (-1, .5, -.5)), (V3((1.6, -.9, -3.9), (1.15 + sw, -2.75, -.35 + .4 * sw), pt), (1, .4, -.7))], [(REST, aim((0, -.4, -1), (1, 0, 0))), (dict(curl=(.35, .5, .6, .65), thumb=.8), aim((-.1, -1, .35), (-.3, 0, -1)))], [LG(-1), LG(1)], who=dict(nose=.95, nosew=1.3), skin=(.115, .055, .030), iris=(.05, .025, .012), hair=(.75, .22, .030, 2600), hcol=(.010, .008, .007), cloth=(.33, .17, .07), furc=(.27, .15, .07))
            if pt > 0: woodstick(m, (1.15 + sw, -3.2, -.25 + .4 * sw), (1.05 + sw, -4.6, .25 + .4 * sw), .09, .07, key='stick')
        q = ss(0, 2.0, u); q2 = ss(5.0, 6.6, u); D_ = lerp(lerp(25, 29.5, ss(1.7, 3.2, u)), 21.5, q2); cam((lerp(-.35, -.4, q2), -D_, lerp(4.8, 8.6, ss(1.7, 3.2, u)) - 2.6 * q2), (lerp(-.35, -.2, q2), 0, lerp(lerp(1.7, 1.0, ss(1.7, 3.2, u)), 1.5, q2)), 50, 2.8, (0, 0, 1.2))
def rockt(): m = Mat('rockt', rough=.95, attr=True); m.mul(m.ramp(m.noise(1.1, 6, .72), [(.32, (.62, .58, .54)), (.66, (1.18, 1.14, 1.08))])); m.bump(m.noise(1.8, 6, .72), .8, .16); m.bump(m.noise(9, 5, .7), .7, .04); m.bump(m.noise(48, 3), .4, .008); return m.m
class I_:   # the Earth wobbles, and the rain moves
    d = (37.60, 46.0)
    def set(s, r):
        studio(r, c=(.10, .14, .30), k=.45, sun=4.2, at=(-12, -14, 9)); back(r, (.030, .035, .110), (.004, .006, .022), e=1.0); R = np.random.RandomState(2); bv, bf = ico(1, 2); V, F_ = [], []
        for i in range(260): p = np.array((R.uniform(-11, 11), R.uniform(14, 24), R.uniform(-15, 17))); V.append(bv * R.uniform(.008, .030) + p); F_.append(bf + i * len(bv))
        def st(): m = Mat('star', (1, 1, 1)); m.b.inputs['Emission Color'].default_value = (1, .93, .80, 1); m.b.inputs['Emission Strength'].default_value = 5; return m.m
        o = obj('stars', np.concatenate(V), np.concatenate(F_), mat('star', st), parent=r); o.visible_diffuse = False; light('AREA', (12, 4, 6), (0, 0, 0), 900, (.36, .52, 1), 5).parent = r
    def act(s, r, u, t):
        w = ss(.3, .9, u); a = 2 * math.pi * (u - .3) / 3.4 + 4.2; tilt = 19 * w + 4; p = empty(r, (0, 0, .15)); ax = Vector((math.sin(math.radians(tilt)) * math.cos(a), math.sin(math.radians(tilt)) * math.sin(a) * .8, math.cos(math.radians(tilt)))).normalized(); p.rotation_mode = 'QUATERNION'; p.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(ax); gr = ss(5.7, 7.3, u); globe(empty(p, (0, 0, 0), (0, 0, -12 - 1.0 * u)), 3.25, gr); g = empty(p, (0, 0, 0), (0, 0, -12 - 1.0 * u)); B_ = mat('brass', lambda: Mat('brass', (.75, .47, .13), rough=.28, metal=1).m)
        for z0, z1 in ((3.2, 4.9), (-3.2, -4.4)): beam(p, (0, 0, z0), (0, 0, z1), .10, m=B_, n=6)
        v, f = lathe([(.001, 5.45), (.20, 4.88), (.001, 4.86)], 24); obj('tip', v, f, B_, parent=p); q = np.linspace(0, 2 * np.pi, 90); rr = math.sin(math.radians(tilt)) * 5.45; v, f = tubes(np.stack([rr * np.cos(q), rr * np.sin(q) * .8, np.sqrt(np.maximum(5.45 ** 2 - (rr * np.cos(q)) ** 2 - (rr * np.sin(q) * .8) ** 2, 0)) + .15], 1)[None], np.full((1, 90), .022), 6); obj('ring', v, f, B_, parent=r)
        mv = ss(1.35, 2.5, u) * (1 - ss(3.2, 4.3, u)) + ss(5.7, 6.9, u); R = np.random.RandomState(9)
        for i in range(34): lo = -24 + i * 2.5 + R.uniform(-1.6, 1.6); la = 3 + 14.5 * mv + R.uniform(-3.8, 3.8); c = empty(ongl(g, lo, la, 3.42), (0, 0, 0), (0, 0, i * 63)); cotton(c, i % 3 + 1, .105 * (1 + .4 * math.sin(i * 1.7)))
        cam((0, lerp(-24, -21.5, ss(0, 8, u)), 4.2), (0, 0, .55), 50, 4, (0, -3, .5))
SHOTS = [A, B, C, D, E, F_, G_, H_, I_]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
