"""Insects, garden birds, flowers and farm things for the clay and tiny-world films. Every animal faces -y and stands on z = 0."""
import math
from tiny import *
from london import beast
def shell(name, c=None, rough=.25, coat=.6, attr=True): m = Mat(name, c, rough=rough, attr=attr); m.b.inputs['Coat Weight'].default_value = coat; m.b.inputs['Coat Roughness'].default_value = .12; m.bump(m.noise(30, 3, .6), .12, .006); return m.m
def black(): return Mat('blk', (.012, .010, .009), rough=.30).m
def eyem(c=(.010, .007, .006)): m = Mat('beye', c, rough=.10); m.b.inputs['Coat Weight'].default_value = 1; return m.m
def wingm(name='wing', c=(.80, .74, .60), a=.42):
    m = Mat(name, c, rough=.25); m.b.inputs['Alpha'].default_value = a; m.b.inputs['Coat Weight'].default_value = .5; m.b.inputs['Thin Film Thickness'].default_value = 380; return m.m
def legs(par, L, r=(.045, .020), m=None, name='leg'):
    """L: list of joint lists"""
    P_ = []
    for j in L:
        j = np.array(j, float); t = np.linspace(0, 1, len(j)); q = np.linspace(0, 1, 26); p = np.stack([np.interp(q, t, j[:, k]) for k in range(3)], 1)
        for _ in range(3): p[1:-1] = (p[:-2] + p[1:-1] * 2 + p[2:]) / 4
        P_.append(p)
    q = np.linspace(0, 1, 26); R_ = lerp(r[0], r[1], q) * (1 + .35 * np.exp(-((q[:, None] - np.array([1 / 3, 2 / 3])) / .035) ** 2).sum(1)); v, f = tubes(np.array(P_), np.tile(R_, (len(P_), 1)), 9); return obj(name, v, f, m or mat('blk', black), parent=par)
def wing_geo(L, W, veins=5, tip=.62, back_=.25, seed=0):
    """A membrane in the x (outward) / y plane with its veins"""
    n, k = 40, 14; u = np.linspace(0, 1, n); w = W * np.sin(np.pi * np.clip(u, 0, 1) ** tip) ** .75 * (1 - .15 * u); c = back_ * L * u ** 1.6; s = np.linspace(-.35, .65, k); X = np.repeat((u * L)[:, None], k, 1); Y = c[:, None] + w[:, None] * s[None]; Z = .035 * L * np.sin(u * 3)[:, None] + .012 * L * np.cos(s * 14)[None] * np.sin(np.pi * u)[:, None]; V = np.stack([X, Y, Z], 2); i = np.arange(n * k).reshape(n, k); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); T = []
    for j in [0, 3, 5, 7, 9, 11, 13][:veins + 2]: T.append(V[:, j])
    R_ = np.tile(.011 * L * (1.1 - .75 * u), (len(T), 1)); R_[0] *= 1.6; return (V.reshape(-1, 3), f), tubes(np.array(T), R_, 6)
def wings(par, key, L, W, at, ang, sweep=20, m=None, vm=None, tip=.62, back_=.25, y2=None, k2=.7):
    """ang = how far the wings are up, degrees"""
    (v, f), (a, b) = geo(('wing', key), lambda: wing_geo(L, W, tip=tip, back_=back_))
    for s in (-1, 1):
        for y, k, sw in ((0, 1, sweep), (y2, k2, sweep + 22)) if y2 is not None else ((0, 1, sweep),):
            e = empty(par, (s * at[0], at[1] + (y or 0), at[2])); e.rotation_euler = (0, math.radians(-s * ang), math.radians(s * sw)); g = empty(e); g.scale = (s * k, k, k); obj('wing', v, f, m or mat('wing', wingm), parent=g).visible_shadow = True; obj('vein', a, b, vm or mat('vein', lambda: Mat('vein', (.10, .055, .025), rough=.5).m), parent=g)
STAND = lambda z, sp=1.0, ys=(-.42, .02, .42): [[(s * .22, y * .5, z), (s * .62 * sp, y * 1.0, z + .16), (s * .86 * sp, y * 1.7, .16), (s * 1.02 * sp, y * 2.1 - .05, .02)] for s in (-1, 1) for y in ys]
def tuck(z): return [[(s * .20, y * .5, z), (s * .40, y * .9 + .05, z - .28), (s * .30, y * 1.0 + .25, z - .52), (s * .24, y * 1.0 + .42, z - .62)] for s in (-1, 1) for y in (-.40, .0, .40)]
def bee(par, ang=30, fly=0, key='bee'):
    """A bumble bee, about 2 long"""
    z = .62; Y, K, W_ = (.62, .33, .030), (.022, .016, .012), (.66, .60, .48)
    def bd():
        f = P.Field([-.85, -1.25, -.05], [.85, 1.35, 1.40], .022); f.add(f.ell((0, -.28, z + .04), (.47, .46, .45)), .1, Y); f.add(f.ell((0, .55, z - .03), (.55, .70, .50)), .10, K); f.add(f.ell((0, -.83, z - .06), (.33, .22, .30)), .05, K); f.cut(f.ell((0, .02, z + .62), (.8, .06, .25)), .05)
        f.tint(np.abs(f.y + .22) - .15, K, .05); f.tint(np.abs(f.y - .36) - .11, Y, .05); f.tint(.98 - f.y, W_, .06); f.tint(f.y + .70, K, .04); return f
    yel = lambda s: ((np.abs(s[:, 1] + .22) > .15) & (s[:, 1] < .02) & (s[:, 1] > -.68)) | (np.abs(s[:, 1] - .36) < .11); wh = lambda s: s[:, 1] > .98
    def go():
        f = bd(); v, q, c = f.mesh(); al = lambda s: (s[:, 1] > -.72); return (v, q, c), pelt(v, q, lambda s: al(s) & ~yel(s) & ~wh(s), 9000, .15, .0055, 1, (0, .5, 0)), pelt(v, q, lambda s: al(s) & yel(s), 8000, .16, .0055, 2, (0, .5, 0)), pelt(v, q, wh, 1500, .13, .0055, 3, (0, .6, 0))
    (v, q, c), a, b, d = geo(('beeb', key), go); obj('bee', v, q, mat('beebody', lambda: Mat('beebody', rough=.7, attr=True).m), c, parent=par)
    for g, n, cl in ((a, 'fk', (.030, .022, .016)), (b, 'fy', (.80, .44, .045)), (d, 'fw', (.80, .74, .62))): obj('fur', g[0], g[1], mat('bf' + n, lambda cl=cl, n=n: fur_mat(cl, 'bf' + n)), parent=par)
    v, f = ico(1, 4)
    for s in (-1, 1): obj('be', v * (.115, .13, .20) + (s * .255, -.88, z), f, mat('beye', eyem), parent=par)
    legs(par, [[(s * .10, -.98, z + .14), (s * .20, -1.16, z + .42), (s * .34, -1.46, z + .46)] for s in (-1, 1)], (.028, .024)); legs(par, tuck(z - .2) if fly else STAND(z - .22), (.062, .022)); wings(par, 'bee', 1.45, .56, (.20, -.18, z + .42), ang, 28 if fly else 58, y2=.18, k2=.68)
