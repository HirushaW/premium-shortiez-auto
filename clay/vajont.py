"""Kit for the Vajont dam (Italy, 9 October 1963), made for wood.py: a 262 m arch dam in a narrow limestone gorge, the town below with lit windows, a bar with a television, a wall telephone, a typewriter, a court, the sliding side of Monte Toc with its trees, the water that jumps over the dam, the bell tower left standing. 1 unit = 8.7 m in the landscapes, 14 cm beside people."""
from lisbon import *
from beach import one, LOOK, soften
import beach
from vesna import pumps
NI = [(0, (.13, .22, .30)), (.35, (.045, .10, .19)), (1, (.012, .030, .085))]; EV = [(0, (.80, .55, .34)), (.35, (.66, .55, .42)), (.7, (.24, .40, .48)), (1, (.06, .18, .33))]; DY = [(0, (.80, .74, .56)), (.4, (.48, .62, .60)), (1, (.08, .28, .44))]
WARM = (1.0, .66, .24); NFOG = ((.10, .17, .25), 60, 260, .65)
def night(r, fog=NFOG, k=.5, e=2.9, at=(-9, -10, 12), z=(0, 95), y=240, tone=.40): pr(fog=fog, tone=tone, sat=.95); sun(r, e, at, (.72, .84, 1), k); sky(r, NI, z[0], z[1], y); stars(r, z, y)
def stars(r, z=(0, 95), y=240, n=90, seed=3): R = np.random.RandomState(seed); b, f = ico(1, 1); o = many(r, 'star', [(b * (.22 + .4 * R.rand() ** 3) * y / 200 + (R.uniform(-90, 90) * y / 200, y - 4, z[0] + (z[1] - z[0]) * R.uniform(.42, 1.1)), f) for _ in range(n)], glow((.86, .84, .70), 1.0)); [lit(q) for q in bpy.data.objects if q.name.startswith('star')]
def dayl(r, st=DY, fog=((.66, .68, .58), 70, 260, .55), z=(0, 95), y=240, e=3.7): pr(fog=fog); sun(r, e, (-9, -11, 13), (1, .97, .90)); sky(r, st, z[0], z[1], y)
# ---------------------------------------------------------------- people of 1963
_S = dict(skin=SKW)
LK2 = dict(
 ugo=dict(cloth=(.085, .15, .27), hose=(.11, .11, .13), hcol=(.040, .026, .016), hair=(.42, .12, .034, 1500), who=dict(age=.35, nose=1.05, jaw=1.05), tie=(.55, .09, .05)),
 rino=dict(cloth=(.36, .17, .065), hose=(.12, .11, .10), hcol=(.15, .085, .035), hair=(.42, .13, .034, 1500), who=dict(age=.5, nose=1.15, jaw=.95), stubble=500),
 beppe=dict(cloth=(.18, .27, .16), hose=(.13, .11, .09), hcol=(.46, .44, .40), hair=(.24, .10, .034, 1100), who=dict(age=1.0, nose=1.2), flat=(.24, .20, .14)),
 oste=dict(cloth=(.78, .74, .62), hose=(.09, .09, .11), hcol=(.030, .020, .014), hair=(.38, .11, .034, 1500), who=dict(age=.55, nose=1.05, nosew=1.1, jaw=1.1), fat=.3, apron=1, mous=1),
 anna=dict(cloth=(.56, .10, .065), skirt=1, belt=(.56, .10, .065), hose=SKW, hcol=(.060, .032, .018), bob=1.25, kid=.55, who=dict(age=.05, nose=.82, nosew=.88, brow=.6, jaw=.88)),
 pia=dict(cloth=(.70, .46, .12), skirt=1, belt=(.70, .46, .12), hose=SKW, hcol=(.25, .11, .035), bob=1.45, kid=.55, who=dict(age=.0, nose=.78, nosew=.86, brow=.6, jaw=.86)),
 toni=dict(cloth=(.20, .36, .42), hose=(.14, .12, .10), hcol=(.10, .055, .024), hair=(.50, .13, .034, 1400), kid=1.15, who=dict(age=-.3, nose=.66, nosew=.82, brow=.5, jaw=.84)),
 nonna=dict(cloth=(.10, .095, .13), skirt=1, belt=(.10, .095, .13), hose=(.10, .09, .10), hcol=(.60, .57, .52), bob=.95, kid=.25, scarf=(.50, .085, .060), who=dict(age=1.15, nose=1.05, brow=.8)),
 nonno=dict(cloth=(.27, .22, .14), hose=(.14, .12, .10), hcol=(.66, .63, .57), hair=(.45, .13, .034, 1000), flat=(.13, .14, .15), brd=(.20, 900), who=dict(age=1.2, nose=1.3)),
 tina=dict(cloth=(.085, .27, .27), skirt=1, belt=(.085, .27, .27), hose=SKW, hcol=(.030, .020, .016), bob=.95, kid=.42, who=dict(age=.2, nose=.9, nosew=.9, brow=.7, jaw=.9), collar=1),
 judge=dict(cloth=(.040, .038, .050), skirt=1, belt=(.040, .038, .050), hose=(.05, .05, .06), hcol=(.50, .48, .44), hair=(.36, .12, .034, 1000), who=dict(age=.95, nose=1.15, jaw=1.05), bands=1),
 carab=dict(cloth=(.045, .055, .095), hose=(.045, .055, .095), hcol=(.030, .022, .016), hair=(.28, .11, .032, 1300), who=dict(age=.25, nose=1.0, jaw=1.05), cap=(.045, .055, .095), badge=1),
 ing=dict(cloth=(.44, .40, .30), hose=(.20, .18, .15), hcol=(.12, .09, .06), hair=(.22, .09, .034, 1300), who=dict(age=.6, nose=1.05), tie=(.10, .18, .32), flat=(.20, .18, .15)))
