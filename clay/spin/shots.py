"""What if Earth spun twice as fast. Facts: weight at the equator (own calculation: 4 x the centrifugal pull of today = 1.0 % less, 70.0 -> 69.3 kg), length of the year (365.24 x 2 = 730 days), sea level (own calculation on measured heights of land and sea floor, same amount of water, rock that gives a little: level by latitude in orbit.level; direction and drowned tropics as in Popular Science / Esri), satellites that keep pace with the ground (Popular Science), days of about 18 hours 1.4 billion years ago and the Moon's brake (Meyers and Malinverno 2018, UW-Madison)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from orbit import *
from london import londoner
from rome import *
from bugs import flower
from man import MATS
S = 5.2
sc_ = lambda par, at, k, rot=(0, 0, 0): (lambda e: (setattr(e, 'scale', (k,) * 3), e)[1])(empty(par, at, rot))
hz = lambda H, x, y: float(H(np.array([x]), np.array([y]))[0])
def tilted(r, at=(0, 0, 0), tilt=23.4): return empty(r, at, (0, tilt, 0))
YOU = dict(fat=-.25, who=dict(nose=.98, age=.12, chin=.95), hair=(.46, .22, .032, 1100), hcol=(.050, .024, .010), cloth=(.60, .33, .045), hose=(.045, .085, .20), iris=(.09, .16, .10), seed=1, cuffs=0, buttons=0, band=0, belt=(.045, .085, .20))
LG = [((-.60, 0, -10.2), (0, -1, 0)), ((.60, 0, -10.2), (0, -1, 0))]
DOWN = [((-1.62, -.35, -5.45), (-.6, .7, -.3)), ((1.62, -.35, -5.45), (.6, .7, -.3))]; DH = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
def you(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, **hk): return londoner(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, [(None if a is None else dict(a, dirt=0, lines=0), b) for a, b in hands], legs, headkw=dict(dict(dirt=0), **hk), body=dict(skirt=0, sleeve=.86), **YOU)
loc_ = lambda m, p: (bpy.context.view_layer.update(), tuple(m.matrix_world.inverted() @ Vector(p)))[1]
def sky(r, c0, c1, e=.95, z0=-10, z1=20): MATS.pop('sky', None); back(r, c0, c1, z0=z0, z1=z1, e=e)
def ambient(c, k): w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (*c, 1); w[1].default_value = k
def stars(r, a, y=25.4, n=170):
    if a < .02: return
    R = np.random.RandomState(3); v, f = ico(1, 1); p = np.stack([R.uniform(-15, 15, n), 0 * R.rand(n) + y, R.uniform(1, 24, n)], 1); s = R.uniform(.02, .065, n) * a; obj('stars', (v[None] * s[:, None, None] + p[:, None]).reshape(-1, 3), (f[None] + (np.arange(n) * len(v))[:, None, None]).reshape(-1, 3), mat('star', lambda: labm((1, .95, .8))), parent=r)
def disc(r, p, R, c, e=3): m = Mat('sunm', (0, 0, 0)); m.b.inputs['Emission Color'].default_value = (*c, 1); m.b.inputs['Emission Strength'].default_value = e; v, f = ico(R, 4); o = obj('sunball', v, f, m.m, parent=r); o.location = p; o.visible_shadow = False; o.visible_diffuse = False; return o
def rooftm(): m = Mat('rtile', rough=.7, attr=True); m.mul(m.ramp(m.noise(3, 5, .7), [(.32, (.66, .60, .56)), (.62, (1.12, 1.1, 1.06))])); m.bump(m.noise(20, 4), .3, .01); return m.m
def wallm(): m = Mat('wallp', (.66, .60, .49), rough=.9); m.mul(m.ramp(m.noise(1.2, 5, .7), [(.32, (.80, .77, .72)), (.62, (1.06, 1.05, 1.03))])); m.bump(m.noise(2, 5, .7), .35, .05); m.bump(m.noise(22, 4, .7), .3, .01); return m.m
def house(par, lit=0, W=4.0, D=3.4, H=2.6, dish=0):
    """A small house: rendered walls, tiled roof, a door on a step, windows that can be lit"""
    WL = mat('wallp', wallm); v, f = block((W, D, H), 3, 40, .06, .03); obj('walls', v + (0, 0, H / 2), f, WL, parent=par); T = 1.75; ov = .38
    def gable(): x = W / 2 - .01; V = np.array([(-x, -D / 2, H - .05), (-x, D / 2, H - .05), (-x, 0, H + T), (x, -D / 2, H - .05), (x, D / 2, H - .05), (x, 0, H + T)], float); return V, np.array([(0, 2, 1), (3, 4, 5)])
    v, f = gable(); obj('gable', v, f, WL, smooth=False, parent=par)
    def tiles():
        R = np.random.RandomState(4); V, Q, C, k = [], [], [], 0; sl = math.hypot(D / 2 + ov, T * (1 + ov / (D / 2))); n = 11
        for side in (-1, 1):
            u = np.array((0, side * (D / 2 + ov), -T * (1 + ov / (D / 2)))) / sl; nr = np.array((0, side * T, D / 2)); nr = nr / np.linalg.norm(nr)
            for i in range(n):
                for a in range(19):
                    w = (W + 2 * ov) / 18.5; x = -W / 2 - ov + (a + .5 * (i % 2)) * w; b, g = block((w * .96, sl / n * 1.35, .085), R.randint(99), 5, .03, .012); c = np.array((0, 0, H + T + .06)) + u * (i + .55) * sl / n + nr * .05; ti = .07; uu = unit((u + nr * ti)[None])[0]; nn = unit((nr - u * ti)[None])[0]; V.append(np.array((x, 0, 0)) + c + b[:, :1] * (1, 0, 0) + b[:, 1:2] * uu + b[:, 2:] * nn); Q.append(g + k); k += len(b); C.append(np.tile(np.array((.40, .115, .055)) * R.uniform(.72, 1.22) * (1, R.uniform(.85, 1.2), 1), (len(b), 1)))
        return np.concatenate(V), np.concatenate(Q), np.concatenate(C)
    v, f, c = geo('tiles', tiles); obj('tiles', v, f, mat('rtile', rooftm), c, parent=par); beam(par, (-W / 2 - ov, 0, H + T + .10), (W / 2 + ov, 0, H + T + .10), .20, m=mat('ridge', lambda: Mat('ridge', (.30, .085, .042), rough=.7).m), n=8)
    WD = mat('whitew', lambda: Mat('whitew', (.70, .68, .62), rough=.5).m); [beam(par, (s_ * (W / 2 + ov - .02), y * (D / 2 + ov * .8), H - T * ov * .8 / (D / 2)), (s_ * (W / 2 + ov - .02), 0, H + T), .10, m=WD, n=6) for s_ in (-1, 1) for y in (-1, 1)]
    v, f = block((.62, .62, 1.7), 9, 12, .05, .04); obj('chim', v + (-1.1, .55, H + T + .1), f, mat('rtile2', lambda: Mat('rtile2', (.27, .10, .06), rough=.85).m), parent=par); [obj('pot', *(lambda a: (np.array(a[0]) + (-1.1 + dx, .55, H + T + .9), a[1]))(lathe([(.10, 0), (.12, .02), (.10, .32), (.13, .36), (.09, .36), (.08, .1)], 16)), mat('rtile2', lambda: 0), parent=par) for dx in (-.14, .14)]
    y = -D / 2 - .02
    def glow(): m = Mat('winlit', (.02, .02, .02), rough=.1); m.b.inputs['Emission Color'].default_value = (1, .56, .20, 1); m.b.inputs['Emission Strength'].default_value = 4.2 * lit; m.b.inputs['Coat Weight'].default_value = 1; return m.m
    gm = glow()
    for x, z, w, h in ((-1.15, 1.45, .95, 1.05), (1.35, 1.45, .75, 1.05)):
        v = np.array([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], float); obj('pane', v + (x, y - .02, z), np.array([[0, 1, 2, 3]]), gm, parent=par)
        for a, b in (((-w / 2, -h / 2), (w / 2, -h / 2)), ((-w / 2, h / 2), (w / 2, h / 2)), ((-w / 2, -h / 2), (-w / 2, h / 2)), ((w / 2, -h / 2), (w / 2, h / 2)), ((0, -h / 2), (0, h / 2)), ((-w / 2, .12), (w / 2, .12))): beam(par, (x + a[0], y - .06, z + a[1]), (x + b[0], y - .06, z + b[1]), .085 if a[0] and a[1] and a[1] != .12 else .05, m=WD, n=6)
        beam(par, (x - w / 2 - .1, y - .12, z - h / 2 - .06), (x + w / 2 + .1, y - .12, z - h / 2 - .06), .13, .26, m=WD, n=6)
    v, f = block((.95, .10, 1.95), 5, 14, .03, .01); obj('door', v + (.28, y - .05, 1.12), f, mat('doorp', lambda: Mat('doorp', (.035, .19, .20), rough=.4).m), parent=par); [beam(par, a, b, .10, m=WD, n=6) for a, b in (((-.24, y - .07, .1), (-.24, y - .07, 2.2)), ((.80, y - .07, .1), (.80, y - .07, 2.2)), ((-.29, y - .07, 2.16), (.85, y - .07, 2.16)))]; [obj('pnl', *(lambda a: (a[0] + (.28 + dx, y - .11, z), a[1]))(block((.32, .04, h), 2, 8, .02, .005)), mat('doorp', lambda: 0), parent=par) for dx in (-.2, .2) for z, h in ((.62, .62), (1.45, .78))]; v, f = ico(.05, 3); obj('knob', v + (.64, y - .16, 1.05), f, mat('brass', brass), parent=par); v, f = block((1.5, .9, .22), 7, 14, .06, .03); obj('step', v + (.28, y - .42, .08), f, mat('stone', stone_mat), np.tile((.30, .27, .23), (len(v), 1)), parent=par)
    if lit > .02: light('AREA', (-1.15, y - .35, 1.4), (-1.15, y - 3, .4), 60 * lit, (1, .58, .25), .8).parent = par; light('POINT', (.95, y - .35, 2.35), e=38 * lit, col=(1, .62, .30), size=.08).parent = par
def tree(par, seed=2, s=1): j, v, f, c = jungle(par, seed, s, (.075, .165, .030)); obj('leaf', v, f, mat('leaf', leafm), c, parent=j)
HILL = lambda x, y: .55 * np.exp(-((x - .2) ** 2 + (y - 1.6) ** 2) / 11) * 1.6 + .08 * np.sin(x * .9 + 1) + .06 * np.sin(y * 1.1)
def garden(e, t): H = HILL; pth = lambda x, y: smooth(.34, .62, np.abs(x - .78 - .25 * np.sin(y * .8 + .6)) + 9 * (y > -.6)); hs = lambda x, y: smooth(0, .25, np.maximum(np.abs(x - .5) - 2.1, np.abs(y - 1.5) - 1.85)); G = lambda x, y: pth(x, y) * hs(x, y); slab(e, H, lambda x, y, z: GRASS * (1 + .12 * np.sin(x * 2.1 + y))[..., None] * G(x, y)[..., None] + np.array((.42, .31, .19)) * (1 - G(x, y)[..., None]), S, 2.0); grass(e, H, G, 34000, S - .06, .34, wind=t); return H
def homestead(r, e, t, lit): H = garden(e, t); house(empty(e, (.5, 1.5, hz(H, .5, 1.5) - .22)), lit); [tree(empty(e, (x, y, hz(H, x, y) - .06)), sd, k) for x, y, sd, k in ((-3.5, 2.6, 2, 1.25), (4.1, 3.4, 5, 1.0))]; [flower(e, k, (x, y, hz(H, x, y) - .04), h, .30, 1, i, 0, (24, 0)) for i, (k, x, y, h) in enumerate((('pink', -1.8, -.75, .7), ('sun', -1.3, -.72, .85), ('daisy', -2.3, -.6, .65), ('blue', -.75, -.75, .6), ('poppy', 2.2, -.7, .7), ('daisy', 2.65, -.55, .6), ('pink', 3.05, -.8, .7)))]; return H
class A:   # what if Earth spun twice as fast?
    d = (0, 2.25)
    def set(s, r): space(r); sunlit(r)
    def act(s, r, u, t): k = 1 + ss(.7, 1.3, u); a = 60 * u + 190 * max(0, u - .7); e = empty(tilted(r, (0, 0, .1)), (0, 0, 0), (0, 0, 20 + a)); earth(e, 3.3); clouds(e, 3.3, .12 * u); cam((0, lerp(-25, -22, u / 2.3), 1.2), (0, 0, .15), 50)
class B:   # the sun comes up, and six hours later it is dark
    d = (2.25, 5.52)
    def set(s, r): studio(r, sun=.01)
    def act(s, r, u, t):
        q = -.10 + 1.24 * u / 2.55; q = min(q, 1.16); a = math.pi * q; h = math.sin(a); dayl = float(smooth(-.10, .30, h)); red = float(np.exp(-((h - .08) / .22) ** 2)); L = lambda x, y, k: tuple(np.array(x) * (1 - k) + np.array(y) * k)
        lo = L(L((.012, .022, .075), (.42, .66, .82), dayl), (.95, .42, .14), red * .85); hi = L(L((.003, .006, .030), (.05, .22, .60), dayl), (.12, .16, .42), red * .5); sky(r, lo, hi, e=.95); stars(r, 1 - float(smooth(-.12, .12, h))); ambient(L((.13, .21, .50), (.50, .62, .80), dayl), .34 + .16 * dayl)
        if h > -.06: disc(r, (-9.6 * math.cos(a), 24, -1.0 + 13.2 * h), 1.25, L((1, .80, .42), (1, .38, .10), red), 3.6)
        if h > -.05: light('SUN', (-15 * math.cos(a), -4 + 3 * (1 - h), 15 * max(h, .03)), (0, 0, 0), 4.6 * dayl, L((1, .93, .80), (1, .55, .26), red), .03).parent = r
        light('AREA', (6, -12, 9), (0, 0, 1), 480 - 160 * dayl, L((.35, .48, 1), (.85, .92, 1), dayl), 6).parent = r; lit = float(smooth(.18, -.02, h))
        e = empty(r, (0, 0, -1.7), (0, 0, -8 + 4 * u)); H = homestead(r, e, t, lit); x, y = -1.0, -2.55; m = sc_(e, (x, y, hz(H, x, y) + 10.55 * .235), .235, (0, 0, 14)); k = ss(2.3, 2.8, u); g_ = float(np.clip(-9.6 * math.cos(a) / 9.6, -1, 1)); you(m, M(F('neutral', smile=.55, lid_up=.55, cheeks=.4), F('dread', open=.30, brow_in=.06, lid_up=.9), k), u, (1.2,), rot=(-14 * dayl, 0, 34 * g_ - 14), gaze=(14 * g_, 10 * dayl))
        cam((lerp(-.6, .6, u / 3.3), -22.5, 5.4), (0, 0, 1.75), 50, 3.2, (0, -3, .8))
class C:   # your birthday? Wait 730 days
    d = (5.52, 9.18)
    def set(s, r): studio(r, (.62, .55, .52), .42, 3.6, (-9, -12, 15)); back(r, (.62, .26, .20), (.20, .10, .22), z0=-4, z1=14)
    def act(s, r, u, t):
        k = ss(1.35, 1.9, u); m = empty(r, (0, 1.9, 7.2 - .10 * k + .03 * math.sin(t * 2.4)), (4, 0, 0)); W1 = V3((-1.55, -2.35, -3.35), (-1.45, -2.45, -3.65), k); you(m, M(F('laugh', open=.30, lid_up=.55, squint=.35), F('shame', brow_in=.12, lid_up=.45, smile=-.7), k), u, (.55, 2.6), arms=[(W1, (-1, .3, -.6)), ((1.55, -2.35, -3.35), (1, .3, -.6))], hands=[(REST, aim((.5, -.8, -.1), (0, 0, -1))), (REST, aim((-.5, -.8, -.1), (0, 0, -1)))], legs=[((-.8, -2.35, -7.0), (-.15, -1, .9)), ((.8, -2.35, -7.0), (.15, -1, .9))], rot=(lerp(-2, 11, k), lerp(4 * math.sin(u * 5), 0, k), 0), gaze=(0, lerp(0, -16, k)))
        hd = empty(m, (0, .16, -1.63), (lerp(-2, 11, k), lerp(4 * math.sin(u * 5), 0, k), 0)); h_ = empty(hd, (0, -.10, 2.15), (-7, 0, 0)); v, f = lathe([(.66, 0), (.68, .02), (.02, 1.75), (.001, 1.75)], 60); v = np.array(v, float); a = np.arctan2(v[:, 1], v[:, 0]); 
        def hatgeo():
            z = np.linspace(0, 1.75, 90); q = np.linspace(0, 2 * np.pi, 120, endpoint=False); Q, Z = np.meshgrid(q, z); R_ = .67 * (1 - Z / 1.76); st = np.sin(Q * 1 + Z * 7) > 0; c = np.where(st[..., None], np.array((.62, .04, .05)), np.array((.75, .68, .52))); i = np.arange(Q.size).reshape(Q.shape); j = np.roll(i, -1, 1); return np.stack([R_ * np.cos(Q), R_ * np.sin(Q), Z], 2).reshape(-1, 3), np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4), c.reshape(-1, 3)
        v, f, c = geo('hat', hatgeo); obj('hat', v, f, mat('card', lambda: Mat('card', rough=.55, attr=True).m), c, parent=h_); v, f = ico(1, 3); R = np.random.RandomState(2); w = unit(R.normal(0, 1, (140, 3))); P_ = np.stack([w * 0, w * .15, w * .27], 1) + (0, 0, 1.76); a, b = tubes(P_, np.tile([.022, .018, .006], (140, 1)), 5); obj('pom', a, b, mat('pom', lambda: Mat('pom', (.80, .56, .08), rough=.7).m), parent=h_)
        T = mat('tab', lambda: wood_mat('tab', (.20, .105, .048), .5, (.7, 9, 9))); v, f = block((11, 5.2, .35), 3, 30, .08, .02); obj('table', v + (0, -1.9, 3.05), f, T, parent=r); v, f = grid_(6.2, lambda x, y: 0 * x, 160); q = v[:, 1] / 6.2; obj('skirt', np.stack([v[:, 0], -4.34 - .10 * np.sin(v[:, 0] * 4.2 + .6 * np.sin(v[:, 0])) * (1 - q) ** .7, -1.0 + 1.95 * (q + 1)], 1), f, mat('skirt', lambda: cloth_mat('skirt', (.60, .17, .12), 40, .3)), parent=r)
        cake(empty(r, (-1.75, -2.6, 3.23)), t, 1 - ss(1.05, 1.35, u)); counter(sc_(r, (1.80, -3.0, 3.23), .92, (0, 0, 7)), lerp(1, 730, ss(1.55, 2.75, u) ** 1.0))
        light('AREA', (5, -8, 9), (0, 0, 5), 420, (1, .80, .60), 3).parent = r; cam((lerp(.5, .1, u / 3.6), lerp(-17.5, -16.4, u / 3.6), 8.3), (lerp(0, .08, u / 3.6), 0, 5.75), 44, 2.8, (0, -.4, 6.4))
def cake(par, t, lit):
    def go():
        f = P.Field([-1.6, -1.6, -.1], [1.6, 1.6, 2.1], .035); r_ = np.hypot(f.x, f.y); tier = lambda z0, z1, R: np.maximum(r_ - R, np.abs(f.z - (z0 + z1) / 2) - (z1 - z0) / 2).astype(np.float32); f.add(tier(.05, 1.0, 1.28), .06, (.27, .115, .045)); f.add(tier(1.0, 1.75, .82), .04, (.27, .115, .045)); a = np.arctan2(f.y, f.x)
        for R, z, s in ((1.28, 1.0, 1), (.82, 1.75, 2)): dr = z - .16 - .17 * np.maximum(0, np.sin(a * (11 if R > 1 else 8) + s)) - .08 * np.sin(a * 5 + s); f.add(np.maximum(np.maximum(r_ - R - .06, f.z - z - .05), dr - f.z).astype(np.float32) + .015, .05, (.72, .62, .50))
        return f.mesh()
    v, f, c = geo('cake', go); m = mat('cakem', lambda: (lambda m: (m.bump(m.noise(9, 4, .7), .35, .02), m.m)[1])(Mat('cakem', rough=.45, sss=.12, attr=True))); obj('cake', v, f, m, c, parent=par); v, f = lathe([(.001, .0), (1.65, .0), (1.75, .07), (1.62, .06), (.001, .05)], 60); obj('plate', v, f, mat('plate', lambda: Mat('plate', (.62, .66, .68), rough=.15).m), parent=par); R = np.random.RandomState(1)
    for i in range(15):
        a = i * 2 * math.pi / 15; v, f = ico(.13, 3); obj('berry', v * (1, 1, .95) + (1.13 * math.cos(a), 1.13 * math.sin(a), 1.14), f, mat('berry', lambda: (lambda m: (setattr(m.b.inputs['Coat Weight'], 'default_value', .8), m.m)[1])(Mat('berry', (.50, .012, .030), rough=.25))), parent=par)
    for i in range(6):
        a = i * math.pi / 3 + .3; x, y = .52 * math.cos(a), .52 * math.sin(a); v, f = lathe([(.05, 0), (.05, .62), (.03, .65), (.001, .64)], 14); obj('cndl', np.array(v) + (x, y, 1.76), f, mat('cn%d' % (i % 3), lambda: Mat('cn', ((.10, .42, .50), (.75, .50, .06), (.60, .06, .16))[i % 3], rough=.4, sss=.2).m), parent=par); beam(par, (x, y, 2.38), (x + .01, y, 2.48), .018, m=mat('blk', lambda: Mat('blk', (.01, .01, .01), rough=.6).m), n=4)
        if lit > .05:
            k = flick(t + i * 2.3) * lit; v, f = lathe([(.002, 0), (.040, .06), (.045, .12), (.025, .22), (.002, .33 * k)], 12); o = obj('flame', np.array(v, float) * (1, 1, k) + (x, y, 2.43), f, mat('flame', lambda: labm2((1, .58, .16), 9)), parent=par); o.visible_shadow = False
    if lit > .05: light('POINT', (0, -.1, 2.8), e=42 * lit * flick(t), col=(1, .62, .28), size=.2).parent = par
def labm2(c, e): m = Mat('lab2', (0, 0, 0)); m.b.inputs['Emission Color'].default_value = (*c, 1); m.b.inputs['Emission Strength'].default_value = e; return m.m
def counter(par, n):
    """A wooden day counter with three wheels that really turn"""
    W_ = mat('ctw', lambda: wood_mat('ctw', (.24, .125, .055), .45, (.8, 8, 8))); v, f = block((2.75, 1.56, .22), 4, 16, .05, .02); obj('base', v + (0, 0, .11), f, W_, parent=par); v, f = block((2.75, 1.56, .30), 5, 16, .07, .02); obj('top', v + (0, 0, 1.72), f, W_, parent=par); [obj('sd', v_ + (x, 0, .9), f_, W_, parent=par) for x in (-1.26, 1.26) for v_, f_ in [block((.22, 1.56, 1.5), 6, 12, .05, .02)]]; o = text(par, 'DAYS TO GO', (0, -.80, 1.73), .23, (.78, .62, .34)); I = mat('ivory', lambda: Mat('ivory', (.66, .60, .47), rough=.4).m)
    for z_, h_ in ((.38, .36), (1.44, .32)): v, f = block((2.4, .10, h_), 8, 14, .03, .01); obj('fascia', v + (0, -.71, z_), f, W_, parent=par)   # boards that leave only the row to be read
    for i, dv in enumerate((100, 10, 1)):
        q = n / dv; b = math.floor(q); fr = q - b; fr = max(0, (fr - (1 - 1 / (10 if dv > 1 else 1.0))) * (10 if dv > 1 else 1)) if dv > 1 else fr; w = empty(par, ((i - 1) * .77, .06, .92), (-(b + fr) * 36, 0, 0)); v, f = lathe([(.001, -.35), (.66, -.35), (.70, -.33), (.70, .33), (.66, .35), (.001, .35)], 60); obj('wheel', np.array(v, float)[:, [2, 0, 1]], f, I, parent=w)
        for k in range(10): a = math.radians(36 * k); e = empty(w, (0, 0, 0), (36 * k, 0, 0)); text(e, str(k), (0, -.705, 0), .66, (.018, .014, .012))
class D:   # at the equator you would weigh about one percent less
    d = (9.18, 14.42)
    def set(s, r): studio(r, (.55, .66, .74), .5, 4.4); back(r, (.42, .74, .82), (.05, .26, .62), z0=-3, z1=18)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -2.4), (0, 0, 3 - 2 * u)); H = lambda x, y: .10 * np.sin(x * .8) + .06 * np.sin(y * 1.3 + x) - 1.0 * smooth(1.6, 3.6, y - .5 * np.sin(x * .5)); slab(e, H, lambda x, y, z: np.array((.66, .50, .29)) * (1 + .08 * np.sin(x * 9 + 4 * np.sin(y * 2)))[..., None], S, 2.0, stones=30); v, f = grid_(S, lambda x, y: -.42 + .035 * np.sin(x * 2.2 + t * 2) * np.cos(y * 1.6 - t) + .02 * np.sin(x * 5 - t * 3 + y * 2)); v[:, 1] = np.maximum(v[:, 1], .3); obj('sea', v, f, mat('water', lambda: waterm((.015, .24, .28), 1.4)), parent=e); fillw(e, H, lambda X, Y: 0 * X - .42, S, mat('water', lambda: 0))
        for x, y, sd, k in ((-3.2, .9, 1, 1.35), (3.5, .2, 3, 1.15), (4.2, 1.5, 6, .95)): palm(empty(e, (x, y, hz(H, x, y) - .05)), sd, k)
        lift = ss(2.95, 3.35, u) * (1 - ss(4.75, 5.1, u)); k = ss(1.0, 1.9, u); kg = lerp(70.0, 69.3, k); sx, sy = -.95, -2.5; g = sc_(e, (sx, sy, hz(H, sx, sy)), .40); scale_(g, kg); up = .02 * lift; m = sc_(e, (sx, sy, hz(H, sx, sy) + .40 * (.42 + 10.62) + up), .40, (-5 * lift, 6 * lift * math.sin(t * 3.4), 10)); a_ = lift; md = M(M(F('neutral', smile=.2), F('wry', smile=.8, open=.12), k), F('dread', open=.45, brow_out=.08, lid_up=1.0), a_)
        you(m, md, u, (.6, 2.4), arms=[(V3(DOWN[0][0], (-2.9, -.7, -2.7 + .35 * math.sin(t * 7)), a_), (-1, .4, -.5)), (V3(DOWN[1][0], (2.6, -1.1, -3.4 - .35 * math.sin(t * 7)), a_), (1, .4, -.5))], hands=[(REST if a_ < .5 else OPEN, turn(aim((.05, -.25, -1), (1, 0, 0)), aim((-1, -.2, .15), (0, 0, -1)), a_)), (REST if a_ < .5 else OPEN, turn(aim((-.05, -.25, -1), (-1, 0, 0)), aim((1, -.2, .15), (0, 0, -1)), a_))], rot=(lerp(8 * (1 - k) + 12 * k, -4, a_), 0, lerp(-22 * ss(.2, .6, u), 0, a_)), gaze=(lerp(-10, 0, a_), lerp(-14, -4, a_)))
        cam((0, lerp(-20.5, -18.0, ss(0, 1.6, u)), 3.6), (0, 0, lerp(-.15, .15, u / 5)), 50, 3, (-.2, -2.6, .5))
def grid_(S_, z, n=150): q = np.linspace(-S_ - .02, S_ + .02, n); X, Y = np.meshgrid(q, q, indexing='ij'); i = np.arange(n * n).reshape(n, n); return np.stack([X, Y, z(X, Y)], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def scale_(g, kg):
    """A doctor's scale with a lit display on a post"""
    I = mat('scw', lambda: Mat('scw', (.60, .62, .62), rough=.3).m); K = mat('sck', lambda: Mat('sck', (.018, .020, .024), rough=.5).m); v, f = block((3.3, 2.9, .42), 3, 20, .10, .01); obj('plate', v + (0, 0, .22), f, I, parent=g); v, f = block((2.8, 2.3, .06), 4, 12, .02, .005); obj('mat', v + (0, 0, .45), f, K, parent=g); beam(g, (2.25, .5, .2), (2.25, .5, 8.0), .24, m=I); beam(g, (1.4, .5, .2), (2.3, .5, .2), .24, m=I); b = empty(g, (3.1, .25, 8.9), (-4, 0, -6)); v, f = block((3.5, .45, 1.75), 5, 20, .14, .01); obj('case', v, f, I, parent=b); v, f = block((3.1, .06, 1.32), 5, 12, .03, 0); obj('scr', v + (0, -.23, 0), f, K, parent=b)
    c = bpy.data.curves.new('t', 'FONT'); c.font = bpy.data.fonts.load('/tmp/w/clay/fonts/InterDisplay-Black.otf' if 0 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts', 'Rozha.ttf'), check_existing=True); c.body = '%.1f kg' % kg; c.size = .98; c.align_x = 'CENTER'; c.align_y = 'CENTER'; o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.parent = b; o.location = (0, -.275, 0); o.rotation_euler = (math.radians(90), 0, 0); c.materials.append(mat('digit', lambda: labm2((.30, 1, .45), 2.2)))
class E:   # the sea drains away from the north and the south and piles up round the middle
    d = (14.64, 19.95)
    def set(s, r): space(r); sunlit(r, (-10, -14, 11), 4.6, .09)
    def act(s, r, u, t): k = 1 + ss(1.6, 5.0, u); e = empty(r, (0, 0, .1), (lerp(34, 6, ss(3.9, 5.3, u)), 0, 0)); e = empty(e, (0, 0, 0), (0, 0, 30 + 9 * u)); earth(e, 3.3, k); cam((0, -22, 1.5), (0, 0, .1), 50)
class F_:   # and piles up around the middle
    d = (19.95, 21.8)
    def set(s, r): space(r); sunlit(r, (-10, -14, 8), 4.8, .08)
    def act(s, r, u, t): e = empty(r, (0, 0, .1), (4, 0, 0)); e = empty(e, (0, 0, 0), (0, 0, -62 + 26 * u)); earth(e, 3.3, 2); cam((0, lerp(-19.6, -18.4, u / 1.9), .8), (0, 0, .1), 50)
def glassy(name, c, a): m = Mat(name, c, rough=.05); m.b.inputs['Alpha'].default_value = a; m.b.inputs['Emission Color'].default_value = (*c, 1); m.b.inputs['Emission Strength'].default_value = .25; return m.m
def tower(V, x, y, w, d, h, z0, c, R, step=.15):
    """One tall building: floors and window bands"""
    v, f = block((w, d, h), R.randint(99), 5, .02, .0); V.append((v + (x, y, z0 + h / 2), f, c, 0)); n = max(2, int(h / step))
    for i in range(n): v, f = block((w * 1.012, d * 1.012, step * .70), 1, 3, .004, 0); V.append((v + (x, y, z0 + (i + .62) * h / n), f, (.035, .085, .12), 1))
    for a in np.linspace(-.5, .5, max(3, int(w / .16))):
        for dx, dy, sx, sy in ((a * w, -d / 2, .035, .05), (a * w, d / 2, .035, .05), (-w / 2, a * d, .05, .035), (w / 2, a * d, .05, .035)): v, f = block((sx, sy, h), 1, 3, .004, 0); V.append((v + (x + dx, y + dy, z0 + h / 2), f, tuple(np.array(c) * .85), 0))
    v, f = block((w * .45, d * .4, .16), 2, 3, .01, 0); V.append((v + (x + .1 * w, y, z0 + h + .07), f, tuple(np.array(c) * .7), 0))
def city(par, key, fn):
    def go():
        V = []; fn(V, np.random.RandomState(5)); out = []
        for g in (0, 1):
            k = 0; A, B_, C = [], [], []
            for v, f, c, m in V:
                if m == g: A.append(v); B_.append(f + k); C.append(np.tile(c, (len(v), 1))); k += len(v)
            out.append((np.concatenate(A), np.concatenate(B_), np.concatenate(C)))
        return out
    a, b = geo(('city', key), go); obj('bld', *a[:2], mat('bldm', lambda: (lambda m: (m.bump(m.noise(6, 4), .2, .01), m.m)[1])(Mat('bldm', rough=.7, attr=True))), a[2], parent=par); obj('win', *b[:2], mat('winm', lambda: (lambda m: (setattr(m.b.inputs['Coat Weight'], 'default_value', 1), m.m)[1])(Mat('winm', rough=.12, attr=True))), b[2], parent=par)
FLAT = lambda x, y: .05 * np.sin(x * 1.1) + .04 * np.sin(y * 1.4 + 1)
def singapore(V, R):   # three towers under one long roof, and the business district behind
    for i in range(3): tower(V, -3.0 + 1.25 * i, -1.2, .62, .85, 2.75, 0, (.60, .57, .50), R)
    q = np.linspace(-1, 1, 34); P_ = np.stack([-1.75 + 2.35 * q, -1.2 - .10 * (1 - q ** 2), 2.93 + 0 * q], 1); v, f = tubes(P_[None], (.42 * (1 - np.abs(q) ** 4) + .03)[None], 14); V.append(((v - (0, -1.2, 2.93)) * (1, 1, .34) + (0, -1.2, 2.93), f, (.66, .63, .56), 0))
    for x, y, w, h, c in ((1.4, .6, .85, 3.5, (.42, .46, .50)), (2.6, 1.3, .8, 4.1, (.58, .54, .47)), (3.7, .3, .9, 3.0, (.36, .30, .25)), (.4, 1.9, .8, 3.7, (.50, .52, .53)), (3.6, 2.4, .9, 3.6, (.45, .47, .50)), (1.8, 3.0, .8, 4.4, (.62, .60, .55)), (2.2, -.9, .7, 2.1, (.55, .42, .30)), (-.6, 3.2, .8, 2.9, (.40, .43, .46)), (-2.2, 2.6, .9, 2.4, (.58, .52, .44)), (-3.7, 1.9, .8, 1.8, (.45, .40, .36))): tower(V, x, y, w, w, h, 0, c, R)
def nairobi(V, R):   # the round tower of the conference centre with its cone, and the city round it
    def rnd(prof, c, m, x=-1.2, y=-.9): v, f = lathe(prof, 48); V.append((np.array(v, float) + (x, y, 0), f if f.shape[1] == 4 else f, c, m))
    rnd([(.001, 0), (.62, 0), (.62, 3.2), (.80, 3.35), (.80, 3.62), (.66, 3.75), (.30, 3.80), (.28, 4.0), (.001, 4.0)], (.46, .24, .13), 0); [rnd([(.60, .3 + i * .19), (.645, .3 + i * .19), (.645, .40 + i * .19), (.60, .40 + i * .19)], (.05, .07, .08), 1) for i in range(15)]; rnd([(.001, 0), (.80, 0), (.80, .25), (.95, .35), (.55, .85), (.18, 1.35), (.001, 1.5)], (.50, .27, .15), 0, -2.9, -1.6)
    for x, y, w, h, c in ((.7, .6, .85, 2.7, (.58, .56, .52)), (2.0, 1.4, .9, 3.4, (.40, .46, .50)), (3.3, .4, .9, 2.3, (.62, .55, .42)), (3.6, 2.4, .9, 2.9, (.48, .50, .52)), (.9, 2.9, .8, 3.1, (.55, .42, .32)), (1.9, -.8, .8, 1.6, (.60, .58, .53)), (-3.2, 1.4, .9, 1.9, (.50, .47, .42)), (-1.2, 2.6, .9, 2.4, (.44, .47, .50)), (-3.6, 3.3, .8, 1.5, (.55, .50, .43))): tower(V, x, y, w, w, h, 0, c, R)
def fish(par, ph, c=(.62, .30, .05)):
    def go():
        f = P.Field([-.25, -.75, -.35], [.25, .95, .35], .03); f.add(f.ell((0, 0, 0), (.13, .48, .23)), .02, c); f.add(np.maximum(np.maximum(np.abs(f.x) - .025, np.abs(f.z) - .05 - .45 * np.clip(f.y - .42, 0, .4)), np.abs(f.y - .60) - .22).astype(np.float32), .05); f.add(np.maximum(np.abs(f.x) - .02, np.hypot(f.y - .05, f.z - .15) - .22).astype(np.float32), .03); f.tint(np.abs(f.y + .12) - .05, (.75, .72, .65), .03); f.tint(np.hypot(f.y + .33, f.z - .05) - .035, (.01, .01, .01), .01); return f.mesh()
    v, f, c_ = geo(('fish', c), go); v = v.copy(); v[:, 0] += .16 * np.sin(ph + v[:, 1] * 3.4) * np.clip(v[:, 1] + .5, 0, 2) ** 1.4; return obj('fish', v, f, mat('fishm', lambda: Mat('fishm', rough=.35, attr=True).m), c_, parent=par)
def shoal(par, t, seed, n, z0, z1, y0=-4.6, y1=4, sp=1.1, c=(.62, .30, .05), k=.5):
    R = np.random.RandomState(seed)
    for i in range(n): dr = 1 if R.rand() > .4 else -1; x = (R.uniform(-5, 5) + dr * sp * R.uniform(.7, 1.3) * t + 5) % 10 - 5; e = sc_(par, (x, R.uniform(y0, y1), R.uniform(z0, z1) + .12 * math.sin(t + i)), k * R.uniform(.7, 1.2), (0, 0, 90 * dr)); fish(e, t * 11 + i, c)
def seabox(par, H, lv, t, a=.30, c=(.010, .17, .30)):
    """Water that stands over a slab like a block of glass"""
    G = mat('seag', lambda: glassy('seag', c, a)); v, f = grid_(S, lambda x, y: lv + .05 * np.sin(x * 2.2 + t * 2.4) * np.cos(y * 1.6 - t) + .025 * np.sin(x * 5 - t * 3 + y * 2)); obj('top', v, f, mat('seat', lambda: glassy('seat', (.03, .32, .40), .62)), parent=par)
    for V in ([(-S, -S), (S, -S)], [(S, -S), (S, S)], [(-S, S), (-S, -S)]):
        q = np.linspace(0, 1, 90)[:, None]; b = np.array(V[0]) * (1 - q) + np.array(V[1]) * q; z = lv + .05 * np.sin(b[:, 0] * 2.2 + t * 2.4) * np.cos(b[:, 1] * 1.6 - t) + .025 * np.sin(b[:, 0] * 5 - t * 3 + b[:, 1] * 2); lo = np.minimum(H(b[:, 0], b[:, 1]), z) - .01; w = np.concatenate([np.c_[b, z], np.c_[b, lo]]); i = np.arange(89); obj('sidew', w, np.stack([i, i + 1, i + 91, i + 90], 1), G, parent=par)
class G_:   # Singapore
    d = (21.8, 22.75)
    def set(s, r): studio(r, (.50, .62, .76), .5, 4.6); back(r, (.50, .74, .84), (.06, .26, .60), z0=-4, z1=16)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -2.2), (0, 0, 14 - 4 * u)); slab(e, FLAT, lambda x, y, z: np.array((.30, .30, .29)) + 0 * x[..., None], S, 1.8, stones=30); city(e, 's', singapore); [palm(empty(e, (x, y, .02)), i, .42) for i, (x, y) in enumerate(((-4.3, -3.4), (-3.1, -3.7), (-1.6, -3.5), (-.2, -3.8), (1.3, -3.4), (2.9, -3.7), (4.2, -3.2)))]; lv = lerp(.5, 3.4, (u / .95) ** 1.1); seabox(e, FLAT, lv, t * 1.6); cam((0, -20.5, 5.6), (0, 0, .35), 50)
