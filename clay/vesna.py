"""Kit for the Vesna Vulovic film (26 January 1972): a stewardess in turquoise, hair in the wind, a DC-9 whole and in three pieces, the inside of a torn cabin with seats and a food trolley, a luggage hold, a sea of clouds, snowy spruces, a villager with a torch, a hospital ward with plaster casts. Painted over with oil.py afterwards."""
from gage import *
from polar import snow, wind, cold, gold, storm, sky_, softw, flake, snowmat, lumps, SNOW, SHADE
from london import text
from lost import label_
from deep import flat
TURQ, BLON = (.030, .27, .30), (.56, .36, .13); SKV = (.70, .44, .32); WHO = dict(nose=.60, nosew=.78, jaw=.86, chin=.76, age=-.35, brow=.55, fat=.12, cheek=.75)
def leg(a=(-.55, .05, -10.2), b=(.55, .05, -10.2), k=(0, -1, 0)): return [(a, k), (b, k)]
def scarf(par, c=(.60, .045, .05)):
    f = P.Field([-1.0, -1.35, -3.2], [1.0, .9, -1.2], .035); f.add(f.path([(-.55, -.05, -1.66), (0, -.44, -1.84), (.55, -.05, -1.66), (.35, .45, -1.62), (-.35, .45, -1.62), (-.55, -.05, -1.66)], [.105] * 6), .08, c); f.add(f.ell((.10, -.64, -1.98), (.13, .11, .12)), .05, c); f.add(f.path([(.08, -.70, -2.0), (-.10, -.84, -2.4), (-.16, -.90, -2.72)], [.05, .09, .13]), .05, c); f.add(f.path([(.14, -.70, -2.0), (.30, -.82, -2.35), (.40, -.86, -2.60)], [.05, .09, .11]), .05, c)
    v, q, c = f.mesh(); return obj('scarf', v, q, attrm('linen', .7), c, parent=par)
def badge(par, s, x=.64, z=-2.82):   # name plate on her left side
    e = empty(par, (x, -.80, z), (-4, 0, 14)); box(e, (0, 0, 0), (.86, .06, .30), flat('goldb', (.62, .43, .11), .35), 1, .02); text(e, s, (0, -.045, 0), .235, (.02, .02, .03))
def lapels(c0):
    def fn(v, c):
        on = torso(v) & (v[:, 1] < 0) & (np.abs(c[:, :3] - np.array(c0)).max(1) < .05); w = .40 * np.clip((v[:, 2] + 3.5) / 1.5, 0, 1); k = np.clip((w - np.abs(v[:, 0])) / .04 + .5, 0, 1) * on * (v[:, 2] > -3.45); c[:, :3] += (np.array((.74, .72, .66)) - c[:, :3]) * k[:, None]
        e = np.exp(-((np.abs(v[:, 0]) - w - .02) / .03) ** 2) * on + np.exp(-((np.abs(v[:, 0]) - w - .30 * np.clip((v[:, 2] + 3.3) / .8, 0, 1)) / .022) ** 2) * on * (v[:, 2] > -3.3); c[:, :3] *= (1 - .62 * np.clip(e, 0, 1))[:, None]
        for z in (-3.62, -4.05): b = np.clip((.085 - np.hypot(v[:, 0], v[:, 2] - z)) / .03, 0, 1) * on; c[:, :3] += (np.array((.62, .43, .11)) - c[:, :3]) * b[:, None]
    return fn
def blown(g, t, col, L=2.3, n=3000, th=.021, w=(.35, .55, .9), seed=4):
    """Hair torn back and up by the wind: locks of strands that wave together"""
    p, d = scalp(n, seed); R = np.random.RandomState(seed); N = len(p); K = 15; ph = R.rand(N) * 6.3; cc = unit(R.normal(0, 1, (60, 3))); cl = np.argmax(d @ cc.T, 1); l = (L * R.uniform(.7, 1.15, 60)[cl] * R.uniform(.85, 1.1, N))[:, None] / (K - 1); W = unit(np.array(w, float))[None]; cw = R.normal(0, .34, (60, 3))[cl]; q = p - d * .03; out = [q]; c, s = np.array((0, .12, .24)), np.array((.86, 1.02, .90)); cen = np.stack([p[cl == i].mean(0) if (cl == i).any() else p[0] for i in range(60)])[cl]; off = p - cen
    for k in range(1, K):
        a = k / (K - 1); wave = np.stack([np.sin(t * 15 + cl * 1.7 - a * 7), .5 * np.cos(t * 12 + cl * .9 - a * 5), np.cos(t * 13 + cl * 2.3 - a * 6)], 1); g_ = d * .55 * (1 - a) ** 2 + W * (.45 + 1.2 * a) + cw * a * 1.1 + .55 * a * wave - off * .55 * a + .07 * np.stack([np.sin(ph + k), np.cos(ph * 2 + k), np.sin(ph * 3 + k)], 1); q = q + unit(g_) * l; e = (q - c) / s; m = np.linalg.norm(e, axis=1)[:, None]; q = np.where(m < 1.03, c + e / m * 1.03 * s, q); out.append(q)
    a = np.linspace(0, 1, K); v, f = tubes(np.stack(out, 1), th * R.uniform(.7, 1.25, N)[:, None] * (np.clip(a / .12, .5, 1) * (1 - .8 * a ** 2))[None], 5); return obj('locks', v, f, mat('lock%s' % (col,), lambda: hair_mat(col)), parent=g)