beach.LOOK.update({k: {**_S, **{a: b for a, b in v.items() if a not in ('tie', 'flat', 'apron', 'scarf', 'bands', 'collar', 'helmet', 'mous', 'stubble')}} for k, v in LK2.items()})
def flatcap(g, c): v, f = lathe([(.98, 0), (1.10, .05), (1.24, .20), (1.16, .42), (.80, .60), (.3, .68), (.001, .69)], 60); C = flat('cap', c); e = empty(g, (0, .12, .52), (-9, 0, 0)); obj('capt', np.array(v) * (1, 1.12, 1), f, C, parent=e); A, B = np.meshgrid(np.linspace(-1.05, 1.05, 30), np.linspace(0, 1, 8), indexing='ij'); rr = 1.0 + .55 * B * np.cos(A * 1.35).clip(0); obj('peak', *grid(np.sin(A) * rr, -np.cos(A) * rr * 1.12, .06 - .16 * B), C, parent=e)
def headscarf(g, c):
    def go():
        f = P.Field([-1.5, -1.5, -2.2], [1.5, 1.6, 1.5], .034); E = f.ell; f.add(E((0, .18, .20), (1.16, 1.22, 1.14)), .1); f.add(f.path([(0, .5, -.3), (0, .75, -1.1), (0, .85, -1.8)], [.95, .75, .25]), .3); [f.add(f.path([(s * .92, .0, .1), (s * .80, -.25, -.7), (s * .22, -.62, -1.28)], [.36, .34, .17]), .2) for s in (-1, 1)]
        f.cut(f.path([(0, -1.7, .14), (0, -.35, .10)], [.84, .80]), .08); f.cut(f.path([(0, -1.7, -.62), (0, -.25, -.55)], [.70, .66]), .08); f.cut(f.path([(0, -.3, -1.6), (0, .2, -3.0)], [.50, .5]), .1); f.add(E((0, -.72, -1.36), (.20, .14, .14)), .04); f.add(f.path([(0, -.74, -1.38), (-.20, -.90, -1.75)], [.07, .13]), .05); f.add(f.path([(0, -.74, -1.38), (.20, -.90, -1.72)], [.07, .13]), .05); v, q, _ = f.mesh(); return v, q
    v, f = geo('hscarf', go); obj('scarf', v, f, flat('hscarf', c, .9), parent=g)
def one63(par, k, mood, arms, hands, legs, rot, gaze, **kw):
    w = {**LOOK[k], **kw}; kid, cap, badge, sk, fat = (w.pop(q, 0) for q in ('kid', 'cap', 'badge', 'skirt', 'fat')); H = [(None if h is None else dict(h, dirt=0, lines=0), q) for h, q in hands]; bl = w.pop('bob', 0); w['hair'] = None if bl else w.get('hair'); w['belt'] = None
    g = londoner(par, mood, arms, H, legs, band=0, cuffs=0, buttons=1 if not sk else 0, headkw=dict(dirt=0, rot=rot, gaze=gaze), body=dict(sleeve=.90, skirt=sk), fat=fat, seed=len(k) + ord(k[0]) % 5, **w)
    if bl: bob(g, w['hcol'], bl)
    if kid: soften(g, kid)
    if sk and legs is LGS and k != 'judge': from vesna import skirt as _sk; _sk(par, w['cloth'], -9.3 if k == 'nonna' else -8.1, .46)
    if sk and legs and k not in ('judge',):
        o = [o for o in par.children if o.name.startswith('body')][-1]; n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = o.data.color_attributes[0]; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); cc = c[:, :3].copy(); pumps(v, cc, legs, w['hose'], (.05, .04, .045)); c[:, :3] = cc; o.data.vertices.foreach_set('co', v.ravel()); a.data.foreach_set('color', c.ravel()); o.data.update()
    if badge: b, f = ico(1, 3); [obj('epa', *(lambda v, f: (v + (s * 1.05, .1, -1.83), f))(*block((.62, .42, .10), 2, 6, .04, .01)), flat('gold', (.72, .50, .12), .3), parent=par) for s in (-1, 1)]
    if cap: C = flat('capg', cap); v, f = lathe([(1.0, 0), (1.06, .05), (1.06, .42), (1.34, .62), (1.30, .74), (.9, .86), (.001, .90)], 60); e = empty(g, (0, .08, .42), (-5, 0, 0)); obj('capt', np.array(v, float) * (1, 1.10, 1), f, C, parent=e); A, B = np.meshgrid(np.linspace(-1.0, 1.0, 30), np.linspace(0, 1, 8), indexing='ij'); rr = 1.0 + .50 * B * np.cos(A * 1.4).clip(0); obj('peak', *grid(np.sin(A) * rr, -np.cos(A) * rr * 1.10, .05 - .20 * B), C, parent=e)
    return g
