"""You rob a pharaoh, about 1110 BC, shot by shot. Sources: Papyrus Leopold II-Amherst (the confession of the stonemason Amenpanufer: eight men, copper tools, the pyramid of King Sobekemsaf, his gold mask, amulets at his neck, his sword, Queen Nubkhaas beside him, 160 deben of gold, the coffins set on fire, twenty deben given to the scribe Khaemope, a new share from his friends); Papyrus Abbott (the tunnel started in a neighbour's rock tomb); World History Encyclopedia (punishments); University of Liege, S. Polis 2020 (Jean Capart finds the upper half in 1935 inside a wooden figure). The king had died about 1550 BC, over 400 years earlier. Nobody knows the sentence."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from egypt import *
PEN = dict(curl=(.62, .60, .66, .72), thumb=.85); POINT = dict(curl=(.05, .72, .78, .82), thumb=.8)
wrist = lambda f, p=(0, 0, 0): aim(f, p); L1, R1 = DOWN; HL, HR = DH
def street(r, seed=1): desert(r); hills(r, dark=.55); nightsky(r, (15, 46, 3.2)); moonlit(r); [villa(empty(r, (x, y, 0), (0, 0, a)), w, h, 7, i + 1, d, 1) for i, (x, y, a, w, h, d) in enumerate(((-10, 9, 14, 9, 8.6, 1), (11, 12, -16, 10, 7.6, -1)))]; pyramid(empty(r, (1.5, 38, 0)))
def rays(r, at, e, c=(1, .72, .34), s=2): light('AREA', at, (0, 0, 8), e, c, s).parent = r
class A:   # Tonight, you rob a pharaoh.
    d = (0, 1.62)
    def set(s, r): street(r)
    def act(s, r, u, t):
        k = ss(.45, .85, u); m = empty(r, (0, .3 * math.sin(u * 2), 10.4)); robber(m, M('neutral', F('wry', brow_out=.08, lid_up=.8, open=.08), k), [((-1.75, -2.0, -2.9), (-1, .2, -.6)), ((1.45, -1.9, -3.2 + .7 * k), (1, .2, -.6))], [(dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((.2, -.9, .1), (0, 0, 1))), (GRIP, wrist((-.45, -.45, .5), (-.7, .2, .3)))], LG, u, (1.2,), gaze=(0, 0), rot=(4, 0, lerp(-6, 3, k)))
        oillamp(empty(m, (-1.62, -2.75, -2.55)), t, .9, 420); chisel(empty(m, (.50, -2.40, -3.85 + .7 * k), (0, 32, 20)), 2.5); z = u / 1.62; cam((lerp(.8, 0, z), lerp(-16, -14, z), 11.6), (0, 0, 9.6), 42, 5, (0, 0, 10.3))
class B:   # Don't tell your wife.
    d = (1.62, 3.0)
    def set(s, r):
        moonlit(r); world((.05, .06, .11), .6); land(r, 40, 40, lambda p: .05 * noise3(p, .8, 1), 90, mat('plsf', lambda: rockm('plsf', (.36, .26, .17))), key='flr'); w = attrm('plas', .95, (2.5, .5, .06), (20, .4, .01), var=.7); v, f = block((40, .8, 20), 3, 20, .1, .06); obj('wl', v + (0, 9, 9), f, w, np.tile((.42, .31, .20), (len(v), 1)), parent=r); v, f = block((3.6, .3, 3.4), 3, 5, .1, .02); obj('win', v + (4.4, 8.62, 13.4), f, glowm('win', (.10, .16, .36), 1.0), parent=r); [beam(r, (x, 8.5, 11.7), (x, 8.5, 15.1), .16, m=wm('mal', (.30, .165, .075), .6, (6, 6, .7)), n=3) for x in (3.4, 4.4, 5.4)]
        W = wm('bed', (.22, .115, .05), .6, (.7, 6, 6)); [beam(r, (-7, y, 3.6), (7, y, 3.6), .26, m=W, n=14) for y in (-3.4, 1.2)]; [beam(r, (x, y, 0), (x, y, 3.8), .26, m=W, n=6) for x in (-6.8, 6.8) for y in (-3.4, 1.2)]; v, f = block((13.6, 4.5, .5), 5, 26, .2, .05); obj('mat', v + (0, -1.1, 3.9), f, clothm('mat', (.50, .42, .29), 40), parent=r)
    def act(s, r, u, t):
        b = .05 * math.sin(t * 2.2); w = empty(r, (-3.2, -1.2, 5.35), (0, -78, 0)); g = head(empty(w, (0, 0, 0), (0, 0, 66)), F('neutral', lid_up=0, lid_lo=.6, open=.10 + .05 * math.sin(t * 2.2), smile=.2), hood=0, coif=0, stubble=0, dirt=0, hair=(.012, .009, .008), who=dict(skin=(.40, .21, .12), nose=.78, nosew=.88, jaw=.88, chin=.85, age=0), iris=(.05, .03, .015)); wig(g, 1.0, 1700)
        x, y = np.meshgrid(np.linspace(-1.9, 6.9, 150), np.linspace(-1, 1, 70), indexing='ij'); h = 1.55 * np.sqrt(np.clip(1 - np.abs(y) ** 2.4, 0, 1)) * np.interp(x, [-1.9, -1.5, 0, 2, 6.2, 6.9], [.55, .85, 1, .95, .8, .55]) + b * np.exp(-((x - .3) / 2) ** 2); p = np.stack([x.ravel(), y.ravel() * 2, 0 * x.ravel()], 1); z = 4.05 + h + (.10 * noise3(p, .9, 3)).reshape(x.shape) + .06 * np.sin(x * 4 + 2 * np.sin(y * 3)) * (1 - y ** 2); v, f = grid(x, -1.2 + y * 2.05, z); obj('sheet', v, f, clothm('blank', (.58, .50, .37), 40), parent=r)
        k = u / 1.38; m = empty(r, (lerp(.4, 3.0, k), 4.4, 10.3 + .12 * abs(math.sin(u * 6))), (3, 0, 14)); robber(m, F('dread', open=.02, lid_up=.95, pout=.5), [((-.12, -1.80, -2.35), (-1, .2, -.8)), ((1.7, -1.4, -3.5), (1, .2, -.6))], [(POINT, wrist((.10, .05, 1), (0, .9, 0))), (GRIP, wrist((0, -.8, .4), (-.8, 0, .1)))], LG, u, (.7,), gaze=(lerp(-26, -30, k), -16), rot=(6, 0, -8)); light('AREA', (6, 2, 15), (0, 0, 6), 520, (.45, .62, 1), 2).parent = r; rays(r, (-8, -12, 12), 260)
        cam((lerp(-.6, .4, k), -17.5, 11.4), (0, 0, 7.6), 44, 6, (0, 1, 7.5))
def valley(r): egyptday(r); desert(r, lambda p: .3 * noise3(p, .12, 2) + .06 * noise3(p, 1.1, 4), key='desv'); hills(r, 50, 32); heaven(r, (.88, .74, .54), (.20, .44, .70), (.95, .93, .88), -6, 84, cover=.22, e=1.05)
class C:   # It's about eleven hundred BC.
    d = (3.0, 5.3)
    def set(s, r):
        valley(r); [pyramid(empty(r, (x, y, 0), (0, 0, a)), b, h, 26, i + 1) for i, (x, y, a, b, h) in enumerate(((-8, 20, 10, 9, 14), (9, 33, -6, 8, 12.5), (-1.5, 40, 4, 7, 11)))]; [villa(empty(r, (x, y, 0), (0, 0, a)), w, h, 6, 7 + i, 1, 0) for i, (x, y, a, w, h) in enumerate(((-9, 12.2, 10, 5, 4.6), (9.2, 25.6, -6, 4.6, 4.2)))]; [palmt(empty(r, (x, y, 0), (0, 0, a)), i, 6.5) for i, (x, y, a) in enumerate(((7.5, 4, 0), (10, 7, 70)))]
    def act(s, r, u, t):
        for i, x0 in enumerate((-4.5, -1.6, 1.6)):
            x = x0 + u * 1.1; e = empty(r, (x, 9 + i * 1.3, 10.4 * .62), (0, 0, 72)); e.scale = (.62,) * 3; c = math.sin(u * 5 + i * 1.7); pal(e, (4, 0, 2)[i], 'neutral', [((-1.5, -.6 - .7 * c, -5.2), (-.6, .7, -.3)), ((1.5, -.6 + .7 * c, -5.2), (.6, .7, -.3))], DH, [((-.65, -1.1 * c, -10.2 + .5 * max(0, math.cos(u * 5 + i * 1.7))), (-.1, -1, 0)), ((.65, 1.1 * c, -10.2 + .5 * max(0, -math.cos(u * 5 + i * 1.7))), (.1, -1, 0))])
        z = u / 2.3; cam((lerp(-3, 1.5, z), -24, lerp(9.5, 11, z)), (0, 10, 9.5), 38)
def yard(r): valley(r); [obj('blk', *(lambda v, f: (np.array(v) + p, f))(*block(q, i, 12, .08, .05)), mat('lime', lambda: rockm('lime', (.62, .54, .41))), parent=r) for i, (p, q) in enumerate((((-9, 9, 1.8), (6, 4, 3.6)), ((9, 12, 1.6), (7, 4, 3.2)), ((8.4, 12, 4.6), (4.6, 3.4, 2.8))))]
def chips(r, p, u, n=26, seed=1, t0=0, v0=5):
    R = np.random.RandomState(seed); M_ = mat('lime', lambda: rockm('lime', (.62, .54, .41)))
    for i in range(n):
        w = u - t0 - .03 * R.rand(); a = R.uniform(-1.2, 1.2); q = v0 * R.uniform(.4, 1.2); s = R.uniform(.05, .17); rt = R.uniform(-600, 600, 3)
        if 0 < w < 1.1: v, f = block((s * 1.5, s, s * .6), i % 7, 4, .01, .02); o = obj('chip', v, f, M_, parent=r); o.location = (p[0] + math.sin(a) * q * w, p[1] - math.cos(a) * q * w * .8, max(p[2] - 4, p[2] + q * .8 * w - 9 * w * w)); o.rotation_euler = [math.radians(x * w) for x in rt]
def strike(u, f=1.7, ph=0): c = ((u + ph) * f) % 1; return 1 - ss(.55, .72, c) if c < .72 else ss(.72, 1.0, c)      # 1 = mallet high, 0 = on the chisel
class D:   # You're a stonemason in Egypt.
    d = (5.3, 7.5)
    def set(s, r): yard(r); v, f = block((8.5, 4.2, 5.2), 11, 40, .10, .05); obj('blk', v + (0, -2.4, 2.6), f, mat('lime', lambda: rockm('lime', (.62, .54, .41))), parent=r)
    def act(s, r, u, t):
        k = strike(u); m = empty(r, (0, 1.4, 10.2), (10, 0, 0)); c0 = np.array((-.55, -2.45, -4.05)); mh = np.array((lerp(1.35, 1.95, k), -1.95, lerp(-3.05, -1.85, k))); robber(m, F('effort', open=.02, squint=.3, lid_up=.45), [(tuple(c0 + (-.42, .22, .15)), (-1, .2, -.4)), (tuple(mh), (1, .3, -.3))], [(GRIP, wrist((.75, -.55, .1), (.2, -.6, -.5))), (GRIP, wrist((-.45, -.75, .30), (-.6, .3, -.3)))], None, u, (1.3,), gaze=(-4, -24), rot=(12, 0, -4)); chisel(empty(m, tuple(c0 + (0, 0, -1.05)), (8, 6, 0)), 2.3); g = empty(m, tuple(mh + (-.20, -.42, .02)), (0, lerp(-86, 24, k), 0)); mallet(g)
        [chips(r, (-.5, -1.0, 5.3), u, 14, j, (.72 + j) / 1.7 - .07, 4) for j in range(4)]; z = u / 2.2; cam((lerp(-2.2, -.6, z), lerp(-17.5, -15.8, z), 11.8), (0, 0, 8.4), 42, 5, (0, 0, 9.4))
class E_:   # So you know how to get through stone.
    d = (7.5, 9.5)
    def set(s, r):
        yard(r)
        for sd in (-1, 1): s.h = getattr(s, 'h', []) + [empty(r)]; v, f = geo(('half', sd), lambda: (lambda q: (lambda V, F_: (V, F_))(*q))((lambda fl: (fl.add(np.maximum(np.maximum(np.maximum(np.abs(fl.x) - 5.5, np.abs(fl.y) - 3.2), np.abs(fl.z + 2) - 2.0), -sd * (fl.x - .16 * np.sin(fl.z * 5) - .12 * np.sin(fl.y * 4 + 1) - .07 * np.sin(fl.z * 13 + fl.y * 9))).astype(np.float32) - .04, .1, (1, 1, 1)), fl.mesh()[:2])[1])(P.Field([-5.8, -3.5, -4.3], [5.8, 3.5, .4], .085)))); obj('half', v, f, mat('lime', lambda: rockm('lime', (.62, .54, .41))), parent=s.h[-1])
    def act(s, r, u, t):
        k = strike(u, 1.55, .12); b = ss(1.02, 1.32, u); 
        for sd, e in zip((-1, 1), s.h): e.location = (sd * .75 * b, 0, 4.6 - .1 * b); e.rotation_euler = (0, math.radians(sd * 7 * b), 0)
        g = empty(r, (0, -.9, 4.60 - .35 * b), (6, 0, 0)); chisel(g, 3.2); a = empty(r, (-.52, -1.35, 6.45), (0, 0, 0)); v, f, c = geo('eh1', lambda: P.hand(**GRIP, side=-1, skin=BR, dirt=.3, lines=0)); o = obj('hand', v * 1.05, f, mat('skin', skin_mat), c, parent=a); o.rotation_euler = wrist((.8, .5, .1), (.3, -.8, 0)).to_euler(); a_, b_ = tubes(np.array([[(-.52, -1.35, 6.45), (-1.4, -2.2, 6.1), (-3.0, -4.6, 5.2), (-5.4, -9, 4)]]), np.array([[.20, .30, .36, .42]]), 24); obj('arm', a_, b_, mat('skinf', lambda: (lambda m: m)(skin_mat())) if 0 else flatm('armsk', BR, .55), parent=r)
        q = empty(r, (.1, -.75, lerp(7.95, 11.4, k)), (0, lerp(-90, -62, k), 0)); q2 = empty(q, (0, 0, -1.7)); mallet(q2); [chips(r, (0, -1.2, 4.8), u, 22, j + 5, (.72 + j) / 1.55 - .12, 6) for j in range(3)]
        z = u / 2; cam((lerp(2.8, 1.2, z), lerp(-14, -12.4, z), 11.2), (0, 0, 5.9), 42, 6, (0, -1, 5.5))
class F_:   # Eight men.
    d = (9.5, 10.65)
    def set(s, r): desert(r); hills(r, dark=.55); nightsky(r, (-14, 44, 3.2)); moonlit(r, 1.3); rays(r, (-5, -11, 6), 900, (1, .60, .28), 2)
    def act(s, r, u, t):
        X = ((-5.0, 5.2, 0), (-2.4, 5.6, 2), (2.4, 5.6, 6), (5.0, 5.2, 3), (-3.5, 1.7, 4), (3.5, 1.8, 5), (0, 6.2, 1))
        for i, (x, y, w) in enumerate(X): k = ss(.05 + .07 * i, .25 + .07 * i, u); pal(empty(r, (x, y + 1.2 * (1 - k), 10.3 + (1.25 if y > 6 else .85 if y > 4 else 0)), (0, 0, -x * 2.5)), w, ('neutral', 'wry', 'neutral', 'wry', 'neutral', 'wry', 'neutral')[i], [L1, ((1.35, -1.9, -2.9), (1, .2, -.6))] if i in (4, 6) else DOWN, [HL, (GRIP, wrist((-.4, -.5, .6), (-.7, .2, .3)))] if i in (4, 6) else DH, LG, u, (.5 + .08 * i,), gaze=(-x, -2)); i in (4, 6) and chisel(empty(empty(r, (x, y + 1.2 * (1 - k), 10.3 + (1.25 if y > 6 else .85 if y > 4 else 0)), (0, 0, -x * 2.5)), (.40, -2.40, -3.55), (0, 32, 20)), 2.4)
        m = empty(r, (0, -.8, 9.9)); robber(m, F('wry', lid_up=.8), [((-1.5, -1.9, -2.9), (-1, .2, -.6)), R1], [(dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((.2, -.9, .1), (0, 0, 1))), HR], LG, u, (.8,), gaze=(0, 0)); oillamp(empty(m, (-1.4, -2.65, -2.55)), t, .95, 700); cam((lerp(-1.2, .3, u), lerp(-18.5, -17.4, u), 12.4), (0, 0, 9.9), 42, 5, (0, .5, 10.3))
class G:   # Copper tools.
    d = (10.65, 11.95)
    def set(s, r): lamplit(r, 1.5, .7); v, f = grid(*(lambda X, Y: (X, Y, .10 * np.sin(X * 1.3 + Y) + .06 * np.sin(Y * 3 + X * 2)))(*np.meshgrid(np.linspace(-8, 8, 160), np.linspace(-9, 9, 160), indexing='ij'))); obj('cloth', v, f, clothm('tcl', (.42, .34, .22), 34, .8), parent=r); desert(empty(r, (0, 0, -.5)), key='des')
    def act(s, r, u, t):
        for i, (x, L, a) in enumerate(((-2.4, 3.6, 4), (-1.0, 4.6, -3), (.45, 3.0, 5))): k = ss(.05 + .16 * i, .25 + .16 * i, u); chisel(empty(r, (x, 2.0, .28 + 3 * (1 - k)), (90 + 0 * k, 0, a)), L).scale = (2.0, 2.0, 1.15)
        k = ss(.5, .7, u); mallet(empty(r, (2.6, -1.9, .72 + 3 * (1 - k)), (-90, 0, -8))); oillamp(empty(r, (-3.0, 4.2, .1)), t, 1.5, 800); z = u / 1.3; cam((lerp(-1.0, .6, z), -7.4, 12.6), (0, .2, .2), 40, 6, (0, 0, .2))
def cutaway(r, k):
    """The hill cut open: a neighbour's rock tomb on the left, the pyramid on the right, the king's chamber under it, and the robbers' tunnel, dug as far as k"""
    P0 = np.array([(-7.2, 4.35), (-5.4, 3.3), (-3.0, 2.9), (-.6, 1.6), (1.6, .75), (3.0, .55)]); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P0, axis=0), axis=1))]; q = np.linspace(0, k * L_[-1], 30); T = np.stack([np.interp(q, L_, P0[:, 0]), np.interp(q, L_, P0[:, 1])], 1)
    f = P.Field([-11.5, 0, -9], [11.5, 4.5, 7.4], .105); X, Y, Z = f.x, f.y, f.z; top = 6.0 + .14 * np.sin(X * .9) + .1 * np.sin(X * 2.3 + 1); f.add((np.maximum(np.maximum(Z - top, -Z - 8.8), np.maximum(-Y + .12, np.abs(X) - 11.3))).astype(np.float32), .1, (.46, .34, .21)); bed = np.clip((np.sin(Z * 2.6 + .5 * np.sin(X * .6)) - .55) / .3, 0, 1); f.c = (f.c + (np.array((.36, .255, .15), np.float32) - f.c) * bed[..., None]).astype(np.float32); f.c = np.where((Z > top - .45)[..., None], np.array((.50, .36, .21), np.float32), f.c); dk = (.17, .115, .068)
    def room_(x0, x1, z0, z1, y1): f.cut((np.maximum(np.maximum(np.abs(X - (x0 + x1) / 2) - (x1 - x0) / 2, np.abs(Z - (z0 + z1) / 2) - (z1 - z0) / 2), Y - y1) + .05 * np.sin(X * 7) * np.sin(Z * 8)).astype(np.float32), .12, dk)
    room_(-10.2, -7.0, 3.7, 6.6, 3.2); room_(3.2, 8.6, -1.0, 2.3, 3.4); room_(6.0, 7.2, 2.0, 7.0, 2.2)
    d = None
    for i in range(len(T) - 1): c = f.cap((T[i, 0], .35, T[i, 1]), (T[i + 1, 0], .35, T[i + 1, 1]), .72); d = c if d is None else np.minimum(d, c)
    f.cut((np.minimum(d, d + 0) + .05 * np.sin(X * 6 + Z * 4)).astype(np.float32), .10, dk); v, fc, c = f.mesh(); obj('hill', v, fc, attrm('strata', .95, (2.5, .5, .06), (14, .5, .02), var=.7), c * (1 + .10 * noise3(v, .8, 2))[:, None], parent=r); return T[-1], T