def ladybird(par, open_=0, key='lady'):
    """A seven-spot ladybird, 1.6 long"""
    C, K = (.62, .022, .010), (.012, .010, .009); SP = [(0, -.36), (.42, -.10), (-.42, -.10), (.30, .32), (-.30, .32), (.56, .30), (-.56, .30)][:7]
    def bd():
        f = P.Field([-.95, -1.1, -.05], [.95, 1.0, .98], .020); f.add(np.maximum(f.ell((0, .08, .16), (.80, .80, .72)), .14 - f.z), .04, C); f.tint(.21 - f.z * -1 * -1, K, .01) if 0 else None
        for x, y in SP: f.tint(np.hypot(f.x - x, f.y - y) - .125, K, .03)
        f.cut(np.maximum(np.abs(f.x) - .010, .55 - f.z + .3 * np.abs(f.y)), .03, K); f.tint(np.hypot(f.x, f.y + .56) - .15, K, .03); f.add(f.ell((0, -.66, .30), (.46, .26, .27)), .03, K)
        for s in (-1, 1): f.tint(f.ell((s * .33, -.74, .38), (.13, .15, .16)), (.82, .78, .66), .03)
        f.add(f.ell((0, -.88, .24), (.24, .16, .17)), .03, K); return f
    v, q, c = geo(key, lambda: bd().mesh()); obj('lady', v, q, mat('lady', lambda: shell('lady', rough=.18, coat=1)), c, parent=par); v, f = ico(.055, 3)
    for s in (-1, 1): obj('le', v + (s * .17, -.98, .29), f, mat('beye', eyem), parent=par)
    legs(par, [[(s * .4, y, .20), (s * .84, y * 1.2, .24), (s * 1.0, y * 1.35, .02)] for s in (-1, 1) for y in (-.5, .0, .5)], (.050, .022)); legs(par, [[(s * .08, -1.0, .32), (s * .17, -1.15, .42), (s * .27, -1.22, .40)] for s in (-1, 1)], (.020, .030))
def butterfly(par, ang=55, key='but', c=(.80, .20, .022)):
    """A tortoiseshell-like butterfly: wings 1.7 each"""
    K = np.array((.020, .014, .011)); c = np.array(c)
    def pl(fw):
        n, k = 110, 80; X, Y = np.meshgrid(np.linspace(0, 1.75, n), np.linspace(-1.15, 1.35, k), indexing='ij'); r = np.hypot(X, Y); a = np.arctan2(Y, X)
        R = (1.62 * np.clip(np.cos((a + .52) * 1.45), 0, 1) ** .42 * (1 + .04 * np.cos(a * 9)) if fw else 1.18 * np.clip(np.cos((a - .72) * 1.18), 0, 1) ** .45 * (1 + .05 * np.cos(a * 14))); g = r / np.maximum(R, 1e-3); ok = g < 1; Z = .05 * np.sin(r * 2.2) + .012 * np.cos(a * 22) * r; C = np.tile(c, (n, k, 1)) * (1.15 - .35 * r[..., None]); edge = smooth(.80, .86, g)[..., None]; C = C * (1 - edge) + K * edge; vein = (smooth(.86, .97, np.cos(a * 22)) * smooth(.25, .4, r))[..., None] * .75; C = C * (1 - vein) + K * vein
        for x, y, q, cl in (((.62, -.52, .12, K), (.92, -.66, .10, K), (1.05, -.30, .08, K), (1.28, -.80, .09, np.array((.80, .76, .66))), (.60, -.12, .10, K)) if fw else ((.35, .25, .20, K), (.72, .62, .06, np.array((.10, .24, .62))), (.52, .80, .06, np.array((.10, .24, .62))), (.88, .40, .06, np.array((.10, .24, .62))))): w = smooth(q, q * .7, np.hypot(X - x, Y - y))[..., None]; C = C * (1 - w) + cl * w
        i = np.arange(n * k).reshape(n, k); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1); m = ok[:-1, :-1] & ok[1:, :-1] & ok[1:, 1:] & ok[:-1, 1:]; return np.stack([X, Y, Z], 2).reshape(-1, 3), f[m], C.reshape(-1, 3)
    A, B = geo((key, 'w', tuple(c)), lambda: (pl(1), pl(0)))
    def wm(): m = Mat('bwing', rough=.6, attr=True); m.b.inputs['Sheen Weight'].default_value = .5; m.bump(m.noise(60, 2), .2, .006); return m.m
    for s in (-1, 1):
        for (v, f, cl), dz, da in ((A, .02, 0), (B, 0, -6)): e = empty(par, (s * .07, 0, .44 + dz)); e.rotation_euler = (0, math.radians(-s * (ang + da)), 0); o = obj('bw', v * (s, 1, 1), f, mat('bwing', wm), cl, parent=e); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .012
    def bd(): f = P.Field([-.25, -.75, .1], [.25, .95, .75], .016); f.add(f.ell((0, -.16, .42), (.13, .26, .14)), .05, (.05, .030, .018)); f.add(f.ell((0, .38, .38), (.085, .45, .09)), .05); f.add(f.ell((0, -.46, .43), (.10, .10, .10)), .03); return f
    beast(par, key + 'b', bd, ((.07, .042, .022),) * 2, .07, 2500, .004, dn=(0, .5, 0)); v, f = ico(.05, 3)
    for s in (-1, 1): obj('bue', v + (s * .075, -.50, .45), f, mat('beye', eyem), parent=par)
    q = np.linspace(0, 1, 20); A_ = np.array([np.stack([s * (.04 + .34 * q), -.52 - .52 * q, .48 + .34 * q - .06 * q ** 2], 1) for s in (-1, 1)]); v, f = tubes(A_, np.tile(.010 + .022 * smooth(.88, .97, q), (2, 1)), 7); obj('ant', v, f, mat('blk', black), parent=par); legs(par, [[(s * .05, y, .36), (s * .26, y - .05, .30), (s * .34, y - .12, .01)] for s in (-1, 1) for y in (-.25, -.08, .08)], (.018, .010))
def mosquito(par, ang=25, sip=1, full=0, key='mosq'):
    """2.2 long, long legs with white rings; the sucking tube touches the ground when sip = 1"""
    K = (.060, .040, .030); z = 1.05
    def bd():
        f = P.Field([-.4, -.75, .55], [.4, 1.55, 1.55], .016); f.add(f.ell((0, 0, z + .08), (.20, .31, .23)), .05, K); f.add(f.path([(0, .22, z), (0, .7, z - .08), (0, 1.35, z - .22)], [.10, .125 + .13 * full, .07]), .05, K if not full else (.28, .02, .015)); f.add(f.ell((0, -.40, z - .08), (.13, .13, .13)), .03, K)
        for i in range(6): f.tint(np.maximum(np.abs(f.y - .42 - i * .155) - .022, .4 - f.y), (.72, .66, .54), .02)
        return f
    beast(par, key + str(full), bd, ((.09, .065, .05),) * 2, .05, 1600, .0035, dn=(0, .5, 0)); v, f = ico(1, 3)
    for s in (-1, 1): obj('me', v * (.075, .085, .095) + (s * .085, -.44, z - .06), f, mat('beye', eyem), parent=par)
    tip = np.array((0, -.62, .0)) if sip else np.array((0, -1.15, z - .42)); legs(par, [[(0, -.50, z - .14), tuple(np.array((0, -.50, z - .14)) * .5 + tip * .5), tuple(tip)]], (.024, .012)); legs(par, [[(s * .04, -.50, z - .06), (s * .16, -.72, z + .06), (s * .30, -.98, z - .02)] for s in (-1, 1)], (.012, .008))
    J = [[(s * .10, y0, z - .05), (s * a, y1, z + h), (s * b, y2, .32), (s * c, y3, .015)] for s in (-1, 1) for y0, y1, y2, y3, a, b, c, h in ((-.15, -.55, -.95, -1.25, .55, .80, 1.05, .42), (.0, .10, .12, .10, .75, 1.10, 1.45, .45), (.15, .75, 1.25, 1.65, .55, .85, 1.0, .62))]; legs(par, J, (.026, .012)); W = []
    for j in J:
        j = np.array(j)
        for a, b, t in ((1, 2, .15), (1, 2, .85), (2, 3, .35), (2, 3, .8)): d = j[b] - j[a]; c_ = j[a] + d * t; W.append(np.stack([c_ - d * .045, c_, c_ + d * .045]))
    v, f = tubes(np.array(W), np.full((len(W), 3), .026), 8); obj('ring', v, f, mat('mring', lambda: Mat('mring', (.74, .68, .56), rough=.6).m), parent=par); wings(par, 'mosq', 1.45, .30, (.07, .08, z + .22), ang, 62, tip=.75, back_=.1)
