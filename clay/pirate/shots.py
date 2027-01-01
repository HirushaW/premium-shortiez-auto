"""Your first week as a pirate, about 1720, shot by shot. Sources: Captain Charles Johnson, A General History of the Pyrates, 1724 (the articles of Bartholomew Roberts's crew: a vote for every man, no cards or dice for money, lights out at eight and drinking after that on the open deck, marooning for cheating the company, 800 pieces of eight for a lost limb); Exquemelin, The Buccaneers of America (Morgan's men on the march to Panama, January 1671, ate leather bags: sliced, beaten between stones, scraped, grilled); World History Encyclopedia (loot: tobacco, sugar, cloth, tools, the medicine chest; seamen's clothes); Royal Museums Greenwich (the flag was there to make ships give up without a fight; loot was spent, hardly ever buried)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from pirate import *
PEN = dict(curl=(.62, .60, .66, .72), thumb=.85); POINT = dict(curl=(.05, .72, .78, .82), thumb=.8)
wrist = lambda f, p=(0, 0, 0): aim(f, p)
class A:   # Sign here, and you're a pirate.
    d = (0, 1.76)
    def set(s, r): deck(r, 0, mast=-7.5, shr=5.5); sunny(r)
    def act(s, r, u, t):
        seaview(r, t); k = ss(0, .35, u); k2 = ss(.55, .85, u) * (1 - .35 * ss(1.2, 1.6, u)); m = empty(r, (0, 1.0, 10.5), (9, 0, 0)); captain(m, M('neutral', F('wry', open=.10 + .16 * abs(math.sin(u * 9)) * (u < 1.5)), .8), [((-1.55, -2.5, -4.35), (-1, .2, -.5)), ((1.25 - .2 * k2, -2.75, -2.75 - .55 * k2), (1, .3, -.5))], [(FIST, wrist((.35, -.6, -.7), (.6, .2, .6))), (PEN, wrist((-.35, -.75, -.15), (-.6, -.1, -.8)))], None, u, (1.05,), rot=(-8, 0, lerp(-7, 3, k)), gaze=(2, -2))
        cask(empty(r, (0, -3.2, 0)), 1.9, 5.0, .35); page(empty(r, (0, -3.55, 5.45), (-52, 0, 0)), 3.5, 4.7, 0, 3, .245); quill(empty(r, (.75 - .2 * k2, -2.62, 7.05 - .5 * k2), (18, 26, 10)), 3.0)
        z = u / 1.76; cam((lerp(.5, .1, z), lerp(-15.5, -14.2, z), 12.2), (0, 0, lerp(9.0, 8.9, z)), 42, 4, (0, -.4, 10.3))
class B:   # It's about 1720.
    d = (1.76, 3.45)
    def set(s, r): sunny(r, 1.1); world((.45, .62, .82), .75)
    def act(s, r, u, t):
        heaven(r, (.88, .78, .60), (.16, .40, .68), (.98, .95, .90), z0=-4, z1=70, cover=.5, e=1.0, t=t); ocean(r, -95, 95, -26, 148, t, .9, 0, c=((.012, .085, .120), (.07, .28, .30)), n=(240, 300)); sloop(empty(r, (lerp(6, 1.5, u / 1.7), 14, 1.5 + .45 * math.sin(t * 1.5)), (3 * math.sin(t * 1.1), 3 * math.sin(t * 1.5), -24)), t)
        cam((0, -34, lerp(7, 8, u)), (0, 14, 12.5), 34)
class C:   # But first, read the rules.
    d = (3.45, 5.55)
    def set(s, r): deck(r, 0, mast=None, shr=None); sunny(r)
    def act(s, r, u, t):
        seaview(r, t); z = ss(.15, 1.5, u); page(empty(r, (0, 0, 8), (-6, 0, 1.2 * math.sin(u * 2))), 5.2, 7.6, .5, 3, .36); k = ss(.55, 1.7, u); h = empty(r, (lerp(-.9, 1.5, k), -.75, lerp(8.55, 8.45, k) - 1.0)); P_ = empty(h, (0, 0, 0)); v, f, c = geo('phand', lambda: P.hand(**dict(POINT, spread=.1), side=1, skin=P.SKIN, dirt=.2, lines=0)); o = obj('hand', v * 1.25, f, mat('skin', skin_mat), c, parent=P_); o.rotation_euler = (math.radians(14), math.radians(-8), 0); o.location = (0, 0, -1.0); a, b = tubes(np.array([[(0, .02, -1.2), (.12, -.10, -2.2), (.5, -.5, -5)]]), np.array([[.30, .52, .62]]), 26); obj('slv', a, b, clothm('nvy', NAVY), parent=P_)
        cam((lerp(.6, 0, z), lerp(-15, -12.6, z), lerp(8.6, 8.3, z)), (0, 0, lerp(8.0, 8.1, z)), 46)
class D:   # No cards for money.
    d = (5.55, 6.78)
    def set(s, r): hold(r); holdlights(r); plank_table(r); [coinheap(empty(r, (x, y, 5.6)), n, .8, .22, i) for i, (x, y, n) in enumerate(((.2, -2.9, 16), (-2.9, -3.0, 9), (3.1, -2.8, 9)))]
    def act(s, r, u, t):
        holdlamp(r, t, (2.6, 3.4, 15.0)); k = ss(.35, .65, u); m = empty(r, (-2.3, .8, 10.0), (4, 0, 12)); you(m, M('wry', F('dread', open=.22, lid_up=1.0), k), u, (), [((-1.0, -2.3, -2.9), (-1, .2, -.6)), ((.55, -2.45, -2.75), (1, .3, -.7))], [(PEN, wrist((.4, -.3, .8), (.3, .8, .2))), (PEN, wrist((-.3, -.3, .9), (-.3, .8, .2)))], None, gaze=(lerp(-4, 24, k), lerp(-10, 4, k)), rot=(4, 0, lerp(-4, 10, k)))
        for i, (q, n) in enumerate((('h', 7), ('s', 5), ('d', 9), ('c', 3))): card(empty(r, (-2.2 + (i - 1.5) * .42, -2.05 - .02 * i, 8.15 - .06 * abs(i - 1.5)), (-8, (i - 1.5) * 11, 0)), q, n, 1.02, 1.5)
        n = empty(r, (2.6, 1.1, 10.1), (4, 0, -14)); mate(n, 0, M('laugh', F('dread', lid_up=.9), k), [((-.6, -2.3, -2.8), (-1, .2, -.7)), ((1.1, -2.2, -3.2), (1, .2, -.6))], [(PEN, wrist((.3, -.2, .9), (.3, .8, .2))), (REST, wrist((-.4, -.8, -.2), (0, -.2, -1)))], None, u, (), gaze=(lerp(-6, -22, k), 2), rot=(3, 0, lerp(0, -6, k)))
        for i in range(3): card(empty(r, (2.0 + (i - 1) * .42, -1.25 - .02 * i, 8.0), (-10, (i - 1) * 12, 180)), 'h', 7, 1.02, 1.5, 1)
        s_ = ss(.30, .62, u); h = empty(r, (lerp(1.0, .2, s_), lerp(-9, -3.4, s_), lerp(8.4, 6.05, s_))); v, f, c = geo('caph', lambda: P.hand(**dict(OPEN, spread=.2), side=-1, skin=P.SKIN, dirt=.1, lines=0)); o = obj('hand', v * 1.25, f, mat('skin', skin_mat), c, parent=h); o.rotation_euler = (math.radians(-78), 0, 0); a, b = tubes(np.array([[(0, -.25, 0), (0, -1.1, .06), (.5, -5, .7), (1.6, -13, 1.6)]]), np.array([[.32, .60, .72, .9]]), 26); obj('slv', a, b, clothm('crim', REDC), parent=h)
        cam((lerp(.3, 0, u), -15.5, 12.0), (0, 0, 8.6), 40, 5, (0, 0, 9.8))
class E_:   # Lights out at eight.
    d = (6.78, 7.88)
    def set(s, r): clear(); hold(r); hammock(empty(r, (4.5, 5, 11)), 9, 2.4)
    def act(s, r, u, t):
        k = ss(.62, .74, u); world((.09, .075, .07), lerp(.5, .22, k)); g = empty(r, (-1.0, -.4, 9.6)); on = 1 - k; candle(g, t, 1.9, 520 * max(on, .001), 1.5) if on > .05 else (candle(g, t, 1.9, .1, 1.5), [bpy.data.objects.remove(o) for o in list(g.children[-1].children) if o.name.startswith('flame')], [puff(r, (-1.0 + .25 * math.sin(q * 5 + u * 4), -.4, 12.7 + 2.4 * q), .18 + .5 * q, 1.3 * (1 - q), i, t) for i, q in enumerate(np.linspace(0, min(1, (u - .66) * 3), 8))])
        light('AREA', (8, -12, 12), (0, 0, 9), lerp(420, 260, k), (.45, .62, 1), 4).parent = r; light('AREA', (-9, -11, 12), (0, 0, 9), 380 * on + 5, (1, .72, .42), 4).parent = r
        m = empty(r, (1.9, 1.0, 10.4), (6, 0, 10)); j = ss(.2, .6, u); you(m, M(F('tired', lid_up=.5), F('gag', pout=1, open=.10, squint=.5), ss(.35, .55, u) * (1 - ss(.75, .9, u))), u, (.95,), [((-2.3 + .1 * j, -1.6, -1.6 + .4 * j), (-1, .2, -.8)), ((1.4, -.9, -5.0), (1, .5, -.3))], [(dict(curl=(.45, .7, .75, .8), thumb=.7), wrist((-.7, -.3, .45), (-.2, -.9, -.2))), (REST, DH[1][1])], LG, coat=None, shirt=(.55, .51, .42), chk=None, gaze=(-24, 6), rot=(2, 0, -16)); cam((.2, -14.2, 11.4), (.35, 0, 10.6), 46, 4, (.5, 0, 10.8))
class F_:   # Still thirsty? Drink up on deck. In the dark.
    d = (7.88, 11.02)
    def set(s, r): deck(r, 0, mast=-7.0, shr=4.8)
    def act(s, r, u, t):
        k = ss(1.95, 2.25, u); nightlight(r, lerp(.95, .30, k)); world((.030, .055, .13), lerp(.75, .34, k)); g = empty(r, (0, 0, 0), (0, 1.3 * math.sin(t * .85), 0)); heaven(g, (.05, .10, .20), (.006, .015, .055), (.10, .14, .24), -4, 70, cover=.35, e=lerp(.62, .22, k), t=t); ocean(g, -95, 95, 9, 148, t, .8, -9, c=((.004, .014, .034), (.020, .060, .10))); R = np.random.RandomState(3); st = R.uniform((-60, 0, 12), (60, 0, 78), (170, 3)); a, b = ico(1, 1); obj('stars', (a[None] * R.uniform(.10, .26, (170, 1, 1)) + st[:, None] + (0, 145, 0)).reshape(-1, 3), (b[None] + (np.arange(170) * len(a))[:, None, None]).reshape(-1, 3), mat('star%.1f' % k, lambda: labm((.85, .92, 1), lerp(3, .5, k))), parent=g); v, f = ico(5.0, 5); o = obj('moon', v + (22, 140, 47), f, mat('mn%.1f' % k, lambda: labm((1, .96, .84), lerp(2.6, .12, k))), parent=g); o.visible_shadow = False
        c = ss(.95, 1.35, u) * (1 - ss(1.6, 1.9, u)); m = empty(r, (-2.0, .6, 10.4), (0, 0, 14)); d_ = ss(2.3, 2.5, u); mo = M(M('wry', F('laugh', open=.15), c), F('dread', lid_up=1.1, open=.12), d_); h1 = V3((.95, -2.0, -2.7), (.62, -1.75, -1.35), c); you(m, mo, u, (.6, 2.75), [DOWN[0], (h1, (1, .2, -.7))], [DH[0], (GRIP, wrist((-.55, -.2, .8), (-.6, -.5, -.3)))], LG, gaze=(lerp(12, 20, d_) * (1 - c), 0), rot=(lerp(0, -10, c), 0, lerp(6, 14, d_)))
        n = empty(r, (2.3, 1.0, 10.5), (0, 0, -16)); h2 = V3((-.95, -2.0, -2.7), (-.62, -1.75, -1.35), c); mate(n, 1, M(M('wry', F('laugh', open=.15), c), F('dread', lid_up=1.1, open=.18), d_), [(h2, (-1, .2, -.7)), DOWN[1]], [(GRIP, wrist((.55, -.2, .8), (.6, -.5, -.3))), DH[1]], LG, u, (.9, 2.95), gaze=(lerp(-14, -22, d_) * (1 - c), 0), rot=(lerp(0, -10, c), 0, lerp(-6, -14, d_)))
        for par, h, sx in ((m, h1, -1), (n, h2, 1)): mug(empty(par, (h[0] + .42 * sx * -1 * -1, h[1] - .42, h[2] + .02), (lerp(4, 62, c) * 1, 0, 90 + 60 * sx)), 1.15)
        z = u / 3.1; cam((0, lerp(-16.5, -14.6, z), 11.2), (.1, 0, lerp(10.4, 10.6, z)), 42, 5, (0, 0, 10.5))
def crowd(r, u, t, up, moods, bl=(), look_=(0, 0), who=(0, 1, 2, 3, 4), X=(-4.6, -2.5, 4.8, 2.6, .2), Y=(1.6, 3.6, 1.8, 3.8, 5.0), Z=0, scale=1):
    for i, w in enumerate(who):
        k = up(i); m = empty(r, (X[i], Y[i], 10.35 + Z + .05 * math.sin(t * 2 + i)), (0, 0, -X[i] * 2.2)); s_ = -1 if X[i] < 0 else 1; a = V3(DOWN[0 if s_ < 0 else 1][0], (s_ * 1.75, -.55, 1.15), k); q = (grip(REST, OPEN, k), turn(DH[0 if s_ < 0 else 1][1], wrist((s_ * .12, -.1, 1), (0, -1, .1)), k)); A_ = [(a, (s_, .3, -.4)), DOWN[1]] if s_ < 0 else [DOWN[0], (a, (s_, .3, -.4))]; H = [q, DH[1]] if s_ < 0 else [DH[0], q]; mate(m, w, moods(i), A_, H, LG, u, tuple(b + .17 * i for b in bl), gaze=look_ if not callable(look_) else look_(i), rot=(0, 0, 0))
class G:   # But every man gets a vote.
    d = (11.02, 12.62)
    def set(s, r): deck(r, 0, mast=-8.5, shr=8.0); sunny(r)
    def act(s, r, u, t):
        seaview(r, t); up = lambda i: ss(.40 + .10 * ((i * 3) % 5), .72 + .10 * ((i * 3) % 5), u); crowd(r, u, t, up, lambda i: M('neutral', F(('wry', 'laugh', 'neutral', 'wry', 'laugh')[i], open=(.0, .15, .22, 0, .1)[i]), up(i)), (1.0,)); k = ss(.55, .85, u); m = empty(r, (-.6, -.6, 10.2), (0, 0, 6)); you(m, M('neutral', F('laugh', open=.14, lid_up=.8), k), u, (.35,), [DOWN[0], (V3(DOWN[1][0], (1.6, -.7, 1.0), k), (1, .3, -.4))], [DH[0], (grip(REST, OPEN, k), turn(DH[1][1], wrist((.12, -.1, 1), (0, -1, .1)), k))], LG, rot=(0, 0, lerp(-8, 6, k)), gaze=(8, 4 * k)); z = u / 1.6; cam((lerp(-.8, .3, z), lerp(-19.5, -18.2, z), 11.6), (.1, 0, 10.3), 40, 5.6, (0, 0, 10.4))
class H_:   # Even on the captain. Don't like him?
    d = (12.62, 14.68)
    def set(s, r): deck(r, 0, mast=-7.5, shr=6.0); sunny(r)
    def act(s, r, u, t):
        seaview(r, t); k = ss(.55, .85, u); k2 = ss(1.2, 1.5, u); m = empty(r, (0, 2.4, 10.8)); captain(m, M(M('wry', F('neutral', lid_up=.9), k), F('dread', open=.12, lid_up=1.0), k2), [((-1.35, -1.0, -4.5), (-1, .35, -.1)), ((1.35, -1.0, -4.5), (1, .35, -.1))], [(FIST, wrist((.7, -.2, -.5), (0, .3, 1))), (FIST, wrist((-.7, -.2, -.5), (0, .3, 1)))], LG, u, (1.0, 1.7), gaze=(lerp(0, lerp(-22, 22, ss(1.2, 1.6, u)), k), 0), rot=(0, 0, lerp(0, lerp(-14, 14, ss(1.15, 1.6, u)), k)))
        for i, (x, y, h, c, sk) in enumerate(((-2.75, -3.2, 10.2, TAN_, (.165, .078, .046)), (2.7, -3.4, 10.6, GREY, PALE_), (-1.75, -4.4, 8.5, (.10, .15, .22), (.105, .050, .031)), (1.75, -4.2, 8.3, (.52, .48, .40), (.44, .22, .13)))): q = ss(.30 + .10 * i, .62 + .10 * i, u); z = lerp(3.0, h, q) + .05 * math.sin(t * 3 + i); hand_(r, dict(curl=(.06, .04, .06, .12), thumb=.15, spread=.2), (x, y, z), (.06 * (-1) ** i, .05, 1), (0, 1, 0), (x * 1.08, y - .2, z - 5), side=1 if x > 0 else -1, skin=sk, sl=c, s=1.05, dirt=.2)
        cam((0, lerp(-15.5, -14.0, u / 2), 11.4), (0, 0, 10.7), 42, 3.6, (0, 2.0, 10.8))
class I_:   # Pick another one.
    d = (14.68, 16.1)
    def set(s, r): deck(r, 0, mast=-7.5, shr=6.0); sunny(r)
    def act(s, r, u, t):
        seaview(r, t); k = ss(.25, .60, u); m = empty(r, (-.2, .6, 10.5)); g = you(m, M(F('dread', lid_up=.95, open=.10), F('laugh', open=.20, lid_up=.85), ss(.6, .9, u)), u, (.62,), rot=(lerp(0, 3 * math.sin(max(0, u - .6) * 14) * math.exp(-max(0, u - .6) * 5), k), 0, 5), gaze=(0, lerp(18, 0, ss(.55, .75, u))), cap=None); e = empty(g, (0, 0, lerp(2.6, .03, k ** 2))); rhat(e, (.022, .018, .017), 1.95, .80, .30, (.50, .02, .02), (.55, .38, .10), (lerp(-16, -3, k), 0, 0)); im = m.matrix_world if 0 else None
        q = empty(r, (3.3, 1.9, 10.7), (0, 0, -24)); captain(q, F('shame', lid_up=.5, brow_in=.05), [DOWN[0], ((.3, -1.2, -3.6), (1, .3, -.6))], [DH[0], (FIST, wrist((-1, -.2, .3), (0, .9, 0)))], LG, u, (.9,), hat_=0, gaze=(-22, 6), rot=(4, 0, -6)); [mate(empty(r, (x, y, 10.4 + .10 * abs(math.sin(t * 7 + i))), (0, 0, -x * 4)), i, F('laugh', open=.3), [((-1.75, -.6, .9), (-1, .3, -.5)), ((1.75, -.6, .9), (1, .3, -.5))], [(FIST, wrist((-.1, -.1, 1), (0, -1, .1))), (FIST, wrist((.1, -.1, 1), (0, -1, .1)))], LG, u) for i, x, y in ((1, -3.9, 2.6), (4, -1.3, 5.2), (2, 1.7, 5.6))]
        cam((lerp(-.3, .2, u), lerp(-16, -14.8, u / 1.4), 11.4), (.1, 0, 10.6), 42, 4.2, (0, 0, 10.6))
class J_:   # Lunch is ship's biscuit.
    d = (16.1, 17.75)
    def set(s, r): hold(r); holdlights(r, 1.1); plank_table(r); [cask(empty(r, (x, 6.2, 0)), 1.5, 4.6) for x in (-6.4, 6.8)]; v, f = lathe([(.001, .05), (1.15, .05), (1.35, .16), (1.40, .22), (1.1, .13), (.001, .11)], 60); obj('plate', v + (-2.3, -2.6, 5.6), f, mat('pewter', lambda: Mat('pewter', (.32, .33, .34), rough=.35, metal=1).m), parent=r); [biscuit(empty(r, (-2.3 + .3 * i, -2.6 + .2 * (i % 2), 5.80 + .18 * i), (4 * i, 5 - 6 * i, 40 * i)), .62) for i in range(3)]; mug(empty(r, (2.9, -2.6, 5.6), (0, 0, -40)), 1.2)
    def act(s, r, u, t):
        holdlamp(r, t, (3.6, 3.0, 15.0)); k = ss(.15, .55, u); kn = max(0, math.sin((u - .8) * 16)) * (.8 < u < 1.4); m = empty(r, (0, .6, 10.2), (3, 0, 0)); h = V3((.7, -2.3, -3.3), (.72, -2.25, -2.55), k); you(m, M('neutral', F('tired', lid_up=.62, asym=.6, brow_out=.06), ss(.8, 1.1, u)), u, (.7,), [((-.75, -2.2, -2.75 + .1 * kn), (-1, .2, -.7)), (h, (1, .2, -.7))], [(dict(curl=(.35, .8, .85, .9), thumb=.6), wrist((.75, -.35 , .3 - .5 * kn), (-.1, .2, -1))), (PEN, wrist((-.45, -.25, .8), (-.75, .1, -.5)))], None, gaze=(4, -20), rot=(9, 0, 3)); biscuit(empty(m, (h[0] - .62, h[1] - .42, h[2] + .72), (84, 0, 8)), .66); cam((lerp(.6, .1, u / 1.6), lerp(-14.5, -12.6, u / 1.6), 11.0), (0, 0, lerp(8.9, 9.2, u / 1.6)), 42, 4, (0, -1, 10))
class K_:   # After a few weeks at sea, it moves.
    d = (17.75, 20.42)
    def set(s, r): plank_table(r, 5, 0, 24, 26); biscuit(empty(r, (0, 0, .5), (0, 0, 0)), 3.6, 1, 'bigb', .014); world((.10, .09, .09), .6); light('AREA', (-6, -4, 8), (0, 0, 0), 420, (1, .82, .60), 2).parent = r; light('AREA', (7, 3, 5), (0, 0, 0), 200, (.55, .72, 1), 2.5).parent = r
    def act(s, r, u, t):
        a = ss(.5, 2.6, u); e = ss(1.35, 1.75, u); weevil(empty(r, (lerp(3.3, .75, a), lerp(1.2, .35, a), .97), (0, 0, -66)), u * 13 * (u < 2.6), .92); w = ss(.9, 2.6, u); weevil(empty(r, (lerp(-2.9, -1.5, w), lerp(1.9, .9, w), .97), (0, 0, 60)), u * 12 + 2, .84)
        for i, (x, y, r_, z) in enumerate(((-.7, -.75, 40, .93), (.95, -1.35, 200, .93), (.1, 1.5, 120, .92))): q = ss(.15 + .35 * i, .8 + .35 * i, u); grub(empty(r, (x, y, lerp(z - .45, z, q)), (0, 0, r_ + 10 * math.sin(t + i))), t, .95, i)
        z = u / 2.65; cam((lerp(1.0, -.1, z), lerp(-6.0, -4.4, z), lerp(9.6, 7.6, z)), (lerp(0, .1, z), lerp(.0, .2, z), .8), 42, 3.2, (0, 0, 1))
class L_:   # It can get worse.
    d = (20.42, 21.6)
    def set(s, r): J_.set(s, r)
    def act(s, r, u, t):
        holdlamp(r, t, (3.6, 3.0, 15.0)); m = empty(r, (0, .6, 10.3)); k = ss(.2, .55, u); you(m, M(F('disgust'), F('dread', open=.14, lid_up=1.05, brow_in=.12), k), u, (.12,), [((-1.3, -1.9, -4.2), (-1, .3, -.4)), ((.9, -2.1, -2.8), (1, .2, -.7))], [(REST, wrist((.5, -.7, -.1), (0, 0, -1))), (PEN, wrist((-.45, -.35, .8), (-.75, .1, -.5)))], None, gaze=(0, lerp(-20, 0, k)), rot=(lerp(8, 0, k), 0, 0)); biscuit(empty(m, (.28, -2.52, -2.1), (84, 0, 8)), .66, 1); cam((0, lerp(-11.8, -10.4, u / 1.2), 10.9), (0, 0, 10.3), 44, 3.6, (0, -.6, 10.4))
def clear(): bpy.context.scene.cycles.transparent_max_bounces = 64
def wood_(r, t, dusk=0):   # the edge of the Chagres river
    heaven(r, *(((.62, .30, .13), (.10, .13, .19), (.40, .22, .16)) if dusk else ((.70, .74, .58), (.30, .47, .48), (.86, .88, .78))), -4, 60, cover=.6, e=.45 if dusk else .8); fn = lambda p: -.4 + .12 * noise3(p, .5, 1) + .05 * noise3(p, 1.9, 2) + .05 * np.clip(p[:, 1] - 10, 0, 40); land(r, 80, 70, fn, 260, mat('earth', lambda: soilm('earth', (.135, .098, .052))), key='jung').location = (0, 22, 0); R = np.random.RandomState(6)
    for i in range(20): x = R.uniform(-30, 30); y = R.uniform(13, 40); g, v, f, c = jungle(empty(r, (x, y, .05 * max(0, y - 10) - .3), (0, 0, i * 40)), i % 4, 3.6 + 2.2 * R.rand(), ((.050, .115, .024), (.070, .14, .028), (.038, .095, .030))[i % 3]); obj('leaf', v, f, mat('leaf', leafm), c, parent=g)
    for i, (x, y, s) in enumerate(((-9.5, 9, 4.4), (10, 10, 4.8), (-15, 14, 5.2))): palm(empty(r, (x, y, -.4), (0, 0, i * 77)), i + 1, s)
def jlight(r): world((.30, .40, .34), .6); bpy.context.scene.view_settings.exposure = .8; light('SUN', (-7, -10, 15), (0, 0, 0), 2.9, (1, .88, .64), .08).parent = r; light('AREA', (8, -12, 9), (0, 0, 8), 520, (.66, .86, .74), 5).parent = r
def bucc(par, i, mood, arms, hands, legs=LG, u=0, bl=(), **hk):   # one of Morgan's men, thin and ragged
    w = (dict(shirt=(.40, .35, .26), chk=None, who=dict(nose=1.1, jaw=.8, age=1.2, cheek=1.2), hcol=(.16, .075, .028), brd=(.8, 1000), skin=(.52, .27, .16), cap='hat', capc=(.11, .075, .04), hair=(1.9, .15, .036, 1300)), dict(shirt=(.25, .22, .17), chk=None, who=dict(nose=.95, nosew=1.2, jaw=.85, age=1.), hcol=(.012, .009, .008), hair=(.40, .16, .030, 900), skin=(.150, .070, .042), cap=None, iris=(.05, .03, .018)), dict(shirt=(.46, .42, .33), chk=None, who=dict(nose=1.2, jaw=.82, age=1.4), hcol=(.30, .27, .22), brd=(1.0, 1100), skin=(.58, .32, .21), cap='knit', capc=(.20, .11, .06), hair=(1.9, .15, .036, 1200)))[i]
    return sailor(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, hands, legs, coat=None, ker=None, hose=(.30, .24, .15), seed=i + 1, fat=-.45, headkw=hk, dirt=.45, queue=0, **w)
class M_:   # In 1671, Henry Morgan's starving men ate leather bags.
    d = (21.6, 26.0)
    def set(s, r): wood_(r, 0); jlight(r)
    def act(s, r, u, t):
        k = ss(2.9, 3.4, u); k2 = ss(3.5, 3.9, u); m = empty(r, (-.3, .6, 10.35 + .03 * math.sin(u * 2)), (2, 0, 6)); h = [((-.95, -2.1, lerp(-3.9, -2.55, k)), (-1, .2, -.6)), ((.95, -2.1, lerp(-3.9, -2.55, k)), (1, .2, -.6))]; bucc(m, 0, M(F('tired', open=.06), F('dread', lid_up=.95, open=.10), k), h, [(GRIP, wrist((.3, -.6, .5), (.6, .1, -.4))), (GRIP, wrist((-.3, -.6, .5), (-.6, .1, -.4)))], LG, u, (1.0, 2.5, 3.6), gaze=(0, lerp(lerp(0, -24, k), 2, k2)), rot=(lerp(4, lerp(14, 2, k2), k), 0, 0)); satchel(empty(m, (0, -2.45, h[0][0][2] + .62), (4, 3 * math.sin(u * 2), 0)), 1.05)
        for i, x, y, a in ((1, -3.9, 3.0, 14), (2, 3.6, 2.6, -14)): n = empty(r, (x, y, 10.2 + .03 * math.sin(u * 2 + i))); n.rotation_euler = (math.radians(3), 0, math.radians(a)); bucc(n, i, M('tired', F('dread', lid_up=.8), k), [((-.35, -1.05, -4.2), (-1, .3, -.4)) if i == 1 else DOWN[0], ((.35, -1.05, -4.2), (1, .3, -.4)) if i == 2 else DOWN[1]], [(REST, wrist((.9, -.1, -.2), (0, 1, 0))) if i == 1 else DH[0], (REST, wrist((-.9, -.1, -.2), (0, 1, 0))) if i == 2 else DH[1]], LG, u, (1.6 + i * .4, 3.2), gaze=(-a * 1.3 * k, -8 * k), rot=(5, 0, a * .3))
        z = ss(0, 4.4, u); cam((lerp(-1.6, .2, z), lerp(-21, -14.6, z), lerp(10.5, 11.0, z)), (0, 0, lerp(8.9, 9.4, z)), 40, 5, (0, 0, 10))
def rockbase(r):
    fl = lambda p: .10 * noise3(p, .6, 1) + .05 * noise3(p, 2.2, 2); land(r, 34, 30, fl, 200, mat('earth', lambda: soilm('earth', (.135, .098, .052))), key='rb'); v, f = block((7.6, 5.8, 2.2), 4, 40, .8, .16); obj('stone', v + (0, 0, .9), f, mat('rockb', lambda: rockm('rockb', (.27, .26, .235))), parent=r); R = np.random.RandomState(2)
    [palm(empty(r, (x, y, -.6), (0, 0, a)), i + 1, sc, 1.1) for i, (x, y, a, sc) in enumerate(((-6.5, 9.5, 20, 3.4), (6.5, 10, 100, 3.8), (0, 13, 60, 3.6)))]; n = 700; q = np.stack([R.uniform(-13, 13, n), R.uniform(-9, 13, n), R.uniform(.12, .2, n)], 1); v, f, c = leaves(q, np.stack([R.normal(0, 1, n), R.normal(0, 1, n), 0 * q[:, 0] + .1], 1), .75, .20, 3, (.16, .10, .035), (.10, .15, .035)); obj('litter', v, f, mat('leaf', leafm), c, parent=r)
    for i in range(24): a = R.uniform(0, 6.28); q = R.uniform(4.6, 9); v, f = block(tuple(R.uniform(.4, 1.3, 3)), i, 10, .2, .08); obj('peb', v + (q * math.cos(a), q * math.sin(a), .15), f, mat('rockb', lambda: rockm('rockb', (.27, .26, .235))), parent=r)
def fore(par, col, skin, k, w, e, side=1, seed=0, r0=.62):
    """A hand and forearm that come into the picture: w = wrist, e = elbow, both in par's space"""
    w, e = np.array(w, float), np.array(e, float); u = unit(w - e); g = empty(par, tuple(w)); q = (k, None)
    return g, u