def per(par, k, mood, arms=DN, hands=HDN, legs=LGS, rot=(0, 0, 0), gaze=(0, 0), **kw):
    """Somebody of 1963; feet at z = -10.4"""
    w = LK2[k]; g = one63(par, k, mood, arms, hands, legs, rot, gaze, **kw)
    if w.get('flat'): flatcap(g, w['flat'])
    if w.get('scarf'): headscarf(g, w['scarf'])
    if w.get('mous'): many(g, 'lockm', [tubes(np.array([[(s * .02, -.93, -.44), (s * .18, -.91, -.47), (s * .34, -.80, -.56)]]) + (0, 0, z), np.array([[.06, .07, .02]]), 6) for s in (-1, 1) for z in (0, -.05)], flat('lockmm', w['hcol']))
    if w.get('tie') or w.get('bands') or w.get('collar'):
        V = flat('shirt_', (.80, .77, .68)); q = [np.array([(s * .52, -.10, -1.62), (s * .30, -.50, -1.82), (0, -.72, -2.10)]) for s in (-1, 1)]; lines(par, q, .13, V, 7)
        if w.get('tie'): many(par, 'vest_', [(lambda v, f: (v @ np.array([(1, 0, 0), (0, 1, -.16), (0, .16, 1)]) + (0, -.80, -2.62), f))(*block((.52, .14, 1.15), 2, 8, .06, .01))], V); many(par, 'tie', [(lambda v, f: (v @ np.array([(1, 0, 0), (0, 1, -.16), (0, .16, 1)]) + (0, -.92, -2.66), f))(*block((.24, .08, 1.25), 2, 8, .03, .01))], flat('tie', w['tie']))
        if w.get('bands'): many(par, 'band', [(lambda v, f: (v @ np.array([(1, 0, 0), (0, 1, -.10), (0, .10, 1)]) + (s * .17, -.86, -2.35), f))(*block((.28, .07, 1.0), 2, 8, .03, .01)) for s in (-1, 1)], V)
    if w.get('apron'): X, Z = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(-9.0, -4.0, 30), indexing='ij'); a = X * 1.15; rr = 1.42 + .10 * np.sin(Z * 2); obj('apron', *grid(rr * np.sin(a), .1 - rr * np.cos(a) * 1.02, Z), flat('apron', (.56, .56, .50)), parent=par)
    if w.get('helmet'): v, f = lathe([(1.36, -.02), (1.38, .05), (1.14, .12), (1.10, .5), (.85, .85), (.4, 1.02), (.001, 1.06)], 50); e = empty(g, (0, .10, .36), (-4, 0, 0)); obj('helm', np.array(v, float) * (1, 1.1, 1), f, flat('helm', (.78, .74, .62), .5), parent=e)
    return g
def some(r, k, at, yaw, mood, arms=DN, hands=HDN, legs=LGS, rot=(0, 0, 0), gaze=(0, 0), lean=0, lift=0, s=1., **kw): e = empty(r, (at[0], at[1], at[2] + 10.45 * s + lift), (lean, 0, yaw)); e.scale = (s,) * 3; per(e, k, mood, arms, hands, legs, rot, gaze, **kw); return e
SITL = [((-.66, -2.6, -7.9), (0, -1, .8)), ((.66, -2.6, -7.9), (0, -1, .8))]
def sit(r, k, at, yaw, mood, arms, hands, rot=(0, 0, 0), gaze=(0, 0), lean=0, h=2.9, **kw): e = empty(r, (at[0], at[1], at[2] + h + 5.5), (lean, 0, yaw)); per(e, k, mood, arms, hands, SITL, rot, gaze, **kw); return e
# ---------------------------------------------------------------- the dam: crest at z = 30, half width 11.5 at the top
LS1, LS2, LS3 = np.array((.50, .46, .37)), np.array((.38, .35, .29)), np.array((.27, .255, .23)); GN1, GN2, GN3 = np.array((.15, .25, .095)), np.array((.23, .33, .12)), np.array((.10, .175, .085))
def hw(z): return 2.6 + 8.9 * np.clip(z / 30, 0, 1.2) ** .85
def dam(r, k=1.):
    def go():
        u = np.linspace(-1, 1, 520); z = np.linspace(0, 30, 520); U, Z = np.meshgrid(u, z, indexing='ij'); X = U * (hw(Z) + .8); Y = 5.5 * (1 - (X / 12.3) ** 2) - 2.2 * np.sin(Z / 30 * np.pi) * .55 + .05 * (30 - Z) - .6; gz = np.abs((Z / 2.15) % 1 - .5) > .455; ix = np.floor(X / 1.85 + .5); gx = np.abs((X / 1.85 + .5) % 1 - .5) > .46; c = np.where((gz | gx)[..., None], (.44, .42, .37), (.68, .65, .56)); op = (Z > 27.9) & (Z < 29.1) & (np.abs(X) < 6.4) & (np.abs((X / 1.28) % 1 - .5) < .34); c = np.where(op[..., None], (.045, .055, .075), c); st = noise3(np.stack([X.ravel() * 2.2, Y.ravel(), Z.ravel() * .16], 1), .5, 3).reshape(X.shape); c = np.where((st > .42)[..., None], c * .86, c); return *grid(X, Y, Z), c.reshape(-1, 3)
    v, f, c = geo('dam', go); obj('dam', v, f, vcol('dam', .95), c, parent=r); x = np.linspace(-12.3, 12.3, 60); y = 5.5 * (1 - (x / 12.3) ** 2) - .6; lines(r, [np.stack([x, y - .25, 0 * x + 30.1], 1)], .30, flat('crest', (.56, .53, .45)), 6); lines(r, [np.stack([x, y - .5, 0 * x + 30.85], 1)], .05, flat('rail_', (.24, .24, .25)), 5); lines(r, [np.array([(a, b - .5, 30.1), (a, b - .5, 30.85)]) for a, b in zip(x[::2], y[::2])], .04, flat('rail_', (.24, .24, .25)), 4)
def gorgeh(x, y):
    """Valley floor and walls. The gorge opens below the dam; behind it is the lake basin"""
    p = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); n = noise3(p, .13, 2).reshape(np.shape(x)); n2 = noise3(p, .42, 5).reshape(np.shape(x)); dn = np.maximum(0, -y - 1); w0 = 2.6 + .20 * dn + .0035 * dn ** 2 + np.where(y > 7, .25 * (y - 7), 0); a = np.maximum(0, np.abs(x + .6 * n * np.clip(dn / 8, 0, 1)) - w0); h = 30 * (a / 8.9) ** 1.12; top = 40 + 8 * n + 9 * np.clip((y - 10) / 40, 0, 1); h = np.where(h > top, top + .55 * (h - top) ** .82, h); return h + (1.5 * n2 * np.clip(h / 8, 0, 1)) * np.clip(np.abs(y) / 5, .15, 1) - .3
def gorgec(X, Y, Z, gr=34):
    p = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1); n = noise3(p, .10, 3).reshape(X.shape); n2 = noise3(p * (.3, .3, 1.6), .55, 8).reshape(X.shape); b = np.sin(Z * 1.35 + 2.4 * n + .05 * Y); c = np.where((b > .55)[..., None], LS3, np.where((b + .5 * n2 > -.15)[..., None], LS2, LS1)); g = (Z + 9 * n + 5 * n2 > gr) | ((Z < 2.4 + 1.2 * n) & (Y < -6)); q = np.where((n2 > .15)[..., None], GN2, np.where((n > -.1)[..., None], GN1, GN3)); return np.where(g[..., None], q, c)
