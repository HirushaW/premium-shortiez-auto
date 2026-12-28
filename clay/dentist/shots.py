"""Your dentist 14,000 years ago, shot by shot. Facts: Oxilia 2015 (Villabruna, lower right third molar), Oxilia 2017 (Fredian, two worn upper front teeth), Coppa 2006 (Mehrgarh, small drilled holes in molars), Mutin 2025 (Mehrgarh about 7,000 years old)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from stone import *
# you: about 25, brown skin and light eyes, as the DNA of that time suggests. Your dentist: older, grey in the beard
YOU = dict(who=dict(nose=1.0, nosew=1.1, age=.35, chin=1.0, swell=1.0), skin=(.40, .195, .115), iris=(.10, .24, .36), hair=(1.75, .20, .034, 1350), hcol=(.022, .013, .009), brd=(.11, 2300, 5, 0, .0072), cloth=(.23, .135, .07), furc=(.20, .125, .07), seed=1)
DOC = dict(who=dict(nose=1.28, nosew=1.2, age=1.35, chin=1.1, jaw=1.1), skin=(.36, .175, .10), iris=(.14, .20, .20), hair=(2.3, .26, .037, 1350), hcol=(.13, .108, .09), brd=(1.0, 1700, 6, 1, .027), cloth=(.13, .08, .05), furc=(.055, .040, .030), seed=2)
def cave(r, seed=3, k=1, back=5.5, sky=1):
    cliff(empty(r, (0, back, -11)), 30, 24, seed, 1.1, over=5); 
    for s in (-1, 1): cliff(empty(r, (s * 9.5, 0, -11), (0, 0, -s * 72)), 24, 24, seed + 2 + s, 1.2, over=3)
    light('AREA', (6, -7, 7), (0, 0, -1), 520 * k, (.40, .56, 1), 4).parent = r
def firelight(r, p, t, e, size=.7): l = light('AREA', p, (0, 0, -1), e * flick(t), (1, .50, .20), size); l.parent = r
PAIN = F('disgust', brow_in=.13, brow_out=-.06, sneer=.35, lid_up=.36, squint=.5, open=.10, wide=.10)
class A:   # your tooth is rotting
    d = (0, 1.40)
    def set(s, r): cave(r); s.w = 0
    def act(s, r, u, t):
        k = ss(-.4, .7, u); q = .5 + .5 * math.sin(u * 4.2); mood = M(M(PAIN, F('dread', open=.22, lid_up=.8), ss(.75, 1.25, u)), 'effort', .25 * q); m = empty(r, (.1, 0, .03 * math.sin(u * 3)), (5, 0, 8))
        g = caveman(m, blink(mood, u, (.55,)), [((-.86, -.92, -2.22), (-1, .35, -.7)), ((1.5, -1.0, -4.6), (1, .4, -.5))], [(dict(curl=(.22, .20, .24, .30), thumb=.25, spread=.05, dirt=.6), aim((.02, .20, 1), (.95, .35, -.1))), (REST, aim((-.4, -1, -.2), (0, 0, -1)))], headkw=dict(rot=(6 + 3 * q, -11 - 2 * q, 9 - 4 * k), gaze=(-4 + 10 * ss(.7, .95, u), 4)), **YOU)
        firelight(r, (-4.6, -5.5, -2.6), t, 780, 1.4); light('AREA', (3.6, 3.0, 3.4), (0, 0, -.4), 420, (.45, .60, 1), 1.2).parent = r; cam((.1, lerp(-9.6, -8.7, u / 1.5), -.55), (0, 0, -1.15), 47, 1.6, (0, -.8, 0))
def valley(p):
    r_ = np.hypot(p[:, 0] * .9, p[:, 1] - 190); y = p[:, 1]; a = np.clip((y - 60) / 150, 0, 1); n = 1 - np.abs(noise3(p, .030, 2)); n2 = 1 - np.abs(noise3(p, .075, 5)); n3 = 1 - np.abs(noise3(p, .21, 8)); return -34 + a ** 1.3 * (44 + 62 * n ** 2 + 24 * n2 ** 2 + 6 * n3) * (.55 + .45 * np.clip(np.abs(p[:, 0] + 14) / 70, 0, 1)) + 1.4 * noise3(p, .09, 3)
def alpm():
    m = Mat('alp', rough=.95); g = m.n.new('ShaderNodeNewGeometry'); x = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(g.outputs['Normal'], x.inputs[0]); y = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(m.tc.outputs['Object'], y.inputs[0]); z = m.n.new('ShaderNodeMapRange'); z.inputs[1].default_value = -14; z.inputs[2].default_value = 22; m.l.new(y.outputs[2], z.inputs[0]); mu = m.n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; m.l.new(z.outputs[0], mu.inputs[0]); m.l.new(m.ramp(x.outputs[2], [(.42, (0, 0, 0)), (.66, (1, 1, 1))]), mu.inputs[1])
    mx = m.n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; m.l.new(mu.outputs[0], mx.inputs[0]); m.l.new(m.ramp(m.noise(.09, 6, .7), [(.35, (.045, .050, .030)), (.62, (.13, .11, .085))]), mx.inputs[6]); mx.inputs[7].default_value = (.80, .86, .95, 1); m.color(mx.outputs[2]); m.bump(m.noise(.35, 5, .7), .6, .8); return m.m
class B:   # fourteen thousand years ago: the shelter over the valley
    d = (1.40, 3.16)
    def set(s, r):
        w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (.10, .17, .33, 1); w[1].default_value = .55
        land(r, 420, 330, valley, 330, mat('alp', alpm), 'alps').location = (0, 175, 0); light('SUN', (-60, 40, 60), (0, 160, 0), 1.7, (1, .62, .42), .05).parent = r
        sk = Mat('sky', (0, 0, 0), rough=1); g = sk.n.new('ShaderNodeMapRange'); x = sk.n.new('ShaderNodeSeparateXYZ'); sk.l.new(sk.tc.outputs['Object'], x.inputs[0]); sk.l.new(x.outputs[2], g.inputs[0]); g.inputs[1].default_value = 0; g.inputs[2].default_value = 190; sk.l.new(sk.ramp(g.outputs[0], [(.12, (1.0, .50, .26)), (.34, (.50, .42, .55)), (.75, (.075, .13, .32))]), sk.b.inputs['Emission Color']); sk.b.inputs['Emission Strength'].default_value = .75; o = obj('sky', np.array([(-400, 0, -60), (400, 0, -60), (400, 0, 300), (-400, 0, 300)], float), np.array([[0, 1, 2, 3]]), sk.m, parent=r); o.location = (0, 338, 0); o.visible_diffuse = o.visible_glossy = False
        # the mouth of the shelter: ground, side walls and roof as one arch of rock
        floor(empty(r, (0, 0, -10.6)), 60, 34, 5, 110, .22)
        def arch():
            n, k = 220, 60; a = np.linspace(-.35, np.pi + .35, n); y = np.linspace(0, 1, k); A_, Y_ = np.meshgrid(a, y, indexing='ij'); rx = 13.5 + 7 * (1 - Y_) ** 2; rz = 15.5 + 5 * (1 - Y_) ** 2; p = np.stack([(rx * np.cos(A_)).ravel(), (-14 + 25 * Y_).ravel(), (-11 + rz * np.sin(A_)).ravel()], 1); nn = np.stack([np.cos(A_).ravel(), 0 * A_.ravel(), np.sin(A_).ravel()], 1); p = p + nn * (1.5 * noise3(p, .22, 1) + .75 * noise3(p, .62, 3) + .30 * noise3(p, 1.7, 5))[:, None]; i = np.arange(n * k).reshape(n, k); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); return p, f
        v, f = arch(); obj('arch', v, f, mat('rock', rockm), parent=r); v, f = lathe([(11.5, 0), (90, 1.5)], 90); v = v * (1, 1, 1); q = v.copy(); q[:, 1] = v[:, 2]; q[:, 2] = v[:, 1]; q = q + np.c_[noise3(q, .3, 1), 0 * q[:, 0], noise3(q, .3, 2)] * 1.6 * (np.arange(len(q)) < 90)[:, None]; obj('face', q * (1.18, 1, 1.35) + (0, 11, -11), f, mat('rock', rockm), parent=r)
        rk, f = block((3.6, 3.0, 2.6), 4, 14, .5, .25); o = obj('seat', rk, f, mat('rock', rockm), parent=r); o.location = (4.2, .8, -9.6)
    def act(s, r, u, t):
        fire(empty(r, (-.4, 0, -10.5)), t, 1.75, 5200); m = empty(r, (4.2, .5, -3.35), (9, 0, -62)); q = .5 + .5 * math.sin(u * 3)
        caveman(m, PAIN, [((-.86, -.95, -2.25), (-1, .35, -.7)), ((1.3, -2.2, -4.7), (1, .4, -.5))], [(dict(curl=(.22, .20, .24, .30), thumb=.25, spread=.05), aim((.02, .20, 1), (.95, .35, -.1))), (REST, aim((0, -1, -.3), (0, 0, -1)))], legs=[((-1.0, -3.3, -7.1), (0, -1, .9)), ((1.0, -3.0, -7.1), (0, -1, .9))], headkw=dict(rot=(10 + 3 * q, -10, 0)), body=dict(skirt=1), **YOU)
        w = u * 1.0; ph = t * 4.2; b = .14 * abs(math.cos(ph)); m = empty(r, (-5.6 + w * 1.5, 1.6 - .2 * w, .05 + b), (6, 1.5 * math.sin(ph), 74)); L = lambda k: ((k * .5, -1.3 * math.sin(ph) * -k, -10.2 - b + .8 * max(0, -math.cos(ph) * k)), (0, -1, 0))
        caveman(m, 'neutral', [((-1.5, -1.4 + .5 * math.sin(ph), -4.0), (-1, .5, -.5)), ((1.45, -2.0, -2.9), (1, .5, -.5))], [(REST, aim((0, -.4, -1), (1, 0, 0))), (GRIP, aim((-.3, -1, .1), (-1, 0, 0)))], legs=[L(-1), L(1)], headkw=dict(rot=(8, 0, 0)), **DOC)
        cam((.5, -30 + 1.6 * u, -5.4), (0, 0, -4.2), 41, None)
def lean(r, t, u, grin, bl, k=1, tilt=0, reach=0, wag=0, m0=None, beck=0):
    """The dentist, seen from the patient's place: he leans over you with the stone in his hand"""
    m = m0 or empty(r, (0, .2, 0), (20, 0, 4)); rw = (-1.55 + .55 * reach, -2.75 - .5 * reach, -1.95 + .15 * math.sin(u * 2.6) + wag); e = aim((.35, -.35, .85), (.75, -.25, -.35)); gr = dict(curl=(.52, .66, .74, .80), thumb=.98, dirt=.9)
    g = caveman(m, bl, [(rw, (-1, .5, -.8)), (V3((1.7, -1.6, -3.9), (1.45, -2.55, -2.75), beck), (1, .5, -.6))], [(gr, e), (dict(REST, dirt=.9, curl=tuple(lerp(a, .30 + .32 * (.5 + .5 * math.sin(u * 6.5 - i * .35)), beck) for i, a in enumerate(REST['curl']))), turn(aim((-.2, -1, .1), (0, .1, -1)), aim((-.25, -.75, .55), (-.2, .45, .85)), beck))], headkw=dict(rot=(13 + 3 * tilt, -7 * tilt, 5), gaze=(-1, -9)), **DOC)
    h = empty(m, rw); h.rotation_euler = e.to_euler(); return m, h
