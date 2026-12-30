"""Thunderbird and Whale, shot by shot, as silk embroidery (folk.py). Sources: Ludwin et al., Seismological Research Letters 2005 (stories of the Cascadia coast; Pachena Bay village on Vancouver Island lost at night); Atwater et al., The Orphan Tsunami of 1700 (USGS); ghost forest tree rings end in 1699; Japanese records of 27-28 January 1700 (Genroku 12, month 12, day 8), a wave without an earthquake; earthquake 26 January 1700, about 9 PM, magnitude 8.7 to 9.2. The moon that night was a week old: a half moon, right side lit, low in the west over the sea."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from silk import *
FOLK = 1; KW = {}
mo = lambda m, u, bl=(): blink(F(m) if isinstance(m, str) else m, u, bl)
CL = [(-26, 26, 7, 1), (25, 44, 8, -1), (30, 16, 6, -1), (-28, 56, 6, 1)]
def night_(r, t=0, cl=CL, st=130, moon=None, k=1, e=3.4):
    moonlight(r, e); sky(r, SKY, 0, 70); stars(r, st); clouds(r, cl)
    if moon: halfmoon(r, *moon)
def halfmoon(r, x, z, R_, y=128):
    """First quarter: the right half is lit"""
    a = np.linspace(-np.pi / 2, np.pi / 2, 40); v = np.concatenate([[[x, y, z]], np.stack([x + R_ * np.cos(a), 0 * a + y, z + R_ * np.sin(a)], 1), [[x, y, z + R_]]]); v = np.concatenate([np.stack([x + R_ * np.cos(a), 0 * a + y, z + R_ * np.sin(a)], 1), np.stack([x + R_ * .06 * np.cos(a), 0 * a + y, z + R_ * np.sin(a)], 1)]); i = np.arange(39); lit(obj('moon', v, np.stack([i, i + 1, i + 41, i + 40], 1), glow((.90, .78, .48), 1.0), parent=r, smooth=False))
    b = np.linspace(np.pi / 2, 3 * np.pi / 2, 40); lit(lines(r, [np.stack([x + R_ * np.cos(b), 0 * b + y, z + R_ * np.sin(b)], 1)], .10, glow((.42, .34, .34), 1), 4, 'moonr'))
def shore(x, y): return np.where(y < 20, -3.2 + 3.4 * smooth(-2, 20, y), .2 + 5.0 * smooth(26, 90, y)) + .25 * np.sin(x * .13 + y * .1)
def sandy(X, Y, Z): q = noise3(np.stack([X.ravel(), Y.ravel() * 2, 0 * X.ravel()], 1), .18, 3).reshape(X.shape); s = np.where((q > .25)[..., None], (.40, .24, .17), (.30, .165, .135)); g = np.where((q > .1)[..., None], (.055, .17, .105), (.040, .115, .085)); return np.where((Y > 30 + 3 * q)[..., None], g, s)
VIL = [(-15, 34, -10, .50, 1), (13, 42, 9, .50, 2), (-24, 62, -6, .52, 3), (3, 70, 2, .52, 4), (31, 74, 12, .52, 5)]
WOOD_ = [(x, y, h, i) for i, (x, y, h) in enumerate([(-40, 88, 44), (-30, 96, 54), (-20, 90, 48), (-9, 98, 58), (1, 92, 50), (11, 99, 60), (21, 91, 47), (31, 97, 56), (42, 90, 48), (-46, 74, 46), (47, 76, 48), (-15, 104, 66), (6, 106, 68), (26, 106, 64), (-35, 108, 62), (38, 108, 66)])]
def village(r, t=0, shake=0, glow_=1, trees=1):
    for x, y, rot, s, i in VIL: house(r, (x + .5 * shake * math.sin(t * 31 + i), y, float(shore(np.array(x * 1.), np.array(y * 1.))) - .2), rot, s, i, glow_, tilt=2.2 * shake * math.sin(t * 27 + 2 * i))
    if trees: [cedar(r, (x, y, float(shore(np.array(x * 1.), np.array(y * 1.))) - .5), h, i % 5, sway=h * .10 * shake * math.sin(t * 19 + i) + .3 * math.sin(t * .8 + i)) for x, y, h, i in WOOD_]
class A:   # For three hundred years: Thunderbird carries Whale off through the night
    d = (0, 2.95)
    def set(s, r): pr(); night_(r)
    def act(s, r, u, t):
        k = u / 2.95; f = math.sin(u * 4.3 + .6); silksea(r, t, -9.5, -22); e = empty(r, (0, 0, 13.4 + .7 * f - .4), (0, 3 * math.sin(u * 2), 0)); bird(e, 26 + 11 * f, 14, 10 - 14 * f, .95, head=(26, 8), legs='hang', grip=1, op=.7 * ss(.2, .6, u), t=t); w = empty(r, (.4, -.2, 4.1 + .7 * f), (0, -7 + 3 * math.sin(u * 2.2), 12)); w.scale = (.66,) * 3; whale(w, u * 1.7, 1.2, 3.2, .8); cam((lerp(-3, 2, k), lerp(-41, -36, k), 6), (0, 0, lerp(8.6, 9.4, k)), 30)
FLK = [(-5.0, 9.6, 18, 0, 1), (5.0, 9.8, -18, 0, 2), (-4.9, 1.6, 52, 1, 3), (5.0, 1.9, -52, 1, 1)]
class B:   # families on the coast told a story: an old woman by the fire
    d = (2.95, 4.5)
    def set(s, r): pr(); world((.45, .32, .60), .35); light('SUN', (-6, -10, 14), (0, 0, 0), 1.4, (.95, .82, .90), .1).parent = r; inside(r); matt(r, (0, 4.5, 0), 9, 6); chest(r, (-11.5, 9.5, 3.1), 1.0, rot=8); chest(r, (11.8, 9.2, 3.1), .9, (.30, .13, .06), -10)
    def act(s, r, u, t):
        fire(empty(r, (0, -3.0, 0)), t, 1.0, 1900); k = ss(0, 1.2, u); e = empty(r, (0, 4.8, 6.6), (4, 0, 0)); h = .6 * math.sin(u * 2.4); sit(e, mo(M(F('neutral', open=.35, brow_in=.02, brow_out=.05, lid_up=.65, smile=.35), F('neutral', open=.6, brow_in=.05, brow_out=.09, lid_up=.9, smile=.2), .5 + .5 * math.sin(u * 9)), u, (.9,)), [((-2.2, -2.2, -2.2 + h), (-.7, .4, -.6)), ((2.2, -2.2, -1.9 - h), (.7, .4, -.6))], [(OPEN, aim((-.55, -.35, .75), (.5, -.85, 0))), (OPEN, aim((.55, -.35, .75), (-.5, -.85, 0)))], 1, (-3, 0, 5 * math.sin(u * 1.4)), (0, -6), old=1)
        for i, (x, y, rot, kid, c) in enumerate(FLK): g = empty(r, (x, y, 5.0 if kid else 6.3), (3, 0, rot)); g.scale = (.80 if kid else 1,) * 3; sit(g, mo(F('neutral', open=.25 if kid else .05, brow_in=.05, brow_out=.09, lid_up=.9, smile=.4), u, (.5 + .2 * i,)), [((-1.2, -1.75, -3.7), (-.7, .5, -.4)), ((1.2, -1.75, -3.7), (.7, .5, -.4))], [(REST, aim((.3, -.9, -.2), (.2, 0, 1))), (REST, aim((-.3, -.9, -.2), (-.2, 0, 1)))], c, (-6, 0, -rot * .30), (rot * .25, 4), kid=kid, man=(i == 0))
        cam((lerp(1.6, -.6, k), lerp(-19, -16.5, k), 9.0), (0, 4, 6.4), 33)
class C:   # it may remember one real night
    d = (4.5, 7.12)
    def set(s, r): pr(); night_(r); ground(r, shore, sandy, y=(-8, 118)); village(r); [ncanoe(empty(r, (x, y, float(shore(np.array(x * 1.), np.array(y * 1.))) + .9), (4, 0, rot)), 24, i) for i, (x, y, rot) in enumerate(((-8, 15, 62), (6, 17, 74)))]
    def act(s, r, u, t):
        k = u / 2.62; silksea(r, t, -2.2, -14, 12, amp=.25, curls=5, rows=8, w=60)
        for x, y, rot, s_, i in VIL[:3]: smoke_(r, (x, y + 9, 9.5 + float(shore(np.array(x * 1.), np.array(y * 1.)))), t + i, .8)
        q = empty(r, (lerp(34, -20, k), 118, lerp(66, 76, k)), (0, 6, 0)); q.scale = (1.7,) * 3; silhouette(q, u); cam((lerp(-2, 2, k), -30, lerp(15, 12, k)), (0, 30, lerp(20, 21.5, k)), 33)
def smoke_(r, p, t, s=1): 
    P_, W_ = [], []
    for j in range(3): z = np.linspace(0, 16 * s, 40); P_.append(np.stack([p[0] + .5 * j + (.4 + z * .16) * np.sin(z * .42 - t * 1.3 + j), 0 * z + p[1], p[2] + z], 1)); W_.append(np.interp(z / s, [0, 3, 12, 16], [.05, .26, .22, .02]) * s)
    lit(lines(r, P_, W_, glow((.36, .27, .46), 1.0), 5, 'smoke_'))
def silhouette(par, u):
    """The bird far off, one dark shape against the sky"""
    f = math.sin(u * 4); bird(par, 16 + 14 * f, 0, -10 * f, .95, (30, 0), legs='tuck'); m = glow((.006, .004, .018), 1.0)
    for o in par.children_recursive:
        if o.type == 'MESH': o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('material_index', np.zeros(len(o.data.polygons), np.int32)); lit(o)
def mountains(r, y=95, seed=2, c=((.045, .035, .115), (.075, .055, .165)), h=30):
    R = np.random.RandomState(seed)
    for j in range(2):
        x = np.linspace(-80, 80, 400); q = np.stack([x, 0 * x + j * 5, 0 * x], 1); z = h * (.62 + .30 * j) * (1 + .75 * noise3(q, .055, seed + j) + .22 * noise3(q, .19, seed + 4)); v = np.concatenate([np.stack([x, 0 * x + y + 12 * j, z], 1), np.stack([x, 0 * x + y + 12 * j, 0 * x - 20], 1)]); i = np.arange(399); lit(obj('mount%d' % j, v, np.stack([i, i + 1, i + 401, i + 400], 1), glow(c[j], 1.0), parent=r, smooth=False)); s_ = np.where(z > h * (.80 + .25 * j), z - h * (.80 + .25 * j), 0); w = np.concatenate([np.stack([x, 0 * x + y + 12 * j - .5, z], 1), np.stack([x, 0 * x + y + 12 * j - .5, z - s_ * (.7 + .3 * np.sin(x * 2.1))], 1)]); lit(obj('snowc%d' % j, w, np.stack([i, i + 1, i + 401, i + 400], 1), glow((.50, .44, .60), 1.0), parent=r, smooth=False))
class D:   # Thunderbird was enormous
    d = (7.12, 8.95)
    def set(s, r): pr(); night_(r); mountains(r, 80); [cedar(r, (x, 40 + (i % 3) * 5, -8), h, i % 5) for i, (x, h) in enumerate(zip(np.linspace(-24, 24, 11), (20, 26, 22, 28, 20, 24, 27, 21, 26, 22, 25)))]; ground(r, lambda x, y: -8 + 0 * x + .4 * np.sin(x * .3), lambda X, Y, Z: np.tile((.040, .115, .085), X.shape + (1,)), y=(-24, 90)); house(r, (-5, 30, -8), -8, .16, 1); house(r, (5, 32, -8), 8, .16, 2)
    def act(s, r, u, t): k = ss(0, 1.6, u); f = math.sin(u * 3 - .8); e = empty(r, (0, 44, lerp(2, 21, k)), (0, 0, 0)); e.scale = (1.9,) * 3; bird(e, 24 + 12 * f, 12, 8 - 10 * f, 1., head=(12 * math.sin(u * 2), 10), legs='hang', op=.8 * ss(.7, 1.1, u)); cam((0, -26, -3), (0, 40, lerp(13, 16, k)), 31)
def bolt(r, p, seed, w=.5, y=60, c=(1, .86, .42)):
    R = np.random.RandomState(seed); q = [np.array(p, float)]
    for i in range(7): q.append(q[-1] + (R.uniform(2.0, 4.5) * (1 if i % 2 else -1), 0, -R.uniform(4, 7)))
    lit(lines(r, [np.array(q)], [np.linspace(w, w * .15, 8)], glow(c, 1.1), 5, 'bolt')); lit(lines(r, [np.array([q[3], q[3] + (5, 0, -5), q[3] + (4, 0, -9), q[3] + (8, 0, -14)])], [np.array([.6, .5, .3, .05]) * w], glow(c, 1.1), 5, 'bolt'))
class E_:   # when it beat its wings, that was thunder
    d = (8.95, 11.55)
    def set(s, r): pr(); night_(r, cl=[]); [cedar(r, (x, 56 + (i % 3) * 6, -31), h, i % 5) for i, (x, h) in enumerate(zip(np.linspace(-34, 34, 15), (24, 28, 22, 27, 20, 15, 13, 12, 14, 16, 21, 27, 23, 29, 25)))]; ground(r, lambda x, y: -31 + 0 * x + .5 * np.sin(x * .3), lambda X, Y, Z: np.tile((.040, .115, .085), X.shape + (1,)), y=(20, 120)); house(r, (-6, 47, -31), -8, .22, 1); house(r, (6.5, 49, -31), 8, .22, 2)
    def act(s, r, u, t):
        b1, b2 = .42, 1.42; ph = np.interp(u, [0, .30, b1 + .12, 1.0, 1.25, b2 + .14, 2.1, 2.6], [30, 54, -22, 10, 54, -26, 12, 30]); vel = max(0, 1 - abs(u - b1 - .05) / .22) + max(0, 1 - abs(u - b2 - .05) / .22); fl = max([math.exp(-(u - b) * 5) if u > b else 0 for b in (b1 + .10, b2 + .10)])
        clouds(r, [(x * (1 + .10 * fl), z, s_, g) for x, z, s_, g in ((-22, 40, 9, 1), (22, 46, 10, -1), (-26, 18, 9, 1), (25, 22, 9, -1), (-14, 62, 8, 1), (16, 66, 8, -1), (0, 10, 8, 1), (12, 6, 7, -1), (-14, 4, 7, 1))], c=((.24 + .3 * fl, .14 + .22 * fl, .36 + .3 * fl), (.42 + .3 * fl, .29 + .3 * fl, .50 + .3 * fl)), t=t)
        if fl > .12: bolt(r, (-17, 100, 58), 3 if u < 1.2 else 5, .9 * fl); bolt(r, (17, 100, 60), 4 if u < 1.2 else 8, .9 * fl)
        e = empty(r, (0, 0, 11 - ph * .035), (0, 0, 0)); bird(e, ph, 10 + 18 * vel, -ph * .42 - 14 * vel, 1., head=(16 * math.sin(u * 1.3 + 2), 5), legs='hang', op=.8 * ss(1.4, 1.6, u)); P_, W_ = [], []
        for sd in (-1, 1):   # the wind of the wings
            for i in range(5): kk = (u * 1.3 + i * .2) % 1; q = swirl((sd * (4 + 2.2 * i), -1.5, 7 - 12 * kk + i), 1.0 + .15 * i, 1.3, sd, 2.4); P_.append(q); W_.append(np.interp(np.linspace(0, 1, len(q)), [0, .5, 1], [.03, .11, .01]) * math.sin(kk * np.pi) + .002)
        lit(lines(r, P_, W_, glow((.42, .34, .62), 1), 5, 'gust')); cam((0, -37 + 3 * ss(0, 2.6, u) + .3 * fl * math.sin(u * 60), 5), (0, 0, 9.2 + .25 * fl * math.sin(u * 50)), 29)
class G_:   # it fought Whale
    d = (11.55, 12.68)
    def set(s, r): pr(); night_(r)
    def act(s, r, u, t):
        k = ss(-.2, 1.0, u); silksea(r, t, -8, -22, amp=1.0); splash(r, (-1, 0, -7.6), 5.5, u + .25, 70); w = empty(r, (1.5, 0, lerp(-9, -1.4, k)), (0, lerp(62, 48, k), 14)); w.scale = (.72,) * 3; whale(w, u * 1.5, 1.4, 3, -1, flip=(50, 45)); e = empty(r, (lerp(5, 3.2, k), 2, lerp(24, 16.6, k)), (0, 8, 0)); bird(e, 44 - 10 * k, 24, 10, .95, head=(18, 22), legs='reach', op=1); cam((lerp(-3, 1, k), -40, 4), (0, 0, 6.6), 30)
def splash(r, p, R_, u, n=60, seed=3):
    R = np.random.RandomState(seed); b, f = ico(1, 2); L = []
    for i in range(n): a = R.uniform(0, 6.28); v = R.uniform(4, 13); T = u * 1.6; z = v * T - 9 * T * T; q = (p[0] + math.cos(a) * R_ * (.6 + .5 * T * R.uniform(.3, 1)), p[1] + math.sin(a) * R_ * (.6 + .4 * T), p[2] + z); z > -.5 and L.append((b * R.uniform(.12, .34) + q, f))
    if L: lit(many(r, 'drops', L, glow(CRM, 1.0)))
    P_, W_ = [], []
    for i in range(12): a = i / 12 * 6.28; q = swirl((p[0] + R_ * 1.05 * math.cos(a), p[1] + R_ * .9 * math.sin(a), p[2] + .8), 1.0 + .3 * math.sin(i * 2.2), 1.3, 1 if math.cos(a) > 0 else -1, 1.6); P_.append(q); W_.append(np.interp(np.linspace(0, 1, len(q)), [0, .5, 1], [.10, .16, .02]))
    lit(lines(r, P_, W_, glow(CRM, 1.0), 5, 'foamc'))
class H_:   # it drove its claws into Whale's back
    d = (12.68, 14.85)
    def set(s, r): pr(); night_(r, cl=[(-20, 40, 8, 1), (22, 52, 8, -1)])
    def act(s, r, u, t):
        k = ss(.10, .62, u); q = .22 * math.exp(-max(0, u - .62) * 5) * math.sin(u * 45) * (u > .62); silksea(r, t, -5.5, -20, amp=.9); w = empty(r, (1.8, 0, -1.6 - .7 * ss(.55, .8, u) + q), (0, 6, 10)); w.scale = (1.0,) * 3; whale(w, u * 1.7, 1.0, 3, 0); e = empty(r, (.6, .2, lerp(12.5, 6.55, k) - .7 * ss(.55, .8, u) + q), (0, 0, 6)); bird(e, 42 - 26 * k + 8 * math.sin(u * 5), 16, 8, .95, head=(-24, 20), legs='hang', grip=ss(.45, .7, u), op=1); splash(r, (-9, -1, -5), 3, max(0, u - .55), 40) if u > .55 else None; cam((lerp(-5, -3, k), lerp(-31, -24, ss(.2, 1.9, u)), 6.0), (0, 0, lerp(5.6, 4.2, k)), 33)
DEEPS = [(0, (.004, .016, .045)), (.35, (.008, .045, .095)), (.75, (.022, .115, .175)), (1, (.045, .22, .28))]
def kelp(r, L, t):
    Q = []
    for x, y, z, h, k in L:
        for i in range(int(h / 1.15)): zz = i * 1.15; sw = lambda q: .07 * q * math.sin(t * .9 + q * .16 + k); Q.append(((x + sw(zz), y, z + zz), (1.0 if i % 2 else -1.0, -.1, .75), (0, -1, 0), 2.6, .42, ((.055, .20, .075), (.10, .30, .10), (.42, .38, .10)), .10 if i % 2 else -.10))
        q = np.linspace(0, h, 30); lines(r, [np.stack([x + .07 * q * np.sin(t * .9 + q * .16 + k), 0 * q + y + .1, z + q], 1)], .13, flat('kst', (.14, .24, .07)), 6, 'kst')
    feathers(r, 'kelp', Q)
def deepfloor(r, z=-14): ground(r, lambda x, y: z + 1.1 * np.sin(x * .16 + y * .07) + .5 * np.sin(x * .4 - y * .2), lambda X, Y, Z: np.where((np.sin(Y * 1.0 + 1.6 * np.sin(X * .25)) > .55)[..., None], (.21, .17, .20), (.105, .105, .165)), y=(-14, 90))
class I_:   # and Whale dragged it down, to the bottom of the sea
    d = (14.85, 18.1)
    def set(s, r): pr(fog=((.09, .28, .40), 40, 120, .75)); moonlight(r, 2.8, (-5, -8, 16), (.72, .92, 1), .6); sky(r, DEEPS, -30, 60)
    def act(s, r, u, t):
        k = u / 3.25; e0 = ss(0, 1, k); zc = lerp(20, -5.0, e0); deepfloor(r); kelp(r, [(-9, 8, -14, 16, 0), (-11.5, 14, -14, 22, 1), (10, 10, -14, 14, 2), (12.5, 18, -14, 24, 3), (-4, 26, -14, 15, 4), (6, 30, -14, 18, 5)], t)
        tl = lerp(-52, -14, ss(.35, 1, k)); g = empty(r, (0, 0, zc), (0, tl, 0)); w = empty(g, (1.0, 0, -4.4), (0, 0, 12)); w.scale = (.70,) * 3; whale(w, u * 1.4, 1.6, 4, 0); b_ = empty(g, (.4, .2, 1.5), (0, -tl * .35, 0)); bird(b_, 44 + 10 * math.sin(u * 5), -8, 22, .80, head=(20, -14), legs='hang', grip=1, op=1); R = np.random.RandomState(1); L = []
        for i in range(46): ph = (R.rand() + u * .5) % 1; L.append((R.uniform(-8, 8) + math.sin(t * 3 + i) * .3, R.uniform(-4, 5), zc - 5 + 26 * ph, R.uniform(.12, .55)))
        bubbles(r, L); P_ = []; [P_.append(np.array([(x, 60, 80), (x * .8 - 8, 60, lerp(10, 20, i % 3 / 2))])) for i, x in enumerate((-22, -10, 3, 14, 25))]; lit(lines(r, P_, [np.array([1.6, .1])] * 5, glow((.060, .25, .31), 1), 4, 'ray_')); cam((0, -36, lerp(20, -3, e0)), (0, 0, lerp(19, -4.4, e0)), 29)
class J_:   # the earth shook, and jumped
    d = (18.1, 19.85)
    def set(s, r): pr(); night_(r)
    def act(s, r, u, t):
        a = ss(.05, .3, u); j = a * (abs(math.sin(u * 13)) * .9); x = np.arange
        def G_r(X, Y): return shore(X, Y) + a * 1.1 * np.sin(Y * .30 - u * 15) * np.clip((Y - 4) / 12, 0, 1)
        ground(r, G_r, sandy, y=(-8, 118)); village(r, t, .9 * a)
        for i, (x0, y0, rot, c, man, kid) in enumerate(((-5.4, 6, 20, 0, 0, 0), (4.8, 8, -25, 2, 1, 0), (-.4, 13, 0, 3, 0, 1))):
            z = float(G_r(np.array([[x0]]), np.array([[y0 * 1.]]))[0, 0]); q = math.sin(u * 14 + i * 2) * a; g = empty(r, (x0, y0, z + 7.6 * (.8 if kid else 1) + .7 * j), (6 + 4 * q, 7 * q, rot)); g.scale = (.72 if not kid else .55,) * 3; lg = [((-1.2, -.3 + .3 * q, -10.1), (-.2, -1, 0)), ((1.2, .3 - .3 * q, -10.1), (.2, -1, 0))]; coast(g, mo(F('dread', open=.6), u), [((-3.4, -.9, -1.6 + q), (-.4, .4, -.8)), ((3.4, -.9, -1.6 - q), (.4, .4, -.8))], [(OPEN, aim((-.8, -.3, .5), (.4, -.9, 0))), (OPEN, aim((.8, -.3, .5), (-.4, -.9, 0)))], c, lg, (-6, 0, 10 * q), (0, 5), man=man, kid=kid)
        cam((.5 * a * math.sin(u * 37), -21, 7.5 + .4 * a * math.sin(u * 43)), (0, 20, 11.6), 32)
class K_:   # and the great waters came rolling in
    d = (19.85, 22.55)
    def set(s, r): pr(); night_(r, moon=(-15, 66, 7)); H0 = lambda x, y: np.full(np.shape(x), -7.4) + 0 * x; ground(r, H0, lambda X, Y, Z: sandy(X, 0 * Y + 10, Z), y=(-24, 60)); [ncanoe(empty(r, (x, y, -5.8), (6 * i, 5, rot)), 20, i) for i, (x, y, rot) in enumerate(((-7.5, -3, 24), (8, 1, -18)))]
    def act(s, r, u, t): k = u / 2.7; y = lerp(70, 13, k ** .9); bigwave(empty(r, (0, 0, -7.6)), t, y, 25, (-60, 60), 1.0); silkfront(r, y - 13, t); cam((0, -26, -3.0), (0, 20, lerp(8, 10.6, k)), 30)
def silkfront(r, y, t):
    """The water that runs ahead of the wave over the sand"""
    x = np.linspace(-50, 50, 240); P_, W_ = [], []
    for j in range(4): q = np.stack([x, y + 3.0 * j + 1.4 * np.sin(x * .28 + j * 2 + t) + .6 * np.sin(x * .8 - t * 2 + j), 0 * x - 7.15 + .05 * j], 1); P_.append(q); W_.append(.10 + .07 * np.sin(x * .9 + j))
    lit(lines(r, P_, W_, glow(CRM, 1), 5, 'foamf')); X, Q = np.meshgrid(x, np.linspace(0, 40, 30), indexing='ij'); Y = y + Q + 1.4 * np.sin(X * .28 + t) + .6 * np.sin(X * .8 - t * 2); C = np.where((np.sin(Q * 1.1 + X * .2 - t * 3) > .5)[..., None], B3, B2); obj('sheetw', *grid(X, Y, 0 * X - 7.22), vcol('wave_', .5), C.reshape(-1, 3), parent=r)
VI = (-125.13, 48.79)   # Pachena Bay
class L_:   # on Vancouver Island, they told of a village
    d = (22.55, 25.05)
    def set(s, r): pr(); moonlight(r, 3.4, (-8, -10, 16)); sky(r, SKY, -30, 60); s.xy = cmap(r, 4.4, 48.6, -125.0)
    def act(s, r, u, t):
        k = ss(0, 2.3, u); x, y = s.xy(*VI); g = empty(r, (float(x), float(y), .25)); a = (u * .7) % 1; lit(lines(g, [np.stack([q * np.cos(b), q * np.sin(b), 0 * b + .15], 1) for q in (.5 + 1.2 * a, .5 + 1.2 * ((a + .5) % 1)) for b in [np.linspace(0, 2 * np.pi, 50)]], .045, glow((1.0, .52, .12), 1.1), 5, 'pul')); p = pop(.9, 1.3, u)
        if p > .02: h = empty(g, (0, 0, .12), (-40, 0, 0)); h.scale = (p * .038,) * 3; house(h, (0, 0, 0), 0, 1, 1)
        X, Y = s.xy(-125.75, 49.75); tag(r, 'VANCOUVER ISLAND', (float(X) + 1.2, float(Y) + .6, 1.3), .46, pop(.25, .6, u), (28, 0, 0)); cam((lerp(.4, 0, k), lerp(-12, -8.5, k), lerp(17, 12, k)), (lerp(.2, 0, k), lerp(.8, .9, k), 0), 34)
class M_:   # asleep, one winter night
    d = (25.05, 26.85)
    def set(s, r): pr(); world((.35, .28, .60), .40); light('SUN', (-6, -10, 14), (0, 0, 0), 1.0, (.80, .78, 1), .1).parent = r; inside(r, seed=5); chest(r, (10.5, 1.5, 0), 1.1, rot=-14)
    def act(s, r, u, t):
        fire(r := empty(r, (0, -5.0, 0)), t, .9, 1300); r = r.parent; br = .10 * math.sin(u * 2.4); [matt(r, (x, 4.5, .1), 5.6, 13, rot=0) for x in (-6.0, 0, 6.0)]
        for i, (x, c, man, kid, old) in enumerate(((-6.0, 0, 1, 0, 0), (0, 2, 0, 1, 0), (5.8, 3, 0, 0, 1))):
            s_ = .74 if kid else .95; g = empty(r, (x, 7.6, 1.6 + .2), (-74, 0, 0)); g.scale = (s_,) * 3; coast(g, F('neutral', lid_up=-1.1, lid_lo=.35, open=.06), [((-.6, -1.35, -3.0), (-.8, .3, -.3)), ((.6, -1.35, -3.4), (.8, .3, -.3))], [(REST, aim((.9, -.2, .1), (0, 0, 1))), (REST, aim((-.9, -.2, .1), (0, 0, 1)))], c, None, (0, 0, (14, -10, 8)[i]), man=man, kid=kid, old=old); blanket(g, br, i)
        cam((lerp(-.8, .8, u / 1.8), -13.5, 16.0), (0, 3.4, 2.4), 33)
def blanket(g, br, i):
    """A thick robe over a sleeper; g stands like the body, feet at -z"""
    X, Z = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-3.7, -11.2, 90), indexing='ij'); q = np.clip((-3.7 - Z) / 7.5, 0, 1); w = 3.0 - .30 * q; y = -3.75 * (1 - np.abs(X) ** 2.8) ** .8 * (1 - .22 * q) * (1 + br * np.exp(-((q - .1) / .25) ** 2)) + .55 - .16 * np.exp(-(q - .88) ** 2 / .006) * 4 * (1 - X ** 2); y = y + .06 * np.sin(X * 9 + Z * 1.3); m_ = [(BLUE, CRM, REDD), (REDD, GOLD, CRM), (TURQ, CRM, GOLD)][i]; b = (-Z * 1.25) % 3; dz = np.abs(((X * 6) % 2) - 1) + np.abs((b - 1.5) / 1.1); C = np.where((np.abs(b - 0) < .16)[..., None], m_[1], np.where((dz < .75)[..., None], m_[2], m_[0])); C = np.where((dz < .35)[..., None], m_[1], C); obj('blank', *grid(X * w, y, Z), vcol('blank', .9), C.reshape(-1, 3), parent=g)
class N_:   # and then the sea took it
    d = (26.85, 28.9)
    def set(s, r): pr(); night_(r, moon=(13, 42, 7), cl=[(-24, 40, 6, 1)])
    def act(s, r, u, t):
        k = u / 2.05; H = silksea(r, t * .8, 0, -14, amp=.9, curls=20); R = np.random.RandomState(6); q = [[] for _ in range(4)]
        for i in range(16):
            x, y = R.uniform(-9, 9) * (1 + i * .05), 2 + i * 2.6; a = R.uniform(-.8, .8) + .1 * math.sin(t + i); l = R.uniform(2.5, 5.0); z = float(H(np.array([x]), np.array([y]))[0]); q[i % 4].append(timber((x - l * math.cos(a), y - l * math.sin(a), z + .15 + .3 * math.sin(t * 1.1 + i)), (x + l * math.cos(a), y + l * math.sin(a), z + .15 - .3 * math.sin(t * 1.1 + i)), 1.5, .3, i, 5, (0, .01, 1)))
        [many(r, 'plank%d' % i, v, flat('plank%d' % i, PLK[i], .9)) for i, v in enumerate(q)]; c = empty(r, (3.5, 19, .55 + .3 * math.sin(t)), (7 * math.sin(t * .9), 4 * math.sin(t * 1.2), 14 + 4 * k)); ncanoe(c, 19); e = empty(r, (-5.2, -1, .2 + .2 * math.sin(t * 1.3)), (8 * math.sin(t), 6, 20)); e.scale = (1.1,) * 3; conehat(e); cam((lerp(-1, 1, k), -19, lerp(8, 9.5, k)), (0, 12, 7.2), 32)
class O_:   # then scientists dug into that coast
    d = (28.9, 31.3)
    def set(s, r): pr(fog=((.62, .50, .44), 50, 125, .6)); world((.80, .85, 1), .6); light('SUN', (-9, -9, 12), (0, 0, 0), 3.6, (1, .95, .86), .04).parent = r; sky(r, DAYS, 0, 60); clouds(r, [(-20, 40, 7, 1), (22, 50, 8, -1)], c=((.70, .66, .60), (.86, .80, .68))); bank(r, 1, 1); [cedar(r, (x, 40 + (i % 3) * 7, .5), h, i % 5, (.045, .19, .10), (.10, .30, .13)) for i, (x, h) in enumerate(zip(np.linspace(-26, 26, 9), (26, 32, 24, 35, 28, 33, 25, 34, 27)))]
    def act(s, r, u, t):
        q = .5 - .5 * math.cos(u * 5.2); a = empty(r, (-4.6, -4.2, 1.3), (12 + 4 * q, 0, 62)); dig(a, u, q); b = empty(r, (3.9, -4.6, 1.3), (6, 0, 30)); chap(b, mo(F('neutral', open=.25, brow_in=.3, lid_up=.6), u, (1.2,)), [((-1.5, -2.3, -3.2), (-.7, .4, -.6)), ((1.4, -2.3, -3.2), (.7, .4, -.6))], [(GRIP, aim((.6, -.8, 0), (.2, 0, 1))), (GRIP, aim((-.6, -.8, 0), (-.2, 0, 1)))], rot=(20, 0, -12), gaze=(-8, -10), coat=(.035, .20, .26), hose=(.17, .13, .10), tie=None, cap=(.050, .20, .10), skin=(.60, .36, .25)); v, f = block((2.7, .16, 2.0), 3, 6, .04, .01); obj('noteb', v + (0, -2.75, -2.9), f, flat('noteb', CRM), parent=b); cam((lerp(-1.5, 1.2, u / 2.4), -29, 7.5), (0, 0, 4.6), 34)
DAYS = [(0, (.72, .50, .36)), (.35, (.42, .46, .46)), (1, (.075, .22, .33))]
def bank(r, sand=1, drop=1, k=1, w=34, grass_=1):
    """A river bank cut open: grey tidal mud, the buried black soil with its roots, a sheet of sand, mud again, marsh grass on top. The mud above grew after the land had dropped"""
    X, Z = np.meshgrid(np.linspace(-w / 2, w / 2, 340), np.linspace(-9, 7.0, 240), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1); n = noise3(p * (.5, 1, 0), .35, 2).reshape(X.shape) * .28; Zz = Z + n; mud = np.where((np.sin(Zz * 3.4) > .72)[..., None], (.25, .20, .205), (.175, .150, .175)); C = mud; so = (Zz > .1) & (Zz < 1.5); C = np.where(so[..., None], np.where((Zz > 1.15)[..., None], (.058, .036, .030), (.095, .052, .036)), C); sa = (Zz >= 1.5) & (Zz < 2.55); C = np.where(sa[..., None], np.where((np.sin(Zz * 14) > .4)[..., None], (.62, .42, .16), (.80, .56, .24)), C); C = np.where((Zz > 6.0)[..., None], (.10, .105, .050), C); y = -.35 * so + .18 * sa + .10 * noise3(p, .9, 5).reshape(X.shape); v, f = grid(X, y, Z); obj('bank', v, f, vcol('bank', .95), C.reshape(-1, 3), parent=r); R = np.random.RandomState(4); P_ = []
    for i in range(80): x = R.uniform(-w / 2, w / 2); z = 1.3 - .28 * float(noise3(np.array([[x * .5, 0, 0]]), .35, 2)[0]); q = np.linspace(0, 1, 7); l = R.uniform(1.0, 2.8); P_.append(np.stack([x + .3 * np.sin(q * 5 + i) * q, 0 * q - .45, z - l * q], 1))
    lines(r, P_, [np.linspace(.07, .012, 7)] * len(P_), flat('root_', (.36, .20, .10)), 4, 'rootl'); ground(r, lambda x, y: 7 + .25 * np.sin(x * .4 + y * .2), lambda X, Y, Z: np.where((noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .3, 2).reshape(X.shape) > 0)[..., None], (.26, .28, .085), (.17, .22, .070)), x=(-60, 60), y=(0, 70)); mudf(r)
    if grass_: Q = [((x, R.uniform(-.3, 2.5), 6.9), (R.uniform(-.35, .35), -.12, 1), (0, -1, 0), R.uniform(1.2, 2.6), .10, ((.16, .24, .06), (.30, .33, .10), (.52, .42, .14)), .1) for x in np.linspace(-w / 2, w / 2, 170)]; feathers(r, 'grass', Q)
def mudf(r): ground(r, lambda x, y: -9 + .2 * np.sin(x * .7 + y), lambda X, Y, Z: np.tile((.16, .135, .155), X.shape + (1,)), y=(-30, 1))
def dig(m, u, q):
    """A woman in a field hat scrapes the bank clean with a trowel"""
    g = chap(m, mo(F('neutral', squint=.25, brow_in=.1, smile=.15), u, (.7, 2.0)), [((-1.3, -2.4, -3.4), (-.7, .4, -.6)), ((2.0, -2.9, -1.2 - 1.1 * q), (.8, .4, -.5))], [(REST, aim((.2, -.95, -.2), (.2, 0, 1))), (GRIP, aim((.45, -.88, .1), (-.85, -.4, .2)))], rot=(2, 0, -6), gaze=(-10, -6), coat=(.52, .12, .045), hose=(.09, .10, .15), tie=None, hair=(1.5, .11, .034, 1500), hcol=(.20, .085, .030), skin=(.64, .39, .28), who=dict(age=.2, nose=.7, jaw=.82)); soften(g, .75); h = np.array((2.0, -2.9, -1.2 - 1.1 * q)); D_ = np.array((.72, -.69, .08)); S_2 = np.array((0, 0, 1.)); beam(m, tuple(h - D_ * .3), tuple(h + D_ * .9), .22, m=flat('shaft', (.46, .30, .13)), n=6); v = np.array([h + D_ * .9 - S_2 * .5, h + D_ * .9 + S_2 * .5, h + D_ * 2.4]); lines(m, [np.array([v[0], v[2], v[1], v[0]])], .10, flat('steel', (.32, .34, .40), .4), 6, 'trow'); obj('trowb', v, np.array([[0, 1, 2]]), flat('steel', (.32, .34, .40), .4), parent=m)
def conehat2(g): v, f = lathe([(1.0, 0), (1.9, -.16), (2.0, -.12), (1.9, -.02), (1.12, .14), (1.06, .75), (.85, 1.02), (.001, 1.08)], 70); e = empty(g, (0, .12, .50), (-6, 0, 0)); obj('fhat', np.array(v) * (1, 1.08, 1), f, flat('fhat', (.42, .33, .15)), parent=e); ring(e, .28, 1.13, REDD, .10, 'fb', 0, 1.08)
class P_:   # they found old ground that had suddenly dropped
    d = (31.3, 33.9)
    def set(s, r): pr(); moonlight(r, 3.6, (-9, -11, 14), (.95, .92, 1), .7); sky(r, SKY, 0, 60); stars(r, 40)
    def act(s, r, u, t):
        k = ss(1.35, 1.75, u); z = 5.2 * (1 - k) - .25 * math.exp(-max(0, u - 1.75) * 5) * math.sin((u - 1.75) * 26) * (u > 1.75); sh = .12 * math.sin(u * 70) * (1.2 < u < 2.0); X = np.linspace(-20, 20, 220); cut(r, lambda x: 0 * x + z - 1.0 + .25 * np.sin(x * .6), -16, sh); L = [(-6.4, 3, 17, 1), (6.6, 4, 19, 2), (.4, 9, 22, 3)]; [cedar(r, (x + sh, y, z - 1.0), h, i, sway=1.2 * math.sin(u * 20) * (1.2 < u < 2.0)) for x, y, h, i in L]; wl = 1.2; H = 0 * X; q = 1 - ss(1.7, 2.5, u)
        if u > 1.55: a = np.linspace(-20, 20, 200); zz = wl - .15 * np.sin(a * .7 + t * 3); X2, Q = np.meshgrid(a, np.linspace(-1.3, 30, 20), indexing='ij'); xo = lerp(-22, 0, 1 - q); obj('flood', *grid(X2, Q, lerp(-3.5, wl, 1 - q) + .15 * np.sin(X2 * .7 + t * 3 + Q * .4)), vcol('wave_', .5), np.where((np.sin(X2 * .5 + Q * 1.3 - t * 2) > .4)[..., None], B3, B2).reshape(-1, 3), parent=r); V = np.concatenate([np.stack([a, 0 * a - 1.35, lerp(-3.5, wl, 1 - q) + .15 * np.sin(a * .7 + t * 3 - .5)], 1), np.stack([a, 0 * a - 1.35, 0 * a + z - 1.3], 1)]); i = np.arange(199); lerp(-3.5, wl, 1 - q) > z - 1.0 and obj('floods', V, np.stack([i, i + 1, i + 201, i + 200], 1), vcol('wave_', .5), np.tile(B2, (400, 1)), parent=r, smooth=False)
        tag(r, 'OLD GROUND', (sh, -1.75, z - 3.1), 1.0, pop(.45, .85, u)); arrows(r, z, ss(1.35, 1.5, u)); cam((0, -31, 4.5), (0, 0, 4.0), 33)
def arrows(r, z, k):
    if k > .02: [lines(r, [np.array([(x, -1.8, z + 1.0), (x, -1.8, z - 1.6 * k)]), np.array([(x - .8, -1.8, z - 1.0 * k), (x, -1.8, z - 1.9 * k), (x + .8, -1.8, z - 1.0 * k)])], .24, flat('arr', (.80, .09, .05)), 8, 'arr') for x in (-6.6, 6.6)]
def cut(r, top, z0, dx=0, sand=0, w=40):
    """The ground cut open under the trees: black soil with roots on grey mud; sand = how much of the sand sheet has been laid"""
    X, S = np.meshgrid(np.linspace(-w / 2, w / 2, 300), np.linspace(0, 1, 200), indexing='ij'); T_ = top(X); Z = z0 + (T_ - z0) * S; d_ = T_ - Z; C = np.where((np.sin(d_ * 2.1 + .4 * np.sin(X * .5)) > .74)[..., None], (.25, .20, .205), (.175, .150, .175)); C = np.where((d_ < 1.7 + .2 * np.sin(X * 1.3))[..., None], np.where((d_ < .5)[..., None], (.050, .034, .028), (.10, .056, .038)), C); obj('cutf', *grid(X + dx, 0 * X - 1.2, Z), vcol('bank', .95), C.reshape(-1, 3), parent=r); R = np.random.RandomState(4); P_ = []
    for i in range(70): x = R.uniform(-w / 2, w / 2); q = np.linspace(0, 1, 7); l = R.uniform(1.0, 3.2); P_.append(np.stack([x + dx + .4 * np.sin(q * 5 + i) * q, 0 * q - 1.32, float(top(np.array(x))) - .4 - l * q], 1))
    lines(r, P_, [np.linspace(.08, .014, 7)] * len(P_), flat('root_', (.36, .20, .10)), 4, 'rootl'); X, Y = np.meshgrid(np.linspace(-w, w, 60), np.linspace(-1.2, 60, 40), indexing='ij'); obj('cutt', *grid(X + dx, Y, top(X)), flat('cutt', (.045, .14, .075)), parent=r)
class Q_:   # and right on top of it, sand from a giant wave
    d = (33.9, 37.3)
    def set(s, r): pr(); moonlight(r, 3.6, (-9, -11, 14), (.95, .92, 1), .7); sky(r, SKY, 0, 60); stars(r, 40)
    def act(s, r, u, t):
        top = lambda x: 0 * x - 1.0 + .25 * np.sin(x * .6); cut(r, top, -16); xf = lerp(-26, 40, ss(.1, 2.1, u) * 1.0); [cedar(r, (x, y, -1.0), h, i, sway=(2.6 * math.exp(-((xf - x - 4) / 7) ** 2)), c=(.030, .135, .085)) for x, y, h, i in [(-6.4, 3, 17, 1), (6.6, 4, 19, 2), (.4, 9, 22, 3)]]
        a = np.linspace(-20, 20, 260); hs = 1.7 * smooth(0, 9, xf - 6 - a); V = np.concatenate([np.stack([a, 0 * a - 1.42, top(a) + hs], 1), np.stack([a, 0 * a - 1.42, top(a) - .05], 1)]); i = np.arange(259); m = hs[:-1] > .02; F_ = np.stack([i, i + 1, i + 261, i + 260], 1)[m]
        if len(F_): obj('sandf', V, F_, flat('sandf', (.80, .56, .24)), parent=r, smooth=False); X, Y = np.meshgrid(a, np.linspace(-1.42, 40, 20), indexing='ij'); obj('sandt', *grid(X, Y, top(X) + 1.7 * smooth(0, 9, xf - 6 - X) - .02), flat('sandt', (.66, .44, .18)), parent=r); R = np.random.RandomState(2); b, f = ico(1, 2); G = [(b * R.uniform(.06, .13) + (x, -1.48, float(top(np.array(x))) + R.uniform(.1, 1.5)), f) for x in R.uniform(-19, 19, 220) if x < xf - 14]; len(G) and many(r, 'grain_', G, flat('grain_', (.42, .22, .10)))
        lv = lambda x: np.where(x < xf, 8.5 * np.clip((xf - x) / 5, 0, 1) ** .5 * (1 - .82 * smooth(8, 36, xf - x)) , 0) + .25 * np.sin(x * .8 - t * 4) * (x < xf - 1); X, Q = np.meshgrid(a, np.linspace(-1.5, 24, 24), indexing='ij'); w = top(a) + np.maximum(hs, 0) + lv(a) - 1.4 * smooth(26, 42, xf - a); m2 = (a < xf) & (w > top(a) + hs + .06)
        if m2.sum() > 3:
            j = np.where(m2)[0]; S_ = np.linspace(0, 1, 26); XX, SS = np.meshgrid(a[j], S_, indexing='ij'); lo = (top(a) + hs)[j][:, None]; ZZ = lo + (w[j][:, None] - lo) * SS; b_ = np.sin((w[j][:, None] - ZZ) * 1.5 - t * 3 + XX * .25); C = np.where((b_ > .72)[..., None], CRM, np.where((b_ > .1)[..., None], B3, np.where((b_ > -.6)[..., None], B2, B1))); obj('wavef', *grid(XX, 0 * XX - 1.55, ZZ), vcol('wave_', .5), C.reshape(-1, 3), parent=r); P_, W_ = [], []
            for n in range(7): x = xf - 1.0 - n * 1.7; z = float(np.interp(x, a, w)); -19 < x < 19 and [P_.append(swirl((x, -1.7 - .05 * n, z - .1), 1.2 - .10 * n - .35 * kk, 1.35, 1, .9)) or W_.append(np.interp(np.linspace(0, 1, len(P_[-1])), [0, .5, 1], [.10, .19, .03])) for kk in (0, 1)]
            P_ and lit(lines(r, P_, W_, glow(CRM, 1), 5, 'foamc'))
        tag(r, 'OLD GROUND', (0, -1.75, -3.6), 1.0); tag(r, 'SAND', (0, -1.95, -.05), 1.15, pop(2.2, 2.6, u), bg=(.94, .50, .12)); cam((0, lerp(-31, -28, u / 3.4), 4.5), (0, 0, 3.4), 33)
class R_:   # the drowned cedar trees gave them the winter
    d = (37.3, 40.05)
    def set(s, r):
        pr(fog=((.50, .42, .46), 34, 110, .75)); world((.80, .85, 1), .6); light('SUN', (-9, -9, 12), (0, 0, 0), 3.2, (1, .92, .86), .04).parent = r; sky(r, [(0, (.62, .44, .38)), (.4, (.32, .33, .42)), (1, (.075, .13, .26))], 0, 60)
        for i, (x, y, h) in enumerate(((-8.5, 14, 25), (8.8, 17, 29), (-3.0, 30, 30), (4.0, 36, 34), (-13, 38, 36), (14, 42, 38), (0, 54, 42), (-9, 60, 42), (9, 64, 46))): dead(r, (x, y, -1), h, i)
        ground(r, lambda x, y: -1 + .3 * np.sin(x * .3 + y * .2), lambda X, Y, Z: np.where((noise3(np.stack([X.ravel(), Y.ravel() * 2, 0 * X.ravel()], 1), .16, 2).reshape(X.shape) > .1)[..., None], (.30, .29, .11), (.11, .20, .21)), y=(-10, 110)); R = np.random.RandomState(3); feathers(r, 'grass', [((x, y, -1), (R.uniform(-.35, .35), 0, 1), (0, -1, 0), R.uniform(1.4, 3.0), .13, ((.22, .24, .07), (.38, .35, .12), (.62, .46, .17)), .1) for x, y in zip(R.uniform(-17, 17, 220), R.uniform(3, 40, 220))])
    def act(s, r, u, t):
        k = ss(.15, .75, u); g = empty(r, (0, lerp(6, -5, k), lerp(-3, 7.0, k)), (lerp(20, 4, k), 0, 0)); g.scale = (lerp(.7, 1, k),) * 3; slab_(g); q = pop(1.55, 1.95, u); e = math.radians(-28); lines(g, [np.array([(4.72 * math.cos(e), -.75, 4.72 * math.sin(e)), (5.0 * math.cos(e) + .1, -1.2, 5.0 * math.sin(e) - 1.6)])], .10 * max(q, .01), flat('arr', (.80, .09, .05)), 6, 'ptr') if q > .02 else None; tag(g, 'LAST RING: 1699', (0, -1.3, -6.7), .84, q); cam((lerp(-.8, .8, u / 2.75), -24, 7), (0, 0, 7.0), 36)
def dead(r, at, h, seed):
    """A cedar killed by salt water: a silver trunk without bark, broken top"""
    R = np.random.RandomState(seed); e = empty(r, at, (0, R.uniform(-4, 4), 0)); z = np.linspace(0, h, 12); x = .25 * np.sin(z * .2 + seed); lines(e, [np.stack([x, 0 * z, z], 1)], [np.interp(z / h, [0, .06, .5, .95, 1], [.062, .042, .028, .012, .002]) * h], flat('silver', (.42, .38, .42), .8), 14, 'dtr'); P_, W_ = [], []
    for i in range(9): zz = h * R.uniform(.35, .92); a = R.uniform(0, 6.28); l = h * R.uniform(.05, .13) * (1.2 - zz / h); P_.append(np.array([(0, 0, zz), (l * math.cos(a), l * math.sin(a), zz - .02 * h), (1.5 * l * math.cos(a), 1.5 * l * math.sin(a), zz + .03 * h)])); W_.append(np.array([.010, .006, .001]) * h)
    lines(e, P_, W_, flat('silver', (.42, .38, .42), .8), 6, 'dbr')
def slab_(g, R0=4.75):
    """A slice of a drowned cedar: ring after ring, the last one from 1699"""
    a = np.linspace(0, 2 * np.pi, 260); q = np.linspace(0, 1, 230); A, Q = np.meshgrid(a, q, indexing='ij'); wob = 1 + .035 * np.sin(A * 3 + 1) + .02 * np.sin(A * 7) + .012 * np.sin(A * 13 + 2); r_ = R0 * Q * (1 + (wob - 1) * Q); w = np.cumsum(.55 + .9 * np.random.RandomState(3).rand(60)); w = w / w[-1] * .955; i = np.searchsorted(w, Q); lo = np.concatenate([[0], w])[np.clip(i, 0, 59)]; hi = w[np.clip(i, 0, 59)]; f_ = (Q - lo) / (hi - lo + 1e-6); C = np.where((f_ > .66)[..., None], (.26, .080, .035), np.where((f_ > .4)[..., None], (.46, .19, .080), (.60, .29, .125))); C = np.where((Q > .90)[..., None] & (f_ <= .66)[..., None], (.72, .48, .26), C); C = np.where((Q > .955)[..., None], (.13, .060, .050), C); C = np.where(((Q > .925) & (Q < .955))[..., None], (.86, .10, .045), C) ; cr = np.abs(((A - 1.9 + np.pi) % (2 * np.pi)) - np.pi) * Q < .010 + .022 * Q; C = np.where((cr & (Q > .1))[..., None], (.055, .025, .030), C); o = obj('slab', *grid(r_ * np.cos(A), 0 * A - .7, r_ * np.sin(A)), vcol('slab', .8), C.reshape(-1, 3), parent=g); thr(o, np.stack([r_.ravel(), (A * 3).ravel()], 1)); e = r_[:, -1]; X = np.stack([e * np.cos(a), e * np.sin(a)], 1); D_ = np.linspace(-.7, .7, 4); V = np.stack([np.repeat(X[:, :1], 4, 1), np.repeat(D_[None], 260, 0), np.repeat(X[:, 1:], 4, 1)], 2); obj('slabs', V.reshape(-1, 3), fgrid(260, 4), flat('barkc', (.15, .070, .055), .95), parent=g)
class S_:   # but the night itself was written down in Japan
    d = (40.05, 43.35)
    def set(s, r): pr(); world((.50, .36, .55), .40); light('SUN', (-6, -10, 14), (0, 0, 0), 1.7, (1, .85, .75), .1).parent = r; shoji(r); X, Y = np.meshgrid(np.linspace(-20, 20, 60), np.linspace(-20, 14, 60), indexing='ij'); obj('tatami', *grid(X, Y, 0 * X), vcol('matt', .9), np.where(((np.abs(X % 9 - .35) < .35))[..., None], (.035, .10, .085), (.42, .38, .15)).reshape(-1, 3), parent=r)
    def act(s, r, u, t):
        a = empty(r, (-7.0, 4.5, 0)); andon(a, t); z = 3.3; v, f = block((11.5, 5.2, .5), 4, 14, .08, .02); obj('desk', v + (.4, -1.9, z - .25), f, flat('desk', (.21, .055, .040), .5), parent=r); [beam(r, (x, y, 0), (x, y, z - .4), .5, m=flat('desk', (.21, .055, .040), .5), n=4) for x in (-4.9, 5.7) for y in (-3.9, .1)]
        n = 10; W = np.interp(u, [.25, 2.2], [0, n]); ci = min(n - 1, int(W)); fr = W - ci; pz = lambda i: (1.35 - (i // 5) * 1.9, -.05 - .74 * (i % 5)); px, py = pz(min(ci, n - 1)); g = empty(r, (.2, -2.1, z + .03)); X, Y = np.meshgrid(np.linspace(-3.4, 3.4, 30), np.linspace(-2.35, 2.35, 30), indexing='ij'); obj('paperj', *grid(X, Y, .03 + .02 * np.sin(X)), flat('paperj', (.84, .74, .54), .9), parent=g); s_ = '元禄十二年十二月八日'
        for i, c in enumerate(s_):
            if W > i + .25: x, y = 2.35 - (i // 5) * 1.55, 1.62 - .80 * (i % 5); o = text(g, c, (x, y, .075), .86, (.020, .012, .020), (0, 0, 0)); o.data.font = bpy.data.fonts.load(os.path.join(os.path.dirname(TH), 'fonts', 'ShipporiMincho-date.ttf'), check_existing=True)
        x, y = 2.35 - (min(ci, n - 1) // 5) * 1.55, 1.62 - .80 * (min(ci, n - 1) % 5); dn = .0 if W < n else ss(2.3, 2.7, u); tip = np.array((.2 + x + .22 * math.sin(fr * 9) + 1.2 * dn, -2.1 + y + .22 * math.cos(fr * 7), z + .12 + .30 * (fr > .85) + 1.0 * dn)); top_ = tip + (.55, .55, 3.2); lines(r, [np.array([tip, tip + (top_ - tip) * .10, tip + (top_ - tip) * .22])], [np.array([.02, .15, .13])], flat('bris', (.030, .020, .030)), 8, 'bris'); lines(r, [np.array([tip + (top_ - tip) * .20, top_])], .13, flat('bam', (.62, .40, .14)), 9, 'bam')
        b = empty(r, (.6, 2.9, 7.0), (13, 0, 0)); M_ = (Matrix.Translation((.6, 2.9, 7.0)) @ Matrix.Rotation(math.radians(13), 4, 'X')).inverted(); wl = lambda p: tuple(M_ @ Vector(tuple(p))); hp = tip + (top_ - tip) * .46 + (.26, .40, -.05); clerk(b, mo(F('neutral', squint=.3, brow_in=.05 + .5 * ss(1.2, 2.0, u), lid_up=.2), u, (1.1, 2.7)), [(wl((-1.9, -.9, z + .30)), (-.8, .4, -.4)), (wl(hp), (.8, .5, -.4))], [(REST, aim((.45, -.85, -.25), (.2, 0, 1))), (GRIP, aim((-.75, -.55, -.35), (-.35, .2, .9)))], (26, 0, -6), (-3, -22)); ink = empty(r, (4.6, -1.2, z)); v, f = block((1.6, 2.1, .4), 4, 8, .1, .02); obj('inks', v + (0, 0, .2), f, flat('inks', (.045, .040, .060), .4), parent=ink); cam((lerp(-1.6, .6, u / 3.3), lerp(-17, -13.5, ss(.2, 3, u)), lerp(14.5, 13.2, u / 3.3)), (.1, .3, lerp(6.0, 5.6, u / 3.3)), 36)
def shoji(r, y=11):
    lit(obj('shoj', np.array([(-20, y, 0), (20, y, 0), (20, y, 26), (-20, y, 26)], float), np.array([[0, 1, 2, 3]]), glow((.17, .115, .20), 1.0), parent=r, smooth=False)); m = flat('desk', (.21, .055, .040), .5); [beam(r, (x, y - .2, 0), (x, y - .2, 26), .7 if i % 3 == 0 else .22, m=m, n=6) for i, x in enumerate(np.linspace(-18, 18, 13))]; [beam(r, (-20, y - .2, z), (20, y - .2, z), .22, m=m, n=8) for z in np.arange(3, 26, 2.7)]
def andon(a, t): 
    v = np.array([(-1.3, -1.3, 1.2), (1.3, -1.3, 1.2), (1.3, 1.3, 1.2), (-1.3, 1.3, 1.2), (-1.3, -1.3, 5.6), (1.3, -1.3, 5.6), (1.3, 1.3, 5.6), (-1.3, 1.3, 5.6)], float); lit(obj('andon', v, np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]), glow((1.0, .66, .26), 1.0), parent=a, smooth=False)); m = flat('desk', (.21, .055, .040), .5); [beam(a, (x * 1.35, y * 1.35, 0), (x * 1.35, y * 1.35, 6.2), .22, m=m, n=6) for x in (-1, 1) for y in (-1, 1)]; [beam(a, (-1.35, -1.36, z), (1.35, -1.36, z), .16, m=m, n=6) for z in (1.2, 3.4, 5.6)]; light('POINT', (1.5, -2.5, 4.5), None, 900 * (1 + .04 * math.sin(t * 9)), (1, .62, .30), 1.2).parent = a
def clerk(b, mood, arms, hands, rot, gaze):
    """A village headman of 1700: dark kimono, shaved crown and topknot"""
    c = (.040, .070, .150); g = londoner(b, mood, arms, [(dict(k, dirt=0, lines=0), q) for k, q in hands], None, cloth=c, hose=c, band=0, cuffs=0, buttons=0, belt=(.32, .07, .04), headkw=dict(dirt=0, rot=rot, gaze=gaze), body=dict(skirt=0, sleeve=.80), hair=None, hcol=BLK, skin=(.62, .39, .25), iris=(.040, .022, .012), seed=5, who=dict(age=.75, nose=.75, nosew=1.0, jaw=.95)); v, f = ico(1, 5); k = (v[:, 2] < .42 + .25 * (v[:, 1] > .2)) & (v[:, 1] > -.12) & (v[:, 2] > -.55); F_ = f[k[f].all(1)]; obj('hairj', v * (1.06, 1.16, 1.16) + (0, .10, .16), F_, flat('hairj', BLK, .5), parent=g); lines(g, [np.array([(0, 1.15, .75), (0, 1.05, 1.32), (0, .45, 1.52), (0, -.05, 1.42)])], [np.array([.22, .20, .22, .16])], flat('hairj', BLK, .5), 10, 'topk'); gown(b, c, -5.6, 2)
    for s, x in ((-1, .34), (1, .34)): lines(b, [np.array([(s * .62, .10, -1.50), (s * .46, -.52, -1.78), (-s * .06, -.90, -2.75), (-s * .34, -.98, -3.6)])], [np.array([.12, .13, .13, .10])], flat('eri%d' % s, CRM if s < 0 else (.075, .13, .25)), 8, 'eri%d' % s)
    def go(): q, f = ico(1, 5); w = q * (2.7, 2.4, 1.35); w[:, 2] = np.maximum(w[:, 2], -.75); return w + (0, -.55, -5.7), f
    v, f = geo('lapj', go); obj('lapj', v, f, flat('hakama', (.10, .085, .13)), parent=b); return g
class T_:   # a wave had come in there, without any earthquake
    d = (43.35, 45.95)
    def set(s, r): pr(); night_(r, cl=[(-22, 50, 7, 1), (24, 38, 7, -1)]); mountains(r, 100, 6, h=34); ground(r, lambda x, y: np.where(y < 16, -3 + .0 * x, 1.0 + 4 * smooth(16, 70, y)) + 0 * x, lambda X, Y, Z: np.where((Y > 26)[..., None], (.040, .115, .085), (.26, .20, .23)), y=(-6, 100)); [minka(r, (x, y, 1.0 + 4 * float(smooth(16, 70, y * 1.))), rot, s_, i) for i, (x, y, rot, s_) in enumerate(((-10, 27, 14, .52), (9, 31, -12, .55), (-19, 48, 6, .55), (1, 50, 0, .55), (20, 54, -8, .55)))]; [pine(r, (x, y, 3.5), h, i, (.030, .13, .085)) for i, (x, y, h) in enumerate(((-26, 64, 18), (-12, 70, 21), (10, 72, 19), (28, 66, 22)))]
    def act(s, r, u, t):
        k = u / 2.6; z = lerp(-3.6, 1.9, ss(.3, 2.3, u)); H = silksea(r, t, z, -14, lerp(17, 24.5, ss(.3, 2.3, u)), amp=.35, curls=16, rows=16); [fboat(empty(r, (x, y, z + .55 + .25 * math.sin(t * 1.4 + i)), (6 * math.sin(t * 1.2 + i), 5 * math.sin(t + i), rot + 14 * k * (1 - 2 * i))), .62) for i, (x, y, rot) in enumerate(((-6, 4, 24), (6.5, 9, -20)))]
        x = np.linspace(-26, 26, 200); P_, W_ = [], []; yf = lerp(-6, 25, ss(.1, 2.1, u))
        for j in range(3): P_.append(np.stack([x, yf - 2.2 * j + 1.2 * np.sin(x * .3 + t + j), z + .55 + .5 * np.sin(x * .4 + t * 2) * .4 + 0 * x], 1)); W_.append(.17 + .11 * np.sin(x * .8 + j * 2))
        lit(lines(r, P_, W_, glow(CRM, 1), 5, 'foamf')); cam((lerp(-1.5, 1.5, k), -26, 11), (0, 22, 9.6), 32)
def minka(r, at, rot, s, seed):
    """Fisherman's house in Japan: a thick, steep straw roof, low walls, paper windows with light"""
    e = empty(r, at, (0, 0, rot)); e.scale = (s,) * 3; X, Q = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 1, 40), indexing='ij')
    for sd in (-1, 1): w = lerp(15, 7.5, Q); o = obj('roofj', *grid(X * w, sd * (9.5 * (1 - Q) ** .92), 7 + 11 * Q + .5 * np.sin(Q * 40) * .15), vcol('roofj', .95), np.where((np.sin(Q * 22) > .6)[..., None], (.26, .15, .07), (.42, .27, .11)).reshape(-1, 3), parent=e)
    for sx in (-1, 1): U, V_ = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(0, 1, 30), indexing='ij'); obj('roofk', *grid(sx * lerp(15, 7.5, V_), U * 9.5 * (1 - V_) ** .92, 7 + 11 * V_), flat('roofk', (.34, .21, .09)), parent=e)
    beam(e, (-8, 0, 18.1), (8, 0, 18.1), 1.2, m=flat('desk2', (.16, .075, .055)), n=8); v, f = block((25, 14, 7), 4, 14, .1, .02); obj('wallj', v + (0, 0, 3.4), f, flat('wallj', (.33, .23, .19)), parent=e)
    for x in (-8, -2.7, 2.7, 8): lit(obj('winj', np.array([(x - 2, -7.1, 1), (x + 2, -7.1, 1), (x + 2, -7.1, 5.8), (x - 2, -7.1, 5.8)], float), np.array([[0, 1, 2, 3]]), glow((.95, .52, .15) if x in (-2.7, 2.7) else (.16, .10, .14), 1.0), parent=e, smooth=False)); [beam(e, (x + q, -7.2, 1), (x + q, -7.2, 5.8), .2, m=flat('desk2', (.16, .075, .055)), n=3) for q in (-2, 0, 2)]; beam(e, (x - 2, -7.2, 3.4), (x + 2, -7.2, 3.4), .2, m=flat('desk2', (.16, .075, .055)), n=3)
