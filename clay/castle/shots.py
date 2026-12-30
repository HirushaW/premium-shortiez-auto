"""King John outside Rochester Castle, October and November 1215, shot by shot. Sources: The Magna Carta Project (the king's letter of 25 November 1215 to Hubert de Burgh: forty bacon pigs, "of the fattest and least good for eating", to bring fire under the tower; seven weeks of siege; surrender on 30 November; at least one crossbowman hanged); English Heritage, History of Rochester Castle (stones thrown at the keep, the mine under the south-east turret, the round turret built later); World History Encyclopedia, Rochester Castle (95 to 140 men, five large machines day and night); the Barnwell chronicler and Roger of Wendover after Wikipedia (horse flesh, the cross wall, Savaric de Mauleon talks the king out of hanging everybody). Not exact: faces, colours of the coats (kept plain, no invented arms), the shape of the stone throwers (rope-pulled, as was common then)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from keep import *
wrist = lambda f, p=(0, 0, 0): aim(f, p)
POINT = dict(curl=(.05, .72, .78, .82), thumb=.8); FLAT = dict(curl=(.08, .06, .08, .12), thumb=.25, spread=.10); PEN = dict(curl=(.62, .60, .66, .72), thumb=.85)
R1, L1 = DOWN[1], DOWN[0]; HR, HL = DH[1], DH[0]
HIP = [((-1.45, -.95, -4.35), (-1, .3, .0)), ((1.45, -.95, -4.35), (1, .3, .0))]; HH = [(FIST, wrist((.8, -.3, -.4), (.3, .9, 0))), (FIST, wrist((-.8, -.3, -.4), (-.3, .9, 0)))]
def camp(r, seed=1):
    for x, y, w, c in ((-17, 26, 9, (.36, .05, .035)), (19, 30, 10, (.05, .10, .24)), (-27, 40, 10, (.05, .10, .24)), (31, 46, 11, (.36, .05, .035))): tent(empty(r, (x, y, 0), (0, 0, x)), w, 8.5, (.52, .46, .34), c)
def parapet(r, n=3, z=6.6, y=-1.6, seed=3):   # the top of the wall, seen from outside
    w = 22; X, Z = np.meshgrid(np.linspace(-w / 2, w / 2, 260), np.linspace(-14, z, 230), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1); e, i, i2 = courses(p[:, 0], p[:, 2], 1.05, 2.0, seed, .08); v, f = grid(X, (y - .15 * e - .08 * i * e).reshape(X.shape), Z); obj('para', v, f, ragm(), stonecol(e, i, i2, p, RAG, seed), parent=r)
    v, f = block((w, 1.7, .5), 5, 30, .10, .05); obj('sill', v + (0, y + .75, z), f, ragm(), np.tile(np.array(CAEN), (len(v), 1)), parent=r)
    for x in (-5.5, 5.5, -11.5, 11.5): v, f = block((3.6, 1.6, 4.6), int(x * 2), 34, .16, .06); e, i, i2 = courses(v[:, 0], v[:, 2], 1.05, 2.0, seed, .08); obj('merlon', v * (1, 1, 1) + (x, y + .72, z + 2.4), f, ragm(), stonecol(e, i, i2, v + (x, 0, 0), RAG, seed), parent=r)
class A:   # The king is outside your castle.
    d = (0, 2.0)
    def set(s, r): greyday(r); field(r, y=40); keep(empty(r, (3, 74, 0), (0, 0, -28)), 0, .17); camp(r)
    def act(s, r, u, t):
        autumn(r, t); pennon(empty(r, (-6.5, 9, 0)), 15, t=t); pennon(empty(r, (8.0, 14, 0)), 15, (.05, .10, .24), t=t + 1); k = ss(.35, .9, u); king(empty(r, (0, .15 * math.sin(u * 2), 10.4)), M(F('neutral', brow_in=-.03), F('disgust', lid_up=.8), k), HIP, HH, u, (1.25,), rot=(3, 0, lerp(14, 0, k)), gaze=(lerp(10, 0, k), 0)); z = u / 2; cam((lerp(1.6, 0, z), lerp(-15.5, -13.2, z), lerp(9.4, 9.9, z)), (0, 0, lerp(9.9, 9.7, z)), 40, 4, (0, -.5, 10.4))
class B:   # And he wants you dead.
    d = (2.0, 3.35)
    def set(s, r): A.set(s, r)
    def act(s, r, u, t):
        autumn(r, t); pennon(empty(r, (-5.5, 9, 0)), 15, t=t); k = ss(.10, .38, u); king(empty(r, (0, 0, 10.4), (4 * k, 0, 0)), M(F('disgust'), F('neutral', brow_in=-.13, brow_out=.06, lid_up=.78, open=.34 * (u < 1.0), smile=-.5), k), [L1, V3((1.45, -1.6, -3.6), (.62, -3.35, -1.95), k) and (V3((1.45, -1.6, -3.6), (.62, -3.35, -1.95), k), (1, .2, -.5))], [HL, (POINT, wrist((-.10, -1, .06), (0, .1, -1)))], u, rot=(6 * k, 0, 0)); z = u / 1.35; cam((lerp(-.5, -.8, z), lerp(-12.6, -11.4, z), 10.4), (0, 0, 10.1), 42, 4, (0, -1, 10.4))
class C:   # It's 1215.
    d = (3.35, 4.85)
    def set(s, r): greyday(r); field(r, y=50); keep(empty(r, (0, 70, 0), (0, 0, -28)), 0, .15); camp(r); [tent(empty(r, (x, y, 0), (0, 0, y)), 7.5, 7, c2=c) for x, y, c in ((-9, 14, (.05, .10, .24)), (10, 17, (.30, .20, .05)))]
    def act(s, r, u, t):
        autumn(r, t); [pennon(empty(r, (x, y, 0)), 12, c, t=t + x) for x, y, c in ((-3.5, 8, (.36, .03, .03)), (4.5, 11, (.05, .10, .24)), (14, 24, (.36, .03, .03)))]; pennon(sc_(r, (0, 62, 41), 1.4), 13, (.40, .30, .06), t=t); z = u / 1.5; cam((lerp(-5, 3, z), -24, lerp(6, 9, z)), (0, 60, lerp(24, 23, z)), 35)
class D:   # You're one of about a hundred rebel knights,
    d = (4.85, 6.80)
    def set(s, r): greyday(r, 1.05); parapet(r); flag_ = 0
    def act(s, r, u, t):
        autumn(r, t, y=90); k = ss(.0, .4, u); a = [((-1.55, -2.35, -3.95), (-1, .1, -.4)), ((1.55, -2.35, -3.95), (1, .1, -.4))]; h = [(REST, wrist((.25, -.9, -.2), (0, -.1, -1))), (REST, wrist((-.25, -.9, -.2), (0, -.1, -1)))]
        you(empty(r, (0, 1.0, lerp(10.0, 10.9, k))), M('neutral', F('dread', lid_up=.9), ss(.9, 1.3, u)), a, h, None, u, (.7,), gaze=(lerp(-12, 6, ss(.6, .9, u)), -8)); mate(empty(r, (-3.55, 2.4, 10.8), (0, 0, 8)), 0, 'dread', DOWN, DH, None, u, (1.1,), gaze=(4, -10)); mate(empty(r, (3.55, 2.4, 10.8), (0, 0, -8)), 1, F('neutral', brow_in=.05), DOWN, DH, None, u, (.5,), gaze=(-4, -10))
        for x, y in ((-7.2, 3.4), (7.4, 3.4)): mate(empty(r, (x, y, 10.9), (0, 0, -x)), 2 if x < 0 else 3, 'neutral', DOWN, DH, None, u, (.9,), gaze=(0, -10))
        z = u / 1.95; cam((lerp(-.9, .9, z), lerp(-14.5, -13.6, z), 11.0), (0, 0, 9.8), 38, 5, (0, .3, 11))
class E:   # inside Rochester Castle.
    d = (6.80, 8.95)
    def set(s, r): greyday(r); field(r, y=50, mud=.35); keep(empty(r, (0, 58, 0), (0, 0, -30)), 0, .13); X = 1
    def act(s, r, u, t): autumn(r, t); pennon(sc_(r, (0, 52, 41), 1.4), 13, (.40, .30, .06), t=t); z = u / 2.15; cam((lerp(-9, 5, z), lerp(-14, -11, z), 3.6), (0, 58, lerp(26, 27, z)), 34)
class F_:   # And the king is John.
    d = (8.95, 10.45)
    def set(s, r):
        halldark(r, 1.15); X, Z = np.meshgrid(np.linspace(-14, 14, 300), np.linspace(0, 20, 60), indexing='ij'); q = np.floor((X.ravel() + 14) / 2.33) % 2; v, f = grid(X, 7 + .25 * np.sin(X * 2.7) + .10 * np.sin(X * 6 + Z * .3), Z); obj('tentw', v, f, attrm('tentm', .9, (2, .4, .05), (60, .3, .006), var=.8), np.where(q[:, None] > 0, np.array((.36, .30, .20)), np.array((.25, .035, .026))), parent=r); field(r, y=20, key='f2', blades=0, mud=1.2)
    def act(s, r, u, t):
        k = ss(.15, .6, u); w = V3((1.7, -1.4, -3.4), (1.62, -1.05, .28), k); king(empty(r, (0, 0, 10.4)), M('neutral', F('wry', lid_up=.72, brow_out=.05), k), [HIP[0], (w, (1, .3, -.3))], [HH[0], (dict(curl=(.30, .34, .4, .45), thumb=.5), wrist((-.42, .1, .9), (-.9, .1, -.2)))], u, (1.1,), rot=(-4 * k, 0, lerp(-8, 2, k))); z = u / 1.5; cam((lerp(-1.2, -.4, z), lerp(-13, -11.8, z), 10.2), (0, 0, 9.9), 42, 4, (0, -.7, 10.4))
class G:   # Five giant machines throw rocks
    d = (10.45, 12.95)
    def set(s, r): greyday(r); field(r, y=50, mud=.8); keep(empty(r, (3, 78, 0), (0, 0, -28)), 0, .17)
    def act(s, r, u, t):
        autumn(r, t); T0 = (.72, 1.02, 1.30, 1.55, 1.8)
        for i, (x, y) in enumerate(((-2.5, 3), (-14, 15), (9.5, 14), (-24, 27), (20, 27))):
            k = ss(T0[i] - .02, T0[i] + .30, u); a = 128 * k ** 1.6; e = empty(r, (x, y, 0), (0, 0, -6 * np.sign(x - 3))); thrower(e, a, 1, k < .9); q = u - T0[i] - .24
            if q > 0: boulder(e, (0, -2 + 36 * q, 17 + 21 * q - 9 * q * q), .85, i)
        a = 128 * ss(T0[0] - .02, T0[0] + .30, u) ** 1.6
        for i, x in enumerate((-2.9, .7)):   # two of the men on the ropes
            p = min(1, a / 100); common(empty(r, (x - 2.0, 11.6 + .5 * p, 10.2 - 1.6 * p), (-14 * p, 0, 180)), 'effort', [((-.35, -1.9, lerp(.9, -2.2, p)), (-1, 0, -.4)), ((.35, -1.7, lerp(1.4, -1.6, p)), (1, 0, -.4))], [(GRIP, wrist((.1, -.3, 1), (0, 1, 0))), (GRIP, wrist((-.1, -.3, 1), (0, 1, 0)))], LG if p < .02 else [((-.75, .3, -8.6 - .0), (-.1, -1, 0)), ((.75, .3, -8.6), (.1, -1, 0))], u, i=i)
        z = u / 2.5; cam((lerp(-9, -6, z), lerp(-25, -23, z), lerp(8, 9, z)), (0, 24, lerp(11, 15, z)), 34)
class H_:   # at you. Day and night.
    d = (12.95, 14.45)
    def set(s, r): moonlit(r, 1.5); nightsky(r, (-15, 50, 2.6), z1=80); parapet(r); light('AREA', (6, -12, 10), (0, 0, 9), 500, (1, .62, .32), 3).parent = r
    def act(s, r, u, t):
        h = .50; k = ss(h - .10, h + .05, u); dn = 2.4 * k * (1 - .35 * ss(1.0, 1.4, u)); sk = .22 * math.exp(-max(0, u - h) * 5) * (u > h) * math.sin(u * 60); c = lambda s_: ((s_ * lerp(1.5, .95, k), lerp(-2.2, -1.0, k), lerp(-3.4, .25, k)), (s_, .1, -.2)); hs = [(FLAT, wrist((.55, -.3, .75), (.3, .3, -1))), (FLAT, wrist((-.55, -.3, .75), (-.3, .3, -1)))]
        you(empty(r, (0, 1.0, 10.9 - dn)), M(F('dread', lid_up=1.1), F('effort', open=.3), k), [c(-1), c(1)], hs, None, u, rot=(14 * k, 0, 0), gaze=(0, 12 * (1 - k))); mate(empty(r, (-3.7, 2.4, 10.8 - dn)), 0, M('dread', 'effort', k), [c(-1), c(1)], hs, None, u, rot=(12 * k, 0, 6)); mate(empty(r, (3.7, 2.4, 10.8 - dn)), 1, M('dread', 'effort', k), [c(-1), c(1)], hs, None, u, rot=(12 * k, 0, -6))
        q = min(1, u / h); boulder(r, V3((13, -30, 24), (5.2, -2.6, 9.0), q) if u < h else (5.4 + 2.5 * (u - h), -3.0 - 4 * (u - h), 9 + 1 * (u - h) - 16 * (u - h) ** 2), .95)
        if u >= h: v = u - h; dust(r, (5.2, -3.0, 8.4), 12, 1.9, min(1, v / 1.1), 2, (.40, .38, .38)); R = np.random.RandomState(3); [boulder(r, (5.2 + R.normal(0, 3.4) * v, -2.8 - 5 * R.rand() * v, 9 + R.uniform(-1, 7) * v - 16 * v * v), R.uniform(.12, .34), i) for i in range(16)]
        cam((sk, -14.4, 10.6 + sk), (0, 0, 9.6), 38)
class I_:   # Then the bread runs out.
    d = (14.45, 15.90)
    def set(s, r): hallk(r); halldark(r); v, f = block((12, 6, .6), 4, 40, .1, .04); obj('top', v + (0, -1.8, 5.3), f, wm('tb', (.24, .145, .075), .75, (.6, 6, 6)), parent=r); [beam(r, (x, y, 0), (x, y, 5.1), .6, m=wm('tb', (.24, .145, .075), .75, (.6, 6, 6))) for x in (-5, 5) for y in (-4, .2)]
    def act(s, r, u, t):
        baskt(empty(r, (0, -2.4, 5.62)), 2.1, 1.5); k = ss(.20, .55, u); q = ss(.65, 1.1, u); at = V3((.0, -2.6, 6.6), (.5, -2.0, 8.7), k); crust(empty(r, at, (0, 20, 30 * k)), 2, .42); [crust(empty(r, (x, y, 5.68)), i, .09) for i, (x, y) in enumerate(((-2.6, -3.5), (2.8, -3.2), (3.3, -2.0), (-3.3, -1.7), (2.3, -4.1)))]
        you(empty(r, (0, .9, 10.4)), M(F('neutral', brow_in=.04), F('shame', brow_in=.09), q), [((-1.75, -2.3, -4.35), (-1, .1, -.4)), (tuple(np.array(at) - (0, .9, 10.4) + (.25, .38, -.30)), (1, .2, -.5))], [(REST, wrist((.3, -.9, -.1), (0, -.1, -1))), (dict(curl=(.5, .5, .55, .6), thumb=.75), wrist((-.55, -.75, .30), (-.5, .2, .8)))], None, u, (1.1,), gaze=(2, -22), rot=(11, 0, 0)); z = u / 1.45; cam((lerp(1.6, .9, z), lerp(-13.5, -12.4, z), 12.2), (0, -.6, 8.6), 40, 5, (0, -.5, 9.6))
def stall(r):
    hallk(r, 9.5); halldark(r, 1.05); light('AREA', (1, -12, 9), (0, 4, 7), 900, (1, .86, .68), 5).parent = r; W = wm('st', (.23, .14, .072), .8, (6, 6, .7)); [beam(r, (x, 1.2, 0), (x, 1.2, 12.6), .7, m=W) for x in (-5.9, 5.9)]; straws(r, -9, 9, -6, 8, .12, 1500)
from viking import straws
class J_:   # So you eat the horses.
    d = (15.90, 17.10)
    def set(s, r): stall(r); W = wm('st', (.23, .14, .072), .8, (6, 6, .7)); [beam(r, (-6.2, 1.0, z), (6.2, 1.0, z), .40, .75, W, int(z)) for z in (2.2, 4.0, 5.8)]
    def act(s, r, u, t):
        e = sc_(r, (0, 6.5, .2), 1.0, (0, 0, -8 + 5 * ss(.2, .8, u))); horse(e, t, 0, 0); z = u / 1.2; cam((lerp(2.2, 1.2, z), lerp(-13, -11.6, z), 9.8), (0, 0, 8.3), 42, 5, (0, -.5, 9))
class K_:   # Even your own.
    d = (17.10, 18.45)
    def set(s, r): stall(r)
    def act(s, r, u, t):
        horse(empty(r, (3.6, 3.9, .2), (0, 0, -52)), t); k = ss(.0, .45, u); q = ss(.5, .9, u); you(empty(r, (-2.9, -.8, 10.4), (0, 0, 58)), M('neutral', F('shame', brow_in=.13, lid_up=.55), q), [((-1.3, -1.8, -3.6), (-1, .2, -.6)), (V3((1.2, -2.0, -3.2), (.95, -2.15, -1.95), k), (1, .1, -.7))], [HL, (FLAT, wrist((-.15, -.75, .65), (0, .8, .6) if 0 else (-.75, -.35, -.35)))], LG, u, (.75,), gaze=(6, -4), rot=(3 + 8 * q, 0, 6)); z = u / 1.35; cam((lerp(-1.6, -.9, z), lerp(-18.2, -16.9, z), 10.4), (-.8, 0, 8.9), 42, 5, (-1, -1, 10))
class L_:   # And then, you hear it.
    d = (18.45, 19.70)
    def set(s, r): hallk(r); halldark(r, .75); v, f = block((12, 6, .6), 4, 40, .1, .04); obj('top', v + (0, -1.8, 5.3), f, wm('tb', (.24, .145, .075), .75, (.6, 6, 6)), parent=r)
    def act(s, r, u, t):
        k = ss(.35, .55, u); bowl(empty(r, (0, -3.1, 5.6)), 1.35, (.030, .040, .042), k * 1.0, t); candle(empty(r, (3.3, -2.0, 5.6)), t, 1, 420); you(empty(r, (0, .9, 9.9)), M(F('tired'), F('dread', lid_up=1.15, brow_in=.10), k), [((-1.8, -2.3, -3.9), (-1, .1, -.4)), ((1.8, -2.3, -3.9), (1, .1, -.4))], [(FLAT, wrist((.35, -.9, -.05), (0, -.1, -1))), (FLAT, wrist((-.35, -.9, -.05), (0, -.1, -1)))], None, u, (.2,), gaze=(0, -26), rot=(17, 0, 0)); z = u / 1.25; cam((0, lerp(-12.6, -11.0, z), lerp(13.2, 12.6, z)), (0, -1.0, lerp(8.3, 8.0, z)), 40, 5, (0, -1.4, 8.6))
def minelight(r, k=1, sky_=1): world((.42, .47, .56), .5 * sky_); bpy.context.scene.view_settings.exposure = .8; light('AREA', (-10, -18, 16), (0, 0, 4), 2600 * sky_, (1, .90, .76), 8).parent = r; light('AREA', (0, -13, -4), (0, 3, -9), 650 * k, (1, .74, .50), 6).parent = r
def lamp_(r, t, at=(-8.3, 3.2, -4.6), e=700): q = empty(r, at, (0, 0, 0)); lantern(q, 1.3, e, flick(t))
def digger(r, at, a, u, i=0, sw=2.2, ph=0):
    k = (u * sw + ph) % 1; b = ss(0, .55, k) - ss(.60, .74, k); hz = (lerp(.25, -.1, b), lerp(-2.9, -1.2, b), lerp(-3.7, -.3, b)); m = empty(r, at, (lerp(16, -4, b), 0, a)); L_ = [((-.95, .3, -10.0), (-.2, -1, 0)), ((.95, -.9, -9.9), (.2, -1, 0))]
    e = empty(m, hz, (lerp(108, 10, b), 0, 0)); pick(e, 5.6); ax = Vector((0, 0, 1)); ax.rotate(Matrix.Rotation(math.radians(lerp(108, 10, b)), 3, 'X')); p0 = np.array(hz) - np.array(ax) * 1.9; p1 = np.array(hz) + np.array(ax) * .4; common(m, F('effort', open=.2), [(tuple(p0 + (-.12, .15, 0)), (-1, .2, -.5)), (tuple(p1 + (.12, .15, 0)), (1, .2, -.5))], [(GRIP, wrist((.6, -.6, .3), (.3, .4, -.8))), (GRIP, wrist((-.6, -.6, .3), (-.3, .4, -.8)))], L_, u, i=i, rot=(6, 0, 0)); return b, k
class M_:   # Digging. Right under your feet.
    d = (19.70, 21.80)
    def set(s, r): section(r, 0); minelight(r); v, f = block((40, 6, 1.0), 3, 40, .1, .05); e, i, i2 = courses(v[:, 0], v[:, 1], 2.2, 3.0, 4, .1); obj('slab', v + (0, 3.2, .35), f, ragm(), stonecol(e, i, i2, v, (.30, .26, .20), 4), parent=r); wall(empty(r, (0, 6.2, .8)), 40, 22, 2, 14, (.40, .345, .265), mortar=(.17, .145, .11)); [bpy.data.objects.remove(o) for o in list(r.children) if o.name.startswith('blades')]; props(r)
    def act(s, r, u, t):
        lamp_(r, t); k = ss(.55, .85, u); you(empty(r, (0, 2.4, 11.1), (0, 0, 0)), M(F('neutral', brow_in=.06), F('dread', lid_up=1.15, open=.15), k), [((-1.75, -.9, -4.0), (-.8, .4, -.2)), ((1.75, -.9, -4.0), (.8, .4, -.2))], [(OPEN, wrist((-.35, -.5, -.6), (0, 0, -1))), (OPEN, wrist((.35, -.5, -.6), (0, 0, -1)))], LG, u, (.3,), gaze=(0, -26 * k), rot=(20 * k, 0, 0)); digger(r, (4.0, 3.6, -4.5), 74, u, 0); digger(r, (-4.0, 4.6, -4.6), -74, u, 1, 2.0, .45); z = u / 2.1; cam((lerp(-1.5, .5, z), lerp(-38, -36, z), 3.3), (0, 0, lerp(.8, .3, z)), 38)
class N_:   # The king's men are under your tower.
    d = (21.80, 24.10)
    def set(s, r): section(r); minelight(r, 1.3, .7); basewall(r); props(r)
    def act(s, r, u, t):
        lamp_(r, t, (-6.6, 3.4, -5.6), 600); b, k = digger(r, (2.2, 3.4, -4.5), 66, u, 0, 1.45); digger(r, (-3.0, 5.0, -4.6), -66, u, 1, 1.3, .5); R = np.random.RandomState(int(u * 1.45)); w = max(0, k - .72) / .69
        if w > 0: [boulder(r, (6.6 + R.normal(0, 1.2) * w - 2 * w, 2.6 + R.normal(0, 1) * w, -8.3 + R.uniform(1, 6) * w - 18 * w * w), R.uniform(.10, .26), i) for i in range(12)]
        rubble(empty(r, (7.0, 3.4, -15.0)), 60, 2.6, 2.4, 3, (.3, .9)); z = u / 2.3; cam((lerp(-1.6, 1.2, z), lerp(-24, -21.5, z), -6.6), (.5, 0, -7.0), 40)
class O_:   # Wooden posts are all that holds it up.
    d = (24.10, 26.45)
    def set(s, r): section(r); minelight(r, 1.2, 1.0); e = empty(r, (0, 16, -1.4), (0, 0, -30)); keep(e, 0, .17); basewall(r, 24, 1.2, 1, -12); props(r)
    def act(s, r, u, t):
        autumn(r, t); lamp_(r, t); q = max(0, u - .5); R = np.random.RandomState(2); [boulder(r, (R.uniform(-8, 8), 1.4, -2.9 - 14 * max(0, (q - R.rand() * 1.4)) ** 2), .10, i) for i in range(12)]; z = ss(0, 2.2, u); cam((lerp(0, 3, z), lerp(-30, -78, z), lerp(-6, 16, z)), (lerp(0, .6, z), 0, lerp(-7.6, 14, z)), 38)
def letter(par, w=7.2, h=5.4):
    v, f = grid(*(lambda X, Z: (X, .22 * (np.abs(X) / (w / 2)) ** 8, Z))(*np.meshgrid(np.linspace(-w / 2, w / 2, 90), np.linspace(-h / 2, h / 2, 60), indexing='ij'))); p = v.copy(); v[:, 0] += .05 * noise3(p * (0, 1, 1), 1.3, 2) * (np.abs(p[:, 0]) > w * .47); v[:, 2] += .05 * noise3(p * (1, 1, 0), 1.1, 4) * (np.abs(p[:, 2]) > h * .47); obj('parch', np.concatenate([v, v + (0, .03, 0)]), np.concatenate([f, f[:, ::-1] + len(v)]), attrm('parchm', .8, (3, .25, .02), (40, .2, .004), var=.84), np.tile((.66, .54, .36), (2 * len(v), 1)), parent=par)
FNT = None
def script(par, s, x, z, size, col=(.040, .022, .012)):
    global FNT; FNT = FNT if FNT and FNT.name in bpy.data.fonts else bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts', 'Almendra-Regular.ttf')); c = bpy.data.curves.new('tx', 'FONT'); c.body = s; c.font = FNT; c.size = size; c.extrude = .002; c.materials.append(flatm('ink%s' % (col,), col)); o = bpy.data.objects.new('tx', c); bpy.context.collection.objects.link(o); o.parent = par; o.location = (x, -.022, z); o.rotation_euler = (math.pi / 2, 0, 0); return o
class P_:   # And now, the king sends for forty pigs.
    d = (26.45, 29.00)
    def set(s, r): F_.set(s, r); v, f = block((13, 7, .6), 4, 40, .1, .04); obj('top', v + (0, -2.6, 5.4), f, wm('tb', (.24, .145, .075), .75, (.6, 6, 6)), parent=r)
    def act(s, r, u, t):
        e = sc_(r, (0, -3.3, 7.55), .80, (-52, 0, 0)); letter(e); L_ = ('Mittatis nobis de nocte', 'et die quadraginta bacones', 'de pinguioribus', 'ad ignem sub turri'); n = lerp(20, 90, ss(.0, 2.1, u)); c = 0
        for i, q in enumerate(L_): k = q[:int(max(0, min(len(q), n - c)))]; c += len(q); k and script(e, k, -3.2, 1.75 - i * .84, .62, (.36, .03, .02) if 0 else (.045, .024, .012))
        v, f = lathe([(.001, -.10), (.62, -.08), (.68, 0), (.62, .09), (.45, .06), (.001, .07)], 40); obj('seal', v + .02 * noise3(v, 3, 1)[:, None], f, flatm('wax', (.30, .012, .012), .35), parent=empty(e, (2.75, -.10, -1.75), (90, 0, 0)))
        k = ss(.9, 1.4, u); king(empty(r, (0, 1.7, 10.4)), M(F('neutral', brow_in=-.05), F('wry', brow_out=.06, lid_up=.75), k), [((-1.9, -2.7, -4.35), (-1, .1, -.4)), (V3((1.9, -2.7, -4.35), (1.5, -2.6, -1.9), k), (1, .1, -.5))], [(REST, wrist((.3, -.9, -.1), (0, -.1, -1))), (dict(curl=(.05, .72, .78, .82), thumb=.8), wrist((-.15, -.35, .9), (-.6, -.6, 0)))], u, (.7, 1.9), gaze=(0, lerp(-20, 0, k)), rot=(lerp(12, 0, k), 0, 0)); z = u / 2.55; cam((lerp(-.8, .5, z), lerp(-14.6, -13.4, z), 13.6), (0, -1, 8.4), 40, 6, (0, 0, 9.5))
HERD = [(R_[0], R_[1], R_[2]) for R_ in [(x + .5 * ((y // 3.4) % 2) * 3.6, y, (x * 7 + y * 13) % 30 - 15) for y in (0, 5.6, 11.2, 16.8, 22.4) for x in (-10.8, -7.2, -3.6, 0, 3.6, 7.2, 10.8)]]
class Q_:   # The fattest ones.
    d = (29.00, 30.15)
    def set(s, r): greyday(r); field(r, y=30, mud=.9)
    def act(s, r, u, t):
        autumn(r, t)
        for i, (x, y, a) in enumerate(HERD): x += .5 * math.sin(i * 5.1); pig(empty(r, (x, y + 1.0 - 1.5 * u, .06 * abs(math.sin(t * 7 + i))), (0, 0, a)), t + i, (t * 6 + i * 1.3) % 6.283, 0, spots=(0, 0, 3, 0, 5)[i % 5], hair_=1. if y < 3 else .35 if y < 9 else .12)
        z = u / 1.15; cam((lerp(-2, 1, z), -14, lerp(8.6, 7.6, z)), (0, 4, 2.6), 36)
class R_:   # And they're not for dinner.
    d = (30.15, 31.72)
    def set(s, r): greyday(r); field(r, y=30, mud=.9)
    def act(s, r, u, t):
        autumn(r, t); [pig(empty(r, (x, y, 0), (0, 0, a)), t + x, 0, 0, spots=sp) for x, y, a, sp in ((-5.2, 6.6, 24, 3), (5.4, 7.4, -20, 0), (0.6, 12, 5, 5))]; k = ss(.70, .95, u); pig(empty(r, (0, 0, 0), (0, 0, lerp(-24, 3, ss(.05, .5, u)))), t, 0, -3 * k, open_=.9 * k); z = u / 1.57; cam((0, lerp(-13.5, -11.4, z), 5.0), (0, -3, 3.0), 44, 5, (0, -4.5, 3.2))
def inferno(r, t, k, s=1): [flames(sc_(r, (x, y, -14.9), s * q * lerp(.35, 1, k)), t + i, 1, 1300 * k) for i, (x, y, q) in enumerate(((-5.4, 2.4, 2.1), (-1.0, 3.4, 2.6), (3.4, 2.2, 2.2), (6.9, 4.0, 2.0), (-8.0, 4.4, 1.7)))]; MATS['softfl'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .62
def fat(r, k=0):
    for i, (x, y) in enumerate(((-5.4, 1.2), (-.6, 1.6), (5.2, 1.0))): cask(empty(r, (x, y, -15.0)), .95, 2.2); b, bf = ico(1, 4); b = b * (.92, .92, .38) * (1 + .12 * noise3(b, 1.7, i))[:, None]; obj('fat', b + (x, y, -12.75), bf, mat('lard', lambda: (lambda m: (m.bump(m.noise(3, 4), .4, .05), m.m)[1])(Mat('lard', (.78, .66, .46), rough=.28, sss=.35))), parent=r)
class S_:   # He burns the fat, under your tower.
    d = (31.72, 34.10)
    def set(s, r): section(r); minelight(r, .35, .45); basewall(r); props(r); fat(r)
    def act(s, r, u, t):
        k = ss(.25, 1.5, u); inferno(r, t, max(.02, k)); [puff(r, (R0[0], 2 + R0[1], -11 + 6 * ((R0[2] + u * .5) % 1)), 1.6, .8 * k, i) for i, R0 in enumerate(np.random.RandomState(3).rand(10, 3) * (14, 4, 1) - (7, 0, 0))]
        if u < .9: tortch(empty(r, V3((9.0, .2, -6.5), (5.6, .4, -11.6), ss(0, .5, u)), (0, 60, 0)), t, 500)
        z = u / 2.38; cam((lerp(1.5, -.8, z), lerp(-21, -26, z), lerp(-7.6, -5.4, z)), (0, 0, lerp(-8.4, -6.0, z)), 40)
class T_:   # The posts give way.
    d = (34.10, 35.45)
    def set(s, r): section(r); minelight(r, .3, .35); basewall(r)
    def act(s, r, u, t):
        k = ss(.30, .95, u); W = mat('char', lambda: charm_(1)); inferno(r, t, .9, .85)
        for i, (x, y) in enumerate(PROPS):
            q = (.5 + .5 * math.sin(i * 2.7)) * 2.6 * k * (1 if i % 2 else -1); zt = -2.7 - 2.6 * k ** 2; mid = (x + q, y - .4 * k, (-15 + zt) / 2 - .4 * k); beam(r, (x, y, -15), mid, 1.0, 1.0, W, i); beam(r, mid, (x + .3 * q, y, zt), 1.0, 1.0, W, i + 20)
        for y in (1.5, 6.1): beam(r, (-9.6, y, -2.2 - 2.0 * k ** 2), (9.9, y, -2.2 - 3.4 * k ** 2), 1.1, 1.0, W, 9 + int(y))
        R = np.random.RandomState(6)
        for i in range(26): a = max(0, u - .35 - .7 * R.rand()); debris(r, (R.uniform(-8.5, 8.5), R.uniform(.6, 3), -2.6 - 17 * a * a), R.uniform(.3, 1.25), i) if a > 0 else (R.uniform(0, 1, 3))
        sk = .16 * k * math.sin(u * 55); cam((-.8 + sk, lerp(-19, -17.5, u / 1.35), -7.2 + sk), (0, 0, -7.8), 40)
class U_:   # And the whole corner comes down.
    d = (35.45, 37.55)
    def set(s, r): greyday(r, 1.1); field(r, y=50, mud=.5); s.e = empty(r, (2, 60, 0), (0, 0, -38)); keep(s.e, 1, .15)
    def act(s, r, u, t):
        autumn(r, t); e = empty(r, (2, 60, 0), (0, 0, -38)); k = max(0, u - .22); pass
        for j in range(3):   # it breaks into three, the foot goes first
            kj = max(0, k - .13 * j); z0 = 17.3 * j - 15 * kj * kj - .8
            if z0 > -18: m = empty(e, (12.4 + 2.2 * j * k * k, -12.4 - 2.2 * j * k * k, z0), ((9 + 9 * j) * ss(0, 1.3, k), (7 + 8 * j) * ss(0, 1.3, k), 0)); tower(m, 7.6, 7.6, 17.4, 4 + j, {q: [(0, (12, 7, 12)[j], (.5, .5, 1.0)[j], 1.8)] for q in (0, 1, 3)}, (), .17, key='fall%d' % j, crn=int(j == 2), batter=.9 * (j == 0))
        def chunks():
            R = np.random.RandomState(9); out = []
            for i in range(150): p = np.array((R.uniform(3, 16), R.uniform(-16, -3), R.uniform(4, 44))); out.append((p, R.normal(0, 1, 3) * (4.5, 4.5, 2) + (3, -3, 0), R.uniform(.5, 1.9), R.rand() * .5, i)) if p[0] - p[1] > 16 else 0
            return out
        for p, v, q, t0, i in geo('chk', chunks):
            w = max(0, k - t0); z_ = p[2] - 15 * w * w; 
            if z_ > .5: b, bf = geo(('cb', i % 12), lambda: block((1.4, 1, .8), i, 7, .12, .06)); o = obj('chunk', b * q, bf, ragm(), np.tile(np.array(CAEN if i % 4 == 0 else RAG) * (.8 + .3 * (i % 3) / 2), (len(b), 1)), parent=e); o.location = tuple(p + v * w * (1, 1, 0) + (0, 0, z_ - p[2])); o.rotation_euler = (v[0] * w * .5, v[1] * w * .5, 0)
        d = np.clip((k - .15) / 1.7, 0, 1); d > 0 and (dust(e, (14, -16, 1), 70, 3.4, .25 + .6 * d, 4, w=8 + 5 * d), dust(e, (13, -14, 12), 34, 2.8, .2 + .75 * d, 7, w=5 + 3 * d)); sk = .5 * math.exp(-abs(k - 1.2) * 3) * math.sin(u * 50); cam((-5 + sk, -24, 7 + sk), (2.5, 60, 24), 35)
def arch(r, x, y=3.0, w=6.4, h=9.4, seed=0):   # one round arch of the wall inside, with a zigzag edge
    n = 15
    for i in range(n): a = math.pi * (i + .5) / n; v, f = block((1.5, 1.8, w * .5 * math.pi / n * 1.32), i, 12, .08, .04); o = obj('vous', v, f, ragm(), np.tile(np.array(CAEN) * (.88 + .22 * ((i * 7) % 5) / 4), (len(v), 1)), parent=r); o.location = (x + (w / 2 + .72) * math.cos(a), y, h + (w / 2 + .72) * math.sin(a)); o.rotation_euler = (0, -a, 0)
    for s in (-1, 1):
        for k in range(int(h / 1.15)): v, f = block((1.5, 1.8, 1.10), k + seed, 12, .08, .04); obj('jamb', v + (x + s * (w / 2 + .72), y, (k + .5) * h / int(h / 1.15)), f, ragm(), np.tile(np.array(CAEN) * (.86 + .22 * ((k * 5) % 7) / 6), (len(v), 1)), parent=r)
class V_:   # And still you fight on, behind a wall inside.
    d = (37.55, 40.45)
    def set(s, r):
        flagfloor(r, -16, 26, 34); halldark(r, 1.0); arch(r, 0, 3.0); X, Z = np.meshgrid(np.linspace(-15, 15, 280), np.linspace(0, 22, 210), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1); e, i, i2 = courses(p[:, 0], p[:, 2], 1.15, 2.1, 7, .08); v, f = grid(X, (3.2 - .16 * e - .08 * i * e).reshape(X.shape), Z); ins = (np.abs(p[:, 0]) < 3.9) & (p[:, 2] < 9.4) | (np.hypot(p[:, 0], p[:, 2] - 9.4) < 3.9); f = f[~ins[f].any(1)]; obj('cwall', v, f, ragm(), stonecol(e, i, i2, p, RAG, 7), parent=r); rubble(empty(r, (0, 14, 0)), 160, 9, 4.0, 5); light('AREA', (3, 26, 22), (0, 8, 4), 5200, (.80, .88, 1), 8).parent = r; X, Z = np.meshgrid(np.linspace(-20, 20, 4), np.linspace(-2, 34, 4), indexing='ij'); v, f = grid(X, 0 * X + 34, Z); obj('light_', v, f, glowm('skyd', (.62, .70, .80), 1.3), parent=r)
    def act(s, r, u, t):
        k = ss(.1, .6, u); q = ss(1.35, 1.75, u); a = [((-.35, -2.35, -3.1 + .3 * q), (-1, .1, -.5)), ((.10, -2.35, -2.35 + .3 * q), (1, .1, -.5))]; h = [(GRIP, wrist((.7, -.6, .2), (.3, .5, -.8))), (GRIP, wrist((-.7, -.6, .2), (-.3, .5, -.8)))]
        m = empty(r, (lerp(-1.6, 0, k), lerp(4.5, -.5, k), 10.4), (0, 0, lerp(-10, 0, k))); you(m, M(F('effort', open=.1), F('neutral', brow_in=-.10, lid_up=.85, smile=-.2), q), a, h, LG, u, (1.0, 2.4), gaze=(0, 0)); sword(empty(m, (-.1, -2.62, -2.7 + .3 * q), (6, 47, 0)), 6.4)
        mate(empty(r, (-5.0, .4, 10.4), (0, 0, 20)), 0, F('neutral', brow_in=-.06), HIP, HH, LG, u, (1.6,)); mate(empty(r, (5.0, .4, 10.4), (0, 0, -20)), 1, F('tired'), HIP, HH, LG, u, (.7,)); dust(r, (0, 12, 2), 10, 4, .35 + .12 * u, 3); z = u / 2.9; cam((lerp(-1.2, 1.0, z), lerp(-17.5, -15.2, z), 10.6), (0, 0, 8.7), 38, 6, (0, -.5, 10))
class W_:   # Seven weeks.
    d = (40.45, 41.90)
    def set(s, r): wall(empty(r, (0, 1, 0)), 22, 22, 6, 9, (.40, .345, .265), mortar=(.17, .145, .11)); halldark(r, .9)
    def act(s, r, u, t):   # seven rows of seven scratches
        n = int(lerp(38, 49, ss(.05, .95, u))); M2 = flatm('scr', (.72, .66, .54), .95); R = np.random.RandomState(1); J = R.normal(0, .05, (49, 4))
        for i in range(n): x, z = -2.9 + (i % 7) * .92, 12.9 - (i // 7) * 1.0; v, f = tubes(np.array([[(x + J[i, 0], .53, z + .36 + J[i, 1]), (x + .5 * J[i, 0] - .02, .52, z), (x - .05, .53, z - .36)]]), np.array([[.03, .07, .03]]), 6); obj('scr', v, f, M2, parent=r)
        i = max(0, n - 1); x, z = -2.9 + (i % 7) * .92, 12.9 - (i // 7) * 1.0; m = empty(r, (x + .3, -.35, z - .9 + .25 * math.sin(u * 22)), (0, 0, 0)); v, f, c = P.hand(side=1, skin=P.SKIN, **GRIP, dirt=.5, lines=0); e = empty(m); e.rotation_euler = wrist((-.25, .75, .6), (-.8, -.2, 0)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=e); cloth_ = np.array([(.0, -.1, -.1), (.8, -1.2, -1.6), (1.9, -2.6, -3.8)]); v, f = tubes(cloth_[None], np.array([[.27, .48, .62]]), 24); obj('sleeve', v, f, mat('mail', mailm), np.tile(MAIL, (len(v), 1)), parent=m); beam(m, (-.35, .75, 1.15), (.12, -.35, -.10), .12, .06, mat('iron', iron_mat), n=5); z_ = u / 1.45; cam((lerp(-1.0, .6, z_), -13.4, 10.4), (0, 0, 10.0), 40)
class X_:   # In the end, it's hunger that beats you.
    d = (41.90, 44.10)
    def set(s, r): hallk(r, 3.4); halldark(r, .85)
    def act(s, r, u, t):
        k = ss(.5, 1.0, u); m = empty(r, (0, 1.6, 5.6), (-6, 0, 0)); LS = [((-1.35, -4.9, -5.2), (-.25, -.2, 1)), ((1.55, -4.6, -5.2), (.25, -.2, 1))]; you(m, M(F('tired', brow_in=.08), F('shame', brow_in=.14, lid_up=.45), k), [((-1.22, -2.65, -3.1), (-1, .1, -.6)), ((1.22, -2.65, -3.1), (1, .1, -.6))], [(dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((.12, -1, .05), (.95, 0, .35))), (dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((-.12, -1, .05), (-.95, 0, .35)))], LS, u, (.4, 1.6), thin=1, coif=0, who=dict(YW, cheek=1.5, age=1.0), stubble=5200, dirt=.45, gaze=(0, -22), rot=(14 + 5 * k, 0, 0)); bowl(empty(m, (0, -3.35, -3.5), (lerp(4, 20, k), 0, 0)), 1.22)
        for x, i, a in ((-5.4, 0, 16), (5.4, 2, -16)): mate(empty(r, (x, 1.7, 5.6), (-8, 0, a)), i, 'tired', [((-1.5, -2.4, -3.9), (-1, .1, -.4)), ((1.5, -2.4, -3.9), (1, .1, -.4))], DH, LS, u, (.9,), thin=1, dirt=.4, rot=(18, 0, 10 * np.sign(-x)), gaze=(0, -15))
        z = u / 2.2; cam((lerp(1.0, 0, z), lerp(-15.5, -13.6, z), 8.0), (0, 0, 3.9), 40, 6, (0, 0, 6))
def baron(par, mood, arms, hands, legs=LG, u=0, bl=(), **k): return knight(par, mood, arms, hands, legs, sur=(.045, .13, .06), coif=0, u=u, bl=bl, seed=9, who=dict(nose=1.1, nosew=1.0, jaw=1.05, chin=1.0, age=.9), hair=(.95, .12, .032, 1500), hcol=(.020, .013, .010), brd=(.34, 1000), stubble=0, skin=(.56, .33, .22), iris=(.055, .035, .018), **k)
class Y_:   # The king wants to hang you all.
    d = (44.10, 45.95)
    def set(s, r): greyday(r, 1.05); field(r, y=40, mud=.8); keep(empty(r, (2, 78, 0), (0, 0, -34)), 1, .17)
    def act(s, r, u, t):
        autumn(r, t); k = ss(.1, .4, u); w = math.sin(u * 13) * .22 * (u > .5) * (u < 1.5); king(empty(r, (0, .6, 10.4)), F('neutral', brow_in=-.14, brow_out=.08, lid_up=.85, open=.25 + .30 * abs(math.sin(u * 8)), smile=-.6), [HIP[0], (V3((1.7, -1.4, -3.2), (2.3, -2.1, .15 + w), k), (1, .2, -.6))], [HH[0], (FIST, wrist((-.05, -.35, 1), (-1, 0, 0)))], u, (1.6,), rot=(5, 0, 6 * math.sin(u * 5)))
        for i, (x, a) in enumerate(((-4.6, 14), (4.9, -14))): mate(empty(r, (x, 5.5, 10.2), (0, 0, a)), (0, 1)[i], 'dread', [((-.45, -1.75, -4.2), (-1, .1, -.3)), ((.45, -1.75, -4.2), (1, .1, -.3))], [(FIST, wrist((.6, -.6, -.3), (0, .3, -1))), (FIST, wrist((-.6, -.6, -.3), (0, .3, -1)))], LG, u, (.8,), coif=0, thin=1, dirt=.4, gaze=(-x, 0)); m = 0
        z = u / 1.85; cam((lerp(.8, -.4, z), lerp(-14.8, -13.2, z), 10.0), (0, 0, 9.5), 40, 5, (0, 0, 10.5))
class Z_:   # But one of his own captains stops him.
    d = (45.95, 48.20)
    def set(s, r): Y_.set(s, r)
    def act(s, r, u, t):
        autumn(r, t); k = ss(.35, .80, u); baron(empty(r, (lerp(-6.5, -2.45, k), lerp(1.6, .2, k), 10.4 + .12 * abs(math.sin(u * 9)) * (k < 1)), (0, 0, 40)), M('neutral', F('neutral', brow_in=.04, brow_out=.04, open=.12), k), [HIP[0], (V3((1.4, -1.4, -3.8), (1.0, -3.05, -1.85), k), (1, .2, -.6))], [HH[0], (FLAT, wrist((.1, -.45, .9), (.25, -.95, -.2)))], LG, u, (1.5,), gaze=(6, 2)); q = ss(.8, 1.15, u); king(empty(r, (2.5, .5, 10.4), (0, 0, -34)), M(F('neutral', brow_in=-.14, lid_up=.85, open=.35, smile=-.5), F('disgust', lid_up=.95, brow_out=.10), q), [HIP[0], (V3((1.9, -1.9, .0), (1.75, -1.5, -3.6), q), (1, .2, -.5))], [HH[0], (FIST, turn(wrist((-.05, -.35, 1), (-1, 0, 0)), wrist((-.2, -.9, -.1), (-1, 0, 0)), q))], u, (1.8,), gaze=(-12 * q, 0), rot=(0, 0, -8 * q)); z = u / 2.25; cam((lerp(.9, 0, z), lerp(-18.4, -17.2, z), 10.6), (0, 0, 9.3), 40, 6, (0, 0, 10.5))
class AA:   # Hang them, he says, and one day they'll hang us.
    d = (48.20, 51.25)
    def set(s, r): Y_.set(s, r)
    def act(s, r, u, t):
        autumn(r, t); q = ss(1.35, 1.8, u); tk = .10 + .26 * abs(math.sin(u * 9.5)) * (u < 2.6); baron(empty(r, (-1.9, .2, 10.4), (0, 0, 26)), F('neutral', brow_in=.06, brow_out=.05, lid_up=.8, open=tk), [HIP[0], (V3((1.2, -2.6, -2.7), (.05, -2.0, -2.75), q), (1, .2, -.6))], [HH[0], (dict(FLAT, thumb=.2), turn(wrist((.2, -.8, .5), (-.6, -.2, .8)), wrist((-.75, .30, .3), (-.2, .95, 0)), q))], LG, u, (.9, 2.2), gaze=(lerp(9, 2, q), 0), rot=(0, 0, lerp(8, -10, q))); king(empty(r, (3.1, 1.6, 10.4), (0, 0, -30)), M(F('disgust'), F('neutral', brow_in=.05, brow_out=-.02, lid_up=.95), ss(1.9, 2.4, u)), HIP, HH, u, (1.5, 2.75), gaze=(-8, 0)); z = u / 3.05; cam((lerp(-.9, .2, z), lerp(-15.8, -14.4, z), 10.7), (.2, 0, 9.6), 41, 5, (-1, 0, 10.5))
class AB:   # So the king hangs just one man.
    d = (51.25, 53.50)
    def set(s, r): Y_.set(s, r)
    def act(s, r, u, t):
        autumn(r, t); k = ss(.7, 1.2, u); m = empty(r, (0, 0, 10.4)); g = londoner(m, blink(M(F('dread', brow_in=.06), F('shame', brow_in=.13), k), u, (.5, 1.8)), [((-.35, -2.15, -4.35), (-1, .1, -.3)), ((.35, -2.15, -4.35), (1, .1, -.3))], [(dict(FIST, lines=0, dirt=.4), wrist((.75, -.5, -.3), (0, .3, -1))), (dict(FIST, lines=0, dirt=.4), wrist((-.75, -.5, -.3), (0, .3, -1)))], LG, who=dict(nose=.9, nosew=1.05, jaw=.95, age=.2), hair=(.7, .14, .034, 1200), hcol=(.24, .13, .05), cloth=(.27, .20, .115), hose=(.12, .10, .08), coif=0, band=0, cuffs=0, buttons=0, belt=(.07, .036, .016), seed=8, fat=-.25, stubble=2600, headkw=dict(dirt=.45, rot=(lerp(-6, 7, k), 0, 0), gaze=(0, -16 * k)), body=dict(skirt=1, sleeve=.88)); kettle(g); q = np.linspace(0, 1, 60); a = q * 4 * 6.283; rope(m, np.stack([.62 * np.cos(a) * 1.0, -2.05 + .34 * np.sin(a), -4.10 - .34 * (q - .5) * 2 * .6], 1), .085)
        cb = empty(r, (-3.35, 1.25, 8.9), (-90, 0, 0)); crossbow(cb)
        for i, x in enumerate((-4.9, 4.9)): gx = mate(empty(r, (x, 3.6, 10.3), (0, 0, -x * 4)), (3, 1)[i], 'neutral', [L1, ((1.7, -1.9, -2.6), (1, .2, -.5))] if x < 0 else [((-1.7, -1.9, -2.6), (-1, .2, -.5)), R1], [HL, (GRIP, wrist((-.4, -.8, .2), (-1, .3, 0)))] if x < 0 else [(GRIP, wrist((.4, -.8, .2), (1, .3, 0))), HR], LG, u, (1.1,)); x > 0 and beam(r, (x + (1.6 if x < 0 else -1.6), 1.6, 0), (x + (1.6 if x < 0 else -1.6), 1.6, 16.5), .17, m=wm('ph', (.24, .145, .075), .7, (6, 6, .7)), n=8); v, f = lathe([(.001, 1.9), (.20, .9), (.24, .4), (.12, 0), (.12, -.5)], 4); x > 0 and obj('spear', v * (1.2, .5, 1) + (x + (1.6 if x < 0 else -1.6), 1.6, 16.6), f, mat('iron', iron_mat), smooth=False, parent=r)
        z = u / 2.25; cam((lerp(-1.6, 0, z), lerp(-19, -17, z), 9.6), (0, 0, 8.6), 40, 6, (0, 0, 9))
class AC:   # And the tower? It's still there. Three corners are square.
    d = (53.50, 56.85)
    def set(s, r): greyday(r, 1.35); world((.45, .62, .86), .8); field(r, y=50, mud=-.35); keep(empty(r, (0, 62, 0), (0, 0, -8)), 2, .13)
    def act(s, r, u, t): autumn(r, t, .42, c0=(.72, .80, .88), c1=(.12, .30, .62), e=1.0); z = ss(0, 3.2, u); a = math.radians(lerp(-52, -30, z)); cam((74 * math.sin(a) + 4, 62 - 98 * math.cos(a), lerp(6, 9, z)), (0, 62, 25), 35)
class AD:   # The one he burned is round.
    d = (56.85, 58.65)
    def set(s, r): AC.set(s, r)
    def act(s, r, u, t): autumn(r, t, .42, c0=(.72, .80, .88), c1=(.12, .30, .62), e=1.0); z = ss(0, 1.7, u); a = math.radians(lerp(26, 40, z)); cam((12 + lerp(62, 52, z) * math.sin(a), 50 - lerp(62, 52, z) * math.cos(a), 13), (lerp(4, 9, z), 52, lerp(27, 31, z)), 36)
class END:   # So. Would you have eaten your own horse?
    d = (58.65, 99)
    def set(s, r): stall(r)
    def act(s, r, u, t):
        k = ss(1.35, 1.75, u); horse(empty(r, (3.0, 5.4, .2), (0, 0, -14 - 10 * ss(.7, 1.3, u))), t); mm = empty(r, (-2.5, -.4, 10.4), (0, 0, 12)); you(mm, M(F('neutral', brow_in=.05), F('shame', lid_up=.9, brow_in=.12), k), [((-1.22, -2.3, -3.5), (-1, .1, -.5)), ((1.22, -2.3, -3.5), (1, .1, -.5))], [(dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((.12, -1, .05), (.95, 0, .35))), (dict(curl=(.35, .4, .45, .5), thumb=.4), wrist((-.12, -1, .05), (-.95, 0, .35)))], LG, u, (.4, 2.2), coif=0, thin=.6, stubble=4600, dirt=.35, gaze=(lerp(24, 0, k), lerp(2, 0, k)), rot=(4, 0, lerp(24, 0, k))); bowl(empty(mm, (0, -3.0, -3.9)), 1.22); wk = 1; z = min(1, u / 3.3); cam((lerp(.1, -.6, z), lerp(-18.6, -16.9, z), 10.4), (-.55, 0, 9.0), 41, 6, (-1, 0, 10))
if __name__ == '__main__': main([A, B, C, D, E, F_, G, H_, I_, J_, K_, L_, M_, N_, O_, P_, Q_, R_, S_, T_, U_, V_, W_, X_, Y_, Z_, AA, AB, AC, AD, END], os.path.dirname(os.path.abspath(__file__)))
