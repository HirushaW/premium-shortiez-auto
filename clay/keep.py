"""Kit for the castle film (Rochester, autumn 1215): knights in mail with plain cloth surcoats, King John, a clerk, miners, a crossbowman; the great square keep with its corner turrets, whole, broken and mended with a round one; rope-pulled stone throwers, the mine with its wooden props, bristly medieval pigs."""
from pirate import *
from egypt import blaze, glowm, nightsky, moonlit, lamplit
import london as _L
MAIL = (.205, .210, .222); RAG = (.345, .295, .215); CAEN = (.47, .405, .29)
def mailm():   # iron rings
    m = Mat('mail', rough=.46, metal=.72, attr=True); m.mul(m.ramp(m.noise(2.2, 5, .7), [(.32, (.42, .36, .30)), (.62, (1.25, 1.22, 1.18))])); k = 5.4
    for off in ((0, 0, 0), (.5, .5, .5)):
        t = m.n.new('ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value = k; t.inputs['Randomness'].default_value = .10; mp = m.n.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = tuple(q / k for q in off); m.l.new(m.tc.outputs['Object'], mp.inputs[0]); m.l.new(mp.outputs[0], t.inputs['Vector']); r = m.ramp(t.outputs['Distance'], [(.14, (0, 0, 0)), (.33, (1, 1, 1)), (.52, (0, 0, 0))]); m.bump(r, 1.0, .07)
        if off[0] == 0: m.mul(m.ramp(t.outputs['Distance'], [(.10, (.22, .21, .20)), (.30, (1.2, 1.2, 1.2)), (.55, (.30, .29, .28))]), .85)
    return m.m
def surcoat(col, W=1, trim=None):
    def fn(v, c):
        cl = np.abs(c[:, :3] - np.array(MAIL)).max(1) < .03; z = v[:, 2]; r = (v[:, 0] / (1.37 * W)) ** 2 + ((v[:, 1] - .12) / (1.02 * W)) ** 2; r2 = (v[:, 0] / (1.42 * W)) ** 2 + ((v[:, 1] - .12) / (1.50 * W)) ** 2; sh = np.abs(v[:, 0]) < .98 * W - .30 * np.clip(-1.9 - z, -1, 0)
        on = cl & (((z > -4.5) & (r < 1.10) & ((z < -2.75) | sh)) | ((z <= -4.5) & (z > -6.62) & (r2 < 1.05 + .12 * np.clip(-5 - z, 0, 1.6)))) & (np.hypot(v[:, 0], v[:, 1] - .14) > .50); c[on, :3] = np.array(col)
        if trim is not None: k = on & (z < -6.35); c[k, :3] = np.array(trim)
    return fn
def mailfaces(par):
    o = [o for o in par.children if o.name.startswith('body')][-1]; me = o.data; n = len(me.vertices); c = np.empty(n * 4, np.float32); me.color_attributes[0].data.foreach_get('color', c); c = c.reshape(-1, 4)[:, :3]; ix = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', ix); vi = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', vi); on = (np.abs(c - np.array(MAIL)).max(1) < .03)[vi.reshape(len(ix), -1)].all(1); o.data.materials.append(mat('mail', mailm)); ix[on] = len(me.materials) - 1; me.polygons.foreach_set('material_index', ix)
def coif_(par, g, up=1, jd=0):   # a hood of mail, up or thrown back
    v, f, c = P.hood(up=up, jd=jd, col=MAIL); return obj('mcoif', v, f, mat('mail', mailm), np.tile(MAIL, (len(v), 1)), parent=g if up else par)
def knight(par, mood, arms=DOWN, hands=DH, legs=LG, sur=(.035, .075, .20), coif=1, u=0, bl=(), thin=0, who={}, hair=(.75, .13, .032, 1400), hcol=(.080, .040, .018), brd=None, skin=P.SKIN, iris=(.10, .16, .14), stubble=2600, seed=1, trim=None, dirt=.15, headkw={}, **hk):
    """A knight: mail from head to foot under a plain sleeveless cloth coat"""
    p = blink(mood if isinstance(mood, dict) else F(mood), u, bl); fat = -.05 - .38 * thin; hs = [(None if k is None else dict(dict(k, lines=0), dirt=.2), q) for k, q in hands]
    g = londoner(par, p, arms, hs, legs, who=who, hair=None if coif else hair, hcol=hcol, brd=brd, skin=skin, iris=iris, cloth=MAIL, hose=MAIL, band=0, cuffs=0, buttons=0, belt=(.075, .040, .018), seed=seed, fat=fat, stubble=stubble, headkw=dict(dict(dirt=dirt), **headkw, **hk), body=dict(skirt=1, sleeve=.93))
    paint_body(par, surcoat(sur, 1 + .35 * fat, trim)); mailfaces(par); coif_(par, g, coif, p['open'] * .24); return g
YW = dict(nose=.95, nosew=.95, jaw=.95, chin=.95, age=.35)
def you(par, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), **k): return knight(par, mood, arms, hands, legs, u=u, bl=bl, **dict(dict(who=YW, seed=3), **k))
def mate(par, i, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), **k):
    w = (dict(sur=(.42, .26, .045), who=dict(nose=1.15, nosew=1.1, jaw=1.05, age=1.1, chin=1.05), hcol=(.36, .13, .035), brd=(.50, 900), skin=(.62, .36, .26), stubble=0, iris=(.16, .20, .10)), dict(sur=(.30, .030, .026), who=dict(nose=.85, nosew=1.15, jaw=1.1, age=.6), hcol=(.045, .024, .012), stubble=4200, iris=(.07, .045, .022)), dict(sur=(.055, .16, .075), who=dict(nose=1.25, jaw=.85, chin=.85, age=1.8, cheek=1.1), hcol=(.42, .40, .37), brd=(.70, 1000), stubble=0, iris=(.16, .22, .26)), dict(sur=(.40, .37, .30), who=dict(nose=1.0, jaw=.9, age=.1), hcol=(.22, .12, .045), stubble=600))[i % 4]
    return knight(par, mood, arms, hands, legs, u=u, bl=bl, seed=i + 5, **dict(w, **k))
def cloak(par, col=(.10, .012, .016), lining=(.30, .24, .16), L=8.4, sway=0, seed=0, gap=.62):
    """A long mantle over the shoulders, open in front"""
    A, K = np.meshgrid(np.linspace(-np.pi * (1 - gap * .32), np.pi * (1 - gap * .32), 170), np.linspace(0, 1, 90), indexing='ij'); z = -1.62 - L * K; q = -1.62 - z; rx = np.interp(q, [0, .30, .75, 1.6, L], [.72, 1.12, 1.62, 1.78, 2.35]); ry = np.interp(q, [0, .30, .75, 1.6, L], [.62, .82, 1.02, 1.16, 1.75]); fo = (.085 * np.sin(A * 11 + seed) + .05 * np.sin(A * 19 + 2)) * np.clip(q / 2.5, 0, 1); X = np.sin(A) * (rx + fo); Y = .12 + np.cos(A) * (ry + fo) + sway * K ** 2; v, f = grid(X, Y, z); n = P_normals(v, f)
    n = n if (n * (v * (1, 1, 0))).sum() > 0 else -n; obj('cloak', v + n * .05, f, clothm('ck%s' % (col,), col, 34, .6), parent=par); obj('lining', v - n * .02, f, clothm('ln%s' % (lining,), lining, 26, .5), parent=par); e = A.shape[0]; i = np.arange(A.size).reshape(A.shape)
    for k in (0, e - 1): vv, ff = tubes(v[i[k]][None], np.full((1, 90), .075), 7); obj('hem', vv, ff, flatm('gtr', (.58, .40, .13), .4), parent=par)