def fboat(e, s): e.scale = (s,) * 3; (v, f), u, b, z, x = hullg(17, 4.4, 2.2, 2.0, fine=1); obj('jb', v, f, flat('jb', (.36, .17, .075)), parent=e); obj('jin', *grid(np.stack([x, x], 1), np.stack([-b * .85, b * .85], 1), np.stack([z, z], 1) - .5), flat('jin', (.13, .060, .045)), parent=e); [lines(e, [np.stack([x, q * b, z], 1)], .16, flat('rim_', CRM), 6, 'jrim') for q in (-1, 1)]; beam(e, (0, 0, -1), (0, 0, 9), .32, m=flat('shaft', (.46, .30, .13)), n=8); beam(e, (-5, 0, 8.4), (5, 0, 8.6), .55, m=flat('jsail', (.70, .52, .32)), n=8)
SRC, JP = (-125.0, 46.0), (141.97, 39.64)
class U_:   # count back across the ocean, and you get the 26th of January 1700
    d = (45.95, 50.75)
    def set(s, r): pr(); moonlight(r, 3.4, (-9, -12, 12)); sky(r, SKY, -30, 50); stars(r, 80, 3, z=(-30, 44))
    def act(s, r, u, t):
        k = ss(.1, 2.9, u); e = empty(r, (0, 0, 0), (18, 0, lerp(-152, 128, 0) if 0 else 0)); e.rotation_euler = Euler_((math.radians(24), 0, 0)); g = empty(e, (0, 0, 0), (0, 0, lerp(-146, -230, k))); sglobe(g, 6.2); a = arc_(JP, SRC, 6.2, 80, .13); n = max(2, int(80 * ss(.25, 2.2, u))); lines(g, [a[:n]], .11, flat('arr', (.80, .09, .05)), 8, 'path'); b, f = ico(.24, 3); lit(obj('jp', b + a[0], f, glow((1.0, .52, .12), 1.1), parent=g))
        if u > 2.0:
            lit(obj('sr', b * 1.2 * pop(2.0, 2.4, u) + a[-1], f, glow((1.0, .52, .12), 1.1), parent=g)); [lit(lines(g, [ringon(*SRC, 4 + q * 34, 6.32)], .075 * (1 - q) + .005, glow((1.0, .80, .45), 1), 5, 'rng')) for q in [((u - 2.0) * .42 + j / 3) % 1 for j in range(3)] if q < (u - 2.0) * .42 + .02]
        cam((0, -24, 0), (0, 0, .4), 40)
