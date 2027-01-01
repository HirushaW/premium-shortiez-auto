"""Kit for the beach at Mai Khao, Phuket, 26 December 2004, made for wood.py: holiday people in summer clothes, a ten-year-old girl, a guard, parasols, sunbeds, a sand slope with a sea whose level can rise, sizzling froth, a flood front, the hotel with balconies, a classroom with a film of the 1946 wave, a hazard sign."""
from pelee import *
from mary import soften
SAND, SAND2, WET = np.array((.66, .50, .28)), np.array((.58, .42, .22)), np.array((.36, .26, .15)); SKW, SKT = (.64, .40, .28), (.40, .23, .125); TEAL = ((.030, .17, .22), (.050, .30, .33), (.16, .46, .44)); FO = (.84, .82, .72)
MORN = [(0, (.84, .66, .44)), (.28, (.56, .68, .62)), (.65, (.17, .44, .56)), (1, (.06, .25, .44))]; BROWN = ((.085, .10, .085), (.17, .18, .13), (.33, .31, .22))
LGS = [((-.62, 0, -10.2), (0, -1, 0)), ((.62, 0, -10.2), (0, -1, 0))]; DN = [((-1.6, -.4, -5), (-.6, .7, -.3)), ((1.6, -.4, -5), (.6, .7, -.3))]; HDN = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
K = .74   # the girl's size
LOOK = dict(
 tilly=dict(cloth=(.66, .060, .11), hose=SKW, skin=SKW, hcol=(.62, .40, .13), bob=1.9, iris=(.08, .22, .34), who=dict(age=-.3, nose=.66, nosew=.80, brow=.5, jaw=.84), kid=1.2, skirt=1, belt=(.66, .060, .11)),
 holly=dict(cloth=(.10, .36, .40), hose=SKW, skin=SKW, hcol=(.46, .27, .09), bob=1.35, iris=(.08, .22, .34), who=dict(age=-.3, nose=.66, nosew=.80, brow=.5, jaw=.84), kid=1.2, skirt=1, belt=(.10, .36, .40)),
 dad=dict(cloth=(.085, .26, .30), hose=(.50, .40, .24), skin=SKW, hcol=(.16, .085, .035), hair=(.50, .14, .034, 1300), iris=(.08, .18, .26), who=dict(age=.35, nose=1.0, jaw=1.05), cut=1),
 mum=dict(cloth=(.74, .46, .10), hose=SKW, skin=SKW, hcol=(.30, .085, .030), bob=1.7, iris=(.10, .20, .10), who=dict(age=.1, nose=.85, nosew=.9, brow=.7), kid=.55, skirt=1, belt=(.60, .36, .07)),
 guard=dict(cloth=(.36, .46, .52), hose=(.045, .055, .085), skin=SKT, hcol=(.010, .010, .012), hair=(.30, .12, .032, 1400), iris=(.045, .025, .015), who=dict(age=.25, nose=.85, nosew=1.15, jaw=1.0), cap=(.045, .055, .085), badge=1),
 a=dict(cloth=(.70, .62, .46), hose=(.50, .07, .045), skin=SKW, hcol=(.42, .40, .36), hair=(.40, .14, .034, 1000), who=dict(age=.9, nose=1.1), cut=1, fat=.4),
 b=dict(cloth=(.16, .30, .12), hose=SKW, skin=SKT, hcol=(.012, .010, .012), bob=2.1, iris=(.045, .025, .015), who=dict(age=.1, nose=.8, nosew=1.1), kid=.5, skirt=1, belt=(.10, .20, .08)),
 c=dict(cloth=(.62, .20, .05), hose=(.10, .16, .26), skin=(.20, .10, .055), hcol=(.012, .010, .010), hair=(.30, .10, .034, 1800), iris=(.045, .025, .015), who=dict(age=.2, nosew=1.2), cut=1),
 d=dict(cloth=(.30, .12, .26), hose=SKW, skin=SKW, hcol=(.66, .50, .22), bob=1.2, who=dict(age=.4, nose=.95), kid=.4, skirt=1, belt=(.20, .08, .18)),
 e=dict(cloth=(.12, .20, .40), hose=(.60, .54, .40), skin=SKW, hcol=(.05, .03, .015), hair=(.6, .14, .034, 1300), who=dict(age=.3, nose=1.05), cut=1))
