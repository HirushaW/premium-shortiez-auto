"""Kit for the pirate film (about 1720, and Panama in 1671): sailors in short jackets and slops, a captain, a sloop's deck and its hold, a merchant ship, a black flag, articles, cards without corner numbers, ship's biscuit with its beetles, leather bags, chests, silver cobs, a sandbank."""
from mary import *
from viking import strawm, furm, skin_fur, hearth, flames, softm, puff, steam
from bugs import eyem
from deep import lines, hullg
import london as _L
_beard0 = _L.beard
def _beard(who, *a, **k):   # keeps the high part of the cheeks clean, where single tufts look like dots
    p, d, m, L, seed, th = _beard0(who, *a, **k); bad = (~m) & (np.abs(p[:, 0]) > .40) & (p[:, 1] < -.16) & (p[:, 2] > -.66); ok = np.where(~m & ~bad)[0]; i = np.arange(len(p)); i[bad] = np.random.RandomState(4).choice(ok, bad.sum()); return p[i] + np.random.RandomState(5).normal(0, .015, p.shape) * bad[:, None], d[i], m, L, seed, th
_L.beard = _beard
sc_ = lambda par, at, k, rot=(0, 0, 0): (lambda e: (setattr(e, 'scale', (k,) * 3), e)[1])(empty(par, at, rot))
def wm(name, c, rough=.7, st=(.6, 6, 6)): return mat(name, lambda: wood_mat(name, c, rough, st))
def clothm(name, c, w=46, wear=.6): return mat('cl' + name, lambda: cloth_mat(name, c, w, wear))
def flatm(name, c, rough=.7): return mat('fm' + name, lambda: Mat(name, c, rough=rough).m)
def ropem(): m = Mat('rope', (.34, .25, .14), rough=.95); m.bump(m.noise(26, 3, .6, stretch=(1, 1, .35)), .6, .02); return m.m
def rope(par, P_, r=.07): P_ = np.array(P_, float); v, f = tubes(P_[None], np.full((1, len(P_)), r), 7); return obj('rope', v, f, mat('rope', ropem), parent=par)
def hang(a, b, sag, n=24): a, b = np.array(a, float), np.array(b, float); q = np.linspace(0, 1, n)[:, None]; return a + (b - a) * q - np.array((0, 0, sag)) * 4 * q * (1 - q)
def raster(w, h, draw, nx, ny, px=6):
    """A flat thing painted from a drawing: grid of points in x,z with the drawing's colours"""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (nx * px, ny * px)); draw(ImageDraw.Draw(im), nx * px, ny * px); a = (np.asarray(im.resize((nx, ny), Image.LANCZOS), float) / 255) ** 2.2; X, Z = np.meshgrid(np.linspace(-w / 2, w / 2, nx), np.linspace(h / 2, -h / 2, ny), indexing='ij'); return X, Z, a.transpose(1, 0, 2).reshape(-1, 3)
# ---------------------------------------------------------------- people of about 1720
NAVY, GREY, TAN_, GRN_ = (.050, .085, .155), (.15, .155, .16), (.25, .165, .085), (.055, .095, .055); CANV, RED_ = (.46, .40, .29), (.42, .040, .028)
def kcap(g, c=(.17, .095, .05), k=1):
    """A knitted seaman's cap with a rolled edge"""
    def go():
        n = 120; a = np.linspace(0, 2 * np.pi, n, endpoint=False); pr_ = [(.90, -.10), (.985, -.13), (1.045, -.02), (1.035, .12), (.955, .17), (.96, .34), (.90, .58), (.72, .80), (.42, .93), (.12, .97), (.10, 1.06), (.001, 1.09)]; v, f = lathe(pr_, n); v = np.array(v, float); r_ = np.hypot(v[:, 0], v[:, 1]); an = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1 + .012 * np.cos(an * 34) * (r_ > .15))[:, None]; v[:, 1] *= 1.13; return v + (.03 * noise3(v, 1.5, 2))[:, None], f
    v, f = geo('kcap', go); e = empty(g, (0, .12, .50), (-9, 0, 0)); obj('kcap', v, f, mat('knit%s' % (c,), lambda: (lambda m: (m.bump(m.noise(30, 2, .5, stretch=(1, 1, .5)), .7, .03), m.m)[1])(Mat('knit', c, rough=.95))), parent=e)
def rhat(g, c=(.045, .034, .026), brim=1.55, h=.78, cock=.14, feather=None, band=None, tilt=(-6, 0, 0)):
    """A round felt hat with a low crown"""
    e = empty(g, (0, .12, .50), tilt); v, f = lathe([(.95, -.04), (1.02, .0), (brim, .06), (brim + .05, .10), (brim, .14), (1.06, .10), (1.01, .18), (.97, h * .6), (.84, h * .92), (.55, h), (.001, h + .02)], 90); v = np.array(v, float); r = np.hypot(v[:, 0], v[:, 1]); a = np.arctan2(v[:, 1], v[:, 0]); q = np.clip((r - 1.02) / (brim - 1.02), 0, 1); v[:, 2] += q ** 1.5 * (cock * np.cos(2 * a) + .05 * np.sin(3 * a + 1)); v[:, 1] *= 1.12; v += (.025 * noise3(v, 1.7, 3))[:, None]; obj('rhat', v, f, mat('felt%s' % (c,), lambda: hatm(c)), parent=e)
    if band: v, f = lathe([(1.04, .14), (1.06, .16), (1.03, .36), (1.0, .37)], 80); obj('hband', v * (1, 1.12, 1), f, clothm('hb%s' % (band,), band, 60), parent=e)
    if feather:
        q = np.linspace(0, 1, 400); C = np.stack([1.02 + .35 * q, -.15 + 1.9 * q, .35 + 1.0 * np.sin(q * 2.4)], 1); T = unit(np.gradient(C, axis=0)); S = unit(np.cross(T, (0, 0, 1))); P_, R_ = [C[np.linspace(0, 399, 30).astype(int)]], [np.full(30, .022)]; R = np.random.RandomState(2)
        for i in range(1500): j = R.randint(20, 400); s = R.choice((-1, 1)); l = .52 * math.sin(math.pi * (.10 + .87 * j / 399)) * R.uniform(.8, 1.1); k = np.linspace(0, 1, 30)[:, None]; P_.append(C[j] + (S[j] * s + T[j] * .75) * l * k + np.array((0, 0, -.22)) * k ** 2 * l); R_.append(.021 * (1 - .7 * k[:, 0]))
        v, f = tubes(np.array(P_), np.array(R_), 4); obj('feather', v, f, clothm('fe', feather, 60), parent=e)
def kerchief(par, c=RED_, fat=0):
    def go():
        f = P.Field([-1.2, -1.4, -3.3], [1.2, 1.1, -1.2], .035); f.add(f.path([(.56 * math.sin(q), .14 - .56 * math.cos(q), -1.76 - .16 * math.cos(q)) for q in np.linspace(0, 6.283, 22)], [.135 + .02 * math.sin(q * 5) for q in np.linspace(0, 6.283, 22)]), .06, (1, 1, 1)); f.add(f.ell((0, -.62, -1.98), (.16, .15, .15)), .06)
        for s in (-1, 1): f.add(f.path([(s * .04, -.66, -2.05), (s * .15, -.84, -2.38), (s * .24, -.90, -2.75)], [.09, .13, .05]), .05)
        f.d = (f.d + .014 * np.sin(np.arctan2(f.x, -f.y) * 17 + f.z * 6)).astype(np.float32); return f.mesh()[:2]
    v, f = geo('kerch', go); obj('kerch', v, f, clothm('k%s' % (c,), c, 70, .4), parent=par)
def paint_body(par, fn):   # colour the clothes by where they are: fn(v, c) changes c
    me = [o for o in par.children if o.name.startswith('body')][-1].data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = me.color_attributes[0]; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); fn(v, c); a.data.foreach_set('color', c.ravel())
def shirtfront(cloth, shirt, chk, w=.40, low=-4.35, coat=0, skin=P.SKIN):
    def fn(v, c):
        cl = np.abs(c[:, :3] - np.array(cloth)).max(1) < .05; ww = w * np.clip((-1.6 - v[:, 2]) / .9, .5, 1) + (.10 * np.clip(-v[:, 2] - 3.4, 0, 9) if coat else 0); on = cl & (v[:, 1] < .0) & (v[:, 2] > low); k = np.clip((ww - np.abs(v[:, 0])) / .03, 0, 1) * on; col = np.tile(np.array(shirt), (len(v), 1))
        if chk is not None: s = ((v[:, 0] * 7.5) % 1 < .28).astype(float) + ((v[:, 2] * 7.5) % 1 < .28); col = col * (1 - .42 * s[:, None]) + np.array(chk) * (.42 * s[:, None])
        c[:, :3] += (col - c[:, :3]) * k[:, None]; ed = np.exp(-((np.abs(v[:, 0]) - ww - .03) / .030) ** 2) * on; c[:, :3] *= (1 - .55 * ed)[:, None]
        nk = (v[:, 2] > -2.5) & cl; rr = np.hypot(v[:, 0], v[:, 1] - .14) + .30 * np.clip(-1.9 - v[:, 2], 0, 1); e = np.clip((.62 - rr) / .03, 0, 1) * nk; c[:, :3] += (np.array(skin) * .92 - c[:, :3]) * e[:, None]
    return fn