class H_:   # You dig a tunnel, straight into the pyramid of a king
    d = (11.95, 14.75)
    def set(s, r): egyptday(r, .85); world((.45, .48, .56), .55); heaven(r, (.88, .74, .54), (.20, .44, .70), (.95, .93, .88), -6, 60, cover=.2, e=1.05); desert(empty(r, (0, 58, 5.6)), key='des'); hills(empty(r, (0, 0, 5)), 60, 20); pyramid(empty(r, (5.6, 4.6, 5.9)), 7.6, 11.5, 26, 2); villa(empty(r, (5.6, -.2, 5.9)), 3.2, 3.0, 2.0, 4, .001, 0) if 0 else None
    def act(s, r, u, t):
        k = ss(.1, 2.5, u) * .94 + .06; e, T = cutaway(r, k); K = 26 / 100
        g = empty(r, (5.9, 1.7, -.75)); g.scale = (.20,) * 3; b = empty(g, (0, 0, 2.6), (0, 0, 0)); L_ = empty(b, (-6, 0, 0), (0, -90, 0)); L2 = empty(L_, (0, 0, 0), (0, 0, 90)); trough(empty(L2, (0, .12, 0))); wrapped(L2); mask(L2); light('POINT', (5.6, .3, 1.4), e=60, col=(1, .72, .35), size=.3).parent = r
        for j, dx in enumerate((0, 1.7, 3.4)):   # the men, one behind the other
            q = max(.001, k - dx / 12.5); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]; at = max(0, L[-1] - .55 - dx); x, z = np.interp(at, L, T[:, 0]), np.interp(at, L, T[:, 1])
            if L[-1] - .3 > dx: w = empty(r, (x, .45, z - .02), (0, 14, 62)); w.scale = (.105,) * 3; c = strike(u, 3.2, j * .3); robber(w, F('effort', lid_up=.7), [((-1.2, -2.4, -2.6), (-1, .2, -.6)), ((1.2, -2.4, lerp(-3, -1, c)), (1, .2, -.6))], [(FIST, wrist((0, -1, .1), (.8, 0, -.4)))] * 2, [((-.6, -1.6, -7.3), (-.1, -1, .3)), ((.6, .6, -7.0), (.1, -1, .2))]) if j == 0 else pal(w, j, F('neutral'), [((-1.2, -2.0, -3.4), (-1, .2, -.6)), ((1.2, -2.0, -3.4), (1, .2, -.6))], [(FIST, wrist((0, -1, .1), (.8, 0, -.4)))] * 2, [((-.6, -1.6, -7.3), (-.1, -1, .3)), ((.6, .6, -7.0), (.1, -1, .2))])
        light('POINT', (e[0] - .25, .0, e[1] + .2), e=46 * flick(t), col=(1, .58, .24), size=.12).parent = r; z = ss(0, 2.7, u); cam((lerp(-4.2, 2.6, z), lerp(-24, -30, z), lerp(5.5, 8, z)), (lerp(-4.2, 2.6, z), 0, lerp(4.4, 5.0, z)), 42)