def petal(L, W, cup=.2, tip=.7, notch=.0, n=16, k=9):
    u = np.linspace(0, 1, n); s = np.linspace(-1, 1, k); w = W * np.sin(np.pi * u ** tip) ** .7 * .5 + .02; X = u[:, None] * L * (1 - notch * (s[None] ** 2 < .1) * (u[:, None] > .97)); Y = w[:, None] * s[None]; Z = cup * L * np.sin(u * 2.4)[:, None] - .35 * cup * L * u[:, None] ** 3 + .10 * W * s[None] ** 2 + .02 * W * np.cos(s * 9)[None]; i = np.arange(n * k).reshape(n, k); return np.stack([X + 0 * Y, Y, Z + 0 * Y], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), np.repeat(u, k)
FL = dict(daisy=(21, 1.0, .26, .10, (.86, .84, .78), (.80, .74, .62), (.86, .46, .03), .30), pink=(8, .95, .56, .16, (.80, .12, .30), (.60, .05, .20), (.86, .50, .05), .26), blue=(15, .92, .34, .20, (.10, .17, .74), (.22, .10, .60), (.18, .06, .35), .24), poppy=(5, .92, 1.15, .42, (.80, .045, .015), (.30, .01, .01), (.03, .025, .03), .22), sun=(24, 1.0, .24, .12, (.90, .50, .02), (.80, .30, .01), (.12, .055, .02), .42))
def bloom_geo(kd, op, seed):
    N, L, W, cup, c0, c1, cc, r = FL[kd]; R = np.random.RandomState(seed); V, F_, C = [], [], []; o = 0
    for lay in range(2 if N > 10 else 1):
        for i in range(N):
            v, f, u = petal(L * R.uniform(.9, 1.08) * (1 - .14 * lay), W * R.uniform(.9, 1.1), cup); a = (i + .5 * lay) * 2 * np.pi / N + R.normal(0, .04); up = lerp(82, 6 + 12 * lay + (18 if kd == 'poppy' else 0), op) + R.normal(0, 4); up = math.radians(up); x = v[:, 0] * math.cos(up) - v[:, 2] * math.sin(up) + r * .55 * lerp(.4, 1, op); z = v[:, 0] * math.sin(up) + v[:, 2] * math.cos(up); y = v[:, 1] * lerp(.62, 1, op); V.append(np.stack([x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z + .02 * (i % 2)], 1)); F_.append(f + o); o += len(v); t = u[:, None]; C.append((np.array(c1) * (1 - t) + np.array(c0) * t) * R.uniform(.88, 1.1))
    n = 420; q = np.arange(n) + .5; rr = r * np.sqrt(q / n); th = q * 2.39996; b, bf = ico(.034 * r / .3, 1); P_ = np.stack([rr * np.cos(th), rr * np.sin(th), .13 * (1 - (rr / r) ** 2) * 1.3 + .05], 1); cv = (b[None] * (1, 1, 1.6) + P_[:, None]).reshape(-1, 3); cf = (bf[None] + (np.arange(n) * len(b))[:, None, None]).reshape(-1, 3); g = (np.array(cc) * (.55 + .75 * (rr / r)[:, None])); return np.concatenate(V), np.concatenate(F_), np.concatenate(C), cv, cf, np.repeat(g, len(b), 0)
def petalm(): m = Mat('petal', rough=.6, attr=True); m.b.inputs['Sheen Weight'].default_value = .25; m.b.inputs['Subsurface Weight'].default_value = .12; m.b.inputs['Subsurface Radius'].default_value = (.08, .05, .04); m.bump(m.noise(18, 3, .6, stretch=(1, 1, 1)), .25, .01); return m.m
def flower(par, kd='daisy', at=(0, 0, 0), h=2.2, s=1, op=1, seed=1, sway=0, tilt=(18, 0)):
    """Stem, two leaves, and a flower head that opens with op. Returns the head"""
    R = np.random.RandomState(seed); b = R.uniform(-.25, .25, 2); q = np.linspace(0, 1, 24); top = np.array((b[0] + .10 * sway, b[1], h)); C = np.stack([top[0] * q ** 2, top[1] * q ** 2, h * q], 1); g = empty(par, at); g.scale = (s,) * 3; v, f = tubes(C[None], (.055 - .018 * q)[None], 9); obj('stem', v, f, mat('stem', lambda: Mat('stem', (.10, .19, .035), rough=.6).m), parent=g); LV, LF, LC, o = [], [], [], 0
    for i in range(3): a = R.uniform(0, 6.28); v, f, u = petal(.95, .30, .35); p = C[5 + i * 4]; x, y = v[:, 0] * .9, v[:, 1]; LV.append(np.stack([p[0] + x * math.cos(a) - y * math.sin(a), p[1] + x * math.sin(a) + y * math.cos(a), p[2] + v[:, 2] + .4 * v[:, 0]], 1)); LF.append(f + o); o += len(v); LC.append(np.array((.075, .16, .028)) * (.8 + .6 * u[:, None]))
    obj('leafs', np.concatenate(LV), np.concatenate(LF), mat('leaf', leafm), np.concatenate(LC), parent=g); e = empty(g, tuple(top), (tilt[0] + R.uniform(-6, 6), tilt[1] + R.uniform(-8, 8) + 4 * sway, R.uniform(0, 360) if tilt[0] == 0 else 0)); k = round(op * 12) / 12; v, f, c, cv, cf, cc = geo(('bloom', kd, k, seed % 4), lambda: bloom_geo(kd, k, seed % 4)); o = obj('petals', v, f, mat('petal', petalm), c, parent=e); z = o.modifiers.new('s', 'SOLIDIFY'); z.thickness = .016; obj('disc', cv, cf, mat('disc', lambda: Mat('disc', rough=.8, attr=True).m), cc, parent=e); v, f = ico(1, 3); obj('cal', v * (.20, .20, .14) + (0, 0, -.06), f, mat('stem', lambda: Mat('stem', (.10, .19, .035), rough=.6).m), parent=e); return e
def feathered(par, key, bd, groups):
    """Body plus several coats: (mask, colour, length, number, thickness)"""
    def go(): v, q, c = bd().mesh(); return (v, q, c), [pelt(v, q, m, n, L, r, i + 1, (0, .9, -.25)) for i, (m, cl, L, n, r) in enumerate(groups)]
    (v, q, c), G = geo(('fe', key), go); obj(key, v, q, mat('birdskin', lambda: Mat('birdskin', rough=.7, attr=True).m), c, parent=par)
    for (a, b), (m, cl, L, n, r) in zip(G, groups): obj('feath', a, b, mat('ff%s' % (cl,), lambda cl=cl: fur_mat(cl, 'ff')), parent=par)