from mary import normals as P_normals
def goldk(): m = Mat('goldk', (.80, .53, .17), rough=.22, metal=1); m.mul(m.ramp(m.noise(4, 5, .7), [(.34, (.58, .48, .36)), (.6, (1.1, 1.06, 1))])); m.bump(m.noise(9, 4), .25, .02); return m.m
def crown(g):
    e = empty(g, (0, .10, .60), (-5, 0, 0)); G = mat('goldk', goldk); v, f = lathe([(1.00, 0), (1.07, .02), (1.08, .10), (1.05, .14), (1.06, .44), (1.09, .48), (1.08, .56), (1.01, .57), (1.00, 0)], 72); obj('crown', v * (1.0, 1.08, 1), f, G, parent=e)
    b, bf = ico(1, 3)
    for i in range(8):
        a = i * math.pi / 4 - math.pi / 2; q = empty(e, (1.05 * math.cos(a), 1.05 * 1.08 * math.sin(a), .54), (0, 0, math.degrees(a) + 90)); big = i % 2 == 0; k = 1 if big else .62
        for c, s in (((0, 0, .34 * k), (.13 * k, .06, .34 * k)), ((-.17 * k, 0, .22 * k), (.12 * k, .055, .16 * k)), ((.17 * k, 0, .22 * k), (.12 * k, .055, .16 * k)), ((0, 0, .10 * k), (.24 * k, .07, .06))): obj('fleur', b * s + c, bf, G, parent=q)
        obj('gem', b * (.115, .06, .115) + (0, -.05, -.25), bf, mat('gem%d' % (i % 3), lambda: (lambda m: (m.b.inputs['Coat Weight'].__setattr__('default_value', 1), m.m)[1])(Mat('gem', ((.36, .008, .012), (.012, .05, .30), (.02, .20, .07))[i % 3], rough=.12))), parent=q)
KW = dict(nose=1.0, nosew=1.0, jaw=1.02, chin=.95, age=1.05, brow=1.15, cheek=1.0)
def king(par, mood, arms=DOWN, hands=DH, u=0, bl=(), hem=-10.3, cl=1, **hk):
    """King John, about 48: shoulder-long hair, short beard, red tunic, blue mantle, crown"""
    g = londoner(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, [(None if k is None else dict(dict(k, lines=0), dirt=.02), q) for k, q in hands], None, who=KW, hair=(1.30, .10, .032, 1700), hcol=(.115, .046, .018), brd=(.42, 1000), skin=(.64, .39, .28), iris=(.09, .14, .10), cloth=(.33, .022, .026), hose=(.33, .022, .026), band=0, cuffs=0, buttons=0, belt=(.50, .34, .11), seed=4, fat=.12, headkw=dict(dict(dirt=.03), **hk), body=dict(skirt=1, sleeve=.90))
    gown(par, (.33, .022, .026), hem, 3); cloak(par, (.018, .040, .135), (.52, .47, .38)); crown(g); bv, bf = ico(1, 3); obj('clasp', bv * (.26, .10, .26) + (0, -1.02, -2.05), bf, mat('goldk', goldk), parent=par); return g
def common(par, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), cloth=(.20, .135, .075), hood=None, i=0, **hk):
    """A miner or a clerk's helper: wool tunic, hose, linen cap"""
    w = (dict(who=dict(nose=1.1, nosew=1.2, jaw=1.1, age=.9), brd=(.45, 900), hcol=(.075, .038, .016)), dict(who=dict(nose=.9, jaw=.9, age=.4), stubble=3600, hcol=(.16, .08, .03)))[i % 2]
    return londoner(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, [(None if k is None else dict(dict(k, lines=0), dirt=.6), q) for k, q in hands], legs, hair=(.7, .14, .034, 1100), cloth=cloth, hose=(.13, .10, .07), coif=1, band=0, cuffs=0, buttons=0, belt=(.07, .036, .016), seed=6 + i, fat=.05, headkw=dict(dict(dirt=.55), **hk), body=dict(skirt=1, sleeve=.60), **w)
def kettle(g):   # an iron hat with a wide brim
    e = empty(g, (0, .06, .36), (-4, 0, 0)); v, f = lathe([(1.62, -.16), (1.66, -.12), (1.12, .10), (1.08, .20), (1.02, .55), (.80, .95), (.40, 1.20), (.001, 1.26)], 64); obj('kettle', v * (1, 1.06, 1), f, mat('helm', helmm), parent=e); b, bf = ico(.05, 2)
    for i in range(14): a = i * 2 * math.pi / 14; obj('rivet', b + (1.11 * math.cos(a), 1.175 * math.sin(a), .16), bf, mat('helm', helmm), parent=e)
def helmm(): m = Mat('helm', (.25, .25, .26), rough=.34, metal=.95); m.mul(m.ramp(m.noise(4, 6, .7), [(.36, (.50, .40, .32)), (.60, (1.15, 1.15, 1.15))])); m.bump(m.noise(7, 4, .6), .35, .03); return m.m
# ---------------------------------------------------------------- stone
def courses(u, z, dz=.62, L=1.35, seed=0, j=.055):
    """Coursed rubble: how deep the joint is (0 in the joint, 1 on the stone), and a number of its own for each stone"""
    u = u + .05 * np.sin(z * 1.7 + seed); zz = z + .06 * np.sin(u * .9 + seed) + .03 * np.sin(u * 2.3); k = np.floor(zz / dz).astype(int); R = np.random.RandomState(seed + 11); off = R.rand(4001)[k % 4001]; w = L * (.75 + .5 * R.rand(4001)[(k * 7 + 3) % 4001]); q = u / w + off * 9; i = np.floor(q).astype(int); q0 = q - i; jt = .28 * (R.rand(9001)[(i * 13 + k * 31) % 9001] - .5); jn = .28 * (R.rand(9001)[((i + 1) * 13 + k * 31) % 9001] - .5); a = (q0 - jt * (q0 < .5)) * w; b = (1 - q0 + jn * (q0 >= .5)) * w; c = (zz / dz - k) * dz; e = np.minimum(np.minimum(a, b), np.minimum(c, dz - c)); idn = R.rand(9001)[(i * 37 + k * 101) % 9001]; return np.clip(e / j, 0, 1) ** .6, idn, R.rand(9001)[(i * 17 + k * 211 + 5) % 9001]
