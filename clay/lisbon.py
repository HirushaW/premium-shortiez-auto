"""Kit for Lisbon, 1 November 1755, made for wood.py: people in the clothes of the 1750s (three-cornered hats, wigs, long coats, gowns, linen caps), the empty river bed with old wrecks and lost cargo, the stone quay, a street that shakes and splits, a church full of people and candles, flames, riders, ten houses of which eight fall, a parish priest's question sheet, a seismograph, the new houses and the wooden cage that soldiers stamped around."""
from beach import *; import beach
SKL = (.62, .39, .27); WIG = (.62, .58, .50); MUD = np.array((.27, .195, .125)); MUD2 = np.array((.20, .145, .098)); POOL = np.array((.20, .30, .32)); LINC = (.78, .73, .60)
SM = [(0, (.80, .62, .42)), (.3, (.60, .58, .50)), (.65, (.24, .38, .46)), (1, (.075, .18, .30))]; SMK = [(0, (.74, .42, .22)), (.28, (.52, .36, .27)), (.62, (.24, .24, .27)), (1, (.07, .10, .16))]; NFIRE = [(0, (.62, .20, .055)), (.28, (.34, .10, .050)), (.6, (.10, .050, .065)), (1, (.018, .022, .050))]
def M_(c, r=.8): return flat('li', c, r)
LK = dict(
 gent=dict(cloth=(.085, .17, .30), hose=(.10, .13, .20), sock=LINC, hcol=WIG, hair=(1.0, .14, .034, 1500), hat=(.030, .030, .042), who=dict(age=.45, nose=1.1, jaw=1.0), coat=1),
 red=dict(cloth=(.46, .060, .040), hose=(.16, .12, .09), sock=LINC, hcol=(.10, .055, .025), hair=(1.0, .13, .034, 1500), hat=(.030, .030, .042), who=dict(age=.2, nose=.95, jaw=1.05), coat=1),
 old=dict(cloth=(.27, .20, .12), hose=(.13, .10, .08), sock=(.50, .46, .38), hcol=(.52, .50, .46), hair=(.8, .14, .034, 1000), who=dict(age=1.0, nose=1.2), coat=1),
 work=dict(cloth=(.66, .60, .46), hose=(.10, .16, .20), sock=(.50, .46, .38), hcol=(.030, .020, .014), hair=(.5, .14, .034, 1500), brd=(.14, 700), who=dict(age=.25, nose=1.0, nosew=1.1)),
 wife=dict(cloth=(.50, .13, .055), skirt=(.17, .25, .28), mob=1, bob=1.5, hcol=(.19, .095, .035), soft=.6, who=dict(age=.1, nose=.82, nosew=.88, brow=.65, jaw=.9)),
 maid=dict(cloth=(.11, .27, .25), skirt=(.58, .40, .14), mob=1, bob=1.6, hcol=(.040, .024, .014), soft=.7, skin=(.56, .34, .225), who=dict(age=-.05, nose=.78, nosew=.9, brow=.6, jaw=.88)),
 nan=dict(cloth=(.12, .11, .15), skirt=(.12, .11, .15), mob=1, bob=1.1, hcol=(.46, .44, .40), soft=.3, who=dict(age=1.0, nose=1.0, brow=.8)),
 boy=dict(cloth=(.24, .32, .16), hose=(.17, .13, .09), sock=LINC, hcol=(.060, .032, .016), hair=(.55, .14, .034, 1400), soft=1.2, who=dict(age=-.3, nose=.64, nosew=.8, brow=.5, jaw=.84)),
 priest=dict(cloth=(.050, .048, .060), skirt=(.050, .048, .060), hcol=(.34, .32, .29), hair=(.4, .13, .034, 1000), who=dict(age=.7, nose=1.05), bands=1),
 mini=dict(cloth=(.30, .050, .065), hose=(.05, .05, .06), sock=LINC, hcol=(.66, .62, .55), hair=(1.9, .17, .040, 2200), who=dict(age=.5, nose=1.15, jaw=1.1, chin=1.1), coat=1, bands=1),
 sold=dict(cloth=(.070, .13, .29), hose=LINC, sock=(.05, .05, .06), hcol=WIG, hair=(.5, .14, .034, 1300), hat=(.030, .030, .042), who=dict(age=.2, nose=1.0, jaw=1.05), coat=1, belts=1))
def tricorn(g, c=(.030, .030, .042)):
    def go():
        A, Q = np.meshgrid(np.linspace(0, 2 * np.pi, 121), np.linspace(0, 1, 16), indexing='ij'); up = (.5 - .5 * np.cos(3 * A)) ** .8; rr = 1.02 + Q * (.98 - .62 * up); z = Q ** 1.1 * (.16 + .74 * up); b = grid(rr * np.sin(A), -rr * np.cos(A) * 1.1, z); return b, (np.stack([rr[:, -1] * np.sin(A[:, -1]), -rr[:, -1] * np.cos(A[:, -1]) * 1.1, z[:, -1]], 1))
    (v, f), rim = geo('tricorn', go); e = empty(g, (0, .12, .50), (-5, 0, 0)); C = flat('tri', c, .9); obj('brim', np.array(v), f, C, parent=e); v, f = lathe([(1.03, -.02), (1.05, .10), (1.0, .55), (.80, .82), (.4, .92), (.001, .94)], 60); obj('crown', np.array(v, float) * (1, 1.1, 1), f, C, parent=e); lines(e, [rim], .050, flat('trim', (.66, .50, .20)), 6); return e
def mobcap(g):
    def go():
        A, Q = np.meshgrid(np.linspace(0, 2 * np.pi, 145), np.linspace(0, 1, 34), indexing='ij'); fr = np.clip((.20 - Q) / .20, 0, 1); rr = np.where(Q < .2, 1.10 + .36 * fr, 1.10 + .24 * np.sin(np.pi * np.clip((Q - .2) / .8, 0, 1) * .55 + .0)) * np.where(Q > .2, np.sqrt(np.clip(1 - ((Q - .2) / .8) ** 2.35, 0, 1)), 1); z = np.where(Q < .2, .30 - .34 * fr + .07 * fr * np.sin(A * 22), .30 + 1.06 * np.clip((Q - .2) / .8, 0, 1)); rr = rr + .05 * fr * np.cos(A * 22); return grid(rr * np.sin(A), .16 - rr * np.cos(A) * 1.08, z)
    v, f = geo('mobcap', go); e = empty(g, (0, .02, .10), (-16, 0, 0)); obj('mob', np.array(v), f, flat('mob', (.80, .76, .66), .9), parent=e); a = np.linspace(0, 2 * np.pi, 70); lines(e, [np.stack([1.13 * np.sin(a), .16 - 1.13 * 1.08 * np.cos(a), 0 * a + .33], 1)], .060, flat('rib', (.17, .25, .28)), 6)