def hand_(par, k, w, f, p, e, skin=P.SKIN, side=1, sl=(.40, .35, .26), dirt=.35, s=1.0):
    v, q, c = geo(('hnd', str(sorted(k.items())), skin, side), lambda: P.hand(**dict(dict(spread=.12), **k), side=side, skin=skin, dirt=dirt, lines=0)); g = empty(par, tuple(w)); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = aim(f, p).to_quaternion(); obj('hand', v * s, q, mat('skin', skin_mat), c, parent=g); w, e = np.array(w, float), np.array(e, float); d = unit(e - w); f_ = np.array(unit(np.array(f, float))); P_ = np.array([w - f_ * .05, w + d * .5, w + d * 1.1]); a, b = tubes(P_[None], np.array([[.165, .22, .27]]) * s, 20); obj('farm', a, b, mat('skin', skin_mat), np.tile(np.array(skin) * .92, (len(a), 1)), parent=par); a, b = tubes(np.array([w + d * .85, w + d * .95, w + d * 1.5, e])[None], np.array([[.36, .43, .44, .52]]) * s, 26); a = a + (.03 * noise3(a, 2.2, 3))[:, None]; obj('slv', a, b, clothm('s%s' % (sl,), sl), parent=par); return g
class N_:   # They beat them between stones,
    d = (26.0, 27.5)
    def set(s, r): rockbase(r); jlight(r); [strip(empty(r, (x, y, 2.05), (0, 0, a)), 1.8, .85, 1, i) for i, (x, y, a) in enumerate(((-2.2, .9, 20), (2.4, 1.1, -30)))]
    def act(s, r, u, t):
        ph = (u - .68) / .42; q = abs(math.sin(math.pi * ph)) ** .75; z = 2.15 + 2.0 * q; sq = max(0, 1 - q * 4); strip(empty(r, (0, -.3, 2.06), (0, 0, 8)), 3.0 * (1 + .04 * sq), 1.6, .85, 4, 0, .04); v, f = geo('hst', lambda: block((1.7, 1.35, 1.1), 9, 26, .42, .10)); obj('hst', v + (.1, -.3, z + .55), f, mat('rockb', lambda: rockm('rockb', (.27, .26, .235))), parent=r); hand_(r, dict(curl=(.42, .42, .46, .5), thumb=.45), (1.25, -.75, z + 1.25), (-.75, .2, -.62), (-.6, 0, -.8), (4.4, -2.6, z + 2.6), side=1, skin=(.52, .27, .16), s=1.25); hand_(r, dict(curl=(.2, .2, .25, .3), thumb=.3), (-2.25, -1.35, 2.42), (.85, .45, -.12), (0, 0, -1), (-5.2, -4.4, 3.6), side=-1, skin=(.52, .27, .16), s=1.2)
        if sq > 0:
            R = np.random.RandomState(int(ph * 1.0 + .5)); [obj('chip', *(lambda a: (a[0] * .05 + (.1 + R.normal(0, .8), -.9 + R.normal(0, .5), 2.3 + .5 * R.rand()), a[1]))(ico(1, 1)), mat('earth', lambda: soilm('earth', (.135, .098, .052))), parent=r) for _ in range(12)]
        cam((lerp(-.8, .2, u / 1.5), -8.0, 11.0), (.1, -.1, 2.7), 42, 4, (0, -.6, 2.6))