def bob_geo(L, ln, seed=1, part=.25):
    f = P.Field([-1.7, -1.45, -3.4], [1.7, 1.7, 1.45], .034); E = f.ell; f.add(E((0, .16, .22), (1.09, 1.17, 1.06)), .1)
    q = np.linspace(0, 1, 5); [f.add(f.path([(s * (.90 + .16 * k), .12 + .05 * k, .10 - L * k) for k in q], [.36, .36, .34, .30, .12]), .22) for s in (-1, 1)]; [f.add(f.path([(x * (1 + .1 * k), .78 - .10 * k, .1 - L * 1.08 * k) for k in q], [.52, .50, .44, .36, .12]), .25) for x in (-.55, 0, .55)]
    f.cut(f.path([(0, -1.5, -.02), (0, -.50, -.06)], [.70, .66]), .10); f.cut(f.path([(0, -1.6, -.8), (0, -.35, -.85)], [.74, .70]), .10); f.cut(f.path([(0, -.2, -1.6), (0, .15, -3.3)], [.62, .55]), .15)
    X, Y, Z = f.x, f.y, f.z; a = np.arctan2(X - part * np.clip(Z, 0, 1), -Y + .25); f.d = (f.d + .035 * np.abs(np.sin(a * 11 + 1.3 * np.sin(Z * 1.3 + seed))) + .012 * np.sin(a * 31 + Z * 2)).astype(np.float32); v, q_, c = f.mesh(); return v, q_
def bob(g, col, L=1.9, seed=1):
    """Loose hair cut in one smooth shape, as a block cutter would carve it"""
    v, f = geo(('bob', L, seed), lambda: bob_geo(L, 0, seed)); m = mat('lockb%s' % (col,), lambda: Mat('lockb', col, rough=.8).m); return obj('bob', v, f, m, parent=g)
def one(par, k, mood, arms=DN, hands=HDN, legs=LGS, rot=(0, 0, 0), gaze=(0, 0), **kw):
    """Somebody on the beach, bare feet at z = -10.4; k names the look"""
    w = {**LOOK[k], **kw}; kid, cut, cap, badge, sk, fat = (w.pop(q, 0) for q in ('kid', 'cut', 'cap', 'badge', 'skirt', 'fat')); H = [(None if h is None else dict(h, dirt=0, lines=0), q) for h, q in hands]
    bl = w.pop('bob', 0); w['hair'] = None if bl else w.get('hair')
    if w['hair'] is None and not bl: w.pop('hair')
    w['belt'] = None; g = londoner(par, mood, arms, H, legs, band=0, cuffs=0, buttons=0, headkw=dict(dirt=0, rot=rot, gaze=gaze), body=dict(sleeve=.10 if not badge else .8, skirt=sk), fat=fat, seed=len(k) + ord(k[0]) % 5, **w)
    if bl: bob(g, w['hcol'], bl)
    if kid: soften(g, kid)
    if legs:
        o = [o for o in par.children if o.name.startswith('body')][-1]; n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = o.data.color_attributes[0]; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4)
        for s, (an, hint) in zip((-1, 1), legs):
            an = np.array(an, float); kn = P.elbow(np.array([s * .55, .12, -5.0]), an, hint, 2.75, 2.65); u = an - kn; L = np.linalg.norm(u); u = u / L; q = (v - kn) @ u; d = np.linalg.norm(v - kn - u * np.clip(q, 0, L)[:, None], axis=1); ft = np.linalg.norm(v - an - (0, -.45, -.1), axis=1)
            if cut: m = ((d < .75) & (q > .25)) | (ft < 1.25); c[m, :3] = w['skin']
            elif not badge: c[ft < 1.25, :3] = w['skin']
        a.data.foreach_set('color', c.ravel())
    if badge:
        C = flat('uni', (.045, .055, .085)); b, f = ico(1, 3); obj('badge', b * (.16, .05, .20) + (.62, -.74, -2.75), f, flat('gold', (.72, .50, .12), .3), parent=par); [obj('epa', *(lambda v, f: (v + (s * 1.05, .1, -1.83), f))(*block((.62, .42, .10), 2, 6, .04, .01)), C, parent=par) for s in (-1, 1)]
    if cap:
        C = flat('capg', cap); v, f = lathe([(1.0, 0), (1.06, .05), (1.06, .42), (1.34, .62), (1.30, .74), (.9, .86), (.001, .90)], 60); e = empty(g, (0, .08, .42), (-5, 0, 0)); obj('capt', np.array(v, float) * (1, 1.10, 1), f, C, parent=e); A, B = np.meshgrid(np.linspace(-1.0, 1.0, 30), np.linspace(0, 1, 8), indexing='ij'); rr = 1.0 + .50 * B * np.cos(A * 1.4).clip(0); obj('peak', *grid(np.sin(A) * rr, -np.cos(A) * rr * 1.10, .05 - .20 * B), C, parent=e); b, f = ico(1, 3); obj('cbad', b * (.15, .06, .17) + (0, -1.18, .28), f, flat('gold', (.72, .50, .12), .3), parent=e)
    return g
