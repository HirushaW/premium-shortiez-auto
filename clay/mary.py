"""Kit for the Mary Anning film (Lyme Regis, 1811 to 1823): Blue Lias cliff, beach and sea, bonnets and shawls, sea reptiles as bones and alive, ammonites, rooms. Everything is painted over with oil.py afterwards."""
from london import *; from tiny import *
from viking import many, timber, labm
from rome import fish, world, column, facade
def grid(X, Y, Z): i = np.arange(X.size).reshape(X.shape); return np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def attrm(name, rough=.9, b=(6, .5, .06), b2=(40, .3, .01), coat=0, sss=0, var=.8):
    def go():
        m = Mat(name, rough=rough, attr=True, sss=sss); m.b.inputs['Coat Weight'].default_value = coat; m.mul(m.ramp(m.noise(b[0] * .3, 5, .7), [(.32, (var, var * .97, var * .94)), (.66, (1.15, 1.12, 1.1))])); m.bump(m.noise(b[0], 5, .7), b[1], b[2]); m.bump(m.noise(b2[0], 3, .7), b2[1], b2[2]); return m.m
    return mat(name, go)
def ob(name, vf, c, m, par, **k): v, f = vf; c = np.asarray(c, float); return obj(name, v, f, m, np.tile(c, (len(v), 1)) if c.ndim == 1 else c, parent=par, **k)
# ---------------------------------------------------------------- the coast
LIME, SHALE, TOP = np.array((.42, .40, .34)), np.array((.075, .085, .105)), np.array((.17, .24, .06))
def lias(par, w, h, seed=0, n=(300, 260), amp=1, lean=.10, turf=1, cut=None):
    """Blue Lias: ledges of pale limestone between soft dark shale. Faces -y, foot at z = 0"""
    def go():
        X, Z = np.meshgrid(np.linspace(-w / 2, w / 2, n[0]), np.linspace(0, h, n[1]), indexing='ij'); p = np.stack([X.ravel(), 0 * X.ravel(), Z.ravel()], 1); q = p + (seed * 7.1, 0, 0); b = Z.ravel() * .62 + .22 * noise3(q * (.4, 1, 1), .5, seed) + .015 * X.ravel(); k = np.floor(b); u = b - k; R = np.random.RandomState(seed + 3); th = R.uniform(.22, .52, 300)[k.astype(int) % 300] + .10 * noise3(q, .35, 21); s = np.clip(np.minimum(u, th - u) / .06, -1, 1) * .5 + .5; xb = X.ravel() * .33 + R.uniform(0, 1, 300)[k.astype(int) % 300] * 5 + .25 * noise3(q, .7, 2); kb = np.floor(xb); ub = xb - kb; ob_ = np.sin(kb * 12.9 + k * 78.2); s = s * np.clip(1.5 + 1.6 * ob_ + 1.1 * noise3(q, .5, 31), .12, 1)
        crack = np.exp(-(np.minimum(ub, 1 - ub) / .035) ** 2); y = -s * (.55 + .30 * ob_) + s * crack * .35 - .9 * noise3(q, .14, 5) - .55 * noise3(q, .45, 1) - .26 * noise3(q, 1.3, 13) - .12 * noise3(q, 3.1, 4) + (1 - s) * .10 * np.sin(b * 60) + lean * Z.ravel()
        if cut: d = np.hypot((X.ravel() - cut[0]) / cut[2], (Z.ravel() - cut[1]) / cut[3]); g = np.clip((1.12 - d) / .16, 0, 1); g = g * g * (3 - 2 * g); y = y * (1 - g) + (cut[4] + .10 * noise3(q, 1.1, 8) + .04 * noise3(q, 4, 9)) * g; s = s * (1 - g) + .10 * g
        c = SHALE + (LIME - SHALE) * s[:, None]; c = c * (1 + .22 * noise3(q, .5, 6) + .16 * ob_ * s)[:, None]; rust = np.clip(noise3(q * (1, 1, .35), .6, 11) - .25, 0, 1)[:, None] * .5; c = c * (1 - rust) + np.array((.30, .19, .09)) * rust
        if turf: t = np.clip((Z.ravel() - h + 1.0 + .5 * noise3(q, .6, 7)) / .35, 0, 1)[:, None]; c = c * (1 - t) + TOP * t; y = y - t[:, 0] * .5
        p[:, 1] = y * amp; i = np.arange(X.size).reshape(X.shape); return p, np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), np.clip(c, 0, 1)
    v, f, c = geo(('lias', w, h, seed, n, cut), go); return obj('lias', v, f, attrm('lias', .92, (3, .5, .08), (26, .4, .015)), c, parent=par)
def beach(par, w=70, y0=-20, y1=60, sea_x=None, seed=1, n=2200, H=None):
    """Wet sand and grey shingle; H(x, y) is the ground"""
    H = H or (lambda x, y: 0 * x); X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, 220), np.linspace(y0, y1, 240), indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); z = H(X, Y).ravel() + .16 * noise3(p, .25, seed) + .05 * noise3(p, 1.1, 2); v, f = grid(X, Y, z.reshape(X.shape)); g = np.clip(.5 + 1.1 * noise3(p, .16, 4), 0, 1)[:, None]; ob('sand', (v, f), np.array((.27, .21, .135)) * (1 - g) + np.array((.16, .15, .14)) * g, attrm('sand', .75, (2, .4, .08), (30, .5, .02)), par)
    R = np.random.RandomState(seed); VV, FF, CC = [], [], []; b, bf = ico(1, 3); T = [b * R.uniform(.7, 1.2, 3) * (1, 1, .55) * (1 + .16 * noise3(b, 1.3, k))[:, None] for k in range(9)]
    for i in range(n): x, y = R.uniform(-w * .42, w * .42), y0 + (y1 - y0) * R.rand() ** 1.6; r = R.choice([.10, .16, .26, .42], p=[.42, .33, .18, .07]) * R.uniform(.7, 1.2); a = R.rand() * 6.3; q = T[i % 9]; q = np.stack([q[:, 0] * math.cos(a) - q[:, 1] * math.sin(a), q[:, 0] * math.sin(a) + q[:, 1] * math.cos(a), q[:, 2]], 1) * r; VV.append(q + (x, y, float(H(np.array(x), np.array(y))) + .16 * float(noise3(np.array([[x, y, 0.]]), .25, seed)[0]) + r * .22)); FF.append(bf + i * len(b)); CC.append(np.tile(np.array([(.26, .27, .28), (.12, .13, .155), (.36, .32, .25), (.24, .17, .12)][R.randint(4)]) * R.uniform(.7, 1.3), (len(b), 1)))
    ob('shingle', (np.concatenate(VV), np.concatenate(FF)), np.concatenate(CC), attrm('shingle', .5, (4, .3, .04), (30, .3, .01), .2), par)