def skirt(par, col, hem=-7.7, flare=.42, swing=.06):
    """A plain skirt cut close to the body, from under the jacket"""
    n, k = 160, 30; a = np.linspace(0, 2 * np.pi, n, endpoint=False); z = np.linspace(-4.1, hem, k); q = np.linspace(0, 1, k)[None]; r = (.90 + .40 * np.clip(q * 2.6, 0, 1) ** .7 + flare * q + (.05 * np.sin(a * 7) + .04 * np.sin(a * 12 + 2))[:, None] * q); X = r * np.sin(a)[:, None]; Y = .12 - r * (.84 + swing * q) * np.cos(a)[:, None]; V = np.stack([X, Y, np.broadcast_to(z, X.shape)], 2).reshape(-1, 3); i = np.arange(n * k).reshape(n, k); j = np.roll(i, -1, 0); return obj('gown', V, np.stack([i[:, :-1], i[:, 1:], j[:, 1:], j[:, :-1]], -1).reshape(-1, 4), mat('gown%s' % (col,), lambda: cloth_mat('gown', col, 40)), parent=par)
def lashes(g, p):   # dark line along the edge of a shut lid
    if p['lid_up'] > .12: return
    for s in (-1, 1): a = np.linspace(-1.05, 1.05, 14); e = np.array(P.EYE(s)); obj('lash', *tubes(np.stack([e[0] + .195 * np.sin(a), e[1] - .215 * np.cos(a * .85), e[2] - .055 - .035 * np.cos(a * 1.4)], 1)[None], np.array([.006, .016] + [.019] * 10 + [.016, .006])[None], 6), flat('lash', (.10, .055, .03), .8), parent=g)
def pumps(v, c, lg, hose, shoe):   # low court shoes instead of boots
    A_ = [np.array(a, float) for a, _ in lg]; D_ = np.stack([np.linalg.norm((v - a) * (1.4, .8, 1), axis=1) for a in A_]); n = D_.argmin(0)
    for i, an in enumerate(A_):
        q = v - an; on = (n == i) & (D_[i] < 2.0) & (q[:, 2] < 1.1); line = -.04 + .18 * np.clip((q[:, 1] + .02) / .25, 0, 1) + .17 * np.clip((-.34 - .8 * np.maximum(0, .22 - np.abs(q[:, 0])) ** 1 * .6 - q[:, 1]) / .08, 0, 1); low = np.clip((line - q[:, 2]) / .03 + .5, 0, 1); c[on, :3] = (np.array(hose) * (1 - low[:, None]) + np.array(shoe) * low[:, None])[on]
def flakes(r, t, n=260, x=(-14, 14), y=(-10, 30), z=(0, 26), v=3.2, s=.055, seed=1, near=-9):
    """Snow falling slowly: small soft balls"""
    R = np.random.RandomState(seed); q = R.rand(n, 6); H = z[1] - z[0]; X = x[0] + q[:, 0] * (x[1] - x[0]) + .5 * np.sin(t * 1.3 + q[:, 3] * 6) + .6 * t; Y = y[0] + q[:, 1] * (y[1] - y[0]); Z = z[0] + (q[:, 2] * H - t * v * (.7 + .6 * q[:, 4])) % H; b, f = ico(1, 2); o = many(r, 'flk', [(b * s * (.5 + a[5]) + (X[i], Y[i], Z[i]), f) for i, a in enumerate(q) if Y[i] > near], flake())
    for o in bpy.data.objects:
        if o.name.startswith('flk'): o.visible_shadow = False
def vesna(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=1, rot=(0, 0, 0), gaze=(0, 0), look='uniform', hcol=BLON, hair=(1.42, .075, .034, 1900), wrap=0, t=0, wv=(.35, .55, .9), name='VESNA', hem=-7.7, iris=(.06, .17, .24), kid=.50, cloth=None, swing=.06, **kw):
    """Vesna Vulovic, 22. look: uniform (turquoise suit, white blouse, red scarf), gown (hospital), dress"""
    cl = cloth or dict(uniform=TURQ, gown=(.58, .64, .62), dress=(.42, .10, .12))[look]; lg = leg() if legs == 1 else legs; hs = [(None if k is None else dict(k, dirt=0, lines=0), q) for k, q in hands]
    HO = (.50, .30, .21); b = hair == 'blown'; g = londoner(par, mo(mood, u, bl), arms, hs, lg, who=WHO, skin=SKV, hair=(.30, .05, .03, 600) if b else hair, hcol=hcol, iris=iris, cloth=cl, hose=(.50, .30, .21), band=0, cuffs=0, buttons=0, belt=None, fat=-.14, seed=6, headkw=dict(rot=rot, gaze=gaze, dirt=0), body=dict(skirt=0, sleeve=.90), **kw)
    if b: blown(g, t, hcol, w=wv)
    if hem: skirt(par, cl, hem, 1.2 if hem < -9 else .42, kw.pop('swing', .06) if 0 else swing)
    lg and paint_body(par, lambda v, c: pumps(v, c, lg, HO, (.030, .022, .026) if look != 'nurse' else (.60, .60, .57)))
    if look == 'uniform': paint_body(par, lapels(cl)); scarf(par); name and badge(par, name)
    soften(g, kid); lashes(g, mo(mood, u, bl))
    if wrap: bandage(g, wrap - 1, 3); hdcol(g, lambda v, c: (spot(c, v, (.50, -.72, -.22), .03, .26, (.30, .10, .17), .55), spot(c, v, (-.30, -.86, .36), .02, .14, (.36, .07, .07), .5)))
    return g
