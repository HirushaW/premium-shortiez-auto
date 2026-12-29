"""Locked in for forty days, London 1665, shot by shot. Facts: the Lord Mayor's orders of 1665 (red cross a foot long in the middle of the door, the printed 'Lord have mercy upon us' close over it, a watchman by day and one by night who keep the key, women searchers, the red wand three feet long, burials by night), Bills of Mortality (7,165 plague deaths in the worst week)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from london import *
from mathutils import Matrix
YOU = dict(who=dict(nose=1.05, age=.35, chin=1.05), hair=(1.75, .16, .034, 1500), hcol=(.050, .024, .011), cloth=(.060, .095, .135), hose=(.16, .14, .11), iris=(.10, .20, .26), seed=1, stubble=1800)
BRO = dict(who=dict(nose=.92, nosew=1.05, age=.15, jaw=.92, chin=.92), hair=(1.45, .22, .033, 1500), hcol=(.20, .105, .038), cloth=(.27, .155, .045), hose=(.12, .09, .06), iris=(.13, .20, .11), seed=2)
MUM = dict(who=dict(nose=.95, jaw=.82, chin=.85, age=1.15), coif=1, hair=None, cloth=(.17, .045, .042), skirt=1, iris=(.10, .17, .20), seed=3)
SIS = dict(who=dict(nose=.50, nosew=.80, jaw=.55, chin=.55, age=.0, fat=.32), coif=0, hair=(2.1, .07, .032, 1500), hcol=(.13, .062, .024), cloth=(.075, .125, .070), skirt=1, iris=(.12, .16, .08), seed=4)
DAY = dict(who=dict(nose=1.2, nosew=1.2, jaw=1.15, age=.8), hair=(1.5, .12, .034, 1300), hcol=(.030, .017, .010), brd=(.34, 1700, 5, 1, .018), cloth=(.105, .070, .042), hose=(.055, .045, .038), hat_=dict(c=(.030, .024, .020)), seed=5, iris=(.13, .10, .05))
NIGHT = dict(who=dict(nose=1.35, nosew=1.0, jaw=.95, age=1.25, chin=1.1), hair=(1.9, .10, .034, 1300), hcol=(.22, .20, .175), brd=(.16, 1500, 6, 1, .016), cloth=(.070, .030, .028), hose=(.05, .045, .045), hat_=dict(c=(.055, .034, .020), tall=1.45, brim=1.85), seed=6, iris=(.12, .20, .24))
OLD = dict(who=dict(nose=1.4, nosew=1.05, jaw=.95, age=2.1, chin=1.25, cheek=.8), coif=1, hair=None, hcol=(.34, .32, .29), cloth=(.055, .052, .062), skirt=1, iris=(.16, .20, .20), seed=7)
SIT = [((-.75, -2.3, -7.2), (0, -1, .9)), ((.75, -2.3, -7.2), (0, -1, .9))]; STAND = [((-.62, 0, -10.2), (0, -1, 0)), ((.62, 0, -10.2), (0, -1, 0))]
def world(c, k): w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (*c, 1); w[1].default_value = k
def bubo(g, p=(.40, -.10, -1.20), k=1.0):
    """The swelling under the jaw: the skin itself is pushed out and turns dark"""
    o = [o for o in g.children if o.name.startswith('head')][0]; me = o.data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); nn = np.empty(n * 3, np.float32); me.vertex_normals.foreach_get('vector', nn); nn = nn.reshape(-1, 3); d = np.linalg.norm((v - np.array(p)) / (.36, .36, .29), axis=1); w = np.exp(-d ** 2.6 * .9); out = unit(np.array(p) * (1, 1, 0)); v = v + (out * .46 * w[:, None] + nn * .05 * w[:, None]) * k; me.vertices.foreach_set('co', v.astype(np.float32).ravel()); a = me.color_attributes[0] if len(me.color_attributes) else me.attributes['Col']; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); q = np.clip(w * 1.15 + .10 * noise3(v, 9, 2) * w, 0, 1)[:, None]; core = np.clip((w - .45) / .4, 0, 1)[:, None]; c[:, :3] = c[:, :3] * (1 - .80 * q) + np.array((.42, .085, .075)) * .80 * q; c[:, :3] = c[:, :3] * (1 - .65 * core) + np.array((.17, .035, .060)) * .65 * core; a.data.foreach_set('color', c.ravel()); me.update()
def sweat(g, n=16, seed=1):
    o = [o for o in g.children if o.name.startswith('head')][0]; me = o.data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); R = np.random.RandomState(seed); w = mat('sweat', lambda: sweatm()); m = np.where((v[:, 1] < -.30) & (v[:, 2] > .30) & (v[:, 2] < .85) | (v[:, 1] < -.45) & (np.abs(v[:, 0]) > .36) & (v[:, 2] < -.05) & (v[:, 2] > -.6))[0]
    for i in R.choice(m, n): a, f = ico(R.uniform(.018, .034), 2); b = obj('drop', a * (1, .7, 1.25), f, w, parent=g); b.location = tuple(v[i])
def sweatm(): m = Mat('sweat', (.74, .47, .35), rough=.04, sss=.2); m.b.inputs['Coat Weight'].default_value = 1; return m.m
def inside(r, x=0, y=3.4, **kw): room(empty(r, (x, y, 0)), **kw)
class A:   # you live in London, and your brother
    d = (0, 3.20)
    def set(s, r):
        inside(r, .6); world((.10, .14, .22), .25); table(empty(r, (0, -3.0, 0)), 7.6, 3.0); stool(empty(r, (-1.75, .1, 0))); stool(empty(r, (1.75, .1, 0))); light('AREA', (6.5, 1.0, 11), (0, 0, 7), 420, (.42, .58, 1), 2).parent = r; w = empty(r, (-3.6, 3.15, 9.2)); lattice(w, 2.3, 2.8, 0)
        v, f = lathe([(.001, 0), (.85, 0), (1.05, .10), (1.12, .16), (1.06, .17), (.85, .07), (.001, .06)], 44); obj('plate', v + (1.75, -3.35, 4.37), f, mat('pewter', lambda: pewter()), parent=r); v, f = lathe([(.001, 0), (.34, 0), (.36, .06), (.30, .14), (.33, .5), (.30, .95), (.33, .98), (.27, .98), (.27, .2), (.001, .2)], 36); obj('mug', v + (-2.75, -3.0, 4.37), f, mat('pewter', lambda: pewter()), parent=r); v, f = ico(1, 5); v = v * (1 + .06 * noise3(v, 1.6, 2) + .02 * noise3(v, 6, 3))[:, None] * (.62, .46, .36); obj('bread', v + (1.75, -3.35, 4.72), f, mat('bread', breadm), parent=r)
    def act(s, r, u, t):
        k = ss(1.0, 1.5, u); k2 = ss(2.35, 2.8, u); candle(empty(r, (.05, -3.2, 4.37)), t, 1.25, 330)
        m = empty(r, (-1.75, .1, 7.62 + .02 * math.sin(t * 2.4)), (5, 0, 14)); londoner(m, blink(M(F('neutral', lid_up=.6), 'dread', k2 * .9), u, (.5, 2.05)), [((-1.25, -2.55, -3.05), (-1, .3, -.6)), ((1.0, -2.75, -3.05), (1, .3, -.6))], [(REST, aim((.7, -.8, -.05), (0, 0, -1))), (REST, aim((-.5, -.8, -.05), (0, 0, -1)))], SIT, headkw=dict(rot=(4, 0, lerp(8, 34, k)), gaze=(lerp(0, 9, ss(.8, 1.1, u)), -2)), **YOU)
        m = empty(r, (1.75, .1, 7.45 + .02 * math.sin(t * 2.1 + 1)), (6, 0, -12)); hw = V3((-.75, -2.7, -2.9), (.95, -1.25, -2.30), ss(1.9, 2.75, u)); g = londoner(m, blink(M(F('tired', brow_in=.10), 'dread', k2), u, (1.35,)), [((-1.05, -2.6, -2.9), (-1, .3, -.6)), (hw if u > 1.9 else (1.0, -2.7, -2.9), (1, .3, -.8))], [(REST, aim((.6, -.8, -.05), (0, 0, -1))), (REST, turn(aim((-.5, -.8, -.05), (0, 0, -1)), aim((-.25, .25, .95), (-.4, .9, -.2)), ss(1.9, 2.6, u)))], SIT, headkw=dict(rot=(8 - 6 * k2, -9 * k2, -6), gaze=(-2, -8 * (1 - k2))), **BRO); sweat(g, 12)
        cam((0, lerp(-15.8, -14.2, u / 3.2), 9.9), (0, 0, 7.35), 45, 2.2, (0, -1, 7.5))
def pewter(): m = Mat('pewter', (.40, .39, .37), rough=.36, metal=1); m.mul(m.ramp(m.noise(5, 5, .7), [(.36, (.5, .47, .43)), (.6, (1, 1, 1))])); m.bump(m.noise(16, 4), .25, .006); return m.m
def breadm(): m = Mat('bread', (.36, .19, .075), rough=.85); m.mul(m.ramp(m.noise(3, 6, .7), [(.32, (.45, .38, .32)), (.62, (1.25, 1.2, 1.1))])); m.bump(m.noise(9, 5, .7), .7, .04); return m.m
class B:   # a lump on his neck
    d = (3.20, 5.65)
    def set(s, r): inside(r, 0, 5); world((.10, .14, .22), .22); light('AREA', (5, 3, 11), (0, 0, 7.5), 300, (.42, .58, 1), 1.6).parent = r
    def act(s, r, u, t):
        k = ss(.1, .85, u); j = ss(1.0, 1.5, u); m = empty(r, (0, 0, 7.5), (0, 0, -24)); g = londoner(m, blink(M('dread', F('dread', open=.35), .35 * j), u, (.7, 2.0)), [((-1.6, -.8, -4.4), (-1, .4, -.5)), (V3((.98, -1.55, -2.55), (.86, -1.42, -2.32), k), (1, .3, -.9))], [(REST, aim((0, -.5, -1), (1, 0, 0))), (dict(curl=(.55, .60, .66, .72), thumb=.85), aim((-.42, .42, .80), (-.35, .85, -.35)))], SIT, headkw=dict(rot=(-6 * k, -15 * k, -14 * k), gaze=(12 * k, -8 * k)), **dict(BRO, band=0)); bubo(g); sweat(g, 20)
        candle(empty(r, (-2.6, -3.4, 4.6)), t, 1.3, 300, sh=.4); light('AREA', (2.0, -5.0, 7.6), (.3, 0, 6.8), 60 * flick(t), (1, .62, .34), 1.0).parent = r; cam((.75, lerp(-8.8, -6.0, ss(.5, 1.7, u)), lerp(7.0, 6.7, ss(.5, 1.7, u))), (.12, 0, lerp(7.05, 6.62, ss(.5, 1.7, u))), 47, 1.8, (.25, -.5, 6.4))
def darkin(r):   # nothing but darkness behind the door
    D = mat('dark', lambda: Mat('dark', (.008, .006, .005), rough=1).m); v, f = block((9, .3, 16), 1, 4, 0, .01); obj('bk', v + (0, 9, 7), f, D, parent=r); [obj('bk', *((lambda a: (a[0] + (x, 5, 7), a[1]))(block((.3, 9, 16), 1, 4, 0, .01))), D, parent=r) for x in (-4.3, 4.3)]; v, f = block((9, 9, .3), 1, 4, 0, .01); obj('bk', v + (0, 5, 12.6), f, D, parent=r); obj('bk', v + (0, 5, -.05), f, D, parent=r)
class C:   # they lock the door
    d = (5.65, 7.90)
    def set(s, r): world((.42, .50, .60), .60); light('SUN', (-12, -16, 20), (0, 0, 4), 2.4, (1, .88, .72), .15).parent = r; s.g = front(r, cross=0, paper=0, lock=0); darkin(r)
    def act(s, r, u, t):
        if u < .46: m = empty(r, (1.0 + .4 * ss(.05, .3, u), 2.3 + 4.2 * ss(.04, .32, u), 10.3), (3, 0, 6)); londoner(m, F('dread'), [((-1.5, -.8, -4.2), (-1, .4, -.5)), ((1.1, -1.9, -1.9), (1, .3, -.7))], [(REST, aim((0, -.4, -1), (1, 0, 0))), (OPEN, aim((0, -.1, 1), (0, -1, 0)))], STAND, headkw=dict(gaze=(-2, 0)), **YOU)
        s.g.rotation_euler[2] = math.radians(62 * (1 - ss(.06, .46, u)) + 1.2 * math.sin(max(0, u - .46) * 40) * math.exp(-max(0, u - .46) * 14) * (u > .46)); e = empty(s.g, (4.85, -.34, 4.55)); v, f = block((1.5, .12, .34), 8, 10, .04, .012); obj('hasp', v + (4.85, -.08, 4.35), f, ironm2(), parent=s.g)
        k = ss(.72, .95, u); op = 1 - ss(1.12, 1.24, u); tr = 1 + ss(1.35, 1.75, u); 
        if u > .45:
            e.location = V3((4.95, -2.6, 3.2), (4.85, -.34, 4.45), k); padlock(e, op, key=tr, s=1.0); kx = np.array(V3((4.95, -2.6, 3.2), (4.85, -.34, 4.45), k)) + (0, -.30, -.80); th = 78 * (tr - 1); q = empty(s.g, tuple(kx + (0, -2.10, 0)), (0, th * .8, 0)); v, f, c = P.hand(curl=(.62, .70, .74, .80), thumb=.92, spread=.03, side=1, h=.014, dirt=.7); h = empty(q); h.rotation_euler = aim((0, 1, .02), (-1, 0, 0)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=h); cloth_arm(q, (.0, -.38, -.02), (1.0, -3.6, -1.3), .34, .58, DAY['cloth']); v, f = lathe([(.30, .10), (.36, .12), (.44, -.08), (.47, -.42), (.41, -.44), (.33, -.05)], 40); obj('cuff', v, f, mat('band', lambda: cloth_mat('band', LINEN, 80, .25)), parent=empty(q, (0, -.42, -.02), (-90, 0, 0)))
        k = ss(.3, 1.05, u); cam((lerp(-.6, 1.2, k), lerp(-14.5, -8.4, k), lerp(9.2, 5.4, k)), (lerp(.35, 2.15, k), 0, lerp(8.6, 4.0, k)), 46, 2.8, V3((1, 1.4, 9.8), (2.2, -.6, 3.8), k))
class D:   # with all of you inside
    d = (7.90, 9.60)
    def set(s, r): inside(r, 0, 3.0, w=17); world((.10, .15, .26), .30); light('AREA', (6, -1, 12), (0, 0, 8), 330, (.42, .58, 1), 2).parent = r
    def act(s, r, u, t):
        k = ss(.05, 1.15, u); w = lerp(3.4, .02, k); sn = light('SUN', (1.5, -30, 15), (0, 0, 7), 5.0, (1, .86, .66), .01); sn.parent = r; B_ = mat('dark', lambda: Mat('dark', (.02, .016, .012)).m)
        for s_ in (-1, 1): v, f = block((30, .3, 40), 1, 4, 0, .01); obj('blk', v + (s_ * (15 + w) + .7, -19, 10), f, B_, parent=r)
        dr = ss(.5, 1.2, u); br = .02 * math.sin(t * 2.5)
        def p(x, y, z, a, who, mood, arms, hands, sc=1, **hk): m = empty(r, (x, y, z), (0, 0, a)); m.scale = (sc,) * 3; return londoner(m, blink(F(mood) if isinstance(mood, str) else mood, u, (.45 + .13 * abs(x),)), arms, hands, STAND, headkw=hk, **who)
        p(-2.25, .5, 10.6 + br, 8, YOU, M(F('neutral', lid_up=.7), 'dread', dr), [((-1.7, -.6, -4.4), (-1, .5, -.4)), ((1.3, -1.5, -3.5), (1, .4, -.5))], [(REST, aim((0, -.3, -1), (1, 0, 0))), (REST, aim((.6, -.7, -.2), (0, .2, -1)))], gaze=(0, 1))
        p(1.75, .7, 10.2 - br, -8, MUM, M('dread', F('dread', open=.4), .3 * dr), [((-.45, -1.45, -2.9), (-1, .4, -.6)), ((.45, -1.5, -2.8), (1, .4, -.6))], [(REST, aim((.55, -.1, .8), (.3, .9, .1))), (REST, aim((-.55, -.1, .8), (-.3, .9, .1)))], .97, gaze=(-2, 1))
        g = p(-.85, -2.0, 7.55, 10, BRO, F('tired', brow_in=.12, open=.1), [((-1.1, -1.7, -3.6), (-1, .4, -.5)), ((.95, -1.5, -2.6), (1, .3, -.9))], [(REST, aim((.5, -.8, -.3), (0, .3, -1))), (REST, aim((-.3, .3, .9), (-.4, .85, -.2)))], 1, rot=(4, -8, 0)) if 0 else p(-.72, -2.1, 9.4, 10, dict(BRO), F('tired', brow_in=.12, open=.1), [((-1.5, -.9, -4.2), (-1, .4, -.5)), ((.95, -1.35, -2.45), (1, .3, -.9))], [(REST, aim((0, -.4, -1), (1, 0, 0))), (REST, aim((-.3, .3, .9), (-.4, .85, -.2)))], .90, rot=(4, -8, 0)); bubo(g)
        p(1.35, -2.4, 8.0, -10, SIS, 'dread', [((-.5, -1.4, -3.3), (-1, .4, -.6)), ((.5, -1.4, -3.3), (1, .4, -.6))], [(REST, aim((.7, -.6, .1), (0, .5, -1))), (REST, aim((-.7, -.6, .1), (0, .5, -1)))], .76, gaze=(0, 6))
        cam((0, lerp(-16.8, -15.8, u / 1.7), 8.6), (0, 0, 7.5), 42, 2.8, (0, -1.6, 8.6))
def brush(par, tip, ax, red=1):
    b = empty(par, tuple(tip)); b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = Vector(tuple(unit(np.array(ax, float)))).to_track_quat('Z', 'X'); R = np.random.RandomState(1); n = 420; a = R.rand(n) * 6.283; q = np.sqrt(R.rand(n)); z = np.linspace(0, 1, 6); P_ = np.stack([np.cos(a)[:, None] * q[:, None] * (.10 + .15 * np.sin(z * 2.6)[None]), np.sin(a)[:, None] * q[:, None] * (.10 + .10 * np.sin(z * 2.6)[None]), .85 * z[None] + .10 * q[:, None] ** 2 * (1 - z[None])], 2); v, f = tubes(P_, np.full((n, 6), .013) * (1 - .4 * (1 - z)), 4); obj('hairs', v, f, mat('red', redm), parent=b)
    v, f = lathe([(.001, .74), (.20, .74), (.21, .80), (.21, 1.12), (.13, 1.22), (.001, 1.22)], 26); obj('bind', v, f, mat('rope', lambda: Mat('rope', (.26, .18, .10), rough=.9).m), parent=b); v, f = lathe([(.001, 1.15), (.12, 1.18), (.15, 1.8), (.10, 2.7), (.12, 3.4), (.001, 3.5)], 20); obj('handle', v, f, mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (9, 9, .7))), parent=b); return b
class E:   # a red cross on the door
    d = (9.60, 12.15)
    def set(s, r): world((.42, .50, .60), .62); light('SUN', (-13, -16, 21), (0, 0, 7), 2.6, (1, .88, .72), .12).parent = r; s.g = front(r, cross=0, paper=1, lock=1)
    def act(s, r, u, t):
        k1 = ss(.12, .85, u); k2 = ss(1.02, 1.62, u); k = .5 * k1 + .5 * k2; cx, cz = 2.6, 11.6 * .575; g = s.g; stroke(g, (cx, cz + 1.28), (cx, cz - 1.28), .26, k1, 1); stroke(g, (cx - .92, cz + .36), (cx + .92, cz + .36), .25, k2, 4, -.07); dr = ss(.8, 2.4, u); run_(g, cx + .08, cz - 1.25, .75 * dr); run_(g, cx - .12, cz - 1.25, .38 * dr, .04); run_(g, cx - .72, cz + .14, .50 * ss(1.2, 2.5, u), .042); run_(g, cx + .62, cz + .14, .30 * ss(1.6, 2.5, u), .038)
        a = np.array((cx, -.10, cz + 1.28 - 2.56 * k1)); b = np.array((cx - .92 + 1.84 * k2, -.12, cz + .36)); q = ss(.85, 1.02, u); tip = a * (1 - q) + b * q + np.array((0, -.6 * math.sin(math.pi * q), 0)); of = ss(1.65, 2.0, u); tip = tip + np.array((2.6, -2.0, -2.4)) * of; ax = unit(np.array((.42, -.80, -.30))); w = empty(g, (0, 0, 0)); brush(w, tip, ax)
        c = tip + ax * 1.75; h = empty(w, tuple(c + np.array((.50, -.62, -.62)))); hv, f, col = P.hand(curl=(.62, .66, .70, .74), thumb=.92, spread=.03, side=1, h=.014, dirt=.8); e = empty(h); fw = np.array((-.50, .62, .62)); e.rotation_euler = aim(tuple(fw), (-.55, -.65, .2)).to_euler(); obj('hand', hv, f, mat('skin', skin_mat), col, parent=e); cloth_arm(h, tuple(-unit(fw) * .38), tuple(-unit(fw) * .38 + np.array((1.5, -1.6, -3.4))), .33, .56, (.115, .10, .075))
        cam((-.9, lerp(-10.4, -9.4, u / 2.5), 7.6), (.25, 0, 7.05), 43, 2.8, (0, -.1, 7.2))
def watch(r, u, t, who, x, lan=0, mood='neutral', bl=(.7,), gz=0):
    m = empty(r, (x, -3.0, 10.62 + .02 * math.sin(t * 2)), (0, 0, 10 if x > 0 else -10)); rw = (-1.75, -1.35, -2.7); lw = (1.65, -1.35, -3.3) if lan else (1.6, -.45, -4.4); g = londoner(m, blink(mood, u, bl), [(rw, (-1, .5, -.6)), (lw, (1, .4, -.5))], [(GRIP, aim((.35, -.9, .1), (.9, .35, 0))), (FIST if lan else REST, aim((-.15, -1, -.1), (0, 0, -1)) if lan else aim((-.05, -.35, -1), (-1, 0, 0)))], STAND, headkw=dict(gaze=(gz, 0), rot=(2, 0, gz * .8)), **who); h = empty(r, tuple(np.array(m.location) + np.array((-1.25 if x > 0 else -1.6, -2.05, -10.6))), (0, 0, 20)); halberd(h, 14.4); return m, lw
class F1:   # one guard for the day
    d = (12.15, 13.97)
    def set(s, r): world((.42, .50, .60), .60); light('SUN', (-13, -18, 21), (0, 0, 7), 2.7, (1, .88, .72), .12).parent = r; front(r)
    def act(s, r, u, t): watch(r, u, t, DAY, 1.9, 0, blink(F('neutral', brow_in=-.04, brow_out=.0, smile=-.35), u, (.9,)), gz=8 * math.sin(u * 1.6)); cam((-.4, lerp(-20.5, -19.5, u / 1.8), 8.2), (.55, 0, 7.6), 40, 3.2, (2, -3, 9.6))
class F2:   # and one for the night
    d = (13.97, 14.90)
    def set(s, r): world((.05, .08, .17), .55); light('AREA', (-12, -14, 24), (0, 0, 7), 2600, (.36, .52, 1), 8).parent = r; front(r, lit=0)
    def act(s, r, u, t):
        m, lw = watch(r, u, t, NIGHT, 1.9, 1, F('neutral', brow_in=-.05, lid_up=.42, smile=-.45), (.45,), -5); lantern(empty(m, (lw[0] - .06, lw[1] - .42, lw[2] - 1.85), (0, 4 * math.sin(t * 2.3), 0)), 1.0, 1900 * flick(t)); light('AREA', (3.2, -10, 5.5), (2, -3, 9.6), 260 * flick(t), (1, .56, .26), 1.6).parent = r; cam((-.4, lerp(-19.5, -19.0, u), 8.2), (.55, 0, 7.6), 40, 3.2, (2, -3, 9.6))
def charcoal(): m = Mat('coal', (.012, .011, .010), rough=1); m.bump(m.noise(30, 4), .4, .01); return m.m
MARKS = [(-2.45 + i * .42 + (i // 5) * .28 - (i // 10) * 5.0 * 0, 10.2) for i in range(4)]
def tally(r, wipe, t):
    """Four strokes and one across, three groups in two rows; what the hand has passed is gone"""
    R = np.random.RandomState(3)
    for row in range(2):
        for grp in range(2):
            x0, z0 = -1.95 + grp * 2.1, 10.3 - row * 1.55
            for i in range(5):
                a, b = ((x0 + i * .34 + R.normal(0, .02), z0 + .5), (x0 + i * .34 + R.normal(0, .03), z0 - .5)) if i < 4 else ((x0 - .22, z0 - .30), (x0 + 1.26, z0 + .30)); q = np.linspace(0, 1, 40); pts = np.stack([a[0] + (b[0] - a[0]) * q + .015 * np.sin(q * 9 + i), 0 * q - .012, a[1] + (b[1] - a[1]) * q], 1); keep = pts[:, 0] > wipe + .10 * np.sin(pts[:, 2] * 7)
                if keep.sum() > 9: v, f = tubes(pts[keep][None], (.050 * (1 - .35 * q) * (1 + .22 * np.sin(q * 60 + i)))[keep][None], 8); obj('mark', v * (1, .5, 1), f, mat('coal', charcoal), parent=r)
def smudgem():
    m = Mat('smudge', (.035, .032, .03), rough=1); r = m.ramp(m.noise(1.3, 6, .75, stretch=(.35, 1, 2.2)), [(.40, (0,) * 3), (.72, (.62,) * 3)]); at = m.n.new('ShaderNodeAttribute'); at.attribute_name = 'Col'; x = m.n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; m.l.new(r, x.inputs[0]); m.l.new(at.outputs['Color'], x.inputs[1]); m.l.new(x.outputs[0], m.b.inputs['Alpha']); return m.m
class G:   # the count starts again
    d = (14.90, 18.40)
    def set(s, r): inside(r, 5.2, .28, w=19); world((.10, .15, .25), .32); light('AREA', (-6, -8, 12), (0, 0, 8.6), 620, (.50, .64, 1), 2).parent = r; light('AREA', (5, -7, 6), (0, -1, 8), 620, (1, .62, .34), 1.4).parent = r
    def act(s, r, u, t):
        k = ss(1.95, 3.0, u); wx = lerp(-2.9, 2.5, k); y = 0 if u > 1.90 else 1; tally(r, wx if k > 0 else -9, t)
        if k > 0: n = 60; x = np.linspace(-2.5, max(-2.49, wx), n); z = np.linspace(8.0, 10.95, 30); X, Z = np.meshgrid(x, z, indexing='ij'); i = np.arange(n * 30).reshape(n, 30); q = np.clip((X + 2.5) / .6, 0, 1) * np.clip((max(-2.49, wx) - X) / .25 + .3, 0, 1) * np.clip((1.40 - np.abs(Z - 9.5) + .22 * np.sin(X * 3) + .12 * np.sin(X * 7 + 1)) / .55, 0, 1); obj('smudge', np.stack([X, 0 * X - .008, Z], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), mat('smudge', smudgem), np.repeat(q.reshape(-1, 1), 3, 1), parent=r)
        ap = ss(1.5, 1.95, u)
        if ap > 0: p = np.array((lerp(-6, -2.75, ap) if k == 0 else wx - .1, -.42, 9.5 + .45 * math.sin(k * 11))); h = empty(r, tuple(p + np.array((-.75, -.12, -.35)))); v, f, c = P.hand(curl=(.08, .05, .07, .12), thumb=.15, spread=.10, side=1, h=.014, dirt=.8); e = empty(h); e.rotation_euler = aim((.88, .10, .46), (0, 1, 0)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=e); cloth_arm(h, (-.34, -.03, -.18), (-3.6, -1.0, -1.6), .33, .56, YOU['cloth'])
        c_ = math.exp(-((u - .75) / .10) ** 2) + math.exp(-((u - 1.05) / .10) ** 2); m = empty(r, (.75, -3.4, 7.05 - .10 * c_ + .02 * math.sin(t * 3)), (7 + 7 * c_, 0, -8)); m.scale = (.80,) * 3; g = londoner(m, M(blink(F('tired', brow_in=.13, open=.10, lid_up=.35), u, (.4, 1.7, 2.6)), F('gag', open=.45), min(1, c_)), [((-1.25, -1.5, -3.9), (-1, .4, -.5)), (V3((.75, -1.45, -2.6), (.34, -1.35, -1.55), ss(.3, .6, u) * (1 - ss(1.5, 1.9, u))), (1, .3, -.9))], [(REST, aim((.4, -.5, -.9), (.6, .6, 0))), (dict(curl=(.62, .66, .70, .74), thumb=.75), aim((-.75, .1, .55), (-.2, .95, .1)))], SIT, headkw=dict(rot=(6 + 5 * c_, 5, -4), gaze=(0, -5)), **SIS); sweat(g, 22, 4); bubo(g, (-.40, .0, -1.30), .8)
        cam((-.1, lerp(-13.4, -12.2, u / 3.5), 8.6), (0, 0, 8.25), 45, 2.8, (0, -1.6, 8.6))
def blanket(r, xe, hand, k):
    """A wool blanket over the body; its edge is at xe and hangs from her hand"""
    def bod(x, y): hd = 1.42 * np.exp(-(((x + 1.95) / .85) ** 2 + ((y + 3.1) / .75) ** 2) ** 1.5 * .8); ch = 1.62 * np.exp(-(np.abs(y + 3.1) / 1.72) ** 4) * np.clip((x + 1.5) / .8, 0, 1) ** .6; return np.maximum(hd, ch)
    n, m_ = 120, 90; a = np.linspace(0, 1, n); y = np.linspace(-5.35, -.9, m_); A_, Y = np.meshgrid(a, y, indexing='ij'); X = xe + (8.5 - xe) * A_; Z = 3.72 + bod(X, Y) + .05 * np.sin(X * 3.1 + Y * 2) + .04 * np.sin(Y * 5 + 2 * np.sin(X * 1.7)); L = k * np.exp(-((X - xe) / 1.0) ** 2) * np.exp(-((Y - hand[1]) / .95) ** 2); Z = Z + (hand[2] - Z) * np.clip(L, 0, 1); X = X - .15 * L; dr = np.clip(-(Y + 4.75) / .25, 0, 9); Z = np.where(Y < -4.75, Z - (dr ** 1.2) * 1.4, Z) + .035 * noise3(np.stack([X, Y, 0 * X], 2).reshape(-1, 3), 1.6, 3).reshape(X.shape); Y = np.where(Y < -4.75, -4.75 - .12 * np.tanh(dr) + .10 * np.sin(X * 4), Y); i = np.arange(n * m_).reshape(n, m_); o = obj('blanket', np.stack([X, Y, Z], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), mat('blk', lambda: cloth_mat('blk', (.16, .075, .045), 30, .5)), parent=r); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .09
class H:   # the searcher
    d = (18.40, 22.90)
    def set(s, r):
        inside(r, 0, 4); world((.10, .15, .25), .30); light('AREA', (-6, -9, 13), (0, -2, 7), 520, (.50, .64, 1), 2).parent = r; W = mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (.7, 9, 9))); beam(r, (-3.6, -5.0, 2.1), (9, -5.0, 2.1),   .35, 1.1, W, 1, 24); beam(r, (-3.7, -5.0, 0), (-3.7, -5.0, 7.0), .5, m=W, seed=2, n=14); beam(r, (-3.7, -1.0, 0), (-3.7, -1.0, 7.0), .5, m=W, seed=3, n=14); beam(r, (-3.7, -5, 5.6), (-3.7, -1, 5.6), .22, 2.0, W, 4, 14); v, f = block((12.4, 4.0, 1.1), 6, 30, .3, .06); obj('matt', v + (2.6, -3.0, 2.95), f, mat('sheet', lambda: cloth_mat('sheet', (.52, .47, .38), 34, .35)), parent=r); v, f = block((1.9, 3.0, .8), 7, 24, .36, .10); obj('pill', v + (-2.45, -3.0, 3.75), f, mat('sheet', lambda: cloth_mat('sheet', (.52, .47, .38), 34, .35)), parent=r)
    def act(s, r, u, t):
        k = ss(1.35, 2.5, u); PALE = (.40, .35, .29); b = empty(r, (-1.05, -3.1, 4.15)); b.rotation_euler = Matrix(((0, 0, -1), (1, 0, 0), (0, -1, 0))).to_euler(); dead = F('neutral', lid_up=.0, lid_lo=.0, open=0, smile=-.2, brow_in=.03); g = londoner(b, dead, [((-.7, .35, -4.9), (0, 1, 0)), ((.7, .35, -4.9), (0, 1, 0))], [(REST, aim((0, 0, -1), (1, 0, 0))), (REST, aim((0, 0, -1), (-1, 0, 0)))], [((-.6, 0, -10), (0, -1, 0)), ((.6, 0, -10), (0, -1, 0))], headkw=dict(rot=(-4, 0, -58)), **dict(BRO, cloth=(.24, .22, .19), skin=PALE, band=0, cuffs=0, buttons=0)); bubo(g)
        ln = ss(.2, 1.4, u); hx = lerp(-2.7, .75, k); hz = 4.95 + .85 * math.sin(math.pi * min(1, k)) + .35 * k; hy = -2.6; m = empty(r, (.55, .9 - .25 * ln, 10.0 + .02 * math.sin(t * 2)), (lerp(8, 20, ln), 0, 6)); mi = m.rotation_euler.to_matrix().transposed(); lo = lambda p: tuple(mi @ Vector(tuple(np.array(p) - np.array(m.location)))); lh = lo((hx, hy, hz)); sx = np.array((2.55, -2.3, 6.4))
        g = londoner(m, blink(M(F('neutral', brow_in=-.03, smile=-.4, lid_up=.45), F('disgust', open=0), .55 * ss(2.4, 2.9, u) * (1 - ss(3.7, 4.2, u))), u, (.8, 3.1)), [(lh, (-1, .3, -.6)), (lo(sx), (1, .4, -.6))], [(dict(curl=(.58, .62, .66, .7), thumb=.9), aim((-.1, -.6, -.7), (0, .6, -.8))), (GRIP, aim((-.35, -.9, .1), (-.9, .35, 0)))], STAND, headkw=dict(rot=(14, 0, -10 * ln), gaze=(-5, -9)), **OLD); blanket(r, hx - .1, (hx, hy - .25, hz - .55), ss(.9, 1.35, u)); q = sx + np.array((-.32, -.55, .1)); beam(r, tuple(q + (.10, 0, -2.4)), tuple(q + (-.15, -.1, 3.9)), .17, m=mat('red', redm), n=20); candle(empty(r, (3.05, -3.4, 4.6)), t, 1.2, 330) if 0 else light('AREA', (4.5, -8, 6.5), (0, -2, 7), 420 * flick(t), (1, .60, .32), 1.2)
        cam((-.2, lerp(-18.0, -16.4, u / 4.5), 9.6), (-.15, -1.5, 7.3), 45, 3.0, (0, -2, 8))
def silver(): m = Mat('silver', (.62, .60, .55), rough=.32, metal=1); m.mul(m.ramp(m.noise(7, 6, .7), [(.36, (.25, .22, .18)), (.56, (1, 1, 1))])); m.bump(m.noise(20, 4), .4, .006); return m.m
class I:   # paid for every one
    d = (22.90, 24.75)
    def set(s, r):
        for i in range(8): beam(r, (-7 + i * 1.9, -9, -1.75), (-7 + i * 1.9, 9, -1.75), 1.86, .4, mat('wood%d' % (i % 2), lambda: wood_mat('t%d' % i, ((.10, .055, .03), (.075, .042, .024))[i % 2])), i, 20)
        light('AREA', (-3.4, 2.5, 4.6), (0, 0, 0), 260, (1, .62, .32), .9).parent = r; light('AREA', (4, -1, 5), (0, 0, 0), 110, (.5, .66, 1), 2).parent = r; light('AREA', (0, 6, 3), (0, 0, 0), 90, (1, .8, .6), 2).parent = r
    def act(s, r, u, t):
        cl = ss(1.45, 1.8, u); m = empty(r, (.12, -1.05, .05 * math.sin(u * 3)), (0, 4 * math.sin(u * 1.4), 0)); v, f, c = P.hand(curl=(.20 + .16 * cl, .16 + .18 * cl, .18 + .18 * cl, .24 + .18 * cl), thumb=.05 + .35 * cl, spread=.13, side=-1, h=.013, dirt=.8); q = empty(m); q.rotation_euler = aim((0, 1, .12), (0, 0, 1)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=q); cloth_arm(m, (0, -.42, -.05), (.1, -3.3, -.2), .31, .50, OLD['cloth']); v, f = lathe([(.30, .10), (.36, .12), (.42, -.08), (.45, -.42), (.40, -.44), (.33, -.05)], 40); obj('cuff', v, f, mat('band', lambda: cloth_mat('band', LINEN, 80, .25)), parent=empty(m, (0, -.46, -.05), (-90, 0, 0)))
        for i, (a, (x, y)) in enumerate(zip([.05, .30, .55, 1.12], [(-.15, .28), (.08, .42), (-.09, .52), (.03, .28)])):
            k = min(1, max(0, (u - a) / .22))
            if k <= 0: continue
            z = .21 + .026 * i + 2.6 * (1 - k * k); g = empty(m, (x, y, z + .03 * y), (lerp(200, 6 * math.sin(i * 2), k), 7 * math.cos(i * 3), i * 77)); g.scale = (1.25,) * 3; v, f = lathe([(0, .012), (.105, .012), (.112, .020), (.128, .020), (.135, .008), (.130, -.012), (0, -.012)], 36, .006, i); S = mat('silver', silver); obj('coin', v, f, S, parent=g)
            for a_ in (0, 90): v, f = block((.236, .013, .012), 1, 9, .004, .001); obj('cross', v + (0, 0, .015), f, S, parent=empty(g, (0, 0, 0), (0, 0, a_)))
        cam((.05, -1.7, 4.0), (.05, -.42, 0), 62, 2.4, (0, .35, .15))
class J:   # your medicine: tobacco
    d = (24.75, 29.45)
    def set(s, r): bpy.context.scene.cycles.transparent_max_bounces = 96; inside(r, 0, 5.0); world((.10, .14, .24), .30); light('AREA', (5.5, 3.2, 12), (0, 0, 8), 460, (.42, .58, 1), 1.6).parent = r; light('AREA', (-4.6, -7, 9.0), (0, 0, 8), 420, (1, .64, .36), 1.8).parent = r; w = empty(r, (2.9, 4.8, 10)); lattice(w, 2.6, 3.4, 0)
    def act(s, r, u, t):
        dr = ss(.5, .9, u) * (1 - ss(1.5, 1.8, u)); out = ss(1.95, 2.2, u) * (1 - ss(3.6, 4.0, u)); co = sum(math.exp(-((u - a) / .09) ** 2) for a in (4.02, 4.32)); mo = M(F('neutral', smile=.05, brow_in=.05), F('neutral', pout=.8, wide=-.12, brow_in=.02, lid_up=.35), max(dr, out * .9)); mo = blink(M(mo, F('disgust', open=.3), min(1, co)), u, (.4, 2.9)); m = empty(r, (0, 0, 7.8 + .02 * math.sin(t * 2) - .06 * co), (3 + 5 * co, 0, -5)); lw = np.array((1.02, -2.62, -1.28)); hr = (2 + 4 * co, 3, 6)
        g = londoner(m, mo, [((-1.2, -1.7, -4.4), (-1, .4, -.5)), (tuple(lw + (.10, .05, -.35)), (1, .3, -.9))], [(REST, aim((.6, -.7, -.3), (0, .3, -1))), (dict(curl=(.42, .50, .58, .66), thumb=.70), aim((-.30, -.30, .90), (-.80, .50, -.1)))], SIT, headkw=dict(rot=hr, gaze=(0, -3 - 5 * dr)), **YOU)
        p = empty(g, (.10, -.86, -.62), (-6, 0, 22)); pipe(p, 2.05); b = Matrix.Rotation(0, 3, 'Z')
        for i in range(26):   # smoke: from the mouth when you breathe out, and a thin thread from the bowl
            a = 1.98 + i * .068; q = u - a
            if 0 < q < 2.6: puff(r, (-.05 + .16 * math.sin(i * 2.4) * q - 1.25 * q ** .8, -1.05 - 1.5 * (1 - math.exp(-q * 1.8)), 6.78 - .10 * q + .55 * q ** 1.8), .08 + .33 * q ** .7, .55 * math.exp(-q * .9) * min(1, q * 8), i, t)
        for i in range(44):
            q = (u + 3 - i * .095) % 4.18
            if q < 2.4: puff(r, (.95 + .10 * math.sin(q * 3 + i) - .10 * q, -2.75, 7.75 + 1.25 * q), .06 + .10 * q, .30 * math.exp(-q * 1.0) * min(1, q * 6), 40 + i, t)
        cam((-.3, lerp(-12.6, -11.4, u / 4.7), 7.9), (.05, 0, 7.25), 47, 2.2, (0, -.8, 7.6))
class K:   # the city is killing its dogs and cats
    d = (29.45, 32.55)
    def set(s, r): world((.42, .50, .60), .55); s.k = 0; front(r)
    def act(s, r, u, t):
        light('SUN', (-3.4, -30, 17), (0, 0, 2.5), 3.4, (1, .82, .60), .02).parent = r; k = ss(1.4, 2.5, u); sc = empty(r, (lerp(-15, -3.4, k), -21, 10.6), (0, 0, 180)); w = math.sin(u * 7) * (1 - ss(2.3, 2.6, u)); o = londoner(sc, 'neutral', [((-1.9, -1.4, -2.9), (-1, .4, -.5)), ((1.6, -.8, -4.2), (1, .4, -.5))], [(GRIP, aim((0, -1, .1), (0, 0, -1))), (REST, aim((0, -.3, -1), (-1, 0, 0)))], [((-.6, -1.2 * w, -10.2), (0, -1, 0)), ((.6, 1.2 * w, -10.2), (0, -1, 0))], **DAY); beam(empty(sc, (-1.9, -1.9, -2.7), (0, -28, 0)), (0, 0, -.8), (0, 0, 4.2), .34, m=mat('oak', oak), n=10)
        fr = ss(1.7, 2.2, u); dog(empty(r, (-1.35, -4.6, 0), (0, 0, 10)), .2 + .6 * fr, (lerp(16, -14, fr) + 3 * math.sin(t * 2), 8 * math.sin(u * 2.2) * (1 - fr) - 6 * fr)); cat(empty(r, (1.45, -4.3, 0), (0, 0, -16)), (lerp(-12, 10, fr), -4 * fr), .8 * fr)
        cam((0, lerp(-15.6, -14.2, u / 3.1), 3.4), (0, -4, 2.5), 45, 3.2, (0, -5, 2.4))
class L_:   # the very animals that catch the rats
    d = (32.55, 35.05)
    def set(s, r): world((.10, .15, .27), .5); light('AREA', (-9, -11, 14), (0, -3, 0), 1700, (.44, .60, 1), 5).parent = r; light('AREA', (7, -9, 5), (0, -4, 1), 760, (1, .60, .32), 1.4).parent = r; light('AREA', (-5, -13, 7), (0, -5, .5), 520, (.62, .72, 1), 2).parent = r; front(r)
    def act(s, r, u, t):
        for i, (dl, x0, y0, x1, y1, v, sc) in enumerate(((-.35, 6.5, -4.6, -8, -5.4, 5.0, 1.0), (-.15, 6.5, -6.3, -8, -6.9, 5.6, 1.12), (.25, 7, -5.4, -8, -6.2, 5.2, .92), (.55, 6.5, -7.6, -8, -8.3, 5.4, 1.05), (.80, 7, -4.4, -8, -4.9, 5.7, .95), (1.05, 6.5, -6.6, -8, -7.5, 5.0, 1.1), (1.35, 7, -5.6, -8, -5.8, 5.5, 1.0), (-.75, 6.5, -5.4, -8, -6.4, 4.6, 1.0))):
            q = (u - dl) * v; a, b = np.array((x0, y0)), np.array((x1, y1)); n = np.linalg.norm(b - a)
            if 0 < q < n: p = a + (b - a) * q / n; an = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90; z = .10; e = empty(r, (p[0], p[1], z + .16 + .06 * abs(math.sin(q * 3))), (0, 0, an + 7 * math.sin(q * 1.6 + i))); e.scale = (1.0 * sc,) * 3; rat(e, u * 1.0, i)
        k = ss(1.35, 1.8, u); e = empty(r, (.9, -1.45, .50), (0, 0, lerp(30, 12, k))); e.scale = (1.15,) * 3; rat(e, 0, 3, 0)
        cam((lerp(.6, -.3, u / 2.5), -11.8, 3.0), (0, -4.2, .95), 40, 3.4, (0, -5.4, .6))
class M_:   # bring out your dead
    d = (35.05, 38.55)
    def set(s, r): street(r, 1); light('AREA', (9, 30, 34), (0, 0, 8), 30000, (.36, .52, 1), 12).parent = r; light('AREA', (-12, -16, 18), (0, 0, 7), 3600, (.50, .60, 1), 8).parent = r
    def act(s, r, u, t):
        y = 5.5 - 1.75 * u; ph = t * 3.6; w = math.sin(ph); b = .10 * abs(math.cos(ph)); h = empty(r, (1.9, y + .2, 0), (0, 0, -7)); horse(h, t, ph); cart(empty(h, (0, 5.7, 0)), -y / 3.05 * 57.3, 5); m = empty(r, (-1.55, y - 6.6, 10.62 + b), (2, 1.2 * w, 4)); LG = lambda k: ((k * .5, -1.2 * w * -k, -10.22 - b + .7 * max(0, -math.cos(ph) * k)), (0, -1, 0)); rg = 26 * math.sin(t * 9) * (.35 + .65 * ss(.9, 1.2, u)); lw = (1.55, -1.7, -3.1); rw = (-1.35, -1.95, -1.25); cl = ss(1.95, 2.2, u) * (1 - ss(3.0, 3.3, u)); g = londoner(m, blink(M(F('tired'), F('dread', open=.42 + .16 * math.sin(t * 13), brow_in=.05, squint=.2, lid_up=.5), cl), u, (.8, 1.6)), [(rw, (-1, .4, -.8)), (lw, (1, .5, -.6))], [(FIST, aim((-.05, -.55, .85), (.95, 0, 0))), (FIST, aim((.1, -1, -.1), (0, 0, -1)))], [LG(-1), LG(1)], headkw=dict(rot=(1 - 6 * cl, 0, 2)), **dict(NIGHT, cloth=(.085, .070, .055)))
        e = empty(m, (rw[0] + .05, rw[1] - .30, rw[2] + .45), (0, 0, 0)); handbell(e, 180 - 180 + rg); lantern(empty(m, (lw[0] + .06, lw[1] - .42, lw[2] - 1.85), (5 * w, 4 * math.sin(t * 2.2), 0)), 1.0, 2100 * flick(t)); light('AREA', (-6, y - 17, 8), (0, y - 6, 8), 900, (1, .60, .32), 3).parent = r; light('AREA', (7, y - 4, 13), (1.5, y + 7, 5), 900, (1, .62, .36), 2.5).parent = r; cam((lerp(-.9, -.2, u / 3.5), -21.0, 8.8), (-.15, 0, 7.3), 39, 3.4, (-1.4, y - 7, 9))
class N:   # more than seven thousand in one week
    d = (38.55, 42.30)
    def set(s, r):
        world((.055, .085, .19), .55); land(r, 260, 300, lambda p: .5 * noise3(p, .25, 2) + .18 * noise3(p, .9, 4) - .0 * p[:, 0], 200, mat('soil', soilm), 'field').location = (0, 120, -.5); light('AREA', (-40, 60, 60), (0, 40, 0), 90000, (.56, .66, 1), 20).parent = r; light('AREA', (6, -22, 20), (0, 6, 0), 3600, (.60, .68, 1), 8).parent = r; R = np.random.RandomState(5); SH = []
        for i in range(4): o = shroud(empty(r, (0, -400, 0)), i % 3 + .1 * i, 1); SH.append([c for c in o.parent.children])
        for a in range(26):
            for x in range(-13, 14):
                y = a * 13.2; 
                if abs(x) * 3.0 > 11 + y * .42: continue
                e = empty(r, (x * 3.0 + R.normal(0, .10), y + R.normal(0, .25), .10 + R.uniform(-.05, .1)), (0, R.normal(0, 3), R.normal(0, 2.2)))
                for c in SH[R.randint(4)]: q = bpy.data.objects.new('sh', c.data); bpy.context.collection.objects.link(q); q.parent = e
        sk = Mat('nsky', (0, 0, 0)); g = sk.n.new('ShaderNodeMapRange'); x = sk.n.new('ShaderNodeSeparateXYZ'); sk.l.new(sk.tc.outputs['Object'], x.inputs[0]); sk.l.new(x.outputs[2], g.inputs[0]); g.inputs[1].default_value = -5; g.inputs[2].default_value = 170; sk.l.new(sk.ramp(g.outputs[0], [(.02, (.16, .20, .33)), (.3, (.05, .08, .19)), (.9, (.012, .020, .06))]), sk.b.inputs['Emission Color']); sk.b.inputs['Emission Strength'].default_value = .42; o = obj('sky', np.array([(-400, 0, -60), (400, 0, -60), (400, 0, 300), (-400, 0, 300)], float), np.array([[0, 1, 2, 3]]), sk.m, parent=r); o.location = (0, 262, 0); o.visible_diffuse = o.visible_glossy = False
    def act(s, r, u, t):
        for i, (x, y) in enumerate(((-7.5, 11.6), (10.5, 24.8), (-13.5, 38.0), (15, 64.4), (-18, 90))): lantern(empty(r, (x, y, .3)), 1.5, (2600, 4200, 6000, 12000, 16000)[i] * flick(t + i))
        cam((0, lerp(-9, -15, ss(0, 3.75, u)), lerp(7.5, 15.5, ss(0, 3.75, u))), (0, lerp(16, 34, ss(0, 3.75, u)), 0), 34, 6, (0, 18, 1))
class O:   # one morning they open the door
    d = (42.30, 46.80)
    def set(s, r): world((.45, .52, .62), .60); light('SUN', (-9, -20, 17), (0, 0, 7), 2.8, (1, .82, .60), .12).parent = r; s.g = front(r, lock=0, runs=1); darkin(r)
    def act(s, r, u, t):
        s.g.rotation_euler[2] = math.radians(74 * ss(1.0, 2.15, u)); k = ss(2.35, 3.3, u); hk = ss(2.15, 2.5, u); m = empty(r, (lerp(1.7, .85, k), lerp(4.2, 1.35, k), 10.25 + .02 * math.sin(t * 2)), (6, 0, lerp(-24, -6, k))); mi = m.rotation_euler.to_matrix().transposed(); lo = lambda p: tuple(mi @ Vector(tuple(np.array(p) - np.array(m.location)))); hd = lo((2.42, -.25 + .5 * (1 - hk), 8.1)); PALE = (.44, .30, .225); sq = ss(3.05, 3.35, u) * (1 - ss(3.7, 4.2, u)); g = londoner(m, blink(M(F('tired', brow_in=.12, lid_up=.45), F('tired', brow_in=.10, squint=.7, lid_up=.12), sq), u, (3.0, 4.05)), [((-1.6, -.6, -4.4), (-1, .4, -.5)), (hd if hk > 0 and k > .25 else (1.3, -1.6, -2.6), (1, .3, -.7))], [(REST, aim((0, -.4, -1), (1, 0, 0))), (dict(curl=(.35, .38, .42, .46), thumb=.3), aim((.25, -.55, .75), (.95, .1, -.2)))], STAND, headkw=dict(rot=(4, -4 * k, 4), gaze=(0, 1)), **dict(YOU, skin=PALE, who=dict(YOU['who'], age=.9, cheek=.8), brd=(.22, 1500, 5, 1, .016)))
        cam((lerp(-.3, .25, ss(2, 4.4, u)), lerp(-17.5, -9.2, ss(1.6, 4.4, u)), lerp(7.6, 10.1, ss(1.6, 4.4, u))), (lerp(0, .75, ss(1.6, 4.4, u)), 0, lerp(7.4, 9.7, ss(1.6, 4.4, u))), 45, 2.6, V3((0, 0, 7.4), (.8, .5, 10.1), ss(1.6, 3.2, u)))
SHOTS = [A, B, C, D, E, F1, F2, G, H, I, J, K, L_, M_, N, O]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