def ocean(par, x0, x1, y0, y1, t=0, amp=.35, z=0, storm=0, n=(200, 260), shore=None, c=None):
    """Rolling sea with foam on the crests. shore(x, y) > 0 towards deep water; waves break near 0"""
    X, Y = np.meshgrid(np.linspace(x0, x1, n[0]), y0 + (y1 - y0) * np.linspace(0, 1, n[1]) ** 1.5, indexing='ij'); x, y = X.ravel(), Y.ravel(); p = np.stack([x, y, 0 * x], 1); d = shore(x, y) if shore else 0 * x + 99
    w = 0
    for i, (l, a, an, sp) in enumerate(((11, 1, .2, 1.0), (7, .55, -.35, 1.3), (4.2, .32, .7, 1.6), (2.3, .15, -.9, 2.2))): ph = (d if shore else x * math.sin(an) + y * math.cos(an)) * 6.283 / l + (x * an * .35 if shore else 0) + t * sp * 1.6 + 1.1 * noise3(p, .06 + .02 * i, i); w = w + a * (1 - 2 * np.abs(np.sin(ph / 2)) ** .8)
    k = np.clip(d / 9, .0, 1) if shore else 1; h = amp * w * (.35 * min(1, .42 / amp) + (1 - .35 * min(1, .42 / amp)) * k) - (np.clip(-d - 1.5, 0, 4) if shore else 0); fo = np.clip((w - (.95 - .55 * storm)) / .5, 0, 1) * np.clip(.65 + noise3(p, .8, 9), 0, 1)
    if shore: lace = np.exp(-((d - 1.1 - .8 * np.sin(t * .9) - .5 * noise3(p, .3, 3)) / .55) ** 2); fo = np.maximum(fo, lace * np.clip(.75 + .6 * noise3(p, 1.3, 5), 0, 1))
    if shore: h = np.maximum(h, np.where(d > -1.5, -.12 - .07 * np.clip(d, 0, 30), -9))
    c0, c1 = c or ((.030, .085, .095), (.10, .23, .22)); u = np.clip(.45 + .35 * w, 0, 1)[:, None]; col = np.array(c0) * (1 - u) + np.array(c1) * u; col = col * (1 - fo[:, None]) + np.array((.78, .82, .80)) * fo[:, None]; v, f = grid(X, Y, (z + h).reshape(X.shape)); return ob('ocean', (v, f), col, attrm('ocean', .22, (1.6, .35, .07), (9, .25, .02), .5, var=.95), par)
