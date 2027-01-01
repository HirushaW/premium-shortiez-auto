"""Kit for the tomb robbers' film (Thebes, about 1110 BC): men in linen kilts, a scribe, guards, copper tools, an oil lamp, a rock-cut tunnel, a small steep brick pyramid, a king in his gold mask, feather-pattern coffins, amulets, a khepesh sword, a balance, a papyrus and the wooden statue it was hidden in."""
from pirate import *
LIN_, BR, BR2, BR3 = (.64, .58, .46), (.270, .128, .068), (.205, .094, .050), (.335, .165, .090)
GOLD_, LAP, TURQ, CARN = (.92, .60, .15), (.020, .055, .24), (.045, .36, .34), (.42, .060, .018)
def goldm(name='goldm', c=GOLD_, r=.24):
    def go(): m = Mat(name, c, rough=r, metal=1); m.mul(m.ramp(m.noise(3.5, 5, .7), [(.34, (.72, .62, .48)), (.60, (1.05, 1.03, 1.0))])); m.bump(m.noise(5, 4, .6), .28, .02); m.bump(m.noise(24, 3), .15, .004); return m.m
    return mat(name, go)
def goldc():   # gold that takes the mesh's own colours, for inlay
    def go(): m = Mat('goldc', rough=.34, metal=1, attr=True); m.b.inputs['Metallic'].default_value = .62; m.bump(m.noise(6, 4, .6), .22, .015); m.bump(m.noise(30, 3), .12, .004); return m.m
    return mat('goldc', go)
def copper(): return mat('copper', lambda: (lambda m: (m.mul(m.ramp(m.noise(5, 5, .7), [(.34, (.45, .36, .30)), (.6, (1.1, 1.05, 1))])), m.bump(m.noise(16, 4), .35, .008), m.m)[2])(Mat('copper', (.66, .27, .12), rough=.34, metal=1)))
# ---------------------------------------------------------------- people
def ebody(arms, legs=None, kilt=LIN_, skin=BR, fat=0, shirt=None, h=.045, sash=None, long=0, **_):
    """A bare chest and a wrapped linen kilt. Arms and legs as in people.body"""
    W = 1 + .35 * fat; LG_ = legs or [((-.75, 0, -10.2), (-.1, -1, 0)), ((.75, 0, -10.2), (.1, -1, 0))]; el = [P.elbow(np.array([s * 1.22 * W, .15, -2.25]), a[0], a[1]) for s, a in zip((-1, 1), arms)]; K = [(np.array([s * .55, .12, -5.0]), P.elbow(np.array([s * .55, .12, -5.0]), a[0], a[1], 2.75, 2.65), np.array(a[0], float)) for s, a in zip((-1, 1), LG_)]
    pts = [np.array(a[0]) for a in arms] + el + [q for k in K for q in k[1:]]; lo = np.minimum(np.min(pts, 0) - 1.25, [-2.4, -1.6, -6.4]); hi = np.maximum(np.max(pts, 0) + 1.0, [2.4, 1.5, -1.2]); f = P.Field(lo, hi, h); E, C = f.ell, f.cap; X, Y, Z = f.x, f.y, f.z; sk = np.array(skin); dk = tuple(sk * .62)
    f.add(E((0, .15, -2.72), (1.24 * W, .76 * W, 1.0)), .1, skin); f.add(E((0, .12, -3.85), (.96 * W, .66 * W + .35 * fat, 1.15)), .45); f.add(C((-.95 * W, .15, -2.12), (.95 * W, .15, -2.12), .40), .3); f.add(C((0, .15, -1.7), (0, .15, -2.1), .56, .75), .25)
    for s in (-1, 1):
        f.add(E((s * .47 * W, -.40 * W, -2.68), (.54, .27, .40)), .16); f.add(E((s * .07, .62 * W, -2.8), (.5, .3, .9)), .25)
        f.add(f.path([(s * .10, -.42, -2.00), (s * .55, -.40, -1.98), (s * 1.02, -.10, -1.94)], [.055, .06, .05]), .14)
    if not shirt:   # muscles, ribs, navel: shallow folds
        f.d = (f.d + (.032 * np.exp(-((X) / .08) ** 2) * (Y < 0) * np.clip((Z + 4.3) / .5, 0, 1) * np.clip((-2.3 - Z) / .3, 0, 1) + .026 * np.exp(-((Z + 3.10 + .22 * np.abs(X)) / .09) ** 2) * (Y < -.1) * (np.abs(X) < .85) + .018 * (np.exp(-((Z + 3.52) / .07) ** 2) + np.exp(-((Z + 3.92) / .07) ** 2)) * (Y < 0) * (np.abs(X) < .42))).astype(np.float32); f.cut(E((0, -.74 * W - .2 * fat, -4.02), (.07, .16, .09)), .05, dk)
        for s in (-1, 1): f.tint(np.maximum(np.hypot(X - s * .52 * W, Z + 2.74) - .085, Y + .2), dk, .04)
    for (w, _), e, s in zip(arms, el, (-1, 1)):
        S = np.array([s * 1.22 * W, .15, -2.25]); w = np.array(w, float); f.add(E(tuple(S), (.46, .46, .50)), .2, None if shirt else skin); m = S + (e - S) * .45; f.add(f.path([S, m, e], [.37, .36, .285]), .16); q = e + (w - e) * .28; f.add(f.path([e, q, w], [.285, .30, .165]), .10, skin)
    for s, (H, kn, an) in zip((-1, 1), K):
        cf = kn + (an - kn) * .32; f.add(f.path([H, H + (kn - H) * .5, kn], [.56, .52, .36]), .12, skin); f.add(f.path([kn, cf, an], [.35, .36, .20]), .10, skin); f.add(E(tuple(kn + (0, -.12, 0)), (.30, .24, .30)), .12); n_ = np.array((0, .16, 0)); f.add(f.cap(cf + n_, cf + n_ + (an - kn) * .1, .24), .15)
        f.add(E(tuple(an + (0, -.34, -.20)), (.27, .60, .20)), .14, skin); f.add(E(tuple(an + (0, .10, -.18)), (.22, .26, .20)), .10)
        for j in range(5): f.add(E(tuple(an + (-s * .22 + s * .105 * j, -.92 + .045 * j ** 1.3, -.26)), (.075 if j else .10, .15, .085)), .035)
    # the kilt: wrapped round the hips and lying over the thighs
    g = P.Field(lo, hi, h); g.has = False; g.add(g.cap((0, .12, -4.45), (0, .12, -5.2), .99 * W, 1.16 * W), .1, kilt); m0 = .97 if long else .86
    for q in np.linspace(.1, m0, 8):
        a, b = (k[0] + (k[1] - k[0]) * q for k in K); g.add(g.cap(a + (-.10 - .10 * q, 0, .05), b + (.10 + .10 * q, 0, .05), .60 + .10 * q), .22)
    if long:
        for q in np.linspace(.1, .62, 6): a, b = (k[1] + (k[2] - k[1]) * q for k in K); g.add(g.cap(a + (-.24, 0, 0), b + (.24, 0, 0), .66), .22)
    an_ = np.arctan2(g.x, -g.y); w = g.z + .35 * g.x; g.d = (g.d + (.030 * np.abs(np.sin(an_ * 17 + .5 * np.sin(g.z * 2))) + .035 * np.sin(an_ * 6 + 1.3 * np.sin(g.z * 1.5)) + .02 * np.sin(w * 3))).astype(np.float32)
    fl = g.x * .9 + (g.z + 5.4) * .42 - .25; g.d = (g.d - .06 * np.clip(-fl / .05, 0, 1) * (g.y < 0)).astype(np.float32); g.tint(np.maximum(np.abs(fl) - .028, g.y), tuple(np.array(kilt) * .55), .03); g.cut(g.z * -1 - 4.40 + .05 * np.sin(an_ * 2), .04) if 0 else None; g.d = np.maximum(g.d, g.z + 4.36 + .06 * np.cos(an_)).astype(np.float32)
    qa, qb = ((1, 2) if long else (0, 1)); en = [(k[qa] + (k[qb] - k[qa]) * ((.60 if long else .93)), k[qb] - k[qa]) for k in K]; c0 = (en[0][0] + en[1][0]) / 2; d0 = unit(en[0][1] + en[1][1]); hem = (g.x - c0[0]) * d0[0] + (g.y - c0[1]) * d0[1] + (g.z - c0[2]) * d0[2] + .05 * np.sin(an_ * 3 + 1) - .10; g.d = np.maximum(g.d, hem).astype(np.float32); inn = g.d + .13; ins = np.maximum(inn, -(hem + .9)); g.d = np.maximum(g.d, -ins).astype(np.float32) if 0 else g.d
    f.c = np.where((g.d < f.d)[..., None], g.c, f.c).astype(np.float32); f.d = np.minimum(f.d, g.d)
    if shirt: tp = np.maximum(-4.9 - Z, np.hypot(X, Y - .14) * -1 + .60 - .5 * np.clip(-1.9 - Z, 0, 1)); f.c = np.where(((f.z > -4.75) & (tp < 0) & (np.abs(f.c - sk.astype(np.float32)).max(-1) < .02) & (np.minimum.reduce([np.linalg.norm(np.stack(np.broadcast_arrays(X - e[0], Y - e[1], Z - e[2]), -1), axis=-1) for e in el]) > .1))[..., None], np.array(shirt, np.float32), f.c)
    t = np.linspace(0, 2 * np.pi, 25); f.add(f.path([(1.05 * W * np.sin(q), .12 - .90 * W * np.cos(q) - .18 * fat, -4.42 - .06 * np.cos(q)) for q in t], [.115] * 25), .03, sash or tuple(np.array(kilt) * .86))
    if not long:   # knot and the end of the sash
        y = -.86 * W - .18 * fat; f.add(E((.22, y, -4.50), (.20, .15, .16)), .05, sash or tuple(np.array(kilt) * .86)); f.add(f.path([(.25, y - .02, -4.6), (.33, y - .22, -5.2), (.30, y - .34, -5.75)], [.09, .13, .10]), .04, sash or tuple(np.array(kilt) * .86))
    return f.mesh()