class C:   # and this is your dentist
    d = (3.16, 5.42)
    def set(s, r): cave(r, 6, .9, 7)
    def act(s, r, u, t):
        k = ss(-.2, .8, u); g = ss(.75, 1.2, u); mood = blink(M(F('neutral', lid_up=.7, brow_in=-.02), F('laugh', open=.24, squint=.35, lid_up=.5, wide=.35, smile=.95), g), u, (.6, 1.9)); m = empty(r, (0, lerp(1.6, .2, k), lerp(.4, 0, k)), (lerp(10, 19, k), 0, 4)); m, h = lean(r, t, u, g, mood, tilt=g, m0=m)
        b = empty(h, (-.03, -.42, .62), (62, 0, 0)); blade(b, 1.25, .115, .075); firelight(r, (-4.8, -5.2, -4.6), t, 900, 1.5); light('AREA', (3.4, 3.6, 4), (0, 0, 0), 520, (.45, .60, 1), 1.4).parent = r; cam((.25, -9.3, -3.9), (0, -.6, -1.55), 45, 1.7, (0, -1.0, 0))
class D:   # no drill, no injection: only this
    d = (5.42, 9.42)
    def set(s, r): 
        floor(empty(r, (0, 0, -3.1)), 14, 14, 9, 70, .15); light('AREA', (-3.6, 1.6, 4.0), (0, 0, 0), 230, (1, .56, .26), 1).parent = r; light('AREA', (3.8, 1.5, 4.4), (0, 0, 0), 150, (.46, .62, 1), 1.6).parent = r; light('AREA', (0, 5, 2.2), (0, 0, 0), 60, (1, .75, .5), 1.4).parent = r
    def act(s, r, u, t):
        sh = math.sin(u * 12) * .5 * (ss(.25, .4, u) * (1 - ss(.6, .8, u)) + ss(.9, 1.05, u) * (1 - ss(1.3, 1.5, u))); la = 2.10; k = u - la; hit = math.exp(-max(k, 0) * 9) * math.sin(max(k, 0) * 26) if k > 0 else 0; m = empty(r, (.10 + .12 * sh, -1.05, .04 * math.sin(u * 3) - .09 * hit), (0, 5 * math.sin(u * 1.4) + 7 * sh, 0)); cl = .05 * ss(0, .3, k) + .02 * math.sin(u * 2.2)
        v, f, c = P.hand(curl=tuple(a + cl for a in (.10, .07, .10, .17)), thumb=.06 + cl, spread=.13, side=-1, h=.013, dirt=.8, skin=DOC['skin']); q = empty(m); q.rotation_euler = aim((0, 1, .12), (0, 0, 1)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=q)
        cloth_arm(m, (0, -.42, -.05), (.1, -3.3, -.2), .30, .50, (.13, .08, .05)); pelt_cuff(m); q = min(1, max(0, (k + .26) / .26))
        if q > 0: e = empty(m, (-.16, .02, .195 + 3.0 * (1 - q * q) + .05 * abs(hit)), (lerp(-84 + 150, -84, q), 0, -13 + 40 * (1 - q))); blade(e, 1.02, .088, .062)
        l = light('AREA', (lerp(-2.4, 2.2, ss(2.3, 3.9, u)), 2.2, 2.0), (0, .4, .2), 55, (1, .93, .82), .3); l.parent = r
        cam((.05, -1.8 + .12 * u / 4, 4.3), (.05, -.38, 0), 62, 2.4, (0, .35, .15))
def pelt_cuff(m):
    def go():
        t = np.linspace(0, 2 * np.pi, 16); f = P.Field([-.7, -1.1, -.8], [.7, -.1, .7], .035); f.add(f.path([(.33 * np.sin(q), -.50, -.05 + .33 * np.cos(q)) for q in t], [.11] * 16), .05, (0, 0, 0)); v, q, _ = f.mesh(); return (v, q), pelt(v, q, lambda s: np.hypot(s[:, 0], s[:, 2] + .05) > .30, 2600, .17, .008, 4, (0, .5, -.3))
    (v, f), (a, b) = geo('cuff', go); M_ = mat('fur', lambda: fur_mat(DOC['furc'])); obj('cuff', v, f, M_, parent=m); obj('cufffur', a, b, M_, parent=m)