def heaven(par, c0=(.80, .72, .55), c1=(.25, .42, .62), cloud=(.92, .88, .80), z0=0, z1=60, y=150, cover=.5, e=.8, t=0, seed=0, sc=.030):
    m = Mat('heaven', (0, 0, 0), rough=1); x = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(m.tc.outputs['Object'], x.inputs[0]); g = m.n.new('ShaderNodeMapRange'); m.l.new(x.outputs[2], g.inputs[0]); g.inputs[1].default_value = z0; g.inputs[2].default_value = z1; a = m.ramp(g.outputs[0], [(0, c0), (1, c1)]); mp = m.n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 1, 1.5); mp.inputs['Location'].default_value = (t * .6 + seed * 31, 0, 0); m.l.new(m.tc.outputs['Object'], mp.inputs[0]); n_ = m.n.new('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value = sc; n_.inputs['Detail'].default_value = 6; n_.inputs['Roughness'].default_value = .58; n_.inputs['Distortion'].default_value = .7; m.l.new(mp.outputs[0], n_.inputs['Vector']); k = m.ramp(n_.outputs['Fac'], [(.62 - .3 * cover, (0, 0, 0)), (.80 - .3 * cover, (1, 1, 1))]); q = m.n.new('ShaderNodeMix'); q.data_type = 'RGBA'; m.l.new(k, q.inputs[0]); m.l.new(a, q.inputs[6]); q.inputs[7].default_value = (*cloud, 1); m.l.new(q.outputs[2], m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = e; m.b.inputs['Specular IOR Level'].default_value = 0; o = obj('heaven', np.array([(-200, y, -60), (200, y, -60), (200, y, 160), (-200, y, 160)], float), np.array([[0, 1, 2, 3]]), m.m, parent=par); o.visible_diffuse = o.visible_glossy = o.visible_shadow = False; return o
def day(r, sun=3.6, at=(-9, -12, 14), warm=(1, .84, .62), sky=(.42, .55, .72), k=.55, ex=.9): w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (*sky, 1); w[1].default_value = k; s = bpy.context.scene.view_settings; s.exposure = ex; s.look = 'AgX - Punchy'; light('SUN', at, (0, 0, 0), sun, warm, .05).parent = r
# ---------------------------------------------------------------- clothes of 1811
STRAW, RIB = (.50, .36, .14), (.42, .035, .030)
def bonnet(g, c=STRAW, rib=RIB, s=1.0, big=1.0):
    """A straw bonnet: a brim that frames the face, a round crown behind, a ribbon tied under the chin"""
    A = np.radians(np.linspace(-122, 122, 80)); K = np.linspace(0, 1, 34); y = np.interp(K, [0, .30, .42, .62, .80, .93, 1], [-1.42 * big, -.62, -.42, .40, 1.05, 1.42, 1.50]); rd = np.interp(K, [0, .12, .30, .42, .62, .80, .93, 1], [1.62 * big, 1.52 * big, 1.36, 1.32, 1.36, 1.20, .74, .02]); X = np.outer(np.sin(A), rd) * .98; Z = np.outer(np.cos(A), rd) * 1.06 + .16; Y = np.tile(y, (80, 1)) + .30 * np.abs(np.sin(A / 2))[:, None] ** 2 * (1 - K) ** 2 * big; Z = np.where(Z < -.55, -.55 + (Z + .55) * .75, Z); v, f = grid(X, Y, Z); n = P_normals(v, f); u = v + n * .05; F2 = np.concatenate([f, f[:, ::-1] + len(v)]); e = empty(g, (0, .02, .0)); e.scale = (s,) * 3
    def sm(): m = Mat('straw', c, rough=.8); m.bump(m.noise(26, 3, .6, stretch=(1, .22, 1)), .6, .03); m.mul(m.ramp(m.noise(9, 4, .7, stretch=(.6, 2.5, .6)), [(.35, (.72, .66, .55)), (.65, (1.15, 1.12, 1.05))])); return m.m
    obj('bonnet', np.concatenate([u, v]), F2, mat('straw%s' % (c,), sm), parent=e); i = np.arange(80 * 34).reshape(80, 34); ri = tubes(u[i[:, 0]][None], np.full((1, 80), .055), 8); obj('rim', *ri, mat('straw%s' % (c,), sm), parent=e); R_ = mat('ribb%s' % (rib,), lambda: cloth_mat('ribb', rib, 60, .3)); w = u + n * .02; a, b = i[:, 14], i[:, 19]; q = np.stack([w[a], w[b]], 1).reshape(-1, 3); k = np.arange(79) * 2; obj('rband', q, np.stack([k, k + 2, k + 3, k + 1], 1), R_, parent=e)
    for sd in (-1, 1): P_ = np.array([(sd * 1.02, -.30, -.42), (sd * .88, -.52, -.80), (sd * .52, -.72, -1.12), (sd * .10, -.86, -1.28)]); v, f = tubes(P_[None], np.array([[.10, .085, .08, .07]]), 8); obj('tie', v * (1, 1, 1), f, R_, parent=e); lo = np.array([(sd * .05, -.90, -1.28), (sd * .34, -1.04, -1.12), (sd * .50, -1.02, -1.30), (sd * .30, -1.0, -1.42), (sd * .05, -.92, -1.30)]); v, f = tubes(lo[None], np.array([[.05, .10, .11, .10, .05]]), 8); obj('bow', v, f, R_, parent=e); lo = np.array([(sd * .05, -.92, -1.30), (sd * .16, -1.0, -1.62), (sd * .26, -.98, -2.02)]); v, f = tubes(lo[None], np.array([[.05, .09, .10]]), 8); obj('end', v, f, R_, parent=e)
    return e
def shawl(par, col=(.13, .16, .065), low=1.0, seed=1, open_=0):
    """A thick woollen shawl round the shoulders, crossed on the chest"""
    def go():
        a = np.linspace(-np.pi * (1 - open_ * .3), np.pi * (1 - open_ * .3), 150); k = np.linspace(0, 1, 34); A, K = np.meshgrid(a, k, indexing='ij'); fr = np.abs(A) / np.pi; ln = (1.75 + .75 * np.cos(A) ** 2 * (1 - fr) + .55 * np.exp(-((fr - 1) / .22) ** 2)) * low; z = -1.42 - ln * K ** 1.15; rx = .62 + 1.30 * np.clip(K * 2.1, 0, 1) ** .62 + .10 * K; ry = .60 + .62 * np.clip(K * 2.1, 0, 1) ** .7 + .12 * K; fo = (.055 * np.sin(A * 15 + seed) + .04 * np.sin(A * 23 + 3)) * K; X = np.sin(A) * (rx + fo); Y = .14 + np.cos(A) * (ry + fo) - .10 * np.exp(-((fr - 1) / .2) ** 2) * K; return grid(X, Y, z)
    v, f = geo(('shawl', low, seed), go); n = P_normals(v, f); v2 = np.concatenate([v + n * .05, v - n * .02]); return obj('shawl', v2, np.concatenate([f, f + len(v)]), mat('shawl%s' % (col,), lambda: cloth_mat('shawl', col, 30, .7)), parent=par)
MARY = dict(who=dict(nose=.62, nosew=.80, jaw=.82, chin=.74, age=0, brow=.5), hair=(.95, .10, .030, 1700), hcol=(.115, .045, .016), skin=(.68, .43, .31), iris=(.11, .075, .035), seed=3)
JOE = dict(who=dict(nose=.78, nosew=.95, jaw=.92, chin=.84, age=0, brow=.75), hair=(.55, .16, .032, 1300), hcol=(.10, .045, .018), skin=(.62, .38, .27), iris=(.07, .11, .13), seed=5)
def lady(par, mood, arms, hands, dress=(.17, .075, .065), shawl_=(.13, .16, .065), bon=1, kid=0, legs=None, hem=-10.1, headkw={}, low=1.0, bonkw={}, apron=None, fat=-.12, **who):
    """A woman or girl in a long wool dress, a shawl and a bonnet. kid=1: a child's bigger head"""
    w = {**MARY, **who}; fat = -.42 if kid else fat; g = londoner(par, mood, arms, [(None if k is None else dict(k, dirt=.05, lines=0), q) for k, q in hands], legs, cloth=dress, hose=dress, band=0, cuffs=0, buttons=0, belt=dress, fat=fat, headkw=dict(dict(dirt=.02), **headkw), body=dict(skirt=0, sleeve=.92), **w)
    if not legs or hem > -9: gown(par, dress, hem, 2)
    else: gown(par, dress, hem, 2)
    soften(g, kid or .75)
    if apron:
        a = np.linspace(-.85, .85, 40); z = np.linspace(-4.2, hem + 1.6, 30); A, Z = np.meshgrid(a, z, indexing='ij'); q = (Z + 4.35) / (hem + 4.35); r = 1.14 + 1.45 * np.clip(q, 0, 1) ** .75 + .05 * np.sin(A * 14); v, f = grid(r * np.sin(A * (1 - .25 * q)), .12 - r * .92 * np.cos(A * (1 - .25 * q)), Z); obj('apron', v, f, mat('apron', lambda: cloth_mat('apron', apron, 50, .5)), parent=par)
    v, f = lathe([(.55, -3.92), (1.02, -3.95), (1.20, -4.02), (1.26, -4.20), (1.26, -4.40), (1.20, -4.50), (1.0, -4.52)], 60); v = np.array(v, float); v[:, 1] = v[:, 1] * .86 + .12; obj('sash', v, f, mat('sash%s' % (dress,), lambda: cloth_mat('sash', tuple(np.array(dress) * .62), 40, .5)), parent=par)
    if shawl_: shawl(par, shawl_, low)
    if bon: bonnet(g, **bonkw)
    if kid: g.scale = (1.17,) * 3
    return g
def lad(par, mood, arms, hands, legs, coat=(.13, .10, .065), hose=(.10, .085, .07), cap=(.09, .07, .05), kid=0, headkw={}, **who):
    w = {**JOE, **who}; g = londoner(par, mood, arms, [(None if k is None else dict(k, dirt=.1, lines=0), q) for k, q in hands], legs, cloth=coat, hose=hose, band=0, cuffs=0, buttons=0, belt=(.05, .03, .015), headkw=dict(dict(dirt=.05), **headkw), body=dict(sleeve=.88), **w); v, f = lathe([(.98, 0), (1.10, .05), (1.24, .20), (1.16, .42), (.80, .60), (.3, .68), (.001, .69)], 60); v = np.array(v, float)
    if cap: v = v * (1, 1.12, 1) + (.05 * noise3(v, 1.6, 4))[:, None]; C = mat('capm%s' % (cap,), lambda: cloth_mat('capm', cap, 40)); e = empty(g, (0, .12, .52), (-6, 0, 0)); obj('capt', v, f, C, parent=e); a = np.linspace(-1.05, 1.05, 30); b = np.linspace(0, 1, 8); A, B = np.meshgrid(a, b, indexing='ij'); rr = 1.0 + .55 * B * np.cos(A * 1.35).clip(0); v, f = grid(np.sin(A) * rr, -np.cos(A) * rr * 1.12, .06 - .16 * B); obj('peak', v, f, C, parent=e)
    if kid: g.scale = (1.13,) * 3; soften(g, .75)
    return g
def tophat(g, c=(.022, .020, .022), h=1.75): e = empty(g, (0, .10, .52), (-5, 0, 0)); v, f = lathe([(.95, 0), (1.46, .02), (1.52, .07), (1.44, .11), (1.02, .10), (.98, .3), (.96, h * .7), (1.04, h), (.9, h + .03), (.001, h + .03)], 72); v = np.array(v, float); a = np.arctan2(v[:, 1], v[:, 0]); rr = np.hypot(v[:, 0], v[:, 1]); v[:, 2] += np.clip((rr - 1.05) / .4, 0, 1) * (.14 * np.cos(2 * a)); v[:, 1] *= 1.1; obj('tophat', v, f, mat('silk%s' % (c,), lambda: Mat('silk', c, rough=.35).m), parent=e); return e
def tailcoat(g_par, col, vest=(.45, .34, .16), cravat=(.70, .66, .58)):
    """A gentleman's front: waistcoat, turned collar and a white cravat"""
    f = P.Field([-1.1, -1.3, -2.6], [1.1, .9, -1.0], .035); f.add(f.path([(-.55, -.05, -1.62), (0, -.42, -1.72), (.55, -.05, -1.62), (.35, .45, -1.60), (-.35, .45, -1.60), (-.55, -.05, -1.62)], [.20] * 6), .1, cravat); f.add(f.path([(0, -.52, -1.80), (0, -.78, -2.15), (0, -.86, -2.42)], [.16, .22, .20]), .08, cravat); v, q, c = f.mesh(); obj('cravat', v, q, attrm('linen', .85), c, parent=g_par)
def hammer(par, L=3.0): beam(par, (0, 0, -L * .35), (0, 0, L * .65), .13, m=mat('ash_', lambda: wood_mat('ash_', (.30, .18, .08), .6, (6, 6, .7))), n=8); v, f = block((.42, 1.35, .42), 3, 10, .04, .02); v[:, 2] *= np.clip(1.0 - .75 * np.clip(-v[:, 1] - .1, 0, 1), .12, 1); obj('hhead', v + (0, 0, L * .65), f, mat('iron', iron_mat), parent=par)
def soften(g, kid=1.):
    """A child's (kid = 1) or a young woman's (kid = .5) face out of the clay head: big eyes, short lower face, small nose, round cheeks, light brows"""
    for o in list(g.children):
        if o.type != 'MESH': continue
        if o.name.startswith('eye'): o.scale = (1 + .20 * kid,) * 3; continue
        n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3).astype(float); x, y, z = v[:, 0].copy(), v[:, 1].copy(), v[:, 2].copy(); d = np.zeros_like(v)
        for s in (-1, 1): e = np.array(P.EYE(s)); q = v - e; r = np.linalg.norm(q, axis=1); d += q * (.20 * kid * (1 - np.clip((r - .23) / .24, 0, 1) ** 2 * (3 - 2 * np.clip((r - .23) / .24, 0, 1))))[:, None]
        v = v + d; front = np.clip((-y - .2) / .3, 0, 1); ns = np.exp(-(x / .19) ** 2) * np.clip((-.80 - y) / .10, 0, 1) * np.exp(-((z + .22) / .24) ** 2); v[:, 1] += ns * np.clip(-.86 - y, 0, 1) * .55 * kid; v[:, 0] *= 1 - .22 * kid * ns
        lo = np.clip(-.22 - z, 0, 9); v[:, 2] += .24 * kid * np.minimum(lo, 1.0) * (o.name.startswith('head') | (np.abs(x) < .7)); ch = np.exp(-((z + .52) / .26) ** 2) * np.exp(-((np.abs(x) - .46) / .22) ** 2) * front; v[:, 0] += np.sign(x) * .085 * kid * ch; v[:, 1] -= .07 * kid * ch; chin = np.exp(-((z + 1.02) / .24) ** 2) * front; v[:, 0] *= 1 - .10 * kid * chin; v[:, 1] += .05 * kid * chin
        o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); o.data.update()
        if o.name.startswith('head'):
            a = o.data.color_attributes[0]; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); li = np.exp(-((z + .64) / .075) ** 2 - (x / .21) ** 2) * np.clip((-y - .82) / .06, 0, 1) * .55; c[:, :3] += (np.array((.60, .17, .14)) - c[:, :3]) * li[:, None]; a.data.foreach_set('color', c.ravel())
