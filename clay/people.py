"""Clay people: a sculpted head with an acting face, a hood, hands with joints and a dressed body."""
import numpy as np
from sdf import Field, smin, smax
SKIN = (.62, .33, .215); RED = (.58, .20, .13); PALE = (.70, .43, .31); LIP = (.46, .17, .13); DIRT = (.135, .072, .036); INNER = (.10, .02, .015)
NEUTRAL = dict(brow_in=0, brow_out=0, lid_up=.55, lid_lo=.35, squint=0, open=0, wide=0, smile=0, pout=0, sneer=0, cheeks=0, jaw=0, asym=0, shutL=0)   # shutL = how far the left eyelid hangs shut, 0 to 1
MOOD = {   # what the face does; values add to NEUTRAL
    'tired':   dict(brow_in=.05, brow_out=-.05, lid_up=.28, lid_lo=.40, smile=-.35),
    'disgust': dict(brow_in=-.09, brow_out=.02, lid_up=.12, lid_lo=.12, squint=.7, smile=-.75, sneer=1, wide=.12, pout=.3, asym=.35),
    'dread':   dict(brow_in=.13, brow_out=-.03, lid_up=.95, lid_lo=.55, open=.35, smile=-.4),
    'gag':     dict(brow_in=.08, brow_out=-.06, lid_up=.02, lid_lo=.05, squint=1, open=.55, wide=.05, smile=-.7, sneer=.6),
    'shame':   dict(brow_in=.13, brow_out=-.07, lid_up=.25, lid_lo=.35, smile=-.85, pout=.3),
    'wry':     dict(brow_in=.0, brow_out=.07, lid_up=.48, lid_lo=.25, smile=.6, wide=.08, asym=.9),
    'effort':  dict(brow_in=-.08, brow_out=0, lid_up=.2, lid_lo=.15, squint=.8, open=.12, wide=.22, smile=-.35, sneer=.5),
    'laugh':   dict(brow_in=.05, brow_out=.04, lid_up=.20, lid_lo=.05, squint=1, open=.42, wide=.55, smile=1.15, cheeks=1),
    'neutral': {}}
def face(mood='neutral', **kw):
    p = dict(NEUTRAL); p.update(MOOD[mood] if isinstance(mood, str) else mood); p.update(kw); return p
def mix(a, b, t): return {k: a[k] * (1 - t) + b[k] * t for k in a}
EYE = lambda s: np.array([s * .295, -.625, .045]); ER = .175
def smear(f, amt, seed=0):   # dirt lies in patches and streaks, not evenly
    x, y, z = f.x + seed, f.y, f.z; n = np.sin(x * 5.1 + 1.7 * np.sin(z * 3.3) + 1) * np.sin(z * 4.3 + 1.9 * np.sin(x * 2.7 + 2) + y) + .55 * np.sin(x * 13 + 2 * np.sin(z * 9)) * np.sin(z * 11 + 2.2 * np.sin(y * 7 + x * 5)) + .25 * np.sin(x * 31 + z * 9) * np.sin(z * 27 - x * 12)
    t = np.clip((n - .05) / 1.15, 0, 1) ** 1.3 * amt * .85 * (1 + .25 * np.sin(x * 47 + 3 * np.sin(z * 31)) * np.sin(z * 53 + y * 21)); t = np.clip(t, 0, .88); f.c += (np.array(DIRT, np.float32) - f.c) * t[..., None]