def sailor(par, mood, arms, hands, legs=None, coat=NAVY, shirt=(.55, .52, .45), chk=(.07, .13, .30), hose=CANV, cap='knit', capc=(.17, .095, .05), ker=RED_, hair=(1.25, .13, .034, 1100), hcol=(.075, .034, .014), brd=None, skin=P.SKIN, seed=1, fat=-.1, who={}, vest=0, headkw={}, body={}, stubble=0, iris=(.10, .17, .19), queue=1, dirt=.12):
    """A common seaman: short jacket or bare shirt, wide canvas breeches, neckerchief, knitted cap or round hat"""
    cl = coat or shirt; hs = [(None if k is None else dict(dict(k, lines=0), dirt=.18), q) for k, q in hands]; g = londoner(par, mood, arms, hs, legs, who=who, hair=hair, hcol=hcol, brd=brd, skin=skin, iris=iris, cloth=cl, hose=hose, band=0, cuffs=0, buttons=0, belt=(.07, .036, .016), seed=seed, fat=fat, stubble=stubble, headkw=dict(dict(dirt=dirt), **headkw), body=dict(dict(skirt=0, sleeve=.90 if coat else .62, thigh=.95), **body))
    paint_body(par, shirtfront(cl, vest or shirt, None if vest else chk, .40 if coat else 0, skin=skin)) if coat else paint_body(par, stripes(cl, chk, skin))
    if coat: jbuttons(par)
    if ker: kerchief(par, ker)
    if cap == 'knit': kcap(g, capc)
    elif cap == 'hat': rhat(g, capc, 1.42, .72)
    if queue and hair and hair[0] < 1.6 and hair[0] > .5: tail_(g, hcol)
    return g
def stripes(cl, chk, skin):
    def fn(v, c):
        on = np.abs(c[:, :3] - np.array(cl)).max(1) < .05
        if chk is not None: s = ((v[:, 0] * 3.6) % 1 < .30) * on; c[:, :3] += (np.array(chk) - c[:, :3]) * (.75 * s)[:, None]
        rr = np.hypot(v[:, 0], v[:, 1] - .14) + .30 * np.clip(-1.9 - v[:, 2], 0, 1); e = np.clip((.66 - rr) / .03, 0, 1) * on * (v[:, 2] > -2.5); c[:, :3] += (np.array(skin) * .92 - c[:, :3]) * e[:, None]; sl = on * (np.abs(v[:, 0]) < .13 * np.clip((v[:, 2] + 3.1) / 1.0, 0, 1)) * (v[:, 1] < 0) * (v[:, 2] > -3.1); c[:, :3] += (np.array(skin) * .85 - c[:, :3]) * sl[:, None]
    return fn
def tail_(g, hcol): q = np.linspace(0, 1, 14); H = mat('lock%s' % (hcol,), lambda: hair_mat(hcol)); v, f = tubes(np.stack([.03 * np.sin(q * 5), .92 + .22 * np.sin(q * 2.2), -.35 - 1.5 * q], 1)[None], (.16 * (1 - .55 * q) + .02 * np.sin(q * 40))[None], 10); obj('queue', v, f, H, parent=g); v, f = lathe([(.15, -.1), (.185, -.05), (.185, .05), (.15, .1)], 16); obj('tie', v + (.02, 1.02, -.72), f, flatm('tie', (.015, .012, .012)), parent=g)
def jbuttons(par, m=None, z0=-2.75, z1=-4.25, x=.50):
    bm = [o for o in par.children if o.name.startswith('body')][-1].data; tv = np.empty(len(bm.vertices) * 3, np.float32); bm.vertices.foreach_get('co', tv); tv = tv.reshape(-1, 3); a, b = ico(.070, 3)
    for z in np.arange(z0, z1, -.36):
        q = tv[(np.abs(tv[:, 0] + x) < .10) & (np.abs(tv[:, 2] - z) < .09) & (tv[:, 1] > -1.2)]; y = q[:, 1].min() if len(q) else -.7; o = obj('button', a * (1, .55, 1), b, m or mat('brass', brass), parent=par); o.location = (-x, y - .01, z)
YOUW = dict(nose=.88, nosew=.92, jaw=.95, chin=.95, age=.25); REDC = (.34, .022, .030)
DOWN = [((-1.62, -.35, -5.45), (-.6, .7, -.3)), ((1.62, -.35, -5.45), (.6, .7, -.3))]; DH = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]; LG = [((-.75, 0, -10.2), (-.1, -1, 0)), ((.75, 0, -10.2), (.1, -1, 0))]
def you(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, coat=NAVY, cap='knit', **hk):
    kw = {k: hk.pop(k) for k in ('body', 'ker', 'shirt', 'chk', 'dirt', 'capc') if k in hk}; return sailor(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, hands, legs, coat=coat, cap=cap, who=YOUW, headkw=hk, stubble=260, **kw)
def captain(par, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), hat_=1, **hk):
    """A captain who dresses up: long crimson coat, waistcoat, white neckcloth, wide hat with a red feather"""
    g = londoner(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, [(None if k is None else dict(dict(k, lines=0), dirt=.08), q) for k, q in hands], legs, who=dict(nose=1.12, nosew=1.0, jaw=1.12, chin=1.1, age=.75), hair=(2.0, .16, .036, 1500), hcol=(.020, .012, .009), brd=(.50, 900), iris=(.12, .10, .05), cloth=REDC, hose=(.055, .045, .04), band=0, cuffs=1, buttons=0, belt=(.06, .03, .014), seed=3, fat=.12, headkw=dict(dict(dirt=.05), **hk), body=dict(skirt=1, sleeve=.86))
    paint_body(par, shirtfront(REDC, (.50, .38, .16), None, .36, -6.6, 1)); jbuttons(par, x=.56, z1=-5.8); tailcoat(par, REDC); hat_ and rhat(g, (.022, .018, .017), 1.95, .80, .30, (.50, .02, .02), (.55, .38, .10)); return g