class H_:   # Nairobi, under kilometres of water
    d = (22.75, 25.08)
    def set(s, r): studio(r, (.10, .34, .50), .8, 2.6, (-5, -9, 22), (.62, .92, 1)); back(r, (.010, .075, .15), (.05, .40, .52), z0=-6, z1=26)
    def act(s, r, u, t):
        e = empty(r, (0, 0, -2.6), (0, 0, -12 + 4 * u)); slab(e, FLAT, lambda x, y, z: np.array((.34, .20, .11)) + 0 * x[..., None], S, 1.8, stones=30); city(e, 'n', nairobi); [acacia(empty(e, (x, y, .02)), i % 3 + 1, .42) for i, (x, y) in enumerate(((-4.2, -3.5), (-.4, -3.7), (1.2, -3.2), (3.3, -3.6), (4.3, -1.6)))]; k = ss(.45, 2.3, u); shoal(e, t, 3, 16, 1.6, 6.5, -4.8, -2.4); shoal(e, t, 7, 22, 8, 17, -3.5, 3, .9, (.12, .30, .42), .6)
        v, f = grid_(26, lambda x, y: 18.4 + .22 * np.sin(x * .9 + t * 2) * np.cos(y * .7 - t) + .08 * np.sin(x * 2.3 - t * 3 + y), 200); obj('surf', v, f, mat('surf', lambda: glassy('surf', (.10, .62, .72), .75)), parent=r)
        for i, z in enumerate((6.4, 14.2)): W_ = mat('wht', lambda: labm((.75, .80, .82))); [beam(r, (2.55, -3.6, z), (3.5, -3.6, z), .07, m=W_, n=4)]; text2(r, '%d km' % (i + 1), (1.55, -3.6, z), .92)
        cam((0, -24, lerp(3.2, 13.5, k)), (0, 0, lerp(.6, 12.6, k)), 50)