def head(p, who=None, h=.022, dirt=.6):
    w = dict(skin=SKIN, nose=1., nosew=1., jaw=1., cheek=1., age=1., fat=0., chin=1.); w.update(who or {}); sk = w['skin']; red = tuple(np.array(sk) * (1.0, .62, .60)); o = p['open']; jd = o * .24 + p['jaw'] * .1
    f = Field([-1.02, -1.45, -2.0], [1.02, 1.12, 1.18], h); E, C = f.ell, f.cap
    f.add(E((0, .10, .26), (.80, .95, .84)), .1, sk)
    f.add(E((0, -.14, -.36), (.60 + .12 * w['fat'], .66, .74)), .25)
    for s in (-1, 1):
        f.add(E((s * (.44 + .1 * w['fat']), -.06, -.70 - jd * .5), (.19 * w['jaw'], .30, .24)), .22)
        f.add(E((s * .46, -.56, -.17 + .04 * p['cheeks'] + .03 * p['squint']), (.20, .17, .13 + .03 * p['cheeks'])), .16)
        f.add(E((s * .40, -.55, -.52), (.18 + .10 * w['fat'], .16 + .1 * w['fat'], .22)), .2)
        if w['fat'] < .3: f.cut(E((s * .60, -.62, -.50 - jd * .4), (.12, .16, .20)), .22)
    f.add(E((0, -.62, -.99 - jd), (.25 * w['chin'], .20, .17)), .22)
    f.add(E((0, -.70, -.62 - jd * .4), (.33, .20, .24)), .18)     # muzzle
    if jd > .001:   # the jaw drops as one piece: flesh from the cheeks to the chin
        g_ = min(1, jd / .09)
        for s in (-1, 1): f.add(f.path([(s * .45, -.34, -.62), (s * .36, -.52, -.80 - jd * .7), (s * .12, -.66, -.98 - jd)], [.155 * g_ - .12 * (1 - g_)] * 3), .16)
        f.add(f.cap((-.16, -.50, -.92 - jd * .9), (.16, -.50, -.92 - jd * .9), .21 * g_ - .12 * (1 - g_)), .16)
    f.cut(C((-.10, -.95, -.83 - jd * .8), (.10, -.95, -.83 - jd * .8), .05), .10)   # hollow under the lip
    if w.get('swell'): e_ = E((-.50, -.44, -.60), (.33, .30, .33 )); f.add(e_ + .33 * (1 - w['swell']), .22); f.tint(e_, (sk[0] * 1.15, sk[1] * .62, sk[2] * .60), .30, .55)   # a bad tooth
    for s in (-1, 1):   # brows, sockets
        a = p['asym'] * (s > 0); bi, bo = .235 + p['brow_in'] + a * .06, .225 + p['brow_out'] + a * .06
        f.cut(E((s * .29, -.90, .03), (.19, .13, .13)), .12)
        f.add(f.path([(s * .10, -.84, bi), (s * .32, -.83, (bi + bo) / 2 + .035), (s * .56, -.62, bo - .02)], [.085, .095, .07]), .09)
    k = w['nose']; W = w['nosew']; sn = .035 * p['sneer']     # nose with a bump, wings and nostrils
    f.add(f.path([(0, -.80, .20), (0, -.95, .02), (0, -1.03 - .10 * (k - 1), -.12), (0, -1.10 - .20 * (k - 1), -.30 + sn)], [.075, .085 * W, .10 * W, .125 * W]), .09, None)
    for s in (-1, 1): f.add(E((s * .115 * W, -.965, -.315 + sn * 1.4), (.075 * W, .095, .07)), .05)
    for s in (-1, 1): f.cut(E((s * .068 * W, -1.045 - .1 * (k - 1), -.405 + sn * 1.2), (.036, .05, .035)), .035, (.16, .05, .035))
    f.tint(E((0, -1.12, -.28), (.17, .16, .15)), red, .22, .85)
    for s in (-1, 1): f.tint(E((s * .47, -.68, -.22), (.17, .15, .12)), red, .22, .55); f.tint(E((s * .29, -.80, -.09), (.19, .13, .07)), tuple(np.array(red) * .72), .12, .5)
    # folds of an older face
    ag = w['age']; cx = .235 + .07 * p['wide'] + .02 * p['smile']; cz = -.625 + .11 * p['smile'] - jd * .35
    if ag > 0:
        for s in (-1, 1):
            f.cut(f.path([(s * .165, -.985, -.27 + sn), (s * .29, -.93, -.42 + .03 * p['smile']), (s * (cx + .115), -.83, cz + .03)], [.012, .02, .012]), .06 * ag)
            f.cut(f.path([(s * .13, -.905, -.10), (s * .26, -.875, -.155), (s * .42, -.77, -.125)], [.008, .012, .008]), .045 * ag)
            if p['squint'] > .3 or p['smile'] > .4:
                for q in (-.05, .03, .11): f.cut(C((s * .53, -.60, .05 + q * .5), (s * .66, -.42, .05 + q * 1.4), .008, .008), .03)
        n = max(p['brow_in'], p['brow_out'], 0) * 7
        for i in range(3): f.cut(f.path([(-.34, -.775 + .05 * i, .43 + .10 * i), (0, -.86 + .045 * i, .45 + .10 * i + .15 * p['brow_in']), (.34, -.775 + .05 * i, .43 + .10 * i)], [.006, .010, .006]), .03 + .03 * min(n, 1))
        if p['brow_in'] < -.03:
            for s in (-1, 1): f.cut(C((s * .045, -.93, .20), (s * .055, -.90, .34), .010, .008), .05)
    # mouth: opening first, then lips along its edge
    u = np.sin(np.linspace(-np.pi / 2, np.pi / 2, 13)); m = np.array([[t * cx, 0, 0] for t in u]); dep = -.905 - .05 * p['pout'] + .16 * u ** 2
    asy = p['asym'] * np.clip(u, 0, 1) ** 1.5 * .06; arch = p['smile'] * (.10 + .16 * o * (p['smile'] > 0)) * (u ** 2) ; mid = -.625 - jd * .28
    up = np.stack([m[:, 0], dep, mid + arch + asy + (o * .16 + .012) * (1 - u ** 2) ** .8], 1); lo = np.stack([m[:, 0], dep + .015 + jd * .1, mid + arch + asy - (o * .30 + .012) * (1 - u ** 2) ** .8], 1)
    if o > .04:   # a real mouth: dark inside, worn teeth, a tongue
        zc = mid - .07 * o; hh = .20 * o + .02
        zc = (up[6, 2] + lo[6, 2]) / 2; hh = (up[6, 2] - lo[6, 2]) / 2; hole = None
        for t_ in np.sin(np.linspace(-1.27, 1.27, 19)):
            a_, b_ = (np.array([np.interp(t_, u, q[:, k]) for k in range(3)]) for q in (up, lo)); X_, Z_ = f.x - a_[0], f.z; zc_ = np.clip(Z_, b_[2] + .012, a_[2] - .012) if a_[2] - b_[2] > .024 else (a_[2] + b_[2]) / 2
            Y_ = f.y - np.clip(f.y, a_[1] - .10, -.62); w_ = np.sqrt(X_ ** 2 + (Z_ - zc_) ** 2 + Y_ ** 2) - .022; hole = w_ if hole is None else smin(hole, w_, .03)
        f.cut(hole.astype(np.float32), .015, INNER)
        tw = .052; ln = min(max(.42 * hh, .018), .062); nt = int(cx * .80 / tw)   # a row of upper teeth, one of them short and dark
        for i in range(-nt, nt + 1):
            q = i * tw / cx; top = .7 * up[6, 2] + .3 * np.interp(q, u, up[:, 2]); y_ = np.interp(q, u, dep) + .075; bad = i == 2
            f.add(C((i * tw, y_, top + .06), (i * tw, y_ + .004, top - ln * (.35 if bad else 1 - .05 * (i % 2)) + .012), .0285, .0265), .004, (.40, .28, .13) if bad else (.60, .50, .33))
        f.add(E((0, -.64, zc - hh * .75), (cx * .55, .18, hh * .42)), .02, (.36, .10, .08))
    lr = .034 + .014 * p['pout'] - .010 * max(p['wide'], 0) * 2
    th = 1 - .62 * np.abs(u) ** 1.6
    f.add(f.path(up + (0, 0, lr * .72), lr * th * .92), .028); f.add(f.path(lo - (0, .0, lr * .85), lr * th * 1.18), .028)
    f.tint(np.minimum(f.path(up + (0, 0, lr * .72), lr * th * .92), f.path(lo - (0, .0, lr * .85), lr * th * 1.18)), tuple(np.array(sk) * (.80, .55, .52)), .035, .85)
    if o <= .04: f.cut(f.path((up + lo) / 2 + (0, -.045, 0), [.004] * 13), .022, tuple(np.array(sk) * .22))
    # eyelids wrap the eyeball
    for s in (-1, 1):
        e = EYE(s); f.cut(f.ell(e, (ER + .004,) * 3), .012, (.35, .10, .08)); a = p['asym'] * (s > 0) * .1
        cl = p.get('shutL', 0) * (s > 0); ua = np.radians(62 * min(1, p['lid_up'] + a) * (1 - cl) - 8 - 6 * cl); la = np.radians(-(50 * p['lid_lo'] * (1 - .6 * cl) + 4)); tilt = s * (.10 - 1.4 * (p['brow_in'] - p['brow_out']))
        sh = f.ell(e, (ER + .040,) * 3); hol = f.ell(e, (ER + .004,) * 3)
        U = f.plane(e, (tilt * .5, -np.sin(ua), -np.cos(ua))); D = f.plane(e, (0, -np.sin(-la), np.cos(la)))
        bk = f.plane(e + np.array([0, -.03, 0]), (0, 1, 0))
        for pl in (U, D): f.add(smax(smax(smax(sh, -hol, .012), pl, .018), bk, .04), .035, None)
        f.cut(f.path([e + (-.15, -.13, .13 + .05 * p['lid_up']), e + (0, -.185, .155 + .05 * p['lid_up']), e + (.15, -.13, .13 + .05 * p['lid_up'])], [.006, .010, .006]), .03)
        f.tint(np.maximum(np.abs(np.minimum(U, D)) if False else np.abs(U), sh - .02), (.10, .035, .02), .03, .8); f.tint(f.ell(e + (0, -.12, -.17), (.17, .10, .07)), tuple(np.array(red) * .6), .08, .45)
    for s in (-1, 1):   # ears and neck
        f.add(E((s * .80, .06, -.06), (.07, .17, .25)), .06); f.cut(E((s * .87, .02, -.04), (.05, .09, .15)), .05)
    f.add(C((0, .16, -.75), (0, .20, -2.2), .40, .46), .16)
    if dirt:
        smear(f, dirt)
    return f.mesh()