def crew(i): return (dict(coat=GREY, cap='hat', ker=(.10, .16, .28), hcol=(.36, .13, .035), brd=(.55, 900), who=dict(nose=1.1, age=.8, fat=.1), skin=PALE_, hair=(1.7, .14, .034, 1100), chk=None, queue=0), dict(coat=TAN_, cap='knit', capc=(.06, .09, .13), ker=(.52, .40, .12), hcol=(.012, .009, .008), hair=(.40, .16, .030, 900), skin=(.165, .078, .046), who=dict(nose=.95, nosew=1.25, jaw=1.05), iris=(.06, .035, .02), queue=0), dict(coat=None, cap=None, shirt=(.52, .48, .40), chk=(.30, .05, .04), ker=(.07, .10, .16), hcol=(.030, .018, .012), who=dict(nose=1.05, jaw=1.1, chin=1.1, age=.5), stubble=900, skin=(.44, .22, .13), iris=(.08, .05, .025)), dict(coat=GRN_, cap='hat', capc=(.10, .065, .035), ker=RED_, hcol=(.30, .28, .25), brd=(.45, 800), who=dict(nose=1.2, nosew=1.1, age=1.), hair=(1.4, .13, .034, 1000), chk=None), dict(coat=None, cap='knit', capc=(.33, .06, .04), shirt=(.10, .15, .22), chk=(.50, .48, .42), ker=None, skin=(.105, .050, .031), hcol=(.010, .008, .007), hair=(.40, .16, .030, 900), who=dict(nose=.9, nosew=1.3, jaw=1.1), iris=(.05, .03, .018), queue=0))[i % 5]
PALE_ = (.66, .39, .28)
def mate(par, i, mood, arms=DOWN, hands=DH, legs=LG, u=0, bl=(), **hk): return sailor(par, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, hands, legs, seed=i + 2, headkw=hk, **crew(i))
def cutleg(par, knee, d, L=3.0):
    """Ends one leg below the knee; a leather cup and a wooden peg take its place"""
    knee, d = np.array(knee, float), unit(np.array(d, float)); me = [o for o in par.children if o.name.startswith('body')][-1].data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); w = (v - knee) @ d; ax = knee + w[:, None] * d; near = np.linalg.norm(v - ax, axis=1) < .85; on = (w > .55) & near; v[on] = knee + d * .55 + (v[on] - ax[on]) * np.clip(1 - (w[on] - .55) / .3, 0, 1)[:, None]; me.vertices.foreach_set('co', v.ravel()); me.update()
    import bmesh; B = bmesh.new(); B.from_mesh(me); far = [q for q in B.edges if q.calc_length() > .13]; bmesh.ops.delete(B, geom=list({f for q in far for f in q.link_faces}), context='FACES'); B.to_mesh(me); B.free(); me.update()
    e = empty(par, tuple(knee)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Vector(tuple(d)).to_track_quat('Z', 'Y'); a, b = lathe([(.001, .3), (.50, .25), (.56, .15), (.55, .8), (.36, 1.15), (.20, 1.25), (.17, 1.6), (.19, 2.0), (.15, 2.4), (.17, L), (.001, L + .02)], 40); obj('peg', a, b, wm('peg', (.30, .175, .080), .5, (6, 6, .7)), parent=e)
    for z in (.32, .72): a, b = lathe([(.555, z - .07), (.59, z - .05), (.59, z + .05), (.555, z + .07)], 40); obj('strap', a, b, flatm('lea', (.055, .026, .012)), parent=e)
# ---------------------------------------------------------------- the ship
DECK = (.36, .25, .145)
def boards(par, x0, x1, y0, y1, z=0, w=1.05, c=DECK, name='dk', k=3, seed=0, axis=0, th=.3):
    R = np.random.RandomState(seed + 4); W = [[] for _ in range(k)]; a0, a1, b0, b1 = (x0, x1, y0, y1) if axis == 0 else (y0, y1, x0, x1)
    for i, b in enumerate(np.arange(b0, b1, w)):
        x = a0 - R.uniform(0, 9)
        while x < a1: e = min(x + 14, a1); s = max(x, a0); (e - s > .3) and W[R.randint(k)].append(timber((s + .02, b + w / 2, z - th / 2) if axis == 0 else (b + w / 2, s + .02, z - th / 2), (e - .02, b + w / 2, z - th / 2) if axis == 0 else (b + w / 2, e - .02, z - th / 2), w - .06, th, R.randint(999), 7, (0, 0, 1))); x += 14
    for i, q in enumerate(W): q and many(par, 'boards', q, wm('%s%d' % (name, i), tuple(np.array(c) * (.82, 1.0, 1.14)[i % 3]), .65, (.5, 6, 6) if axis == 0 else (6, .5, 6)))
def shrouds(par, x, y=7.7, z=5.6, n=5, gap=1.25, top=(0, -3.0, 44), rung=1.15):
    B = [np.array((x + (i - (n - 1) / 2) * gap, y, z)) for i in range(n)]; T = np.array((x, y, 0)) + top; P_ = [np.array([b, T]) for b in B]
    for p in P_: rope(par, p, .085)
    for h in np.arange(z + rung, 30, rung): q = (h - z) / (T[2] - z); rope(par, np.array([b + (T - b) * q + (0, -.05, -.05 * (i % 2)) for i, b in enumerate(B)]), .045)
    for b in B:
        for dz in (-.25, -1.3): v, f = ico(.24, 3); obj('eye_', v * (1, .55, 1) + b + (0, 0, dz), f, flatm('deadeye', (.030, .020, .014), .6), parent=par)
        for dx in (-.09, .09): rope(par, np.array([b + (dx, -.1, -.25), b + (dx, -.1, -1.3)]), .03)
def deck(r, t, y0=-16, X=(-24, 24), mast=-6.5, shr=6.5, gun=None, roll=1, sky=((.80, .74, .60), (.20, .42, .66)), cloud=(.95, .92, .86), sea=((.012, .075, .110), (.060, .24, .27)), cover=.45, e=1.0, storm=.0):
    """The waist of a sloop looking out over her side: boards, bulwark, shrouds, mast, and the sea going up and down behind"""
    obj('under', np.array([(X[0], y0 - 2, -.45), (X[1], y0 - 2, -.45), (X[1], 7.4, -.45), (X[0], 7.4, -.45)], float), np.array([[0, 1, 2, 3]]), mat('dark', darkm), smooth=False, parent=r); boards(r, X[0], X[1], y0, 7.2); B = wm('blw', (.21, .115, .055), .7, (.5, 6, 6)); K = wm('blk', (.045, .032, .026), .6, (.5, 6, 6)); W = []
    for k in range(4): W.append(timber((X[0], 7.55, .55 + k * 1.15), (X[1], 7.55, .55 + k * 1.15), .3, 1.13, 9 + k, 26, (0, 0, 1)))
    many(r, 'bulwark', W, B); many(r, 'cap', [timber((X[0], 7.5, 5.15), (X[1], 7.5, 5.15), 1.15, .32, 3, 26, (0, 0, 1))], K); many(r, 'stan', [timber((x, 7.15, 0), (x, 7.15, 5.0), .55, .5, i, 6) for i, x in enumerate(np.arange(X[0] + 2, X[1], 4.4))], B); many(r, 'water', [timber((X[0], 7.0, .16), (X[1], 7.0, .16), .55, .4, 5, 26, (0, 0, 1))], K)
    if mast is not None: v, f = lathe([(1.12, -.2), (1.12, .3), (.98, .4), (.95, 20), (.88, 40)], 36); obj('mast', v + (mast, 3.2, 0), f, wm('mst', (.40, .255, .12), .5, (5, 5, .5)), parent=r); [rope(r, np.stack([mast + 1.02 * np.cos(np.linspace(0, 25, 120)), 3.2 + 1.02 * np.sin(np.linspace(0, 25, 120)), z + np.linspace(0, .5, 120)], 1), .07) for z in (3.4, 9.0)]
    if shr is not None: shrouds(r, shr)
    if gun is not None: cannon(empty(r, (gun, 4.0, 0), (0, 0, 0)))
def seaview(r, t, sky=((.86, .74, .55), (.17, .40, .66)), cloud=(.97, .93, .86), sea=((.012, .075, .110), (.060, .24, .27)), cover=.45, e=1.0, storm=0, z=-9, amp=.8, y0=9, roll=1):
    g = empty(r, (0, 0, 0), (0, roll * 1.3 * math.sin(t * .85), 0)); heaven(g, *sky, cloud=cloud, z0=-4, z1=70, cover=cover, e=e, t=t); ocean(g, -95, 95, y0, 148, t, amp, z + .5 * math.sin(t * .8), storm=storm, c=sea); return g
def cannon(par, s=1):
    """A small ship's gun on its carriage, muzzle out through the side (+y)"""
    g = sc_(par, (0, 0, 0), s); v, f = lathe([(.001, -2.7), (.18, -2.65), (.20, -2.45), (.12, -2.35), (.62, -2.2), (.66, -1.9), (.60, -1.8), (.56, -.2), (.60, -.1), (.52, 0), (.42, 2.6), (.50, 2.8), (.48, 3.0), (.26, 3.02), (.24, 2.4)], 40); o = obj('gun', v, f, mat('iron', iron_mat), parent=g); o.rotation_euler = (math.radians(-90), 0, 0); o.location = (0, 0, 2.2); C = wm('car', (.25, .035, .022), .6, (6, .5, 6))
    for s_ in (-1, 1): many(g, 'cheek', [timber((s_ * .62, -2.4, 1.0), (s_ * .55, 1.5, 1.45), 1.1, .28, s_ + 3, 9, (0, 0, 1))], C); [obj('truck', *(lambda a: (a[0][:, [2, 0, 1]] + (s_ * .78, y, .5), a[1]))(lathe([(.001, 0), (.5, 0), (.5, .3), (.001, .3)], 24)), C, parent=g) for y in (-1.8, 1.0)]
def sunny(r, k=1, warm=(1, .86, .66), fill=1): world((.42, .56, .74), .55); bpy.context.scene.view_settings.exposure = .8; light('SUN', (-9, -12, 15), (0, 0, 0), 3.4 * k, warm, .05).parent = r; light('AREA', (9, -13, 10), (0, 0, 9), 700 * fill, (.70, .84, 1), 5).parent = r
def nightlight(r, k=1): world((.030, .055, .13), .8); light('SUN', (10, 8, 14), (0, 0, 0), .9 * k, (.55, .72, 1), .05).parent = r; light('AREA', (-9, -13, 12), (0, 0, 9), 420 * k, (.45, .62, 1), 5).parent = r
def hold(r, t=0, y=8.5, w=30, lamp_=(3.0, 1.0, 13.2), e=900, table_=1, ham=1, tz=5.6):
    """Below deck: planked side, frames, low beams, a hammock, casks, a lantern that swings"""
    boards(r, -w / 2, w / 2, -16, y + 1, 0, c=(.20, .125, .070), name='hd'); W = []
    for k in range(13): z = .6 + k * 1.2; W.append(timber((-w / 2, y + .02 * (z - 7) ** 2 * .8, z), (w / 2, y + .02 * (z - 7) ** 2 * .8, z), .35, 1.19, 30 + k, 26, (0, 0, 1)))
    [many(r, 'side', W[k::3], wm('sd%d' % k, tuple(np.array((.150, .085, .045)) * (.8, 1, 1.18)[k]), .75)) for k in range(3)]; F_ = wm('fr', (.105, .060, .033), .75, (5, 5, .6)); many(r, 'ribs', [timber((x, y - .3, 0), (x, y - .15, 15.6), .95, .8, i, 14) for i, x in enumerate(np.arange(-w / 2 + 2, w / 2, 5.2))], F_); many(r, 'beams', [timber((-w / 2, q, 15.2), (w / 2, q, 15.2), 1.0, 1.0, i + 9, 24, (0, 0, 1)) for i, q in enumerate((-9, -3.5, 2.2, 7.2))], F_); boards(r, -w / 2, w / 2, -16, y + 1, 16.0, c=(.14, .085, .048), name='hc')
    obj('bk', np.array([(-w, y + 1.8, -1), (w, y + 1.8, -1), (w, y + 1.8, 18), (-w, y + 1.8, 18)], float), np.array([[0, 1, 2, 3]]), mat('dark', darkm), smooth=False, parent=r)
def holdlamp(r, t, at=(3.0, 1.0, 13.6), e=900, sw=4): g = empty(r, at, (sw * math.sin(t * 1.4) * .5, sw * math.sin(t * 1.7), 0)); rope(g, [(0, 0, 1.4), (0, 0, -.5)], .05); lantern(empty(g, (0, 0, -2.2)), 1.15, e, flick(t)); return g
def holdlights(r, k=1): world((.09, .075, .07), .5); light('AREA', (-8, -13, 13), (0, 2, 8), 1100 * k, (1, .74, .46), 4).parent = r; light('AREA', (9, -11, 8), (0, 0, 8), 420 * k, (.50, .66, 1), 4).parent = r
def hammock(par, L=9, sag=2.0):
    q, w_ = np.meshgrid(np.linspace(-1, 1, 50), np.linspace(-1, 1, 24), indexing='ij'); v, f = grid(q * L / 2, w_ * 1.25 * (1 - .75 * np.abs(q) ** 3), -sag * (1 - q ** 2) + .75 * w_ ** 2 * (1 - q ** 2)); obj('hammock', v, f, clothm('ham', (.44, .39, .29), 40), parent=par); [rope(par, [(s * L / 2, 0, 0), (s * (L / 2 + 1.6), 0, 1.3)], .07) for s in (-1, 1)]
def cask(par, r0=1.3, h=4.0, bulge=.32, lid=1, c=0):
    tub(par, r0, r0, h, 0, 16, 3, bulge, 0)
    if lid: v, f = lathe([(.001, h - .22), (r0 - .06, h - .22)], 40); obj('head', v, f, wm('chd', (.22, .13, .066), .7, (6, .6, 6)), parent=par)
def plank_table(r, y=-2.0, z=5.6, w=11, d=4.4):
    many(r, 'ttop', [timber((-w / 2, y - d / 2 + (i + .5) * d / 4, z - .16), (w / 2, y - d / 2 + (i + .5) * d / 4, z - .16), d / 4 - .03, .32, 50 + i, 16, (0, 0, 1)) for i in range(4)], wm('tt', (.245, .145, .072), .55, (.6, 7, 7))); many(r, 'tleg', [timber((x, y + q, 0), (x, y + q, z - .3), .5, .5, 3, 7) for x in (-w / 2 + .8, w / 2 - .8) for q in (-d / 2 + .5, d / 2 - .5)], wm('fr', (.105, .060, .033), .75, (5, 5, .6)))
def mug(par, s=1, beer=1):
    """A pewter tankard"""
    g = sc_(par, (0, 0, 0), s); v, f = lathe([(.001, .04), (.42, .04), (.48, 0), (.50, .08), (.42, .16), (.38, .7), (.36, 1.12), (.39, 1.16), (.36, 1.18), (.33, 1.12), (.34, .2)], 44); M_ = mat('pewter', lambda: (lambda m: (m.bump(m.noise(7, 4), .25, .01), m.m)[1])(Mat('pewter', (.32, .33, .34), rough=.35, metal=1))); obj('mug', v, f, M_, parent=g); a = np.linspace(-1.4, 1.4, 16); v, f = tubes(np.stack([.38 + .30 * np.cos(a), 0 * a, .62 + .36 * np.sin(a)], 1)[None], np.full((1, 16), .055), 8); obj('ear', v, f, M_, parent=g)
    if beer: v, f = ico(1, 4); v = v * (.335, .335, .06) + (0, 0, 1.10); obj('beer', v, f, flatm('rum', (.10, .035, .008), .1), parent=g)
# ---------------------------------------------------------------- the ships from outside
def ropes(par, L, r=.045): [rope(par, q, r) for q in L]
def sailc(par, P_, bulge=1.2, c=(.62, .56, .44), n=30, seams=6, back_=0):
    a, b, d, e = [np.array(p, float) for p in P_]; U, V = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n), indexing='ij'); u, w = U[..., None], V[..., None]; p = (b * (1 - u) + a * u) * (1 - w) + (d * (1 - u) + e * u) * w; nrm = unit(np.cross(a - b, d - b) + 1e-6); p = p + nrm * bulge * (np.sin(np.pi * u) * np.sin(np.pi * np.clip(w * .85 + .1, 0, 1))); k = np.tile(np.array(c), (n * n, 1)); s = np.abs(((U * seams) % 1) - .5).ravel() > .45; k[s] *= .72; k *= (1 + .10 * noise3(p.reshape(-1, 3), .6, 3))[:, None]; v, f = grid(p[..., 0], p[..., 1], p[..., 2]); obj('sail', v, f, attrm('sailc', .95, (3, .3, .03), (50, .4, .008)), k, parent=par)