def girl(r, at, yaw, mood, arms=DN, hands=HDN, legs=LGS, rot=(0, 0, 0), gaze=(0, 0), lean=0, k='tilly', s=K, lift=0): e = empty(r, (at[0], at[1], at[2] + 10.45 * s + lift), (lean, 0, yaw)); e.scale = (s,) * 3; g = one(e, k, mood, arms, hands, legs, rot, gaze); g.scale = (1.28,) * 3; return e
def grown(r, k, at, yaw, mood, arms=DN, hands=HDN, legs=LGS, rot=(0, 0, 0), gaze=(0, 0), lean=0, lift=0, s=1.): e = empty(r, (at[0], at[1], at[2] + 10.45 * s + lift), (lean, 0, yaw)); e.scale = (s,) * 3; one(e, k, mood, arms, hands, legs, rot, gaze); return e
def stride(ph, run=0):
    a, c = math.sin(ph), math.cos(ph)
    if not run: return [((-.55, -1.5 * a, -10.2 + .6 * max(0, c)), (0, -1, 0)), ((.55, 1.5 * a, -10.2 + .6 * max(0, -c)), (0, -1, 0))]
    L = lambda q, l: (-2.5 * q + .5, -9.6 + 2.4 * max(0, l)); f1, f2 = L(a, c), L(-a, -c); return [((-.5, *f1), (0, -1, .1)), ((.5, *f2), (0, -1, .1))]
def rush(ph, a=1.): q = math.sin(ph); return [((-1.35, -.9 + 1.4 * q, -3.4 + .5 * q), (-.5, 1, -.4)), ((1.35, -.9 - 1.4 * q, -3.4 - .5 * q), (.5, 1, -.4))], [(FIST, aim((.1, -.9, .5), (1, 0, 0))), (FIST, aim((-.1, -.9, .5), (-1, 0, 0)))]
def clone(e, par, at, yaw=0, s=None):
    """The same figure once more: shapes are shared, so a crowd costs little"""
    def cp(o, p): q = o.copy(); bpy.context.scene.collection.objects.link(q); q.parent = p; q.matrix_parent_inverse = o.matrix_parent_inverse.copy(); [cp(c, q) for c in list(o.children)]; return q
    q = cp(e, par); q.location = at; q.rotation_euler = (e.rotation_euler[0], e.rotation_euler[1], math.radians(yaw)); q.scale = (s,) * 3 if s else e.scale; return q
# ---------------------------------------------------------------- beach and water
SL = .085
def land(x, y): return np.where(y < 6, .25 - .02 * (y - 6), .25 - SL * (y - 6)) + .10 * np.sin(x * .35 + y * .2) * np.clip((16 - y) / 20, .1, 1)
def yedge(lv): return 6 + (.25 - lv) / SL
def sands(r, lv=-1.4, y0=-26, x=(-70, 70)):
    ye = yedge(lv)
    def col(X, Y, Z): n = noise3(np.stack([X.ravel(), Y.ravel() * .7, 0 * X.ravel()], 1), .30, 5).reshape(X.shape); k = Y + 1.4 * n; return np.where((k > ye - 3.2)[..., None], WET, np.where((n > .28)[..., None], SAND * 1.10, np.where((n > -.25)[..., None], SAND, SAND2)))
    return ground(r, land, col, x, (y0, 60), (460, 360), 'sand', 1.3)