class I_:   # who's been dead for over four hundred years.
    d = (14.75, 17.4)
    def set(s, r):
        world((.03, .035, .06), .5); bpy.context.scene.view_settings.exposure = .8
        def go(): a, y = np.meshgrid(np.linspace(0, 2 * np.pi, 200), np.linspace(-20, 22, 240), indexing='ij'); p = np.stack([np.cos(a).ravel() * 4, y.ravel(), np.sin(a).ravel() * 4], 1); R_ = 4.1 + .35 * noise3(p, .5, 1).reshape(a.shape) + .22 * np.abs(noise3(p, 1.7, 2)).reshape(a.shape) + .10 * np.abs(np.sin(a * 13 + y * 2.2)); return grid(R_ * np.cos(a), y, 5.2 + R_ * np.sin(a) * np.where(np.sin(a) < 0, .75, 1.05))
        v, f = geo('tunnel', go); obj('tun', v, f, mat('tomb', lambda: rockm('tomb', (.40, .30, .195))), parent=r); obj('bk', np.array([(-6, 21, 0), (6, 21, 0), (6, 21, 11), (-6, 21, 11)], float), np.array([[0, 1, 2, 3]]), mat('dark', darkm), smooth=False, parent=r)
    def act(s, r, u, t):
        c = math.sin(u * 4.4); y = lerp(3.2, .2, u / 2.65); m = empty(r, (.12 * c, y, 6.7 + .08 * abs(c)), (48, 0, 0)); robber(m, F('neutral', lid_up=.85, open=.12, brow_in=.08), [((-1.25, -2.2 - .5 * c, -3.0), (-1, .5, .3)), ((1.3, -2.7 + .5 * c, -2.4), (1, .5, .2))], [(REST, wrist((0, -.6, -.6), (0, .7, -.7))), (dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((0, -.7, .7), (0, .6, .6)))], [((-.7, 1.2 + .4 * c, -7.2), (-.1, -1, -.2)), ((.7, 1.2 - .4 * c, -7.2), (.1, -1, -.2))], u, (1.4,), gaze=(6 * math.sin(u * 1.6), 4), rot=(-34, 0, 5 * c)); oillamp(empty(r, (1.45, y - 3.0 + .2 * c, 3.95)), t, 1.0, 460)
        pal(empty(r, (.7, y + 6.2, 6.9), (44, 0, 0)), 4, F('neutral', lid_up=.8), [((-1.25, -2.2 + .5 * c, -3.0), (-1, .5, .3)), ((1.3, -2.4, -3.0), (1, .5, .2))], [(REST, wrist((0, -.6, -.6), (0, .7, -.7)))] * 2, [((-.7, 1.2, -7.2), (-.1, -1, -.2)), ((.7, 1.2, -7.2), (.1, -1, -.2))], rot=(-32, 0, 0)); light('AREA', (0, -11, 7), (0, 2, 5), 110, (.45, .58, 1), 3).parent = r; cam((lerp(-.5, .4, u / 2.6), -11.8, 6.2), (.1, 0, 5.4), 44, 4.5, (0, y - 1.5, 6))
