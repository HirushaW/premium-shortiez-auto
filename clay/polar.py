"""Kit for the Douglas Mawson film (Antarctica, 1912 to 1913): windproof suits and hoods, fur mitts and boots, sledge and harness, huskies, snow and wind, the inside of a crevasse, hut, ship. Painted over with oil.py afterwards."""
from mary import *
from viking import plume, steam
from tiny import frame as gait
from london import beast, eyes, beard
from stone import grow, cap_, pelt, beard as _b0
import pirate as PR
BURB, BURB2, WOOL = (.33, .255, .135), (.235, .205, .140), (.16, .10, .055)
SNOW, SHADE, ICE, DEEP = np.array((.80, .84, .90)), np.array((.34, .48, .68)), np.array((.12, .46, .66)), np.array((.004, .020, .060))
def snowmat(): return attrm('snowf', .8, (1.2, .45, .10), (26, .30, .012), var=.93)
def icemat():
    def go(): m = Mat('icef', rough=.28, attr=True); m.b.inputs['Coat Weight'].default_value = .4; m.bump(m.noise(.9, 5, .6), .6, .18); m.bump(m.noise(7, 4, .7), .3, .03); m.l.new(m.col, m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = .30; return m.m
    return mat('icef', go)
def sas(x, y, seed=0, a=1.):
    """Sastrugi: hard ridges cut by the wind, all running one way"""
    p = np.stack([np.ravel(x) * .22, np.ravel(y) * .9, 0 * np.ravel(x)], 1); r = noise3(p, .33, seed); q = noise3(p * (1.4, 1.2, 1), .8, seed + 3); return (a * (.55 * r + .30 * np.maximum(0, .25 - np.abs(q)) * 2.2)).reshape(np.shape(x))
def snow(par, x=(-60, 60), y=(-16, 150), n=(260, 320), H=None, seed=0, a=1., cut=None, name='snowf'):
    """The ground: cut(x, y) True = no snow there. Nearer rows are finer"""
    X, Y = np.meshgrid(np.linspace(*x, n[0]), y[0] + (y[1] - y[0]) * np.linspace(0, 1, n[1]) ** 1.8, indexing='ij'); Z = sas(X, Y, seed, a); gx = np.gradient(Z, axis=1) / (np.gradient(Y, axis=1) + 1e-6); Z = Z + (H(X, Y) if H else 0); k = np.clip(.72 + .45 * Z / max(a, .1) * .8 + .5 * gx, 0, 1)[..., None]; c = SHADE * 1.25 * (1 - k) + SNOW * k; v, f = grid(X, Y, Z)
    if cut is not None: f = f[~cut(X, Y).ravel()[f].any(1)]
    return ob(name, (v, f), np.clip(c, 0, 1).reshape(-1, 3), snowmat(), par)
def light_(r, sun=3.0, at=(-10, -9, 9), warm=(1, .86, .66), sky=(.50, .64, .86), k=.55, ex=.95): bpy.context.scene.cycles.transparent_max_bounces = 96; day(r, sun, at, warm, sky, k, ex)
def sky_(h, r, *a, **k):   # the same sky, much larger, for cameras that look up
    old = set(bpy.data.objects); h(r, *a, **k)
    for o in set(bpy.data.objects) - old:
        if o.type == 'MESH': o.data.transform(Matrix.Diagonal((3, 1, 3, 1)))
def gold(r, **k): sky_(heaven, r, (.98, .78, .52), (.28, .46, .72), (.98, .88, .74), e=.95, cover=.50, **k)
def cold(r, **k): sky_(heaven, r, (.74, .82, .90), (.20, .38, .62), (.92, .94, .97), e=.92, cover=.50, **k)
def storm(r, **k): sky_(heaven, r, (.56, .64, .72), (.26, .34, .45), (.66, .72, .78), e=.85, cover=.95, **k)
def flake(): return mat('flake', lambda: labm((.90, .95, 1), .85))
def wind(par, t, n=170, x=(-16, 16), y=(-8, 20), z=(0, 20), v=17, L=1.1, r=.020, seed=1, low=1.6, face=2.6):
    """Snow driven past by the wind, thicker near the ground"""
    R = np.random.RandomState(seed); q = R.rand(n, 6); W = x[1] - x[0]; X = x[0] + (q[:, 0] * W + t * v * (.7 + .6 * q[:, 3])) % W; Y = y[0] + q[:, 1] * (y[1] - y[0]); Z = z[0] + (z[1] - z[0]) * q[:, 2] ** low + .3 * np.sin(X * .5 + q[:, 4] * 6); l = L * (.5 + q[:, 5]); ok = ~((np.abs(X) < face) & (Y < 1)); X, Y, Z, l, q = X[ok], Y[ok], Z[ok], l[ok], q[ok]; K = np.linspace(-.5, .5, 4); P_ = np.stack([X[:, None] + K * l[:, None], np.repeat(Y[:, None], 4, 1), Z[:, None] + .06 * np.sin(K * 5 + q[:, 4:5] * 6)], 2); o = obj('wind', *tubes(P_, (r * (.5 + q[:, 3]))[:, None] * np.array([.1, 1, 1, .1]), 5), flake(), parent=par); o.visible_shadow = False
def spin(par, t, n=16, x=18, y=(0, 30), z=.6, a=.5, v=5, s=(1.2, 3.0), seed=3):
    """Low veils of drifting snow"""
    R = np.random.RandomState(seed); m = mat('veil', lambda: softw())
    for i in range(n): q = R.rand(5); X = ((q[0] * 2 * x + t * v * (.7 + .5 * q[4])) % (2 * x)) - x; ed = min(1, (x - abs(X)) / 3); b, f = ico(1, 4); b = b * (1 + .3 * noise3(b + (0, 0, t * .3), 1.3, i))[:, None]; o = obj('veil', b * (s[0] + (s[1] - s[0]) * q[3]) * (2.2, 1, .45), f, m, parent=par); o.location = (X, y[0] + q[1] * (y[1] - y[0]), z * (.3 + q[2])); o.color = (1, 1, 1, a * ed); o.visible_shadow = False
def smoke(par, t, h=16, n=20, s0=.9, s1=3.6, dx=9, a=.9, c=(.13, .125, .125)):
    """Chimney smoke that the wind bends over"""
    m = mat('smk', lambda: softw(c, .0)); R_ = np.random.RandomState(4)
    for i in range(n): k = (i / n + t * .13) % 1; b, f = ico(1, 4); b = b * (1 + .22 * noise3(b + (i * 3., 0, t * .2), 1.1, i) + .10 * noise3(b + (0, i * 2., t * .3), 2.6, i))[:, None]; o = obj('smk', b * (s0 + (s1 - s0) * k ** .8) * (1.15, 1, .9), f, m, parent=par); q = R_.rand(2) - .5; o.location = (dx * k ** 1.5 + 1.6 * k * q[0], 1.6 * k * q[1], h * k ** .8); o.color = (1, 1, 1, a * min(1, k * 8 + .2) * (1 - k) ** .8); o.visible_shadow = False
def softw(c=(.86, .90, .95), em=.18):
    m = Mat('veil', c, rough=1); lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; r = m.ramp(lw.outputs['Facing'], [(.0, (.55,) * 3), (.25, (.34,) * 3), (.5, (.12,) * 3), (.8, (0,) * 3)]); i = m.n.new('ShaderNodeObjectInfo'); x = m.n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; m.l.new(r, x.inputs[0]); m.l.new(i.outputs['Alpha'], x.inputs[1]); m.l.new(x.outputs[0], m.b.inputs['Alpha']); m.b.inputs['Specular IOR Level'].default_value = 0; m.b.inputs['Emission Color'].default_value = (.7, .8, .9, 1); m.b.inputs['Emission Strength'].default_value = em; return m.m
# ---------------------------------------------------------------- ice
def icewall(par, side, y=(-8, 46), z=(-34, 0), w=4.4, seed=0, n=(190, 170), lip=1.3, ang=0):
    """One side of a crevasse that runs away from the camera. z[1] = the snow edge; white at the top, then blue, then black"""
    def go():
        Y, Z = np.meshgrid(np.linspace(*y, n[0]), np.linspace(*z, n[1]), indexing='ij'); p = np.stack([0 * Y.ravel(), Y.ravel(), Z.ravel()], 1) + (seed * 9., 0, 0); d = z[1] - Z.ravel(); b = 1.5 * noise3(p, .11, seed) + .55 * noise3(p * (1, 1, .45), .42, seed + 2) + .20 * noise3(p * (1, 1, .4), 1.3, seed + 4); over = lip * np.exp(-(d / 2.4) ** 2); X = side * (w * (1 - .010 * d) + b - over * .9); k = np.clip(d / (z[1] - z[0]), 0, 1); top = np.exp(-(d / 2.6) ** 2)[:, None]; u = np.clip(k * 1.55 + .10 * noise3(p, .3, 8), 0, 1)[:, None]; c = np.array((.34, .70, .86)) * (1 - u) ** 1.6 + ICE * (4 * u * (1 - u)) * .55 + DEEP * u; ln = np.exp(-(((d * .55 + .35 * noise3(p, .2, 6)) % 1 - .5) / .09) ** 2)[:, None]; c = c * (1 + .28 * ln * (1 - u)) * (1 + .22 * noise3(p, .8, 9))[:, None]; c = c * (1 - top) + SNOW * top; i = np.arange(Y.size).reshape(Y.shape); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); return np.stack([X, Y.ravel(), Z.ravel()], 1), f if side < 0 else f[:, ::-1], np.clip(c, 0, 1)
    v, f, c = geo(('ice', side, y, z, w, seed, n, lip), go); return obj('ice', v, f, icemat(), c, parent=par)
