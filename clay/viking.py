"""A Viking Age longhouse in winter, around AD 950 in Denmark: plank walls, posts, thatch, a fire on the floor, benches, a byre at the far end; wool dress with two oval brooches, antler comb, louse, whipworm eggs, hay, cauldron, bath tub, snow."""
from rome import *
from bugs import eyem, smooth
sc_ = lambda par, at, k, rot=(0, 0, 0): (lambda e: (setattr(e, 'scale', (k,) * 3), e)[1])(empty(par, at, rot))
def sootw(i=0): return wood_mat('soot%d' % i, ((.105, .062, .036), (.080, .048, .029), (.125, .075, .043))[i], .75, (5, 5, .4))
def many(par, name, parts, m):
    """Lots of blocks in one mesh"""
    V, F_, n = [], [], 0
    for v, f in parts: V.append(v); F_.append(np.asarray(f) + n); n += len(v)
    return obj(name, np.concatenate(V), np.concatenate(F_), m, parent=par)
def timber(a, b, w, d=None, seed=0, n=7, up=(0, 1, .01)):
    """One hewn piece from a to b as plain points"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = d or w; v, f = block((w, d, L), seed, n, min(w, d) * .2, .02); z = (b - a) / L; x = np.cross(np.array(up, float), z); x /= np.linalg.norm(x); y = np.cross(z, x); return v[:, :1] * x + v[:, 1:2] * y + v[:, 2:] * z + (a + b) / 2, f
def strawm(name='straw', c=(.30, .215, .10), dark=.4):
    m = Mat(name, c, rough=.95); m.mul(m.ramp(m.noise(.6, 5, .7), [(.32, (dark, dark * .92, dark * .85)), (.66, (1.15, 1.08, 1.0))])); m.mul(m.ramp(m.noise(6, 4, .7, stretch=(6, .35, .35)), [(.36, (.45, .42, .38)), (.62, (1.3, 1.25, 1.15))])); m.bump(m.noise(5, 4, .7, stretch=(7, .3, .3)), .9, .08); m.bump(m.noise(16, 3, .7, stretch=(6, .3, .3)), .7, .03); return m.m
def straws(par, x0, x1, y0, y1, z, n=1500, L=.9, seed=1, c=(.50, .37, .16), hz_=None):
    """Loose straw lying about"""
    R = np.random.RandomState(seed); p = np.stack([R.uniform(x0, x1, n), R.uniform(y0, y1, n), np.zeros(n)], 1); p[:, 2] = (hz_(p[:, 0], p[:, 1]) if hz_ else z) + R.uniform(.01, .10, n); a = R.uniform(0, 6.28, n); l = L * R.uniform(.4, 1.1, n); d = np.stack([np.cos(a), np.sin(a), R.normal(0, .08, n)], 1) * l[:, None]; b = R.normal(0, .06, (n, 3)); v, f = tubes(np.stack([p - d / 2, p + b, p + d / 2], 1), np.tile([.016, .018, .012], (n, 1)), 4); return obj('straws', v, f, mat('straw%s' % (c,), lambda: strawm('strawl', c, .7)), parent=par)
# ---------------------------------------------------------------- the house. x across, y along, floor at 0
WX, WH, RZ = 9.6, 8.2, 18.5
HOLE = (3.0, 8.6)
def roofz(x): return WH + (RZ - WH) * (1 - np.abs(x) / (WX + .3))
def longhouse(r, y0=-14, y1=38, near=0, hole=HOLE, skye=1.5, snow=0):
    S = [mat('soot%d' % i, lambda: sootw(i)) for i in range(3)]; R = np.random.RandomState(4)
    land(r, WX * 2 + 2, y1 - y0, lambda p: .10 * noise3(p, .5, 1) + .05 * noise3(p, 1.7, 2) + .025 * noise3(p, 5, 3), 240, mat('earth', lambda: soilm('earth', (.135, .088, .056))), key=('lhf', y0, y1)).location = (0, (y0 + y1) / 2, 0); straws(r, -5, 5, y0, y1, .02, 1500, .8, 3)
    for k in range(3):
        W = []
        for s in (-1, 1):
            for i, y in enumerate(np.arange(y0, y1, 1.15)):
                if (i + (s > 0)) % 3 == k: W.append(timber((s * WX, y, -.2), (s * (WX + .05), y, WH + .2), .34, 1.12, i + 7 * k))
        many(r, 'wall', W, S[k])
    DK = mat('dark', darkm); obj('bk', np.array([(-WX - .3, y0, -1), (-WX - .3, y1 + .2, -1), (-WX - .3, y1 + .2, WH), (-WX - .3, y0, WH), (WX + .3, y0, -1), (WX + .3, y1 + .2, -1), (WX + .3, y1 + .2, WH), (WX + .3, y0, WH), (-WX, y1 + .15, -1), (WX, y1 + .15, -1), (WX, y1 + .15, RZ + 1), (-WX, y1 + .15, RZ + 1)], float), np.array([[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11]]), DK, smooth=False, parent=r)   # no daylight between the planks
    P_ = []
    for s in (-1, 1):
        for i, y in enumerate(np.arange(y0 + 2, y1, 8.0)): P_.append(timber((s * 5.2, y, -.2), (s * 5.1, y, float(roofz(5.2)) - .2), .85, .85, i, 12))
        P_.append(timber((s * 5.15, y0, float(roofz(5.2)) - .35), (s * 5.15, y1, float(roofz(5.2)) - .35), .7, .7, 5, 26, (0, 0, 1))); P_.append(timber((s * (WX - .1), y0, WH), (s * (WX - .1), y1, WH), .6, .6, 6, 26, (0, 0, 1)))
    for i, y in enumerate(np.arange(y0 + 2, y1, 8.0)): P_.append(timber((-5.6, y, 12.0), (5.6, y, 12.0), .72, .8, i + 20, 14, (0, 0, 1)))
    P_.append(timber((0, y0, RZ - .5), (0, y1, RZ - .5), .55, .55, 3, 30, (0, 0, 1))) if not hole else [P_.append(timber((0, a, RZ - .5), (0, b, RZ - .5), .55, .55, 3, 20, (0, 0, 1))) for a, b in ((y0, hole[0]), (hole[1], y1))]
    many(r, 'gable', [timber((x, y1 - .2, -.2), (x, y1 - .2, float(roofz(x)) + .2), 1.12, .34, int(x * 5) + 70) for x in np.arange(-WX, WX + .1, 1.15)], S[0]); many(r, 'posts', P_, S[1]); RF = []
    for i, y in enumerate(np.arange(y0 + .5, y1, 2.0)):
        for s in (-1, 1):
            top = 0 if not hole or not (hole[0] < y < hole[1]) else 2.1; RF.append(timber((s * WX, y, WH - .1), (s * top, y, float(roofz(top)) - .30), .40, .42, i + (s > 0) * 50, 12, (0, 1, 0)))
    for x in (2.2, 4.0, 6.0, 7.8):
        for s in (-1, 1): RF.append(timber((s * x, y0, float(roofz(x)) - .02), (s * x, y1, float(roofz(x)) - .02), .16, .20, int(x * 3), 30, (0, 0, 1)))
    many(r, 'rafters', RF, S[2]); TH = mat('thatch', lambda: strawm('thatch', (.17, .115, .058), .38))
    for s in (-1, 1):   # thatch, blackened by smoke, with an opening above the fire
        xs = np.linspace(0, WX + 1.2, 60); ys = np.linspace(y0, y1, 260); X, Y = np.meshgrid(xs, ys, indexing='ij'); p = np.stack([X.ravel() * s, Y.ravel(), roofz(X.ravel()) + .22], 1); p[:, 2] += .09 * noise3(p, 1.1, 3) + .05 * noise3(p * (3, .5, 1), 2.3, 5); i = np.arange(X.size).reshape(X.shape); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
        if hole: c = p[f].mean(1); jag = .22 * np.sin(c[:, 1] * 3.1 + s) + .18 * np.sin(c[:, 0] * 5); f = f[~((np.abs(c[:, 0]) < 1.7 + jag) & (c[:, 1] > hole[0] + jag) & (c[:, 1] < hole[1] + jag))]
        obj('thatch', p, f, TH, parent=r)
    if hole:
        for y in (hole[0] - .22, hole[1] - .05): v, f = timber((-2.3, y, RZ - .75), (2.3, y, RZ - .75), .5, .9, 9, 10, (0, 0, 1)); obj('trim', v, f, mat('soot9', lambda: wood_mat('soot9', (.045, .028, .018), .9, (.6, 6, 6))), parent=r)   # beams that frame the opening
        v = np.array([(-9, hole[0] - 8, RZ + 6), (9, hole[0] - 8, RZ + 6), (9, hole[1] + 8, RZ + 6), (-9, hole[1] + 8, RZ + 6)], float); m = mat('holesky', lambda: labm((.42, .66, 1), skye)); o = obj('sky', v, np.array([[0, 1, 2, 3]]), m, parent=r); o.visible_shadow = False
        R2 = np.random.RandomState(2)
        if snow:   # snow on the rim of the opening
            for s in (-1, 1):
                q = np.linspace(hole[0] - .2, hole[1] + .2, 26); P2 = np.stack([s * (1.75 + .12 * np.sin(q * 3)), q, roofz(1.75) + .42 + .08 * np.sin(q * 5)], 1) if 0 else np.stack([s * (1.75 + .12 * np.sin(q * 3)), q, 0 * q + float(roofz(1.75)) + .45 + .08 * np.sin(q * 5)], 1); v, f = tubes(P2[None], (.32 + .08 * np.sin(q * 4 + s))[None], 14); obj('snow', v, f, mat('snow', snowm), parent=r)
def labm(c, e): m = Mat('lab', (0, 0, 0)); m.b.inputs['Emission Color'].default_value = (*c, 1); m.b.inputs['Emission Strength'].default_value = e; return m.m
def snowm(): m = Mat('snow', (.80, .85, .92), rough=.75, sss=.25); m.b.inputs['Subsurface Radius'].default_value = (.12, .16, .22); m.bump(m.noise(1.4, 4), .35, .1); m.bump(m.noise(40, 3, .7), .3, .008); return m.m
def bench_(r, s, y0, y1, w=4.0, h=2.3, furs=1, seed=1):
    """The raised earth and plank platform along the wall: seat by day, bed by night"""
    B = [mat('pl%d' % i, lambda: wood_mat('pl%d' % i, ((.20, .125, .070), (.165, .10, .058), (.23, .145, .082))[i], .7, (6, .6, 6))) for i in range(3)]; n = 4
    for k in range(n): v, f = timber((s * (WX - .2 - (k + .5) * w / n), y0, h - .12), (s * (WX - .2 - (k + .5) * w / n), y1, h - .12), w / n * .98, .24, seed * 9 + k, 26, (0, 0, 1)); obj('plank', v, f, B[k % 3], parent=r)
    v, f = timber((s * (WX - .25 - w), y0, h * .45), (s * (WX - .25 - w), y1, h * .45), h * .92, .2, seed + 40, 24, (1, 0, .001)); obj('front', v, f, B[1], parent=r)
def furm(c): return mat('fur%s' % (c,), lambda: fur_mat(c))
def skin_fur(par, w, d, col, seed=1, n=26000, L=.42, fn=None, tip=None):
    """A sheepskin or pelt lying on something; fn(x, y) = height under it"""
    def go():
        k = 90; x, y = np.meshgrid(np.linspace(-1, 1, k), np.linspace(-1, 1, k), indexing='ij'); a = np.arctan2(y, x); rr = np.maximum(np.abs(x), np.abs(y)); sq = 1 / np.maximum(np.hypot(x, y) / (rr + 1e-9), 1); rad = rr * (.80 + .16 * np.sin(a * 2 + seed) ** 2 + .07 * np.sin(a * 5 + seed) + .20 * np.exp(-((np.abs(np.abs(a) - np.pi / 2) - .75) / .20) ** 2)); X = rad * np.cos(a) * w / 2; Y = rad * np.sin(a) * d / 2; Z = (fn(X, Y) if fn else 0 * X) + .10 * (1 - rr ** 6); p = np.stack([X, Y, Z], 2).reshape(-1, 3); i = np.arange(k * k).reshape(k, k); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); g = np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); return (p, g), pelt(p, g, lambda s: s[:, 2] > -99, n, L, .013, seed, (.15, -.3, -.35))
    (v, f), (a, b) = geo(('skin', w, d, seed, n, L, fn is None or fn.__code__.co_code), go); obj('hide', v, f, furm(tuple(np.array(col) * .5)), parent=par); return obj('fur', a, b, furm(col), parent=par)
def hearth(par, t, L=5.4, W=2.2, e=1500, k=1):
    """A long fire on the floor: kerb stones, ash, logs, flames"""
    R = np.random.RandomState(6); n = int((L + W) * 2 / .62)
    for i in range(n):
        q = i / n * 2 * (L + W); x, y = ((q - W / 2, -L / 2) if q < W else (W / 2, q - W - L / 2) if q < W + L else (W / 2 - (q - W - L), L / 2) if q < 2 * W + L else (-W / 2, L / 2 - (q - 2 * W - L))); v, f = geo(('kerb', i % 9), lambda: block((.66, .56, .52), i % 9, 9, .15, .08)); o = obj('kerb', v, f, mat('rock', rockm), parent=par); o.location = (x + R.normal(0, .04), y + R.normal(0, .04), .16); o.rotation_euler = (0, 0, R.rand() * 6)
    def ash(): m = Mat('ash', (.20, .19, .18), rough=1); m.mul(m.ramp(m.noise(1.6, 5, .7), [(.36, (.20, .16, .14)), (.60, (1.2, 1.18, 1.15))])); m.l.new(m.ramp(m.noise(2.6, 5, .7, .8), [(.56, (0, 0, 0)), (.68, (1, .16, .02))]), m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 3; m.bump(m.noise(6, 5, .7), .8, .06); return m.m
    v, f = grid2(W * .92, L * .96, 40, lambda x, y: .12 + .22 * (1 - (x / W * 2) ** 2) * (1 - (y / L * 2) ** 4)); obj('ash', v, f, mat('ash', ash), parent=par)
    fr = [(0, -L * .24, 1.0), (0, L * .20, .85)]
    for i, (x, y, s) in enumerate(fr): flames(empty(par, (x, y, .22), (0, 0, i * 70)), t + i * 3.3, s * k, e / 2)
def grid2(w, d, n, fn): x, y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-d / 2, d / 2, n * 2), indexing='ij'); i = np.arange(x.size).reshape(x.shape); return np.stack([x.ravel(), y.ravel(), np.broadcast_to(fn(x, y), x.shape).ravel()], 1), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def flames(par, t, s=1, e=700):
    """The fire of stone.py without its ring of stones"""
    n0 = set(bpy.data.objects); fire(par, t, s, e)
    for o in [o for o in bpy.data.objects if o not in n0 and o.name.startswith(('ring', 'flame'))]: bpy.data.objects.remove(o)
    for o in bpy.data.objects:
        if o.name.startswith('ember') and o.data.materials: o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3; o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, .20, .01, 1)
    if s < .1: return
    R = np.random.RandomState(11); q = np.linspace(0, 1, 26); S_ = np.array([(1, .66, .16), (1, .42, .045), (1, .20, .006), (.80, .075, .001)])
    for i in range(22):   # soft tongues of fire: pale yellow at the heart, red at the tips, they grow, lean and tear off
        a, p, b, c, d = R.rand(5); a *= 6.283; o_ = (i % 11) / 11; life = (t * (1.25 + .5 * b) + p) % 1; h = s * (2.15 - 1.15 * o_) * (.75 + .3 * c) * (.55 + .75 * math.sin(math.pi * life) ** .7); w = s * (.27 - .07 * o_) * (.8 + .4 * d); sw = .16 * s
        x = math.cos(a) * s * .52 * o_ * (1 - .75 * q) + sw * q * np.sin(q * 5 - t * 10 + i * 2.1); y = math.sin(a) * s * .52 * o_ * (1 - .75 * q) + sw * .8 * q * np.cos(q * 4.3 - t * 9 + i * 1.7); W = w * np.interp(q, [0, .10, .30, .62, .85, 1], [.45, .85, 1, .62, .26, .01]) + .002
        v, f = tubes(np.stack([x, y, .12 * s + h * q], 1)[None], W[None], 16); hh = np.clip((v[:, 2] - .1) / (2.3 * s) + .22 * o_, 0, 1); col = np.stack([np.interp(hh, [0, .22, .55, 1], S_[:, j]) for j in range(3)], 1); o = obj('flame', v, f, mat('softfl', softfl), col, parent=par); o.visible_shadow = False
def softfl():
    m = Mat('softfl', (0, 0, 0), rough=1); m.b.inputs['Specular IOR Level'].default_value = 0; c = m.n.new('ShaderNodeVertexColor'); c.layer_name = 'Col'; m.l.new(c.outputs[0], m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 1.15; lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; m.l.new(m.ramp(lw.outputs['Facing'], [(.05, (.62,) * 3), (.45, (.34,) * 3), (.92, (0,) * 3)]), m.b.inputs['Alpha']); return m.m
def softm():
    m = Mat('soft', (.74, .72, .70), rough=1); lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; r = m.ramp(lw.outputs['Facing'], [(.0, (.30,) * 3), (.22, (.19,) * 3), (.48, (.065,) * 3), (.78, (0,) * 3)]); at = m.n.new('ShaderNodeObjectInfo'); q = m.ramp(m.noise(1.3, 5, .65, .6), [(.34, (.15,) * 3), (.66, (1.5,) * 3)]); x = m.n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; m.l.new(r, x.inputs[0]); m.l.new(at.outputs['Alpha'], x.inputs[1]); y = m.n.new('ShaderNodeMath'); y.operation = 'MULTIPLY'; m.l.new(x.outputs[0], y.inputs[0]); m.l.new(q, y.inputs[1]); m.l.new(y.outputs[0], m.b.inputs['Alpha']); m.b.inputs['Specular IOR Level'].default_value = 0; m.b.inputs['Emission Color'].default_value = (.5, .45, .40, 1); m.b.inputs['Emission Strength'].default_value = .10; return m.m
def puff(par, p, s, a=1, seed=0, t=0):
    """A soft tuft of smoke without an edge"""
    v, f = ico(1, 4); v = v * (1 + .30 * noise3(v + (0, 0, t * .3), 1.3, seed))[:, None]; o = obj('smoke', v * s * (1, 1, 1.15), f, mat('soft', softm), parent=par); o.location = p; o.rotation_euler = (seed * 1.3, seed * .7, seed * 2.1); o.color = (1, 1, 1, a); o.visible_shadow = False; return o
def haze(par, t, z0=8.5, z1=13, n=26, x=7, y=(-4, 24), a=1.0, seed=1, s=(2.4, 4.6)):
    """Smoke hanging under the roof, drifting"""
    R = np.random.RandomState(seed)
    for i in range(n): q = R.rand(5); sp = .25 + .3 * q[4]; X = ((q[0] * 2 * x + t * sp) % (2 * x)) - x; ed = min(1, (x - abs(X)) / 1.6); puff(par, (X, y[0] + q[1] * (y[1] - y[0]), z0 + (z1 - z0) * q[2] + .25 * math.sin(t * .7 + i)), s[0] + (s[1] - s[0]) * q[3], a * max(0, ed) * (.6 + .4 * q[4]), i, t)
def plume(par, t, h=14, a=1.3, n=30, seed=1, s0=.55, s1=2.3, dx=.6):
    """Smoke going up from the fire"""
    for i in range(n): c = (i / n + t * .16) % 1; puff(par, (dx * math.sin(c * 5 + i * 2.1) * (.3 + c), .5 * dx * math.cos(c * 4 + i), h * c), s0 + (s1 - s0) * c, a * min(1, c * 6) * (1 - c) ** .6, i + seed, t)
def flakes(par, t, n=120, x=1.5, y=(3, 8), z=(0, 24), s=.05, v=2.6, seed=1, drift=.4):
    R = np.random.RandomState(seed); q = R.rand(n, 5); H_ = z[1] - z[0]; p = np.stack([(q[:, 0] * 2 - 1) * x + drift * np.sin(t * 1.3 + q[:, 3] * 9), y[0] + q[:, 1] * (y[1] - y[0]) + drift * .6 * np.cos(t + q[:, 4] * 9), z[1] - ((q[:, 2] * H_ + t * v * (.7 + .6 * q[:, 3])) % H_)], 1); a, b = ico(1, 2); r_ = .72 * s * (.6 + .8 * q[:, 4]); return obj('flakes', (a[None] * r_[:, None, None] + p[:, None]).reshape(-1, 3), (b[None] + (np.arange(n) * len(a))[:, None, None]).reshape(-1, 3), mat('flake', lambda: labm((.85, .92, 1), .9)), parent=par)
# ---------------------------------------------------------------- people
BLUE, RUST, LIN = (.075, .17, .26), (.30, .070, .030), (.55, .47, .34)
def bronze(): m = Mat('bronze', (.55, .33, .10), rough=.33, metal=1); m.mul(m.ramp(m.noise(5, 5, .7), [(.36, (.40, .36, .22)), (.6, (1, 1, 1))])); m.bump(m.noise(14, 4), .3, .008); return m.m
def brooch(par, p, rot=(0, 0, 0), s=1):
    """An oval "tortoise" brooch with raised knobs"""
    def go():
        f = P.Field([-.36, -.24, -.46], [.36, .10, .46], .014); f.add(f.ell((0, .02, 0), (.27, .17, .37)), .01, (1, 1, 1)); f.add(f.path([(.27 * math.sin(a), -.005, .37 * math.cos(a)) for a in np.linspace(0, 6.2832, 25)], [.028] * 25), .015)
        for x, z in ((0, 0), (0, .20), (0, -.20), (.14, .10), (-.14, .10), (.14, -.10), (-.14, -.10)): f.add(f.ell((x, -.15 + .5 * (x * x + z * z) * 1.6, z), (.040,) * 3), .015)
        for a, b in (((0, 0), (.14, .10)), ((0, 0), (-.14, -.10)), ((0, 0), (-.14, .10)), ((0, 0), (.14, -.10)), ((0, .2), (.14, .1)), ((0, .2), (-.14, .1)), ((0, -.2), (.14, -.1)), ((0, -.2), (-.14, -.1))): q = lambda x, z: (x, -.142 + .8 * (x * x + z * z), z); f.add(f.path([q(*a), q((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), q(*b)], [.014] * 3), .01)
        return f.mesh()[:2]
    v, f = geo('brooch', go); e = empty(par, p, rot); e.scale = (s,) * 3; return obj('brooch', v, f, mat('bronze', bronze), parent=e)
def beads(par, a, b, sag=.42, n=13, y=-.10):
    """A string of glass and amber beads between the brooches"""
    C_ = ((.05, .20, .42), (.75, .36, .04), (.62, .56, .42), (.55, .05, .03), (.08, .30, .22), (.78, .40, .05)); a, b = np.array(a), np.array(b)
    for i in range(n):
        q = (i + .5) / n; p = a + (b - a) * q + np.array((0, y * math.sin(q * math.pi), -sag * math.sin(q * math.pi))); r_ = .055 + .022 * ((i * 7) % 3) / 2; v, f = lathe([(.012, -r_ * .8), (r_, -r_ * .6), (r_ * 1.08, 0), (r_, r_ * .6), (.012, r_ * .8)], 16); c = C_[(i * 5) % 6]; an = math.atan2(-sag * math.pi * math.cos(q * math.pi), b[0] - a[0]); obj('bead', v, f, mat('gb%d' % ((i * 5) % 6), lambda: (lambda m: (setattr(m.b.inputs['Coat Weight'], 'default_value', .8), m.m)[1])(Mat('gb', c, rough=.18, sss=.2))), parent=empty(par, tuple(p), (0, 90 - math.degrees(an), 0)))
def braid(par, pts, r0=.17, r1=.10, turns=7, m=None, tie=(.30, .03, .02)):
    """Three strands plaited along a curve, a tie and a loose end"""
    K = 90; q = np.linspace(0, 1, len(pts)); u = np.linspace(0, 1, K); P0 = np.stack([np.interp(u, q, np.array(pts, float)[:, i]) for i in range(3)], 1)
    for _ in range(12): P0[1:-1] = (P0[:-2] + 2 * P0[1:-1] + P0[2:]) / 4
    T = unit(np.gradient(P0, axis=0)); N = unit(np.cross(T, (1, .2, 0))); B = np.cross(T, N); w = lerp(r0, r1, u); PT, RD = [], []; R = np.random.RandomState(3)
    for k in range(3):
        a = u * turns * 6.2832 + k * 2.0944; c = P0 + (B * np.sin(a)[:, None] + N * (.55 * np.sin(2 * a))[:, None]) * w[:, None]
        for j in range(16): an = j * 6.2832 / 16; rr = .78 * (1 if j % 3 else .55); PT.append(c + (B * math.cos(an) + N * math.sin(an)) * (w * rr)[:, None] * .72 + .008 * R.normal(0, 1, 3)); RD.append(w * .30)
    v, f = tubes(np.array(PT), np.array(RD), 6); obj('braid', v, f, m, parent=par); e = P0[-1]; d = T[-1]; v, f = tubes(np.stack([e + B[-1] * r1 * 1.05 * math.cos(a) + N[-1] * r1 * 1.05 * math.sin(a) for a in np.linspace(0, 6.2832, 20)])[None], np.full((1, 20), .055), 8); obj('tie', v, f, mat('tie', lambda: cloth_mat('tie', tie, 60)), parent=par); n = 90; w_ = R.normal(0, 1, (n, 3)) * r1 * .55; v, f = tubes(np.stack([e + w_ * .8, e + d * .22 + w_ * 1.5, e + d * R.uniform(.35, .55, n)[:, None] + w_ * 1.1], 1), np.tile([.022, .020, .005], (n, 1)), 5); obj('brush', v, f, m, parent=par)
def norse(par, mood, arms, hands, legs=None, who={}, hair=(.62, .10, .030, 1500), hcol=(.46, .27, .085), brd=None, skin=(.66, .40, .28), iris=(.10, .20, .30), cloth=BLUE, over=RUST, hose=(.16, .13, .10), dress=1, seed=1, fat=-.22, headkw={}, body={}, hem=-10.0, dirt=.05, shoe=(.09, .048, .025), plait=1):
    """dress=1: wool under-dress, strap dress held by two brooches with beads. dress=0: tunic and trousers"""
    sk = over if dress and (not legs or legs[0][0][2] < -8.5) else None
    g = londoner(par, mood, arms, [(None if k is None else dict(k, dirt=.05, lines=0), q) for k, q in hands], legs, who=who, hair=hair, hcol=hcol, brd=brd, skin=skin, iris=iris, cloth=cloth, hose=over if dress else hose, band=0, cuffs=0, buttons=0, belt=over if dress else (.09, .045, .02), seed=seed, fat=fat, headkw=dict(dict(dirt=dirt), **headkw), body=dict(dict(skirt=0 if sk else 1, sleeve=.90, thigh=.80), **body))
    if sk: gown(par, over, hem, seed)
    if plait:
        H = mat('lock%s' % (hcol,), lambda: hair_mat(hcol)); bpy.context.view_layer.update(); im = par.matrix_world.inverted() @ g.matrix_world
        for s in (-1, 1): a_, b_ = (np.array(im @ Vector(p)) for p in ((s * .70, .22, -.18), (s * .78, .16, -.75))); braid(par, [a_, b_, (s * .82, -.10, -1.62), (s * .86, -.62, -2.05), (s * .84, -.88, -2.6), (s * .80, -.98, -3.3), (s * .76, -1.0, -3.9)], .20, .13, 5.5, H)
    me = [o for o in par.children if o.name.startswith('body')][-1].data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); at_ = me.color_attributes[0]; c = np.empty(n * 4, np.float32); at_.data.foreach_get('color', c); c = c.reshape(-1, 4); W = 1 + .35 * fat; tor = (v[:, 0] / (1.30 * W)) ** 2 + ((v[:, 1] - .12) / .92) ** 2 < 1.05; cl = np.abs(c[:, :3] - np.array(cloth)).max(1) < .06
    if dress:
        k = np.clip((-3.02 + .05 * np.sin(v[:, 0] * 3) - v[:, 2]) / .03, 0, 1) * (tor & cl); st = np.clip((.105 - np.abs(np.abs(v[:, 0]) - .60)) / .02, 0, 1) * (tor & cl) * (v[:, 2] > -3.1) * (v[:, 2] < -1.8); k = np.maximum(k, st); c[:, :3] += (np.array(over) - c[:, :3]) * k[:, None]; ed = np.exp(-((v[:, 2] + 3.05 - .05 * np.sin(v[:, 0] * 3)) / .05) ** 2) * (tor & cl); c[:, :3] += (np.array((.62, .42, .10)) - c[:, :3]) * np.clip(ed * 1.3, 0, 1)[:, None]
    else: ed = np.exp(-((v[:, 2] + 6.35) / .10) ** 2) * cl * (v[:, 1] < 9); c[:, :3] += (np.array((.62, .42, .10)) - c[:, :3]) * np.clip(ed * 1.2, 0, 1)[:, None] * (np.abs(v[:, 0]) < 1.5)[:, None]
    rr = np.hypot(v[:, 0], v[:, 1] - .14) + .30 * np.clip(-1.9 - v[:, 2], 0, 1); nk = (v[:, 2] > -2.3) & cl; e_ = np.clip((.70 - rr) / .03, 0, 1) * nk; c[:, :3] += (np.array((.62, .52, .32)) - c[:, :3]) * e_[:, None]; e_ = np.clip((.60 - rr) / .03, 0, 1) * nk; c[:, :3] += (np.array(skin) * .92 - c[:, :3]) * e_[:, None]
    for q, _ in legs or []: w = np.abs(c[:, :3] - np.array((.032, .020, .013))).max(1) < .004; c[w, :3] = shoe
    at_.data.foreach_set('color', c.ravel())
    if dress:
        ys = []
        for s in (-1, 1): q = v[(np.abs(v[:, 0] - s * .60) < .10) & (np.abs(v[:, 2] + 2.92) < .12) & tor]; y = float(q[:, 1].min()) if len(q) else -.72; ys.append(y); brooch(par, (s * .60, y - .02, -2.92), (8, 0, s * 14), .92)
        beads(par, (-.42, ys[0] - .12, -3.08), (.42, ys[1] - .12, -3.08))
    return g
# ---------------------------------------------------------------- cattle: small, horned, brown
def vcow(par, chew=0, col=(.235, .092, .034), dark=(.080, .036, .018), key='vc', blink_=0, up=0, breath=None, horns=1):
    """A Viking Age cow facing -y: small, shaggy in winter, horned. up = how far the head is lifted, 0 to 1"""
    PK = (.40, .24, .19); uq = round(up * 8) / 8; an = math.radians(lerp(44, 26, uq)); hd = np.array((0, -3.3, lerp(4.25, 5.35, uq))); fd = np.array((0, -math.cos(an), -math.sin(an))); up_ = np.array((0, -math.sin(an), math.cos(an))); at = lambda x, y, z: tuple(hd + np.array((x, 0, 0)) + fd * y + up_ * z)
    def bd():
        f = P.Field([-1.9, -5.4, -.1], [1.9, 2.9, 7.3], .055); E = f.ell; f.add(E((0, .3, 3.55), (1.10, 2.2, 1.15)), .1, col); f.add(E((0, 1.65, 3.85), (.96, .9, .95)), .3); f.add(E((0, -1.35, 3.7), (.90, .9, 1.12)), .3); f.add(f.path([(-.5, 2.25, 4.4), (.5, 2.25, 4.4)], [.33, .33]), .3)
        for s in (-1, 1):
            for y in (-1.35, 1.9): f.add(f.path([(s * .58, y, 3.2), (s * .57, y - .03, 1.7), (s * .57, y, .30)], [.50, .26, .19]), .2); f.add(E((s * .57, y - .05, .17), (.25, .29, .19)), .04, (.035, .025, .020))
        n0 = np.array((0, -1.8, 4.2)); f.add(f.path([tuple(n0), tuple((n0 + hd) / 2 + (0, -.05, .05)), tuple(hd)], [.86, .64, .50]), .3, col); f.add(f.path([at(0, -.1, .02), at(0, .55, .02), at(0, 1.15, -.10), at(0, 1.42, -.14)], [.52, .42, .35, .34]), .14, col); f.add(f.ell(at(0, 1.60, -.12), (.40, .27, .31)), .10, PK); f.add(f.path([at(-.16, 1.55, -.42), at(.16, 1.55, -.42)], [.17, .17]), .10, PK); f.add(f.ell(at(0, .9, -.36), (.27, .55, .20)), .12, col); f.add(f.ell(at(0, -.05, .46), (.34, .32, .24)), .15)
        for s in (-1, 1):
            f.cut(f.ell(at(s * .20, 1.84, -.02), (.095, .11, .075)), .03, (.06, .025, .02)); f.add(f.path([at(s * .44, -.08, .22), at(s * .82, -.12, .18), at(s * 1.18, -.02, .02)], [.12, .21, .07]), .05, dark); f.cut(f.path([at(s * .56, .08, .20), at(s * .84, .08, .15), at(s * 1.05, .08, .05)], [.05, .10, .03]), .04, (.36, .20, .15)); f.add(f.ell(at(s * .44, .44, .20), (.13, .20, .10)), .06); f.cut(f.ell(at(s * .53, .47, .08), (.13, .175, .145)), .04, (.02, .012, .01)); f.tint(f.ell(at(s * .48, .47, .08), (.17, .27, .22)), tuple(np.array(dark) * .6), .06)
        f.cut(f.path([at(-.30, 1.72, -.36), at(0, 1.86, -.33), at(.30, 1.72, -.36)], [.018] * 3), .03, (.05, .02, .02)); f.tint(f.ell(at(0, .55, .42), (.22, .9, .30)), dark, .2, .7); f.tint(np.maximum(f.z - 1.6, -9).astype(np.float32), dark, .5, .8); f.tint(f.ell(at(0, 1.28, -.08), (.50, .10, .46)), (.62, .52, .40), .05, .9); return f
    def go():
        f = bd(); v, q, c = f.mesh(); T_ = lambda s: (s - hd) @ np.stack([(1, 0, 0), fd, up_], 1); hd_ = lambda s: s[:, 1] < -2.4; no = lambda s: (lambda w: (w[:, 1] > 1.22) | (np.hypot(np.abs(w[:, 0]) - .50, w[:, 1] - .47) < .25) & (np.abs(w[:, 2] - .08) < .24))(T_(s)); body_ = pelt(v, q, lambda s: (s[:, 2] > .5) & ~hd_(s), 52000, .26, .0115, 1, (0, .5, -.8)); face_ = pelt(v, q, lambda s: hd_(s) & ~no(s), 34000, .105, .0075, 2, tuple(fd * .9)); w = np.array(at(0, -.05, .55)); R = np.random.RandomState(5); n = 900; p = w + R.normal(0, 1, (n, 3)) * (.20, .12, .07); g = fd * .55 + up_ * .15 + R.normal(0, .22, (n, 3)); l = R.uniform(.3, .72, n)[:, None]; K = np.linspace(0, 1, 6)[None, :, None]; tuft = tubes(p[:, None] + g[:, None] * l[:, None] * K + np.array((0, 0, -.30)) * K ** 2 * l[:, None], np.tile(.014 * (1 - .8 * np.linspace(0, 1, 6)), (n, 1)), 4); return (v, q, c), body_, face_, tuft
    (v, q, c), A_, B_, T2 = geo((key, uq), go); obj('cow', v, q, mat('cowh', lambda: Mat('cowh', rough=.55, attr=True).m), c, parent=par); fm = furm(tuple(np.array(col) * 1.15)); obj('fur', *A_, fm, parent=par); obj('fur', *B_, fm, parent=par); obj('fur', *T2, furm(tuple(np.array(col) * 1.6)), parent=par)
    if horns:
        for s in (-1, 1):
            H_ = np.array([at(s * .34, -.18, .42), at(s * .75, -.25, .60), at(s * 1.12, -.10, .85), at(s * 1.22, .12, 1.28)]); u = np.linspace(0, 1, 16)[:, None]; B3 = (1 - u) ** 3 * H_[0] + 3 * u * (1 - u) ** 2 * H_[1] + 3 * u ** 2 * (1 - u) * H_[2] + u ** 3 * H_[3]; v, f = tubes(B3[None], (.155 * (1 - .82 * np.linspace(0, 1, 16) ** 1.2) + .006 * np.sin(np.arange(16) * 2.4))[None], 16)
            def hm(): m = Mat('horn', rough=.38, attr=True); m.bump(m.noise(6, 4), .2, .01); return m.m
            t_ = np.repeat(np.linspace(0, 1, 16), 16); t_ = t_ if len(t_) == len(v) else np.linspace(0, 1, len(v)); obj('horn', v, f, mat('horn', hm), np.array((.62, .52, .36)) * (1 - np.clip((t_ - .62) / .25, 0, 1))[:, None] + np.array((.05, .035, .03)) * np.clip((t_ - .62) / .25, 0, 1)[:, None], parent=par)
    ev, ef = ico(.185, 4)
    for s in (-1, 1):
        def em(): m = Mat('ceye', (.030, .013, .007), rough=.06); m.b.inputs['Coat Weight'].default_value = 1; return m.m
        obj('ce', ev * (1, 1, 1) + at(s * .47, .47, .09), ef, mat('ceye', em), parent=par); lid = P.Field([-.3, -.3, -.3], [.3, .3, .3], .02); k = blink_
        v, f = ico(.201, 4); w = v @ np.stack([(1, 0, 0), fd, up_], 1); m_ = (w[:, 2] * .60 - w[:, 1] * .80) > lerp(.085, -.17, k); g = f[m_[f].all(1)]; obj('lid', v + at(s * .47, .47, .09), g, mat('clid', lambda: Mat('clid', tuple(np.array(dark) * .8), rough=.6).m), parent=par)
    q = np.linspace(0, 1, 20); sw = .35 * math.sin(chew * 2); T_ = np.stack([sw * q ** 1.5, 2.45 + .42 * np.sin(q * 1.8), 4.55 - 2.7 * q ** 1.3], 1); v, f = tubes(T_[None], (.10 * (1 - .55 * q))[None], 9); obj('tail', v, f, fm, parent=par); return at
# ---------------------------------------------------------------- comb and louse
def antlerm(): m = Mat('antler', (.66, .53, .34), rough=.42, sss=.15); m.mul(m.ramp(m.noise(2.0, 5, .7, stretch=(.4, 1, 1)), [(.32, (.70, .60, .48)), (.62, (1.08, 1.04, 1.0))])); m.bump(m.noise(10, 4), .2, .01); return m.m
def comb(par, L=4.4):
    """A composite antler comb: tooth plates between two side plates, iron rivets, ring-and-dot marks. Teeth along -z"""
    A = mat('antler', antlerm); n = 46; T_ = []; g = lambda x: .62 + .30 * (1 - (2 * x / L) ** 2)
    for i in range(n): x = (i - (n - 1) / 2) * L * .90 / n; v, f = block((L * .90 / n * .56, .085, 1.30), 3, 6, .012, .0); tz = 1 - .55 * np.clip((-v[:, 2] - .1) / .55, 0, 1); v = v * np.stack([tz, tz, 1 + 0 * tz], 1); T_.append((v + (x, 0, -.72), f))
    many(par, 'teeth', T_, A)
    for s in (-1, 1):
        v, f = block((.24, .085, 1.45 if 1 else 1), 5 + s, 8, .03, .01); obj('end', v + (s * L * .475, 0, -.60), f, A, parent=par)
    x = np.linspace(-L / 2, L / 2, 60); up_ = g(x); V = []; F_ = []
    v, f = block((L, .09, 1), 4, 26, .02, .0); v[:, 2] = np.where(v[:, 2] > 0, g(v[:, 0]) * np.clip(v[:, 2] * 2, 0, 1), v[:, 2] * .3); obj('core', v, f, A, parent=par)
    for s in (-1, 1):
        v, f = block((L * 1.04, .15, 1), 9, 30, .06, .006); q = v[:, 2] + .5; hh = np.interp(v[:, 0], x, up_) * .62; v[:, 2] = -.10 + hh * q; obj('side', v + (0, s * .11, 0), f, A, parent=par); K = mat('dkm', lambda: Mat('dkm', (.07, .035, .015), rough=.7).m)
        for i in range(9):
            x_ = (i - 4) * L * .108; zc = -.10 + float(np.interp(x_, x, up_)) * .31
            if i % 4 == 0: a, b = ico(.055, 3); obj('rivet', a * (1, .5, 1) + (x_, s * .19, zc), b, mat('iron', iron_mat), parent=par)
            else:
                a = np.linspace(0, 2 * np.pi, 25); v, f = tubes(np.stack([x_ + .095 * np.cos(a), 0 * a + s * .186, zc + .095 * np.sin(a)], 1)[None], np.full((1, 25), .014), 6); obj('ring', v, f, K, parent=par); a, b = ico(.026, 2); obj('dot', a * (1, .5, 1) + (x_, s * .187, zc), b, K, parent=par)
def louse(par, step=0, key='louse'):
    """A head louse: six legs that each end in a claw, a see-through body with a dark meal inside. Head towards -y, back up +z"""
    TAN, BL = (.52, .35, .20), (.16, .030, .018)
    def go():
        f = P.Field([-.9, -1.5, -.5], [.9, 1.7, .6], .022); E = f.ell; f.add(E((0, .62, 0), (.60, .92, .27)), .05, TAN); f.add(E((0, -.36, .02), (.42, .36, .23)), .14); f.add(E((0, -.93, .0), (.23, .34, .17)), .08); f.add(f.path([(0, -1.18, -.02), (0, -1.28, -.03)], [.10, .06]), .05)
        for i in range(6): y = .02 + i * .24; f.cut(np.maximum(np.abs(f.y - y - .05 * np.abs(f.x)) - .010, .16 - np.abs(f.z) - .02).astype(np.float32), .05); w = .60 * math.sqrt(max(.05, 1 - ((y + .12 - .62) / .92) ** 2)); [f.add(E((s * w * .97, y + .12, 0), (.085, .12, .12)), .05) for s in (-1, 1)]
        f.cut(f.cap((0, 1.45, 0), (0, 1.7, 0), .09, .14), .05); f.tint(f.path([(0, -.2, .1), (.03, .45, .1), (-.02, .95, .1)], [.07, .27, .16]), BL, .16, .85); f.tint(np.minimum(f.ell((-.2, -.95, .06), (.055,) * 3), f.ell((.2, -.95, .06), (.055,) * 3)), (.02, .012, .01), .02); return f.mesh()
    def lm(): m = Mat('louse', rough=.28, attr=True, sss=.5); m.b.inputs['Subsurface Radius'].default_value = (.22, .12, .06); m.b.inputs['Coat Weight'].default_value = .4; m.bump(m.noise(16, 4), .25, .01); return m.m
    v, f, c = geo(key, go); L_ = mat('louse', lm); obj('louse', v, f, L_, c, parent=par); PT, RD, CL = [], [], []
    for s in (-1, 1):
        for i, (y, a0) in enumerate(((-.58, -42), (-.36, 4), (-.14, 40))):
            a = math.radians(a0 + 12 * math.sin(step + i * 2.1 + (s > 0) * 3.14)); d = np.array((s * math.cos(a), math.sin(a), 0)); p0 = np.array((s * .30, y, -.02)); p1 = p0 + d * .42 + (0, 0, .16); p2 = p1 + d * .36 + (0, 0, -.18); p3 = p2 + d * .20 + (0, 0, -.12); PT.append([p0, (p0 + p1) / 2, p1, (p1 + p2) / 2, p2, p3]); RD.append([.12, .115, .10, .10, .115, .07]); n = np.array((0, 0, -1)); CL.append([p3 - d * .02, p3 + d * .14, p3 + d * .17 + n * .10, p3 + d * .05 + n * .20])
        v, f = tubes(np.array([[(s * .13, -1.12, .0), (s * .30, -1.24, .02), (s * .46, -1.22, .0)]]), np.array([[.05, .042, .03]]), 8); obj('ant', v, f, L_, np.tile(TAN, (len(v), 1)), parent=par)
    v, f = tubes(np.array(PT), np.array(RD), 12); obj('legs', v, f, L_, np.tile(TAN, (len(v), 1)), parent=par); v, f = tubes(np.array(CL), np.tile([.055, .050, .035, .008], (6, 1)), 10); obj('claw', v, f, L_, np.tile((.16, .07, .03), (len(v), 1)), parent=par)
# ---------------------------------------------------------------- worm eggs as a microscope shows them
def eggm(name, c, a=.55):
    m = Mat(name, c, rough=.25); m.b.inputs['Transmission Weight'].default_value = 0; lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .35; m.l.new(m.ramp(lw.outputs['Facing'], [(.0, (a,) * 3), (.75, (1,) * 3)]), m.b.inputs['Alpha']); m.b.inputs['Coat Weight'].default_value = .4; m.bump(m.noise(8, 4), .15, .01); return m.m
def whipegg(par, s=1):
    """Whipworm egg: lemon shape, thick brown shell, a clear plug at each end"""
    z = np.linspace(-1, 1, 60); r_ = .52 * np.sqrt(np.clip(1 - z ** 2, 0, 1)) ** .92; V = [(max(r_[i], .10), z[i] * .98) for i in range(60) if abs(z[i]) < .965]; g = sc_(par, (0, 0, 0), s); v, f = lathe(V, 60); obj('shell', v, f, mat('egsh', lambda: eggm('egsh', (.34, .135, .025), .50)), parent=g); v, f = lathe([(max(a * .80, .001), b * .80) for a, b in V], 50); obj('in', v + .02 * noise3(v, 3, 1)[:, None], f, mat('egin', lambda: (lambda m: (m.mul(m.ramp(m.noise(4, 4, .7), [(.35, (.55, .45, .35)), (.62, (1.2, 1.15, 1.0))])), m.bump(m.noise(7, 4), .5, .05), m.m)[2])(Mat('egin', (.62, .36, .10), rough=.6, sss=.4))), parent=g)
    for k in (-1, 1): v, f = ico(.155, 4); obj('plug', v * (1, 1, .85) + (0, 0, k * .95), f, mat('plug', lambda: eggm('plug', (.80, .74, .58), .45)), parent=g)
def roundegg(par, s=1):
    """Roundworm egg: round, with a knobbly coat"""
    v, f = ico(1, 6); v = v / np.linalg.norm(v, axis=1)[:, None]; q = np.random.RandomState(3); C = unit(q.normal(0, 1, (170, 3))); d = np.max(v @ C.T, 1); g = sc_(par, (0, 0, 0), s); obj('shell', v * (.62, .62, .78) * (1 + .11 * np.sqrt(np.clip((d - .955) / .045, 0, 1)))[:, None], f, mat('rgsh', lambda: eggm('rgsh', (.42, .20, .045), .62)), parent=g); a, b = ico(.50, 4); obj('in', a * (1, 1, 1.2) * (1 + .05 * noise3(a, 5, 2))[:, None], b, mat('egin', lambda: eggm('egin', (.62, .36, .10), .9)), parent=g)
# ---------------------------------------------------------------- things in the house
def cauldron(par, t, s=1, full=1, chain=9):
    g = sc_(par, (0, 0, 0), s); an_ = np.linspace(0, 1.95, 30); v, f = lathe([(.001 + 1.25 * math.sin(a), .85 - .85 * math.cos(a)) for a in an_] + [(1.20, 1.30), (1.22, 1.38), (1.15, 1.40), (1.08, 1.24), (1.15, .9), (1.0, .4), (.001, .15)], 72, .01); obj('pot', v, f, mat('iron', iron_mat), parent=g); a = np.linspace(0, np.pi, 24); v, f = tubes(np.stack([1.2 * np.cos(a), 0 * a, 1.25 + 1.25 * np.sin(a)], 1)[None], np.full((1, 24), .055), 10); obj('handle', v, f, mat('iron', iron_mat), parent=g); R = np.random.RandomState(1)
    for i in range(int(chain / .34)): a = np.linspace(0, 2 * np.pi, 17); q = np.stack([.10 * np.cos(a), 0 * a, .22 * np.sin(a)], 1); q = q if i % 2 else q[:, [1, 0, 2]]; v, f = tubes((q + (0, 0, 2.66 + i * .34))[None], np.full((1, 17), .035), 7); obj('link', v, f, mat('iron', iron_mat), parent=g)
    if full:
        def sm(): m = Mat('stew', (.24, .105, .030), rough=.22); m.mul(m.ramp(m.noise(2.4, 5, .7), [(.35, (.6, .5, .4)), (.62, (1.25, 1.15, 1.0))])); m.b.inputs['Coat Weight'].default_value = .5; m.bump(m.noise(6, 4), .4, .03); return m.m
        k = np.linspace(0, 1, 26); v, f = lathe([(1.09 * q + .001, 1.12) for q in k], 60); v[:, 2] += .03 * np.sin(v[:, 0] * 7 + t * 5) * np.cos(v[:, 1] * 6 - t * 4) + .02 * noise3(v + (0, 0, t), 3, 1); obj('stew', v, f, mat('stew', sm), parent=g)
        for i in range(13): x, y = R.uniform(-.75, .75, 2); v, f = geo(('chunk', i % 5), lambda: block((.42, .36, .30), i, 9, .12, .06)); o = obj('chunk', v, f, mat('chunk%d' % (i % 3 == 0), lambda: Mat('chunk', (.62, .42, .10) if i % 3 == 0 else (.20, .085, .045), rough=.4, sss=.2).m), parent=g); o.location = (x, y, 1.12 + .05 * math.sin(t * 5 + i)); o.rotation_euler = tuple(R.uniform(0, 3, 3))
    return g
def haystack(par, w=6, h=5, seed=1, n=26000, L=.95, d=None):
    """Hay in a heap"""
    d = d or w * .8
    def go():
        v, f = ico(1, 6); v = v[:] / np.linalg.norm(v, axis=1)[:, None]; p = v * (w / 2, d / 2, h); p[:, 2] = np.maximum(p[:, 2], -.05); p = p * (1 + .07 * noise3(p, .8, seed) + .03 * noise3(p, 2.4, seed))[:, None]; r_, nn = roots(p, f, lambda s: s[:, 2] > .02, n, seed); R = np.random.RandomState(seed); a = unit(np.cross(nn, R.normal(0, 1, (n, 3)))); a = unit(a + nn * R.uniform(-.1, .55, n)[:, None] + (0, 0, -.35)); l = L * R.uniform(.4, 1.2, n)[:, None]; m = r_ + a * l * .5 + nn * .04; e = r_ + a * l + np.array((0, 0, -.12)) * l; return (p, f), tubes(np.stack([r_ - nn * .03, m, e], 1), np.tile([.013, .012, .006], (n, 1)), 3)
    (v, f), (a, b) = geo(('hay', w, h, seed, n, d), go); obj('core', v, f, mat('hayc', lambda: strawm('hayc', (.25, .20, .075), .5)), parent=par); return obj('hay', a, b, mat('hayl', lambda: strawm('hayl', (.46, .38, .14), .6)), parent=par)
def wattle(par, w, h, seed=0, posts=None):
    """A wall of woven rods between stakes, along x"""
    n = posts or int(w / 1.3) + 1; X = np.linspace(-w / 2, w / 2, n); T_ = [timber((x, 0, -.2), (x + .04 * math.sin(i * 7), 0, h + .25 + .15 * math.sin(i * 5)), .20, .20, i, 6) for i, x in enumerate(X)]; many(par, 'stakes', T_, mat('stake', lambda: wood_mat('stake', (.17, .11, .065), .8, (6, 6, .5)))); m_ = int(h / .17); q = np.linspace(-w / 2 - .2, w / 2 + .2, n * 8); PT = []; R = np.random.RandomState(seed)
    for k in range(m_): PT.append(np.stack([q, (.13 + .02 * R.rand()) * np.cos((q + w / 2) / (w / (n - 1)) * np.pi) * (1 if k % 2 else -1), .1 + k * .17 + .025 * np.sin(q * 1.3 + k * 2.1)], 1))
    v, f = tubes(np.array(PT), np.tile(np.full(len(q), .083), (m_, 1)) * R.uniform(.85, 1.1, m_)[:, None], 8); return obj('rods', v, f, mat('rod', lambda: wood_mat('rod', (.235, .150, .080), .8, (.6, 6, 6))), parent=par)
def steam(par, t, n=20, w=2.2, h=5, a=1.3, s=(.55, 1.6), seed=3):
    R = np.random.RandomState(seed)
    for i in range(n): q = R.rand(3); c = (q[2] + t * (.16 + .08 * q[1])) % 1; puff(par, ((q[0] - .5) * w + .3 * math.sin(c * 5 + i), (q[1] - .5) * w, h * c), s[0] + (s[1] - s[0]) * c, a * min(1, c * 5) * (1 - c), i, t)
def bigtub(par, r0=2.5, r1=2.75, h=3.4, t=0, level=.80):
    tub(par, r0, r1, h, 0, 20, 2, 0, 0); rr = r0 + (r1 - r0) * level - .12; k = np.linspace(0, 1, 60); v, f = lathe([(rr * q + .001, h * level) for q in k], 90); v[:, 2] += .035 * np.sin(np.hypot(v[:, 0], v[:, 1] + .4) * 6 - t * 5) * np.exp(-np.hypot(v[:, 0], v[:, 1]) * .5) + .02 * noise3(v + (0, 0, t * .8), 1.6, 1); obj('bath', v, f, mat('bath', lambda: (lambda m: (setattr(m.b.inputs['Coat Weight'], 'default_value', .6), setattr(m.b.inputs['IOR'], 'default_value', 1.33), m.m)[2])(Mat('bath', (.17, .24, .24), rough=.06))), parent=par)
