"""Douglas Mawson, shot by shot, painted in oil afterwards (oil.py). Sources: Mawson, The Home of the Blizzard, chapter 13 (soles of the feet came off as a complete layer, bound on again under six pairs of socks; sledge sawn in half with a pocket tool; 14 feet down on the rope, knots in it, climbed to the lid, it broke, climbed again); National Geographic, January 2013; Australian Antarctic Program, Mawson's Huts (hut reached 8 February 1913, the Aurora had left that day); Wikipedia, Far Eastern Party (six men stayed)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from polar import *
DOWN = [((-1.75, -.55, -5.1), (-.6, .7, -.3)), ((1.75, -.55, -5.1), (.6, .7, -.3))]; LO = dict(curl=.3, thumb=.3); GR = dict(curl=.9, thumb=1.); OP = dict(curl=.1, thumb=.2); DH = [(LO, aim((.05, -.25, -1), (1, 0, 0))), (LO, aim((-.05, -.25, -1), (-1, 0, 0)))]
LG = [((-.62, 0, -10.2), (0, -1, 0)), ((.62, 0, -10.2), (0, -1, 0))]
def mo_(m, u, bl): return blink(F(m) if isinstance(m, str) else m, u, bl)
def walk(ph, st=1.25, lift=.55):   # ankles and elbows while walking
    a, b = math.sin(ph), math.cos(ph); return [((-.62, -st * a, -10.2 + lift * max(0, b)), (0, -1, 0)), ((.62, st * a, -10.2 + lift * max(0, -b)), (0, -1, 0))]
def maw(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, **kw): return man(par, MAW, mo_(mood, u, bl), arms, hands, legs, **dict(dict(frost=1., harness=0), **kw))
def mer(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, **kw): return man(par, MER, mo_(mood, u, bl), arms, hands, legs, **dict(dict(frost=.6, suit=BURB2), **kw))
class A:   # the soles of his feet came off
    d = (0, 1.95)
    def set(s, r): light_(r, 3.0, (-9, -10, 9)); storm(r); snow(r, (-60, 60), (-9, 120), H=lambda x, y: -.2 + .9 * np.exp(-((y - 9) / 5) ** 2)); sledge(empty(r, (-9, 8.5, .9), (0, 0, 8)), 17, 0, 1)
    def act(s, r, u, t, wrap=0):
        pe = lerp(.35, 1.0, ss(.15, 1.3, u)) if not wrap else 0; m = empty(r, (0, 1.2, 6.0), (4, 0, 0)); AN = (.95, -4.55, -3.55); k = ss(.9, 1.3, u); hx = .05 * math.sin(u * 13)
        g = maw(m, M(M(F('effort', open=.10, squint=.55, lid_up=.35), F('dread', open=.30, lid_up=.95), k), F('effort', squint=.5, open=.02, lid_up=.35), wrap and 1), u, (.55, 2.4), arms=[((-.05, -3.05 + .2 * wrap, -3.55), (-1, .2, -.7)), ((1.85, -3.05 + hx, -3.45), (1, .2, -.6))], hands=[(FIST, aim((.5, -.75, .10), (1, .4, 0))), (FIST, aim((-.45, -.8, .05), (-1, .4, 0)))], legs=[((-1.15, -3.0, -5.6), (-.25, 0, 1)), (AN, (.1, 0, 1))], bare=1, boots_=0, rot=(13, 0, 0), gaze=(2, -9 if not k else -4))
        nofoot(m, AN, 1.25); f = empty(m, (1.02, -4.75, -3.15), (-5, 0, 4)); f.scale = (1.28,) * 3; e = foot(f, pe, s.wr if wrap else 0); wind(r, t, 120, (-14, 14), (-8, 14), (0, 16), 15, seed=2); spin(r, t, 10, 14, (4, 24)); s.f = f; s.m = m
        z = u / 1.95; 
        if not wrap: cam((lerp(.9, .6, z), lerp(-12.4, -11.2, z), lerp(5.7, 5.4, z)), (.35, 0, lerp(4.25, 4.1, z)), 36)
        return e
class B:   # he tied them back on
    d = (1.95, 3.20)
    def set(s, r): A.set(s, r)
    def act(s, r, u, t):
        s.wr = lerp(.12, 1, ss(0, 1.1, u)) * .999; e = A.act(s, r, u, t, 1); bpy.context.view_layer.update(); a = np.array(s.f.matrix_world @ Vector(e)); b = np.array(s.m.matrix_world @ Vector((1.85, -3.9, -3.2))); q = hang(a, b, .15, 14); obj('tail', *tubes(q[None], np.full((1, 14), .075), 6), mat('band_', lambda: cloth_mat('band_', (.66, .60, .48), 70, .5)), parent=r); cam((lerp(.0, .5, u), lerp(-10.6, -11.4, u), 5.3), (.45, 0, 4.05), 38)
def trek(r, t, u, x0=0, v=2.6, who=MAW, half=1, sail=0, gap=7.5, lean=24, mood='effort', bl=(), L=8.6, sleep=1, rot=(-16, 0, 0), y=0):
    """He leans into the harness and pulls; he walks towards -y"""
    ph = t * 5.2; st = 1.15; m = empty(r, (x0, y, 10.15 + .14 * abs(math.sin(ph))), (lean, 0, 3 * math.sin(ph))); lg = [(plant(a, lean, 0, 0), h) for a, h in walk(ph, st)]; sw = math.sin(ph); g = man(m, who, mo_(mood, u, bl), [((-1.6, -1.1 + .8 * sw, -4.6), (-.7, .7, -.3)), ((1.6, -1.1 - .8 * sw, -4.6), (.7, .7, -.3))], [(GR, aim((.1, -.6, -.8), (1, 0, 0))), (GR, aim((-.1, -.6, -.8), (-1, 0, 0)))], lg, frost=1., harness=1, rot=rot)
    bpy.context.view_layer.update(); a = np.array(r.matrix_world.inverted() @ m.matrix_world @ Vector((0, .95, -4.4))); q = empty(r, (x0, y + 4.2 + gap, 0), (0, 0, 90)); q.scale = (1, 1, 1); sledge(q, L, half, 1, sail=sail, t=t)
    for s in (-1, 1): rope(r, hang(a, (x0 + s * 1.4, y + 3.5 + gap, 1.1), .25), .06)
    return m
class C:   # and kept walking
    d = (3.20, 4.70)
    def set(s, r): light_(r, 3.2, (-12, 6, 9)); gold(r); snow(r, (-60, 60), (-22, 150))
    def act(s, r, u, t): trek(r, t, u, 0, y=lerp(2.5, -1.5, u / 1.5)); wind(r, t, 230, (-16, 16), (-14, 20), (0, 18), 17); spin(r, t, 18, 16, (-6, 26)); cam((-3.6, -19, 2.3), (.2, 0, 6.6), 30)
class D:   # nobody was left to help him
    d = (4.70, 6.85)
    def set(s, r): light_(r, 3.2, (-14, 10, 9)); gold(r); snow(r, (-170, 170), (-30, 300), (340, 380), a=1.5)
    def act(s, r, u, t): m = trek(empty(r, (0, 62, 0), (0, 0, 150)), t, u, sail=1); z = u / 2.15; spin(r, t, 30, 50, (0, 110), 1.0, .5, 9, (2, 6)); wind(r, t, 200, (-26, 26), (-14, 40), (0, 30), 20, 1.6, .03); cam((lerp(3, -3, z), lerp(-6, -14, z), lerp(19, 22, z)), (0, 62, lerp(9, 11, z)), 40)
def chasm(r, lid=1, w=8.5, y0=2., far=150, x=(-60, 60), a=.8):
    """Snow with a crevasse that runs across, from y0 to y0 + w: near side, far side and the blue far wall"""
    snow(r, x, (-22, y0), (240, 130), a=a, name='near', H=lambda X, Y: -.9 * np.exp(-((Y - y0) / 1.0) ** 2)); snow(empty(r, (0, y0 + w, 0)), x, (0, far), (240, 260), a=a, seed=3, name='far'); e = empty(r, (0, y0 + w, 0), (0, 0, 90)); icewall(e, 1, (-60, 60), (-40, .2), .0, 5, (300, 170), 1.2); e = empty(r, (0, y0, 0), (0, 0, 90)); icewall(e, -1, (-60, 60), (-40, -.3), .0, 7, (300, 170), 1.0)
class E_:   # a crack in the ice had swallowed one friend
    d = (6.85, 9.25)
    def set(s, r): light_(r, 3.2, (-10, -8, 11)); cold(r); chasm(r)
    def act(s, r, u, t):
        k = max(0, u - .38); fall = 15 * k ** 2; x = lerp(3.5, .6, min(1, u / .5)); ph = t * 7
        R = np.random.RandomState(3); L = []
        for i in range(70): x_, y_ = R.uniform(-13, 9), R.uniform(2.2, 10.3); dl = .10 * abs(x_) * .5 + R.uniform(0, .12); kk = max(0, u - .30 - dl); L.append(((x_, y_, .1 - 15 * kk ** 2 + R.normal(0, .1)), R.uniform(1.2, 2.8), i))
        lumps(r, [q for q in L if q[0][2] > -42])
        m = empty(r, (x + 1.0, 6.4, 10.3 - fall), (-14 * min(1, k * 2), 0, -90 + 30 * min(1, k * 2))); w_ = min(1, k * 4); man(m, NIN, mo_(M('neutral', F('dread', open=.6, lid_up=1.1), w_), u, ()), [(V3(DOWN[0][0], (-2.6, -1.6, .6), w_), (-1, .2, -.3)), (V3(DOWN[1][0], (2.7, -1.3, .9), w_), (1, .2, -.3))], [(LO, turn(DH[0][1], aim((-.5, -.3, .8), (0, -1, 0)), w_)), (LO, turn(DH[1][1], aim((.5, -.3, .8), (0, -1, 0)), w_))], walk(ph) if k < .02 else [((-1.1, -1.2, -9.4), (0, -1, 0)), ((1.0, .8, -9.7), (0, -1, 0))], hoodup=1, frost=.3, suit=(.26, .24, .17))
        q = empty(r, (x - 13.5, 6.4, .1 - max(0, fall * .85)), (0, -26 * min(1, k * 1.5), 0)); sledge(empty(q, (0, 0, 0)), 11.5, 0, 1)
        for i in range(3): kk = max(0, k - .10 - .12 * i); d_ = empty(r, (x - 18.5 - 1.2 * i, 5.2 + 2.3 * (i % 2), .1 - 13 * kk ** 2), (0, -20 * min(1, kk * 2), -90)); d_.scale = (.88,) * 3; husky(d_, ph * 1.6 + i * 2, (1, 0, 2)[i], tongue=1)
        spin(r, t, 8, 20, (12, 40)); z = u / 2.4; cam((lerp(2, .5, z), lerp(-15, -12, z), lerp(26, 30, z)), (lerp(-3.0, -1.2, z), 3.6, lerp(4.5, 0, z)), 35)
def deep_(r, top=14, w=4.6, far=44, seed=0, ex=.75):
    """Inside the crevasse: walls left and right, its far end, the snow edge at z = top"""
    world((.35, .55, .80), .45); bpy.context.scene.view_settings.exposure = ex; bpy.context.scene.view_settings.look = 'AgX - Punchy'; light('SUN', (-3, -4, 14), (0, 0, 0), 2.6, (1, .93, .82), .05).parent = r; light('AREA', (0, -13, 6), (0, 0, -6), 900, (.72, .88, 1), 6).parent = r; e = empty(r, (0, 0, top)); [icewall(e, k, (-22, far), (-52, 0), w, seed + i) for i, k in enumerate((-1, 1))]; icicles(e, 1, w, seed=seed + 1); icicles(e, -1, w, seed=seed + 5); b = empty(r, (0, far - 1, top), (0, 0, 90)); icewall(b, 1, (-9, 9), (-52, -.0), 0, seed + 4); gold(r); dk = flat_('abyss', (.002, .010, .030), 1); box(r, (0, 10, top - 47), (60, 90, .2), dk); box(r, (0, far + 9, top - 32), (60, .2, 60), dk)
class F1:   # they look down: nothing
    d = (9.25, 9.95)
    def set(s, r): chasm(r); light_(r, 3.0, (-10, -8, 11)); cold(r); world((.30, .50, .80), .75)
    def act(s, r, u, t):
        for x, F_, a, sd in ((-1.75, maw, 8, -1), (1.85, mer, -8, 1)): m = empty(r, (x, 9.9, 1.35), (84, 0, a)); F_(m, F('dread', open=.28, lid_up=1.0, brow_in=.18), u, (.5,), arms=[((-1.55, -.75, .45), (-1, .3, -.2)) if sd < 0 else ((-1.5, 1.0, -4.5), (-1, .5, 0)), ((1.55, -.75, .45), (1, .3, -.2)) if sd > 0 else ((1.5, 1.0, -4.5), (1, .5, 0))], hands=[(OP, aim((.1, -1, .25), (0, -.2, -1))), (OP, aim((-.1, -1, .25), (0, -.2, -1)))], legs=[((-.7, .3, -10), (0, -1, 0)), ((.7, .3, -10), (0, -1, 0))], rot=(-34, 0, 0), gaze=(0, -4), frost=.5)
        cam((.2, 3.9 - .2 * u, -7.5 - .8 * u), (0, 9.5, 1.0), 32)
class G:   # the best dogs
    d = (9.95, 10.50)
    def set(s, r): light_(r, 3.4, (-10, -8, 9)); gold(r); snow(r, (-60, 60), (-20, 150))
    def act(s, r, u, t):
        for i, (x, y) in enumerate(((0, -1.5), (-3.3, 2.6), (3.4, 3.4), (-1.0, 7.2), (4.4, 9), (-5.2, 9.5))): husky(empty(r, (x, y - 5 * u, .15 * abs(math.sin(t * 9 + i)))), t * 11 + i * 1.7, (1, 0, 2, 3, 1, 2)[i], (4 * math.sin(i), 0))
        spin(r, t, 12, 14, (-8, 20), .4); cam((1.2, -14.5, 3.4), (0, 0, 3.7), 32)
class H_:   # the tent, and most of the food
    d = (10.50, 12.65)
    def set(s, r): deep_(r, 16, 5.2, far=34, seed=3)
    def act(s, r, u, t):
        K = lambda n, c, w=40: mat(n, lambda: cloth_mat(n, c, w, .5)); tn = flat_('tin', (.50, .48, .44), .3); R = np.random.RandomState(4)
        for i, (x, y, z0, kind) in enumerate(((-.9, 2.5, 7.0, 't'), (2.0, 5, 11, 'b'), (-2.4, 6, 15, 'c'), (1.5, 1.0, 17.5, 'c'), (-.4, 3.4, 20.5, 'b'), (2.3, 4.5, 24, 'c'), (-2.2, 2, 27, 'b'), (.6, 6, 30, 'c'), (1.9, 2.5, 34, 'b'))):
            z = z0 - 9 - 9.5 * u - 1.2 * u * u; a = 60 * u + i * 47; e = empty(r, (x, y, z), (a, a * .7 + 20 * i, i * 30))
            if kind == 't':
                e.rotation_euler = (math.radians(16 + 24 * u), math.radians(58 - 20 * u), math.radians(20)); v, f = lathe([(.001, -3.6), (.5, -3.55), (.78, -3.0), (.72, -1), (.80, 0), (.72, 1.2), (.82, 3.0), (.5, 3.55), (.001, 3.6)], 40); v = np.array(v, float); v = v * (1 + .10 * np.sin(np.arctan2(v[:, 1], v[:, 0]) * 5 + v[:, 2]))[:, None]; obj('tent', v, f, K('tentc', (.20, .30, .19)), parent=e)
                for zz in (-2, 0, 2): q = np.linspace(0, 2 * np.pi, 30); obj('ty', *tubes(np.stack([.88 * np.cos(q), .88 * np.sin(q), zz + 0 * q], 1)[None], np.full((1, 30), .06), 6), K('cord', (.55, .46, .30), 90), parent=e)
                for j in range(5): q = j * 1.25; beam(e, (.35 * math.cos(q), .35 * math.sin(q), -4.3), (.35 * math.cos(q), .35 * math.sin(q), 4.3), .15, m=mat('ashw', ashm), n=6)
            elif kind == 'b': v, f = block((1.5, 1.2, 2.1), i, 12, .45, .12); obj('fbag', v, f, K('fbag', (.55, .47, .32)), parent=e); obj('ty', *tubes(np.array([[(-.5, 0, .95), (0, -.5, 1.05), (.5, 0, .95), (0, .5, 1.05), (-.5, 0, .95)]]), np.full((1, 5), .07), 6), K('cord', (.55, .46, .30), 90), parent=e); text(e, 'FOOD', (0, -.66, -.1), .52)
            else: v, f = lathe([(.001, -.75), (.55, -.75), (.58, -.70), (.55, -.64), (.55, .64), (.58, .70), (.55, .75), (.001, .75)], 30); obj('tin', v, f, tn, parent=e); v, f = lathe([(.56, -.45), (.56, .45)], 30); obj('lbl', v, f, flat_('lbl%d' % (i % 2), ((.42, .07, .045), (.07, .16, .26))[i % 2]), parent=e)
        L = [((R.uniform(-4, 4), R.uniform(0, 12), (R.uniform(-8, 34) - 11 * u - 14)), R.uniform(.2, .7), i) for i in range(40)]; lumps(r, L); cam((0, -15, 1.5), (0, 4, lerp(-.5, -2.0, u / 2.1)), 30)
def tentin(r):
    """Under the makeshift tent: canvas over ski poles, daylight outside"""
    world((.34, .40, .46), .6); bpy.context.scene.view_settings.exposure = 1.25; light('AREA', (-5, -11, 13), (0, 0, 5), 1000, (1, .88, .68), 4).parent = r; light('AREA', (8, -9, 7), (0, 0, 4), 420, (.62, .76, 1), 4).parent = r; c = Mat('tcan', (.33, .345, .27), rough=.95); c.mul(c.ramp(c.noise(.5, 5, .7), [(.3, (.7, .68, .6)), (.65, (1.15, 1.12, 1.05))])); c.bump(c.noise(40, 2, .6, stretch=(1, .2, 1)), .4, .02); c.b.inputs['Emission Color'].default_value = (.52, .62, .60, 1); c.b.inputs['Emission Strength'].default_value = .22
    for s in (-1, 1): U, V = np.meshgrid(np.linspace(-14, 9, 60), np.linspace(0, 1, 60), indexing='ij'); q = V * np.pi; obj('tw', *grid(s * (9.5 - 9.5 * V) + .30 * np.sin(U * 1.2 + V * 5) * np.sin(q), U, .0 + 13.5 * V - .7 * np.sin(q)), c.m, parent=r)
    U, V = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 1, 60), indexing='ij'); obj('tb', *grid(U * (9.8 - 9.0 * V), 7.5 + .35 * np.sin(U * 9 + V * 4) * np.sin(np.pi * V), 13.5 * V), c.m, parent=r)
    for s in (-1, 1): beam(r, (s * 6.0, 6.6, 0), (s * .3, 6.6, 13.2), .24, m=mat('ashw', ashm), n=8)
    X, Y = np.meshgrid(np.linspace(-11, 11, 120), np.linspace(-14, 9, 120), indexing='ij'); Z = .5 * sas(X, Y, 2); ob('snowin', grid(X, Y, Z), np.tile(np.array((.56, .58, .58)), (X.size, 1)), snowmat(), r)
def bagm(): return mat('reindeer', lambda: fur_mat((.20, .125, .07), 'reindeer'))
def bag(par, L=10, hole=1):
    """A reindeer-skin sleeping bag lying along x, its opening at x = 0"""
    def go():
        f = P.Field([-.6, -2.1, -.3], [L + .6, 2.1, 3.2], .07); f.add(f.path([(.6, 0, 1.1), (L * .5, 0, 1.15), (L - .8, 0, .85)], [1.55, 1.45, 1.0]), .2, (.2, .12, .07)); f.d = np.maximum(f.d, -(f.z - .02)).astype(np.float32); f.cut(f.path([(-1.2, 0, 1.3), (1.1, 0, 1.25)], [1.35, 1.1]), .1); f.d = (f.d + .07 * np.sin(f.x * 2.2 + np.sin(f.y * 2))).astype(np.float32); v, q, c = f.mesh(); return (v, q), pelt(v, q, lambda s: s[:, 2] > .1, 26000, .36, .016, 2, (.9, 0, -.4))
    (v, q), (a, b) = geo(('bag', L), go); obj('bag', v, q, mat('bagh', lambda: fur_mat((.12, .075, .045), 'bagh')), parent=par); obj('fur', a, b, bagm(), parent=par)
class I_:   # the last two men ate the other dogs
    d = (12.65, 14.75)
    def set(s, r): tentin(r); v, f = lathe([(1.0, 0), (1.05, .2), (.95, .9), (.5, 1.0), (.3, 1.25), (.42, 1.35), (.001, 1.36)], 40); obj('primus', v, f, mat('brass', brass), parent=empty(r, (0, -3.2, .25))); v, f = lathe([(.001, 1.9), (1.25, 1.9), (1.32, 2.0), (1.32, 3.5), (1.42, 3.55), (1.30, 3.6), (1.24, 3.5), (1.22, 2.1), (.001, 2.1)], 48); obj('pot', v, f, flat_('pot', (.34, .35, .36), .35), parent=empty(r, (0, -3.2, .25))); v, f = lathe([(.001, 3.15), (1.22, 3.15)], 40); obj('soup', v, f, flat_('soup', (.17, .085, .035), .2), parent=empty(r, (0, -3.2, .25)))
    def act(s, r, u, t):
        for i in range(10): a = i * .628; fl = .34 + .10 * math.sin(t * 17 + i * 2); m_ = mat('pfl', lambda: labm((.12, .36, 1.0), 2.2)); v, f = tubes(np.array([[(0, 0, 0), (0, 0, fl * .5), (0, 0, fl)]]), np.array([[.10, .08, .01]]), 8); obj('pf', v + (.55 * math.cos(a), -3.2 + .55 * math.sin(a), 1.62), f, m_, parent=r)
        steam(empty(r, (0, -3.2, 3.7)), t, 7, .8, 2.2, .5, (.2, .5)); light('POINT', (0, -4.2, 3.2), None, 70, (1, .72, .42), .4).parent = r; b = .05 * math.sin(t * 1.8); k = ss(.35, .85, u) * (1 - ss(1.3, 1.7, u)); SIT = [((-1.7, -2.5, -5.2), (-.8, -.5, .8)), ((1.7, -2.5, -5.2), (.8, -.5, .8))]
        q = V3((1.1, -2.6, -3.4), (.25, -1.75, -1.25), k); m = empty(r, (-3.5, 1.2, 5.8 + b), (5, 0, 28)); g = maw(m, M(F('tired', lid_up=.35), F('disgust', squint=.45, sneer=.5, lid_up=.2), k), u, (1.1, 1.9), arms=[((-.9, -2.7, -3.9), (-1, .2, -.5)), (q, (1, .1, -.5))], hands=[(REST, aim((.5, -.8, 0), (.2, 0, 1))), (GRIP, aim((-.75, -.35, .25), (0, .2, -1)))], legs=SIT, bare=1, hoodup=0, rot=(8, 0, -6), gaze=(4, -12)); beam(m, tuple(np.array(q) + (-.15, -.25, .05)), tuple(np.array(q) + (-1.15, -.15, -.15 + .1 * k)), .09, m=flat_('spoon', (.45, .44, .42), .3), n=5)
        m = empty(r, (3.5, 1.2, 5.8 - b), (6, 0, -28)); g = mer(m, F('shame', lid_up=.30), u, (.7,), arms=[((-.55, -2.45, -3.7), (-1, .2, -.5)), ((.75, -2.45, -3.7), (1, .2, -.5))], hands=[(REST, aim((.6, -.5, .2), (0, 0, 1))), (REST, aim((-.6, -.5, .2), (0, 0, 1)))], legs=SIT, bare=1, hoodup=0, rot=(14, 0, 8), gaze=(-4, -14)); v, f = lathe([(.001, 0), (.55, 0), (.62, .7), (.58, .7), (.52, .1), (.001, .1)], 30); obj('bowl', v, f, flat_('enam', (.62, .64, .66), .3), parent=empty(m, (.1, -2.95, -3.55)))
        d_ = empty(r, (0, 4.9, .2), (0, 0, 0)); d_.scale = (1.15,) * 3; husky(d_, 0, 1, (6 * math.sin(t * 1.5), 10), 0, 0); cam((lerp(.8, -.4, u / 2.1), lerp(-17.5, -16.2, u / 2.1), 8.6), (0, 0, 5.0), 34)
class J:   # then his second friend
    d = (14.75, 16.05)
    def set(s, r): tentin(r); bag(empty(r, (-1.0, -3.2, .1), (0, 0, 12)), 10)
    def act(s, r, u, t):
        m = empty(r, (-2.0, -3.4, 1.75), (-78, 0, 102)); m.rotation_euler = (math.radians(-80), 0, math.radians(102)); g_ = mer(m, F('tired', lid_up=.0, lid_lo=.2, squint=.1, smile=-.1, open=.04), 0, (), arms=[((-.9, .1, -5.3), (-.1, 1, 0)), ((.9, .1, -5.3), (.1, 1, 0))], hands=[(REST, DH[0][1]), (REST, DH[1][1])], legs=None, rot=(0, 0, 14), hoodup=0, skin=(.62, .45, .37), bare=1); [bpy.data.objects.remove(o) for c in list(m.children) if c != g_.parent for o in list(c.children_recursive) + [c]]
        m = empty(r, (1.3, 1.3, 6.4), (14, 0, 6)); maw(m, M(F('shame', lid_up=.40), F('shame', lid_up=.05, brow_in=.2), ss(.6, .9, u)), u, (), arms=[((-1.2, -3.0, -3.9), (-1, .2, -.5)), ((.9, -2.9, -3.9), (1, .2, -.5))], hands=[(REST, aim((-.1, -.6, -.6), (0, .6, -1))), (REST, aim((-.2, -.6, -.6), (0, .6, -1)))], legs=None, bare=1, hoodup=0, rot=(18, 0, 10), gaze=(-10, -14)); cam((lerp(.6, .1, u), lerp(-16.5, -15.4, u), 9.4), (-.3, 0, 4.3), 36)
class K_:   # died too
    d = (16.05, 17.62)
    def set(s, r):
        light_(r, 2.6, (-12, 8, 8)); storm(r); snow(r, (-60, 60), (-20, 150)); R = np.random.RandomState(2); L = []
        for i in range(70): a, b = R.uniform(-4.6, 4.6), R.uniform(0, 1); w = 2.5 * math.sqrt(max(0, 1 - (a / 5) ** 2)); L.append(((a, 3 + w * (b * 2 - 1), .4 + 1.9 * (1 - (a / 5.2) ** 2) * (1 - (b * 2 - 1) ** 2)), R.uniform(1.2, 1.9), i))
        lumps(r, L); A_ = mat('ashw', ashm); beam(r, (0, 3.2, 1), (.15, 3.2, 10.0), .42, .3, A_, 3); beam(r, (-2.6, 3.0, 7.2), (2.8, 3.0, 7.5), .40, .3, A_, 4); t_ = np.linspace(0, 8 * np.pi, 120); obj('lash', *tubes(np.stack([.08 + .38 * np.cos(t_), 3.1 + .38 * np.sin(t_), 7.0 + .7 * t_ / t_[-1]], 1)[None], np.full((1, 120), .06), 6), mat('cord', lambda: cloth_mat('cord', (.55, .46, .30), 90, .3)), parent=r)
    def act(s, r, u, t): m = empty(r, (-4.6, 7.5, 10.6), (7, 0, 24)); maw(m, F('shame', lid_up=.2), u, (.9,), arms=[((-.55, -1.5, -4.5), (-1, .3, -.5)), ((.65, -1.5, -4.5), (1, .3, -.5))], hands=[(LO, aim((.5, -.5, -.6), (0, .5, -1))), (LO, aim((-.5, -.5, -.6), (0, .5, -1)))], rot=(20, 0, 6), gaze=(4, -12)); wind(r, t, 200, (-16, 16), (-10, 20), (0, 20), 16); spin(r, t, 14, 16, (-6, 24)); z = u / 1.55; cam((lerp(2.0, 1.0, z), lerp(-20, -22.5, z), 4.6), (-1.1, 3, 6.6), 32)
class L_:   # so he cuts the sledge in half
    d = (17.62, 19.25)
    def set(s, r): light_(r, 3.2, (-10, -9, 10)); cold(r); snow(r, (-60, 60), (-18, 120)); s.q = empty(r, (-4.6, -3.2, 0), (0, 0, 0))
    def act(s, r, u, t):
        c = ss(1.25, 1.5, u); w = .55 * math.sin(u * 15) * (1 - c); e = empty(r, (-9.2, -1.6, 2.4)); sledge(empty(e, (0, 0, 0)), 9.2, 1, 0); q = empty(r, (.16 + .5 * c, -1.6, 2.4 - .55 * c), (0, 9 * c, 0)); sledge(empty(q, (9.4, 0, 0), (0, 0, 180)), 9.2, 1, 0); lumps(r, [((-5.5, -1.6, 1.2), 3.0, 1), ((5.6, -1.6, 1.2), 3.0, 2), ((-3.6, -1.2, .9), 2.0, 3), ((7.5, -1.2, .9), 2.2, 4)])
        W_ = (-.15, -2.55 + w * .6, -3.1 - .25 * ss(0, 1.2, u)); m = empty(r, (.35, 1.5, 7.0), (12, 0, 2)); maw(m, M(F('effort', squint=.5, open=.06, lid_up=.35), F('wry', lid_up=.5, smile=.1, open=.15), c), u, (1.45,), arms=[((-1.6, -2.5, -3.35), (-1, .2, -.4)), (W_, (1, .3, -.5))], hands=[(FIST, aim((.0, -.7, -.6), (.3, .5, -1))), (GRIP, aim((-.1, -.8, -.45), (-1, 0, -.1)))], legs=[((-1.3, -.6, -7.0), (-.3, -1, .3)), ((1.3, -.6, -7.0), (.3, -1, .3))], bare=1, rot=(16, 0, 2), gaze=(0, -12))
        bpy.context.view_layer.update(); p = np.array(m.matrix_world @ Vector(W_)) + (-.05, -.55, -.35); k = empty(r, tuple(p), (-24, 0, 0)); beam(k, (0, .55, .1), (0, -.35, .1), .24, .34, flat_('sgrip', (.13, .065, .03), .5), 2, 6); n = 30; x = np.linspace(0, 1, n); V = np.concatenate([np.stack([0 * x + sx, -.3 - 2.4 * x, .22 - .10 * x], 1) for sx in (-.02, .02)] + [np.stack([0 * x + sx, -.3 - 2.4 * x, -.10 + .06 * (np.arange(n) % 2)], 1) for sx in (-.02, .02)]); i = np.arange(n - 1); obj('blade', V, np.concatenate([np.stack([i + a * n, i + 1 + a * n, i + 1 + b * n, i + b * n], 1) for a, b in ((0, 2), (3, 1), (1, 0))]), mat('steel', steelm), smooth=False, parent=k); R = np.random.RandomState(int(t * 30)); lumps(r, [], 'x'); many(r, 'dust', [(lambda v, f: (v + (.1 + R.normal(0, .25), -2.9 + R.normal(0, .35), 3.3 - R.uniform(0, 2.0)), f))(*block((.07,) * 3, i, 3, .01, 0)) for i in range(int(26 * (1 - c)) + 1)], flat_('sawd', (.62, .46, .25)))
        cam((lerp(2.4, 1.2, u / 1.6), lerp(-16.5, -14.8, u / 1.6), 7.4), (.1, 0, 4.9), 36)
class M_:   # and pulls it himself
    d = (19.25, 20.75)
    def set(s, r): light_(r, 3.2, (-8, -10, 9)); gold(r); snow(r, (-60, 60), (-18, 150))
    def act(s, r, u, t): trek(empty(r, (-7.0 - 2.6 * u, 4, 0), (0, 0, -72)), t, u, 0, gap=5.2, L=7.5, sail=1, rot=(-12, 0, 8)); wind(r, t, 200, (-20, 20), (-10, 20), (0, 18), -15); spin(r, t, 14, 18, (-4, 24), v=-5); cam((-1.2 - 2.3 * u, -28, 5.6), (-1.1 - 2.3 * u, 4, 6.4), 31)
class N_:   # the hut is a hundred and sixty kilometres away
    d = (20.75, 24.12)
    def set(s, r): light_(r, 3.0, (8, 14, 8)); gold(r); snow(r, (-260, 260), (-34, 520), (380, 420), a=1.6, H=lambda x, y: 9 * np.sin(x * .018 + 1) * np.clip((y - 120) / 200, 0, 1) - 6 * np.clip((y - 60) / 200, 0, 1) + 10 * np.clip((y - 260) / 200, 0, 1))
    def act(s, r, u, t):
        z = ss(0, 3.3, u); m = trek(empty(r, (0, 2, 0), (0, 0, 180)), t, u, 0, gap=5.2, L=7.5, sail=0); q = []
        for i in range(60): y = 16 + i * 1.5; q.append((lambda v, f: (v + (.5 * (-1) ** i, -y + 4, .12), f))(*block((.7, 1.1, .12), i, 4, .05, .02)))
        spin(r, t, 26, 40, (4, 90), .9, .45, 8, (2, 5)); wind(r, t, 200, (-24, 24), (-16, 30), (0, 26), 18, 1.4, .025); cam((lerp(3.5, 7, z), lerp(-24, -44, z), lerp(9, 31, z)), (0, lerp(18, 46, z), lerp(8, 1, z)), 32)
class O_:   # then the snow breaks
    d = (24.12, 25.28)
    def set(s, r): light_(r, 3.2, (-10, -8, 11)); cold(r); chasm(r, y0=-1.5, w=8)
    def act(s, r, u, t):
        k = max(0, u - .52); fall = 17 * k * k; R = np.random.RandomState(5); L = []
        for i in range(64): x_, y_ = R.uniform(-9, 9), R.uniform(-1.3, 6.3); kk = max(0, u - .42 - .035 * abs(x_)); L.append(((x_, y_, .15 - 17 * kk * kk + R.normal(0, .08)), R.uniform(1.3, 2.7), i))
        lumps(r, [q for q in L if q[0][2] > -38]); w_ = min(1, k * 5); lean = lerp(22, 2, w_); ph = t * 5.2; m = empty(r, (.2, 2.4, 10.1 - fall), (lean, 0, 0)); g = maw(m, M('effort', F('dread', open=.7, lid_up=1.15, brow_in=.2), w_), u, (), arms=[(V3((-1.6, -1.6, -4.4), (-2.7, -1.4, .9), w_), (-1, .3, -.3)), (V3((1.6, -1.6, -4.4), (2.7, -1.4, .9), w_), (1, .3, -.3))], hands=[(OP, turn(DH[0][1], aim((-.3, -.3, 1), (0, -1, 0)), w_)), (OP, turn(DH[1][1], aim((.3, -.3, 1), (0, -1, 0)), w_))], legs=[(plant(a, lean), h) for a, h in walk(ph)] if k <= 0 else [((-1.0, -1.4, -9.4), (0, -1, 0)), ((.9, .5, -9.8), (0, -1, 0))], harness=1, rot=(lerp(-16, 4, w_), 0, 0), gaze=(0, lerp(0, -12, w_)))
        q = empty(r, (.2, 14.0, 0), (0, 0, 90)); sledge(q, 7.5, 1, 1); bpy.context.view_layer.update(); a = np.array(m.matrix_world @ Vector((0, .95, -4.4))); rope(r, hang(a, (.2, 13.2, 1.1), .3) if a[2] > 1 else np.concatenate([hang(a, (.2, 6.4, .4), .0, 12), hang((.2, 6.4, .4), (.2, 13.2, 1.1), 0, 12)]), .08); spin(r, t, 8, 16, (10, 40)); cam((lerp(1.5, .6, u), lerp(-22, -19, u), lerp(10, 15, u)), (0, 2, lerp(6.2, 2.5, u)), 31)
RX = -1.28
def rig(r, t, z, top=14, xl=3.4, sw=0, mood='dread', arms=None, hands=None, legs=None, u=0, bl=(), yaw=0, rot=(-10, 0, 0), gaze=(0, 6), lumpy=1):
    """He hangs in the harness; the rope goes up to the sledge at the edge"""
    sx = .55 * math.sin(t * 1.9) * sw; m = empty(r, (sx, 0, z), (4, 2.0 * math.sin(t * 1.9) * sw, yaw + 9 * math.sin(t * 1.1) * sw)); g = maw(m, mood, u, bl, arms=arms or DOWN, hands=hands or DH, legs=legs or [((-.9, .2, -10.0), (0, -1, 0)), ((.8, .9, -9.7), (0, -1, 0))], harness=1, rot=rot, gaze=gaze); bpy.context.view_layer.update(); a0 = np.array(m.matrix_world @ Vector((-.25, -1.12, -4.2))); a = np.array(m.matrix_world @ Vector((RX, -1.15, -.3))); b = np.array((RX + .1, .3, top - .2)); kn = np.arange(top - 2.2, a[2], -2.6)
    P_ = np.concatenate([[a0, a0 * .6 + a * .4 + (0, -.25, 0), a], [a + (b - a) * q for q in np.linspace(.12, .97, 14)], [b, (RX + .2, .9, top + .45), (.2, 4.0, top + 1.0)]]); rope(r, P_, .085, [a + (b - a) * (q - a[2]) / (b[2] - a[2]) for q in kn]); return m
def edge_(r, top=14): q = empty(r, (.2, 4.6, top + .1), (0, 0, 90)); sledge(q, 7.5, 1, 1); ob('bridge', grid(*np.meshgrid(np.linspace(-6, 6, 60), np.linspace(1.0, 16, 70), indexing='ij'), top - .1 + .0 * np.zeros((60, 70))), SNOW, snowmat(), r); R = np.random.RandomState(1); lumps(r, [((R.uniform(-5.5, 5.5), R.uniform(.6, 1.9), top - .5 + R.normal(0, .25)), R.uniform(1.2, 2.2), i) for i in range(26)])
class P1:   # he hangs on a rope, over the dark
    d = (25.28, 27.2)
    def set(s, r): deep_(r, 14, 4.8, far=30); edge_(r)
    def act(s, r, u, t):
        k = ss(.9, 1.3, u); rig(r, t, 1.5 - .25 * math.exp(-u * 3) * math.cos(u * 14), sw=1, u=u, bl=(.85,), mood=M(F('dread', open=.35, lid_up=1.0), F('dread', open=.12, lid_up=.8), k), arms=[((RX - .12, -1.1, 1.75), (-1, .3, -.3)), ((RX + .55, -1.55, -2.2), (1, -.2, -.6))], hands=[(GR, aim((.15, -.15, 1), (1, .2, 0))), (GR, aim((-.95, .1, .35), (.0, 1, -.2)))], rot=(lerp(-18, 20, k), 0, lerp(0, 8, k)), gaze=(0, lerp(10, -16, k))); R = np.random.RandomState(2); lumps(r, [((R.uniform(-3.5, 3.5), R.uniform(-3, 6), 12 - R.uniform(0, 9) - 9 * u - 3 * u * u), R.uniform(.15, .55), i) for i in range(18)]); z = u / 1.9; cam((lerp(1.0, .3, z), lerp(-25, -27, z), lerp(3.0, 5.0, z)), (0, 0, lerp(1.0, -1.5, z)), 30)
def climb(u, r, t, z0, v, mood, **k):   # hand over hand
    ph = u * 5.2; a, b = math.sin(ph), -math.sin(ph); return rig(r, t, z0 + v * u + .18 * math.sin(ph * 2), sw=.35, u=u, mood=mood, arms=[((RX - .18, -1.0, 1.35 + .75 * a), (-1, .3, -.3)), ((RX + .42, -1.45, -1.55 + .55 * b), (1, -.3, -.6))], hands=[(GR, aim((.15, -.1, 1), (1, .2, 0))), (GR, aim((-.8, .0, .6), (0, 1, 0)))], legs=[((-.7, -1.3 - .5 * b, -8.7 + .6 * a), (-.2, -1, 0)), ((.7, -1.3 - .5 * a, -8.7 + .6 * b), (.2, -1, 0))], **k)
class Q_:   # he climbs to the edge
    d = (27.2, 28.45)
    def set(s, r): deep_(r, 14, 4.8, far=30); edge_(r)
    def act(s, r, u, t): climb(u, r, t, 6.2, 3.0, F('effort', squint=.55, open=.16, lid_up=.45), rot=(-24, 0, 0), gaze=(0, 12)); cam((2.2, -14.5, lerp(3.2, 6.2, u / 1.25)), (0, 0, lerp(6.6, 9.8, u / 1.25)), 36)
class R_:   # it breaks again
    d = (28.45, 29.58)
    def set(s, r): deep_(r, 14, 4.8, far=30); q = empty(r, (.2, 7.5, 14.1), (0, 0, 90)); sledge(q, 7.5, 1, 1); ob('bridge', grid(*np.meshgrid(np.linspace(-6, 6, 60), np.linspace(3.2, 16, 70), indexing='ij'), 13.9 + .0 * np.zeros((60, 70))), SNOW, snowmat(), r)
    def act(s, r, u, t):
        k = max(0, u - .28); R = np.random.RandomState(6); L = []
        for i in range(46): x, y = R.uniform(-4.5, 4.5), R.uniform(-.6, 4.0); dl = .03 * abs(x); kk = max(0, k - dl); L.append(((x * (1 + .5 * kk), y - 2.0 * kk, 13.7 + R.normal(0, .25) - 13 * kk * kk), R.uniform(.9, 2.1), i))
        lumps(r, L); w_ = min(1, k * 5); rig(r, t, 11.0 - 11 * max(0, k - .15) ** 2, sw=.2, u=u, mood=M(F('effort', open=.2, squint=.3, lid_up=.5), F('dread', open=.75, lid_up=1.15, brow_in=.2), w_), arms=[((RX - .18, -1.0, 1.5), (-1, .3, -.3)), (V3((1.5, -1.0, 2.1), (2.5, -1.5, 1.3), w_), (1, .3, -.3))], hands=[(GR, aim((.15, -.1, 1), (1, .2, 0))), (OP, aim((.1, -.1, 1), (0, 1, 0)))], rot=(lerp(-24, -8, w_), 0, 0), gaze=(0, 12)); cam((1.4, -15, lerp(8.2, 7.6, u)), (0, 0, lerp(10.8, 9.4, u)), 34)
class S_:   # he falls back
    d = (29.58, 30.36)
    def set(s, r): deep_(r, 14, 4.8, far=30); edge_(r)
    def act(s, r, u, t): z = 7.5 - min(9.0, 20 * u * u + 6 * u) + .5 * math.exp(-max(0, u - .5) * 8) * max(0, math.sin((u - .5) * 22)) * (u > .5); R = np.random.RandomState(8); rig(r, t, z, sw=.6, u=u, yaw=14, mood=F('dread', open=.8, lid_up=1.1, brow_in=.2), arms=[((-2.6, -1.3, 1.6), (-1, .2, -.3)), ((2.3, -1.6, 1.9), (1, .2, -.3))], hands=[(OP, aim((-.4, -.2, 1), (0, -1, 0))), (OP, aim((.4, -.2, 1), (0, -1, 0)))], legs=[((-1.6, -1.8, -8.8), (0, -1, 0)), ((1.2, .4, -9.6), (0, -1, 0))], rot=(-20, 0, 0), gaze=(0, 12)); lumps(r, [((R.uniform(-4, 4), R.uniform(-4, 5), 15 - R.uniform(0, 12) - 13 * u - 5 * u * u), R.uniform(.3, 1.2), i) for i in range(34)]); cam((.6, -24, 4.5), (0, 0, lerp(3.0, -1.5, ss(0, .5, u))), 31)
class T_:   # and he climbs again
    d = (30.36, 32.3)
    def set(s, r): light_(r, 3.2, (-9, -9, 10)); gold(r); chasm(r, y0=1.4, w=8.5); q = empty(r, (6.3, -3.2, 0), (0, 0, -12)); sledge(q, 7.5, 1, 1)
    def act(s, r, u, t):
        k = ss(0, .55, u); k2 = ss(.75, 1.35, u); z = lerp(-3.0, 1.9, k) + .9 * k2; m = empty(r, (0, lerp(2.9, 1.9, k) , z), (lerp(4, 34, k2), 0, lerp(-6, 2, k2))); lf = V3((-1.0, -1.9, 1.4), (-1.5, -2.5, -1.0), ss(.25, .6, u)); rt = V3((.9, -1.9, 1.9), (1.4, -2.9, -1.0), k2); maw(m, M(F('effort', squint=.7, open=.28, lid_up=.35), F('effort', squint=.25, open=.10, lid_up=.55), k2), u, (1.5,), arms=[(lf, (-1, .1, -.5)), (rt, (1, .1, -.5))], hands=[(OP, aim((-.1, -.9, .1), (0, .1, -1))), (OP, aim((.1, -.9, .1), (0, .1, -1)))], legs=LG, harness=1, rot=(lerp(-22, -36, k2), 0, 0), gaze=(0, 4)); rope(r, [(-.2, 1.2, min(.1, z - 3.2)), (.5, .2, .1), (2.6, -1.6, .25), (5.6, -3.1, 1.0)], .08); R = np.random.RandomState(4); lumps(r, [((R.uniform(-6, 6), 1.2 + R.normal(0, .3), -.35 + R.normal(0, .12)), R.uniform(.5, 1.1), i) for i in range(24) if 1]); wind(r, t, 110, (-14, 14), (-10, 14), (0, 14), 15); cam((lerp(-1.8, -.8, u / 1.9), lerp(-17, -15.2, u / 1.9), 7.0), (0, 0, lerp(-.2, .9, k2)), 42)
class U_:   # after a month alone, he reaches the hut
    d = (32.3, 34.6)
    def set(s, r): light_(r, 3.0, (-12, 4, 7)); gold(r); ocean(r, -220, 220, 118, 420, 0, .5, -14); snow(r, (-90, 90), (-20, 112), (300, 300), H=lambda x, y: -15 * ss_(4, 60, y)); hut(empty(r, (3, 66, -14.5), (0, 0, 16)), 0)
    def act(s, r, u, t): smoke(empty(r, (8.5, 64, 11.5)), t); k = ss(.9, 1.4, u); m = empty(r, (-3.4, lerp(-3.5, .5, u / 2.3), 10.0 + .1 * abs(math.sin(t * 5))), (lerp(16, 2, k), 0, 180)); maw(m, 'neutral', 0, (), arms=[(V3((-1.7, -.9, -4.9), (-2.3, -1.5, -4.0), k), (-.7, .7, -.3)), (V3((1.7, -.9, -4.9), (1.1, -1.8, .25), k), (.9, .3, -.3))], hands=[DH[0], (LO, turn(DH[1][1], aim((-.8, -.1, .5), (0, .3, -1)), k))], legs=walk(t * 5, 1.1 * (1 - k)), harness=1); cam((lerp(3.0, 1.0, u / 2.3), -22, lerp(12.5, 14.0, u / 2.3)), (.4, 20, lerp(5.5, 4.0, u / 2.3)), 32)
def ss_(a, b, x): q = np.clip((x - a) / (b - a), 0, 1); return q * q * (3 - 2 * q)
class V_:   # his ship had left
    d = (34.6, 35.55)
    def set(s, r): light_(r, 3.0, (-12, 6, 7)); gold(r); snow(r, (-70, 70), (-20, 26), (260, 180), H=lambda x, y: -14 * ss_(8, 26, y)); R = np.random.RandomState(3); lumps(r, [((R.uniform(-70, 70), R.uniform(60, 190), -9.6), R.uniform(3, 9), i) for i in range(40)], 'floe')
    def act(s, r, u, t): ocean(r, -140, 140, 22, 260, t, .5, -10.5); a = empty(r, (6 + 3 * u, 120, -8.6), (0, 0, 196)); a.scale = (.62,) * 3; aurora(a, t); m = empty(r, (-2.3, 1.5, 10.2), (4, 0, 184)); maw(m, 'neutral', arms=[DOWN[0], (V3((1.4, -2.3, -1.2), (2.4, -2.2, 1.3), .5 + .5 * math.sin(u * 7)), (1, .3, -.3))], hands=[DH[0], (OP, aim((.2, -.3, 1), (0, -1, 0)))], harness=1); wind(r, t, 80, (-14, 14), (-10, 14), (0, 14), 12); cam((1.2, -17.5, 11.8), (.9, 30, 3.5), 30)
class W_:   # that same day
    d = (35.55, 37.1)
    def set(s, r): light_(r, 3.2, (-9, -10, 7)); gold(r); snow(r, (-60, 60), (-16, 130))
    def act(s, r, u, t): k = ss(.35, .9, u); m = empty(r, (0, 0, 10.2), (lerp(0, 5, k), 0, -5)); maw(m, M(F('dread', open=.16, lid_up=.85), F('shame', lid_up=.35, smile=-.7), k), u, (.35, 1.15), arms=[((-1.7, -.8, -5), (-.7, .7, -.3)), ((1.7, -.8, -5), (.7, .7, -.3))], harness=1, rot=(lerp(-4, 9, k), 0, lerp(-6, 2, k)), gaze=(lerp(-6, 0, k), lerp(3, -9, k))); wind(r, t, 120, (-12, 12), (-9, 12), (3, 18), 13); cam((lerp(-1.6, -1.0, u / 1.5), lerp(-12.8, -11.2, u / 1.5), 9.9), (0, 0, lerp(9.0, 9.2, u / 1.5)), 36, 5, (0, -.6, 9.8))
MEN = ((MAW['who'], (.045, .03, .02), .30, (.12, .14, .20), 0), (MER['who'], (.34, .20, .08), .0, (.34, .10, .07), 0), (NIN['who'], (.12, .065, .03), .22, BURB, 1), (dict(nose=1.1, jaw=1.05, age=.5), (.05, .035, .025), .42, (.10, .19, .15), 0), (dict(nose=.9, jaw=.95, age=.2), (.42, .17, .05), .36, (.42, .33, .18), 0), (dict(nose=1.0, chin=1.1, age=.3), (.20, .12, .05), .0, BURB2, 1))
class X_:   # but six men had stayed, to look for him
    d = (37.1, 39.55)
    def set(s, r): light_(r, 3.3, (-10, -9, 9)); gold(r); snow(r, (-80, 80), (-22, 150)); hut(empty(r, (2, 62, -.3), (0, 0, 10)), 0)
    def act(s, r, u, t):
        smoke(empty(r, (7.5, 60, 26)), t)
        for i, (x, y) in enumerate(((-1.9, 0), (2.3, 1.5), (-5.6, 7), (.3, 8), (5.9, 9.5), (-2.9, 13.5))):
            w, hc, b, c, hd = MEN[i]; ph = t * 8.5 + i * 1.3; sw = math.sin(ph); yy = y + lerp(7, -2.5, ss(-.2, 2.45, u)); m = empty(r, (x, yy, 10.2 + .32 * abs(math.cos(ph))), (11, 0, -x * 1.2 + 4 * sw)); wv = i in (0, 4); man(m, dict(who=dict(w), hcol=hc, brd=(b, 900) if b else None, skin=(.64, .39, .28), iris=(.10, .17, .22), seed=20 + i), mo_(F('laugh', open=.30, squint=.25, lid_up=.6, smile=.8, brow_out=.12) if i % 2 == 0 else F('dread', open=.35, lid_up=.95, smile=.5, brow_in=.10), u, (.6 + .2 * i,)), [((-1.5, -1.2 + 1.2 * sw, -3.5), (-.7, .8, -.4)), ((2.0, -.9, 1.1 + .3 * math.sin(t * 9)), (1, .3, -.2)) if wv else ((1.5, -1.2 - 1.2 * sw, -3.5), (.7, .8, -.4))], [(FIST, aim((.1, -.8, .2), (1, 0, 0))), (OPEN, aim((.1, -.1, 1), (0, -1, 0))) if wv else (FIST, aim((-.1, -.8, .2), (-1, 0, 0)))], [(plant(a, 11), h) for a, h in walk(ph, 1.9, 1.3)], suit=c, hoodup=hd, bare=1, rot=(-9, 0, 0), dirt=.05, hood=hd)
        spin(r, t, 10, 18, (-8, 20)); cam((lerp(.8, -.4, u / 2.4), -23, 8.4), (0, 4, 8.2), 32)
class Y_:   # ten months later, a ship
    d = (39.55, 41.2)
    def set(s, r): light_(r, 3.2, (-12, -6, 9)); gold(r); R = np.random.RandomState(5); s.L = [((R.uniform(-60, 60), R.uniform(-4, 110), .1), R.uniform(2, 7), i) for i in range(46)]; lias_ = [icewall(empty(r, (50, 130, 20), (0, 0, -70)), -1, (-120, 90), (-95, 0), 0, 3, (300, 260), .8)]
    def act(s, r, u, t): ocean(r, -110, 110, -37, 200, t, .55); lumps(r, [((x, y, z + .2 * math.sin(t * 1.3 + i)), s_, i) for (x, y, z), s_, i in s.L if abs(x) > 9 or y > 60], 'floe'); aurora(empty(r, (3 - 3.2 * u, 30 - 1.5 * u, 1.3 + .3 * math.sin(t * 1.4)), (1.5 * math.sin(t * 1.2), 1.2 * math.sin(t), 24)), t); cam((lerp(-4, -2, u / 1.6), -44, 8.5), (-4.5, 30, 11.5), 31)
class Z_:   # took Douglas Mawson home
    d = (41.2, 44.0)
    def set(s, r):
        light_(r, 3.3, (-9, -11, 9), (1, .82, .58)); gold(r); PR.boards(r, -14, 14, -12, 9, 0) if 0 else box(r, (0, 2, -.3), (30, 16, .6), wood_('dkk', (.30, .19, .10))); W1 = wood_('railw', (.34, .20, .09)); beam(r, (-15, 5.6, 6.6), (15, 5.6, 6.6), .8, .45, W1, 2); [beam(r, (x, 5.6, 0), (x, 5.6, 6.4), .5, m=W1, seed=i, n=6) for i, x in enumerate((-9, -4.5, 0, 4.5, 9))]; beam(r, (-15, 5.7, 3.4), (15, 5.7, 3.4), .35, .2, W1, 3); rope(r, [(-9.5, 5.0, 7), (-3.0, 4.6, 26)], .12); rope(r, [(-6.5, 5.0, 7), (-2.6, 4.6, 26)], .12); rope(r, [(-3.5, 5.0, 7), (-2.2, 4.6, 26)], .12); [rope(r, [(-9.5 + 6.5 * q, 4.85, 7 + 19 * q), (-3.5 + 1.3 * q, 4.85, 7 + 19 * q)], .07) for q in np.linspace(.08, .8, 9)]
    def act(s, r, u, t):
        ro = .5 * math.sin(t * 1.3); g = empty(r, (0, 0, -3 + ro)); ocean(g, -110, 110, 12, 200, t, .5); k = ss(.55, 1.2, u); m = empty(r, (.35, 1.8, 10.25), (0, 0, lerp(-34, 2, k))); man(m, dict(MAW, brd=None, skin=(.66, .41, .29)), mo_(M(F('laugh', open=.06, smile=.25, lid_up=.6, squint=0), F('laugh', open=.10, smile=.85, lid_up=.55, squint=.16, brow_in=.04), k), u, (.45, 1.9)), [((-1.5, -.7, -5.0), (-.6, .7, -.3)), ((1.5, -.7, -5.0), (.6, .7, -.3))], [(REST, DH[0][1]), (REST, DH[1][1])], LG, suit=(.075, .085, .12), hoodup=0, bare=1, boots_=0, rot=(0, lerp(0, 3, k), lerp(-10, 0, k)), gaze=(lerp(-8, 0, k), 0), dirt=0, fat=.02, hood=0)
        R = np.random.RandomState(2)
        for i in range(5): x, y, z = R.uniform(-16, 16) + 2 * u, R.uniform(30, 60), R.uniform(17, 27); fl = 1.2 * math.sin(t * 6 + i * 2); obj('gull', *tubes(np.array([[(x - 2.2, y, z + fl), (x - .9, y, z + .4 * fl + .3), (x, y, z), (x + .9, y, z + .4 * fl + .3), (x + 2.2, y, z + fl)]]), np.array([[.02, .16, .22, .16, .02]]), 6), flat_('gull', (.80, .82, .84)), parent=r)
        z = ss(0, 2.6, u); cam((lerp(-1.2, .2, z), lerp(-16.5, -12.8, z), 9.8), (0, 0, lerp(8.0, 8.9, z)), 35)
SHOTS = [A, B, C, D, E_, F1, G, H_, I_, J, K_, L_, M_, N_, O_, P1, Q_, R_, S_, T_, U_, V_, W_, X_, Y_, Z_]
PAINT = 1   # film.py paints every picture over in oil
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