def froth(r, t, lv=-1.4, w=3.0, x=(-34, 34), n=900, seed=1, s=(.14, .55), dy=0, boil=1):
    """Foam that sizzles: bubbles that grow, pop and come again, along the water's edge"""
    R = np.random.RandomState(seed); q = R.rand(n, 6); X = x[0] + (x[1] - x[0]) * q[:, 0]; ph = (q[:, 1] + t * (.9 + q[:, 2]) * boil) % 1; Y = yedge(lv) + dy + 1.1 * np.sin(X * .32 + t * .5) + .5 * np.sin(X * .9 - t * .3) + w * (q[:, 3] ** 1.4) + .10 * np.sin(t * 9 + q[:, 4] * 20); S = (s[0] + (s[1] - s[0]) * q[:, 5] ** 2) * np.minimum(1, ph * 6) * (1 - .0 * ph) * (ph < .94); b, f = ico(1, 2); k = S > .02
    many(r, 'froth', [(b * (q_ * 1.2, q_, q_ * .8) + (a, c, lv + .05 + .25 * q_), f) for a, c, q_ in zip(X[k], Y[k], S[k])], flat('froth', FO, .9)); Xs = np.linspace(*x, 400); e = yedge(lv) + dy + 1.1 * np.sin(Xs * .32 + t * .5) + .5 * np.sin(Xs * .9 - t * .3); V = np.concatenate([np.stack([Xs, e + o_, 0 * Xs + lv + .09], 1) for o_ in (-.25, w * .62 + .0)]); V[400:, 1] += .6 * np.sin(Xs * 1.7 + 2) + .5 * np.sin(Xs * 3.1 + t); i = np.arange(399); obj('fsheet', V, np.stack([i, i + 1, i + 401, i + 400], 1), flat('froth', FO, .9), parent=r)
def water(r, t, lv=-1.4, amp=.25, c=TEAL, far=150, bands=5, foamy=1, **k):
    """The sea at level lv, with long low lines of foam coming in"""
    y0 = yedge(lv) - .9; wsea(r, t, lv, y0, far, 130, 18, amp, c, FO, shore=4, **k); froth(r, t, lv)
    if foamy:
        R = np.random.RandomState(7); P_, Q = [], []
        for i in range(bands): y = y0 + 4 + ((i * 5.2 - t * 1.6) % (bands * 5.2)); xs = np.linspace(-50, 50, 200); P_.append(np.stack([xs, y + 1.2 * np.sin(xs * .16 + i * 2) + .5 * np.sin(xs * .5 + i), 0 * xs + lv + amp * .8], 1)); Q.append((.10 + .035 * (y - y0) ** .7) * (1 + .6 * np.sin(xs * .8 + i * 3)).clip(.15))
        lit(lines(r, P_, Q, glow(FO, .95), 5, 'fband'))
def parasol(par, at, c=((.62, .055, .035), (.80, .74, .58)), s=1., tilt=(0, 0, 0)):
    g = empty(par, at, tilt); g.scale = (s,) * 3; beam(g, (0, 0, -1), (0, 0, 13.6), .22, m=flat('pole', (.62, .55, .42)), n=8); n = 8; V, F_, C = [], [], []
    for i in range(n):
        a = np.linspace(i, i + 1, 9) * 2 * np.pi / n; q = np.linspace(.02, 1, 10); A, Q = np.meshgrid(a, q, indexing='ij'); rr = 6.2 * Q; z = 13.8 - 2.6 * Q ** 1.7 - .22 * np.sin((A * n / 2 / np.pi - i) * np.pi) * Q ** 2; v, f = grid(rr * np.cos(A), rr * np.sin(A), z); F_.append(f + sum(map(len, V))); V.append(v); C.append(np.tile(c[i % 2], (len(v), 1)))
    obj('paras', np.concatenate(V), np.concatenate(F_), vcol('paras', .9), np.concatenate(C), parent=g); return g