def lis(par, k, mood, arms=DN, hands=HDN, legs=LGS, rot=(0, 0, 0), gaze=(0, 0), **kw):
    w = {**LK[k], **kw}; ht, soft, bands, belts, sock, coat, cf = (w.pop(q, 0) for q in ('hat', 'soft', 'bands', 'belts', 'sock', 'coat', 'coif')); mb, bl = w.pop('mob', 0), w.pop('bob', 0); w.setdefault('skin', SKL); w.update(hair=None) if bl else None; H = [(None if h is None else dict(h, dirt=0, lines=0), q) for h, q in hands]; lg = [((-.5, 0, -10.2), (0, -1, 0)), ((.5, 0, -10.2), (0, -1, 0))] if w.get('skirt') else legs
    g = londoner(par, mood, arms, H, lg, band=0, cuffs=1 if k not in ('work', 'priest') else 0, buttons=1 if coat else 0, belt=None, coif=cf, headkw=dict(dirt=0, rot=rot, gaze=gaze), body=dict(sleeve=.88, skirt=1 if coat else 0), seed=len(k) + ord(k[0]) % 5, **w)
    if bl: bob(g, w['hcol'], bl)
    if mb: mobcap(g)
    if soft: soften(g, soft)
    if sock:
        o = [o for o in par.children if o.name.startswith('body')][-1]; n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = o.data.color_attributes[0]; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4)
        for s, (an, hint) in zip((-1, 1), lg):
            an = np.array(an, float); kn = P.elbow(np.array([s * .55, .12, -5.0]), an, hint, 2.75, 2.65); u = an - kn; L = np.linalg.norm(u); u = u / L; q = (v - kn) @ u; d = np.linalg.norm(v - kn - u * np.clip(q, 0, L)[:, None], axis=1); m = (d < .72) & (q > .25) & (c[:, 0] > 0) & (np.linalg.norm(v - an, axis=1) > .95); c[m, :3] = sock
        a.data.foreach_set('color', c.ravel())
    if k == 'sold' or ht: tricorn(g, ht or (.03, .03, .042))
    if belts: lines(par, [np.array([(s * 1.02, -.50, -1.95), (s * .55, -.98, -2.9), (-s * .25, -1.06, -3.8), (-s * .95, -.72, -4.6)]) for s in (-1, 1)], .15, flat('xbelt', LINC), 6)
    if bands: b = [(lambda v, f: (v @ np.array([(1, 0, 0), (0, 1, -.10), (0, .10, 1)]) + (s * .17, -.82, -2.25), f))(*block((.28, .07, .85), 2, 8, .03, .01)) for s in (-1, 1)]; many(par, 'bands', b, flat('band', LINC))
    return g
def man(r, k, at, yaw, mood, arms=DN, hands=HDN, legs=LGS, rot=(0, 0, 0), gaze=(0, 0), lean=0, lift=0, s=1., **kw): e = empty(r, (at[0], at[1], at[2] + 10.55 * s + lift), (lean, 0, yaw)); e.scale = (s,) * 3; lis(e, k, mood, arms, hands, legs, rot, gaze, **kw); return e
# ---------------------------------------------------------------- the river without water
def mudz(x, y): p = np.stack([np.ravel(x), np.ravel(y) * .7, 0 * np.ravel(x)], 1); return (-6.2 - .012 * np.maximum(0, np.ravel(y) - 10) + .55 * noise3(p, .11, 3) + .16 * noise3(p, .5, 4)).reshape(np.shape(x))
def riverbed(r, t=0, y1=150, wet=.20):
    def col(X, Y, Z):
        p = np.stack([X.ravel(), Y.ravel() * .7, 0 * X.ravel()], 1); n = noise3(p, .11, 3); m = noise3(p, .6, 9); rp = np.sin(Y.ravel() * 1.5 + 2.2 * noise3(p, .25, 7)); return np.where((n < -wet)[:, None], np.where((m > .25)[:, None], POOL * 1.5, POOL), np.where((rp > .62)[:, None], MUD * 1.28, np.where((m > -.1)[:, None], MUD, MUD2)))
    return ground(r, mudz, col, (-95, 95), (3.5, y1), (560, 520), 'mud', 1.5)
def farbank(r, y=205, z=-7, c=((.27, .36, .36), (.38, .45, .42)), h=(9, 13)):
    for i, (k, hh) in enumerate(zip(c, h)): x = np.linspace(-190, 190, 300); top = z + hh * (.62 + .22 * np.sin(x * .031 + i * 2) + .12 * np.sin(x * .083 + i) + .05 * np.sin(x * .21)); yy = y + 4 * i; v, f = grid(np.stack([x, x], 1), np.full((300, 2), float(yy)), np.stack([0 * x + z - 12, top], 1)); lit(obj('bank', v, f, glow(k, 1.0), parent=r))
def quayside(r, y=3.6, t=0, posts=(-9, 9), y0=-40, x=(-60, 60)):
    def col(X, Y, Z): e, i, i2 = courses(X.ravel(), Y.ravel(), 2.3, 3.9, 5, .12); return np.where((e < .30)[:, None], (.20, .175, .145), np.array((.52, .44, .31)) * (.80 + .36 * np.asarray(i))[:, None])
    ground(r, lambda a, b: 0 * a, col, x, (y0, y), (700, 300), 'quay', 1.0); box(r, (0, y, -.35), (x[1] - x[0], 2.0, 1.1), flat('edge', (.60, .52, .38)), 2, .12); box(r, (0, y - .5, -6), (x[1] - x[0], 2.0, 11), flat('qwall', (.33, .28, .20)), 2, .1)
    for p in posts: v, f = lathe([(.001, 0), (.62, 0), (.55, .3), (.50, 1.7), (.72, 2.0), (.70, 2.5), (.3, 2.75), (.001, 2.78)], 30); obj('post', np.array(v) + (p, y - 1.4, 0), f, flat('post', (.060, .066, .085)), parent=r)