class O_:   # scraped off the hair,
    d = (27.5, 28.62)
    def set(s, r): rockbase(r); jlight(r)
    def act(s, r, u, t):
        k = ss(.05, .95, u); L = 3.4; x = L / 2 - L * k * .92; strip(empty(r, (0, -.2, 2.10), (0, 0, 0)), L, 1.7, 1 - k * .92, 7, 0, .03); g = empty(r, (x + .05, -1.25, 2.42), (-90, 0, 0)); e = empty(r, (x + .10, -1.55, 2.55)); e.rotation_euler = (math.radians(-84), math.radians(18), 0); knife(e, 2.3); hand_(r, GRIP, (x + .55, -2.65, 2.75), (-.35, .85, .1), (-.8, -.3, -.4), (x + 3.0, -6.0, 4.2), side=1, skin=(.52, .27, .16), s=1.2); hand_(r, dict(curl=(.15, .15, .2, .25), thumb=.3), (-2.9, -1.5, 2.5), (.9, .45, -.12), (0, 0, -1), (-5.6, -4.8, 3.8), side=-1, skin=(.52, .27, .16), s=1.2); R = np.random.RandomState(5); n = 420; p = np.stack([x - .15 - np.abs(R.normal(0, .16, n)), -.2 + R.uniform(-.85, .85, n), 2.24 + np.abs(R.normal(0, .10, n)) * (1 + 2 * k)], 1); d = unit(R.normal(0, 1, (n, 3))) * .11; v, f = tubes(np.stack([p - d, p, p + d], 1), np.full((n, 3), .010), 3); obj('fuzz', v, f, furm((.30, .155, .065)), parent=r); cam((lerp(.5, -.2, u), -7.4, 10.6), (-.1, -.4, 2.3), 46, 4, (0, -.6, 2.3))