def icicles(par, side, w=4.4, z=-1.2, y=(-2, 30), n=34, seed=2):
    R = np.random.RandomState(seed); q = []
    for i in range(n): L = R.uniform(.5, 2.2); a = (side * (w - R.uniform(.6, 1.1)), R.uniform(*y), z + R.uniform(-.2, .5)); q.append(tubes(np.array([[a, (a[0], a[1], a[2] - L * .5), (a[0], a[1], a[2] - L)]]), np.array([[.17, .10, .008]]) * (.6 + .3 * L), 8))
    many(par, 'icic', q, mat('icic', lambda: Mat('icic', (.55, .78, .88), rough=.12).m))
def lumps(par, L, name='lump'):   # broken snow: (place, size, number)
    if L: q = [(lambda v, f: (v + np.array(p), f))(*block((s, s * .8, s * .6), i, 6, .12 * s, .16 * s)) for p, s, i in L]; many(par, name, q, mat('lumpm', lambda: Mat('lumpm', (.80, .85, .92), rough=.8).m))
# ---------------------------------------------------------------- clothes
def mitt_geo(curl, thumb, side):
    f = P.Field([-.95, -1.35, -1.35], [.95, .65, 1.95], .035); c = (.145, .075, .032); g = (.28, .215, .12); f.add(f.path([(0, 0, -.16), (0, 0, .05)], [.37, .31]), .1, g); f.add(f.ell((0, -.02, .38), (.40, .25, .46)), .14, c); th = 0; p = np.array((0., -.02, .58)); pts = [p]
    for j, L in enumerate((.24, .24, .20)): th += curl * (1.2, 1.3, .9)[j]; p = p + np.array((0, -math.sin(th), math.cos(th))) * L * 1.25; pts.append(p)
    w = f.path(pts, [.27, .27, .25, .21]); sx = 1.0
    for x in (-.14, .14): f.add(f.path([q + (x, 0, 0) for q in pts], [.25, .25, .23, .19]), .12, c)
    f.add(f.path([(-.26 * side, -.06, .16), ((-.48 + .12 * thumb) * side, -.14 - .22 * thumb, .45), ((-.50 + .30 * thumb) * side, -.20 - .42 * thumb, .72)], [.19, .17, .14]), .10, c); v, q, col = f.mesh(); a, b = pelt(v, q, lambda s: np.abs(s[:, 2] + .12) < .13, 2600, .26, .012, 4, (0, 0, -.5)); return v, q, col, a, b