from mathutils import Euler as Euler_
class V_:   # nine in the evening
    d = (50.75, 52.95)
    def set(s, r): pr(); night_(r, moon=(13.5, 44, 6), cl=[(-24, 58, 6, 1)], st=110); silkset(r)
    def act(s, r, u, t): k = u / 2.2; silksea(r, t * .6, -2.4, -14, 130, amp=.35, curls=18); tag(r, '9 PM', (0, 8, 18.5), 2.6, pop(.35, .75, u)); cam((lerp(1.5, -1, k), -26, 5.5), (0, 20, 14.5), 32)
def silkset(r):
    for sd in (-1, 1): X, Q = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 1, 60), indexing='ij'); q = np.stack([X.ravel(), Q.ravel(), 0 * X.ravel()], 1); xx = sd * (11 + 40 * X + 3 * np.sin(Q * 5)); yy = 20 + 60 * Q; obj('head', *grid(xx, yy, -3 + 12 * np.sqrt(X) * (1 - .3 * Q) + .8 * np.sin(Q * 9)), flat('headl', (.035, .10, .085)), parent=r); [cedar(r, (sd * (15 + 5.5 * i), 30 + (i * 13) % 34, 3 + 1.5 * i), 20 + (i * 7) % 11, i) for i in range(6)]
