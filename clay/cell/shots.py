"""The prisoner of Saint-Pierre, Martinique, 8 May 1902, shot by shot, printed as woodblocks (wood.py). Sources: Wikipedia, Ludger Sylbaris (single cell, stone walls, no windows, a narrow grating in the door facing away from the volcano; hot ash came in for a moment; burns on hands, arms, legs and back; rainwater; found on 11 May by three men who heard him; pardoned; Barnum & Bailey, "the man who lived through Doomsday"); Wikipedia, 1902 eruption of Mount Pelee (surge down the south west side, the town covered in under a minute, about 28,000 dead); San Diego State University, How Volcanoes Work, Mt. Pelee (snakes and insects driven down by the ash); Scientific American, May 8, 1902: La Pelee (Les Colonies, 7 May: the volcano "presents no danger"). Not exact: his face, the order of the houses, the front page (its headline is a translation)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from pelee import *
WOOD = 1; KW = {}
mo = lambda m, u, bl=(): blink(F(m) if isinstance(m, str) else m, u, bl)
HAZE = ((.62, .56, .44), 60, 200, .55); SMOG = ((.42, .38, .34), 50, 200, .7); FIRE = [(0, (.80, .30, .09)), (.30, (.52, .155, .060)), (.65, (.16, .065, .055)), (1, (.040, .025, .035))]; SOOT = [(0, (.40, .36, .32)), (.4, (.24, .215, .20)), (1, (.075, .070, .078))]
DN = [((-1.6, -.4, -5), (-.6, .7, -.3)), ((1.6, -.4, -5), (.6, .7, -.3))]; HDN = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
BAR = [((-1.05, -1.55, -1.15), (-.8, .2, -.7)), ((1.05, -1.55, -1.15), (.8, .2, -.7))]
def atgrate(r, m, u, bl=(), rot=(0, 0, 0), gaze=(0, 0), hold=1, ash=0, y=2.05):
    e = empty(r, (0, y, 11.62)); e.scale = (1.12,) * 3; return cyp(e, mo(m, u, bl), DN, HDN, rot=rot, gaze=gaze, ash=ash)
def front(r, ash=0, moss=0, gr=(.42, .34, .20)): cell(r, ash=ash, moss=moss); ground(r, lambda x, y: 0 * x - .02, lambda X, Y, Z: (lambda n: np.where((n > .22)[:, None], np.array(gr) * 1.25, np.where((n > -.2)[:, None], gr, np.array(gr) * .72)))(noise3(np.stack([X.ravel(), Y.ravel() * .6, 0 * X.ravel()], 1), .35, 5)), (-60, 60), (-30, 100))
class A:   # This man is locked in a stone cell.
    d = (0, 2.45)
    def set(s, r): pr(fog=HAZE); sun(r, 3.6, (-9, -11, 13)); sky(r, DAWN, 0, 95, 240); mount(r); front(r)
    def act(s, r, u, t): smoke(r, t); k = u / 2.45; atgrate(r, M(F('dread'), F('neutral', brow_in=.08, lid_up=.6), ss(.9, 1.6, u)), u, (.8, 2.1), (0, 0, lerp(12, -8, ss(.3, 1.6, u))), (lerp(8, -8, ss(.2, 1.4, u)), 0)); cam((lerp(2.4, 1.0, k), lerp(-23, -17, k), lerp(11.4, 11.4, k)), (0, 0, lerp(11.6, 11.3, k)), 44)
class B:   # And it's about to save his life.
    d = (2.45, 4.52)
    def set(s, r): pr(fog=HAZE); sun(r, 3.6, (-9, -11, 13)); sky(r, DAWN, 0, 95, 240); mount(r); front(r)
    def act(s, r, u, t): smoke(r, t); k = ss(-.2, 2.07, u); atgrate(r, 'neutral', u, (1.0,)); cam((lerp(1.6, 5.0, k), lerp(-32, -56, k), lerp(11, 15, k)), (0, 0, lerp(13, 21, k)), 42)
class C:   # Because the volcano above his town is waking up.
    d = (4.52, 8.10)
    def set(s, r): pr(fog=HAZE); sun(r, 3.6, (-9, -11, 13)); sky(r, DAWN, 0, 95, 240); mount(r); quay(r); town(r); [palm(r, (x, 45, 1), 9, i) for i, x in enumerate((-27, -15, 17, 30))]
    def act(s, r, u, t): wsea(r, t, 0, -14, 44); k = u / 3.58; smoke(r, t * 1.6, 40, lerp(.7, 1.25, k)); ship(r, (-12, 27, .2), .75, t, 1); ship(r, (12, 33, .2), .70, t, 0); cam((lerp(-5, 2, k), lerp(-46, -38, k), 14), (0, 60, lerp(22, 29, k)), 40)
class D:   # Ash covers the streets.
    d = (8.10, 9.80)
    def set(s, r): pr(fog=((.50, .47, .42), 20, 150, .65)); sun(r, 3.0, (-9, -11, 13), (1, .92, .82)); sky(r, SOOT, 0, 95, 240); mount(r, .8); street(r)
    def act(s, r, u, t): smoke(r, t * 1.6, 40, 1.3); ashfall(r, t, 420, ((-13, 13), (-12, 40), (0, 40))); k = u / 1.7; cam((lerp(-1.5, 1, k), lerp(-26, -22, k), 9), (0, 20, 14), 34)
class E_:   # Snakes come down from the mountain.
    d = (9.80, 12.25)
    def set(s, r): pr(fog=((.50, .47, .42), 20, 150, .65)); sun(r, 3.0, (-9, -11, 13), (1, .92, .82)); sky(r, SOOT, 0, 95, 240); mount(r, .8); street(r)
    def act(s, r, u, t):
        ashfall(r, t, 260, ((-11, 11), (-12, 30), (0, 30))); k = u / 2.45
        for i, (x, y, a, q) in enumerate(((-2.6, 6, 4, 1.15), (2.9, 11, -8, 1.25), (-5.6, 16, 14, 1.2), (6.0, 21, -10, 1.2), (.2, 25, 0, 1.3), (-3.4, 33, 8, 1.3), (3.6, 38, -5, 1.3))): snake(r, (x, y - 5.5 * u, .25), a + 5 * math.sin(t * 2 + i), t + i, 9, q, i * 1.7)
        cam((lerp(1.5, -1, k), -22, lerp(7.5, 6.6, k)), (0, 6, lerp(4.5, 5.5, k)), 34)
class F_:   # But the newspaper says there's no danger.
    d = (12.25, 15.40)
    def set(s, r): pr(fog=((.50, .47, .42), 20, 150, .65)); sun(r, 3.2, (-7, -13, 11), (1, .96, .90)); sky(r, SOOT, 0, 95, 240); mount(r, .8); street(r)
    def act(s, r, u, t):
        smoke(r, t * 1.6, 40, 1.3); ashfall(r, t, 160, ((-9, 9), (-9, 20), (0, 30))); k = ss(.0, .8, u); g = empty(r, (0, -6, lerp(5.5, 9.8, k)), (-6, 1.5 * math.sin(t * 1.3), 1.5)); dk = (.035, .032, .045)
        printed(g, 8.6, 10.6, [('LES COLONIES', 0, 4.35, 1.10, dk, 'Rozha.ttf'), ('SAINT-PIERRE, 7 MAY 1902', 0, 3.42, .52, dk, 'Rozha.ttf'), ('NO DANGER', 0, 2.0, 1.32, (.50, .035, .025), 'Rozha.ttf')]); bars_(g, [(0, 3.05, 7.8, .06), (0, 3.80, 7.8, .06), (0, 1.15, 7.8, .05)] + [(x, z, 2.1 * (.6 if (i + j) % 7 == 6 else 1), .10) for i, x in enumerate((-2.75, 2.75)) for j, z in enumerate(np.arange(.7, -4.9, -.32))] + [(0, z, 2.6, .10) for z in np.arange(-2.6, -4.9, -.32)])
        e = empty(g, (0, -.08, -.75)); v = np.array([(-1.3, 0, -1.4), (1.3, 0, -1.4), (1.3, 0, 1.4), (-1.3, 0, 1.4)], float); obj('pic', v, np.array([(0, 1, 2, 3)]), flat('pic', (.50, .46, .37)), parent=e); obj('hill', np.array([(-1.3, -.02, -1.3), (1.3, -.02, -1.3), (.35, -.02, .5), (-.25, -.02, .5)]), np.array([(0, 1, 2, 3)]), flat('type', (.10, .09, .09)), parent=e)
        for s_ in (-1, 1): h = empty(g, (s_ * 4.35, -.25, -1.6), (0, s_ * 8, 0)); h.scale = (1.5,) * 3; v, f, c = geo(('ph', s_), lambda: P.hand(curl=(.62, .60, .62, .66), thumb=.80, spread=.06, side=s_, skin=(.215, .098, .050), dirt=0, lines=0, h=.016)); obj('hand', v, f, mat('skin', skin_mat), c, parent=h); cloth_arm(h, (0, .03, -.10), (s_ * .9, .5, -5.0), .30, .50, (.62, .54, .40), 2)
        cam((lerp(.8, -.4, u / 3.15), lerp(-32, -28, u / 3.15), 11), (0, -4, 9.6), 38)
class G_:   # The next morning, the mountain bursts open.
    d = (15.40, 18.58)
    def set(s, r): pr(fog=SMOG); sun(r, 3.4, (-9, -11, 13), (1, .90, .76)); sky(r, DUSK, 0, 95, 240); mount(r, .5, 1); quay(r); town(r, .5)
    def act(s, r, u, t):
        wsea(r, t, 0, -14, 44); b = max(0, u - 1.62); smoke(r, t * 1.6, 40, 1.2 + .4 * b); R = np.random.RandomState(3); k = u / 3.18
        if b > 0: nuee(r, [((-4 + 13 * q[0] * min(1, .3 + b)) + 7 * q[1] * b, lerp(136, 98, q[2] * min(1, b * .8)), lerp(47, 27, q[2] * min(1, b * .8)) + 7 * b * q[3], min(1, b * 3 + .1) * lerp(4, 9, .5 + .5 * q[1])) for q in np.random.RandomState(4).uniform(-1, 1, (34, 4)) * (.8, 1, .5, 1) + (0, 0, .5, .3)], t * 1.4)
        q = .5 * math.exp(-3 * b) * math.sin(b * 60) if b > 0 else 0; z = ss(1.2, 3.18, u); cam((q, lerp(-40, -14, z), lerp(14, 26, z) + q), (0, 60, lerp(27, 34, z)), lerp(40, 46, z))
def flow(yf, n=70, x=(-60, 60), H_=30, seed=5, top=(-4, 128, 44), w=1.):
    """Lobes of the cloud between the summit and its front at y = yf"""
    L = []
    for q in np.random.RandomState(seed).rand(n, 5): a = q[0] ** .75; y = lerp(top[1], yf, a); sp = (.18 + .82 * a); L.append((lerp(top[0], 0, a) + (q[1] - .5) * (x[1] - x[0]) * sp * w, y + 5 * (q[2] - .5), max(2, lerp(top[2] - 4, 3, a ** .8) + H_ * q[3] ** 1.4 * (.35 + .65 * a)), lerp(6, 11.5, q[4]) * (.7 + .45 * a)))
    return L
class H_:   # It isn't lava.
    d = (18.58, 19.62)
    def set(s, r): pr(fog=((.52, .26, .13), 90, 260, .5)); sun(r, 3.4, (-9, -11, 13), (1, .82, .62)); sky(r, FIRE, 0, 95, 240); mount(r, .5, 1, -20)
    def act(s, r, u, t): nuee(r, flow(lerp(100, 88, u), 60, (-52, 52), 26), t * 1.4); cam((0, 0, 34), (0, 100, lerp(31, 29, u)), 44)
class I_:   # It's a burning cloud of gas and ash.
    d = (19.62, 21.52)
    def set(s, r): pr(fog=None); sun(r, 3.6, (-9, -11, 13), (1, .80, .58)); sky(r, FIRE, 0, 95, 240)
    def act(s, r, u, t): k = u / 1.9; R = np.random.RandomState(8); nuee(r, [(X, Y - 12 * k, Z, S) for X, Y, Z, S in [(q[0] * 44 - 22, 26 + 26 * q[1], -8 + 44 * q[2] * (.4 + .6 * q[1]), 5.5 + 5 * q[3]) for q in R.rand(64, 4)]], t * 1.8, hot=1.5); cam((0, -26, 12), (0, 20, 13), 40)
class J:   # In about a minute, it covers the town.
    d = (21.52, 24.58)
    def set(s, r): pr(fog=((.52, .26, .13), 90, 260, .4)); sun(r, 3.4, (-9, -11, 13), (1, .82, .62)); sky(r, FIRE, 0, 95, 240); mount(r, .5, 1); quay(r); town(r, .5)
    def act(s, r, u, t): wsea(r, t, 0, -14, 44); k = u / 3.06; nuee(r, flow(lerp(86, 40, k ** .85), 90, (-74, 74), 34, w=1.1), t * 1.5); ship(r, (-12, 27, .2), .75, t, 1); ship(r, (12, 33, .2), .70, t, 0); cam((0, lerp(-42, -46, k), 14), (0, 60, 26), 40)
RU = [(-24, 14, 15, 11, 1), (-7, 26, 14, 13, 2), (13, 20, 15, 9, 3), (29, 30, 16, 14, 4), (-34, 36, 18, 15, 5), (4, 42, 20, 12, 6), (22, 52, 16, 13, 7), (-16, 54, 18, 14, 8), (40, 60, 20, 12, 9)]
def dead(r, y0=62): pr(fog=((.44, .41, .38), 25, 170, .75)); sun(r, 2.6, (-9, -11, 13), (1, .94, .86), .7); sky(r, SOOT, 0, 95, 240); mount(r, 1.); ashground(r)
class K:   # Twenty eight thousand people.
    d = (24.58, 26.32)
    def set(s, r): dead(r); broken(r, RU); rubble(r, 300)
    def act(s, r, u, t): smoke(r, t, 34, .8); ashfall(r, t, 260, ((-22, 22), (-14, 30), (0, 34)), 3); k = u / 1.74; cam((lerp(-3, 3, k), -34, lerp(17, 19, k)), (0, 30, 17), 34)
class L_:   # Gone.
    d = (26.32, 27.62)
    def set(s, r): dead(r); broken(r, [(-16, 13, 20, 16, 11), (15, 16, 20, 14, 12)]); rubble(r, 90, (-16, 16), (3, 14), 5, (.3, 1.1))
    def act(s, r, u, t):   # the town's clocks stopped at about eight
        g = empty(r, (0, 0, 4.1), (-14, 13, 0)); a = np.linspace(0, 2 * np.pi, 80); v, f = lathe([(.001, 0), (4.6, 0), (4.7, .5), (4.2, .7), (4.1, .35), (.001, .35)], 80); obj('clock', np.array(v)[:, [0, 2, 1]] * (1, -1, 1), f, flat('brass', (.30, .22, .11), .6), parent=g); o = obj('face', np.concatenate([[(0, -.42, 0)], np.stack([4.05 * np.cos(a), 0 * a - .42, 4.05 * np.sin(a)], 1)]), np.array([(0, i, i + 1) for i in range(1, 80)]), flat('dial', (.72, .67, .54)), parent=g); dk = flat('type', (.05, .045, .06))
        for i in range(12): q = math.radians(90 - 30 * i); text(g, ('XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')[i], (3.2 * math.cos(q), -.47, 3.15 * math.sin(q)), .98, (.05, .045, .06)).data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts', 'InterDisplay-Black.otf'), check_existing=True)
        for an, l, w in ((90 - 30 * (8 + 1.5 / 60), 2.0, .30), (90 - 6 * 1.5, 2.75, .20)): q = math.radians(an); beam(g, (0, -.55, 0), (l * math.cos(q), -.55, l * math.sin(q)), w, .1, dk, n=4)
        ashfall(r, t, 200, ((-12, 12), (-12, 14), (0, 24)), 3); cam((lerp(1, .3, u / 1.3), lerp(-25, -22, u / 1.3), 8.2), (0, 0, 6.4), 38)
def side(r, ash=1): dead(r); cell(empty(r, (0, 0, 0), (0, 0, -52)), ash=ash); broken(r, [(-30, 26, 18, 13, 4), (28, 30, 18, 12, 8)]); rubble(r, 200, (-34, 34), (-4, 50), 7, (.4, 1.6), lambda x, y: abs(x) + abs(y - 9) > 26)
class M_:   # But his cell has thick stone walls.
    d = (27.62, 29.98)
    def set(s, r): side(r)
    def act(s, r, u, t): smoke(r, t, 34, .8); ashfall(r, t, 240, ((-22, 22), (-24, 20), (0, 34)), 3); k = u / 2.36; cam((lerp(-3, 1, k), lerp(-52, -44, k), 14), (0, 6, 14), 40)
class N:   # And one small opening, that faces away from the volcano.
    d = (29.98, 33.80)
    def set(s, r):
        pr(); sun(r, 3.4, (-6, -12, 14)); sky(r, DAY, 0, 60); q = np.linspace(0, 1, 120); m = lambda x: 3 + 34 * np.exp(-((x + 23) / 11.5) ** 2 * .9); x = np.linspace(-34, 34, 200); v, f = grid(np.stack([x, x], 1), 0 * np.stack([x, x], 1) + 4, np.stack([0 * x - 20, np.minimum(m(x), 31 + .5 * np.sin(x * 2))], 1)); obj('mt', v, f, flat('mt', (.12, .235, .095)), parent=r); v, f = grid(np.stack([x, x], 1), 0 * np.stack([x, x], 1) + 3.6, np.stack([0 * x + np.minimum(24 + 1.2 * np.sin(x * 1.7), np.minimum(m(x), 31)), np.minimum(m(x), 31 + .5 * np.sin(x * 2))], 1)); obj('mtop', v, f, flat('mtop', (.33, .28, .22)), parent=r)
    def act(s, r, u, t):
        g = empty(r, (-1.0, 0, 2.2)); S = flat('cut', (.52, .47, .37)); D_ = flat('hole', (.045, .040, .060)); W_ = 11.0
        for at, sz in (((-W_ / 2, 0, 5), (3.4, 2, 10)), ((0, 0, 11.4), (W_ + 3.4, 2, 3.2)), ((0, 0, -.6), (W_ + 6, 2, 1.4)), ((W_ / 2, 0, 9.3), (3.4, 2, 1.6)), ((W_ / 2, 0, 3.4), (1.0, 2, 6.8))): box(g, at, sz, S if sz[0] != 1.0 else flat('door', (.29, .165, .080)), 3, .12)
        box(g, (0, 1.6, 5), (W_, .4, 10), D_, 1, .02); e = empty(g, (-.6, -.2, 6.05), (0, 0, 60)); e.scale = (.58,) * 3; cyp(e, mo('dread', u, (1.4,)), DN, HDN)
        k = ss(.35, 2.0, u); P0 = np.array([(-17, 27), (-8, 22.5), (2, 17.5), (12, 16.5), (22, 13)], float); qq = np.linspace(0, 1, 60); px = np.interp(qq, np.linspace(0, 1, 5), P0[:, 0]); pz = np.interp(qq, np.linspace(0, 1, 5), P0[:, 1]); L = [(px[i] , 1.2 - 1.8 * ((i * 7) % 3), pz[i] + 1.7 * math.sin(i * 1.9), 2.3 + .9 * math.sin(i * 2.7)) for i in range(0, 60, 2) if qq[i] < k * 1.02]
        if L: nuee(r, L, t * 1.4, hot=1.5)
        a = pop(1.0, 1.4, u)
        if a > .03: h = empty(r, (-1.0 + W_ / 2 + 2.1, -1.3, 2.2 + 7.7)); h.scale = (a * .82,) * 3; obj('arr', *quads(np.array([(0, 0, 0), (1.9, 0, 1.5), (1.9, 0, .55), (4.4, 0, .55), (4.4, 0, -.55), (1.9, 0, -.55), (1.9, 0, -1.5)]), np.array([(0, 2, 1, 1), (0, 5, 2, 2), (0, 6, 5, 5), (2, 5, 4, 3)])), glow(RED, 1.0), parent=h)
        cam((lerp(-2.5, .5, u / 3.82), -55, 15), (lerp(-2.5, .5, u / 3.82), 0, 15), 38); [setattr(o, 'visible_shadow', False) for o in g.children_recursive if hasattr(o, 'visible_shadow')]
def inside(r, e=1): pr(); world((.30, .34, .48), .30); light('AREA', (7.5, -11, 15), (0, 0, 7), 900 * e, (1, .80, .50), 1.2).parent = r; light('AREA', (-9, -10, 8), (0, 0, 7), 160 * e, (.50, .62, 1), 5).parent = r; room(r)
def slot(r, t, u, k):
    """The door from inside, at the right: a barred slot with fire behind it"""
SIT = [((-.95, -3.6, -9.6), (-.1, -1, .1)), ((.95, -3.6, -9.6), (.1, -1, .1))]
def ashjet(r, t, k, n=46, src=(5.6, -1.3, 13.9)):
    if k <= .02: return
    L = []
    for i, q in enumerate(np.random.RandomState(6).rand(n, 4)): a = (q[0] + t * .8) % 1; L.append((src[0] - 9.5 * a + 1.6 * (q[1] - .5) * (1 + 2 * a), src[1] + .6 * (q[2] - .5), src[2] - 6.5 * a ** 1.4 + 4.5 * (q[3] - .5) * a, k * lerp(.35, 1.15, a) * min(1, (1 - a) * 4)))
    nuee(r, L, t * 2, hot=1.0, fine=0); lit(many(r, 'spark', [(ico(1, 1)[0] * .09 + (src[0] - 9.5 * ((q[0] + t * 1.3) % 1) + 2 * (q[1] - .5), -5.6 + 3 * q[2], src[2] - 7 * ((q[0] + t * 1.3) % 1) + 6 * (q[3] - .5)), ico(1, 1)[1]) for q in np.random.RandomState(9).rand(60, 4)], glow((1., .42, .06), 1.0)))
class O_:   # For a moment, hot ash blows in.
    d = (33.80, 36.05)
    def set(s, r): inside(r, 1.3)
    def act(s, r, u, t): k = ss(.5, 1.1, u); ashjet(r, t, k); cyp(empty(r, (lerp(-1.6, -2.8, k), -3.2, 10.3), (0, -8 * k, lerp(28, 20, k))), mo(M(F('neutral', brow_in=.05), F('dread', lid_up=1.1, open=.35), k), u), [DN[0], (V3((1.6, -.4, -5), (2.0, -2.2, -.2), k), V3((.6, .7, -.3), (1, .1, -.5), k))], [HDN[0], (OPEN, aim(V3((-.05, -.25, -1), (.3, -.2, 1), k), V3((-1, 0, 0), (.9, -.2, 0), k)))], rot=(0, 0, 14), gaze=(14, 8)); lit(back_glow(r, k)); cam((0, lerp(-29, -26, u / 2.25), 10.5), (0, 0, 9.6), 38)
def grid_(r): ir = flat('iron', (.060, .064, .080), .5); [beam(r, (x, -.75, 12.9), (x, -.75, 15.1), .26, m=ir, n=6) for x in (4.85, 5.75, 6.65)]; [box(r, (5.75, -.7, z), (4.4, .6, .40), ir, 2, .03) for z in (12.8, 15.2)]; [box(r, (x, -.7, 14), (.4, .6, 2.8), ir, 2, .03) for x in (3.8, 7.7)]; return r
def back_glow(r, k): v = np.array([(3.9, -.45, 12.9), (7.6, -.45, 12.9), (7.6, -.45, 15.1), (3.9, -.45, 15.1)], float); return obj('slot', v, np.array([(0, 1, 2, 3)]), glow(tuple(round(float(q), 2) for q in lerp(np.array((.80, .70, .48)), np.array((.95, .30, .05)), round(k, 1))), 1.0), parent=grid_(r))
class P_:   # It burns his hands and his back.
    d = (36.05, 37.95)
    def set(s, r): inside(r, 1.5)
    def act(s, r, u, t): ashjet(r, t, 1 - .5 * ss(1.2, 1.9, u)); lit(back_glow(r, 1)); cyp(empty(r, (-2.2, -4.2, 9.0 + .12 * math.sin(t * 22)), (14, -10, -38)), mo(F('dread', squint=.8, open=.5), u), [((-1.5, -2.4, -.9), (-1, .2, -.6)), ((1.4, -2.3, -.5), (1, .2, -.6))], [(OPEN, aim((.5, .3, 1), (.2, 1, 0))), (OPEN, aim((-.5, .3, 1), (-.2, 1, 0)))], rot=(24, 0, 0), ash=.5); cam((0, lerp(-24, -21, u / 1.9), 10.5), (-.6, 0, 8.8), 38)
class Q:   # And then, silence.
    d = (37.95, 39.88)
    def set(s, r): inside(r, .55)
    def act(s, r, u, t): lit(back_glow(r, .0)); ashfall(r, t, 150, ((-9, 11), (-12, -1), (0, 19)), 1.2, .085); cyp(empty(r, (-1.0, -3.6, 5.5), (-6, 0, -14)), mo(M(F('neutral', squint=1.0), F('dread', open=.04, lid_up=.9), ss(.5, .9, u)), u), [((-1.22, -2.65, -3.1), (-1, .1, -.6)), ((1.22, -2.65, -3.1), (1, .1, -.6))], [(REST, aim((.2, -.9, -.2), (0, 0, -1))), (REST, aim((-.2, -.9, -.2), (0, 0, -1)))], [((-1.35, -4.9, -5.2), (-.25, -.2, 1)), ((1.55, -4.6, -5.2), (.25, -.2, 1))], rot=(4, 0, lerp(0, 24, ss(.7, 1.3, u))), gaze=(lerp(0, 12, ss(.6, 1.2, u)), 10 * ss(.6, 1.2, u)), ash=1); cam((0, lerp(-27, -25, u / 1.93), 9.0), (0, 0, 7.6), 38)
class R_:   # He lives on rainwater.
    d = (39.88, 41.35)
    def set(s, r): inside(r, .8)
    def act(s, r, u, t):
        lit(back_glow(r, .0)); b, f = ico(1, 3); D = [((.35 + .25 * math.sin(i * 9), -5.6, lerp(20, 8.9, ((t * 1.5 + i / 4) % 1) ** 2)), 1) for i in range(4)]; lit(many(r, 'drop', [(b * (.11, .11, .26) + p, f) for p, _ in D], glow((.50, .72, .80), 1.0)))
        cyp(empty(r, (0, -2.4, 9.6), (0, 0, 6)), mo(F('neutral', open=.10, squint=.35), u, (.7,)), [((-.42, -3.0, -1.6), (-1, .2, -.8)), ((.72, -3.0, -1.6), (1, .2, -.8))], [(dict(curl=(.35, .32, .32, .36), thumb=.3, spread=.02), aim((.55, -.75, .10), (.25, 0, 1))), (dict(curl=(.35, .32, .32, .36), thumb=.3, spread=.02), aim((-.55, -.75, .10), (-.25, 0, 1)))], rot=(16, 0, 0), gaze=(0, -16), ash=.7); v, q = ico(.42, 3); obj('water', v * (1, .8, .18) + (.15, -5.75, 8.35), q, flat('water', (.30, .52, .60), .15), parent=r); cam((lerp(2, .6, u / 1.47), -21, 11.8), (0, -2, 9.2), 40)
MEN = [dict(coat=(.10, .16, .26), hose=(.30, .26, .19), skin=(.40, .215, .125), hcol=(.03, .02, .015), brd=(.32, 1000), cap=(.52, .44, .27)), dict(coat=(.66, .60, .47), hose=(.14, .13, .13), skin=(.24, .115, .062), hcol=(.012, .010, .010), cap=(.12, .10, .10)), dict(coat=(.34, .12, .075), hose=(.24, .22, .18), skin=(.30, .150, .085), hcol=(.012, .010, .010), brd=(.20, 700), cap=(.60, .52, .33))]
def finder(par, i, m, u, arms=DN, hands=HDN, legs=1, rot=(0, 0, 0), gaze=(0, 0), bl=()): return chap(par, mo(m, u, bl), arms, hands, legs, rot, gaze, tie=None, **{**dict(hair=(.36, .10, .034, 2000)), **MEN[i]})
class S:   # Until days later, somebody hears him
    d = (41.35, 43.38)
    def set(s, r): dead(r); broken(r, [(-22, 17, 17, 14, 1), (20, 20, 18, 13, 3), (0, 36, 20, 12, 6)]); rubble(r, 120, (-26, 26), (3, 34), 9, (.4, 1.6))
    def act(s, r, u, t):
        k = ss(.5, .85, u); EAR = [DN[0], (V3((1.6, -.4, -5), (1.42, -.62, -.95), k), V3((.6, .7, -.3), (1, .1, -.7), k))]; smoke(r, t, 34, .8)
        finder(empty(r, (0, 0, 10.2)), 0, M(F('neutral'), F('dread', open=.16, lid_up=1.0), k), u, EAR, [HDN[0], (OPEN, aim(V3((-.05, -.25, -1), (-.12, .15, 1), k), V3((-1, 0, 0), (-.8, -.6, 0), k)))], rot=(0, 0, lerp(0, 26, k)), gaze=(12 * k, 0)); finder(empty(r, (-4.6, 3.0, 10.0), (0, 0, 10)), 1, M(F('neutral'), F('neutral', brow_out=.10, lid_up=.8), k), u, rot=(0, 0, 26 * k)); finder(empty(r, (4.7, 3.4, 10.5), (0, 0, -8)), 2, M(F('neutral'), F('neutral', brow_in=.09, lid_up=.6), k), u, rot=(0, 0, 30 * k)); cam((lerp(-1, .6, u / 2.03), lerp(-27, -24.5, u / 2.03), 11), (0, 0, 9.4), 38)
class T_:   # scream.
    d = (43.38, 44.52)
    def set(s, r): dead(r); front(r, ash=1, gr=(.33, .315, .30))
    def act(s, r, u, t): k = ss(0, .25, u); atgrate(r, F('dread', open=.25 + .75 * k, squint=.55 * k), u, rot=(-10 * k, 0, 0), ash=1); cam((lerp(1.2, .5, u / 1.14), lerp(-17, -14.5, u / 1.14), 11.4), (0, 0, 11.4), 44)
class U_:   # They set him free.
    d = (44.52, 45.82)
    def set(s, r): dead(r); cell(r, ash=1, closed=0); ashground(r, lambda x, y: 0 * x - .3)
    def act(s, r, u, t):
        k = ss(-.1, .8, u); doorleaf(r, 112 * k); smoke(r, t, 34, .8); q = ss(.35, 1.25, u); cyp(empty(r, (0, lerp(3.4, -1.2, q), 10.4)), mo(M(F('neutral', squint=.9, brow_in=.06), F('laugh', open=.10, squint=.25), ss(.75, 1.2, u)), u), [DN[0], (V3((1.6, -.4, -5), (.95, -2.0, .95), ss(.25, .6, u) - ss(.95, 1.3, u) * .6), (1, .1, -.5))], [HDN[0], (OPEN, aim(V3((-.05, -.25, -1), (-.9, -.1, .35), ss(.25, .6, u)), V3((-1, 0, 0), (0, 1, 0), ss(.25, .6, u))))], walk_legs(u * 6), ash=1); cam((lerp(2.5, .5, u / 1.3), lerp(-30, -26, u / 1.3), 11), (0, 0, 9.6), 38)
class V_:   # And a circus put him on show,
    d = (45.82, 47.50)
    def set(s, r): pr(fog=((.30, .17, .11), 40, 110, .45)); sun(r, 3.2, (-7, -13, 15), (1, .90, .72)); tent_(r); g = empty(r, (0, 9, 0)); g.scale = (.60,) * 3; cell(g); drum(empty(r, (0, -4, 0)))
    def act(s, r, u, t): k = ss(.15, .7, u); cyp(empty(r, (0, -4.2, 12.5)), mo('laugh', u, (1.1,)), [((-3.3, -.8, lerp(-4.0, 1.4, k)), (-.6, .5, -1)), ((3.3, -.8, lerp(-4.0, 1.4, k)), (.6, .5, -1))], [(OPEN, aim((-.7, -.1, .8), (0, -1, 0))), (OPEN, aim((.7, -.1, .8), (0, -1, 0)))]); cam((lerp(-3, 3, u / 1.68), lerp(-38, -32, u / 1.68), 13), (0, 0, 12.5), 36)
class W:   # as the man who lived through doomsday.
    d = (47.50, 49.88)
    def set(s, r):
        pr(); sun(r, 3.4, (-9, -11, 13)); planks(r, -30, 30, -1, 1); g = empty(r, (0, 6, 0), (90, 0, 0)); planks(g, -30, 30, -4, 40, 3.0, (.30, .205, .12)); e = empty(r, (0, 5.2, 13)); dk = (.035, .032, .055); rd = (.50, .035, .025); fo = 'Rozha.ttf'
        printed(e, 14.4, 21, [('THE MAN WHO', 0, 8.6, 1.55, dk, fo), ('LIVED THROUGH', 0, 6.85, 1.42, dk, fo), ('DOOMSDAY', 0, 4.65, 2.15, rd, fo), ('BARNUM & BAILEY', 0, -9.0, 1.15, dk, fo)], (.78, .70, .50)); q = lambda P_, c, y, n: obj(n, *quads(np.array([(x, y, z) for x, z in P_], float), np.array([(0, i, i + 1, i + 1) for i in range(1, len(P_) - 1)])), flat(n, c, .95), parent=e)
        q([(-6.4, -7.8), (6.4, -7.8), (6.4, 3.9), (-6.4, 3.9)], (.60, .20, .070), -.05, 'psky'); q([(-6.4, -4.2), (6.4, -4.2), (1.5, 1.2), (.4, .7), (-1.0, 1.2)], (.13, .11, .14), -.10, 'pmt'); a = np.linspace(0, 2 * np.pi, 30)
        [q([(x, z)] + list(zip(x + s_ * np.cos(a), z + s_ * np.sin(a))), c, -.12 - .012 * i, 'pcl%d' % i) for i, (x, z, s_, c) in enumerate(((.3, 1.7, .9, (.36, .28, .24)), (1.4, 2.4, 1.2, (.42, .33, .275)), (3.0, 2.6, 1.25, (.36, .28, .24)), (4.6, 2.7, 1.1, (.42, .33, .275))))]; q([(-6.4, -7.8), (6.4, -7.8), (6.4, -5.6), (-6.4, -5.0)], (.30, .20, .10), -.14, 'pgr'); bars_(e, [(0, 9.85, 13.2, .14), (0, -9.95, 13.2, .14), (-6.7, 0, .14, 19.8), (6.7, 0, .14, 19.8)], rd); s.e = e
    def act(s, r, u, t): g = empty(r, (0, 4.72, 12.3)); g.scale = (.70, .10, .70); cyp(g, mo('laugh', 0), [((-2.6, -.8, 1.4), (-.6, .5, -1)), ((2.6, -.8, 1.4), (.6, .5, -1))], [(OPEN, aim((-.6, -.1, .8), (0, -1, 0))), (OPEN, aim((.6, -.1, .8), (0, -1, 0)))]); k = u / 2.38; cam((lerp(-1.2, .8, k), lerp(-36, -30, k), 11.9), (0, 5, 11.6), 38)
class X_:   # His cell is still standing.
    d = (49.88, 99)
    def set(s, r): pr(fog=((.72, .70, .56), 60, 210, .45)); sun(r, 3.8, (-9, -11, 13)); sky(r, DAY, 0, 95, 240); cloud(r, [(-30, 74, 44, 3), (34, 64, 50, 2.6)], (.86, .82, .70), 238); mount(r); cell(r, moss=1); ground(r, lambda x, y: 0 * x - .02, meadow, (-60, 60), (-30, 100)); [palm(r, (x, y, 0), h, i) for i, (x, y, h) in enumerate(((-22, 16, 20), (21, 12, 17), (27, 24, 22)))]; tufts(r, lambda x, y: 0 * x, 140, (-24, 24), (-14, 1), h=1.2)
    def act(s, r, u, t): k = u / 3.2; cam((lerp(6, -3, k), lerp(-40, -48, k), 12), (0, 0, lerp(16, 20, k)), 40)
SH = [A, B, C, D, E_, F_, G_, H_, I_, J, K, L_, M_, N, O_, P_, Q, R_, S, T_, U_, V_, W, X_]
if __name__ == '__main__': main(SH, os.path.dirname(os.path.abspath(__file__)))