def tit(par, open_=0, turn_=0, nod=0, blink_=0, key='tit'):
    """A black-capped chickadee, about 2.6 long, perched"""
    K, W, G, B = (.014, .012, .012), (.80, .76, .68), (.17, .17, .18), (.60, .40, .24); z = 1.0; h = np.array((0, -.62, 1.62))
    def bd(): f = P.Field([-.95, -1.1, .1], [.95, 1.75, 2.3], .028); f.add(f.ell((0, 0, z), (.66, .86, .66)), .1, W); f.tint(z + .28 - f.z + .25 * f.y * 0, G, .2); f.tint(f.ell((0, .12, .55), (.60, .75, .40)), B, .3, .9); return f
    feathered(par, key + 'b', bd, [(lambda s: s[:, 2] > z + .22, (.22, .22, .235), .20, 7000, .010), (lambda s: (s[:, 2] <= z + .22) & (s[:, 2] > .62), (.80, .75, .66), .19, 6000, .010), (lambda s: s[:, 2] <= .62, (.66, .46, .30), .19, 3500, .010)])
    e = empty(par, tuple(h), (nod, 0, turn_))
    def hd():
        f = P.Field([-.62, -.75, -.62], [.62, .62, .62], .020); f.add(f.ell((0, 0, 0), (.50, .50, .46)), .1, W); f.tint(-(f.z - .10 + .22 * f.y * -1 * 0), K, .04); f.tint(np.maximum(f.z + .20, f.y - .1 - .4 * 0), K, .04); return f
    feathered(e, key + 'h', hd, [(lambda s: (s[:, 2] > .10) & ~((np.abs(np.abs(s[:, 0]) - .33) < .09) & (np.abs(s[:, 1] + .34) < .12) & (s[:, 2] < .20)), (.022, .020, .020), .11, 5000, .008), (lambda s: (s[:, 2] <= .10) & (s[:, 2] > -.22), (.84, .80, .72), .12, 3800, .008), (lambda s: (s[:, 2] <= -.22), (.022, .020, .020), .12, 2500, .008)])
    v, f = ico(.085, 3)
    for s in (-1, 1): obj('te', v + (s * .335, -.33, .10), f, mat('beye', eyem), parent=e); obj('tl', ico(.018, 2)[0] + (s * .375, -.40, .145), ico(.018, 2)[1], mat('glint', lambda: labm((1, 1, 1))), parent=e)
    for up, a in ((1, -4 - 16 * open_), (0, 14 * open_)):
        q = np.linspace(0, 1, 12); c = np.stack([0 * q, -.44 - .30 * q, (.035 if up else -.035) + (0 * q)], 1); g = empty(e); v, f = tubes(c[None], (.085 * (1 - q) ** .7 + .006)[None], 12); v = v * (1, 1, .62) + (0, 0, (.035 if up else -.035) * .38); r_ = math.radians(a); y, z_ = v[:, 1] + .44, v[:, 2]; v = np.stack([v[:, 0], y * math.cos(r_) - z_ * math.sin(r_) - .44, y * math.sin(r_) + z_ * math.cos(r_)], 1); obj('beak', v, f, mat('beak', lambda: Mat('beak', (.018, .016, .016), rough=.35).m), parent=g)
    def fe(L, W_, n=7):   # a closed wing or tail: overlapping long feathers
        V, F_, C, o = [], [], [], 0
        for i in range(n): v, f, u = petal(L * (1 - .07 * i), W_, .02, .55, n=20, k=7); v = v + (0, i * W_ * .32, -.02 * i); V.append(v); F_.append(f + o); o += len(v); ed = np.abs(v[:, 1] - i * W_ * .32) > W_ * .30; C.append(np.where(ed[:, None], (.58, .57, .55), (.075, .075, .085)))
        return np.concatenate(V), np.concatenate(F_), np.concatenate(C)
    v, f, c = geo('titwing', lambda: fe(1.35, .24)); T = lambda: Mat('quill', rough=.55, attr=True).m
    for s in (-1, 1): g = empty(par, (s * .60, -.36, 1.40)); X_ = unit(np.array((s * .02, .95, -.26))); Z_ = unit(np.array((s * .93, .0, .32))); Z_ = unit(Z_ - X_ * (X_ @ Z_)); Y_ = np.cross(Z_, X_); g.rotation_euler = Matrix(np.stack([X_, Y_, Z_], 1).tolist()).to_euler(); w_ = v * (1, 1 if Y_[2] < 0 else -1, 1); w_[:, 2] -= .30 * np.abs(w_[:, 1]) ** 1.5; o = obj('tw', w_, f, mat('quill', T), c, parent=g); o.modifiers.new('s', 'SOLIDIFY').thickness = .03
    v, f, c = geo('tittail', lambda: fe(1.45, .20, 5)); g = empty(par, (-.12, .55, .92), (-14, 0, 90)); o = obj('tail', v, f, mat('quill', T), c, parent=g); o.modifiers.new('s', 'SOLIDIFY').thickness = .02
    lg = lambda: Mat('tleg', (.10, .10, .12), rough=.5).m; legs(par, [[(s * .20, .0, .5), (s * .22, -.05, .28), (s * .22, -.02, .05)] for s in (-1, 1)], (.050, .040), mat('tleg', lg)); legs(par, [[(s * .22, -.02, .06), (s * (.22 + a * .10), -.18, .085), (s * (.22 + a * .17), -.33, -.02)] for s in (-1, 1) for a in (-1, 0, 1)] + [[(s * .22, -.02, .06), (s * .22, .12, .07), (s * .22, .22, -.02)] for s in (-1, 1)], (.036, .022), mat('tleg', lg))
def chick(par, open_=1, h=1.0, t=0, key='chick'):
    """A nestling stretching its neck, wide open yellow-edged mouth pointing up"""
    S_ = (.62, .33, .25); n = round(h * 8) / 8
    def bd(): f = P.Field([-.55, -.6, -.5], [.55, .55, 1.45], .022); f.add(f.ell((0, .05, 0), (.46, .46, .45)), .1, S_); f.add(f.path([(0, 0, .2), (0, .06, .45 + .2 * n), (0, .0, .70 + .30 * n)], [.24, .17, .19]), .1); f.add(f.ell((0, .02, .74 + .30 * n), (.29, .30, .26)), .08); Z = .74 + .30 * n; f.cut(f.path([(0, -.06, Z + .06), (0, -.50, Z + .36)], [.17, .36]), .03, (.60, .10, .05)); return f
    zz = .74 + .30 * n; beast(par, key + str(n), bd, ((.36, .33, .31),) * 2, .22, 900, .007, dn=(0, .3, .3), keep=lambda s: (s[:, 1] > -.05) & ((s[:, 2] > zz) | (s[:, 2] < .35))); v, f = ico(1, 3)
    for s in (-1, 1): obj('ce', v * (.10, .10, .10) + (s * .22, -.08, zz + .03), f, mat('chlid', lambda: Mat('chlid', (.18, .085, .085), rough=.5).m), parent=par)
    e = empty(par, (0, -.12, zz + .10), (-38, 0, 0)); q = np.linspace(0, 1, 24, endpoint=False) * 2 * np.pi; o = max(.05, open_)
    for up in (1, -1):   # the two halves of the beak, like a scoop
        n_, k = 14, 15; u = np.linspace(0, 1, n_); a = np.linspace(-np.pi / 2, np.pi / 2, k); w = .25 * np.cos(u * np.pi / 2) ** .6 + .004; X = w[:, None] * np.sin(a)[None]; Y = -(.06 + .42 * u)[:, None] + 0 * X; Z = up * (.13 * (1 - u ** 2)[:, None] * np.cos(a)[None]); V = np.stack([X, Y, Z], 2).reshape(-1, 3); th = -up * math.radians(6 + 36 * o); y, z = V[:, 1], V[:, 2]; V = np.stack([V[:, 0], y * math.cos(th) - z * math.sin(th), y * math.sin(th) + z * math.cos(th)], 1); i = np.arange(n_ * k).reshape(n_, k); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); rim = np.maximum(np.abs(np.tile(a, n_)) > 1.18, np.repeat(u, k) > .80)[:, None]; c = np.where(rim, (.88, .58, .06), (.78, .16, .06)); m = obj('gape', V, f, mat('gape', lambda: Mat('gape', rough=.35, attr=True).m), c, parent=e); m.modifiers.new('s', 'SOLIDIFY').thickness = .045
    v, f = ico(1, 3); obj('throat', v * (.15, .03, .11 * o + .01) + (0, .0, 0), f, mat('throat', lambda: Mat('throat', (.10, .008, .008), rough=.5).m), parent=e); obj('tongue', v * (.075, .17, .022) + (0, -.17, -.02 - .10 * o), f, mat('tng', lambda: Mat('tng', (.70, .16, .10), rough=.3).m), parent=empty(e, (0, 0, 0), (-14 * o, 0, 0)))