CAV = (.02, .06, .585, .36, .62)   # 5.8 x 3.6 mm on a crown 11 mm long
SCR = tuple((a, -.15 - .04 * (i % 3), -.36 - .07 * (i % 4), (.16, -.10, .05, -.20, .12)[i % 5], .012 + .005 * (i % 3)) for i, a in enumerate(np.linspace(.30, 2.85, 17)))
def rot(par, lev, t):
    """What is left of the rotten part: soft brown crumbs in the hole, lower and lower"""
    n = 70; q = np.linspace(-1, 1, n); x, y = np.meshgrid(q, q, indexing='ij'); p = np.stack([x.ravel() * .66, y.ravel() * .46, 0 * x.ravel()], 1); p[:, 2] = lerp(-.66, -.13, lev) + (.10 * np.abs(noise3(p, 7, 2)) + .05 * noise3(p, 17, 4) + .02 * noise3(p, 41, 5)) - .10 * (x ** 2 + y ** 2).ravel(); i = np.arange(n * n).reshape(n, n); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); o = np.hypot(x, y).ravel() < 1.02; f = f[o[f].all(1)]; ob = obj('rot', p, f, mat('rotm', rotm), parent=par); ob.location = (CAV[0], CAV[1], 0)
def rotm(): m = Mat('rot', (.085, .040, .016), rough=.42); m.mul(m.ramp(m.noise(5, 6, .7), [(.32, (.35, .30, .26)), (.66, (1.9, 1.7, 1.3))])); m.bump(m.noise(12, 5, .75), .8, .03); return m.m
def crumb(par, p, s, i): v, f = ico(1, 3); v = v * s * (1 + .34 * noise3(v, 1.9, i) + .12 * noise3(v, 5, i))[:, None] * (1, .8, .7); o = obj('crumb', v, f, mat('rotm', rotm), parent=par); o.location = p; o.rotation_euler = (i, i * 2.1, i * .7)
def jaw(r, cav=1):
    """Lower right back teeth, seen from the front of the mouth: second molar, then the bad third one"""
    T = mat('tooth', toothm); ys = [-4.55, -2.22, 0]; G = mat('gum', gumm)
    for i, y in enumerate(ys): v, f, c = molar(11 + i, (1.06, 1.06), CAV if i == 2 and cav else None, wear=.55, h=.026 if i < 2 else .018); o = obj('molar', v, f, T, c, parent=r); o.location = (0, y, (.10, .05, 0)[i]); o.rotation_euler = (.03 * i, .04 - .03 * i, 3.14 * (i % 2) * 0)
    v, f, c = gumrow(ys, 1.10, 1.05, back=1.3, key='jaw'); obj('gum', v, f, G, c, parent=r)
    v, f = ico(1, 5); v = v * (1 + .03 * noise3(v, 2.3, 3) + .012 * noise3(v, 6, 4))[:, None]; o = obj('tongue', v * (2.5, 7, 1.9), f, mat('tongue', tonguem), parent=r); o.location = (4.45, -3.2, -2.1); o.rotation_euler = (0, -.1, .06)
    v, f = ico(1, 5); v = v * (1 + .05 * noise3(v, 2.0, 7) + .02 * noise3(v, 5, 5))[:, None]; o = obj('cheek', v * (2.3, 8, 5), f, G, np.tile((.46, .13, .11), (len(v), 1)), parent=r); o.location = (-4.5, -1.5, -.6)
    v, f = ico(1, 5); v = v * (1 + .04 * noise3(v, 2.2, 9))[:, None]; f = f[(v[f][:, :, 1] > .02).all(1)]; o = obj('throat', v * (8, 5, 7), f, G, np.tile((.24, .05, .045), (len(v), 1)), parent=r); o.location = (1, 3.4, 0)
def mouthlight(r, k=1): bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value = (.016, .004, .004, 1); light('AREA', (-2.6, -7.5, 6.5), (0, 0, -.2), 620 * k, (1, .74, .48), 1.6).parent = r; light('AREA', (3.4, -2.0, 6.0), (0, 0, -.3), 230 * k, (.70, .80, 1), 1.2).parent = r; light('AREA', (0, 2.6, 4.5), (0, 0, 0), 120 * k, (1, .60, .45), 1).parent = r
class E:   # into the hole, and scrape
    d = (9.42, 13.12)
    def set(s, r): jaw(r); mouthlight(r)
    def act(s, r, u, t):
        dn = ss(.25, 1.35, u); sc = ss(1.75, 2.0, u) * (1 - ss(3.45, 3.7, u)); w = math.sin((u - 1.85) * 7.6); lev = 1 - .80 * ss(1.85, 3.5, u); rot(r, lev, t); push = .05 * math.sin(u * 17) * ss(1.2, 1.4, u) * (1 - ss(1.6, 1.75, u))
        tip = np.array((CAV[0] + .30 * w * sc, CAV[1] + .02 + .07 * math.cos(u * 9) * sc, lerp(1.9, -.20 - .22 * (1 - lev), dn) + push + .05 * abs(w) * sc)); ax = unit(np.array((-.80 + .16 * w * sc, -.42, .80))); L = 10.5; b = empty(r, tuple(tip + ax * L)); b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = Vector(tuple(-ax)).to_track_quat('Z', 'X') @ Quaternion((0, 0, 1), 1.0); blade(b, L, .62, .42, 3, mat('flint', lambda: flintm(.6)))
        R = np.random.RandomState(5)   # crumbs come out with every stroke and land on the teeth
        for i in range(26):
            t0 = 1.95 + i * .062; q = u - t0; a = R.uniform(-.5, 3.6); sp = R.uniform(.9, 2.0); vz = R.uniform(1.9, 3.1); s_ = R.uniform(.035, .10); x0, y0 = CAV[0] + R.uniform(-.3, .3), CAV[1] + R.uniform(-.15, .15)
            if q <= 0: continue
            x, y, z = x0 + sp * math.cos(a) * q, y0 - abs(sp * math.sin(a)) * q * .8, -.15 + vz * q - 4.6 * q * q; fl = -.02 if abs(x) < .85 and (abs(y) < .85 or abs(y + 2.2) < .85) else -1.15
            if q > .2 and z < fl: qq = (vz + math.sqrt(max(vz * vz + 4 * 4.6 * (-.15 - fl), 0))) / 9.2; x, y, z = x0 + sp * math.cos(a) * qq, y0 - abs(sp * math.sin(a)) * qq * .8, fl + s_ * .4
            crumb(r, (x, y, z), s_, i)
        q = ss(0, 3.6, u); cam((lerp(.55, .35, q), lerp(-6.9, -5.6, q), lerp(6.0, 5.5, q)), (0, lerp(-.55, -.25, q), -.25), 46, 3.2, (0, 0, 0))