def hood(h=.030, col=(.16, .055, .035), up=1, seed=1, jd=0):
    f = Field([-2.1, -1.75, -3.1], [2.1, 1.75, 1.75], h); E = f.ell
    if up:
        f.add(E((0, .13, .19), (1.0, 1.13, 1.05)), .1, col); f.add(f.path([(0, .75, .55), (0, 1.15, .30), (.08, 1.35, -.35), (.1, 1.3, -1.0)], [.34, .22, .13, .09]), .25)
        f.add(f.cap((0, .16, -.5), (0, .16, -1.7), .80, .92), .3)
    else: f.add(f.path([(-.5, .15, -1.25), (0, .75, -1.15), (.5, .15, -1.25)], [.32, .5, .32]), .3, col); f.add(f.path([(-.55, .1, -1.35), (-.3, -.55, -1.6), (.3, -.55, -1.6), (.55, .1, -1.35)], [.26, .22, .22, .26]), .25)
    f.add(E((0, .14, -2.05), (1.80, 1.14, .74)), .35)
    a = np.arctan2(f.x, -(f.y - .1)); z = f.z   # cloth falls in folds, deeper towards the hem
    fold = .034 * (np.sin(a * 13 + seed + 1.6 * np.sin(z * 1.5 + a * 2)) + .6 * np.sin(a * 5 + seed * 2)) * np.clip((-1.0 - z) / .9, 0, 1) + .030 * np.sin(z * 8 + 2.2 * np.sin(a * 2.5 + seed)) * np.clip((-.6 - z) * 2, 0, 1) * np.clip((z + 2.2) * 2, 0, 1)
    f.d = (f.d + fold).astype(np.float32)
    if up:   # soft wool: gathers round the crown and the throat
        b = np.arctan2(f.x, z - .1); f.d = (f.d + (.018 * np.sin(b * 11 + 2.4 * np.sin(f.y * 3 + seed)) + .016 * np.sin(z * 15 + 3 * np.sin(a * 2 + seed))) * np.clip(1.6 - np.abs(z + .3), 0, 1)).astype(np.float32)
        f.cut(E((0, .06, .10), (.885, 1.0, .97)), .04); f.cut(f.cap((0, .16, -.6), (0, .16, -1.6), .62, .72), .1)
        op = E((0, -1.12, -.20 - jd * .55), (.70, .82, .93 + jd * .55)); f.cut(op, .06)
        t = np.linspace(0, 2 * np.pi, 25); f.add(f.path([(.735 * np.sin(q), -.68 + .22 * abs(np.sin(q)) ** 2 + .10 * max(0, np.cos(q)) + .02 * np.sin(q * 11), -.20 - jd * .55 + (.955 + jd * .55) * np.cos(q)) for q in t], [.082 + .010 * np.sin(q * 7) for q in t]), .09)
    f.cut(f.ell((0, .14, -2.75), (1.70, 1.06, .85)), .08)
    return f.mesh()
