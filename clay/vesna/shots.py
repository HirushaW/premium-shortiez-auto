"""Vesna Vulovic, shot by shot, painted in oil afterwards (oil.py). Sources: Guinness World Records; Wikipedia, Vesna Vulovic and JAT Flight 367 (26 January 1972, 10,160 m, 28 on board, mixed up with another stewardess called Vesna, three pieces, food trolley, trees and snow, villager Bruno Honke who had been a medic in the war, broken skull, back and legs, walked again after about ten months, no memory of the fall, asked to fly again and was given a desk job)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from vesna import *
SITF = [((-.66, -5.6, -5.6), (0, -.2, 1)), ((.66, -5.6, -5.6), (0, -.2, 1))]
def wreckin(s, r): dusk(r); cloudsea(r, -60, y=(-60, 240)); cabin(r); seats(r, 9.5, 5, ((0, 2), (0, 1))); light('AREA', (-9, -13, 15), (0, 1, 6), 2600, (1, .74, .50), 7).parent = r; light('AREA', (10, -10, 2), (0, 1, 5), 700, (.55, .70, 1), 7).parent = r
def pinned(r, t, mood, u=0, bl=(), shake=1, **kw):
    """Vesna sits on the cabin floor against the seats, the trolley lies across her legs"""
    m = empty(r, (.1, 3.2, 6.35), (-6, 0, 0)); g = vesna(m, mood, u, bl, kw.pop('arms', [((-1.35, -2.0, -2.05), (-1, .3, -.5)), ((1.35, -2.0, -2.05), (1, .3, -.5))]), kw.pop('hands', [(grip(REST, FIST, .2), aim((.25, -1, -.1), (0, 0, -1))), (grip(REST, FIST, .2), aim((-.25, -1, -.1), (0, 0, -1)))]), SITF, hair='blown', t=t, hem=0, **kw); j = .05 * shake * math.sin(t * 31); e = empty(r, (3.9, -1.2, 2.55 + j), (0, -90, 0)); trolley(e); return g
class A:   # this woman is falling ten thousand metres
    d = (0, 2.40)
    def set(s, r): wreckin(s, r)
    def act(s, r, u, t):
        z = u / 2.4; pinned(r, t, F('dread', open=.50, lid_up=1.0, brow_in=.24, brow_out=.10), 0, (), rot=(-4 + 2 * math.sin(t * 9), 3 * math.sin(t * 7), 6 * math.sin(t * 2.2)), gaze=(6 * math.sin(t * 3), -6)); uprush(r, t); c = cam((lerp(-1.2, .6, z), lerp(-13.0, -11.0, z), lerp(7.6, 7.2, z)), (.1, 2, 6.2), 38, roll=math.radians(8 * math.sin(t * 2.0) - 4))
class B:   # without a parachute
    d = (2.40, 3.72)
    def set(s, r): dusk(r); cloudsea(r)
    def act(s, r, u, t):
        z = u / 1.32; e = empty(r, (lerp(1.0, -.6, z), 26, lerp(5.5, -2.5, z)), (lerp(20, 62, z), lerp(-18, 24, z), lerp(50, 74, z))); e.scale = (1.5,) * 3; piece(e); scraps(r, t, 46, s=.9); cam((0, -14, 4), (0, 26, 0), 32, roll=math.radians(6))
class C:   # and she is going to live
    d = (3.72, 5.55)
    def set(s, r): wreckin(s, r)
    def act(s, r, u, t):
        z = u / 1.83; k = ss(.1, .9, u); pinned(r, t, M(F('dread', open=.30, lid_up=.7, brow_in=.2), F('neutral', lid_up=.0, lid_lo=.10, open=.03, brow_in=.07, smile=.1), k), 0, (), rot=(lerp(0, 7, k), lerp(0, 9, k), lerp(0, 8, k))); uprush(r, t, clear=1.8); cam((lerp(.7, -.1, z), lerp(-4.6, -3.7, z), 7.0), (.15, 3, 6.15), 46, roll=math.radians(5 * math.sin(t * 2)))
class D:   # she wasn't even supposed to be on this plane
    d = (5.55, 8.10)
    def set(s, r):
        vermont(r); box(r, (0, 40, -.3), (260, 160, .6), plain('apron_', (.30, .30, .31), .9), 2, .02); p = empty(r, (0, 27, 14.6), (0, 0, -32)); p.location = (30, 122, 15.0); p.scale = (7.4,) * 3; dc9(p, 1)
    def act(s, r, u, t):
        z = u / 2.55; ph = t * 6.2; x = lerp(-1.6, -.1, z); g = empty(r, (x, lerp(2.4, -.6, z), 10.3 + .10 * abs(math.sin(ph))), (2, 0, lerp(28, 24, z))); w = 1.0 * math.sin(ph); vesna(g, F('laugh', open=.14, squint=.25, lid_up=.66, smile=.9, wide=.3), u, (1.1,), [((-1.55, -.35 - .5 * w, -5.0), (-.5, .7, -.3)), ((1.6, -.25, -5.1), (.5, .7, -.3))], [(REST, aim((.05, -.25, -1), (1, 0, 0))), (FIST, aim((0, -.1, -1), (-1, 0, 0)))], [((-.50, .9 * w, -10.2 + .35 * max(0, math.cos(ph))), (0, -1, 0)), ((.50, -.9 * w, -10.2 + .35 * max(0, -math.cos(ph))), (0, -1, 0))], rot=(0, 0, -14), gaze=(-8, 2), swing=.42); case(g, (1.65, -.25, -7.1), (.9, 2.6, 1.9), (.045, .17, .19), (0, 0, 0), 3, 0)
        cam((lerp(-1.4, -.6, z), -23, 9.6), (lerp(-.6, .4, z), 2, 8.6), 37)
class E_:   # they mixed her up with another stewardess, also called Vesna
    d = (8.10, 11.95)
    def set(s, r): ward(r, (-9, 9)); light('AREA', (-9, -13, 15), (0, 0, 8), 2100, (1, .86, .68), 6).parent = r; light('AREA', (10, -9, 8), (0, 0, 8), 500, (.7, .84, 1), 6).parent = r
    def act(s, r, u, t):
        k = ss(.25, .7, u); q = ss(2.2, 2.5, u); a = empty(r, (-1.95, 0, 10.3), (2, 0, lerp(8, 24, q))); vesna(a, M(F('neutral', brow_in=.08, lid_up=.66, smile=.35, open=.05), F('wry', smile=.65, brow_out=.14, lid_up=.8, open=.12), q), u, (1.2, 3.4), rot=(2, 0, lerp(0, 18, q)), gaze=(lerp(0, 12, q), lerp(-3, -12, q * (1 - ss(3.0, 3.2, u)))))
        b = empty(r, (1.95, .15, 10.45), (2, 0, lerp(-8, -24, q))); vesna(b, M(F('neutral', smile=.5, lid_up=.66, open=.05), F('laugh', open=.25, lid_up=.5), q), u, (.8, 2.9), rot=(2, 0, lerp(0, -18, q)), gaze=(lerp(0, -12, q), -3), hcol=(.055, .024, .012), hair=(1.05, .07, .036, 1900), iris=(.10, .055, .025), kid=.45)
        z = u / 3.85; cam((lerp(-.5, .4, z), lerp(-17.6, -14.6, z), 9.0), (0, 0, lerp(8.1, 8.4, z)), 38)
class F_:   # then a bomb goes off in the luggage
    d = (11.95, 14.10)
    def set(s, r):
        world((.10, .14, .22), .35); day(r, .5, (-5, -9, 8), (.7, .8, 1), (.12, .17, .28), .35, 1.0); W = plain('hold', (.30, .32, .33), .6); box(r, (0, 9, 5), (30, .5, 20), W, 1, .05); box(r, (0, 0, -.3), (30, 22, .6), W, 2, .05)
        for x in np.arange(-10, 11, 3.3): beam(r, (x, 8.5, 0), (x, 8.5, 14), .5, m=flat('ribs', (.20, .20, .21), .35), n=8)
        C_ = [(.16, .060, .030), (.06, .11, .065), (.045, .075, .14), (.30, .20, .085), (.20, .035, .04), (.11, .10, .095)]; R = np.random.RandomState(5); y_ = 4.6
        for row, (z0, xs) in enumerate(((1.6, (-7.6, -3.6, .6, 4.7, 8.6)), (4.6, (-6.2, -2.0, 2.3, 6.5)), (7.5, (-4.4, .2, 4.6)))):
            for i, x in enumerate(xs): case(r, (x, y_ + R.uniform(-.3, .3), z0), (3.9, 2.2, 2.9), C_[(row * 2 + i) % 6], (0, R.uniform(-2, 2), R.uniform(-7, 7)), i + row)
        case(r, (-4.0, .6, 1.45), (3.7, 2.2, 2.7), C_[3], (0, 0, 12), 7); case(r, (4.4, .2, 1.45), (3.8, 2.1, 2.7), C_[0], (0, 0, -16), 8); light('AREA', (-7, -10, 13), (0, 2, 3), 520, (.62, .76, 1), 5).parent = r
    def act(s, r, u, t):
        k = max(0, u - .84); p = ss(.15, .84, u); j = .03 * math.sin(u * 70) * p; e = case(r, (.1 + j, -.5, 1.6), (4.0, 2.3, 2.9), (.085, .050, .035), (0, 0, 2 + j * 20), 4); gl = (.5 + .5 * math.sin(u * 26)) * p if k == 0 else 1
        l = light('POINT', (.1, -2.0, 1.9), e=40 + 240 * gl, col=(1, .20, .06), size=.3); l.parent = r; box(r, (.1, -1.70, 2.0), (.34, .1, .34), mat('led%d' % (gl > .5), lambda: labm_((1, .10, .03), 1 + 22 * (gl > .5))), 1, .05)
        if k > 0:
            R = np.random.RandomState(8); q = 1 - math.exp(-k * 7); b, f = ico(1, 4); hot = mat('hot', lambda: labm_((1, .42, .08), 5)); o = obj('ball', b * (1 + .55 * noise3(b, 1.9, 3) + .25 * noise3(b, 5, 4))[:, None] * 3.0 * q * math.exp(-k * 2.2) + (.1, -.8, 2.2), f, hot, parent=r); o.visible_shadow = False; L = []
            for i in range(70): d = unit(R.normal(0, 1, 3) + (0, -.5, .5)); a = (1.5 + 13 * q * R.uniform(.3, 1)); L.append(tubes(np.array([[np.array((.1, -.8, 2.2)) + d * a * w for w in (.55, .85, 1)]]), np.array([[.02, .07, .006]]), 5))
            many(r, 'spk', L, mat('spk', lambda: labm_((1, .50, .10), 7))); light('POINT', (.1, -3.2, 3), e=7000 * math.exp(-k * 2.5), col=(1, .46, .14), size=1.5).parent = r; softp = mat('smk', lambda: soft_s())
            for i in range(20): d = unit(R.normal(0, 1, 3) + (0, 0, .6)); o = obj('sm', b * (1 + .3 * noise3(b, 1.4, i))[:, None] * (1.2 + 2.6 * q), f, softp, parent=r); o.location = tuple(np.array((.1, -.2, 2.4)) + d * (2.2 + 4.4 * q)); o.color = (1, 1, 1, .9 * ss(.1, .6, k)); o.visible_shadow = False
        sh = .35 * math.sin(u * 60) * math.exp(-k * 3) * (k > 0); z = u / 2.15; cam((sh, lerp(-15.5, -13, z), 6.0 + sh), (sh * .5, 1, 4.6), 36)
def soft_s(): return softw((.085, .072, .065), 0)
class G_:   # the plane breaks into three pieces
    d = (14.10, 16.62)
    def set(s, r): dusk(r); cloudsea(r, -26); light('AREA', (8, -22, 10), (0, 20, 2), 9000, (.60, .74, 1), 14).parent = r
    def act(s, r, u, t):
        k = ss(.05, 2.5, u) * 1.0; z = u / 2.52; g = empty(r, (1, 38, 4.0), (0, 0, 38)); g.scale = (1.25,) * 3
        a = empty(g, (0, -5.0 * k, -2.2 * k - 1.2 * k * k), (26 * k, 18 * k, -12 * k)); hull(a, -10.9, -4.7, 0, .55, 4)
        b = empty(g, (0, 0, -.2 - 1.6 * k * k), (-8 * k, -26 * k, 8 * k)); hull(b, -4.1, 3.0, .55, .50, 5); wings(b)
        c = empty(g, (.8 * k, 4.6 * k, 2.2 * k), (-30 * k, 12 * k, 16 * k)); hull(c, 3.6, 10.9, .45, 0, 6); tail(c)
        q = np.exp(-u * 1.6); m = mat('smk', lambda: soft_s()); m2 = mat('hot', lambda: labm_((1, .55, .18), 9)); R = np.random.RandomState(5); B, f = ico(1, 3)
        for i in range(70): d = R.normal(0, 1, 3); o = obj('sm', B * (1 + .3 * noise3(B, 1.4, i))[:, None] * R.uniform(.9, 2.0) * (1 + 1.2 * z), f, m, parent=g); o.location = tuple(np.array((0, -4.6 + 2.0 * R.rand(), .3)) + d * (.6 + 1.8 * z) + (0, 2.2 * u * R.rand(), 1.4 * u * R.rand())); o.color = (1, 1, 1, 1 - .6 * z); o.visible_shadow = False
        if q > .25: o = obj('ball', B * (1 + .35 * noise3(B, 1.5, int(u * 30)))[:, None] * 1.9 * q + (0, -4.4, 0), f, m2, parent=g); o.visible_shadow = False
        scraps(g, u * .25, 60, 14, ((-5, 5), (-8, 4), (-8, 7)), 7, .34); cam((lerp(-1, 1, z), -15, lerp(6.5, 5.5, z)), (0, 24, 3.0), 33)
class H_:   # twenty-seven people die
    d = (16.62, 18.38)
    def set(s, r): world((.05, .08, .16), .6); bpy.context.scene.view_settings.exposure = .75; snow(r, (-30, 30), (-12, 60), (200, 220), a=.25); light('AREA', (-14, 18, 20), (0, 6, 0), 1300, (.34, .50, 1), 12).parent = r
    def act(s, r, u, t):
        R = np.random.RandomState(3); od = R.permutation(28); od = [i for i in od if i != 9]; n_ = 0; L, W, S = [], [], []
        for i in range(28):
            x, y = (i % 4 - 1.5) * 2.5, (i // 4) * 2.7; off = .25 + 1.05 * od.index(i) / 27 if i != 9 else 99; k = np.clip((off - u) / .10, 0, 1); v, f = lathe([(.34, -.3), (.33, 1.2), (.26, 1.3), (.001, 1.24)], 18); W.append((np.array(v, float) + (x, y, 0), f)); W_ = beam(r, (x, y, 1.2), (x + .03, y, 1.5), .05, m=flat('wick', (.02, .02, .02), .9), n=3)
            if k > 0: w = .05 * math.sin(t * 7 + i); v, f = lathe([(.002, .04), (.11, .22), (.13, .36), (.07, .62), (.002, .95 * k * flick(t + i))], 12); v = np.array(v, float); v[:, 0] += w * v[:, 2] ** 2; L.append((v + (x, y, 1.42), f)); n_ += 1
            else: q = np.linspace(0, 1, 9); a = u - off; S.append(np.stack([x + .12 * np.sin(q * 6 + t * 3 + i) * q, 0 * q + y, 1.5 + q * min(2.2, a * 4)], 1))
        many(r, 'wax', W, mat('wax', lambda: Mat('wax', (.80, .72, .56), rough=.4, sss=.6).m)); fl = many(r, 'flames', L, mat('flame', lambda: labm_((1, .55, .16), 22)))
        if S: o = obj('wisp', *tubes(np.array(S), np.linspace(.03, .01, 9)[None] * np.ones((len(S), 1)), 5), flat('wisp', (.55, .58, .66), 1), parent=r); o.visible_shadow = False
        x, y = (9 % 4 - 1.5) * 2.5, (9 // 4) * 2.7; light('POINT', (x, y - .1, 2.2), e=300, col=(1, .56, .22), size=.2).parent = r; light('AREA', (0, 8, 5), (0, 8, 0), 60 * (n_ - 1) + .1, (1, .56, .22), 9).parent = r; z = u / 1.76; cam((0, lerp(-12.5, -10.5, z), lerp(13, 11.5, z)), (0, 7.2, .5), 34)
class I_:   # a food trolley pins her inside one piece
    d = (18.38, 21.20)
    def set(s, r): wreckin(s, r)
    def act(s, r, u, t):
        z = u / 2.82; pinned(r, t, F('neutral', lid_up=.0, lid_lo=.1, open=.03, brow_in=.07, smile=.1), 0, (), 2, rot=(8, 8 + 3 * math.sin(t * 6), 9)); uprush(r, t, z=(-6, 24)); cam((lerp(-5.5, -4.0, z), lerp(-19, -16.5, z), lerp(13.0, 11.0, z)), (.4, 2.5, 5.0), 31, roll=math.radians(-6 + 8 * math.sin(t * 1.9)))
class J:   # all the way down
    d = (21.20, 22.86)
    def set(s, r): evening(r); snow(r, (-160, 160), (-20, 300), (300, 340), H=lambda x, y: .0006 * np.maximum(0, y - 60) ** 2 - 34 + 3 * np.sin(x * .04) * np.sin(y * .03 + 1)); H = lambda x, y: float(.0006 * max(0, y - 60) ** 2 - 34 + 3 * math.sin(x * .04) * math.sin(y * .03 + 1)) - .5; forest(r, [q for q in stand(430, (-120, 120), (30, 260), (9, 16), 4)], H)
    def act(s, r, u, t):
        z = u / 1.66; e = empty(r, (lerp(6, 1.0, z), lerp(20, 46, z), lerp(17, -7, z)), (lerp(-10, 28, z), lerp(10, 40, z), lerp(40, 66, z))); e.scale = (1.5,) * 3; piece(e); scraps(r, t, 30, s=.7, v=-34, box_=((-16, 16), (10, 60), (-30, 30))); wind(r, t, 120, (-20, 20), (-6, 50), (-30, 30), 9, 1.2, .03, low=1, face=0); cam((0, -16, 12), (1, 40, -6), 33)
class K:   # it crashes into a forest, in deep snow
    d = (22.86, 26.00); h = 1.0
    def set(s, r): evening(r); snow(r, (-60, 60), (-22, 120), (300, 320), H=lambda x, y: 1.2 * np.sin(x * .12 + 1) + .03 * np.maximum(0, y - 20) + 1.6 * np.exp(-((np.hypot(x - 1, (y - 13) * .8) - 7.5) / 2.2) ** 2) - 1.6 * np.exp(-(np.hypot(x - 1, (y - 13) * .8) / 6) ** 2), a=.6); forest(r, [(-11, 7, 24, 1), (12.5, 6, 26, 2), (-15, 16, 30, 3), (15, 19, 30, 0), (-8.5, 27, 29, 2), (9, 29, 31, 1)] + stand(60, (-60, 60), (34, 95), (24, 36), 6))
    def act(s, r, u, t):
        k = min(1, u / s.h); a = max(0, u - s.h); p = np.array((lerp(-20, 1.0, k), lerp(34, 13, k), lerp(44, 2.2, k ** 1.25))); e = empty(r, tuple(p), (lerp(-40, -13, k), lerp(50, 24, k), lerp(20, 58, k))); e.scale = (3.5,) * 3; piece(e); burst(r, (1, 11, 1), a / 2.1 if a else 0, 44, 7.5); R = np.random.RandomState(6)
        if k > .55:   # broken tops and branches
            q = (u - .55) ; L = []
            for i in range(26): d = R.normal(0, 1, 3) * (6, 4, 2); z_ = 16 + d[2] + 5 * q - 10 * q * q * R.uniform(.7, 1.2); L.append((lambda v, f: (v @ np.array(Matrix.Rotation(i + q * 5, 3, 'X')).T + (-4 + d[0] + 4 * q, 18 + d[1] - 3 * q, max(.5, z_)), f))(*block((.25, .25, R.uniform(1, 3)), i, 4, .04, .05)))
            many(r, 'twigs', L, flat('twigs', (.10, .07, .045), .9))
        flakes(r, t); sh = .5 * math.sin(a * 40) * math.exp(-a * 4) * (a > 0); z = u / 3.14; cam((sh - 1, lerp(-25, -21, z), 7.5 + sh), (.2, 14, lerp(12, 8.2, ss(.5, 1.6, u))), 33)
VIL = dict(coat=(.14, .11, .065), hose=(.09, .085, .08), vest=None, cap=(.085, .075, .065), hcol=(.24, .22, .19), skin=(.62, .38, .27), who=dict(age=.95, nose=1.12, jaw=1.05), hair=(.42, .12, .032, 1200), brd=(.16, 900), iris=(.08, .14, .18)); WARN = [((-.62, 0, -10.2), (0, -1, 0)), ((.62, 0, -10.2), (0, -1, 0))]
def muffler(g_par, c=(.36, .060, .040)): f = P.Field([-1.3, -1.5, -4.2], [1.3, 1.3, -.9], .045); f.add(f.path([(-.62, -.10, -1.55), (0, -.62, -1.75), (.62, -.10, -1.55), (.40, .60, -1.45), (-.40, .60, -1.45), (-.62, -.10, -1.55)], [.27] * 6), .12, c); f.add(f.path([(.25, -.62, -1.85), (.36, -.92, -2.6), (.40, -.98, -3.6)], [.22, .24, .25]), .08, c); v, q, c = f.mesh(); obj('muf', v, q, attrm('wool_', .98, (9, .6, .05), (60, .5, .01)), c, parent=g_par)
class L_:   # a villager hears her screaming
    d = (26.00, 27.96)
    def set(s, r): evening(r); snow(r, (-60, 60), (-22, 120), (260, 300), H=lambda x, y: .9 * np.sin(x * .14 + 1) * np.clip(y / 12, 0, 1) + .03 * np.maximum(0, y - 20), a=.5); forest(r, [(-9, 10, 24, 1), (9.5, 9, 26, 2), (-13, 20, 30, 3)] + stand(56, (-60, 60), (34, 95), (24, 36), 6)); e = empty(r, (7.5, 33, 2.6), (-13, 24, 58)); e.scale = (3.0,) * 3; piece(e); light('AREA', (-9, -12, 12), (0, 0, 8), 900, (.62, .76, 1), 6).parent = r
    def act(s, r, u, t):
        k = ss(.35, .75, u); m = empty(r, (-.7, 0, 9.3), (3, 0, lerp(-16, 6, k))); man_(m, M(F('neutral', brow_in=.05), F('dread', open=.30, lid_up=1.0, brow_in=.18, brow_out=.16), k), u, (.2,), [((-1.5, -1.5, -3.6), (-1, .1, -.5)), (V3((1.9, -1.6, -3.4), (1.95, -1.9, -2.7), k), (1, .2, -.4))], [(REST, aim((.1, -.9, -.2), (1, 0, 0))), (FIST, aim((.35, -1, .15), (0, 0, 1)))], WARN, rot=(0, 0, lerp(-16, 22, k)), gaze=(14 * k, 2), **VIL); skirt(m, VIL['coat'], -7.3, .22); muffler(m); flash(m, (2.1, -2.6, -2.5), (6.5, -14, -3.5))
        flakes(r, t); z = u / 1.96; cam((lerp(-1.2, .2, z), lerp(-15.5, -13.0, z), 8.6), (.1, 0, 8.4), 37)
class M_:   # by pure luck, he was a medic in the war
    d = (27.96, 30.86)
    def set(s, r): evening(r); snow(r, (-60, 60), (-22, 120), (260, 300), H=lambda x, y: .03 * np.maximum(0, y - 20), a=.35); forest(r, [(-12, 15, 26, 1), (12, 17, 28, 2)] + stand(50, (-60, 60), (34, 95), (24, 36), 6)); e = empty(r, (-1, 15, 3.4), (-9, 20, 74)); e.scale = (3.5,) * 3; piece(e); light('AREA', (-9, -12, 12), (0, 0, 5), 1100, (.66, .78, 1), 6).parent = r
    def act(s, r, u, t):
        q = .5 + .5 * math.sin(u * 3.2); v = empty(r, (-.9, .3, 4.5), (-58, 0, 42)); g = vesna(v, M(F('tired', lid_up=.30, open=.14, brow_in=.18), F('effort', open=.25, lid_up=.2, brow_in=.2), .5 + .5 * math.sin(u * 2.4)), u, (1.5,), [((-1.5, -1.3, -4.3), (-1, .2, -.4)), ((1.5, -1.3, -4.3), (1, .2, -.4))], [(REST, aim((.3, -.6, -.7), (0, 0, -1))), (REST, aim((-.3, -.6, -.7), (0, 0, -1)))], leg(), wrap=1, hair=(1.2, .10, .034, 1700), rot=(10, 0, -24), gaze=(4, 6)); box(r, (-.6, 1.6, 1.2), (5.0, 4.4, 3.2), snowmat_(), 3, 1.2)
        m = empty(r, (-1.9, 3.2, 8.3), (20, 0, 8)); man_(m, M(F('neutral', brow_in=.12, lid_up=.6), F('neutral', brow_in=.10, open=.16, lid_up=.62, smile=.2), q), u, (.8, 2.2), [((-.35, -3.35, -2.25 + .12 * q), (-1, .1, -.5)), ((1.75, -3.15, -2.15 - .15 * q), (1, .2, -.5))], [(grip(REST, FIST, .4), aim((.4, -.6, -.7), (.6, 0, -.3))), (grip(REST, FIST, .5), aim((-.4, -.6, -.7), (-.6, 0, -.3)))], [((-.7, 2.5, -7.6), (0, -1, -.6)), ((.7, 2.5, -7.6), (0, -1, -.6))], rot=(-2, 0, 8), gaze=(4, -14), **VIL); skirt(m, VIL['coat'], -7.0, .3); muffler(m); box(r, (-4.6, -2.2, .8), (2.6, 1.9, 1.7), plain('kit_', (.16, .15, .085), .9), 5, .2); [box(r, (-4.6, -3.2, .9), sz, flat('redc', (.55, .03, .03), .7), 1, .02) for sz in ((.95, .08, .30), (.30, .08, .95))]; flash(r, (-4.4, -2.4, 2.1), (-.6, .2, 4.8), e=260)
        flakes(r, t); z = u / 2.9; cam((lerp(.6, -.1, z), lerp(-18.5, -15.5, z), lerp(10.5, 9.8, z)), (.2, .6, 5.6), 37)
def snowmat_(): return flat('bank', tuple(SNOW * .95), .9)
class N_:   # her skull is broken
    d = (30.86, 32.04)
    def set(s, r): ward(r, (8,)); hb = empty(r); hbed(hb); blanket(hb); light('AREA', (8, -6, 15), (0, 3, 4), 1500, (.86, .93, 1), 5).parent = r; light('AREA', (-8, -5, 11), (0, 3, 4), 350, (1, .80, .58), 5).parent = r
    def act(s, r, u, t): z = u / 1.18; m = empty(r, (0, 3.15, 3.85), (-76, 0, 0)); vesna(m, F('neutral', lid_up=.0, lid_lo=.1, open=.05), 0, (), [((-1.5, -1.3, -4.4), (-1, .1, -.4)), ((1.5, -1.3, -4.4), (1, .1, -.4))], [(REST, aim((.5, -.3, -.8), (0, 1, 0))), (REST, aim((-.5, -.3, -.8), (0, 1, 0)))], None, look='gown', wrap=1, hair=(1.0, .08, .034, 1700), rot=(13, 0, 7), hem=0, t=t); cam((lerp(1.0, .5, z), lerp(-4.8, -3.8, z), lerp(13.4, 12.6, z)), (0, 3.0, 4.6), 42)
class O_:   # her back, both her legs, and she can't move them
    d = (32.04, 35.22)
    def set(s, r): ward(r, (-9, 9)); hb = empty(r, (0, 0, 0)); hbed(hb); light('AREA', (8, -12, 15), (0, 0, 4), 1900, (.86, .93, 1), 6).parent = r; light('AREA', (-9, -10, 11), (0, 0, 4), 420, (1, .80, .58), 5).parent = r
    def act(s, r, u, t):
        k = ss(1.5, 1.9, u); e_ = .5 + .5 * math.sin(u * 9); m = empty(r, (0, 2.6, 6.5), (-34, 0, 0)); vesna(m, M(F('tired', lid_up=.5, brow_in=.16), F('effort', brow_in=.22, lid_up=.55, open=.20, squint=.3), k * (.6 + .4 * e_)), u, (.8, 2.7), [((-1.7, -1.9, -4.1), (-1, .2, -.3)), ((1.7, -1.9, -4.1), (1, .2, -.3))], [(grip(REST, FIST, k), aim((.2, -1, -.2), (0, 0, -1))), (grip(REST, FIST, k), aim((-.2, -1, -.2), (0, 0, -1)))], None, look='gown', wrap=1, hair=(1.0, .08, .034, 1700), rot=(18, 0, 0), gaze=(0, -14), hem=0); box(r, (0, 4.3, 4.4), (4.6, 2.2, 3.2), linen_(), 3, .6)
        [cast_(r, (s_ * .78, -.6, 3.85), (s_ * 1.05, -5.5, 3.95), s_) for s_ in (-1, 1)]; X, Y = np.meshgrid(np.linspace(-3.3, 3.3, 90), np.linspace(-1.9, .9, 50), indexing='ij'); h = 3.15 + 1.75 * np.exp(-((X / 2.0) ** 4)); h = np.where(np.abs(X) > 2.95, h - (np.abs(X) - 2.95) * 3, h); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); ob('quilt', grid(X, Y, h + .12 * noise3(p, 1.1, 4).reshape(X.shape)), np.tile((.20, .36, .44), (X.size, 1)), attrm('quiltm', .95, (5, .5, .05), (45, .5, .01)), r)
        z = u / 3.18; cam((lerp(2.6, 1.4, z), lerp(-17.5, -14.5, z), lerp(12.0, 10.8, z)), (0, -.4, 5.1), 34)
class P_:   # ten months later, she walks
    d = (35.22, 37.58)
    def set(s, r): ward(r, (-9, 9)); light('AREA', (9, -13, 15), (0, 0, 7), 2000, (1, .92, .78), 6).parent = r; light('AREA', (-10, -9, 9), (0, 0, 7), 450, (.7, .84, 1), 6).parent = r
    def act(s, r, u, t):
        z = u / 2.36; ph = .4 + u * 3.3; w = math.sin(ph); g = empty(r, (-.4 + .18 * w, lerp(2.4, -1.4, z), 10.25), (4, 3 * w, 6)); vesna(g, M(F('effort', lid_up=.6, squint=.2, open=.08, brow_in=.08), F('laugh', open=.22, lid_up=.62), ss(1.1, 1.7, u)), u, (.9,), [((-1.9, -1.4, -4.6), (-1, .3, -.3)), ((1.9, -.9, -4.2), (1, .4, -.2))], [(FIST, aim((0, -1, -.2), (0, 0, -1))), (REST, aim((.6, -.7, -.3), (0, 0, -1)))], [((-.55, .62 * w, plant_(w)), (0, -1, 0)), ((.55, -.62 * w, plant_(-w)), (0, -1, 0))], look='dress', rot=(-2, 0, 0), gaze=(0, 2), swing=.35); cane(g, (-1.9, -1.75, -4.75), (-2.1, -1.6 + .5 * w, -10.1))
        n = empty(r, (3.6, lerp(3.0, -.8, z), 10.3), (4, 0, -32)); nurse(n, F('laugh', open=.12, squint=.2, lid_up=.62, smile=.9), u, (1.3,), [((-1.4, -1.7, -3.9), (-1, .1, -.4)), ((1.5, -.9, -4.7), (1, .3, -.3))], [(OPEN, aim((-.3, -1, 0), (.2, 0, 1))), (REST, aim((0, -.5, -1), (-1, 0, 0)))], rot=(4, 0, -12), gaze=(-10, -4)); cam((lerp(1.8, .8, z), lerp(-24, -21.5, z), 8.4), (.9, 0, 6.9), 36)
def plant_(w): return -10.2 + .28 * max(0, math.cos(math.asin(np.clip(w, -1, 1)))) * 0
class Q_:   # she remembers nothing of the fall
    d = (37.58, 39.50)
    def set(s, r): ward(r, (7.5,)); light('AREA', (9, -9, 13), (0, 0, 8), 1500, (.86, .93, 1), 5).parent = r; light('AREA', (-9, -7, 8), (0, 0, 8), 260, (1, .76, .52), 5).parent = r
    def act(s, r, u, t):
        z = u / 1.92; k = ss(.5, .9, u); m = empty(r, (0, 0, 8.6), (4, 0, 0)); vesna(m, F('neutral', brow_in=.14, lid_up=.62, open=.05, smile=-.15), u, (.45, 1.5), [((-1.05, -2.3, -3.1), (-1, .1, -.6)), ((1.05, -2.3, -3.1), (1, .1, -.6))], [(grip(REST, FIST, .4), aim((.25, -.5, .8), (.5, .8, 0))), (grip(REST, FIST, .4), aim((-.25, -.5, .8), (-.5, .8, 0)))], None, look='dress', hem=0, rot=(lerp(14, 2, k), 0, lerp(0, -10, k)), gaze=(lerp(0, -14, k), lerp(-12, 4, k)))
        e = empty(m, (0, -2.55, -2.55), (-30, 0, 0)); paperpic(e); cam((lerp(-.8, .2, z), lerp(-11.2, -9.8, z), 8.9), (0, 0, 7.6), 40)
def paperpic(e):
    """A newspaper seen from its back: grey columns and a picture, no words"""
    X, Z = np.meshgrid(np.linspace(-1.55, 1.55, 420), np.linspace(-1.05, 1.05, 330), indexing='ij'); q = np.random.RandomState(2).rand(40, 90); c = np.tile((.62, .58, .48), X.shape + (1,)); li = ((Z + 1.05) / .062); w = q[np.clip(li.astype(int), 0, 39), np.clip(((X + 1.55) * 26).astype(int), 0, 89)] > .16; col = (np.abs((X * 1.6) % 1 - .5) < .43) & (li % 1 > .42) & w & (np.abs(X) < 1.45) & (np.abs(Z) < .95) & ((Z < .78) | (np.abs(Z - .87) < .07)); c = np.where(col[..., None], .30, c)
    pic = (np.abs(X) < .98) & (Z > -.25) & (Z < .76); c = np.where(pic[..., None], .58, c); tr = pic & (Z > .05) & (Z - .05 < .50 * (1 - np.abs((X * 3.1) % 1 - .5) * 2) * (.75 + .25 * np.sin(X * 9))); c = np.where(tr[..., None], .20, c); sn = pic & (Z < .08 + .04 * np.sin(X * 5)); c = np.where(sn[..., None], .74, c); a = X * .96 + (Z - .10) * .22; b = (Z - .10) * .96 - X * .22; hl = pic & (np.abs(b) < .13) & (a > -.62) & (a < .55 + .07 * np.sign(np.sin(b * 60))); c = np.where(hl[..., None], .86, c); c = np.where((hl & (np.abs(b + .02) < .022))[..., None], .15, c); c = np.where((hl & (np.abs(b - .055) < .02) & (np.abs((a * 11) % 1 - .5) < .22))[..., None], .08, c)
    ob('news', grid(X, .10 * np.cos(X * 2) - .04 * np.sin(Z * 3), Z), c.reshape(-1, 3), attrm('newsm', .95, (3, .1, .02), (30, .2, .005)), e)
class R_:   # so she asks for her old job back
    d = (39.50, 42.66)
    def set(s, r): office(r)
    def act(s, r, u, t):
        z = u / 3.16; sp = ss(.2, .4, u) * (1 - ss(2.6, 2.8, u)); q = abs(math.sin(u * 9)); k = ss(1.2, 1.7, u); a = empty(r, (-2.3, -.2, 10.3), (4, 0, 34)); vesna(a, F('wry', open=.05 + .20 * q * sp, lid_up=.78, smile=.7, brow_out=.10), u, (1.0, 2.5), [((-1.5, -1.9, -3.9), (-1, .1, -.4)), ((1.5, -1.7, -4.6), (1, .2, -.3))], [(OPEN, aim((.2, -.9, .2), (.3, 0, 1))), (REST, aim((-.1, -1, -.1), (0, 0, -1)))], rot=(0, 0, 8), gaze=(8, -4), name='VESNA')
        b = empty(r, (3.1, 1.7, 8.9), (4, 0, -36)); man_(b, M(F('neutral', brow_in=.05), F('dread', open=.25, lid_up=1.0, brow_out=.22, brow_in=.16, smile=0), k), u, (.6,), [((-1.6, -2.1, -3.9), (-1, .1, -.4)), ((1.6, -2.1, -3.9), (1, .1, -.4))], [(REST, aim((.1, -1, -.1), (0, 0, -1))), (REST, aim((-.1, -1, -.1), (0, 0, -1)))], None, coat=(.040, .055, .10), vest=None, hcol=(.12, .10, .085), who=dict(age=.8, nose=1.05), rot=(-4, 0, -8), gaze=(-8, 8)); f = P.Field([-.5, -1.5, -3.6], [.5, 0, -1.6], .03); f.add(f.path([(0, -.84, -1.95), (0, -1.0, -2.35), (0, -1.02, -3.1)], [.13, .12, .17]), .04, (.28, .03, .04)); v, q_, c_ = f.mesh(); obj('tie', v, q_, attrm('linen', .7), c_, parent=b); cam((lerp(.8, 0, z), lerp(-19, -16.5, z), 9.3), (.2, 0, 7.9), 38)
def office(r):
    world((.55, .55, .58), .5); box(r, (0, 9, 9), (60, .6, 26), plain('ow', (.52, .40, .24), .9), 1, .05); box(r, (0, 0, -.2), (60, 40, .4), plain('of', (.20, .11, .06), .6), 1, .05); box(r, (3.4, -.8, 2.5), (8.0, 3.2, 5.0), wood1(), 2, .08); box(r, (3.4, -.8, 5.1), (8.6, 3.8, .35), wood2(), 3, .08); light('AREA', (-9, -13, 15), (0, 0, 8), 2200, (1, .86, .66), 6).parent = r; light('AREA', (10, -9, 9), (0, 0, 8), 420, (.7, .84, 1), 6).parent = r
    box(r, (-3.2, 8.5, 13.4), (8.6, .3, 6.2), flat('pfr', (.10, .06, .035), .6), 1, .05); box(r, (-3.2, 8.35, 13.4), (8.0, .2, 5.6), mat('psky', lambda: labm_((.24, .48, .70), .8)), 1, .03); p = empty(r, (-3.2, 7.6, 13.2), (0, 0, -90)); p.scale = (.33,) * 3; dc9(p); p2 = empty(r, (6.2, -1.2, 7.1), (8, 0, -60)); p2.scale = (.15,) * 3; dc9(p2); beam(r, (6.2, -1.2, 5.2), (6.2, -1.2, 7.0), .09, m=flat('strut', (.5, .5, .5), .4), n=4); box(r, (2.2, -1.2, 5.35), (1.6, 1.1, .12), flat('pap', (.70, .68, .60), .9), 2, .02)
class S_:   # in the sky
    d = (42.66, 46)
    def set(s, r):
        world((.55, .50, .48), .55); bpy.context.scene.view_settings.exposure = .95; cloudsea(r, -20, y=(24, 260)); sky_(heaven, r, (1.0, .70, .42), (.18, .38, .66), (1.0, .82, .62), e=1.1, cover=.4, z0=-10); W = plain('cab', (.60, .56, .48), .7); R_ = 2.1
        n, m = 120, 26; a = np.linspace(0, 2 * np.pi, n, endpoint=False); k = np.linspace(0, 1, m) ** 1.6; A, K_ = np.meshgrid(a, k, indexing='ij'); c, s_ = np.cos(A), np.sin(A); sq = (np.abs(c) ** 3.2 + np.abs(s_) ** 3.2) ** (-1 / 3.2); rr = sq * (1 + K_ * 7); X, Z = 1.72 * rr * c, 2.35 * rr * s_; Y = 3.0 - .75 * np.exp(-K_ * 7 / .22) * -1 + 0 * X; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 0); obj('wall', np.stack([X + 2.35, Y, Z + 8.9], 2).reshape(-1, 3), np.stack([i[:, :-1], i[:, 1:], j[:, 1:], j[:, :-1]], -1).reshape(-1, 4), W, parent=r); light('AREA', (3.5, 2.2, 10.0), (0, -1, 8), 210, (1, .74, .46), 2.5).parent = r; light('AREA', (-7, -9, 12), (0, 0, 8), 520, (1, .88, .72), 5).parent = r; seat(r, -1.25, 2.1, 3.4, SEATB); w_ = empty(r, (4, 48, 0), (0, 0, 0)); slab(w_, (0, -10, 0), (26, 26, 3), 15, 5, .08, flat('wingm', tuple(MET * 1.35), .32))
    def act(s, r, u, t):
        z = u / 3.3; k = ss(.3, 1.0, u); m = empty(r, (-1.15, .35, 8.5), (-3, 0, 20)); vesna(m, M(F('neutral', lid_up=.7, smile=.3), F('laugh', open=.10, squint=.2, lid_up=.60, smile=1.0), k), u, (1.5,), [((-1.4, -1.9, -4.6), (-1, .1, -.4)), ((1.4, -1.9, -4.6), (1, .1, -.4))], [(REST, aim((.3, -1, -.1), (0, 0, -1))), (REST, aim((-.3, -1, -.1), (0, 0, -1)))], None, look='dress', hem=0, rot=(0, 0, lerp(4, 24, k)), gaze=(14 * k, 2)); b_, f_ = ico(1, 5); obj('gown', b_ * (1.32, 2.3, .95) * (1 + .05 * noise3(b_, 2, 1))[:, None] + (0, -1.0, -5.75), f_, mat('gown', lambda: cloth_mat('gown', (.42, .10, .12), 40)), parent=m); cam((lerp(-.9, -.2, z), lerp(-11.5, -10.2, z), 9.0), (.45, 0, 8.55), 43)
SHOTS = [A, B, C, D, E_, F_, G_, H_, I_, J, K, L_, M_, N_, O_, P_, Q_, R_, S_]; PAINT = 1
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