class J_:   # It's dark.
    d = (17.4, 18.42)
    def set(s, r): cave(r); world((.03, .035, .06), .5); bpy.context.scene.view_settings.exposure = .8; light('AREA', (7, -10, 14), (0, 0, 9), 90, (.42, .56, 1), 3).parent = r
    def act(s, r, u, t):
        m = empty(r, (0, .4, 10.3)); robber(m, F('dread', lid_up=1.0, open=.06, brow_in=.08), [((-1.2, -2.3, -2.6), (-1, .2, -.6)), ((1.5, -1.0, -3.8), (1, .3, -.5))], [(dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((.3, -.9, .1), (0, 0, 1))), (OPEN, wrist((.2, -.8, .1), (0, 0, -1)))], LG, u, (.55,), gaze=(16 * math.sin(u * 4), 0), rot=(0, 0, 9 * math.sin(u * 3.4))); oillamp(empty(m, (-.95, -3.05, -2.25)), t, .8, 60); cam((0, lerp(-14, -13, u), 11), (0, 0, 9.8), 42, 4, (0, 0, 10.3))
class K_:   # And then, gold.
    d = (18.42, 19.7)
    def set(s, r): cave(r); world((.05, .05, .07), .5); bpy.context.scene.view_settings.exposure = .8
    def act(s, r, u, t):
        k = ss(.28, .60, u); m = empty(r, (0, .4, 10.3 - .1 * k)); robber(m, M(F('dread', open=.02), F('laugh', open=.34, lid_up=1.1, brow_out=.16, brow_in=.16), k), [((-1.2, -2.3, -2.6), (-1, .2, -.6)), ((1.5, -1.4, lerp(-3.8, -2.3, k)), (1, .3, -.5))], [(dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((.3, -.9, .1), (0, 0, 1))), (OPEN, wrist((.1, -.6, .7), (0, -.7, .5)))], LG, u, (), gaze=(0, -14), rot=(6, 0, 0)); oillamp(empty(m, (-.95, -3.05, -2.25)), t, .8, 160)
        l = light('AREA', (0, -6, 4.2), (0, 0, 9.8), 60 + 1500 * k, (1, .66, .20), 3); l.parent = r; [light('SPOT' if 0 else 'POINT', (x, -5.2, 5 + .5 * math.sin(t * 3 + x)), e=110 * k + 1, col=(1, .72, .25), size=.05).parent.__class__ if 0 else None for x in (-2, 2)]; cam((0, lerp(-14, -11.6, u / 1.28), 10.9), (0, 0, lerp(9.8, 10.2, k)), 42, 4, (0, 0, 10.3))
def burial(r, k=1): cave(r, 19, 16, 11, roof=0); lamplit(r, 1.9 * k, .5); world((.30, .22, .13), .55)
def king(r, x=0, gold=1): g = lie(r, 2.05, (x, 5.0)); trough(empty(g, (0, .12, 0)), 1.9); wrapped(g); gold and mask(g); return g
class L_:   # The king is still wearing it.
    d = (19.7, 21.0)
    def set(s, r): burial(r); king(r); v, f = block((7, 18.5, 1.0), 3, 20, .1, .05); obj('slab', v + (0, -1.2, -.35), f, mat('tomb', lambda: rockm('tomb', (.40, .30, .195))), parent=r)
    def act(s, r, u, t):
        z = ss(0, 1.3, u); oillamp(empty(r, (-3.6, .8, .15)), t, 1.0, 700); 
        for i, (x, y, k, c) in enumerate(((-3.3, 7.2, 1.25, (.36, .17, .085)), (-5.0, 5.4, 1.0, (.42, .30, .19)), (3.4, 7.0, 1.1, (.42, .30, .19)), (4.9, 5.2, 1.3, (.36, .17, .085)), (4.2, 2.6, .8, (.40, .22, .12)))):   # plain clay jars with mud stoppers
            g = empty(r, (x, y, 0), (0, 0, i * 50)); g.scale = (k,) * 3; v, f = lathe([(.001, 0), (.45, .03), (.95, .7), (1.12, 1.5), (1.0, 2.3), (.62, 2.9), (.50, 3.15), (.60, 3.38), (.52, 3.42), (.40, 3.2)], 48); v = np.array(v, float); v[:, :2] *= 1 + .02 * noise3(v, 1.2, i)[:, None]; obj('jar%d' % i, v, f, mat('jar%d' % i, lambda: (lambda m: (m.bump(m.noise(22, 4), .35, .012), m.m)[1])(Mat('jar%d' % i, c, rough=.85))), parent=g)
            v, f = lathe([(.001, 3.62), (.25, 3.58), (.42, 3.40), (.42, 3.2)], 32); obj('stop%d' % i, np.array(v, float), f, mat('stop', lambda: Mat('stop', (.20, .145, .095), rough=.95).m), parent=g)
        cam((lerp(1.2, 0, z), lerp(-15.5, -12.5, z), lerp(15.5, 16.5, z)), (0, 1.0, 2.6), 42)
class M_:   # A gold mask.
    d = (21.0, 22.95)
    def set(s, r): burial(r); s.g = king(r)
    def act(s, r, u, t):
        z = u / 1.95; a = lerp(-26, 22, ss(0, 1.95, u)); l = light('AREA', (6 * math.sin(math.radians(a * 2.2)), -1, 10), (0, 5, 3), 720, (1, .80, .50), 1.6); l.parent = r; oillamp(empty(r, (-3.0, .4, 2.0)), t, 1.0, 200); cam((3.0 * math.sin(math.radians(a)), lerp(1.4, 2.0, z), lerp(12.4, 10.6, z)), (0, 4.45, 2.6), 42, 7, (0, 5, 3.0))