def text2(par, s, loc, size, c=(.85, .90, .92)): c_ = bpy.data.curves.new('t', 'FONT'); c_.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts', 'Rozha.ttf'), check_existing=True); c_.body = s; c_.size = size; c_.align_x = 'CENTER'; c_.align_y = 'CENTER'; c_.extrude = .02; o = bpy.data.objects.new('t', c_); bpy.context.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = (math.radians(90), 0, 0); c_.materials.append(mat('t2%s' % (c,), lambda: labm(c))); return o
def elizabeth(par):
    """The clock tower at Westminster, small and far away"""
    C = (.52, .40, .22); V = []; add = lambda sz, at, c=C, g=.03: V.append((*[x for x in [block(sz, 3, 6, g, .0)]][0], at, c))
    add((1.0, 1.0, 5.2), (0, 0, 2.6)); [add((.09, 1.06, 5.0), (x, 0, 2.6), (.44, .33, .18)) for x in (-.46, -.2, .2, .46)]; [add((1.10, 1.10, .10), (0, 0, z), (.44, .33, .18)) for z in (1.2, 2.4, 3.6, 4.8)]; add((1.22, 1.22, 1.25), (0, 0, 5.8)); add((1.30, 1.30, .12), (0, 0, 6.48), (.60, .46, .22)); add((.80, .80, .55), (0, 0, 7.35), (.50, .38, .20))
    for v, f, at, c in V: obj('ev', v + at, f, mat('evm%s' % (c,), lambda: Mat('evm', c, rough=.85).m), parent=par)
    for z0, z1, a, b in ((6.5, 7.15, .62, .40), (7.6, 9.1, .46, .02)): v = np.array([(-a, -a, z0), (a, -a, z0), (a, a, z0), (-a, a, z0), (-b, -b, z1), (b, -b, z1), (b, b, z1), (-b, b, z1)], float); obj('roof', v, np.array([(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]), mat('evr', lambda: Mat('evr', (.075, .095, .10), rough=.6).m), smooth=False, parent=par)
    v, f = lathe([(.001, .02), (.44, .02), (.47, .0), (.47, -.03)], 40); q = np.array(v, float)[:, [0, 2, 1]] * (1, -1, 1); obj('dial', q + (0, -.63, 5.85), f, mat('dial', lambda: labm2((.80, .78, .68), .8)), parent=par); [beam(par, (0, -.67, 5.85), (.0 + x, -.67, 5.85 + z), w, m=mat('blk', lambda: Mat('blk', (.01, .01, .01), rough=.6).m), n=4) for x, z, w in ((.10, .20, .05), (-.26, .22, .035))]
def wreck(par):
    def go():
        q = np.linspace(-1, 1, 46); a = np.linspace(-1, 1, 21); Q, A_ = np.meshgrid(q, a, indexing='ij'); w = 1.05 * (1 - np.abs(Q) ** 3.2) ** .7 + .02; y = w * np.sign(A_) * np.abs(A_) ** .75; z = 1.75 * np.abs(A_) ** 2.4 + .32 * np.abs(Q) ** 3; V = np.stack([Q * 3.7 * (1 + .10 * np.abs(A_)), y, z], 2); i = np.arange(Q.size).reshape(Q.shape); F_ = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); p = V.reshape(-1, 3); n = noise3(p, 1.6, 2) + .6 * noise3(p, 4, 3); t = np.clip(n * .9 + .4, 0, 1)[:, None]; c = np.array((.20, .055, .022)) * t + np.array((.055, .075, .085)) * (1 - t); c = np.where((p[:, 2] < .75)[:, None], c * .5 + np.array((.23, .05, .03)) * .5, c); return p, F_, c
    v, f, c = geo('hull', go); m = mat('rust', lambda: (lambda m: (m.mul(m.ramp(m.noise(5, 5, .75), [(.35, (.55, .48, .44)), (.62, (1.15, 1.1, 1.05))])), m.bump(m.noise(9, 5, .75), .5, .03), m.m)[2])(Mat('rust', rough=.85, attr=True))); o = obj('hull', v, f, m, c, parent=par); o.modifiers.new('s', 'SOLIDIFY').thickness = .07
    for sz, at, c in (((6.6, 1.75, .08), (0, 0, 1.55), (.12, .075, .045)), ((1.5, 1.3, 1.0), (1.55, 0, 2.05), (.46, .43, .36)), ((1.1, 1.1, .7), (1.60, 0, 2.85), (.42, .39, .33)), ((1.3, .9, .3), (-1.3, 0, 1.75), (.17, .09, .05))): v, f = block(sz, 4, 14, .05, .02); obj('sup', v + at, f, m, np.tile(c, (len(v), 1)) * (1 + .35 * noise3(v, 2.5, 4))[:, None], parent=par)
    v, f = lathe([(.26, 0), (.27, .9), (.30, .92), (.24, .92), (.22, .1)], 24); obj('fun', np.array(v, float) + (1.75, 0, 3.15), f, m, np.tile((.30, .06, .035), (len(v), 1)), parent=par); beam(par, (-2.0, 0, 1.5), (-2.1, 0, 4.3), .10, m=m, n=6); beam(par, (-2.05, 0, 3.2), (-.7, 0, 2.6), .06, m=m, n=5)