def coif(h=.026, col=(.48, .42, .32), up=0):
    f = Field([-1, -1.1, -1], [1, 1.2, 1.25], h); f.add(f.ell((0, .10, .26), (.835, .985, .88)), .05, col); up or f.add(f.ell((0, .0, -.2), (.86, .85, .75)), .15); f.cut(f.ell((0, .10, .26), (.80, .95, .845)), .02); f.cut(f.ell((0, -.14, -.36), (.70, .72, .74)), .02); f.cut(f.ell((0, -.98, -.42 + up), (.95, 1.05, 1.02)), .03)
    a = np.arctan2(f.x, f.z); f.d = (f.d + .004 * np.sin(a * 13 + 3 * np.sin(f.y * 5))).astype(np.float32); return f.mesh()
def hand(curl=(.3, .3, .35, .4), thumb=.3, spread=.12, side=1, skin=SKIN, h=.020, dirt=.8, scale=1, lines=1):
    """Wrist at 0, fingers along +z, palm faces -y; curl 0 = straight, 1 = fist. side=1: thumb at -x"""
    f = Field([-.75, -.95, -.62], [.75, .45, 1.55], h); f.add(f.cap((0, 0, -.22), (0, 0, .05), .150, .175), .1, skin)
    f.add(f.ell((0, 0, .34), (.32, .15, .36)), .14); f.add(f.ell((-.20 * side, -.09, .22), (.15, .14, .24)), .10); f.add(f.ell((.20 * side, -.05, .22), (.11, .12, .24)), .1)
    red = tuple(np.array(skin) * (.95, .60, .56)); tips = []
    for i, (L, R) in enumerate(((.44, .088), (.50, .092), (.46, .086), (.36, .074))):
        x = (-.225 + .15 * i) * side; ang = (-spread * 1.3 + spread * .9 * i) * side; p = np.array([x, .0, .56 - .035 * abs(i - 1.2)]); th = 0; pts = [p]; rs = [R * 1.05]
        for j, q in enumerate((.42, .33, .25)):
            th += curl[i] * (1.45, 1.55, 1.05)[j]; dx = np.array([np.sin(ang) * np.cos(th), -np.sin(th), np.cos(ang) * np.cos(th)]); p = p + dx * L * q * 1.28; pts.append(p); rs.append(R * (.98, .92, .78)[j])
        f.add(f.path(pts, rs), .045); up = np.cross(dx, (side, 0, 0)); up = up / np.linalg.norm(up); up = up if up[1] > 0 or th > 1.5 else -up
        for q in pts[1:3]: f.add(f.ell(q + np.array([0, .02, 0]), (R * 1.02,) * 3), .05)
        for q in pts[:3 if lines else 0]:   # creases where the finger folds
            w_ = np.array([np.cos(ang), 0, -np.sin(ang)]) * R * .75; c_ = q - up * R * .98; f.cut(f.cap(c_ - w_, c_ + w_, .009, .009), .035, None)
        f.tint(f.ell(pts[1], (R * 1.3,) * 3), red, .1, .5); f.tint(f.ell(pts[3], (R * 1.2,) * 3), red, .1, .45)
        nl = pts[3] + up * R * .62 + dx * .015; f.add(f.ell(nl, (R * .60, R * .42, R * .66)), .012, (.58, .40, .28)); f.tint(f.ell(pts[3] - up * R * .55, (R * 1.05, R * 1.0, R * 1.35)), tuple(.6 * np.array(skin) + .4 * np.array(red)), .05, 1.0); tips.append(p)   # the nail's colour stays on its own side
    b = np.array([-.24 * side, -.10, .16]); t1 = b + np.array([-.21 * side * (1 - thumb * .5), -.10 - .18 * thumb, .24]); t2 = t1 + np.array([(-.08 + .22 * thumb) * side, -.05 - .10 * thumb, .19]); t3 = t2 + np.array([(.0 + .16 * thumb) * side, -.02 - .03 * thumb, .14])
    f.add(f.path([b, t1, t2, t3], [.13, .105, .092, .072]), .10); f.tint(f.ell(t2, (.12,) * 3), red, .1, .5)
    if lines:
        for L_ in ([(-.30, .30), (-.10, .40), (.10, .36), (.30, .42)], [(-.02, .255), (.06, .22), (.15, .12), (.22, .02)]): f.cut(f.path([(x * side, -.150 - .03 * (x < -.05) - .02 * (abs(x) < .2), z) for x, z in L_], [.006, .010, .010, .006]), .035)   # lines of the palm
    else: [f.tint(f.path([(x * side, -.15, z) for x, z in L_], [.05] * 4), tuple(np.array(red) * .85), .05, .28) for L_ in ([(-.30, .30), (-.10, .40), (.10, .36), (.30, .42)], [(-.02, .255), (.06, .22), (.15, .12), (.22, .02)])]
    if dirt:
        smear(f, dirt, 3)
    v, F_, c = f.mesh(); return v * scale, F_, c