class N_:   # Gold charms at his neck.
    d = (22.95, 24.75)
    def set(s, r): burial(r); s.g = king(r)
    def act(s, r, u, t):
        g = s.g; e = empty(r, (0, 5.0, 2.05), (-90, 0, 0)); q = np.linspace(-1, 1, 60); y_ = lambda x, z: -.80 - .30 * np.exp(-((z + 3.6) / 1.1) ** 2) + .55 * np.abs(x) ** 2.2
        for zc, w in ((-3.1, .85), (-4.0, 1.0)): p = np.stack([q * w, y_(q * w, zc) - .22, zc - .62 * (1 - q ** 2) + .55], 1); b, f = ico(.065, 2); obj('chain', np.concatenate([b + i for i in p]), np.concatenate([f + j * len(b) for j in range(60)]), goldm(), parent=e)
        for i, (kind, x, z, sz) in enumerate(((4, -.98, -3.45, .62), (2, 0, -3.42, .82), (4, .98, -3.45, .62), (1, -1.0, -4.9, .62), (0, 0, -5.0, .85), (3, 1.0, -4.9, .72))): k = pop(.05 + .1 * i, .30 + .1 * i, u); k > .02 and setattr(charm(empty(e, (x, y_(x, z) - .24, z)), kind, sz * k), 'name', 'c')
        z = u / 1.8; l = light('AREA', (lerp(-5, 5, z), -5, 11), (0, 1, 3), 620, (1, .82, .55), 1.5); l.parent = r; oillamp(empty(r, (3.0, -1.5, 2.0)), t, 1.0, 160); cam((lerp(-1.2, .8, z), -5.4, 11.0), (0, 1.35, 2.9), 44, 7, (0, 1, 3))
class O_:   # A sword at his side.
    d = (24.75, 26.15)
    def set(s, r): burial(r); king(r)
    def act(s, r, u, t):
        k = ss(.1, .55, u); e = empty(r, (2.75, -5.6, lerp(6.2, 3.35, k)), (-90, 0, lerp(24, 3, k))); khepesh(e, 6.8); z = u / 1.4; l = light('AREA', (lerp(8, -2, z), -6, 10), (2, -2, 3), 620, (1, .84, .60), 1.6); l.parent = r; oillamp(empty(r, (-3.2, -5.4, .2)), t, 1.3, 300); cam((lerp(4.5, 3.2, z), -12.5, 12.2), (1.0, -2.6, 2.2), 42, 7, (2, -3, 3))
class P_:   # And next to him, his queen.
    d = (26.15, 28.0)
    def set(s, r): burial(r); king(r, -2.35); g = lie(r, 2.05, (2.35, 5.0)); trough(empty(g, (0, .12, 0))); lid(g); khepesh(empty(r, (-.0, -4.6, 2.3), (-90, 0, 2)), 5.2) if 0 else None
    def act(s, r, u, t):
        z = ss(0, 1.85, u); oillamp(empty(r, (0, -5.0, .15)), t, 1.0, 600); l = light('AREA', (4, -3, 13), (2.3, 1, 2), 700, (1, .80, .52), 3); l.parent = r; cam((lerp(-2.6, 1.3, z), lerp(-13, -14.5, z), lerp(15.5, 17, z)), (lerp(-1.6, .4, z), -.6, 2.2), 40)
class Q_:   # You take it all.
    d = (28.0, 29.2)
    def set(s, r): cave(r); lamplit(r, 2.2, .6); rays(r, (3, -13, 15), 900, (1, .86, .66), 3)
    def act(s, r, u, t):
        c = u * 2.4 % 1; k = ss(.0, .5, c) * (1 - ss(.6, 1, c)); m = empty(r, (0, .8, 9.6), (8, 0, 0)); robber(m, F('laugh', open=.2 + .1 * math.sin(t * 7), lid_up=.9), [((-1.1, -2.6, lerp(-4.0, -2.4, k)), (-1, .2, -.5)), ((1.1, -2.6, lerp(-2.4, -4.0, k)), (1, .2, -.5))], [(GRIP, wrist((.4, -.7, -.3), (.3, 0, -.9))), (GRIP, wrist((-.4, -.7, -.3), (-.3, 0, -.9)))], None, u, (.8,), gaze=(0, -22), rot=(12, 0, 0)); [obj('rg', *tubes(np.array([[(x + .42 * math.cos(a), -3.15, z - .55 + .42 * math.sin(a)) for a in np.linspace(0, 6.283, 24)]]), np.full((1, 24), .10), 8), goldm(), parent=m) for x, z in ((-.85, lerp(-4.0, -2.4, k)), (.85, lerp(-2.4, -4.0, k)))]
        v, f = lathe([(.001, 0), (1.7, .05), (2.15, .9), (2.3, 2.0), (2.25, 2.9), (2.38, 3.2), (2.2, 3.15), (2.05, 2.6), (.001, 2.3)], 70); v = np.array(v, float); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1 + .02 * np.sign(np.sin(a * 22) * np.sin(v[:, 2:3].ravel() * 11)))[:, None]; b = empty(r, (0, -2.9, 1.2)); obj('bask', v, f, clothm('bsk', (.36, .24, .11), 16, 1), parent=b); goldpile(empty(b, (0, 0, 2.5)), 70, 1.75, 3); [pal(empty(r, (x, 5, 10.2), (0, 0, -x * 4)), w, F('laugh', open=.2), [((-1.1, -2.0, -2.6), (-1, .2, -.5)), ((1.1, -2.0, -2.6), (1, .2, -.5))], [(GRIP, wrist((.4, -.7, .3), (.6, 0, -.4))), (GRIP, wrist((-.4, -.7, .3), (-.6, 0, -.4)))], LG, u, (.4,)) for x, w in ((-3.8, 2), (3.8, 5))]
        oillamp(empty(r, (-3.4, -3.6, .2)), t, 1.4, 600); z = u / 1.2; cam((lerp(.8, -.4, z), -15.6, 12.4), (0, 0, 7.8), 43, 5, (0, -1, 8.5))
class R_:   # More than fourteen kilos of gold.
    d = (29.2, 31.6)
    def set(s, r): cave(r); lamplit(r, 2.0, .6); rays(r, (3, -13, 15), 900, (1, .86, .66), 3); plank_table(r, 0, 3.4, 13, 7)
    def act(s, r, u, t):
        k = ss(.1, 1.3, u); w = 6 * math.sin(u * 5) * math.exp(-u * 1.1); b = empty(r, (0, .6, 3.4)); b.scale = (.78,) * 3; E = balance(b, lerp(-13, 0, k) + w * (1 - .5 * k)); n = int(4 + 40 * ss(.05, 1.2, u)); goldpile(empty(E[1], (0, 0, -3.45)), 44, .82, 5, n)
        for i, (x, y, z, q) in enumerate(((-.4, -.1, 0, 1), (.42, .15, 0, .9), (.05, -.45, 0, .8), (0, .1, .62, .75))): v, f = geo(('wt', i), lambda: lathe([(.001, 0), (.36, .02), (.46, .30), (.36, .58), (.001, .62)], 26)); obj('wt', np.array(v) * q + (x, y, -3.52 + z), f, flatm('wt', (.11, .085, .07), .35), parent=E[0])
        goldpile(empty(r, (0, -2.0, 3.45)), 46, 1.9, 8); oillamp(empty(r, (-4.6, -1.6, 3.45)), t, 1.3, 420); z = u / 2.4; cam((lerp(-1.6, 1.0, z), lerp(-16.5, -14.5, z), 10.4), (0, 0, 6.7), 43, 6, (0, 0, 6.5))