def mitts(par, arms, H):
    """H = [(dict(curl=0..1, thumb=0..1), rotation), ...], laid at the wrists like hands"""
    for s, (w, _), (kw, rot) in zip((-1, 1), arms, H):
        if kw is None: continue
        k = (round(kw.get('curl', .3) * 8) / 8, round(kw.get('thumb', .3) * 4) / 4, s); v, f, c, a, b = geo(('mitt',) + k, lambda: mitt_geo(*k)); e = empty(par, w); e.rotation_euler = rot.to_euler(); obj('mitt', v, f, attrm('mittm', .85, (5, .4, .03), (40, .4, .01)), c, parent=e); obj('fur', a, b, mat('furm', lambda: fur_mat((.42, .33, .22), 'furm')), parent=e)
def boot_geo():
    f = P.Field([-.75, -1.45, -.75], [.75, .85, 2.95], .04); c = (.30, .215, .125); w = (.42, .36, .25); f.add(f.ell((0, -.36, -.20), (.46, .92, .36)), .1, c); f.add(f.ell((0, -1.02, -.10), (.32, .34, .30)), .15, c); f.add(f.path([(0, 0, 0), (0, 0, .75)], [.46, .46]), .2, c); f.add(f.path([(0, 0, .75), (0, .02, 2.2)], [.45, .50]), .08, w); X, Y, Z = f.x, f.y, f.z; a = np.arctan2(X, -Y); f.d = (f.d - .05 * np.abs(np.sin((Z + .10 * a) * 7)) * np.clip((Z - .7) * 4, 0, 1)).astype(np.float32); v, q, c = f.mesh(); a, b = pelt(v, q, lambda s: s[:, 2] < .72, 7000, .22, .012, 3, (0, .1, -.9)); return v, q, c, a, b
def boots(par, legs):
    """Reindeer fur boots and puttees over the plain shoes"""
    v, f, c, a, b = geo('boot', boot_geo)
    for s, (an, hint) in zip((-1, 1), legs): an = np.array(an, float); kn = P.elbow(np.array([s * .55, .12, -5.0]), an, hint, 2.75, 2.65); z = Vector(tuple(unit(kn - an))); e = empty(par, tuple(an)); tl = math.degrees(math.atan2(-z.y, z.z)) * .8; e.rotation_euler = (math.radians(tl), math.radians(max(-25, min(25, math.degrees(math.atan2(z.x, z.z))))), 0); obj('boot', v, f, attrm('bootm', .9, (5, .4, .03), (40, .4, .01)), c, parent=e); obj('fur', a, b, mat('furb', lambda: fur_mat((.33, .25, .16), 'furb')), parent=e)
def straps(par, c=(.60, .54, .42)):
    """The pulling harness: a wide canvas belt and two braces"""
    m = mat('canv', lambda: cloth_mat('canv', c, 60, .4)); t = np.linspace(0, 2 * np.pi, 60); z = -4.35; q = np.stack([1.12 * np.sin(t), .06 - .98 * np.cos(t), z + 0 * t], 1); v = np.concatenate([q + (0, 0, h) for h in (-.24, .24)] + [(q - (0, .12, 0)) * (.9, .9, 1) + (0, .012, h) for h in (-.24, .24)]); i = np.arange(59); obj('belt', v, np.stack([i, i + 1, i + 61, i + 60], 1), m, parent=par)
    for s in (-1, 1): p = np.array([(s * .62, .40, -1.72), (s * .66, .02, -1.60), (s * .66, -.42, -1.86), (s * .60, -.72, -2.5), (s * .55, -.84, -3.3), (s * .50, -.90, -4.15)]); k = np.linspace(0, 1, 6); u = np.linspace(0, 1, 30); p = np.stack([np.interp(u, k, p[:, j]) for j in range(3)], 1); v, f = tubes(p[None], np.full((1, 30), .13), 10); obj('brace', v, f, m, parent=par)