def wreck(r, at, yaw=0, s=1., heel=24, seed=1, L=26):
    """A hull that has lain on the bottom for years: keel, ribs, a few planks, weed"""
    g = empty(r, at, (heel, 4, yaw)); g.scale = (s,) * 3; R = np.random.RandomState(seed); D = (.13, .095, .068); W = flat('wr', D); W2 = flat('wr2', (.19, .145, .095)); G = flat('weed', (.12, .20, .085)); X = np.linspace(-L / 2 + 1.5, L / 2 - 1.5, 13)
    bw = lambda x: 4.3 * (1 - abs(2 * x / L) ** 2.3) ** .6 + .25; hh = lambda x: 6.3 + 1.8 * abs(2 * x / L) ** 2; rib = lambda x, a, k=1.: np.array((x + .0 * a, bw(x) * np.sign(a) * abs(a) ** .55, hh(x) * abs(a) ** 2.1 * k)); beam(g, (-L / 2, 0, 0), (L / 2, 0, 0), .85, m=W, n=14)
    lines(g, [np.array([(-L / 2, 0, 0), (-L / 2 - 1.3, 0, 3), (-L / 2 - 2.2, 0, 7.5), (-L / 2 - 2.4, 0, 10)]), np.array([(L / 2, 0, 0), (L / 2 + .5, 0, 4), (L / 2 + .7, 0, 7.4)])], .42, W, 7)
    P_ = []
    for x in X:
        for sd in (-1, 1): e = R.uniform(.55, 1.0); P_.append(np.stack([rib(x, sd * q) for q in np.linspace(.0, e, 14)]))
    lines(g, P_, .28, W2, 6); Q = []
    for sd, a0 in ((1, .40), (1, .52), (1, .63), (1, .74), (-1, .42), (-1, .56), (1, .84), (-1, .70)):
        i, j = sorted(R.choice(13, 2, False)); i, j = (i, min(12, max(j, i + 5))); Q.append(np.stack([rib(x, sd * a0) * (1, 1.05, 1) for x in np.linspace(X[max(0, min(i, 7))], X[j], 16)]))
    lines(g, Q, .36, W, 4); lines(g, [np.stack([rib(x, sd * q) + np.array((.0, 0, -d * (1.2 + R.rand()))) for d in np.linspace(0, 1, 5)]) for x in X[::2] for sd, q in ((1, .8), (-1, .75))], .13, G, 4); return g
def barrel(r, at, rot=(90, 0, 20), s=1., c=(.33, .20, .095)):
    e = empty(r, at, rot); e.scale = (s,) * 3; v, f = lathe([(.001, 0), (1.0, 0), (1.25, .9), (1.33, 1.6), (1.25, 2.3), (1.0, 3.2), (.001, 3.2)], 36); obj('barrel', np.array(v), f, flat('brl', c), parent=e); [obj('hoop', *(lambda v, f: (np.array(v), f))(*lathe([(q, z), (q + .06, z + .02), (q + .06, z + .26), (q, z + .28)], 36)), flat('hoop', (.060, .060, .070)), parent=e) for q, z in ((1.10, .45), (1.10, 2.45))]; return e
def anchor(r, at, rot=(62, 0, 24), s=1.):
    e = empty(r, at, rot); e.scale = (s,) * 3; a = np.linspace(-1.15, 1.15, 24); I = flat('anc', (.075, .070, .078)); beam(e, (0, 0, 0), (0, 0, 8), .42, m=I, n=10); lines(e, [np.stack([3.4 * np.sin(a), 0 * a, 3.4 - 3.4 * np.cos(a)], 1)], .34, I, 8); beam(e, (-2.4, 0, 7.0), (2.4, 0, 7.0), .55, m=flat('stock', (.24, .16, .09)), n=8); q = np.linspace(0, 2 * np.pi, 24); lines(e, [np.stack([.7 * np.cos(q), 0 * q, 8.7 + .7 * np.sin(q)], 1)], .13, I, 6); [obj('fluke', np.array([(s_ * 3.1, -.6, 1.6), (s_ * 3.1, .6, 1.6), (s_ * 2.6, 0, 3.0), (s_ * 3.3, 0, 2.1)], float), np.array([(0, 1, 2), (0, 3, 1), (0, 2, 3), (1, 3, 2)]), I, parent=e) for s_ in (-1, 1)]
def lying(r, at, yaw, heel, s, seed=0): e = empty(r, at, (heel, 0, yaw)); ship(e, (0, 0, 0), s, 0, seed); return e
def hulls(r):
    lying(r, (-24, 62, -6.6), 12, 24, 1.15, 0); lying(r, (27, 78, -6.9), -14, -22, 1.1, 1); wreck(r, (8, 40, -7.2), 14, 1.0, 20, 1); wreck(r, (-9, 96, -7.8), -24, 1.0, -22, 4); [barrel(r, q, a) for q, a in (((-10, 22, -5.4), (90, 0, 40)), ((-6.4, 26, -5.4), (90, 0, -24)), ((15, 19, -5.2), (76, 0, 10)))]; anchor(r, (-16, 36, -7.0), (58, 0, 30), 1.0)
# ---------------------------------------------------------------- fire
def flames(r, L, t, lit_=1):
    """L = [(x, y, z, height)]; tongues that lick upwards, red outside and yellow inside"""
    A = {0: [], 1: [], 2: []}; R = np.random.RandomState(3)
    for i, (x, y, z, h) in enumerate(L):
        for j in range(5):
            a, b_ = R.rand(2); k = (t * (1.5 + .7 * a) + b_ + j * .2) % 1; hh = h * (.50 + .6 * math.sin(np.pi * min(1, k * 1.15 + .1)) ** .8) * (1 - .12 * j); w = h * .24 * (1 - .10 * j); q = np.linspace(0, 1, 14); rr = w * np.sin(np.pi * np.clip(q * .80 + .20, 0, 1)) ** .9 * (1 - q * .25); c = x + (j - 2) * h * .19 + .22 * h * q ** 1.6 * np.sin(t * 7 + i * 2 + j + q * 4)
            for m, (sw, sh, dy) in enumerate(((1, 1, 0), (.62, .70, -.25), (.30, .42, -.5))): U, B = np.meshgrid(np.linspace(0, 2 * np.pi, 11), np.arange(14), indexing='ij'); A[m].append(grid(x + (c[B] - x) + rr[B] * sw * np.cos(U), y + dy * w * 2 + rr[B] * sw * .55 * np.sin(U) + j * .05, z + hh * sh * q[B]))
    for m, c in enumerate(((.74, .15, .030), (.90, .42, .060), (.96, .78, .30))): lit(many(r, 'fl%d' % m, A[m], glow(c, 1.0)))