def stonecol(e, i, i2, p, base=RAG, seed=0, wet=None):
    c = np.array(base) * (.66 + .62 * i)[:, None] * np.stack([1 + 0 * i2, .97 + .06 * i2, .88 + .22 * i2], 1); n = noise3(p, .12, seed + 2); c = c * (1 + .20 * n + .12 * noise3(p, .55, seed + 4))[:, None]; m = np.array((.30, .26, .20)); c = m * .62 * (1 - e)[:, None] + c * e[:, None]; st = np.clip(noise3(p * (1, 1, .18), .8, seed + 7) - .28, 0, 1)[:, None]; return np.clip(c * (1 - .65 * st), 0, 1)
def ragm(): return attrm('ragst', .92, (5, .5, .05), (34, .45, .012), var=.72)
def tower(par, w, d, h, seed=0, wins={}, pil=(), res=.13, base=RAG, batter=.9, cut=None, sides=(0, 1, 2, 3), key='tw', crn=1, quoin=1, mh=1.7):
    """A square tower, foot at z = 0. wins: {side: [(u, z, width, height)]}; side 0 faces -y, 1 +x, 2 +y, 3 -x. cut(p) > 0: gone"""
    def go():
        V, F_, C, k = [], [], [], 0
        for s in sides:
            W = w if s % 2 == 0 else d; D = d if s % 2 == 0 else w; nu, nz = int(W / res) + 2, int(h / res) + 2; U, Z = np.meshgrid(np.linspace(-W / 2 - .13, W / 2 + .13, nu), np.linspace(0, h, nz), indexing='ij'); u, z = U.ravel(), Z.ravel(); e, i, i2 = courses(u, z, seed=seed + s * 5); out = batter * np.clip(1 - z / 5, 0, 1); col_ = np.ones((len(u), 1)); q = np.minimum(u + W / 2, W / 2 - u)
            for pu, pw, ph in pil: out = out + .75 * np.clip((pw / 2 - np.abs(u - pu)) / .10, 0, 1) * np.clip((ph - z) / .5, 0, 1)
            y = -out - .13 * e - .05 * i * e - .10 * noise3(np.stack([u, 0 * u, z], 1), .25, seed); p = np.stack([u, y, z], 1); c = stonecol(e, i, i2, np.stack([u + s * 40, y, z], 1), base, seed)
            if quoin: ql = np.where(np.floor(z / 1.24).astype(int) % 2 == 0, 1.5, .85); on = q < ql; zq = (z / 1.24) % 1; jq = np.minimum(np.minimum(zq, 1 - zq) * 1.24, np.abs(q - ql)); t = np.clip(jq / .06, .35, 1); c[on] = (np.array(CAEN) * (1 + .10 * noise3(np.stack([u, z * 1.3, 0 * u], 1), .6, 3))[:, None] * t[:, None])[on]
            for (cu, cz, ww, hh) in wins.get(s, ()):   # round-headed windows
                x, zz = np.abs(u - cu), z - cz; inn = lambda g: (((zz > -g) & (zz < hh) & (x < ww / 2 + g)) | ((zz >= hh) & (np.hypot(x, zz - hh) < ww / 2 + g))); fr = inn(.42) & ~inn(0); hol = inn(0); a_ = np.where(zz > hh, np.arctan2(zz - hh, x) * 2.4, zz * 1.1); c[fr] = (np.array(CAEN) * 1.05 * np.clip(np.minimum(a_ % 1, 1 - a_ % 1) / .07, .4, 1)[:, None])[fr]; p[fr, 1] = -out[fr] - .22; p[hol, 1] = 1.2; c[hol] = (.012, .011, .012)
            f = grid(U, Z, Z)[1]; p[:, 0] = u * (1 + 2 * np.maximum(out - (.75 if 0 else 0), 0) / W * (q < 99)) if not pil else u * (1 + 2 * batter * np.clip(1 - z / 5, 0, 1) / W); p[:, 1] += -D / 2; a = s * math.pi / 2; ca, sa = math.cos(a), math.sin(a); p = np.stack([p[:, 0] * ca - p[:, 1] * sa, p[:, 0] * sa + p[:, 1] * ca, p[:, 2]], 1)
            if cut is not None: g = cut(p) > 0; f = f[~g[f].any(1)]
            V.append(p); F_.append(f + k); C.append(c); k += len(p)
        if crn:   # battlements
            for s in sides:
                W = w if s % 2 == 0 else d; D = d if s % 2 == 0 else w; n = max(2, int(round(W / 3.3))); st = W / n
                for j in range(n): v, f = block((st * .62, .9, mh), seed + j + s * 9, 14, .10, .05); u_ = -W / 2 + (j + .5) * st; v = v + (u_, -D / 2 + .40, h + mh / 2 - .05); e, i, i2 = courses(v[:, 0], v[:, 2], seed=seed + s * 5); c = stonecol(e, i, i2, v, base, seed); a = s * math.pi / 2; ca, sa = math.cos(a), math.sin(a); v = np.stack([v[:, 0] * ca - v[:, 1] * sa, v[:, 0] * sa + v[:, 1] * ca, v[:, 2]], 1); ok = cut is None or not (cut(v) > 0).any(); ok and (V.append(v), F_.append(f + k), C.append(c)); k += len(v) if ok else 0
        return np.concatenate(V), np.concatenate(F_), np.concatenate(C)
    v, f, c = geo((key, w, d, h, seed, str(wins), res, base, cut is not None), go); o = obj('tower', v, f, ragm(), c, parent=par); z = h - .5; obj('roof', np.array([(-w / 2 + .3, -d / 2 + .3, z), (w / 2 - .3, -d / 2 + .3, z), (w / 2 - .3, d / 2 - .3, z), (-w / 2 + .3, d / 2 - .3, z)], float), np.array([[0, 1, 2, 3]]), flatm('roofl', (.10, .095, .09), .9), parent=par) if cut is None else None; return o