class W_:   # magnitude nine
    d = (52.95, 55.05)
    def set(s, r): pr(); moonlight(r, 3.4, (-8, -10, 16)); sky(r, SKY, -30, 60); s.xy = cmap(r, 1.52, 45.3, -124.6)
    def act(s, r, u, t):
        k = ss(.05, 1.0, u); x, y = s.xy(TRENCH[:, 0], TRENCH[:, 1]); q = np.linspace(0, 1, 70); a = np.linspace(0, 1, len(x)); m = .58; w = np.abs(q - m) < .62 * k + .04; P0 = np.stack([np.interp(q, a, x), np.interp(q, a, y), 0 * q + .16], 1)[w]; P0[:, 0] += .05 * np.sin(np.arange(len(P0)) * 2.1); sh = .06 * math.sin(u * 60) * (1 - ss(1.0, 2.0, u)); L = [P0]; lit(lines(r, L, .13, glow((1.0, .22, .06), 1.1), 6, 'fault'))
        for j in range(4):
            g = (u * .8 + j / 4) % 1; c = P0[::6]; o = [np.stack([P0[:, 0] + sd * (.3 + 2.4 * g), P0[:, 1], P0[:, 2] + .30], 1) for sd in (-1, 1)]; lit(lines(r, o, .055 * (1 - g) + .004, glow((1.0, .62, .22), 1), 4, 'wav'))
        cam((sh, -4.5 + sh, 21), (sh, .4, 0), 36)