def embers(r, t, n=160, box_=((-40, 40), (30, 70), (0, 50)), s=.16): ashfall(r, -t, n, box_, 7, s, (.95, .50, .10), 5)
def burning(r, t, seed=1, n=22, y=46, x=(-44, 44), h=(3.5, 8.0), rows=5): R = np.random.RandomState(seed); flames(r, [(R.uniform(*x), y - 3.4 + 6.4 * j, 1.2 + 2.6 * j + R.uniform(1.5, 7), R.uniform(*h)) for j in R.randint(0, rows, n)], t)
def cityfire(r, t, hot=1., s=1.): [smoke(r, t * 1.5 + i, 24, 1.0 * s, (x, y, 16), c, 52, .8) for i, (x, y, c) in enumerate(((-26, 70, (.20, .17, .17)), (6, 76, (.26, .22, .21)), (30, 72, (.17, .15, .16))))]
# ---------------------------------------------------------------- the street that shakes
def quake(r, u, w=0., tilt=1., seed=6, y1=74):
    """w = width of the crack; u = seconds; tilt = how far the walls lean"""
    R = np.random.RandomState(seed); L = []
    for sd in (-1, 1):
        y = -10.
        while y < y1:
            W_ = R.uniform(8, 11.5); h = R.uniform(13, 19); H = house(W_, 9, h, WALLS[R.randint(6)], R.randint(99), 0, 1, 0); ph = R.rand() * 6; a = tilt * (.030 * math.sin(u * 17 + ph) + R.uniform(.0, .17) * ss(.5, 3.0, u))
            for v, f, c in H:
                z = v[:, 2]; L.append((np.stack([sd * (14.2 + v[:, 1]) - sd * a * z, y + W_ / 2 + v[:, 0] + .03 * tilt * math.sin(u * 14 + ph) * z, z * math.cos(a)], 1), f, c))
            y += W_ + .3
    v, f, c = joinc(L); obj('town', v, f, vcol('town', .95), c, parent=r); cx = lambda y: 1.6 * np.sin(y * .16) + .9 * np.sin(y * .47 + 1) + .5 * np.sin(y * 1.3)
    def zz(x, y): d = np.abs(x - cx(y)) - .5 * w * np.clip(1.15 - y / 70, .15, 1); return np.where(d < 0, -9 * np.clip(-d / .25, 0, 1), .25 * w * .3 * np.exp(-d * .8))
    def col(X, Y, Z): e, i, i2 = courses(X.ravel(), Y.ravel(), 1.3, 1.9, 5, .12); k = np.where((e < .4)[:, None], np.array((.17, .15, .13)), np.array((.46, .41, .34)) * (.8 + .35 * np.asarray(i))[:, None]); return np.where((Z.ravel() < -.2)[:, None], np.where((Z.ravel() < -3)[:, None], (.018, .014, .016), (.17, .105, .065)), k)
    ground(r, zz, col, (-10.5, 10.5), (-16, 92), (520, 520), 'str', 1.3)
def falling(r, u, n=60, seed=2, x=(-10, 10), y=(-4, 45), h=19, every=2.2):
    R = np.random.RandomState(seed); L = []
    for i in range(n):
        a = R.rand(9); q = (u + a[0] * every) % every; z = h * (.7 + .4 * a[1]) - 11 * q * q; sd = -1 if a[2] < .5 else 1; X = sd * (9.6 - 3.6 * q * a[3]); z = max(z, .3); s_ = .35 + .75 * a[4] ** 2; an = a[5] * 6 + q * 5 * (z > .3); v = CUBE[0] * (s_ * 1.5, s_, s_ * .6); ca, sa = math.cos(an), math.sin(an); v = v @ np.array([(ca, 0, sa), (0, 1, 0), (-sa, 0, ca)]) @ np.array([(1, 0, 0), (0, ca, sa), (0, -sa, ca)]); L.append((v + (X, y[0] + (y[1] - y[0]) * a[6], z), CUBE[1], np.array(TILE if a[7] < .5 else (.60, .50, .36))))
    v, f, c = joinc(L); obj('fall', v, f, vcol('town', .95), c, parent=r)
def dust(r, t, L, c=(.74, .63, .46), s=1.):
    """Low rolling dust: L = [(x, y, z, size)]"""
    b, f = ico(1, 4); O = []; R = np.random.RandomState(8); L = [(x + q * (a[0] - .5) * 2.3, y + q * (a[1] - .5) * 1.4, z + q * .75 * a[2] * (1 - abs(2 * a[0] - 1)), q * (.30 + .32 * a[3])) for x, y, z, q in L for a in R.rand(7, 4)]
    for i, (x, y, z, q) in enumerate(L): p = b * 1.6 + (i, .5 * t, -.4 * t); v = b * (1 + .30 * np.abs(noise3(p, 1.2, i % 5)) + .10 * noise3(p, 3, 2))[:, None]; O.append((v * (q * 1.25 * s, q * s, q * .85 * s) + (x, y, z), f, np.array(c) * (.88 + .24 * ((i * 7) % 5) / 5)))
    v, f, c = joinc(O); obj('dust', v, f, vcol('plume', 1), c, parent=r)
# ---------------------------------------------------------------- the church
GOLD = (.66, .44, .11)
def altar_(r, t, w, ST):
    box(r, (0, 56, 20), (34, 1, 44), flat('apse', (.34, .22, .15)), 1, .02); G = flat('gold', GOLD); G2 = flat('gold2', (.46, .28, .070)); box(r, (0, 54.6, 13), (17, 1.2, 24), G2, 2, .1); box(r, (0, 53.8, 13), (8.6, .8, 17), flat('nic', (.26, .040, .035)), 2, .1); [beam(r, (x, 53.2, 2), (x, 53.2, 23), 1.1, m=G, n=10) for x in (-7.2, -5, 5, 7.2)]; q = np.linspace(0, np.pi, 30); lines(r, [np.stack([k * np.cos(q), 0 * q + 53.0, 23 + k * .55 * np.sin(q)], 1) for k in (8.2, 6.6, 5)], .42, G, 7); beam(r, (0, 52.6, 9), (0, 52.6, 19.5), .55, m=G, n=8); beam(r, (-2.6, 52.6, 16.4), (2.6, 52.6, 16.4), .55, m=G, n=8)
    [box(r, (0, 47 + 1.2 * i, .5 + i * .8), (22 - 3 * i, 6, .9), ST, 1, .06) for i in range(3)]; box(r, (0, 50, 5), (11, 3, 4.4), flat('cloth', LINC), 2, .1); box(r, (0, 48.4, 6.6), (11.2, .1, 1.1), G, 1, .03); P_ = [(x, 49.4, 7.2, 1.0) for x in (-4.8, -3.6, -2.4, 2.4, 3.6, 4.8)] + [(sd * (w * .93), y, 9.5, .8) for sd in (-1, 1) for y in (11, 24, 37)]; tapers(r, t, P_, 3.0)