def sunbed(par, at, yaw=0, c=(.80, .74, .58), tow=(.10, .36, .40)):
    g = empty(par, at, (0, 0, yaw)); W = flat('bedw', (.40, .24, .11)); [beam(g, (x, -5, 1.5), (x, 3.4, 1.5), .25, m=W, n=6) for x in (-1.9, 1.9)]; [beam(g, (x, y, 0), (x, y, 1.5), .22, m=W, n=6) for x in (-1.9, 1.9) for y in (-4.4, 2.8)]
    v, f = block((3.7, 8.2, .45), 2, 12, .15, .03); obj('pad', v + (0, -.9, 1.85), f, flat('pad', c), parent=g); v, f = block((3.7, 4.2, .45), 3, 12, .15, .03); e = empty(g, (0, 3.2, 1.9), (48, 0, 0)); obj('pad', v + (0, 2.0, 0), f, flat('pad', c), parent=e); v, f = block((2.6, 7.0, .16), 4, 12, .06, .02); obj('tow', v + (0, -1.2, 2.14), f, flat('tow', tow), parent=g); return g
def castle_(par, at, s=1., k=1.):   # a sandcastle; k: 1 whole, 0 washed flat
    g = empty(par, at); g.scale = (s, s, s * max(.05, k)); S = flat('scast', tuple(SAND * .82)); L = [((0, 0), 1.1, 2.6), ((-1.7, .3), .75, 1.7), ((1.7, .2), .75, 1.8), ((-.9, -1.3), .6, 1.2), ((1.0, -1.3), .6, 1.2)]
    for (x, y), a, h in L: v, f = lathe([(a * 1.25, 0), (a, h * .8), (a * 1.15, h * .82), (a * 1.15, h), (.001, h)], 28); obj('tower', np.array(v) + (x, y, 0), f, S, parent=g)
    if k > .5: beam(g, (0, 0, 2.5), (0, 0, 4.4), .07, m=flat('pole', (.62, .55, .42)), n=5); obj('flag', np.array([(0, 0, 4.4), (1.2, 0, 4.15), (1.2, 0, 4.05), (0, 0, 3.7)], float), np.array([(0, 1, 2, 3)]), flat('flagr', (.62, .055, .035)), parent=g)
def beachset(r, t=0, n=5, y=(-4, 3), skip=(), seed=3):
    R = np.random.RandomState(seed); X = (-17, -10.5, 11, 18, 25, -25)
    for i in range(n):
        if i in skip: continue
        q = R.uniform(*y); parasol(r, (X[i], q, .2), ((.62, .055, .035), (.80, .74, .58)) if i % 2 == 0 else ((.050, .26, .30), (.80, .74, .58)), .95, (0, 4 - 8 * R.rand(), 20 * i)); sunbed(r, (X[i] - 2.6, q - .5, .25), 170 + 10 * R.rand(), tow=((.10, .36, .40), (.74, .46, .10), (.62, .055, .035))[i % 3])
def sky_(r, st=MORN, **k): sky(r, st, k.get('z0', -4), k.get('z1', 90), k.get('y', 190))
def morning(r, st=MORN, clouds=1, fog=((.66, .66, .54), 70, 210, .40)): pr(fog=fog); sun(r, 3.7, (-9, -11, 13), (1, .97, .90)); sky_(r, st); disc(r, 20, 62, 6, (.80, .30, .10), 186) if clouds else None
def flood(r, t, yf, H_=14, c=BROWN, x=(-70, 70), trail=70):
    """The tsunami on the beach: not a surfer's wave but a front of brown, torn water that does not stop"""
    old = lost.S1, lost.S2, lost.S3; lost.S1, lost.S2, lost.S3 = [np.array(q) for q in c]; lost.bore(r, t, yf, H_, x, fs=.5); lost.S1, lost.S2, lost.S3 = old
