"""A Viking winter indoors, about AD 950 in Denmark, shot by shot. Sources: National Museum of Denmark, Viking homes (no windows or chimney, a hole in the roof, plank beds along the walls, animals at one end) and appearance (combs among the most common finds); Christensen and Ryhl-Svendsen, Indoor Air 2015 (smoke measured for 13 winter weeks in two rebuilt houses: 0.41 mg fine particles per m3 of air; the WHO's limit for a day is 0.015); Hurstwic (weak animals slaughtered before winter so that the hay would last); Soe et al. 2015 / ScienceNordic (roundworm and whipworm eggs in a latrine near Viborg, 1018 to 1030); Viking Ship Museum (laugardagr, washing day)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from viking import *
from bugs import pat
YOU = dict(who=dict(nose=.80, nosew=.85, jaw=.84, chin=.82, age=0), seed=1)
DOWN = [((-1.62, -.35, -5.45), (-.6, .7, -.3)), ((1.62, -.35, -5.45), (.6, .7, -.3))]; DH = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
LG = [((-.60, 0, -10.2), (0, -1, 0)), ((.60, 0, -10.2), (0, -1, 0))]
def you(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, **hk):
    kw = {k: hk.pop(k) for k in ('dress', 'plait', 'cloth', 'over', 'hem', 'body', 'hair') if k in hk}; return norse(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, hands, legs, headkw=hk, **YOU, **kw)
loc_ = lambda m, p: (bpy.context.view_layer.update(), tuple(m.matrix_world.inverted() @ Vector(p)))[1]
def hold(g_, p, rot): return empty(g_, tuple(p), rot)
def clear(): c = bpy.context.scene.cycles; c.transparent_max_bounces = 64
def home(r, y1=38, furs=1, cows=1, **kw):
    clear(); longhouse(r, y1=y1, **kw); bench_(r, -1, -13, 24, seed=1); bench_(r, 1, -13, 24, seed=2)
    if furs:
        for i, (x, y, c) in enumerate(((-7.4, 1, (.52, .45, .33)), (7.4, 4.5, (.16, .095, .055)), (-7.4, 12, (.20, .13, .08)), (7.4, 14, (.55, .48, .36)))): skin_fur(empty(r, (x, y, 2.32)), 3.4, 4.8, c, i + 2)
    if cows: wattle(empty(r, (0, 25.5, 0)), 10.4, 4.2)
def lamps(r, day=1, fill=1, w=.35):
    world((.10, .13, .20), w); q = light('AREA', (0, 5.8, 22), (0, 5.8, 0), 3600 * day, (.70, .84, 1), 3); q.parent = r; q.visible_camera = False; light('AREA', (-6, -15, 13), (0, 4, 6), 900 * fill, (1, .80, .60), 5).parent = r; light('AREA', (6, -14, 9), (0, 4, 6), 420 * fill, (.62, .76, 1), 5).parent = r
def herd(r, t, n=3, up=(.5, .5, .5), light_=1, y=30, bl=()):
    for i, (x, c, k) in enumerate(((-2.2, (.235, .092, .034), 'vc'), (1.75, (.11, .055, .030), 'vb'), (5.6, (.42, .27, .13), 'vy'))[:n]): vcow(sc_(r, (x, y + .3 * i, .05 * math.sin(t * 1.6 + i)), 1.45, (0, 0, (-20, -23, -26)[i] + 3 * math.sin(t * .7 + i * 2))), t + i, col=c, dark=tuple(np.array(c) * .36), key=k, up=up[i], blink_=max([0] + [1 - abs(t - b - i * .4) / .14 for b in bl]))
    if light_: light('AREA', (0, 20, 11), (0, 27, 6), 700, (1, .78, .55), 3).parent = r
def furheap(par, sx, sy, sz, col, seed=1, n=42000):
    """A fur blanket pulled over somebody"""
    def go(): v, f = ico(1, 6); v = v / np.linalg.norm(v, axis=1)[:, None]; e = 1.35; p = np.sign(v) * np.abs(v) ** (1 / e) * (sx, sy, sz); p = p * (1 + .06 * noise3(p, .9, seed) + .05 * np.sin(p[:, 0] * 2.1 + 1.4 * np.sin(p[:, 1])))[:, None]; return (p, f), pelt(p, f, lambda s: (s[:, 2] > -.6 * sz) & (s[:, 1] < sy * .9), n, .46, .013, seed, (.05, -.35, -.75))
    (v, f), (a, b) = geo(('heap', sx, sy, sz, seed), go); obj('hide', v, f, furm(tuple(np.array(col) * .5)), parent=par); obj('fur', a, b, furm(col), parent=par)
def breath(par, p, d, u, every=1.7, off=0, a=1.5, s=1):
    a = a * .42; s = s * 1.25
    """Breath that shows in the cold"""
    c = ((u + off) % every) / every
    for i in range(9): q = min(1, c * 1.5) * (i + 1) / 9; k = q ** .8; puff(par, tuple(np.array(p) + np.array(d) * k * 1.7 * s + (0, 0, .35 * k * k)), s * (.12 + .42 * k), a * (1 - c) * (c < 1) * min(1, c * 8) * (1 - .5 * q), i, u)
class A:   # you wake up in a Viking winter, and a cow is looking at you
    d = (0, 4.0)
    def set(s, r):
        clear(); longhouse(r, y0=-6, y1=13, hole=None); wattle(empty(r, (0, 2.6, 0)), 19, 6.0, 1); world((.10, .14, .24), .55); light('AREA', (5.5, -12, 11), (0, 0, 8), 1300, (1, .72, .44), 2.5).parent = r; light('AREA', (-6, -12, 10), (0, 0, 8), 650, (.55, .72, 1), 4).parent = r; light('AREA', (3, 9.5, 14), (1, 3, 9), 620, (.70, .82, 1), 2).parent = r
        for k in range(3): v, f = timber((-10, -3.6 + k * 1.9, 2.9), (10, -3.6 + k * 1.9, 2.9), 1.86, .3, 9 + k, 26, (0, 0, 1)); obj('plank', v, f, mat('soot%d' % k, lambda: sootw(k)), parent=r)
        straws(r, -8, 8, -4, 2, 3.06, 700, .8, 5)
    def act(s, r, u, t):
        k = ss(.22, .75, u); k2 = ss(2.35, 2.75, u); k3 = ss(2.85, 3.25, u); m = empty(r, (-1.75, -.2, lerp(7.1, 7.65, k)), (lerp(-5, 3, k), 0, 6)); mo = M(M(F('tired', lid_up=.0, open=.12), F('neutral', lid_up=.72, open=.06), k), F('dread', open=.24, lid_up=1.05, brow_in=.14, brow_out=.10), k2)
        g = you(m, mo, u, (1.15, 1.35, 1.95), arms=[((-.75, -1.72, -3.55), (-1, .2, -.5)), ((.72, -1.78, -3.55), (1, .2, -.5))], hands=[(FIST, aim((.45, -.5, .55), (0, .7, -1))), (FIST, aim((-.45, -.5, .55), (0, .7, -1)))], legs=None, over=(.50, .43, .30), cloth=(.50, .43, .30), dress=0, rot=(lerp(8, -2, k), 0, lerp(0, 17, k3)), gaze=(lerp(lerp(0, 27, k2), 20, k3), lerp(0, 3, k2)))
        furheap(empty(r, (-1.6, -1.35, 3.6), (0, 0, 5)), 3.3, 2.3, 2.05 + .03 * math.sin(u * 3), (.30, .20, .125), 3)
        en = ss(1.75, 2.45, u); c = sc_(r, (lerp(7.2, 4.45, en), lerp(8.6, 6.2, en), .06 * math.sin(u * 2)), 1.45, (0, 0, lerp(-14, -27, en))); at = vcow(c, u, up=.85, blink_=max(0, 1 - abs(u - 3.45) / .13)); breath(c, at(0, 1.9, -.05), (0, -.8, -.45), u, 1.5, -2.45 if u > 2.45 else 9, 1.6 * (u > 2.45), 1); breath(m, (0, -1.1, -.4), (.1, -1, -.1), u, 1.9, .2, .9, .8)
        z = ss(2.2, 3.2, u); cam((lerp(-.9, .3, z), lerp(-15.8, -15.4, u / 4), 9.4), (lerp(-.8, .55, z), 0, lerp(8.0, 8.35, z)), 44, 3.2, (-1.2, -.8, 8.2))
class B:   # there are no windows, no chimney
    d = (4.0, 6.38)
    def set(s, r): home(r); lamps(r, 1, 1.5); s.r = r
    def act(s, r, u, t):
        hearth(empty(r, (0, 6, .05)), t); plume(empty(r, (0, 6, 1.4)), t, 15, 1.0, 24); haze(r, t, 10, 14, 16); herd(r, t)
        k = ss(.45, .75, u) * (1 - ss(1.15, 1.45, u)); k2 = ss(1.35, 1.75, u); m = empty(r, (1.9, 1.2, 10.5), (0, 0, lerp(8, 2, k))); P1 = V3(DOWN[0][0], (-3.0, -.75, -2.35), k); P2 = V3(DOWN[1][0], (1.55, -1.5, -.9), k2)
        you(m, M(M(F('neutral'), F('dread', open=.10, lid_up=.9), k), F('shame', open=.12, lid_up=.95, brow_out=.1), k2), u, (1.25,), arms=[(P1, (-1, .5, -.6)), (P2, (1, .3, -.8))], hands=[(grip(REST, OPEN, k), turn(aim((.05, -.25, -1), (1, 0, 0)), aim((-1, -.2, .25), (0, -1, .6)), k)), (grip(REST, OPEN, k2), turn(aim((-.05, -.25, -1), (-1, 0, 0)), aim((.2, .1, 1), (0, -1, .1)), k2))], rot=(lerp(0, -16, k2), 0, lerp(0, -26, k)), gaze=(lerp(0, -20, k), lerp(0, 14, k2)))
        cam((lerp(-1.5, -.6, u / 2.4), lerp(-17.5, -16, u / 2.4), 9.5), (0, 4, 8.6), 30, 5, (1.9, 0, 9.5))
class C:   # just a fire on the floor, and a hole in the roof
    d = (6.38, 9.1)
    def set(s, r): home(r, cows=0); lamps(r, 1.5, .8)
    def act(s, r, u, t):
        hearth(empty(r, (0, 6, .05)), t, k=1.15, e=2100); plume(empty(r, (0, 6, 1.6)), t, 19, .85, 28, s1=2.6); flakes(r, t, 60, 1.5, (3.4, 8.2), (13.5, 24), .05, 2.6); haze(r, t, 11, 15, 10, a=.6)
        z = ss(.85, 1.95, u); cam((lerp(-2.6, -.5, z), lerp(-6.5, 1.0, z), lerp(4.6, 3.0, z)), (0, lerp(6, 5.9, z), lerp(2.3, 17.5, z)), lerp(38, 30, z), 5, (0, 6, lerp(2, 16, z)))
class D:   # so the smoke stays in, with you
    d = (9.1, 11.2)
    def set(s, r): home(r, cows=0); lamps(r, .7, 2.0, .7)
    def act(s, r, u, t):
        co = max(0, math.sin((u - .9) * 11)) * (u > .9) * (1 - ss(1.85, 2.05, u)); k = ss(.7, .95, u); m = empty(r, (0, 1.0, 10.45 - .10 * co), (3 + 8 * co, 0, 4)); wv = math.sin(u * 9)
        you(m, M(F('tired', lid_up=.45, squint=.5, open=.05), F('effort', open=.30 + .25 * co, squint=.75, lid_up=.25, brow_in=.02), k), u, arms=[((-2.35 + .45 * wv, -1.7, -.9), (-1, .3, -.8)), ((.42, -1.72, -1.95), (1, .2, -.8))], hands=[(OPEN, aim((-.15 + .45 * wv, -.15, 1), (0, -1, .1))), (FIST, aim((-.5, .1, .8), (0, 1, 0)))], rot=(6 + 6 * co, 0, 0), gaze=(0, -6))
        hearth(empty(r, (2.9, 4.4, .05)), t); R = np.random.RandomState(5)
        for i in range(34): q = R.rand(5); x = ((q[0] * 13 + t * (.5 + .5 * q[4])) % 13) - 6.5; puff(r, (x, -4.5 + 9 * q[1], 6.2 + 7 * q[2] + .3 * math.sin(t + i)), 1.4 + 1.5 * q[3], (.15 + .10 * ss(0, 1, u)) * (.35 + .65 * min(1, abs(x) / 3.2) if q[1] < .55 else 1) * min(1, (6.5 - abs(x)) / 1.5), i, t)
        cam((lerp(.5, 0, u / 2), lerp(-13.4, -12.2, u / 2), 10.1), (0, 0, 9.3), 44, 3.4, (0, 0, 10))
GRN, RD = (.10, .62, .22), (1, .10, .04)
def meter(par, u, rise=0, big=0):
    """A small smoke meter on three legs: a lit display with one bar and the limit marked"""
    C_ = mat('mcase', lambda: Mat('mcase', (.74, .44, .02), rough=.4).m); K = mat('mblk', lambda: Mat('mblk', (.015, .017, .02), rough=.45).m); v, f = block((3.0, 1.0, 4.0), 5, 20, .22, .01); obj('case', v, f, C_, parent=par); v, f = block((2.5, .08, 3.3), 5, 16, .06, .0); obj('scr', v + (0, -.50, 0), f, K, parent=par); v, f = lathe([(.001, 0), (.30, 0), (.30, .5), (.20, .55), (.20, .9), (.36, 1.15), (.30, 1.17), (.14, .95), (.001, .95)], 30); obj('intake', v + (.7, 0, 2.0), f, K, parent=par)
    for a in (.4, 2.5, 4.6): beam(par, (.3 * math.cos(a), .3 * math.sin(a), -1.95), (2.6 * math.cos(a), 2.6 * math.sin(a), -7.4), .20, m=mat('steel', steelm), n=8)
    H_ = 2.75; h = max(.02, rise) * H_; lim = H_ * .015 / .41; pl = lambda x0, x1, z0, z1, m, y=-.56: obj('pl', np.array([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], float), np.array([[0, 1, 2, 3]]), m, parent=par); z0 = -1.40; pl(-.62, .02, z0, z0 + h, mat('mred', lambda: labm(RD, 2.2))); pl(-.62, .02, z0, z0 + min(h, lim), mat('mgrn', lambda: labm(GRN, 2.0)), -.565); pl(-1.1, 1.1, z0 + lim - .012, z0 + lim + .012, mat('mgrn', lambda: 0), -.57); W_ = mat('mwht', lambda: labm((.9, .95, 1), 1.6))
    for i in range(12): pl(-1.1, -.95 if i % 5 else -.82, z0 + i * H_ / 11 - .008, z0 + i * H_ / 11 + .008, W_)
    def tx(s_, x, z, sz, m): c = bpy.data.curves.new('t', 'FONT'); c.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts', 'Rozha.ttf'), check_existing=True); c.body = s_; c.size = sz; c.align_x = 'CENTER'; c.align_y = 'CENTER'; o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.parent = par; o.location = (x, -.58, z); o.rotation_euler = (math.radians(90), 0, 0); c.materials.append(m)
    tx('SAFE LIMIT', .60, z0 + lim + .17, .20, mat('mgrn', lambda: 0)); tx('SMOKE', .60, 1.32, .34, W_); tx('%.0fx' % max(1, rise * .41 / .015), .60, .55, .72, mat('mred', lambda: 0)) if rise > .12 else None; v, f = ico(.09, 3); obj('led', v * (1, .5, 1) + (1.15, -.52, 1.78), f, mat('led%d' % (int(u * 3) % 2), lambda: labm(RD, 5 if int(u * 3) % 2 else .3)), parent=par)
class E:   # scientists lit fires in rebuilt Viking houses
    d = (11.2, 14.72)
    def set(s, r): home(r, cows=0); lamps(r, 1, 1.5); light('AREA', (-1, -12, 11), (0, 3, 9), 1100, (1, .86, .70), 3).parent = r
    def act(s, r, u, t):
        k = ss(.55, 1.15, u); hearth(empty(r, (0, 6, .05)), t, k=max(.05, ss(.7, 1.6, u)), e=100 + 1700 * ss(.7, 1.6, u)); q = ss(1.0, 2.4, u); plume(empty(r, (0, 6, 1.4)), t, 15, .5 * q + .01, 24); haze(r, t, 12.5, 16, 14, a=.6 * q + .01, y=(3, 24))
        COAT, PK = (.62, .075, .045), (.05, .06, .08); m = empty(r, (-3.0, 2.6, 10.45), (lerp(0, 9, k), 0, 38)); g = norse(m, blink(M('neutral', F('wry', smile=.4), ss(1.7, 2.2, u)), u, (.5, 2.4)), [((-1.62, -.35, -5.45), (-.6, .7, -.3)), (V3((1.1, -1.5, -4.2), (.75, -2.75, -3.6), k), (1, .3, -.4))], [DH[0], (GRIP, aim((-.2, -.8, -.5), (-1, 0, 0)))], LG, who=dict(nose=1.0, age=.3), hair=(.40, .18, .030, 1000), hcol=(.040, .022, .012), skin=(.42, .22, .13), iris=(.05, .03, .015), cloth=COAT, hose=PK, dress=0, plait=0, brd=(.10, 2200, 6, 1, .010), seed=4, headkw=dict(rot=(lerp(2, 12, k), 0, 0), gaze=(0, -10)), body=dict(skirt=0, belt=COAT))
        beam(m, (.72, -2.9, -3.6), (.45, -5.2, -5.6), .10, m=mat('steel', steelm), n=6); W_ = [((-1.42, -1.62, -4.55), (-1, .3, -.5)), ((.95, -1.6, -3.9), (1, .3, -.5))]
        m2 = empty(r, (3.8, 3.6, 10.3), (3, 0, -28)); g2 = norse(m2, blink(M('neutral', F('dread', open=.14, lid_up=.85), ss(2.2, 2.7, u)), u, (.9, 2.0)), W_, [(REST, aim((.8, -.5, .1), (0, .3, 1))), (REST, aim((-.8, -.45, .25), (0, 1, .1)))], LG, who=dict(nose=.85, nosew=.9, jaw=.86, chin=.9, age=.2), hair=(.95, .08, .028, 1500), hcol=(.16, .050, .018), skin=(.68, .42, .31), iris=(.12, .20, .10), cloth=(.05, .22, .30), hose=PK, dress=0, plait=0, seed=2, headkw=dict(rot=(lerp(6, -8, ss(2.1, 2.6, u)), 0, 6), gaze=(-6, lerp(-14, 6, ss(2.1, 2.6, u)))), body=dict(skirt=0, belt=(.05, .22, .30)))
        v, f = block((1.9, .10, 2.4), 4, 10, .03, .01); e = empty(m2, (-.35, -2.15, -3.75), (-58, 0, 8)); obj('clip', v, f, mat('clipb', lambda: Mat('clipb', (.12, .07, .035), rough=.6).m), parent=e); v, f = block((1.65, .03, 2.05), 4, 8, .01, .004); obj('paper', v + (0, -.07, -.05), f, mat('paper', paperm), parent=e); [obj('ink', *(lambda a: (a[0] + (-.62 + w_ / 2, -.095, .72 - .17 * i), a[1]))(block((w_, .012, .035), i, 3, .005, .002)), mat('inkl', lambda: Mat('inkl', (.03, .04, .10), rough=.8).m), parent=e) for i, w_ in enumerate((1.2, 1.0, 1.25, .7, 1.1, 1.2, .9, .5))]
        meter(sc_(r, (.2, 11.0, 7.0), .85), u); cam((lerp(.8, -.2, u / 3.5), lerp(-14.5, -12.8, u / 3.5), 9.6), (.2, 5, 7.6), 32, 5, (0, 4, 9))
class F_:   # the air was far worse than today's safe limit
    d = (14.72, 17.98)
    def set(s, r): home(r, cows=0); lamps(r, .8, .8, .4); light('AREA', (-5, -9, 11), (0, 0, 7), 420, (1, .82, .62), 2.5).parent = r
    def act(s, r, u, t):
        k = min(1, max(0, (u - .25) / 1.35)); k = 1 - (1 - k) ** 2.2; e = empty(r, (0, 0, 7.6), (0, 0, lerp(9, 3, u / 3.2))); meter(e, u, .02 + .98 * k * (1 + .012 * math.sin(u * 19))); hearth(empty(r, (3.6, 8, .05)), t, e=2200); R = np.random.RandomState(8); plume(empty(r, (3.6, 8, 1.4)), t, 15, 1.0, 22)
        for i in range(20): q = R.rand(5); x = ((q[0] * 16 + t * (.7 + .5 * q[4])) % 16) - 8; puff(r, (x, 1.8 + 5 * q[1], 5.5 + 8 * q[2]), 1.4 + 1.5 * q[3], .75 * min(1, (8 - abs(x)) / 1.6), i, t)
        z = ss(1.5, 2.6, u); cam((lerp(-1.6, -.4, u / 3.2), lerp(-12.6, -10.8, u / 3.2), 8.4), (0, 0, lerp(7.9, 7.9, z)), 44, 3.6, (0, -.6, 7.6))
class G:   # at the other end of the house live the cows
    d = (17.98, 20.42)
    def set(s, r): home(r); lamps(r, 1, .9)
    def act(s, r, u, t):
        hearth(empty(r, (0, 6, .05)), t); plume(empty(r, (0, 6, 1.4)), t, 15, .8, 22); haze(r, t, 12, 15, 9, y=(2, 13), a=.7); herd(r, t, up=(.75, .9, .7), bl=(19.6,)); z = ss(.1, 1.9, u); light('AREA', (0, 17, 12), (0, 27, 7), 900, (1, .80, .58), 3).parent = r
        cam((lerp(3.4, .6, z), lerp(-9, 11.5, z), lerp(6.4, 8.2, z)), (lerp(0, .3, z), 26, lerp(6.6, 6.9, z)), lerp(30, 32, z), 5, (0, lerp(12, 25, z), 7))
class H_:   # they keep warm, you keep the smell
    d = (20.42, 22.62)
    def set(s, r):
        clear(); longhouse(r, y0=-10, y1=13, hole=None); wattle(empty(r, (3.2, 9, 0)), 13, 6.0, 1); straws(r, -6, 7, -6, 5, .05, 3800, 1.0, 5); pat(empty(r, (-2.2, -2.3, .06)), 1.25, 0, 2); pat(empty(r, (3.9, -3.2, .06)), .9, .3, 4); world((.12, .15, .22), .5); light('AREA', (-5.5, -14, 11), (0, 0, 7), 2000, (1, .74, .48), 3).parent = r; light('AREA', (6, -14, 8), (0, 0, 7), 900, (.62, .76, 1), 4).parent = r; light('AREA', (0, 8, 13), (0, 2, 8), 900, (.8, .86, 1), 3).parent = r
    def act(s, r, u, t):
        k = ss(1.05, 1.4, u); c = sc_(r, (3.3, 4.9, .04 * math.sin(u * 2.4)), 1.45, (0, 0, -40)); at = vcow(c, u, up=.62, blink_=max(0, 1 - abs(u - .7) / .14)); breath(c, at(0, 1.9, -.05), (0, -.8, -.45), u, 1.4, 0, 1.4, 1); m = empty(r, (-1.75, .5, 10.5), (0, 0, lerp(16, 2, k))); mo = M(F('laugh', open=.06, squint=.3, lid_up=.6), F('effort', open=0, squint=.55, lid_up=.35, brow_in=-.02, smile=-.75), k); px = (0, -1.36, -.52); W1 = V3((1.5, -1.6, -3.1), (.40, -1.72, -1.22), k)
        you(m, mo, u, (.5,), arms=[DOWN[0], (W1, (1, .3, -.5))], hands=[DH[0], (dict(curl=lerp(0, 0, 0) or (.42, .72, .80, .84), thumb=.72, spread=.03), turn(aim((.35, -.6, .3), (-.3, .2, -1)), aim((-.30, .30, .85), (-.75, .55, -.1)), k))], rot=(lerp(0, -4, k), 0, lerp(8, -4, k)), gaze=(lerp(10, 24, k), 0))
        cam((lerp(-.3, .1, u / 2.2), lerp(-15.8, -14.8, u / 2.2), 9.4), (.35, 0, 8.3), 38, 3.8, (-.8, 0, 9.6))
class I_:   # before winter you counted the hay. Not enough for every cow?
    d = (22.62, 26.36)
    def set(s, r):
        clear(); longhouse(r, y0=-12, y1=22, hole=None); straws(r, -8, 8, -8, 9, .05, 4200, 1.0, 5); haystack(empty(r, (-4.0, 6.5, 0)), 7.0, 5.4, 2); wattle(empty(r, (4.6, 10.6, 0)), 10, 4.2, 1); world((.20, .22, .26), .5); light('AREA', (-5.5, -16, 11), (0, 3, 6), 2900, (1, .84, .62), 3).parent = r; light('AREA', (6, -16, 8), (0, 3, 6), 1200, (.66, .80, 1), 4).parent = r; light('AREA', (3, 5, 13), (3, 13, 7), 1000, (1, .85, .65), 2.5).parent = r
    def act(s, r, u, t):
        k = ss(2.15, 2.5, u); n = min(5, int(max(0, u - .72) / .17)); tap = max(0, math.sin((u - .72) / .17 * math.pi * 2)) * (.72 < u < 1.6); m = empty(r, (-.5, 1.2, 10.5), (3, 0, lerp(-10, 6, k))); mo = M(F('neutral', lid_up=.6, brow_in=.02, open=.05), F('dread', open=.12, brow_in=.14, lid_up=.85), k); A1 = V3((-2.15, -1.9, -2.7 + .28 * tap), DOWN[0][0], ss(1.65, 2.1, u)); q_ = ss(1.65, 2.1, u)
        you(m, mo, u, (1.7, 3.0), arms=[(A1, (-1, .3, -.6)), ((.95, -1.95, -3.35), (1, .2, -.5))], hands=[(grip(dict(curl=(.0, .8, .85, .88), thumb=.8), REST, q_), turn(aim((-.55, -.35, .55), (.2, -.6, -1)), DH[0][1], q_)), (GRIP, aim((-.75, -.4, .2), (0, .4, -1)))], rot=(lerp(4, 2, k), 0, lerp(-24, 26, k)), gaze=(lerp(-10, 20, k), lerp(-4, 0, k)))
        e = empty(m, (.42, -2.42, -3.15), (0, 74, 20)); v, f = timber((0, 0, -1.35), (0, 0, 1.75), .24, .20, 3, 12); obj('tally', v, f, mat('tly', lambda: wood_mat('tly', (.42, .28, .15), .6, (8, 8, .6))), parent=e)
        for i in range(9): v, f = block((.05, .24, .045), 2, 4, .0, 0); obj('nick', v + (0, 0, .45 + i * .13), f, mat('dkm', lambda: Mat('dkm', (.035, .018, .010), rough=.8).m), parent=e)
        for i, (x, c, kk) in enumerate(((2.2, (.235, .092, .034), 'vc'), (6.4, (.42, .27, .13), 'vy'))): vcow(sc_(r, (x + .2, 15.4, .04 * math.sin(t * 2 + i)), 1.4, (0, 0, -8 + 3 * math.sin(t + i))), t, col=c, dark=tuple(np.array(c) * .36), key=kk, up=.5 + .25 * k, blink_=max(0, 1 - abs(u - 2.9 - .3 * i) / .13))
        cam((lerp(-1.2, 1.1, ss(1.6, 2.7, u)), lerp(-16.6, -15.4, u / 3.7), 9.2), (lerp(-.7, .9, ss(1.6, 2.7, u)), 2, 7.7), 36, 4.2, (0, 0, 9))
class J_:   # then the weakest one became dinner
    d = (26.36, 28.58)
    def set(s, r): home(r); lamps(r, .8, 1.2); light('AREA', (-4, -1, 9), (0, 6, 4.5), 420, (1, .78, .5), 1.6).parent = r
    def act(s, r, u, t):
        hearth(empty(r, (0, 6, .05)), t, k=.95, e=1700); c = cauldron(empty(r, (0, 6, 2.5)), t, 1.35, 1, 11); steam(empty(r, (0, 6, 4.4)), t, 18, 1.6, 6, 1.0, (.4, 1.6)); haze(r, t, 12, 15, 9, y=(6, 26)); herd(r, t, 3, (.75, .0, .75), bl=(27.5,)) if 0 else None
        for i, (x, cc, kk) in enumerate(((-3.3, (.235, .092, .034), 'vc'), (3.3, (.42, .27, .13), 'vy'))): vcow(sc_(r, (x, 24.4, .04 * math.sin(t * 2 + i)), 1.45, (0, 0, -x * 4)), t, col=cc, dark=tuple(np.array(cc) * .36), key=kk, up=.7, blink_=max(0, 1 - abs(u - 1.35 - .3 * i) / .13))
        light('AREA', (0, 12, 12), (0, 21, 7), 1100, (1, .80, .58), 3).parent = r; a = .5; sp = empty(r, (.55 * math.cos(a), 6 + .55 * math.sin(a), 4.1), (18 * math.sin(a) - 8, 14 + 10 * math.cos(a), 0)); beam(sp, (0, 0, -.3), (0, 0, 4.6), .20, m=mat('ladle', lambda: wood_mat('ladle', (.34, .20, .10), .55, (8, 8, .6))), n=10)
        cam((lerp(2.0, .6, u / 2.2), lerp(-6.2, -5.0, u / 2.2), lerp(8.0, 7.6, u / 2.2)), (.0, 8, 5.2), 36, 4.5, (0, 5, 5))
class K_:   # now your head itches
    d = (28.58, 30.08)
    def set(s, r): home(r, cows=0); lamps(r, .8, 2.8)
    def act(s, r, u, t):
        hearth(empty(r, (2.5, 9, .05)), t); plume(empty(r, (2.5, 9, 1.4)), t, 15, .8, 18); sc = math.sin(u * 24); k = ss(.25, .55, u); m = empty(r, (0, 1, 10.45), (3, 3 * k, 0)); a_ = (-1.12 + .07 * sc, -.30, .30 + .16 * sc); b_ = (1.10 - .07 * sc, -.30, .34 - .16 * sc)
        you(m, M('neutral', F('effort', open=.16, squint=.6, lid_up=.4), k), u, arms=[(V3(DOWN[0][0], a_, k), (-1, .4, -.5)), (V3(DOWN[1][0], b_, k), (1, .4, -.5))], hands=[(dict(curl=(.42, .42, .44, .48), thumb=.3, spread=.16), turn(DH[0][1], aim((.42, .05, .90), (1, .1, -.3)), k)), (dict(curl=(.42, .42, .44, .48), thumb=.3, spread=.16), turn(DH[1][1], aim((-.42, .05, .90), (-1, .1, -.3)), k))], rot=(5, 5 * math.sin(u * 7) * k, 0), gaze=(0, 12))
        cam((.4, lerp(-13.4, -12.0, u / 1.5), 10.4), (0, 0, 9.6), 42, 3.4, (0, 0, 10.2))
class L_:   # lice
    d = (30.08, 31.02)
    def set(s, r):
        world((.35, .30, .26), .5); light('AREA', (-4, -6, 6), (0, 0, 0), 420, (1, .86, .68), 1.5).parent = r; light('AREA', (5, 2, 5), (0, 0, 0), 300, (.7, .84, 1), 2).parent = r; R = np.random.RandomState(4); n = 170; x = np.linspace(-8, 8, n) + R.normal(0, .06, n); q = np.linspace(-7, 15, 40); PT = np.stack([np.stack([x[i] + .5 * np.sin(q * .25 + i * .1) + .12 * np.sin(q * .9 + i), q, -.62 - R.rand() * .9 + .10 * np.sin(q * .7 + i * 2)], 1) for i in range(n)]); v, f = tubes(PT, np.full((n, 40), .088) * R.uniform(.8, 1.15, n)[:, None], 14)
        def hm(): m = Mat('strand', (.40, .22, .062), rough=.42); m.b.inputs['Coat Weight'].default_value = .3; m.bump(m.noise(9, 3, stretch=(1, 6, 1)), .35, .02); m.mul(m.ramp(m.noise(2, 4), [(.35, (.7, .62, .5)), (.65, (1.15, 1.1, 1.0))])); return m.m
        obj('strands', v, f, mat('strand', hm), parent=r); a, b = grid2(40, 40, 90, lambda x, y: -2.0 + .12 * np.sin(x * 1.7) * np.cos(y * 1.3)); obj('scalp', a, b, mat('scalp', lambda: (lambda m: (m.bump(m.noise(3, 5, .7), .6, .08), m.m)[1])(Mat('scalp', (.60, .32, .22), rough=.5, sss=.3))), parent=r)
    def act(s, r, u, t):
        for x, y, a, k, ph in ((.0, .1, 14, 1.0, 0), (-2.1, 3.6, -20, .8, 2), (2.3, 4.4, 24, .72, 4)): louse(sc_(r, (x + .10 * math.sin(u * 5 + ph), y - .85 * u, .06), k, (0, 0, a + 4 * math.sin(u * 8 + ph))), u * 15 + ph)
        cam((lerp(.6, .2, u), lerp(-4.6, -3.9, u), 7.2), (0, .55, 0), 44, 3.6, (0, -.4, .1))
class M_:   # that's why you never lose your comb
    d = (31.02, 32.88)
    def set(s, r): home(r, cows=0); lamps(r, .8, 2.8)
    def act(s, r, u, t):
        hearth(empty(r, (-2.6, 9, .05)), t); plume(empty(r, (-2.6, 9, 1.4)), t, 15, .8, 18); k = ss(.2, .55, u); m = empty(r, (-.45, 1, 10.45), (2, 0, 4)); w = V3((1.55, -1.9, -3.3), (1.52, -2.05, -1.95), k)
        you(m, M('neutral', F('laugh', open=.10, squint=.35, lid_up=.62), ss(.5, .9, u)), u, (.35, 1.4), arms=[DOWN[0], (w, (1, .3, -.7))], hands=[DH[0], (dict(curl=(.55, .60, .64, .68), thumb=.75), aim((-.15, -.15, 1), (-1, -.25, 0)))], rot=(0, 0, lerp(0, 9, k)), gaze=(lerp(0, 14, k), -4))
        c = empty(m, tuple(np.array(w) + (-.10, -.34, .98)), (4, lerp(14, -3, k), 8)); c.scale = (.34,) * 3; comb(c); light('AREA', (3.5, -8, 12), (1, -1, 9), 160, (1, .9, .75), 1).parent = r
        cam((lerp(.6, .2, u / 1.9), lerp(-11.4, -10.0, u / 1.9), 9.9), (.35, 0, 9.35), 44, 3.4, (.3, -1.2, 9.6))
class N_:   # and your stomach hurts
    d = (32.88, 34.30)
    def set(s, r): home(r); lamps(r, .8, 2.8)
    def act(s, r, u, t):
        hearth(empty(r, (0, 9.5, .05)), t); plume(empty(r, (0, 9.5, 1.4)), t, 15, .8, 18); k = ss(.35, .7, u); q = math.sin(u * 15) * .05 * k; m = empty(r, (0, 1, lerp(10.45, 9.95, k)), (lerp(2, 20, k), 0, 6)); LL = [(plant(p, lerp(2, 20, k), 0, lerp(0, -.5, k)), h) for p, h in LG]
        you(m, M('neutral', F('effort', open=.10, squint=.7, lid_up=.35, brow_in=.13, smile=-.8), k), u, arms=[(V3(DOWN[0][0], (.12, -1.28, -3.95 + q), k), (-1, .1, -.4)), (V3(DOWN[1][0], (-.12, -1.52, -3.65 + q), k), (1, .1, -.4))], hands=[(REST, turn(DH[0][1], aim((.95, -.05, -.05), (0, 1, 0)), k)), (REST, turn(DH[1][1], aim((-.95, -.05, -.05), (0, 1, 0)), k))], rot=(lerp(0, -8, k), 0, 0), gaze=(0, -8))
        cam((.8, lerp(-16.2, -14.8, u / 1.4), 9.2), (0, 0, 8.0), 40, 3.8, (0, -.8, 9))
def worm(par, t, seed=0, L=9):
    """A whipworm: three fifths as thin as a hair, then the thick end"""
    q = np.linspace(0, 1, 90); a = seed * 2.1; x = L * (q - .5); y = .75 * np.sin(q * 9 + t * 3 + seed) * (1 - .55 * q) + 1.5 * np.sin(q * 3 + seed); z = .28 + .20 * np.sin(q * 7 - t * 2 + seed); y = y + 1.7 * np.clip((q - .74) / .26, 0, 1) ** 2; r_ = np.where(q < .60, .050, .050 + .20 * smooth(.60, .72, q)) * np.clip((1.0 - q) / .02, .25, 1); v, f = tubes(np.stack([x, y, z + .1], 1)[None], r_[None], 14); e = empty(par, (0, 0, 0), (0, 0, math.degrees(a))); obj('worm', v, f, mat('worm', lambda: (lambda m: (setattr(m.b.inputs['Coat Weight'], 'default_value', .6), m.bump(m.noise(14, 3, stretch=(6, 1, 1)), .2, .01), m.m)[2])(Mat('worm', (.80, .58, .46), rough=.3, sss=.4))), parent=e); return e
class O_:   # worms
    d = (34.30, 35.12)
    def set(s, r):
        world((.4, .25, .22), .5); light('AREA', (-4, -6, 7), (0, 0, 0), 520, (1, .82, .70), 1.6).parent = r; light('AREA', (5, 3, 5), (0, 0, 0), 260, (1, .70, .75), 2).parent = r
        def gm(): m = Mat('gut', (.58, .16, .13), rough=.24, sss=.35); m.b.inputs['Coat Weight'].default_value = .6; m.mul(m.ramp(m.noise(.9, 5, .7), [(.34, (.62, .5, .5)), (.64, (1.15, 1.1, 1.05))])); m.bump(m.noise(3, 4), .4, .06); return m.m
        a, b = grid2(26, 30, 170, lambda x, y: .30 * np.sin(y * 1.5 + .8 * np.sin(x * .7)) + .15 * np.sin(x * 1.1 + y * .5) + .05 * x * x * .2); obj('gut', a, b, mat('gut', gm), parent=r)
    def act(s, r, u, t):
        for i, (x, y) in enumerate(((0, .4), (-.6, 3.2), (.9, -2.0), (1.6, 5.4))): worm(empty(r, (x, y, .15)), t, i * 1.35, 7.5)
        cam((.3, lerp(-8.6, -7.8, u), 8.2), (0, .6, 0), 42, 5, (0, 0, .3))
class P_:   # their eggs were found
    d = (35.12, 36.16)
    def set(s, r):
        clear(); world((.8, .75, .62), .55); v = np.array([(-30, 9, -30), (30, 9, -30), (30, 9, 30), (-30, 9, 30)], float); m = Mat('field', (0, 0, 0)); x = m.ramp(m.noise(.12, 3), [(.3, (.62, .60, .46)), (.7, (.86, .82, .66))]); m.l.new(x, m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = .85; obj('field', v, np.array([[0, 1, 2, 3]]), m.m, parent=r); light('AREA', (-5, -8, 7), (0, 0, 0), 500, (1, .95, .85), 3).parent = r; light('AREA', (3, 7, 2), (0, 0, 0), 300, (1, .9, .7), 4).parent = r
        R = np.random.RandomState(3)
        for i in range(46): p = (R.uniform(-5, 5), R.uniform(1, 6), R.uniform(-7, 7)); v, f = geo(('dbr', i % 7), lambda: block((.42, .2, .3), i, 7, .1, .12)); o = obj('dbr', v * R.uniform(.3, 1), f, mat('dbr', lambda: Mat('dbr', (.23, .13, .045), rough=.9).m), parent=r); o.location = p; o.rotation_euler = tuple(R.uniform(0, 6, 3))
        a = np.linspace(0, 2 * np.pi, 160, endpoint=False); q = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); V = np.concatenate([q * 2.62 + (0, -5, 0), q * 16 + (0, -5, 0)]); n = 160; F0 = np.array([(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]); obj('tube', V, F0, mat('dark', darkm), parent=r)   # the round field of a microscope
    def act(s, r, u, t):
        for i, (x, y, z, k, a) in enumerate(((-.75, 0, .5, 1.35, 28), (1.35, .8, 2.2, 1.0, -40), (1.0, 1.0, -2.5, 1.1, 75))): whipegg(empty(r, (x + .08 * math.sin(t * 2 + i), y, z + .10 * math.sin(t * 1.6 + i * 2)), (0, a + 6 * math.sin(t * 1.5 + i), 0)), k)
        roundegg(empty(r, (-1.9, .9, -1.8), (0, 20 + 5 * t, 0)), 1.15); roundegg(empty(r, (2.0, .4, -.2), (0, -30, 0)), 1.05); cam((0, lerp(-16.8, -15.8, u), 0), (0, 0, 0), 46)
def village(e, w, h, i):
    """A longhouse from outside: bowed ridge, thatch under thick snow, planks, a bare rim where the smoke comes out"""
    A = np.linspace(-1, 1, 90); B = np.linspace(-1, 1, 70); X, Y = np.meshgrid(A, B, indexing='ij'); n = X.size; ix = np.arange(n).reshape(X.shape); q = np.stack([ix[:-1, :-1], ix[1:, :-1], ix[1:, 1:], ix[:-1, 1:]], -1).reshape(-1, 4)
    ry = 5.4 - .9 * X ** 2; top = h - .8 * X ** 2; z = 3.2 + (top - 3.2) * (1 - np.abs(Y) ** 1.08); P0 = np.stack([(X * (w / 2 + .9)).ravel(), (Y * ry).ravel(), z.ravel()], 1)
    v = P0.copy(); v[:, 2] += .10 * noise3(P0 * (3, 1, 1), 1.4, 5); obj('th', v, q, mat('vth', lambda: strawm('vth', (.17, .12, .07), .38)), parent=e)
    ed = np.minimum(1 - np.abs(X), 1.03 - np.abs(Y)).ravel(); hole = np.exp(-(((P0[:, 0] - w * .12) / 1.1) ** 2 + (P0[:, 1] / 1.2) ** 2) ** 2); no = noise3(P0, .55, 3 + i); th_ = .62 * np.clip(ed * 9 + .55 * no, 0, 1) ** .6 * (1 - hole) + .16 * no + .07 * noise3(P0, 1.6, 8) - .12 - .4 * hole; v = P0.copy(); v[:, 2] += th_; v[:, 1] += np.sign(P0[:, 1]) * .25 * np.clip(th_, 0, 1); obj('sn', v, q, mat('snow', snowm), parent=e)
    W = [timber((x, s * 4.4, -1), (x, s * 4.4, 4.0), 1.1, .3, k + i * 9, 8) for s in (-1, 1) for k, x in enumerate(np.arange(-w / 2 + .5, w / 2, 1.15))] + [timber((s * (w / 2 - .2), y, -1), (s * (w / 2 - .2), y, 3.4 + (h - 4.6) * (1 - abs(y) / 5)), .3, 1.1, k + 40, 8) for s in (-1, 1) for k, y in enumerate(np.arange(-4.3, 4.5, 1.15))]
    many(e, 'vw', W, mat('vwall', lambda: wood_mat('vwall', (.17, .105, .06), .75, (6, 6, .6)))); [beam(e, (s * (w / 2 + .75), 5.0 * k, 3.0), (s * (w / 2 + .75), -1.0 * k, h + .75), .34, m=mat('vwall', lambda: 0), n=10) for s in (-1, 1) for k in (-1, 1)]
    s_ = w / 2 - .02; [beam(e, (k * s_, -1.0, 0), (k * s_, -1.0, 3.9), .3, m=mat('vdoor', lambda: wood_mat('vdoor', (.09, .055, .032), .8, (6, 6, .6))), n=8) or beam(e, (k * s_, 1.0, 0), (k * s_, 1.0, 3.9), .3, m=mat('vdoor', lambda: 0), n=8) for k in (-1, 1)]
    e['smoke'] = w * .12
class Q_:   # in a Viking toilet
    d = (36.16, 37.68)
    def set(s, r):
        clear(); world((.55, .68, .90), .75); light('SUN', (-7, -9, 11), (0, 0, 0), 2.6, (1, .90, .76), .03).parent = r; v = np.array([(-60, 42, -10), (60, 42, -10), (60, 42, 50), (-60, 42, 50)], float); m = Mat('ws', (0, 0, 0)); x = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(m.tc.outputs['Object'], x.inputs[0]); q = m.n.new('ShaderNodeMapRange'); m.l.new(x.outputs[2], q.inputs[0]); q.inputs[1].default_value = -4; q.inputs[2].default_value = 14; m.l.new(m.ramp(q.outputs[0], [(0, (.80, .82, .85)), (.5, (.50, .64, .80)), (1, (.24, .42, .66))]), m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = .8; o = obj('sky', v, np.array([[0, 1, 2, 3]]), m.m, parent=r); o.visible_shadow = False
        land(r, 70, 70, lambda p: .30 * noise3(p, .12, 1) + .08 * noise3(p, .6, 2) - 1.6 * np.exp(-((np.hypot(p[:, 0] / 1.55, p[:, 1] - .6) / 1.35) ** 6)), 420, mat('snow', snowm)); wattle(empty(r, (0, 3.2, 0)), 9, 5.4, 1); wattle(empty(r, (-4.5, .6, 0), (0, 0, 90)), 5.4, 5.4, 2); wattle(empty(r, (4.5, .6, 0), (0, 0, 90)), 5.4, 5.4, 3); [obj('cap', *tubes(np.stack([np.linspace(-4.6, 4.6, 40), 3.2 + 0 * np.linspace(0, 1, 40), 5.45 + .06 * np.sin(np.linspace(0, 20, 40))], 1)[None], (.26 + .06 * np.sin(np.linspace(0, 17, 40)))[None], 12), mat('snow', snowm), parent=r)]
        f = P.Field([-3.2, -1.0, 2.3], [3.2, 1.0, 3.0], .035); f.add(box(f, (0, 0, 2.62), (2.95, .92, .17), .06), .02, (1, 1, 1)); f.cut((np.hypot(f.x, f.y * 1.0) - .62).astype(np.float32), .06); v, q, c = f.mesh(); obj('seat', v + (0, .6, 0), q, mat('seatw', lambda: wood_mat('seatw', (.30, .19, .10), .6, (.6, 6, 6))), parent=r)
        for s_ in (-1, 1): v, q = timber((s_ * 2.45, .6, -.4), (s_ * 2.45, .6, 2.5), .75, 1.5, 4 + s_, 10); obj('leg', v, q, mat('seatw', lambda: 0), parent=r)
        for i, (x, y, w_, h_, a) in enumerate(((-9.5, 27, 15, 9.6, 34), (10.5, 36, 17, 10.4, -38))): village(empty(r, (x, y, 1.0), (0, 0, a)), w_, h_, i)
        obj('pit', *(lambda a: (a[0] * (1.9, 1.15, 1) + (0, .6, -1.35), a[1]))(lathe([(.001, 0), (1, 0)], 40)), mat('muck', muck_mat), parent=r); s.r = r
    def act(s, r, u, t):
        for i, (x, y, a, d_, h_) in enumerate(((-9.5, 27, 34, 1.8, 9.2), (10.5, 36, -38, 2.04, 10))): plume(empty(empty(r, (x, y, 1.0), (0, 0, a)), (d_, 0, h_)), t + i * 2, 9, .9, 16, s0=.5, s1=2.6, dx=1.2)
        flakes(r, t, 420, 9, (-9, 10), (-1, 16), .055, 2.4, 3); steam(empty(r, (0, .6, 2.9)), t, 12, .6, 3.6, .9, (.25, .9)); z = ss(0, 1.5, u); cam((lerp(3.2, 1.6, z), lerp(-17.5, -14.2, z), lerp(8.0, 7.4, z)), (0, .6, lerp(5.0, 4.5, z)), 40, 6, (0, 0, 3))
class R_:   # but hold on, tomorrow is Saturday
    d = (37.68, 39.72)
    def set(s, r): home(r, cows=0); lamps(r, 1, 3.0)
    def act(s, r, u, t):
        hearth(empty(r, (-2.8, 9, .05)), t); plume(empty(r, (-2.8, 9, 1.4)), t, 15, .8, 18); k = ss(.0, .3, u); k2 = ss(1.35, 1.7, u); m = empty(r, (0, 1, 10.45 + .10 * abs(math.sin(u * 9)) * k2), (1, 0, 0)); A2 = V3(V3(DOWN[1][0], (1.75, -1.75, -1.75), k), (2.3, -1.15, -.55), k2); A1 = V3(DOWN[0][0], (-2.3, -1.15, -.55), k2)
        you(m, M(M('neutral', F('wry', open=.10, lid_up=.95, brow_out=.12, brow_in=.10), k), F('laugh', open=.42, squint=.25, lid_up=.72, brow_out=.12), k2), u, (.7, 1.3), arms=[(A1, (-1, .3, -.8)), (A2, (1, .3, -.8))], hands=[(grip(REST, FIST, k2), turn(DH[0][1], aim((.1, -.1, 1), (.3, -1, 0)), k2)), (grip(dict(curl=(.0, .80, .85, .88), thumb=.85), FIST, k2), turn(turn(DH[1][1], aim((-.05, -.1, 1), (-.2, -1, 0)), k), aim((-.1, -.1, 1), (-.3, -1, 0)), k2))], rot=(lerp(0, -5, k2), 0, 0), gaze=(0, 0))
        cam((.5, lerp(-14.2, -13.0, u / 2), 10.0), (0, 0, 9.3), 41, 3.6, (0, 0, 10))
class S_:   # in Old Norse that meant washing day
    d = (39.72, 42.36)
    def set(s, r):
        clear(); longhouse(r, y0=-9, y1=9, hole=None); world((.16, .18, .24), .5); light('AREA', (-5, -13, 11), (0, 2, 7), 1500, (1, .80, .54), 2.2).parent = r; light('AREA', (6, -13, 8), (0, 2, 7), 600, (.66, .80, 1), 4).parent = r
        v, f = timber((-3.9, 3.0, 9.6), (3.9, 3.0, 9.6), 2.3, .42, 8, 30, (0, 0, 1)); v2, f2 = block((7.8, .42, 2.3), 8, 30, .12, .03); obj('board', v2 + (0, 3.0, 9.7), f2, mat('board', lambda: wood_mat('board', (.36, .225, .120), .6, (.5, 6, 6))), parent=r); text(r, 'laugardagr', (0, 2.755, 9.62), 1.42, (.035, .017, .009))
        for x in (-3.3, 3.3): v, f = tubes(np.array([[(x, 2.9, 10.8), (x * .98, 2.9, 12.2), (x * .97, 3.0, 13.9)]]), np.full((1, 3), .07), 8); obj('rope', v, f, mat('rope', lambda: cloth_mat('rope', (.42, .30, .15), 50)), parent=r)
        beam(r, (-9, 3.2, 14.0), (9, 3.2, 14.0), .8, .8, mat('soot1', lambda: sootw(1)), 3, 20); B_ = mat('soot2', lambda: sootw(2)); v, f = block((9, 3.4, .35), 6, 24, .05, .02); obj('tb', v + (0, 1.4, 4.3), f, mat('tab2', lambda: wood_mat('tab2', (.25, .15, .08), .6, (.7, 6, 6))), parent=r); [beam(r, (x, 1.4, 0), (x, 1.4, 4.2), .5, m=B_, n=8) for x in (-3.8, 3.8)]
        c = sc_(r, (2.45, 1.9, 5.22), .52, (-14, 0, -6)); comb(c); e = empty(r, (-2.8, 1.0, 4.5)); [obj('cloth', *(lambda a: (a[0] + (0, 0, .16 + .3 * i), a[1]))(block((2.0 - .1 * i, 1.6 - .1 * i, .28), i, 14, .12, .05)), mat('lin%d' % i, lambda: cloth_mat('lin', (.62, .55, .42), 60, .4)), parent=e) for i in range(3)]
        v, f = lathe([(.001, .05), (.9, .06), (1.25, .55), (1.36, 1.05), (1.28, 1.05), (1.15, .6), (.85, .18), (.001, .16)], 60, .01); s.bw = (v, f)
    def act(s, r, u, t):
        e = empty(r, (0, .7, 4.48)); obj('bowl', *s.bw, mat('bowl', lambda: wood_mat('bowl', (.33, .19, .09), .5, (3, 3, 1))), parent=e); k = np.linspace(0, 1, 40); v, f = lathe([(1.20 * q + .001, .84) for q in k], 70); rr = np.hypot(v[:, 0], v[:, 1]); v[:, 2] += .025 * np.sin(rr * 14 - t * 11) * np.exp(-rr * .9); obj('w', v, f, mat('bath', lambda: Mat('bath', (.20, .28, .28), rough=.05).m), parent=e); steam(empty(r, (0, .7, 5.5)), t, 20, 1.2, 4.6, 1.1, (.35, 1.3)); cam((lerp(1.6, -.4, u / 2.6), lerp(-13.6, -12.2, u / 2.6), 9.2), (0, 2, 7.9), 40, 4.2, (0, 2, 9.4))
class T_:   # hot water, clean hair, one good day. And then back to the cow
    d = (42.36, 47.9)
    def set(s, r): home(r, cows=0); lamps(r, 1, 3.2, .5); s.f = 0; v, f = block((2.4, 1.8, 1.7), 5, 12, .12, .03); obj('stl', v + (-4.4, -.2, .85), f, mat('soot1', lambda: sootw(1)), parent=r)
    def act(s, r, u, t):
        hearth(empty(r, (-3.6, 9.5, .05)), t); plume(empty(r, (-3.6, 9.5, 1.4)), t, 15, .8, 18); b = empty(r, (-.4, .4, .05)); bigtub(b, 2.95, 3.2, 5.0, t, .86); steam(empty(r, (-.4, 1.4, 4.6)), t, 24, 4.6, 7, .45, (.5, 1.7)); k = ss(3.05, 3.5, u); k0 = ss(.1, .5, u); k3 = ss(3.75, 4.1, u); m = empty(r, (-.4, .7, 6.95 + .05 * math.sin(u * 2)), (-7, 0, 3)); mo = M(M(F('laugh', open=.10, squint=.45, lid_up=.12, smile=.9), F('laugh', open=.05, squint=.4, lid_up=.45), ss(1.0, 1.4, u)), F('wry', open=.0, lid_up=.58, brow_in=-.02, smile=-.35), k)
        SK = (.66, .40, .28); g = norse(m, blink(mo, u, (2.2, 4.5)), [((-2.95, -1.35, -1.75), (-1, -.1, -.6)), ((2.95, -1.35, -1.75), (1, -.1, -.6))], [(REST, aim((-.25, -.9, -.25), (0, 0, -1))), (REST, aim((.25, -.9, -.25), (0, 0, -1)))], None, dress=0, plait=0, hair=(1.75, .060, .030, 1900), cloth=SK, body=dict(sleeve=.05, skirt=1, belt=SK), headkw=dict(rot=(lerp(-9, 0, k), 0, lerp(0, 14, k3)), gaze=(lerp(0, 24, k), 0), dirt=0), **YOU)
        en = ss(2.75, 3.45, u); c = sc_(r, (lerp(8.6, 4.55, en), lerp(7.4, 5.7, en), .05 * math.sin(u * 2)), 1.45, (0, 0, lerp(-24, -37, en))); at = vcow(c, u, up=.62, blink_=max(0, 1 - abs(u - 4.3) / .14)); breath(c, at(0, 1.9, -.05), (0, -.8, -.45), u, 1.5, -3.5 if u > 3.5 else 9, 1.0 * (u > 3.5), 1)
        z = ss(2.7, 3.6, u); cam((lerp(-1.4, .4, z), lerp(-17.0, -16.0, u / 5.4), 10.2), (lerp(-.4, .75, z), 0, lerp(6.9, 7.3, z)), 40, 4.2, (0, 0, 7.6))
SHOTS = [A, B, C, D, E, F_, G, H_, I_, J_, K_, L_, M_, N_, O_, P_, Q_, R_, S_, T_]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