# ---------------------------------------------------------------- bones and animals
BONE, BONED = np.array((.50, .36, .19)), np.array((.16, .095, .050))
def bonem(): return attrm('bonem', .55, (7, .35, .03), (34, .3, .008), .15)
def bcol(v, seed=0, k=1): n = np.clip(.5 + .9 * noise3(v, .9, seed) + .3 * noise3(v, 4, seed + 1), 0, 1)[:, None]; return BONED * (1 - n) * k + BONE * n
def ichskull(par, open_=0):
    """Skull of a big ichthyosaur (Temnodontosaurus), seen from its left side: snout towards -x, 8 long. Lies in the xz plane, faces -y"""
    def go():
        f = P.Field([-4.9, -.95, -1.8], [3.3, .6, 1.8], .045); C = tuple(BONE)
        f.add(f.path([(-4.6, 0, -.12), (-3.0, 0, .02), (-1.4, 0, .16), (-.2, 0, .42)], [.10, .24, .36, .55]), .1, C); f.add(f.ell((.95, 0, .42), (1.55, .52, 1.02)), .25, C); f.add(f.ell((2.0, .02, .10), (.95, .50, .98)), .25, C); f.add(f.path([(-4.5, 0, -.42 - open_), (-2.5, 0, -.52 - open_ * .7), (-.3, 0, -.78 - open_ * .3), (1.6, 0, -.80), (2.5, 0, -.45)], [.09, .19, .27, .30, .24]), .05, C)
        f.cut(f.ell((.62, -.45, .42), (.80, .50, .74)), .10, tuple(BONED * .35)); f.cut(f.ell((-.78, -.42, .28), (.30, .22, .11)), .06, tuple(BONED * .4)); f.cut(f.ell((2.02, -.52, .42), (.36, .30, .52)), .10, tuple(BONED * .4)); f.cut(f.path([(-4.6, -.32, -.27), (-2.5, -.42, -.24), (-.2, -.55, -.28), (1.2, -.62, -.42)], [.035, .05, .06, .06]), .04, tuple(BONED * .3))
        for a, b in (((-3.6, .05), (-.9, .45)), ((1.55, 1.0), (2.6, .5)), ((-.1, -.02), (1.6, -.36))): f.cut(f.path([(a[0], -.52, a[1]), ((a[0] + b[0]) / 2, -.6, (a[1] + b[1]) / 2 + .03), (b[0], -.55, b[1])], [.022] * 3), .03, tuple(BONED * .6))
        v, q, c = f.mesh(); n = np.clip(.62 + .8 * noise3(v, 1.4, 3) + .3 * noise3(v, 6, 4), .25, 1.15)[:, None]; return v, q, c * n
    v, q, c = geo(('iskull', open_), go); obj('iskull', v, q, bonem(), c, parent=par); T_ = []
    for i in range(16):   # plates of the ring in the eye
        a = i * 6.283 / 16; f = np.array([(math.cos(a + d) * rr * 1.06, -.30 - .10 * (rr < .5), math.sin(a + d) * rr) for rr, d in ((.36, -.17), (.36, .17), (.64, .18), (.64, -.18))]); v, g = block((.27, .07, .24), i, 6, .02, .01); ca, sa = math.cos(a), math.sin(a); v = np.stack([v[:, 2] * ca * 1.15 - v[:, 0] * sa * .85, v[:, 1], v[:, 2] * sa * 1.05 + v[:, 0] * ca * .85], 1); T_.append((v + (.62 + .50 * ca, -.34, .42 + .46 * sa), g))
    v, g = zip(*T_); k = np.cumsum([0] + [len(x) for x in v[:-1]]); vv = np.concatenate(v); obj('ring', vv, np.concatenate([a + b for a, b in zip(g, k)]), bonem(), bcol(vv, 5) * 1.25, parent=par)
    R = np.random.RandomState(2); T_ = []
    for up in (1, -1):
        for i in range(25): x = -4.45 + i * .160 + R.normal(0, .03); L = (.17 + .10 * math.sin(i / 25 * 3.1)) * R.uniform(.7, 1.1); z = (-.20 if up > 0 else -.34 - open_ * (.95 - i / 60)); T_.append(tubes(np.array([[(x, -.17 - .006 * i, z + up * .05), (x, -.23 - .007 * i, z - up * L * .5), (x + .02, -.22 - .007 * i, z - up * L)]]), np.array([[.056, .036, .004]]), 7))
    v, g = zip(*T_); k = np.cumsum([0] + [len(x) for x in v[:-1]]); vv = np.concatenate(v); obj('teeth', vv, np.concatenate([a + b for a, b in zip(g, k)]), bonem(), np.tile(np.array((.62, .50, .32)), (len(vv), 1)), parent=par)