def sign(par, at, s=1.):
    """The tsunami hazard sign: a wave, a slope and somebody running up"""
    g = empty(par, at); g.scale = (s,) * 3; beam(g, (-2.6, .2, -9), (-2.6, .2, 3), .3, m=flat('post', (.34, .33, .31)), n=8); beam(g, (2.6, .2, -9), (2.6, .2, 3), .3, m=flat('post', (.34, .33, .31)), n=8); box(g, (0, 0, 0), (9.4, .3, 9.4), flat('sgb', (.80, .78, .68)), 1, .05); B, W = flat('sgbl', (.030, .13, .36)), flat('sgw', (.82, .80, .70)); box(g, (0, -.16, 0), (8.8, .2, 8.8), B, 1, .05)
    def poly(P_, m, y=-.30): P_ = np.array(P_, float); n = len(P_); c = P_.mean(0); V = np.array([(x, y, z) for x, z in [*P_, c]]); i = np.arange(n); obj('ply', *quads(V, np.stack([i, (i + 1) % n, 0 * i + n, 0 * i + n], 1)), m, smooth=False, parent=g)
    poly([(-1.2, -3.9), (4.1, -3.9), (4.1, .9)], W); a = np.linspace(0, 1, 24); q = [( -4.1 + 3.6 * k, -3.9 + 2.7 + 1.9 * k ** 2) for k in a] ; w = [(-4.1, -3.9)] + [(-4.1 + 2.9 * k, -2.4 + 3.4 * k ** 1.6) for k in a] + [(-.75 + .55 * math.sin(k * 3.0), 1.0 - .9 * k) for k in a[3:16]] + [(-1.25 - .25 * k, -.1 - 3.8 * k) for k in a]; c = np.array([(-2.2, -2.6)]); P_ = np.array(w); n = len(P_); V = np.array([(x, -.30, z) for x, z in [*P_, (-2.3, -2.9)]]); i = np.arange(n); obj('ply', *quads(V, np.stack([i, (i + 1) % n, 0 * i + n, 0 * i + n], 1)), W, smooth=False, parent=g)
    L = lambda *p, r_=.27: obj('man', *tubes(np.array([[(x, -.32, z) for x, z in p]], float), np.full((1, len(p)), r_), 8), W, parent=g); b, f = ico(.46, 3); obj('hd', b * (1, .3, 1) + (2.15, -.32, 3.0), f, W, parent=g); L((1.85, 2.3), (1.35, .9), r_=.36); L((1.35, .9), (2.15, .45), (1.95, -.55)); L((1.35, .9), (.75, .1), (.0, -.35)); L((1.85, 2.1), (2.5, 1.5), (3.05, 1.95), r_=.2); L((1.85, 2.1), (1.1, 1.75), (.8, 1.05), r_=.2); return g
# ---------------------------------------------------------------- the hotel
def hotel(par, at, W=52, fl=3, h=15, d=14, n=7):
    """Three floors with balconies, wooden posts and a steep red-brown roof, front to -y. Gives the floor heights"""
    g = empty(par, at); WH, WD, DK = (.78, .68, .50), (.30, .155, .070), (.045, .055, .075); L = []; q = lambda s, p, c: L.append((CUBE[0] * s + p, CUBE[1], c))
    for j in range(fl):
        z = j * h; q((W, .6, h), (0, d / 2, z + h / 2), WH); q((W + 1.5, d, .9), (0, 0, z + h - .2), tuple(np.array(WH) * .82))
        for i in range(n): x = -W / 2 + W * (i + .5) / n; q((W / n * .62, .5, h * .66), (x, d / 2 - .4, z + h * .36), DK); q((.35, .55, h * .66), (x, d / 2 - .5, z + h * .36), WD)
        for i in range(n + 1): x = -W / 2 + W * i / n; q((.9, .9, h), (x, -d / 2 + .5, z + h / 2), WD)
        if j:
            q((W, .35, .45), (0, -d / 2 + .5, z + 5.2), WD); q((W, .3, .35), (0, -d / 2 + .5, z + 1.1), WD)
            for x in np.linspace(-W / 2, W / 2, n * 9): q((.22, .22, 4.2), (x, -d / 2 + .5, z + 2.9), WD)
    v, f, c = joinc(L); obj('hotel', v, f, vcol('hotel', .95), c, smooth=False, parent=g); z = fl * h; e = 4.5; v = np.array([(-W / 2 - e, -d / 2 - e, z), (W / 2 + e, -d / 2 - e, z), (W / 2 + e, d / 2 + e, z), (-W / 2 - e, d / 2 + e, z), (-W / 2 + 7, 0, z + 15), (W / 2 - 7, 0, z + 15)], float); U = []
    rows = 13
    for a, b, c1, c2 in ((0, 1, 5, 4), (1, 2, 5, 5), (3, 0, 4, 4)):
        for i in range(rows): p, r_ = i / rows, (i + 1.0) / rows; A, B = v[a] + (v[c2] - v[a]) * p, v[b] + (v[c1] - v[b]) * p; C, D = v[b] + (v[c1] - v[b]) * r_, v[a] + (v[c2] - v[a]) * r_; o = np.array((0, 0, .55)); U.append((np.array([A + o, B + o, C, D, A, B]), np.array([(0, 1, 2, 3), (4, 5, 1, 0)]), (.46, .12, .050) if i % 2 else (.40, .10, .042)))
    v, f, c = joinc(U); obj('roof', v, f, vcol('hotel', .95), c, smooth=False, parent=g); return g