def shiphull(par, L, B, D, sheer, col, strake, fine=.55):
    (v, f), u, b, z, x = hullg(L, B, D, sheer, fine=fine); zz = np.interp(v[:, 0], x, z); c = np.tile(np.array(col), (len(v), 1)); c[v[:, 2] < -D * .42] = (.50, .46, .36); c[np.abs(v[:, 2] - zz + .75) < .22] = strake; ln = ((v[:, 2] - zz) * 3.2) % 1 < .10; c[ln] *= .55; obj('hull', v, f, attrm('hullm', .75, (2, .3, .03), (20, .3, .01)), c, parent=par); obj('deck', *grid(np.stack([x, x], 1), np.stack([-b, b], 1), np.stack([z, z], 1) - .75), flatm('dkp', DECK), parent=par); lines(par, [np.stack([x, s * b, z + .06], 1) for s in (-1, 1)], .16, flatm('rail', (.10, .06, .035)), 6); return lambda q: (float(np.interp(q, x, b)), float(np.interp(q, x, z)))
def sloop(par, t=0, flag=None, men=0):
    """A pirate sloop of about 1720, bow to -x, 30 long, water at z = -1.6"""
    H = shiphull(par, 30, 8.0, 4.4, 2.0, (.155, .080, .038), (.46, .31, .07)); M_ = wm('mst', (.40, .255, .12), .5, (5, 5, .5)); K = flatm('blkp', (.02, .018, .017)); beam(par, (-3.2, 0, -.5), (-3.9, 0, 27), .62, m=M_, n=8); beam(par, (-12.5, 0, 1.4), (-22.5, 0, 4.6), .42, m=M_, n=6); beam(par, (-3.3, -.2, 3.0), (13.0, -.9, 4.4), .36, m=M_, n=6); beam(par, (-3.6, -.2, 16.5), (6.5, -.9, 24.0), .30, m=M_, n=6); beam(par, (-9.0, -.9, 18.2), (1.4, -.9, 18.2), .28, m=M_, n=6)
    b = 1.5 + .2 * math.sin(t * 1.2); sailc(par, [(6.4, -1.0, 23.7), (-3.6, -.3, 16.3), (-3.4, -.3, 3.4), (12.8, -1.0, 4.6)], b); sailc(par, [(-4.2, 0, 21), (-4.2, 0, 20.9), (-22, 0, 4.7), (-6.5, -.5, 3.6)], b * .8, seams=5); sailc(par, [(-4.0, 0, 15.5), (-4.0, 0, 15.4), (-13.5, 0, 2.2), (-5.5, -.4, 2.8)], b * .5, seams=4); sailc(par, [(1.0, -.9, 25.0), (-8.6, -.9, 25.0), (-9.0, -.9, 18.3), (1.4, -.9, 18.3)], .9, seams=5); beam(par, (-8.8, -.9, 25.1), (1.2, -.9, 25.1), .22, m=M_, n=6)
    for s in (-1, 1): ropes(par, [[(-3.8, 0, 22), (x, s * H(x)[0], H(x)[1])] for x in (-2.0, -.8, .4, 1.6)])
    ropes(par, [[(-3.9, 0, 25), (-22.4, 0, 4.6)], [(-3.8, 0, 26), (13, -.9, 4.5)]])
    for x in (-8.5, -5.2, 3.2, 6.6, 10.0): y, z = H(x); v, f = block((1.3, .16, 1.0), 2, 6, .05, 0); [obj('port', v + (x, s * (y + .02), z - 1.55), f, K, parent=par) for s in (-1, 1)]; a, q = lathe([(.001, 0), (.20, 0), (.17, 1.3), (.22, 1.45), (.10, 1.46)], 14); [obj('muz', a[:, [0, 2, 1]] * (1, s, 1) + (x, s * (y + .05), z - 1.5), q, K, parent=par) for s in (-1, 1)]
    if flag is not None: jolly(empty(par, (-3.95, 0, 27 - 7.0 * (1 - flag))), 6.0, 4.0, t)
    return H
