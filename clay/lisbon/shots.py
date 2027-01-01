"""Lisbon, 1 November 1755, shot by shot, printed as woodblocks (wood.py). Sources: Wikipedia, 1755 Lisbon earthquake (about 9:40 on All Saints' Day; cracks 5 m wide; survivors ran to the open docks and saw the sea draw back from a plain of mud with lost cargo and shipwrecks; the tsunami about 40 minutes after the quake, riders who had to gallop to higher ground; candles; 85 per cent of the buildings; the questions sent to every parish; wooden models tested with marching troops); lisbonquake.com (the gaiola, soldiers who stamped beside it on a platform); Hakai Magazine (a five-day fire; the survey). Not exact: faces, the order of houses, the church, how high the wave was."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from lisbon import *
WOOD = 1; KW = {}
mo = lambda m, u, bl=(): blink(F(m) if isinstance(m, str) else m, u, bl)
ST = lambda o=.14: F('dread', open=o, lid_up=1.05, brow_in=.18, squint=0); SCR = lambda o=.7: F('dread', open=o, lid_up=1.1, brow_in=.30, squint=.1)
UP = lambda q=0: [((-1.9, -1.0, .9 + .5 * q), (-1, .2, -.3)), ((1.9, -1.0, .9 - .5 * q), (1, .2, -.3))]; HUP = [(OPEN, aim((-.15, -.2, 1), (0, -1, 0))), (OPEN, aim((.15, -.2, 1), (0, -1, 0)))]
CLASP = [((-.34, -1.45, -2.9), (-1, .2, -.5)), ((.34, -1.45, -2.9), (1, .2, -.5))]; HCL = [(FIST, aim((.35, -.5, .8), (1, 0, 0))), (FIST, aim((-.35, -.5, .8), (-1, 0, 0)))]
POINT = [DN[0], ((1.9, -2.2, -1.3), (1, .2, -.4))]; HPT = [HDN[0], (dict(OPEN, curl=(.05, .78, .8, .8)), aim((.15, -1, .05), (0, 0, -1)))]
FOGR = ((.62, .56, .44), 60, 230, .5)
def river(r, st=SM, fog=FOGR): pr(fog=fog); sun(r, 3.6, (-9, -11, 13), (1, .95, .86)); sky(r, st, -7, 95, 240); farbank(r)
class A:   # The sea has just vanished.
    d = (0, 1.88)
    def set(s, r): river(r); riverbed(r); quayside(r); hulls(r)
    def act(s, r, u, t):
        z = u / 1.88
        for k, x, y, a, rt in (('red', -4.6, -1.2, 172, 6), ('boy', -1.5, -.4, 184, -8), ('wife', 1.6, -1.4, 186, -6)): man(r, k, (x, y, 0), a, 'neutral', POINT if 0 else DN, HDN, rot=(0, 0, rt), s=.66 if k == 'boy' else 1)
        cam((lerp(3.5, 1.5, z), lerp(-23, -19, z), lerp(15.5, 15, z)), (0, 40, lerp(1.0, 1.8, z)), 30)
class B:   # And the people on the shore are staring
    d = (1.88, 3.50)
    def set(s, r): pr(fog=((.60, .54, .44), 45, 160, .55)); sun(r, 3.6, (-9, -11, 13), (1, .95, .86)); sky(r, SMK, 0, 70, 120); quayside(r, 60, posts=()); town(r, y=62, rows=4, x=(-50, 50)); s.s = 1
    def act(s, r, u, t): cityfire(r, t, s=.8); z = u / 1.62; man(r, 'red', (-3.0, 0, 0), 8, mo(ST(.10 + .10 * z), u, (.9,)), rot=(0, 0, 4)); man(r, 'wife', (.35, -2.0, 0), -4, mo(ST(.22), u, (.5,)), CLASP, HCL, rot=(2, 0, -3)); man(r, 'old', (3.5, .2, 0), -12, mo(ST(.16), u, (1.2,)), rot=(-2, 0, -4)); man(r, 'gent', (-6.2, 3.4, 0), 12, ST(.1)); man(r, 'nan', (6.6, 3.6, 0), -14, ST(.1), CLASP, HCL); cam((lerp(.8, -.4, z), lerp(-19, -15.5, z), 10.6), (0, 0, lerp(9.8, 10.1, z)), 36)
class C:   # at old shipwrecks, lying in the mud.
    d = (3.50, 5.95)
    def set(s, r): river(r); riverbed(r, wet=.16); wreck(r, (1.5, 31, -7.3), 52, 1.05, 17, 1); lying(r, (-26, 82, -6.9), 12, 24, 1.15, 0); lying(r, (28, 96, -7.0), -14, -22, 1.1, 1); [barrel(r, q, a) for q, a in (((-7.6, 16.5, -5.2), (90, 0, 40)), ((-10.4, 19.5, -5.3), (90, 0, -24)), ((8.6, 15, -5.2), (76, 0, 10)))]; anchor(r, (9.6, 19, -6.8), (52, 0, -24), .8)
    def act(s, r, u, t):
        fishes(r, [((x, y, float(mudz(np.array([x]), np.array([y]))[0]) + .55 + .45 * abs(math.sin(t * 9 + i * 2))), a + 12 * math.sin(t * 13 + i), q) for i, (x, y, a, q) in enumerate(((-3.0, 13.5, 14, 1.0), (1.6, 11.6, 190, 1.1), (4.6, 16, 20, 1.0)))], (.62, .60, .52))
        z = u / 2.45; cam((lerp(-5, 1.5, z), lerp(-9, -5, z), lerp(3.6, 2.6, z)), (lerp(-1, 1, z), 30, -2.4), 33)
class D:   # They ran here to be safe.
    d = (5.95, 7.72)
    def set(s, r): pr(fog=((.62, .53, .40), 24, 120, .75)); sun(r, 3.4, (-9, -11, 13), (1, .93, .80)); sky(r, SMK, 0, 95, 240); s.L = [(x, y, 1.4, q) for x, y, q in ((-9, 34, 5), (0, 40, 6.5), (9, 36, 5.5), (-5, 48, 8), (6, 50, 8))]
    def act(s, r, u, t):
        quake(r, 3.0, 0, .55); dust(r, t, s.L); falling(r, u + 1, 30, y=(14, 50)); z = u / 1.77; y = -5.0 * u
        for i, (k, x, y0, sc) in enumerate((('work', -4.6, 9, 1), ('wife', .2, 6.5, 1), ('boy', 2.9, 6.0, .66), ('gent', 6.2, 13, 1), ('maid', -1.9, 17, 1), ('old', 3.0, 21, 1))): ph = t * 10.5 + i * 1.7; ar, hh = rush(ph); man(r, k, (x, y0 + y, 0), 3 - i, mo(SCR(.25 + .2 * (i % 3)), u), ar, hh, stride(ph, 1), lean=9, lift=.35 * abs(math.sin(ph)), s=sc)
        cam((lerp(1.5, .5, z), lerp(-20, -21.5, z), 8.6), (0, 10, 8.6), 32)
class E_:   # Half an hour ago, the ground tore their city apart.
    d = (7.72, 10.88)
    def set(s, r): pr(fog=((.62, .53, .40), 34, 150, .6)); sun(r, 3.6, (-9, -11, 13), (1, .94, .82)); sky(r, SM, 0, 95, 240); disc(r, 9, 44, 5, (.80, .36, .12), 200)
    def act(s, r, u, t):
        w = 3.6 * ss(1.05, 2.5, u); quake(r, u, w, 1.); falling(r, u, 70); k = ss(.9, 2.6, u)
        q = .28 * math.sin(u * 41) * (1 - .4 * u / 3.16); z = u / 3.16; cam((lerp(-1.5, .6, z) + q, lerp(-24, -19, z), lerp(11, 15, z) + .7 * q), (q, 18, lerp(8.5, 4.2, z)), 32)
class F_:   # It hit during morning mass.
    d = (10.88, 12.72)
    def set(s, r): pr(fog=None); world((.9, .78, .6), .55); light('SUN', (-7, -12, 14), (0, 0, 0), 3.0, (1, .88, .68), .05).parent = r; [setattr(light('POINT', (0, y, 21), e=9000, col=(1, .80, .52), size=1.5), 'parent', r) for y in (4, 24, 42)]
    def act(s, r, u, t): church(r, t, .55); flock(r, t, .25, 8, (5, 42)); [man(r, k, (x + .1 * math.sin(t * 15 + i), y, 0), a, 'neutral', CLASP, HCL, rot=(0, 0, 4 * math.sin(i * 3))) for i, (k, x, y, a) in enumerate((('maid', 3.0, 0, 180), ('gent', -3.2, .4, 182), ('wife', -5.9, 1.2, 176), ('work', 5.8, 1.0, 184)))]; z = u / 1.84; q = .16 * math.sin(u * 37); cam((lerp(-1.2, .8, z) + q, lerp(-21, -14, z), lerp(13.5, 14.5, z) + q), (0, 40, lerp(13, 13.6, z)), 27)
class G_:   # The churches were full,
    d = (12.72, 13.98)
    def set(s, r): F_.set(s, r)
    def act(s, r, u, t):
        church(empty(r, (0, 2, 0)), t, .8, 0); z = u / 1.26; q = .18 * math.sin(u * 39)
        for i, (k, x, y, a) in enumerate((('maid', -2.9, 0, 8), ('gent', .4, 1.6, 0), ('nan', 3.5, -.2, -10), ('red', -6.2, 3.4, 10), ('wife', 6.6, 3.2, -10), ('old', -1.6, 5.4, 2), ('work', 2.6, 5.6, -2))): man(r, k, (x + .12 * math.sin(t * 15 + i), y, 0), a, mo(SCR(.16 + .12 * (i % 3)), u), CLASP if i in (0, 2) else DN, HCL if i in (0, 2) else HDN, rot=(-18 if i < 3 else -12, 0, 5 * math.sin(i * 2)), gaze=(0, -14))
        falling(r, u + .6, 26, 8, y=(6, 16), h=22); cam((lerp(.8, -.2, z) + q, lerp(-19, -16.5, z), 10.8 + q), (0, 0, 10.4), 35)
class H_:   # and lit with candles.
    d = (13.98, 15.42)
    def set(s, r): pr(fog=None); world((.8, .62, .45), .45); light('SUN', (-6, -11, 10), (0, 0, 2), 2.2, (1, .84, .60), .05).parent = r; box(r, (0, 9, 10), (60, .6, 50), flat('drape', (.27, .040, .035)), 1, .02); [beam(r, (x, 8.5, -5), (x, 8.5, 30), 1.1, m=flat('drape2', (.38, .060, .045)), n=8) for x in np.arange(-15, 16, 3.3)]; box(r, (0, 1.2, -1.2), (40, 9, 2.4), flat('cloth', LINC), 2, .1); box(r, (0, -3.35, -1.0), (40, .1, .5), flat('gold', GOLD), 1, .02)
    def act(s, r, u, t):
        k = ss(.55, 1.05, u) ** 2
        for i, (x, y) in enumerate(((-4.6, 1.6), (-1.7, .2), (1.6, 1.4), (4.8, .2))):
            f = k if i == 1 else .0; a = 84 * f + 4 * math.sin(t * 15 + i); e = empty(r, (x + .6 * f, y - .3, .05 + .35 * f), (0, a, 0)); v, q = lathe([(.001, 0), (1.15, 0), (1.05, .25), (.35, .55), (.28, 1.5), (.55, 1.8), (.55, 2.0), (.001, 2.0)], 30); obj('stick', np.array(v), q, flat('gold', GOLD, .3), parent=e); g = empty(e, (0, 0, 2.0)); g.scale = (1.9,) * 3; tapers(g, t, [(0, 0, 0, 1.)], 1.7)
        if u > 1.0: flames(r, [(4.3, -.5, 0, lerp(.6, 3.6, ss(1.0, 1.44, u)))], t)
        q = .07 * math.sin(u * 40); z = u / 1.44; cam((lerp(-.4, .6, z) + q, lerp(-17.5, -14.5, z), 5.2), (.3, 0, lerp(3.4, 3.0, z) + q), 34)
class I_:   # Now those candles are burning the city down.
    d = (15.42, 18.10)
    def set(s, r): river(r, SMK, ((.60, .40, .24), 50, 200, .45)); town(r, .25, rows=6, x=(-52, 52)); quay(r)
    def act(s, r, u, t): mudstrip(r); cityfire(r, t); burning(r, t, 1, 26, rows=6); z = u / 2.68; cam((lerp(-7, 5, z), lerp(-34, -27, z), 15), (0, 60, lerp(18, 20, z)), 37)
def mudstrip(r): wsea(r, 0, -1.2, -14, 44, c=(tuple(MUD2), tuple(MUD), tuple(MUD * 1.2)), foam=tuple(POOL)) if 0 else ground(r, lambda x, y: -1.2 + .3 * np.sin(x * .2 + y * .3), lambda X, Y, Z: (lambda n: np.where((n < -.22)[:, None], POOL, np.where((n > .1)[:, None], MUD, MUD2)))(noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .14, 3)), (-80, 80), (-20, 46), (300, 260), 'mud')
class J:   # But here, by the water, nothing can fall on you.
    d = (18.10, 21.10)
    def set(s, r): B.set(s, r)
    def act(s, r, u, t): cityfire(r, t, s=.9); flames(r, [(-9.5, 66, 11.5, 5), (-3.2, 72, 14, 6), (17, 68, 12, 5), (1.2, 79, 15, 5), (23, 72, 13, 6)], t); z = u / 3.0; k = ss(.5, 1.5, u); man(r, 'wife', (-1.3, 0, 0), lerp(-4, -16, k), mo(M(ST(.15), F('wry', lid_up=.3), k), u, (.9, 2.1)), [((-1.3, -1.3, -4.4), (-1, .3, -.3)), (V3((1.3, -1.1, -4.6), (1.85, -1.95, -4.15), k), (1, .2, -.4))], [(REST, aim((.5, -.5, -.6), (.2, .2, -1))), (REST, aim((.2, -.8, -.4), (-.2, .2, -1)))], rot=(lerp(0, 15, k), 0, lerp(4, -16, k)), gaze=(0, lerp(0, 8, k))); man(r, 'boy', (1.35, -1.9, 0), lerp(0, 10, k), mo(M(ST(.2), F('wry', lid_up=.4), ss(.9, 1.9, u)), u, (1.3,)), rot=(lerp(2, -14, k), 0, lerp(0, 22, k)), s=.66); man(r, 'old', (5.4, 3.5, 0), -14, mo('neutral', u, (1.1,)), rot=(0, 0, -10)); man(r, 'red', (-6.0, 4.2, 0), 14, mo('neutral', u, (1.8,)), rot=(0, 0, 12)); cam((lerp(-1.2, .8, z), lerp(-19.5, -17, z), 9.2), (0, 0, lerp(8.4, 8.6, z)), 35)
class K_:   # Then the sea comes back.
    d = (21.10, 22.66)
    def set(s, r): river(r, GREY, ((.50, .52, .48), 80, 260, .45)); riverbed(r); quayside(r); hulls(r)
    def act(s, r, u, t): z = u / 1.56; beach.flood(empty(r, (0, 0, -7)), t, lerp(92, 50, z ** 1.15), lerp(13, 17, z), ((.045, .095, .11), (.10, .18, .185), (.25, .33, .30)), (-95, 95)); q = math.sin(u * 9); man(r, 'red', (-4.6, -1.2, 0), 168, 'neutral', DN, HDN, rot=(0, 0, 6)); man(r, 'boy', (-1.4, -.6, 0), 184, 'neutral', s=.66); man(r, 'wife', (1.9, -1.4, 0), 188, 'neutral', [DN[0], ((1.1, -1.3, .2), (1, -.2, -.3))], [HDN[0], (OPEN, aim((-.5, .2, .8), (0, .9, -.3)))]); cam((lerp(2.0, .6, z), lerp(-21, -18, z), 14), (0, 40, lerp(4.5, 6.5, z)), 32)
class L_:   # So fast, that men on horses have to race it uphill.
    d = (22.66, 25.98)
    def set(s, r): pr(fog=((.56, .52, .44), 50, 190, .5)); sun(r, 3.5, (-9, -11, 13), (1, .94, .84)); sky(r, GREY, -20, 95, 240); s.sl = lambda x, y: -.16 * (np.asarray(y, float) + 10)
    def act(s, r, u, t):
        L = []; R = np.random.RandomState(9); z = u / 3.32
        for sd in (-1, 1):
            y = -8.
            while y < 90:
                w = R.uniform(8, 11); h = R.uniform(12, 17); H = house(w, 9, h + 3, WALLS[R.randint(6)], R.randint(99), .1, 1, 0); [L.append((np.stack([sd * (17.5 + v[:, 1]), y + w / 2 + v[:, 0], v[:, 2] - 3 + float(s.sl(0, y + w / 2))], 1), f, c)) for v, f, c in H]; y += w + .3
        v, f, c = joinc(L); obj('town', v, f, vcol('town', .95), c, parent=r); ground(r, lambda x, y: s.sl(x, y), lambda X, Y, Z: (lambda q: np.where((q[0] < .4)[:, None], np.array((.17, .15, .13)), np.array((.46, .41, .34)) * (.8 + .35 * np.asarray(q[1]))[:, None]))(courses(X.ravel(), Y.ravel(), 1.3, 1.9, 5, .12)), (-14, 14), (-22, 95), (400, 520), 'str', 1.3)
        yf = lerp(52, 24, z ** .9); beach.flood(empty(r, (0, 0, float(s.sl(0, yf)) - .5)), t, yf, 12.5, ((.045, .095, .11), (.10, .18, .185), (.25, .33, .30)), (-13.5, 13.5)); ph = t * 13
        for k, x, y0, p, m in (('red', -3.9, 5.0, 0, SCR(.35)), ('gent', 3.6, 12.5, 2.2, SCR(.2))): y = y0 - 2.2 * z; rider(r, (x, y, float(s.sl(0, y))), 15 if k == 'red' else 8, k, mo(m, u, (1.2,)), ph + p, 10, C=(.16, .080, .035) if k == 'red' else (.34, .30, .25), rot=(4, 0, 24 * ss(.8, 1.3, u) * (1 - ss(2.1, 2.6, u)) if k == 'gent' else -6))
        cam((lerp(7.5, 5.0, z), lerp(-21, -19.5, z), 7.2), (lerp(-.4, 0, z), 8, 9.0), 31)
class N_:   # The fire burns for five days.
    d = (25.98, 28.30)
    def set(s, r): pr(fog=((.50, .17, .06), 60, 220, .45)); sun(r, 2.3, (-9, -11, 13), (1, .62, .38), .35); sky(r, NFIRE, 0, 95, 240); town(r, .6, rows=6, x=(-52, 52)); quay(r)
    def act(s, r, u, t): wsea(r, t, 0, -14, 44, c=((.055, .035, .050), (.14, .060, .050), (.52, .20, .060)), foam=(.90, .46, .12)); cityfire(r, t, s=1.25); burning(r, t, 5, 40, rows=6, h=(4.5, 10)); embers(r, t); z = u / 2.32; cam((lerp(6, -4, z), lerp(-38, -32, z), 16), (0, 60, lerp(20, 23, z)), 37)
class O_:   # More than eight in ten buildings are gone.
    d = (28.30, 30.66)
    def set(s, r): pr(fog=((.60, .54, .44), 50, 200, .5)); sun(r, 3.6, (-9, -11, 13), (1, .95, .86)); sky(r, SM, -4, 80, 240); ground(r, lambda x, y: 7.4 * np.clip(np.floor((y + 4.6) / 9), 0, 3) + 0 * x, lambda X, Y, Z: (lambda n: np.where((n > .15)[:, None], (.58, .46, .29), (.50, .385, .24)))(noise3(np.stack([X.ravel(), Y.ravel() * .6, 0 * X.ravel()], 1), .25, 6)), (-70, 70), (-30, 120), (300, 500))
    def act(s, r, u, t): ten(r, u, t, (.05, 1.25)); z = u / 2.36; cam((lerp(-3, 2, z), lerp(-46, -42, z), 30), (0, 14, lerp(15.5, 15, z)), 36)
class P_:   # Some call it God's anger.
    d = (30.66, 32.42)
    def set(s, r): pr(fog=((.50, .43, .35), 25, 150, .7)); sun(r, 3.1, (-9, -11, 13), (1, .93, .82)); sky(r, SMK, 0, 95, 240); square(r, ((.44, .385, .32), (.36, .31, .26))); broken(r, RUI); rubble(r, 150, (-30, 30), (14, 60)); [rubble(r, 30, (sd * 9 - 3, sd * 9 + 3), (3, 12), 5 + sd, (.4, 1.3)) for sd in (-1, 1)]
    def act(s, r, u, t):
        box(r, (0, 3.5, .9), (5.5, 4.5, 1.8), flat('blk', (.42, .36, .27)), 3, .2); q = math.sin(u * 5); o = .15 + .4 * abs(math.sin(u * 7.5)); man(r, 'priest', (0, 3.5, 1.8), 0, mo(F('dread', open=o, brow_in=.5, squint=.3, lid_up=.3), u, (.8,)), [((-2.0, -.8, .9 + .3 * q), (-1, .2, -.3)), ((2.0, -.8, 1.3 + .3 * q), (1, .2, -.3))], [(OPEN, aim((-.2, -.2, 1), (.3, -1, 0))), (FIST, aim((.1, -.2, 1), (-1, 0, 0)))], rot=(-4, 0, 6 * q)); e = empty(r, (2.05, 2.55, 14.7 + .3 * q)); G = flat('gold', GOLD); beam(e, (0, 0, -1), (0, 0, 2.6), .26, m=G, n=6); beam(e, (-.9, 0, 1.5), (.9, 0, 1.5), .26, m=G, n=6)
        for k, x, y, a in (('wife', -4.0, -3.4, 155), ('old', 3.6, -3.8, 205), ('maid', -.1, -5.2, 180)): man(r, k, (x, y, -3.6), a, 'neutral', CLASP, HCL, rot=(14, 0, 0))
        z = u / 1.76; cam((lerp(1.5, -.5, z), lerp(-23, -20.5, z), 9), (0, 3, lerp(8.6, 9.2, z)), 34)
RUI = [(-24, 24, 15, 13, 1), (-7, 32, 14, 15, 2), (13, 27, 15, 11, 3), (29, 34, 16, 16, 4), (-34, 42, 18, 17, 5), (4, 48, 20, 15, 6), (22, 56, 16, 15, 7), (-16, 58, 18, 16, 8)]
def study(r):
    pr(fog=None); world((.8, .74, .66), .6); light('SUN', (-8, -11, 11), (0, 0, 4), 2.7, (1, .92, .78), .05).parent = r; box(r, (0, 9, 12), (60, .6, 34), flat('wal', (.20, .30, .27)), 1, .02)
    X = np.arange(-20, 20.1, 1.9); V = [(CUBE[0] * (1.78, .1, 1.78) + (x, 8.6, z), CUBE[1]) for x in X for z in (1, 2.9, 4.8)]; many(r, 'tile', V, flat('tile', (.80, .78, .68))); b = np.linspace(0, 2 * np.pi, 20); lines(r, [np.stack([x + k * np.cos(b), 0 * b + 8.5, z + k * np.sin(b)], 1) for x in X for z in (1, 2.9, 4.8) for k in (.30, .62)], .07, flat('blue', (.045, .13, .36)), 4); box(r, (0, 8.5, 6.1), (60, .5, .5), flat('dado', (.44, .28, .12)), 1, .03)
    box(r, (7.0, 8.6, 14), (8.4, .5, 11), flat('frame', (.46, .29, .12)), 2, .08); lit(box(r, (7.0, 8.3, 14), (7.2, .2, 9.8), glow((.78, .68, .48), 1), 1, .02)); [box(r, (7.0 + a, 8.1, 14 + c), s, flat('frame', (.46, .29, .12)), 1, .02) for a, c, s in ((0, 0, (.3, .2, 9.8)), (0, 1.6, (7.2, .2, .3)), (0, -1.8, (7.2, .2, .3)))]
class Q_:   # But one minister sends out questions.
    d = (32.42, 34.78)
    def set(s, r): study(r); box(r, (0, -2.4, 5.2), (13, 5.4, .5), flat('desk', (.34, .17, .070)), 2, .06); box(r, (0, -4.6, 2.4), (12, .4, 5.2), flat('desk2', (.25, .12, .050)), 2, .05); [(lambda e: (sheet_(e, 2.6, 3.4), script(e, np.arange(1.3, -1.4, -.34), 0, 2.0, r=.022, seed=i)))(empty(r, (x, y, 5.53 + .02 * i), (-90, 0, a))) for i, (x, y, a) in enumerate(((-5.2, -2.9, 12), (-5.4, -2.5, -8), (4.3, -2.8, -14), (4.0, -2.3, 5)))]; v, f = lathe([(.001, 0), (.7, 0), (.75, .8), (.35, 1.0), (.35, 1.1), (.001, 1.1)], 30); obj('pot', np.array(v) + (-3.0, -3.9, 5.45), f, flat('pot', (.050, .070, .11), .3), parent=r)
    def act(s, r, u, t): q = math.sin(u * 13); x = lerp(-.5, .45, (u * .8) % 1); z = u / 2.36; e = empty(r, (.2, -3.3, 5.56), (-90, 0, 4)); sheet_(e, 3.0, 3.9); script(e, np.arange(1.5, .1, -.36), 0, 2.3, r=.024, seed=8); k = ss(1.45, 1.85, u); man(r, 'mini', (0, .9, 1.7), 0, mo(F('neutral', brow_in=.22, lid_up=lerp(-.25, .2, k)), u, (.7, 1.5)), [((-.95 + .25 * x, -3.85, -5.15 + .06 * q), (-1, .3, .1)), ((1.6, -3.0, -5.6), (1, .3, .1))], [(dict(curl=(.55, .6, .7, .75), thumb=.6, spread=.02), aim((.45, -.85, -.1), (.3, .1, -1))), (REST, aim((-.35, -.9, 0), (0, 0, -1)))], rot=(lerp(18, 2, k), 0, lerp(-6, 0, k)), gaze=(0, lerp(10, 0, k))); quill(r, (-.15 + .25 * x, -4.45, 5.65), (8, -34 - 4 * q, 0), .9); cam((lerp(1.6, -.2, z), lerp(-20.5, -16.5, z), lerp(11.6, 11.2, z)), (0, 0, lerp(9.4, 10.0, z)), 34)
def page(r, rows, x=0, z=10): g = empty(r, (x, 0, z), (-4, 1, 1)); sheet_(g, 11.5, 15.5); return g
class R_:   # How long did it shake?
    d = (34.78, 36.34)
    def set(s, r): pr(fog=((.60, .54, .44), 40, 170, .6)); sun(r, 3.5, (-9, -11, 13), (1, .95, .86)); sky(r, SM, 0, 80, 200); square(r); broken(r, [(-15, 20, 14, 14, 3), (13, 24, 15, 12, 6)]); rubble(r, 70, (-22, 22), (11, 30)); e = empty(r, (7.6, 13, 0)); W = flat('bw', (.33, .20, .095)); [beam(e, (x, 0, 0), (x, 0, 13), .6, m=W, n=10) for x in (-3, 3)]; beam(e, (-3.8, 0, 13), (3.8, 0, 13), .7, m=W, n=10); v, f = lathe([(.001, 3.6), (.9, 3.5), (1.25, 2.6), (1.45, 1.0), (2.0, 0), (1.85, 0), (1.3, 1.0), (.001, 3.0)], 40); obj('bell', np.array(v) + (0, 0, 8.9), f, flat('bell', (.42, .30, .11), .3), parent=e)
    def act(s, r, u, t): k = ss(.55, .95, u); z = u / 1.56; s.p(r, u, k); cam((lerp(1.2, 0, z), lerp(-17.5, -15, z), 10.8), (0, 0, 9.4), 35)
    def p(s, r, u, k): e = man(r, 'priest', (-.6, 0, 0), 6, mo(F('neutral', brow_in=.20, lid_up=lerp(0, .5, k), open=.06 * k), u, (.6,)), [((-.85, -2.35, -3.0), (-1, .2, -.4)), (V3((.95, -2.35, -3.0), (.62, -1.50, -1.95), k), (1, .1, -.5))], [(FIST, aim((.35, -.6, .7), (.6, -.2, -.6))), (FIST, turn(aim((-.35, -.6, .7), (-.6, -.2, -.6)), aim((-.6, .1, .8), (0, .9, -.3)), k))], rot=(lerp(18, -2, k), lerp(0, 6, k), lerp(0, 14, k)), gaze=(lerp(0, 8, k), lerp(8, -8, k))); g = empty(e, (.05, -2.72, -2.3), (-62, 0, 0)); g.scale = (.82,) * 3; sheet_(g, 2.3, 3.0); h = empty(g, (0, 0, 0), (0, 0, 180)); script(h, np.arange(1.1, -1.2, -.34), 0, 1.7, r=.022)
class S_:   # Did the sea rise first, or fall?
    d = (36.34, 38.72)
    def set(s, r): pr(fog=None); world((.9, .85, .75), .7); light('SUN', (-8, -12, 12), (0, 0, 8), 2.6, (1, .94, .82), .05).parent = r; box(r, (0, 3, 10), (60, .6, 50), flat('tabl', (.30, .155, .065)), 1, .02); [box(r, (0, 2.6, z), (60, .1, .18), flat('tabl2', (.20, .10, .045)), 1, .01) for z in np.arange(-6, 30, 4.6)]
    def act(s, r, u, t):
        g = page(r, 0); I = flat('inkl', (.10, .065, .045)); script(g, (6.4, 5.7), 0, 9, r=.05); script(g, (-5.2, -5.9, -6.6), 0, 9, r=.05, seed=5); f = ss(.05, .95, u) * 1.5 - ss(1.15, 1.95, u) * 3.6; zz = .2 + f; x = np.linspace(-5, 1.2, 120); w = lambda o: np.stack([x, 0 * x - .08, zz + o + .16 * np.sin(x * 3 + t * 5 + o * 3)], 1); V = np.concatenate([w(0) + (0, .02, 0), np.stack([x, 0 * x - .06, 0 * x - 3.8], 1)]); i = np.arange(119); obj('wat', V, np.stack([i, i + 1, i + 121, i + 120], 1), flat('wat', (.16, .36, .42)), parent=g); lines(g, [w(0)], .09, flat('blu', (.035, .10, .19)), 5); lines(g, [w(-o)[10:-8] for o in (.7, 1.4) if zz - o > -3.5], .04, flat('blu2', (.62, .68, .60)), 4)
        lines(g, [np.array([(1.2, -.1, -3.8), (1.2, -.1, 1.0), (5.0, -.1, 1.0)]), np.array([(-5, -.1, -3.8), (5, -.1, -3.8)])], .09, I, 5); [lines(g, [np.array([(1.2, -.1, z), (1.9 if j % 2 else 2.3, -.1, z)])], .05, I, 4) for j, z in enumerate(np.arange(-3.3, .9, .5))]; [lines(g, [np.array([(a, -.1, 1), (a, -.1, h), (b, -.1, h + 1.0), (c, -.1, h), (c, -.1, 1)])], .07, I, 4) for a, b, c, h in ((1.9, 2.6, 3.3, 2.5), (3.5, 4.1, 4.7, 3.1))]
        for a, k, sg in ((-3.6, ss(.1, .6, u) * (1 - ss(1.0, 1.2, u)), 1), (-3.6, ss(1.25, 1.6, u), -1)):
            if k > .03: c = 3.5 if sg > 0 else 3.5; e = empty(g, (a, -.15, c)); e.scale = (k,) * 3; A_ = flat('arr', (.60, .075, .040)); beam(e, (0, 0, -1.0 * sg), (0, 0, .5 * sg), .42, m=A_, n=6); obj('tip', np.array([(-.75, 0, .35 * sg), (.75, 0, .35 * sg), (0, 0, 1.5 * sg), (0, -.2, .6 * sg)], float), np.array([(0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)]), A_, parent=e)
        z = u / 2.38; cam((lerp(.8, -.3, z), lerp(-30, -26, z), 10.2), (0, 0, 10), 42)
class T_:   # The answers helped start the science of earthquakes.
    d = (38.72, 41.62)
    def set(s, r): pr(fog=None); world((.7, .78, .85), .6); light('SUN', (-8, -12, 13), (0, 0, 8), 3.0, (1, .95, .86), .05).parent = r; box(r, (0, 14, 12), (80, .6, 50), flat('wal', (.13, .24, .27)), 1, .02); box(r, (0, 4, -.9), (80, 50, .8), flat('flo', (.36, .24, .13)), 1, .02)
    def act(s, r, u, t): seismo(r, t, u, .75); z = u / 2.9; q = .05 * math.exp(-max(0, u - .75)) * (u > .75) * math.sin(u * 45); cam((lerp(-5, 2.2, z) + q, lerp(-43, -35, z), lerp(19, 18, z)), (lerp(0, .6, z), 0, lerp(8.6, 9.6, z)), 36)
class U_:   # And his new houses?
    d = (41.62, 43.00)
    def set(s, r): pr(fog=((.66, .60, .46), 60, 220, .4)); sun(r, 3.8, (-9, -11, 13), (1, .96, .88)); sky(r, DAY, 0, 95, 240); square(r); pombal(r, 34, 5); scaffold(r, 11, 27, 29.5, 19); [box(r, (x, 14 + .4 * i, .8 + 1.3 * (i // 3)), (3.0, 1.4, 1.2), flat('sto', (.66, .57, .41)), i + 2, .08) for i, x in enumerate((-13, -9.6, -6.2, -11.2, -7.9))]
    def act(s, r, u, t): q = math.sin(u * 8); man(r, 'work', (4.5, 8, 0), 150, 'neutral', [((-1.4, -1.6, -2.4), (-1, .2, -.5)), ((1.6, -1.2, .4 + .5 * q), (1, .2, -.3))], HUP, s=.95); man(r, 'sold', (-3.4, 5, 0), 196, 'neutral', hat=(.03, .03, .042)) if 0 else man(r, 'gent', (-2.2, 6, 0), 200, 'neutral', POINT, HPT); z = u / 1.38; cam((lerp(-5, -1, z), lerp(-19, -16, z), 10), (lerp(0, 2, z), 30, 13.5), 31)
class V_:   # Soldiers stamped around a model,
    d = (43.00, 44.92)
    def set(s, r): pr(fog=((.66, .60, .46), 50, 200, .45)); sun(r, 3.8, (-9, -11, 13), (1, .96, .88)); sky(r, DAY, 0, 95, 240); square(r); pombal(r, 46, 5); box(r, (0, 3, .5), (30, 24, 1.0), flat('plat', (.50, .33, .155)), 2, .06); [box(r, (x, 3, 1.03), (.10, 24, .06), flat('plat2', (.28, .17, .075)), 1, .01) for x in np.arange(-14, 14.1, 1.55)]
    def act(s, r, u, t): s.go(r, u, t, 1); z = u / 1.92; q = .12 * abs(math.sin(t * 7.3)); cam((lerp(7, 3, z), lerp(-35, -32, z), 10 + q), (0, 2, lerp(8.0, 8.4, z)), 35)
    def go(s, r, u, t, n=1, a=None):
        w = 7.3; a = .55 * math.sin(t * w) if a is None else a; c = empty(r, (0, 4, 1.05)); cage(c, a, twist=.3 * a); ph = t * w
        for i, (x, y, yw) in enumerate(((-9.6, -3.2, 30), (-3.6, -5.6, 8), (3.4, -5.6, -8), (9.6, -3.0, -30), (-11.5, 5.5, 62), (11.5, 5.5, -62))): q = math.sin(ph); man(r, 'sold', (x, y, 1.0), yw, mo(F('neutral', brow_in=.3, squint=.2), u, (.4 + .2 * i,)), [((-1.35, -.4 + .9 * q, -4.6), (-.6, .8, -.3)), ((1.35, -.4 - .9 * q, -4.6), (.6, .8, -.3))], [(FIST, aim((.05, -.4, -1), (1, 0, 0))), (FIST, aim((-.05, -.4, -1), (-1, 0, 0)))], drill(ph), s=.86)
class W_:   # to see if it would stand.
    d = (44.92, 47.07)
    def set(s, r): V_.set(s, r)
    def act(s, r, u, t): a = 1.5 * math.sin(u * 7.3) * math.exp(-1.6 * u) ; c = empty(r, (0, 3, 1.05)); cage(c, a, twist=.25 * a); k = ss(.9, 1.3, u); [man(r, 'sold', (x, y, 1.0), yw, mo(M(F('neutral', lid_up=.5), F('wry', lid_up=.4), k), u, (.6,)), rot=(-6, 0, rz), gaze=(0, -6), s=.86) for x, y, yw, rz in ((-5.6, -5.2, 150, 10), (5.8, -5.4, -152, -10))]; z = u / 2.15; cam((lerp(4.5, -2.5, z), lerp(-30, -33, z), lerp(10.5, 11.5, z)), (0, 3, 8.8), 35)
SHOTS = [A, B, C, D, E_, F_, G_, H_, I_, J, K_, L_, N_, O_, P_, Q_, R_, S_, T_, U_, V_, W_]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
