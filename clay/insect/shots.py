"""What if every insect died: tiny worlds and close-ups. Facts: Tallamy (most land birds raise their young on insects; 6,000 to 9,000 caterpillars for one chickadee brood; exactly 6,000 are on the picture), US National Park Service (cocoa midges, no bigger than a pinhead), Our World in Data (wheat, rice and maize do not need pollinators), CSIRO (cow pads stayed for months, even years, before the right dung beetles came), Smithsonian (about 10 quintillion insects alive)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from bugs import *
from london import londoner
from rome import *
S = 5.2
sc_ = lambda par, at, k, rot=(0, 0, 0): (lambda e: (setattr(e, 'scale', (k,) * 3), e)[1])(empty(par, at, rot))
MEAD = lambda x, y: .16 * np.sin(x * .7 + .4) + .12 * np.sin(y * .8 + 1) + .05 * np.sin(x * 1.9 + y * 1.3)
hz = lambda H, x, y: float(H(np.array([x]), np.array([y]))[0])
GR = lambda x, y, z: GRASS * (1 + .12 * np.sin(x * 2.1 + y))[..., None]
ALL = lambda x, y: 0 * x + 1.
def fall(u, a, z0, z1, T=.42):   # height, and how far turned over, after dying at a
    q = min(1, max(0, (u - a) / T)); b = max(0, u - a - T); return lerp(z0, z1, q * q) + .10 * abs(math.sin(b * 14)) * math.exp(-b * 9), 180 * ss(0, T * .95, u - a)
def bed(e, L, t, op=1, wind=1):
    """Flowers from a list (kind, x, y, height, size, seed)"""
    out = []
    for i, (k, x, y, h, s, sd) in enumerate(L): out.append(flower(e, k, (x, y, hz(MEAD, x, y) - .05), h, s, op(i, x, y) if callable(op) else op, sd, wind * math.sin(t * 1.7 + x + y * .6), (24, 0)))
    return out
def meadow(seed, n, r0=0, S_=4.9, sz=(.62, .95), front=0):
    R = np.random.RandomState(seed); L = []; K = ('daisy', 'pink', 'blue', 'poppy', 'sun')
    for _ in range(6000):
        if len(L) >= n: break
        x, y = R.uniform(-S_, S_, 2); s = R.uniform(*sz)
        if math.hypot(x - front * 0, y + 2.2) < r0 or any(math.hypot(x - a, y - b) < .62 * (s + q) for _, a, b, _, q, _ in L): continue
        L.append((K[R.randint(5)], x, y, R.uniform(1.5, 2.6), s, R.randint(99)))
    return L
def moon(r):
    studio(r, (.10, .17, .42), .42, 1.7, (9, -6, 20), (.62, .74, 1)); back(r, (.030, .060, .20), (.004, .008, .040), e=1.0); R = np.random.RandomState(3); v, f = ico(1, 1); n = 170; p = np.stack([R.uniform(-22, 22, n), 0 * R.rand(n) + 25.5, R.uniform(1, 26, n)], 1); s = R.uniform(.02, .07, n); obj('stars', (v[None] * s[:, None, None] + p[:, None]).reshape(-1, 3), (f[None] + (np.arange(n) * len(v))[:, None, None]).reshape(-1, 3), mat('star', lambda: labm((1, .95, .8))), parent=r); v, f = ico(1.7, 5)
    def mm(): m = Mat('moon', (0, 0, 0)); m.l.new(m.ramp(m.noise(1.1, 5, .65), [(.38, (.62, .62, .58)), (.60, (1, .97, .86))]), m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 1.3; return m.m
    obj('moon', v + (3.6, 24.5, 10.6), f, mat('moon', mm), parent=r)
class A:   # it's midnight, and every insect on Earth just died
    d = (0, 3.65); DIE = 2.42
    FLS = [('daisy', .1, -2.6, 2.7, 1.25, 3), ('pink', -2.3, -1.9, 2.4, 1.15, 5), ('poppy', 2.4, -1.7, 2.5, 1.1, 8), ('blue', -1.1, -.2, 3.2, 1.1, 2), ('sun', 1.5, .3, 3.6, 1.15, 7), ('daisy', -3.7, .3, 2.9, 1.0, 11), ('pink', 3.8, .7, 3.0, 1.0, 12), ('blue', .2, 2.0, 3.9, 1.0, 13), ('sun', -2.4, 2.4, 3.9, 1.0, 4), ('poppy', 3.0, 3.0, 3.6, 1.0, 9), ('daisy', -4.3, 3.8, 3.3, .9, 15), ('blue', 4.4, 3.9, 3.4, .9, 16), ('daisy', 1.2, 4.2, 4.0, .9, 17), ('pink', -.8, 4.3, 3.8, .9, 18)]
    def set(s, r): moon(r); light('AREA', (-7, -12, 9), (0, -1, 2.5), 900, (1, .70, .42), 3).parent = r
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.2)); slab(e, MEAD, GR, S, 2.0); grass(e, MEAD, lambda x, y: .36 + .64 * smooth(-2.7, -1.5, y + .35 * np.sin(x * 1.7)), 34000, S - .06, .55, wind=t); bed(e, s.FLS, t); D = s.DIE; a = u < D; fl = 30 + 42 * math.sin(t * 95)
        z, w = fall(u, D, 4.55 + .16 * math.sin(u * 5), 1.05); g = sc_(e, (.55 + .35 * math.sin(u * 2.1) * a, -3.75, z), .74, (0, w, 30 + 14 * math.sin(u * 2.4))); bee(g, fl if a else 12, 1)
        z, w = fall(u, D + .08, 3.95 + .2 * math.sin(u * 3), .72, .55); g = sc_(e, (-1.95 + .25 * math.sin(u * 1.6), -3.55, z), .78, (0, w, -28)); butterfly(g, 28 + 46 * math.sin(u * 13) if a else 10)
        z, w = fall(u, D + .05, 3.45, .68); g = sc_(e, (2.0 - .16 * min(u, D), -3.1 - .7 * ss(D, D + .4, u), z), .52, (lerp(24, 0, w / 180), w, 24)); ladybird(g)
        z, w = fall(u, D + .16, 5.8 + .2 * math.sin(u * 4 + 1), .62, .5); g = sc_(e, (2.1 + .4 * math.sin(u * 1.8), -2.0 - 2.2 * ss(D, D + .6, u), z), .46, (0, w, 60)); midge(g, 35 + 45 * math.sin(t * 80) if a else 10)
        z, w = fall(u, D + .12, 6.1 + .2 * math.sin(u * 3.3 + 2), .80, .5); g = sc_(e, (-1.0 + .4 * math.sin(u * 1.5), -1.4 - 3.0 * ss(D, D + .6, u), z), .50, (0, w, -50)); bee(g, -fl if a else 12, 1)
        k = ss(D, D + .7, u); cam((lerp(-.6, .2, u / 3.6), lerp(-20.5, -18.6, u / 3.6), lerp(5.6, 7.4, k)), (0, lerp(-.6, -2.2, k), lerp(2.35, 1.15, k)), 58, 2.8, (0, -3.6, 2.6))
SKN = lambda: skin_mat()
class B:   # no mosquitoes, so no new malaria
    d = (3.65, 7.62)
    def set(s, r):
        studio(r, (.45, .55, .66), .55, 3.6); back(r, (.42, .60, .60), (.10, .30, .42))
        def go():
            n, k = 220, 150; x = np.linspace(-11, 11, n); a = np.linspace(-.2, np.pi + .2, k); X, A_ = np.meshgrid(x, a, indexing='ij'); R_ = 5.2 + .35 * np.sin(X * .22 + 1); Y = -R_ * np.cos(A_) * .95; Z = R_ * np.sin(A_) * .62 - 3.2; p = np.stack([X, Y, Z], 2).reshape(-1, 3); nr = unit(np.stack([0 * X, -np.cos(A_), np.sin(A_)], 2).reshape(-1, 3)); p = p + nr * (.05 * noise3(p, .8, 1) + .018 * noise3(p, 3.2, 2))[:, None]; i = np.arange(n * k).reshape(n, k); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); t_ = np.clip(noise3(p, .6, 5) * .5 + .5, 0, 1)[:, None]; c = np.array((.66, .335, .225)) * (1 - .18 * t_) + np.array((.10, .0, .0)) * t_ * .5; return p, f, c
        v, f, c = geo('armskin', go); s.v = v; obj('arm', v, f, mat('skin', skin_mat), c, parent=r); q, d = roots(v, np.concatenate([f[:, :3], f[:, [0, 2, 3]]]), lambda p: p[:, 2] > -1.2, 260, 4); u = np.linspace(0, 1, 9)[None, :, None]; rr = np.random.RandomState(1); bn = unit(d + np.array((.9, 0, 0)) + rr.normal(0, .25, d.shape)); L = rr.uniform(.7, 1.3, len(q))[:, None, None]; P_ = q[:, None] + (d[:, None] * u * (1 - .45 * u) + bn[:, None] * u ** 2 * .75) * L; a, b = tubes(P_, np.tile(.022 * (1 - .9 * u[0, :, 0]) + .002, (len(q), 1)), 6); obj('hair', a, b, mat('ah', lambda: Mat('ah', (.09, .045, .022), rough=.5).m), parent=r)
        light('AREA', (7, -9, 6), (0, 0, 0), 420, (1, .82, .66), 3).parent = r
    def top(s, x, y): i = np.argmin((s.v[:, 0] - x) ** 2 + (s.v[:, 1] - y) ** 2 - .0 * s.v[:, 2] + (s.v[:, 2] < -2.4) * 99); return s.v[i, 2]
    def act(s, r, u, t):
        for i, (x, y, k, a, D, dr) in enumerate(((.1, -1.3, 1.05, -30, 1.12, 1), (-3.0, .8, .85, 40, 1.62, -1), (2.9, 1.2, .85, 25, 2.10, 1), (-.6, 2.6, .75, -60, 2.55, -1))):
            q = max(0, u - D); z = s.top(x, y); fx = x + dr * 1.0 * ss(0, .5, q); ti = 96 * ss(0, .38, q); sl = max(0, q - .75); yy = y - (3.2 * sl ** 2 + .5 * sl); zz = s.top(x + dr * .4, max(-4.6, yy)) if yy > -4.6 else -2.0 - 6 * (sl - 1) ** 2
            if zz < -7: continue
            g = sc_(r, (x + dr * .55 * ti / 96, yy, zz + .42 * k * ti / 96), k, (0, dr * ti, a)); mosquito(g, 22 if q else 22 + 3 * math.sin(t * 9 + i), 1, round(min(1, .25 + u / D) * 6) / 6 if not i else 0)
        cam((lerp(1.2, .4, u / 4), lerp(-14.0, -13.2, u / 4), 6.2), (0, -.2, .75), 50, 2.8, (0, -1.6, .8))
class C:   # morning comes, and the garden is silent
    d = (7.62, 10.58)
    def set(s, r): studio(r, (.62, .56, .60), .46, 4.6, (-13, 5, 6.5), (1, .66, .38)); back(r, (.86, .50, .28), (.16, .34, .60), z0=-6, z1=20); light('AREA', (6, -12, 9), (0, 0, 1), 700, (.75, .85, 1), 5).parent = r; s.L = meadow(5, 26, 2.35)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.2), (0, 0, 10 - 5 * u)); G = lambda x, y: .30 + .70 * smooth(1.9, 2.7, np.hypot(x, (y + 2.2) * 1.1)); slab(e, MEAD, GR, S, 2.0); grass(e, MEAD, G, 34000, S - .06, .42, wind=t * .4); bed(e, s.L, t * .5)
        for fn, x, y, k, a, w in ((lambda g: bee(g, 8, 1), -.35, -3.2, .95, 25, 168), (lambda g: ladybird(g), 1.35, -3.5, .62, 200, 180), (lambda g: butterfly(g, 12), 1.3, -1.7, .80, -30, 176), (lambda g: bee(g, 12, 1), -2.0, -1.9, .62, 140, 185), (lambda g: ladybird(g), -1.7, -3.9, .46, 70, 172), (lambda g: ladybird(g), 2.6, -2.7, .42, 10, 180), (lambda g: midge(g, 10), .35, -4.3, .50, 60, 175), (lambda g: caterpillar(g), .1, -1.9, .42, 50, 90)): fn(sc_(e, (x, y, hz(MEAD, x, y) + dict([(.95, 1.02), (.62, .52 if fn else .5)]).get(k, k * .75) + .02), k, (0, w, a)))
        q = ss(.2, 2.9, u); cam((lerp(.8, -.3, q), lerp(-23, -15.2, q), lerp(9.6, 6.4, q)), (0, lerp(-.4, -2.3, q), lerp(.9, .1, q)), 52, 2.8, (0, -2.8, .2))
def branch(r):
    def go():
        A_ = limb([(-9, .5, -.9), (-4, .3, -.35), (0, .2, -.45), (4, .5, .1), (9, 1.0, 1.6)], [.75, .60, .52, .42, .30], 26); B_ = limb([(4.3, .5, .1), (5.0, .5, 2.0), (5.2, .4, 4.6)], [.30, .20, .10], 16); C_ = limb([(-3, .3, -.3), (-3.8, .9, 1.6), (-4.6, 1.2, 4.2)], [.32, .22, .10], 16); R = np.random.RandomState(4); P_, D = [], []
        for c, n in (((4.4, .2, 5.0), 60), ((-4.0, 1.3, 4.9), 70), ((-4.4, .9, 3.2), 30), ((6.4, .8, 2.6), 24), ((-6.6, .5, .6), 26), ((2.4, 1.6, 6.2), 60), ((-1.6, 1.8, 6.4), 70), ((-5.0, .2, -1.4), 16), ((5.5, .6, .2), 14)): o = R.normal(0, 1, (n, 3)) * (.75, .6, .65); P_.append(np.array(c) + o); D.append(unit(o + (0, -.6, .2)))
        Q, D = np.concatenate(P_), unit(np.concatenate(D) * (1, .7, 1) + (0, 0, -.35)); V, F__, C, o = [], [], [], 0
        for p, d in zip(Q, D):
            v, f, u = petal(R.uniform(.85, 1.25), R.uniform(.42, .58), .16, .60, n=14, k=9); sd = unit(np.cross(d, (0, -1, .3)) + R.normal(0, .3, 3)); sd = unit(sd - d * (sd @ d)); up = np.cross(d, sd); cr = np.exp(-(v[:, 1] / .018) ** 2) * .5; g_ = np.array((.060, .155, .022)) * (1 - (q := R.rand())) + np.array((.17, .30, .045)) * q; V.append(p + v[:, :1] * d + v[:, 1:2] * sd + v[:, 2:] * up); F__.append(f + o); o += len(v); C.append(g_ * (1 + cr + .10 * np.cos(v[:, 0] * 38 - np.abs(v[:, 1]) * 30))[:, None])
        return join([A_, B_, C_]), (np.concatenate(V), np.concatenate(F__), np.concatenate(C))
    (a, b), (v, f, c) = geo('branch', go); obj('br', a, b, mat('bark', barkm), parent=r); obj('lv', v, f, mat('leaf', leafm), c, parent=r)
CH = [(-.62, -.35, 1.0), (.58, -.42, 1.1), (.05, .42, 1.25), (-.02, -.72, .9)]
class D:   # most land birds raise their chicks on insects
    d = (10.58, 13.45)
    def set(s, r): studio(r, (.45, .66, .60), .5, 4.4); back(r, (.40, .62, .30), (.10, .36, .30)); branch(r); nest(empty(r, (-1.1, -.1, -.10)), 1.55, .95)
    def act(s, r, u, t):
        gv = ss(.95, 1.35, u) * (1 - ss(1.75, 2.1, u)); eat = u > 1.6; e = empty(r, (-1.1, -.1, -.10)); near = 1
        for i, (x, y, h) in enumerate(CH): bob = .5 + .5 * math.sin(t * 9 + i * 1.9); o = .75 + .25 * bob if not (eat and i == near) else .15 + .75 * ss(2.2, 2.5, u); chick(empty(e, (x, y, .55 + .06 * bob), (0, 0, (18, -38, 5, 0)[i])), o, h + .12 * bob - .1)
        hop = ss(.0, .45, u); b = empty(r, (lerp(5.2, .86, hop), .10, lerp(3.4, .66, hop) + .5 * math.sin(math.pi * hop)), (lerp(0, 24, gv), 0, -72)); tit(b, .22 if not eat else .75 * abs(math.sin(u * 7)), 0, 10 * gv)
        if u < 1.62:   # the caterpillar hangs across the beak
            bpy.context.view_layer.update(); hm = [o for o in b.children if o.type == 'EMPTY'][0]; p = hm.matrix_world @ Vector((0, -.74, -.03)); g = sc_(r, tuple(p - Vector((0, 0, .06))), .52, (12 * math.sin(t * 9), 0, 18)); caterpillar(g, t * 7)
        cam((lerp(-.3, .3, u / 2.9), lerp(-17.0, -15.4, u / 2.9), 3.6), (.12, 0, 1.45), 50, 2.6, (-.3, -.6, 1.3))
class E:   # one nest can need six thousand caterpillars; today there are none
    d = (13.45, 18.35); N = 6000
    def set(s, r):
        studio(r, sun=4.0); back(r); s.r = r; R = np.random.RandomState(2); v, f, c = geo('catlow', lambda: s.low()); s.me = bpy.data.meshes.new('cl'); o = obj('cl0', v, f, mat('cater', lambda: shell('cater', rough=.45, coat=.3)), c); s.me = o.data; o.hide_render = True; P_ = []; i = 0; rad = 1.95
        while len(P_) < s.N:   # laid out in heaps round the nest, ring by ring
            i += 1; x, y = R.uniform(-4.95, 4.95, 2); q = math.hypot(x, y)
            if q < 1.72 or R.rand() > .35 + .65 * math.exp(-((q - 1.7) / 2.6) ** 2): continue
            P_.append((x, y, q))
        P_ = np.array(P_); lay = {}; Z = []
        for x, y, q in P_: k = (int((x + 6) / .30), int((y + 6) / .30)); n = lay.get(k, 0); lay[k] = n + 1; Z.append(n * .072)
        s.P = np.c_[P_[:, :2], Z, P_[:, 2]]; s.o = []; s.rt = R.uniform(0, 6.28, s.N); s.tl = R.uniform(-.35, .35, (s.N, 2)); s.jt = R.uniform(0, 1, s.N); s.e0 = empty(r, (0, 0, -1.2), (0, 0, 20))
        for i in range(s.N): o = bpy.data.objects.new('c', s.me); bpy.context.collection.objects.link(o); o.parent = s.e0; s.o.append(o)
    def low(s):
        f = P.Field([-.2, -1.0, -.02], [.2, 1.0, .5], .075); G = (.24, .44, .05)
        for i, a in enumerate(np.linspace(-.78, .78, 7)): f.add(f.ell((0, a, .19 + .06 * math.sin(a * 5)), (.155, .16, .165)), .03, G if i else (.42, .22, .05))
        return f.mesh()
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.2), (0, 0, 20)); H = lambda x, y: .06 * np.sin(x * .8) + .05 * np.sin(y * .9); slab(e, H, GR, S, 2.0); grass(e, H, ALL, 20000, S - .06, .22, wind=t); nest(empty(e, (0, 0, 0)), 1.5, .9); gone = ss(3.25, 3.65, u)
        for i, (x, y, h) in enumerate(CH): b = .5 + .5 * math.sin(t * 9 + i * 1.9); chick(empty(e, (x, y, .5 + .05 * b * (1 - gone)), (0, 0, (18, -30, 5, 0)[i] - 20)), lerp(.7 + .3 * b, .25 + .75 * ss(4.1, 4.4, u) * b, gone), h + (.1 * b - .05) * (1 - gone) - .25 * gone)
        T0 = 1.0; k = (s.P[:, 3] - 1.7) / 4.6 * .95 + s.P[:, 2] * .6 + s.jt * .25
        for i, o in enumerate(s.o):
            a = u - T0 - k[i]; g = pop(0, .28, a) * (1 - ss(3.18 + s.jt[i] * .22, 3.32 + s.jt[i] * .22, u)); o.hide_render = bool(g <= .01)
            if g > .01: o.location = (s.P[i, 0], s.P[i, 1], s.P[i, 2] + .04 + 1.6 * max(0, 1 - a / .28) ** 2); o.rotation_euler = (s.tl[i, 0], s.tl[i, 1], s.rt[i] + .12 * math.sin(t * 6 + i)); o.scale = (g * .27,) * 3
        q = ss(.5, 2.3, u); q2 = ss(3.5, 4.7, u); D_ = lerp(lerp(17, 35.5, q), 20, q2); cam((0, -D_ * .86, D_ * .56), (0, 0, lerp(lerp(.2, .1, q), .4, q2)), 50, 3, (0, -1.5, .5))
class F_:   # spring comes, the flowers open, and nobody visits
    d = (18.35, 22.2)
    def set(s, r): studio(r); back(r); s.L = meadow(11, 34, 0); R = np.random.RandomState(3); s.o = R.uniform(0, .5, 60)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.3), (0, 0, 22 - 5 * u)); slab(e, MEAD, GR, S, 2.0); grass(e, MEAD, lambda x, y: 0 * x + lerp(.45, 1, ss(0, .9, u)), 34000, S - .06, .50, wind=t); bed(e, s.L, t, lambda i, x, y: lerp(.0, 1, ss(.65 + s.o[i], 1.25 + s.o[i], u))); cotton(empty(r, (-3.0 + .3 * u, 6, 6.6)), 1, .72); cotton(empty(r, (3.6 + .2 * u, 7, 7.6)), 2, .6)
        q = ss(1.7, 3.6, u); cam((lerp(0, 1.0, q), lerp(-34.5, -21, q), lerp(14.8, 9.4, q)), (0, lerp(0, -.8, q), lerp(.7, .75, q)), 50, 2.8, (0, -2, 1.4))
def wood_top(r, c=(.17, .095, .045)):
    def m(): q = Mat('table', c, rough=.55); q.mul(q.ramp(q.noise(.9, 5, .65, .8, stretch=(4, .22, 1)), [(.32, (.50, .44, .40)), (.62, (1.3, 1.22, 1.12))])); q.bump(q.noise(3, 4, .6, stretch=(5, .2, 1)), .35, .03); return q.m
    for i in range(-5, 6): v, f = block((3.0, 40, .6), 5 + i, 8, .03, .01); obj('tb', v + (i * 3.06, 0, -.32), f, mat('table', m), parent=r)
class G_:   # say goodbye to chocolate
    d = (22.2, 24.28)
    def set(s, r): studio(r, (.55, .50, .46), .45, 4.0, (-9, 7, 12), (1, .82, .62)); wood_top(r); f = foil(empty(r, (0, 0, .02)), 6.4, 8.8); light('AREA', (6, -8, 8), (0, 0, 0), 330, (.75, .85, 1), 4).parent = r
    def act(s, r, u, t):
        R = np.random.RandomState(4); o = {(i, j): n for n, (i, j) in enumerate((int(a) % 4, int(a) // 4) for a in R.permutation(24))}; T = lambda i, j: .52 + o[i, j] * .052; chocolate(empty(r, (0, 0, .20), (0, 0, 0)), 4, 6, 1.22, lambda i, j: ss(0, .16, u - T(i, j)), .36)
        C_ = np.random.RandomState(7); n = 46; k = ss(1.0, 1.7, u); v, f = block((1, 1, 1), 3, 4, .3, .2); s_ = C_.uniform(.03, .11, n) * k; p = np.stack([C_.uniform(-2.2, 2.2, n), C_.uniform(-3.3, 3.3, n), 0 * s_ + .14 + s_ * .4], 1)
        if k > 0: obj('crumb', (v[None] * s_[:, None, None] + p[:, None]).reshape(-1, 3), (f[None] + (np.arange(n) * len(v))[:, None, None]).reshape(-1, f.shape[1]), mat('choc', beanm), parent=r)
        cam((lerp(-.6, .5, u / 2), lerp(-13.2, -12.2, u / 2), 14.6), (0, -.1, .1), 46, 3.2)
class H_:   # cocoa flowers need tiny flies, the size of a pinhead
    d = (24.28, 28.25)
    def set(s, r):
        studio(r, (.42, .60, .46), .55, 4.2); back(r, (.16, .34, .12), (.03, .13, .06)); L = limb([(-12, 1.2, 6.0), (-5, 1.0, 5.2), (1, .9, 5.0), (12, 1.4, 5.6)], [1.5, 1.35, 1.25, 1.15], 40); obj('br', L[0] + (.10 * noise3(L[0], 1.4, 2))[:, None] * unit(L[0] - (0, 1, 5.2)), L[1], mat('bark', barkm), parent=r); pod(sc_(r, (-4.0, 1.0, 4.2), 1.55)); pod(sc_(r, (4.7, 2.6, 4.4), 1.35), c=(.46, .42, .05), seed=2); light('AREA', (6, -10, 2), (0, 0, 1), 520, (1, .85, .65), 4).parent = r
        for x, y, k, a in ((-1.55, -.2, .62, 20), (3.1, .3, .60, 50), (2.0, 1.4, .5, 0)): cocoaflower(sc_(r, (x, y, 4.05 - 1.55 * k + .2), k, (6, 0, a)))
    def act(s, r, u, t):
        sw = 2.2 * math.sin(t * 1.5); f = sc_(r, (.55, -1.35, 1.15), 1.75, (-12, sw, 12)); cocoaflower(f); bpy.context.view_layer.update(); p1 = np.array(f.matrix_world @ Vector((0, .10, 1.55))); v, q = limb([tuple(p1), tuple(p1 * .55 + np.array((.7, .1, 4.8)) * .45 + (-.04, -.22, .12)), (.8, .5, 5.0)], [.080, .095, .16], 14); obj('stk', v, q, mat('stk', lambda: Mat('stk', (.50, .20, .14), rough=.6).m), parent=r); k = ss(.55, 1.55, u); b = ss(2.25, 2.75, u); walk = .06 * math.sin(t * 5) * (k >= 1); p = V3((4.2, -5.5, 3.4), (.62, -2.62, 1.63), k); p = np.array(p) + (0, 0, .30 * math.sin(math.pi * k)) + (.2 * math.sin(u * 9) * (1 - k), 0, .2 * math.sin(u * 7) * (1 - k)); g = sc_(r, tuple(p + (walk, 0, 0)), .40, (lerp(0, 16, k), 0, lerp(-60, -30, k))); midge(g, 30 + 50 * math.sin(t * 90) if k < 1 else 12 + 6 * math.sin(t * 5))
        pn = sc_(r, V3((-4.2, -6, .2), (-.55, -3.0, 1.95), b), .40, (0, 28, 0)); q = b * 1
        if b > 0: pin(pn, 9)
        z = ss(1.5, 2.6, u); cam((lerp(.4, .1, z), lerp(-15.5, -10.4, z), lerp(1.6, 2.6, z)), (lerp(.1, .05, z), lerp(0, -2.4, z), lerp(1.3, 1.45, z)), 50, lerp(2.6, 4.0, z), (.3, -2.6, 1.7))
class I_:   # wheat, rice and corn don't need insects
    d = (28.25, 32.32)
    def set(s, r): studio(r); back(r); s.r = r
    def act(s, r, u, t):
        FLAT = lambda x, y: .05 * np.sin(x * 1.3) + .04 * np.sin(y * 1.5)
        for i, (kd, x, y, n, h, a, w) in enumerate((('wheat', -2.9, -1.4, 900, 2.0, 1.10, 'Wheat'), ('rice', 2.9, -1.4, 620, 1.8, 1.45, 'Rice'), ('corn', 0, 4.1, 64, 3.5, 2.00, 'Corn'))):
            e = empty(r, (x, y, -2.0 + .9 * (i == 2)), (0, 0, 28)); k = max(.03, pop(a - .85, a + .05, u)); slab(e, FLAT, lambda X, Y, Z: np.tile(np.array((.20, .115, .055)), X.shape + (1,)), 2.35, 1.3, 90, 3 + i, 26); patch(e, kd, FLAT, 2.25, n, t, 4 + i, h, k)
            if kd == 'rice': v = np.array([(-2.30, -2.30, .10), (2.30, -2.30, .10), (2.30, 2.30, .10), (-2.30, 2.30, .10)], float); obj('pad', v, np.array([[0, 1, 2, 3]]), mat('water', waterm), parent=e)
        cotton(empty(r, (-3.6 + .3 * u, 11, 9.6)), 1, .8); cam((0, lerp(-32, -30, u / 4), 13.4), (0, .8, .85), 50, 3.2, (0, -1, 0))
def cowpasture(r, e, t, G=None): slab(e, MEAD, GR, S, 2.0); grass(e, MEAD, G or ALL, 34000, S - .06, .36, wind=t)
class J:   # look down: cow dung, and nothing is cleaning it up
    d = (32.32, 35.2)
    PT = [(-1.1, -3.2, .86, 1), (1.9, -3.5, .66, 2), (3.4, -1.4, .60, 3), (-3.6, -1.6, .66, 4), (-3.4, 2.9, .6, 5), (3.3, 3.4, .6, 6)]
    def set(s, r): studio(r); back(r)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.3), (0, 0, 16 - 3 * u)); G = lambda x, y: np.minimum.reduce([smooth(k * .92, k * 1.12, np.hypot(x - a, y - b)) for a, b, k, _ in s.PT]); cowpasture(r, e, t, G)
        for a, b, k, sd in s.PT: pat(empty(e, (a, b, hz(MEAD, a, b) - .03), (0, 0, sd * 50)), k, 0, sd)
        gz = ss(.0, .5, u); cow(sc_(e, (.9, 1.0, hz(MEAD, .9, 1.0) - .04), .74, (0, 0, -62)), gz, 0, t); q = ss(.45, 1.35, u); c_ = np.array((-1.25, -2.85)); cam((lerp(0, -1.0, q), lerp(-31, -15.5, q), lerp(12, 9.8, q)), (lerp(0, -.75, q), lerp(0, -2.3, q), lerp(.9, -.55, q)), 50, 2.8, (0, -2.2, 0)); cotton(empty(r, (-3.4 + .2 * u, 7, 7.0)), 2, .7)
RED_ = np.array((.40, .125, .042))
class K:   # in Australia it could lie there for months, even years
    d = (35.2, 41.2)
    def set(s, r): back(r, (.86, .56, .30), (.12, .40, .72)); w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (.55, .62, .74, 1); w[1].default_value = .45; bpy.context.scene.view_settings.exposure = 1.0; bpy.context.scene.view_settings.look = 'AgX - Punchy'; R = np.random.RandomState(8); s.P = [(-.4, -2.7, .95, 1, -9)]; s.R = R
    def pats(s):
        R = np.random.RandomState(8); L = [(-.3, -2.6, 1.0, 1, -9)]; T = []
        while len(L) < 17:
            x, y, k = R.uniform(-4.4, 4.4), R.uniform(-4.4, 4.4), R.uniform(.45, .72)
            if all(math.hypot(x - a, y - b) > (k + q) * 1.08 for a, b, q, _, _ in L) and math.hypot(x - 2.9, y - 2.6) > .8 and math.hypot(x + 3.2, y - 3.4) > .7: L.append((x, y, k, len(L) % 6 + 1, 2.1 + .15 * len(L)))
        return L
    def act(s, r, u, t):
        k = ss(2.6, 5.6, u); day = .9 * max(0, u - 1.9) + .40
        for h_ in (0, .5): q = (day + h_) % 1.0; sun = math.pi * (.14 + .72 * q); light('SUN', (-14 * math.cos(sun), -7, 16 * math.sin(sun)), (0, 0, 0), .15 + 4.0 * math.sin(math.pi * q) ** 2, (1, .80 + .1 * math.sin(sun), .52 + .25 * math.sin(sun)), .05).parent = r   # two suns that take turns: the days race by without flashes
        L = s.pats(); e = empty(r, (0, 0, -1.3), (0, 0, 20 - 2 * u)); H = MEAD; GG = lambda x, y: np.minimum.reduce([smooth(a[2] * .95, a[2] * 1.25, np.hypot(x - a[0], y - a[1])) if u > a[4] else 0 * x + 1 for a in L]) * (.16 + .62 * smooth(.0, .5, n2(x, y, .7, 3) + .1)); slab(e, H, lambda x, y, z: RED_ * (1 + .12 * np.sin(x * 2 + y * 3))[..., None], S, 2.0); g = np.array((.24, .20, .055)); grass(e, H, GG, 26000, S - .06, .40, wind=t, c0=tuple(lerp(np.array((.12, .15, .03)), g * .7, k)), c1=tuple(lerp(np.array((.36, .38, .08)), g * 2.1, k)))
        for a, b, sz, sd, T in L:
            if u > T: z = pop(T, T + .3, u) if T > 0 else 1; age = (0 if u < 1.9 else ss(1.9, 4.2, u)) if T < 0 else ss(T + .2, T + 2.0, u); dy = round(age * 12) / 12; mk = 'pat%d' % round(dy * 12); pat(sc_(e, (a, b, hz(H, a, b) - .03), z, (0, 0, sd * 50)), sz, dy, sd)
        for x, y, sd, sz in ((2.9, 2.6, 2, 1.1), (-3.2, 3.4, 5, 1.0)): j, v, f, c = jungle(empty(e, (x, y, hz(H, x, y) - .05)), sd, sz, (.105, .150, .060)); obj('leaf', v, f, mat('leaf', leafm), c, parent=j)
        z = ss(.4, 1.9, u); q2 = ss(3.4, 5.6, u); D_ = lerp(lerp(32, 19, z), 34, q2); cam((0, -D_ * .90, D_ * .47), (0, lerp(lerp(0, -1.9, z), 0, q2), lerp(lerp(.7, -.6, z), .4, q2)), 50, 3, (0, -2.4, -.8))
class L_:   # more than a billion insects for every one of us, working for free
    d = (41.2, 45.88)
    def set(s, r):
        studio(r); back(r); s.r = r; s.K = []
        for nm, fn in (('b', bee), ('l', ladybird), ('d', dungbeetle)): s.K.append(nm)
        def low(kd):   # simple bodies: they are the size of a pea in the picture
            f = P.Field([-.8, -1.2, -.02], [.8, 1.3, 1.1], .085)
            if kd == 0: f.add(f.ell((0, -.28, .5), (.46, .45, .44)), .1, (.70, .38, .03)); f.add(f.ell((0, .50, .48), (.52, .68, .47)), .1, (.022, .016, .012)); f.add(f.ell((0, -.83, .45), (.32, .22, .28)), .05, (.022, .016, .012)); f.tint(np.abs(f.y - .36) - .12, (.70, .38, .03), .06); f.tint(.95 - f.y, (.72, .66, .54), .08)
            elif kd == 1: f.add(np.maximum(f.ell((0, .08, .12), (.78, .78, .70)), .06 - f.z), .04, (.64, .025, .010)); f.add(f.ell((0, -.68, .28), (.44, .24, .25)), .03, (.012, .010, .009)); [f.tint(np.hypot(f.x - x, f.y - y) - .15, (.012, .010, .009), .05) for x, y in ((.36, -.1), (-.36, -.1), (.3, .4), (-.3, .4), (0, .1))]
            elif kd == 2: f.add(np.maximum(f.ell((0, .25, .2), (.55, .80, .55)), .06 - f.z), .04, (.020, .10, .055)); f.add(f.ell((0, -.62, .28), (.40, .32, .28)), .03, (.012, .05, .035))
            else: f.add(f.ell((0, -.2, .4), (.30, .42, .32)), .05, (.10, .06, .035)); f.add(f.ell((0, .42, .38), (.25, .50, .24)), .05, (.16, .09, .045)); f.add(f.ell((0, -.72, .38), (.26, .2, .22)), .03, (.30, .05, .03))
            v, q, c = f.mesh(); lg = [[(s_ * .3, y, .3), (s_ * .75, y * 1.2, .35), (s_ * .95, y * 1.4, .0)] for s_ in (-1, 1) for y in (-.45, 0, .5)]; a, b = tubes(np.array(lg, float), np.tile([.06, .05, .03], (6, 1)), 5); T = [(v, q, c), (a, np.concatenate([b[:, [0, 1, 2]], b[:, [0, 2, 3]]]) , np.tile((.012, .010, .009), (len(a), 1)))]; return np.concatenate([x[0] for x in T]), np.concatenate([T[0][1], T[1][1] + len(v)]), np.concatenate([x[2] for x in T])
        s.me = []
        for k in range(4): v, f, c = geo(('low', k), lambda: low(k)); o = obj('m%d' % k, v, f, mat('lowb', lambda: shell('lowb', rough=.28, coat=.7)), c); o.hide_render = True; s.me.append(o.data)
        v, f = wing_geo(1.35, .55)[0]; w = np.concatenate([v * (1, 1, 1) + (.18, -.1, .85), v * (-1, 1, 1) + (-.18, -.1, .85)]); o = obj('wm', w, np.concatenate([f, f + len(v)]), mat('wing', wingm)); o.hide_render = True; s.wm = o.data
        n = 5200; R = np.random.RandomState(6); s.th = R.uniform(0, 6.283, n); s.h = np.minimum(1.25, R.beta(1.1, 2.1, n) * 1.35); s.rr = R.normal(0, 1, n); s.kd = R.choice([0, 0, 1, 2, 3], n); s.sz = R.uniform(.085, .15, n); s.sp = R.uniform(.75, 1.25, n); s.tl = R.uniform(-.5, .5, (n, 2)); s.e0 = empty(r, (0, 1.35, -1.4)); s.o = []
        for i in range(n):
            o = bpy.data.objects.new('i', s.me[s.kd[i]]); bpy.context.collection.objects.link(o); o.parent = s.e0; w = bpy.data.objects.new('w', s.wm) if s.kd[i] in (0, 3) else None
            if w: bpy.context.collection.objects.link(w); w.parent = o
            s.o.append((o, w))
    def act(s, r, u, t):
        e = empty(r, (0, 0, -1.4), (0, 0, 0)); slab(e, MEAD, GR, S, 2.0); grass(e, MEAD, ALL, 30000, S - .06, .32, wind=t); g = sc_(e, (0, -3.3, hz(MEAD, 0, -3.3) + 4.28), .42, (0, 0, 0)); lk = ss(.6, 1.2, u); a = .5 * math.sin(u * 2.0)
        mo = M('neutral', F('awe', open=.35) if 'awe' in getattr(P, 'MOODS', {}) else F('dread', open=.35, brow_in=0), lk); londoner(g, blink(mo, u, (.5, 2.6)), [((-1.75, -1.1, -4.6 + 1.1 * lk), (-.5, .5, -1)), ((1.75, -1.1, -4.6 + 1.1 * lk), (.5, .5, -1))], [(OPEN, aim((-.4, -.7, .1), (.2, .2, 1))), (OPEN, aim((.4, -.7, .1), (-.2, .2, 1)))], [((-.55, .1, -10.0), (0, -1, 0)), ((.55, .1, -10.0), (0, -1, 0))], cloth=(.62, .60, .55), hose=(.050, .10, .24), hair=(.40, .16, .030, 900), hcol=(.030, .017, .010), cuffs=0, buttons=0, band=0, headkw=dict(rot=(-16 * lk, 0, 24 * a), gaze=(10 * a, 10 * lk), dirt=0), body=dict(skirt=0, sleeve=.18))
        k0 = ss(.0, 1.7, u)
        for i, (o, w) in enumerate(s.o):   # a slow whirl of insects round one person
            ap = (u - .15 - 1.5 * s.h[i] - .3 * (s.sp[i] - .75)) / .5; q = min(1, max(0, ap)); o.hide_render = bool(q <= 0)
            if w: w.hide_render = bool(q <= 0)
            if q <= 0: continue
            hh = .25 + 7.2 * s.h[i]; R_ = 2.55 + .75 * math.sin(s.h[i] * 7 + .8) * .5 + .85 * s.h[i] + .42 * s.rr[i]; R_ = max(.9, R_ - .35) * lerp(1.7, 1, q); th = s.th[i] + s.sp[i] * (.95 - .25 * s.h[i]) * t; x, y = R_ * math.cos(th), R_ * math.sin(th); o.location = (x, y, hh + .12 * math.sin(t * 3 + i)); o.rotation_euler = (s.tl[i, 0], s.tl[i, 1], th + math.pi); o.scale = (s.sz[i] * q,) * 3
            if w: w.scale = (1, 1, 1 + 3.0 * math.sin(t * 60 + i))
        cam((0, lerp(-23.5, -31.5, ss(.3, 2.4, u)), lerp(6.0, 9.5, ss(.3, 2.4, u))), (0, 0, lerp(2.4, 2.3, ss(.3, 2.4, u))), 50, 3, (0, -2.4, 1.5))
class M_:   # next time one lands on you, maybe say thank you
    d = (45.88, 50.6)
    def set(s, r): studio(r, (.55, .62, .60), .5, 4.4, (-9, -10, 14), (1, .84, .64)); back(r, (.62, .66, .28), (.12, .42, .52), z0=-8, z1=14); s.L = meadow(21, 40, 0, 10, (1.0, 1.6)); g = empty(r, (0, 13, -7.6)); [flower(g, k, (x * 1.0, y * .5, 0), h * 2.2, sz * 1.25, 1, sd, 0, (30, 0)) for k, x, y, h, sz, sd in s.L]; hl = lambda x, y: .5 * np.sin(x * .35 + 1) + .35 * np.sin(y * .4); g2 = empty(r, (0, 15.2, -6.7)); slab(g2, hl, GR, 14, 2.0); grass(g2, hl, ALL, 60000, 13.9, 1.7, w=.05)
    def act(s, r, u, t):
        k = ss(.15, 1.35, u); br = .05 * math.sin(t * 1.8); h = sc_(r, (.9, .2, -2.3 + br), 3.1, (0, -58, 0)); v, f, c = P.hand(curl=(.05, .42, .56, .66), thumb=.32, spread=.05, side=1, h=.010, dirt=.0, lines=0); hd = empty(h, (0, 0, 0), (0, 0, 0)); hd.rotation_euler = (0, 0, math.radians(90)); obj('hand', v, f, mat('skin', skin_mat), c, parent=hd); f_ = P.Field([-.6, -.6, -3.6], [.6, .6, .4], .03); f_.add(f_.path([(0, 0, .02), (0, .0, -1.0), (0, .05, -3.4)], [.165, .22, .33]), .1, P.SKIN); v, q, c = geo('fa', lambda: f_.mesh()); obj('fore', v, q, mat('skin', skin_mat), c, parent=hd)
        s.hd = hd; bpy.context.view_layer.update(); tip = np.array(hd.matrix_world @ Vector(s.TIP)) + np.array((.12, 0, .25)); st = np.array((-4.5, -3.0, 5.2)); tip = tip + (0, -.22, 0); p = st + (tip - st) * k + np.array((0, 0, .9)) * math.sin(math.pi * k) + np.array((.25 * math.sin(u * 8), 0, .2 * math.sin(u * 11))) * (1 - k); fl = k < 1; g = sc_(r, tuple(p), .80, (lerp(8, -26, k), 0, lerp(70, -62, ss(.75, 1, k)))); bee(g, 30 + 45 * math.sin(t * 95) if fl else (20 + 4 * math.sin(t * 6)) , 1 if k < .82 else 0); z = ss(1.4, 4.4, u); cam((lerp(0, -.8, z), lerp(-16.5, -13.2, z), lerp(2.2, 2.6, z)), (lerp(-.2, -.95, z), 0, lerp(.55, .75, z)), 50, 2.4, tuple(tip + (0, -.3, .5)))
    TIP = (-.24, -.02, .98)
SHOTS = [A, B, C, D, E, F_, G_, H_, I_, J, K, L_, M_]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