def wig(g, L=1.15, n=1500, c=(.012, .009, .008), fr=.36):
    """Straight black hair to the jaw with a fringe: a scribe's wig, or a man's own hair"""
    def go():
        R = np.random.RandomState(3); a = R.uniform(-np.pi, np.pi, n); p = np.arccos(R.uniform(.02, 1, n)); K = 22; P_ = np.zeros((n, K, 3)); fa = np.abs(a); lo = np.where(fa < .72, fr + .03 * R.normal(0, 1, n), -L + .05 * R.normal(0, 1, n)); lift = R.uniform(1.0, 1.07, n)
        for j in range(K):
            s = j / (K - 1); th = p * (1 - s) * 0 + np.minimum(np.pi / 2, .10 + p * .2 + s * 2.0); z = np.where(th < np.pi / 2 - .02, np.cos(th), 0); over = np.clip(.10 + p * .2 + s * 2.0 - np.pi / 2, 0, 9); r_ = np.sin(th) * lift * (1 + .10 * np.clip(over, 0, 1)); zz = .16 + .92 * z - over * (.16 + L) / (.10 + p * .2 + 2.0 - np.pi / 2 + 1e-6); P_[:, j] = np.stack([1.04 * r_ * np.sin(a), .13 - 1.10 * r_ * np.cos(a), np.maximum(zz, lo)], 1)
        return tubes(P_, np.full((n, K), .034) * (1 - .25 * np.linspace(0, 1, K)[None]), 5)
    v, f = geo(('wig', L, n, fr), go); H = mat('lock%s' % (c,), lambda: hair_mat(c)); obj('wig', v, f, H, parent=g); a, b = geo('cap', lambda: cap_((0, 0, 0))); obj('cap', a * (1.0, 1.0, .99), b, H, parent=g)
def headband(g, c=LIN_):
    """A strip of cloth tied round the head, ends hanging at the back"""
    t, h = np.meshgrid(np.linspace(0, 2 * np.pi, 90), np.linspace(-1, 1, 5), indexing='ij'); k = 1 - .03 * h ** 2; hm = [o for o in g.children if o.name.startswith('head')][0].data; tv = np.empty(len(hm.vertices) * 3, np.float32); hm.vertices.foreach_get('co', tv); tv = tv.reshape(-1, 3); z0 = .40 - .06 * np.cos(t[:, 0]); r = []
    for a, z in zip(t[:, 0], z0): d = np.array((np.sin(a), -np.cos(a))); q = tv[np.abs(tv[:, 2] - z) < .10]; u = q[:, 0] * d[0] + (q[:, 1] - .1) * d[1]; w = np.abs(q[:, 0] * d[1] - (q[:, 1] - .1) * d[0]) < .15; r.append(u[w].max() if w.any() else 1)
    r = np.array(r); r = np.convolve(np.r_[r[-7:], r, r[:7]], np.ones(15) / 15, 'valid') + .05 + .07 * np.abs(np.sin(t[:, 0] / 2)); v, f = grid(r[:, None] * k * np.sin(t), .1 - r[:, None] * k * np.cos(t), z0[:, None] + .095 * h + .012 * np.sin(t * 13)); obj('hb', v, f, clothm('hb%s' % (c,), c, 70), parent=g)
def egypt(par, mood, arms, hands, legs=None, skin=BR, hair='nap', hcol=(.012, .009, .008), brd=None, who={}, iris=(.055, .032, .016), seed=1, fat=-.12, kilt=LIN_, shirt=None, sash=None, long=0, band_=None, stubble=0, headkw={}, u=0, bl=()):
    """An Egyptian man of about 1110 BC. Returns the head's empty"""
    keep = P.body; P.body = lambda a, l, **k: ebody(a, l, kilt=kilt, skin=skin, fat=fat, shirt=shirt, sash=sash, long=long); hs = [(None if k is None else dict(dict(k, lines=0), dirt=.10), q) for k, q in hands]
    hr = (.40, .15, .028, 1100) if hair == 'nap' else hair if isinstance(hair, tuple) else None
    try: g = londoner(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, hs, None, who=dict(who), hair=hr, hcol=hcol, brd=brd, skin=skin, iris=iris, band=0, cuffs=0, buttons=0, seed=seed, stubble=stubble, headkw=dict(dict(dirt=.06), **headkw)) if legs is None else _leg(par, mood, arms, hs, legs, who, hr, hcol, brd, skin, iris, seed, stubble, headkw, u, bl)
    finally: P.body = keep
    if hair == 'wig': wig(g, c=hcol)
    if band_: headband(g, band_)
    return g
def _leg(par, mood, arms, hs, legs, who, hr, hcol, brd, skin, iris, seed, stubble, headkw, u, bl):
    b0 = P.body; P.body = lambda a, l, **k: b0(a, legs, **k)
    try: return londoner(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, hs, None, who=dict(who), hair=hr, hcol=hcol, brd=brd, skin=skin, iris=iris, band=0, cuffs=0, buttons=0, seed=seed, stubble=stubble, headkw=dict(dict(dirt=.06), **headkw))
    finally: P.body = b0