# ---------------------------------------------------------------- the aeroplane, radius of the hull = 1 (1.67 m), nose towards -y
WHT, BLU, MET, GLS = np.array((.72, .73, .74)), np.array((.035, .12, .36)), np.array((.34, .36, .39)), np.array((.015, .022, .035))
def hullm(): return mat('hullm', lambda: Mat('hullm', rough=.30, attr=True).m)
def prof(y):   # radius, height of the middle
    d = np.clip((y + 10.9) / 3.0, 0, 1); e = np.clip((y - 4.2) / 6.7, 0, 1); return np.sqrt(np.clip(1 - (1 - d) ** 2.2, 0, 1)) * (1 - .86 * e ** 1.35), .50 * e ** 1.5 - .20 * (1 - d) ** 2
def rag(a, seed): return .55 * np.sin(a * 3 + seed) + .35 * np.sin(a * 7 + seed * 2.1) + .28 * np.sign(np.sin(a * 13 + seed)) * np.abs(np.sin(a * 13 + seed)) ** .5 + .22 * np.sin(a * 29 + seed * 3)
def hull(par, y0=-10.9, y1=10.9, j0=0, j1=0, seed=1, res=.040):
    def go():
        n = 230; a = np.linspace(0, 2 * np.pi, n, endpoint=False); m = int((y1 - y0) / res); s = np.linspace(0, 1, m); A, S = np.meshgrid(a, s, indexing='ij'); Y = (y0 + j0 * rag(a, seed))[:, None] * (1 - S) + (y1 + j1 * rag(a, seed + 2))[:, None] * S; r, zc = prof(Y); h = np.cos(A); x = np.sin(A); X, Z = r * x, zc + r * h
        c = np.where((h > -.12)[..., None], WHT, MET); c = np.where(((h > -.12) & (h < .16))[..., None], BLU, c); wy = np.abs((Y / .36) % 1 - .5) * .36; win = (np.hypot(wy / .085, (h - .36) / .115) < 1) & (Y > -7.9) & (Y < 5.6); c = np.where(win[..., None], GLS, c); ck = (Y > -10.35) & (Y < -9.55) & (Z > .18) & (Z < .52) & (np.abs(x) > .03); c = np.where(ck[..., None], GLS, c)
        dr = (np.maximum(np.abs(Y + 8.6) / .30, np.abs(h - .25) / .46)); c = np.where(((dr > .93) & (dr < 1.06) & (x < 0))[..., None], c * .45, c); c = c * (.93 + .07 * np.cos(Y * 5.2) ** 40 * -2 + .07)[..., None]
        for k, jj in ((0, j0), (1, j1)):
            if jj: e = np.abs(Y - (y0 if k == 0 else y1) - (j0 if k == 0 else j1) * rag(a, seed + 2 * k)[:, None]); c = c * (1 - .75 * np.exp(-e / .10))[..., None]
        V = np.stack([X, Y, Z], 2).reshape(-1, 3); i = np.arange(n * m).reshape(n, m); q = np.roll(i, -1, 0); return V, np.stack([i[:, :-1], i[:, 1:], q[:, 1:], q[:, :-1]], -1).reshape(-1, 4), np.clip(c, 0, 1).reshape(-1, 3)
    v, f, c = geo(('hull', y0, y1, j0, j1, seed), go); o = obj('hull', v, f, hullm(), c, parent=par)
    if j0 or j1:   # lining and seats seen through the torn end
        k = np.array((.955, 1, .955)); obj('lining', v * k + (0, 0, 0), f, flat('lining', (.30, .27, .21), .9), parent=par); L = []
        for y in np.arange(y0 + .7 * (j0 > 0) + .2, min(y1, 6.5) - .5, .50): L += [(lambda v, f: (v + np.array((x, y, -.22)), f))(*block((.62, .10, .52), 2, 5, .03, .01)) for x in (-.50, .42)]
        L and many(par, 'seats', L, flat('seatc', (.34, .12, .035), .9)); box(par, (0, (y0 + y1) / 2, -.48), (1.66, y1 - y0 - 1.0 * ((j0 > 0) + (j1 > 0)) * max(j0, j1), .06), flat('floor', (.10, .09, .08), .9), 3, .01)
    return o
def slab(par, P0, P1, c0, c1, th, m, n=18, k=14):   # a wing: front edge from P0 to P1, chord c0 to c1 along +y
    s = np.linspace(0, 1, n); a = np.linspace(0, 2 * np.pi, k * 2, endpoint=False); S, A = np.meshgrid(s, a, indexing='ij'); ch = c0 + (c1 - c0) * S; q = .5 - .5 * np.cos(A); t_ = th * ch * np.sign(np.sin(A)) * (1.0 * np.sqrt(q) * (1 - q) * 2.0); P0, P1 = np.array(P0, float), np.array(P1, float); u = unit(P1 - P0); nrm = unit(np.cross(u, (0, 1, 0))); V = (P0 + (P1 - P0) * S[..., None]) + np.stack([0 * q, q * ch, 0 * q], 2) + nrm * t_[..., None]; i = np.arange(S.size).reshape(S.shape); j = np.roll(i, -1, 1); f = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); return obj('wing', V.reshape(-1, 3), f, m, parent=par)