def church(r, t, sh=0., altar=1):
    ST = flat('chst', (.58, .49, .35)); ST2 = flat('chst2', (.44, .36, .26)); DK = flat('chdk', (.20, .145, .12)); w = 15.
    def fl(X, Y, Z): k = (np.floor(X / 3) + np.floor(Y / 3)) % 2; return np.where((k > 0)[..., None], (.46, .36, .25), (.24, .165, .12))
    ground(r, lambda x, y: 0 * x, fl, (-24, 24), (-30, 62), (300, 400), 'flo', 1.0); A, Y = np.meshgrid(np.linspace(0, np.pi, 90), np.linspace(-20, 62, 60), indexing='ij'); v, f = grid(w * np.cos(A), Y, 24 + w * .9 * np.sin(A)); rb = (np.abs((v[:, 1] + 2) % 13 - 6.5) < .9); obj('vault', v, f, vcol('cell', .95), np.where(rb[:, None], (.64, .55, .40), np.where((np.abs((np.arctan2(v[:, 2] - 24, v[:, 0]) * 8 / np.pi) % 1 - .5) < .07)[:, None], (.36, .27, .19), (.56, .46, .32))), parent=r).visible_shadow = False
    a = np.linspace(0, np.pi, 30)
    for sd in (-1, 1):
        for y in np.arange(-2, 50, 13):
            v, f = lathe([(2.3, 0), (2.3, .9), (1.8, 1.3), (1.55, 1.7), (1.45, 14.6), (1.75, 15.0), (2.1, 16.2), (2.1, 16.9), (.001, 16.9)], 30); obj('col', np.array(v) + (sd * w * .93, y, 0), f, ST, parent=r); lines(r, [np.stack([0 * a + sd * w * .95, y + 6.5 - 6.5 * np.cos(a) * .86, 17 + 5.6 * np.sin(a)], 1)], .8, ST2, 8)
        box(r, (sd * (w + 6), 20, 12), (.5, 90, 26), DK, 1, .02).visible_shadow = False; [lit(obj('win', *(lambda v, f: (v * (.05, 1.5, 3.6) + (sd * (w + 5.5), y + 6.5, 11), f))(*ico(1, 4)), glow((.86, .78, .55), 1.0), parent=r)) for y in np.arange(-2, 40, 13)]; box(r, (sd * w * .97, 20, 23.5), (1.4, 84, 1.5), ST, 1, .05)
    if not altar:
        box(r, (0, 56, 20), (34, 1, 44), flat('west', (.50, .40, .28)), 1, .02); box(r, (0, 55.2, 9), (10.5, .6, 18), ST2, 2, .1); box(r, (0, 54.8, 8), (8, .6, 16), flat('dor', (.25, .12, .05)), 2, .05); box(r, (0, 54.4, 8), (.3, .6, 16), DK, 1, .02); v, f = ico(1, 4); lit(obj('rose', v * (5.0, .1, 5.0) + (0, 55, 27.5), f, glow((.90, .76, .44), 1), parent=r)); [beam(r, (0, 54.7, 27.5), (5 * math.cos(q), 54.7, 27.5 + 5 * math.sin(q)), .34, m=ST2, n=6) for q in np.arange(0, 6.2, .785)]; q = np.linspace(0, 2 * np.pi, 50); lines(r, [np.stack([k * np.cos(q), 0 * q + 54.7, 27.5 + k * np.sin(q)], 1) for k in (5.2, 2.0)], .45, ST2, 7)
        P_ = [(sd * (w * .93), y, 9.5, .8) for sd in (-1, 1) for y in (11, 24, 37)]; tapers(r, t, P_, 3.0)
    else:
        altar_(r, t, w, ST)
    G = flat('gold', GOLD)
    for i, y in enumerate((8, 24, 38)):
        s_ = sh * 16 * math.sin(t * 3.1 + i); e = empty(r, (0, y, 36), (0, s_, 0)); beam(e, (0, 0, 0), (0, 0, -15), .10, m=flat('rope', (.16, .11, .07)), n=8); q = np.linspace(0, 2 * np.pi, 40); lines(e, [np.stack([3.6 * np.cos(q), 3.6 * np.sin(q), 0 * q - 17.4], 1)], .24, G, 7); lines(e, [np.array([(0, 0, -15), (3.6 * math.cos(b), 3.6 * math.sin(b), -17.4)]) for b in np.arange(0, 6.2, 1.05)], .07, G, 4); tapers(e, t, [(3.6 * math.cos(b), 3.6 * math.sin(b), -17.2, .8) for b in np.arange(0, 6.2, .63)], 1.1)
def tapers(r, t, L, h=2.6):
    W_, F1, F2, H_ = [], [], [], []; b, f = ico(1, 2); ca = lathe([(.17, 0), (.15, h), (.001, h + .04)], 12)
    for i, (x, y, z, s) in enumerate(L): k = 1 + .14 * math.sin(t * 11 + i * 2.1); p = np.array((x, y, z)); W_.append((np.array(ca[0]) * (s, s, 1) + p, ca[1])); d = b * (.16 * s, .16 * s, .46 * s * k) + p + (.05 * math.sin(t * 7 + i), 0, h + .42 * s); F1.append((d, f)); F2.append(((d - d.mean(0)) * .5 + d.mean(0) + (0, -.12, -.1), f)); H_.append((b * (.75 * s, .05, 1.0 * s) + p + (0, .5, h + .45 * s), f))
    many(r, 'wax', W_, flat('wax', (.84, .76, .56))); lit(many(r, 'fla', F1, glow((.95, .55, .10), 1))); lit(many(r, 'flb', F2, glow((.99, .90, .55), 1)))