class X_:   # nobody on that coast wrote it down
    d = (55.05, 57.4)
    def set(s, r): pr(fog=((.50, .32, .36), 40, 130, .7)); world((.75, .70, .95), .6); light('SUN', (9, -7, 9), (0, 0, 0), 3.2, (1, .78, .60), .04).parent = r; sky(r, [(0, (.78, .36, .19)), (.28, (.52, .23, .24)), (.6, (.17, .090, .23)), (1, (.040, .026, .11))], 0, 60); clouds(r, [(-20, 36, 7, 1), (20, 46, 7, -1)], c=((.52, .25, .26), (.75, .42, .28))); ground(r, lambda x, y: np.where(y < 14, 0 * x, -9.0) + .3 * np.sin(x * .3), lambda X, Y, Z: np.where((Y > 13)[..., None], (.21, .16, .20), (.060, .16, .10)), y=(-14, 60)); [cedar(r, (x, y, -.5), h, i) for i, (x, y, h) in enumerate(((-13, 6, 27), (13.5, 8, 30)))]
    def act(s, r, u, t):
        silksea(r, t * .7, -7, 26, 140, amp=.6, curls=14)
        for i, (x, y, rot, c, man, kid, old) in enumerate(((-5.0, 3, 168, 0, 1, 0, 0), (-.9, 2.2, 176, 2, 0, 0, 1), (4.6, 3.2, 192, 3, 0, 0, 0), (2.0, .6, 184, 1, 0, 1, 0))): g = empty(r, (x, y, 7.0 if kid else 10.2), (0, 0, rot + 2 * math.sin(u * 1.3 + i))); g.scale = (.68 if kid else 1,) * 3; coast(g, F('neutral'), None, None, c, rot=(3, 0, (6, -8, 10, 0)[i]), man=man, kid=kid, old=old, hat=i in (0,))
        cam((lerp(-1.6, 1.0, u / 2.35), -23, 11), (0, 8, 11.6), 33)