MAW = dict(who=dict(nose=.98, nosew=.92, jaw=.98, chin=1.02, age=.35, brow=.9), hcol=(.20, .105, .045), brd=(.34, 1100), skin=(.64, .38, .27), iris=(.09, .20, .34), seed=3)
MER = dict(who=dict(nose=.92, nosew=.95, jaw=1.02, chin=.92, age=.25, brow=1.0), hcol=(.10, .060, .028), brd=(.24, 1000), skin=(.62, .37, .26), iris=(.10, .075, .035), seed=5)
NIN = dict(who=dict(nose=.90, nosew=.88, jaw=.92, chin=.95, age=.1, brow=.8), hcol=(.30, .19, .075), brd=(.16, 800), skin=(.66, .42, .31), iris=(.12, .22, .24), seed=7)
def man(par, who, mood, arms, H, legs=None, suit=BURB, hoodup=1, frost=.0, harness=0, bare=0, boots_=1, rot=(0, 0, 0), gaze=(0, 0), dirt=.25, wool=WOOL, fat=.16, hood=1, **kw):
    """A polar traveller. H: mitts, or hands if bare"""
    w = {**who, **kw}; hk = dict(hood=hood, hoodup=hoodup, hoodc=tuple(np.array(suit) * 1.04), rot=rot, gaze=gaze, dirt=dirt); g = londoner(par, mood, arms, [(dict(k, lines=0, dirt=.35), q) if bare else (None, q) for k, q in H], legs, cloth=suit, hose=tuple(np.array(suit) * .86), band=0, cuffs=0, buttons=0, belt=tuple(np.array(suit) * .55), fat=fat, hair=None if hoodup else (.50, .16, .032, 1300), headkw=hk, body=dict(sleeve=.93, skirt=0 if legs else 1), **w)
    if hoodup: a, b = geo('cap', lambda: cap_((0, 0, 0))); obj('wcap', a * (1.0, 1.0, .98), b, mat('wool%s' % (wool,), lambda: cloth_mat('wool', wool, 30, .5)), parent=g)
    if not bare: mitts(par, arms, H)
    if legs and boots_: boots(par, legs)
    if harness: straps(par)
    if frost and w.get('brd'):
        root = geo('frost%s' % w['seed'], lambda: beard(dict(w['who'], skin=w['skin']), w['brd'][0] * 1.06, int(320 * frost), 11)); hm = [o for o in g.children if o.name.startswith('head')][0].data; tv = np.empty(len(hm.vertices) * 3, np.float32); hm.vertices.foreach_get('co', tv); tv = tv.reshape(-1, 3); p = P.face(mood) if not isinstance(mood, dict) else mood; a, b = grow(root, p['open'] * .24 + p['jaw'] * .1, cKDTree(tv), tv); obj('frost', a, b, mat('frost', lambda: Mat('frost', (.80, .86, .92), rough=.5).m), parent=g)
    return g
# ---------------------------------------------------------------- the foot
def foot_geo():
    sk, raw = (.64, .38, .27), (.60, .25, .19); f = P.Field([-.95, -.75, -1.05], [.95, 2.2, 1.35], .024); f.add(f.path([(0, .05, -.52), (.02, -.02, -.05), (.05, 0, .42)], [.34, .30, .40]), .18, sk); f.add(f.ell((.02, .02, -.60), (.36, .36, .32)), .12); f.add(f.ell((.06, .03, .50), (.50, .26, .34)), .15); f.add(f.path([(0, .25, -.45), (0, 1.1, -.42), (0, 2.3, -.35)], [.33, .28, .32]), .2)
    for i in range(5): x = -.34 + .185 * i; r = (.155, .108, .102, .095, .085)[i]; z = (.90, .95, .90, .82, .72)[i]; f.add(f.path([(x, .06, .62), (x * 1.04, .02, z)], [r * .9, r]), .045, sk); f.add(f.ell((x * 1.04, -.03, z + .04), (r, r * .95, r * 1.02)), .04)
    q = np.maximum(f.y + .02, -(0 * f.y + 1)); z = f.z; x = f.x; w = np.interp(z.ravel(), [-.95, -.5, 0, .45, .75], [.30, .32, .30, .44, .40]).reshape(z.shape); lim = np.maximum(np.maximum(np.abs(x - .05) - w, z - .70), f.y + .10); f.tint(lim.astype(np.float32), raw, .07); f.d = (f.d + .05 * np.clip(.5 - lim / .08, 0, 1) * (f.y < 0)).astype(np.float32); return f.mesh()