def firs(r, L, name='firs', c=((.055, .15, .085), (.075, .20, .10), (.045, .12, .080))):
    """Many firs: (x, y, z, height). Three stacked cones, two greens"""
    V = []; R = np.random.RandomState(4); a = np.linspace(0, 2 * np.pi, 10)[:-1]; n = 9
    for i, (x, y, z, h) in enumerate(L):
        cc = np.array(c[i % 3])
        for k in range(3): z0, z1, rr = h * (.10 + .26 * k), h * (.52 + .24 * k), h * (.21 - .05 * k); v = np.concatenate([np.stack([rr * np.sin(a) * (1 + .12 * np.sin(a * 4 + i)), rr * np.cos(a), 0 * a + z0], 1), [(0, 0, z1)]]) + (x, y, z); f = np.array([(j, (j + 1) % n, n) for j in range(n)]); V.append((v, f, cc * (1 + .14 * k)))
    o = []; F_ = []; C = []; m = 0
    for v, f, cc in V: o.append(v); F_.append(f + m); m += len(v); C.append(np.tile(cc, (len(v), 1)))
    obj(name, np.concatenate(o), np.concatenate(F_), vcol('firs', .95), np.clip(np.concatenate(C), 0, 1), parent=r)
def gorge(r, lights=1, woods=1, gr=34, st=1):
    ground(r, gorgeh, lambda X, Y, Z: gorgec(X, Y, Z, gr), (-90, 90), (-95, 90), (620, 460), 'gorge', 1.0); R = np.random.RandomState(6); L = []
    for _ in range(1500):
        x, y = R.uniform(-70, 70), R.uniform(-80, 70); z = float(gorgeh(np.array(x), np.array(y)))
        if z > gr + 3 or (z < 2.5 and abs(x) > 6 and y < -14 and abs(x) > 14): L.append((x, y, z - .2, R.uniform(1.6, 3.2)))
    woods and firs(r, L[:900])
def stream(r, y0=-95, y1=-1): y = np.linspace(y0, y1, 60); x = .6 * np.sin(y * .2); A = np.stack([x - 1.1, y, 0 * y - .05], 1), np.stack([x + 1.1, y, 0 * y - .05], 1); v = np.concatenate(A); i = np.arange(59); obj('stream', v, np.stack([i, i + 60, i + 61, i + 1], 1), flat('stream', (.10, .28, .32), .4), parent=r)
# ---------------------------------------------------------------- the town
WL = ((.74, .62, .42), (.68, .50, .32), (.72, .68, .56), (.60, .42, .28), (.66, .60, .44), (.74, .56, .44))
def homes(r, L, lights=1, seed=2, out=0., roof=(.44, .12, .050), name='homes'):
    """Houses (x, y, z, width, depth, height, yaw); part of the windows lit"""
    R = np.random.RandomState(seed); B, W_ = [], []
    for i, (x, y, z, w, d, h, a) in enumerate(L):
        M = np.array(Matrix.Rotation(math.radians(a), 3, 'Z'))
        for v, f, c in house(w, d, h, WL[R.randint(6)], R.randint(99), 0, 1, 0, roof):
            v = np.array(v) @ M.T + (x, y, z); dark = np.allclose(np.array(c), (.035, .040, .055)); on = dark and lights and R.rand() > .30
            (W_ if on and R.rand() > out else B).append((v, f, c))
    v, f, c = joinc(B); obj(name, v, f, vcol('town', .95), c, smooth=False, parent=r)
    if W_: v, f, c = joinc(W_); lit(obj('glowin', v, f, glow(WARM, 1.0), smooth=False, parent=r))
def tower(par, at, s=1., c=(.66, .58, .43)):
    """A bell tower: square shaft, belfry with arches, pointed spire with a cross"""
    g = empty(par, at); g.scale = (s,) * 3; L = [(CUBE[0] * (4.6, 4.6, 26) + (0, 0, 13), CUBE[1], c)]; q = lambda sz, p, k: L.append((CUBE[0] * sz + p, CUBE[1], k)); dk = (.045, .050, .065); [q((5.3, 5.3, .6), (0, 0, z), np.array(c) * 1.12) for z in (8.5, 18.6, 26.2)]
    for sx, sy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
        for o in (-1.0, 1.0): q((1.15 if sy else .2, 1.15 if sx else .2, 3.6), (sx * 2.28 + (o if sy else 0), sy * 2.28 + (o if sx else 0), 22.2), dk)
        q((.55 if sy else .2, .55 if sx else .2, 1.5), (sx * 2.28, sy * 2.28, 13.5), dk)
    L.append((np.array([(-2.9, -2.9, 26.5), (2.9, -2.9, 26.5), (2.9, 2.9, 26.5), (-2.9, 2.9, 26.5), (0, 0, 37)], float), np.array([(0, 1, 4, 4), (1, 2, 4, 4), (2, 3, 4, 4), (3, 0, 4, 4)]), (.36, .10, .050))); q((.16, .16, 2.6), (0, 0, 38), (.20, .20, .22)); q((1.3, .16, .16), (0, 0, 38.4), (.20, .20, .22)); v, f, c_ = joinc(L); obj('tower', v, f, vcol('town', .95), c_, smooth=False, parent=g); return g
# ---------------------------------------------------------------- the lake and the mountain that slides. Dam at the far end (y = 60)
LAKE = ((.045, .17, .23), (.070, .26, .31), (.16, .42, .42)); ROCK = ((.56, .46, .32), (.47, .37, .25), (.36, .285, .20))
def tocS(x, y):   # the left side of the valley, falling to the lake at x = -6
    p = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); n = noise3(p, .07, 4).reshape(np.shape(x)); n2 = noise3(p, .25, 7).reshape(np.shape(x)); a = np.maximum(0, -6 - x); return .80 * a + 3.2 * n * np.clip(a / 12, 0, 1) + .8 * n2 * np.clip(a / 5, 0, 1) + .006 * np.maximum(0, a - 20) ** 1.9 - .5