SEAB = lambda x, y: .30 * np.sin(x * .5 + 1) * np.cos(y * .35) + .05 * np.sin(x * 5.5 + 2.2 * np.sin(y * .8) + y * 1.2) + .20 * np.exp(-((x - 2) ** 2 + (y - 3) ** 2) / 6)
class I_:   # from London you could walk most of the way to New York
    d = (25.08, 28.4)
    def set(s, r): studio(r, (.62, .58, .54), .5, 4.4, (-13, -8, 11), (1, .84, .62)); back(r, (.86, .66, .42), (.16, .38, .62), z0=-3, z1=17)
    def act(s, r, u, t):
        S_ = 9.0; e = empty(r, (0, 0, -2.2), (0, 0, 0)); H = SEAB; slab(e, H, lambda x, y, z: (np.array((.56, .43, .26)) * (1 + .13 * np.sin(x * 5.5 + 2.2 * np.sin(y * .8) + y * 1.2))[..., None] * (1 - .25 * smooth(.0, .5, n2(x, y, .5, 3)))[..., None]), S_, 2.0, n=320, stones=60)
        el = sc_(e, (3.55, 7.4, hz(H, 3.55, 7.4) - .2), .74); elizabeth(el); w = sc_(e, (-2.7, 3.6, hz(H, -2.7, 3.6) - .28), .92, (15, 4, 24)); wreck(w)
        R = np.random.RandomState(4)
        for i in range(20):   # stranded starfish and shells
            x, y = R.uniform(-4.5, 4.5), R.uniform(-5.5, 1.5); a = np.arange(5) * 2 * np.pi / 5 + i; q = np.linspace(0, 1, 6)[None, :, None]; dr = np.stack([np.cos(a), np.sin(a), 0 * a], 1)[:, None]; P_ = dr * q * .22 + (0, 0, .03); v, f = tubes(P_, np.tile(.052 * (1 - .75 * q[0, :, 0]) + .004, (5, 1)), 8)
            if abs(y + 2.6) > .5: obj('star5', v + (x, y, hz(H, x, y)), f, mat('stf%d' % (i % 2), lambda: (lambda m: (m.bump(m.noise(26, 3), .6, .02), m.m)[1])(Mat('stf', ((.62, .19, .05), (.50, .10, .11))[i % 2], rough=.8))), parent=e)
        sg = empty(e, (2.25, -2.1, hz(H, 2.25, -2.1) - .05), (0, 0, 0)); W_ = mat('sgw', lambda: wood_mat('sgw', (.22, .13, .065), .7, (6, 6, 1))); beam(sg, (0, 0, 0), (.04, 0, 3.0), .17, m=W_)
        for z, l, s_, x0 in ((2.62, 'NEW YORK', -1, -.62), (2.02, 'LONDON', 1, .10)):
            L_ = 1.72 if s_ < 0 else 1.28; V = np.array([(-L_ / 2, 0, -.24), (L_ / 2, 0, -.24), (L_ / 2 + .27, 0, 0), (L_ / 2, 0, .24), (-L_ / 2, 0, .24)], float) * (s_, 1, 1); fr = V + (0, -.05, 0); bk = V + (0, .05, 0); A_ = np.concatenate([fr, bk]); o = empty(sg, (x0, -.13, z), (0, 2 * s_, 0)); F_ = [(0, 1, 3, 4), (1, 2, 3, 3), (5, 6, 8, 9), (6, 7, 8, 8)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)]; tri = np.array([q for a in F_ for q in ((a[0], a[1], a[2]), (a[0], a[2], a[3])) if len(set(q)) == 3]); obj('board', A_, tri, mat('board', lambda: wood_mat('board', (.42, .27, .13), .7, (1, 9, 9))), smooth=False, parent=o); text(o, l, (0, -.062, -.01), .33 if s_ < 0 else .31, (.03, .02, .012))
        ph = u * 5.6; x = lerp(1.35, -1.75, u / 3.35); y = -2.9; st = lambda o_: (.95 * math.sin(ph + o_), max(0, math.cos(ph + o_)) * .75); (f0, l0), (f1, l1) = st(0), st(math.pi); z = hz(H, x, y); m = sc_(e, (x, y, z + .245 * (10.45 - .12 * abs(math.sin(ph)))), .245, (5, 0, -72)); you(m, F('neutral', smile=.6, cheeks=.5, lid_up=.55), u, (.9, 2.4), arms=[((-1.5, -.45 + 1.0 * math.sin(ph + math.pi), -5.2), (-.5, .8, -.3)), ((1.35, -1.5, -3.35), (.6, .8, -.3))], hands=[(REST, aim((.0, -.35, -1), (1, 0, 0))), (GRIP, aim((-.75, -.55, .1), (0, .4, -1)))], legs=[((-.55, -1.55 * f0, -10.2 + l0), (0, -1, .1)), ((.55, -1.55 * f1, -10.2 + l1), (0, -1, .1))], rot=(-3, 0, 14 * ss(.4, .9, u) * (1 - ss(2.0, 2.5, u))), gaze=(0, 0)); pack(m); beam(m, (1.10, -1.75, -1.4), (1.35, -1.75 - .8 * math.sin(ph), -10.3 + .3 * max(0, math.cos(ph))), .13, m=W_)
        cam((lerp(.5, -.2, u / 3.3), lerp(-19.5, -18.2, u / 3.3), 3.4), (0, 0, .35), 50, 3.4, (0, -2.6, 0))