def foot(par, peel=0., wrap=0):
    """A bare foot with the sole towards -y and the toes up. peel 0..1: the old sole hangs off; wrap 0..1: bandaged on again"""
    v, f, c = geo('foot', foot_geo); obj('foot', v, f, mat('skin', skin_mat), c, parent=par); S, W = np.meshgrid(np.linspace(0, 1, 60), np.linspace(-1, 1, 30), indexing='ij'); L = 1.62; s = S * L; q_ = L - s; th = np.minimum(np.clip(q_ - .22, 0, 9) * 3.2, 2.75) * peel; ds = L / 59; c_ = lambda a_: np.cumsum(a_[::-1], 0)[::-1] * ds; Y = -c_(np.sin(th)); Z = .70 - L + c_(np.cos(th)); wd = np.interp(s.ravel(), [0, .15, .35, .80, 1.25, 1.50, 1.62], [.30, .42, .46, .30, .33, .27, .04]).reshape(s.shape); X = .05 * (1 - S) + W * wd; cup = .05 * W ** 2; fr = v[v[:, 1] < .05]; tr = cKDTree(fr[:, [0, 2]]); i_ = tr.query(np.stack([X.ravel(), (.70 - s).ravel()], 1), k=40)[1]; base = fr[i_, 1].min(1).reshape(s.shape); base = gauss(base, 1.5) - .05; Y = Y + base * (1 - .0) + cup * np.cos(th); Z = Z + cup * np.sin(th); n_ = .03 * noise3(np.stack([X.ravel(), Z.ravel(), 0 * X.ravel()], 1), 3, 2).reshape(X.shape); a, g = grid(X, Y + n_, Z); N = P_normals(a, g); b = a + N * .035; col = np.tile(np.array((.66, .53, .37)), (len(a), 1)) * (1 + .18 * noise3(a, 2.5, 4))[:, None]; i = np.arange(60 * 30).reshape(60, 30); rim = np.concatenate([i[:, 0], i[-1, 1:], i[-2::-1, -1], i[0, -2:0:-1]]); k = len(a); r2 = np.roll(rim, -1); E_ = np.stack([rim, r2, r2 + k, rim + k], 1)
    if wrap < .999: obj('sole', np.concatenate([a, b]), np.concatenate([g, g[:, ::-1] + k, E_]), attrm('solem', .6, (4, .4, .04), (30, .3, .008)), np.concatenate([col, col * (1.0, .80, .72)]), parent=par)
    if wrap > 0:
        T = np.linspace(0, wrap, int(40 + 700 * wrap)); a = T * 2 * np.pi * 7.5; zc = -.62 + 1.18 * T + .10 * np.sin(a); rx = np.interp(zc, [-.9, -.5, 0, .5, .75], [.40, .40, .37, .56, .52]) + .03; ry = np.interp(zc, [-.9, -.5, 0, .5, .75], [.42, .44, .40, .33, .28]) + .03; C = np.stack([.04 + rx * np.sin(a), .0 - ry * np.cos(a), zc], 1); n = len(T); V = np.concatenate([C + (0, 0, h) for h in (-.10, .10)] + [C * (1.06, 1.08, 1) + (0, 0, h) for h in (-.085, .085)]); i = np.arange(n - 1); F_ = np.concatenate([np.stack([i + p * n, i + 1 + p * n, i + 1 + q * n, i + q * n], 1) for p, q in ((2, 3), (0, 2), (3, 1))]); obj('bandage', V, F_, mat('band_', lambda: cloth_mat('band_', (.66, .60, .48), 70, .5)), parent=par); return tuple(C[-1])
def nofoot(par, an, r=1.15):   # takes the plain shoe off
    import bmesh; o = [o for o in par.children if o.name.startswith('body')][-1]; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b, geom=[v for v in b.verts if (v.co - Vector(an)).length < r], context='VERTS'); b.to_mesh(o.data); b.free()