def scarx(y): q = (np.asarray(y, float) - 32) / 27; return -11.0 - 26 * np.clip(1 - np.abs(q) ** 2.6, 0, 1) ** .7 * (1 - .24 * np.exp(-((q - .05) / .22) ** 2))      # upper edge of the slide, like a wide M
def inslide(x, y): return (x > scarx(y)) & (x < -5.5) & (np.abs(np.asarray(y) - 32) < 27)
def greens(X, Y, Z, s=.16, seed=3): n = noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), s, seed).reshape(X.shape); return np.where((n > .28)[..., None], (.34, .39, .13), np.where((n > -.12)[..., None], GN2, GN1))
def otherside(x, y): p = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); n = noise3(p, .07, 9).reshape(np.shape(x)); a = np.maximum(0, x - 15 - 3 * n); return 1.15 * a + 2.4 * n * np.clip(a / 9, 0, 1) - .5 + 2.2 * np.sin(a * .7 + n * 3) * np.clip(a / 9, 0, 1) * .4
def basin(r, scar=1, k=0., far=1, front=0):
    """The valley with the lake. scar: how deep the ground under the slide lies"""
    def hz(x, y):
        s = tocS(x, y); i = inslide(x, y); d = np.clip((x - scarx(y)) / 2.5, 0, 1) * np.clip((27 - np.abs(y - 32)) / 2.5, 0, 1); h = np.where(x < 4, s - np.where(i, 4.2 * d * scar, 0), otherside(x, y)); return np.where(y < -14, (h + 3) * (lambda q: q * q * (3 - 2 * q))(np.clip((y + 42) / 28, 0, 1)) - 3, h) if front else h
    def col(X, Y, Z):
        p = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1); n = noise3(p * (1, .25, 1), .5, 5).reshape(X.shape); g = greens(X, Y, Z); rk = np.where((n > .22)[..., None], ROCK[0], np.where((n > -.18)[..., None], ROCK[1], ROCK[2])); c = np.where((inslide(X, Y) & (scar > 0))[..., None], rk, g); rc = (X > 15) & (np.sin(Z * 1.1 + 2 * n) > .1); return np.where(rc[..., None], np.where((n > 0)[..., None], LS1, LS2), c)
    ground(r, hz, col, (-95, 75), (-44 if front else -22, 150), (560, 400), 'basin', 1.25); R = np.random.RandomState(8); L = []
    while len(L) < 620:
        x, y = R.uniform(-70, -8), R.uniform(-14, 130)
        if scar and inslide(x - .8, y): continue
        L.append((x, y, float(tocS(np.array(x), np.array(y))) - .2, R.uniform(1.8, 3.4)))
    firs(r, L); R = np.random.RandomState(9); firs(r, [(x, y, float(otherside(np.array(x), np.array(y))) - .2, R.uniform(1.6, 3.0)) for x, y in zip(R.uniform(24, 60, 260), R.uniform(-10, 130, 260))], 'firs2')
    if far: d = empty(r, (4.5, 66, -24.4), (0, 0, 0)); d.scale = (.82,) * 3; X = np.linspace(-13.5, 13.5, 60); y = -5.5 * (1 - (X / 12.3) ** 2) * .5; lines(d, [np.stack([X, y, 0 * X + 30.0], 1)], .75, flat('crest', (.66, .63, .54)), 7); peaks(r)
def peaks(r, y=165, h=(26, 46), c=((.30, .36, .40), (.44, .48, .47))):
    for j, (yy, cc, sd) in enumerate(((y + 20, c[1], 3), (y, c[0], 5))):
        R = np.random.RandomState(sd); x = np.linspace(-130, 130, 14); z = R.uniform(*h, 14) * (1 - .2 * (j == 1)); z[::2] *= .62; X = np.linspace(-130, 130, 300); Z = np.interp(X, x, z) + 1.6 * np.sin(X * .9) + 1.1 * np.sin(X * 2.3 + 1); obj('peak_', *grid(np.stack([X, X], 1), np.full((300, 2), yy), np.stack([0 * X - 20, Z], 1)), flat('pk%d' % j, cc), parent=r)
def slab_(r, k, tilt=0., drop=None):
    """The side of the mountain with its wood, k = how far it has slid (0 to 1)"""
    def go():
        x = np.linspace(-38, -5.5, 220); y = np.linspace(5, 59, 260); X, Y = np.meshgrid(x, y, indexing='ij'); Z = tocS(X, Y) + .12; v, f = grid(X, Y, Z); ok = inslide(X, Y).ravel()[f].all(1); g = greens(X, Y, Z); n = noise3(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1), .6, 2).reshape(X.shape); ed = (X - scarx(Y)) < .8 + .6 * n; g = np.where(ed[..., None], ROCK[1], g); return v, f[ok], g.reshape(-1, 3)
    v, f, c = geo('slab', go); dx, dz = 17 * k, -15.5 * k; p = v.copy(); cr = noise3(np.stack([v[:, 0], v[:, 1], 0 * v[:, 0]], 1), .22, 6); blk = np.floor(cr * 4) / 4; w = np.clip(k * 2.2, 0, 1); p[:, 2] += 1.9 * blk * w; p[:, 0] += 1.5 * blk * w + dx * (1 + .10 * np.clip((v[:, 0] + 22) / 16, -1, 1)); p[:, 2] += dz + 2.6 * k * np.clip((v[:, 0] + 16) / 10, 0, 1); obj('slab', p, f, vcol('slab', .95), c, parent=r)
    b = geo('slabtrees', lambda: [(x, y, h, a) for x, y, h, a in zip(*(lambda R: (R.uniform(-38, -7, 900), R.uniform(6, 58, 900), R.uniform(1.8, 3.4, 900), R.uniform(-1, 1, 900)))(np.random.RandomState(3))) if inslide(x - 1, y)][:330]); tree = cKDTree(v[:, :2]); I = tree.query(np.array([(x, y) for x, y, _, _ in b]))[1]; L = [(p[i, 0], p[i, 1], p[i, 2] - .2, h) for i, (_, _, h, _) in zip(I, b)]
    firs(r, L, 'firs3') if not tilt and k < .04 else leaning(r, L, [a for *_, a in b], tilt + 34 * k)