def drum(par, R_=4.6, h=52, seed=5, res=.13, base=CAEN, wins=((-90, 14, 1.0, 2.6), (-90, 33, 1.0, 2.6))):   # the round turret built later
    def go():
        n, m = int(2 * math.pi * R_ / res), int(h / res); A, Z = np.meshgrid(np.linspace(0, 2 * np.pi, n), np.linspace(0, h, m), indexing='ij'); a, z = A.ravel(), Z.ravel(); u = a * R_; e, i, i2 = courses(u, z, seed=seed); r = R_ + .9 * np.clip(1 - z / 5, 0, 1) + .11 * e + .04 * i * e; c = stonecol(e, i, i2, np.stack([u, 0 * u, z], 1), base, seed)
        for (wa, cz, ww, hh) in wins: x = np.abs((a - math.radians(wa % 360) + np.pi) % (2 * np.pi) - np.pi) * R_; zz = z - cz; hol = ((zz > 0) & (zz < hh) & (x < ww / 2)) | ((zz >= hh) & (np.hypot(x, zz - hh) < ww / 2)); r[hol] -= 1; c[hol] = (.012, .011, .012)
        v, f = grid((r * np.cos(a)).reshape(A.shape), (r * np.sin(a)).reshape(A.shape), Z); V, F_, C = [v], [f], [c]; k = len(v)
        for j in range(9): b, bf = block((1.9, .9, 1.7), j, 12, .1, .05); q = j * 2 * math.pi / 9; b = b + (0, -R_ + .35, h + .8); b = np.stack([b[:, 0] * math.cos(q) - b[:, 1] * math.sin(q), b[:, 0] * math.sin(q) + b[:, 1] * math.cos(q), b[:, 2]], 1); V.append(b); F_.append(bf + k); C.append(np.tile(np.array(base) * .92, (len(b), 1))); k += len(b)
        return np.concatenate(V), np.concatenate(F_), np.concatenate(C)
    v, f, c = geo(('drum', R_, h, seed), go); return obj('drum', v, f, ragm(), c, parent=par)
KW_, KH = 30., 44.
WINS = {0: [(-6, 9, .7, 2.0), (6, 9, .7, 2.0), (-6, 18, 1.5, 2.6), (6, 18, 1.5, 2.6), (-7.5, 28, 1.8, 3.4), (-3.4, 28, 1.8, 3.4), (3.4, 28, 1.8, 3.4), (7.5, 28, 1.8, 3.4), (-6, 37, 1.4, 2.4), (6, 37, 1.4, 2.4)], 1: [(-6, 9, .7, 2.0), (6, 9, .7, 2.0), (-6, 18, 1.5, 2.6), (6, 18, 1.5, 2.6), (-6.5, 28, 1.8, 3.4), (0, 28, 1.8, 3.4), (6.5, 28, 1.8, 3.4), (-6, 37, 1.4, 2.4), (6, 37, 1.4, 2.4)]}
def breach(p): d = np.hypot(np.hypot(p[:, 0] - 15, p[:, 1] + 15), 0) - (9.5 + .16 * np.clip(p[:, 2] - 8, 0, 40) + 1.6 * noise3(p, .35, 3) + .7 * noise3(p, 1.1, 4)); return np.where(p[:, 2] > 3.0 + 1.2 * noise3(p, .4, 5), -d, -1)
def keep(par, state=0, res=.13):
    """The great tower: 30 wide, 44 high, four corner turrets. state 0: whole; 1: the near right corner is gone; 2: mended with a round turret"""
    par = empty(par, (0, 0, -.8))
    tower(par, KW_, KW_, KH, 1, WINS, ((0, 2.6, 41),), res, cut=breach if state == 1 else None, sides=(0, 1, 3), key='keep%d' % state, quoin=0)
    for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        if i == 1 and state == 1: continue
        e = empty(par, (x * 12.4, y * 12.4, 0))
        if i == 1 and state == 2: drum(e); continue
        tower(e, 7.6, 7.6, 52, 3 + i, {s: [(0, 12, .5, 1.8), (0, 24, .5, 1.8), (0, 47, 1.0, 1.9)] for s in (0, 1, 3)}, (), res, sides=(0, 1, 3) if i != 1 else (0, 1, 2, 3), key='tur')
    if state == 1:   # what is seen inside: floors gone, the wall that divides the tower
        v, f = grid(*(lambda X, Z: (X, 0 * X + 1.0 + .12 * noise3(np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1), .5, 2).reshape(X.shape), Z))(*np.meshgrid(np.linspace(-14.4, 14.4, 180), np.linspace(0, 43, 260), indexing='ij'))); e, i, i2 = courses(v[:, 0], v[:, 2], seed=9); obj('cross', v, f, ragm(), stonecol(e, i, i2, v, RAG, 9) * .55, parent=par); rubble(empty(par, (13.5, -14.5, 0)), 260, 11, 4.2)
def rubble(par, n=120, w=8, h=3, seed=1, s=(.35, 1.5)):
    def go():
        R = np.random.RandomState(seed); V, F_, C, k = [], [], [], 0
        for i in range(n): r, a = w * R.rand() ** .75, R.rand() * 6.3; q = R.uniform(*s) * (1.2 - .5 * r / w); v, f = block((q * R.uniform(.8, 1.5), q, q * R.uniform(.6, .9)), i, 7, q * .10, .06); M_ = np.array(Matrix.Rotation(R.uniform(-.7, .7), 3, 'X') @ Matrix.Rotation(R.uniform(-.7, .7), 3, 'Y') @ Matrix.Rotation(R.rand() * 6, 3, 'Z')); v = v @ M_ + (r * math.cos(a), r * math.sin(a), max(0, h * (1 - (r / w) ** 1.2)) * R.uniform(.55, 1.0) + .2 * q); V.append(v); F_.append(f + k); C.append(np.tile(np.array(CAEN if R.rand() < .25 else RAG) * R.uniform(.7, 1.2), (len(v), 1))); k += len(v)
        a = np.linspace(0, 2 * np.pi, 50); K = np.linspace(0, 1, 20); A, B = np.meshgrid(a, K, indexing='ij'); X, Y = B * w * 1.05 * np.cos(A), B * w * 1.05 * np.sin(A); q = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); v, f = grid(X, Y, (np.maximum(h * .75 * (1 - B.ravel() ** 1.2), 0) + .18 * noise3(q, 1.2, 3) * (1 - B.ravel())).reshape(X.shape)); V.append(v); F_.append(f + k); C.append(np.tile(np.array((.30, .26, .20)), (len(v), 1))); return np.concatenate(V), np.concatenate(F_), np.concatenate(C)
    v, f, c = geo(('rub', n, w, h, seed), go); return obj('rubble', v, f, ragm(), c, parent=par)
# ---------------------------------------------------------------- outside
def grassm(): m = Mat('grass', rough=.97, attr=True); m.mul(m.ramp(m.noise(.6, 6, .7), [(.32, (.62, .60, .48)), (.64, (1.2, 1.15, 1.0))])); m.bump(m.noise(6, 5, .7), .7, .10); m.bump(m.noise(26, 3), .5, .03); return m.m
def field(r, fn=None, w=170, d=150, y=40, mud=.5, seed=2, n=260, key='fld', blades=5000):
    fn = fn or (lambda p: .35 * noise3(p, .10, seed) + .10 * noise3(p, .6, 3)); X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-d / 2, d / 2, n) + y, indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); z = fn(p); v, f = grid(X, Y, z.reshape(X.shape)); g = np.clip(.5 + mud + .9 * noise3(p, .13, 7) + .3 * noise3(p, .7, 8) - .5, 0, 1)[:, None]; c = np.array((.115, .150, .042)) * (1 - g) + np.array((.125, .085, .050)) * g; obj('field', v, f, mat('grass', grassm), c, parent=r)
    def go(): R = np.random.RandomState(5); b = np.stack([R.uniform(-22, 22, blades), y - d * .42 + 46 * R.rand(blades) ** 1.5, 0 * R.rand(blades)], 1); b = b[noise3(b, .13, 7) < .15 - mud * .3]; b[:, 2] = fn(b) - .04; q = np.linspace(0, 1, 5)[None, :, None]; m = len(b); L = R.uniform(.25, .75, m)[:, None, None]; dr = R.normal(0, .35, (m, 1, 3)) * (1, 1, 0) + (0, 0, 1); return tubes(b[:, None] + dr * L * q + (R.normal(0, .3, (m, 1, 3)) * (1, 1, 0)) * L * q ** 2, .028 * (1 - .9 * q[..., 0]).repeat(m, 0), 3)
    if blades: v, f = geo((key, 'bl', blades, mud), go); obj('blades', v, f, flatm('blade', (.13, .17, .045), .8), parent=r)