# ---------------------------------------------------------------- sledge and things
def ashm(): return wood_mat('ashw', (.40, .255, .12), .55, (6, 6, .7))
def sledge(par, L=16., half=0, load=1, w=3.0, sail=0, t=0, cutz=None):
    """A Nansen sledge that points to -x; the front is at x = 0. half: only the front part, sawn off behind"""
    A = mat('ashw', ashm); q = []; X = np.linspace(-.9, L, 50)
    for s in (-1, 1):
        zr = np.where(X < 1.6, .12 + .95 * ((1.6 - X) / 2.5) ** 2, .12); P_ = np.stack([X, 0 * X + s * w / 2, zr], 1); v, f = tubes(P_[None], np.full((1, 50), .15), 8); q.append((v, f)); P2 = np.array([(-.9, s * w / 2, 1.08), (1.4, s * w / 2, 1.0), (L, s * w / 2, 1.0)]); q.append(tubes(P2[None], np.full((1, 3), .13), 8))
        for x in np.arange(1.9, L - .2, 2.35): q.append(tubes(np.array([[(x, s * w / 2, .1), (x, s * w / 2, 1.0)]]), np.full((1, 2), .12), 8))
    for x in np.arange(.4, L, 1.15): q.append(timber((x, -w / 2 - .12, 1.1), (x, w / 2 + .12, 1.1), .34, .10, int(x * 9)))
    many(par, 'sledge', q, A)
    if half: many(par, 'sawn', [timber((L - .02, s * w / 2, 1.0), (L + .06, s * w / 2, 1.0), .24, .24, 3) for s in (-1, 1)], flat_('sawnw', (.62, .47, .27)))
    if load:
        C = mat('tank', lambda: cloth_mat('tank', (.34, .30, .19), 50, .6)); G = mat('bagf', lambda: cloth_mat('bagf', (.17, .105, .06), 30, .7)); R = mat('cord', lambda: cloth_mat('cord', (.55, .46, .30), 90, .3)); e = L - 1.0; n = max(2, int(e / 3.0))
        for i in range(n): a = 1.0 + e * i / n; v, f = block((e / n * .96, w * .95, 1.7 + .4 * ((i * 7) % 3) / 2), i + 2, 12, .45, .14); obj('bag', v + (a + e / n / 2, 0, 2.05), f, C if i % 2 == 0 else G, parent=par)
        v, f = lathe([(.001, -w * .62), (.62, -w * .60), (.74, -w * .5), (.72, 0), (.74, w * .5), (.62, w * .60), (.001, w * .62)], 30); v = np.array(v, float)[:, [0, 2, 1]]; v = v + (.05 * noise3(v, 1.5, 3))[:, None]; obj('roll', v + (1.0 + e * .52, 0, 3.35), f, G, parent=par)
        for x in np.linspace(1.6, L - .8, max(3, int(L / 2.6))): t_ = np.linspace(0, np.pi, 24); obj('lash', *tubes(np.stack([x + 0 * t_, -np.cos(t_) * (w / 2 + .1), 1.1 + 2.05 * np.sin(t_) ** .45], 1)[None], np.full((1, 24), .055), 6), R, parent=par)
    if sail: beam(par, (1.0, 0, 1), (1.0, 0, 9.0), .20, m=A, n=8); beam(par, (1.0, -2.5, 8.4), (1.0, 2.5, 8.4), .15, m=A, n=6); U, V = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(0, 1, 24), indexing='ij'); obj('sail', *grid(1.0 - 1.0 * np.sin(np.pi * np.clip(V * .9 + .05, 0, 1)) * (1 - .6 * U ** 2) * (1 + .15 * math.sin(t * 7)) - .1, 2.35 * U * (.85 + .15 * V), 3.6 + 4.7 * V), mat('sailw', lambda: cloth_mat('sailw', (.27, .22, .135), 40, .6)), parent=par)
def flat_(n, c, r=.8): return mat('f_' + n, lambda: Mat(n, c, rough=r).m)
def rope(par, P_, r=.075, knots=()):
    P_ = np.array(P_, float); m = mat('rope', lambda: (lambda m: (m.bump(m.noise(26, 3, .6, stretch=(1, 1, .35)), .6, .02), m.m)[1])(Mat('rope', (.50, .40, .24), rough=.95))); obj('rope', *tubes(P_[None], np.full((1, len(P_)), r), 8), m, parent=par); b, f = ico(1, 2)
    if len(knots): many(par, 'knot', [(b * (r * 2.3, r * 2.3, r * 2.0) * (1 + .15 * noise3(b, 2, i))[:, None] + np.array(k), f) for i, k in enumerate(knots)], m)