def nest(par, r=1.5, h=.85, seed=1):
    def go():
        R = np.random.RandomState(seed); n = 1500; a0 = R.uniform(0, 6.28, n); ph = R.uniform(-1.5, 1.5, n); ln = R.uniform(.5, 1.6, n); q = np.linspace(-.5, .5, 12); a = a0[:, None] + q[None] * ln[:, None]; rr = r + .30 * np.cos(ph)[:, None] + .16 * np.sin(q * 5 + a0[:, None]) * R.uniform(-1, 1, n)[:, None] - .55 * smooth(.0, -1.5, ph)[:, None]; z = h * .5 + h * .55 * np.sin(ph)[:, None] + .28 * q[None] * R.uniform(-1, 1, n)[:, None]; P_ = np.stack([rr * np.cos(a), rr * np.sin(a), z], 2); T = tubes(P_, np.tile(R.uniform(.012, .030, n)[:, None], (1, 12)) * (1 - .5 * np.abs(q) * 2), 5); c = np.array((.34, .20, .085)) * R.uniform(.35, 1.5, n)[:, None] * np.stack([np.ones(n), R.uniform(.85, 1.08, n), R.uniform(.7, 1.2, n)], 1); return T, np.repeat(c, 60, 0)
    (v, f), c = geo(('nest', r, h, seed), go); obj('nest', v, f, mat('twig', lambda: Mat('twig', rough=.9, attr=True).m), c, parent=par); q = np.linspace(0, 1, 14); v, f = lathe([(max(.001, r * 1.02 * math.sin(x * 1.45)), h * .62 * (1 - math.cos(x * 1.45)) + .02) for x in q], 40); obj('bowl', v, f, mat('bowl', lambda: Mat('bowl', (.13, .075, .035), rough=1).m), parent=par)
def caterpillar_geo(ph=0, n=9):
    f = P.Field([-.22, -1.05, -.02], [.22, 1.05, .62], .028); y = np.linspace(-.82, .82, n); G = (.22, .42, .045)
    for i, a in enumerate(y): z = .17 + .16 * max(0, math.sin((a + 1) * 2.0 + ph)); f.add(f.ell((0, a, z), (.155, .145, .155)), .03, G if i else (.42, .22, .05)); f.tint(f.ell((0, a, z + .15), (.03, .10, .05)), (.80, .78, .30), .03)
    return f.mesh()
def caterpillar(par, ph=0): k = int(round(ph / 6.283 * 6)) % 6; v, f, c = geo(('cat', k), lambda: caterpillar_geo(k * 1.0472)); return obj('cat', v, f, mat('cater', lambda: shell('cater', rough=.45, coat=.3)), c, parent=par)
def beanm(name='choc', c=(.105, .040, .016)): m = Mat(name, c, rough=.32); m.b.inputs['Coat Weight'].default_value = .35; m.bump(m.noise(5, 4, .6), .10, .02); m.bump(m.noise(40, 2), .06, .004); return m.m
def chocolate(par, nx=4, ny=6, w=1.0, gone=None, h=.32):
    """A bar of nx * ny pieces lying flat, centre at 0. gone(i, j) = how far a piece has left, 0..1"""
    def go():   # one piece: a slab with a raised, bevelled top and a pressed line
        f = P.Field([-w * .56, -w * .56, -.05], [w * .56, w * .56, h + .22], .020); q = w * .5; bx = lambda a, z0, z1, r: np.sqrt(np.maximum(np.abs(f.x) - a + r, 0) ** 2 + np.maximum(np.abs(f.y) - a + r, 0) ** 2 + np.maximum(np.maximum(z0 + r - f.z, f.z - z1 + r), 0) ** 2) - r; f.add(bx(q - .004, 0, h * .55, .02).astype(np.float32), .02, (1, 1, 1)); sl = np.maximum(np.maximum(np.abs(f.x), np.abs(f.y)) - q * .86 + (f.z - h * .5) * .55, f.z - h - .10); f.add(np.broadcast_to(sl, f.d.shape).astype(np.float32), .03); f.cut(np.broadcast_to(np.maximum(np.abs(np.maximum(np.abs(f.x), np.abs(f.y)) - q * .50) - .018, h + .07 - f.z), f.d.shape).astype(np.float32), .03); return f.mesh()
    v, f, c = geo(('choc', w, h), go)
    for i in range(nx):
        for j in range(ny):
            g = gone(i, j) if gone else 0
            if g >= 1: continue
            e = empty(par, ((i - (nx - 1) / 2) * w, (j - (ny - 1) / 2) * w, 0), (0, 0, 0)); e.scale = (1 - g,) * 3; obj('choc', v, f, mat('choc', beanm), parent=e)