def greyday(r, k=1, t=0): bpy.context.scene.cycles.transparent_max_bounces = 96; world((.50, .55, .62), .75); bpy.context.scene.view_settings.exposure = .75; light('SUN', (-9, -13, 14), (0, 0, 0), 2.6 * k, (1, .90, .76), .10).parent = r
def autumn(r, t=0, cover=.75, y=95, e=.85, c0=(.86, .76, .60), c1=(.36, .44, .54)): heaven(sc_(r, (0, 0, -4), 1.7), c0, c1, (.86, .83, .78), -4, 75, cover=cover, e=e, t=t, y=y)
def tent(par, w=9, h=8, c=(.52, .46, .34), c2=(.36, .05, .035), seed=0):
    n = 14; a = np.linspace(0, 2 * np.pi, 560); K = np.linspace(0, 1, 130); A, B = np.meshgrid(a, K, indexing='ij'); wl = .30; rr = np.where(B < wl, 1.0 - .04 * B / wl, .96 * (1 - (B - wl) / (1 - wl)) ** 1.06 + .02); zz = np.where(B < wl, B / wl * h * .42, h * .42 + (B - wl) / (1 - wl) * h * .58) - .22 * np.sin(np.clip((B - wl) / (1 - wl), 0, 1) * np.pi); r2 = rr * (1 - .035 * np.abs(np.cos(A * n / 2))); v, f = grid(r2 * w / 2 * np.cos(A), r2 * w / 2 * np.sin(A), zz); s = (np.floor(A.ravel() / (2 * np.pi) * n) % 2)[:, None]; col = np.array(c) * (1 - s) + np.array(c2) * s; dg = (np.abs((A.ravel() + np.pi / 2 + .2 * B.ravel() + np.pi) % (2 * np.pi) - np.pi) < .24 * np.clip(1 - B.ravel() / .42, 0, 1)); col[dg] = (.012, .010, .009); obj('tent', v, f, attrm('tentm', .9, (2, .4, .05), (60, .3, .006), var=.8), col, parent=par); beam(par, (0, 0, h * .9), (0, 0, h + 1.2), .16, n=5); b, bf = ico(.24, 2); obj('knob', b + (0, 0, h + 1.3), bf, mat('goldk', goldk), parent=par)
def pennon(par, L=11, c=(.36, .03, .03), t=0, w=3.4, h=1.5):
    beam(par, (0, 0, 0), (0, 0, L), .16, n=6); X, Z = np.meshgrid(np.linspace(0, 1, 40), np.linspace(-.5, .5, 14), indexing='ij'); v, f = grid(X * w, .30 * np.sin(X * 6 - t * 5) * X, L - h * .6 + Z * h * (1 - .75 * X) + .12 * np.sin(X * 5 - t * 4) * X); v2 = np.concatenate([v, v + (0, .02, 0)]); obj('pennon', v2, np.concatenate([f, f[:, ::-1] + len(v)]), clothm('pn%s' % (c,), c, 40, .4), parent=par)
def thrower(par, a=0, crew=1, stone=1, s=1):
    """A stone thrower worked by a pulling team. a: turn of the arm in degrees, 0 = loaded, 115 = let go. Throws towards +y"""
    W = wm('tm', (.20, .125, .065), .8, (6, 6, .7)); H = 9.5
    for x in (-1.9, 1.9):
        beam(par, (x * 1.5, -4.2, 0), (x, 0, H), .55, .5, W, 1); beam(par, (x * 1.5, 4.2, 0), (x, 0, H), .55, .5, W, 2); beam(par, (x * 1.42, -4.6, .3), (x * 1.42, 4.6, .3), .55, .5, W, 3); beam(par, (x * 1.27, -2.3, 4.6), (x * 1.27, 2.3, 4.6), .36, .34, W, 4)
    for y in (-3.6, 3.6): beam(par, (-3.4, y, .75), (3.4, y, .75), .45, .45, W, 5)
    beam(par, (-2.7, 0, H), (2.7, 0, H), .5, .5, W, 6); g = empty(par, (0, 0, H + .3), (-(a - 38), 0, 0)); beam(g, (0, -11.5, 0), (0, 4.4, 0), .52, .55, W, 7); beam(g, (-1.7, 4.2, 0), (1.7, 4.2, 0), .34, .34, W, 8)
    for y in (-6, -2.5, 1.5, 3.4): v, f = lathe([(.36, -.2), (.42, -.12), (.42, .12), (.36, .2)], 18); o = obj('lash', v, f, mat('rope', ropem), parent=empty(g, (0, y, 0), (90, 0, 0)))
    if a < 100: d = math.radians(-(a - 38)); tip = (0, -11.5 * math.cos(d), H + .3 - 11.5 * math.sin(d)); lo = (0, tip[1] + 3.2 - .05 * a, max(tip[2] - 4.6, .75)); rope(par, hang(tip, (-.35, lo[1], lo[2] + .2), .1, 12), .06); rope(par, hang(tip, (.35, lo[1], lo[2] + .2), .1, 12), .06); stone and boulder(par, lo, .72)
    d = math.radians(-(a - 38)); e = (4.2 * math.cos(d), H + .3 + 4.2 * math.sin(d))
    for i in range(5): x = -1.5 + i * .75; rope(par, hang((x, e[0], e[1]), (x * 1.9, 7.2, max(3.6, min(6.5, e[1] - 4))), .25, 14), .055)
def boulder(par, at, s=.8, seed=0): v, f = ico(1, 4); v = v * s * (1 + .10 * noise3(v, 1.3, seed) + .04 * noise3(v, 4, seed))[:, None]; return obj('boulder', v + at, f, ragm(), np.tile(np.array(RAG) * .95, (len(v), 1)), parent=par)
def dust(par, p, n=12, s=2.0, k=1, seed=0, c=(.62, .55, .44), w=None):   # k: 0 to 1, the cloud grows and thins out
    R = np.random.RandomState(seed)
    for i in range(n): a, q = R.rand() * 6.3, R.rand(); r = (w or s) * (.4 + 1.6 * k) * q; puff(par, (p[0] + r * math.cos(a), p[1] + .6 * r * math.sin(a), p[2] + (w or s) * (R.rand() * 1.2 * (1 - .6 * q) + .8 * k * (1 - q))), s * (.45 + .8 * k) * R.uniform(.7, 1.2), 1.25 * (1 - k) ** .8, seed + i)