def pack(m):
    def go():
        f = P.Field([-1.3, .6, -5.2], [1.3, 2.9, -1.0], .05); f.add(box(f, (0, 1.55, -3.1), (.95, .55, 1.45), .35), .1, (.30, .055, .035)); f.add(box(f, (0, 2.15, -3.6), (.65, .30, .65), .25), .08, (.24, .042, .028)); f.add(f.cap((-1.0, 1.5, -1.45), (1.0, 1.5, -1.45), .34), .06, (.10, .15, .20)); f.d = (f.d + .02 * np.sin(f.x * 6 + 2 * np.sin(f.z * 2)) + .015 * np.sin(f.z * 9)).astype(np.float32); return f.mesh()
    v, f, c = geo('pack', go); obj('pack', v, f, mat('packm', lambda: (lambda m: (m.bump(m.noise(60, 2), .4, .01), m.m)[1])(Mat('packm', rough=.85, attr=True))), c, parent=m)
    for s_ in (-1, 1): pts = np.array([(s_ * .62, 1.05, -1.75), (s_ * .72, .30, -1.38), (s_ * .78, -.50, -1.95), (s_ * .88, -.62, -2.7), (s_ * 1.18, .10, -3.6), (s_ * 1.0, 1.0, -3.9)]); q = np.linspace(0, 5, 40); P_ = np.stack([np.interp(q, range(6), pts[:, k]) for k in range(3)], 1); P_ = np.stack([np.convolve(np.pad(P_[:, k], 3, 'edge'), np.ones(7) / 7, 'valid') for k in range(3)], 1); a, b = tubes(P_[None], np.full((1, 40), .11), 8); obj('strap', a, b, mat('strapm', lambda: Mat('strapm', (.07, .035, .022), rough=.8).m), parent=m)