ME = dict(nose=1.02, jaw=1.05, chin=1.0)
def robber(par, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), **k): hk = {q: k.pop(q) for q in ('gaze', 'rot') if q in k}; return egypt(par, mood, arms, hands, legs, who=ME, band_=(.42, .090, .035), hair=(.40, .15, .030, 1200), stubble=260, headkw=hk, u=u, bl=bl, **k)
GANG = (dict(skin=BR2, who=dict(nose=1.1, nosew=1.15, jaw=1.1), fat=.05, stubble=700), dict(skin=BR3, who=dict(nose=1.25, age=1., chin=1.1), hcol=(.30, .28, .25), brd=(.18, 700), fat=-.25), dict(skin=(.18, .085, .048), who=dict(nose=.95, nosew=1.3, jaw=1.12), iris=(.04, .022, .012), fat=.15), dict(skin=BR, who=dict(nose=.9, jaw=.92, chin=.9), hair='wig', fat=-.3), dict(skin=BR2, who=dict(nose=1.15, nosew=.95, jaw=1.0, age=.6), brd=(.30, 800), fat=-.05), dict(skin=BR3, who=dict(nose=1.0, nosew=1.1, fat=.3), hair=None, stubble=900, fat=.45), dict(skin=(.15, .070, .040), who=dict(nose=1.05, nosew=1.2, age=.5), iris=(.04, .022, .012), band_=LIN_, fat=-.1))
def pal(par, i, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), **k): return egypt(par, mood, arms, hands, legs, seed=i + 2, headkw=k, u=u, bl=bl, **GANG[i % 7])
def scribe(par, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), **k):
    g = egypt(par, mood, arms, hands, legs, skin=BR3, who=dict(nose=1.12, nosew=.9, chin=.95, fat=.35), hair='wig', fat=.35, shirt=LIN_, long=1, headkw=k, u=u, bl=bl); collar_(par); return g
def collar_(par, z=0, rows=5):
    """A broad collar: rows of coloured beads round the neck"""
    C_ = (TURQ, LAP, (.62, .36, .08), CARN, TURQ)
    for j in range(rows):
        a = np.linspace(-1.95, 1.95, 46 + j * 6); r = .78 + .13 * j; p = np.stack([r * 1.10 * np.sin(a), .12 - (r * .92 + .10) * np.cos(a), -1.98 - .115 * j - .10 * np.cos(a) + z], 1); b, f = ico(.060, 2); V = np.concatenate([b * (1, 1, 1.25) + q for q in p]); obj('bead', V, np.concatenate([f + i * len(b) for i in range(len(p))]), mat('bead%d' % j, lambda: Mat('bead', C_[j], rough=.25).m), parent=par)
def guard(par, i, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), **k): return egypt(par, mood, arms, hands, legs, skin=((.13, .060, .034), (.20, .095, .055))[i % 2], who=dict(nose=1.0, nosew=1.25, jaw=1.2, chin=1.15), iris=(.04, .022, .012), sash=(.30, .045, .022), kilt=(.58, .50, .36), band_=(.62, .50, .30), seed=5 + i, fat=.12, headkw=k, u=u, bl=bl)
# ---------------------------------------------------------------- tools and lamps
def chisel(par, L=1.9): v, f = block((.20, .13, L), 3, 14, .03, .01); q = np.clip((v[:, 2] + L / 2) / (L * .35), 0, 1); v[:, 1] *= .12 + .88 * q; v[:, 0] *= 1.25 - .25 * q; return obj('chisel', v + (0, 0, L / 2), f, copper(), parent=par)   # edge at the origin, rising along +z
def mallet(par): W = wm('mal', (.30, .165, .075), .6, (6, 6, .7)); v, f = lathe([(.001, 1.0), (.34, 1.02), (.47, 1.12), (.50, 1.5), (.52, 2.1), (.46, 2.32), (.001, 2.36)], 36); obj('mal', v + (.03 * noise3(v, 2, 1))[:, None], f, W, parent=par); beam(par, (0, 0, -.7), (0, 0, 1.2), .13, m=W, n=6)
def oillamp(par, t, s=1, e=260):
    """A shallow clay bowl with a linen wick"""
    g = empty(par); g.scale = (s,) * 3; v, f = lathe([(.001, 0), (.30, .01), (.52, .12), (.66, .30), (.70, .34), (.66, .36), (.50, .22), (.001, .16)], 40); v = np.array(v, float); p = np.exp(-((np.arctan2(v[:, 0], -v[:, 1])) / .28) ** 2) * (np.hypot(v[:, 0], v[:, 1]) > .45); v[:, 1] -= .20 * p; obj('bowl', v, f, mat('terr', lambda: (lambda m: (m.bump(m.noise(20, 4), .3, .01), m.m)[1])(Mat('terr', (.34, .125, .055), rough=.8))), parent=g)
    v, f = lathe([(.001, .27), (.56, .27)], 30); obj('oil', v, f, mat('oily', lambda: Mat('oily', (.30, .17, .03), rough=.06).m), parent=g); beam(g, (0, -.3, .27), (0, -.80, .42), .05, m=clothm('wick', (.35, .28, .18)), n=4)
    def fl(): m = Mat('flame', (1, .6, .2)); m.b.inputs['Emission Color'].default_value = (1, .50, .13, 1); m.b.inputs['Emission Strength'].default_value = 24; return m.m
    k = flick(t); w = .05 * math.sin(t * 7); v, f = lathe([(.002, 0), (.085, .10), (.10, .20), (.06, .42), (.002, .68 * k)], 16); v = np.array(v, float); v[:, 0] += w * (v[:, 2] / .5) ** 2; o = obj('flame', v + (0, -.80, .38), f, mat('flame', fl), parent=g); o.visible_shadow = False; l = light('POINT', (w, -.85, .72), e=e * k, col=(1, .55, .22), size=.14); l.parent = g; return g

# ---------------------------------------------------------------- the king's burial
def nemes_geo(h=.040):
    """The striped headcloth, laid round the face"""
    f = P.Field([-1.9, -1.35, -3.1], [1.9, 1.5, 1.5], h); X, Y, Z = f.x, f.y, f.z; f.add(f.ell((0, .20, .22), (1.18, 1.12, 1.06)), .1, GOLD_); A = np.abs(X)
    w = np.maximum(np.maximum(A - (1.02 + .50 * np.clip((.55 - Z) / 1.9, 0, 1)), np.abs(Y - .30) - .42), np.maximum(-1.75 - Z, Z - .75)); f.add(w.astype(np.float32), .22)
    lp = np.maximum(np.maximum(np.abs(A - .80) - (.36 - .06 * np.clip((-1.6 - Z), 0, 1.4)), np.abs(Y + .42 + .16 * np.clip(-1.5 - Z, 0, 1)) - .17), np.maximum(-2.85 - Z, Z + .7)); f.add(lp.astype(np.float32), .10)
    f.cut(f.ell((0, -1.05, -.32), (.80, .95, .98)), .05); st = np.where(Z < -.75, np.sin(Z * 15), np.sin((Z * .8 + A * .55) * 15)); f.d = (f.d - .018 * np.clip(st * 4, -1, 1)).astype(np.float32); f.c = np.where((st > 0)[..., None], np.array(LAP, np.float32), np.array(GOLD_, np.float32)) * np.ones(f.d.shape + (1,), np.float32)
    f.add(f.path([(.98 * math.sin(q), .16 - 1.12 * math.cos(q), .56) for q in np.linspace(-1.4, 1.4, 16)], [.085] * 16), .03, GOLD_); return f.mesh()