def debris(par, at, s=.8, i=0, tone=1):   # a squared stone, tumbling
    b, bf = geo(('cb', i % 12), lambda: block((1.4, 1, .8), i, 9, .12, .06)); o = obj('chunk', b * s, bf, ragm(), np.tile(np.array(CAEN if i % 4 == 0 else RAG) * tone * (.8 + .3 * (i % 3) / 2), (len(b), 1)), parent=par); o.location = tuple(at); o.rotation_euler = (i * 1.7 + at[2] * .21, i * .9 + at[2] * .13, i * 2.3); return o
# ---------------------------------------------------------------- things
def pig(par, t=0, step=0, nod=0, col=(.50, .30, .22), spots=0, key='pig', up=0, open_=0, hair_=1.):
    """A medieval pig, fat but bristly: long snout, ridge of hair along the back, facing -y"""
    k = 8; i = int(round(step / (2 * math.pi) * k)) % k; an = i * 2 * math.pi / k; hd = np.array((0, -3.6, 3.15 + up))
    def bd():
        f = P.Field([-2.1, -6.2, -.15], [2.1, 4.0, 5.6 + up], .062); E = f.ell; f.add(E((0, .2, 2.95), (1.52, 2.75, 1.55)), .1, col); f.add(E((0, -1.9, 3.05), (1.18, 1.25, 1.30)), .5); f.add(E((0, 2.0, 3.0), (1.30, 1.25, 1.32)), .5); f.add(E(tuple(hd + (0, .1, 0)), (.92, 1.05, .92)), .45); f.add(f.path([tuple(hd + (0, -.6, -.10)), tuple(hd + (0, -1.20, -.30)), tuple(hd + (0, -1.50, -.34))], [.74, .54, .50]), .25); f.add(E(tuple(hd + (0, -1.98, -.33)), (.56, .13, .47)), .05, (.55, .27, .22)); f.d = (f.d - .035 * np.exp(-((np.sin((f.y - hd[1]) * 9)) / .35) ** 2) * (f.y < hd[1] - 1.0) * (f.y > hd[1] - 1.8) * (f.z > hd[2] - .2) * -1).astype(np.float32)
        for s in (-1, 1):
            f.cut(E(tuple(hd + (s * .19, -2.12, -.30)), (.085, .12, .13)), .03, (.05, .02, .02)); ear = f.path([tuple(hd + (s * .58, -.15, .62)), tuple(hd + (s * .86, -.60, .95)), tuple(hd + (s * .95, -1.10, .62))], [.30, .34, .08]); f.add(np.maximum(ear, np.abs(f.y - (hd[1] - .15 + .9 * (hd[2] + .62 - f.z) - .28)) - .16), .10); f.cut(E(tuple(hd + (s * .50, -.80, .26)), (.13, .14, .11)), .05); f.add(f.path([tuple(hd + (s * .34, -.98, .34)), tuple(hd + (s * .52, -.93, .43)), tuple(hd + (s * .66, -.74, .36))], [.06, .085, .06]), .05)
            for y, o in ((-1.75, 0), (2.0, math.pi)): w = math.sin(an + o + (s > 0) * math.pi); l = max(0, math.cos(an + o + (s > 0) * math.pi)); ft = (s * .72, y - .55 * w, .28 + .40 * l); f.add(f.path([(s * .78, y, 2.2), (s * .74, y - .2 * w + .1, 1.1 + .2 * l), ft], [.62, .33, .25]), .25); f.add(E((ft[0], ft[1] - .10, ft[2] - .08), (.25, .33, .24)), .06, (.06, .035, .025))
        f.cut(f.path([tuple(hd + (-.60, -.95, -.52)), tuple(hd + (0, -1.72, -.84)), tuple(hd + (.60, -.95, -.52))], [.035 + .10 * open_] * 3), .05, (.16, .04, .035))
        if spots: q = noise3(np.stack([f.x + 0 * f.y + 0 * f.z, f.y + 0 * f.x + 0 * f.z, f.z + 0 * f.x + 0 * f.y], -1).reshape(-1, 3), .55, spots).reshape(f.d.shape); f.tint(.30 - q, (.055, .036, .026), .12, .95)
        f.d = (f.d + .02 * np.sin(f.y * 5 + 2 * np.sin(f.z * 2)) * np.sin(f.z * 4)).astype(np.float32); return f
    def go():
        v, q, c = bd().mesh(); m = lambda s: (s[:, 2] > .9) & ~((s[:, 1] < hd[1] - .7) & (s[:, 2] < hd[2] + .5)); a = pelt(v, q, m, int(26000 * hair_), .26, .0062, 1, (0, .55, -.35)); r = pelt(v, q, lambda s: (np.abs(s[:, 0]) < .30) & (s[:, 1] > hd[1] - .2) & (s[:, 1] < 2.6) & (s[:, 2] > 3.7), int(2600 * max(hair_, .3)), .44, .011, 2, (0, .9, .5)); return (v, q, c), a, r
    (v, f, c), a, b = geo((key, i, spots, up, open_, col, hair_), go); g = empty(par, (0, 0, 0), (nod, 0, 0)); obj('pig', v, f, mat('pigm', pigm), c, parent=g); hm = mat('fur_p', lambda: fur_mat((.52, .34, .22))); obj('fur', a[0], a[1], hm, parent=g); obj('fur', b[0], b[1], mat('fur_r', lambda: fur_mat((.16, .085, .045))), parent=g)
    for s in (-1, 1): bv, bf = ico(.115, 3); o = obj('peye', bv, bf, mat('peye', lambda: (lambda m: (m.b.inputs['Coat Weight'].__setattr__('default_value', 1), m.m)[1])(Mat('peye', (.020, .010, .006), rough=.08))), parent=g); o.location = tuple(hd + (s * .52, -.78, .27))
    q = np.linspace(0, 1, 40); v, f = tubes(np.stack([.20 * np.sin(q * 11 + t * 4) * q ** .4, 3.25 + .75 * q, 3.55 + .20 * np.cos(q * 11 + t * 4) * q ** .4], 1)[None], (.10 * (1 - .75 * q))[None], 8); obj('ptail', v, f, mat('pigt', lambda: Mat('pigt', (.50, .28, .21), rough=.6, sss=.2).m), parent=g); return g