def foil(par, w, d, seed=1):
    def go():
        n = 150; x, y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-d / 2, d / 2, n), indexing='ij'); p = np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1); e = np.maximum(np.abs(x) / (w / 2), np.abs(y) / (d / 2)); z = .10 * np.abs(noise3(p, 2.2, seed)).reshape(n, n) + .05 * np.abs(noise3(p, 6, seed + 1)).reshape(n, n) + 1.1 * smooth(.80, 1.05, e) * (1 + .5 * noise3(p, 1.3, seed + 2).reshape(n, n)); i = np.arange(n * n).reshape(n, n); return np.stack([x, y, z], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    v, f = geo(('foil', w, d, seed), go); return obj('foil', v, f, mat('foil', lambda: Mat('foil', (.86, .74, .50), rough=.26, metal=1).m), parent=par)
def cocoaflower(par, s=1, seed=1):
    """Hangs from a thin stalk: five pointed white sepals bent back, five yellow hooded petals, dark red needles. About 2 wide, looks along -z"""
    g = empty(par); g.scale = (s,) * 3; V, F_, C, o = [], [], [], 0
    def put(v, f, c, a): nonlocal o; V.append(np.stack([v[:, 0] * math.cos(a) - v[:, 1] * math.sin(a), v[:, 0] * math.sin(a) + v[:, 1] * math.cos(a), v[:, 2]], 1)); F_.append(f + o); o += len(v); C.append(c)
    for i in range(5):
        a = i * 1.2566; v, f, u = petal(1.05, .42, -.30, .62); v = v * (1, 1, -1); put(v + (.10, 0, .03), f, np.array((.82, .66, .60)) * (1 - .25 * (1 - u[:, None])), a)
    c = np.concatenate(C); obj('sep', np.concatenate(V), np.concatenate(F_), mat('petal', petalm), c, parent=g).modifiers.new('s', 'SOLIDIFY').thickness = .03; fl = P.Field([-.95, -.95, -.85], [.95, .95, .25], .022); fl.add(fl.ell((0, 0, .02), (.20, .20, .14)), .04, (.72, .66, .42))
    for i in range(5):
        a = i * 1.2566 + .628; q = lambda r, z, w=0: (r * math.cos(a) - w * math.sin(a), r * math.sin(a) + w * math.cos(a), z); fl.add(fl.ell(q(.33, -.12), (.17, .17, .20)), .05, (.84, .74, .40)); fl.add(fl.path([q(.42, -.26), q(.58, -.22), q(.70, -.34)], [.045, .035, .04]), .03, (.80, .62, .16)); fl.add(fl.ell(q(.78, -.42), (.13, .13, .10)), .04, (.88, .62, .07)); a2 = a + .628; fl.add(fl.path([(0, 0, -.05), (.17 * math.cos(a2), .17 * math.sin(a2), -.30), (.22 * math.cos(a2), .22 * math.sin(a2), -.68)], [.05, .040, .012]), .02, (.34, .030, .045))
    fl.add(fl.path([(0, 0, 0), (0, 0, -.40)], [.06, .03]), .03, (.86, .80, .62)); v, f, c = geo('cocf', lambda: fl.mesh()); obj('coc', v, f, mat('cocf', lambda: Mat('cocf', rough=.5, sss=.1, attr=True).m), c, parent=g); v, f = tubes(np.array([[(0, 0, .05), (.03, 0, .5), (0, .04, 1.0), (.0, .10, 1.6)]], float), np.array([[.06, .035, .035, .05]]), 10); obj('stk', v, f, mat('stk', lambda: Mat('stk', (.50, .20, .14), rough=.6).m), parent=g); return g
def pod(par, L=2.6, W=.72, c=(.70, .30, .03), seed=1):
    """A ripe cocoa pod hanging down from 0"""
    def go():
        n, k = 90, 80; u = np.linspace(0, 1, n); a = np.linspace(0, 2 * np.pi, k, endpoint=False); r = W * np.sin(np.pi * np.clip(u * .97 + .015, 0, 1) ** .85) ** .62 * (1 - .20 * u); rr = r[:, None] * (1 - .10 * np.abs(np.cos(a * 5))[None] ** 6) ; p = np.stack([rr * np.cos(a), rr * np.sin(a), np.repeat(-u[:, None] * L, k, 1)], 2); q = p.reshape(-1, 3); nz = noise3(q, 5, seed); q = q * (1 + .03 * nz)[:, None] * (1, 1, 1); i = np.arange(n * k).reshape(n, k); j = np.roll(i, -1, 1); f = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); t = smooth(-.3, .5, noise3(q, 1.3, seed + 4) + (np.repeat(u, k) - .5))[:, None]; return q, f, np.array(c) * (1 - t) + np.array((.62, .10, .02)) * t
    v, f, cl = geo(('pod', L, W, c, seed), go); obj('pod', v, f, mat('pod', lambda: shell('pod', rough=.5, coat=.2)), cl, parent=par); v, f = tubes(np.array([[(0, 0, -.05), (0, .05, .25), (0, .25, .5)]], float), np.array([[.10, .08, .11]]), 10); obj('ps', v, f, mat('bark', barkm), parent=par)
def midge(par, ang=30, key='midge'):
    """The cocoa midge: a tiny humpbacked fly, 1.5 long here"""
    z = .55
    def bd(): f = P.Field([-.4, -.7, .1], [.4, 1.0, 1.0], .016); f.add(f.ell((0, -.05, z + .08), (.22, .30, .26)), .05, (.085, .050, .030)); f.add(f.path([(0, .15, z), (0, .5, z - .05), (0, .82, z - .10)], [.13, .14, .06]), .05, (.13, .075, .040)); f.add(f.ell((0, -.40, z - .02), (.13, .12, .13)), .03, (.05, .03, .02)); return f
    beast(par, key, bd, ((.16, .10, .06),) * 2, .07, 1500, .0035, dn=(0, .5, 0)); v, f = ico(1, 3)
    for s in (-1, 1): obj('me', v * (.075, .085, .095) + (s * .08, -.45, z), f, mat('beye', eyem), parent=par)
    q = np.linspace(0, 1, 16); A_ = np.array([np.stack([s * (.05 + .20 * q), -.50 - .42 * q, z + .05 + .18 * q], 1) for s in (-1, 1)]); v, f = tubes(A_, np.tile(.018 + .010 * np.sin(q * 40), (2, 1)), 7); obj('ant', v, f, mat('blk', black), parent=par); legs(par, [[(s * .10, y * .5, z - .08), (s * .46, y, z + .06), (s * .60, y * 1.6, .015)] for s in (-1, 1) for y in (-.35, .05, .42)], (.028, .012)); wings(par, 'midge', 1.05, .34, (.07, -.02, z + .30), ang, 60, tip=.7, back_=.1)
def pin(par, L=5):
    """A steel dressmaker's pin: the head is a ball of radius .75"""
    v, f = ico(.75, 5); obj('ph', v, f, mat('pinh', lambda: shell('pinh', (.75, .02, .02), .12, 1, attr=False)), parent=par); v, f = lathe([(.16, -.6), (.16, -L * .8), (.01, -L)], 24); obj('pn', v, f, mat('steel', lambda: Mat('steel', (.75, .76, .78), rough=.18, metal=1).m), parent=par)