def mask(par, beard_=1):
    """The king's mask: beaten gold, inlaid eyes, blue brows, a cobra at the forehead. Same space as a person's head"""
    G = goldc(); g = empty(par); v, f, c = geo('mface', lambda: P.head(P.face('neutral', smile=.12), dict(skin=GOLD_, nose=.82, nosew=.92, age=0, jaw=.95, chin=.9), dirt=0)); obj('mhead', v, f, mat('gfacem', lambda: (lambda m: (setattr(m.b.inputs['Metallic'], 'default_value', .55), m.bump(m.noise(5, 4, .6), .15, .015), m.m)[2])(Mat('gfacem', (.80, .47, .11), rough=.33, metal=1))), parent=g); a, b, c2 = geo('nemes', nemes_geo); obj('nemes', a, b, G, c2, parent=g); B = mat('lapis', lambda: Mat('lapis', LAP, rough=.22).m)
    for s in (-1, 1):
        eye(P.EYE(s), P.ER, (0, 0), g, (.012, .008, .006)); q = np.linspace(0, 1, 18); lines(g, [np.stack([s * (.10 + .50 * q), -.86 + .30 * q ** 1.8 - .02, .30 + .085 * np.sin(q * 2.6)], 1)], .038, B, 6, 'mbrow'); lines(g, [np.stack([s * (.47 + .30 * q), -.72 + .24 * q, .05 - .05 * q], 1)], .030, B, 6, 'kohl')
    if beard_: v, f = lathe([(.001, 0), (.10, .01), (.13, .2), (.17, 1.0), (.12, 1.12), (.001, 1.14)], 20); v = np.array(v, float); v[:, 2] *= -1; v[:, 1] -= .16 * np.clip(-v[:, 2] - .6, 0, 1); obj('kbeard', v * (1 + .05 * np.sin(v[:, 2:3] * 34) * (1, 1, 0)) + (0, -.80, -1.12), f[:, ::-1], B, parent=g)
    q = np.linspace(0, 1, 24); v, f = tubes(np.stack([.05 * np.sin(q * 9), -1.02 - .22 * np.sin(q * 3.1) - .05 * q, .52 + .62 * q], 1)[None], (.055 + .10 * np.exp(-((q - .66) / .16) ** 2) - .03 * (q > .92))[None], 10); obj('cobra', v * (1, 1, 1), f, goldm(), parent=g); a, b = ico(.10, 3); obj('cobh', a * (.8, 1.3, .7) + (0, -1.14, 1.16), b, goldm(), parent=g); return g
def lie(par, z=0, at=(0, 0)):   # a space for somebody on their back: head away from the camera, face up
    return empty(par, (at[0], at[1], z), (-90, 0, 0))
def wrapped(par, k=1, hd=1):
    """A mummy: linen bands wound round, gold bands over them. Head space as in mask, feet at z = -13"""
    def go():
        f = P.Field([-2.0, -1.3, -13.6], [2.0, 1.5, 1.2], .05); f.add(f.ell((0, .35, -.1), (.80, .70, .85)), .1, LIN_); f.add(f.ell((0, .2, -3.0), (1.62, .95, 1.7)), .35); f.add(f.path([(0, .2, -3.5), (0, .2, -6.2), (0, .2, -9.0), (0, .2, -12.4)], [1.05, 1.15, .95, .62]), .4); f.add(f.ell((0, -.25, -12.7), (.60, .85, .55)), .3); return f.mesh()
    v, f, _ = geo('mummy', go); n = np.arctan2(v[:, 0], -v[:, 1]); w = v[:, 2] * 1.9 + .55 * np.sin(n * 1.0) + .25 * np.sin(v[:, 2] * .9); w2 = v[:, 2] * 1.9 - .55 * np.sin(n) + 3; u = w % 1; u2 = w2 % 1; sf = lambda q: q * np.clip((1 - q) / .16, 0, 1); lay = np.maximum(sf(u), .92 * sf(u2)); v = v * (1 + .028 * lay[:, None] * (1, 1, 0)); c = np.array((.50, .39, .25)) * (.62 + .45 * lay)[:, None] * (1 + .12 * noise3(v, 1.5, 3))[:, None]; obj('mummy', v, f, clothm('mum', (1, 1, 1), 70, .5) if 0 else attrm('mumm', .95, (9, .3, .02), (60, .5, .006), var=.7), c, parent=par)
    for z in (-6.2, -7.9, -9.6, -11.2): R_ = np.interp(-z, [6.2, 9, 12.4], [1.24, 1.02, .72]); t = np.linspace(0, 2 * np.pi, 50); g_, h_ = np.meshgrid(t, np.linspace(-1, 1, 4), indexing='ij'); a, b = grid(R_ * np.sin(g_), .2 - R_ * np.cos(g_), z + .13 * h_); k and obj('gband', a, b, goldm(), parent=par)
def outline(z): return np.interp(-z, [-1.35, -1.1, -.6, .1, .9, 1.5, 2.4, 3.2, 5, 9, 12.6, 13.4, 13.7], [.35, .80, 1.16, 1.28, 1.20, 1.35, 1.92, 1.98, 1.80, 1.35, 1.12, 1.05, .70])
FEA = ((.055, .19, .30), (.62, .36, .09), (.42, .075, .035), (.045, .22, .17))
def trough(par, h=1.9):
    """The lower half of a man-shaped coffin"""
    def go():
        z = np.r_[np.linspace(1.35, -13.7, 120)]; w = outline(z); L_ = np.concatenate([np.stack([-w, z], 1), np.stack([w, z], 1)[::-1]]); n = len(L_); d = unit(np.roll(L_, -1, 0) - np.roll(L_, 1, 0)); nr = np.stack([d[:, 1], -d[:, 0]], 1); nr *= np.sign((nr * (L_ - (0, -6))).sum(1).mean()); I_ = L_ - nr * .28; rings = [(L_, h), (L_ + nr * .05, h * .5), (L_ + nr * .05, .05), (L_, 0), (I_, 0), (I_, h - .25), (L_ - 0 * nr, h)]; V = np.concatenate([np.stack([a[:, 0], np.full(n, y), a[:, 1]], 1) for a, y in rings]); i = np.arange(n * len(rings)).reshape(len(rings), n); j = np.roll(i, -1, 1); F_ = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); b = np.arange(120); k = i[5]; B_ = np.stack([k[b[:-1]], k[b[1:]], k[n - 1 - b[1:]], k[n - 1 - b[:-1]]], 1); return V, np.concatenate([F_, B_])
    v, f = geo(('trough', h), go); c = np.where((np.abs(v[:, 1:2] - h * .5) < .3), np.array(FEA[1]), np.array((.30, .19, .10))); c = c * (1 + .15 * noise3(v, 1.1, 2))[:, None]; obj('trough', v, f, attrm('cofw', .75, (4, .35, .03), (22, .4, .01), var=.8), c, parent=par, smooth=False)