class P_:   # and grilled them.
    d = (28.62, 29.86)
    def set(s, r): clear(); wood_(r, 0, 1); world((.16, .20, .19), .6); light('AREA', (-8, -12, 14), (0, 0, 8), 900, (1, .82, .58), 4).parent = r; light('AREA', (9, -9, 10), (0, 0, 8), 380, (.60, .82, .78), 4).parent = r
    def act(s, r, u, t):
        flames(empty(r, (0, -2.6, .6)), t, 1.35, 900); K = wm('stk', (.13, .080, .040), .8, (6, 6, .7)); [beam(r, (x, -2.6, -.3), (x, -2.6, 5.4), .24, m=K, n=8) for x in (-3.4, 3.4)]; beam(r, (-4.0, -2.6, 5.4), (4.0, -2.6, 5.4), .20, m=K, n=16); [strip(empty(r, (x, -2.6, 4.75), (90, 90, 6 * math.sin(t * 3 + i))), 1.9, .95, 0, i + 3, .75, .10) for i, x in enumerate((-2.2, -.75, .75, 2.2))]; steam(empty(r, (0, -2.0, 4.8)), t, 9, 5.5, 4, .30, (.35, 1.1))
        c = .5 + .5 * math.sin(u * 11); m = empty(r, (0, 1.4, 10.0), (4, 0, 0)); h = (.72, -1.85, -2.62 - .06 * c); bucc(m, 0, F('effort', open=.03 + .10 * c, squint=.55, cheeks=.4, lid_up=.35), [((-1.0, -1.7, -3.6), (-1, .3, -.5)), (h, (1, .1, -.8))], [(REST, wrist((.5, -.6, -.3), (0, 0, -1))), (PEN, wrist((-.75, .30, .60), (-.4, .5, -.8)))], LG, u, (.5,), gaze=(6, -10), rot=(4 + 3 * c, 0, 0)); strip(empty(m, (.10, -1.50, -1.78 - .06 * c), (80, 84, 0)), 1.3, .5, 0, 9, .8, .1); cam((lerp(-.6, .1, u), lerp(-15, -13.8, u), 9.6), (0, 0, 7.3), 42, 4.5, (0, 0, 8.6))