def wings(par): m = flat('wingm', tuple(MET * 1.35), .32); [slab(par, (s * .5, -1.2, -.62), (s * 8.5, 2.6, -.05), 3.6, .95, .11, m) for s in (-1, 1)]
def tail(par):
    w, b = flat('tailw', tuple(WHT), .35), flat('tailb', tuple(BLU), .35); slab(par, (0, 6.0, .55), (0, 9.3, 4.55), 3.5, 2.1, .09, b); [slab(par, (0, 9.2, 4.5), (s * 3.35, 10.7, 4.62), 2.0, .85, .09, w) for s in (-1, 1)]
    for s in (-1, 1):
        v, f = lathe([(.30, 0), (.42, .02), (.47, .18), (.49, 1.0), (.44, 2.1), (.30, 2.75), (.20, 2.72), (.18, .6), (.30, .1), (.30, 0)], 36); v = np.array(v, float)[:, [0, 2, 1]]; obj('eng', v * (1, 1, 1) + (s * 1.48, 3.9, .28), f, w, parent=par); box(par, (s * 1.02, 5.1, .25), (.5, 1.5, .14), w, 1, .03)
def gear(par): R_ = flat('tyre', (.02, .02, .022), .8); [(beam(par, (x, y, -.8), (x, y, -1.72), .07, m=flat('strut', (.5, .5, .5), .4), n=5), [(lambda v, f: obj('whl', np.array(v, float)[:, [2, 1, 0]] + (x + d, y, -1.72), f, R_, parent=par))(*lathe([(.02, -.07), (.24, -.07), (.28, 0), (.24, .07), (.02, .07)], 24)) for d in (-.13, .13)]) for x, y in ((0, -8.4), (-1.3, 1.9), (1.3, 1.9))]
def dc9(par, wheels=0): hull(par); wings(par); tail(par); wheels and gear(par)
def piece(par): hull(par, -4.5, 2.6, .55, .60, 5)   # the part she is in
# ---------------------------------------------------------------- skies
def dusk(r, e=.95): bpy.context.scene.cycles.transparent_max_bounces = 96; day(r, 3.3, (-12, 4, 6), (1, .62, .34), (.34, .46, .74), .60, .95); sky_(heaven, r, (1.0, .60, .30), (.10, .22, .48), (1.0, .74, .52), e=e, cover=.35, z0=-6)
def cloudsea(r, z=-30, x=(-170, 170), y=(-10, 240), seed=2, amp=4.5):
    X, Y = np.meshgrid(np.linspace(*x, 420), y[0] + (y[1] - y[0]) * np.linspace(0, 1, 420) ** 1.5, indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); b = 1 - np.abs(noise3(p, .045, seed)); h = amp * (b ** 2 * 1.2 + .55 * (1 - np.abs(noise3(p, .12, seed + 1))) ** 2 + .22 * (1 - np.abs(noise3(p, .33, seed + 2))) + .09 * noise3(p, .9, seed)); h = h.reshape(X.shape); k = np.clip((h - h.min()) / (h.max() - h.min()), 0, 1)[..., None]; return ob('clouds', grid(X, Y, z + h), ((.34, .38, .52) * (1 - k) + np.array((.96, .88, .82)) * k).reshape(-1, 3), attrm('cloudm', 1., (1, .2, .1), (8, .2, .02)), r)
def scraps(r, t, n=40, v=30, box_=((-22, 22), (-4, 40), (-30, 40)), seed=3, s=.5):   # torn metal, paper, cushions falling along
    R = np.random.RandomState(seed); q = R.rand(n, 8); G_ = {0: [], 1: [], 2: []}
    for i in range(n): a = q[i]; z = box_[2][0] + (a[2] * (box_[2][1] - box_[2][0]) + t * v * (.3 + .7 * a[3])) % (box_[2][1] - box_[2][0]); V, f = block((s * (.4 + a[4]), s * .06, s * (.5 + a[5] * 1.4)), i, 4, .01, .04); M_ = np.array(Matrix.Rotation(a[6] * 6 + t * 5 * (a[7] - .5) * 3, 3, Vector((a[1], a[4] + .1, a[5])).normalized())); G_[i % 3].append((V @ M_.T + (box_[0][0] + a[0] * (box_[0][1] - box_[0][0]), box_[1][0] + a[1] * (box_[1][1] - box_[1][0]), z), f))
    for i, c in enumerate((tuple(MET), tuple(WHT), (.45, .16, .05))): G_[i] and many(r, 'scr', G_[i], flat('scr%d' % i, c, .5))