def spine(pts, n):
    q = np.linspace(0, 1, len(pts)); u = np.linspace(0, 1, 200); P0 = np.stack([np.interp(u, q, np.array(pts, float)[:, i]) for i in range(2)], 1)
    for _ in range(250): P0[1:-1] = (P0[:-2] + 2 * P0[1:-1] + P0[2:]) / 4
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P0, axis=0), axis=1))]; t = np.linspace(0, s[-1], n); C = np.stack([np.interp(t, s, P0[:, i]) for i in range(2)], 1); T = np.gradient(C, axis=0); return C, T / np.linalg.norm(T, axis=1)[:, None]
def bonepile(par, parts, name, seed=0, k=1):
    for m in {np.shape(g)[1] for _, g in parts}:
        v, g = zip(*[q for q in parts if np.shape(q[1])[1] == m]); o = np.cumsum([0] + [len(x) for x in v[:-1]]); vv = np.concatenate(v); obj('%s%d' % (name, m), vv, np.concatenate([np.asarray(a) + b for a, b in zip(g, o)]), bonem(), bcol(vv, seed) * k, parent=par)
def paddle(at, ang, L, W, rows=9, cols=5, seed=0):
    """A flipper as it is found: a short arm bone, then rows of small rounded bones"""
    R = np.random.RandomState(seed); d = np.array((math.cos(ang), math.sin(ang))); n = np.array((-d[1], d[0])); at = np.array(at); out = []; p = lambda a, b: (*(at + d * a + n * b), 0)
    def bone(a, b, w): x0, z0, _ = p(*a); x1, z1, _ = p(*b); q = np.linspace(0, 1, 9); return tubes(np.stack([x0 + (x1 - x0) * q, 0 * q - .06, z0 + (z1 - z0) * q], 1)[None], (w * (.62 + .5 * np.abs(q * 2 - 1) ** 2))[None], 10)
    out.append(bone((0, 0), (L * .24, 0), W * .20)); out.append(bone((L * .27, W * .12), (L * .40, W * .16), W * .13)); out.append(bone((L * .27, -W * .12), (L * .40, -W * .16), W * .13)); b, f = ico(1, 2)
    for i in range(rows):
        a = .45 + .55 * i / rows; w = W * .5 * math.sin(min(1, (1.03 - (a - .42) / .62)) * 1.5) ; r = L * .55 / rows * .46
        for j in range(cols):
            c = (j / (cols - 1) * 2 - 1) * w
            if w < r * (cols - 2) * .8 and j in (0, cols - 1): continue
            x, z, _ = p(a * L + R.normal(0, r * .12), c); out.append((b * (r * 1.05, r * .5, min(r, W / cols * .52)) @ np.array([[d[0], 0, d[1]], [0, 1, 0], [-d[1], 0, d[0]]]) + (x, -.05, z), f))
    return out