# ---------------------------------------------------------------- school
def film46(par, w, h, t, k=0.):
    """The lesson's old film in black and white: water that keeps rising up a shore in Hawaii, 1946. k = how high"""
    e = [(.10, .10, .10), (.20, .20, .20), (.36, .36, .36), (.56, .56, .55), (.78, .77, .74)]; fl = 1 + .05 * math.sin(t * 37) + .03 * math.sin(t * 61); G_ = lambda i: glow(tuple(round(q * fl, 2) for q in e[i]), 1.)
    def pg(P_, i, y): P_ = np.array(P_, float); n = len(P_) // 2; V = np.array([(x * w / 2, y, z * h / 2) for x, z in P_]); j = np.arange(n - 1); lit(obj('fm', V, np.stack([j, j + 1, 2 * n - 2 - j, 2 * n - 1 - j], 1), G_(i), smooth=False, parent=par))
    X = np.linspace(-1, 1, 60); base = lambda z: [(x, z) for x in X[::-1]]; pg([(-1, 1), (1, 1), (1, -1), (-1, -1)], 3, 0); pg([(x, .30 + .16 * np.exp(-((x + .5) / .35) ** 2) + .10 * np.exp(-((x - .5) / .25) ** 2)) for x in X] + base(-.4), 2, -.02)
    z0 = -.15 + .42 * k; pg([(x, z0 + .025 * math.sin(x * 9 + t * 2)) for x in X] + base(-1), 1, -.04); R = np.random.RandomState(3); b, f = ico(1, 2); L = []
    for x in (-.36, .30):   # palms and a hut on the shore
        q = np.linspace(0, 1, 8); lit(lines(par, [np.stack([(x + .10 * q ** 2) * w / 2, 0 * q - .05, (-.55 + 1.05 * q) * h / 2], 1)], .012 * w, G_(0), 5, 'fp')); top = ((x + .10) * w / 2, -.05, .50 * h / 2); fq = np.linspace(0, 1, 10); lit(lines(par, [np.stack([top[0] + math.cos(a) * .15 * w * fq, 0 * fq - .05, top[2] + math.sin(a) * .06 * w * fq + .05 * w * fq - .11 * w * fq ** 2.2], 1) for a in np.linspace(-.5, 3.6, 9)], [(.013 * w * np.sin(np.linspace(.35, 3.05, 10))).clip(.0015 * w)] * 9, G_(0), 5, 'fp'))
    zs = lambda x: -.62 + .42 * k + .06 * math.sin(x * 5 + t) + .05 * math.sin(x * 13 - t * 1.4); pg([(x, zs(x)) for x in X] + base(-1), 4, -.10); pg([(x, zs(x) - .22 - .03 * math.sin(x * 11 + t * 2)) for x in X] + base(-1), 1, -.12)
    for i in range(150): a = R.uniform(-1, 1); ph = (R.rand() + t * 1.1) % 1; s = .035 * R.uniform(.3, 1) * min(1, ph * 5) * (ph < .9); L.append((b * (s * w / 2 * 1.2, .01, s * w / 2) + (a * w / 2 * .97, -.13, (zs(a) + R.uniform(-.16, .06)) * h / 2), f))
    o = many(par, 'fb', L, G_(4)); [lit(q) for q in par.children if q.name.startswith('fb')]
    for i in range(3): x = R.uniform(-.9, .9) + .03 * math.sin(t * 20 + i); lit(lines(par, [np.array([(x * w / 2, -.16, -h / 2), (x * w / 2, -.16, h / 2)])], .006 * w * (math.sin(t * 9 + i * 2) > .2) + .0005, G_(4), 4, 'scr'))
def desk(par, at, s=1.): g = empty(par, at); g.scale = (s,) * 3; box(g, (0, 0, 5.2), (6.4, 3.6, .35), flat('desk', (.52, .33, .15)), 2, .06); [beam(g, (x, y, 0), (x, y, 5.1), .16, m=flat('dleg', (.16, .17, .19)), n=6) for x in (-2.8, 2.8) for y in (-1.4, 1.4)]; return g