def patch(par, kind, H, S, n, t=0, seed=1, h=1.6, grow=1):
    """A field of 'wheat', 'rice' or 'corn' that bends in the wind"""
    g0, h, grow = grow, h * grow, 1; R = np.random.RandomState(seed); m = int(math.sqrt(n)); g = (np.arange(m) + .5) / m * 2 * S - S; X, Y = np.meshgrid(g, g); x = X.ravel() + R.normal(0, .25 * S / m, m * m); y = Y.ravel() + R.normal(0, .25 * S / m, m * m); x, y = np.clip(x, -S + .05, S - .05), np.clip(y, -S + .05, S - .05); k = len(x); hh = h * R.uniform(.85, 1.12, k) * grow; q = np.linspace(0, 1, 9)[None]; wv = .20 * np.sin(t * 2.4 + x * .9 + y * .4) + .08 * np.sin(t * 4.7 + x * 2 + y); bx = (.10 + wv * (.5 if kind == 'corn' else 1)) * hh; by = R.normal(0, .06, k) * hh; z0 = H(x, y); C = np.stack([x[:, None] + bx[:, None] * q ** 2, y[:, None] + by[:, None] * q ** 2, z0[:, None] - .05 + (hh + .05)[:, None] * q], 2); tp = C[:, -1]; d = unit(C[:, -1] - C[:, -2]); r0 = dict(wheat=.012, rice=.012, corn=.040)[kind]; sc = dict(wheat=(.62, .42, .12), rice=(.36, .42, .09), corn=(.14, .24, .045))[kind]; v, f = tubes(C, np.tile(r0 * (1 - (.75 if kind == 'corn' else .4) * q), (k, 1)), 5); obj('stalks', v, f, mat('stk' + kind, lambda: Mat('stk' + kind, sc, rough=.7).m), parent=par); r = np.random.RandomState(seed + 9)
    def lv(per, L, W, c0, c1, z_, dr):   # long arching leaves
        a = r.uniform(0, 6.283, (k, per)); u = np.linspace(0, 1, 7); P0 = np.stack([C[:, int(z * 8)] for z in z_], 1); ln = L * r.uniform(.7, 1.2, (k, per)) * grow; X_ = ln[..., None] * u; Zz = ln[..., None] * (.75 * u - dr * u ** 2); D_ = np.stack([np.cos(a), np.sin(a), 0 * a], 2); D_[..., 0] += .8 * wv[:, None]; Q = P0[:, :, None] + D_[:, :, None] * X_[..., None]; Q[..., 2] += Zz; sd = np.stack([-np.sin(a), np.cos(a), 0 * a], 2)[:, :, None] * (W * np.sin(np.pi * (u * .9 + .08)) ** .8)[None, None, :, None]; VV = np.stack([Q - sd, Q + (0, 0, -W * .5), Q + sd], 3).reshape(-1, 3); N_ = k * per; b = np.arange(N_)[:, None, None] * 21; i = np.arange(6)[None, :, None] * 3; f1 = (b + i + np.array([0, 1, 4, 3])).reshape(-1, 4); f2 = (b + i + np.array([1, 2, 5, 4])).reshape(-1, 4); t_ = r.rand(N_)[:, None]; c = np.array(c0) * (1 - t_) + np.array(c1) * t_; obj('blades', VV, np.concatenate([f1, f2]), mat('blade', lambda: leafm('blade')), np.repeat(c, 21, 0), parent=par)
    def ears(cnt, L, W, gr, c0, c1, droop, spread):   # grains in rows along the bent top
        W, gr = W * g0, gr * g0; u = np.linspace(0, 1, cnt); tt = u[None, :, None]; dd = d + np.stack([wv, by, 0 * wv], 1) * .8; dd = unit(dd); base = tp[:, None] + dd[:, None] * tt * L + np.stack([np.sign(bx + .001) * .6, 0 * bx, 0 * bx - 1], 1)[:, None] * droop * tt ** 2 * L; sd = unit(np.cross(dd, (0, 1, .1))); ot = np.cross(sd, dd); an = np.arange(cnt) * 2.4; off = (sd[:, None] * np.cos(an)[None, :, None] + ot[:, None] * np.sin(an)[None, :, None]) * W * (1 - .5 * tt) * spread; p = (base + off).reshape(-1, 3); ax = unit((dd[:, None] * .8 + off / (W * spread + 1e-6) * .5 + (0, 0, -droop) * tt).reshape(-1, 3)); s1 = unit(np.cross(ax, (0, .3, 1))); s2 = np.cross(ax, s1); gl = gr * 2.1; O = np.array([(0, 0, 0), (1, 0, .4), (0, 1, .4), (-1, 0, .4), (0, -1, .4), (0, 0, 1)]); VV = p[:, None] + s1[:, None] * O[None, :, :1] * gr + s2[:, None] * O[None, :, 1:2] * gr + ax[:, None] * O[None, :, 2:] * gl; T_ = np.array([(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (5, 1, 2), (5, 2, 3), (5, 3, 4), (5, 4, 1)]); FF = (T_[None] + np.arange(len(p))[:, None, None] * 6).reshape(-1, 3); t_ = r.rand(len(p))[:, None]; obj('grain', VV.reshape(-1, 3), FF, mat('grain', lambda: Mat('grain', rough=.55, attr=True).m), np.repeat(np.array(c0) * (1 - t_) + np.array(c1) * t_, 6, 0), parent=par); return base, dd
    if kind == 'wheat':
        lv(2, .55 * h / 1.6, .018, (.50, .38, .12), (.68, .50, .18), (.35, .55), .9); base, dd = ears(26, .34 * h / 1.6, .035, .020, (.62, .38, .09), (.86, .60, .20), .10, 1); a = np.arange(8); st = base[:, 3::3][:, :8]; e_ = st + (dd[:, None] * .26 + r.normal(0, .035, st.shape)) * g0; v, f = tubes(np.stack([st, (st + e_) / 2, e_], 2).reshape(-1, 3, 3), np.tile([.004, .003, .0008], (st.shape[0] * st.shape[1], 1)), 3); obj('awn', v, f, mat('awn', lambda: Mat('awn', (.82, .62, .26), rough=.6).m), parent=par)
    elif kind == 'rice': lv(4, .85 * h / 1.6, .020, (.18, .30, .045), (.42, .46, .10), (.25, .4, .55, .75), .95); ears(34, .62 * h / 1.6, .055, .018, (.62, .50, .14), (.80, .64, .24), .62, 1)
    else:
        lv(8, 1.05 * h / 2.6, .060, (.07, .17, .025), (.19, .32, .055), (.15, .25, .38, .5, .6, .72, .85, .95), 1.25); ears(46, .50 * h / 2.6, .030, .016, (.62, .46, .16), (.74, .58, .26), .05, 1); a = r.uniform(0, 6.283, (k, 6)); u = np.linspace(0, 1, 6); e_ = np.stack([np.cos(a), np.sin(a), 0 * a + 1.5], 2) * .24 * h / 2.6; T_ = tp[:, None, None] - d[:, None, None] * .05 + e_[:, :, None] * u[None, None, :, None] - np.array((0, 0, .16)) * (u ** 2)[None, None, :, None]; v, f = tubes(T_.reshape(-1, 6, 3), np.tile(.016 * (1 - .4 * u), (k * 6, 1)), 5); obj('tassel', v, f, mat('tassel', lambda: Mat('tassel', (.66, .50, .20), rough=.8).m), parent=par); i = np.arange(k); a = r.uniform(0, 6.283, k); p = C[:, 4]; ax = unit(np.stack([np.cos(a) * .55, np.sin(a) * .55, 0 * a + 1], 1)); u = np.linspace(0, 1, 9); L_ = .50 * h / 2.6; E_ = p[:, None] + ax[:, None] * u[None, :, None] * L_; v, f = tubes(E_, np.tile(.085 * h / 2.6 * np.sin(np.pi * (u * .86 + .10)) ** .6, (k, 1)), 10); obj('cob', v, f, mat('cob', lambda: (lambda m: m.bump(m.noise(34, 1, kind='ShaderNodeTexVoronoi'), .8, .02).m)(Mat('cob', (.86, .52, .04), rough=.4))), parent=par); H_ = p[:, None] + ax[:, None] * u[None, :, None] * L_ * .62; v, f = tubes(H_, np.tile(.105 * h / 2.6 * (1 - .35 * u), (k, 1)), 9); obj('husk', v, f, mat('husk', lambda: Mat('husk', (.30, .40, .10), rough=.7).m), parent=par)
def cow(par, graze=0, step=0, chew=0, key='cow'):
    """A black and white cow facing -y, back at about 5"""
    k = 12; i = int(round(step / (2 * math.pi) * k)) % k; a = i * 2 * math.pi / k; W, K, PK = (.80, .76, .70), (.022, .018, .016), (.66, .33, .28); gz = round(graze * 6) / 6
    def bd():
        f = P.Field([-1.75, -4.6, -.1], [1.75, 2.9, 6.0], .062); E = f.ell; f.add(E((0, .3, 3.75), (1.12, 2.35, 1.18)), .1, W); f.add(E((0, 1.7, 4.0), (1.02, .95, 1.0)), .3); f.add(E((0, -1.35, 3.85), (.92, .9, 1.12)), .3); f.add(E((0, 1.35, 2.65), (.55, .6, .42)), .2, PK); f.add(f.path([(-.55, 2.35, 4.55), (.55, 2.35, 4.55)], [.35, .35]), .3, W)
        for s in (-1, 1):
            for y in (1.15, 1.55): f.add(f.path([(s * .22, y, 2.38), (s * .23, y, 2.12)], [.09, .06]), .04, PK)
            for y, o in ((-1.35, 0), (1.95, math.pi / 2)):
                w = math.sin(a + o + (s > 0) * math.pi) * (step != 0); lf = max(0, math.cos(a + o + (s > 0) * math.pi)) * (step != 0); kn = (s * .58, y - .30 * w - .2 * lf, 1.75 + .15 * lf); ft = (s * .58, y - .62 * w + .25 * lf, .30 + .30 * lf); f.add(f.path([(s * .60, y, 3.3), kn, ft], [.52, .27, .20]), .2, W); f.add(E((ft[0], ft[1] - .05, ft[2] - .12), (.25, .29, .19)), .04, (.06, .045, .035))
        n0 = np.array((0, -1.9, 4.3)); hd = np.array((0, lerp(-3.15, -3.25, gz), lerp(5.0, 1.25, gz))); f.add(f.path([tuple(n0), tuple((n0 + hd) / 2 + (0, -.12, .12)), tuple(hd)], [.82, .60, .46]), .3, W); an = math.radians(lerp(38, 78, gz)); fd = np.array((0, -math.cos(an), -math.sin(an))); up = np.array((0, -math.sin(an), math.cos(an))) * -1; up = np.array((0, math.sin(an) * -1, math.cos(an))); at = lambda x, y, z: tuple(hd + np.array((x, 0, 0)) + fd * y + up * z); f.add(f.path([at(0, -.1, 0), at(0, .6, -.02), at(0, 1.10, -.10)], [.48, .37, .31]), .12, W); f.add(f.ell(at(0, 1.22, -.10), (.36, .30, .29)), .10, PK)
        for s in (-1, 1): f.cut(f.ell(at(s * .17, 1.47, -.02), (.075, .09, .07)), .03, (.10, .03, .03)); f.add(f.path([at(s * .38, -.12, .20), at(s * .72, -.18, .22), at(s * .98, -.12, .08)], [.10, .17, .07]), .05, K); f.add(f.path([at(s * .22, -.20, .38), at(s * .32, -.24, .62)], [.10, .05]), .03, (.62, .52, .38))
        p = np.stack(np.broadcast_arrays(f.x + 3, f.y, f.z), -1).reshape(-1, 3); nz = noise3(p, .62, 11).reshape(f.d.shape); m = (f.z > 1.6) & (f.y > -2.6 + 0 * f.z); wt = np.clip((nz - .02) / .05, 0, 1) * np.clip((f.z - 1.5) / .3, 0, 1) * np.clip((f.y + 2.5) / .1, 0, 1); pk = np.clip((f.c[..., 1:2] / (f.c[..., :1] + 1e-6) - .75) / .1, 0, 1); f.c = f.c * (1 - wt[..., None] * pk) + np.array(K, np.float32) * wt[..., None] * pk
        for s in (-1, 1): f.tint(f.ell(at(s * .36, .30, .10), (.24, .42, .34)), K, .05)
        return f, at
    def go():
        f, at = bd(); v, q, c = f.mesh(); bk = lambda s: noise3(s + (3, 0, 0), .62, 11) > .02; ok = lambda s: (s[:, 2] > 1.2) & (s[:, 1] > -2.5); return (v, q, c), pelt(v, q, lambda s: ok(s) & ~bk(s) & ~((np.abs(s[:, 1] - 1.35) < .75) & (s[:, 2] < 2.75)), 26000, .11, .009, 1, (0, .4, -.7)), pelt(v, q, lambda s: ok(s) & bk(s) & (s[:, 2] > 1.7), 20000, .11, .009, 2, (0, .4, -.7)), [at(s * .43, .42, .16) for s in (-1, 1)]
    (v, q, c), A_, B_, ey = geo((key, i if step else 99, gz), go); obj('cow', v, q, mat('cowh', lambda: Mat('cowh', rough=.7, attr=True).m), c, parent=par); obj('fur', *A_, mat('cfw', lambda: fur_mat((.80, .76, .70), 'cfw')), parent=par); obj('fur', *B_, mat('cfk', lambda: fur_mat((.030, .025, .022), 'cfk')), parent=par); v, f = ico(.10, 3)
    for p in ey: obj('ce', v + p, f, mat('beye', eyem), parent=par)
    q = np.linspace(0, 1, 20); sw = .35 * math.sin(chew * 2); T_ = np.stack([sw * q ** 1.5, 2.6 + .42 * np.sin(q * 1.8), 4.7 - 2.7 * q ** 1.3], 1); v, f = tubes(T_[None], (.10 * (1 - .55 * q))[None], 9); obj('tail', v, f, mat('cowt', lambda: Mat('cowt', (.78, .74, .68), rough=.8).m), parent=par); R = np.random.RandomState(2); e = T_[-1]; v, f = tubes(e + np.stack([np.zeros((160, 3)), R.normal(0, .06, (160, 3)) + (0, 0, -.3), R.normal(0, .10, (160, 3)) + (0, .03, -.65)], 1), np.tile([.020, .015, .004], (160, 1)), 4); obj('tuft', v, f, mat('cfk', lambda: fur_mat((.030, .025, .022), 'cfk')), parent=par)
def pat(par, r=1.0, dry=0, seed=1):
    """A cow pat: a few soft rounds, one on the other; dry = grey-brown with cracks"""
    def go():
        n, k = 60, 140; u = np.linspace(0, 1, n); a = np.linspace(0, 2 * np.pi, k, endpoint=False); lob = 1 + .10 * np.sin(a * 3 + seed) + .06 * np.sin(a * 5 + 2 * seed); X = u[:, None] * lob[None] * np.cos(a)[None]; Y = u[:, None] * lob[None] * np.sin(a)[None]; p = np.stack([X, Y, 0 * X], 2).reshape(-1, 3); st = .11 * smooth(1.0, .88, u) + .10 * smooth(.72, .60, u) + .09 * smooth(.42, .30, u); z = st[:, None] * (1 + .25 * noise3(p, 2.0, seed).reshape(n, k)) + .015 * np.sin(u[:, None] * 60 + 3 * noise3(p, 1.2, seed + 3).reshape(n, k)) * smooth(1, .9, u)[:, None]; i = np.arange(n * k).reshape(n, k); j = np.roll(i, -1, 1); return np.stack([X, Y, z], 2).reshape(-1, 3) * r, np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4)
    def m(): d_ = dry; c = V3((.085, .050, .022), (.30, .235, .16), d_); q = Mat('pat', c, rough=lerp(.38, .95, d_)); q.mul(q.ramp(q.noise(3, 5, .7), [(.32, (.6, .56, .5)), (.66, (1.25, 1.2, 1.1))])); q.bump(q.noise(9, 4, .7), .6, .03); q.bump(q.noise(5.5, 2, kind='ShaderNodeTexVoronoi'), .3 + .7 * d_, .04) ; return q.m
    v, f = geo(('pat', r, seed), go); return obj('pat', v, f, mat('pat%d' % round(dry * 12), m), parent=par)