def uprush(r, t, n=70, x=(-9, 9), y=(-7, 8), z=(-4, 20), v=42, r_=.016, L=2.4, seed=5, clear=2.2):   # the air streaming past, upwards
    R = np.random.RandomState(seed); q = R.rand(n, 6); X, Y = x[0] + q[:, 0] * (x[1] - x[0]), y[0] + q[:, 1] * (y[1] - y[0]); ok = ~((np.abs(X) < clear) & (Y < 3)); H = z[1] - z[0]; Z = z[0] + (q[:, 2] * H + t * v * (.7 + .6 * q[:, 3])) % H; X, Y, Z = X[ok], Y[ok], Z[ok]; K = np.linspace(0, 1, 4); P_ = np.stack([np.repeat(X[:, None], 4, 1), np.repeat(Y[:, None], 4, 1), Z[:, None] + K * L], 2); o = obj('rush', *tubes(P_, r_ * np.array([.1, 1, 1, .1])[None] * np.ones((len(X), 1)), 5), flake(), parent=r); o.visible_shadow = False
# ---------------------------------------------------------------- inside: 1 = 14 cm, floor at z = 0, torn end towards the camera at y = 0
SEATA, SEATB = (.44, .15, .035), (.030, .20, .22)
def cabin(r, L=46, back=1, jag=1.6, glow_=(.95, .70, .50), ge=2.2):
    R_, zc = 11.2, 5.0; n, m = 260, 150; a = np.linspace(-2.05, 2.05, n); s = np.linspace(0, 1, m) ** 1.3; A, S = np.meshgrid(a, s, indexing='ij'); e = jag * rag(a * 1.3, 3)
    for k, (rr, c, rf) in enumerate(((R_, np.array((.60, .56, .47)), .6), (R_ + .55, WHT, .3))): Y = e[:, None] * (1 + .12 * k) * (1 - S) + L * S; X, Z = rr * np.sin(A), zc + rr * np.cos(A); d = np.abs(Y - e[:, None]); col = np.broadcast_to(c, X.shape + (3,)) * (1 - .78 * np.exp(-d / .55))[..., None]; pan = np.abs((Y / 3.0) % 1 - .5) * 3.0; col = col * (1 - .35 * np.exp(-((1.5 - pan) / .06) ** 2))[..., None]; ob('tube', grid(X, Y, Z), col.reshape(-1, 3), attrm('panelm', rf, (1, .1, .02), (9, .2, .01)), r)
    ga = np.stack([(R_ + .28) * np.sin(a), e, zc + (R_ + .28) * np.cos(a)], 1); obj('rim', *tubes(ga[None], np.full((1, n), .34), 8), flat('insul', (.46, .36, .14), 1.), parent=r)
    R = np.random.RandomState(4); W = []
    for i in range(26):   # bent ribs and wires at the torn edge
        j = R.randint(10, n - 10); p = ga[j]; o = unit(np.array((p[0], 0, p[2] - zc))); q = np.linspace(0, 1, 9)[:, None]; l = R.uniform(.8, 2.6); W.append(p + q * np.array((0, -l, 0)) - o * (q ** 2) * l * R.uniform(-.5, .7) - np.array((0, 0, 1.)) * q ** 2 * R.uniform(0, 1.2) * l * .5)
    obj('wires', *tubes(np.array(W), np.linspace(.10, .02, 9)[None] * np.ones((26, 1)), 6), flat('ribs', (.20, .20, .21), .35), parent=r)
    box(r, (0, L / 2 + .8, -.2), (19.6, L, .4), plain('carpet', (.055, .085, .12), .98), 3, .02)
    b, f = ico(1, 3); gl = mat('wing_', lambda: labm_(glow_, ge)); many(r, 'win', [(b * (.10, .62, .90) + np.array((s_ * 10.75, y, 7.9)), f) for s_ in (-1, 1) for y in np.arange(3.2, L, 3.0)], gl); fr = []
    th = np.linspace(0, 2 * np.pi, 21); [fr.append(np.stack([0 * th + s_ * 10.72, y + .74 * np.cos(th), 7.9 + 1.04 * np.sin(th)], 1)) for s_ in (-1, 1) for y in np.arange(3.2, L, 3.0)]; obj('wfr', *tubes(np.array(fr), np.full((len(fr), 21), .13), 6), flat('wfrm', (.50, .46, .38), .5), parent=r)
    for s_ in (-1, 1): box(r, (s_ * 6.9, L / 2 + 1.5, 13.1), (4.2, L - 2, 1.0), plain('rack', (.50, .47, .40), .6), 5, .2)
    return r
def seat(par, x, y, w=3.0, c=SEATA, tilt=0):
    e = empty(par, (x, y, 0), (tilt, 0, 0)); m = plain('seat', c, .95, (6, .4, .03)); box(e, (0, -1.0, 2.9), (w, 3.2, 1.0), m, 2, .32); box(e, (0, .95, 5.6), (w, .95, 5.4), m, 3, .36); box(e, (0, .55, 7.7), (w * .8, .5, 1.5), flat('anti', (.68, .66, .58), .95), 4, .2); beam(e, (-w * .4, -.6, 0), (-w * .4, -.6, 2.6), .2, m=flat('strut', (.4, .4, .4), .4), n=4); beam(e, (w * .4, -.6, 0), (w * .4, -.6, 2.6), .2, m=flat('strut', (.4, .4, .4), .4), n=4); [box(e, (s * w * .53, -.9, 4.4), (.35, 2.6, .35), flat('arm_', (.08, .08, .085), .5), 1, .1) for s in (-1, 1)]; return e