def lid(par, face=1):
    """The lid of a feather-pattern coffin (rishi), as made for Theban rulers of that age. Face towards -y"""
    def go():
        z, u = np.meshgrid(np.linspace(1.35, -13.7, 520), np.linspace(-1, 1, 200), indexing='ij'); w = outline(z); h_ = np.interp(-z, [-1.35, -.8, 0, 1.4, 2.6, 6, 11.2, 12.3, 13.4, 13.7], [.08, .20, .22, .25, 1.0, .95, .70, 1.25, 1.15, .4]); y = -h_ * (1 - np.abs(u) ** 2.6) ** .62; X = u * w; v, f = grid(X, y, z); x, zz = X.ravel(), z.ravel(); ax = np.abs(x); c = np.tile(np.array(FEA[1]), (len(v), 1)); row = (-zz * 1.35 + ax * 1.15); k = np.floor(row); q = row - k; col = np.floor(ax * 3.3 + .5 * (k % 2)); fx = (ax * 3.3 + .5 * (k % 2)) - col - .5; e = q + 1.5 * fx ** 2; wing = zz < -2.6; tip = e > .86; pal_ = np.array(FEA)[((k + col) % 4).astype(int)]; c[wing] = pal_[wing]; c[wing & (np.abs(fx) < .07)] = np.array(FEA[1]) * 1.15; c[wing & tip] = (.030, .020, .016); mid = (ax < .26) & (zz < -4.4) & (zz > -12.0); c[mid] = np.array(GOLD_) * .75; c[mid & (ax > .21)] = (.03, .02, .015); g_ = mid & (ax < .15) & (np.sin(zz * 9 + 3 * np.sin(zz * 3)) > .25) & (np.abs(np.sin(zz * 23 + x * 30)) > .3); c[g_] = LAP
        r = np.hypot(x, (zz + .9) * 1.0); cl = (zz < -1.1) & (r < 2.6) & (r > .9); c[cl] = np.array((TURQ, (.62, .36, .08), LAP, CARN))[(np.floor((r[cl] - .9) * 5) % 4).astype(int)]; off = noise3(v, .7, 9) + .5 * noise3(v, 2.5, 4); c = np.where((off > 1.05)[:, None], np.array((.46, .37, .25)), c); v[:, 1] -= .02 * (wing & ~tip) * q; return v, f, c
    v, f, c = geo('lid', go); obj('lid', v, f, attrm('rishi', .55, (5, .3, .015), (30, .3, .006), coat=.2, var=.85), c, parent=par)
    if face: g = empty(par, (0, -.10, -.05)); g.scale = (1.0, .80, 1.0); mask(g, 0)
def khepesh(par, L=6.2):
    """The sickle-shaped sword, flat in x-z, grip at the origin, blade up"""
    q = np.linspace(0, 1, 110); x = np.where(q < .42, 0, 0) + .95 * np.sin(np.clip((q - .42) / .58, 0, 1) * math.pi * .92) * np.clip((q - .42) / .1, 0, 1); z = -1.0 + L * (q * .97); w = np.interp(q, [0, .02, .20, .24, .42, .52, .75, .94, 1], [.10, .16, .15, .12, .13, .22, .27, .20, .04]); T = unit(np.stack([np.gradient(x), np.gradient(z)], 1)); N = np.stack([T[:, 1], -T[:, 0]], 1); a = np.linspace(-1, 1, 9); V = np.concatenate([np.stack([x[:, None] + N[:, :1] * w[:, None] * a, np.broadcast_to(s * .055 * (1 - .92 * np.clip(a, 0, 1) ** 1.5) * np.ones_like(q)[:, None], (110, 9)), z[:, None] + N[:, 1:] * w[:, None] * a], -1).reshape(-1, 3) for s in (-1, 1)]); i = np.arange(990).reshape(110, 9); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); obj('khep', V, np.concatenate([f, f[:, ::-1] + 990]), mat('brz', bronze_), parent=par)
    v, f = lathe([(.001, -1.12), (.21, -1.08), (.17, -.85), (.15, -.2), (.19, .18), (.001, .2)], 24); obj('grip', v * (1, .72, 1), f, flatm('ebony', (.030, .017, .011), .3), parent=par); [obj('gring', *(lambda a, b: (np.array(a) * (1, .72, 1), b))(*lathe([(.16, z - .05), (.205, z), (.16, z + .05)], 24)), goldm(), parent=par) for z in (-.9, -.45, .1)]
def bronze_(): m = Mat('brz', (.56, .35, .12), rough=.28, metal=1); m.mul(m.ramp(m.noise(4, 5, .7), [(.34, (.50, .48, .36)), (.6, (1, 1, 1))])); m.bump(m.noise(18, 4), .25, .006); return m.m
def charm(par, kind, s=1):
    """Amulets: 0 scarab, 1 djed pillar, 2 eye, 3 heart, 4 lotus bead. Faces -y"""
    g = empty(par); g.scale = (s,) * 3; B = lambda n, c: mat('am' + n, lambda: Mat(n, c, rough=.2).m); G = goldm()
    if kind == 0:
        a, b = ico(1, 5); v = a * (.42, .24, .56); top = v[:, 1] < 0; v[:, 1] += .035 * np.exp(-(v[:, 0] / .025) ** 2) * top * (v[:, 2] < .14) + .035 * np.exp(-((v[:, 2] - .15) / .03) ** 2) * top; obj('scar', v, b, B('lap2', (.03, .10, .30)), parent=g); a, b = ico(.21, 4); obj('sch', a * (1.1, .8, .7) + (0, 0, .60), b, B('lap2', (.03, .10, .30)), parent=g); t = np.linspace(0, 2 * np.pi, 50); lines(g, [np.stack([.50 * np.cos(t), 0 * t + .06, .66 * np.sin(t) + .03], 1)], .065, G, 8, 'rim'); lines(g, [np.array([(s_ * .36, .0, z), (s_ * .52, -.06, z + dz * .5), (s_ * .56, -.04, z + dz)]) for s_ in (-1, 1) for z, dz in ((.28, .22), (0, -.05), (-.25, -.22))], .035, G, 6, 'sleg')
    elif kind == 1: v, f = lathe([(.001, -.75), (.26, -.75), (.24, -.66), (.13, -.55), (.12, .10), (.16, .14)] + [(r, .16 + k * .17 + dz) for k in range(4) for r, dz in ((.34, 0), (.36, .05), (.34, .09), (.15, .12))] + [(.12, .86), (.001, .88)], 30); obj('djed', v * (1, .6, 1), f, B('tq', TURQ), parent=g)
    elif kind == 2:
        t = np.linspace(0, 1, 30); L_ = [np.stack([-.55 + 1.1 * t, 0 * t, .22 * np.sin(math.pi * t)], 1), np.stack([-.55 + 1.1 * t, 0 * t, -.17 * np.sin(math.pi * t)], 1), np.stack([-.62 + 1.3 * t, 0 * t, .30 + .13 * np.sin(math.pi * t) - .05 * t], 1), np.stack([-.08 - .02 * t, 0 * t, -.18 - .42 * t], 1), np.stack([.12 + .42 * t + .10 * np.sin(t * 6) * t, 0 * t, -.16 - .38 * t + .10 * np.sin(t * 5) * t], 1)]; lines(g, L_, .055, G, 8, 'wed'); a, b = ico(.17, 4); obj('wep', a * (1, .5, 1) + (0, -.02, .02), b, B('lap2', (.03, .10, .30)), parent=g)
    elif kind == 3: f_ = lathe([(.001, -.45), (.20, -.38), (.36, -.05), (.34, .18), (.18, .30), (.20, .40), (.001, .44)], 30); obj('hrt', f_[0] * (1, .6, 1), f_[1], B('crn', CARN), parent=g)
    else: f_ = lathe([(.001, -.42), (.16, -.36), (.20, -.1), (.13, .2), (.16, .3), (.001, .32)], 24); obj('lot', f_[0], f_[1], G, parent=g)
    return g