def elbow(s, w, hint, L1=1.95, L2=1.75):
    s, w, hint = map(lambda q: np.array(q, float), (s, w, hint)); d = w - s; n = np.linalg.norm(d); n2 = min(n, (L1 + L2) * .995); u = d / n; a = (L1 ** 2 - L2 ** 2 + n2 ** 2) / (2 * n2); k = np.sqrt(max(L1 ** 2 - a * a, 0)); hint = hint - u * (hint @ u); hint = hint / np.linalg.norm(hint); return s + u * a + hint * k
def body(arms, legs=None, shirt=0, h=.045, col=(.11, .12, .075), lean=(0, 0, 0), sleeve=.55, seed=2, skirt=1, belt=(.07, .035, .018), hose=(.12, .075, .045), fat=0, patches=1, soak=None, skin=SKIN, purse=1, thigh=.56, lap=0):
    """arms: [(wrist, elbow hint), ...] in body space (neck at 0,.15,-1.6). legs: [(ankle, knee hint), ...]"""
    lo = np.array([-2.0, -1.4, -6.8]); hi = np.array([2.0, 1.5, -1.3]); P = [np.array(a[0]) for a in arms]
    P += [elbow(np.array([s * 1.22 * (1 + .35 * fat), .15, -2.25]), a[0], a[1]) for s, a in zip((-1, 1), arms)]
    for q in P: lo = np.minimum(lo, q - .8); hi = np.maximum(hi, q + .8)
    if legs:
        for a in legs: lo = np.minimum(lo, np.array(a[0]) - (.8, 1.2, .8)); hi = np.maximum(hi, np.array(a[0]) + .8); kn = elbow(np.array([0, .12, -5.0]), a[0], a[1], 2.75, 2.65); lo = np.minimum(lo, kn - 1.3); hi = np.maximum(hi, kn + 1.3)
    lo = np.minimum(lo, [-2.6, -1.6, -7]); hi = np.maximum(hi, [2.6, 1.6, -1.2])
    f = Field(lo, hi, h); E, C = f.ell, f.cap; W = 1 + .35 * fat; f.has = False
    f.add(E((0, .15, -2.75), (1.28 * W, .82 * W, 1.05)), .1, col); f.add(E((0, .10, -3.9), (1.05 * W, .74 * W + .3 * fat, 1.1)), .4)
    if skirt: f.add(C((0, .12, -4.6), (0, .12, -6.9), 1.0 * W, 1.36 * W), .35)
    A = []
    for s, (w, hint) in zip((-1, 1), arms):
        S = np.array([s * 1.22 * W, .15, -2.25]); e = elbow(S, w, hint); w = np.array(w); m = e + (w - e) * sleeve; f.add(f.path([S, e], [.50, .40]), .28); f.add(f.path([e, m], [.41, .37]), .12); u = (m - e) / np.linalg.norm(m - e); A.append((e, m, w, u)); f.add(f.path([m - u * .16, m + u * .02], [.42, .42]), .05)
    X, Y, Z = f.x, f.y, f.z; a = np.arctan2(X, -Y); r = .045 * np.sin(a * 8 + seed + .8 * np.sin(Z * 1.4)) * np.clip((-4.3 - Z), 0, 1) + .030 * np.sin(Z * 6.5 + 2.2 * np.sin(X * 2.1 + seed)) * np.exp(-((Z + 4.0) / .55) ** 2) + .012 * np.sin(Z * 5 + 3 * np.sin(X * 1.7 + seed) + 2 * Y)
    f.d = (f.d + r).astype(np.float32)
    if skirt: f.cut(f.z + 6.62 + .07 * np.sin(a * 5 + seed) + .04 * np.sin(a * 11), .05); f.cut(C((0, .12, -7.3), (0, .12, -7.9), 1.12 * W, 1.2 * W), .05)   # hem, open below
    if not skirt and legs: f.tint(np.maximum(f.z + 4.42, np.hypot(f.x, f.y - .1) - 1.05 * W), hose, .03)   # no shirt showing below the waistband
    t = np.linspace(0, 2 * np.pi, 19)
    if belt is not None: f.add(f.path([(1.08 * W * np.sin(q), .12 - 1.03 * W * np.cos(q), -4.45 + .04 * np.sin(q * 2)) for q in t], [.13] * 19), .03, belt)
    for (px, pz, sx, sz, cc) in ((.55, -3.55, .34, .30, (.16, .11, .065)), (-.50, -5.45, .38, .42, (.07, .085, .10))):
        q = np.maximum(np.abs(X - px + .1 * (Z - pz)) - sx, np.abs(Z - pz) - sz); on = (Y < 0); f.d = np.where(on, f.d - .022 * np.clip(-q / .04, 0, 1), f.d).astype(np.float32); t_ = (np.clip(-q / .03, 0, 1) * on)[..., None] if patches else 0; f.c += (np.array(cc, np.float32) - f.c) * t_
        st = (np.abs(q + .045) < .014) & on & (np.sin((X + Z) * 60) > 0); f.c = np.where(st[..., None] & bool(patches), np.float32(.35), f.c)
    if purse: f.add(E((-.66 * W, -.86 * W, -4.95), (.27, .20, .36)), .04, belt); f.add(f.cap((-.66 * W, -.88 * W, -4.4), (-.66 * W, -.92 * W, -4.75), .07), .04, belt)
    if shirt:   # linen shirt: a band at the neck, a slit with a lace, gathers
        f.d = (f.d + .020 * np.sin(X * 17 + 1.5 * np.sin(Z * 2)) * np.clip((Z + 3.4) / 1.2, 0, 1) * (Y < 0)).astype(np.float32); q = np.linspace(0, 2 * np.pi, 21); f.add(f.path([(.56 * np.sin(k), .14 - .52 * np.cos(k), -1.86 - .10 * np.cos(k)) for k in q], [.085] * 21), .05, tuple(np.array(col) * 1.12))
        f.cut(f.cap((0, -.55, -1.95), (.02, -.80, -2.95), .035, .012), .06, tuple(np.array(col) * .35))
        for z_ in (-2.2, -2.45, -2.7): f.add(f.cap((-.10, -.52 - .30 * (-1.9 - z_), z_ + .04), (.11, -.52 - .30 * (-1.9 - z_), z_ - .04), .020), .015, (.20, .13, .07))
    for e, m, w, u in A:   # bare forearm
        f.add(f.path([m - u * .3, w], [.24, .165]), .025, skin)
    if legs:
        for s, (an, hint) in zip((-1, 1), legs):
            H = np.array([s * .55, .12, -5.0]); kn = elbow(H, an, hint, 2.75, 2.65); an = np.array(an); th = H + (kn - H) * thigh; f.add(f.path([H + (kn - H) * min(thigh, .9), kn, an], [.44, .41, .30]), .04, hose); f.add(f.path([H, th], [.58, .53]), .06, col if skirt else hose);   # the tunic lies over the thigh
            f.add(E(an + (0, -.38, -.18), (.33, .66, .25)), .12, (.05, .028, .016)); f.add(C(an + (0, 0, .25), an + (0, 0, -.1), .36, .33), .06, (.05, .028, .016))
    if legs and lap:   # the tunic stretches from thigh to thigh
        L_, R_ = ([(np.array([k * .55, .12, -5.0]), elbow(np.array([k * .55, .12, -5.0]), a_[0], a_[1], 2.75, 2.65)) for k, a_ in zip((-1, 1), legs)])
        for q in np.linspace(.1, thigh - .02, 7): f.add(C(L_[0] + (L_[1] - L_[0]) * q + (0, 0, .10), R_[0] + (R_[1] - R_[0]) * q + (0, 0, .10), .30), .22, col)
        q_ = np.exp(-((Z + 4.6) / .9) ** 2); f.d = (f.d + .022 * np.sin(Y * 7 + 2.5 * np.sin(X * 1.9 + seed) + 1.5 * np.sin(X * 4)) * q_ * (Y < -.9)).astype(np.float32)
    if soak is not None:   # wet to just above the muck, and dirty over that
        e_ = Z - soak - .62 - .10 * np.sin(a * 3 + seed) - .07 * np.sin(a * 8 + 2 * Z) - .03 * np.sin(a * 21)
        f.c += (np.array((.050, .027, .010), np.float32) - f.c) * np.clip(np.clip(1 - (e_ - .16) / .10, 0, 1) * .93 + np.clip(1 - e_ / 1.1, 0, 1) * .38, 0, .95)[..., None].astype(np.float32)
    return f.mesh()