def seats(r, y0=6, n=5, skip=()):   # two on the left, three on the right
    for i in range(n):
        for j, x in enumerate((-8.1, -4.9, 2.6, 5.7, 8.7)):
            if (i, j) not in skip: seat(r, x, y0 + i * 5.9, 2.75, (SEATA, SEATB)[i % 2])
def trolley(par, c=(.50, .52, .54)):
    """A galley food trolley, 1.03 m high, standing at the origin"""
    m = mat('alu', lambda: Mat('alu', c, rough=.34, metal=.35).m); dk = flat('trd', (.07, .08, .09), .6); box(par, (0, 0, 3.9), (2.5, 5.7, 6.2), m, 2, .12); box(par, (0, 0, 7.15), (2.8, 6.0, .34), dk, 3, .1)
    for s in (-1, 1): box(par, (0, s * 2.9, 4.0), (2.1, .12, 5.4), flat('trb', (.035, .24, .27), .5), 4, .05); beam(par, (-1.0, s * 3.2, 6.55), (1.0, s * 3.2, 6.55), .20, m=m, n=8); box(par, (.72, s * 3.0, 4.2), (.20, .14, 1.0), dk, 1, .03)
    for z in (2.0, 3.3, 4.6, 5.9): [box(par, (s * 1.26, 0, z), (.05, 5.0, .07), dk, 1, .01) for s in (-1, 1)]
    for x in (-1, 1):
        for y in (-2.3, 2.3): v, f = lathe([(.02, -.14), (.40, -.14), (.46, 0), (.40, .14), (.02, .14)], 24); obj('cast', np.array(v, float)[:, [2, 1, 0]] + (x, y, .46), f, dk, parent=par)
def case(par, at, sz, c, rot=(0, 0, 0), seed=1, straps=1):
    e = empty(par, at, rot); w, d, h = sz; m = plain('case', c, .6, (8, .3, .02)); dk = flat('cdk', (.05, .035, .025), .6); br = flat('brs', (.50, .36, .12), .35); box(e, (0, 0, 0), sz, m, seed, .16); box(e, (0, 0, 0), (w * 1.012, d * .10, h * 1.012), dk, seed, .03)
    for s in (-1, 1):
        for z in (-1, 1): box(e, (s * (w / 2 - .22), -d / 2 * .98, z * (h / 2 - .22)), (.56, .14, .56), dk, seed + 1, .1)
        box(e, (s * w * .27, -d / 2 - .03, h / 2 - .42), (.34, .14, .40), br, 1, .03); straps and box(e, (s * w * .27, 0, 0), (.26, d * 1.03, h * 1.03), dk, seed, .03)
    q = np.linspace(0, np.pi, 14); obj('hnd', *tubes(np.stack([.75 * np.cos(q), 0 * q, h / 2 + .55 * np.sin(q) ** .6], 1)[None], np.full((1, 14), .13), 8), dk, parent=e); return e
# ---------------------------------------------------------------- the forest
def spruce(h, seed=1):
    """A snowy spruce: drooping fans of needles, snow lying on top. Returns (v, f, colours)"""
    def go():
        R = np.random.RandomState(seed); V, F_, C, n = [], [], [], 0; nl = 15
        for i in range(nl):
            k = i / (nl - 1); z = h * (.10 + .86 * k); rad = h * .235 * (1 - k) ** .85 + .05 * h * .25; m = 9 + int(5 * (1 - k)); a0 = R.rand() * 6
            for j in range(m):
                a = a0 + 2 * np.pi * j / m + R.normal(0, .10); L_ = rad * R.uniform(.78, 1.15); q = np.linspace(0, 1, 9); w = np.linspace(-1, 1, 7); Q, W = np.meshgrid(q, w, indexing='ij'); wid = L_ * .36 * np.sin(np.clip(Q * 1.1 + .10, 0, 1) * np.pi) ** .8 * (1 - .25 * Q) + .01; x, y = Q * L_, W * wid * (1 + .22 * np.sin(Q * 26)); zz = -.42 * L_ * Q ** 1.6 + .10 * L_ * np.sin(Q * 3) - .40 * wid * W ** 2 + .02 * L_ * np.sin(Q * 30 + W * 9)
                P_ = np.stack([x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a), z + zz], 2).reshape(-1, 3); I = np.arange(Q.size).reshape(Q.shape); sn = np.clip(1.15 - 1.5 * np.abs(W) + .55 * np.sin(Q * 9 + j * 2 + i) - .2 * (Q < .1), 0, 1)[..., None]; c = np.array((.030, .075, .050)) * (1 - sn) + SNOW * .92 * sn; V.append(P_); F_.append(np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4) + n); C.append(c.reshape(-1, 3)); n += Q.size
        t, g = lathe([(.030 * h, -.05 * h), (.022 * h, .1 * h), (.012 * h, .6 * h), (.002, h)], 10); t = np.array(t, float); V.append(t); F_.append(np.asarray(g) + n); C.append(np.tile((.085, .055, .04), (len(t), 1))); return np.concatenate(V), np.concatenate(F_), np.concatenate(C)
    return geo(('spruce', round(h, 1), seed), go)