class Q_:   # Then, at last, a ship.
    d = (29.86, 31.27)
    def set(s, r): deck(r, 0, y0=-16, mast=None, shr=-6.8); sunny(r, 1.05)
    def act(s, r, u, t):
        g = seaview(r, t); merchant(empty(g, (lerp(17, 14, u), 84, -9.2 + .3 * math.sin(t)), (0, 1.5 * math.sin(t * 1.2), 24)), t); k = ss(.5, .85, u); m = empty(r, (-1.9, 1.6, 10.4), (0, 0, 150)); m = empty(r, (-2.2, .8, 10.4), (0, 0, 52)); you(m, M('neutral', F('laugh', open=.3, lid_up=.95), k), u, (.4,), [DOWN[0], (V3(DOWN[1][0], (1.0, -3.0, -1.0), k), (.8, .2, -.8))], [DH[0], (grip(REST, POINT, k), turn(DH[1][1], wrist((0, -1, .12), (-.3, 0, -1)), k))], LG, gaze=(10, 2), rot=(0, 0, 14)); cam((lerp(-1.2, -.4, u / 1.4), -16.5, 11.6), (1.3, 4, 10.4), 38, 6, (-1.5, 1, 10.4))
class R_:   # Up goes the black flag.
    d = (31.27, 32.87)
    def set(s, r): sunny(r, 1.1); world((.45, .60, .80), .7); M_ = wm('mst', (.40, .255, .12), .5, (5, 5, .5)); v, f = lathe([(.55, -20), (.50, 11.5), (.62, 11.6), (.62, 11.9), (.30, 12.2), (.001, 12.4)], 30); obj('mast', v + (-3.9, 3, 0), f, M_, parent=r); [rope(r, [(-3.9, 3, 8.8), (x, 6, -20)], .07) for x in (-12, -9.5, 3)]
    def act(s, r, u, t):
        heaven(r, (.86, .78, .60), (.15, .38, .67), (.98, .95, .90), -30, 60, cover=.55, e=1.0, t=t); k = ss(.0, 1.0, u); z = lerp(-9, 11.2, k); jolly(empty(r, (-3.3, 2.7, z)), 8.6, 5.9, t, .85 + .15 * k); rope(r, [(-3.35, 2.65, 11.6), (-3.35, 2.65, -20)], .05); cam((lerp(1.5, .8, k), -21, lerp(-2, 1.5, k)), (.5, 0, lerp(2.8, 7.2, k)), 36)