def merchant(par, t=0, flag=1, struck=0):
    """A three-masted merchantman, bow to -x, 44 long"""
    H = shiphull(par, 44, 11, 6.5, 3.4, (.25, .150, .070), (.62, .47, .16), .7); M_ = wm('mst', (.40, .255, .12), .5, (5, 5, .5)); beam(par, (-19, 0, 2.6), (-31, 0, 7.2), .55, m=M_, n=6)
    for x, h, w in ((-12, 30, 13), (1, 34, 15), (13, 25, 10)):
        beam(par, (x, 0, -.5), (x + .4, 0, h), .75, m=M_, n=8); q = [.20, .52, .80]
        for i, a in enumerate(q):
            z1 = h * (a + .28) if i < 2 else h * .98; z0 = h * a + .4; W = w * (1, .82, .60)[i] / 2; dk = 1 if struck < .5 else .30; beam(par, (x - .8, -W, z1), (x - .8, W, z1), .30, m=M_, n=6); sailc(par, [(x - .9, W * .96, z1), (x - .9, -W * .96, z1), (x - .9, -W, z1 - (z1 - z0) * dk), (x - .9, W, z1 - (z1 - z0) * dk)], -1.5 * dk, seams=6)
        for s in (-1, 1): ropes(par, [[(x + .3, 0, h * .8), (x + k, s * H(x + k)[0], H(x + k)[1])] for k in (.5, 1.8, 3.1)], .06)
    ropes(par, [[(-11.8, 0, 28), (-31, 0, 7.2)], [(1.3, 0, 32), (-12, 0, 20)], [(13.3, 0, 24), (1, 0, 22)]], .06)
    for i in range(4): x = 15.2 + i * 1.6; y, z = H(x); v, f = block((1.0, .12, 1.1), 2, 6, .04, 0); [obj('win', v + (x, s * (y + .03), z - 1.7), f, flatm('winp', (.03, .06, .09), .15), parent=par) for s in (-1, 1)]
    return H
def jolly(par, w=6, h=4, t=0, wind=1, fur_=0):
    """The black flag: a skull, crossed bones and an hourglass. Hoist at x=0, flies to +x, top at z=0"""
    def draw(d, W, H):
        d.rectangle([0, 0, W, H], fill=(17, 16, 18)); B = (226, 214, 188); K = (17, 16, 18); x, y, s = W * .50, H * .40, H * .235
        for a in (-1, 1):
            p, q = (x - a * s * 1.85, y + s * 1.05), (x + a * s * 1.85, y + s * 2.15); d.line([p, q], fill=B, width=int(s * .34))
            for e, k in ((p, 1), (q, -1)): [d.ellipse([e[0] + ox * s - s * .24, e[1] + oy * s - s * .24, e[0] + ox * s + s * .24, e[1] + oy * s + s * .24], fill=B) for ox, oy in ((-a * k * .06, -.18), (-a * k * .10, .20))]
        d.ellipse([x - s * 1.02, y - s * 1.12, x + s * 1.02, y + s * .62], fill=B); d.rounded_rectangle([x - s * .60, y + s * .2, x + s * .60, y + s * 1.12], s * .18, fill=B); d.polygon([(x - s * .98, y - s * .1), (x + s * .98, y - s * .1), (x + s * .62, y + s * .66), (x - s * .62, y + s * .66)], fill=B)
        for a in (-1, 1): d.ellipse([x + a * s * .44 - s * .29, y - s * .36, x + a * s * .44 + s * .29, y + s * .24], fill=K)
        d.polygon([(x, y + s * .16), (x - s * .15, y + s * .48), (x + s * .15, y + s * .48)], fill=K); d.line([(x - s * .46, y + s * .74), (x + s * .46, y + s * .74)], fill=K, width=int(s * .06))
        for i in range(-3, 4): d.line([(x + i * s * .145, y + s * .60), (x + i * s * .145, y + s * .98)], fill=K, width=int(s * .055))
    X, Z, c = geo('jollyc', lambda: raster(1, 1, draw, 300, 200)); u = (X + .5); a = wind * u ** .7; Y = a * (.55 * np.sin(u * 7.5 - t * 6.5 + Z * 1.2) + .22 * np.sin(u * 15 - t * 10 + Z * 3)) * w * .13; v, f = grid(u * w * (1 - .05 * wind), Y, (Z - .5) * h - .10 * w * u ** 2 * (1.2 - wind) + .05 * h * np.sin(u * 5 - t * 5)); o = obj('flag', v, f, attrm('flagm', .95, (4, .3, .02), (60, .5, .006), var=.85), c, parent=par); return o
# ---------------------------------------------------------------- small things
RULES = ['Every man has a vote.', 'No cards or dice for money.', 'Lights out at eight.', 'Keep your pistols clean.', 'No fighting on board.', 'Cheat the company,\nand be marooned.']
def page(par, w=4.6, h=6.4, curl=1, marks=3, size=.33, title=1):
    """The articles on a sheet of parchment that faces -y"""
    def go():
        X, Z = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(-1, 1, 120), indexing='ij'); e = 1 - .025 * np.abs(noise3(np.stack([X.ravel() * 3, Z.ravel() * 4, 0 * X.ravel()], 1), 2.2, 4)).reshape(X.shape); Y = -.35 * curl * np.clip(np.abs(Z) - .80, 0, 1) ** 1.5 * 6 * (Z > 0) ; v, f = grid(X * w / 2 * e, Y, Z * h / 2 * e); d = np.minimum(1 - np.abs(X), 1 - np.abs(Z)).ravel(); c = np.array((.60, .475, .285)) * (.62 + .38 * np.clip(d / .16, 0, 1))[:, None]; return v, f, c * (1 + .10 * noise3(v, .9, 3))[:, None]
    v, f, c = geo(('page', w, h, curl), go); obj('page', v, f, attrm('parch', .85, (3, .3, .02), (50, .25, .004)), c, parent=par); y = -.012; I_ = (.030, .014, .006)
    if title: text(par, 'ARTICLES', (0, y, h * .375), min(.70, w * .185), I_); lines(par, [np.array([(-w * .32, y, h * .315), (w * .32, y, h * .315)])], .012, flatm('inkl', I_))
    z = h * .255
    for i, s in enumerate(RULES): n = s.count('\n'); q = text(par, '%s.  %s' % (('I', 'II', 'III', 'IV', 'V', 'VI')[i], s.replace('\n', '\n      ')), (-w * .40, y, z - n * size * .5), size, I_); q.data.align_x = 'LEFT'; z -= size * 1.42 + n * size
    for i in range(marks): x = -w * .30 + i * w * .19; zz = -h * .375 + .10 * math.sin(i * 5); [lines(par, [np.array([(x + a * .16, y, zz - .16), (x - a * .15, y, zz + .17)])], .020, flatm('inkl', I_)) for a in (-1, 1)]
def quill(par, L=3.0):
    """Goose feather pen, its point at the origin, rising along +z"""
    q = np.linspace(0, 1, 40); C = np.stack([.18 * np.sin(q * 1.6) * L * .3, 0 * q, q * L], 1); v, f = tubes(C[None], (.045 * (1 - .6 * q) * np.clip(q * 14 + .15, 0, 1))[None], 8); obj('shaft', v, f, flatm('quil', (.68, .58, .40), .4), parent=par); s = q[14:]; A = C[14:]; V = []
    for k, w_ in ((-1, .26), (1, .42)): W = w_ * np.sin(np.pi * np.clip((s - .33) / .70, 0, 1)) ** .6 * (1 + .05 * np.sin(s * 90)); e = np.linspace(0, 1, 6); X = A[:, None, 0] + k * W[:, None] * e; v, f = grid(X, .02 * np.sin(e * 3)[None] + 0 * X, A[:, None, 2] + .35 * W[:, None] * e + 0 * X); obj('vane', v, f, clothm('vane', (.70, .67, .60), 80, .3), parent=par)
def card(par, suit='h', n=7, w=.82, h=1.22, back_=0):
    """An English card of the time: pips only, no numbers in the corners. Faces -y"""
    def draw(d, W, H):
        d.rectangle([0, 0, W, H], fill=(222, 206, 170)); c = (150, 24, 20) if suit in 'hd' else (22, 20, 22)
        if back_: d.rectangle([0, 0, W, H], fill=(196, 176, 138)); return
        L = {1: [(.5, .5)], 3: [(.5, .2), (.5, .5), (.5, .8)], 5: [(.28, .2), (.72, .2), (.5, .5), (.28, .8), (.72, .8)], 7: [(.28, .18), (.72, .18), (.5, .34), (.28, .5), (.72, .5), (.28, .82), (.72, .82)], 9: [(.28, .16), (.72, .16), (.28, .39), (.72, .39), (.5, .5), (.28, .61), (.72, .61), (.28, .84), (.72, .84)]}[n]
        for x, y in L:
            x, y, s = x * W, y * H, W * (.095 if n > 1 else .24)
            if suit == 'd': d.polygon([(x, y - s * 1.25), (x + s, y), (x, y + s * 1.25), (x - s, y)], fill=c)
            elif suit in 'hs': k = 1 if suit == 'h' else -1; [d.ellipse([x + a * s * .5 - s * .55, y - k * s * .35 - s * .55, x + a * s * .5 + s * .55, y - k * s * .35 + s * .55], fill=c) for a in (-1, 1)]; d.polygon([(x - s * 1.02, y - k * s * .12), (x + s * 1.02, y - k * s * .12), (x, y + k * s * 1.2)], fill=c)
            else: [d.ellipse([x + a * s - s * .55, y + b * s - s * .55, x + a * s + s * .55, y + b * s + s * .55], fill=c) for a, b in ((-.55, .2), (.55, .2), (0, -.6))]
            if suit in 'sc': d.polygon([(x, y), (x - s * .4, y + s * 1.3), (x + s * .4, y + s * 1.3)], fill=c)
    X, Z, c = geo(('card', suit, n, back_), lambda: raster(1, 1, draw, 70, 104)); v, f = grid(X * w, .03 * np.cos(X * 3) - .03, Z * h); obj('card', v, f, attrm('cardm', .6, (4, .15, .01), (60, .15, .003), var=.9), c, parent=par); v, f = block((w, .012, h), 1, 5, .004, 0); obj('cardb', v + (0, .012, 0), f, flatm('cardb', (.50, .42, .28)), parent=par)