def leaning(r, L, A, deg):   # trees tilted every way
    n0 = set(bpy.data.objects); q = []
    firs(r, [(0, 0, 0, h) for *_, h in L], 'firs3'); o = [o for o in bpy.data.objects if o not in n0][0]; me = o.data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); m = n // len(L)
    for i, ((x, y, z, h), a) in enumerate(zip(L, A)): t = math.radians(deg * (.35 + .65 * abs(a)) * (1 if a > -.4 else -1)); b = a * 2.5; M = np.array(Matrix.Rotation(b, 3, 'X') @ Matrix.Rotation(t, 3, 'Y')); v[i * m:(i + 1) * m] = v[i * m:(i + 1) * m] @ np.array(Matrix.Rotation(t, 3, 'Y')).T + (x, y, z)
    me.vertices.foreach_set('co', v.ravel()); me.update()
def lake(r, t, lv=0., amp=.16, x=(-9, 19), y=(-22, 64), surge=None):
    """Flat water in bands of blue; surge(x, y) = extra height"""
    X, Y = np.meshgrid(np.linspace(*x, 220), y[0] + (y[1] - y[0]) * np.linspace(0, 1, 330) ** 1.25, indexing='ij'); p = np.stack([X.ravel() * .6, Y.ravel(), 0 * X.ravel() + t * .5], 1); n = noise3(p, .35, 3).reshape(X.shape); w = np.sin(Y * 1.5 + 2.2 * n + t * 1.6); Z = lv + amp * w; c = np.where((w > .72)[..., None], LAKE[2], np.where((w > -.1)[..., None], LAKE[1], LAKE[0]))
    if surge is not None: S = surge(X, Y); Z = Z + S; fo = (S > .62 * S.max()) & (np.sin(Y * 2.2 + 3 * n + X * .7) > -.2) if S.max() > 1 else np.zeros_like(S, bool); c = np.where(fo[..., None], FO, c)
    obj('lake', *grid(X, Y, Z), vcol('lake', .4), c.reshape(-1, 3), parent=r)
def foamballs(r, L, name='foam'): b, f = ico(1, 2); many(r, name, [(b * s * .62 * (1, 1, .85) + np.array(p), f) for p, s in L], flat('reedfoam', (.84, .84, .76), .9))
def leap(r, t, k, H_=13., fall=1.):
    """The water that jumps over the dam: k = 0 behind the crest, 1 = down in the gorge"""
    u = np.linspace(-1, 1, 150); s = np.linspace(0, 1, 210); U, S = np.meshgrid(u, s, indexing='ij'); n = noise3(np.stack([U.ravel() * 6, S.ravel() * 5 - t * 2.2, 0 * U.ravel() + t * .4], 1), .6, 2).reshape(U.shape); n2 = noise3(np.stack([U.ravel() * 14, S.ravel() * 9 - t * 3, 0 * U.ravel()], 1), .8, 5).reshape(U.shape); reach = (.16 + .96 * k) * (1 + .10 * noise3(np.stack([u * 5, 0 * u + t * .3, 0 * u], 1), .8, 4))[:, None]; q = S * reach
    py = np.interp(q, [0, .16, .30, .45, .62, .82, 1.1], [16, 7, 1.5, -5, -11, -16.5, -23]); up = np.clip(k * 4.2, 0, 1); pz = np.interp(q, [0, .16, .30, .45, .62, .82, 1.1], [29, 29 + H_ * .62 * up, 30.5 + H_ * up, 29.5 + H_ * .82 * up, 30 + H_ * .05 * up, 16, .5]); wd = np.interp(q, [0, .3, .6, .85, 1.1], [13.5, 13.0, 11.5, 9.0, 8.5]) ; X = U * wd * (1 + .07 * noise3(np.stack([S.ravel() * 9 - t * 1.5, np.sign(U.ravel()) * 3, 0 * S.ravel()], 1), .7, 9).reshape(U.shape)); Y = py + 2.6 * U ** 2 * -1 + 1.0 * n; Z = pz * (1 - .10 * U ** 2) + 1.6 * n + .6 * n2
    b = np.sin(U * 21 + 3.4 * n + 1.4 * np.sin(S * 7 - t * 4)); c = np.where((b > .62)[..., None], LAKE[2], np.where((b > -.2)[..., None], LAKE[1], LAKE[0])); ed = (S > 1 - .10 / (.3 + k)) | ((b > .80) & (n2 > -.1)) | (np.abs(U) > .95); c = np.where(ed[..., None], FO, c); obj('leap', *grid(X, Y, Z), vcol('leap', .5), c.reshape(-1, 3), parent=r); R = np.random.RandomState(4); L = []
    for i in range(1100):
        a = R.randint(0, 150); j = 209 - int(R.rand() ** 2.6 * 60); w = R.normal(0, 1, 3); L.append(((X[a, j] + .8 * w[0], Y[a, j] - .5 + .7 * w[1], max(.2, Z[a, j] + .8 * w[2])), R.uniform(.25, 1.15) * (1.15 if j > 196 else .45)))
    for i in range(150): ph = (R.rand() + t * .9) % 1; a = R.uniform(-12, 12); L.append(((a + 2 * (ph - .5), 1 - 15 * ph * R.uniform(.5, 1), 30 + H_ * up * (.95 + .5 * ph - 1.3 * ph * ph) + R.normal(0, 1)), R.uniform(.12, .5) * (1 - .5 * ph)))
    foamballs(r, L)