def pigm(): m = Mat('pigm', rough=.62, attr=True, sss=.18); m.mul(m.ramp(m.noise(1.1, 5, .7), [(.32, (.62, .52, .46)), (.64, (1.15, 1.08, 1.05))])); m.bump(m.noise(5, 4, .6), .4, .04); m.bump(m.noise(38, 3), .4, .012); return m.m
def pick(par, L=5.6): beam(par, (0, 0, -L * .55), (0, 0, L * .45), .20, m=wm('ph', (.24, .145, .075), .7, (6, 6, .7)), n=8); q = np.linspace(-1, 1, 24); v, f = tubes(np.stack([q * 1.75, 0 * q, L * .42 - .42 * q ** 2], 1)[None], (.20 * (1 - .82 * np.abs(q) ** 1.6) + .02)[None], 8); obj('pick', v, f, mat('iron', iron_mat), parent=par)
def crossbow(par):   # muzzle towards -y
    beam(par, (0, -3.6, 0), (0, 2.8, 0), .30, .42, wm('cb', (.22, .12, .05), .5, (6, .7, 6)), n=10); q = np.linspace(-1, 1, 36); v, f = tubes(np.stack([q * 2.7, -3.1 + 1.0 * q ** 2 - .25 * np.abs(q) ** 6, .10 + 0 * q], 1)[None], (.21 * (1 - .55 * np.abs(q)))[None], 8); obj('bow', v * (1, 1, 1), f, wm('cbow', (.11, .055, .028), .45, (.7, 6, 6)), parent=par); rope(par, [(-2.68, -2.3, .12), (0, -1.9, .24), (2.68, -2.3, .12)], .035); q = np.linspace(0, 2 * np.pi, 26); v, f = tubes(np.stack([.42 * np.cos(q), -4.05 + .48 * np.sin(q), 0 * q], 1)[None], np.full((1, 26), .06), 7); obj('stirrup', v, f, mat('iron', iron_mat), parent=par); beam(par, (0, 1.2, -.25), (0, 2.6, -.62), .10, m=mat('iron', iron_mat), n=5)
def sword(par, L=6.2):   # grip at the origin, blade up
    v, f = block((.52, .10, L), 3, 16, .04, .003); q = np.clip((v[:, 2] + L / 2) / L, 0, 1); v[:, 0] *= 1 - .45 * q - .5 * np.clip(q - .93, 0, 1) / .07; v[:, 1] *= 1 - .7 * np.clip(np.abs(v[:, 0]) / .26, 0, 1); obj('blade', v + (0, 0, L / 2 + .6), f, mat('steel_', lambda: (lambda m: (m.bump(m.noise(20, 3), .15, .004), m.m)[1])(Mat('steel_', (.52, .53, .56), rough=.20, metal=1))), parent=par); beam(par, (-.95, 0, .58), (.95, 0, .58), .20, m=mat('iron', iron_mat), n=6); beam(par, (0, 0, -.75), (0, 0, .5), .22, m=flatm('grip', (.085, .042, .02), .7), n=6); b, bf = ico(.30, 3); obj('pommel', b * (1, .55, 1) + (0, 0, -.95), bf, mat('iron', iron_mat), parent=par)
def loaf(par, s=1, bite=0): v, f = ico(1, 5); v = v * (1.5, 1.05, .72); v[:, 2] = np.maximum(v[:, 2], -.45); v = v * (1 + .05 * noise3(v, 1.6, 2) + .02 * noise3(v, 6, 3))[:, None] * s; c = np.array((.30, .155, .060)) * (1 + .35 * noise3(v, 1.3, 5))[:, None]; sl = np.abs((v[:, 0] / s * 1.6 + .4 * v[:, 1] / s) % 1 - .5) < .09; c[sl & (v[:, 2] > .3 * s)] = (.55, .38, .20); obj('loaf', v, f, attrm('loafm', .85, (7, .5, .04), (40, .5, .01), var=.7), np.clip(c, 0, 1), parent=par)
def crust(par, seed=0, s=.5): v, f = ico(1, 4); v = v * (1.2, .9, .55) * s * (1 + .30 * noise3(v, 1.9, seed))[:, None]; c = np.where((v[:, 2] > .1 * s)[:, None], np.array((.30, .155, .06)), np.array((.52, .40, .24))); obj('crust', v, f, attrm('loafm', .85, (7, .5, .04), (40, .5, .01), var=.7), c, parent=par)
def bowl(par, r=1.3, fill=None, rip=None, t=0):
    v, f = lathe([(.001, 0), (.45 * r, 0), (.55 * r, .08), (.92 * r, .42 * r), (r, .62 * r), (.96 * r, .64 * r), (.86 * r, .45 * r), (.45 * r, .14), (.001, .11)], 56); obj('bowl', v, f, wm('bwl', (.23, .135, .070), .55, (3, 3, 3)), parent=par)
    if fill:
        a = np.linspace(0, 2 * np.pi, 90); K = np.linspace(0, 1, 70); A, B = np.meshgrid(a, K, indexing='ij'); w = 0 if rip is None else rip * .035 * np.sin(B * 26 - t * 16) * (1 - .4 * B); v, f = grid(B * .90 * r * np.cos(A), B * .90 * r * np.sin(A), .47 * r + w + 0 * B); m = mat('bw' + str(fill), lambda: (lambda m: (m.b.inputs['Coat Weight'].__setattr__('default_value', 1), m.m)[1])(Mat('bw', fill, rough=.04))); obj('bwater', v, f, m, parent=par)
def tortch(par, t, e=700, s=1):
    beam(par, (0, 0, -2.6), (0, 0, 0), .24, n=6); g = empty(par, (0, 0, .1)); g.scale = (s * .5,) * 3; blaze(g, t, 1, e)