def goldpile(par, n, w=2.2, seed=1, upto=None):
    """Broken jewellery, rings, beads and sheet gold in a heap"""
    R = np.random.RandomState(seed)
    for i in range(n if upto is None else upto):
        r = w * math.sqrt(R.rand()); a = R.uniform(0, 6.28); z = .55 * w * max(0, 1 - r / w) * R.rand() ** .5 + .08; e = empty(par, (r * math.cos(a), r * math.sin(a) * .8, z), tuple(R.uniform(-60, 60, 3))); k = i % 4
        if k == 0: t = np.linspace(0, 2 * np.pi, 30); q = R.uniform(.28, .62); lines(e, [np.stack([q * np.cos(t), q * np.sin(t), 0 * t], 1)], R.uniform(.05, .11), goldm(), 8, 'ring')
        elif k == 1: v, f = geo(('gsh', i % 6), lambda: (lambda X, Y: grid(X, Y, .10 * np.sin(X * 5 + i) * np.cos(Y * 4 + i)))(*np.meshgrid(np.linspace(-.45, .45, 16), np.linspace(-.28, .28, 12), indexing='ij'))); obj('sheet', v, f, goldm(), parent=e)
        elif k == 2: charm(e, i % 5, .55)
        else: b, f = ico(.085, 2); m = R.randint(6, 12); t = np.linspace(0, 1, m); p = np.stack([t * 1.1 - .5, .22 * np.sin(t * 5 + i), .06 * np.cos(t * 7)], 1); obj('chain', np.concatenate([b + q for q in p]), np.concatenate([f + j * len(b) for j in range(m)]), goldm(), parent=e)

# ---------------------------------------------------------------- places
SAND = (.46, .325, .185)
def desertm(): m = Mat('desert', SAND, rough=.95); m.mul(m.ramp(m.noise(.35, 6, .7), [(.32, (.72, .66, .60)), (.64, (1.15, 1.10, 1.04))])); m.bump(m.noise(1.2, 5, .7), .5, .12); m.bump(m.noise(9, 5, .75), .6, .03); m.bump(m.noise(50, 3, .7), .4, .006); return m.m
def desert(r, fn=None, w=120, d=110, n=260, key='des'): return land(r, w, d, fn or (lambda p: .25 * noise3(p, .25, 2) + .06 * noise3(p, 1.3, 4)), n, mat('desert', desertm), key=key)
def mudbrickm(): m = Mat('mudb', (.36, .235, .135), rough=.95); m.mul(m.ramp(m.noise(1.4, 6, .7), [(.32, (.70, .64, .58)), (.62, (1.15, 1.1, 1.05))])); m.bump(m.noise(9, 5, .7), .6, .03); m.bump(m.noise(40, 3), .4, .008); return m.m
def pyramid(par, B=9.0, H=13.5, rows=30, seed=1, plaster=.72):
    """A small steep pyramid of mud brick with old white plaster falling off, a stone tip"""
    def go():
        V, F_, C, k = [], [], [], 0; R = np.random.RandomState(seed); dz = H / rows
        for i in range(rows - 2):
            b = B / 2 * (1 - i / rows); n = max(2, int(round(b * 2 / 1.1)))
            for s in range(4):
                for j in range(n):
                    L_ = 2 * b / n; x = -b + (j + .5) * L_ + (L_ * .25 * (i % 2) if 0 < j < n - 1 else 0); v, f = block((L_ - .05, .8, dz - .05), R.randint(40), 5, .05, .03); v = v + (x, -b + .4, (i + .5) * dz); a = s * math.pi / 2; c_, s_ = math.cos(a), math.sin(a); v = np.stack([v[:, 0] * c_ - v[:, 1] * s_, v[:, 0] * s_ + v[:, 1] * c_, v[:, 2]], 1); V.append(v); F_.append(f + k); k += len(v); on = noise3(np.array([[x * .9 + s * 7, 0, i * dz * .9]]), .33, seed + 4)[0] + .5 * noise3(np.array([[x + s * 7, 3, i * dz]]), 1.1, 6)[0]; C.append(np.tile(np.array((.66, .58, .45) if on < plaster - .45 else (.34, .22, .125)) * R.uniform(.85, 1.1), (len(v), 1)))
        return np.concatenate(V), np.concatenate(F_), np.concatenate(C)
    v, f, c = geo(('pyr', B, H, rows, seed, plaster), go); obj('pyr', v, f, attrm('pyrm', .95, (6, .4, .04), (34, .4, .008), var=.8), c, parent=par); q_ = B / 2 - .25; obj('core', np.array([(-q_, -q_, 0), (q_, -q_, 0), (q_, q_, 0), (-q_, q_, 0), (0, 0, H - .8)], float), np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]), mat('mudb', mudbrickm), smooth=False, parent=par); b = B / 2 * 2.6 / rows; v = np.array([(-b, -b, 0), (b, -b, 0), (b, b, 0), (-b, b, 0), (0, 0, H * 2.6 / rows)], float) + (0, 0, H * (1 - 2.0 / rows)); obj('tip', v, np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]), flatm('tipst', (.42, .36, .27)), smooth=False, parent=par)
def hills(r, y=50, h=26, c0=(.50, .34, .20), seed=2, key='hil', w=190, x0=0, dark=1.):
    """The limestone cliffs behind western Thebes: ledges and gullies"""
    def go():
        x, z = np.meshgrid(np.linspace(-w / 2, w / 2, 620), np.linspace(0, 1, 150), indexing='ij'); p = np.stack([x.ravel(), 0 * x.ravel(), z.ravel()], 1); top = (h * (.70 + .30 * noise3(np.stack([x.ravel(), 0 * z.ravel(), 0 * z.ravel()], 1), .045, seed) + .10 * noise3(np.stack([x.ravel(), 0 * z.ravel(), 0 * z.ravel()], 1), .22, seed + 1))).reshape(x.shape); g = noise3(np.stack([x.ravel(), 0 * z.ravel(), z.ravel() * 3], 1), .16, seed + 2).reshape(x.shape); lv = np.floor(z * 5) / 5; zz = top * np.where(z < .35, z * .9, .315 + (z - .35) * 1.054); y_ = 22 * (z ** .8) + 3.0 * g + 3.0 * (np.abs(np.sin(z * 15)) ** 3) + 2.2 * np.abs(np.sin(x * .33 + 2 * np.sin(x * .11))) * (z > .35) + 1.6 * noise3(np.stack([x.ravel(), 0 * z.ravel(), z.ravel() * 9], 1), .55, seed + 5).reshape(x.shape) + .8 * np.abs(noise3(np.stack([x.ravel(), 0 * z.ravel(), z.ravel() * 14], 1), 1.3, seed + 6)).reshape(x.shape); zz = zz - 1.5 * (z < .02); v, f = grid(x + x0, y_, zz); sh = .82 + .22 * np.sin(zz.ravel() * 2.1 + noise3(v, .1, 3)) * .5 + .12 * noise3(v, .5, 4); return v, f, np.array(c0) * sh[:, None]
    v, f, c = geo((key, y, h, seed, w), go); obj('hills', v + (0, y, 0), f, attrm('hilm', .95, (1.2, .5, .25), (8, .4, .04), var=.8), c * dark, parent=r)