def cobm(): m = Mat('cob', rough=.38, metal=1, attr=True); m.mul(m.ramp(m.noise(6, 5, .7), [(.36, (.45, .42, .40)), (.60, (1.05, 1.04, 1.02))])); m.bump(m.noise(16, 4), .4, .01); return m.m
def cob_geo(seed):
    """A piece of eight cut and struck by hand: uneven edge, a cross with lions and castles hinted at"""
    R = np.random.RandomState(seed); p = R.uniform(0, 6.28, 4); f = P.Field([-.34, -.34, -.08], [.34, .34, .08], .0095); X, Y, Z = f.x, f.y, f.z; a = np.arctan2(Y, X); r = np.hypot(X, Y); e = .265 + .016 * np.sin(2 * a + p[0]) + .013 * np.sin(3 * a + p[1]) + .008 * np.sin(7 * a + p[2]); f.add(np.maximum(r - e, np.abs(Z) - .022).astype(np.float32), .01, (.55, .54, .51)); f.d = np.broadcast_to(f.d, np.broadcast_shapes(X.shape, Y.shape, Z.shape)).copy().astype(np.float32)
    for q in (0, 1.5708): c, s = math.cos(q + .1 * seed), math.sin(q + .1 * seed); f.add(f.cap((-.19 * c, -.19 * s, .024), (.19 * c, .19 * s, .024), .014), .008); [f.add(f.cap((k * .19 * c - .05 * s, k * .19 * s + .05 * c, .024), (k * .19 * c + .05 * s, k * .19 * s - .05 * c, .024), .013), .008) for k in (-1, 1)]
    for q in range(4): x = .7854 + q * 1.5708 + .1 * seed; f.add(f.ell((.105 * math.cos(x), .105 * math.sin(x), .022), (.038, .034, .016)), .01)
    return f.mesh()
def cob(par, at, rot=(0, 0, 0), i=0, gold=0): v, f, c = geo(('cob', i % 4), lambda: cob_geo(i % 4)); o = obj('cob', v, f, mat('cobg' if gold else 'cob', cobm), c * ((1.35, .92, .32) if gold else 1), parent=par); o.location = at; o.rotation_euler = [math.radians(a) for a in rot]; return o
def stack(par, n, seed=0, gold=0, upto=None):
    R = np.random.RandomState(seed); [cob(par, (R.normal(0, .012), R.normal(0, .012), .025 + i * .050), (R.normal(0, 1.5), R.normal(0, 1.5), R.uniform(0, 360)), i, gold) for i in range(n if upto is None else upto)]
def coinheap(par, n, w=1, h=.4, seed=0, gold=0):
    R = np.random.RandomState(seed)
    for i in range(n): a = R.uniform(0, 6.28); q = math.sqrt(R.rand()); cob(par, (w * q * math.cos(a), w * .8 * q * math.sin(a), .05 + h * (1 - q ** 1.5) * R.uniform(.6, 1.05)), (R.normal(0, 16), R.normal(0, 16), R.uniform(0, 360)), i, gold)
def biscuit(par, s=1, bite=0, key='bis', h=.022):
    """Ship's biscuit: a hard round cake pricked with holes, about 1 across its half"""
    def go():
        f = P.Field([-1.15, -1.15, -.3], [1.15, 1.15, .3], h); X, Y, Z = f.x, f.y, f.z; a = np.arctan2(Y, X); r = np.hypot(X, Y); q = np.maximum(r - 1.0 - .02 * np.sin(a * 5 + 1) - .015 * np.sin(a * 9), np.abs(Z) - .125 - .02 * np.cos(r * 3)); f.add(np.broadcast_to(q, np.broadcast_shapes(X.shape, Y.shape, Z.shape)).astype(np.float32).copy(), .05, (.52, .35, .165)); R = np.random.RandomState(1)
        for i in range(-3, 4):
            for j in range(-3, 4):
                x, y = .27 * i + (.135 if j % 2 else 0), .25 * j
                if math.hypot(x, y) < .86: f.cut(f.cap((x, y, .02), (x, y, .3), .026, .036), .025, (.30, .17, .07))
        if bite: f.cut(f.ell((.95, -.45, 0), (.34, .32, .4)), .04, (.62, .46, .26)); f.cut(f.ell((.72, -.78, 0), (.26, .28, .4)), .04, (.62, .46, .26))
        v, q, c = f.mesh(); n = noise3(v, 2.4, 3); c = c * (1 + .16 * n + .10 * noise3(v, 7, 5))[:, None]; v = v + (.014 * noise3(v, 5, 7))[:, None]; return v, q, c
    v, f, c = geo((key, bite, h), go); obj('biscuit', v * s, f, mat('bism', lambda: (lambda m: (m.mul(m.ramp(m.noise(3, 5, .7), [(.32, (.70, .60, .50)), (.62, (1.12, 1.08, 1.02))])), m.bump(m.noise(14, 4, .7), .5, .02), m.bump(m.noise(60, 3), .4, .006), m.m)[3])(Mat('bis', rough=.9, attr=True))), c, parent=par)
def weevil(par, step=0, s=1):
    """A grain weevil: dark, ridged wing cases, long snout, elbowed feelers. Head towards -y, stands on z=0"""
    C_ = (.085, .030, .012)
    def go():
        f = P.Field([-.42, -1.15, 0], [.42, .85, .75], .016); E = f.ell; f.add(E((0, .30, .36), (.29, .50, .25)), .02, C_); f.add(E((0, -.30, .33), (.215, .34, .20)), .05); f.add(E((0, -.66, .30), (.125, .13, .12)), .05); f.add(f.path([(0, -.72, .29), (0, -.90, .23), (0, -1.05, .13)], [.060, .046, .048]), .03); X, Y, Z = f.x, f.y, f.z; f.d = (f.d + .011 * np.cos(X / np.sqrt(np.clip(1 - ((Y - .3) / .52) ** 2, .05, 1)) * 58) * (Y > -.02) * (Z > .3) + .012 * np.sin(X * 60) * np.sin(Y * 60) * (Y < -.05) * (Y > -.55)).astype(np.float32); f.cut(np.maximum(np.abs(X) - .006, .4 - Z + 9 * (Y < 0)).astype(np.float32), .02); [f.add(E((k * .10, -.70, .34), (.030,) * 3), .01, (.005, .004, .004)) for k in (-1, 1)]; return f.mesh()
    v, f, c = geo('weevil', go); M_ = mat('weev', lambda: (lambda m: (setattr(m.b.inputs['Coat Weight'], 'default_value', .5), m.m)[1])(Mat('weev', rough=.3, attr=True))); g = sc_(par, (0, 0, 0), s); obj('weevil', v, f, M_, c, parent=g); PT, RD = [], []
    for k in (-1, 1):
        for i, (y, a0) in enumerate(((-.42, -48), (-.02, 6), (.26, 44))): a = math.radians(a0 + 15 * math.sin(step + i * 2.1 + (k > 0) * 3.14)); d = np.array((k * math.cos(a), math.sin(a), 0)); p0 = np.array((k * .15, y, .24)); up = .06 * max(0, math.cos(step + i * 2.1 + (k > 0) * 3.14)); p1 = p0 + d * .30 + (0, 0, .13 + up); p2 = p1 + d * .22 + (0, 0, -.28); p2[2] = .05 + up; p3 = p2 + d * .14; p3[2] = .012 + up; PT.append([p0, (p0 + p1) / 2, p1, (p1 + p2) / 2, p2, p3]); RD.append([.045, .052, .048, .036, .026, .018])
        PT.append([(k * .045, -.92, .22), (k * .14, -.94, .27), (k * .27, -.90, .30), (k * .30, -1.0, .27), (k * .33, -1.10, .22), (k * .35, -1.17, .18)]); RD.append([.016, .015, .018, .017, .022, .032])
    v, f = tubes(np.array(PT, float), np.array(RD), 9); obj('wlegs', v, f, M_, np.tile(np.array(C_) * 1.2, (len(v), 1)), parent=g)