def hang(a, b, sag, n=24): a, b = np.array(a, float), np.array(b, float); q = np.linspace(0, 1, n)[:, None]; return a + (b - a) * q - np.array((0, 0, sag)) * 4 * q * (1 - q)
# ---------------------------------------------------------------- huskies
DOGS = (((.085, .085, .095), (.70, .70, .68)), ((.36, .20, .085), (.72, .66, .54)), ((.030, .028, .030), (.64, .62, .58)), ((.42, .40, .37), (.76, .76, .74)))
def husky(par, ph=0, i=0, look_=(0, 0), tongue=1, harness=1, lie=0):
    """A Greenland dog, facing -y, paws at z = 0, 3.6 high at the shoulder; ph = running"""
    c, w = DOGS[i % 4]; k, ph = gait(ph, 12); key = 'hk%d' % (i % 4)
    def bd():
        f = P.Field([-1.5, -2.9, -.1], [1.5, 4.0, 5.2], .055); E = f.ell; f.add(f.path([(0, -1.1, 2.75), (0, .5, 2.85), (0, 1.9, 2.75)], [.92, .82, .72]), .2, c); f.add(E((0, -1.3, 2.5), (.78, .75, .95)), .3); f.add(f.path([(0, -1.2, 3.1), (0, -1.9, 3.95)], [.72, .58]), .3)
        for s in (-1, 1):
            a, b = math.sin(ph + (0 if s > 0 else .6)), math.sin(ph + math.pi + (0 if s > 0 else .6)); l1, l2 = max(0, math.cos(ph + (0 if s > 0 else .6))), max(0, math.cos(ph + math.pi + (0 if s > 0 else .6))); m = 0 if lie else 1; f.add(f.path([(s * .48, -1.1, 2.5), (s * .50, -1.05 - .55 * a * m, 1.35), (s * .50, -1.1 - 1.15 * a * m, .28 + .7 * l1 * m)], [.42, .26, .18]), .14, c); f.add(E((s * .50, -1.28 - 1.15 * a * m, .18 + .7 * l1 * m), (.21, .32, .17)), .08)
            f.add(E((s * .45, 1.75, 2.35), (.44, .68, .82)), .2); f.add(f.path([(s * .48, 1.7 - .3 * b * m, 1.7), (s * .50, 2.25 - .75 * b * m, 1.05), (s * .50, 1.95 - 1.15 * b * m, .28 + .7 * l2 * m)], [.34, .20, .17]), .12); f.add(E((s * .50, 1.77 - 1.15 * b * m, .18 + .7 * l2 * m), (.21, .32, .17)), .08)
        f.add(f.path([(0, 2.45, 3.1), (0, 2.95, 3.9), (.1, 2.6, 4.6), (.15, 1.9, 4.55)], [.28, .38, .40, .22]), .15, c); f.tint(f.z - 1.55, w, .5); f.tint(np.maximum(np.abs(f.x) - .55, f.y + 1.45), w, .3); return f
    beast(par, key + 'b%d%d' % (k, lie), bd, (c, w), .34, 20000, .015, lambda s: (s[:, 2] < 1.5) | ((np.abs(s[:, 0]) < .55) & (s[:, 1] < -1.5)), dn=(0, .55, -.6)); g = empty(par, (0, -2.05, 4.25 + .10 * math.sin(ph * 2)), (look_[1], 0, look_[0]))
    def hdf():
        f = P.Field([-1.0, -1.75, -.95], [1.0, .95, 1.5], .032); E = f.ell; f.add(E((0, 0, .10), (.66, .66, .58)), .1, c); f.add(f.path([(0, -.45, -.10), (0, -1.28, -.20)], [.38, .235]), .16); f.add(f.path([(0, -.4, -.42), (0, -1.05, -.50 - .10 * tongue)], [.26, .15]), .05)
        for s in (-1, 1): f.add(E((s * .40, -.18, -.20), (.36, .42, .42)), .15); f.cut(E((s * .27, -.60, .16), (.11, .10, .09)), .05); q = f.path([(s * .40, .05, .50), (s * .50, .05, 1.16)], [.26, .05]); f.add(np.maximum(q, np.abs(f.y - .05) - .10).astype(np.float32), .08, c)
        f.cut(f.path([(-.20, -1.2, -.38), (0, -1.42, -.36), (.20, -1.2, -.38)], [.03, .035, .03]), .03, (.05, .012, .012)); f.add(E((0, -1.48, -.12), (.135, .10, .10)), .03, (.012, .010, .010)); f.tint(np.maximum(f.z + .05, f.y + .15), w, .15); f.tint(np.maximum(np.abs(np.abs(f.x) - .27) - .15, np.abs(f.z - .36) - .10), w, .1); f.tint(E((0, -1.48, -.12), (.16, .13, .13)), (.012, .010, .010), .02); return f
    beast(g, key + 'h', hdf, (c, w), .17, 9000, .012, lambda s: ((s[:, 2] < -.05) & (s[:, 1] < -.15)) | ((np.abs(np.abs(s[:, 0]) - .27) < .15) & (np.abs(s[:, 2] - .36) < .10) & (s[:, 1] < -.2)), dn=(0, .9, -.3), keep=lambda s: ~((np.abs(s[:, 0]) < .17) & (s[:, 1] < -1.36)) & (np.hypot(np.abs(s[:, 0]) - .27, s[:, 2] - .16) > .13)); eyes(g, [(s * .27, -.535, .16) for s in (-1, 1)], .105, (.16, .30, .42) if i % 2 == 0 else (.20, .10, .03), (0, 2))
    if tongue: f_ = np.linspace(0, 1, 10); v, f = tubes(np.stack([.03 * f_, -1.18 - .30 * f_, -.44 - .34 * f_ ** 1.5], 1)[None], (.15 * np.sqrt(np.clip(1.02 - f_ ** 4, 0, 1)) * (.75 + .25 * f_))[None], 12); obj('tongue', v * (1.15, 1, 1), f, flat_('tong', (.50, .15, .14), .5), parent=g)
    if harness:
        R = mat('dharn', lambda: cloth_mat('dharn', (.55, .47, .33), 60, .4)); t = np.linspace(0, 2 * np.pi, 40); obj('coll', *tubes(np.stack([(.78 * np.sin(t)), -1.45 + .35 * np.cos(t), 2.95 + .90 * np.cos(t)], 1)[None], np.full((1, 40), .09), 8), R, parent=par); obj('girth', *tubes(np.stack([1.0 * np.sin(t), -.1 + 0 * t, 2.85 + 1.0 * np.cos(t)], 1)[None], np.full((1, 40), .08), 8), R, parent=par)
        for s in (-1, 1): obj('trace', *tubes(np.array([[(s * .82, -1.3, 2.9), (s * 1.02, 0, 2.8), (s * .95, 1.8, 2.75), (0, 3.4, 2.4)]]), np.full((1, 4), .06), 6), R, parent=par)
    return g