def nightsky(r, moon=None, z0=-4, z1=75, seed=3):
    def go():
        R = np.random.RandomState(seed); a, b = ico(1, 1); P_ = np.stack([R.uniform(-75, 75, 420), np.full(420, 146.0), R.uniform(4, 118, 420)], 1); s = R.choice([.10, .16, .26], 420, p=[.6, .3, .1]); return np.concatenate([a * k + p for k, p in zip(s, P_)]), np.concatenate([b + i * len(a) for i in range(420)])
    heaven(r, (.075, .10, .20), (.010, .018, .060), (.09, .11, .19), z0, z1, cover=.18, e=1.0); v, f = geo(('stars', seed), go); q = obj('stars', v, f, glowm('star', (1, .93, .80), 1.7), parent=r); q.visible_shadow = False
    if moon: a, b = ico(moon[2], 5); q = obj('moon', a * (1, .05, 1) + (moon[0], 143, moon[1]), b, glowm('moon', (1, .95, .82), 1.35), parent=r); q.visible_shadow = False
def glowm(n, c, e): return mat('gl' + n, lambda: (lambda m: (setattr(m.b.inputs['Emission Color'], 'default_value', (*c, 1)), setattr(m.b.inputs['Emission Strength'], 'default_value', e), m.m)[2])(Mat(n, (0, 0, 0))))
def cave(r, w=17, h=15, y=9, seed=1, e=1, roof=1):
    """A rock-cut chamber: rough limestone walls, floor and roof"""
    c = (.40, .30, .195); cliff(empty(r, (0, y, 0)), w + 8, h + 3, seed, .55, name='tomb', c=c); [cliff(empty(r, (s * w / 2, y - 12, 0), (0, 0, -s * 90)), 34, h + 3, seed + 3 + s, .55, name='tomb', c=c) for s in (-1, 1)]; roof and cliff(empty(r, (0, y + 2, h), (90, 0, 0)), w + 8, 32, seed + 7, .5, name='tomb', c=c); land(r, w + 8, 40, lambda p: .12 * noise3(p, .6, 1) + .05 * noise3(p, 2.4, 2), 170, mat('tombf', lambda: rockm('tombf', (.34, .245, .155))), key='cavef'); R = np.random.RandomState(seed)
    for i in range(34): s = R.uniform(.12, .42); v, f = block((s * 1.5, s * 1.2, s), i % 9, 7, s * .35, s * .2); obj('st', v + (R.uniform(-w / 2, w / 2), R.uniform(-6, y - 1), s * .2), f, mat('tomb', lambda: rockm('tomb', c)), parent=r)
def lamplit(r, k=1, cool=.35, warm=1): world((.045, .05, .085), .5); bpy.context.scene.view_settings.exposure = .8; light('AREA', (-8, -13, 13), (0, 1, 7), 520 * k * warm, (1, .62, .32), 4).parent = r; light('AREA', (10, -10, 11), (0, 0, 7), 520 * k * cool, (.40, .55, 1), 5).parent = r
def moonlit(r, k=1): world((.05, .075, .16), .75); bpy.context.scene.view_settings.exposure = .8; light('SUN', (9, -4, 13), (0, 0, 0), 1.15 * k, (.58, .72, 1), .05).parent = r; light('AREA', (-9, -13, 11), (0, 0, 8), 380 * k, (.42, .56, 1), 5).parent = r
def egyptday(r, k=1): sunny(r, k, (1, .85, .62)); world((.62, .60, .56), .55)
def villa(par, w=9, h=8, d=7, seed=1, door=1, win=1):
    """A plastered mud-brick house with a flat roof"""
    def go():
        f = P.Field([-w / 2 - .6, -.6, -.2], [w / 2 + .6, d + .6, h + .8], .14); X, Y, Z = f.x, f.y, f.z; sl = .035 * Z; f.add((np.maximum(np.maximum(np.abs(X) - w / 2 + sl, np.abs(Y - d / 2) - d / 2 + sl), np.maximum(Z - h, -Z - 1)) - .02).astype(np.float32), .1, (.52, .40, .26)); f.cut((np.maximum(np.maximum(np.abs(X) - w / 2 + .55, np.abs(Y - d / 2) - d / 2 + .55), h - .7 - Z)).astype(np.float32), .1)
        if door: f.cut(np.maximum(np.maximum(np.abs(X - door * w * .18) - 1.15, Z - 5.0), Y - 1.2).astype(np.float32), .08, (.05, .035, .022))
        if win: f.cut(np.maximum(np.maximum(np.abs(X + door * w * .24) - .55, np.abs(Z - h * .68) - .5), Y - 1.2).astype(np.float32), .08, (.05, .035, .022))
        v, f_, c = f.mesh(); return v + .05 * noise3(v, .9, seed)[:, None] * (1, 1, 0), f_, c * (1 + .12 * noise3(v, .6, seed + 1))[:, None]
    v, f, c = geo(('villa', w, h, d, seed, door, win), go); obj('villa', v, f, attrm('plas', .95, (2.5, .5, .06), (20, .4, .01), var=.7), c, parent=par)
def palmt(par, seed=0, h=5.5): palm(par, seed, h)
# ---------------------------------------------------------------- the record
def writing(par, w, h, seed=1, x0=0, z0=0, rows=11, y=-.02, clip=None):
    """Lines of hieratic-looking brush signs (not real words), some in red, right to left"""
    R = np.random.RandomState(seed); D = [[], []]; W_ = [[], []]
    for i in range(rows):
        z = z0 + h / 2 - (i + .5) * h / rows; x = x0 + w / 2; s = h / rows * .36; red = 1 if i in (0, 5) else 0
        while x > x0 - w / 2 + s:
            k = R.randint(9); q = np.linspace(0, 1, 12); a = {0: np.stack([-q * 1.3, .5 - q * 1.0 + .35 * np.sin(q * 6)], 1), 1: np.stack([-.2 + .1 * np.sin(q * 5), .8 - 1.7 * q], 1), 2: np.stack([-q * 1.6, -.4 + .15 * np.sin(q * 9)], 1), 3: np.stack([-.5 - .45 * np.cos(q * 5.6), .4 * np.sin(q * 5.6)], 1), 4: np.stack([-q * 1.1, .7 - 1.3 * q ** 2], 1), 5: np.stack([-1.1 * np.sin(q * 3.1), .8 - 1.5 * q], 1), 6: np.stack([-q * .8, .1 + .5 * np.abs(np.sin(q * 6))], 1), 7: np.stack([-.9 * q, -.7 + 1.5 * q], 1), 8: np.stack([-.1 - .8 * q ** .5, .8 - 1.9 * q], 1)}[k]; wd = 1.3 if k in (0, 2) else 1.0
            p = np.stack([x + a[:, 0] * s, 0 * q + y, z + a[:, 1] * s], 1)
            if clip is None or clip(p[:, 0].mean(), p[:, 2].mean()): D[red].append(p); W_[red].append(s * .13 * (1.25 - .8 * q) * R.uniform(.8, 1.3))
            if R.rand() < .4: p2 = p.copy(); p2[:, 2] = z + s * (.9 + .15 * np.sin(q * 4)); p2[:, 0] = x - q * s * .8; (clip is None or clip(p2[:, 0].mean(), p2[:, 2].mean())) and (D[red].append(p2), W_[red].append(np.full(12, s * .09)))
            x -= s * (wd + .55)
    for j in (0, 1):
        if D[j]: v, f = tubes(np.array(D[j]), np.array(W_[j]), 5); obj('sign', v * (1, .25, 1) + (0, y * .75, 0), f, flatm('ink%d' % j, ((.012, .009, .008), (.36, .040, .020))[j], .8), parent=par)