class G:   # and you feel all of it
    d = (13.12, 15.05)
    def set(s, r): cave(r, 3, .8)
    def act(s, r, u, t):
        k = ss(.15, .55, u); sh = math.sin(u * 31) * .012 * k; mood = M(F('gag', open=.35, lid_up=.03), F('dread', open=1.0, lid_up=1.0, brow_in=.15, wide=.30, smile=-.55, squint=.2), k); mood = M(mood, F('gag', open=.85, wide=.35, lid_up=.0, squint=1), ss(1.0, 1.25, u) * .9); m = empty(r, (sh * 3, 0, sh), (-9, 0, 5))
        g = caveman(m, mood, [((-1.55, -1.6, -3.7), (-1, .4, -.5)), ((1.55, -1.6, -3.7), (1, .4, -.5))], [(dict(FIST, dirt=.6), aim((.2, -.3, 1), (.2, 1, 0))), (dict(FIST, dirt=.6), aim((-.2, -.3, 1), (-.2, 1, 0)))], headkw=dict(rot=(-13 - 4 * k, 5 + sh * 60, -6), gaze=(-18 * k, -10 * k)), **dict(YOU))
        for sd, w, fw, pl, kw, b in ((1, (1.02, -1.02, .62), (-.86, -.10, .10), (.1, 1, -.45), dict(curl=(.20, .18, .20, .26), thumb=.2, spread=.14, dirt=.9), (5.2, -1.6, 2.6)), (-1, (-1.32, -2.25, -.30), (.62, .48, -.40), (.40, .25, -.85), dict(curl=(.42, .58, .66, .72), thumb=.95, dirt=.9), (-5.2, -3.4, .6))):
            v, f, c = P.hand(side=sd, skin=DOC['skin'], **kw); e = empty(r, w); e.rotation_euler = aim(fw, pl).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=e); d_ = unit(np.array(b) - np.array(w)); cloth_arm(r, tuple(np.array(w) + d_ * .35), b, .30, .52, (.13, .08, .05)); 
            if sd < 0: a_, b_ = np.array((-1.12, -2.45, -.62)), np.array((-.12, -1.45, -.66)); q = empty(r, tuple(a_)); q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = Vector(tuple(b_ - a_)).to_track_quat('Z', 'X'); blade(q, 1.35, .11, .075)
        for i in range(9): R = np.random.RandomState(i); c_ = (u * 1.5 + R.rand()) % 1; v, f = ico(.022, 2); obj('sweat', v * (1, 1, 1.4) + (R.uniform(-.7, .7), -.92 + .3 * abs(R.uniform(-.7, .7)), .55 - .5 * R.rand() - .1 * c_), f, mat('sweat', sweatm), parent=m) if 0 else None
        firelight(r, (-4.2, -6.5, -2.4), t, 1100, 1.4); light("AREA", (2.2, -8.0, 1.0), (0, -.8, -.2), 260, (1, .72, .46), 1.6).parent = r; light('AREA', (3.6, 3.0, 3.4), (0, 0, -.4), 420, (.45, .60, 1), 1.2).parent = r; cam((.1, lerp(-10.2, -9.2, u / 2), -.5), (0, 0, -.62), 46, 1.7, (0, -.8, 0))
class H0:   # the tooth was found, in Italy
    d = (15.05, 17.62)
    def set(s, r):
        w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (.35, .45, .60, 1); w[1].default_value = .35; light('SUN', (-14, -8, 20), (0, 0, 0), 3.0, (1, .86, .66), .03).parent = r; T = mat('told', lambda: toothm('told', 1))
        def bone():
            f = P.Field([-13, -11, -9], [13, 20, 9], .14); f.has = False; t = np.linspace(-1, 1, 25); pts = [arch(q) for q in t]; f.add(f.path([(x, y, -4.9) for x, y in pts], [1.55 + .3 * abs(q) for q in t]), .1, (.52, .39, .23)); f.add(f.path([(x, y, -3.05) for x, y in pts], [1.15 + .25 * abs(q) for q in t]), .9); f.add(f.ell((0, -8.6, -5.0), (2.2, 1.0, 1.5)), .8)
            for s_ in (-1, 1): f.add(f.path([(s_ * 8.4, 9.5, -4.2), (s_ * 9.6, 13.4, -2.2), (s_ * 10.2, 16.0, 5.0)], [1.7, 1.8, 1.1]), 1.0)
            f.d = (f.d + .05 * np.sin(f.x * 1.1 + 2 * np.sin(f.y * .7)) * np.sin(f.z * .9) + .035 * np.sin(f.x * 3.1 + 2 * np.sin(f.z * 2.3)) * np.sin(f.y * 2.7 + 1.5 * np.sin(f.x * 1.9))).astype(np.float32); return f.mesh()
        v, f, c = geo('bone', bone); obj('bone', v, f, mat('bonem', bonem), c, parent=r)
        A_ = np.linspace(0, 1.15, 600); P_ = np.array([arch(q) for q in A_]); S_ = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]; at = .02
        for k, sz in enumerate(((.50, .62), (.56, .64), (.68, .76), (.68, .80), (.70, .84), (1.10, 1.06), (1.06, 1.04), (1.02, 1.04))):
            hw = sz[0] if k < 5 else sz[1]; at += hw + .03; a = float(np.interp(at, S_, A_)); at += hw + .03
            for sg in (-1, 1): x, y = arch(sg * a); x2, y2 = arch(sg * (a + .02)); bad = sg < 0 and k == 7; v, f, c = incisor(sz[0], sz[1], 0, .03, k) if k < 5 else molar(20 + k, sz, CAV if bad else None, wear=1, h=.035); o = obj('tooth', v, f, T, c * (.86, .80, .70), parent=r); o.location = (x, y, -.30 - .1 * (k < 3)); o.rotation_euler = (0, 0, math.atan2(y2 - y, x2 - x) - (math.pi / 2 if k > 4 else 0 if sg > 0 else math.pi))
            if k == 7: s.bad = arch(-a)
    def act(s, r, u, t):
        c = np.array((lerp(-9.5, 7.5, ss(-.1, 1.5, u)), 4.0)); sw = 3.0 * math.sin(u * 9.5); bx, by = c[0] + 1.2 * math.sin(u * 9.5 + .5), c[1] - 1.5 + sw; k = ss(-.05, 1.55, u)
        def h(p): front = np.clip((c[0] + 1.0 - p[:, 0] + .8 * noise3(p, .5, 2)) / 2.4, 0, 1); front = front * front * (3 - 2 * front); near = np.exp(-(((p[:, 0]) / 13) ** 4 + ((p[:, 1] - 2) / 14) ** 4)); hi = .55 + .50 * noise3(p, .33, 3) + .22 * noise3(p, .9, 4); lo = -2.75 + .30 * noise3(p, .5, 6) + .12 * noise3(p, 1.7, 7); return (hi + (lo - hi) * front * near + .05 * noise3(p, 4.3, 5) + 2.2 * (1 - near) * (.5 + .3 * noise3(p, .2, 1)))
        land(r, 60, 64, h, 260, mat('dig', lambda: soilm('dig', (.26, .165, .09)))); R = np.random.RandomState(2)
        for i in range(26): x, y = R.uniform(-13, 13), R.uniform(-13, 15); q = np.array([[x, y, 0.]]); z = h(q)[0] - 9 * (min(math.hypot(x - arch(a)[0], y - arch(a)[1]) for a in np.linspace(-1.1, 1.1, 30)) < 2.4); s_ = R.uniform(.25, .8); v, f = block((s_ * 1.4, s_, s_), i, 7, s_ * .4, s_ * .2); obj('peb', v + (x, y, z), f, mat('rock', rockm), parent=r)
        for i in range(34): q = (u * 1.7 + R.rand()) % 1; a = R.uniform(-1.2, 1.2); d_ = np.sign(math.cos(u * 9.5)); 
        lift = 9 * ss(1.65, 2.2, u); e = empty(r, (bx, by, .1 + lift)); brush(e, -math.cos(u * 9.5) * (1 - ss(1.5, 1.7, u))); q = ss(1.45, 2.57, u); cam((lerp(-1.0, s.bad[0] + 1.6, q), lerp(-28, s.bad[1] - 11, q), lerp(37, 14, q)), (lerp(-.3, s.bad[0] + .3, q), lerp(3.4, s.bad[1] - .5, q), -1), 47, None)
def arch(q): a = abs(q); return (math.copysign(8.3 * math.sin(min(1.45, a * 1.42)) ** .92, q) if q else 0., -8.4 + 16.8 * a ** 1.9)
def bonem(): m = Mat('bone', rough=.8, attr=True); m.mul(m.ramp(m.noise(.5, 6, .7), [(.32, (.62, .52, .42)), (.65, (1.12, 1.08, 1.0))])); m.bump(m.noise(2.4, 5, .7), .45, .10); m.bump(m.noise(9, 4, .75), .5, .04); return m.m
def brush(par, bend):
    """A digger's soft brush, tip at the origin"""
    g = empty(par, (0, 0, 0), (-32, 14, 0)); r = np.random.RandomState(4); n = 520; K = 7; a = r.rand(n) * 6.283; q = np.sqrt(r.rand(n)); x0 = np.stack([1.35 * q * np.cos(a), .55 * q * np.sin(a)], 1); t = np.linspace(0, 1, K); P_ = np.stack([np.stack([x0[:, 0] * (1 + .35 * k), x0[:, 1] * (1 + .5 * k) + bend * 1.5 * k ** 2 + r.normal(0, .06, n) * k, 5.2 - 5.2 * k * r.uniform(.93, 1.04, n)], 1) for k in t], 1); obj('bris', *tubes(P_, np.repeat((.055 * (1 - .5 * t))[None], n, 0), 4), mat('brist', lambda: hair_mat((.42, .29, .16), 'brist')), parent=g)
    v, f = lathe([(1.0, 5.0), (1.06, 5.05), (1.08, 6.9), (1.0, 7.0), (.9, 7.05)], 40); obj('ferr', v * (1.45, .66, 1), f, mat('steel', lambda: Mat('steel', (.55, .55, .56), rough=.3, metal=1).m), parent=g); v, f = lathe([(.9, 6.9), (1.0, 7.6), (.72, 9.5), (.62, 13), (.78, 18), (.55, 22), (.02, 22.6)], 36); obj('hdl', v * (1.3, .72, 1), f, mat('paint', lambda: Mat('paint', (.42, .055, .035), rough=.35).m), parent=g)