class S_:   # Then you set fire to the coffins.
    d = (31.6, 33.85)
    def set(s, r): cave(r, 21, 17, 12, roof=0); world((.05, .05, .08), .5); bpy.context.scene.view_settings.exposure = .8; g = lie(r, 2.05, (-2.35, 5.0)); trough(empty(g, (0, .12, 0))); g = lie(r, 2.05, (2.35, 5.0)); trough(empty(g, (0, .12, 0))); lid(g)
    def act(s, r, u, t):
        k = ss(.1, 1.3, u); [blaze(empty(r, (x, y, z)), t + i * 1.7, (.7 + 1.2 * sc) * max(.05, ss(.1 + .12 * i, .9 + .12 * i, u)), 230 * sc * k + 3) for i, (x, y, z, sc) in enumerate(((-2.3, 3.6, 1.2, 1.1), (2.3, 3.0, 2.4, 1.2), (-2.4, -.6, 1.0, .9), (2.2, -1.2, 2.6, 1.0), (2.4, -5.2, 2.4, .7), (-2.3, -4.6, 1.0, .7), (2.0, .9, 2.6, .8)))]; [puff(r, (x + .5 * math.sin(t + i), 5, 6 + (t * 2.6 + i * 2.1) % 11), 1.0 + .12 * ((t * 2.6 + i * 2.1) % 11), .35 * k, i, t) for i, x in enumerate((-3, -1, 1.5, 3, 0))]
        light('AREA', (0, 0, 8), (0, 9, 9), 300 * k + 20, (1, .45, .12), 4).parent = r; m = empty(r, (-4.7, 1.9, 10.0), (0, 0, 46)); robber(m, F('wry', lid_up=.7), [DOWN[0], ((1.1, -2.7, -3.1), (1, .3, -.5))], [HL, (GRIP, wrist((-.1, -.8, -.1), (-.8, 0, .2)))], LG, u, (1.2,), gaze=(8, -20), rot=(10, 0, 10)); beam(m, (1.0, -2.6, -3.6), (.7, -4.4, -2.2), .13, m=wm('mal', (.30, .165, .075), .6, (6, 6, .7)), n=6); blaze(empty(m, (.68, -4.5, -2.2)), t, .32, 60)
        z = u / 2.25; cam((lerp(1.2, -.4, z), lerp(-18, -17, z), 14.5), (-.4, 1.0, 5.4), 42)
class T_:   # And then, you get caught.
    d = (33.85, 35.5)
    def set(s, r): street(r)
    def act(s, r, u, t):
        k = ss(.62, .80, u); a = lerp(0, 6, k); m = empty(r, (0 + .12 * k * math.sin(u * 40) * (u < 1.1), 0, 10.3 - .25 * k)); robber(m, M(F('wry', lid_up=.8), F('dread', open=.24, lid_up=1.15, brow_in=.15), k), [((-1.15, -1.8, -4.1), (-1, .2, -.5)), ((1.15, -1.8, -4.1), (1, .2, -.5))], [(GRIP, wrist((.6, -.6, .1), (.3, .2, -.6))), (GRIP, wrist((-.6, -.6, .1), (-.3, .2, -.6)))], LG, u, (.3,), gaze=(lerp(0, 24, k), 4 * k), rot=(4 * k, 0, 10 * k))
        v, f = ico(1, 5); v = v * (1.15, .8, 1.05) + .05 * noise3(v, 3, 2)[:, None]; v[:, 2] = np.where(v[:, 2] > .7, .7 + (v[:, 2] - .7) * 1.4, v[:, 2]); obj('sack', v + (0, -2.15, -4.4), f, clothm('sack', (.42, .33, .20), 34, .8), parent=m); goldpile(empty(m, (0, -2.15, -3.75)), 14, .5, 4)
        for s_, x in ((1, 2.9), (-1, -3.1)):
            j = ss(.40, .66, u) if s_ > 0 else ss(.75, 1.0, u); n = empty(r, (x * lerp(2.1, 1, j), 1.9, 10.9), (0, 0, -s_ * 24)); h = (-s_ * 1.95, -2.35, -2.45); guard(n, 0 if s_ > 0 else 1, F('neutral', brow_in=-.12, brow_out=.06, squint=.25, smile=-.5, open=.10 + .1 * abs(math.sin(u * 8))), [(h, (-1, .2, .1)), DOWN[1]] if s_ > 0 else [DOWN[0], (h, (1, .2, .1))], [(dict(curl=(.35, .4, .42, .46), thumb=.5), wrist((-.35, -.7, -.5), (0, .2, -1))), HR] if s_ > 0 else [HL, (dict(curl=(.35, .4, .42, .46), thumb=.5), wrist((.35, -.7, -.5), (0, .2, -1)))], LG, u, (), gaze=(-s_ * 14, -4))
        rays(r, (-7, -12, 12), 700, (1, .62, .30), 3); z = u / 1.65; cam((lerp(-.8, .4, z), lerp(-17, -15.3, z), 11.8), (0, 0, 9.7), 43, 5, (0, 0, 10.2))
def office(r): cave_ = attrm('plas', .95, (2.5, .5, .06), (20, .4, .01), var=.7); v, f = block((40, .8, 22), 3, 24, .1, .05); obj('wl', v + (0, 8, 10), f, cave_, np.where(v[:, 2:3] < -5.6, np.array((.30, .16, .09)), np.where((np.abs(v[:, 2:3] + 5.2) < .4), np.array((.05, .16, .18)), np.array((.58, .47, .31)))), parent=r); land(r, 40, 40, lambda p: .04 * noise3(p, .8, 1), 90, mat('plsf', lambda: rockm('plsf', (.36, .26, .17))), key='flr'); [obj('col', *(lambda a, b: (np.array(a) * (1 + .035 * np.cos(np.arctan2(a[:, 1], a[:, 0]) * 8))[:, None] * (1, 1, 1) + (x, 5.2, 0), b))(*(lambda q: (np.array(q[0], float), q[1]))(lathe([(1.5, 0), (1.5, .5), (1.05, .6), (1.15, 3), (.95, 12), (1.0, 12.2), (1.5, 13.6), (1.6, 14.5), (1.2, 15), (1.5, 15.2), (1.5, 18)], 72))), flatm('colm', (.50, .20, .09), .85), parent=r) for x in (-6.6, 6.6)]; egyptday(r, .9); light('AREA', (-9, -11, 14), (0, 0, 8), 500, (1, .82, .56), 4).parent = r
class U_:   # So you give your share to a scribe.
    d = (35.5, 37.35)
    def set(s, r): office(r)
    def act(s, r, u, t):
        k = ss(.25, .8, u); j = ss(.95, 1.35, u); m = empty(r, (-2.7, 0, 10.3), (0, 0, 52)); robber(m, F('wry', cheeks=.3, lid_up=.75, brow_in=.12), [((-.5, lerp(-2.0, -3.1, k), -3.1), (-1, .2, -.6)), ((1.0, lerp(-2.0, -3.1, k), -3.1), (1, .2, -.6))], [(OPEN, wrist((.15, -.9, .1), (0, 0, 1))), (OPEN, wrist((-.15, -.9, .1), (0, 0, 1)))], LG, u, (.5,), gaze=(4, 4), rot=(2, 0, 0)); goldpile(empty(m, (.25, lerp(-2.7, -3.8, k), -2.95)), 24, .75, 6)
        n = empty(r, (2.9, .3, 10.4), (0, 0, -48)); scribe(n, M(F('neutral', lid_up=.40, brow_out=.05, smile=-.4), F('wry', lid_up=.95, brow_out=.16, open=.05), j), [((-.9, -1.9, lerp(-3.7, -2.9, j)), (-1, .2, -.6)), ((1.1, -1.7, -3.7), (1, .2, -.6))], [(OPEN, wrist((.1, -.9, .0), (0, 0, 1 if j > .5 else -1))) if 0 else (REST, wrist((.2, -.9, .0), (.2, 0, -1))), (GRIP, wrist((-.5, -.7, .1), (-.4, 0, -.8)))], LG, u, (.7,), gaze=(-4, lerp(6, -20, j)), rot=(lerp(-6, 6, j), 0, 0)); v, f = block((.8, .16, 2.3), 4, 10, .03, .01); o = obj('palette', v, f, wm('pal', (.20, .10, .045), .5, (6, 6, .7)), parent=empty(n, (.75, -2.15, -3.5), (60, 0, 20)))
        z = u / 1.85; cam((lerp(-.6, .5, z), lerp(-17, -15.6, z), 11.6), (.1, 0, 9.4), 42, 6, (0, -1, 9.4))