def grub(par, t=0, s=1, seed=0):
    """A fat pale larva with a brown head, curling and stretching"""
    q = np.linspace(0, 1, 60); k = 1.5 + .5 * math.sin(t * 3 + seed); a = (q - .5) * k * 1.6; L = 1.0 + .10 * math.sin(t * 6 + seed); C = np.stack([.62 * np.cos(a) - .5, .62 * np.sin(a) * L, .17 + .03 * np.sin(q * 9 - t * 7)], 1); r = .165 * np.sin(np.pi * np.clip(q * .90 + .08, 0, 1)) ** .55 * (1 + .07 * np.abs(np.sin(q * 34))); g = sc_(par, (0, 0, 0), s); v, f = tubes(C[None], r[None], 22); obj('grub', v, f, mat('grub', lambda: (lambda m: (m.bump(m.noise(9, 3), .2, .01), m.m)[1])(Mat('grub', (.74, .62, .40), rough=.35, sss=.45))), parent=g); a, b = ico(.105, 4); obj('ghead', a * (1, .9, .9) + C[-2], b, flatm('ghd', (.20, .070, .020), .3), parent=g)
def leatherm(): m = Mat('leath', rough=.62, attr=True); m.mul(m.ramp(m.noise(1.8, 5, .7), [(.32, (.55, .48, .42)), (.62, (1.15, 1.1, 1.05))])); m.bump(m.noise(8, 4, .7), .5, .03); m.bump(m.noise(34, 3, .7), .4, .008); return m.m
def satchel(par, s=1, hair_=1, flat_=0, n=9000):
    """A cowhide bag, hair still on parts of it. Hangs from its strap at z=0; front towards -y"""
    def go():
        f = P.Field([-1.35, -.7, -2.7], [1.35, .7, .3], .032); X, Y, Z = f.x, f.y, f.z; k = .34 * (1 - .6 * flat_); f.add(f.ell((0, 0, -1.45), (1.15, k, 1.0)), .1, (.215, .105, .046)); f.add(f.path([(-.85, 0, -.72), (0, .02, -.66), (.85, 0, -.72)], [.17, .15, .17]), .3); f.add(f.path([(-.80, -k * .8, -1.0), (-.45, -k * 1.15, -1.7), (0, -k * 1.2, -1.85), (.45, -k * 1.15, -1.7), (.80, -k * .8, -1.0)], [.06] * 5), .10, (.17, .080, .034)); f.d = (f.d + .02 * np.sin(X * 5 + 2 * np.sin(Z * 3)) + .012 * np.sin(X * 13 + Z * 7)).astype(np.float32); v, q, c = f.mesh(); return (v, q, c), pelt(v, q, lambda w: (noise3(w, 1.1, 5) > .05) & (w[:, 1] < .25), n, .20, .010, 3, (0, -.2, -.9))
    (v, f, c), (a, b) = geo(('satch', flat_, n), go); g = sc_(par, (0, 0, 0), s); obj('satchel', v, f, mat('leath', leatherm), c, parent=g); hair_ and obj('fur', a, b, furm((.30, .155, .065)), parent=g); q = np.linspace(-1, 1, 30); v, f = tubes(np.stack([.88 * q, 0 * q, -.75 + (1.3 if not flat_ else .5) * (1 - q ** 2) ** .8], 1)[None], np.full((1, 30), .075), 8); obj('strap', v * (1, .6, 1), f, mat('leath', leatherm), np.tile((.15, .07, .03), (len(v), 1)), parent=g); v, f = ico(.10, 3); obj('buck', v * (1, .5, 1) + (0, -.44, -1.80), f, mat('brass', brass), parent=g)
def strip(par, L=1.6, W=.8, hair_=1., seed=0, char=0, curl=.12):
    """A piece of hide: leather with the hair on, scraped up to `hair_` (1 all, 0 none), browned by the fire"""
    X, Y = np.meshgrid(np.linspace(-1, 1, 46), np.linspace(-1, 1, 26), indexing='ij'); e = 1 + .06 * np.sin(X * 5 + seed) * np.abs(Y) + .05 * np.sin(Y * 6 + seed); Z = curl * (X ** 2 + .4 * Y ** 2) + .05 * np.sin(X * 6 + seed * 2) * Y; T, f = grid(X * L / 2 * e, Y * W / 2 * e, Z + .05); B = T - (0, 0, .085); n = len(T); V = np.concatenate([T, B]); i = np.arange(n).reshape(46, 26); E = np.concatenate([i[0], i[1:, -1], i[-1, -2::-1], i[-2:0:-1, 0]]); E2 = np.roll(E, -1); f = np.concatenate([f, f[:, ::-1] + n, np.stack([E, E + n, E2 + n, E2], 1)]); c = np.array((.30, .150, .066)) * (1 - char) + np.array((.055, .025, .012)) * char; ed = np.clip((np.maximum(np.abs(X), np.abs(Y)).ravel() - .72) / .28, 0, 1); c = np.tile(c, (2 * n, 1)); c[:n] = c[:n] * (1 - .6 * char * ed)[:, None]; o = obj('strip', V, f, mat('leath', leatherm), c * (1 + .18 * noise3(V, 3, seed))[:, None], parent=par)
    if hair_ > .02:
        a, b = geo(('sthair', L, W, seed, curl), lambda: pelt(T, grid(X, Y, Z)[1][:, [0, 1, 2]], lambda s: s[:, 0] < 9, 5200, .20, .010, seed, (.7, 0, .1)))
        m = len(a) // 5200; q = a.reshape(5200, m, 3); on = q[:, 0, 0] > L / 2 * (1 - 2 * hair_); k = len(b) // 5200; bb = b.reshape(5200, k, -1); 
        if on.any(): obj('fur', a, bb[on].reshape(-1, b.shape[1]), furm((.30, .155, .065)), parent=par)
    return o
def knife(par, L=2.0): beam(par, (0, 0, -.85), (0, 0, 0), .20, .15, wm('kh', (.16, .085, .040), .5, (6, 6, .7)), 3, 6); v, f = block((.30, .035, L), 3, 14, .012, 0); q = np.clip((v[:, 2] + L / 2) / L, 0, 1); v[:, 0] = v[:, 0] * (1 - .75 * q ** 3) - .06 * q ** 3; v[:, 1] *= np.where(v[:, 0] < -.05, .4, 1); obj('blade', v + (0, 0, L / 2), f, mat('steel', steelm), parent=par)
def chest(par, open_=0, w=5.2, d=3.2, h=2.5, c=(.20, .115, .055)):
    """A sea chest with iron bands and a rounded lid; hinges at the back"""
    W = wm('ch', c, .6, (.6, 6, 6)); T = []; t = .22
    for s in (-1, 1): T += [timber((-w / 2, s * (d / 2 - t / 2), h * (k + .5) / 3), (w / 2, s * (d / 2 - t / 2), h * (k + .5) / 3), t, h / 3 - .02, k + 5 * s, 14, (0, 0, 1)) for k in range(3)]; T += [timber((s * (w / 2 - t / 2), -d / 2 + t, h * (k + .5) / 3), (s * (w / 2 - t / 2), d / 2 - t, h * (k + .5) / 3), t, h / 3 - .02, k + 9, 8, (0, 0, 1)) for k in range(3)]
    many(par, 'chest', T + [timber((-w / 2 + .1, 0, .1), (w / 2 - .1, 0, .1), d - .2, .2, 1, 10, (0, 0, 1))], W); I = mat('iron', iron_mat); g = empty(par, (0, d / 2, h), (-108 * open_, 0, 0)); a = np.linspace(0, np.pi, 11); R_ = d / 2; rz = .62
    many(g, 'lid', [timber((-w / 2, -R_ - R_ * .97 * math.cos((a[i] + a[i + 1]) / 2), R_ * rz * math.sin((a[i] + a[i + 1]) / 2) + .02), (w / 2, -R_ - R_ * .97 * math.cos((a[i] + a[i + 1]) / 2), R_ * rz * math.sin((a[i] + a[i + 1]) / 2) + .02), .16, .56, i, 14, (0, -math.sin((a[i] + a[i + 1]) / 2), -math.cos((a[i] + a[i + 1]) / 2) + .001)) for i in range(10)], W)
    for s in (-1, 1): v = np.array([(s * (w / 2 - .08), -R_ - R_ * .95 * math.cos(q), R_ * rz * .95 * math.sin(q)) for q in a]); obj('lend', np.concatenate([v, [(s * (w / 2 - .08), -R_, 0)]]), np.array([(i, i + 1, 11) for i in range(10)]), W, smooth=False, parent=g)
    for x in (-w * .34, w * .34):
        q = np.linspace(0, np.pi, 22); v, f = tubes(np.stack([0 * q + x, -R_ - R_ * 1.03 * np.cos(q), R_ * rz * 1.05 * np.sin(q) + .06], 1)[None], np.full((1, 22), .10), 6); obj('band', (v - (x, 0, 0)) * (1.8, 1, 1) + (x, 0, 0), f, I, parent=g); [many(par, 'iron', [timber((x, s * (d / 2 + .03), 0), (x, s * (d / 2 + .03), h), .36, .07, 3, 7)], I) for s in (-1, 1)]
    many(g, 'hasp', [timber((0, -d - .06, .25), (0, -d - .06, -.55), .34, .08, 3, 5)], I); many(par, 'lockp', [timber((0, -d / 2 - .04, h - .95), (0, -d / 2 - .04, h - .25), .75, .08, 3, 5)], I); return g