def hall_(r, y=8, seed=2, w=30, h=18, arch=0): wall(empty(r, (0, y, 0)), w, h, seed, 12, (.40, .345, .265), mortar=(.17, .145, .11)); v, f = block((w, 26, .6), 3, 30, .05, .05); e, i, i2 = courses(v[:, 0], v[:, 1] * 1.0, 1.9, 2.6, 4, .10); obj('flags', v + (0, y - 13, -.32), f, ragm(), stonecol(e, i, i2, v, (.30, .26, .20), 4), parent=r)
def flagfloor(r, y0=-14, y1=9, w=30): X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, 260), np.linspace(y0, y1, 220), indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); e, i, i2 = courses(p[:, 0], p[:, 1], 2.3, 3.0, 4, .10); v, f = grid(X, Y, (.08 * e + .05 * i * e + .03 * noise3(p, .8, 2) - .10).reshape(X.shape)); obj('flagst', v, f, ragm(), stonecol(e, i, i2, p, (.27, .235, .185), 4), parent=r)
def hallk(r, y=8, seed=2, w=30, h=24): wall(empty(r, (0, y, 0)), w, h, seed, 16, (.40, .345, .265), mortar=(.17, .145, .11)); flagfloor(r, -16, y, w)
def halldark(r, k=1): world((.05, .055, .075), .6); bpy.context.scene.view_settings.exposure = .85; light('AREA', (-7, -13, 14), (0, 2, 8), 1150 * k, (1, .72, .44), 4).parent = r; light('AREA', (9, -8, 15), (0, 2, 7), 420 * k, (.52, .66, 1), 4).parent = r
# ---------------------------------------------------------------- the mine
def earthm(): m = Mat('earth_', rough=.96, attr=True); m.mul(m.ramp(m.noise(.9, 6, .7), [(.32, (.60, .55, .50)), (.64, (1.25, 1.18, 1.1))])); m.bump(m.noise(3, 6, .7), .7, .09); m.bump(m.noise(20, 4, .7), .5, .02); return m.m
OPN = lambda x, z: np.maximum(np.abs(x - .3) / 9.4, np.abs(z + 8.2) / 6.9)
def section(r, found=1):
    """Cut open: grass on top, chalky clay below with a chamber dug under the foot of the tower"""
    bpy.context.scene.cycles.transparent_max_bounces = 96
    X, Z = np.meshgrid(np.linspace(-26, 26, 800), np.linspace(-26, .4, 430), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1); o = OPN(p[:, 0], p[:, 2]) + .035 * noise3(p, .8, 2) + .02 * noise3(p, 2.4, 3); y = .35 * noise3(p, .35, 1) + .12 * noise3(p, 1.7, 2) + 1.2 * np.clip(1.12 - o, 0, .12) / .12 * .35; d = -p[:, 2] + .8 * noise3(p * (1, 1, 0), .3, 4); c = np.where((d < .9)[:, None], np.array((.120, .080, .044)), np.where((d < 5 + 1.2 * noise3(p, .2, 6))[:, None], np.array((.22, .135, .070)), np.array((.33, .25, .165)))); fl = (noise3(p, 1.35, 9) > .70) & (o > 1.3); c[fl] = np.array((.42, .39, .33)); c = c * (1 + .25 * noise3(p, .6, 5))[:, None]
    v, f = grid(X, y.reshape(X.shape), Z); f = f[~((o < 1) | (bool(found) & (np.abs(p[:, 0]) < 12.7) & (p[:, 2] > -1.55)))[f].all(1)]; obj('earth', v, f, mat('earth_', earthm), np.clip(c, 0, 1), parent=r)
    X, Z = np.meshgrid(np.linspace(-11, 11, 200), np.linspace(-16.5, .5, 160), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel() + 5, Z.ravel()], 1); v, f = grid(X, (9 + .7 * noise3(p, .35, 3) + .30 * noise3(p, 1.2, 4)).reshape(X.shape), Z); obj('mback', v, f, mat('earth_', earthm), np.array((.21, .135, .075)) * (1 + .3 * noise3(p, .7, 5))[:, None], parent=r)
    for z0, s, nm in ((-15.0, 1, 'mfloor'), (-1.55, -1, 'mroof')): X, Y = np.meshgrid(np.linspace(-11, 11, 150), np.linspace(-.3, 10, 80), indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); v, f = grid(X, Y, (z0 + .22 * noise3(p, .6, 2) + .08 * noise3(p, 2.1, 3)).reshape(X.shape)); obj(nm, v, f, mat('earth_', earthm), np.array((.19, .125, .070)) * (1 + .3 * noise3(p, .7, 5))[:, None], parent=r)
    for s in (-1, 1): Y, Z = np.meshgrid(np.linspace(-.2, 10, 70), np.linspace(-16, 0, 110), indexing='ij'); p = np.stack([0 * Y.ravel(), Y.ravel(), Z.ravel()], 1); v, f = grid((.3 + s * (9.7 + .3 * noise3(p, .6, s + 3) + .12 * noise3(p, 2, 4))).reshape(Y.shape), Y, Z); obj('mside', v, f, mat('earth_', earthm), np.array((.20, .13, .072)) * (1 + .3 * noise3(p, .7, 5))[:, None], parent=r)
    for z0, z1, y_, nm in ((-17.5, -14.95, .9, 'skirt'), (-1.75, .1, 1.6, 'lintel')): X, Z = np.meshgrid(np.linspace(-11, 11, 120), np.linspace(z0, z1, 14), indexing='ij'); v, f = grid(X, 0 * X + y_, Z); obj(nm, v, f, mat('earth_', earthm), np.tile((.17, .112, .062), (len(v), 1)), parent=r)
    R = np.random.RandomState(4); q = np.linspace(0, 1, 6)[None, :, None]; n = 2600; b = np.stack([R.uniform(-22, 22, n), R.uniform(-.3, 1.4, n), .25 + 0 * R.rand(n)], 1); dr = np.concatenate([R.normal(0, .3, (n, 1, 2)), np.ones((n, 1, 1))], 2); v, f = tubes(b[:, None] + dr * R.uniform(.3, .9, n)[:, None, None] * q, .030 * (1 - .9 * q[..., 0]).repeat(n, 0), 3); obj('blades', v, f, flatm('blade', (.13, .17, .045), .8), parent=r)
PROPS = ((-7.6, 1.6), (-3.4, 1.2), (3.6, 1.4), (7.9, 1.6), (-5.8, 6.2), (.9, 6.6), (6.2, 6.0))
def props(r, burn=0, lean=(0,) * 7, drop=0):
    W = wm('prop', (.25, .155, .080), .8, (5, 5, .6)) if not burn else mat('char', lambda: charm_(burn))
    for i, (x, y) in enumerate(PROPS): beam(r, (x, y, -15.0), (x + lean[i] + .5 * math.sin(i * 2.3), y, -2.7 - drop), 1.0 + .16 * math.sin(i * 1.7), 1.0, W, i)
    for y in (1.5, 6.1): beam(r, (-9.6, y, -2.2 - drop), (9.9, y, -2.2 - drop), 1.1, 1.0, W, 9 + int(y))
def charm_(k): m = Mat('char', (.055, .035, .024), rough=.95); m.mul(m.ramp(m.noise(1.6, 6, .7, stretch=(3, 3, .8)), [(.30, (.25, .22, .20)), (.7, (1.6, 1.3, 1.1))])); m.bump(m.noise(3.2, 5, .7), .9, .08); g = m.ramp(m.noise(2.4, 5, .75, stretch=(2, 2, 1)), [(.58, (0, 0, 0)), (.68, (.8, .10, .01)), (.82, (1, .38, .06))]); m.l.new(g, m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 1.1 * k; return m.m
def basewall(par, w=26, h=30, seed=1, x0=-13, split=None):
    """The foot of the tower standing on the chamber"""
    X, Z = np.meshgrid(np.linspace(x0, x0 + w, int(w / .11)), np.linspace(-1.7, h, int((h + 1.7) / .11)), indexing='ij'); u, z = X.ravel(), Z.ravel(); e, i, i2 = courses(u, z, .95, 1.9, seed, .08); p = np.stack([u, 0 * u, z], 1); out = .9 * np.clip(1 - z / 6, 0, 1); v, f = grid(X, (.9 - out - .18 * e - .07 * i * e).reshape(X.shape), Z); return obj('bwall', v, f, ragm(), stonecol(e, i, i2, p, RAG, seed), parent=par)