def tvset(par, u, t, off):
    """An old television on legs; the picture turns to snow at off"""
    W_ = mat('tvw', lambda: wood_mat('tvw', (.23, .115, .048), .4, (.8, 8, 8))); K = mat('tvk', lambda: Mat('tvk', (.030, .028, .026), rough=.35).m)
    v, f = block((5.0, 2.2, 3.7), 4, 24, .22, .01); obj('box', v + (0, .1, 1.85), f, W_, parent=par); v, f = block((3.62, .3, 2.95), 5, 20, .22, .0); obj('bez', v + (-.50, -1.0, 1.88), f, K, parent=par); v, f = block((.84, .16, 2.9), 5, 14, .08, .0); obj('pan', v + (1.86, -1.02, 1.88), f, mat('tvp', lambda: Mat('tvp', (.50, .44, .33), rough=.45).m), parent=par)
    for i, z in enumerate((2.85, 2.15)): v, f = lathe([(.001, .24), (.17, .24), (.22, .18), (.25, 0)], 24); e = empty(par, (1.86, -1.10, z), (90, 0, 0)); obj('knob', v, f, K, parent=e); beam(e, (0, 0, .25), (.10 * math.sin(i + 1), .14, .25), .03, m=mat('ivory', lambda: Mat('ivory', (.66, .60, .47), rough=.4).m), n=4)
    for i in range(7): beam(par, (1.58, -1.115, 1.55 - i * .14), (2.14, -1.115, 1.55 - i * .14), .045, m=K, n=4)
    [beam(par, (x, y, 0), (x * 1.12, y * 1.2, -1.5), .17, m=W_) for x in (-2.0, 2.0) for y in (-.7, .8)]
    for a in (-1, 1): beam(par, (0, .2, 3.68), (a * 1.25, .3, 5.5), .035, m=mat('chr', lambda: Mat('chr', (.6, .6, .62), rough=.2, metal=1).m), n=5)
    v, f = ico(.22, 3); obj('abase', v * (1, 1, .5) + (0, .2, 3.72), f, K, parent=par); n, k = 168, 126; X, Z = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k)); sq = np.maximum(np.abs(X), np.abs(Z)); b = 1.62 - .10 * Z ** 2; h = 1.24 - .08 * X ** 2; V = np.stack([X * b - .50, -1.16 - .16 * (1 - (X ** 2 + Z ** 2) / 2), Z * h + 1.88], 2).reshape(-1, 3); i = np.arange(n * k).reshape(k, n); F_ = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    R = np.random.RandomState(int(t * 24) % 9973); sn = R.rand(k, n)[..., None] ** 1.5 * np.array((.75, .80, .90)); sn = sn * (.55 + .45 * np.sin(Z * 5 + t * 9))[..., None]
    gx, gy = X * 1.33, Z; sky_ = np.array((.16, .42, .78)) * (1 - .3 * Z[..., None]); hl = Z < -.25 + .12 * np.sin(gx * 2.4 + 1); pc = np.where(hl[..., None], np.array((.10, .38, .07)), sky_); sr = np.hypot(gx - .75, gy - .52) < .2; pc = np.where(sr[..., None], (1.0, .78, .18), pc); bx, by = -.95 + (u * .55) % 2.2, .12 + .10 * math.sin(u * 9); wg = .22 * math.sin(u * 22)
    bird = (np.hypot((gx - bx) / 1.9, gy - by) < .075) | (np.abs(gy - by - .05 - wg * np.abs(gx - bx) * 3.2) < .035) & (np.abs(gx - bx) < .30); pc = np.where(bird[..., None], (.90, .90, .88), pc); g = float(ss(off - .02, off + .02, u)); roll = .5 * math.exp(-((u - off) / .10) ** 2); c = pc * (1 - g) + sn * g; c = np.roll(c, int(roll * k), 0) * (.86 + .14 * np.sin(Z * 190))[..., None]
    def scr(): m = Mat('scr', (0, 0, 0), rough=.12); a = m.n.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; m.l.new(a.outputs[0], m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 1.25; m.b.inputs['Coat Weight'].default_value = 1; return m.m
    obj('screen', V, F_, mat('scr', scr), c.reshape(-1, 3), parent=par); return g
class J_:   # satellite television? Gone
    d = (28.4, 30.3)
    def set(s, r): studio(r, (.35, .30, .36), .40, 1.5, (-9, -12, 15), (1, .78, .55)); w = painted_(r)
    def act(s, r, u, t):
        g = tvset(empty(r, (0, 0, 0), (0, 0, -5 + 2 * u)), u, t, 1.28); light('AREA', (-.4, -2.0, 1.9), (0, -9, -2), 90 + 60 * g * (.8 + .4 * math.sin(t * 40)), (.70, .85, 1), 2.4).parent = r; cat(sc_(r, (-1.95, -4.0, -1.5), .90, (0, 0, 150)), look_=(lerp(6, -10, g), 4), ears=.0 if g < .5 else .7, tail=math.sin(t * 2)); cam((lerp(.8, .3, u / 2), lerp(-18.8, -16.8, u / 2), 3.4), (-.05, 0, 1.75), 50, 3.0, (0, -1.4, 1.9))
def painted_(r):
    x = np.linspace(-13, 13, 260); z = np.linspace(-1.5, 15, 90); X, Z = np.meshgrid(x, z); st = np.sin(X * 3.6) > .15; c = np.where(st[..., None], np.array((.17, .30, .29)), np.array((.22, .36, .345))); i = np.arange(X.size).reshape(X.shape); obj('wall', np.stack([X, 0 * X + 4.2, Z], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4), mat('stucco', stucco), c.reshape(-1, 3), parent=r)
    for q in range(16): v, f = block((26, 1.02, .2), q, 12, .03, .01); obj('fl', v + (0, 3.7 - q * 1.05, -1.6), f, mat('fl%d' % (q % 3), lambda: wood_mat('fl%d' % (q % 3), ((.21, .115, .055), (.18, .095, .045), (.24, .13, .065))[q % 3], .45, (.7, 9, 9))), parent=r)
    v, f = block((26, .25, .8), 3, 12, .05, .01); obj('sk', v + (0, 4.05, -1.1), f, mat('skw', lambda: Mat('skw', (.58, .55, .48), rough=.5).m), parent=r); v, f = lathe([(.001, .06), (4.3, .06), (4.4, .03), (4.3, .0)], 80); obj('rug', np.array(v, float) * (1.15, .72, 1) + (0, -3.0, -1.5), f, mat('rug', lambda: cloth_mat('rug', (.46, .13, .08), 30, .3)), parent=r)
class K_:   # the satellite keeps pace with the ground; then the ground runs ahead
    d = (30.3, 34.5)
    def set(s, r): space(r); sunlit(r, (-11, -14, 13), 4.8, .10)
    def act(s, r, u, t):
        k = ss(2.35, 2.75, u); w1 = 15.0; sat = -58 + w1 * u; gr = sat + w1 * 2.6 * max(0, u - 2.45) * k; p = empty(r, (0, 0, -1.0), (33, 0, 0)); R_ = 2.35; g = empty(p, (0, 0, 0), (0, 0, gr + 14)); earth(g, R_); clouds(g, R_, .0); H0 = 14; pt = ongl(g, -14, 9, R_ * 1.02); D_ = mat('satd', lambda: Mat('satd', (.10, .10, .11), rough=.45, metal=.6).m)
        orb = empty(p, (0, 0, 0), (0, 0, sat)); a = np.linspace(0, 2 * np.pi, 200); RO = 4.35; q = np.stack([RO * np.sin(a), -RO * np.cos(a), 0 * a], 1); n = 48; V, F_, kk = [], [], 0
        for i in range(n): b = np.linspace(i / n, (i + .5) / n, 5) * 2 * np.pi; v, f = tubes(np.stack([RO * np.sin(b), -RO * np.cos(b), 0 * b], 1)[None], np.full((1, 5), .014), 6); V.append(v); F_.append(f + kk); kk += len(v)
        obj('orbit', np.concatenate(V), np.concatenate(F_), mat('orb', lambda: labm2((.60, .72, 1), .9)), parent=p); se = empty(orb, (0, -RO, 0), (-90, 0, 0)); satellite(sc_(se, (0, 0, 0), .42, (0, 0, 0)))
        ds = sc_(pt, (0, 0, 0), .52, (0, 0, 0)); v, f = lathe([(.001, 0), (.30, .03), (.55, .14), (.72, .30), (.70, .32), (.52, .18), (.001, .05)], 40); obj('dish', np.array(v, float) + (0, 0, .42), f, mat('dshw', lambda: Mat('dshw', (.80, .80, .78), rough=.35).m), parent=ds); beam(ds, (0, 0, -.2), (0, 0, .45), .12, m=D_, n=6); beam(ds, (0, 0, .44), (0, 0, .92), .04, m=D_, n=4); v, f = ico(.07, 2); obj('lnb', v + (0, 0, .94), f, D_, parent=ds); bpy.context.view_layer.update()
        A_ = np.array(p.matrix_world.inverted() @ (ds.matrix_world @ Vector((0, 0, .95)))); B_ = np.array(p.matrix_world.inverted() @ (se.matrix_world @ Vector((0, 0, -.40)))); ok = u < 2.62
        if ok:
            fl = 1 if u < 2.45 else float(int(u * 40) % 2)
            for i in range(9):
                f0 = ((i / 9 + u * .55) % 1); c_ = A_ + (B_ - A_) * (1 - f0)
                if fl: v, f = ico(.062, 2); obj('sig', v + c_, f, mat('sig', lambda: labm2((.25, 1, .45), 3.2)), parent=p)
        cam((0, lerp(-23.5, -21.5, u / 4.2), 1.0), (0, 0, .1), 50)
def ring(par, a0, a1, r0, r1, h, m, n=60):
    a = np.linspace(a0, a1, n); P_ = [(r0, -h / 2), (r1 - .03, -h / 2), (r1, -h / 2 + .03), (r1, h / 2 - .03), (r1 - .03, h / 2), (r0, h / 2)]; V = np.stack([np.stack([r_ * np.sin(a), 0 * a + z, r_ * np.cos(a)], 1) for r_, z in P_], 1).reshape(-1, 3); k = len(P_); F_ = np.array([(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k)]); cap_ = np.array([(0, 1, 4, 5), (1, 2, 3, 4)]); return obj('ring', V, np.concatenate([F_, cap_, cap_[:, ::-1] + (n - 1) * k]), m, smooth=False, parent=par)
class L_:   # our days used to be short: six of the twenty-four hours fall out of the clock
    d = (34.5, 37.8)
    def set(s, r): studio(r, (.55, .50, .56), .45, 4.0, (-8, -14, 12)); back(r, (.24, .13, .28), (.045, .040, .16), z0=-7, z1=9)
    def act(s, r, u, t):
        k = max(0, u - 2.42); g = empty(r, (0, 0, .9), (0, 0, -12 + 5 * u)); B_ = mat('brass', brass); I = mat('ivf', lambda: (lambda m: (m.bump(m.noise(4, 4), .15, .02), m.m)[1])(Mat('ivf', (.70, .63, .49), rough=.45))); W6 = mat('six', lambda: Mat('six', (.66, .20, .06), rough=.45).m)
        dr = -.5 * 13 * k * k; fw = empty(g, (1.3 * k * 1.6 * 0 - 1.1 * k, -1.5 * min(k * 2.2, 1), dr + 1.4 * k), (0, -55 * k, 0)); T_ = math.tau; hot = ss(1.7, 2.1, u)
        ring(g, 0, T_ * .75, .001, 3.0, .35, I, 150); ring(g, 0, T_ * .75, 3.0, 3.28, .62, B_, 150); ring(fw, T_ * .75, T_, .001, 3.0, .35, W6 if hot > .5 else I, 50); ring(fw, T_ * .75, T_, 3.0, 3.28, .62, B_, 50)
        for h in range(24):
            a = T_ * (h / 24); pr = fw if h >= 18 else g; d_ = np.array((math.sin(a), 0, math.cos(a))); beam(pr, tuple(d_ * 2.72 + (0, -.20, 0)), tuple(d_ * (2.92 if h % 6 else 2.96) + (0, -.20, 0)), .07 if h % 6 else .13, m=mat('blk', lambda: Mat('blk', (.01, .01, .01), rough=.6).m), n=4); an = a + T_ / 48 * 0; text2(pr, str(h if h else 24), tuple(np.array((math.sin(an), 0, math.cos(an))) * 2.25 + (0, -.21, 0)), .60, (.022, .017, .014)) if h % 2 == 0 and h != 0 and h != 18 or h in (0, 18) and u < 2.42 or h == 18 and 0 else None
        ha = T_ * (.10 + .20 * u); [beam(g, tuple(np.array((math.sin(a), 0, math.cos(a))) * -.35 + (0, y, 0)), tuple(np.array((math.sin(a), 0, math.cos(a))) * l + (0, y, 0)), w, .06, m=mat('hnd', lambda: Mat('hnd', (.030, .035, .05), rough=.35).m), n=8) for a, l, w, y in ((ha, 1.55, .20, -.30), (ha * 12, 2.15, .12, -.38))]; v, f = lathe([(.001, .12), (.16, .11), (.2, 0)], 24); e = empty(g, (0, -.40, 0), (90, 0, 0)); obj('cap', v, f, B_, parent=e)
        light('AREA', (6, -9, 3), (0, 0, 0), 350, (1, .72, .5), 3).parent = r; cam((0, -19.5, 1.6), (0, 0, .55), 50)
class M_:   # 1.4 billion years ago: bare rock, mats and mounds of microbes, a nearer Moon, an 18-hour day
    d = (37.8, 41.55)
    def set(s, r): studio(r, sun=.01)
    def act(s, r, u, t):
        q = .06 + .88 * u / 3.75; a = math.pi * q; h = math.sin(a); L = lambda x, y, k: tuple(np.array(x) * (1 - k) + np.array(y) * k); rd = float(np.exp(-((h - .10) / .22) ** 2)); dy = float(smooth(-.05, .30, h)); sky(r, L((.62, .56, .42), (.92, .40, .14), rd), L((.14, .25, .42), (.20, .16, .30), rd), e=.95, z0=-4, z1=18); ambient((.60, .58, .62), .42); disc(r, (-8.6 * math.cos(a), 24, 1.2 + 8.6 * h), 1.2, L((1, .82, .46), (1, .42, .12), rd), 3.4); light('SUN', (-14 * math.cos(a), -6, 14 * max(h, .05)), (0, 0, 0), 4.4 * dy, L((1, .90, .74), (1, .58, .30), rd), .03).parent = r; light('AREA', (6, -12, 9), (0, 0, 0), 260, (.9, .9, 1), 6).parent = r
        b = a - math.radians(62); ps = np.array((-8.6 * math.cos(a), 1.2 + 8.6 * h)); pm = np.array((-8.0 * math.cos(b), .6 + 7.6 * math.sin(b)))   # the Moon follows the Sun, so only the side that faces the Sun is lit
        if math.sin(b) > -.1:
            mb = moonball(sc_(r, (pm[0], 23, pm[1]), 1), 1.35); me = mb.data; n = len(me.vertices); w = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', w); w = unit(w.reshape(-1, 3)); d_ = (ps - pm) / np.linalg.norm(ps - pm); ls = w @ np.array((math.sin(math.radians(75)) * d_[0], math.cos(math.radians(75)), math.sin(math.radians(75)) * d_[1])); A_ = me.color_attributes[0]; c = np.empty(n * 4, np.float32); A_.data.foreach_get('color', c); c = c.reshape(-1, 4); sk = np.array(L((.40, .43, .42), (.55, .32, .22), rd)); g = smooth(-.02, .30, ls)[:, None]; c[:, :3] = c[:, :3] * 1.9 * g + sk * (1 - g); A_.data.foreach_set('color', c.ravel()); lp = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', lp); f = lp.reshape(-1, 3); co = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); f = f[(ls[f] > .03).any(1) & (co.reshape(-1, 3)[f][:, :, 1] <= .02).all(1)]; par = mb.parent; bpy.data.objects.remove(mb); o = obj('dm', co.reshape(-1, 3) * (1, .02, 1), f, mat('daymoon', lambda: (lambda m: (m.l.new(m.col, m.b.inputs['Emission Color']), setattr(m.b.inputs['Emission Strength'], 'default_value', .85), setattr(m.b.inputs['Specular IOR Level'], 'default_value', 0), m.m)[3])(Mat('daymoon', rough=1, attr=True))), c[:, :3], parent=par); o.visible_shadow = False
        e = empty(r, (0, 0, -2.0), (0, 0, 9 - 2.0 * u)); lv = -.10
        def H(x, y): sh = 1.0 * smooth(.4, 3.4, y + .8 * np.sin(x * .6 + .5)) - .75; rg = np.abs(noise3(np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1), .75, 3).reshape(x.shape)); return sh + smooth(1.2, 4.2, y) * (1.5 * rg + .55 * np.exp(-((x + 2.6) ** 2 + (y - 3.6) ** 2) / 1.6) * 2.4 + 1.1 * np.exp(-((x - 3.4) ** 2 + (y - 4.4) ** 2) / 2.2) * 2) + .05 * noise3(np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1), 2.6, 5).reshape(x.shape)
        slab(e, H, lambda x, y, z: (np.array((.30, .20, .145)) * (1 - smooth(-.2, .2, z))[..., None] * .8 + np.array((.36, .215, .145)) * smooth(-.2, .2, z)[..., None]) * (1 + .22 * np.sin(z * 11 + x * .8))[..., None], S, 1.8, n=300, stones=60); v, f = grid_(S, lambda x, y: lv + .025 * np.sin(x * 2.2 + t * 2) * np.cos(y * 1.6 - t) + .015 * np.sin(x * 5 - t * 3 + y * 2)); obj('sea', v, f, mat('sea9', lambda: glassy('sea9', (.018, .20, .20), .72)), parent=e); fillw(e, H, lambda X, Y: 0 * X + lv, S, mat('sea9', lambda: 0))
        def mound(i):
            f = P.Field([-1, -1, -.1], [1, 1, 2.1], .05); hh = .75 + .13 * (i % 4); f.add(f.path([(0, 0, 0), (0, 0, hh * .6), (0, 0, hh)], [.38, .50, .46]), .05, (.33, .27, .17)); rr = np.hypot(f.x, f.y); f.d = (f.d + .028 * np.sin(f.z * 26 + 2.2 * np.sin(np.arctan2(f.y, f.x) * 2 + i) - rr * 9) + .05 * np.sin(np.arctan2(f.y, f.x) * 5 + i)).astype(np.float32); f.tint(np.maximum(hh * 1.02 - f.z + .15 * np.sin(f.x * 7), -1), (.10, .155, .055), .12); f.tint(.18 - 0 * f.z + np.abs(f.z - .06) - .26, (.12, .085, .055), .05, .6); return f.mesh()
        R = np.random.RandomState(8); C = []
        for _ in range(900):
            x, y, k = R.uniform(-4.7, 4.7), R.uniform(-4.7, .9), R.uniform(.50, .95)
            if len(C) < 30 and all(math.hypot(x - a_, y - b_) > .56 * (k + c_) for a_, b_, c_ in C) and hz(H, x, y) < -.42: C.append((x, y, k)); i = len(C); v, f, c = geo(('mound', i % 5), lambda: mound(i % 5)); obj('strom', v, f, mat('stromm', lambda: (lambda m: (m.bump(m.noise(14, 5, .8), .6, .03), m.m)[1])(Mat('stromm', rough=.8, attr=True))), c, parent=sc_(e, (x, y, hz(H, x, y) - .05), k, (0, 0, i * 57)))
        cam((0, lerp(-22.5, -20.5, u / 3.8), 6.4), (0, 0, .9), 50, 3.4, (0, -3, -.5))