class Y_:   # they told their children
    d = (57.4, 59.35)
    set = B.set
    def act(s, r, u, t):
        fire(empty(r, (-5.4, -1.5, 0)), t, 1.1, 2000); e = empty(r, (-2.6, 3.6, 6.5), (3, 0, 26)); h = ss(.2, .8, u); m = mo(M(F('neutral', open=.3, smile=.55, brow_in=.02, brow_out=.06, lid_up=.75), F('neutral', open=.55, smile=.45, brow_in=.05, brow_out=.10, lid_up=.95), .5 + .5 * math.sin(u * 9)), u, (1.2,)); coast_sit(e, m, h, u, 0); g = empty(r, (3.3, 2.2, 5.2), (0, 0, -42)); g.scale = (.84,) * 3; sit(g, mo(F('neutral', open=.35, lid_up=.95, brow_in=.05, brow_out=.09, smile=.5), u, (.7,)), [((-1.2, -1.75, -3.7), (-.7, .5, -.4)), ((1.2, -1.75, -3.7), (.7, .5, -.4))], [(REST, aim((.3, -.9, -.2), (.2, 0, 1))), (REST, aim((-.3, -.9, -.2), (-.2, 0, 1)))], 3, (-12, 0, 16), (6, 8), kid=1); cam((lerp(.8, -.4, u / 1.95), -16.5, 7.8), (.1, 2, 6.2), 34)
