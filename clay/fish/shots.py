"""The fish that came back, shot by shot, drawn in light afterwards (neon.py). Sources: Natural History Museum, London (Coelacanths: the fish that outdid the Loch Ness Monster); Wikipedia, Marjorie Courtenay-Latimer (22 December 1938, trawler Nerine, taxi, mortuary and cold storage refused it); Scientific American, History of Geology blog; Live Science (caves by day, about 100 years)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from deep import *
NEON = 1
DOWN = [((-1.5, -.45, -5.3), (-.6, .7, -.3)), ((1.5, -.45, -5.3), (.6, .7, -.3))]; DH = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
mo = lambda m, u, bl: blink(F(m) if isinstance(m, str) else m, u, bl)
def under(r, u, z=0, c0=(.002, .006, .030), c1=(.006, .060, .16), n=90, z0=-30, z1=8, y=40): dark(r, 2.6, (-5, -9, 14), (.70, .90, 1), (.08, .25, .60), .35, 900); tall(back(r, c0, c1, z0, z1, y, 1.0)); motes(r, n, u)
class A:   # this fish died out with the dinosaurs
    d = (0, 2.34)
    def set(s, r): dark(r, 3.0, (-8, -12, 14)); night(r, (.020, .012, .040), (.002, .003, .016), 6, 44, 60, 90)
    def act(s, r, u, t):
        k = u / 2.34; q = np.linspace(-14, 14, 160); w = 7.4 + .22 * np.sin(q * .9 + t * 1.6) + .12 * np.sin(q * 2.1 - t * 2.3); lit(lines(r, [np.stack([q, 0 * q - 1, w], 1)], .06, glow((.25, .80, 1), 1.8))); lit(lines(r, [np.stack([q, 0 * q - .9, w - .5 - j * .55 + .1 * np.sin(q + j)], 1) for j in range(3)], .018, glow((.10, .45, .9), .8)))
        o = lit(obj('sea', *grid(*np.broadcast_arrays(q[:, None], 9., np.stack([w, w * 0 - 30], 1))), glow((.003, .020, .070), 1.0), parent=r)); motes(r, 60, u, ((-8, 8), (-4, 8), (-12, 6)))
        e = empty(r, (1.2 - .5 * k, 10, 7.6), (0, 0, 14)); e.scale = (.90,) * 3; rex(e, ss(.95, 1.35, u) * (1 - .3 * ss(1.9, 2.3, u)), -5 + 9 * ss(.9, 1.3, u)); X = np.linspace(-15, 15, 60); Y = np.linspace(7, 16, 12); a, b = np.meshgrid(X, Y, indexing='ij'); p = np.stack([a.ravel(), b.ravel(), 0 * a.ravel()], 1); obj('shore', *grid(a, b, 7.7 + .25 * noise3(p, .6, 2).reshape(a.shape) - .10 * (b - 10).clip(0)), flat('shore', (.10, .060, .10)), parent=r)
        m = ss(.2, 1.9, u); P_ = np.array((17 - 12 * m, 45, 40 - 9 * m)); h, f = ico(.55, 2); lit(obj('met', h + P_, f, glow((1, .75, .35), 5), parent=r)); L = [np.stack([P_[0] + 9 * z_ * g_, 0 * z_ + 45, P_[2] + 6 * z_ * g_ + .35 * j * z_], 1) for j, g_ in ((-1, .7), (0, 1), (1, .8)) for z_ in [np.linspace(0, 1, 12)]]; lit(lines(r, L, [np.linspace(.35, .03, 12)] * 3, glow((1, .50, .15), 2.6)))
        g = empty(r, (.25 - .35 * k, -2.2, .4 + .15 * math.sin(t * 1.5)), (0, 3, 14 - 6 * k)); coel(g, t + 1, .98); cam((0, -31, 6.6), (0, 0, 6.8), 36)
class B:   # scientists were sure
    d = (2.34, 3.74)
    def set(s, r): dark(r, 2.4, (-10, -10, 9), (1, .85, .6)); wallr(r, (.030, .024, .040), 5, fl=(.035, .03, .04)); rock(empty(r, (0, 0, 9.2), (-4, 0, 0)), 10.6, 6.6); box(r, (0, 1, 4.6), (11, 3, 1.2), flat('plinth', (.12, .09, .16)), 2, .1); num(r, 'EXTINCT', (0, -.72, 4.6), 1.0, (1, .70, .30), 1.3)
    def act(s, r, u, t):
        k = u / 1.4; q = lerp(-7, 7, k); light('AREA', (q, -5, 11), (q * .7, 0, 9), 900, (1, .75, .4), 1.2).parent = r; cam((lerp(1.6, -1.2, k), lerp(-29, -26.5, k), 9.4), (0, 0, 8.6), 40)
class C:   # then somebody caught one
    d = (3.74, 5.85)
    def set(s, r): dark(r, 3.0, (-8, -10, 12)); night(r, (.006, .016, .05), n=60)
    def act(s, r, u, t):
        k = ss(.05, 1.6, u); sea(r, t, -3.2, -14, 90, 60, 22, .4); z = lerp(-8.5, -.9, k); sw = .06 * math.sin(t * 2.6); g = empty(r, (0, 0, 14), (0, math.degrees(sw), 0)); netting(g, (0, 0, z - 15), (4.6, 2.6), 13, t); lines(g, [np.array([(0, 0, 8), (0, 0, z - 15 + 13)])], .12, flat('rope', (.60, .55, .42)))
        e = empty(g, (.1, -.2, z - 15 + 5.0), (0, -52 + 5 * math.sin(t * 7), 8)); coel(e, t * 1.8, .92, 1.5, 1.0); R = np.random.RandomState(3); shoal(g, [((R.uniform(-2.2, 2.2), R.uniform(-.5, 1.6), z - 15 + R.uniform(1.0, 4.0)), (R.uniform(-60, 60), R.uniform(-70, 70), R.uniform(0, 360)), R.uniform(.9, 1.3), i % 6) for i in range(22)])
        b, f = ico(1, 1); n = 120; q = R.rand(n, 4); f_ = (q[:, 3] + u * .9) % 1; p = np.stack([(q[:, 0] - .5) * 7, (q[:, 1] - .5) * 3 - 1, z - 1 + 5 * q[:, 2] - 15 * f_ ** 2], 1); p = p[p[:, 2] > -3.4]; len(p) and lit(many(r, 'drip', [(b * (.05, .05, .13) + a, f) for a in p], glow((.35, .80, 1), 1.6))); cam((lerp(-1, .6, k), -21, lerp(1.0, 3.0, k)), (0, 0, lerp(1.0, 2.6, k)), 34)
class D:   # South Africa, December 1938: a fishing boat comes in
    d = (5.85, 10.0)
    def set(s, r): dark(r, 2.6, (-12, -12, 10), (1, .80, .55)); night(r, (.050, .018, .035), (.003, .004, .018), 0, 46, 130, 120)
    def act(s, r, u, t):
        k = u / 4.15; sea(r, t, 0, -14, 120, 90, 32, .55); R = np.random.RandomState(8)
        x = np.linspace(-90, 90, 160); h = 5.5 + 3 * np.sin(x * .05 + 1) + 1.5 * np.sin(x * .13); lit(lines(r, [np.stack([x, 0 * x + 112, h], 1)], .16, glow((.55, .25, .60), .7))); b, f = ico(1, 1); lit(many(r, 'town', [(b * R.uniform(.16, .34) + (a, 110, R.uniform(.8, 1) * 3.4 * R.rand() + .8), f) for a in R.uniform(-40, 40, 46)], glow((1, .70, .30), 2.2)))
        e = empty(r, (lerp(9.5, -.5, ss(-.25, 1.05, k)), lerp(26, 14, k), 2.5 + .25 * math.sin(t * 1.5)), (1.6 * math.sin(t * 1.2), 1.8 * math.sin(t * 1.5 + 1), lerp(26, 32, k))); trawler(e, t); cam((0, -19, lerp(5.6, 6.6, k)), (0, 14, lerp(8.8, 7.8, k)), 32)
class E_:   # Marjorie runs the tiny local museum
    d = (10.0, 12.75)
    def set(s, r):
        dark(r, 2.6, (-9, -13, 14)); wallr(r, (.040, .050, .11), 5, 30, 26); W_ = flat('cab', (.22, .11, .04)); sign(r, 'EAST LONDON MUSEUM', (0, 4.6, 18.0), 14.5, 2.2, size=1.18)
        for sg in (-1, 1):
            [box(r, (sg * 6.3, 4.2, z), (6.2, 1.6, .28), W_, 3, .05) for z in (3.4, 6.8, 10.2, 13.6)]; [box(r, (sg * 6.3 + o, 4.2, 8.5), (.28, 1.6, 10.4), W_, 4, .05) for o in (-3.1, 3.1)]
        ammonite(empty(r, (-7.6, 3.7, 11.55), (0, 0, 8)), 1.1, (.60, .36, .12)); ammonite(empty(r, (-4.9, 3.7, 7.9), (0, 0, -8)), .85, (.45, .30, .16), seed=3); q = empty(r, (5.6, 3.6, 11.2), (0, 0, 6)); q.scale = (.52,) * 3; ichskull(q); G_ = flat('glassj', (.10, .40, .38))
        for x, z, h in ((4.9, 7.0, 2.0), (6.6, 7.0, 2.5), (-8.3, 7.0, 2.3)): v, f = lathe([(.001, 0), (.6, 0), (.62, h * .75), (.42, h * .85), (.44, h), (.001, h)], 28); obj('jar', v + (x, 3.8, z), f, G_, parent=r)
        for i, x in enumerate((-7.7, -6.6, -5.4, 5.0, 6.4, 7.6)): v, f = lathe([(.02 + (.55 - .1 * j / 12) * abs(math.sin(j * 1.9)) * (1 - j / 13) + .1 * (1 - j / 13), j * .16) for j in range(14)], 24); obj('shell', v + (x, 3.7, 3.6), f, flat('shell', TINT[i]), parent=r)
    def act(s, r, u, t):
        k = ss(.1, .6, u); m = empty(r, (0, -.8, 10.3), (0, 0, lerp(-14, 0, k))); w = .35 * math.sin(u * 9) * ss(.6, .8, u) * (1 - ss(1.7, 2.0, u))
        marj(m, mo(M('neutral', F('laugh', open=.16, squint=.3, lid_up=.60, wide=.25), k), u, (.75, 2.2)), [DOWN[0], (V3(DOWN[1][0], (2.75 + w, -1.4, -.4), ss(.5, .85, u)), (1, .4, -.6))], [DH[0], (grip(REST, OPEN, ss(.5, .8, u)), turn(DH[1][1], aim((.25 + w * .5, -.2, 1), (0, -1, .2)), ss(.5, .85, u)))], rot=(0, lerp(0, 5, k), lerp(-10, 0, k)))
        cam((lerp(-1.4, .5, u / 2.75), lerp(-26, -22, u / 2.75), 10.4), (0, 0, lerp(9.8, 10.2, u / 2.75)), 37)
def heap(r, n=150, seed=5, gap=None, w=(6.4, 3.4, 4.4), kick=0):
    R = np.random.RandomState(seed); L = []
    for i in range(n):
        a, q = R.uniform(0, 6.28), R.rand() ** .6; x, y = w[0] * q * math.cos(a), w[1] * q * math.sin(a); z = w[2] * (1 - q ** 1.5) + R.uniform(-.2, .2) + .35; an = [R.uniform(-80, 80), R.uniform(-28, 28), R.uniform(0, 360)]; sc = R.uniform(1.15, 1.75); c = R.randint(6)
        if gap: dx, dz = x - gap[0], z - gap[2]; d_ = math.hypot(dx, dz); (x, z) = (x + dx / (d_ + .1) * max(0, gap[3] - d_), z + dz / (d_ + .1) * max(0, gap[3] - d_)) if y < 0 else (x, z)
        L.append(((x, y, z), an, sc, c))
    shoal(r, L)
def deckset(r): dark(r, 3.0, (-9, -12, 14), (1, .90, .75)); night(r, (.020, .020, .055), z0=2, y=70, n=80); B_ = [flat('pl%d' % i, c) for i, c in enumerate(((.11, .062, .030), (.085, .048, .026)))]; [box(r, (x, 2, -.2), (1.9, 34, .4), B_[i % 2], i, .04) for i, x in enumerate(np.arange(-15, 16, 2.0))]; lines(r, [np.array([(x, 12, z) for x in np.linspace(-16, 16, 6)]) for z in (2.0, 3.8)], .14, flat('rail', (.75, .62, .35))); [beam(r, (x, 12, 0), (x, 12, 3.9), .26, m=flat('mast', (.42, .24, .10)), n=5) for x in (-12, -6, 0, 6, 12)]
class F_:   # she looks through the pile
    d = (12.75, 14.84)
    def set(s, r): deckset(r); heap(empty(r, (.6, -2.0, 0)))
    def act(s, r, u, t):
        w = math.sin(u * 6.5); m = empty(r, (-3.0, 1.9, 9.7), (20, 0, 24)); marj(m, mo(F('neutral', squint=.35, lid_up=.5, brow_in=-.02), u, (.5, 1.5)), [((-.35 + .5 * w, -2.9, -3.4), (-1, .3, -.6)), ((1.3 - .4 * w, -3.0, -3.2), (1, .3, -.6))], [(OPEN, aim((.3, -.6, -.8), (.2, .6, -.8))), (OPEN, aim((-.1, -.6, -.8), (-.2, .6, -.8)))], rot=(14, 0, 6 + 10 * w), gaze=(8 * w, -12))
        m = empty(r, (4.6, 3.6, 10.2), (4, 0, -26)); chap(m, mo(F('wry', smile=.35), u, (1.0,)), [((-.9, -1.9, -3.1), (-1, .3, -.5)), ((1.0, -1.9, -3.3), (1, .3, -.5))], [(FIST, aim((.8, -.5, 0), (0, 0, -1))), (FIST, aim((-.8, -.5, 0), (0, 0, -1)))], coat=(.04, .07, .14), tie=None, cap=(.03, .05, .11), who=dict(age=1.0, nose=1.15, fat=.3), hcol=(.35, .32, .28), brd=(1.0, .034, 1500) if 0 else None, rot=(8, 0, 6), gaze=(-10, -10)); cam((lerp(.9, -.4, u / 2.1), lerp(-22, -19.5, u / 2.1), 10.6), (.2, 0, 7.0), 36)
class G:   # she sees one blue fin
    d = (14.84, 16.74)
    def set(s, r): deckset(r)
    def act(s, r, u, t):
        k = ss(.45, 1.15, u); g = empty(r, (0, 0, 0)); heap(g, 190, 9, (0, 0, 3.4, lerp(.6, 2.3, k)), (6.6, 3.0, 5.2)); f_ = empty(g, (.2, -2.9, 2.9), (0, lerp(-6, 0, k), 0)); fin(f_, (0, 0, 0), (.12, -.30, 1), (1, 0, 0), .95, 2.3, 11, .62, .15 * math.sin(t * 2), .40, 1); light('POINT', (.3, -4.6, 5.0), e=lerp(20, 320, k), col=(.35, .65, 1), size=.4).parent = r
        e = empty(r, (lerp(5.0, 2.2, ss(.1, .9, u)), -4.0, lerp(5.6, 4.7, ss(.1, .9, u)))); v, f, c = P.hand(side=1, skin=MJ["skin"], lines=0, **dict(grip(OPEN, dict(curl=(.22, .22, .26, .32), thumb=.2), k), dirt=0)); R_ = aim((-1, -.05, -.25), (0, .5, -1)); h_ = empty(e); h_.rotation_euler = R_.to_euler(); h_.scale = (1.35,) * 3; obj('hand', v, f, mat('skin', skin_mat), c, parent=h_); v, f = lathe([(.24, -.1), (.30, .8), (.40, 2.6), (.52, 6)], 36); obj('arm', v, f, mat('skin', skin_mat), np.tile(MJ['skin'], (len(v), 1)), parent=empty(e, (.1, 0, .02), (0, 80, 0)))
        z = ss(.2, 1.7, u); cam((lerp(.8, .2, z), lerp(-17, -12.5, z), lerp(6.4, 5.4, z)), (.2, 0, lerp(3.9, 4.0, z)), 38)
class H_:   # a fish, one and a half metres long
    d = (16.74, 18.6)
    def set(s, r): deckset(r)
    def act(s, r, u, t):
        k = ss(.0, .5, u); e = empty(r, (.2, -2.6, 4.8), (0, 0, 0)); coel(e, .4 + .12 * t, 1, .3, .25); box(r, (.2, -2.4, 2.9), (11.4, 3.0, .5), flat('crate', (.20, .11, .05)), 1, .06); [box(r, (x, -2.4, 1.4), (.7, 2.6, 2.8), flat('crate', (.20, .11, .05)), 1, .06) for x in (-4.4, 4.8)]
        a = lerp(-4.9, 5.35, ss(.35, 1.15, u)); q = a > -4.8; Y_ = glow((1, .80, .35), 1.8); q and lit(lines(r, [np.linspace((-4.9, -4.6, 1.9), (a, -4.6, 1.9), 12)] + [np.linspace((x, -4.6, 1.5), (x, -4.6, 2.3), 4) for x in (-4.9, a)], .05, Y_)); u > .95 and num(r, '1.5 metres', (.2, -4.6, .75), 1.15, (1, .80, .35), 1.6)
        m = empty(r, (.4, 2.6, 10.3), (6, 0, 0)); marj(m, mo(F('dread', open=.22, lid_up=1.0, smile=.35, brow_out=.10), u, (1.2,)), [((-1.35, -1.7, -1.1), (-1, .3, -.6)), ((1.35, -1.7, -1.1), (1, .3, -.6))], [(OPEN, aim((-.2, -.3, 1), (.3, -1, 0))), (OPEN, aim((.2, -.3, 1), (-.3, -1, 0)))], rot=(14, 0, 0), gaze=(0, -14)); cam((lerp(-.8, .5, u / 1.9), -25, 7.0), (.2, 0, 4.5), 36)
class I_:   # white spots
    d = (18.6, 19.57)
    def set(s, r): under(r, 0, n=1); s.x = 1
    def act(s, r, u, t): coel(empty(r, (0, 0, 0), (0, 0, 4)), .5 + t * .3, 1, .4, .4); motes(r, 60, u); k = u / .97; cam((lerp(-2.6, 1.2, k), -9.5, .5), (lerp(-2.0, 1.0, k), 0, .05), 44)
class J:   # and fins that look like legs
    d = (19.57, 22.0)
    def set(s, r): under(r, 0, n=1); X, Y = np.meshgrid(np.linspace(-26, 26, 120), np.linspace(-12, 36, 100), indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); obj('bed', *grid(X, Y, -5.4 + .8 * noise3(p, .22, 1).reshape(X.shape) + .25 * noise3(p, .8, 2).reshape(X.shape)), flat('bed', (.05, .06, .16)), parent=r)
    def act(s, r, u, t): k = u / 2.43; motes(r, 80, u); g = empty(r, (lerp(1.9, -.6, k), 0, .5 + .12 * math.sin(t * 2)), (0, -2, lerp(20, 32, k))); coel(g, t * 1.15, 1.0, 1.5, 1.35); cam((lerp(-2.6, -1.8, k), -17.5, lerp(-2.6, -2.0, k)), (lerp(-.5, -.8, k), 0, -.5), 40)
class K:   # she takes it away in a taxi
    d = (22.0, 23.66)
    def set(s, r): dark(r, 3.0, (-10, -13, 13), (1, .85, .65)); night(r, (.055, .022, .045), (.004, .005, .02), 2, 40, 80, 70)
    def act(s, r, u, t):
        x0 = u * 26; obj('road', np.array([(-60, -14, 0), (60, -14, 0), (60, 60, 0), (-60, 60, 0)], float), np.array([[0, 1, 2, 3]]), flat('road', (.030, .030, .05), .9), parent=r); Q = [np.array([(x, y, .05) for x in np.linspace(a, a + 5, 4)]) for y in (-8.5,) for a in ((np.arange(-60, 60, 10) + x0) % 120 - 60)]; lit(lines(r, Q, .10, glow((1, .8, .4), 1.2))); R = np.random.RandomState(4)
        for i in range(9):
            x = (i * 13 + x0 * .8) % 117 - 58; w, h = R.uniform(8, 11), R.uniform(11, 19); c = ((.10, .05, .12), (.05, .08, .14), (.12, .07, .05))[i % 3]; box(r, (x, 16, h / 2), (w, 5, h), flat('hs', c), i, .1); [lit(box(r, (x + a, 13.4, z), (1.3, .1, 1.9), glow((1, .66, .28), 1.1), 1, .05)) for a in (-w * .28, w * .28) for z in np.arange(4, h - 2, 4.4) if R.rand() < .7]
        b = .12 * math.sin(t * 17); c = empty(r, (lerp(-.6, -3.4, u / 1.66), 0, b), (0, .5 * math.sin(t * 11), 0)); c.scale = (.50,) * 3; taxi(c, -u * 900)
        e = empty(c, (12.6, 1.2, 9.4 + .3 * b), (0, 28 + 3 * math.sin(t * 9), 180 + 4)); e = empty(c, (9.4, -1.0, 9.6), (0, -14 + 2 * math.sin(t * 9), 0)); coel(e, t, .92, .4, .3) if 0 else None
        f_ = empty(c, (13.6, -.6, 9.9), (0, -7 + 2.5 * math.sin(t * 9), 6)); coel(f_, t * .5, 1.12, .6, .3); M_ = flat('rope', (.60, .55, .42)); lines(c, [np.array([(x, -4.2 + .35 * abs(q - 3) * .0 + 0, 7.4 + 0 * q) if q in (0, 6) else (x, -1.9 + 0 * q, 13.0 - .22 * abs(q - 3)) for q in range(7)]) for x in ()], .1, M_) if 0 else None
        m = empty(c, (5.9, -.4, 9.9)); m.scale = (1.30,) * 3; marj(m, mo(F('laugh', open=.12, squint=.25, lid_up=.7, wide=.2), u, (.9,)), DOWN, [(None, None), (None, None)], legs=None, rot=(0, 0, 0), gaze=(0, 0), hem=-4.9); m = empty(c, (.3, -.2, 9.9), (0, 0, 24)); m.scale = (1.30,) * 3; chap(m, mo(F('dread', open=.2, smile=-.5), u, (.5,)), DOWN, [(None, None), (None, None)], legs=None, cap=(.10, .08, .05), rot=(0, 0, 28), gaze=(16, 6)); cam((lerp(-1.5, .5, u / 1.66), -25, 7.0), (0, 0, 6.8), 34)
class L_:   # it's hot, it will rot
    d = (23.66, 25.18)
    def set(s, r): dark(r, 4.2, (3, -10, 16), (1, .75, .42), (.6, .35, .2), .35, 0); tall(back(r, (.09, .030, .020), (.030, .010, .030), 0, 34, 60, 1.0))
    def act(s, r, u, t):
        a = np.linspace(0, 2 * np.pi, 60); lit(lines(r, [np.stack([2.6 * np.cos(a) + 2.4, 0 * a + 30, 2.6 * np.sin(a) + 24.5], 1) * (1, 1, 1) * 1.0], .16, glow((1, .72, .25), 3))); v, f = ico(2.4, 4); lit(obj('sun', v + (2.4, 32, 24.5), f, glow((1, .50, .10), .9), parent=r)); lit(lines(r, [np.linspace((2.4 + (3.6 + .3 * (i % 2)) * math.cos(q), 30, 24.5 + (3.6 + .3 * (i % 2)) * math.sin(q)), (2.4 + (5.2 + .5 * math.sin(t * 6 + i)) * math.cos(q), 30, 24.5 + (5.2 + .5 * math.sin(t * 6 + i)) * math.sin(q)), 4) for i, q in enumerate(np.arange(18) * .349)], .10, glow((1, .60, .18), 2)))
        obj('road', np.array([(-60, -14, 0), (60, -14, 0), (60, 58, 0), (-60, 58, 0)], float), np.array([[0, 1, 2, 3]]), flat('road2', (.09, .045, .035), .9), parent=r); W_ = flat('crate', (.20, .11, .05)); box(r, (.6, -1.6, 3.6), (11.6, 3.4, .5), W_, 1, .06)
        for x in (-3.6, 4.8): e = empty(r, (x, -3.6, 1.7), (90, 0, 0)); q = np.linspace(0, 2 * np.pi, 40); lines(e, [np.stack([1.6 * np.cos(q), 1.6 * np.sin(q), 0 * q], 1)] + [np.linspace((0, 0, 0), (1.6 * math.cos(b), 1.6 * math.sin(b), 0), 4) for b in np.arange(8) * .785], .11, flat('mast', (.42, .24, .10)))
        coel(empty(r, (.6, -1.7, 5.4)), .7, 1, 0, .0); R = np.random.RandomState(5); q = np.linspace(0, 1, 16); lit(lines(r, [np.stack([x + .35 * np.sin(q * 8 + t * 5 + i), 0 * q - 3.4, 7.3 + 2.6 * q], 1) for i, x in enumerate((-2.6, .2, 2.8))], .035, glow((.55, .85, .25), 1.0))); b, f = ico(1, 2); lit(many(r, 'flies', [(b * (.11, .08, .08) + (.4 + 4.6 * math.sin(t * 2.1 + i * 1.7) * math.cos(i), -3.8 + .8 * math.cos(t * 3 + i), 7.6 + 1.5 * math.sin(t * 3.7 + i * 2.3)), f) for i in range(11)], glow((.75, 1, .35), 1.6)))
        k = ss(.1, .5, u); m = empty(r, (-2.6, 2.4, 10.3), (3, 0, 10)); w = .3 * math.sin(u * 13); marj(m, mo(F('tired', open=.22, brow_in=.13, lid_up=.45, smile=-.5), u, (.7,)), [((-.6, -2.2, -3.7), (-1, .3, -.5)), ((1.25 + w, -1.55, .55), (1, .2, -.6))], [(FIST, aim((.2, -.9, -.2), (0, 0, -1))), (REST, aim((-.8, -.2, .5), (0, 1, 0)))], rot=(4, 0, 8), gaze=(6, -8)); b, f = ico(1, 2); lit(many(m, 'sweat', [(b * (.045, .03, .075) + (x, -1.02 + .1 * abs(x) * 2, z - .5 * ((u * .9 + x * 3) % .6)), f) for x, z in ((-.42, .35), (.40, .15), (-.10, .62), (.62, -.05))], glow((.45, .85, 1), 1.4))); cam((lerp(1.2, .2, u / 1.5), -26, 8.6), (.6, 0, 8.6), 34)
def refuse(r, u, t, name, who_, ice=0):
    k = ss(.35, .65, u); sh = 16 * math.sin((u - .4) * 13) * ss(.4, .55, u) * (1 - ss(1.25, 1.5, u)); m = empty(r, (1.1, 1.2, 10.3), (0, 0, -6)); chap(m, mo(M('neutral', F('disgust', smile=-.7, sneer=.5, lid_up=.45), k), u, (1.05,)), [(DOWN[0]), (V3((1.3, -1.6, -3.0), (1.75, -2.8, -2.5), k), (1, .2, -.8))], [DH[0], (OPEN, turn(aim((-.2, -.7, .3), (-1, 0, 0)), aim((0, -.35, 1), (0, -1, -.2)), k))], rot=(0, 0, sh), gaze=(-6, -4), **who_)
class M_:   # the mortuary says no
    d = (25.18, 26.55); nm = 'MORTUARY'; ac = (.55, .95, .80); wc = (.035, .075, .080); ho = dict(skirt=1, coat=(.66, .68, .66), hose=(.10, .11, .13), who=dict(age=.8, nose=1.1, jaw=.9), hcol=(.30, .28, .25), seed=5)
    def set(s, r):
        dark(r, 2.8, (-9, -13, 13), (.95, 1, 1)); wallr(r, s.wc, 5, 34, 28, tiles=np.arange(1.5, 9, 1.5)); sign(r, s.nm, (0, 4.6, 16.4), 9.6, 2.4, size=1.5 if len(s.nm) < 9 else 1.2, rim=s.ac); W_ = flat('dr', tuple(np.array(s.wc) * 2.2)); box(r, (-1.9, 4.8, 6.9), (3.6, .3, 13.6), W_, 1, .05); box(r, (1.9, 4.8, 6.9), (3.6, .3, 13.6), W_, 2, .05); [lit(box(r, (x, 4.6, 10.2), (1.7, .1, 2.6), glow(s.ac, .35), 1, .05)) for x in (-1.9, 1.9)]; lines(r, [np.linspace((x, 4.3, 5.8), (x, 4.3, 7.8), 4) for x in (-.5, .5)], .10, flat('chrome', (.72, .78, .85)))
    def act(s, r, u, t):
        refuse(r, u, t, '', s.ho); m = empty(r, (-3.5, -3.6, 9.4), (0, 0, 158)); marj(m, 'neutral', DOWN, DH, rot=(lerp(-4, 14, ss(.7, 1.1, u)), 0, 0)); e = empty(r, (-.5, -5.4, 2.6), (0, 0, 0)); coel(e, .7, .62, 0, 0); box(r, (-.5, -5.2, 1.35), (7.6, 2.4, .4), flat('crate', (.20, .11, .05)), 1, .06); cam((lerp(-.6, .1, u / 1.4), lerp(-24, -22, u / 1.4), 9.6), (-.3, 0, 9.6), 36)
class N_(M_):   # the cold store says no
    d = (26.55, 28.75); nm = 'COLD STORE'; ac = (.40, .75, 1.0); wc = (.030, .055, .13); ho = dict(coat=(.10, .20, .38), hose=(.10, .09, .08), tie=None, cap=(.55, .55, .50), who=dict(age=.6, fat=.9, nose=1.0, jaw=1.1), hcol=(.14, .06, .02), seed=9)
    def set(s, r): M_.set(s, r); R = np.random.RandomState(3); v = [np.array([(x, 4.3, 15.1), (x + .02, 4.3, 15.1 - l * .5), (x, 4.3, 15.1 - l)]) for x, l in zip(np.linspace(-4.6, 4.6, 22), R.uniform(.5, 1.7, 22))]; lines(r, v, [np.linspace(.13, .01, 4)[:3]] * 22, flat('ice', (.45, .75, .95)))
    def act(s, r, u, t): M_.act(s, r, u, t); motes(r, 70, -u * 3, ((-7, 7), (-6, 4), (0, 18)), 4, .05, c=(.75, .92, 1), e=1.0)
class O_:   # so she draws it
    d = (28.75, 29.78)
    def set(s, r): dark(r, 2.6, (-9, -9, 13), (1, .88, .66)); wallr(r, (.045, .038, .085), 6, 34, 28); W_ = flat('desk', (.20, .10, .045)); box(r, (0, -1.0, 4.3), (13, 6.5, .5), W_, 1, .08); [box(r, (x, -3.6, 2.1), (.6, .6, 4.2), W_, 2, .06) for x in (-6, 6)]
    def act(s, r, u, t):
        k = lerp(.25, .93, u / 1.03); e = empty(r, (0, -1.9, 5.72), (26, 0, -4)); box(e, (0, 0, -.05), (7.8, 5.2, .08), flat('pap', (.42, .36, .25)), 1, .02); q = empty(e, (0, .3, .06), (-90, 0, 0)); tip = strokes(q, k, .034, glow((1, .84, .55), .8), .66, 1); bpy.context.view_layer.update(); T_ = np.array(q.matrix_world @ Vector(tuple(tip)))
        m = empty(r, (.3, 2.6, 9.9), (12, 0, 0)); W_ = np.array(m.matrix_world.inverted() @ Vector(tuple(T_ + (.45, .55, .95)))) if (bpy.context.view_layer.update() or 1) else 0; marj(m, mo(F('neutral', squint=.4, smile=.3, lid_up=.45), u, (.5,)), [((-1.75, -2.9, -3.9), (-1, .3, -.5)), (tuple(W_), (1, .3, -.6))], [(OPEN, aim((.3, -.9, -.2), (0, 0, -1))), (dict(curl=(.5, .52, .6, .7), thumb=.85), aim((-.3, -.75, -.5), (-.4, .3, -1)))], legs=None, rot=(20, 0, -3), gaze=(4, -16)); a = T_ + (.55, .5, 1.7); beam(r, tuple(T_), tuple(a), .15, m=flat('pencil', (.70, .42, .06)), n=5); cam((lerp(-.6, .5, u), lerp(-17.5, -16, u), 12.6), (0, 0, 7.4), 38)
class P_:   # and posts the drawing to a fish expert
    d = (29.78, 32.0)
    def set(s, r): dark(r, 3.0, (-10, -12, 13), (1, .88, .7)); night(r, (.040, .025, .070), z0=4, y=60, n=70); obj('road', np.array([(-40, -20, 0), (40, -20, 0), (40, 58, 0), (-40, 58, 0)], float), np.array([[0, 1, 2, 3]]), flat('road', (.030, .030, .05), .9), parent=r); R_ = flat('post', (.52, .025, .022), .35); v, f = lathe([(.001, 0), (2.0, 0), (2.0, .9), (1.75, 1.1), (1.7, 9.4), (2.05, 9.6), (2.1, 10.1), (1.7, 10.6), (.9, 10.95), (.001, 11.05)], 64); obj('box', v + (2.4, 0, 0), f, R_, parent=r); box(r, (2.4, -1.68, 8.3), (2.0, .16, .5), flat('slot', (.004, .004, .006)), 1, .03); box(r, (2.4, -1.70, 5.2), (1.7, .12, 2.1), flat('plate', (.70, .66, .54)), 1, .03); num(r, 'POST', (2.4, -1.85, 5.6), .72, (1, .35, .25), 1.2)
    def act(s, r, u, t):
        k = ss(.35, 1.15, u); k2 = ss(1.2, 1.45, u); m = empty(r, (-2.9, -.6, 10.2), (0, 0, 52)); W_ = V3((.8, -2.5, -2.6), (.75, -3.25, -1.0), k); marj(m, mo(M(F('neutral', brow_in=.08, lid_up=.7), F('wry', smile=.8, brow_in=.08), k2), u, (.9, 1.9)), [DOWN[0], (W_, (1, .2, -.7))], [DH[0], (dict(curl=(.42, .45, .5, .55), thumb=.75), aim((.05, -1, .02), (-1, 0, 0)))], rot=(4, 0, lerp(0, -20, k2)), gaze=(4, 0)); bpy.context.view_layer.update()
        if k2 < 1: p = np.array(m.matrix_world @ Vector(W_)); p = p + (lerp(.95, 1.9, k2), -.85 + .4 * k2, .15); e = empty(r, tuple(p), (0, 0, 0)); box(e, (0, 0, 0), (2.4 * (1 - .8 * k2), .07, 1.5), flat('env', (.62, .54, .38)), 1, .02); k2 < .1 and (lines(e, [np.linspace((-1.15, -.06, .7), (0, -.06, -.05), 4), np.linspace((1.15, -.06, .7), (0, -.06, -.05), 4)], .025, flat('ink', (.25, .12, .05))))
        cam((lerp(-1.4, .4, u / 2.2), lerp(-23, -20.5, u / 2.2), 9.4), (0, 0, 8.7), 38)
SM = dict(coat=(.055, .085, .15), hose=(.16, .12, .08), tie=(.05, .22, .20), hair=(.30, .10, .026, 1500), hcol=(.16, .085, .035), who=dict(age=.55, nose=1.12, nosew=.92, jaw=.88, chin=1.0), seed=6)
def study2(r): dark(r, 2.6, (-9, -11, 13), (1, .86, .62)); wallr(r, (.040, .034, .080), 7, 34, 28); books(empty(r, (0, 6.0, 0)), 24, 20, 6, 3); box(r, (0, -.6, 4.3), (13, 5.0, .5), flat('desk', (.20, .10, .045)), 1, .08)
class Q_:   # he can't believe it
    d = (32.0, 33.33)
    def set(s, r): study2(r)
    def act(s, r, u, t):
        k = ss(.15, .45, u); m = empty(r, (0, 2.4, 9.8 + .25 * k), (lerp(8, -2, k), 0, 0)); chap(m, mo(M(F('neutral', squint=.4), F('dread', open=.75, lid_up=1.0, brow_in=.13, brow_out=.13, smile=0), k), u, ()), [((-2.0, -2.75, -4.3), (-1, .3, -.5)), ((2.0, -2.75, -4.3), (1, .3, -.5))], [(FIST, aim((.35, -.3, 1), (1, .2, 0))), (FIST, aim((-.35, -.3, 1), (-1, .2, 0)))], legs=None, rot=(lerp(12, 0, k), 0, 0), gaze=(0, lerp(-14, -5, k)), **SM)
        e = empty(m, (0, -3.0, -3.3), (-14, 0, 0)); box(e, (0, 0, 0), (4.6, .06, 3.0), flat('pap', (.42, .36, .25)), 1, .02); strokes(empty(e, (0, -.07, .15)), 1, .024, glow((1, .74, .38), .8), .40, 1); cam((.2, lerp(-18, -14.5, u / 1.33), 10.0), (0, 0, lerp(8.8, 9.1, u / 1.33)), 40)
class R_:   # he only knows this fish from rocks
    d = (33.33, 36.1)
    def set(s, r): study2(r); rock(empty(r, (-.3, -.9, 7.0), (-14, 0, 0)), 11.4, 6.2)
    def act(s, r, u, t):
        k = ss(.9, 1.5, u); w = .22 * math.sin(u * 5); m = empty(r, (.4, 2.4, 12.3), (12, 0, -4)); chap(m, mo(M(F('neutral', brow_in=.10, lid_up=.7, open=.05), F('dread', open=.25, brow_out=.12, smile=0), k), u, (.8, 2.1)), [((-1.6, -2.1, -3.4), (-1, .3, -.5)), ((1.0 + w - 1.6 * ss(.2, 1.8, u), -3.4, -3.0 + w * .5), (1, .3, -.6))], [(REST, aim((-.2, -.9, -.4), (.6, 0, -.6))), (dict(curl=(.05, .7, .75, .8), thumb=.7), aim((-.25, -.55, -.8), (-.3, .8, -.5)))], legs=None, rot=(14, 0, 8 - 8 * k), gaze=(-6 + 6 * k, lerp(-16, 0, k)), **SM); q = lerp(-5, 5, u / 2.77); light('AREA', (q, -6, 12), (q * .6, 0, 7.6), 700, (1, .72, .35), 1.2).parent = r; z = ss(1.1, 2.5, u); cam((lerp(-1.4, .9, u / 2.77), lerp(-27, -17.5, z), lerp(11.0, 12.6, z)), (lerp(0, .3, z), 0, lerp(9.4, 10.6, z)), 38)
class S_:   # the youngest ones are 66 million years old
    d = (36.1, 39.05)
    def set(s, r):
        dark(r, 2.6, (-8, -12, 6), (1, .85, .6)); C_ = ((.05, .10, .05), (.13, .075, .035), (.09, .055, .06), (.15, .10, .05), (.06, .05, .10), (.13, .06, .035), (.08, .07, .05)); n = 200; x = np.linspace(-14, 14, n)
        for i in range(18): z0, z1 = 12 - i * 3.0, 9 - i * 3.0; h = lambda z, j: z + .35 * np.sin(x * .35 + j * 1.3) + .18 * np.sin(x * .9 + j * 2.1); Z = np.linspace(0, 1, 12)[None]; a, b = h(z0, i)[:, None], h(z1, i + 1)[:, None]; obj('lay', *grid(np.repeat(x[:, None], 12, 1), 1.2 - .55 * np.sin(np.pi * np.repeat(Z, n, 0)) ** .5, a + (b - a) * Z), flat('lay%d' % (i % 7), C_[i % 7], .9), parent=r)
        for i, (x_, z_) in enumerate(((-3.6, 4.6), (3.4, 1.0), (-2.6, -6.5), (3.8, -9.5), (-4.2, -13))): ammonite(empty(r, (x_, .35, z_), (0, i * 40, 0)), .85, AMN[i % 3], seed=i)
        strokes(empty(r, (0, .40, -20.4), (0, 4, 0)), 1, .042, s=.98)
    def act(s, r, u, t): k = ss(.0, 1.9, u); z = lerp(-1.5, -19.6, k); light('AREA', (3, -8, z + 3), (0, 0, z), 900, (1, .78, .45), 2).parent = r; cam((0, lerp(-24, -20.5, ss(1.6, 2.9, u)), z), (0, 0, z), 36)
AMN = ((.60, .36, .12), (.45, .30, .16), (.55, .22, .12))
class T:   # and this one was swimming, just days ago
    d = (39.05, 42.0)
    def set(s, r): under(r, 0, n=1)
    def act(s, r, u, t): k = u / 2.95; motes(r, 110, u); rays(r, t); g = empty(r, (lerp(3.6, -.5, k), lerp(12, -5.5, k), lerp(1.6, -.1, k)), (0, -3, lerp(30, 58, k))); coel(g, t, 1.0, 1.2, 1.1); cam((-2.2, -21, -.6), (lerp(.6, -.4, k), 0, .2), 38)
def rays(r, t, e=.10):
    m = mat('ray%s' % e, lambda: labm((.05, .38, 1), .26))
    for i in range(7): x = -11 + i * 3.4 + .6 * math.sin(t * .6 + i); w = .35 + .2 * math.sin(i * 2.3 + t); lit(obj('ray', np.array([(x - w * .4, 30, 24), (x + w * .4, 30, 24), (x + w * 2.4 + 4, 30, -26), (x - w * 2.4 + 4, 30, -26)], float), np.array([[0, 1, 2, 3]]), m, parent=r))
class U:   # he searches for a second one
    d = (42.0, 43.58)
    def set(s, r): dark(r, 2.9, (-10, -12, 13), (1, .86, .65)); wallr(r, (.055, .036, .050), 5, 34, 28); W_ = flat('plank', (.10, .055, .035)); [box(r, (x, 4.8, 13), (2.4, .3, 26), W_, i, .05) for i, x in enumerate(np.arange(-15, 16, 2.6))]
    def act(s, r, u, t):
        e = empty(r, (-1.9, 4.2, 10.4), (0, 1.5, 0)); box(e, (0, 0, 0), (6.6, .08, 8.2), flat('pap', (.42, .36, .25)), 1, .02); num(e, 'REWARD', (0, -.10, 3.0), 1.35, (1, .45, .25), 1.5); num(e, '£100', (0, -.10, -2.7), 1.9, (1, .80, .35), 1.7); strokes(empty(e, (.1, -.10, .35)), 1, .030, glow((1, .74, .38), .8), .56, 1); h = abs(math.sin(u * 9)) * (1 - ss(.75, .85, u)); W_ = (-1.7, -1.6 - .5 * h, .65); m = empty(r, (3.5, 1.4, 10.1), (0, 0, lerp(-128, -20, ss(.85, 1.25, u)))); K_ = 1 - ss(.85, 1.1, u)
        chap(m, mo(F('neutral', squint=.25, brow_in=-.05, lid_up=.6, smile=.2), u, (1.2,)), [(V3(DOWN[0][0], (-.4, -2.7 + .4 * h, 1.0), K_), (-1, .3, -.5)), DOWN[1]], [(grip(REST, FIST, K_), turn(DH[0][1], aim((0, -.8, .6), (0, -.5, -1)), K_)), DH[1]], rot=(0, 0, lerp(0, 8, 1 - K_)), **SM); cam((lerp(-1.2, .6, u / 1.58), -23, 10.4), (.4, 0, 9.8), 37)
class V_:   # it takes fourteen years
    d = (43.58, 45.8)
    def set(s, r): dark(r, 2.4, (-8, -12, 12), (.7, .85, 1)); night(r, (.006, .018, .055), (.001, .002, .012), 0, 40, 120, 160)
    def act(s, r, u, t):
        y = 1938 + int(round(14 * ss(.15, 1.45, u))); sea(r, t, 0, -14, 110, 90, 28, .35); num(r, str(y), (0, 6, 17.0), 6.2, (1, .74, .36), 1.6); a = np.linspace(0, 2 * np.pi, 50); lit(lines(r, [np.stack([2.2 * np.cos(a) - 6.2, 0 * a + 60, 2.2 * np.sin(a) + 31], 1)], .12, glow((.85, .92, 1), 1.8))) if 0 else None
        e = empty(r, (.4, 4, 1.0 + .15 * math.sin(t * 1.5)), (1.5 * math.sin(t * 1.2), 0, 12)); e.scale = (.72,) * 3; canoe(e); m = empty(e, (2.4, .2, 6.6), (0, 0, 62)); LG_ = [((-.55, -2.6, -6.2), (0, -1, 1)), ((.55, -2.6, -6.2), (0, -1, 1))]; b = .3 * math.sin(u * 8); chap(m, mo(F('neutral', squint=.3), u, (.9,)), [((-.6, -2.4, -2.2 + b), (-1, .3, -.5)), ((.6, -2.6, -2.8 - b), (1, .3, -.5))], [(FIST, aim((.2, -.9, -.2), (0, 0, -1))), (FIST, aim((-.2, -.9, -.2), (0, 0, -1)))], legs=LG_, tie=None, coat=(.42, .36, .26), hose=(.10, .16, .20), skin=(.17, .075, .040), hair=(.30, .10, .026, 1500), hcol=(.012, .009, .008), who=dict(age=.6, nosew=1.2), rot=(8, 0, 0), gaze=(0, -8)); bpy.context.view_layer.update(); p = np.array(m.matrix_world @ Vector((-.1, -3.0, -2.5))); lines(r, [np.linspace(p, (p[0] - 3.4, p[1] - 2.6, .1), 6)], .03, flat('rope', (.60, .55, .42))); v, f = ico(.32, 2); lit(obj('lamp', v + (-6.2, 0, 2.6), f, glow((1, .72, .30), 4), parent=e)); beam(e, (-6.2, 0, 0), (-6.2, 0, 2.4), .1, m=flat('mast', (.42, .24, .10)), n=5); light('POINT', (-6.2, -.4, 3.2), e=500, col=(1, .7, .35), size=.3).parent = e
        cam((0, -25, 8.6), (0, 0, lerp(9.6, 9.0, u / 2.2)), 33)
class W:   # they hide in caves all day
    d = (45.8, 48.6)
    def set(s, r): dark(r, 1.6, (-3, -14, 6), (.65, .85, 1), (.10, .22, .60), .4, 0); cave(r); light('AREA', (0, 26, 6), (0, 0, 0), 5200, (.30, .60, 1), 6).parent = r
    def act(s, r, u, t):
        k = u / 2.8; motes(r, 90, u, ((-8, 8), (-10, 20), (-11, 11)))
        for i, (x, y, z, a, sc) in enumerate(((-.6, -2, -2.4, 24, .86), (2.2, 6, 2.6, 160, .86), (-2.4, 13, 8.8, 18, .84), (1.6, 15, -5.6, 200, .84))): coel(empty(r, (x + .3 * math.sin(t * .5 + i), y, z + .22 * math.sin(t * .9 + i * 2)), (0, 4 * math.sin(t * .6 + i), a)), t * .7 + i * 2.1, sc, .8, .7)
        cam((lerp(-1.2, .8, k), lerp(-27, -23, k), lerp(1.2, .2, k)), (0, 0, .2), 34)
class X:   # they can live for about a hundred years
    d = (48.6, 51.65)
    def set(s, r): under(r, 0, c0=(.0004, .002, .010), c1=(.001, .009, .035), n=1)
    def act(s, r, u, t): k = u / 3.05; motes(r, 80, u); g = empty(r, (1.9, 0, -.4 + .08 * math.sin(t * 1.4)), (0, -2, lerp(24, 34, k))); coel(g, t * .8, 1.0, .8, .8); num(r, str(int(round(100 * ss(.35, 2.1, u)))), (0, 3, 6.6), 4.2, (1, .80, .42), 1.5); u > .2 and num(r, 'YEARS', (0, 3, 3.9), 1.25, (.60, .88, 1), 1.3); cam((lerp(-2.6, -1.9, k), lerp(-17.5, -15.5, k), .6), (lerp(-1.0, -.9, k), 0, lerp(1.7, 1.9, k)), 40)
class Y_:   # so while we called them extinct, they were down there
    d = (51.65, 54.1)
    def set(s, r): dark(r, 2.6, (-7, -12, 14), (.8, .92, 1)); night(r, (.030, .016, .045), z0=6, z1=44, y=60, n=70)
    def act(s, r, u, t):
        k = ss(.5, 2.1, u); q = np.linspace(-22, 22, 180); w = .3 * np.sin(q * .6 + t * 1.6) + .16 * np.sin(q * 1.5 - t * 2.1); lit(lines(r, [np.stack([q, 0 * q - 1, w], 1)], .08, glow((.25, .80, 1), 1.8))); lit(lines(r, [np.stack([q, 0 * q - .9, w * (1 - .1 * j) - 1.4 * j - .8], 1) for j in range(6)], .02, glow((.08, .40, .85), .7))); lit(obj('sea', *grid(*np.broadcast_arrays(q[:, None], 9., np.stack([w, w * 0 - 90], 1))), glow((.002, .012, .045), 1.0), parent=r)); motes(r, 170, u, ((-10, 10), (-4, 8), (-44, -1)))
        e = empty(r, (lerp(2.5, -1.5, u / 2.45), 2, 1.1 + .1 * math.sin(t * 2)), (0, math.sin(t * 1.5), 6)); e.scale = (.42,) * 3; trawler(e, t)
        for i, (x, z, a, sc) in enumerate(((-.8, -27.0, 12, .92), (2.0, -32.6, 168, .78), (-2.6, -36.4, 10, .70))): coel(empty(r, (x - .4 * u * (1 if i != 1 else -1), 0 + i * 1.5, z + .2 * math.sin(t + i)), (0, 3, a)), t * .9 + i * 2, sc, .9, .9)
        z = lerp(1.2, -30.4, k); cam((0, -29, z), (0, 0, z), 36)
class Z_:   # in the dark. What else are we wrong about?
    d = (54.1, 58.2)
    def set(s, r): under(r, 0, c0=(.0001, .0004, .002), c1=(.0002, .0012, .006), n=1)
    def act(s, r, u, t):
        a = ss(.0, .9, u); k = u / 4.1; motes(r, 130, u, ((-9, 9), (-12, 14), (-14, 14)))
        for i, (x, y, z, an, sc) in enumerate(((-.2, -1.5, -.6, 60, 1.0), (3.6, 8, 5.4, 48, .92), (-3.8, 10, 6.8, 66, .9), (3.4, 11, -6.8, 52, .9), (-3.6, 7, -7.6, 64, .9))):
            q = ss(i * .28, i * .28 + 1.0, u); y_ = lerp(y + 16, y, ss(-.2 + i * .1, 1.0, k)); q > .01 and coel(empty(r, (x, y_, z + .18 * math.sin(t + i * 2)), (0, -2, an)), t * .85 + i * 1.9, sc, .9, .9)
        cam((lerp(-1.2, -2.4, k), lerp(-23, -17.5, ss(.25, 1, k)), -.2), (lerp(.2, -.5, k), 0, -.3), 38)
SHOTS = [A, B, C, D, E_, F_, G, H_, I_, J, K, L_, M_, N_, O_, P_, Q_, R_, S_, T, U, V_, W, X, Y_, Z_]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