def forest(r, spots, H=lambda x, y: 0):   # (x, y, height, seed)
    V, F_, C, n = [], [], [], 0
    for i, (x, y, h, s) in enumerate(spots): v, f, c = spruce(10, s % 4); a = i * 1.9; M_ = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); V.append(v * (h / 10) @ M_.T + (x, y, H(x, y))); F_.append(f + n); C.append(c); n += len(v)
    obj('spruces', np.concatenate(V), np.concatenate(F_), attrm('needle', .95, (6, .5, .05), (30, .5, .02)), np.concatenate(C), parent=r)
def stand(n, x, y, h=(18, 30), seed=1, gap=0): R = np.random.RandomState(seed); return [(a, b, c, i) for i, (a, b, c) in enumerate((R.uniform(*x), R.uniform(*y), R.uniform(*h)) for _ in range(n * 2)) if abs(a) > gap][:n]
def burst(r, at, k, n=34, s=6, seed=2, c=1):   # snow thrown up
    if not 0 < k < 1: return
    R = np.random.RandomState(seed); m = mat('veil', lambda: softw()); b, f = ico(1, 3)
    for i in range(n): d = R.normal(0, 1, 3) * (1, .8, .7) + (0, 0, 1.0); p = np.array(at) + d * s * (1 - (1 - k) ** 2.2); o = obj('veil', b * (1 + .25 * noise3(b, 1.4, i))[:, None] * s * (.25 + .55 * k) * R.uniform(.5, 1.1), f, m, parent=r); o.location = tuple(p - np.array((0, 0, 3.0 * s * k * k * .5))); o.color = (1, 1, 1, c * (1 - k) ** .8 * min(1, k * 14)); o.visible_shadow = False
    q = R.rand(160, 4); L = [(ico(1, 1)[0] * .035 * s * (.4 + a[3]) + np.array(at) + ((a[0] - .5) * 5 * s * k ** .6, (a[1] - .5) * 3 * s * k ** .6, (3.2 * a[2] * k - 3.0 * k * k) * s), ico(1, 1)[1]) for a in q]; many(r, 'clod', L, flat('clod', tuple(SNOW), .9))
def evening(r): bpy.context.scene.cycles.transparent_max_bounces = 96; day(r, 1.5, (-14, 8, 6), (1, .66, .44), (.30, .42, .70), .62, 1.15); sky_(heaven, r, (.80, .56, .48), (.16, .24, .44), (.72, .62, .62), e=.75, cover=.65)
def flash(par, a, b, on=1, e=900):
    """An electric torch from a (hand) pointing to b"""
    g = along(par, a, np.array(a, float) * .7 + np.array(b, float) * .3); a_, b_ = np.array(a, float), np.array(b, float); u = unit(b_ - a_); k = empty(par, a); k.rotation_mode = 'QUATERNION'; k.rotation_quaternion = Vector(tuple(u)).to_track_quat('Z', 'Y'); v, f = lathe([(.001, -1.0), (.20, -1.0), (.20, .4), (.36, .75), (.36, .95), (.30, .95), (.28, .85), (.001, .80)], 28); obj('torch', np.array(v, float), f, flat('trch', (.30, .30, .31), .35), parent=k); w, h = lathe([(.001, .90), (.29, .90)], 24); obj('lens', np.array(w, float), h, mat('lensm', lambda: labm_((1, .86, .60), 14)), parent=k)
    l = light('SPOT', tuple(a_ + u * 1.1), tuple(b_), e * 30, (1, .82, .55), .1, 46, .8); l.parent = par; return g
# ---------------------------------------------------------------- the hospital
def ward(r, win=1):
    world((.50, .58, .66), .5); W = plain('ww', (.56, .62, .57), .9); box(r, (0, 9, 9), (60, .6, 26), W, 1, .05); box(r, (0, 8.6, 2.6), (60, .3, 5.4), plain('ww2', (.26, .42, .38), .7), 1, .05); X, Y = np.meshgrid(np.linspace(-30, 30, 90), np.linspace(-26, 9, 60), indexing='ij'); ck = ((np.floor(X / 2.4) + np.floor(Y / 2.4)) % 2)[..., None]; x, y = np.meshgrid(np.arange(-30, 30.1, .2), np.arange(-26, 9.1, .2), indexing='ij'); ck = ((np.floor(x / 2.4) + np.floor(y / 2.4)) % 2)[..., None]; ob('tiles', grid(x, y, 0 * x), (np.where(ck > 0, np.array((.52, .50, .42)), np.array((.26, .30, .28)))).reshape(-1, 3), attrm('tile', .35, (2, .1, .02), (20, .1, .005)), r)
    if win:
        for x_ in (win if isinstance(win, (list, tuple)) else (7.5,)): box(r, (x_, 8.6, 11.5), (6.2, .3, 7.4), mat('dayw', lambda: labm_((.78, .88, 1.0), 2.0)), 1, .03); [box(r, (x_ + a, 8.35, 11.5 + b), (w, .35, h), flat('wfr', (.66, .66, .60), .6), 1, .04) for a, b, w, h in ((-3.1, 0, .4, 7.7), (3.1, 0, .4, 7.7), (0, 0, .28, 7.4), (0, 3.7, 6.6, .4), (0, -3.7, 7.0, .55), (0, 1.3, 6.2, .24))]