def coast_sit(e, m, h, u, c, **k): sit(e, m, [((-2.6, -1.8, -1.6 + .9 * h), (-.6, .4, -.7)), ((2.4, -2.0, -.9 + .8 * h + .2 * math.sin(u * 4)), (.6, .4, -.7))], [(OPEN, aim((-.45, -.45, .75), (.5, -.85, 0))), (OPEN, aim((.45, -.45, .75), (-.5, -.85, 0)))], c, (4, 0, -14), (-8, -8), **k)
class Z_:   # for three hundred years: the family today, and Thunderbird over them
    d = (59.35, 99)
    def set(s, r): pr(); night_(r, moon=None, cl=[(-24, 22, 6, 1), (26, 30, 6, -1)]); ground(r, lambda x, y: .15 * np.sin(x * .5 + y * .3), lambda X, Y, Z: sandy(X, 0 * Y + 10, Z), y=(-14, 60)); [cedar(r, (x, y, 0), h, i) for i, (x, y, h) in enumerate(((-17, 34, 24), (17, 36, 27), (-24, 44, 30), (25, 46, 28)))]
    def act(s, r, u, t):
        k = min(1, u / 2.1); fire(r, t, 1.0, 1900); silksea(r, t * .6, -1.0, 44, 130, amp=.4, curls=10)
        for i, (x, y, rot, c, old, kid) in enumerate(((-4.5, 3.4, 26, (.42, .045, .050), 1, 0), (4.6, 3.4, -28, (.030, .22, .30), 0, 1), (.7, 6.4, 0, (.62, .30, .05), 0, 1))):
            g = empty(r, (x, y, 5.2 if kid else 6.4), (0, 0, rot)); g.scale = (.82 if kid else 1,) * 3; today(g, mo(F('neutral', open=.35 if old else .2, smile=.6, brow_in=.03, brow_out=.07, lid_up=.8), u, (.8 + .3 * i,)), c, old, kid, (-14 * ss(.3, 1.1, u) * (1 if kid else .4), 0, -rot * .3), u)
        f = math.sin(u * 3.6); e = empty(r, (lerp(3, -1, k), 60, lerp(27, 31, k)), (0, 5, 0)); e.scale = (1.35,) * 3; bird(e, 22 + 14 * f, 12, -10 * f + 6, 1., head=(20, 8), legs='tuck'); cam((0, lerp(-21, -24, k), 7.5), (0, 10, lerp(9.6, 11.4, k)), 32)