class S_:   # It's there to scare them, so nobody has to fight.
    d = (32.87, 35.82)
    def set(s, r): deck(r, 0, mast=7.8, shr=-7.0); sunny(r)
    def act(s, r, u, t):
        g = seaview(r, t); sloop(sc_(g, (6, 78, -5.5 + .4 * math.sin(t * 1.3)), 1.15, (0, 2 * math.sin(t * 1.2), -16)), t, 1); k = ss(.55, .85, u); k2 = ss(1.55, 1.95, u); ex = lambda i: M(F('neutral', lid_up=.8), F('dread', open=(.42, .22, .30)[i], lid_up=1.1), k)
        for i, (w, x, y, a) in enumerate(((3, -3.0, 1.6, 12), (2, 3.3, 1.8, -12))): j = ss(1.55 + .15 * i, 1.95 + .15 * i, u); m = empty(r, (x, y, 10.35 - .15 * j), (0, 0, a)); mate(m, w, ex(i + 1), [(V3(DOWN[0][0], (-1.75, -.9, .8), j), (-1, .3, -.5)), (V3(DOWN[1][0], (1.75, -.9, .8), j), (1, .3, -.5))], [(grip(REST, OPEN, j), turn(DH[0][1], wrist((-.1, -.1, 1), (0, -1, .1)), j)), (grip(REST, OPEN, j), turn(DH[1][1], wrist((.1, -.1, 1), (0, -1, .1)), j))], LG, u, (1.3 + .2 * i, 2.5), gaze=(-a * .6, 2), rot=(0, 0, 0))
        m = empty(r, (.1, -.2, 10.1)); g_ = londoner(m, blink(ex(0), u, (1.2, 2.3)), [(V3((-1.2, -1.7, -3.4), (-1.65, -1.1, .55), k2), (-1, .3, -.5)), (V3((1.2, -1.7, -3.4), (1.65, -1.1, .55), k2), (1, .3, -.5))], [(dict(grip(FIST, OPEN, k2), lines=0, dirt=.05), turn(wrist((.4, -.8, .3), (0, 0, -1)), wrist((-.1, -.1, 1), (0, -1, .1)), k2)), (dict(grip(FIST, OPEN, k2), lines=0, dirt=.05), turn(wrist((-.4, -.8, .3), (0, 0, -1)), wrist((.1, -.1, 1), (0, -1, .1)), k2))], LG, who=dict(nose=1.1, nosew=1.1, fat=.8, age=.9), hair=(1.75, .16, .036, 1400), hcol=(.42, .38, .32), skin=(.58, .32, .22), cloth=(.085, .12, .10), hose=(.18, .15, .11), band=2, cuffs=1, seed=4, fat=.5, headkw=dict(dirt=.0, gaze=(0, 2))); rhat(g_, (.030, .024, .020), 1.75, .82, .22); z = u / 2.95; cam((lerp(.8, 0, z), lerp(-18.5, -16.2, z), 11.8), (.1, 0, 10.5), 40, 6, (0, 0, 10.3))
def treasure_(r): hold(r); holdlights(r, 1.05); boards(r, -8, 8, -6, 4, .02, c=(.19, .12, .068), name='tf')
class T_:   # And the treasure? Sugar.
    d = (35.82, 37.18)
    def set(s, r): treasure_(r)
    def act(s, r, u, t):
        holdlamp(r, t, (4.0, 3.5, 15)); k = ss(.18, .55, u); hogshead(empty(r, (0, -2.2, .1))); g = empty(r, (lerp(0, 3.0, k), lerp(-2.2, -1.2, k), lerp(4.85, 5.0, k)), (0, lerp(0, 74, k), 0)); v, f = lathe([(.001, 0), (1.9, 0), (1.92, .22), (.001, .22)], 50); obj('lid', v, f, wm('chd', (.22, .13, .066), .7, (6, .6, 6)), parent=g); m = empty(r, (-.4, 1.2, 9.9), (10, 0, 0)); j = ss(.75, 1.0, u); you(m, M(M(F('laugh', open=.25, lid_up=1.0), F('neutral', lid_up=.95, open=.10), ss(.5, .7, u)), F('tired', lid_up=.5, asym=.7), j), u, (.72,), [((-1.5, -1.9, -4.0), (-1, .2, -.5)), (V3((1.3, -2.2, -4.0), (2.4, -1.7, -3.2), k), (1, .2, -.4))], [(REST, wrist((.35, -.8, -.4), (0, 0, -1))), (GRIP, wrist((.3, -.6, -.6), (-.6, 0, -.4)))], None, gaze=(0, lerp(-26, 0, j)), rot=(lerp(16, 6, j), 0, 0)); cam((lerp(.8, .2, u / 1.36), -15.0, 13.0), (0, -.4, 7.6), 40, 4.5, (0, 0, 9))
class U_:   # Cloth. Tobacco.
    d = (37.18, 38.3)
    def set(s, r): treasure_(r); chest(empty(r, (3.9, 3.0, 0), (0, 0, -20)), 0)
    def act(s, r, u, t):
        holdlamp(r, t, (4.0, 3.5, 15)); C_ = (((.40, .05, .04), None), ((.07, .13, .26), None), ((.56, .50, .38), (.09, .16, .32)), ((.13, .20, .07), None)); [bolt(empty(r, (x, y, lerp(z + 7, z, min(1, ss(.0 + .06 * i, .20 + .06 * i, u)) ** 2)), (0, 0, a)), 4.6, .72, *C_[i]) for i, (x, y, z, a) in enumerate(((-2.2, -3.0, .80, 6), (-2.4, -1.2, .80, -4), (-2.0, -2.1, 2.1, 3), (2.4, -.6, .80, -14)))]
        for i, (x, y, z, a) in enumerate(((.6, -3.6, .15, 14), (1.0, -2.4, .55, -10), (.7, -3.2, .95, 24))): q = ss(.42 + .08 * i, .62 + .08 * i, u); q > 0 and tobacco(empty(r, (x, y, lerp(z + 7, z, q ** 2)), (0, 0, a)), 13, i + 1)
        cam((lerp(-.8, .5, u), -13.0, 9.2), (.1, -1.9, 1.9), 42, 4.5, (0, -3, 1.6))