def hogshead(par, sugar=1):
    """A big cask of raw brown sugar, open at the top"""
    tub(par, 1.95, 1.95, 4.6, 0, 20, 5, .42, 0)
    if sugar:
        def go(): X, Y = np.meshgrid(np.linspace(-1.9, 1.9, 150), np.linspace(-1.9, 1.9, 150), indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); Z = 4.05 + .75 * np.exp(-(X ** 2 + Y ** 2) / 1.6) + (.07 * noise3(p, 1.6, 2) + .05 * noise3(p, 5, 3) + .025 * noise3(p, 14, 4)).reshape(X.shape); v, f = grid(X, Y, Z); return v, f[(np.hypot(v[f][:, :, 0], v[f][:, :, 1]) < 1.90).all(1)]
        def sm(): m = Mat('sugar', (.50, .27, .085), rough=.7); m.mul(m.ramp(m.noise(5, 5, .8), [(.34, (.62, .52, .42)), (.62, (1.2, 1.14, 1.0))])); m.bump(m.noise(26, 4, .8), .9, .03); m.b.inputs['Coat Weight'].default_value = .25; return m.m
        v, f = geo('sugar', go); obj('sugar', v, f, mat('sugar', sm), parent=par); R = np.random.RandomState(4)
        for i in range(26): a = R.uniform(0, 6.28); q = R.uniform(.2, 1.6); v, f = geo(('sl', i % 6), lambda: block((.3, .26, .22), i % 6, 7, .08, .06)); o = obj('slump', v * R.uniform(.5, 1.3), f, mat('sugar', sm), parent=par); o.location = (q * math.cos(a), q * math.sin(a), 4.10 + .75 * math.exp(-q * q / 1.6)); o.rotation_euler = tuple(R.uniform(0, 3, 3))
def bolt(par, L=4.2, r=.62, c=(.40, .05, .04), stripe=None):
    """A roll of cloth along x with a loose end"""
    q = np.linspace(0, 1, 260); a = q * 6.283 * 5; rr = .10 + (r - .10) * q; X = np.linspace(-L / 2, L / 2, 40); A, B = np.meshgrid(np.arange(260), X, indexing='ij'); y, z = rr * np.sin(a), rr * np.cos(a); y = np.r_[y, y[-1] - np.linspace(0, .5, 20)]; z = np.r_[z, z[-1] - .55 * np.linspace(0, 1, 20) ** 2 * .3]; n = len(y); A, B = np.meshgrid(np.arange(n), X, indexing='ij'); v, f = grid(B, y[A], z[A] + .012 * np.sin(B * 5 + A * .1)); col = np.tile(np.array(c), (len(v), 1)); 
    if stripe is not None: col[((v[:, 0] * 2.1) % 1) < .30] = stripe
    obj('bolt', v, f, attrm('cloth_', .95, (4, .3, .02), (46, .6, .012), var=.75), col, parent=par)
def tobacco(par, n=15, seed=1):
    """A bundle of cured leaves tied at the stalks (at the origin), leaves along +x"""
    R = np.random.RandomState(seed)
    for i in range(n):
        L = R.uniform(2.6, 3.6); W = R.uniform(.55, .8); X, Y = np.meshgrid(np.linspace(0, 1, 46), np.linspace(-1, 1, 15), indexing='ij'); w = W * np.sin(np.pi * np.clip(X * .93 + .05, 0, 1)) ** .75; an = R.normal(0, .16); up = R.uniform(-.12, .30); y = Y * w; z = .10 * np.abs(Y) * np.sin(X * 14 + Y * 6 + i) + .16 * Y ** 2 * w + .05 * np.sin(X * 22 + i) * Y + up * np.sin(X * 2.2) - .10 * X ** 2; x = X * L; v, f = grid(x * math.cos(an) - y * math.sin(an), x * math.sin(an) + y * math.cos(an), z + .03 * i); c = np.array(((.255, .125, .036), (.33, .175, .052), (.19, .085, .026))[i % 3]); k = np.tile(c, (len(v), 1)); vein = (np.abs(Y) < .06) | (np.abs(((X * 9 - np.abs(Y) * 1.6) % 1) - .5) > .455); k[vein.ravel()] = np.minimum(c * 1.55, 1); obj('leaf_', v, f, attrm('tob', .7, (5, .5, .03), (30, .4, .01), .15, var=.7), k, parent=par)
    q = np.linspace(0, 40, 160); rope(par, np.stack([.05 + q * .008, .26 * np.cos(q), .20 + .30 * np.sin(q)], 1), .05)
def bottle(par, h=1.5, r=.26, c=(.045, .13, .070), fill=.7, cork=1):
    def gm(): m = Mat('glass', c, rough=.06); m.b.inputs['Coat Weight'].default_value = 1; m.b.inputs['Transmission Weight'].default_value = .55; m.b.inputs['IOR'].default_value = 1.45; return m.m
    v, f = lathe([(.001, .03), (r * .9, 0), (r, .08), (r, h * .58), (r * .75, h * .72), (r * .36, h * .80), (r * .34, h * .94), (r * .48, h * .96), (r * .48, h), (r * .30, h)], 30); obj('bottle', v, f, mat('gl%s' % (c,), gm), parent=par); cork and obj('cork', *lathe([(r * .30, h - .05), (r * .32, h + .13), (.001, h + .14)], 16), flatm('cork', (.36, .22, .10)), parent=par)
def medchest(par, open_=1):
    """A surgeon's chest: bottles in their places, pewter jars, a drawer of tools"""
    chest_ = empty(par); W = wm('mc', (.27, .13, .055), .45, (.6, 6, 6)); w, d, h = 5.0, 2.8, 2.5; T = []
    for s in (-1, 1): T.append(timber((-w / 2, s * d / 2, h / 2), (w / 2, s * d / 2, h / 2), .16, h, 3 + s, 14, (0, 0, 1))); T.append(timber((s * w / 2, -d / 2, h / 2), (s * w / 2, d / 2, h / 2), .16, h, 6 + s, 9, (0, 0, 1)))
    T.append(timber((-w / 2, 0, .65), (w / 2, 0, .65), d, .12, 2, 9, (0, 0, 1))); [T.append(timber((x, -d / 2, 1.2), (x, d / 2, 1.2), .07, 1.1, 2, 6, (0, 0, 1))) for x in (-1.5, -.5, .5, 1.5)]; T.append(timber((-w / 2, 0, 1.2), (w / 2, 0, 1.2), .07, 1.1, 2, 9, (0, 0, 1))); many(chest_, 'mc', T, W); g = empty(par, (0, d / 2, h), (-100 * open_, 0, 0)); many(g, 'mlid', [timber((-w / 2, -d / 2, .10), (w / 2, -d / 2, .10), d + .16, .2, 7, 14, (0, 0, 1))], W); C_ = ((.045, .13, .070), (.03, .07, .16), (.20, .085, .020), (.40, .42, .38), (.09, .035, .012)); k = 0
    for j, y in enumerate((-.68, .68)):
        for i, x in enumerate((-2.0, -1.0, 0, 1.0, 2.0)):
            e = empty(chest_, (x, y, .72)); e.scale = (.92, .92, .75); k += 1
            if (i + 2 * j) % 4 == 3: v, f = lathe([(.001, 0), (.34, 0), (.36, .1), (.32, .5), (.36, 1.2), (.30, 1.35), (.36, 1.45), (.34, 1.55), (.001, 1.6)], 30); obj('jar', v, f, attrm('delft', .2, (3, .1, .01), (20, .1, .003), .5, var=.95), np.where((np.abs(v[:, 2:3] - .85) < .17) | (np.abs(v[:, 2:3] - .15) < .05), np.array((.05, .10, .33)), np.array((.66, .68, .66))), parent=e)
            else: bottle(e, 1.95 + .2 * ((i * 3 + j) % 3) / 2, .34, C_[(i * 2 + j) % 5]); v, f = grid(*np.broadcast_arrays(.345 * np.sin(np.linspace(-.8, .8, 9))[:, None], -.352 * np.cos(np.linspace(-.8, .8, 9))[:, None], np.linspace(.42, .88, 4)[None])); obj('label', v, f, mat('paper', paperm), parent=e)
def sandm(): m = Mat('sand', (.56, .43, .25), rough=.95); m.mul(m.ramp(m.noise(.7, 5, .7), [(.32, (.78, .72, .66)), (.62, (1.1, 1.08, 1.05))])); m.bump(m.noise(18, 4, .8), .4, .02); m.bump(m.noise(80, 2), .4, .005); return m.m
def sand_(): return mat('sand', sandm)
def sandbank(r, t, R0=9, h=1.5):
    fn = lambda p: h * np.exp(-((p[:, 0] / R0) ** 2 + (p[:, 1] / (R0 * .62)) ** 2) ** 1.4) * 1.6 - .75 + .05 * noise3(p, 1.1, 3) + .022 * np.sin(p[:, 1] * 7 + 1.5 * noise3(p, .8, 2))
    land(r, 40, 30, fn, 260, sand_(), key=('bank', R0, h)); return fn