def today(g, m, c, old, kid, rot, u):
    """People of the coast today: a warm jacket, jeans"""
    w = dict(hair=(2.2 if old else 1.8, .11, .034, 1600), hcol=(.52, .50, .50) if old else BLK, skin=CSK, iris=(.050, .026, .014), who=dict(nose=.75, nosew=1.05, jaw=.85, chin=.9, age=1.0 if old else 0, brow=.5), seed=3); A_ = [((-2.7, -1.9, -1.2 + .2 * math.sin(u * 4)), (-.6, .4, -.7)), ((2.6, -1.9, -1.6 - .2 * math.sin(u * 4)), (.6, .4, -.7))] if old else [((-1.3, -1.9, -3.8), (-.7, .5, -.4)), ((1.3, -1.9, -3.8), (.7, .5, -.4))]; Hh = [(OPEN, aim((-.45, -.45, .75), (.5, -.85, 0))), (OPEN, aim((.45, -.45, .75), (-.5, -.85, 0)))] if old else [(REST, aim((.3, -.9, -.2), (.2, 0, 1))), (REST, aim((-.3, -.9, -.2), (-.2, 0, 1)))]
    q = londoner(g, m, A_, [(dict(k, dirt=0, lines=0), b) for k, b in Hh], None, cloth=c, hose=(.045, .070, .14), band=0, cuffs=0, buttons=0, belt=tuple(np.array(c) * .6), headkw=dict(dirt=0, rot=rot, gaze=(0, 4)), body=dict(sleeve=.92, skirt=0), **w); soften(q, .75)
    if kid: q.scale = (1.15,) * 3
    f = P.Field([-1.3, -1.5, -2.6], [1.3, 1.1, -.9], .045); f.add(f.path([(-.62, -.05, -1.60), (0, -.55, -1.80), (.62, -.05, -1.60), (.4, .5, -1.5), (-.4, .5, -1.5), (-.62, -.05, -1.60)], [.26] * 6), .1, tuple(np.array(c) * .75)); v, a, b = f.mesh(); obj('collar_', v, a, vcol('collar_'), b, parent=g)
    def go(): b, f = ico(1, 5); w = b * (2.5, 2.3, 1.0); w[:, 2] = np.maximum(w[:, 2], -.6); w += (np.exp(-((w[:, 0] - 1.6) ** 2 + (w[:, 1] + 1.0) ** 2) / .8) + np.exp(-((w[:, 0] + 1.6) ** 2 + (w[:, 1] + 1.0) ** 2) / .8))[:, None] * (0, -.25, .5); return w + (0, -.55, -5.5), f
    v, f = geo('lapt', go); obj('lapt', v, f, flat('jeans', (.045, .070, .14)), parent=g); lines(g, [np.array([(0, -1.02, -1.9), (0, -1.05, -3.0), (0, -1.0, -4.2)])], .045, flat('zip', CRM), 5, 'zip')
if __name__ == '__main__': main([A, B, C, D, E_, G_, H_, I_, J_, K_, L_, M_, N_, O_, P_, Q_, R_, S_, T_, U_, V_, W_, X_, Y_, Z_], os.path.dirname(os.path.abspath(__file__)))
