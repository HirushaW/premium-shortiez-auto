"""The story, shot by shot. Every shot: set() once, act(u, t) for each pose (u = seconds into the shot)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from town import *
ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, (x - a) / (b - a)))); lerp = lambda a, b, t: a + (b - a) * t; V3 = lambda a, b, t: tuple(lerp(np.array(a, float), np.array(b, float), t))
F = P.face; M = lambda a, b, t: P.mix(F(a) if isinstance(a, str) else a, F(b) if isinstance(b, str) else b, t)
def blink(p, u, at): k = max([1 - abs(u - a) / .13 for a in at] + [0]); q = dict(p); q['lid_up'] = p['lid_up'] * (1 - k); q['lid_lo'] = p['lid_lo'] * (1 - .5 * k); return q
FIST = dict(curl=(.62, .66, .70, .74), thumb=.75); GRIP = dict(curl=(.70, .72, .74, .78), thumb=.95); OPEN = dict(curl=(.10, .06, .10, .16), thumb=.1, spread=.16); REST = dict(curl=(.25, .3, .36, .42), thumb=.35)
def pitset(root, front=1, seed=1, lad=(.9, 2.2)):
    wall(empty(root, (0, 3.2, -11)), 13, 26, seed, 19, slime=9)
    for s in (-1, 1): wall(empty(root, (s * 4.3, -1, -11), (0, 0, -s * 90)), 17, 26, seed + 4 + s, 19, slime=9)
    if lad: ladder(root, lad[0], lad[1], -11, 16, lean=-3)
def turn(a, b, t): return a.to_quaternion().slerp(b.to_quaternion(), min(1, max(0, t))).to_matrix()
def grip(a, b, t):
    d = dict(curl=(.3, .3, .35, .4), thumb=.3, spread=.12, dirt=.8); a, b = {**d, **a}, {**d, **b}; return {k: tuple(lerp(p, q, t) for p, q in zip(a[k], b[k])) if k == 'curl' else lerp(a[k], b[k], t) for k in d}
def plant(p, a, dy=0, dz=0):
    """Where a foot is, seen from a body that leans a degrees forward: the foot stays on the ground"""
    a = math.radians(a); y, z = p[1] - dy, p[2] - dz; return (p[0], y * math.cos(a) + z * math.sin(a), -y * math.sin(a) + z * math.cos(a))
def flick(t): return 1 + .10 * math.sin(t * 11) + .07 * math.sin(t * 23 + 1)
def pitlight(root, lan=(-2.75, .4, 1.4), k=1):
    light('AREA', (1.2, 1.6, 13), (0, 0, -1), 2300 * k, (.42, .60, 1), 2.4).parent = root; light('AREA', (3.7, 1.8, 3.2), (0, 0, -.8), 420 * k, (.40, .58, 1), 1).parent = root; light('AREA', (-2.2, -8.5, 2.4), (0, 0, -.8), 620 * k, (1, .62, .34), 1.6).parent = root
class A:   # your job tonight
    d = (0, 3.906)
    def set(s, r): pitset(r); pitlight(r)
    def act(s, r, u, t):
        up = ss(-.6, .9, u); bh = ss(2.75, 3.15, u); wob = .08 * math.sin(u * 7) * (1 - .6 * bh); z = lerp(-1.2, 0, up) + wob; mood = blink(M(F('disgust', lid_up=.40, squint=.5), 'gag', .35 * ss(1.1, 1.5, u) * (1 - ss(1.9, 2.3, u))), u, (1.75,)); mood = M(mood, F('tired', brow_in=.10), ss(2.5, 2.9, u))
        muck(r, 9, 12, t, rings=[(-.3, 0, .05, t * 5)], hug=[(-.25, 1.92, 1.12, 1.0)]).location = (0, -1.5, -3.9); m = empty(r, (-.25, .3, .05 + .02 * wob), (4 - 2 * bh, 2 * math.sin(u * 2), 3)); c = np.array([-.10, -2.15, -3.62 + z]); q = np.array([-.25, .3, .05])
        lw = tuple(c + (-1.12, .55, 1.45) - q); rw = V3(tuple(c + (1.12, .55, 1.45) - q), (1.55, -2.0, -1.55), bh)
        rot2 = turn(aim((0, -1, .15), (-1, 0, 0)), aim((.12, -.15, 1), (-.25, -1, 0)), bh)
        person(m, mood, [(lw, (-1, .4, -.5)), (rw, (1, .4, -.6))], hands=[(FIST, aim((0, -1, .15), (1, 0, 0))), (grip(FIST, dict(OPEN, dirt=1.6), bh), rot2)], headkw=dict(gaze=(lerp(4, 1, bh), lerp(-22, 3, ss(.25, .6, u))), rot=(lerp(12, -2, ss(.1, .6, u)), 8 * math.sin(u * 1.3), lerp(9, 3, up) + 7 * math.sin(u * 2.6) * ss(.9, 1.3, u) * (1 - ss(2.2, 2.7, u))), dirt=.9), body=dict(sleeve=.35, soak=-3.95))
        b = tub(empty(r, tuple(c), (-9 + 2 * math.sin(u * 6), 4 + 14 * bh, 8)), seed=3)
        for i, (a, L) in enumerate(((-1.9, .9), (-1.2, .5), (-1.55, 1.15), (-.7, .7))): drip(b, (.94 * math.cos(a), .94 * math.sin(a), 1.42), (.86 * math.cos(a), .90 * math.sin(a), 1.42 - L * ss(-.8, 2.5, u + i * .2)), .06, i)
        lantern(empty(r, (-2.75, .4, 1.55), (0, 3 * math.sin(u * 2), 20)), 1.0, 520 * flick(t)); flies(r, 9, t, (.2, -1.6, .2), (2.0, 1.0, 1.4)); cam((.1, lerp(-10.6, -9.9, u / 4), .55), (0, 0, -.72), 46, 1.4, (0, -1.0, 0))
class B:   # you're a gong farmer: portrait in the street
    d = (3.906, 5.36)
    def set(s, r): street(r, 1); s.li(r)
    def li(s, r): light('AREA', (9, 30, 34), (0, 0, 8), 30000, (.36, .52, 1), 12).parent = r; light('AREA', (-12, -14, 16), (0, 0, 9), 2600, (.55, .62, 1), 8).parent = r; light('SUN', (0, 0, 50), (-6, -30, 0), .10, (.40, .55, 1), .1).parent = r
    def act(s, r, u, t, walk=0, y=0, cm=None):
        ph = t * 4.6; w = math.sin(ph) if walk else .15 * math.sin(t * 2); bob = .16 * abs(math.cos(ph)) if walk else .03 * math.sin(t * 3); m = empty(r, (0, y, 10.62 + bob), (3 if walk else 0, 1.5 * w, 4 * w if walk else -6))
        L = lambda k: ((k * .55, -1.45 * w * -k, -10.22 - bob + .85 * max(0, -math.cos(ph) * k)), (0, -1, 0)) if walk else ((k * .75, .1 - .3 * k, -10), (0, -1, 0))
        lw = (-1.95, -1.5 - .15 * w, -3.0); rw = (1.55, -1.0, -3.3)
        person(m, blink(F('tired'), u, (.85, 2.2)), [(lw, (-1, .5, -.6)), (rw, (1, .6, -.5))], legs=[L(-1), L(1)], hands=[(FIST, aim((.15, -1, -.1), (0, 0, -1))), (GRIP, aim((-.75, -.65, .1), (-.5, -.2, -.8)))], headkw=dict(gaze=(2, 2 if not walk else -4), rot=(4 if walk else 0, 2 * w, 6 if walk else 5)))
        lantern(empty(m, (lw[0] + .12, lw[1] - .42, lw[2] - 1.85), (6 * w, 5 * math.sin(t * 2.3), 10)), 1.0, 1500 * flick(t)); sp = spade(empty(m, (1.42, -1.05, -1.7), (14, -10, 20)))
        light('AREA', (-7, y - 9, 9), (0, y, 9), 700, (1, .60, .32), 3).parent = r
        if cm: cam(*cm)
        else: cam((-.8, -11.2, 9.6), (0, 0, 9.0), 45, 1.3, (0, -.8, 10))
class C:   # gong means the toilet: the privy above
    d = (5.36, 7.883)
    def set(s, r):
        W = mat('wood', wood_mat); W1 = mat('wood1', lambda: wood_mat('w1', (.115, .065, .034)))
        for i in range(11): beam(r, (-6.5 + i * 1.3, 2.0, -11), (-6.5 + i * 1.3, 2.0, 9), 1.27, .3, (W, W1)[i % 2], i)
        for z in (-1.0, 5.0): beam(r, (-7, 1.75, z), (7, 1.75, z), .7, .35, W1, 3)
        for i, y in enumerate((-1.75, -.55, .65, 1.6)): beam(r, (-7, y, -5.95), (7, y, -5.95), 1.16, .35, (W1, W)[i % 2], i)   # bench
        for i in range(9): beam(r, (-6 + i * 1.5, -2.25, -10.6), (-6 + i * 1.5, -2.25, -6.1), 1.46, .28, (W, W1)[i % 2], i + 20)
        for i in range(6): beam(r, (-8, -9 + i * 1.3, -8.9), (8, -9 + i * 1.3, -8.9), 1.27, .3, W1, i + 40)
        light('AREA', (-5, -7, 5), (0, 0, -1), 700, (1, .66, .36), 1.6).parent = r; light('AREA', (6, -3, 6), (0, 0, -1), 380, (.45, .62, 1), 2).parent = r; light('AREA', (0, -12, -3), (0, 0, -3), 110, (1, .7, .45), 4).parent = r
    def act(s, r, u, t):
        k = ss(.75, 1.15, u); st = ss(.2, .7, u) * (1 - k); an = 5 + 7 * st - 5 * k; m = empty(r, (0, -.55 * math.sin(math.radians(an)) * 9 + .5, -.05 - .10 * st), (an, 0, 0)); mood = M(M('neutral', dict(F('effort'), cheeks=.6), st), F('neutral', lid_up=.12, lid_lo=.3, smile=.55, brow_in=.10, brow_out=.02, open=.22), k)
        person(m, mood, [((-1.3, -2.15, -4.72), (-1, .3, -.3)), ((1.3, -2.15, -4.72), (1, .3, -.3))], legs=[(plant((-1.0, -2.95, -7.95), an, -.55 * math.sin(math.radians(an)) * 9 + .5), (0, -1, .9)), (plant((1.0, -2.95, -7.95), an, -.55 * math.sin(math.radians(an)) * 9 + .5), (0, -1, .9))], hands=[(grip(FIST, REST, k), aim((.1, -1, -.12), (0, -.1, -1))), (grip(FIST, REST, k), aim((-.1, -1, -.12), (0, -.1, -1)))], cloth=(.40, .34, .25), headkw=dict(gaze=(0, -4), rot=(12 * st - 14 * k, 3, -8), who=dict(fat=.75, nose=.75, nosew=1.25, skin=(.66, .36, .25), chin=1.15), hood=0, hair=(.16, .07, .03), dirt=.05, stubble=900), body=dict(hose=(.62, .33, .215), belt=(.40, .34, .25), fat=.45, sleeve=.8, patches=0, shirt=1))
        lantern(empty(r, (-3.9, .4, -4.7), (0, 0, 25)), .95, 300 * flick(t)); flies(r, 5, t, (.8, -2, -3.4), (2.4, .8, 1.6)); cam((lerp(.7, .4, u / 2.5), -15.5, -.8), (0, 0, -3.5), 44, 2, (0, -1.0, -1))
class D(B):   # only at night, nine until five
    d = (7.883, 11.0)
    def act(s, r, u, t): y = 12 - u * 4.25; B.act(s, r, u, t, 1, y, ((-3.6, y - 25, 3.2), (0, y, 8.2), 45, 2.8, (0, y, 9)))
class E1:   # climb down
    d = (11.0, 12.72)
    def set(s, r): pitset(r, lad=(0, 1.9)); pitlight(r)
    def act(s, r, u, t):
        muck(r, 9, 14, t).location = (0, -1.5, -9.0); z = 5.2 - 3.1 * u + .12 * math.sin(u * 9); q = math.sin(u * 5.2); m = empty(r, (0, -.55, z), (-4, 2 * q, 180 + 14)); g = 1.25
        person(m, blink(F('dread', open=.1), u, (.9,)), [((-.95, -1.9, -1.2 + .55 * q), (-1, .2, -.6)), ((.95, -1.9, -1.2 - .55 * q), (1, .2, -.6))], legs=[((-.55, -1.5, -8.7 + .9 * q), (-.3, -1, .3)), ((.55, -1.5, -8.7 - .9 * q), (.3, -1, .3))], hands=[(GRIP, aim((0, -1, .3), (0, -.2, -1))), (GRIP, aim((0, -1, .3), (0, -.2, -1)))], headkw=dict(rot=(24, 0, 62), gaze=(20, -14)))
        lantern(empty(r, (-2.7, .8, -3.4 + 0 * z), (0, 0, 15)), 1, 800 * flick(t)); cam((1.7, -13.6, -6.8), (0, 0, -.9), 38, 2.8, (0, -.5, z))
class E2:   # and you dig
    d = (12.72, 13.907)
    def set(s, r): pitset(r); pitlight(r, k=1.3)
    def act(s, r, u, t):
        q = ss(0, .42, u) - ss(.5, .95, u); m = empty(r, (-.3, .5, -.2 - .45 * q), (12 + 16 * q, 5 * q, 8)); muck(r, 9, 14, t, rings=[(-.3, .5, .07, t * 6), (.6, -2.6, .12 * q, t * 9)], hug=[(-.3 + s_ * .62, 2.15 + .9 * q, .52, .50) for s_ in (-1, 1)]).location = (0, -1.5, -7.2); lift = ss(.5, .95, u)
        a = np.array((-.55, -1.75, -2.75 + .3 * lift)); b = np.array((1.05, -1.55, -4.45 + .5 * lift)); person(m, M('tired', 'effort', min(1, .4 + q)), [(tuple(a), (-1, .5, -.2)), (tuple(b), (1, .6, 0))], legs=[((-.8, 0, -9.9), (0, -1, 0)), ((.8, 0, -9.9), (0, -1, 0))], hands=[(GRIP, aim((.75, -.6, 0), (0, -.5, -1))), (GRIP, aim((-.75, -.6, .1), (0, -.6, .8)))], headkw=dict(rot=(16, 0, -6), gaze=(2, -18), dirt=1), body=dict(sleeve=.35, soak=-6.9))
        d = (a - b); d /= np.linalg.norm(d); e = empty(m, tuple((a + b) / 2 + (.05, -.42, -.35))); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Vector(tuple(d)).to_track_quat('Z', 'Y'); sp = spade(e, 6.4)
        if u > .45: splat(e, [((0, -.25, -3.9), .5), ((.35, -.2, -3.4), .3), ((-.35, -.2, -4.3), .34)], 2)
        lantern(empty(r, (-2.75, .8, .4), (0, 0, 20)), 1, 620 * flick(t)); flies(r, 8, t, (0, -2, -2), (2.4, 1, 2)); cam((.9, -15.2, -.4), (0, 0, -3.3), 42, 2, (0, -1, -.5))
class G:   # knees, waist, neck
    d = (13.907, 17.358)
    def set(s, r): pitset(r); pitlight(r, k=1.15)
    def act(s, r, u, t):
        a = ss(.95, 1.4, u); b = ss(2.35, 2.85, u); z = lerp(lerp(-7.5, -4.75, a), -2.02, b) ; m = empty(r, (0, .3, .06 * math.sin(u * 3)), (0, 1.5 * math.sin(u * 2), 0)); muck(r, 9, 14, t, rings=[(0, .3, .06 + .06 * (a - a * a + b - b * b) * 4, t * 6)], hug=[(0, 1.92, lerp(1.25, 1.12, a) , 1.05)] if a > .4 else [(s_ * .6, 1.88, .52, .5) for s_ in (-1, 1)]).location = (0, -1.5, z)
        w = lerp(lerp(-4.6, -3.6, a), -1.35, b); x = lerp(1.75, 2.15, b); y = -1.2; mood = M(M('tired', 'disgust', a), F('dread', open=.05, smile=-.7), b); up_ = ss(1.0, 1.5, u); gr = grip(REST, OPEN, up_)
        hl = (gr, turn(aim((0, -.35, -1), (.6, -.3, 0)), aim((-.25, -.5, .8), (0, -1, -.4)), up_)); hr = (gr, turn(aim((0, -.35, -1), (-.6, -.3, 0)), aim((.25, -.5, .8), (0, -1, -.4)), up_))
        person(m, blink(mood, u, (.6, 2.0)), [((-x, y, w), (-1, .5, -.6)), ((x, y, w), (1, .5, -.6))], legs=[((-.65, 0, -10), (0, -1, 0)), ((.65, 0, -10), (0, -1, 0))] if a < 1 else None, hands=[hl, hr], headkw=dict(rot=(lerp(lerp(16, 8, a), -13, b), 2, 0), gaze=(0, lerp(lerp(-24, -14, a), 6, b)), dirt=.8), body=dict(sleeve=.4, skirt=1, soak=z))
        lantern(empty(r, (-2.75, .8, 1.2), (0, 0, 20)), 1, 620 * flick(t)); flies(r, 8, t, (0, -1.6, -.4), (2.2, 1, 1.6)); q = ss(0, 3.3, u); cam((.3, lerp(-17.5, -9.6, q), lerp(-1.6, .6, q)), (0, 0, lerp(-4.2, -.75, q)), 45, 2, (0, -.8, 0))
class H:   # the fumes
    d = (17.358, 20.2)
    def set(s, r): pitset(r); pitlight(r)
    def act(s, r, u, t):
        c = ss(0, 1, max(0, math.sin(u * 7.0))) * (1 - ss(1.35, 1.75, u)); k = ss(1.5, 1.8, u); m = empty(r, (0, .3 - .2 * c, .1 - .18 * c), (3 + 9 * c, 0, 6)); muck(r, 9, 12, t, rings=[(0, .3, .05, t * 5)], hug=[(0, 1.95 + .5 * c * .16, 1.12, 1.0)]).location = (0, -1.5, -4.0)
        mood = M(M('disgust', 'gag', min(1, .35 + c)), 'dread', k); cov = 1 - ss(1.2, 1.75, u); lw = V3((-1.9, -1.2, -3.3), (-.42, -1.62, -1.55 - .1 * c), cov)
        person(m, mood, [(lw, (-1, .1, -.7)), ((1.9, -.5, -4.75), (1, .4, -.6))], hands=[(dict(curl=(.45, .5, .55, .6), thumb=.5), turn(aim((-.2, -1, 0), (0, 0, -1)), aim((.75, .15, .5), (.2, 1, .2)), cov)), (REST, aim((.2, -1, 0), (0, 0, -1)))], headkw=dict(rot=(8 + 10 * c - 26 * k, 0, 4 - 10 * k), gaze=(0, 20 * k - 6), dirt=1, coif=1), body=dict(sleeve=.35, soak=-4.1 + .18 * c))
        lantern(empty(r, (-2.75, .6, 1.3), (0, 0, 20)), 1, 520 * flick(t)); flies(r, 10, t, (0, -1.6, .1), (1.9, .8, 1.4)); cam((.4, -9.3, .15), (0, 0, -.62), 47, 1.4, (0, -.8, 0))
class I:   # Richard the Raker, 1326
    d = (20.2, 24.94)
    def set(s, r):
        wall(empty(r, (0, 3.4, -24)), 18, 34, 7, 24, slime=8)
        for q in (-1, 1): wall(empty(r, (q * 6.4, -2, -24), (0, 0, -q * 90)), 17, 34, 9 + q, 24, slime=8)
        for y in (-2.6, 2.2): 
            for q in (-1, 1): beam(r, (q * 7, y, -11.6), (q * 2.2, y, -11.6), 1.0, .8, seed=int(y * 3 + q))
        light('AREA', (-4, -7, 6), (0, 0, -3), 1500, (1, .66, .38), 2).parent = r; light('AREA', (4, 2, 9), (0, 0, -3), 900, (.45, .62, 1), 2).parent = r; light('AREA', (0, -12, -14), (0, 0, -14), 900, (1, .62, .35), 4).parent = r; light('AREA', (3, 2, -12.5), (0, 0, -18), 260, (.6, .75, 1), 1.5).parent = r
    def act(s, r, u, t):
        f = u - 3.05; br = ss(2.9, 3.1, u); fall = max(0, f); z = -min(12.5, 26 * fall ** 2 + 1.5 * fall) if f > 0 else 0; sink = ss(3.72, 4.7, u); under = f > .62; bad = mat('rot', lambda: wood_mat('rot', (.06, .062, .035), .6))
        for i in range(6):
            y = -2.4 + i * .92
            for q in (-1, 1): a = br * (38 + 18 * ((i * 7) % 5) / 5); e = empty(r, (q * 6.2, y, -10.95), (0, q * a, 0)); beam(e, (0, 0, 0), (-q * (6.15 - .5 * ((i * 3) % 4) / 4 * br), 0, .04 * (i % 2)), .88, .26, bad, i + 9 * (q + 2))
        cr = ss(1.9, 2.0, u) * .25 + br; R = np.random.RandomState(3)
        if br > .3 and fall < .9: splat(r, [((R.uniform(-2, 2), R.uniform(-2, 2), -11 - 20 * fall ** 2 * R.uniform(.5, 1.2)), .10) for _ in range(12)], 5)
        muck(r, 13, 13, t, rings=[(0, 0, .05 + .30 * (under and math.exp(-(f - .62) * 2)), t * 9)]).location = (0, -2, -20.5)
        who = dict(nose=1.25, nosew=1.15, skin=(.60, .33, .22), chin=1.2, jaw=1.15, age=1.3); hk = dict(who=who, hoodc=(.045, .075, .10), hair=(.22, .19, .16), iris=(.12, .09, .05))
        if not under:
            lk = ss(1.9, 2.2, u); mood = M(M('neutral', 'tired', .5), 'dread', max(.75 * lk, ss(2.95, 3.05, u))); mood['open'] = max(mood['open'], .9 * ss(2.95, 3.1, u)); fl = ss(2.95, 3.15, u); w = math.sin(u * 4) * (1 - lk) * .25; m = empty(r, (0, 0, -.15 + z), (3 + 4 * fl, 6 * fl * math.sin(f * 9), -8 + 6 * lk))
            person(m, blink(mood, u, (.7,)), [(V3((-1.9, -.8, -4.4 + w), (-2.9, -1.0, .6), fl), (-1, .5, -.3)), (V3((1.7, -1.3, -3.7), (2.9, -1.0, .8), fl), (1, .5, -.3))], legs=[((-.75 - .5 * fl, .2 - 1.6 * fl, -10 + 1.2 * fl), (0, -1, 0)), ((.75 + .6 * fl, -.2 + .8 * fl, -10 + .5 * fl), (0, -1, 0))], hands=[(grip(REST, OPEN, fl), turn(aim((-.15, -.3, -1), (1, -.2, 0)), aim((-.4, -.2, 1), (.3, -1, .2)), fl)), (grip(GRIP, OPEN, fl), turn(aim((-.3, -1, 0), (-1, 0, -.2)), aim((.4, -.2, 1), (-.3, -1, .2)), fl))], cloth=(.12, .08, .045), body=dict(hose=(.055, .060, .075)), headkw=dict(hk, rot=(26 * lk * (1 - fl) - 14 * fl, 0, 8 - 8 * lk), gaze=(0, -24 * lk * (1 - fl) + 4)))
        else:
            k = 1 - sink; w = math.sin(u * 13); e = empty(r, (.1 + .1 * w, -1.2, -20.9 - 2.6 * sink + .8 * k)); e2 = empty(e, (.1, 0, 0), (4 * w, 8 * w, 0)); fl = P.Field([-.7, -.7, -3], [.7, .7, 1.5], .04); fl.add(fl.path([(0, 0, -3), (0, 0, .2), (0, 0, 1.15)], [.46, .40, .37]), .1, (.12, .08, .045)); fl.d = (fl.d + .03 * np.sin(fl.z * 8 + 2 * np.sin(fl.x * 5))).astype(np.float32); v, f_, c = fl.mesh(); obj('sl', v, f_, mat('body', body_mat), c, parent=e2); v, f_, c = P.hand(side=1, curl=(.12 + .2 * sink, .1 + .25 * sink, .2 + .2 * sink, .3 + .2 * sink), thumb=.1, spread=.2, dirt=2.2); q = empty(e2, (0, 0, 1.7)); q.rotation_euler = aim((0, -.1, 1), (0, -1, 0)).to_euler(); obj('hand', v, f_, mat('skin', skin_mat), c, parent=q); splat(r, [((R.uniform(-1, 1) * (1 + 2 * (f - .6)), -1.2 + R.uniform(-1, 1), -20.4 + 5 * R.rand() * math.sin(min(3.14, (f - .6) * 5))), R.uniform(.06, .17)) for _ in range(16)], 8)
        d = ss(3.1, 3.7, u); p = ss(0, 2.8, u); cam((.6, lerp(lerp(-19, -15.5, p), -14, d), lerp(-2.0, -14.2, d)), (0, 0, lerp(lerp(-4.3, -4.0, p), -19.6, d)), 46, 3, (0, -.5, lerp(0, -20, d)))
class J(B):   # the cheat at the drain
    d = (24.94, 28.9)
    def set(s, r): street(r, 1, gap=(.56, -2.75, 2.5, 2.2)); s.li(r); drain(r, .56, -2.75)
    def act(s, r, u, t):
        k = ss(1.55, 2.2, u); lk = math.sin(u * 3.4) * (1 - k); an = 8 + 8 * k; m = empty(r, (-1.2, 0, 10.55), (an, 0, 26)); mood = blink(M(F('tired', lid_up=.6), F('wry', brow_in=-.05), k), u, (.9,)); c = np.array((.55, -2.35, -3.9 + .35 * k)); tl = 100 * k
        person(m, mood, [(tuple(c + (-1.12, .45, .55)), (-1, .5, -.5)), (tuple(c + (1.12, .45, .55)), (1, .5, -.5))], legs=[(plant((-.85, 1.6, -9.95), an), (0, -1, 0)), (plant((.85, .5, -9.95), an), (0, -1, 0))], hands=[(FIST, aim((.1, -1, 0), (1, 0, 0))), (FIST, aim((-.1, -1, 0), (-1, 0, 0)))], cloth=(.10, .065, .075), headkw=dict(rot=(lerp(2, 16, k), 0, 34 * lk - 14 * k), gaze=(26 * lk, -6 - 12 * k), hoodc=(.13, .10, .045), who=dict(nose=1.12, nosew=.85, fat=.12, jaw=.85, chin=.85), hair=(.10, .04, .015)), body=dict(sleeve=.45))
        e = empty(m, tuple(c + (0, 0, .55)), (tl, 0, 0)); tub(empty(e, (0, 0, -.9)), seed=4, full=.86 - .5 * ss(2.0, 3.6, u))
        if u > 1.95:   # the load runs out
            bpy.context.view_layer.update(); o = e.matrix_world @ Vector((0, -.88, .65));  n = 26; T = np.linspace(0, 1, n); L = min(1, (u - 1.95) * 2.4); pts = [(o.x + .55 * q * L, o.y - 1.3 * q * L, o.z - (o.z + .3) * (q * L) ** 1.7) for q in T]; f_ = P.Field(np.min(pts, 0) - .7, np.max(pts, 0) + .7, .09); f_.add(f_.path(pts, [.30 + .07 * math.sin(i * 1.3 - t * 22) - .10 * T[i] for i in range(n)]), .1, (0, 0, 0)); v, q, c_ = f_.mesh(); obj('pour', v, q, mat('muck', muck_mat), parent=r)
            if L >= 1: x, y, _ = pts[-1]; R = np.random.RandomState(int(u * 12)); splat(r, [((x + R.uniform(-1.3, 1.3), y + R.uniform(-1.3, 1.3), .2 + R.rand() * 1.1), R.uniform(.04, .12)) for _ in range(16)], int(u * 12)); w = 0
        lantern(empty(r, (-4.6, -1.5, 1.05), (0, 0, 20)), 1.3, 1900 * flick(t)); light('AREA', (-5, -10, 7), (0, 0, 7), 650, (1, .60, .32), 2.5).parent = r; cam((2.0, -21.5, 5.2), (.1, 0, 6.5), 44, 2.8, (-.6, -1.5, 9))
class K:   # his own barrel, on show
    d = (28.9, 32.74)
    def set(s, r): street(r, 0); light('SUN', (-16, -22, 34), (0, 0, 4), 5.0, (1, .90, .74), .15).parent = r; light('AREA', (0, -30, 30), (0, 0, 8), 15000, (.80, .88, 1), 20).parent = r; light('AREA', (-9, -13, 13), (0, 0, 8), 900, (1, .86, .68), 4).parent = r
    def act(s, r, u, t):
        fill = ss(1.35, 2.3, u); m = empty(r, (0, 0, 9.0), (0, 1.5 * math.sin(u * 3), 0)); mood = M('dread', 'shame', ss(2.2, 2.7, u)); mood = blink(mood, u, (.8, 2.5)); tub(empty(r, (0, 0, .15)), 2.35, 2.35, 7.6, None, 20, 6, .38, 0)
        z = lerp(4.6, 7.22, fill); q = np.linspace(0, 1, 26); v, f = lathe([(2.42 * a, .0) for a in q], 60); v[:, 2] += .10 * np.abs(noise3(v, 2.6, 2)) + .04 * noise3(v + (0, 0, t), 7, 1) + .16 * np.exp(-((np.hypot(v[:, 0], v[:, 1]) - 1.25) / .25) ** 2); obj('fill', v + (0, 0, z), f, mat('muck', muck_mat), parent=r)
        person(m, mood, [((-1.75, -1.25, -1.75), (-.6, .8, -.8)), ((1.75, -1.25, -1.75), (.6, .8, -.8))], hands=[(dict(FIST, curl=(.5, .52, .55, .6)), aim((-.35, -1, -.1), (0, 0, -1))), (dict(FIST, curl=(.5, .52, .55, .6)), aim((.35, -1, -.1), (0, 0, -1)))], cloth=(.10, .065, .075), headkw=dict(rot=(lerp(-6, 12, ss(2.2, 2.7, u)), 0, 10 * math.sin(u * 1.7)), gaze=(14 * math.sin(u * 1.7 + .6), -8), hoodc=(.13, .10, .045), who=dict(nose=1.12, nosew=.85, fat=.12, jaw=.85, chin=.85), hair=(.10, .04, .015), dirt=1.1), body=dict(sleeve=.45))
        for i, (x, y, ro, md, hc, cl, wh, hr) in enumerate(((-5.3, 5.2, 24, 'laugh', (.40, .34, .25), (.16, .05, .035), dict(fat=.5, nose=.8, chin=.9, age=.8, skin=(.68, .38, .27)), None), (5.0, 4.6, -24, 'disgust', (.045, .075, .10), (.13, .09, .04), dict(fat=.3, nose=1.2), 1), (-1.9, 9.5, 8, 'laugh', (.06, .09, .04), (.08, .06, .05), dict(nose=1.3, jaw=1.2), 1), (8.6, 10, -30, 'laugh', (.16, .055, .035), (.2, .15, .09), dict(fat=.7), 1))):
            b = .10 * abs(math.sin(t * 7 + i * 2)) if md == 'laugh' else 0; e = empty(r, (x, y, 10.62 + b), (3, 0, ro)); pt = i in (0, 3); s = 1 if x < 0 else -1; A_ = [((-1.6, -1.0, -4.4), (-1, .4, -.4)), ((1.6, -1.0, -4.4), (1, .4, -.4))]; h = [(REST, aim((0, -.4, -1), (1, 0, 0))), (REST, aim((0, -.4, -1), (-1, 0, 0)))]; j = 1 if s > 0 else 0
            if pt: A_[j] = ((s * 2.2, -2.7, -2.0 + b), (s, .3, -.8)); h[j] = (dict(curl=(.02, .8, .85, .88), thumb=.6), aim((s * .95, -.45, -.12), (0, 0, -1)))
            elif i == 1: A_[0] = ((-.35, -1.75, -1.35), (-1, 0, -1)); h[0] = (dict(curl=(.62, .8, .85, .9), thumb=.95), aim((.3, .1, 1), (.1, 1, 0)))
            person(e, md, A_, legs=[((-.7, 0, -10), (0, -1, 0)), ((.7, 0, -10), (0, -1, 0))], hands=h, cloth=cl, headkw=dict(hoodc=hc, who=wh, dirt=.1, stubble=1800 if hr else 0, rot=(6, 0, 0), gaze=(0, -14)))
        flies(r, 10, t, (0, -1.2, 9.2), (2.4, 1.2, 1.4)); q = ss(0, 3.8, u); cam((lerp(-1.6, 1.4, q), lerp(-20, -17, q), 12.6), (0, 0, 8.0), 43, 2.2, (0, -1, 9))
class L:   # six pennies
    d = (32.74, 36.75)
    def set(s, r):
        for i in range(8): beam(r, (-7 + i * 1.9, -9, -1.55), (-7 + i * 1.9, 9, -1.55), 1.86, .4, mat('wood%d' % (i % 2), lambda: wood_mat('t%d' % i, ((.10, .055, .03), (.075, .042, .024))[i % 2])), i, 20)
        light('AREA', (-3.4, 2.5, 4.6), (0, 0, 0), 260, (1, .62, .32), .9).parent = r; light('AREA', (4, -1, 5), (0, 0, 0), 110, (.5, .66, 1), 2).parent = r; light('AREA', (0, 6, 3), (0, 0, 0), 90, (1, .8, .6), 2).parent = r
    def act(s, r, u, t):
        def silver(): m = Mat('silver', (.62, .60, .55), rough=.32, metal=1); m.mul(m.ramp(m.noise(7, 6, .7), [(.36, (.25, .22, .18)), (.56, (1, 1, 1))])); m.bump(m.noise(20, 4), .4, .006); return m.m
        cl = ss(2.9, 3.5, u); m = empty(r, (.12, -1.05, .05 * math.sin(u * 3)), (0, 4 * math.sin(u * 1.4), 0)); v, f, c = P.hand(curl=(.20 + .16 * cl, .16 + .18 * cl, .18 + .18 * cl, .24 + .18 * cl), thumb=.05 + .35 * cl, spread=.13, side=-1, h=.013, dirt=.9); q = empty(m, (0, 0, 0)); q.rotation_euler = aim((0, 1, .12), (0, 0, 1)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=q)
        fl = P.Field([-.8, -3.4, -.9], [.8, -.1, .7], .035); X, Y, Z = fl.x, fl.y, fl.z; fl.add(fl.path([(0, -.42, -.05), (.05, -1.6, -.12), (.1, -3.3, -.2)], [.27, .36, .46]), .1, (.11, .12, .075)); fl.d = (fl.d + .02 * np.sin(Y * 9 + 2 * np.sin(X * 4))).astype(np.float32); v, f, c = fl.mesh(); obj('sleeve', v, f, mat('body', body_mat), c, parent=m)
        SC = 1.18; T = [1.35, 1.52, 1.68, 1.86, 2.02, 2.2]; W = [(-.17, .26), (.05, .37), (-.08, .46), (-.13, .55), (.13, .60), (-.01, .22)]
        for i, (a, (x, y)) in enumerate(zip(T, W)):
            k = min(1, max(0, (u - a) / .22)); 
            if k <= 0: continue
            z = .21 + .024 * i + 2.6 * (1 - k * k); g = empty(m, (x, y, z + .03 * y), (lerp(200, 6 * math.sin(i * 2), k), 7 * math.cos(i * 3), i * 77)); g.scale = (SC,) * 3; v, f = lathe([(0, .012), (.105, .012), (.112, .020), (.128, .020), (.135, .008), (.130, -.012), (0, -.012)], 36, .006, i); S = mat('silver', silver); obj('coin', v, f, S, parent=g)
            for a_ in (0, 90): v, f = block((.236, .013, .012), 1, 9, .004, .001); obj('cross', v + (0, 0, .015), f, S, parent=empty(g, (0, 0, 0), (0, 0, a_)))
            for a_ in range(45, 360, 90):   # long cross with three pellets in each quarter
                for dx, dy in ((0, .017), (-.014, -.007), (.014, -.007)): v, f = ico(.0105, 2); q = math.radians(a_); obj('pellet', v + (.058 * math.cos(q) + dx, .058 * math.sin(q) + dy, .013), f, S, parent=g)
            v, f = lathe([(.094, .012), (.098, .018), (.102, .012)], 36); obj('ring', v, f, S, parent=g)
        cam((.05, -1.9 + .1 * u / 4, 4.5), (.05, -.36, 0), 62, 2.4, (0, .35, .15))
class N:   # would you take the job?
    d = (36.75, 39.3)
    def set(s, r): pitset(r); pitlight(r, k=1.15)
    def act(s, r, u, t):
        k = ss(.1, .75, u); m = empty(r, (-.35, .3, .05), (2, 0, 6)); muck(r, 9, 12, t, rings=[(-.3, .3, .05, t * 5)], hug=[(-.35, 1.95, 1.12, 1.0)]).location = (0, -1.5, -4.0); rw = V3((1.6, -1.2, -3.0), (2.15, -2.3, -2.3), k); mood = blink(M('tired', F('wry'), ss(.5, 1.0, u)), u, (.35, 1.75))
        person(m, mood, [((-1.9, -.5, -4.75), (-1, .4, -.6)), (rw, (1, .4, -.7))], hands=[(REST, aim((-.2, -1, -.1), (0, 0, -1))), (GRIP, aim((-.8, -.6, .1), (-.55, .75, 0)))], headkw=dict(rot=(-2 + 5 * ss(.5, 1, u), 7 * ss(.5, 1, u), 3), gaze=(3, 2), dirt=1), body=dict(sleeve=.35, soak=-4.05))
        e = empty(m, (rw[0] - .35, rw[1] - .38, rw[2] - .9), (6, -7, 0)); spade(e, 6.2); lantern(empty(r, (-2.75, .6, 1.3), (0, 0, 20)), 1, 520 * flick(t)); flies(r, 8, t, (0, -1.6, 0), (2, 1, 1.3)); cam((.1, lerp(-11, -10.2, u / 2.5), .3), (0, 0, -.85), 46, 1.6, (0, -.8, 0))
SHOTS = [A, B, C, D, E1, E2, G, H, I, J, K, L, N]; FPS = 30
def run(times, name, pct=100, spp=16):
    """times: list of (number for the file name, second in the shot plan)"""
    cur = None
    for n, t in times:
        if os.path.exists(name % n) and sys.argv[1] == 'film': continue
        i = max(j for j, s in enumerate(SHOTS) if t >= s.d[0] - 1e-6)
        if i != cur: MATS.clear(); reset(spp=spp, pct=pct); st = empty(); sh = SHOTS[i](); sh.set(st); cur = i; dyn = []
        for o in dyn: bpy.data.objects.remove(o)
        for b in (bpy.data.meshes, bpy.data.lights, bpy.data.cameras):
            for q in [q for q in b if q.users == 0]: b.remove(q)
        old = set(bpy.data.objects); r = empty(); sh.act(r, t - sh.d[0], t); dyn = [o for o in bpy.data.objects if o not in old]; render(name % n)
def retime(here):
    """The shots are planned on plan.json; the voice may be another one: same words, other times"""
    import json; a, b = (json.load(open(f'{here}/{f}.json')) for f in ('plan', 'timeline')); wa, wb = a['words'], b['words']; assert [w['w'] for w in wa] == [w['w'] for w in wb]
    X = [0] + [w['t0'] for w in wb] + [wb[-1]['t1'], b['duration']]; Y = [0] + [w['t0'] for w in wa] + [wa[-1]['t1'], a['duration']]; return b, lambda t: float(np.interp(t, X, Y))
if __name__ == '__main__':   # shots.py stills 1.0,2.5 out%06d.jpg pct spp   |   shots.py film <part> <parts> <folder> pct spp fps
    here = os.path.dirname(os.path.abspath(__file__))
    if sys.argv[1] == 'stills': run([(round(float(x) * 1000), float(x)) for x in sys.argv[2].split(',')], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        k, n, out, pct, spp, fps = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], *map(int, sys.argv[5:8]); tl, f = retime(here); N = round(tl['duration'] * fps); run([(i, f(i / fps)) for i in range(k, N, n)], out + '/f_%05d.jpg', pct, spp)