class H:   # the scratches are still inside
    d = (17.62, 20.24)
    def set(s, r):
        light('AREA', (3.2, 2.5, 4.5), (0, 0, -.2), 46, (.60, .74, 1), 1.4).parent = r; v, f, c = molar(13, (1.06, 1.06), CAV, wear=1, h=.0115, scr=SCR, roots_=0); o = obj('tooth', v, f, mat('told', lambda: toothm('told', 1)), c * (.92, .84, .72), parent=r); land(r, 30, 30, lambda p: -1.12 + .12 * noise3(p, .5, 2) + .03 * noise3(p, 2.3, 3), 120, mat('velvet', lambda: cloth_mat('velvet', (.022, .030, .045), 20, .4)), 'velvet')
    def act(s, r, u, t):
        q = ss(-.3, 2.5, u); a = lerp(2.5, 4.4, ss(0, 2.6, u)); light('AREA', (3.6 * math.cos(a), 3.6 * math.sin(a), 1.9), (0, 0, -.25), 150, (1, .80, .54), .35).parent = r; cam((lerp(.7, .15, q), lerp(-5.6, -2.1, q), lerp(8.2, 4.9, q)), (.02, lerp(-.1, .05, q), -.25), 50, 6, (0, .25, -.22))
class I:   # a thousand years later: two front teeth, cleaned and filled with tar
    d = (20.24, 26.50)
    def set(s, r):
        mouthlight(r, 0); g = empty(r, (0, 0, 0), (0, 180, 0)); T = mat('tooth', toothm); G = mat('gum', gumm); X = [-4.05, -2.42, -.87, .87, 2.42, 4.05]; ce = lambda i: abs(i - 2.5)
        for i, x in enumerate(X): k = ce(i); v, f, c = incisor((.84, .66, .76)[int(k - .5)], (.70, .62, .80)[int(k - .5)], .285 if k < 1 else 0, .018 if k < 1 else .03, i); o = obj('inc', v, f, T, c, parent=g); o.location = (x, .30 * (abs(x) / 2) ** 2 - .05, (.0, -.10, -.02)[int(k - .5)]); o.rotation_euler = (0, 0, .13 * x / 2)
        v, f, c = gumrow([-4.05, -2.42, -.87, .87, 2.42, 4.05], .74, .66, z=-1.02, key='front'); o = obj('gum', v, f, G, c, parent=g); o.rotation_euler = (0, 0, -math.pi / 2)
        v, f = ico(1, 5); v = v * (1 + .03 * noise3(v, 2.5, 1) + .015 * np.sin(v[:, 1] * 26)[:, None][:, 0])[:, None] if 0 else v * (1 + .03 * noise3(v, 2.5, 1))[:, None]; o = obj('palate', v * (9, 7, 4.6), f, G, np.tile((.44, .13, .115), (len(v), 1)), parent=g); o.location = (0, 7.6, -3.2)
        f_ = P.Field([-9, -4.2, -7], [9, 1.2, -.6], .09); q = np.linspace(-1, 1, 21); f_.add(f_.path([(8.5 * a, -1.9 + 2.3 * a * a, -2.75 - .55 * math.cos(a * 3.14 * 1.6) * .35 + 1.0 * a * a) for a in q], [.80] * 21), .1, (.30, .115, .085)); f_.add(f_.path([(8.8 * a, -1.6 + 2.3 * a * a, -4.6 + 1.2 * a * a) for a in q], [1.75] * 21), .9); f_.tint(-f_.z - 3.7 + .0 * f_.x, (.30, .115, .085), .01, 0); v, k, c = f_.mesh(); lip = np.clip((v[:, 2] + 3.45) / .35, 0, 1)[:, None]; c = np.array((.34, .165, .10)) * (1 - lip) + np.array((.36, .125, .095)) * lip; obj('lip', v, k, mat('skin', skin_mat), c, parent=g); light('AREA', (-4.5, -8, -4.5), (0, 0, 0), 520, (1, .72, .45), 1.4).parent = r; light('AREA', (5, -5, -6), (0, 0, 0), 230, (.62, .76, 1), 1.3).parent = r; light('AREA', (0, -9, 3), (0, 0, 1), 160, (1, .85, .7), 2.5).parent = r
    def act(s, r, u, t):
        g = empty(r, (0, 0, 0), (0, 180, 0)); hx = (.87, -.87)   # left and right hole as the camera sees them: x turns round with the group
        def tool(p, ax): e = empty(g, tuple(p)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Vector(tuple(ax)).to_track_quat('Z', 'X'); return e
        c = ss(.45, 1.15, u) * (1 - ss(3.25, 3.6, u)); w = math.sin(u * 8.5); sd = ss(2.25, 2.55, u); hop = math.sin(3.1416 * sd)
        if u < 3.6:
            x = lerp(hx[0], hx[1], sd); tip = np.array((x + .13 * w * c, .02 + .10 * math.cos(u * 11) * c, lerp(4.5, -.42 + .10 * w, c) + 1.0 * hop * c)); ax = unit(np.array((.38 + .10 * w * c, -.55, .80))); e = tool(tip + ax * 10, -ax); blade(e, 10, .58, .40, 3, mat('flint', lambda: flintm(.6)))
            R = np.random.RandomState(8)
            for i in range(20):
                t0 = 1.25 + i * .10; q = u - t0
                if 0 < q < .7: xx = hx[0] if t0 < 2.35 else hx[1]; a = R.uniform(0, 6.3); crumb(g, (xx + R.uniform(.3, 1) * math.cos(a) * q, -.1 - R.uniform(.5, 1.4) * q, .1 + 1.2 * q + 5 * q * q), R.uniform(.025, .06), i)
        for i, t0 in enumerate((4.02, 4.95)):   # tar goes in, one hole after the other
            k = ss(t0, t0 + .42, u)
            if k > 0: tarplug(g, hx[i], lerp(-.95, -.10, k), t)
        if u > 3.45:
            sd = ss(4.55, 4.9, u); hop = math.sin(3.1416 * sd); dn = ss(3.5, 4.0, u) * (1 - ss(5.45, 5.9, u)); x = lerp(hx[0], hx[1], sd); pr = .07 * math.sin(u * 13) * dn * (1 - hop); tip = np.array((x, 0, lerp(4.2, .16, dn) + pr + .9 * hop)); ax = unit(np.array((.30, -.62, .75))); woodstick(g, tuple(tip + ax * .1), tuple(tip + ax * 11), .15, .24, (.20, .12, .06), 'stick'); v, f = ico(1, 4); m_ = .30 - .07 * sd; v = v * m_ * (1 + .16 * noise3(v, 2.1, 3))[:, None] * (1, 1, 1.25); o = obj('tar', v + tuple(tip + ax * .18), f, mat('tar', tarm), parent=g)
            if .05 < hop < .98 or u > 5.4: x1 = hx[0] if u < 5.2 else hx[1]; q = np.linspace(0, 1, 14); a = np.array((x1, 0, -.08)); sg = min(1, max(hop, ss(5.45, 5.75, u))); 
            else: sg = 0
            if 0 < sg < .97: pts = a + (tip - a) * q[:, None] + np.outer(np.sin(q * 3.14), (0, 0, .25 * sg)); obj('strand', *tubes(pts[None], ((.03 + .10 * (2 * q - 1) ** 4) * (1 - .75 * sg))[None], 8), mat('tar', tarm), parent=g)
        q = ss(.2, 6.0, u); cam((lerp(-.9, .7, q), lerp(-9.6, -7.7, q), lerp(-8.2, -6.9, q)), (0, -.1, lerp(.55, .35, q)), 47, 3.6, (0, -.1, 0))
def tarm(): m = Mat('tar', (.010, .0075, .006), rough=.16); m.b.inputs['Coat Weight'].default_value = .5; m.bump(m.noise(5, 4), .35, .04); return m.m
def tarplug(g, x, z, t):
    q = np.linspace(0, 1, 16); v, f = lathe([(.30 * a, .05 * math.cos(a * 1.6)) for a in q], 40); v[:, 2] += .035 * noise3(v, 6, 2); obj('plug', v + (x, .02, z), f, mat('tar', tarm), parent=g); R = np.random.RandomState(int(x * 10) % 97)   # bits of plant fibre and hair were in the tar
    for i in range(7): a = R.rand() * 6.3; c = np.array((R.uniform(-.12, .12), R.uniform(-.12, .12))); s = np.linspace(-1, 1, 9); L = R.uniform(.06, .13); obj('fibre', *tubes(np.stack([x + c[0] + L * s * math.cos(a), .02 + c[1] + L * s * math.sin(a) + .02 * s * s, z + .055 + .012 * np.cos(s * 2 + i)], 1)[None], np.full((1, 9), .0065), 5), mat('fibrem', lambda: Mat('fib', (.33, .22, .10), rough=.6).m), parent=g)
SUN = (-26, -22, 34)
def desert(r):
    w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (.38, .56, .84, 1); w[1].default_value = .85; light('SUN', SUN, (0, 0, 0), 4.6, (1, .88, .68), .03).parent = r
def hills(p): y = p[:, 1]; a = np.clip((y - 90) / 120, 0, 1); n = .5 + .5 * noise3(p, .028, 4); n2 = 1 - np.abs(noise3(p, .075, 2)); return .10 * noise3(p, .3, 1) + a * (16 + 58 * n + 9 * n2 ** 2 + 1.5 * noise3(p, .3, 3))
WOMAN = dict(who=dict(nose=.82, nosew=.95, jaw=.72, chin=.78, age=.25), skin=(.42, .205, .115), iris=(.07, .035, .015), hair=(2.6, .11, .034, 1500), hcol=(.018, .011, .008), cloth=(.42, .30, .17), seed=4, fur=0)
MAN2 = dict(who=dict(nose=1.12, nosew=1.1, jaw=1.0, age=.8), skin=(.40, .195, .11), iris=(.07, .035, .015), hair=(.9, .14, .036, 1300), hcol=(.018, .011, .008), brd=(.42, 800, 7, 1, .020), cloth=(.27, .15, .07), seed=5, fur=0)
class J:   # what is now Pakistan: a village of mud brick
    d = (26.50, 29.78)
    def set(s, r):
        desert(r); land(r, 520, 460, hills, 260, mat('dust', lambda: soilm('dust', (.40, .275, .165))), 'hills').location = (0, 190, 0)
        for i, (x, y, a, w, d_, h, dr) in enumerate(((-13, 6, 14, 15, 12, 9.6, 2.5), (13.5, 14, -20, 14, 12, 9.0, -2), (-9, 34, 5, 18, 12, 9.4, 3), (15, 42, -8, 17, 11, 9.8, -4), (-27, 52, 10, 16, 12, 9, 2), (1, 66, 0, 20, 12, 9.6, 3), (34, 64, -10, 18, 12, 9.2, 0))): hut(empty(r, (x, y, 0), (0, 0, a)), w, d_, h, i * 9, dr)
        for i, (x, y, z, s_) in enumerate(((-46, 230, 128, 1.0), (30, 240, 150, 1.25), (62, 236, 112, .8))):   # clay clouds
            for q in range(7): v, f = ico(1, 4); v = v * (1 + .05 * noise3(v, 2.5, q + i))[:, None]; obj('cloud', v * (9 * s_, 5 * s_, (4.5 - abs(q - 3) * .75) * s_) + (x + (q - 3) * 6.2 * s_, y, z + (1.6 * math.sin(q * 2.1 + i)) * s_), f, mat('cloud', lambda: Mat('cloud', (.82, .84, .88), rough=1, sss=.2).m), parent=r)
        ladder(empty(r, (0, 0, 0)), -5.9, 4.3, 0, 11.5, lean=-8); R = np.random.RandomState(6)
        for i in range(70): x, y = R.uniform(-26, 26), R.uniform(-12, 40); s_ = R.uniform(.1, .45); v, f = block((s_ * 1.5, s_ * 1.2, s_), i, 7, s_ * .45, s_ * .2); obj('peb', v + (x, y, s_ * .15), f, mat('rock', rockm), parent=r)
        for i in range(24): a = R.rand() * .5; row = i // 8; v, f = block((2.3, .85, .62), i, 9, .24, .05); obj('brick', v + (6.6 + (i % 4) * .15 + (i % 2) * 2.5, -1.5 + (i % 8) // 2 * 1.05, .3 + row * .66), f, mat('mud', mudm), np.tile(np.array((.42, .28, .165)) * R.uniform(.85, 1.1), (len(v), 1)), parent=r)
    def act(s, r, u, t):
        ph = t * 4.4; y = 10 - 2.6 * u; b = .14 * abs(math.cos(ph)); m = empty(r, (1.6 - .35 * u, y, 10.6 + b), (2, 1.2 * math.sin(ph), -6)); L = lambda k: ((k * .5, -1.3 * math.sin(ph) * -k, -10.45 - b + .8 * max(0, -math.cos(ph) * k)), (0, -1, 0))
        caveman(m, F('neutral', smile=.35), [((-1.6, -.5 + .7 * math.sin(ph), -4.4), (-1, .5, -.4)), ((1.6, -.5 - .7 * math.sin(ph), -4.4), (1, .5, -.4))], [(REST, aim((0, -.3, -1), (1, 0, 0))), (REST, aim((0, -.3, -1), (-1, 0, 0)))], legs=[L(-1), L(1)], body=dict(sleeve=.3, hose=(.40, .195, .11), belt=(.12, .05, .03), skin=(.42, .205, .115)) if 0 else dict(sleeve=.3, hose=(.36, .25, .14), belt=(.12, .05, .03)), headkw=dict(rot=(2, 0, -4), gaze=(6, -2)), **WOMAN); necklace(m)
        m = empty(r, (-4.6, 9.0, 10.45), (10, 0, 30)); w = math.sin(t * 3); caveman(m, 'neutral', [((-1.3, -2.1, -3.6 + .25 * w), (-1, .4, -.4)), ((1.3, -2.1, -3.8 - .25 * w), (1, .4, -.4))], [(REST, aim((.2, -1, -.2), (.6, 0, -1))), (REST, aim((-.2, -1, -.2), (-.6, 0, -1)))], legs=[(plant((-.75, .2, -10.2), 10), (0, -1, 0)), (plant((.75, -.5, -10.2), 10), (0, -1, 0))], body=dict(sleeve=.2, hose=(.22, .13, .06)), headkw=dict(rot=(22, 0, 0), gaze=(0, -16)), **MAN2)
        for i, (x, y, a, c, gz) in enumerate(((5.4, 5.2, 58, (.30, .16, .075), 1), (6.0, 17, -120, (.55, .47, .36), 0), (-1.6, 24, 100, (.12, .075, .045), 1))): goat(empty(r, (x, y + .02 * math.sin(t * 2 + i), 0), (1.2 * math.sin(t * 1.7 + i), 0, a + 3 * math.sin(t * .9 + i))), c, t, i, gz).scale = (.92,) * 3
        q = ss(-.5, 3.4, u); cam((lerp(-1.5, 1.0, q), lerp(-24, -20.5, q), lerp(9.0, 8.2, q)), (0, 0, lerp(10.6, 9.8, q)) if 0 else (0, 10, lerp(9.6, 9.0, q)), 40, None)
def drilling(r, u, t, mood=None):
    """She turns the drill with the bow; he lies in front of her, mouth open"""
    mood = mood or F('neutral', brow_in=.01, brow_out=.01, lid_up=.48, squint=.15, smile=-.12, pout=.15); x = .95 * math.sin(u * 7.4); a = Matrix(((0, 0, -1), (1, 0, 0), (0, -1, 0)))
    p = empty(r, (-.55, 0, 0)); p.rotation_euler = a.to_euler(); sh = .012 * math.sin(u * 40)
    caveman(p, F('dread', open=.95, lid_up=.75, brow_in=.16, wide=.10, smile=-.25, squint=.25), [((-1.3, -1.5, -3.6), (-1, .3, -.5)), ((1.3, -1.5, -3.6), (1, .3, -.5))], [(dict(FIST), aim((.7, -.1, .5), (0, 1, 0))), (dict(FIST), aim((-.7, -.1, .5), (0, 1, 0)))], body=dict(sleeve=.2), headkw=dict(rot=(-7, 0, 1 + 60 * sh), gaze=(-24 + 4 * math.sin(u * 3), -4)), **dict(MAN2, hair=(.6, .14, .036, 1300), brd=(.13, 2200, 7, 0, .0085)))
    dx, dy, dz = -.55 + .70, -.02, .72; g = empty(r, (dx, dy, dz)); bowdrill(g, x, 1.28, 2.05); v, f = block((.42, .36, .24), 3, 12, .11, .03); obj('capstone', v + (0, 0, 2.08), f, mat('rock', rockm), parent=g)
    m = empty(r, (dx - .15 + .06 * x, 2.05, dz + 4.05), (13, 0, 0)); I_ = m.matrix_basis.inverted() if 0 else None; bpy.context.view_layer.update(); inv = m.matrix_world.inverted(); hold = inv @ Vector((dx - .16, dy + .30, dz + 2.22)); bw = inv @ Vector((dx + x + 1.52, dy + .17, dz + 1.45)); R3 = inv.to_3x3()
    caveman(m, mood, [(tuple(hold), (-1, .3, .1)), (tuple(bw), (1, .4, -.3))], [(dict(curl=(.45, .48, .52, .6), thumb=.45, spread=.1, dirt=.5), (R3 @ aim((.32, -1, -.12), (0, -.1, -1)))), (dict(GRIP, dirt=.5), (R3 @ aim((-.12, -1, -.05), (0, 0, -1))))], body=dict(sleeve=.25, belt=(.12, .05, .03)), headkw=dict(rot=(17, 2 * math.sin(u * 2), 3), gaze=(3, -26)), **WOMAN); necklace(m)
class K1:   # dentists got a drill
    d = (29.78, 31.60)
    bg = 1
    def set(s, r):
        desert(r); wall_(r); v, f = block((40, 26, .6), 3, 40, .1, .12); obj('floor', v + (0, 0, -1.55), f, mat('dust', lambda: soilm('dust', (.36, .24, .14))), parent=r); matting(r); light('AREA', (6, -9, 9), (0, 0, 2), 900, (1, .84, .62), 5).parent = r
    def act(s, r, u, t): drilling(r, u, t); q = ss(-.2, 1.9, u); cam((lerp(-2.4, -1.4, q), lerp(-15.5, -13.6, q), lerp(5.6, 5.0, q)), (.1, .6, lerp(2.95, 2.75, q)), 45, 2.8, (0, .6, 2))
def wall_(r):
    MATS['stone'] = mat('mud', mudm); wall(empty(r, (0, 6.5, -1.5)), 30, 17, 5, 26, (.40, .265, .155), .7, **BR); wall(empty(r, (-11, 0, -1.5), (0, 0, 70)), 22, 17, 8, 26, (.40, .265, .155), .7, **BR)
def matting(r):   # a reed mat
    def go():
        P_, R_ = [], []; q = np.linspace(-1, 1, 60)
        for i in range(46): y = -3.3 + i * .15; P_.append(np.stack([7.5 * q, y + 0 * q + .012 * np.sin(q * 30 + i), -1.17 + .035 * np.sign(np.sin(q * 60 + i * 3.14159))], 1)); R_.append(np.full(60, .072))
        return tubes(np.array(P_), np.array(R_), 6)
    v, f = geo('mat', go); obj('mat', v, f, mat('reed', lambda: wood_mat('reed', (.46, .33, .15), .75, (1, 9, 9))), parent=r)
class K2:   # a tiny flint tip
    d = (31.60, 33.34)
    def set(s, r):
        T = mat('tooth', toothm); G = mat('gum', gumm); ys = [-4.45, -2.22, 0]
        for i, y in enumerate(ys): v, f, c = molar(31 + i, (1.06, 1.06), None, wear=.45, h=.026 if i != 1 else .017, drill=((.22, .02, .30, .42),) if i == 1 else None); o = obj('molar', v, f, T, c, parent=r); o.location = (0, y, .03 * i); o.rotation_euler = (0, .02 * i, 0)
        jawrest(r, ys); mouthlight(r, 1.1)
    def act(s, r, u, t): drillmacro(r, (.22, -2.20, -.30 + .015 * math.sin(u * 40)), u); q = ss(-.2, 1.8, u); cam((lerp(2.6, 1.6, q), lerp(-10.2, -9.2, q), lerp(5.0, 5.4, q)), (.15, -2.1, lerp(.95, .75, q)), 47, 4, (.2, -2.4, .3))
def jawrest(r, ys):
    G = mat('gum', gumm); v, f, c = gumrow(ys, 1.10, 1.05, back=1.3, key='jaw'); obj('gum', v, f, G, c, parent=r)
    v, f = ico(1, 5); v = v * (1 + .03 * noise3(v, 2.3, 3) + .012 * noise3(v, 6, 4))[:, None]; o = obj('tongue', v * (2.5, 7, 1.9), f, mat('tongue', tonguem), parent=r); o.location = (4.45, -3.2, -2.1); o.rotation_euler = (0, -.1, .06)
    v, f = ico(1, 5); v = v * (1 + .05 * noise3(v, 2.0, 7) + .02 * noise3(v, 5, 5))[:, None]; o = obj('cheek', v * (2.3, 8, 5), f, G, np.tile((.46, .13, .11), (len(v), 1)), parent=r); o.location = (-4.5, -1.5, -.6)
    v, f = ico(1, 5); v = v * (1 + .04 * noise3(v, 2.2, 9))[:, None]; f = f[(v[f][:, :, 1] > .02).all(1)]; o = obj('throat', v * (8, 5, 7), f, G, np.tile((.24, .05, .045), (len(v), 1)), parent=r); o.location = (1, 3.4, 0)
def drillmacro(r, p, u, dust=1, rate=7.4, on=1):
    x = .95 * math.sin(u * rate); g = empty(r, p); g.scale = (21,) * 3; bowdrill(g, x, 1.28, 2.05, ang=x / .042 * .5); R = np.random.RandomState(6)
    for i in range(40 if dust else 0):
        q = (u * 1.5 + R.rand()) % 1; a, sp, s_ = R.rand() * 6.3, R.uniform(.5, 1.5), R.uniform(.018, .05)
        if u - q / 1.5 < .1: continue
        v, f = ico(1, 1); o = obj('dust', v * s_, f, mat('dustm', lambda: Mat('dustm', (.80, .74, .62), rough=.9).m), parent=r); o.location = (p[0] + (.22 + sp * q * .6) * math.cos(a), p[1] + (.22 + sp * q * .6) * math.sin(a), max(p[2] + .30 + 1.3 * q - 2.6 * q * q, -.05))
class K3(K1):   # spun by a bow
    d = (33.34, 35.06)
    def act(s, r, u, t): drilling(r, u + 1.9, t); q = ss(-.2, 1.8, u); cam((lerp(2.6, 3.4, q), lerp(-9.2, -8.4, q), lerp(4.4, 4.2, q)), (.45, .2, 2.05), 45, 2.6, (.3, 0, 2))
class L:   # scientists tried it
    d = (35.06, 39.62)
    def set(s, r):
        w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (.10, .13, .17, 1); w[1].default_value = .6
        v, f = block((90, 60, 1), 2, 30, .1, .0); obj('bench', v + (0, 6, -5.0), f, mat('bench', lambda: Mat('bench', (.32, .36, .40), rough=.35).m), parent=r); v, f = block((120, 1, 70), 2, 10, .1, 0); obj('back', v + (0, 40, 20), f, mat('labw', lambda: Mat('labw', (.10, .16, .20), rough=.8).m), parent=r)
        v, f = block((4.6, 4.2, 3.4), 4, 24, .35, .03); obj('plaster', v + (0, 0, -2.85), f, mat('plast', plastm), parent=r); v, f = block((7.2, 5.6, 1.0), 4, 18, .2, .0); obj('vice', v + (0, 0, -4.1), f, mat('steel', lambda: Mat('steel', (.50, .52, .55), rough=.35, metal=1).m), parent=r)
        light('AREA', (-9, -12, 15), (0, 0, 0), 3400, (1, .95, .88), 5).parent = r; light('AREA', (12, 2, 12), (0, 0, 0), 1500, (.66, .80, 1), 4).parent = r; light('AREA', (10, 28, 10), (6, 40, 14), 1200, (.4, .7, 1), 5).parent = r
        for i, (x, y, rr, h, c) in enumerate(((-13, 22, 2.6, 13, (.10, .30, .42)), (-6.5, 27, 2.0, 16, (.45, .20, .08)), (17, 26, 3.4, 11, (.12, .38, .28)))): 
            v, f = lathe([(.05, 0), (rr, .05), (rr, h), (rr * 1.08, h + .3), (rr * .94, h + .2), (rr * .94, .3)], 40); obj('jar', v + (x, y, -4.5), f, mat('glass', glassm), parent=r); v, f = lathe([(.05, .3), (rr * .92, .3), (rr * .92, h * .55), (.05, h * .55)], 40); obj('liq', v + (x, y, -4.5), f, mat('liq%d' % i, lambda: Mat('liq', c, rough=.15).m), parent=r)
    def act(s, r, u, t):
        k = ss(.75, 3.2, u); up = ss(3.45, 3.95, u); dp = lerp(.03, .75, k); v, f, c = molar(41, (1.06, 1.06), None, wear=.25, h=.022, drill=((.10, 0., .31, round(dp, 2)),) if k > .01 else None); obj('molar', v, f, mat('tooth', toothm), c, parent=r).location = (0, 0, 0); GEO.pop(next((q for q in list(GEO) if q[0] == 'molar' and q[1] == 41), None), None)
        z = -.10 - max(0, dp - .08) + 7.5 * up; w = max(0, u - .35); drillmacro(r, (.10, 0, z), min(w, 3.2), dust=0 < w < 3.3, rate=7.8)
        n = int(60 * k)   # powder heaps up round the hole
        R = np.random.RandomState(3)
        for i in range(n): a = R.rand() * 6.3; d_ = .36 + abs(R.normal(0, .22)); s_ = R.uniform(.02, .055); v, f = ico(1, 1); obj('heap', v * s_ + (.10 + d_ * math.cos(a), d_ * math.sin(a), -.10 - .25 * max(0, d_ - .75) + .08 * math.exp(-((d_ - .4) / .15) ** 2) * R.rand()), f, mat('dustm', lambda: Mat('dustm', (.80, .74, .62), rough=.9).m), parent=r)
        watch(empty(r, (3.9, 5.6, -.3), (-12, 0, -10)), lerp(0, 50, ss(.35, 3.4, u) * .5 + .5 * min(1, max(0, (u - .35) / 3.05)))); q = ss(0, 4.4, u); cam((lerp(-1.4, -.6, q), lerp(-17.5, -14.2, q) + 3.4 * up, lerp(7.4, 8.0, q) + 1.6 * up), (lerp(1.35, .75, up), 0, lerp(.75, .55, q) - .15 * up), 44, 5, (.5, 0, 0))
def plastm(): m = Mat('plast', (.70, .68, .64), rough=.9); m.bump(m.noise(2, 5), .3, .06); m.bump(m.noise(14, 4), .4, .02); return m.m
def glassm(): m = Mat('glass', (.75, .85, .9), rough=.05); m.b.inputs['Alpha'].default_value = .22; return m.m
def watch(par, sec):
    """A stopwatch, face to the camera"""
    g = empty(par, (0, 0, 0), (90, 0, 0)); S = mat('steel', lambda: 0); W = mat('dial', lambda: Mat('dial', (.86, .84, .78), rough=.4).m); B = mat('ink', lambda: Mat('ink', (.012, .012, .014), rough=.5).m); rd = mat('red', lambda: Mat('red', (.60, .03, .02), rough=.35).m)
    v, f = lathe([(.01, -.9), (3.4, -.9), (3.9, -.5), (3.95, .1), (3.8, .55), (3.45, .60), (3.35, .35)], 72); obj('case', v, f, S, parent=g); v, f = lathe([(.001, .36), (3.42, .35)], 72); obj('dial', v, f, W, parent=g)
    for i in range(60): a = math.radians(90 - i * 6); L = .55 if i % 5 == 0 else .24; v, f = block((L, .10 if i % 5 == 0 else .045, .04), 1, 4, .01, 0); o = obj('tick', v, f, B, parent=g); o.location = ((3.18 - L / 2) * math.cos(a), (3.18 - L / 2) * math.sin(a), .40); o.rotation_euler = (0, 0, a)
    a = math.radians(90 - sec * 6); v, f = block((3.5, .11, .05), 1, 4, .02, 0); o = obj('hand', v + (1.15, 0, 0), f, rd, parent=g); o.rotation_euler = (0, 0, a); o.location = (0, 0, .50); v, f = lathe([(.001, .60), (.24, .58), (.24, .40)], 24); obj('hub', v, f, rd, parent=g)
    v, f = lathe([(.55, 0), (.55, .9), (.75, .95), (.78, 1.6), (.55, 1.7), (.01, 1.7)], 28); o = obj('crown', v, f, S, parent=g); o.location = (0, 3.8, -.15); o.rotation_euler = (-math.pi / 2, 0, 0)
class N:   # remember this one
    d = (39.62, 44.3)
    def set(s, r): cave(r, 6, .9, 7)
    def act(s, r, u, t):
        k = ss(1.9, 2.6, u); mood = M(F('neutral', lid_up=.62, smile=.25), F('laugh', open=.42, squint=.35, lid_up=.55, wide=.42, smile=1.0), k); mood = blink(mood, u, (.7, 1.6, 3.35)); wag = .10 * math.sin(u * 8) * ss(2.3, 2.5, u) * (1 - ss(3.3, 3.6, u)); m = empty(r, (0, .2 - .35 * ss(0, 4, u), 0), (19 + 3 * ss(0, 3.5, u), 0, 4)); m, h = lean(r, t, u, 1, mood, tilt=1.4 * k - .3, reach=.25 * k, wag=wag, m0=m, beck=ss(1.5, 2.2, u))
        b = empty(h, (-.03, -.42, .62), (62, 0, 0)); blade(b, 1.25, .115, .075); firelight(r, (-4.8, -5.2, -4.6), t, 900, 1.5); light('AREA', (3.4, 3.6, 4), (0, 0, 0), 520, (.45, .60, 1), 1.4).parent = r; q = ss(.2, 3.4, u); cam((.25, lerp(-9.4, -7.9, q), lerp(-3.9, -3.3, q)), (0, -.7, lerp(-1.55, -1.45, q)), 45, 2.0, (0, -1.4, -.4))
SHOTS = [A, B, C, D, E, G, H0, H, I, J, K1, K2, K3, L, N]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