def ichthyoskel(par, L=30, upto=1, head=1):
    """The rest of the animal: backbone, ribs, paddles, bent tail. Skull at the origin (snout -x), body towards +x. upto = how much is already dug free"""
    s = L / 30; C, T = spine([(2.4, .2), (7, .9), (13, .9), (19, .1), (24, -.6), (27, -1.6), (28.5, -2.9)], 92); out = []; b, bf = lathe([(.001, -.5), (.8, -.5), (1, -.42), (.86, 0), (1, .42), (.8, .5), (.001, .5)], 18); b = np.array(b, float)
    N = int(92 * upto)
    for i in range(N):
        q = i / 92; r = np.interp(q, [0, .1, .45, .75, 1], [.40, .50, .56, .34, .08]); h = .26 * (1 - .35 * q); t = T[i]; v = np.stack([b[:, 2] * h, b[:, 1] * r * .6, b[:, 0] * r], 1); v = np.stack([v[:, 0] * t[0] - v[:, 2] * t[1], v[:, 1] - .1, v[:, 0] * t[1] + v[:, 2] * t[0]], 1) + (C[i, 0], 0, C[i, 1]); out.append((v, bf)); n = np.array((-t[1], t[0]))
        if q < .72: a = C[i] + n * r * .9; e = a + n * np.interp(q, [0, .2, .72], [.55, .85, .25]) + t * .22; out.append(tubes(np.array([[(a[0], -.08, a[1]), (e[0], -.08, e[1])]]), np.array([[.10, .075]]), 7))
        if .02 < q < .60:
            rl = np.interp(q, [.02, .14, .34, .60], [1.3, 3.0, 2.9, .7]); k = np.linspace(0, 1, 9); sw = .55 + .15 * math.sin(i * 1.7); P_ = C[i][None] - n[None] * (r * .75 + rl * k[:, None]) + t[None] * (sw * rl * .55 * k ** 1.5)[:, None]; out.append(tubes(np.stack([P_[:, 0], -.14 - .30 * np.sin(k * 3.14), P_[:, 1]], 1)[None], (.085 * (1 - .45 * k))[None], 7))
    if upto > .2: out += paddle((4.4, -1.6), math.radians(-62), 4.4, 1.7, 10, 5, 1)
    if upto > .65: out += paddle((16.0, -1.0), math.radians(-60), 2.6, 1.0, 8, 4, 2)
    bonepile(par, out, 'skel', 3); 
    if head: ichskull(par)