class V_:   # And he lets you go.
    d = (37.35, 38.7)
    def set(s, r): office(r)
    def act(s, r, u, t):
        k = u / 1.35; c = math.sin(u * 8); n = empty(r, (1.7, 0, 10.4), (0, 0, 10)); scribe(n, F('neutral', pout=.6, lid_up=.75, brow_out=.14), [((-1.3, -1.3, -4.0), (-1, .2, -.4)), ((1.2, -1.5, -3.9), (1, .2, -.4))], [(GRIP, wrist((.6, -.6, .1), (.3, .2, -.6))), (GRIP, wrist((-.6, -.6, .1), (-.3, .2, -.6)))], LG, u, (.8,), gaze=(18, 16), rot=(-8, 0, 16)); v, f = ico(1, 5); v = v * (.75, .55, .75) + .05 * noise3(v, 3, 2)[:, None]; obj('sack', v + (0, -1.75, -4.4), f, clothm('sack', (.42, .33, .20), 34, .8), parent=n); goldpile(empty(n, (0, -1.75, -3.95)), 10, .4, 4)
        m = empty(r, (lerp(-1.6, -6.2, k), 3.0, 10.2 + .16 * abs(c)), (6, 0, -68)); robber(m, F('laugh', open=.10, lid_up=.8), [((-1.3, -1.3 - .6 * c, -2.6), (-1, .4, -.5)), ((1.3, -1.3 + .6 * c, -2.6), (1, .4, -.5))], [(REST, wrist((0, -.7, .3), (0, 0, -1)))] * 2, [((-.6, -1.1 * c, -10.1 + .7 * max(0, math.cos(u * 8))), (-.1, -1, 0)), ((.6, 1.1 * c, -10.1 + .7 * max(0, -math.cos(u * 8))), (.1, -1, 0))], gaze=(20, 0), rot=(0, 0, 26)); cam((0, -17.4, 11.6), (-.3, 0, 9.4), 42, 6, (0, .5, 9.8))
class W_:   # So you go right back to robbing.
    d = (38.7, 40.75)
    def set(s, r): cave(r, seed=5); lamplit(r, 1.3, .5)
    def act(s, r, u, t):
        k = strike(u, 1.9); w = ss(1.35, 1.6, u); m = empty(r, (0, 2.6, 10.2), (0, 0, lerp(150, 40, w))); mh = np.array((1.2, -2.2, lerp(-2.7, -1.0, k * (1 - w)))); robber(m, F('wry', lid_up=.8, cheeks=.25, brow_out=.1), [((-.7, -2.6, -2.9), (-1, .2, -.4)), (tuple(mh), (1, .3, -.3))], [(GRIP, wrist((.5, -.8, .1), (.3, 0, -.8))), (GRIP, wrist((-.45, -.75, .30), (-.6, .3, -.3)))], LG, u, (1.75,), gaze=(-10 * w, 0), rot=(4, 0, lerp(0, -34, w))); chisel(empty(m, (-.35, -4.3, -2.75), (-96, 0, 0)), 2.4); mallet(empty(m, tuple(mh + (-.2, -.42, .0)), (lerp(20, -30, k), -20, 0)))
        [chips(r, (1.4, 5.6, 7.6), u, 14, j, (.72 + j) / 1.9 - .06, 4) for j in range(3)]; oillamp(empty(r, (-4.2, 2.0, .2)), t, 1.5, 900); pal(empty(r, (4.4, 4.2, 10.1), (0, 0, -30)), 1, F('wry'), [((-1.1, -2.0, -2.6), (-1, .2, -.5)), DOWN[1]], [(dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((.2, -.9, .1), (0, 0, 1))), HR], LG, u, (.9,)); oillamp(empty(empty(r, (4.4, 4.2, 10.1), (0, 0, -30)), (-1.0, -2.75, -2.25)), t + 2, .9, 300)
        z = u / 2.05; cam((lerp(-1.4, .6, z), lerp(-15.5, -13.5, z), 11.4), (.5, 0, 9.3), 43, 5, (0, 2.4, 10))