class V_:   # Even the medicine chest.
    d = (38.3, 40.26)
    def set(s, r): treasure_(r); plank_table(r, -2.4, 5.0, 10, 4.6)
    def act(s, r, u, t):
        holdlamp(r, t, (4.0, 3.5, 15)); k = ss(.25, .65, u); medchest(empty(r, (0, -2.5, 5.0)), k); m = empty(r, (0, 2.4, 10.7), (8, 0, 0)); j = ss(.8, 1.2, u); h = V3((1.0, -3.0, -3.2), (1.0, -2.6, -1.4), j); you(m, M(F('neutral', lid_up=.85), F('wry', brow_out=.09, lid_up=.75), j), u, (.75,), [((-1.9, -1.6, -3.3), (-1, .2, -.4)), (h, (1, .2, -.6))], [(GRIP, wrist((.2, -.5, -.7), (.6, 0, -.4))), (GRIP, wrist((-.5, -.25, .75), (-.6, -.4, -.4)))], None, gaze=(lerp(0, 14, j), lerp(-24, -8, j)), rot=(lerp(13, 4, j), 0, lerp(0, 6, j))); j > .02 and bottle(empty(m, (h[0] - .38, h[1] - .32, h[2] - .30)), 1.7, .30, (.03, .07, .16)); z = u / 1.96; cam((lerp(-1.2, .3, z), lerp(-14.5, -12.8, z), 12.6), (0, -.2, 8.4), 42, 4.5, (0, 0, 9.5))
class W_:   # Cheat the crew, and they leave you on an empty island.
    d = (40.26, 43.24)
    def set(s, r): sunny(r, 1.15); world((.48, .64, .82), .75); s.fn = sandbank(r, 0, 10.5, 1.5)
    def act(s, r, u, t):
        heaven(r, (.90, .84, .68), (.13, .42, .70), (.98, .96, .92), -4, 70, cover=.4, e=1.05, t=t); ocean(r, -95, 95, -34, 148, t * .8, .32, -.10, c=((.03, .20, .23), (.12, .40, .38)), n=(300, 340)); sloop(sc_(r, (lerp(8, 15, u / 3), lerp(58, 70, u / 3), 1.6), 1.0, (0, 2 * math.sin(t), 152)), t)
        k = ss(1.4, 1.8, u); wv = math.sin(u * 12) * (1 - k); z0 = float(s.fn(np.array([[-1.2, 0, 0]]))[0]); m = empty(r, (-1.2, 0, z0 + 10.35), (0, 0, lerp(150, 14, k))); a1 = V3((1.35, -.8, 1.6), DOWN[1][0], k); you(m, M(F('effort', open=.5), F('shame', open=.04, lid_up=.75, brow_in=.14), k), u, (2.15,), [(V3((-1.35 + .5 * wv, -.8, 1.6), DOWN[0][0], k), (-1, .2, -.4)), ((a1[0] + .5 * wv, a1[1], a1[2]), (1, .2, -.4))], [(grip(OPEN, REST, k), turn(wrist((.2 * wv, -.1, 1), (0, -1, 0)), DH[0][1], k)), (grip(OPEN, REST, k), turn(wrist((.2 * wv, -.1, 1), (0, -1, 0)), DH[1][1], k))], LG, gaze=(0, 0), rot=(lerp(0, 6, k), 0, 0)); bottle(empty(r, (3.6, -2.0, float(s.fn(np.array([[3.6, -2.0, 0]]))[0]) - .1), (0, 8, 0)), 1.7, .34); z = ss(0, 2.9, u); cam((lerp(2, .5, z), lerp(-23, -30, z), lerp(10.5, 13, z)), (.4, 0, lerp(8.6, 9.6, z)), 38)
class X_:   # Lose a leg, and they pay you eight hundred silver coins.
    d = (43.24, 46.95)
    def set(s, r): deck(r, 0, mast=-7.8, shr=7.0); sunny(r); cask(empty(r, (0, 2.0, 0)), 1.9, 4.2); cask(empty(r, (4.6, .4, 0)), 1.5, 4.0)
    def act(s, r, u, t):
        seaview(r, t); k = ss(1.35, 1.7, u); m = empty(r, (0, 1.4, 10.2), (0, 0, -4)); lg = [((-.85, -3.1, -9.9), (-.2, -1, .4)), ((1.05, -2.5, -9.9), (.2, -1, .4))]; you(m, M(F('tired', lid_up=.6, brow_in=.10), F('wry', lid_up=.9, brow_out=.09, open=.06), k), u, (.8, 1.35, 2.9), [((-1.5, -1.7, -4.3), (-1, .2, -.4)), ((1.2, -2.0, -3.6), (1, .2, -.4))], [(REST, wrist((.3, -.8, -.4), (0, 0, -1))), (OPEN, wrist((.2, -1, .1), (0, 0, 1)))], lg, body=dict(lap=0), gaze=(lerp(0, 24, k), lerp(-20, -14, k)), rot=(lerp(12, 6, k), 0, lerp(0, 12, k))); kn = P.elbow(np.array([-.55, .12, -5.0]), *lg[0], 2.75, 2.65); cutleg(m, kn, np.array(lg[0][0]) - kn, 3.0)
        n = int(1 + 74 * ss(1.25, 3.5, u)); C_ = [(x, y) for y in (0, .62, -.62) for x in (-.62, 0, .62, 1.0, -1.0)]
        for i, (x, y) in enumerate(C_): q = min(5 + (i * 3) % 4, max(0, n - i * 5)); (y == 0 or abs(x) < .9) and q > 0 and stack(empty(r, (4.6 + x, .4 + y, 4.0)), int(q) + (8 if i < 3 and n > 60 else 0), i)
        for i in range(8): c = (u * 2.6 + i / 8) % 1; 1.2 < u < 3.4 and cob(r, (4.6 + .5 * math.sin(i * 5), .3 + .4 * math.cos(i * 3), lerp(12, 4.6, c ** 2)), (u * 400 + i * 50, i * 40, 0), i)
        z = u / 3.7; cam((lerp(-1.8, 1.0, z), lerp(-20, -18.4, z), 11.0), (lerp(.3, 1.3, z), 0, lerp(6.4, 6.9, z)), 40, 5.5, (0, 0, 8.5))
class Y_:   # And the gold? It hardly ever got buried.
    d = (46.95, 49.42)
    def set(s, r):
        sunny(r, 1.1); world((.45, .60, .78), .7); fl = lambda p: .5 + .10 * noise3(p, .5, 1) + .02 * np.sin(p[:, 1] * 5 + noise3(p, .7, 2)) - 3.6 * np.exp(-((p[:, 0] / 4.6) ** 2 + ((p[:, 1] - .3) / 3.7) ** 2) ** 3) + .9 * np.exp(-(((p[:, 0] + 5.6) / 2.0) ** 2 + ((p[:, 1] - 1) / 2.4) ** 2)); land(r, 60, 44, fl, 330, sand_(), key='pit').location = (0, 0, 0); [palm(empty(r, (x, y, .4), (0, 0, a)), i + 2, 5.0) for i, (x, y, a) in enumerate(((-9, 12, 0), (8.5, 14, 90)))]; heaven(r, (.90, .84, .68), (.13, .42, .70), (.98, .96, .92), -4, 70, cover=.4, e=1.05); ocean(r, -95, 95, 20, 148, 0, .3, -.4, c=((.03, .20, .23), (.12, .40, .38))); g = empty(r, (4.6, 1.8, 3.2), (14, 12, 0)); spade(g, 7)
    def act(s, r, u, t):
        k = ss(.35, .75, u); g = chest(empty(r, (0, .4, -2.6), (0, 0, 4)), k); c = empty(r, (0, .4, -.55)); cp = empty(r, (0, 0, 0)); j = ss(.95, 1.5, u)
        if k > .1: v, f = ico(.33, 3); q = empty(r, (-.4 + .5 * j, .3, -2.25)); crab(q, t)
        cam((lerp(.8, 0, u / 2.4), lerp(-12.5, -10.6, u / 2.4), lerp(10.5, 11.2, u / 2.4)), (0, .6, lerp(.4, -.9, ss(.3, 1.4, u))), 40, 6, (0, .3, -1))
