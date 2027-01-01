"""The country under the North Sea, shot by shot, printed as woodblocks (wood.py). Sources: Norfolk Heritage Explorer MNF11171 (the point from the Leman and Ower Banks, trawler Colinda, September 1931, in a lump of peat; radiocarbon 11,740 +- 150 = more than 13,000 years old); Archaeology Magazine, Mapping a Vanished Landscape (freshwater peat, rivers, birch, deer); Hijma et al., Nature 2025 (peaks of about a metre a century); Walker et al., Antiquity 2020 (Storegga tsunami about 8,150 years ago, part of the land probably survived it, gone by about 7,000 years ago). Map: measured heights and depths (Terrarium tiles)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from lost import *
from mathutils import Euler
WOOD = 1; KW = {}
mo = lambda m, u, bl: blink(F(m) if isinstance(m, str) else m, u, bl)
NC = [(-22, 30, 26, 2.2), (-10, 24, 34, 1.7), (24, 27, 22, 1.8)]
def night(r, k=1, moon=(13, 36, 8)): sun(r, 3.2, (-10, -9, 12), (.80, .90, 1), .5); sky(r, NIGHT, 0, 60); moon and disc(r, *moon, MOON); cloud(r, NC, (.10, .19, .27))
SKIP = dict(cap=(.030, .036, .060), tie=None, coat=(.46, .27, .045), hose=(.10, .10, .11), hair=(.42, .12, .028, 1300), hcol=(.22, .20, .18), brd=(.42, 1100), who=dict(age=1.0, nose=1.2, fat=.3))
class A:   # In 1931: a sailing trawler at night
    d = (0, 1.95)
    def set(s, r): pr(fog=((.16, .27, .33), 40, 170, .8)); night(r)
    def act(s, r, u, t):
        k = u / 1.95; H = wsea(r, t, y0=-12); e = empty(r, (lerp(5.5, 2.0, k), 27, 2.4 + .3 * math.sin(t * 1.5)), (2 * math.sin(t * 1.1), 2.4 * math.sin(t * 1.4 + 1), 14)); smack(e, t); lamp(e, (-1, -2.8, .2), 1.4, 0); lines(e, [np.array([(12.5, -1.5, 1.2), (17, -4, -.8), (23, -8, -3.5)])], .07, flat('rope', (.30, .20, .10))); cam((lerp(-1.5, .5, k), -19, lerp(5.2, 6.2, k)), (0, 14, lerp(8.8, 9.2, k)), 33)
class B:   # a fishing net comes up
    d = (1.95, 3.85)
    def set(s, r): pr(fog=((.16, .27, .33), 40, 170, .8)); night(r, moon=(-14, 40, 8))
    def act(s, r, u, t):
        k = ss(-.35, 1.5, u); wsea(r, t, -3.4, -13); z = lerp(-9.5, -.6, k); g = empty(r, (0, 0, 14), (0, 3.2 * math.sin(t * 2.5), 0)); netting(g, (0, 0, z - 15), (4.7, 2.9), 13, t); lines(g, [np.array([(0, 0, 8), (0, 0, z - 2)])], .13, flat('rope', (.60, .48, .30)))
        e = empty(g, (0, 0, z - 15 + 5.6), (0, 10, 20)); e.scale = (.88,) * 3; lump(e); R = np.random.RandomState(3); fishes(g, [((R.uniform(-2.0, 2.0), R.uniform(-1.6, -.4), z - 15 + R.uniform(.9, 3.0)), R.uniform(0, 360), R.uniform(1.0, 1.4)) for i in range(9)])
        b, f = ico(1, 2); n = 110; q = R.rand(n, 4); f_ = (q[:, 3] + u * .9) % 1; p = np.stack([(q[:, 0] - .5) * 7, (q[:, 1] - .5) * 3 - 1.6, z - 1 + 5 * q[:, 2] - 15 * f_ ** 2], 1); p = p[p[:, 2] > -3.4]; len(p) and lit(many(r, 'drip', [(b * (.055, .055, .17) + a, f) for a in p], glow(FOAM, 1))); ripples(r, (0, -.5, -3.0), 4, t, 3.0, 1.6, z=.3, sq=.8); cam((lerp(-1.0, .5, k), -21, lerp(1.4, 3.0, k)), (0, 0, lerp(1.0, 2.8, k)), 34)
class C:   # a hunter's weapon
    d = (3.85, 5.42)
    def set(s, r): pr(); sun(r, 3.4, (-10, -9, 9), (.95, .95, 1), .5); sky(r, NIGHT, -10, 50); disc(r, 3, 17, 22, MOON)
    def act(s, r, u, t):
        k = ss(-.2, .8, u); e = empty(r, (lerp(1.7, 1.2, k), 0, lerp(-3.4, -.9, k)), (0, -4 + 1.5 * math.sin(t * 2), 0)); e.scale = (4.0,) * 3; v, f, c = geo('hc', lambda: P.hand(curl=(.74, .76, .78, .80), thumb=.95, spread=.05, side=1, skin=(.62, .37, .25), dirt=0, lines=0, h=.016)); h = empty(e, (0, 0, 0), (0, 0, 0)); obj('hand', v, f, mat('skin', skin_mat), c, parent=h); cloth_arm(h, (0, .03, -.10), (.55, .3, -3.0), .30, .42, (.46, .27, .045), 2)
        g = empty(h, (.52, -.30, .60), (0, 180 + 52, 0)); g.scale = (.36,) * 3; q = empty(g, (0, 0, 0), (180, 0, 0)); point(q); cam((lerp(.9, -.5, k), -24, 3.0), (-.6, 0, lerp(2.4, 3.6, k)), 38)
class D:   # the skipper breaks open a lump of peat
    d = (5.42, 7.98)
    def set(s, r):
        pr(fog=((.12, .21, .28), 30, 140, .7)); sun(r, 2.8, (-9, -11, 13), (.85, .92, 1), .5); sky(r, NIGHT, 0, 60); disc(r, -15, 40, 7, MOON); cloud(r, NC, (.10, .19, .27)); planks(r, -20, 20, -14, 9); box(r, (0, 9.4, 2.0), (44, .5, 4.6), flat('bul', (.030, .036, .050)), 2, .05); box(r, (0, 9.2, 4.5), (44, 1.0, .5), flat('rail', (.52, .40, .22)), 3, .05); lamp(r, (-5.6, 3.5, 0), 2.0, 900)
        for x in (-13, -2, 9): box(r, (x, 9.0, 2.0), (.8, .5, 4.4), flat('bul2', (.10, .11, .13)), 3, .05)
    def act(s, r, u, t):
        wsea(r, t, .5, 12); hit = .88; k = ss(.05, .62, u) - ss(.66, hit, u); br = ss(hit, hit + .30, u); z = 2.2 * k - .5 * br; w = flat('shaft', (.46, .30, .13)); g = empty(r, (.2, -1.9, 0), (0, 11, 0)); beam(g, (0, 0, 5.0 + z), (0, 0, 11.0 + z), .30, m=w, n=8); beam(g, (-.75, 0, 11.0 + z), (.75, 0, 11.0 + z), .30, m=w, n=8); v, f = block((1.9, .14, 2.8), 3, 8, .3, .01); obj('bl', v + (0, 0, 3.7 + z), f, flat('steel', (.22, .24, .27), .4), parent=g)
        W2 = lambda q: (lambda w_: tuple((mm.inverted() @ w_)))(Vector((.2 + math.sin(math.radians(11)) * q, -1.9, math.cos(math.radians(11)) * q))); mm = Matrix.Translation((-1.0, 1.7, 10.5 + .25 * k - .2 * br)) @ Euler((math.radians(5 + 4 * br), 0, math.radians(24))).to_matrix().to_4x4(); HL = tuple(np.array(W2(9.8 + z)) + (-.45, .1, 0)); HR = tuple(np.array(W2(7.2 + z)) + (.45, .1, 0))
        m = empty(r, (-1.0, 1.7, 10.5 + .25 * k - .2 * br), (5 + 4 * br, 0, 24)); chap(m, mo(M(F('neutral', squint=.4, brow_in=-.1), F('neutral', brow_in=.08, lid_up=.55), br), u, (1.6,)), [(HL, (-1, .2, -.4)), (HR, (1, .2, -.5))], [(FIST, aim((.9, -.45, .05), (.4, .9, 0))), (FIST, aim((-.9, -.45, .05), (-.4, .9, 0)))], rot=(14, 0, -10), gaze=(4, -14), **SKIP)
        q = .55 * br; a = empty(r, (.2 - q, -2.2, 2.35), (0, -5 * br, 0)); b = empty(r, (.2 + q, -2.2, 2.35), (0, 6 * br, 0)); (lump(a, -1), lump(b, 1)) if u > hit else lump(empty(r, (.2, -2.2, 2.35))); R = np.random.RandomState(2); bb, f = ico(1, 2); T_ = u - hit
        if T_ > 0: V = [(bb * R.uniform(.10, .26) + np.array((.2 + R.uniform(-3, 3) * T_ * 2, -3.4 - R.uniform(0, 3) * T_ * 2, max(.15, 4.4 + R.uniform(2, 6) * T_ - 14 * T_ ** 2))), f) for i in range(26)]; many(r, 'crumb', V, flat('crumb', tuple(PEAT * 1.3)))
        cam((lerp(-3.5, -1.5, u / 2.56), -25, 10.0), (0, 0, 7.6), 36)
class E_:   # inside: a barbed point, carved from antler
    d = (7.98, 11.5)
    def set(s, r): pr(); sun(r, 3.0, (-8, -9, 14), (1, .96, .90), .5); planks(r, -30, 30, -12, 60); lamp(r, (-.6, 9.0, 0), 1.9, 1200); sky(r, NIGHT, 0, 60)
    def act(s, r, u, t):
        k = ss(.05, 1.0, u); a = empty(r, (-3.0 - .4 * k, 0, 2.35), (0, 0, 4)); a.scale = (1.15,) * 3; lump(a, -1); b = empty(r, (-3.0 + .3 + 7.4 * k, 0, 2.35 - .1 * k), (0, 14 * k, -8 * k)); b.scale = (1.15,) * 3; b.location.x += 0; lump(b, 1); p = empty(r, (-3.0 - .4 * k - 1.2, -.55, 2.9), (16, -9, -6)); p.scale = (1.25,) * 3; point(p); z = ss(.9, 3.5, u); R = np.random.RandomState(4); bb, f = ico(1, 2); many(r, 'crumb', [(bb * R.uniform(.06, .22) * (1, 1, .7) + (R.uniform(-3.4, 3.4), R.uniform(-4, .6), .08), f) for i in range(60)], flat('crumb', tuple(PEAT * 1.3)))
        q = 1.7 + 0 * u; sp = ss(1.3, 1.6, u) * (1 - ss(2.2, 2.5, u)); cam((lerp(-1.2, .6, z), lerp(-20, -12.5, z), lerp(13.5, 9.5, z)), (lerp(-.3, .1, z), 0, lerp(2.0, 2.7, z)), 40)
def marsh(x, y): return -.9 + 2.2 * smooth(16, 44, y) + .5 * np.sin(x * .08) * smooth(12, 30, y)
class F_:   # peat like this grows in marshes
    d = (11.5, 14.02)
    def set(s, r):
        pr(fog=((.74, .60, .44), 36, 135, .8)); sun(r, 3.6, (-9, -8, 12)); sky(r, DAWN, 0, 56); disc(r, 11, 31, 6.5); cloud(r, [(-14, 24, 30, 1.6), (18, 20, 26, 1.4)], (.80, .66, .46)); ground(r, marsh, meadow, y=(-5, 120)); [birch(r, (x, y, float(marsh(np.array(x * 1.), np.array(y * 1.))) - .2), h, i) for i, (x, y, h) in enumerate([(-15, 38, 20), (-9.5, 46, 23), (14, 50, 22), (19, 42, 19), (3, 60, 21)])]; [pine(r, (x, 74, 1), h, i) for i, (x, h) in enumerate([(-26, 14), (-19, 17), (-5, 13), (10, 16), (27, 15)])]
        X, Z = np.meshgrid(np.linspace(-24, 24, 300), np.linspace(-20, -.35, 170), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1); n = noise3(p, .18, 2).reshape(X.shape) * .7; b = Z + n; C = np.where((b > -1.7)[..., None], (.10, .22, .20), np.where((b > -2.5)[..., None], (.20, .20, .06), np.where((np.sin(b * 2.6) > .35)[..., None], PEAT * 2.6, np.where((np.sin(b * 2.6 + 1) < -.6)[..., None], PEAT * 1.0, PEAT * 1.7)))); v, f = grid(X, 0 * X - 5, Z); obj('cut', v, f, vcol('ground', .95), C.reshape(-1, 3), parent=r); R = np.random.RandomState(6); L = []
        for i in range(120): x, z = R.uniform(-13, 13), R.uniform(-15, -3); a = R.uniform(-.5, .5); l = R.uniform(.3, 1.0); L.append(np.array([(x - l * math.cos(a), -5.06, z - l * math.sin(a)), (x, -5.06, z + .06), (x + l * math.cos(a), -5.06, z + l * math.sin(a))]))
        lines(r, L, .05, flat('bits', (.52, .38, .17)), 4)
    def act(s, r, u, t):
        X, Y = np.meshgrid(np.linspace(-24, 24, 80), np.linspace(-5, 40, 60), indexing='ij'); q = np.sin(Y * 1.1 + .4 * np.sin(X * .4 + t)) + .4 * np.sin(X * .25 - t * .5); C = np.where((q > .95)[..., None], (.52, .55, .42), np.where((q > -.3)[..., None], (.20, .37, .36), (.12, .27, .29))); v, f = grid(X, Y, 0 * X - .28 + .02 * np.sin(X + t)); obj('pool', v, f, vcol('wsea', .9), C.reshape(-1, 3), parent=r)
        reeds(r, [(-8.2, -3.6, -.3, 1.25, 26), (7.6, -3.2, -.3, 1.4, 28), (-5.6, 3, -.3, 1.2, 18), (9, 6, -.3, 1.3, 20), (-11, 12, -.3, 1.4, 26), (11.5, 20, -.2, 1.2, 20)], t); pads(r, [(-3.4, -2.2, -.2, 1.3), (-1.2, -.2, -.2, 1.0), (3.6, -2.6, -.2, 1.4), (1.6, 3.6, -.2, 1.5), (-3.6, 6.5, -.2, 1.6), (5, 9, -.2, 1.6)]); e = empty(r, (2.0, 30, .6), (0, 0, 8)); deer(e, 0, .5 + .5 * math.sin(t * 1.4), 0, 1); label_(r, 'PEAT', (0, -5.3, -3.35), 1.25, k=pop(.55, .95, u)); cam((lerp(-1.5, 1.0, u / 2.52), -29, 5.0), (0, 0, lerp(2.2, 1.4, u / 2.52)), 35)
def bed(x, y): return .5 * np.sin(x * .16 + y * .10) + .35 * np.sin(x * .07 - y * .19 + 1)
def sandc(X, Y, Z): q = np.sin(Y * 1.3 + 1.2 * np.sin(X * .30) + .5 * np.sin(X * .9)); return np.where((q > .72)[..., None], (.50, .43, .25), np.where((q > -.5)[..., None], (.38, .34, .21), (.29, .28, .19)))
SEAB = [(0, (.115, .33, .38)), (.35, (.060, .22, .31)), (1, (.026, .105, .20))]
class G_:   # not under the sea
    d = (14.02, 15.38)
    def set(s, r): pr(fog=((.09, .28, .36), 14, 90, .92)); sun(r, 2.8, (-6, -8, 16), (.75, .95, 1), .6); sky(r, SEAB, -6, 44, 110); ground(r, bed, sandc)
    def act(s, r, u, t):
        k = u / 1.36; e = empty(r, (0, 0, 2.3), (4, 8, 16)); lump(e); fishes(r, [((-9 + 5.0 * k + 3 * i % 13, 6 + 2 * (i % 4), 9 + 1.6 * ((i * 5) % 7) + .3 * math.sin(t * 3 + i)), 180 + 8 * math.sin(t * 5 + i), 1.5) for i in range(12)]); R = np.random.RandomState(4); b, f = ico(1, 2); q = R.rand(26, 3); lit(many(r, 'bub', [(b * (.06 + .16 * a[2]) + (R.uniform(-2.5, 2.5) + .3 * math.sin(t * 2 + i), -1, 3 + ((a[0] * 16 + t * 3) % 16)), f) for i, a in enumerate(q)], glow((.40, .62, .60), 1)))
        for i, x in enumerate((-9, -2, 6)): v = np.array([(x, 40, 60), (x + 5, 40, 60), (x + 13 + i, 40, -2), (x + 4, 40, -2)], float); lit(obj('ray', v, np.array([[0, 1, 2, 3]]), glow((.105, .30, .37), 1.0), parent=r))
        cam((lerp(1.5, -.5, k), lerp(-27, -23, k), 7.0), (0, 0, 7.2), 36)
def hills(x, y): return 1.0 + 6.5 * smooth(26, 80, y) * (.55 + .45 * np.sin(x * .055 + 1.0)) + 1.6 * np.sin(x * .10 + y * .06) * smooth(4, 20, y) - 2.6 * np.exp(-((x - 3 - 6 * np.sin(y * .055)) / (2.2 + y * .035)) ** 2)
def riverc(X, Y, Z): w = np.abs(X - 3 - 6 * np.sin(Y * .055)) / (2.2 + Y * .035); c = meadow(X, Y, Z); return np.where((w < .62)[..., None], np.where((np.sin(Y * 1.2 + X) > .5)[..., None], S3 * 1.35, S3), np.where((w < .80)[..., None], (.60, .50, .26), c))
def hz(x, y): return float(hills(np.array(float(x)), np.array(float(y))))
def country(r, people=1):
    ground(r, hills, riverc, n=(420, 260)); tufts(r, hills, 80, y=(-6, 40)); [birch(r, (x, y, hz(x, y) - .3), h, i % 5) for i, (x, y, h) in enumerate([(-13, 14, 19), (-9, 24, 21), (-17, 27, 23), (16, 20, 20), (20, 32, 22), (13, 38, 19), (-6, 44, 18), (-20, 46, 21), (24, 52, 20)])]; [pine(r, (x, y, hz(x, y) - .3), h, i) for i, (x, y, h) in enumerate([(-30, 70, 14), (-22, 76, 16), (-12, 80, 15), (4, 86, 15), (15, 78, 16), (28, 72, 15)])]
class H_:   # this sea floor was once a country
    d = (15.38, 17.88)
    def set(s, r): pr(fog=((.70, .58, .44), 45, 160, .75)); sun(r, 3.6); sky(r, DAWN, 0, 60); disc(r, -10, 38, 7); cloud(r, [(-20, 33, 22, 1.5), (16, 29, 30, 1.7)], (.82, .66, .48)); country(r); hut(r, (-7.5, 7, hz(-7.5, 7) - .2), 5, 7.5)
    def act(s, r, u, t):
        k = ss(.25, 1.75, u); z = lerp(17.5, -3.4, k)
        if z > -3.2:
            wsea(r, t, z, -9, 130); X = np.linspace(-24, 24, 200); Z = z + .55 * (.55 * np.sin(X * .33 + t * .9 - 9 * .21) + .40 * np.sin(X * .71 - t * 1.2 - 4.5)) * 1.3; v = np.concatenate([np.stack([X, 0 * X - 9.02, Z], 1), np.stack([X, 0 * X - 9.02, 0 * X - 22], 1)]); n = 200; lit(obj('face', v, np.array([[i, i + 1, i + n + 1, i + n] for i in range(n - 1)]), mat('faceg', lambda: seam_()), parent=r)); lit(lines(r, [np.stack([X, 0 * X - 9.1, Z], 1)], .12, glow(FOAM, 1)))
            fishes(r, [((-8 + i * 3.1 + 1.5 * u, -9.6, z - 3.2 - 1.7 * ((i * 3) % 5)), 180, 1.2) for i in range(6) if z - 3.2 - 1.7 * ((i * 3) % 5) > 1.5]); e = empty(r, (4 + 13 * ss(.1, 1.3, u), 14, z + 1.6), (0, 2 * math.sin(t * 2), 12)); e.scale = (.62,) * 3; smack(e, t)
        m = empty(r, (-2.0, 0, hz(-2.0, 0) + 7.0)); m.scale = (.68,) * 3; folk(m, mo('neutral', u, (1.9,)), rot=(0, 0, 10)); cam((lerp(-1.5, .8, u / 2.5), -30, lerp(12, 9.5, k)), (0, 6, lerp(9.5, 8.0, k)), 34)
def seam_():
    m = Mat('face', (0, 0, 0), rough=1); g = m.n.new('ShaderNodeMapRange'); x = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(m.tc.outputs['Object'], x.inputs[0]); m.l.new(x.outputs[2], g.inputs[0]); g.inputs[1].default_value = -12; g.inputs[2].default_value = 17; m.l.new(m.ramp(g.outputs[0], [(0, (.020, .085, .17)), (1, (.095, .30, .36))]), m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 1; return m.m
WAY = np.array([(-.3, 53.9), (1.4, 54.3), (3.1, 54.5), (4.9, 55.0), (6.7, 55.3), (8.7, 55.6)])
class I_:   # you could walk from England to Denmark
    d = (17.88, 22.02)
    def set(s, r): pr(fold=0, far=900); sun(r, 3.4, (-9, 5, 14)); nmap(r, -48)
    def act(s, r, u, t):
        k = ss(1.35, 3.6, u); q = np.linspace(0, 1, 34); w = np.linspace(0, 1, len(WAY)); lo, la = np.interp(q, w, WAY[:, 0]), np.interp(q, w, WAY[:, 1]) + .10 * np.sin(q * 9); x, y = MX(lo, la); b, f = ico(1, 2); D = [(b * (.13, .13, .05) + (a, c, .36), f) for a, c, p in zip(x, y, q) if p <= k]; D and lit(many(r, 'dots', D, glow(RED, 1.0)))
        px, py = float(np.interp(k, q, x)), float(np.interp(k, q, y)); g = empty(r, (px, py, .3 + 10.2 * .20), (-38, 0, 0)); g.location = (px, py - .1, .35); g2 = empty(g, (0, 0, 10.2 * .22), (0, 0, 62)); g2.scale = (.22,) * 3; ph = u * 9; folk(g2, mo('neutral', u, ()), legs=walk_legs(ph) if 0 < k < 1 else 1); lab(r, 'ENGLAND', .5, 52.4, .85, z=1.4, k=pop(2.1, 2.45, u)); lab(r, 'DENMARK', 7.0, 57.0, .74, z=1.4, k=pop(2.75, 3.1, u)); lab(r, 'NORWAY', 7.0, 58.35, .68, z=1.4); e = ss(0, 4.1, u); cam((lerp(-.4, .5, e), lerp(-20, -18, e), lerp(30, 26, e)), (lerp(.3, .8, e), lerp(-.8, -1.2, e), 0), 50)
class J:   # past rivers
    d = (22.02, 23.2)
    def set(s, r): pr(fog=((.62, .64, .50), 45, 160, .75)); sun(r, 3.6); sky(r, DAY, 0, 60); cloud(r, [(-18, 34, 24, 1.9), (14, 40, 30, 1.9), (20, 30, 20, 1.4)]); country(r); reeds(r, [(-.5, 2, -.8, 1.0, 20), (8, 8, -.6, 1.0, 20), (6.8, -3, -.8, 1.1, 22)], 0)
    def act(s, r, u, t):
        k = u / 1.18; R = np.random.RandomState(2); L = []
        for i in range(34): y = (R.uniform(-8, 60) - t * 5) % 68 - 8; x0 = 3 + 6 * math.sin(y * .055); w = (2.2 + y * .035) * .5; a = x0 + R.uniform(-.7, .7) * w; L.append(np.array([(a - .5, y, hz(a, y) + .10), (a, y - .05, hz(a, y) + .13), (a + .5, y, hz(a, y) + .10)]))
        lit(lines(r, L, .05, glow(FOAM, 1))); cam((lerp(-3.0, .5, k), -27, 13), (1, 10, 7.0), 34)
class K:   # birch woods
    d = (23.2, 24.22)
    def set(s, r):
        pr(fog=((.60, .63, .42), 14, 80, .85)); sun(r, 3.8, (-12, -8, 13)); sky(r, [(0, (.78, .72, .46)), (1, (.45, .58, .46))], 0, 60); fn = lambda x, y: .4 * np.sin(x * .2 + y * .13); ground(r, fn, meadow); tufts(r, fn, 90, h=1.3); R = np.random.RandomState(3)
        for i, (x, y) in enumerate([(-6.5, -3), (6.8, 0), (-10, 9), (-2.5, 13), (10.5, 12), (4, 21), (-13, 24), (-7, 30), (13, 32), (0, 38), (19, 26), (7, 46), (-18, 42)]): birch(r, (x, y, -.3), 30 + 3 * (i % 3), i % 5)
    def act(s, r, u, t): k = u / 1.02; q = np.random.RandomState(5).rand(26, 3); b, f = ico(1, 1); lit(many(r, 'lf', [(b * (.16, .05, .10) + ((a[0] - .5) * 22 + math.sin(t * 2 + 6 * a[1]), a[1] * 14 - 4, (a[2] * 22 - t * 2.2) % 22), f) for a in q], glow((.62, .52, .12), 1))); cam((lerp(-2.4, 2.2, k), -25, 8), (lerp(-.8, .8, k), 0, 9.6), 32)
class L_:   # red deer
    d = (24.22, 25.02)
    def set(s, r): pr(fog=((.72, .56, .40), 30, 110, .85)); sun(r, 3.6); sky(r, DAWN, 0, 50); disc(r, 2, 24, 13); fn = lambda x, y: -.1 + .5 * np.sin(x * .1) + 5 * smooth(30, 90, y); ground(r, fn, meadow); tufts(r, fn, 60, h=1.1); [birch(r, (x, y, 0), h, i) for i, (x, y, h) in enumerate([(-17, 26, 24), (17, 24, 25), (22, 44, 26)])]
    def act(s, r, u, t): k = u / .8; e = empty(r, (lerp(1.4, .4, k), 0, .1)); e.scale = (1.05,) * 3; deer(e, .8, ss(0, .8, u)); e = empty(r, (6.5, 16, .1)); deer(e, 2, 0, 0, 1); cam((lerp(-1, .2, k), -31, 6.5), (-1.0, 0, 8.6), 34)
def shore(x, y): return .2 + 1.0 * np.sin(x * .07 + 1) - 2.4 * smooth(16, 24, y) + 6.5 * smooth(70, 110, y)
class M_:   # and people camping by the lakes
    d = (25.02, 27.08)
    def set(s, r): pr(fog=((.76, .54, .38), 45, 150, .8)); sun(r, 3.2, (-9, -11, 11), (1, .93, .84), .55); sky(r, DUSK, 0, 60); disc(r, 9, 30, 6.5); cloud(r, [(-18, 36, 24, 1.8), (20, 40, 24, 1.8)], (.62, .40, .32)); ground(r, shore, meadow, n=(300, 240)); tufts(r, shore, 46, y=(-9, 14)); hut(r, (-9.5, 11, .8), 8.0, 12.5, 1, 14); hut(r, (12.5, 15, .6), 7, 11, 2, -20); [birch(r, (x, y, 0), h, i) for i, (x, y, h) in enumerate([(-19, 15, 25), (21, 13, 26)])]; [pine(r, (x, 96, 5), h, i) for i, (x, h) in enumerate([(-34, 14), (-22, 17), (-8, 13), (6, 16), (18, 14), (33, 17)])]; reeds(r, [(6.4, 18.5, -1, .9, 18), (-5.5, 19, -1, .8, 14)], 0)
    def act(s, r, u, t):
        k = u / 2.06; X, Y = np.meshgrid(np.linspace(-70, 70, 60), np.linspace(16, 96, 80), indexing='ij'); q = np.sin(Y * .9 + .4 * np.sin(X * .3 + t)); C = np.where((q > .8)[..., None], (.74, .50, .30), np.where((q > -.4)[..., None], (.30, .37, .38), (.19, .28, .33))); v, f = grid(X, Y, 0 * X - 1.0); obj('lake', v, f, vcol('wsea', .9), C.reshape(-1, 3), parent=r); e = empty(r, (lerp(1, -3, k), 34, -.6), (0, 0, 12)); e.scale = (.8,) * 3; logboat(e); m = empty(e, (2, 0, 6.6), (0, 0, -80)); folk(m, mo('neutral', u, ()), legs=[((-.55, -2.4, -6.2), (0, -1, 1)), ((.55, -2.4, -6.2), (0, -1, 1))], k=2)
        g = empty(r, (.2, -1.5, .9)); fire(g, t, 1.25, 700); S_ = [((-.62, -2.9, -6.6), (-.2, -1, 1)), ((.62, -2.9, -6.6), (.2, -1, 1))]; m = empty(r, (-4.6, 1.2, 7.5), (6, 0, 52)); folk(m, mo(F('neutral', smile=.45, open=.10 + .08 * math.sin(t * 9)), u, (1.2,)), [((-1.3, -2.6, -3.6), (-1, 0, -.6)), ((.8, -2.9, -2.2 + .3 * math.sin(t * 4)), (1, 0, -.7))], [(REST, aim((.1, -.9, -.2), (0, 0, -1))), (OPEN, aim((0, -.8, .7), (-.6, -.3, 1)))], S_, (4, 0, 8), (8, 0), 0); m = empty(r, (4.9, .8, 7.3), (6, 0, -50)); folk(m, mo(F('neutral', smile=.6, squint=.2), u, (.7,)), [((-1.0, -2.8, -3.4), (-1, 0, -.6)), ((1.0, -2.8, -3.4), (1, 0, -.6))], [(REST, aim((.2, -.9, 0), (0, 0, -1))), (REST, aim((-.2, -.9, 0), (0, 0, -1)))], S_, (2, 0, -8), (-8, 0), 1, woman=1)
        for q in (-1, 1): v, f = block((3.4, 2.4, 1.9), 5 + q, 10, .3, .10); obj('seat', v + (q * 5.0, 1.6, 1.4), f, flat('stone', (.30, .30, .28)), parent=r)
        cam((lerp(-1.6, 1.2, k), -29, 11.0), (0, 3, 7.4), 34)
class N:   # then the great ice sheets melted
    d = (27.08, 29.45)
    def set(s, r):
        pr(fog=((.42, .52, .54), 60, 170, .6)); sun(r, 3.6, (-9, -10, 13)); sky(r, DAY, 0, 60); disc(r, -13, 42, 6.5); X, Z = np.meshgrid(np.linspace(-60, 60, 260), np.linspace(0, 1, 90), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel() * 26], 1); q = np.abs((X * .16 + .5 * np.sin(X * .23)) % 1 - .5) * 2; Y = 34 + 7 * np.sin(X * .06) - 4.5 * q + 1.4 * np.sign(np.sin(X * .9 + Z * 4)) * .5 + 3 * Z + .9 * noise3(p, .3, 2).reshape(X.shape); T_ = (20 + 4.5 * np.sin(X * .10 + 1) + 5 * (1 - q) + 1.2 * np.sign(np.sin(X * .7)))
        C = np.where((q > .80)[..., None], (.16, .42, .52), np.where((np.sin(X * 1.7 + 3 * noise3(p, .15, 3).reshape(X.shape)) > .4)[..., None], (.52, .70, .70), (.80, .84, .78))); v, f = grid(X, Y, Z * T_ - 1); obj('ice', v, f, vcol('ice', .8), C.reshape(-1, 3), parent=r); U = np.linspace(0, 1, 30); A_ = np.stack([np.repeat(X[:, -1:], 30, 1), Y[:, -1:] + U * 90, T_[:, -1:] - 1 + 9 * U ** .7], -1); obj('top', *grid(A_[..., 0], A_[..., 1], A_[..., 2]), flat('snow', (.86, .87, .80)), parent=r)
    def act(s, r, u, t):
        wsea(r, t, 0, -13, 60, amp=.4, c=(S2, S3, S3 * 1.6)); R = np.random.RandomState(1); k = max(0, u - .55); 
        for i, (x, y, w, h) in enumerate(((-9, 14, 5, 3.2), (8, 9, 4, 2.6), (13, 20, 6, 4), (-3, 22, 4.5, 3))): v, f = block((w, w * .7, h * 1.5), i + 3, 16, .30, .45); obj('berg', v + (x - .5 * u, y, .2 + .18 * math.sin(t * 1.4 + i)), f, flat('berg', (.78, .84, .80)), parent=r)
        a = min(80, 46 * k ** 1.7); z = -7 * k ** 2; v, f = geo('calv', lambda: block((7.5, 4.0, 23), 8, 34, .16, .5)); v = v * (1 - .28 * np.clip(v[:, 2:] / 11, 0, 1) ** 2 * (1, 1, 0)) + np.stack([0 * v[:, 0], -.55 * np.abs(((v[:, 0] * .42) % 1) - .5) * 2, 1.6 * np.sin(v[:, 0] * .9) * (v[:, 2] > 8)], 1); e = empty(r, (3.5, 27.5 - 2.5 * k, 0 + z), (a * .55, 0, 0)); obj('slab', v + (0, 0, 11), f, flat('berg', (.78, .84, .80)), parent=e)
        for i, x in enumerate((-11, -4.5, 10.5)): q = np.linspace(0, 1, 14); lit(lines(r, [np.stack([x + dx * (.3 + 1.5 * q) + .25 * np.sin(q * 9 - t * 7 + dx * 5), 27.5 + 7 * np.sin(x * .06) - 1.5 * q, h_ * (1 - q ** 1.4)], 1) for dx, h_ in ((-.6, 13), (0, 15), (.5, 14))], .17, glow((.62, .78, .78), 1)))
        if k > .5: spray(r, 150, (3.5, 21, .5), (15, 6), k, 3, 9, r=.34, life=1.2)
        cam((lerp(-2, 1, u / 2.37), -25, 9.0), (0, 14, 12.0), 34)
def beach_(x, y): return .8 + .8 * np.sin(x * .06 + .6) + .02 * y - 5.5 * smooth(9, -9, y) * 0
class O:   # the sea rose a metre every century
    d = (29.45, 32.15)
    def set(s, r): pr(fog=((.46, .50, .46), 45, 150, .75)); sun(r, 3.0, (-9, -11, 13), (.96, .98, 1), .6); sky(r, GREY, 0, 60); cloud(r, [(-16, 40, 30, 2.2), (14, 34, 34, 2.0), (-20, 27, 20, 1.6)], (.34, .38, .38)); ground(r, beach_, meadow); hut(r, (-9.0, 14, .5), 8.0, 12.5, 1, 14); [birch(r, (x, y, 0), h, i) for i, (x, y, h) in enumerate([(-18, 24, 25), (15, 26, 24)])]; tufts(r, beach_, 30, y=(-9, 10))
    def act(s, r, u, t):
        k = ss(.5, 2.3, u); z = lerp(-.8, 1.4 + 6.67, k); wsea(r, t, z, -25, 130, amp=.32); g = empty(r, (3.6, -2.5, 1.0)); beam(g, (0, 0, -1), (0, 0, 13.5), .8, m=flat('post', (.42, .27, .12)), n=8); q = np.linspace(0, 6.3, 40); 
        for h_, c in ((.4, CREAM), (.4 + 6.67, RED)): lines(g, [np.stack([.44 * np.cos(q), .44 * np.sin(q), 0 * q + h_], 1)], .16, flat('mk%s' % (c,), c))
        a = pop(.75, 1.1, u)
        if a > .02: lines(g, [np.array([(1.35, -.3, .4), (1.35, -.3, .4 + 6.67 * a)]), np.array([(1.0, -.3, 6.5 * a), (1.35, -.3, .4 + 6.67 * a), (1.7, -.3, 6.5 * a)]), np.array([(1.0, -.3, .97), (1.35, -.3, .4), (1.7, -.3, .97)])], .11, glow(RED, 1)); label_(g, '1 METRE', (.2, -1.0, 9.6), 1.05, k=a)
        m = empty(r, (-3.2, 3.4, 11.3), (0, 0, 14)); folk(m, mo(M('neutral', F('neutral', brow_in=.14, open=.10, smile=-.4), k), u, (.8, 2.2)), [((-1.5, -.45, -5.3), (-.6, .7, -.3)), ((1.2, -2.0, -2.4), (1, .2, -.6))], [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.4, -.7, .4), (0, .5, -1)))], rot=(10, 0, 16), gaze=(10, -12)); cam((lerp(1.6, -.4, u / 2.7), -26, 11.5), (1.0, 0, 8.2), 36)
def isl(x, y): return -2 + 13 * np.exp(-((x + 9) / 9) ** 2 - ((y - 16) / 10) ** 2) + 16 * np.exp(-((x - 11) / 8.5) ** 2 - ((y - 30) / 12) ** 2) + 12 * np.exp(-((x + 14) / 13) ** 2 - ((y - 58) / 14) ** 2) + 10 * np.exp(-((x - 24) / 14) ** 2 - ((y - 76) / 14) ** 2) + .4 * np.sin(x * .3 + y * .2)
class P_:   # hills became islands
    d = (32.15, 33.95)
    def set(s, r):
        pr(fog=((.74, .58, .44), 45, 150, .75)); sun(r, 3.5); sky(r, DAWN, 0, 60); disc(r, -4, 33, 7); cloud(r, [(16, 38, 26, 1.8), (-22, 28, 20, 1.4)], (.82, .66, .48)); ground(r, isl, meadow, n=(300, 260)); z = lambda x, y: float(isl(np.array(x * 1.), np.array(y * 1.))) - .3
        for i, (x, y, h) in enumerate([(-11, 17, 13), (-7.5, 19, 14), (9, 32, 14), (13, 30, 15), (16, 34, 13), (-16, 58, 14), (-10, 60, 13), (24, 76, 14), (4, 22, 13), (0, 40, 13), (-18, 30, 13)]): birch(r, (x, y, z(x, y)), h, i % 5)
        hut(r, (-9.6, 11.5, z(-9.6, 11.5)), 3.2, 5)
    def act(s, r, u, t): k = ss(-.2, 1.5, u); wsea(r, t, lerp(-1.6, 6.2, k), -25, 130, amp=.4); e = empty(r, (lerp(5.5, 2.5, u / 1.8), 5, lerp(-1.6, 6.2, k) + .5), (0, 0, 10)); e.scale = (.55,) * 3; logboat(e); [folk(empty(e, (x, 0, 6.6), (0, 0, -80)), mo('neutral', u, ()), [((-1.2, -2.4, -3.6), (-1, 0, -.6)), ((1.2, -2.6, -3.2), (1, 0, -.6))], [(FIST, aim((.1, -.9, -.2), (1, 0, 0))), (FIST, aim((-.1, -.9, -.2), (-1, 0, 0)))], [((-.55, -2.4, -6.2), (0, -1, 1)), ((.55, -2.4, -6.2), (0, -1, 1))], k=i, woman=i) for i, x in enumerate((-4, 3))]; cam((lerp(-1.5, 1.5, u / 1.8), -28, 17), (0, 10, 9.5), 34)
SX, SY = MX(4.2, 63.7)
class Q:   # about 8,000 years ago
    d = (33.95, 36.25)
    def set(s, r): pr(fold=0, far=900); sun(r, 3.4, (-9, 5, 14)); nmap(r, -23)
    def act(s, r, u, t):
        k = ss(.5, 2.2, u); lab(r, 'NORWAY', 7.6, 60.2, .85, z=1.4, k=pop(1.0, 1.35, u)); lab(r, 'LAST OF THE LAND', 3.6, 55.75, .62, z=1.4, k=pop(.1, .4, u) * (1 - ss(.95, 1.25, u))); a = pop(1.55, 1.9, u); q = np.linspace(0, 2 * np.pi, 50)
        if a > .02: lit(lines(r, [np.stack([SX + 2.4 * a * np.cos(q), SY + 1.35 * a * np.sin(q), 0 * q + .5], 1)], .11, glow(RED, 1)))
        cam((lerp(.4, 1.8, k), lerp(-19, .2, k), lerp(25, 28, k)), (lerp(.6, 1.8, k), lerp(-2.4, 10.8, k), 0), 50)
def slope(x, h): return 7.0 - 19 * smooth(h, h - 46, x)
class R_:   # a giant slope of seabed slid off Norway
    d = (36.25, 38.95)
    def set(s, r): pr(fog=((.055, .20, .28), 22, 120, .92)); sun(r, 3.0, (-7, -9, 14), (.75, .95, 1), .55); sky(r, SEAB, -20, 44, 120)
    def act(s, r, u, t):
        k = ss(.35, 2.6, u); X, Y = np.meshgrid(np.linspace(-46, 46, 300), np.linspace(-36, 80, 200), indexing='ij'); p = np.stack([X.ravel() * .5, Y.ravel(), 0 * X.ravel()], 1); n = noise3(p, .14, 3).reshape(X.shape); hd = lerp(4, 14, ss(.35, 1.8, u)) + 3.0 * n + 2 * np.sin(Y * .13); Z0 = slope(X, 14) + .5 * n; cut = smooth(hd, hd - 1.4, X) * smooth(-34, -20, X) * 5.0 * ss(.30, .75, u); Z = Z0 - cut; b = np.sin((Z + .25 * n) * 2.4); face = cut * (hd - X < 2.2); C = np.where((face > .25)[..., None], np.where((b > .2)[..., None], (.42, .30, .14), (.24, .15, .075)), np.where((n > .2)[..., None], (.40, .36, .22), (.32, .30, .20))); C = np.where((cut > 4)[..., None], np.where((np.sin(Y * 1.6 + n * 5) > .3)[..., None], (.27, .20, .115), (.21, .15, .085)), C); v, f = grid(X, Y, Z); obj('slope', v, f, vcol('ground', .95), C.reshape(-1, 3), parent=r)
        R = np.random.RandomState(7); top, side = [], []
        for i in range(56):
            x0, y0 = R.uniform(-14, 13), R.uniform(-20, 46); st = .35 + 1.0 * np.clip((x0 + 14) / 27, 0, 1); q = max(0, u - st); x = x0 - 9 * q ** 1.5 - 2 * q; z = float(slope(np.array(x), 14)) - (2.4 if q > 0 else 2.55); a = math.radians(R.uniform(-12, 34) * min(1, q * 1.2)); w, dd, h = R.uniform(3.5, 7), R.uniform(4, 8), R.uniform(2.6, 3.8); v, f = geo(('slb', i), lambda: block((w, dd, h * .72), i, 18, .14, .42)); c_, s_ = math.cos(a), math.sin(a); v = np.stack([v[:, 0] * c_ - v[:, 2] * s_, v[:, 1], v[:, 0] * s_ + v[:, 2] * c_], 1)
            if q > 0: (top if i % 2 else side).append((v + (x, y0, z + 1.2), f))
        top and many(r, 'slab', top, flat('slb', (.36, .27, .14))); side and many(r, 'slab', side, flat('slb2', (.26, .175, .09))); b_, f_ = ico(1, 3); M2 = []
        for i in range(46): st = .5 + R.rand() * 1.3; q = max(0, u - st); y0 = R.uniform(-9, 50); x = R.uniform(-10, 8) - 11 * q; s_ = R.uniform(1.2, 2.6) * min(1.5, q * 1.6); q > .02 and M2.append((b_ * s_ * (1.5, 1, .75) * (1 + .18 * noise3(b_, 2.2, i))[:, None] + (x, y0, float(slope(np.array(x), 14)) + .6 + 2.2 * q), f_))
        M2 and many(r, 'mud', M2, flat('mud', (.30, .27, .19))); sh = .16 * math.sin(t * 41) * ss(.3, .6, u); cam((lerp(-3.5, -1.0, k) + sh, -36, 15 + sh), (lerp(1.5, -2.5, k), 6, 3.0), 34)
class S:   # it sent a tsunami
    d = (38.95, 40.3)
    def set(s, r): pr(fold=0, far=900); sun(r, 3.4, (-9, 5, 14))
    def act(s, r, u, t):
        k = u / 1.35; Q_ = lerp(1.5, 24, k)
        def ov(C, d, X, Y):
            D = np.hypot(X - SX, (Y - SY)); w = np.zeros(X.shape, bool)
            for j in range(4): R0 = Q_ - 2.6 * j; w |= (np.abs(D - R0 - .10 * np.sin(np.arctan2(Y - SY, X - SX) * 40)) < .17 - .025 * j) & (R0 > .5)
            return np.where((w & (d < 0) & (d < -3))[..., None], np.array(FOAM), C)
        nmap(r, -23, over=ov); q = np.linspace(0, 2 * np.pi, 50); lit(lines(r, [np.stack([SX + 2.0 * np.cos(q), SY + 1.1 * np.sin(q), 0 * q + .5], 1)], .10, glow(RED, 1))); cam((1.4, lerp(-1.0, -9, k), lerp(30, 34, k)), (1.2, lerp(9.0, 4.0, k), 0), 50)
def low(x, y): return .3 + .5 * np.sin(x * .08) + .02 * y
class T:   # across what was left
    d = (40.3, 42.0)
    def set(s, r): pr(fog=((.30, .38, .40), 60, 170, .6)); sun(r, 3.2, (-9, -11, 12), (.96, .98, 1), .55); sky(r, GREY, 0, 70); cloud(r, [(-14, 52, 30, 2.2), (16, 46, 28, 2.0)], (.30, .35, .37)); ground(r, low, meadow); tufts(r, low, 60, y=(-9, 20)); [birch(r, (x, y, 0), h, i) for i, (x, y, h) in enumerate([(-14, 12, 23), (15, 15, 24)])]; hut(r, (-7.5, 16, .2), 6.5, 10, 1, 10)
    def act(s, r, u, t):
        k = u / 1.7; bore(r, t, lerp(46, 21, k), 27); FR = F('dread', open=.45, lid_up=.95); m = empty(r, (-3.4, lerp(3.5, -3.5, k), 10.4 + .3 * abs(math.sin(u * 8))), (10, 0, 4)); runner(m, FR, u * 8, 0, rot=(-6, 0, 0)); m = empty(r, (3.2, lerp(6.5, -.5, k), 10.4 + .3 * abs(math.sin(u * 8 + 1))), (10, 0, -6)); runner(m, FR, u * 8 + 1.6, 1, 1, rot=(-4, 0, 14)); m = empty(r, (.6, lerp(2.0, -5.0, k), 7.1 + .3 * abs(math.sin(u * 10))), (10, 0, 0)); m.scale = (.66,) * 3; runner(m, FR, u * 10 + .5, 2, 0, kid=1, hair=(1.2, .13, .036, 900)); sh = .12 * math.sin(t * 37) * k; cam((lerp(1.6, -.4, k), lerp(-26, -28, k) + sh, 8.0 + sh), (0, 4, 12.0), 33)
class U_:   # some land probably survived even that
    d = (42.0, 45.0)
    def set(s, r):
        pr(fog=((.72, .58, .46), 40, 150, .8)); sun(r, 3.3); sky(r, DAWN, 0, 60); disc(r, 10, 30, 6.5); cloud(r, [(-16, 36, 28, 1.8), (12, 42, 30, 1.6)], (.82, .66, .50)); fn = s.fn = lambda x, y: -3 + 7.0 * np.exp(-((x + 1) / 14) ** 2 - ((y - 4) / 13) ** 2) + 6 * np.exp(-((x - 20) / 12) ** 2 - ((y - 60) / 14) ** 2) + .3 * np.sin(x * .3 + y * .2); ground(r, fn, meadow, n=(260, 220)); tufts(r, fn, 40, (-9, 8), (-6, 12)); birch(r, (-8.5, 9, 1.6), 20, 1); birch(r, (7.4, 11, 2.0), 17, 3)
    def act(s, r, u, t):
        k = u / 3.0; wsea(r, t, 0, -13, 130, amp=.35); m = empty(r, (-2.6, 1.5, 14.0), (0, 0, 8)); S1_ = F('neutral', brow_in=.16, smile=-.35, open=.05); folk(m, mo(S1_, u, (1.0, 2.5)), [((-1.5, -.45, -5.3), (-.6, .7, -.3)), ((1.6, -.9, -2.7), (.8, .6, -.5))], [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((.9, -.3, .2), (0, 0, -1)))], rot=(2, 0, lerp(26, 6, ss(.4, 1.6, u))), gaze=(10, 0)); m = empty(r, (1.5, 1.2, 13.7), (0, 0, -8)); folk(m, mo(S1_, u, (1.6,)), rot=(4, 0, lerp(-24, -4, ss(.6, 1.8, u))), gaze=(-8, 0), k=1, woman=1); m = empty(r, (-.4, -1.2, 10.5), (0, 0, 0)); m.scale = (.62,) * 3; folk(m, mo(F('neutral', brow_in=.18, lid_up=.6, smile=-.3), u, (.7, 2.2)), k=2, kid=1, hair=(1.2, .13, .036, 900), rot=(-4, 0, 6))
        R = np.random.RandomState(5)
        for i in range(9): x, y = R.uniform(-14, 14), R.uniform(-9, 40); x = x + (14 if x > 0 else -14) * (abs(x) < 7 and y < 18) * .6; a = R.uniform(0, 3.1); l = R.uniform(2, 5); z = .2 + .25 * math.sin(t * 1.3 + i); beam(r, (x - l * math.cos(a), y - l * math.sin(a), z), (x + l * math.cos(a), y + l * math.sin(a), z + .3), .7, m=flat('log%d' % (i % 2), ((.72, .68, .56), (.36, .24, .12))[i % 2]), seed=i, n=8)
        cam((lerp(-3.0, 2.0, k), lerp(-29, -25, k), 11.5), (0, 3, 9.8), 34)
class V_:   # but the sea kept rising
    d = (45.0, 46.8)
    def set(s, r): pr(fog=((.66, .46, .36), 45, 150, .8)); sun(r, 3.0, (-9, -11, 11), (1, .93, .84), .55); sky(r, DUSK, 0, 60); disc(r, -9, 27, 7); cloud(r, [(14, 36, 28, 1.8), (-20, 42, 24, 1.6)], (.62, .40, .32)); fn = lambda x, y: -4 + 8.5 * np.exp(-((x - 7) / 9) ** 2 - ((y - 20) / 9) ** 2); ground(r, fn, meadow, n=(260, 220)); hut(r, (7, 20, 4.0), 5.5, 9, 1, 0); birch(r, (13, 25, 2.5), 19, 2)
    def act(s, r, u, t):
        k = u / 1.8; wsea(r, t, lerp(0, 6.0, ss(-.2, 1.9, u)), -26, 130, amp=.45); z = lerp(0, 6.0, ss(-.2, 1.9, u)); e = empty(r, (lerp(1.0, -1.4, k), 2.0, z + 1.0 + .2 * math.sin(t * 2)), (1.5 * math.sin(t * 1.7), 2 * math.sin(t * 1.4), 24)); logboat(e, 24); L2 = [((-.55, -2.4, -6.2), (0, -1, 1)), ((.55, -2.4, -6.2), (0, -1, 1))]; q = math.sin(u * 4)
        m = empty(e, (-4.5, 0, 6.7), (0, 0, -64)); folk(m, mo(F('neutral', brow_in=.12, smile=-.3), u, (.9,)), [((-1.2, -2.2 + .4 * q, -3.4), (-1, 0, -.6)), ((.2, -2.8 + .4 * q, -2.0), (1, 0, -.6))], [(FIST, aim((.6, -.7, 0), (0, 0, -1))), (FIST, aim((-.6, -.7, 0), (0, 0, -1)))], L2, (0, 0, 20), (6, 0)); beam(m, (1.4, -2.9 + .4 * q, .2), (-3.2, -2.0 + .4 * q, -9.0), .24, m=flat('shaft', (.46, .30, .13)), n=8); m = empty(e, (1.5, 0, 6.7), (0, 0, 30)); folk(m, mo(F('neutral', brow_in=.18, smile=-.4), u, (1.2,)), [((-.6, -2.5, -4.2), (-1, 0, -.6)), ((.6, -2.5, -4.2), (1, 0, -.6))], [(REST, aim((.5, -.8, 0), (0, 0, -1))), (REST, aim((-.5, -.8, 0), (0, 0, -1)))], L2, (2, 0, 30), (10, 0), 1, woman=1); m = empty(e, (5.5, 0, 4.6), (0, 0, 40)); m.scale = (.62,) * 3; folk(m, mo(F('neutral', brow_in=.18, smile=-.3), u, (.5,)), [((-.6, -2.5, -4.2), (-1, 0, -.6)), ((.6, -2.5, -4.2), (1, 0, -.6))], [(REST, aim((.5, -.8, 0), (0, 0, -1))), (REST, aim((-.5, -.8, 0), (0, 0, -1)))], L2, (0, 0, 20), (8, 0), 2, kid=1, hair=(1.2, .13, .036, 900)); cam((lerp(1, -1, k), -28, 12.5), (0, 4, 9.6), 34)
class W:   # until it was all gone
    d = (46.8, 48.33)
    def set(s, r): pr(fog=((.70, .44, .30), 50, 160, .8)); sun(r, 3.0, (-9, -11, 11), (1, .93, .84), .55); sky(r, DUSK, 0, 60); disc(r, 0, 20, 11); cloud(r, [(-15, 34, 28, 1.7), (17, 40, 26, 1.7), (4, 27, 30, 1.2)], (.66, .42, .32))
    def act(s, r, u, t): k = u / 1.53; wsea(r, t, 0, -13, 135, amp=.6); g = empty(r, (0, 14, lerp(-12.5, -18, k)), (0, 6, 0)); birch(g, (0, 0, 0), 20, 1); ripples(r, (0, 14, 0), 4, t, 2.5, 1.4, z=.35, sq=.7); cam((lerp(-1, 1, k), -26, lerp(9, 11, k)), (0, 14, 9), 34)
class X_:   # we call it Doggerland
    d = (48.33, 50.02)
    def set(s, r):
        pr(fold=0, far=900); sun(r, 3.4, (-9, 5, 14))
    def act(s, r, u, t):
        a = ss(.15, .8, u)
        def ov(C, d, X, Y): g = (d < 0) & (d > -47) & (Y < 3.4) & (X > -5.2) & (Y > -9.6); st = ((X + Y) * 2.2) % 1 < .62; return np.where((g & st)[..., None], C * (1 - a) + np.array((.62, .42, .15)) * a, C)
        nmap(r, 0, over=ov); lab(r, 'DOGGERLAND', 3.4, 54.6, 1.15, bg=RED, c=(.86, .78, .58), z=1.6, k=pop(.30, .65, u)); lab(r, 'BRITAIN', .1, 52.6, .72, z=1.4); lab(r, 'NORWAY', 7.3, 59.0, .68, z=1.4); lab(r, 'DENMARK', 7.5, 56.6, .58, z=1.4); e = u / 1.69; cam((.4, lerp(-20, -18, e), lerp(30, 26, e)), (.7, lerp(-.6, -1.2, e), 0), 50)
class Y:   # fishing nets still bring up its mammoth teeth
    d = (50.02, 52.95)
    def set(s, r):
        pr(fog=((.44, .54, .54), 35, 140, .75)); sun(r, 3.5); sky(r, DAY, 0, 60); cloud(r, [(-16, 36, 28, 1.8), (16, 30, 30, 1.6)]); box(r, (0, 9.4, 2.4), (44, .5, 5.0), flat('bulm', (.10, .26, .38)), 2, .05); box(r, (0, 9.2, 5.1), (44, 1.1, .6), flat('railm', (.72, .66, .50)), 3, .05); planks(r, -20, 20, -14, 9, c=(.34, .33, .29))
    def act(s, r, u, t):
        wsea(r, t, 1.0, 12); k = ss(1.2, 1.9, u); sw = 1.5 * math.sin(t * 1.6); m = empty(r, (0, 2.4, 10.2), (4, 0, 0)); D0 = F('neutral', lid_up=.45, brow_out=.12, brow_in=.10); w = lerp(-4.3, -2.9, k)
        chap(m, mo(M(D0, F('neutral', smile=.55, open=.16, lid_up=.6, brow_out=.14, brow_in=.10), ss(1.5, 2.1, u)), u, (.8, 2.5)), [((-1.10, -2.8, w), (-1, .1, -.5)), ((1.10, -2.8, w), (1, .1, -.5))], [(dict(curl=(.25, .25, .3, .35), thumb=.3), aim((.75, -.6, .15), (.3, .1, 1))), (dict(curl=(.25, .25, .3, .35), thumb=.3), aim((-.75, -.6, .15), (-.3, .1, 1)))], rot=(lerp(18, 6, k), 0, 0), gaze=(0, -12 + 6 * k), coat=(.72, .17, .035), hose=(.70, .16, .03), cap=(.06, .16, .26), tie=None, hair=(.42, .12, .028, 1300), hcol=(.16, .075, .030), brd=(.30, 1000), who=dict(age=.5, nose=1.0), seed=5)
        e = empty(m, (0, -3.35, w + .85), (lerp(30, 64, k), 0, -14 + 6 * math.sin(t * 1.2))); e.scale = (.54,) * 3; mtooth(e); g = empty(r, (-9.5, 3, 13)); R = np.random.RandomState(5); netting(empty(r, (8.6, 3.5, 7.0), (0, sw, 0)), (0, 0, -6.6), (3.2, 2.2), 12, 0); lines(r, [np.array([(8.6, 3.5, 11), (8.6, 3.5, 40)])], .12, flat('rope', (.60, .48, .30))); fishes(r, [((8.6 + R.uniform(-1.4, 1.4), 2.2 + R.uniform(-.4, .4), 1.2 + R.uniform(0, 2.4)), R.uniform(0, 360), 1.2) for i in range(8)]); cam((lerp(-2.6, 0, u / 2.93), lerp(-23, -10.0, ss(.7, 2.0, u)), lerp(10.6, 10.4, k)), (lerp(1.2, 0, u / 2.93), 0, lerp(8.4, 8.75, k)), 38)
class Z_:   # and its people's tools
    d = (52.95, 54.52)
    def set(s, r):
        pr(); sun(r, 3.4, (-8, -7, 13)); planks(r, -16, 16, -14, 18, c=(.34, .33, .29)); box(r, (0, 1, .05), (17.5, 25, .12), flat('cloth', (.05, .13, .22)), 3, .02)
    def act(s, r, u, t):
        E = lambda i, x, y, z=.45, rz=0, s_=1: (lambda e: (setattr(e, 'scale', (1.45 * s_ * max(.01, pop(.05 + .13 * i, .33 + .13 * i, u)),) * 3), e)[1])(empty(r, (x, y, z), (0, 0, rz))); q = empty(E(0, -.6, 7.0, rz=10, s_=1.05), (-1.6, 0, 0), (90, 0, 0)); point(q); flint(E(1, -3.9, 2.2, rz=75), 2.2, 1.05, 3, (.24, .22, .19)); flint(E(2, -.2, 2.4, rz=100), 1.5, .45, 5); flint(E(3, 3.6, 2.0, rz=95), 1.9, .6, 7, (.16, .10, .07)); q = E(4, -.2, -6.8, rz=-8); point(empty(q, (-2.2, 0, 0), (90, 0, 0)), 4.6); q = E(5, .4, -2.6, .3, rz=12)
        def pk(): f = P.Field([-2.6, -1.0, -.8], [2.6, 1.0, .8], .05); f.add(f.path([(-2.0, 0, 0), (0, 0, .1), (1.4, 0, 0)], [.42, .36, .55]), .2, ANT * .9); f.add(f.ell((1.6, .15, 0), (.62, .72, .50)), .2); f.cut(f.cap((1.0, 0, -1), (1.0, 0, 1), .24), .06, tuple(ANT * .3)); f.cut(f.plane((-1.4, 0, .15), (-.35, 0, 1)), .05); return f.mesh()
        v, f, c = geo('pick', pk); obj('pick', v, f, vcol('point', .6), c, parent=q); k = u / 1.57; cam((lerp(-1.0, .8, k), lerp(-13, -10.5, k), lerp(28, 25, k)), (0, 1.2, 0), 40)
class ZZ:   # and nobody alive has ever walked there
    d = (54.52, 99)
    def set(s, r):
        pr(fog=((.045, .17, .25), 16, 105, .90)); sun(r, 2.4, (-6, -8, 16), (.70, .92, 1), .6); sky(r, SEAB, -4, 50, 120); ground(r, bed, sandc); R = np.random.RandomState(8); M1 = flat('stump', (.17, .115, .070))
        for x, y, h in ((-8, 6, 5), (9, 12, 7), (-13, 24, 6), (4, 30, 5), (15, 36, 8), (-4, 44, 6)): beam(r, (x, y, -.6), (x + .4, y, h), 1.1, m=M1, seed=int(x + 20), n=9); lines(r, [np.array([(x, y, .6), (x + 1.4 * math.cos(a), y + 1.4 * math.sin(a), .3), (x + 2.8 * math.cos(a), y + 2.8 * math.sin(a), -.3)]) for a in np.arange(0, 6.2, 1.05)], .28, M1, 7)
        g = empty(r, (-6.5, 20, 0)); [beam(g, (6 * math.cos(a), 6 * math.sin(a), -.5), (.7 * math.cos(a + 3.1), .7 * math.sin(a + 3.1), 10.5), .34, m=M1, n=6) for a in np.arange(.3, 6.2, .8) if a < 5]
    def act(s, r, u, t):
        k = u / 3.55; X = np.linspace(-60, 60, 200); 
        for j, (z0, c) in enumerate(((27.5, (.16, .40, .44)), (29.2, (.34, .56, .54)))): Z = z0 + .5 * np.sin(X * .35 + t * 1.2 + j) + .3 * np.sin(X * .8 - t); v = np.concatenate([np.stack([X, 0 * X + 60 - j, Z], 1), np.stack([X, 0 * X + 60 - j, 0 * X + 70], 1)]); lit(obj('surf', v, np.array([[i, i + 1, i + 201, i + 200] for i in range(199)]), glow(c, 1), parent=r))
        e = empty(r, (lerp(9, -1, k), 52, 30.4), (0, 2 * math.sin(t * 1.4), 6)); e.scale = (.62,) * 3; smack(e, t, name=''); lines(r, [np.array([(lerp(9, -1, k) + 8, 52, 29), (lerp(9, -1, k) + 14, 52, 16), (lerp(9, -1, k) + 17, 52, 9)])], .10, flat('rope', (.30, .20, .10)))
        a = ss(.0, .5, u) * (1 - ss(1.9, 3.1, u))
        if a > .02:
            for i, (x, y, w, sc) in enumerate(((1.6, 5, 0, 1), (5.4, 8, 1, 1), (8.6, 7, 0, .64))): g = empty(r, (x - 2.2 * k * 1.6, y, .3 + 10.2 * sc), (0, 0, -78)); g.scale = (sc,) * 3; folk(g, F('neutral'), legs=walk_legs(u * 5 + i), k=i, woman=w); (i == 0) and spear(g, (-1.5, -.6, -9.5), (-1.5, -.6, 3.2)); ghost(g, a)
            g = empty(r, (-7.5, 34, .3)); deer(g, u * 4, 0); ghost(g, a * .8)
        fishes(r, [((10 - ((i * 4.3 + u * 2.2) % 24), 12 + 3 * (i % 5), 14 + 1.4 * ((i * 5) % 8)), 6 * math.sin(t * 5 + i), 1.4) for i in range(12)]); cam((lerp(1.5, -1.0, k), -30, lerp(9.5, 11.5, k)), (0, 6, lerp(10.0, 12.0, k)), 33)
SH = [A, B, C, D, E_, F_, G_, H_, I_, J, K, L_, M_, N, O, P_, Q, R_, S, T, U_, V_, W, X_, Y, Z_, ZZ]
main(SH, os.path.dirname(os.path.abspath(__file__)))