def dungbeetle(par, step=0, key='dungb'):
    """A dung beetle, 1.9 long, black and glossy, head down"""
    K = (.020, .017, .022)
    def bd():
        f = P.Field([-.8, -1.15, .0], [.8, 1.05, 1.05], .020); f.add(np.maximum(f.ell((0, .32, .32), (.62, .70, .52)), .12 - f.z), .04, K); f.add(np.maximum(f.ell((0, -.40, .34), (.58, .42, .44)), .12 - f.z), .03, K); f.add(np.maximum(f.ell((0, -.82, .24), (.36, .30, .16)), .10 - f.z), .04, K); f.cut(np.maximum(np.abs(f.x) - .010, -.02 - f.y), .02)
        for i in range(-4, 5):
            if i: f.cut(np.maximum(np.abs(f.x - i * .125 * (1 - .25 * (f.y - .3) ** 2)) - .012, .0 - f.y), .012)
        return f
    v, q, c = geo(key, lambda: bd().mesh()); obj('db', v, q, mat('dbs', lambda: shell('dbs', rough=.16, coat=1)), c, parent=par); w = lambda s, o: .14 * math.sin(step + o + (s > 0) * math.pi); legs(par, [[(s * .40, y, .22), (s * .86, y * 1.1 + w(s, o), .34), (s * 1.0, y * 1.5 + e + w(s, o), .03)] for s in (-1, 1) for y, e, o in ((-.45, -.2, 0), (.1, .1, 2), (.55, .3, 4))], (.075, .030)); v, f = ico(.05, 3)
    for s in (-1, 1): obj('be', v + (s * .27, -.80, .33), f, mat('beye', eyem), parent=par)