def flock(r, t, sh=0, rows=9, y=(-1, 42), seed=4, aisle=1.6):
    """The congregation from behind: heads, shoulders, caps, shawls"""
    R = np.random.RandomState(seed); b, f = ico(1, 3); O = []; C = [(.30, .070, .050), (.085, .15, .25), (.25, .19, .11), (.11, .22, .20), (.40, .29, .12), (.075, .070, .090), (.20, .10, .17)]
    for j in range(rows):
        yy = lerp(y[0], y[1], j / (rows - 1)); n = 6
        for sd in (-1, 1):
            for i in range(n):
                a = R.rand(6); x = sd * (aisle + 1.1 + i * 2.05 + .3 * (a[0] - .5)) + sh * .5 * math.sin(t * 9 + a[1] * 6); h = 8.0 + 1.5 * a[2]; p = np.array((x, yy + 1.2 * (a[3] - .5), 0)); c = np.array(C[R.randint(7)]); fem = a[4] < .5; O.append((b * (1.28, .85, 3.4) + p + (0, 0, h - 3.2), f, c)); O.append((b * (.76, .80, .95) + p + (0, 0, h + .9), f, np.array(LINC) * (.92 + .1 * a[5]) if fem else np.array([(.07, .04, .02), (.50, .46, .38), (.16, .09, .04)][R.randint(3)]))); 
                if fem: O.append((b * (1.45, 1.0, 1.1) + p + (0, .05, h - .9), f, c * .62 + .05))
    v, f, c = joinc(O); obj('flock', v, f, vcol('crowd', .95), c, parent=r)
# ---------------------------------------------------------------- riders, houses, paper, science, the cage
def gallop(par, ph, C):
    """A riding horse at full gallop towards -y, back at 8.4; the front legs reach while the hind legs push"""
    k = 14; i = int(round(ph / (2 * math.pi) * k)) % k; a = i * 2 * math.pi / k; D = tuple(np.array(C) * .32)
    def bd():
        f = P.Field([-1.9, -8.9, -.4], [1.9, 7.4, 11.6], .085); E = f.ell; f.add(E((0, -.2, 6.9), (1.30, 3.2, 1.50)), .1, C); f.add(E((0, 2.4, 7.1), (1.28, 1.5, 1.45)), .4); f.add(E((0, -2.6, 7.1), (1.12, 1.2, 1.5)), .4); f.add(f.path([(0, -3.0, 7.8), (0, -4.7, 9.0), (0, -6.2, 9.9)], [1.05, .78, .56]), .5); f.add(f.path([(0, -6.2, 9.9), (0, -7.3, 9.1), (0, -8.1, 8.25)], [.56, .46, .34]), .25); f.add(E((0, -6.5, 9.35), (.40, .55, .46)), .2)
        for s in (-1, 1):
            f.add(f.path([(s * .30, -5.95, 10.3), (s * .36, -5.85, 10.95)], [.17, .05]), .08); f.cut(E((s * .22, -8.38, 8.25), (.09, .10, .13)), .04, (.02, .012, .01)); f.add(E((s * .45, -6.65, 9.62), (.10, .17, .15)), .02, (.008, .006, .005)); o = .5 * (s > 0)
            w, l = math.sin(a + o), max(0, math.cos(a + o)); kn = (s * .70, -2.6 - 2.1 * w, 4.1 + .9 * l + .5 * max(0, w)); ft = (s * .72, kn[1] - 1.5 * w + 1.5 * l, kn[2] - 2.9 + 1.2 * l + .8 * max(0, w)); f.add(f.path([(s * .70, -2.5, 6.2), kn, ft], [.70, .36, .24]), .3); hoof(f, E, ft)
            w, l = math.sin(a + o + 2.4), max(0, math.cos(a + o + 2.4)); kn = (s * .74, 2.9 - 1.5 * w, 4.5 + .5 * l); hk = (s * .74, 3.9 - 2.3 * w + .4 * l, 2.9 + .8 * l); ft = (s * .74, 3.4 - 3.2 * w + .9 * l, .55 + 1.5 * l + .4 * max(0, -w)); f.add(f.path([(s * .72, 2.5, 6.4), kn, hk, ft], [.95, .56, .34, .24]), .3); hoof(f, E, ft)
        f.tint(f.z - 2.6, D, 1.2, .85); f.tint(np.maximum(np.abs(f.x) - .17, np.maximum(f.y + 6.4, 8.4 - f.z)), (.70, .64, .52), .1); return f
    def hoof(f, E, q): f.add(E((q[0], q[1] - .08, q[2] - .18), (.34, .40, .28)), .08, (.03, .022, .016))
    v, f, c = geo(('gal', i, C), lambda: bd().mesh()); obj('horse', v, f, vcol('horsev', .8), c, parent=par); q = np.linspace(0, 1, 9); R = np.random.RandomState(2); H_ = flat('mane', D, .8); P_ = [np.stack([.10 * np.sin(n) + .5 * q * (R.rand() - .5), lerp(-6.0, -3.2, b) + 2.3 * q, lerp(10.6, 8.8, b) + .35 * np.sin(q * 5 + ph + n) * q + .15 * q], 1) for n, b in enumerate(np.linspace(0, 1, 26))] + [np.stack([.25 * q * (R.rand() - .5) * 3, 3.7 + 3.4 * q, 7.9 + .55 * np.sin(q * 3.2 + .4 * math.sin(ph)) - .8 * q ** 2 + .3 * R.rand() * q], 1) for _ in range(20)]; lines(par, P_, [.20 * (1 - q * .85)] * len(P_), H_, 5)
    G = flat('tack', (.045, .028, .018)); b = np.linspace(0, 2 * np.pi, 40); [obj('tk', *(lambda e, v, f: (v, f))(None, *tubes((np.stack([rx * np.cos(b), 0 * b, rz * np.sin(b)], 1) @ np.array([(1, 0, 0), (0, math.cos(tl), math.sin(tl)), (0, -math.sin(tl), math.cos(tl))]) + at)[None], np.full((1, 40), .075), 8)), G, parent=par) for at, rx, rz, tl in (((0, -7.55, 8.88), .53, .55, -.8), ((0, -6.2, 9.75), .62, .66, -.5))]; return par