def crab(par, t):
    """A small beach crab, alone in the empty chest"""
    C_ = flatm('crab', (.62, .20, .055), .4); v, f = ico(1, 4); v = v * (.62, .42, .26); v = v * (1 + .05 * noise3(v, 5, 1))[:, None]; obj('crab', v + (0, 0, .42), f, C_, parent=par); L = []; R_ = []
    for s in (-1, 1):
        for i in range(4): a = math.radians(-32 + i * 26); d = np.array((s * math.cos(a), math.sin(a), 0)); w = .06 * math.sin(t * 9 + i * 1.8 + s); L.append([d * .45 + (0, 0, .40), d * .85 + (0, 0, .62 + w), d * 1.15 + (0, 0, .30 + w), d * 1.30 + (0, 0, .02 + max(0, w))]); R_.append([.08, .075, .055, .02])
        L.append([(s * .45, -.28, .42), (s * .85, -.55, .52), (s * .80, -.90, .62), (s * .62, -1.02, .66)]); R_.append([.09, .11, .17, .10]); q = .10 + .06 * math.sin(t * 6 + s); L += [[(s * .70, -.98, .66), (s * .58, -1.16, .72 + q), (s * .44, -1.25, .70 + q * .4), (s * .36, -1.28, .68)], [(s * .74, -.98, .60), (s * .62, -1.18, .56), (s * .46, -1.27, .58), (s * .36, -1.29, .62)]]; R_ += [[.10, .085, .05, .015]] * 2
        a, b = ico(.075, 3); obj('ce', a + (s * .17, -.42, .80), b, flatm('blk', (.01, .01, .012), .1), parent=par); L.append([(s * .15, -.32, .55), (s * .16, -.37, .64), (s * .165, -.40, .70), (s * .17, -.42, .76)]); R_.append([.04, .035, .035, .035])
    v, f = tubes(np.array(L, float), np.array(R_), 12); obj('claws', v, f, C_, parent=par)
class Z_:   # It got spent, in the very first port.
    d = (49.42, 52.24)
    def set(s, r): hold(r); [bpy.data.objects.remove(o) for o in [o for o in r.children if o.name.startswith(('ribs', 'side'))]]; painted = wall(empty(r, (0, 7.5, 0)), 32, 16, 5, 13, (.42, .34, .24)); holdlights(r, 1.2); plank_table(r, -2.4, 5.2, 13, 4.6); [cask(empty(r, (x, 5.6, z)), 1.4, 3.6) for x, z in ((-7, 0), (7, 0), (7, 3.7))]
    def act(s, r, u, t):
        candle(empty(r, (-4.6, -2.2, 5.2)), t, 1.5, 420); candle(empty(r, (4.9, -1.8, 5.2)), t + 2, 1.5, 420); L_ = lambda i: F('laugh', open=.28 + .22 * abs(math.sin(t * 6 + i)))
        for i, x, y, a in ((0, -4.2, 2.2, 16), (1, 4.2, 2.2, -16)): c = .5 + .5 * math.sin(t * 5 + i * 2); s_ = 1 if i == 0 else -1; h = (-1.5 * s_, -1.5, lerp(-2.2, -.4, c)); n = empty(r, (x, y, 9.9 + .1 * c), (0, 0, a)); mate(n, i, L_(i), [(h, (-1, .2, -.6)), DOWN[1]] if s_ > 0 else [DOWN[0], ((-h[0], h[1], h[2]) if s_ > 0 else h, (1, .2, -.6))], [(GRIP, wrist((.3, -.5, .8), (.8, 0, -.3))), DH[1]] if s_ > 0 else [DH[0], (GRIP, wrist((-.3, -.5, .8), (-.8, 0, -.3)))], None, u, (), rot=(-6 * c, 0, 0)); mug(empty(n, (h[0] + .42 * s_, h[1] - .35, h[2] + .15), (0, 0, 90 - 90 * s_)), 1.15)
        k = ss(1.35, 1.75, u); m = empty(r, (0, 1.6, 10.1)); you(m, M(L_(3), F('dread', lid_up=1.0, open=.10, brow_in=.13), k), u, (1.3, 2.3), [((-1.2, -2.3, -2.9), (-1, .2, -.6)), ((1.2, -2.3, -2.9), (1, .2, -.6))], [(OPEN, wrist((.3, -.9, .1), (0, 0, 1))), (OPEN, wrist((-.3, -.9, .1), (0, 0, 1)))], None, gaze=(0, lerp(4, -26, k)), rot=(lerp(-4, 12, k), 0, 0))
        for i in range(16):
            c = (u - .08 * i) / .42; s_ = -1 if i % 2 else 1; gd = i % 3 == 0
            if c <= 0: cob(r, (s_ * (.55 + .13 * (i % 4)), -1.55 - .12 * (i % 3), 7.42 + .06 * (i // 4)), (8, 5, i * 40), i, gd)
            elif c < 1.6: q = min(1, c); cob(r, (lerp(s_ * .7, s_ * (2.4 + .45 * (i % 5)), q), lerp(-1.6, -3.2 - .3 * (i % 3), q), lerp(7.4, 5.26, q) + 5.2 * q * (1 - q)), (c * 700 * (q < 1), 0, i * 40), i, gd)
        z = u / 2.8; cam((lerp(-.5, .3, z), lerp(-17.5, -15.0, z), 11.8), (0, 0, lerp(8.5, 8.9, z)), 40, 5, (0, .5, 9.6))
class END:   # So. Would you sign?
    d = (52.24, 99)
    def set(s, r): deck(r, 0, mast=-8.8, shr=7.2); sunny(r, 1, (1, .76, .50))
    def act(s, r, u, t):
        seaview(r, t, ((.98, .66, .38), (.30, .38, .58)), (1.0, .80, .60)); k = ss(.0, .45, u); m = empty(r, (0, 1.6, 10.4)); h = V3((1.3, -1.7, -3.6), (.35, -3.1, -1.75), k); you(m, F('wry', brow_out=.10, lid_up=.72, open=.10 * abs(math.sin(u * 10)) * (.4 < u < 1.0)), u, (1.55,), [((-1.35, -2.1, -3.1), (-1, .2, -.6)), (h, (1, .2, -.5))], [(GRIP, wrist((.45, -.4, .7), (.7, 0, -.4))), (PEN, wrist((-.35, -.8, .2), (-.5, -.1, -.8)))], LG, cap=None, gaze=(0, 0), rot=(2, 0, -4)); g = m.children[-1] if 0 else [o for o in m.children_recursive if o.name.startswith('head')][0].parent; rhat(g, (.022, .018, .017), 1.95, .80, .30, (.50, .02, .02), (.55, .38, .10)); quill(empty(m, (h[0] - .35, h[1] - .72, h[2] - .75), (-14, 24, 0)), 2.9); page(empty(m, (-1.75, -2.55, -2.9), (-10, 8, 10)), 2.3, 3.2, 0, 3, .165)
        [mate(empty(r, (x, y, 10.3), (0, 0, -x * 3)), i, ('wry', 'laugh', 'wry')[j], DOWN, DH, LG, u, (.8 + .3 * j,), gaze=(0, 0)) for j, (i, x, y) in enumerate(((0, -4.3, 4.4), (1, 4.0, 4.2), (3, 1.4, 6.0)))]; cam((lerp(.5, 0, u / 2.5), lerp(-15.5, -13.6, u / 2.7), 11.3), (0, 0, 10.1), 42, 4, (0, 0, 10.4))
SHOTS = [A, B, C, D, E_, F_, G, H_, I_, J_, K_, L_, M_, N_, O_, P_, Q_, R_, S_, T_, U_, V_, W_, X_, Y_, Z_, END]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