def papyrus(par, w, h, seed=0, curl=.0, edge=0, key=0):
    """A sheet of papyrus: two layers of strips, worn edges. edge = 1: cut clean along the bottom, -1: along the top. Faces -y"""
    def go():
        X, Z = np.meshgrid(np.linspace(-1, 1, 260), np.linspace(-1, 1, 170), indexing='ij'); p = np.stack([X.ravel() * w, 0 * X.ravel(), Z.ravel() * h], 1); e = np.abs(noise3(p * (1, 1, 1), .8, seed)) + .5 * np.abs(noise3(p, 2.7, seed + 1)); e = e.reshape(X.shape); xx = X * w / 2 * (1 - .035 * e * np.abs(X) ** 8); zt = np.where((Z > 0) == (edge < 0), 0, 1) if edge else 1; zz = Z * h / 2 * (1 - .06 * e * np.abs(Z) ** 8 * zt); Y = -.06 * noise3(p, .35, seed + 2).reshape(X.shape) - curl * np.abs(X) ** 4; v, f = grid(xx, Y * .4, zz); c = np.array((.60, .44, .235)) * (1 + .07 * noise3(p * (.05, 1, 1.9), 2.6, seed + 5) + .05 * noise3(p * (1.7, 1, .05), 2.6, seed + 6) + .13 * noise3(p, .7, seed + 3))[:, None]; d = np.minimum(1 - np.abs(X), 1 - np.abs(Z)).ravel(); c *= (.62 + .38 * np.clip(d / .10, 0, 1))[:, None]; hole = noise3(p, 1.5, seed + 9) > 1.42 - .35 * np.clip(1 - d / .2, 0, 1); return v, f[~hole[f].any(1)], c
    v, f, c = geo(('pap', w, h, seed, edge, key), go); obj('papy', v, f, attrm('papm', .85, (3, .3, .02), (40, .25, .004), var=.8), c, parent=par)
def statuette(par, open_=0):
    """A little wooden figure of Osiris on a base: tall plumed crown, crossed arms, painted; hollow from below"""
    W = mat('ost', lambda: attrm('ost_', .55, (4, .4, .02), (26, .4, .006), coat=.1, var=.8))
    def go():
        f = P.Field([-1.7, -1.1, 0], [1.7, 1.2, 11.6], .045); X, Y, Z = f.x, f.y, f.z; BLK, GR, YL, RD = (.030, .022, .018), (.060, .20, .13), (.58, .38, .10), (.36, .055, .025); f.add(f.path([(0, 0, .3), (0, 0, 1.6), (0, 0, 4.4), (0, 0, 5.6)], [.62, .60, .92, .80]), .2, BLK); f.add(f.ell((0, 0, 5.5), (1.18, .62, .70)), .3); f.add(f.ell((0, -.25, .55), (.52, .80, .42)), .25); f.add(f.ell((0, -.05, 7.0), (.62, .60, .78)), .15, GR); f.add(f.cap((0, 0, 6.0), (0, 0, 6.6), .34), .12, GR)
        for s in (-1, 1): f.add(f.path([(s * 1.0, -.1, 5.6), (s * 1.02, -.42, 4.8), (-s * .32, -.78, 5.15)], [.26, .24, .19]), .08, GR if 0 else BLK); f.add(f.path([(-s * .30, -.86, 4.9), (-s * .62, -.72, 6.0)], [.075, .075]), .02, YL); f.add(f.ell((s * .42, .02, 9.2), (.40, .20, 1.55)), .06, GR); f.add(f.ell((s * .22, -.55, 7.12), (.12, .07, .06)), .02, (.62, .58, .48)); f.add(f.ell((s * .22, -.61, 7.12), (.05, .04, .05)), .01, BLK)
        f.add(f.path([(0, 0, 7.5), (0, 0, 8.6), (0, 0, 9.6), (0, 0, 9.95)], [.60, .46, .24, .20]), .08, (.64, .58, .45)); f.add(f.ell((0, -.62, 6.92), (.09, .13, .15)), .05, GR); f.add(f.path([(0, -.55, 6.3), (0, -.66, 5.7)], [.09, .10]), .03, BLK); w = np.abs(np.sin(Z * 5.2)) < .10; body = (Z < 4.3) & (Z > .9); f.c = np.where((body & w)[..., None], np.array(YL, np.float32), f.c); col = (Z > 5.35) & (Z < 6.15) & (np.hypot(X, Z - 6.6) < 1.25) & (Y < 0); f.c = np.where((col & (np.sin(np.hypot(X, Z - 6.6) * 26) > 0))[..., None], np.array(YL, np.float32), np.where(col[..., None], np.array(RD, np.float32), f.c)); mid = body & (np.abs(X) < .22) & (Y < 0); f.c = np.where(mid[..., None], np.array(YL, np.float32), f.c); return f.mesh()
    v, f, c = geo('osiris', go); c = np.where((noise3(v, 1.2, 3) + .6 * noise3(v, 4, 5) > 1.15)[:, None], np.array((.24, .13, .06)), c); obj('osiris', v, f, W, c, parent=par)
    v, f = block((3.0, 4.2, .9), 4, 14, .06, .02); o = obj('base', v + (0, -.4, -.35), f, wm('osb', (.10, .055, .028), .6, (6, .7, 6)), parent=par)
def scroll(par, L=4.0, R_=.42):
    q = np.linspace(0, 1, 200); a = q * 6.283 * 5; rr = .08 + (R_ - .08) * q; X = np.linspace(-L / 2, L / 2, 40); y, z = rr * np.sin(a), rr * np.cos(a); A = np.arange(200); v, f = grid(np.repeat(X[None], 200, 0), np.repeat(y[:, None], 40, 1), np.repeat(z[:, None], 40, 1)); obj('scroll', v, f, attrm('papm', .85, (3, .3, .02), (40, .25, .004), var=.8), np.array((.56, .40, .21)) * (1 + .12 * np.sin(v[:, 0:1] * 21) + .10 * noise3(v, 1, 2)[:, None]), parent=par)
def balance(par, tip=0):
    """A stand balance with two pans on cords"""
    W = wm('bal', (.20, .10, .045), .5, (6, 6, .7)); beam(par, (0, 0, 0), (0, 0, 7.2), .20, m=W, n=10); v, f = lathe([(.001, 0), (1.3, 0), (1.25, .22), (.4, .40), (.2, .6), (.001, .6)], 40); obj('foot', v, f, W, parent=par); g = empty(par, (0, -.30, 6.7), (0, tip, 0)); beam(g, (-3.3, 0, 0), (3.3, 0, 0), .15, m=W, n=12); out = []
    for s in (-1, 1): e = empty(g, (s * 3.2, 0, 0), (0, -tip, 0)); [rope(e, [(0, 0, 0), (1.0 * math.cos(a), 1.0 * math.sin(a), -3.4)], .025) for a in (.5, 2.6, 4.7)]; v, f = lathe([(.001, -3.62), (.6, -3.56), (1.04, -3.38), (1.08, -3.40), (.6, -3.64), (.001, -3.70)], 40); obj('pan', v, f, copper(), parent=e); out.append(e)
    return out
def blaze(par, t, s=1, e=500):
    """Flames without logs: the coffin itself is burning"""
    n0 = set(bpy.data.objects); flames(par, t, s, e)
    for o in [o for o in bpy.data.objects if o not in n0 and o.type == 'MESH' and not o.name.startswith(('flame', 'ember'))]: bpy.data.objects.remove(o)
    'softfl' in MATS and setattr(MATS['softfl'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 'default_value', .62)