def hbed(par, body=1, low=0):
    """An iron hospital bed along y, head at +y; mattress top at 3.0"""
    m = flat('enam', (.66, .68, .64), .35)
    for y, h in ((5.6, 7.4), (-6.4, 5.2)):
        q = np.linspace(0, np.pi, 20); P_ = np.concatenate([[(-3.1, y, 0)], np.stack([-3.1 * np.sign(np.cos(q)) * np.abs(np.cos(q)) ** .35, 0 * q + y, h - 1.0 + 1.0 * np.sin(q) ** .35], 1), [(3.1, y, 0)]]); obj('rail', *tubes(P_[None], np.full((1, len(P_)), .17), 10), m, parent=par); [beam(par, (x, y, 2.3), (x, y, h - .1), .14, m=m, n=6) for x in (-1.9, -.65, .65, 1.9)]; beam(par, (-3.1, y, 2.3), (3.1, y, 2.3), .2, m=m, n=6)
    for s in (-1, 1): beam(par, (s * 3.1, -6.4, 2.1), (s * 3.1, 5.6, 2.1), .2, .5, m, 2, 12)
    box(par, (0, -.4, 2.5), (5.9, 11.6, 1.1), plain('matt', (.70, .70, .66), .95), 5, .25); b, f = ico(1, 5); v = np.sign(b) * np.abs(b) ** .62 * (2.3, 1.35, .62); obj('pillow', v * (1 + .05 * noise3(b, 2, 2))[:, None] + (0, 4.1, 3.45), f, linen_(), parent=par)
def blanket(par, y0=-6.3, y1=1.1, body=1, c=(.20, .36, .44)):
    X, Y = np.meshgrid(np.linspace(-3.5, 3.5, 150), np.linspace(y0, y1, 170), indexing='ij'); h = 3.12 + body * 1.15 * np.exp(-((X / 1.5) ** 4)) * np.clip((Y - y0 + .2), 0, 1) * .9; h = np.where(np.abs(X) > 2.95, h - (np.abs(X) - 2.95) * 3.2, h); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); h = h + (.14 * noise3(p, .9, 4) + .05 * noise3(p, 2.5, 5)).reshape(X.shape); fold = (Y > y1 - 1.0)[..., None]; st = (np.abs(Y - y1 + 1.9) < .22)[..., None]; C = np.where(fold, np.array(LINW), np.where(st, np.array((.60, .58, .50)), np.array(c))); ob('quilt', grid(X, Y, h + .12 * fold[..., 0]), C.reshape(-1, 3), attrm('quiltm', .95, (5, .5, .05), (45, .5, .01)), par)
def cast_(par, hip, ankle, s=1):
    """A whole leg in plaster, toes bare"""
    a, b = np.array(hip, float), np.array(ankle, float); q = np.linspace(0, 1, 14)[:, None]; P_ = a + (b - a) * q; R_ = np.interp(q[:, 0], [0, .45, .52, .9, 1], [.92, .70, .72, .56, .60]); v, f = tubes(P_[None], R_[None], 40); v = v + (.05 * noise3(v, 1.6, 3) + .02 * noise3(v, 6, 4))[:, None] * unit(v - (a + b) / 2); pl = plain('plast', (.80, .79, .74), .95, (5, .5, .04)); obj('cast', v, f, pl, parent=par); u = unit(b - a); up = np.array((0, 0, 1.)) - u * u[2]; up = unit(up)
    g, h = tubes(np.array([b - u * .25, b + up * .30 + u * .05, b + up * .95 + u * .10, b + up * 1.35 + u * .10])[None], np.array([[.60, .62, .56, .46]]), 36); obj('cast', g, h, pl, parent=par); c, d = ico(1, 3); sd = np.cross(u, up); L = [(c * r_ + (b + up * 1.62 + u * .06 + sd * x), d) for x, r_ in ((-.34 * s, .22), (-.06 * s, .17), (.14 * s, .16), (.31 * s, .15), (.45 * s, .135))]; m = plain('toe', SKV, .6); many(par, 'toes', L, m); v, f = ico(1, 4); obj('cap', v * .44 + (b + up * 1.28 + u * .08), f, m, parent=par)
def nurse(par, mood, u=0, bl=(), arms=DOWN, hands=DH, rot=(0, 0, 0), gaze=(0, 0)):
    g = vesna(par, mood, u, bl, arms, hands, 1, rot, gaze, 'nurse', (.10, .05, .022), (.85, .06, .034, 1700), cloth=(.66, .68, .66), iris=(.07, .05, .03), kid=.5); v, f = lathe([(.86, 0), (.92, .05), (.94, .5), (.90, .56), (.6, .60), (.001, .62)], 50); e = empty(g, (0, .12, .72), (-14, 0, 0)); obj('ncap', np.array(v, float) * (1, 1.1, 1), f, linen_(), parent=e); return g
def cane(par, a, b): a, b = np.array(a, float), np.array(b, float); q = np.linspace(0, np.pi, 12); h = np.stack([0 * q, -.34 + .34 * np.cos(q), .34 * np.sin(q)], 1) + a; P_ = np.concatenate([b[None], (a + b)[None] / 2, h]); obj('cane', *tubes(P_[None], np.full((1, len(P_)), .115), 9), wood2(), parent=par)