# ---------------------------------------------------------------- the bar
def bar(r, lamp=1.):
    pr(fog=None); world((.95, .78, .55), .55 * lamp + .08); light('SUN', (-7, -12, 13), (0, 0, 0), 2.7 * lamp + .15, (1, .88, .66), .05).parent = r; box(r, (0, 14, 10), (80, .6, 30), flat('bw', (.60, .43, .22)), 1, .03); box(r, (0, 13.6, 2.6), (80, .4, 6.0), flat('bw2', (.25, .115, .050)), 1, .03); box(r, (0, 13.5, 5.8), (80, .6, .4), flat('bw3', (.34, .165, .070)), 1, .03); X, Y = np.meshgrid(np.arange(-40, 40.1, .2), np.arange(-30, 14.1, .2), indexing='ij'); k = ((np.floor(X / 3) + np.floor(Y / 3)) % 2)[..., None]; obj('tiles', *grid(X, Y, 0 * X), vcol('tiles', .8), np.where(k > 0, (.52, .40, .25), (.40, .28, .17)).reshape(-1, 3), parent=r)
def telly(par, at, t, s=1., on=1.):
    """A television of 1963 on a shelf: a black-and-white football match, no club badges"""
    g = empty(par, at); g.scale = (s,) * 3; box(g, (0, .8, 0), (8.6, 4.2, 6.6), flat('tvw', (.30, .145, .060)), 2, .25); box(g, (-.9, -1.34, .1), (6.3, .2, 5.5), flat('tvb', (.10, .10, .11)), 2, .3); [(lambda v, f: obj('knob', np.array(v, float)[:, [0, 2, 1]] * (1, -1, 1) + (3.2, -1.3, z), f, flat('knob', (.66, .56, .34), .4), parent=g))(*lathe([(.001, .5), (.42, .5), (.45, .1), (.45, 0), (.001, 0)], 24)) for z in (1.7, .3)]; [box(g, (3.2, -1.36, -1.0 - .32 * i), (1.3, .1, .12), flat('tvb', (.10, .10, .11)), 1, .01) for i in range(5)]
    w, h = 5.5, 4.6; e = empty(g, (-.9, -1.46, .1)); G_ = lambda q: glow((round(q * on, 2),) * 2 + (round(q * .96 * on, 2),), 1.)
    def flat_(x0, x1, z0, z1, q, y): lit(obj('scr', np.array([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], float), np.array([(0, 1, 2, 3)]), G_(q), smooth=False, parent=e))
    flat_(-w / 2, w / 2, -h / 2, h / 2, .36, 0)
    if on < .3: return g
    pan = .5 * math.sin(t * .9); [flat_(-w / 2, w / 2, z, z + .33, .42, -.01) for z in np.arange(-h / 2, .5, .68)]; flat_(-w / 2, w / 2, .95, h / 2, .16, -.012); R = np.random.RandomState(2); b, f = ico(1, 2); many(e, 'scr_c', [(b * (.10, .01, .11) + (-w / 2 + .12 + .215 * i + .1 * (j % 2), -.02, 1.15 + .25 * j + .03 * math.sin(t * 6 + i * 2 + j)), f) for i in range(25) for j in range(5)], G_(.50)); flat_(-w / 2, w / 2, .90, .97, .80, -.03)
    for i, (x, z, q, sp) in enumerate(((-1.6, -.9, .88, 1.0), (-.3, -.3, .10, 1.2), (.7, -1.1, .88, .9), (1.8, -.2, .10, 1.1), (-2.2, .2, .88, .7))):
        ph = t * 9 * sp + i; x = x + .7 * math.sin(t * .8 * sp + i) + pan; x = max(-w / 2 + .3, min(w / 2 - .3, x)); s_ = .55 - .12 * z; a = .22 * math.sin(ph); m = G_(q); L = [np.array([(x, -.05, z + .55 * s_), (x + .05, -.05, z + 1.05 * s_)]), np.array([(x, -.05, z + .55 * s_), (x + a, -.05, z + .25 * s_), (x + 1.6 * a - .06, -.05, z)]), np.array([(x, -.05, z + .55 * s_), (x - a + .06, -.05, z + .27 * s_), (x - 1.6 * a - .06, -.05, z + .05 * max(0, math.cos(ph)))]), np.array([(x + .05, -.05, z + 1.0 * s_), (x - 1.2 * a, -.05, z + .74 * s_)]), np.array([(x + .05, -.05, z + 1.0 * s_), (x + 1.2 * a + .08, -.05, z + .76 * s_)])]; lit(lines(e, L, [[.13 * s_ * 1.5] * 2, [.10 * s_, .08 * s_, .05 * s_], [.10 * s_, .08 * s_, .05 * s_], [.05 * s_] * 2, [.05 * s_] * 2], m, 6, 'scr_p')); lit(obj('scr_h', b * (.12 * s_ * 1.3, .02, .14 * s_ * 1.3) + (x + .07, -.06, z + 1.25 * s_), f, G_(.62), parent=e))
    lit(obj('scr_b', b * .085 + (.1 + 1.1 * math.sin(t * 1.3), -.08, -1.0 + .55 * abs(math.sin(t * 3.1))), f, G_(1.0), parent=e)); [lit(lines(e, [np.array([(-w / 2, -.09, z), (w / 2, -.09, z)])], .012, G_(.14), 4, 'scr_l')) for z in np.arange(-h / 2 + .2, h / 2, .46)]; return g