class N_:   # the Moon has been slowing us down ever since
    d = (41.55, 44.45)
    def set(s, r): space(r); sunlit(r, (-12, -13, 5), 4.8, .08)
    def act(s, r, u, t):
        sp = 150 * u - 21 * u * u; e = empty(tilted(r, (-.55, 0, -2.35), 14), (0, 0, 0), (0, 0, 10 + sp)); earth(e, 2.25); clouds(e, 2.25, .1 * u); b = math.radians(58 + 7 * u); d_ = 4.75 + .35 * u; q = np.array((-.55 + d_ * math.cos(b) * .72, 0, -2.35 + d_ * math.sin(b) * 1.08)); mn = sc_(r, tuple(q), 1, (0, 0, 10)); moonball(mn, .92); a = np.array((-.55, 0, -2.35)); dr = (q - a) / np.linalg.norm(q - a); p0, p1 = a + dr * 2.55, q - dr * 1.10
        for i in range(11): f0 = (i / 11 - u * .35) % 1; w = .5 + .5 * math.sin(math.pi * f0); v, f = ico(.055 * w + .015, 2); obj('pull', v + p0 + (p1 - p0) * f0 + (0, -.0, 0), f, mat('pull', lambda: labm2((.75, .85, 1), 1.6)), parent=r)
        cam((0, lerp(-23, -21.6, u / 3), .8), (0, 0, .1), 50)