def rider(r, at, yaw, k, mood, ph, lean=8, gaze=(0, 0), rot=(0, 0, 0), C=(.16, .080, .035)):
    j = abs(math.sin(ph * .5)); e = empty(r, (at[0], at[1], at[2] + 1.0 * j), (6 * math.sin(ph), 0, yaw)); gallop(e, ph % (2 * math.pi), C); h = empty(e, (0, .9, 13.0), (lean, 0, 0)); lis(h, k, mood, [((-.75, -1.9, -3.3), (-1, .5, -.4)), ((.75, -1.9, -3.3), (1, .5, -.4))], [(FIST, aim((.1, -1, .1), (.4, 0, -1))), (FIST, aim((-.1, -1, .1), (-.4, 0, -1)))], [((-1.75, -.9, -8.6), (-.55, -1, .15)), ((1.75, -.9, -8.6), (.55, -1, .15))], rot, gaze)
    q = np.linspace(0, 1, 10)[:, None]; lines(e, [(np.array((s * .55, -1.1, 9.7)) * (1 - q) + np.array((s * .50, -7.5, 8.85)) * q) + (0, 0, -.6) * np.sin(np.pi * q) for s in (-1, 1)], .06, flat('rein', (.05, .03, .02)), 4); b, f = ico(1, 3); obj('saddle', b * (1.52, 1.5, .5) + (0, .9, 8.15), f, flat('sad', (.30, .05, .035)), parent=e); return e
TEN = [(-4.3, 0), (4.3, 0), (-8.2, 1), (0, 1), (8.2, 1), (-4.3, 2), (4.3, 2), (-8.2, 3), (0, 3), (8.2, 3)]
def ten(r, u, t, fall=(0, 1.6)):
    """Ten houses; eight fall, the ninth loses half its roof"""
    L, D = [], []; order = [3, 7, 0, 9, 5, 2, 8, 6]; R = np.random.RandomState(4)
    for i in range(10):
        (x, rw) = TEN[i]; y = 9. * rw; k = ss(0, .55, u - lerp(*fall, order.index(i) / 7)) if i in order else 0; z0 = 7.4 * rw
        if k < .97:
            for v, f, c in house(4.9, 4.9, 8.2 + .9 * ((i * 3) % 4), WALLS[i % 6], i * 3, 0, 1, 0): L.append((np.stack([x + v[:, 0] * (1 + .25 * k) + .25 * k * v[:, 2] * (-1) ** i, y + v[:, 1], z0 + v[:, 2] * (1 - .92 * k)], 1), f, np.array(c) * (1 - .25 * k)))
        if k > .25:
            for j in range(26): a = R.rand(6); s_ = .4 + .9 * a[0]; an = a[1] * 6; v = CUBE[0] * (s_ * 1.5, s_, s_ * .8); ca, sa = math.cos(an), math.sin(an); v = v @ np.array([(ca, sa, .2), (-sa, ca, .15), (-.2, .1, 1)]); L.append((v + (x + 5.4 * (a[2] - .5), y + 5 * (a[3] - .5), z0 + (.3 + 2.0 * a[4] * (1 - abs(2 * a[2] - 1))) * min(1, k * 1.3)), CUBE[1], np.array(TILE if a[5] < .35 else WALLS[i % 6]) * .8))
        else: R.rand(156)
        if 0 < k < 1: q = math.sin(np.pi * k); D += [(x + (j - 2) * 1.7, y - 2.6 + .5 * (j % 2), z0 + .8 + 1.1 * q * (j % 3 == 1), (1.5 + .5 * (j % 2)) * q + .05) for j in range(5)]
    v, f, c = joinc(L); obj('ten', v, f, vcol('town', .95), c, parent=r)
def sheet_(par, w, h): v, f = grid(*np.meshgrid(np.linspace(-w / 2, w / 2, 30), [0.], indexing='ij'), np.zeros((30, 1))) if 0 else block((w, .08, h), 3, 20, .02, .01); return obj('sheet', v, f, flat('sheet', (.78, .71, .55), .95), parent=par)
def script(par, L, x=0, w=5.4, c=(.10, .065, .045), r=.035, seed=2):
    """Handwriting too small to read: L = heights of the lines"""
    R = np.random.RandomState(seed); P_ = []
    for z in L:
        a = x - w / 2
        while a < x + w / 2 - .5: l = R.uniform(.5, 1.1); q = np.linspace(0, 1, int(l * 16)); P_.append(np.stack([a + l * q, 0 * q - .07, z + .09 * np.sin(q * l * 24 + R.rand() * 6) * (1 + .8 * np.sin(q * l * 9 + R.rand() * 6))], 1)); a += l + .18
    lines(par, P_, r, flat('inkl', c), 4)
def quill(par, at, rot=(0, 34, 0), s=1.):
    e = empty(par, at, rot); e.scale = (s,) * 3; lines(e, [np.array([(0, 0, 0), (0, 0, 1), (.05, 0, 3.4), (.3, 0, 5.4)])], [np.array((.02, .06, .05, .02))], flat('shaftq', (.72, .66, .52)), 6); q = np.linspace(0, 1, 20); w = .55 * np.sin(np.pi * q ** .8) ** .7; x = .05 + .28 * q ** 2; v, f = grid(np.stack([x - w, x, x + w * .55], 1), np.stack([0 * q, 0 * q - .05, 0 * q], 1), np.stack([1.5 + 3.9 * q + .3] * 3, 1)); obj('vane', v, f, flat('vane', (.84, .80, .70)), parent=e); return e
def seismo(r, t, u, k):
    """A drum recorder: paper turning under a pen; k = strength of the shaking"""
    R_ = 5.2; W = 15.; B = flat('brass', (.58, .38, .10)); D = flat('irond', (.060, .068, .090)); X, A = np.meshgrid(np.linspace(-W / 2, W / 2, 60), np.linspace(0, 2 * np.pi, 120), indexing='ij'); v, f = grid(X, -R_ * np.cos(A), R_ * np.sin(A)); g = empty(r, (0, 0, 9.4)); obj('drum', v, f, flat('drump', (.82, .76, .60)), parent=g)
    for s_ in (-1, 1): v, f = lathe([(.001, 0), (R_ + .35, 0), (R_ + .35, .5), (.001, .5)], 60); e = empty(g, (s_ * W / 2 + (-.5 if s_ > 0 else 0) + (.0), 0, 0), (0, 90, 0)); obj('cap', np.array(v), f, B, parent=e); box(g, (s_ * (W / 2 + 1.0), 0, -4.4), (.8, 3.0, 10), D, 2, .08)
    box(r, (0, 0, .2), (21, 13, 1.2), flat('basew', (.27, .145, .065)), 2, .1); sp = .75; n = 900; wv = lambda q: (np.sin(q * 31) * .6 + np.sin(q * 47 + 1) * .5 + np.sin(q * 13) * .5)
    P_ = []
    for j in range(7):
        x0 = -5.6 + 1.35 * j; a = np.linspace(-1.9, 1.3, n); tm = u - (1.3 - a) / sp * .0 - (1.3 + 0 * a - a) * .55 - (6 - j) * 2.2
        am = .035 + (np.exp(-np.maximum(0, tm - k) * .75) * np.clip((tm - k) / .12, 0, 1) * .62) if 1 else 0; x = x0 + am * wv(tm); P_.append(np.stack([x, -(R_ + .05) * np.cos(a), (R_ + .05) * np.sin(a)], 1))
    lines(g, P_, .055, flat('trace', (.10, .07, .09)), 4); am = .035 + math.exp(-max(0, u - k) * .75) * min(1, max(0, u - k) / .12) * .62; x = -5.6 + 1.35 * 6 + am * float(wv(u)); a = 1.3; p = np.array((x, -(R_ + .1) * math.cos(a), (R_ + .1) * math.sin(a))); beam(g, tuple(p), (7.6 - .0, p[1] - 2.0, p[2] + 2.6), .20, m=flat('needle', (.50, .050, .035)), n=10); v, f = ico(1, 3); obj('hub', v * .7 + (7.6, p[1] - 2.0, p[2] + 2.6), f, B, parent=g); beam(g, (7.6, p[1] - 2, p[2] + 2.6), (8.5, p[1] - 1.2, -8), .5, m=D, n=10)