def glass(par, at, wine=.6, s=1.): g = empty(par, at); g.scale = (s,) * 3; v, f = lathe([(.001, 0), (.30, 0), (.38, 1.1), (.34, 1.1), (.27, .06), (.001, .06)], 24); obj('glass', np.array(v), f, flat('gls', (.62, .68, .62), .2), parent=g); v, f = lathe([(.001, 1.0), (.345, 1.0), (.37, .95), (.33, .3)], 24); obj('wine', np.array(v) * (1.06, 1.06, .96), f, flat('wine', (.36, .030, .045), .3), parent=g)
def bottle(par, at, c=(.060, .14, .070), s=1.): v, f = lathe([(.001, 0), (.45, 0), (.47, .2), (.47, 1.7), (.20, 2.4), (.17, 3.1), (.21, 3.15), (.20, 3.3), (.001, 3.3)], 26); g = empty(par, at); g.scale = (s,) * 3; obj('bottle', np.array(v), f, flat('btl%s' % (c,), c, .3), parent=g); v, f = lathe([(.485, .5), (.485, 1.35)], 26); obj('label', np.array(v), f, flat('lbl', (.74, .68, .50)), parent=g)
def rtable(par, at, h=5.0, R_=3.0): g = empty(par, at); v, f = lathe([(.001, h), (R_, h), (R_, h - .28), (.001, h - .28)], 60); obj('ttop', np.array(v), f, flat('ttop', (.50, .29, .115)), parent=g); beam(g, (0, 0, .2), (0, 0, h - .2), .5, m=flat('tleg', (.17, .085, .040)), n=8); v, f = lathe([(.001, .3), (1.5, .2), (1.6, 0), (.001, 0)], 40); obj('tfoot', np.array(v), f, flat('tleg', (.17, .085, .040)), parent=g); return g
def phone(par, at, off=1):   # a black wall telephone with a dial
    g = empty(par, at); box(g, (0, 0, 0), (2.0, .9, 2.7), flat('bake', (.040, .040, .050), .3), 2, .25); v, f = lathe([(.001, .12), (.70, .12), (.74, 0), (.001, 0)], 40); obj('dial', np.array(v, float)[:, [0, 2, 1]] * (1, -1, 1) + (0, -.45, -.25), f, flat('dial', (.66, .63, .54)), parent=g); b, f = ico(1, 2); many(g, 'hole', [(b * (.10, .05, .10) + (.47 * math.sin(a), -.58, -.25 + .47 * math.cos(a)), f) for a in np.linspace(.5, 5.4, 10)], flat('bake', (.040, .040, .050), .3)); [box(g, (s * .75, -.25, 1.5), (.35, .7, .5), flat('bake', (.040, .040, .050), .3), 1, .08) for s in (-1, 1)]; return g
def handset(par, at, rot=(0, 0, 0)): e = empty(par, at, rot); q = np.linspace(-1, 1, 12); lines(e, [np.stack([0 * q, -.30 * (1 - q ** 2) , q * .78], 1)], .15, flat('bake', (.040, .040, .050), .3), 8); v, f = ico(1, 3); [obj('cup', v * (.27, .30, .24) + (0, .14, s * .82), f, flat('bake', (.040, .040, .050), .3), parent=e) for s in (-1, 1)]; return e
def typewriter(par, at, t, s=1.):
    g = empty(par, at); g.scale = (s,) * 3; C, K_ = flat('tw', (.15, .25, .24), .5), flat('twk', (.045, .045, .055), .4); V = np.array([(-2.4, -2.2, .2), (2.4, -2.2, .2), (2.4, 2, .2), (-2.4, 2, .2), (-2.3, -2.0, .7), (2.3, -2.0, .7), (2.2, 1.8, 2.3), (-2.2, 1.8, 2.3)], float); obj('twb', V, np.array([(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]), C, smooth=False, parent=g); R = np.random.RandomState(int(t * 9)); hit = R.randint(0, 40); L = []; b, f = lathe([(.001, .12), (.17, .12), (.19, 0), (.001, 0)], 14); b = np.array(b, float)
    for j in range(4):
        for i in range(10): L.append((b + (-1.9 + .42 * i + .12 * j, 1.0 * -1 - .9 + .46 * j, .86 + .20 * j - (.14 if j * 10 + i == hit else 0)), f))
    many(g, 'keys', L, flat('keyw', (.70, .67, .56))); v, f = lathe([(.001, -2.7), (.42, -2.7), (.42, 2.7), (.001, 2.7)], 30); obj('roll', np.array(v, float)[:, [2, 1, 0]] + (0, 1.5, 2.7), f, K_, parent=g); X, Z = np.meshgrid(np.linspace(-1.75, 1.75, 8), np.linspace(0, 1, 14), indexing='ij'); obj('sheet', *grid(X, 1.95 + .5 * Z, 2.6 + 3.0 * Z), flat('sheetw', (.82, .78, .66)), parent=g); R = np.random.RandomState(5); many(g, 'typ', [(CUBE[0] * (w, .03, .09) + (-1.4 + w / 2, 1.90 + .5 * q - .02, 2.6 + 3.0 * q), CUBE[1]) for q, w in zip(np.linspace(.30, .88, 7), R.uniform(1.6, 2.8, 7))], flat('ink_', (.10, .10, .13))); return g
def clock(par, at, h, m, s=1.): g = empty(par, at); g.scale = (s,) * 3; v, f = lathe([(.001, .3), (1.9, .3), (2.0, .38), (2.25, .34), (2.3, 0), (.001, 0)], 60); obj('clk', np.array(v, float)[:, [0, 2, 1]] * (1, -1, 1), f, flat('clk', (.28, .13, .055)), parent=g); v, f = lathe([(.001, .40), (1.88, .40)], 60); obj('face_', np.array(v, float)[:, [0, 2, 1]] * (1, -1, 1), f, flat('clkf', (.82, .78, .64)), parent=g); D = flat('bake', (.040, .040, .050), .3); d = lambda a, r0, r1, w: lines(g, [np.array([(r0 * math.sin(a), -.50, r0 * math.cos(a)), (r1 * math.sin(a), -.50, r1 * math.cos(a))])], w, D, 5); [d(i * math.pi / 6, 1.5 if i % 3 else 1.35, 1.75, .05 if i % 3 else .08) for i in range(12)]; d((h % 12 + m / 60) * math.pi / 6, -.2, 1.0, .09); d(m * math.pi / 30, -.25, 1.5, .065); return g