def plesioskel(par, grow_=1, k=1):
    """Plesiosaurus dolichodeirus, about 3 m: tiny head, a neck longer than the body, four paddles. Head towards -x and up; body centre at the origin. 20 long"""
    C, T = spine([(-10.6, 5.2), (-9.4, 5.6), (-8.0, 5.0), (-6.6, 3.4), (-5.0, 1.7), (-3.2, .6), (-.5, .35), (2.4, .3), (4.8, -.2), (6.9, -1.1), (8.6, -2.4)], 96); out = []; b, bf = lathe([(.001, -.5), (.75, -.5), (1, -.4), (.8, 0), (1, .4), (.75, .5), (.001, .5)], 16); b = np.array(b, float)
    for i in range(96):
        q = i / 95
        if 1 - q > grow_ + .001 and grow_ < 1: continue
        r = np.interp(q, [0, .30, .48, .66, 1], [.13, .25, .40, .34, .05]); t = T[i]; n = np.array((-t[1], t[0])); v = np.stack([b[:, 2] * .185, b[:, 1] * r * .7, b[:, 0] * r], 1); v = np.stack([v[:, 0] * t[0] - v[:, 2] * t[1], v[:, 1] - .08, v[:, 0] * t[1] + v[:, 2] * t[0]], 1) + (C[i, 0], 0, C[i, 1]); out.append((v, bf)); a = C[i] + n * r * .8; e = a + n * np.interp(q, [0, .4, .6, 1], [.16, .50, .50, .08]); out.append(tubes(np.array([[(a[0], -.06, a[1]), (e[0], -.06, e[1])]]), np.array([[.07, .05]]), 6))
        if .42 < q < .70: rl = np.interp(q, [.42, .5, .6, .70], [1.0, 2.3, 2.2, .8]); w = np.linspace(0, 1, 9); P_ = C[i][None] - n[None] * (r * .6 + rl * w[:, None]) + t[None] * (.35 * rl * w ** 1.5)[:, None]; out.append(tubes(np.stack([P_[:, 0], -.10 - .30 * np.sin(w * 3.14), P_[:, 1]], 1)[None], (.075 * (1 - .4 * w))[None], 7))
    for at, an, L, sd in (((-1.6, -.9), -128, 4.4, 1), ((-.6, 1.3), 62, 4.2, 2), ((3.4, -1.2), -62, 4.2, 3), ((3.4, 1.0), 58, 4.0, 4)): out += paddle(at, math.radians(an), L, 1.25, 11, 5, sd)
    bonepile(par, out, 'pskel', 7, k)
    if grow_ >= 1:
        def go():
            f = P.Field([-1.5, -.6, -.6], [.7, .4, .7], .028); c = tuple(BONE); f.add(f.ell((0, 0, .06), (.55, .28, .33)), .05, c); f.add(f.path([(-.2, 0, .02), (-1.15, 0, -.10)], [.24, .11]), .12, c); f.add(f.path([(.45, 0, -.18), (-.2, 0, -.28), (-1.12, 0, -.28)], [.11, .09, .07]), .04, c); f.cut(f.ell((-.18, -.25, .13), (.17, .2, .13)), .04, tuple(BONED * .35)); f.cut(f.ell((.28, -.25, .10), (.15, .2, .13)), .04, tuple(BONED * .35)); f.cut(f.path([(.2, -.26, -.10), (-1.2, -.16, -.19)], [.03, .025]), .03, tuple(BONED * .3)); return f.mesh()
        v, q, c = geo('pskull', go); obj('pskull', v, q, bonem(), c, parent=empty(par, (-11.0, -.05, 4.95), (0, 24, 0)))
def ichthyo(par, t=0, key='ich', c0=(.045, .070, .095), c1=(.46, .43, .36), open_=.10):
    """The living animal: snout towards -x, 13 long, swims with its tail like a fish"""
    def go():
        f = P.Field([-6.6, -2.7, -2.9], [7.6, 2.7, 2.9], .055); f.add(f.path([(-3.2, 0, .1), (-1.4, 0, .1), (1.0, 0, .05), (3.4, 0, 0), (5.2, 0, -.1)], [.92, 1.28, 1.22, .70, .30]), .5, c0); f.add(f.path([(-3.0, 0, .05), (-4.4, 0, -.05), (-6.2, 0, -.18)], [.66, .28, .10]), .35, c0); f.add(f.path([(-2.7, 0, -.45), (-4.3, 0, -.42 - open_), (-6.0, 0, -.48 - open_ * 2.4)], [.42, .20, .07]), .10, c1)
        w = f.path([(-.4, 0, 1.1), (.35, 0, 2.0), (.95, 0, 2.35)], [.55, .32, .10]); f.add(np.maximum(w, np.abs(f.y) - .13).astype(np.float32), .16, c0)
        for z, x1 in ((2.5, 7.0), (-2.6, 7.2)): w = f.path([(5.0, 0, -.1), (6.1, 0, z * .55), (x1, 0, z)], [.42, .40, .10]); f.add(np.maximum(w, np.abs(f.y) - .12).astype(np.float32), .14, c0)
        f.tint(np.maximum(f.z + .35 + .12 * np.sin(f.x * 2.1), -9).astype(np.float32), c1, .35)
        for s in (-1, 1): 
            for x, L, W in ((-1.7, 2.1, .56), (2.6, 1.15, .34)):
                d_ = np.array((.80, s * .62, -.60)); d_ /= np.linalg.norm(d_); ch = np.array((1., 0, 0)) - d_ * d_[0]; nn = np.cross(d_, ch); nn /= np.linalg.norm(nn); p0 = np.array((x, s * .72, -.62)); w = f.path([tuple(p0 + d_ * L * q + (.16 * L * q * q, 0, 0)) for q in (0, .35, .7, 1.05, 1.35)], [W * .75, W, W * .92, W * .62, W * .16]); f.add(np.maximum(w, np.abs((f.x - p0[0]) * nn[0] + (f.y - p0[1]) * nn[1] + (f.z - p0[2]) * nn[2]) - .13).astype(np.float32), .16, c0)
            f.add(f.ell((-3.0, s * .74, .30), (.50, .20, .46)), .14, tuple(np.array(c0) * .8))
        f.cut(f.path([(-6.1, 0, -.33 - open_), (-4.2, 0, -.24), (-2.6, 0, -.30)], [.05, .04, .02]), .05, (.10, .03, .03)); return f.mesh()
    v, q, c = geo((key, open_), go); k = np.clip((v[:, 0] + 1.5) / 8, 0, 1) ** 1.6; dy = 1.15 * k * np.sin(t * 4.2 - v[:, 0] * .55) - .10 * np.clip(-v[:, 0] - 2, 0, 5) * np.sin(t * 4.2 + .8) * .5; v = v + np.stack([0 * dy, dy, 0 * dy], 1); obj(key, v, q, attrm('hidei', .35, (3, .25, .03), (16, .2, .01), .5), c, parent=par); b, f = ico(.36, 5); b = b / np.linalg.norm(b, axis=1)[:, None]
    for s in (-1, 1): an = np.degrees(np.arccos(np.clip(b[:, 1] * s * .97 - b[:, 0] * .22, -1, 1))); ec = np.where((an < 25)[:, None], (.003, .003, .004), np.where((an < 58)[:, None], np.array((.34, .19, .045)) * (.6 + .5 * np.abs(np.sin(np.arctan2(b[:, 2], b[:, 0]) * 14)))[:, None], (.05, .05, .055))); obj('eye', b * .36 + (-3.02, s * .70, .30), f, attrm('wet', .08, (3, 0, 0), (9, 0, 0), 1, var=1), ec, parent=par)