def pombal(r, y=40, n=5, scaff=1, x0=-46):
    """The new streets: every house the same height, the same windows"""
    L = []; q = lambda s, at, c: L.append((CUBE[0] * s + at, CUBE[1], np.array(c)))
    for i in range(n):
        x = x0 + 18.6 * i + 9; q((18.2, 12, 22), (x, y + 6, 11), ((.74, .62, .40), (.72, .58, .36))[i % 2]); q((18.8, 13, .8), (x, y + 5.6, 22.3), (.80, .74, .60)); v = np.array([(x - 9.5, y - 1, 22.6), (x + 9.5, y - 1, 22.6), (x + 9.5, y + 13, 22.6), (x - 9.5, y + 13, 22.6), (x - 9.5, y + 6, 28), (x + 9.5, y + 6, 28)], float); L.append((v, np.array([(0, 1, 5, 4), (3, 4, 5, 2)]), np.array(TILE))); 
        for j in range(4):
            for k in range(5): z = (3.2, 9.0, 14.2, 18.8)[j]; h = (5.6, 3.9, 3.4, 2.6)[j]; xx = x - 7.4 + 3.7 * k; q((2.5, .3, h + .6), (xx, y - .1, z), (.80, .74, .60)); q((1.7, .36, h - .1), (xx, y - .16, z), (.040, .060, .085)); q((.14, .4, h - .1), (xx, y - .2, z), (.72, .66, .52))
            q((18.2, .5, .35), (x, y - .2, (6.6, 11.6, 16.6, 20.8)[j]), (.80, .74, .60))
        for k in range(2): q((1.1, 1.1, 3.0), (x - 5 + 10 * k, y + 5, 28), (.62, .50, .34))
    v, f, c = joinc(L); obj('new', v, f, vcol('town', .95), c, parent=r)
def scaffold(r, x0, x1, y, h=20, W_=None):
    W_ = flat('scaf', (.46, .30, .13)); [beam(r, (x, y + d, 0), (x, y + d, h), .36, m=W_, n=8) for x in np.arange(x0, x1 + .1, 5.2) for d in (0, 3)]; [beam(r, (x0 - 1, y + d, z), (x1 + 1, y + d, z), .30, m=W_, n=8) for z in np.arange(6, h, 6) for d in (0, 3)]; [box(r, ((x0 + x1) / 2, y + 1.5, z + .3), (x1 - x0 + 2, 3.2, .3), flat('plk', (.60, .42, .21)), 2, .04) for z in np.arange(6, h, 6)]
def cage(par, a=0., w=11., d=8., h=(6.2, 5.6), twist=0.):
    """The Pombaline cage: two storeys of posts and rails with crosses; a = how far the top sways, in units"""
    W1, W2 = flat('cag', (.56, .36, .155)), flat('cag2', (.42, .255, .10)); H_ = sum(h); S = lambda p: (p[0] + a * (p[2] / H_) ** 1.3, p[1] + twist * p[2] / H_, p[2]); B = lambda p, q, t_, m: beam(par, S(p), S(q), t_, m=m, n=8); X = np.linspace(-w / 2, w / 2, 4); z = [0, h[0], H_]
    for y in (-d / 2, d / 2):
        for k in z: B((-w / 2 - .25, y, k + .05), (w / 2 + .25, y, k + .05), .52, W1)
        for x in X: B((x, y, 0), (x, y, H_), .50, W1)
        for j in (0, 1):
            for i in range(3): B((X[i], y, z[j]), (X[i + 1], y, z[j + 1]), .32, W2); B((X[i + 1], y - .06, z[j]), (X[i], y - .06, z[j + 1]), .32, W2); B((X[i], y, (z[j] + z[j + 1]) / 2), (X[i + 1], y, (z[j] + z[j + 1]) / 2), .28, W2)
    for x in (-w / 2, w / 2):
        for k in z: B((x, -d / 2, k + .05), (x, d / 2, k + .05), .50, W1)
        B((x, 0, 0), (x, 0, H_), .46, W1)
        for j in (0, 1): [(B((x, yy, z[j]), (x, yy + d / 2, z[j + 1]), .32, W2), B((x, yy + d / 2, z[j]), (x, yy, z[j + 1]), .32, W2)) for yy in (-d / 2, 0)]
    for x in np.linspace(-w / 2, w / 2, 7): [B((x, sd * d / 2 * 1.06, H_), (x, 0, H_ + 3.6), .28, W2) for sd in (-1, 1)]
    B((-w / 2 - .2, 0, H_ + 3.6), (w / 2 + .2, 0, H_ + 3.6), .40, W1)
def square(r, c=((.60, .47, .29), (.52, .40, .24))): ground(r, lambda x, y: 0 * x - .02, lambda X, Y, Z: (lambda n: np.where((n > .15)[:, None], c[0], c[1]))(noise3(np.stack([X.ravel(), Y.ravel() * .6, 0 * X.ravel()], 1), .25, 6)), (-70, 70), (-30, 110))
def drill(ph, a=1.):   # a soldier stamping on the spot
    l = lambda q: max(0, math.sin(q)) ** .8 * a; return [((-.62, -1.5 * l(ph), -10.2 + 3.1 * l(ph)), (0, -1, .1)), ((.62, -1.5 * l(ph + math.pi), -10.2 + 3.1 * l(ph + math.pi)), (0, -1, .1))]