class O_:   # thank the Moon: it gave you six more hours
    d = (44.45, 50.4)
    def set(s, r): studio(r, (.13, .21, .50), .42, 1.5, (6, -12, 14), (.62, .74, 1)); back(r, (.022, .050, .16), (.004, .008, .040), z0=-6, z1=20, e=1.0); stars(r, 1); mb = moonball(sc_(r, (3.1, 23.5, 11.2), 1), 1.75); MO = mat('nightmoon', lambda: (lambda m: (m.l.new(m.col, m.b.inputs['Emission Color']), setattr(m.b.inputs['Emission Strength'], 'default_value', 2.3), m.m)[2])(Mat('nightmoon', rough=1, attr=True))); mb.data.materials.clear(); mb.data.materials.append(MO); light('AREA', (-5, -11, 6), (0, -2, 0), 330, (1, .72, .46), 4).parent = r
    def act(s, r, u, t):
        e = empty(r, (0, 0, -2.1), (0, 0, -4)); H = homestead(r, e, t, .8); k = ss(1.5, 2.3, u); c_ = ss(3.0, 3.6, u); yw = math.exp(-((u - .95) / .42) ** 2); x, y = -1.05, -2.75; m = sc_(e, (x, y, hz(H, x, y) + 10.62 * .30), .30, (0, 0, 12)); mo = M(M(F('tired', smile=-.1), F('gag', open=.75, squint=.9, sneer=0, smile=-.2), yw), F('laugh', open=.16, squint=.25, lid_up=.58, smile=1.0, cheeks=.7), k); hw = V3(V3((-1.05, -1.65, -3.1), (-.98, -1.75, -2.9), .5), (-2.25, -1.95, -1.25), c_)
        you(m, mo, u, (2.5, 4.6), arms=[(hw, (-1, .5, -.9)), DOWN[1]], hands=[(dict(curl=(.52, .55, .58, .62), thumb=.7), aim((.55, -.75, .25), (.75, .65, 0))), DH[1]], rot=(lerp(6, -17, k), 0, lerp(-8, 17, k)), gaze=(lerp(0, 11, k), lerp(-6, 9, k))); mug(m, np.array(hw) + np.array((.42, -.52, .10)), t)
        z = ss(1.2, 4.6, u); cam((lerp(.1, 0, z), lerp(-21.5, -17.6, z), lerp(5.2, 4.0, z)), (lerp(0, .0, z), 0, lerp(1.6, 2.05, z)), 50, 3.4, (-.9, -2.8, 0))
def mug(m, p, t):
    e = empty(m, tuple(p), (0, 0, 0)); v, f = lathe([(.001, -.40), (.36, -.40), (.40, -.36), (.41, .42), (.38, .45), (.35, .42), (.34, .25), (.001, .25)], 40); C = mat('mug', lambda: Mat('mug', (.62, .10, .055), rough=.2).m); obj('mug', v, f, C, parent=e); q = np.linspace(-1.35, 1.35, 16); v, f = tubes(np.stack([0 * q + .0, -.40 - .27 * np.cos(q) , .02 + .27 * np.sin(q)], 1)[None], np.full((1, 16), .065), 10); obj('ear', v, f, C, parent=e); v, f = lathe([(.001, .30), (.345, .30)], 30); obj('tea', v, f, mat('tea', lambda: Mat('tea', (.10, .035, .010), rough=.1).m), parent=e)
class Z:   # test bench
    d = (100, 110)
    def set(s, r): space(r); sunlit(r)
    def act(s, r, u, t): moonball(sc_(r, (0, 0, 3.6), 1), 2.2); g = sc_(r, (0, 0, -2.6), 1, (0, 0, 25)); satellite(g); cam((0, -24, 1), (0, 0, .4), 50)
SHOTS = [A, B, C, D, E, F_, G_, H_, I_, J_, K_, L_, M_, N_, O_, Z]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