# ---------------------------------------------------------------- hut and ship
def hut(par, smoke=1, t=0, W=34, lit=1):
    """The Main Base hut: a square house under a pyramid roof, a lower lean-to round it, half buried in snow"""
    R = np.random.RandomState(3); pl = []; w = W / 2
    def face_(a, b, c_, d, rows):   # one roof or wall side as boards, from the eaves a-b up to d-c_
        a, b, c_, d = [np.array(q, float) for q in (a, b, c_, d)]
        for i in range(rows):
            p, q = i / rows, (i + .93) / rows; A, B, C, D_ = a + (d - a) * p, b + (c_ - b) * p, b + (c_ - b) * q, a + (d - a) * q; n = unit(np.cross(b - a, d - a)) * (.10 + .04 * R.rand()); pl.append((np.stack([A, B, C, D_, A + n * 2, B + n * 2, C + n * .6, D_ + n * .6]), np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [3, 0, 4, 7]])))
    e, h, v_ = 4.2, 11.0, w + 7
    for a in range(4):
        r_ = np.array([[math.cos(a * np.pi / 2), -math.sin(a * np.pi / 2), 0], [math.sin(a * np.pi / 2), math.cos(a * np.pi / 2), 0], [0, 0, 1]]); T = lambda p: r_ @ np.array(p, float); face_(T((-w, -w, h)), T((w, -w, h)), T((.6, -.6, h + 11)), T((-.6, -.6, h + 11)), 15); face_(T((-v_, -v_, e)), T((v_, -v_, e)), T((w, -w, h + .5)), T((-w, -w, h + .5)), 11); face_(T((-v_ + .5, -v_ + .5, 0)), T((v_ - .5, -v_ + .5, 0)), T((v_ - .5, -v_ + .5, e)), T((-v_ + .5, -v_ + .5, e)), 5)
    V = np.concatenate([p for p, _ in pl]); F_ = np.concatenate([f + 8 * i for i, (_, f) in enumerate(pl)]); c = np.repeat(np.array([(.235, .145, .080)]) * R.uniform(.72, 1.25, (len(pl), 1)), 8, 0); obj('hutw', V, F_, attrm('hutm', .85, (2, .4, .04), (18, .4, .02)), c, smooth=False, parent=par); K = flat_('pipe', (.045, .045, .05), .5); beam(par, (5, -3, h + 4), (5, -3, h + 15), 1.1, m=K, n=6); box(par, (3, -v_ + .35, 2.1), (3.6, .3, 4.2), flat_('hdoor', (.08, .045, .025)))
    if lit:
        g = Mat('hwin', (.9, .6, .2)); g.b.inputs['Emission Color'].default_value = (1, .58, .18, 1); g.b.inputs['Emission Strength'].default_value = 3.5
        for x in (-9, 11): box(par, (x, -v_ + .3, 2.6), (2.6, .3, 1.9), g.m)
    X, Y = np.meshgrid(np.linspace(-34, 34, 120), np.linspace(-34, 34, 120), indexing='ij'); d = np.maximum(np.abs(X), np.abs(Y)) - v_; Z = np.clip(1 - np.abs(d + .5) / 9, 0, 1) ** 1.5 * (3.2 + 1.6 * noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .09, 2).reshape(X.shape) - 1.9 * np.exp(-((X - 1) / 14) ** 2) * (Y < 0)) - .5; kz = np.clip(.55 + .2 * Z, 0, 1)[..., None]; ob('drift', grid(X, Y, Z), (SHADE * 1.3 * (1 - kz) + SNOW * kz).reshape(-1, 3), snowmat(), par)
    if smoke: smoke(empty(par, (5, -3, h + 15)), t)
def aurora(par, t=0, sails=0):
    """The Aurora, a wooden whaler with three masts and a funnel; bow to -x, 44 long"""
    H = PR.shiphull(par, 44, 9.5, 6.0, 3.0, (.040, .034, .032), (.55, .48, .34), .7); M_ = wood_('mstx', (.42, .27, .13)); beam(par, (-19, 0, 2.6), (-30, 0, 6.4), .5, m=M_, n=6)
    for i, (x, h) in enumerate(((-12, 29), (0, 31), (13, 26))):
        beam(par, (x, 0, -.5), (x + .5, 0, h), .62, m=M_, n=8)
        for s in (-1, 1): PR.ropes(par, [[(x + .4, 0, h * .8), (x + k, s * H(x + k)[0], H(x + k)[1])] for k in (.4, 1.6, 2.8)], .07)
        if i == 0:
            for z, w in ((11, 13), (17, 11.5), (22.5, 9)): beam(par, (x - .6, -w / 2, z), (x - .6, w / 2, z), .30, m=M_, n=6); v, f = lathe([(.001, -w * .46), (.34, -w * .44), (.45, 0), (.34, w * .44), (.001, w * .46)], 14); obj('furl', np.array(v, float)[:, [0, 2, 1]] + (x - .6, 0, z + .38), f, flat_('furl', (.60, .55, .44)), parent=par)
        else: beam(par, (x, 0, 5.5), (x + 11, 0, 7), .30, m=M_, n=6); beam(par, (x, 0, 7.2), (x + 10, 0, 8.6), .8, m=flat_('furl', (.60, .55, .44)), n=6)
    PR.ropes(par, [[(-11.6, 0, 27), (-30, 0, 6.4)], [(.5, 0, 30), (-12, 0, 20)], [(13.5, 0, 25), (0, 0, 22)]], .06); v, f = lathe([(1.15, 0), (1.15, 8), (1.25, 8.1), (1.25, 8.6), (1.0, 8.6), (.95, 7)], 30); v = np.array(v, float); obj('funnel', v + (6.5, 0, 1.5), f, flat_('funn', (.055, .050, .050), .5), parent=par); box(par, (7, 0, 3.6), (5, 4.5, 2.4), flat_('deckh', (.55, .47, .32))); smoke(empty(par, (6.5, 0, 10.2)), t, 17, 22, 1.2, 4.2, 12, 1.1, (.07, .068, .07))
def wood_(k, c): return mat(k, lambda: wood_mat(k, c, .5, (5, 5, .5)))