def ammonite(par, R_=1.0, c=(.42, .30, .17), turns=3.6, seed=0):
    """A coiled shell with ribs, flat in the xz plane"""
    def go():
        n = 330; a = np.linspace(0, turns * 6.2832, n); g = np.exp(.155 * (a - a[-1])); r = R_ * .74 * g; P_ = np.stack([r * np.cos(a), 0 * a, r * np.sin(a)], 1); w = R_ * .27 * g * (1 + .09 * np.sin(a * 24)); v, f = tubes(P_[None], w[None], 18); v = v * (1, .80, 1); k = np.repeat(np.sin(a * 24), 18); k = k if len(k) == len(v) else np.resize(k, len(v)); return v, f, np.array(c) * np.clip(.78 + .30 * k + .5 * noise3(v, 2 / R_, seed), .3, 1.4)[:, None]
    v, f, col = geo(('amm', R_, c, seed), go); return obj('amm', v, f, attrm('ammo', .45, (6, .2, .02), (30, .2, .006), .35), col, parent=par)
import inspect
exec(inspect.getsource(dog).replace('def dog(', 'def tray(').replace("key='dog'", "key='tray'").replace('T, W = (.23, .105, .042), (.62, .55, .45)', 'T, W = (.020, .017, .016), (.66, .62, .55)'))
def sheet_(par, w, h, col=(.62, .53, .37), bend=.12, seed=0):
    """A sheet of paper lying in the xy plane"""
    X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, 30), np.linspace(-h / 2, h / 2, 30), indexing='ij'); z = bend * (np.abs(X / w * 2) ** 3 * .5 + .25 * noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .6, seed).reshape(X.shape)); o = obj('sheet', *grid(X, Y, z + .02), mat('paper', paperm), parent=par); return o
def frame(par, w, h, b=.7, c=(.62, .40, .11)):
    """A carved gilt frame around w x h in the xz plane"""
    def gm(): m = Mat('gilt', c, rough=.34, metal=.9); m.mul(m.ramp(m.noise(3, 5, .7), [(.32, (.42, .32, .20)), (.6, (1.05, 1, .95))])); m.bump(m.noise(14, 4), .4, .012); return m.m
    G = mat('gilt', gm); pr = [(0, 0), (.10, .22), (.24, .10), (.45, .34), (.62, .42), (.80, .30), (.92, .12), (1.0, .0)]; pr = np.array([(np.interp(q, np.linspace(0, 1, 8), [p[0] for p in pr]), np.interp(q, np.linspace(0, 1, 8), [p[1] for p in pr])) for q in np.linspace(0, 1, 28)])
    for ax, L, D in (('t', w, h), ('b', w, h), ('l', h, w), ('r', h, w)):
        n = int(L * 14) + 30; t = np.linspace(-1, 1, n); A, K = np.meshgrid(t, np.arange(28), indexing='ij'); o_ = pr[K, 0] * b; y = -pr[K, 1] * b * .9 - .07 * b * np.maximum(0, np.sin(A * L * 4.5)) * np.exp(-((pr[K, 0] - .62) / .12) ** 2); l = A * (L / 2 + o_); d = D / 2 + o_; X, Z = (l, d) if ax == 't' else (l, -d) if ax == 'b' else (-d, l) if ax == 'l' else (d, l); obj('frame', *grid(X, y, Z), G, parent=par)
def plain(name, c, rough=.8, b=(3, .3, .03)):
    def go(): m = Mat(name, c, rough=rough); m.mul(m.ramp(m.noise(1.3, 5, .7), [(.3, (.72, .69, .65)), (.65, (1.14, 1.12, 1.1))])); m.bump(m.noise(b[0], 5, .7), b[1], b[2]); m.bump(m.noise(40, 3), .2, .006); return m.m
    return mat(name + str(c), go)
def box(par, at, sz, m, seed=1, r=.05): v, f = block(sz, seed, 12, r, .015); return obj('box', v + np.array(at, float), f, m, parent=par)
def books(par, w=16, h=18, rows=6, seed=0, y=0):
    """A wall of leather books on shelves, facing -y"""
    R = np.random.RandomState(seed); W_ = mat('shelfw', lambda: wood_mat('shelfw', (.12, .055, .025), .5, (.7, 8, 8))); C = [(.19, .055, .030), (.06, .085, .05), (.10, .060, .035), (.30, .19, .09), (.045, .055, .09), (.23, .11, .05)]; dh = h / rows; parts = {}
    for i in range(rows + 1): box(par, (0, y, i * dh), (w, 1.6, .28), W_, i)
    for i in range(rows):
        x = -w / 2 + .2
        while x < w / 2 - .3: t = R.uniform(.22, .55); hh = dh * R.uniform(.62, .86); k = R.randint(6); v, f = block((t * .96, 1.1, hh), R.randint(99), 5, .05, .01); parts.setdefault(k, []).append((v + (x + t / 2, y + R.uniform(-.2, .05), i * dh + .16 + hh / 2), f)); x += t
    for k, q in parts.items(): many(par, 'books%d' % k, q, plain('lea', C[k], .5))
    for x in (-w / 2, 0, w / 2): box(par, (x, y, h / 2), (.35, 1.7, h), W_, 9)
def baskt(par, r=1.0, h=1.0):
    P_, Q = [], []
    for i in range(9): a = np.linspace(0, 6.2832, 73); z = h * i / 8; rr = r * (.78 + .22 * (i / 8) ** .7) + .035 * np.sin(a * 18 + i * np.pi); P_.append(np.stack([rr * np.cos(a), rr * np.sin(a), z + 0 * a], 1)); Q.append(np.full(73, .075))
    B = mat('wick', lambda: wood_mat('wick', (.34, .20, .085), .6, (4, 4, 4))); obj('bask', *tubes(np.array(P_), np.array(Q), 6), B, parent=par); v, f = lathe([(.001, .03), (r * .8, .03), (r * .8, .08)], 30); obj('bb', v, f, B, parent=par); a = np.linspace(0, np.pi, 30); obj('hdl', *tubes(np.stack([r * np.cos(a), 0 * a, h + r * 1.15 * np.sin(a)], 1)[None], np.full((1, 30), .07), 7), B, parent=par)
