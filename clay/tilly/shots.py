"""Tilly Smith, ten, Mai Khao Beach, Phuket, 26 December 2004, shot by shot, printed as woodblocks (wood.py). Sources: ABC News, 20/20, "From Fear to Survival" (bubbles, "There is gonna be a tsunami, listen to me", her father and the security guard, who listened and began warning visitors, the family only just off the beach); UNDRR (white froth, the sea only coming in, the film in a geography lesson two weeks before); Mamamia (froth "like you get on a beer", "You probably think I'm absolutely bonkers", about 100 people, up in the hotel, no reported casualties on this beach); Snopes (the story is true; AP). Not exact: faces, clothes, the hotel's shape, the height of the water."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from beach import *
WOOD = 1; KW = {}
mo = lambda m, u, bl=(): blink(F(m) if isinstance(m, str) else m, u, bl)
SCREAM = lambda o=.8: F('dread', open=o, lid_up=1.1, brow_in=.30, squint=.1)
Z = lambda x, y: float(land(x, y))
UP = lambda q=0: [((-1.9, -1.0, .9 + .5 * q), (-1, .2, -.3)), ((1.9, -1.0, .9 - .5 * q), (1, .2, -.3))]; HUP = [(OPEN, aim((-.15, -.2, 1), (0, -1, 0))), (OPEN, aim((.15, -.2, 1), (0, -1, 0)))]
HIPS = [((-1.42, .05, -4.35), (-1, .25, .1)), ((1.42, .05, -4.35), (1, .25, .1))]; HHIP = [(FIST, aim((.8, -.3, -.5), (0, .3, 1))), (FIST, aim((-.8, -.3, -.5), (0, .3, 1)))]
SHADE = lambda a=DN: [a[0], ((.75, -1.45, .28), (1, -.1, -.2))]; HSH = [HDN[0], (dict(curl=(.1, .1, .12, .15), thumb=.3, spread=.02), aim((-.9, -.1, .1), (0, .1, -1)))]
class A:   # a ten-year-old girl is screaming, on a sunny beach
    d = (0, 2.95)
    def set(s, r): morning(r); sands(r); beachset(r, n=5); s.bg = [grown(r, k, (x, y, Z(x, y)), a, 'neutral', HIPS if i else DN, HHIP if i else HDN) for i, (k, x, y, a) in enumerate((('a', -8.2, 9, 170), ('d', -5.0, 10, 200), ('c', 8.0, 11, 150)))]
    def act(s, r, u, t):
        water(r, t); q = math.sin(u * 11); o = .55 + .35 * abs(math.sin(u * 5.5)); k = ss(1.5, 2.1, u); P_ = V3((1.9, -1.0, .9 - .5 * q), (2.4, .9, -.9), k); girl(r, (0, -4, .4), 0, mo(SCREAM(o), u, (1.35,)), [((-1.9, -1.1, .8 + .5 * q), (-1, .2, -.3)), (P_, (1, .2, -.3))], [HUP[0], (dict(OPEN, curl=(.08, .75, .78, .8)) if k > .5 else OPEN, turn(HUP[1][1], aim((.45, 1, .15), (0, 0, -1)), k))], rot=(-4, 0, 5 * q * (1 - k)), lift=.25 * abs(math.sin(u * 7)) * (1 - k)); z = u / 2.95; cam((lerp(.8, -.6, z), lerp(-21, -16.5, z), lerp(7.6, 8.0, z)), (0, 0, lerp(7.4, 7.9, z)), 34)
class B:   # nobody can see why
    d = (2.95, 4.72)
    def set(s, r): morning(r); sands(r); beachset(r, n=3, skip=(1, 2)); parasol(r, (7.5, 3, .2), ((.050, .26, .30), (.80, .74, .58)), 1)
    def act(s, r, u, t): water(r, t); k = ss(.3, .9, u); grown(r, 'a', (-2.9, -2, .4), 12, mo(F('neutral', brow_in=.25, squint=.2), u, (.6, 1.4)), [DN[0], (V3((1.6, -.4, -5), (1.0, -1.35, .15), k), (1, .1, -.3))], [HDN[0], (REST, turn(HDN[1][1], aim((-.6, -.1, .8), (0, 1, 0)), k))], rot=(0, lerp(0, 9, k), 8)); grown(r, 'd', (2.9, -1, .4), -12, mo(F('neutral', open=.12, brow_in=.16, brow_out=.10), u, (.9,)), HIPS, HHIP, rot=(0, lerp(0, -8, k), -10)); z = u / 1.77; cam((lerp(-.8, .5, z), lerp(-21, -19, z), 10.4), (0, 0, 9.0), 36)
def beer(r, at, t, s=1.):
    g = empty(r, at); g.scale = (s,) * 3; v, f = lathe([(.001, 0), (1.15, 0), (1.25, .3), (1.42, 4.6), (.001, 4.6)], 48); obj('beer', v, f, flat('beer', (.80, .42, .050), .2), parent=g); R = np.random.RandomState(2); b, f = ico(1, 2); L = []
    for i in range(170): a, q, p = R.uniform(0, 6.28), math.sqrt(R.rand()) * 1.38, (R.rand() + t * .9) % 1; S = R.uniform(.12, .40) * min(1, p * 6) * (p < .94) + 1e-3; L.append((b * S + (q * math.cos(a), q * math.sin(a), 4.7 + .75 * R.rand() * (1.2 - q / 2)), f))
    for i in range(30): a, q = R.uniform(-2.25, -.9), 1.42; z = (R.rand() + t * .5) % 1 * 4.2; L.append((b * .11 + (1.36 * math.cos(a), 1.36 * math.sin(a), .3 + z), f))
    many(g, 'froth', L, flat('froth', FO, .9)); v, f = lathe([(1.25, -.1), (1.34, .2), (1.52, 5.2), (1.47, 5.2), (1.30, .3)], 48); return g
class C:   # the sea is sizzling, like the froth on a beer
    d = (4.72, 7.62)
    def set(s, r): morning(r); sands(r); W = flat('bedw', (.40, .24, .11)); v, f = lathe([(.001, 0), (4.2, 0), (4.2, .4), (.001, .4)], 50); obj('tab', np.array(v) + (4.4, 8.0, 4.5), f, W, parent=r); beam(r, (4.4, 8, -1), (4.4, 8, 4.6), .5, m=W, n=8)
    def act(s, r, u, t):
        k = ss(.9, 1.9, u); water(r, t * 1.3, -.9); froth(r, t * 1.2, -.9, 9, (-20, 20), 1500, 5, (.16, .75), 1); beer(r, (3.2, 7.6, 4.9), t, .85); cam((lerp(-1.5, 1.4, k), lerp(3, -3.5, k), lerp(7.5, 9.6, k)), (lerp(-2.5, 2.0, k), lerp(20, 16, k), lerp(-.6, 4.2, k)), 32)
class D:   # and it isn't going in and out
    d = (7.62, 9.35)
    def set(s, r): morning(r); sands(r)
    def act(s, r, u, t): lv = lerp(-1.1, -.55, u / 1.73); water(r, t, lv); girl(r, (.6, 10.5, Z(0, 10.5)), 172, 'neutral', [((-1.5, -.9, -3.6), (-1, .3, -.3)), ((1.5, -.9, -3.6), (1, .3, -.3))], [(OPEN, aim((-.2, -.5, -.6), (0, .6, -1))), (OPEN, aim((.2, -.5, -.6), (0, .6, -1)))], rot=(14, 0, 0)); z = u / 1.73; cam((lerp(3.2, 1.5, z), lerp(-9, -7, z), lerp(9, 8.6, z)), (0, 16, lerp(4.0, 4.4, z)), 34)
class E_:   # it only comes in. And in.
    d = (9.35, 11.28)
    def set(s, r): morning(r); sands(r, -.2)
    def act(s, r, u, t):
        lv = lerp(-1.0, .62, ss(-.1, 2.0, u)); water(r, t, lv); castle_(r, (-.6, 2.5, .2), 1.25, 1 - .9 * ss(1.0, 1.75, u)); q = max(0, lv - .3); e = empty(r, (4.2, 3.6 - 2.2 * q, .3 + q), (4 * math.sin(t * 2) * (q > 0), 0, 20)); v, f = lathe([(.001, 0), (.8, 0), (1.05, 1.7), (1.15, 1.7), (1.15, 1.8), (.9, 1.8), (.7, .2), (.001, .2)], 30); obj('bucket', v, f, flat('bucket', (.050, .26, .42), .4), parent=e); z = u / 1.93; girl(r, (-3.9, .6, .3), 150, mo(F('dread', open=.15 + .2 * z, lid_up=1.0), u, (1.0,)), rot=(22, 0, -30), gaze=(-6, -12)); cam((lerp(1.6, .6, z), lerp(-15.5, -14, z), lerp(8.2, 7.6, z)), (-.8, 6, lerp(2.9, 3.2, z)), 34)
class F1:   # two weeks earlier, at school
    d = (11.28, 13.05)
    def set(s, r): pr(fog=None); world((.30, .36, .46), .55); light('SUN', (-7, -10, 12), (0, 0, 4), 1.9, (1, .93, .80), .05).parent = r; box(r, (0, 14, 11), (60, .5, 34), flat('wal', (.20, .30, .29)), 1, .05); box(r, (0, 2, -.3), (60, 50, .6), flat('flo', (.34, .25, .17)), 1, .05); box(r, (0, 13.5, 14.4), (18.8, .4, 13.4), flat('frm', (.05, .05, .06)), 2, .05)
    def act(s, r, u, t):
        film46(empty(r, (0, 13.2, 14.4)), 17.6, 12.2, t, .15 + .12 * u); q = .03 * math.sin(t * 1.7)
        for k, x, y, h in (('holly', -5.4, 1.5, (.05, .03, .015)), ('e', 5.6, 2, (.30, .16, .06)), ('holly', -4.8, 7.6, (.40, .22, .08)), ('c', 5.2, 8.2, (.02, .015, .012))): girl(r, (x, y, -1.9), 180, 'neutral', [((-1.1, -2.1, -3.2), (-1, .3, -.3)), ((1.1, -2.1, -3.2), (1, .3, -.3))], k=k, s=.72, hcol=h) if 0 else one_(r, k, x, y, h)
        girl(r, (0, -2.6, -1.9), 154, mo(F('neutral', lid_up=.9, open=.08), u, (.8,)), [((-1.2, -2.0, -3.5), (-1, .3, -.3)), ((1.1, -2.0, -3.5), (1, .3, -.3))], k='tilly', rot=(-8, 0, 22), cl=None) if 0 else one_(r, 'tilly', 0, -2.4, None, 180, u); [desk(r, (x, y, 0), .92) for x, y in ((-5.3, 4.2), (5.5, 4.6), (-4.8, 10), (5.2, 10.4), (0, .8))]; z = u / 1.77; cam((lerp(2.6, 1.0, z), lerp(-19, -16.5, z), 10.5), (0, 6, lerp(9.6, 10.4, z)), 34)
def one_(r, k, x, y, h, yaw=180, u=0):
    e = empty(r, (x, y, 6.6), (4, 0, yaw)); e.scale = (.74,) * 3; w = dict(cloth=(.10, .14, .26), belt=(.10, .14, .26)); 
    if h: w['hcol'] = h
    g = one(e, k, 'neutral', [((-.9, -2.3, -3.4), (-1, .3, -.3)), ((.9, -2.3, -3.4), (1, .3, -.3))], [(REST, aim((.3, -.9, 0), (0, 0, -1))), (REST, aim((-.3, -.9, 0), (0, 0, -1)))], None, rot=(-10, 0, 0), **w); g.scale = (1.16,) * 3; return e
class G:   # she saw a film of a tsunami
    d = (13.05, 15.02)
    def set(s, r): pr(fog=None, line=.6); world((.1, .1, .1), .3)
    def act(s, r, u, t): film46(empty(r, (0, 0, 10)), 19, 24, t, .30 + .55 * ss(0, 1.9, u)); z = u / 1.97; cam((lerp(.6, -.3, z), lerp(-31, -28.5, z), 10), (0, 0, 10), 50)
class H_:   # the water looked just like this
    d = (15.02, 16.90)
    def set(s, r): morning(r); sands(r)
    def act(s, r, u, t): water(r, t * 1.2, -.7); froth(r, t * 1.2, -.7, 7, (-16, 16), 700, 6, (.15, .6), 1); k = ss(.5, .95, u); girl(r, (0, -3.0, .4), 0, mo(M(F('neutral', lid_up=.7), F('dread', open=.28, lid_up=1.15, brow_in=.2), k), u, (.35,)), [((-1.02, -1.05, -1.75 * k - 5 * (1 - k)), (-1, .1, -.5)), ((1.02, -1.05, -1.75 * k - 5 * (1 - k)), (1, .1, -.5))], [(OPEN, turn(HDN[0][1], aim((.10, -.05, 1), (1, .5, 0)), k)), (OPEN, turn(HDN[1][1], aim((-.10, -.05, 1), (-1, .5, 0)), k))], rot=(0, 0, 0)); z = u / 1.88; cam((lerp(1.0, .2, z), lerp(-15.5, -11.5, z), lerp(8.3, 8.4, z)), (0, 0, lerp(7.9, 7.9, z)), 36)
class I_:   # she tells her parents
    d = (16.90, 18.30)
    def set(s, r): morning(r); sands(r); beachset(r, n=3)
    def act(s, r, u, t):
        water(r, t, -.9); q = math.sin(u * 9); girl(r, (-.3, -3.4, .4), 8, mo(F('dread', open=.25 + .3 * abs(q), lid_up=.95, brow_in=.3), u, (.9,)), [((-1.7, -1.1, -1.6 + .5 * q), (-1, .1, -.4)), ((1.9, .7, -.9), (1, .2, -.3))], [(OPEN, aim((-.2, -.8, .5), (0, -.2, 1))), (dict(OPEN, curl=(.08, .75, .78, .8)), aim((.35, 1, .1), (0, 0, -1)))], rot=(-12, 0, -14 + 5 * q), gaze=(0, 8)); grown(r, 'dad', (-3.6, .8, .4), 16, mo('neutral', u, (.5,)), rot=(18, 0, 24), gaze=(6, -10)); grown(r, 'mum', (3.5, 1.0, .4), -16, mo(F('wry', lid_up=.6), u, (1.0,)), HIPS, HHIP, rot=(18, 0, -24), gaze=(-6, -10)); z = u / 1.4; cam((lerp(.8, -.4, z), lerp(-22.5, -20.5, z), 10.2), (0, 0, 8.6), 36)
class J:   # but there is no wave to see
    d = (18.30, 19.98)
    def set(s, r): morning(r); sands(r)
    def act(s, r, u, t): water(r, t, -.9); grown(r, 'dad', (-3.5, 3, .3), 176, 'neutral', SHADE(), HSH, rot=(-2, 0, lerp(-10, 10, u / 1.7))); grown(r, 'mum', (3.4, 3.2, .3), 184, 'neutral', HIPS, HHIP, rot=(0, 0, lerp(8, -6, u / 1.7))); z = u / 1.68; cam((lerp(-.6, .6, z), lerp(-17, -14, z), 11.5), (0, 30, lerp(7.2, 7.6, z)), 34)
class K_:   # they keep walking
    d = (19.98, 21.08)
    def set(s, r): morning(r); sands(r); beachset(r, n=5)
    def act(s, r, u, t): water(r, t, -.8); ph = t * 5.5; y = 1.2 * u; grown(r, 'dad', (4.3, 9.5 - y * .2, Z(4.3, 9)), -62, mo('neutral', u), legs=stride(ph), lean=2); grown(r, 'mum', (8.8, 11, Z(8.8, 11)), -62, 'neutral', legs=stride(ph + 1.3), lean=2); girl(r, (12.2, 8.6, Z(12, 8.6)), -62, 'neutral', legs=stride(ph * 1.2), k='holly', s=.62); girl(r, (-2.6, -2, .4), -14, mo(SCREAM(.10), u, (.7,)), [((-1.35, -.9, -4.1), (-1, .3, -.2)), ((1.35, -.9, -4.1), (1, .3, -.2))], [(FIST, aim((.1, -.6, -.8), (1, 0, 0))), (FIST, aim((-.1, -.6, -.8), (-1, 0, 0)))], rot=(0, 0, -16), gaze=(-8, 2)); cam((lerp(-.5, .4, u), -19.5, 9), (1.0, 3, 7.2), 35)
class L_:   # Listen to me! There is going to be a tsunami!
    d = (21.08, 23.82)
    def set(s, r): morning(r, [(0, (.84, .52, .30)), (.3, (.74, .60, .42)), (.7, (.22, .40, .46)), (1, (.05, .17, .30))]); sands(r)
    def act(s, r, u, t): water(r, t * 1.3, -.5); froth(r, t * 1.3, -.5, 6, (-14, 14), 600, 6, (.15, .6), 1); a = [max(0, 1 - abs(u - c) / .16) for c in (.20, .52, .70, 1.14, 1.46, 1.76, 2.00, 2.18)]; o = .18 + .68 * max(a); q = math.sin(u * 8); girl(r, (0, -4, .4), 0, mo(SCREAM(o), u, (.95,)), UP(q), HUP, rot=(-6, 0, 4 * q), lift=.15 * abs(q)); z = u / 2.74; cam((lerp(.9, -.3, z), lerp(-16.5, -10.6, z), lerp(7.6, 8.5, z)), (0, 0, lerp(7.7, 8.35, z)), 36)
class M_:   # her dad finds a guard
    d = (23.82, 25.45)
    def set(s, r): morning(r); sands(r); beachset(r, n=3, skip=(0,))
    def act(s, r, u, t): water(r, t, -.5); k = ss(0, .9, u); ph = u * 9 * (1 - .0 * k); x = lerp(-9, -2.6, k); st = k < .97; ar, hh = rush(ph); grown(r, 'dad', (x, -1, .4), lerp(70, 42, k), mo(F('dread', open=.25, lid_up=.9), u, (1.2,)), ar if st else [((-1.2, -1.9, -2.6), (-1, .2, -.4)), ((1.5, -1.4, -2.0), (1, .2, -.4))], hh if st else [(OPEN, aim((.2, -1, .2), (0, 0, 1))), (OPEN, aim((-.1, -1, .3), (0, 0, 1)))], legs=stride(ph, 1) if st else LGS, lean=10 * (1 - k)); grown(r, 'guard', (3.4, .4, .4), lerp(-10, -42, ss(.5, 1.0, u)), mo('neutral', u, (.7,)), HIPS, HHIP, rot=(0, 0, lerp(0, -8, k))); cam((lerp(1, -.2, u / 1.6), -22, 10.4), (.2, 0, 8.6), 36)
class N_:   # You probably think I'm bonkers
    d = (25.45, 27.30)
    def set(s, r): morning(r); sands(r)
    def act(s, r, u, t): water(r, t, -.4); o = .08 + .28 * abs(math.sin(u * 8.5)) * (u < 1.55); k = ss(.7, 1.05, u); grown(r, 'dad', (0, -2, .4), 14, mo(F('wry', open=o, brow_in=.3, lid_up=.8), u, (.6, 1.65)), [((-1.5, -1.5, -2.4), (-1, .2, -.5)), (V3((1.5, -1.5, -2.4), (1.25, -.75, .55), k), (1, .1, -.3))], [(OPEN, aim((-.3, -.7, .3), (0, 0, 1))), (dict(OPEN, curl=(.08, .7, .75, .8)), turn(aim((.3, -.7, .3), (0, 0, 1)), aim((-.75, .1, .45), (0, 1, 0)), k))], rot=(0, lerp(-3, 6, k), 8)); z = u / 1.85; cam((lerp(-1.2, -.2, z), lerp(-15, -13, z), 11.4), (0, 0, 10.2), 38)
class O_:   # but my daughter is convinced
    d = (27.30, 29.10)
    def set(s, r): morning(r); sands(r); beachset(r, n=3, skip=(0,))
    def act(s, r, u, t): water(r, t, -.3); q = math.sin(u * 9); grown(r, 'dad', (-4.6, 1.5, .4), 30, mo(F('dread', open=.1, lid_up=.8), u), [DN[0], ((.2, -1.9, -4.4), (1, .2, -.3))], [HDN[0], (REST, aim((.1, -.7, -.6), (0, .3, -1)))], rot=(0, 0, -8)); girl(r, (0, -2.6, .4), 4, mo(F('dread', open=.25 + .25 * abs(q), lid_up=1.05, brow_in=.3), u, (.8,)), [((-1.6, -1.2, -1.2 + .3 * q), (-1, .1, -.4)), ((1.7, .9, -.8), (1, .2, -.3))], [(OPEN, aim((-.1, -.7, .7), (0, -.3, 1))), (dict(OPEN, curl=(.08, .75, .78, .8)), aim((.3, 1, .15), (0, 0, -1)))], rot=(-10, 0, 12), gaze=(4, 8)); grown(r, 'guard', (4.6, 1.5, .4), -24, mo(F('neutral', lid_up=.8, brow_in=.1), u, (.5,)), HIPS, HHIP, rot=(16, 0, -22), gaze=(-5, -8)); cam((lerp(-.8, .6, u / 1.8), -21.5, 10), (0, 0, 8.4), 36)
class P_:   # the guard listens
    d = (29.10, 30.55)
    def set(s, r): morning(r); sands(r)
    def act(s, r, u, t): water(r, t, -.2); k, k2 = ss(.25, .6, u), ss(.75, 1.0, u); grown(r, 'guard', (0, -2, .4), lerp(8, 0, k), mo(M(F('neutral', lid_up=.7), F('dread', open=.20 + .5 * k2, lid_up=1.1, brow_in=.2), k), u, (.2,)), [(V3((-1.6, -.4, -5), (-2.0, -1.0, 1.3), k2), (-1, .2, -.3)), (V3((1.6, -.4, -5), (1.9, -1.2, 1.0), k2), (1, .2, -.3))], [(OPEN, turn(HDN[0][1], HUP[0][1], k2)), (OPEN, turn(HDN[1][1], HUP[1][1], k2))], rot=(0, 0, lerp(38, 0, k)), gaze=(lerp(8, 0, k), 0)); z = u / 1.45; cam((lerp(1.2, 0, z), lerp(-15, -16.5, z), 11), (0, 0, 10.2), 36)
RUN = (('guard', -7.5, 12, .0), ('mum', 3.2, 2.5, 1.2), ('dad', -2.8, 5, 2.2), ('a', 7.4, 7, .6), ('b', .4, 11, 3.0), ('c', 10.5, 13, 1.9), ('d', -10.8, 7, .9), ('e', 4.9, 15, 2.6))
class Q_:   # and everyone runs
    d = (30.55, 31.85)
    def set(s, r): morning(r); sands(r, .2); parasol(r, (-14, 14, .2)); parasol(r, (15, 18, .2), ((.050, .26, .30), (.80, .74, .58)))
    def act(s, r, u, t):
        water(r, t * 1.4, .1)
        for i, (k, x, y, p) in enumerate(RUN): ph = u * 9.5 + p; ar, hh = rush(ph); grown(r, k, (x, y - 7 * u, .3), 3 * math.sin(i), mo(F('dread', open=.25 + .25 * (i % 2), lid_up=1.0), u), ar, hh, stride(ph, 1), lean=12, lift=.35 * abs(math.cos(ph)))
        for k, x, y, p, s_ in (('tilly', -.2, -1.5, .4, K), ('holly', 6.2, .6, 1.7, .62)): ph = u * 11 + p; ar, hh = rush(ph); girl(r, (x, y - 7 * u, .3), 0, mo(F('dread', open=.3, lid_up=1.05), u), ar, hh, stride(ph, 1), lean=12, k=k, s=s_, lift=.3 * abs(math.cos(ph)))
        cam((lerp(1.2, -.6, u / 1.3), -28 - 3.5 * u, 11), (0, 0, 7.6), 35)
def crowd(h_, fl=(1, 2), fh=15, n=9, W=46, t=0, mood='dread', seed=2, skip=()):
    R = np.random.RandomState(seed); ks = ('a', 'b', 'c', 'd', 'e', 'guard', 'mum'); T = []; BAR_ = [((-.9, -1.5, -4.3), (-1, .2, -.4)), ((.9, -1.5, -4.3), (1, .2, -.4))]; HB = [(GRIP, aim((.1, -.8, -.4), (0, 0, -1))), (GRIP, aim((-.1, -.8, -.4), (0, 0, -1)))]; j = 0
    for f_ in fl:
        for i in range(n):
            x = -W / 2 + W * (i + .5) / n + R.uniform(-.7, .7); k = ks[(i * 3 + f_ * 2) % 7]; y = -4.6 + (1.6 if i % 2 else 0); y_ = R.uniform(-22, 22); j += 1
            if (f_, i) in skip: continue
            if k not in [a for a, _ in T]: T.append((k, grown(h_, k, (x, y, f_ * fh + .3), y_, F(mood, open=.15, lid_up=1.0) if mood == 'dread' else mood, BAR_, HB, None, rot=(14, 0, 0), gaze=(0, -10))))
            else: clone(dict(T)[k], h_, (x, y, f_ * fh + .3 + 10.45 + .12 * math.sin(t * 2 + j)), y_)
class R_:   # up into the hotel
    d = (31.85, 33.05)
    def set(s, r): morning(r); sands(r, 30, -60); s.h = hotel(r, (0, 30, 0), W=44); [palm(r, (x, y, 0), 30, i) for i, (x, y) in enumerate(((-26, 20), (27, 16)))]
    def act(s, r, u, t):
        crowd(s.h, (1,), n=7, W=40, t=t)
        for i, (k, x, y, p) in enumerate((('dad', -3, 3, 0), ('mum', 3.4, 5, 1), ('a', -8, 9, 2), ('c', 8.6, 10, .5), ('b', .5, 13, 1.5), ('guard', -12, -4, .8))): ph = u * 9.5 + p; ar, hh = rush(ph); grown(r, k, (x * (1 - .25 * u), y + 8 * u, .3), 180 - x, 'dread', ar, hh, stride(ph, 1), lean=12, lift=.35 * abs(math.cos(ph)))
        ph = u * 11; ar, hh = rush(ph); girl(r, (0, -2 + 8 * u, .3), 180, 'dread', ar, hh, stride(ph, 1), lean=12, lift=.3 * abs(math.cos(ph))); cam((lerp(2, 0, u / 1.2), lerp(-30, -26, u / 1.2), 13), (0, 20, lerp(17, 20, u / 1.2)), 32)
STORM_ = [(0, (.62, .58, .46)), (.3, (.42, .50, .46)), (.7, (.14, .27, .33)), (1, (.05, .13, .21))]
class S_:   # then the sea comes over the beach
    d = (33.05, 34.90)
    def set(s, r): morning(r, STORM_, 0, ((.52, .50, .40), 60, 190, .4)); sands(r, .3); beachset(r, n=4, y=(-2, 4)); [palm(r, (x, y, 0), 27, i) for i, (x, y) in enumerate(((-15, 2), (14, -3)))]
    def act(s, r, u, t): k = (u / 1.85); flood(r, t, lerp(34, 4.5, k ** .85), lerp(12, 15, k)); q = .25 * math.sin(t * 31) * k; cam((q, lerp(-27, -31, k), lerp(9, 15, k) + q * .6), (0, 12, lerp(9.5, 9.0, k)), 32)
class T_:   # about a hundred people got out
    d = (34.90, 36.90)
    def set(s, r): morning(r, STORM_, 0, ((.52, .50, .40), 90, 240, .4)); s.h = hotel(r, (0, 30, -4), W=50, n=8); [palm(r, (x, y, -3), 30, i) for i, (x, y) in enumerate(((-30, 16), (30, 12)))]; s.pp = [(-12, 8), (9, 3), (17, 14)]
    def act(s, r, u, t):
        crowd(s.h, (1, 2), n=10, W=46, t=t); wsea(r, t * 1.5, 1.0, -30, 60, 90, 16, .8, BROWN, FO); q = np.array([(x + 3 * u, y, 1.3 + .5 * math.sin(t * 2 + x)) for x, y in s.pp]); [parasol(r, tuple(p + (0, 0, -6)), s=.8, tilt=(55 + 6 * math.sin(t * 2 + i), 30 * i, 40 * i)) for i, p in enumerate(q)]; R = np.random.RandomState(3); many(r, 'plk', [(lambda v, f: (v + (R.uniform(-26, 26) + 5 * u, R.uniform(-14, 20), 1.5), f))(*block((R.uniform(2, 5), .7, .3), i, 5, .05, .02)) for i in range(22)], flat('bedw', (.40, .24, .11))); z = u / 2.0; cam((lerp(-3, 3, z), lerp(-36, -40, z), lerp(20, 24, z)), (0, 30, lerp(21, 22, z)), 33)
class U_:   # on that beach, not one death was reported
    d = (36.90, 39.55)
    def set(s, r): morning(r); s.h = hotel(r, (0, 8.2, -15), W=50, n=8) if 0 else None; WD = flat('wdd', (.30, .155, .070)); box(r, (0, 2, -.4), (60, 20, .8), flat('flr', (.52, .34, .18)), 1, .05); box(r, (0, 9, 10), (60, .6, 30), flat('wll', (.74, .62, .42)), 1, .05); [box(r, (x, 8.6, 6.5), (6.5, .4, 13), flat('drr', (.045, .060, .085)), 1, .05) for x in (-10, 10)]; beam(r, (-30, 7.9, 15.5), (30, 7.9, 15.5), .5, m=WD, n=6)
    def act(s, r, u, t):
        k = ss(.3, 1.0, u); b = .05 * math.sin(t * 2.2); grown(r, 'mum', (2.7, 1.6, 0), lerp(-26, -40, k), mo(F('neutral', lid_up=.35, smile=.75, brow_in=.18, cheeks=.5), u), [((-1.9, -2.2, -3.7 + b), (-1, .1, -.5)), ((.2, -2.4, -4.3 + b), (1, .1, -.5))], [(REST, aim((-.6, -.6, -.3), (0, .6, -1))), (REST, aim((-.6, -.6, -.3), (0, .6, -1)))], rot=(13, 0, -6), gaze=(-4, -10)); grown(r, 'dad', (-3.0, 1.8, 0), lerp(20, 34, k), mo(F('neutral', lid_up=.35, smile=.75, brow_in=.18, cheeks=.5), u, (1.2,)), [((-.2, -2.3, -3.9 + b), (-1, .1, -.5)), ((2.3, -2.0, -3.4 + b), (1, .1, -.4))], [(REST, aim((.6, -.6, -.3), (0, .6, -1))), (REST, aim((.6, -.5, -.3), (0, .6, -1)))], rot=(18, 0, 8), gaze=(4, -10)); girl(r, (-.1, -1.2, 0), 3, mo(M(F('dread', open=.06, lid_up=.8), F('neutral', open=.06, smile=.9, lid_up=.72, brow_in=.2, brow_out=.12, cheeks=.6), ss(1.0, 1.8, u)), u, (.7, 2.0)), [((-.65, -1.3, -3.2), (-1, .1, -.5)), ((.65, -1.3, -3.2), (1, .1, -.5))], [(REST, aim((.6, -.3, .2), (0, .9, 0))), (REST, aim((-.6, -.3, .2), (0, .9, 0)))], rot=(4, 0, 0)); girl(r, (5.9, -1.6, 0), -24, mo(F('shame', lid_up=.5), u, (1.5,)), k='holly', s=.62, rot=(-4, 0, -8)); z = u / 2.65; cam((lerp(1.4, .2, z), lerp(-20, -17.5, z), 9.6), (.4, 0, 7.9), 36)
class V_:   # her name is Tilly Smith
    d = (39.55, 41.32)
    def set(s, r): morning(r, clouds=0); sands(r); beachset(r, n=3, skip=(0,)); disc(r, 0, 24, 24, (.70, .10, .045), 180)
    def act(s, r, u, t): water(r, t, -1.4); k = ss(.2, .8, u); girl(r, (0, -4, .4), lerp(-16, 0, k), mo(M('neutral', F('neutral', open=.10, smile=.95, squint=0, lid_up=.66, brow_in=.22, brow_out=.20, cheeks=.7), k), u, (.45, 1.5)), HIPS, HHIP, rot=(0, lerp(0, 4, k), lerp(-10, 0, k))); z = u / 1.77; cam((lerp(-.8, .2, z), lerp(-15.5, -12.5, z), 8.1), (0, 0, lerp(7.3, 7.7, z)), 35)
class W_:   # so if the sea ever acts strange
    d = (41.32, 43.0)
    def set(s, r): morning(r); sands(r, .2)
    def act(s, r, u, t): lv = lerp(-.9, .1, u / 1.7); water(r, t * 1.3, lv); froth(r, t * 1.3, lv, 7, (-18, 18), 900, 6, (.15, .65), .5); cam((lerp(-1.5, 1, u / 1.7), lerp(-12, -9, u / 1.7), 7.5), (0, 20, lerp(2.0, 3.0, u / 1.7)), 30)
class X_:   # go high. Fast.
    d = (43.0, 45.53)
    def set(s, r):
        morning(r); H = lambda x, y: np.clip((x + 14) * .80, 0, 40) + .4 * np.sin(x * .5 + y * .3); ground(r, H, lambda X, Y, Z_: np.where((noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .25, 4).reshape(X.shape) > .1)[..., None], GR1, GR2), (-60, 60), (-3, 70), (300, 200), 'hill', 1.2); s.H = H; sign(r, (-4.6, -5.5, 9.5), 1.0); palm(r, (24, 14, H(24, 14)), 20, 2)
    def act(s, r, u, t):
        ph = u * 9.5
        for k, x, y, p, s_ in (('tilly', -2.5, 6, 0, K), ('b', 3.6, 9, 1.2, 1), ('e', 9.5, 7.5, 2.1, 1), ('a', -8.5, 9, 2.9, 1)):
            x_ = x + 3.6 * u; z = float(s.H(x_, y)); ar, hh = rush(ph + p); e = (girl if s_ < 1 else grown)(r, *(((x_, y, z), 96) if s_ < 1 else (k, (x_, y, z), 96)), 'effort', ar, hh, stride(ph + p, 1), lean=0, lift=.5)
        q = u / 2.5; cam((lerp(-1.5, 2.0, q), lerp(-29, -33, q), lerp(13, 16, q)), (lerp(-1.5, 1.5, q), 4, lerp(11.5, 14.5, q)), 34)
SHOTS = [A, B, C, D, E_, F1, G, H_, I_, J, K_, L_, M_, N_, O_, P_, Q_, R_, S_, T_, U_, V_, W_, X_]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