class X_:   # Until they catch you again.
    d = (40.75, 42.3)
    def set(s, r): office(r)
    def act(s, r, u, t):
        k = ss(.1, .5, u); m = empty(r, (0, -.6, 10.0 - .6 * k), (5, 0, 0)); robber(m, F('dread', open=.05, lid_up=.8, brow_in=.14, pout=.4), [((-.42, -2.35, -3.6), (-1, .2, -.6)), ((.42, -2.35, -3.6), (1, .2, -.6))], [(FIST, wrist((.12, -.7, .45), (.9, 0, 0))), (FIST, wrist((-.12, -.7, .45), (-.9, 0, 0)))], LG, u, (.8,), gaze=(lerp(-20, 20, ss(.6, 1.1, u)), 6), rot=(4, 0, lerp(-8, 8, ss(.6, 1.1, u)))); rope(m, [((.62 + .02 * (i // 40)) * math.cos(q), -2.15 + .32 * math.sin(q), -3.52 + .10 * (i // 40)) for i, q in enumerate(np.linspace(0, 6.283 * 4, 160))], .07); rope(m, [(.3, -2.4, -3.6), (.5, -2.9, -4.6), (1.2, -3.4, -6.2), (3.2, -3.0, -5.4)], .07)
        [guard(empty(r, (x, 1.4, 10.9), (0, 0, -x * 6)), i, F('neutral', brow_in=-.12, brow_out=.06, squint=.25, smile=-.5, lid_up=.6), [((-1.5, -1.5, -3.2), (-1, .2, -.5)), DOWN[1]] if i else [DOWN[0], ((1.5, -1.5, -3.2), (1, .2, -.5))], [(GRIP, wrist((.1, -.8, .0), (.8, .1, 0))), HR] if i else [HL, (GRIP, wrist((-.1, -.8, .0), (-.8, .1, 0)))], LG, u, (.6,), gaze=(x * 3, -4)) for i, x in enumerate((-3.4, 3.4))]; [beam(empty(r, (x, 1.4, 10.9), (0, 0, -x * 6)), (-s_ * 1.42, -1.95, -10.6), (-s_ * 1.42, -1.95, 1.8), .13, m=wm('mal', (.30, .165, .075), .6, (6, 6, .7)), n=14) for x, s_ in ((-3.4, -1), (3.4, 1))]
        z = u / 1.55; cam((lerp(.7, -.4, z), lerp(-17.6, -15.8, z), 11.7), (0, 0, 9.4), 43, 6, (0, 0, 10))
class Y_:   # The punishment? A sharp wooden stake.
    d = (42.3, 45.0)
    def set(s, r): valley(r); world((.35, .22, .20), .55); light('SUN', (-14, 10, 6), (0, 0, 0), 1.6, (1, .45, .20), .05).parent = r; W = wm('stake', (.27, .155, .075), .7, (6, 6, .5)); q = np.linspace(0, 1, 60); v, f = lathe([(.62, -1)] + [(.62 - .04 * z, z * 12) for z in np.linspace(0, 1, 12)] + [(.40, 13.0), (.20, 14.2), (.04, 15.2), (.001, 15.3)], 40); v = np.array(v, float); obj('stake', v * (1 + .03 * np.sin(np.arctan2(v[:, 1], v[:, 0]) * 9 + v[:, 2] * .3))[:, None] * (1, 1, 0) + v * (0, 0, 1) + (1.9, 1.0, 0), f, W, parent=r); R = np.random.RandomState(1); [obj('sh', *(lambda a, b: (np.array(a) + (1.9 + R.normal(0, 1.3), .2 + R.normal(0, .9), .15), b))(*block((.5, .12, .05), i, 4, .01, .02)), W, parent=r).__setattr__('rotation_euler', (0, 0, 0)) for i in range(26)]
    def act(s, r, u, t):
        k = ss(1.0, 1.5, u); m = empty(r, (-2.3, -.6, 10.2)); robber(m, M(F('dread', open=.04, lid_up=.8), F('dread', open=.14, lid_up=1.15, brow_in=.16), k), [((-.42, -2.25, -3.7), (-1, .2, -.6)), ((.42, -2.25, -3.7), (1, .2, -.6))], [(FIST, wrist((.12, -.7, .45), (.9, 0, 0))), (FIST, wrist((-.12, -.7, .45), (-.9, 0, 0)))], LG, u, (.7, 2.2), gaze=(lerp(4, 26, k), lerp(0, 22, k)), rot=(lerp(4, -10, k), 0, lerp(0, 34, k))); rope(m, [((.62 + .02 * (i // 40)) * math.cos(q), -2.05 + .32 * math.sin(q), -3.62 + .10 * (i // 40)) for i, q in enumerate(np.linspace(0, 6.283 * 4, 160))], .07)
        z = u / 2.7; cam((lerp(-.8, .3, z), lerp(-19.5, -18, z), lerp(9.2, 8.6, z)), (0, 0, lerp(9.6, 10.6, z)), 42, 6, (0, 0, 10))
class Z_:   # Nobody knows how it ended for him.
    d = (45.0, 47.6)
    def set(s, r):
        egyptday(r, .9); fl = lambda p: .35 * noise3(p, .16, 2) + .05 * noise3(p, 1.3, 4); P_ = [(1.1 * math.sin(i * .35) + (.42 if i % 2 else -.42), -9 + i * 1.65, .10 * math.cos(i * .35)) for i in range(26)]
        def fn(p):
            z = fl(p)
            for x, y, a in P_: q = ((p[:, 0] - x) / .30) ** 2 + ((p[:, 1] - y) / .62) ** 2; z = z - .30 * np.exp(-q ** 2) + .07 * np.exp(-((np.sqrt(q) - 1.4) / .25) ** 2)
            return z
        land(r, 44, 60, fn, 620, mat('desert', desertm), key='foot').location = (0, 14, 0) if 0 else (0, 0, 0); desert(empty(r, (0, 80, -.3)), fl, key='des'); hills(r, 80, 24, w=230); heaven(r, (.95, .72, .46), (.30, .40, .60), (.98, .86, .70), -6, 70, cover=.3, e=1.05); rope(r, [(2.0 + .8 * math.sin(i * .16) + .5 * math.sin(i * .07 + 1), -8.6 + i * .055 + .5 * math.sin(i * .11), .10 + float(fl(np.array([[2.0, -7.0 + i * .03, 0]]))[0])) for i in range(80)], .085)
    def act(s, r, u, t): z = u / 2.6; R = np.random.RandomState(3); [puff(r, (((R.rand() * 30 + t * 3) % 30) - 15, R.uniform(0, 24), .5), R.uniform(.7, 1.5), .10, i, t) for i in range(9)]; cam((lerp(1.2, .4, z), lerp(-21, -18.5, z), 8.4), (0, 2, 3.2), 40)
def deskset(r, c=(.16, .10, .06)): lamplit(r, 1.8, .9); world((.30, .26, .22), .55); W = wm('desk', c, .5, (.5, 5, 5)); [obj('dk', *(lambda a, b: (np.array(a) + (0, y, -.5), b))(*block((44, 3.95, .8), i, 20, .05, .02)), W, parent=r) for i, y in enumerate(np.arange(-18, 20, 4.0))]
def half(par, upper=1): papyrus(par, 11, 5.4, 3 + upper, edge=1 if upper else -1, key=1); writing(par, 9.9, 4.7, 5 + upper, 0, 0, 7, -.05)
class AA:   # But we still have his confession.
    d = (47.6, 49.75)
    def set(s, r): deskset(r); g = empty(r, (0, .2, .12), (-90, 0, 0)); half(empty(g, (0, -.12, 2.72)), 1); half(empty(g, (0, -.10, -2.72)), 0)
    def act(s, r, u, t): z = ss(0, 2.1, u); oillamp(empty(r, (4.6, 8.2, .0)), t, 2.2, 900); l = light('AREA', (lerp(-8, 6, z), -2, 11), (0, 0, 0), 520, (1, .84, .60), 2); l.parent = r; cam((lerp(-1.6, .4, z), lerp(-15.5, -13.0, z), lerp(23, 25.5, z)), (lerp(-.5, 0, z), .3, 0), 40)
class AB:   # Half of it was lost, until 1935.
    d = (49.75, 53.2)
    def set(s, r): deskset(r); g = empty(r, (0, .2, .12), (-90, 0, 0)); s.a = empty(g, (0, -.12, 2.72)); half(s.a, 1); half(empty(g, (0, -.10, -2.72)), 0)
    def act(s, r, u, t):
        k = ss(.15, .6, u); s.a.location = (0, -.12 - 1.2 * math.sin(math.pi * min(1, k)), 2.72 + 17 * ss(.45, 1.10, u) ** 1.3); q = ss(.7, 1.1, u)
        if q > .02:   # an empty place where the upper half belongs
            P_ = [(-5.5, 5.6), (5.5, 5.6), (5.5, .35), (-5.5, .35), (-5.5, 5.6)]; pts = np.concatenate([np.linspace(a, b, int(np.hypot(a[0] - b[0], a[1] - b[1]) / .28), endpoint=False) for a, b in zip(P_[:-1], P_[1:])]); D = [np.array([(x, y, .10), (x + dx, y + dy, .10)]) for i, ((x, y), (dx, dy)) in enumerate(zip(pts, np.diff(pts, axis=0, append=pts[:1]))) if i % 2 == 0 and i < len(pts) * q]; lines(r, D, .085, glowm('dash', (1, .72, .25), 1.3), 6, 'dash')
        oillamp(empty(r, (4.6, 8.2, .0)), t, 2.2, 900); z = u / 3.45; cam((lerp(.6, -.6, z), -13.0, 25.5), (0, .5, 0), 40)
class AC:   # It was hidden inside a little wooden statue.
    d = (53.2, 56.4)
    def set(s, r): deskset(r); wall_ = raster if 0 else None; v, f = block((60, .8, 30), 3, 24, .1, .05); obj('wl', v + (0, 13, 14), f, attrm('plas', .95, (2.5, .5, .06), (20, .4, .01), var=.7), np.tile((.16, .085, .050), (len(v), 1)), parent=r)
    def act(s, r, u, t):
        k = ss(1.25, 2.3, u); a = ss(.45, 1.15, u); g = empty(r, (lerp(0, 1.3, a), 1.5, lerp(.55, 3.3, a)), (0, lerp(0, -58, a), lerp(-10, 6, a))); g.scale = (.62,) * 3; statuette(g); c = empty(g, (0, -.35, -.80), (0, 90, 0)); v, f = lathe([(.001, .02), (.62, .02), (.62, -.2)], 40); obj('hole', v, f, mat('dark', darkm), parent=empty(g, (0, -.35, -.83), (180, 0, 0)))
        if k > .01: e = empty(g, (0, -.35, lerp(2.0, -3.0, k)), (0, 90, 0)); scroll(e, 4.2, .50)
        oillamp(empty(r, (-5.2, 5, 0)), t, 1.4, 420); light('AREA', (8, -9, 9), (1, 0, 5), 620, (1, .86, .66), 3).parent = r; z = u / 3.2; cam((lerp(-1.2, .8, z), lerp(-19, -17, z), 9.0), (0, 0, lerp(4.4, 4.2, a)), 42, 6, (0, 1, 4))
class END:   # So. Would you have stopped after the first one?
    d = (56.4, 99)
    def set(s, r): cave(r, seed=3); lamplit(r, 2.0, .6); rays(r, (2, -13, 14), 1000, (1, .84, .62), 3)
    def act(s, r, u, t):
        k = ss(.45, .8, u); k2 = ss(1.5, 1.9, u); m = empty(r, (0, .8, 10.3)); robber(m, M(F('wry', lid_up=.7), F('wry', brow_out=.16, lid_up=.95, cheeks=.2, open=.08 * abs(math.sin(u * 11)) * (u < 2.2)), k), [((-1.25, -2.4, -2.9), (-1, .2, -.6)), ((1.25, -2.4, -2.9 + .5 * k2), (1, .2, -.6))], [(OPEN, wrist((.3, -.9, .1), (0, 0, 1))), (OPEN, wrist((-.3, -.9, .1), (0, 0, 1)))], LG, u, (.3, 2.4), gaze=(0, 0), rot=(3, 0, lerp(-4, 5, k))); goldpile(empty(m, (-.95, -3.15, -2.80)), 22, .6, 2); goldpile(empty(m, (.95, -3.15, -2.80 + .5 * k2)), 22, .6, 7)
        g = lie(r, 2.05, (4.6, 7.0)); g.rotation_euler = (math.radians(-90), 0, math.radians(0)); trough(empty(g, (0, .12, 0))); [pal(empty(r, (x, 5.2, 10.2), (0, 0, -x * 4)), w, 'wry', DOWN, DH, LG, u, (.9,)) for x, w in ((-4.2, 6),)]; oillamp(empty(r, (-3.0, -2.6, 2.2)), t, 1.3, 500); z = u / 2.8; cam((lerp(.6, -.2, z), lerp(-15.4, -13.4, z), 11.5), (0, 0, 9.8), 43, 5, (0, 0, 10.3))
SHOTS = [A, B, C, D, E_, F_, G, H_, I_, J_, K_, L_, M_, N_, O_, P_, Q_, R_, S_, T_, U_, V_, W_, X_, Y_, Z_, AA, AB, AC, END]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
