"""The Vajont dam, 9 October 1963, shot by shot, printed as woodblocks (wood.py). Sources: Wikipedia, Vajont Dam and Monte Toc (262 m arch dam; about 260 million cubic metres fell at 10:39 in the evening in under a minute; the wave went far over the crest; the dam stands almost undamaged; the slope moved about 20 cm a day; the lake was being lowered); ASDSO damfailures.org; Scientific American; Il Post and L'Espresso (Tina Merlin warned for years and was taken to court, and cleared); The New World (the football on television, the telephone message); italia.it (the bell tower of Pirago, left standing). Not exact: faces, clothes, the houses, the bar, the court, the shape of the water."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from vajont import *
WOOD = 1; KW = {}
mo = lambda m, u, bl=(): blink(F(m) if isinstance(m, str) else m, u, bl)
ST = lambda o=.14: F('dread', open=o, lid_up=1.05, brow_in=.18, squint=0)
WARMF = lambda o=0: F('neutral', smile=.55, open=o, lid_up=.55, squint=.25)
GRIM = F('neutral', brow_in=-.06, smile=-.35, lid_up=.5)
HOLD = lambda x=1.0, z=-3.3: ((x, -2.2, z), (.9, .5, -.6))
HGL = (dict(curl=(.45, .48, .50, .55), thumb=.5), aim((-.35, -1, .15), (-1, .1, 0)))
REST_T = [((-1.0, -2.3, -3.6), (-.9, .4, -.6)), ((1.0, -2.3, -3.6), (.9, .4, -.6))]; HRT = [(REST, aim((.3, -1, -.1), (0, 0, -1))), (REST, aim((-.3, -1, -.1), (0, 0, -1)))]
def townmap(r, n=1, out=0., lit_=1):
    """Longarone: rows of houses on the flat valley floor, the gorge mouth behind"""
    R = np.random.RandomState(11); L = []
    for j, y in enumerate((2, 15, 29, 44)):
        x = -46 - 4 * (j % 2)
        while x < 48:
            w = R.uniform(7, 11); L.append((x + w / 2, y + R.uniform(-2, 2), 0, w, R.uniform(7, 9), R.uniform(7, 12), R.uniform(-9, 9))) if not (abs(x + w / 2 - 15) < 7 and j == 1) else None; x += w + R.uniform(1.0, 4.5)
    homes(r, L, lit_, 3, out)
def valley(x, y):
    p = np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1); n = noise3(p, .05, 2).reshape(np.shape(x)); a = np.maximum(0, y - 62 - 6 * n); g = np.exp(-((x - 4) / (5 + .22 * a)) ** 2); return (58 * (1 - np.exp(-a / 26)) + 9 * n * np.clip(a / 20, 0, 1)) * (1 - .96 * g) - .2
def valleyc(X, Y, Z): g = greens(X, Y, Z, .10); n = noise3(np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1), .12, 5).reshape(X.shape); rk = (Z > 14 + 9 * n) & (np.sin(Z * .8 + 3 * n) > -.1); return np.where(rk[..., None], np.where((n > 0)[..., None], LS1, LS2), g)
def backdam(r, s=.62, at=(4, 118, 0)): e = empty(r, at); e.scale = (s * 1.25, s, s * 1.25); dam(e)
class A:   # Tonight, this dam will not break.
    d = (0, 1.98)
    def set(s, r): night(r, e=3.3, k=.7); stars(r, (10, 190), 232, 120, 5); gorge(r); stream(r); dam(r)
    def act(s, r, u, t): z = u / 1.98; cam((lerp(-3.0, -2.2, z), lerp(-62, -54, z), lerp(7, 8.5, z)), (0, 0, lerp(21, 22.5, z)), 31)
class B:   # But about two thousand people below it are going to die.
    d = (1.98, 5.25)
    def set(s, r): night(r, ((.10, .17, .25), 70, 260, .55), e=3.0, k=.7); ground(r, valley, valleyc, (-100, 100), (-40, 190), (420, 420), 'val', 1.2); townmap(r); tower(r, (15, 15, 0), .78); backdam(r)
    def act(s, r, u, t): z = u / 3.27; cam((lerp(-9, -2, z), lerp(-52, -44, z), lerp(34, 29, z)), (4, 40, lerp(14, 13, z)), 31)
class C:   # In town, the bars are full.
    d = (5.25, 7.45)
    def set(s, r): bar(r); rtable(r, (0, 0, 0), 5.0, 3.2); [glass(r, (x, y, 5.0)) for x, y in ((-1.9, -.9), (1.7, -1.2), (.4, 1.3))]; bottle(r, (-.3, -.1, 5.0)); rtable(r, (11.5, 8, 0), 5.0, 2.6); box(r, (-11.5, 9.6, 4.1), (11, 3.2, 8.2), flat('bw2', (.25, .115, .050)), 1, .06); box(r, (-11.5, 9.4, 8.4), (11.8, 4.0, .5), flat('ttop', (.50, .29, .115)), 1, .06); [bottle(r, (x, 13.0, 12.2), c, 1.0) for x, c in ((-15, (.06, .14, .07)), (-13.6, (.34, .10, .04)), (-12.2, (.06, .14, .07)), (-10.8, (.40, .28, .08)), (-9.4, (.05, .12, .16)))]; box(r, (-12, 13.0, 12.0), (9.5, 1.5, .35), flat('bw3', (.34, .165, .070)), 1, .03)
    def act(s, r, u, t):
        q = math.sin(u * 3); telly(r, (6.6, 12.2, 15.6), t, .92); box(r, (6.6, 12.4, 12.3), (8.6, 3.2, .4), flat('bw3', (.34, .165, .070)), 1, .03)
        sit(r, 'rino', (-4.6, 1.2, 0), 52, WARMF(.35 + .25 * q), [REST_T[0], ((1.5, -1.9, -2.3 + .12 * q), (1, .2, -.7))], [HRT[0], (OPEN, aim((-.1, -.6, .8), (-.6, -.5, 0)))], rot=(0, 0, 12), lean=4)
        sit(r, 'ugo', (4.5, 1.2, 0), -50, mo(WARMF(), u, (1.1,)), REST_T, HRT, rot=(3 * q, 0, -8), lean=3); sit(r, 'beppe', (.3, 4.8, 0), 4, WARMF(.15 + .1 * q), REST_T, HRT, rot=(0, 3 * q, 14))
        some(r, 'oste', (-10.5, 12.0, 0), 20, WARMF(), [((-1.0, -2.1, -2.0), (-1, .3, -.5)), ((1.0, -2.1, -2.0), (1, .3, -.5))], HRT, rot=(0, 0, 10)); sit(r, 'toni', (10.2, 6.6, 0), 150, 'neutral', REST_T, HRT); z = u / 2.2; cam((lerp(-1.5, .6, z), lerp(-19, -17.5, z), 11.2), (.3, 3, 9.2), 27)
class D:   # There's football on TV.
    d = (7.45, 9.36)
    def set(s, r): bar(r, .55); box(r, (0, 12.0, 8.0), (11, 4.0, .5), flat('bw3', (.34, .165, .070)), 1, .03); [beam(r, (x, 13.2, 4.6), (x, 10.6, 7.7), .35, m=flat('bw2', (.25, .115, .050)), n=5) for x in (-4, 4)]; bottle(r, (-6.9, 12.2, 8.2), (.34, .10, .04), 1.1) if 0 else None
    def act(s, r, u, t): telly(r, (0, 12.0, 11.7), t, 1.05); z = u / 1.91; q = math.sin(u * 4); some(r, 'beppe', (-3.7, 2.2, -2.2), 176, 'neutral', rot=(-6, 0, 4 + 2 * q)); some(r, 'toni', (3.5, 1.2, -3.2), 186, 'neutral', rot=(-8 - 2 * q, 0, -4)); cam((lerp(.8, -.2, z), lerp(-12.5, -10.5, z), 10.0), (0, 12, lerp(10.4, 10.9, z)), 33)
class E:   # And a message says: maybe a little water over the dam tonight.
    d = (9.36, 12.95)
    def set(s, r): bar(r); phone(r, (2.9, 12.95, 10.6)); box(r, (-7.5, 13.3, 12), (4.8, .3, 6.2), flat('bw3', (.34, .165, .070)), 1, .05); box(r, (-7.5, 13.1, 12), (4.0, .2, 5.4), flat('npane', (.035, .075, .14)), 1, .01); [box(r, (-7.5 + a, 12.95, 12 + b), (w, .2, h), flat('bw3', (.34, .165, .070)), 1, .02) for a, b, w, h in ((0, 0, .25, 5.4), (0, 0, 4.0, .25))]
    def act(s, r, u, t):
        z = u / 3.59; lo = .5 + .5 * math.sin(u * 1.6); e = some(r, 'ugo', (-.2, 8.6, 0), 24, mo(F('neutral', brow_in=.06 + .05 * z, smile=-.1, lid_up=.72, open=.05), u, (.8, 2.6)), [DN[0], ((1.42, -.42, -.28), (1, -.2, -.9))], [HDN[0], (dict(curl=(.62, .62, .62, .62), thumb=.55), aim((-.15, -.25, 1), (-1, .1, 0)))], rot=(1.5 * math.sin(u * 2), 0, 2 + 3 * lo), gaze=(.10 * math.sin(u * 1.3), .02))
        handset(e, (1.30, -.14, .02), (8, 0, 0)); q = np.linspace(0, 1, 60); c = np.array([(1.25, 8.1, 9.45), (2.3, 9.0, 5.6), (2.7, 11.8, 6.2), (2.9, 12.6, 9.1)]); B_ = ((1 - q) ** 3)[:, None] * c[0] + (3 * q * (1 - q) ** 2)[:, None] * c[1] + (3 * q ** 2 * (1 - q))[:, None] * c[2] + (q ** 3)[:, None] * c[3]; lines(r, [B_], .045, flat('bake', (.040, .040, .050), .3), 6); cam((lerp(-1.6, -.9, z), lerp(-4.0, -1.6, z), 10.6), (.55, 8.6, lerp(9.7, 10.2, z)), 40)
class G:   # Nothing to be alarmed about.
    d = (12.95, 14.55)
    def set(s, r): bar(r); rtable(r, (0, 0, 0), 5.0, 3.2); bottle(r, (1.8, .2, 5.0)); glass(r, (-1.5, -.9, 5.0))
    def act(s, r, u, t): z = u / 1.6; q = math.sin(min(1, u / .7) * math.pi / 2); a = [((-1.9, -1.9, -2.6 + .9 * q), (-1, .3, -.6)), ((1.9, -1.9, -2.6 + .9 * q), (1, .3, -.6))]; h = [(OPEN, aim((-.5, -.8, .25), (.1, .2, 1))), (OPEN, aim((.5, -.8, .25), (-.1, .2, 1)))]; sit(r, 'rino', (0, 3.4, 0), 0, mo(WARMF(.18 * q), u, (1.1,)), a, h, rot=(0, 7 * q, -4)); sit(r, 'beppe', (-6.8, 5.8, 0), 34, WARMF(), REST_T, HRT, rot=(0, 0, 12)); sit(r, 'ugo', (6.6, 6.0, 0), -32, 'neutral', REST_T, HRT, rot=(0, 0, -14)); cam((lerp(.5, 0, z), lerp(-12.5, -11, z), 9.4), (0, 3, 7.9), 36)
class H:   # But above the lake, a mountain is moving.
    d = (14.55, 17.28)
    def set(s, r): night(r, ((.11, .19, .26), 60, 230, .6), e=3.3, k=.7); basin(r, .9)
    def act(s, r, u, t): z = u / 2.73; lake(r, t); slab_(r, .045 + .035 * z, 5 + 7 * z); cam((lerp(12.5, 11.5, z), lerp(-27, -23, z), lerp(25, 27, z)), (-17, 33, lerp(11, 12, z)), 25)
class I:   # Locals call it, the mountain that walks.
    d = (17.28, 19.53)
    def set(s, r):
        pr(fog=((.60, .55, .42), 60, 220, .5)); sun(r, 3.5, (-9, -11, 13), (1, .90, .76)); sky(r, EV, 0, 95, 240); e = empty(r, (7, 40, 0)); e.scale = (.9,) * 3; basin(e, 1, far=0, front=1); peaks(r, 190); lake(e, 2.0); slab_(e, .07, 20); ground(r, lambda x, y: np.where(y < 9, 0, -.5 * (y - 9)) + .12 * np.sin(x * .8 + y), lambda X, Y, Z: greens(X, Y, Z, .5), (-40, 40), (-14, 24), (240, 140), 'path', 1)
        [beam(r, (x, 7.4, -.3), (x + .1, 7.4, 4.3), .34, m=flat('post', (.33, .19, .085)), n=6, seed=i) for i, x in enumerate(np.arange(-20, 21, 5))]; [beam(r, (-22, 7.4, z), (22, 7.4, z + .15), .22, m=flat('post', (.33, .19, .085)), n=14, seed=5) for z in (1.9, 3.6)]
    def act(s, r, u, t): z = u / 2.25; some(r, 'nonno', (-2.9, 2.6, 0), 14, mo(F('dread', open=.14, lid_up=.8), u, (1.3,)), [((-3.1, -.4, -.3 + .05 * math.sin(u * 5)), (-.2, .8, -.8)), DN[1]], [(dict(OPEN, curl=(.05, .78, .8, .8)), aim((-.9, .5, .30), (0, -.3, -1))), HDN[1]], rot=(0, 0, -24), gaze=(-.10, 0)); some(r, 'nonna', (2.2, 1.8, 0), -6, mo(F('dread', open=.06, lid_up=.85), u, (.7,)), CLASP, HCL, rot=(-2, 0, -18), s=.92); cam((lerp(1.2, .4, z), lerp(-18.5, -17, z), 10.6), (-.5, 0, lerp(8.9, 9.1, z)), 30)
CLASP = [((-.34, -1.45, -2.9), (-1, .2, -.5)), ((.34, -1.45, -2.9), (1, .2, -.5))]; HCL = [(FIST, aim((.35, -.5, .8), (1, 0, 0))), (FIST, aim((-.35, -.5, .8), (-1, 0, 0)))]
class J:   # One reporter warned about it for years.
    d = (19.53, 22.25)
    def set(s, r): pr(fog=None); world((.95, .80, .58), .60); light('SUN', (-7, -12, 13), (0, 0, 0), 2.8, (1, .88, .66), .05).parent = r; box(r, (0, 9, 10), (60, .5, 30), flat('jw', (.34, .40, .32)), 1, .03); box(r, (0, -.6, 4.7), (13, 5.4, .5), flat('ttop', (.50, .29, .115)), 1, .05); [box(r, (-5.0, .2, 5.15 + .34 * i), (2.9, 2.1, .32), flat('ppr%d' % (i % 2), ((.76, .71, .58), (.64, .58, .44))[i % 2]), i, .03) for i in range(5)]; L = printed(empty(r, (-8.2, 8.6, 13.4)), 5.2, 6.2, [], (.70, .68, .56)); g = empty(r, (-8.2, 8.5, 13.4)); X = np.linspace(-2.2, 2.2, 30); lines(g, [np.stack([X, 0 * X, k * .62 + .55 * np.sin(X * 1.1 + k * .6) - 1.0], 1) for k in range(5)], .035, flat('ink_', (.10, .10, .13)), 4); lines(g, [np.array([(-1.7, -.05, 1.4), (-.9, -.05, .1), (0, -.05, .9), (.9, -.05, .1), (1.8, -.05, 1.5)])], .09, flat('redl', (.66, .07, .05)), 5)
    def act(s, r, u, t): z = u / 2.72; typewriter(r, (.2, -1.2, 4.95), t, .80) if 0 else None; g = empty(r, (.3, -1.3, 4.95), (0, 0, 180)); typewriter(g, (0, 0, 0), t, .74); k = lambda p: .14 * max(0, math.sin(t * 17 + p)); sit(r, 'tina', (.3, 3.0, 0), 0, mo(F('neutral', brow_in=-.07, lid_up=.55, smile=-.2), u, (.6, 2.0)), [((-.75, -2.55, -2.55 + k(0)), (-1, .3, -.4)), ((.75, -2.55, -2.55 + k(2)), (1, .3, -.4))], [(REST, aim((.15, -1, -.25), (0, 0, -1))), (REST, aim((-.15, -1, -.25), (0, 0, -1)))], rot=(7, 0, 2 * math.sin(u)), gaze=(0, -.16), lean=3); cam((lerp(9.2, 8.4, z), lerp(-7.6, -7.0, z), 11.9), (-1.0, 1.6, lerp(8.3, 8.5, z)), 34)
class K:   # The dam's builders took her to court.
    d = (22.25, 24.28)
    def set(s, r): pr(fog=None); world((.90, .80, .62), .55); light('SUN', (-7, -12, 13), (0, 0, 0), 2.7, (1, .90, .72), .05).parent = r; box(r, (0, 16, 12), (80, .6, 34), flat('bw2', (.25, .115, .050)), 1, .03); [box(r, (x, 15.6, 12), (.8, .6, 34), flat('bw3', (.34, .165, .070)), 1, .03) for x in np.arange(-24, 25, 8)]; box(r, (0, 9.5, 5.4), (22, 2.2, 10.8), flat('bench_', (.42, .22, .085)), 1, .08); box(r, (0, 9.2, 10.9), (23, 3.2, .5), flat('ttop', (.50, .29, .115)), 1, .05); [box(r, (x, 8.3, 5.2), (4.6, .2, 7.0), flat('bw3', (.34, .165, .070)), 1, .05) for x in (-8, -2.7, 2.7, 8)]; box(r, (0, -3, -.2), (80, 60, .4), flat('floor_', (.44, .30, .17)), 1, .02); [lines(r, [np.array([(-4 * a, 15.2, 21), (4 * a, 15.2, 21)])], .14, flat('gold', (.72, .50, .12), .3), 5) for a in ()]
    def act(s, r, u, t): z = u / 2.03; [some(r, 'judge', (x, 12.2, 4.6), a, mo(GRIM, u, (.5 + .3 * i,)), rot=(8, 0, 0), who=w, hcol=h) for i, (x, a, w, h) in enumerate(((-5.4, 14, dict(age=.7, nose=1.05), (.10, .08, .06)), (0, 0, dict(age=1.0, nose=1.2, jaw=1.1), (.56, .54, .50)), (5.4, -14, dict(age=.8, nose=1.0, nosew=1.15), (.30, .28, .25))))]; some(r, 'tina', (-.5, .3, 0), 142, mo(F('neutral', brow_in=-.07, lid_up=.6, smile=-.1), u, (1.2,)), rot=(-7, 0, -38), gaze=(-.05, .03)); cam((lerp(4.4, 3.6, z), lerp(-12.5, -11.3, z), 10.0), (.3, 6, lerp(11.3, 11.5, z)), 30)
class M:   # Now it slides twenty centimetres a day.
    d = (24.28, 26.64)
    def set(s, r): pr(fog=((.60, .55, .42), 50, 200, .5)); sun(r, 3.6, (-9, -11, 13), (1, .92, .78)); sky(r, EV, 0, 80, 200); peaks(r, 150, (20, 40)); R = np.random.RandomState(5); firs(r, [(a, b, -.3 + .02 * b, c) for a, b, c in zip(np.r_[R.uniform(-40, -7, 16), R.uniform(7, 40, 16)], R.uniform(18, 60, 32), R.uniform(12, 20, 32))])
    def act(s, r, u, t):
        z = u / 2.36; w = lerp(.9, 1.5, z); dr = lerp(1.1, 1.75, z); ed = lambda y: .55 * np.sin(y * .7) + .28 * np.sin(y * 1.9 + 1) + .05 * (y + 4)
        def half(sd):
            def hh(x, y): e = ed(y); in_ = (x - e) * sd; return np.where(in_ > w / 2, 0, -12.) * 1.0 - (dr if sd > 0 else 0) + .10 * np.sin(x * 1.3 + y) * np.clip(in_ - w / 2, 0, 1)
            X, Y = np.meshgrid(np.linspace(0, 1, 90) ** 1.6, np.linspace(-16, 60, 260), indexing='ij'); Xw = ed(Y) + sd * (w / 2 + X * 34); Z = -(dr if sd > 0 else 0) + .10 * np.sin(Xw * 1.3 + Y) + .02 * Y * (Y > 0); Z = Z - .25 * np.exp(-X * 60); obj('side', *(lambda v, f: (v, f if sd > 0 else f[:, ::-1]))(*grid(Xw, Y, Z)), vcol('side', .95), greens(Xw, Y, Z, .45, 4).reshape(-1, 3), parent=r)
            y = np.linspace(-16, 60, 260); q = np.linspace(0, 1, 30); Q, YY = np.meshgrid(q, y, indexing='ij'); n = noise3(np.stack([Q.ravel() * 5, YY.ravel(), 0 * Q.ravel()], 1), .6, 3 + sd).reshape(Q.shape); XX = ed(YY) + sd * (w / 2) * (1 - .8 * Q) + .16 * n * Q; ZZ = -(dr if sd > 0 else 0) + .02 * YY * (YY > 0) - .15 - 8 * Q; b = np.sin(ZZ * 4 + 2 * n); cc = np.where((Q < .05)[..., None], (.16, .095, .045), np.where((b > .2)[..., None], ROCK[1], ROCK[2])) * (1 - .55 * Q)[..., None]; obj('wall', *(lambda v, f: (v, f if sd < 0 else f[:, ::-1]))(*grid(XX, YY, ZZ)), vcol('side', .95), cc.reshape(-1, 3), parent=r)
        half(-1); half(1); e0 = float(ed(0)); a, b = e0 - w / 2 - .7, e0 + w / 2 + .7
        for x, z0 in ((a, 0), (b, -dr)): box(r, (x, 0, z0 + 1.4), (.42, .36, 3.4), flat('stake', (.70, .62, .44)), 2, .04); box(r, (x, 0, z0 + 3.0), (.46, .40, .5), flat('redl', (.66, .07, .05)), 2, .03)
        q = np.linspace(0, 1, 30); P_ = np.stack([a + (b - a) * q, 0 * q - .2, 2.3 + (-dr) * q], 1); v = np.concatenate([P_ + (0, 0, .17), P_ - (0, 0, .17)]); i = np.arange(29); obj('tape', v, np.stack([i + 30, i + 31, i + 1, i], 1), flat('tape', (.78, .56, .10)), smooth=False, parent=r); many(r, 'tick', [(CUBE[0] * (.035, .03, .16 if k % 5 else .28) + (a + (b - a) * p, -.23, 2.3 - dr * p + .06), CUBE[1]) for k, p in enumerate(np.linspace(.04, .96, 24))], flat('ink_', (.10, .10, .13)))
        kn = [((-.75, -1.6, -5.9 - 2.4), (0, -1, .6)), ((.6, .9, -8.0), (0, -1, -.3))]; f = empty(r, (a - 2.4, 1.6, 7.9 - .2), (16, 0, 38)); per(f, 'ing', mo(F('dread', open=.10, lid_up=.85), u, (1.5,)), [((-.9, -1.9, -4.3), (-1, .3, -.3)), ((1.5, -2.2, -3.6), (1, .3, -.4))], [(REST, aim((.1, -.6, -.8), (.5, 0, -.3))), (FIST, aim((.1, -.6, -.8), (-1, 0, 0)))], kn, rot=(-4, 0, -6), gaze=(.04, -.14)); cam((lerp(3.0, 2.0, z), lerp(-15, -13.5, z), 7.2), (-1.5, 1.5, 4.0), 33)
class N:   # At ten thirty-nine,
    d = (26.64, 28.05)
    def set(s, r): bar(r, .8)
    def act(s, r, u, t): z = u / 1.41; clock(r, (0, 13.3, 12.2), 22, 39, 1.55); cam((lerp(.9, .4, z), lerp(0, 2.2, z), 11.6), (0, 13, 12.2), 40)
class O:   # the whole side of it drops into the lake.
    d = (28.05, 30.17)
    def set(s, r): night(r, ((.11, .19, .26), 60, 230, .6), e=3.5, k=.75); basin(r, 1.0)
    def act(s, r, u, t):
        k = min(1, (u / 2.0)) ** 1.7; slab_(r, .03 + .90 * k, 8); fr = -6 + 15 * k; lake(r, t, surge=lambda X, Y: 11 * k * np.exp(-((X - fr - 2) / 3.6) ** 2) * np.exp(-((Y - 32) / 24) ** 4)); R = np.random.RandomState(int(5)); L = []
        for i in range(int(800 * min(1, k * 2.2))): y = 34 + min(14, max(-16, R.normal(0, 10))); ph = (R.rand() + u * .8) % 1; L.append(((fr + 2 + R.normal(0, 2.2) + 3 * ph, y, 7 * k + 9 * k * (ph * 2 - 2 * ph * ph) + R.uniform(0, 2)), R.uniform(.25, .95) * (.55 if y < 24 else 1)))
        L and foamballs(r, L); z = u / 2.12; sh = .16 * k; cam((9 + sh * math.sin(t * 47), -24 + 2 * z, 17 + sh * math.sin(t * 39)), (-7, 32, 9), 27)
class Q:   # The water has only one way to go.
    d = (30.17, 32.58)
    def set(s, r): night(r, ((.11, .19, .26), 60, 230, .6), e=3.5, k=.75); basin(r, 1.0)
    def act(s, r, u, t):
        z = u / 2.41; slab_(r, .96, 8); f = lerp(8, 58, z ** 1.15); H_ = lerp(9, 17, z); S = lambda X, Y: H_ * np.exp(-((Y - f) / 7.5) ** 2) * (1 + .12 * np.sin(X * .9 + t * 3)); lake(r, t, 1.5, .3, x=(-2, 27), surge=S); R = np.random.RandomState(7); L = []
        for i in range(900): x = R.uniform(-1, 25); ph = (R.rand() + u * 1.1) % 1; L.append(((x, f + 2.5 - 6 * ph + R.normal(0, 1.2), 1.5 + H_ * (.96 + .30 * math.sin(ph * math.pi)) - 3.4 * ph + R.normal(0, .5)), R.uniform(.25, 1.0) * (1 - .4 * ph)))
        foamballs(r, L); cam((13 + .1 * math.sin(t * 40), lerp(-30, -18, z), lerp(23, 27, z)), (4, 50, lerp(8, 10, z)), 30)
class R_:   # Up, and over. A hundred metres above the dam.
    d = (32.58, 35.59)
    def set(s, r): night(r, e=3.5, k=.75); stars(r, (10, 190), 232, 120, 5); gorge(r); stream(r); dam(r)
    def act(s, r, u, t): z = u / 3.01; k = min(1, z * 1.02) ** 1.25; leap(r, t, k); sh = .10 + .25 * k; cam((lerp(-4.5, -2.5, z) + sh * .5 * math.sin(t * 43), lerp(-58, -66, z), lerp(6, 8, z) + sh * .5 * math.sin(t * 51)), (0, 0, lerp(25, 27, z)), 29)
class S_:   # Four minutes later,
    d = (35.59, 36.84)
    def set(s, r): night(r, ((.10, .17, .25), 70, 260, .55), e=3.4, k=.8, tone=.62); box(r, (0, 12, 14), (60, 1, 40), flat('wl', (.60, .45, .28)), 1, .03); [(box(r, (x, 11.3, 11), (6.0, .3, 9.4), flat('bw2', (.25, .115, .050)), 1, .05), box(r, (x, 11.1, 11), (5.2, .2, 8.6), glow(WARM, 1.0), 1, .01), [box(r, (x + a, 10.95, 11 + b), (w, .2, h), flat('bw2', (.25, .115, .050)), 1, .02) for a, b, w, h in ((0, 0, .3, 8.6), (0, 1.2, 5.2, .3))], [box(r, (x + q * 4.3, 11.1, 11), (2.4, .35, 9.4), flat('shut', (.10, .24, .18)), 1, .05) for q in (-1, 1)]) for x in (-7.5, 7.5)]
    def act(s, r, u, t): z = u / 1.25; w = .12 * math.sin(t * 16); some(r, 'anna', (-2.0, 1.5, 0), 20, ST(.30), [((-1.0, -1.5, -2.2), (-1, .2, -.4)), ((1.4, -1.7, -3.6), (1, .2, -.5))], [(REST, aim((.5, -.3, .8), (.3, .9, 0))), (REST, aim((.0, -.8, -.5), (-1, 0, 0)))], rot=(-10, 0, 10 + w), gaze=(.08, .10)); some(r, 'toni', (1.9, -.4, 0), 8, ST(.22), rot=(-14, 0, 10), gaze=(.08, .10), s=.72); R = np.random.RandomState(3); lit(many(r, 'leafs', [(ico(1, 1)[0] * (.30, .05, .16) @ np.array(Matrix.Rotation(t * 9 + i, 3, 'Y')).T + (-14 + ((R.rand() * 28 + u * 24) % 28), R.uniform(-5, 4), 2 + R.rand() * 14 + .7 * math.sin(t * 6 + i)), ico(1, 1)[1]) for i in range(34)], flat('leaf', (.50, .26, .06)))) if 0 else many(r, 'leafs', [(ico(1, 1)[0] * (.28, .06, .16) @ np.array(Matrix.Rotation(t * 9 + i, 3, 'Y')).T + (-14 + ((R.rand() * 28 + u * 24) % 28), R.uniform(-4, 5), 2 + R.rand() * 14 + .7 * math.sin(t * 6 + i)), ico(1, 1)[1]) for i in range(34)], flat('leaf', (.50, .26, .06))); cam((lerp(.3, .0, z), lerp(-13.5, -12, z), 8.9), (-.2, 2, lerp(9.7, 9.9, z)), 35)
class T:   # the town is gone.
    d = (36.84, 37.95)
    def set(s, r): night(r, ((.16, .22, .27), 50, 200, .6), e=3.0, k=.8); ground(r, lambda x, y: valley(x, y) + .5 * noise3(np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1), .25, 4).reshape(x.shape), lambda X, Y, Z: np.where((Z < 2.5)[..., None], np.where((noise3(np.stack([X.ravel(), Y.ravel() * 2, 0 * X.ravel()], 1), .2, 6).reshape(X.shape) > .1)[..., None], (.40, .36, .30), (.30, .27, .23)), valleyc(X, Y, Z)), (-100, 100), (-50, 190), (420, 420), 'mud', 1.2); rubble(r, 700, (-60, 60), (-34, 62), 3, (.12, .55), lambda x, y: math.hypot(x - 6, y - 12) > 4.5); tower(r, (6, 12, -.3), .95); backdam(r)
    def act(s, r, u, t): z = u / 1.11; cam((lerp(-6, -5, z), lerp(-46, -43, z), lerp(13, 14, z)), (3.5, 30, 15.5), 32)
class U:   # The dam is still standing today.
    d = (37.95, 40.18)
    def set(s, r): dayl(r, e=3.9); gorge(r); stream(r); dam(r)
    def act(s, r, u, t): z = u / 2.23; cam((lerp(4.5, 2.0, z), lerp(-58, -63, z), lerp(11, 8, z)), (0, 0, lerp(23, 21.5, z)), 31)
class V:   # It was never the wall they should have watched.
    d = (40.18, 42.48)
    def set(s, r): dayl(r, e=3.9); e = empty(r, (0, 0, 0)); gorge(r); dam(r); stream(r); e.location = (0, 0, 0)
    def act(s, r, u, t): z = u / 2.3; cam((lerp(-7.5, -5.5, z), lerp(-15, -13.5, z), lerp(35.5, 36.5, z)), (5, 6, lerp(26, 27, z)), 30)
class W:   # It was the mountain.
    d = (42.48, 99)
    def set(s, r):
        dayl(r, e=3.9); basin(r, 1.0); fn = lambda x, y: -1.2 + 9.5 * np.exp(-((x - 3) / 11) ** 4) * np.exp(-((y - 33) / 27) ** 6) * (1 - .22 * np.clip((x - 2) / 10, -1, 1)) + 1.6 * noise3(np.stack([np.ravel(x), np.ravel(y), 0 * np.ravel(x)], 1), .16, 2).reshape(np.shape(x)); ground(r, fn, lambda X, Y, Z: np.where((noise3(np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1), .35, 8).reshape(X.shape) > .42)[..., None], ROCK[0], greens(X, Y, Z, .2, 6)), (-20, 26), (-22, 66), (220, 320), 'dry', 1.2)
        R = np.random.RandomState(2); firs(r, [(x, y, float(fn(np.array([x]), np.array([y]))[0]) - .2, h) for x, y, h in zip(R.uniform(-8, 15, 300), R.uniform(6, 60, 300), R.uniform(1.6, 3.2, 300))], 'firs4')
    def act(s, r, u, t): z = min(1, u / 2.1); cam((lerp(14, 12.5, z), lerp(-30, -25, z), lerp(25, 28, z)), (-15, 34, lerp(11, 12, z)), 25)
SHOTS = [A, B, C, D, E, G, H, I, J, K, M, N, O, Q, R_, S_, T, U, V, W]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
