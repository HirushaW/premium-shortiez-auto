"""Mary Anning, shot by shot, painted in oil afterwards (oil.py). Sources: Natural History Museum, London (Mary Anning: the unsung hero of fossil discovery); Wikipedia, Mary Anning (father died November 1810 leaving debts; Joseph found the skull in 1811, Mary the rest in 1812; plesiosaur December 1823, doubted by Cuvier, who later admitted his mistake; her terrier Tray; the Geological Society did not admit women); Geological Society online exhibition."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from mary import *
DOWN = [((-1.5, -.45, -5.3), (-.6, .7, -.3)), ((1.5, -.45, -5.3), (.6, .7, -.3))]; DH = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]
LG = [((-.60, 0, -10.2), (0, -1, 0)), ((.60, 0, -10.2), (0, -1, 0))]
STONE = lambda: plain('ashlar', (.52, .46, .36), .85); HOLD = dict(curl=(.62, .60, .62, .66), thumb=.8)
def mo_(m, u, bl): return blink(F(m) if isinstance(m, str) else m, u, bl)
def girl(par, mood, u=0, bl=(), arms=DOWN, hands=DH, rot=(0, 0, 0), gaze=(0, 0), **kw): return lady(par, mo_(mood, u, bl), arms, hands, kid=1, headkw=dict(rot=rot, gaze=gaze), low=.92, bonkw=dict(big=.96), **kw)
def woman(par, mood, u=0, bl=(), arms=DOWN, hands=DH, rot=(0, 0, 0), gaze=(0, 0), **kw): return lady(par, mo_(mood, u, bl), arms, hands, headkw=dict(rot=rot, gaze=gaze), **dict(dict(dress=(.085, .115, .060), shawl_=(.21, .040, .035), low=1.15, bonkw=dict(c=(.40, .28, .12), rib=(.045, .06, .12), big=.95), seed=4), **kw))
def boy(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, rot=(0, 0, 0), gaze=(0, 0), **kw): return lad(par, mo_(mood, u, bl), arms, hands, legs, kid=1, headkw=dict(rot=rot, gaze=gaze), **kw)
def sir(par, mood, u=0, bl=(), arms=DOWN, hands=DH, legs=LG, rot=(0, 0, 0), gaze=(0, 0), coat=(.030, .032, .045), hose=(.22, .19, .14), top=1, **who):
    who = dict(dict(hcol=(.09, .055, .03), skin=(.62, .39, .28), hair=(.50, .20, .032, 1300), iris=(.09, .13, .16), seed=7, who=dict(age=.55)), **who); g = londoner(par, mo_(mood, u, bl), arms, [(None if k is None else dict(k, dirt=.0, lines=0), q) for k, q in hands], legs, cloth=coat, hose=hose, band=0, cuffs=1, buttons=1, belt=coat, headkw=dict(rot=rot, gaze=gaze, dirt=0), **who); tailcoat(par, coat)
    if top: tophat(g)
    return g
SEA = lambda x, y: -(x + 9 - .10 * y)
def coast(r, t, far=1, cliffx=9, n=1500, amp=.42, storm=0):
    beach(r, 90, -18, 80, n=n, H=lambda x, y: np.minimum(0, (x + 3 - .10 * y) * .10)); ocean(r, -110, 12, -18, 170, t, amp, -.62, storm, shore=SEA)
    if cliffx: lias(empty(r, (cliffx + 7, 34, -.5), (0, 0, -78)), 92, 30, 4, n=(420, 260)); 
    if far: lias(empty(r, (26, 118, -1), (0, 0, -22)), 100, 32, 6, n=(300, 140))
def wall(r, cut, seed=1, y=3.4, h=26, n=500): lias(empty(r, (0, y, 0)), 30, h, seed, cut=cut); beach(r, 40, -16, 6, n=n)
def chips(par, u, at, hits, seed=0):
    R = np.random.RandomState(seed); q = []
    for h in hits:
        for i in range(16):
            d = R.normal(0, 1, 3) * (1.6, 1.0, 1.4) + (0, -2.4, 1.6); s = R.uniform(.03, .10); k = u - h; a = R.randint(99)
            if 0 < k < .9: v, f = block((s, s * .8, s * .6), a, 3, .01, .02); q.append((v + np.array(at) + d * k + (0, 0, -9 * k * k), f))
    if q: many(par, 'chips', q, plain('chip', (.36, .34, .29)))
def hitk(u, hits): return max([0] + [ss(h - .28, h - .10, u) * (1 - ss(h - .07, h, u)) for h in hits])   # 1 = hammer raised
class A:   # she was twelve when she dug a sea monster out of a cliff
    d = (0, 2.32); hits = (.42, 1.02, 1.62)
    def set(s, r): day(r, 3.8, (-10, -12, 11)); wall(r, (.6, 10.5, 5.8, 2.7, .55)); ichskull(empty(r, (.6, 3.5, 10.6), (0, -3, 0)))
    def act(s, r, u, t):
        e = hitk(u, s.hits); m = empty(r, (-1.9, -1.2, 8.05), (0, 0, 52)); m.scale = (.79,) * 3; H1 = V3((.85, -2.85, -1.0), (1.75, -1.35, 1.0), e); R1 = turn(aim((-.2, -1, .30), (-1, 0, -.1)), aim((-.1, -.3, 1), (-1, .1, .2)), e)
        g = girl(m, M(F('effort', open=.02, squint=.35, lid_up=.55, smile=.1), F('wry', lid_up=.85, open=.12), ss(1.75, 2.1, u)), u, (.8,), arms=[((-.9, -2.3, -1.7), (-1, .3, -.6)), (H1, (1, .5, -.5))], hands=[(OPEN, aim((.1, -.8, .6), (0, -1, -.4))), (FIST, R1)], rot=(-12 - 4 * e, 0, -8), gaze=(6, 9))
        q = empty(m, tuple(np.array(H1) + np.array(R1 @ Vector((0, -.05, .42))))); q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = turn(aim((0, -.35, 1), (0, 1, 0)), aim((0, .55, .85), (0, 1, 0)), e).to_quaternion(); hammer(q, 2.7); chips(r, u, (1.3, .6, 7.2), s.hits, 1)
        cam((lerp(-1.0, .3, u / 2.4), lerp(-17.5, -19, u / 2.4), 7.6), (lerp(-.4, .2, u / 2.4), 0, 8.0), 46, 5, (-1.5, -1.5, 8.5))
class B:   # nobody had a name for it
    d = (2.32, 5.02)
    def set(s, r): A.set(s, r)
    def act(s, r, u, t):
        k = ss(1.05, 1.4, u); k2 = ss(1.5, 1.85, u); m = empty(r, (0, -2.6, 7.35), (0, 0, lerp(24, 0, k))); m.scale = (.79,) * 3
        girl(m, M(M(F('dread', open=.22, lid_up=1.0, smile=.25, brow_out=.10), F('neutral', open=.08, lid_up=.85, brow_in=.10, brow_out=.10), k), F('wry', open=.05, brow_in=.12, brow_out=.12, lid_up=.8), k2), u, (1.15, 2.3), arms=[(V3(DOWN[0][0], (-2.35, -1.7, -2.4), k2), (-.8, .5, -.8)), (V3(DOWN[1][0], (2.35, -1.7, -2.4), k2), (.8, .5, -.8))], hands=[(grip(REST, OPEN, k2), turn(DH[0][1], aim((-.6, -.8, .1), (0, 0, 1)), k2)), (grip(REST, OPEN, k2), turn(DH[1][1], aim((.6, -.8, .1), (0, 0, 1)), k2))], rot=(lerp(-22, -2, k), lerp(0, 7, k2), lerp(18, 0, k)), gaze=(lerp(8, 0, k), lerp(16, 0, k)))
        z = u / 2.7; cam((.2, lerp(-15.5, -17.5, z), lerp(6.6, 7.4, z)), (.1, 0, lerp(7.7, 7.9, z)), 44, 5.6, (0, -2.6, 7.6))
class C:   # England, 1811
    d = (5.02, 6.85)
    def set(s, r): day(r, 3.6, (-12, -13, 10), (1, .82, .58)); heaven(r, (.95, .72, .45), (.22, .40, .62), (.98, .86, .66), e=.95, cover=.55)
    def act(s, r, u, t):
        coast(r, t); W_ = plain('white', (.66, .60, .50)); T_ = plain('slate', (.10, .095, .10)); q, q2 = [], []; R = np.random.RandomState(4)
        for i in range(15): x, y, z = R.uniform(-2.5, 8), 56 + R.uniform(-5, 9), R.uniform(0, 1); w, h = R.uniform(3.2, 5), R.uniform(3.2, 5.4); z = (y - 55) * .28; v, f = block((w, 3, h), i, 5, .05, .02); q.append((v + (x, y, z + h / 2), f)); a = np.array([(-w * .56, -1.7, 0), (w * .56, -1.7, 0), (w * .56, 1.7, 0), (-w * .56, 1.7, 0), (-w * .56, 0, 1.6), (w * .56, 0, 1.6)]); q2.append((a + (x, y, z + h), np.array([[0, 1, 5, 4], [2, 3, 4, 5]])))
        many(r, 'town', q, W_); many(r, 'roof', q2, T_)
        for x, sc, F_, p in ((-1.7, .76, girl, 0), (.9, .9, boy, 1.6)):
            sw = math.sin(t * 6 + p); m = empty(r, (x + .1, 9 + u * 1.6, 10.2 * sc + .08 * abs(sw) - .1), (3, 0, 176)); m.scale = (sc,) * 3; F_(m, 'neutral', 0, (), arms=[((-1.5, -.45 + .9 * sw, -5.2), (-.6, .7, -.3)), ((1.5, -.45 - .9 * sw, -5.2), (.6, .7, -.3))], **(dict(legs=[((-.6, -1.1 * sw, -10.1), (0, -1, 0)), ((.6, 1.1 * sw, -10.1), (0, -1, 0))]) if F_ is boy else {}))
        cam((lerp(-4.2, -2.4, u / 1.9), -13, lerp(9.8, 8.6, u / 1.9)), (lerp(-.4, .3, u / 1.9), 20, 8.6), 30)
def kitchen(r, w=.35, e=900):
    world((.10, .12, .18), w); room(empty(r, (0, 6.2, 0)), 22, 13, 15, 1); light('AREA', (-7, -12, 12), (0, 0, 6), e, (.62, .74, 1), 4).parent = r
class D:   # Mary Anning's father is dead
    d = (6.85, 8.68)
    def set(s, r):
        kitchen(r, .4, 800); table(empty(r, (0, -.2, 0)), 9.6, 3.4, 4.3); B_ = mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (.7, 9, 9)))
        for x in (-.95, .95): beam(r, (x, 3.3, 4), (x * 1.08, 3.7, 9.4), .26, m=B_, n=10)
        for z in (6.3, 7.6, 8.9): beam(r, (-1.0, 3.45 + (z - 6) * .07, z), (1.0, 3.45 + (z - 6) * .07, z), .46, .16, B_)
        tophat(empty(r, (0, .3, 4.2)), (.05, .035, .025), 1.35)
    def act(s, r, u, t):
        candle(empty(r, (1.75, -1.3, 4.45)), t, 1.15, 420); b = .03 * math.sin(t * 2.2)
        m = empty(r, (-3.0, 2.7, 9.4 + b), (6, 0, 20)); lady(m, mo_(F('shame', lid_up=.22), u, (1.2,)), [((-.5, -2.5, -3.7), (-1, .3, -.5)), ((.75, -2.5, -3.7), (1, .3, -.5))], [(HOLD, aim((.7, -.6, 0), (0, 0, -1))), (HOLD, aim((-.7, -.6, 0), (0, 0, -1)))], (.035, .034, .040), (.045, .042, .048), 1, who=dict(nose=.85, nosew=.9, jaw=.88, chin=.88, age=.45), hcol=(.16, .12, .09), seed=6, bonkw=dict(c=(.62, .57, .47), rib=(.05, .045, .05), big=.62), headkw=dict(rot=(14, 0, 10), gaze=(6, -8)))
        m = empty(r, (.2, 3.9, 8.2 + b), (4, 0, 4)); m.scale = (.80,) * 3; girl(m, F('shame', lid_up=.42, open=.02), u, (.7,), rot=(10, 4, lerp(-6, 0, u)), gaze=(0, -8), bon=0, hair=(1.75, .07, .030, 1900), dress=(.045, .042, .05), shawl_=(.055, .05, .055))
        m = empty(r, (3.2, 2.8, 8.9 - b), (6, 0, -20)); m.scale = (.92,) * 3; boy(m, F('shame', lid_up=.30), u, (1.4,), arms=[((-.75, -2.4, -3.9), (-1, .3, -.5)), ((.5, -2.4, -3.9), (1, .3, -.5))], hands=[(FIST, aim((.6, -.7, 0), (0, 0, -1))), (FIST, aim((-.6, -.7, 0), (0, 0, -1)))], legs=None, rot=(16, 0, -10), gaze=(-6, -10), cap=0)
        cam((lerp(-.8, .5, u / 1.9), lerp(-16.4, -14.8, u / 1.9), 10.2), (0, 0, 7.5), 36, 5, (0, 2.6, 8))
class E_:   # the family is in debt
    d = (8.68, 10.32)
    def set(s, r):
        kitchen(r, .4, 900); table(empty(r, (0, 0, 0)), 11, 6.5, 4.3); R = np.random.RandomState(3)
        for i, (x, y, a, tx) in enumerate(((-1.5, .5, 14, 'RENT'), (1.4, 1.0, -12, 'BAKER'), (-.9, -1.2, -7, 'DOCTOR'), (1.25, -1.0, 9, 'OWED'))):
            e = empty(r, (x, y, 4.47 + .05 * i), (0, 0, a)); sheet_(e, 2.3, 2.9, seed=i); text(e, tx, (0, .95, .06), .46, rot=(0, 0, 0)); [obj('ln', *grid(*[a_.reshape(2, 2) for a_ in (np.array([-.85, -.85, x1, x1]), np.array([y1 - .03, y1 + .03] * 2), np.full(4, .055))]), mat('inkl', lambda: Mat('inkl', (.03, .02, .015)).m), parent=e) for y1, x1 in ((.45, .8), (.1, .5), (-.25, .75), (-.6, .3))]
    def act(s, r, u, t):
        candle(empty(r, (-3.1, 1.6, 4.45)), t, 1.1, 420); j = .22 * math.sin(u * 24) * (ss(.2, .35, u) * (1 - ss(.95, 1.1, u))); m = empty(r, (1.3 + j * .4, 3.6, 8.6), (6, 0, -4)); m.scale = (.92,) * 3; W_ = (-.1 + j, -2.75, -2.0); boy(m, 'shame', rot=(12, 0, 0), gaze=(0, -12), cap=0, arms=[((-1.7, -1.7, -3.9), (-1, .2, -.5)), (W_, (1, .2, -.4))], hands=[(REST, aim((.2, -.9, 0), (0, 0, -1))), (FIST, aim((-.35, -.5, -.6), (-1, 0, .1)))], legs=None)
        bpy.context.view_layer.update(); c = np.array(m.matrix_world @ Vector(W_)); q = empty(r, tuple(c + (-.12, -.25, -.55)), (0, 20 * j, 0)); v, f = lathe([(.16, .25), (.20, .0), (.42, -.25), (.62, -.75), (.66, -1.05), (.58, -1.10), (.55, -.8), (.3, -.3)], 40); v = np.array(v, float); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1 + .07 * np.sin(a * 9) * np.clip(-v[:, 2], .1, 1))[:, None]; obj('purse', v, f, plain('purse', (.20, .10, .045), .6), parent=q)
        k = u - .62
        if k > 0: z = max(4.62, c[2] - 1.6 - 14 * k * k); v, f = lathe([(.001, -.03), (.20, -.03), (.215, 0), (.20, .03), (.001, .03)], 30); s_ = 1 if z > 4.63 else 0; obj('coin', v, f, plain('copper', (.42, .20, .09), .35), parent=empty(r, (c[0] - .15 - .5 * min(k, .5), c[1] - .3 - .8 * min(k, .5), z), (s_ * 400 * k, 0, 0)))
        cam((lerp(.4, 0, u), lerp(-13.6, -12.6, u / 1.6), 11.6), (.15, .6, 6.7), 40, 5, (.4, 0, 6))
class F1:   # after every storm
    d = (10.32, 11.96)
    def set(s, r): heaven(r, (.075, .11, .14), (.010, .016, .035), (.085, .105, .14), z1=70, e=1, cover=.85)
    def act(s, r, u, t):
        fl = max(math.exp(-((u - .30) / .06) ** 2), .8 * math.exp(-((u - .46) / .05) ** 2), math.exp(-((u - 1.12) / .08) ** 2)); day(r, 1.0 + 6 * fl, (-10, 10, 14), (.72, .84, 1), (.10, .14, .22), .6 + 1.4 * fl, .85 + .35 * fl); coast(r, t * 1.7, 0, 8, 400, 1.9, .75); R = np.random.RandomState(2)
        if fl > .15:
            m = Mat('bolt', (1, 1, 1)); m.b.inputs['Emission Color'].default_value = (.8, .9, 1, 1); m.b.inputs['Emission Strength'].default_value = 26 * fl; R2 = np.random.RandomState(int(u > .8)); x = np.cumsum(R2.normal(0, 1.7, 16)) + (-16 if u < .8 else -24); z = np.linspace(62, 4, 16); obj('bolt', *tubes(np.stack([x, 0 * x + 90, z], 1)[None], np.linspace(.5, .14, 16)[None], 5), m.m, parent=r)
            x2 = x[7] + np.cumsum(R2.normal(.9, 1.2, 7)); obj('b2', *tubes(np.stack([x2, 0 * x2 + 90, np.linspace(z[7], 18, 7)], 1)[None], np.linspace(.25, .06, 7)[None], 5), m.m, parent=r)
        q = []
        for i in range(26): k = u * 1.0 + R.uniform(-.6, .7); y = R.uniform(14, 34); x = 7.0 + .16 * y - 1.5 * max(0, k); z = 24 - 13 * max(0, k) ** 2 - R.uniform(0, 8); s_ = R.uniform(.3, 1.3); v, f = block((s_, s_ * .8, s_ * .7), i, 6, .08 * s_, .10 * s_); a_ = R.uniform(0, 6) + 3 * max(0, k); v = v @ np.array([[math.cos(a_), 0, math.sin(a_)], [0, 1, 0], [-math.sin(a_), 0, math.cos(a_)]]) @ np.array([[math.cos(i), math.sin(i), 0], [-math.sin(i), math.cos(i), 0], [0, 0, 1]]); q.append((v + (x + R.uniform(-1.5, 1), y, max(.2, z)), f))
        many(r, 'fall', q, plain('chip', (.36, .34, .29))); n = 520; a = R.uniform(0, 1, (n, 3)) * (30, 26, 26) + (-15, -6, 0); a[:, 2] = (a[:, 2] - u * 46) % 26; P_ = np.stack([a, a + (-.12, 0, 1.0)], 1); o = obj('rain', *tubes(P_, np.full((n, 2), .018), 4), plain('rain', (.55, .62, .70), .3), parent=r)
        cam((-6.5, -17, lerp(6.5, 7.5, u / 1.7)), (-3.6, 20, 9.5), 28)
def shells(par, L):
    for x, y, z, s_, a, c in L: ammonite(empty(par, (x, y, z), a), s_, c, seed=int(abs(x) * 10))
AM = ((.42, .30, .17), (.22, .20, .19), (.50, .40, .26), (.30, .17, .09))
class G:   # Mary and her brother hunt for fossils
    d = (11.96, 14.18)
    def set(s, r): day(r, 3.6, (-11, -9, 10)); heaven(r, (.86, .78, .62), (.30, .46, .62), cover=.62); s.f = 0
    def act(s, r, u, t):
        coast(r, t, 0, 8.5); k = ss(.75, 1.15, u); m = empty(r, (-1.45, -2.2, 8.0 - .9 * (1 - k)), (lerp(16, 0, k), 0, lerp(30, 6, k))); m.scale = (.79,) * 3; W_ = V3((.9, -3.0, -4.2), (2.0, -2.0, -1.25), k)
        g = girl(m, M(F('neutral', lid_up=.4), F('laugh', open=.32, squint=.35, lid_up=.55, brow_out=.12), k), u, (.55, 1.8), arms=[((-1.35, -1.35, -3.4), (-1, .3, -.6)), (W_, (1, .2, -.7))], hands=[(FIST, aim((.3, -.8, -.2), (1, 0, 0))), (dict(curl=(.42, .42, .46, .5), thumb=.6), turn(aim((-.1, -.6, -.8), (-1, 0, 0)), aim((-.1, -.35, 1), (-.4, 1, .1)), k))], rot=(lerp(24, 0, k), 0, lerp(-6, 0, k)), gaze=(0, lerp(-14, 0, k)))
        bpy.context.view_layer.update(); q = empty(r, tuple(np.array(m.matrix_world @ Vector(W_)) + np.array((.0, -.42, .62)) * (1, 1, lerp(-.8, 1, k)))); ammonite(q, .80, AM[0]); b = empty(m, (-1.0, -1.75, -5.35)); baskt(b, 1.05, .95); shells(b, [(-.3, -.2, .95, .5, (60, 20, 0), AM[1]), (.35, -.1, 1.0, .45, (70, -20, 40), AM[2]), (0, .35, 1.0, .5, (50, 0, 80), AM[3])])
        k2 = ss(1.0, 1.4, u); m = empty(r, (2.0, 0, 9.35), (0, 0, lerp(-20, -14, k2))); m.scale = (.92,) * 3; boy(m, M(F('neutral', lid_up=.5), F('laugh', open=.25, squint=.5), k2), u, (.9,), arms=[((-1.4, -1.9, -3.6), (-1, .4, -.6)), ((1.55, -.8, -4.9), (1, .4, -.3))], hands=[(FIST, aim((.1, -.9, .1), (1, 0, 0))), DH[1]], rot=(lerp(12, 6, k2), 0, lerp(0, -16, k2)), gaze=(lerp(0, -14, k2), -8)); q = empty(m, (-1.35, -2.25, -3.6), (78, 0, 10)); hammer(q, 2.6)
        cam((lerp(1.2, -.6, u / 2.2), lerp(-18, -16.2, u / 2.2), 8.2), (lerp(.3, .1, u / 2.2), 0, 7.7), 40, 5.6, (-.8, -2.5, 8))
class H_:   # and sell them
    d = (14.18, 15.08)
    def set(s, r):
        day(r, 3.4, (-8, -13, 13)); W_ = plain('lime', (.62, .56, .45)); box(r, (0, 6, 9), (30, 1, 24), W_); wd = mat('tab', lambda: wood_mat('tab', (.135, .072, .036), .55, (.7, 9, 9))); box(r, (0, 5.3, 12.8), (8.2, .5, 1.5), plain('sign', (.06, .10, .085), .5)); text(r, 'FOSSILS', (0, 4.99, 12.8), 1.25, (.75, .55, .20)); table(empty(r, (0, -1.6, 0)), 9.5, 3.8, 4.2); R = np.random.RandomState(5)
        for i in range(11): x = -3.9 + (i % 6) * 1.5 + .4 * (i // 6); y = -.9 - 1.5 * (i // 6); ammonite(empty(r, (x, y, 4.35 + .55), (-14, 0, R.uniform(-20, 20))), R.uniform(.45, .68), AM[i % 4], seed=i)
    def act(s, r, u, t):
        k = ss(.12, .42, u); m = empty(r, (-.7, 1.7, 8.0), (0, 0, 8)); m.scale = (.79,) * 3; girl(m, M('neutral', F('laugh', open=.2, squint=.5), k), u, (.75,), arms=[DOWN[0], ((1.15, -2.7, -2.1), (1, .2, -.8))], hands=[DH[0], (dict(curl=(.18, .2, .24, .3), thumb=.2), aim((.2, -.95, .0), (0, 0, 1)))], rot=(6, 0, 12), gaze=(12, -8))
        W_ = (lerp(4.9, 1.75, k), -1.0, 7.2); q = empty(r, W_); v, f, c = P.hand(side=1, skin=(.62, .39, .28), **dict(GRIP, dirt=0, lines=0)); e = empty(q, (0, 0, 0)); R_ = aim((-1, -.1, -.25), (0, 0, -1)); e.rotation_euler = R_.to_euler(); e.scale = (1.1,) * 3; obj('hand', v, f, mat('skin', skin_mat), c, parent=e); v, f = lathe([(.26, -.2), (.44, .0), (.50, .5), (.62, 2.2), (.9, 5)], 40); obj('slv', v, f, plain('slv', (.10, .06, .13)), parent=empty(q, (.05, 0, .02), (0, 86, 0))); v, f = lathe([(.001, -.03), (.22, -.03), (.24, 0), (.22, .03), (.001, .03)], 30); obj('coin', v, f, plain('gold', (.70, .46, .12), .3), parent=empty(q, (-.98, -.05, -.22), (70, 0, 20))); cam((0, -16, 9.4), (.1, 0, 7.9), 42, 5, (0, .5, 7.6))
class I_:   # one day, he finds a skull, longer than a metre
    d = (15.08, 18.22)
    def set(s, r): day(r, 3.8, (-10, -12, 11)); wall(r, (.2, 8.6, 6.4, 2.8, .55), 2); ichskull(empty(r, (.75, 3.5, 8.7), (0, -2, 0)))
    def act(s, r, u, t):
        k = ss(1.55, 2.05, u); m = empty(r, (lerp(-3.4, .1, k), lerp(.4, -1.7, k), lerp(8.6, 6.3, k)), (0, 0, lerp(58, 0, k))); m.scale = (.90,) * 3; b = math.sin(u * 11) * (1 - k)
        boy(m, M(F('neutral', open=.1, lid_up=.8, brow_in=.08, brow_out=.08), F('laugh', open=.4, squint=.2, lid_up=.8, brow_out=.12, brow_in=.12), ss(.85, 1.1, u)), u, (.55, 2.5), arms=[(V3((-.95, -2.7 + .15 * b, -.6 + .25 * b), (-4.1, -.6, -.9), k), (-.6, .8, -.7)), (V3((.9, -2.8, -.2), (4.1, -.6, -.9), k), (.6, .8, -.7))], hands=[(OPEN, turn(aim((0, -.8, .6), (0, -1, -.5)), aim((-.35, -.3, 1), (1, 0, .2)), k)), (OPEN, turn(aim((0, -.8, .6), (0, -1, -.5)), aim((.35, -.3, 1), (-1, 0, .2)), k))], rot=(lerp(-8, -4, k), 0, 0), gaze=(0, lerp(6, 0, k)))
        z = ss(.9, 2.2, u); cam((lerp(-2.2, .2, z), lerp(-14.5, -21, z), lerp(9.2, 7.6, z)), (lerp(-1.9, .1, z), 0, lerp(8.9, 7.9, z)), 44, 5.6, (0, 1, 8))
def ledge(r, w=30, l=60, seed=3):
    """Flat shale on the shore, seen from above, with a dug hollow"""
    beach(r, 70, -20, 46, n=900, seed=5); X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, 200), np.linspace(-14, l - 14, 320), indexing='ij'); p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); e = np.maximum(np.abs(X.ravel()) - w * .40, np.abs(Y.ravel() - l / 2 + 14) - l * .44) + 1.1 * noise3(p, .3, seed); k = np.clip(-e / .5, 0, 1); z = .55 * k + .07 * noise3(p, .8, 1) + .035 * noise3(p, 3, 2); j = np.clip(np.abs(((X.ravel() * .5 + .4 * noise3(p, .3, 8)) % 2.6) - 1.3) - 1.22, 0, 1) * 6; z -= j * .5; obj('ledge', *grid(X, Y, z.reshape(X.shape)), attrm('lias', .92, (3, .5, .08), (26, .4, .015)), np.array((.105, .115, .135)) * (1 + .5 * noise3(p, .4, 4) + .25 * noise3(p, 2, 5))[:, None], parent=r)
class J:   # she finds the rest
    d = (18.22, 19.72)
    def set(s, r): day(r, 3.8, (-14, -4, 10)); heaven(r, (.90, .78, .58), (.28, .44, .62), cover=.6); ledge(r); ichthyoskel(empty(r, (.6, -2.2, .85), (-90, 0, 90)), 30)
    def act(s, r, u, t):
        m = empty(r, (-3.6, -1.0, 8.4), (0, 0, 20)); m.scale = (.79,) * 3; k = ss(.1, .45, u); girl(m, F('laugh', open=.4, squint=.15, lid_up=.8, brow_out=.12), u, (.9,), arms=[(V3(DOWN[0][0], (-2.6, -.9, 1.3 + .12 * math.sin(u * 16)), k), (-1, .3, -.3)), ((2.6, -1.0, -1.4), (.8, .5, -.8))], hands=[(OPEN, turn(DH[0][1], aim((-.2, -.2, 1), (.3, -1, 0)), k)), (OPEN, aim((.8, -.5, .1), (0, 0, 1)))], rot=(-22, 0, -4), gaze=(0, 12))
        z = ss(.0, 1.3, u); cam((lerp(.4, .2, z), lerp(-15.5, -16, z), lerp(15, 28, z)), (lerp(-1.0, -.2, z), lerp(2, 9.0, z), lerp(3, 0, z)), lerp(38, 33, z))
class K:   # a sea reptile, about two hundred million years old
    d = (19.72, 23.02)
    def set(s, r): s.p = np.random.RandomState(4).uniform(-1, 1, (260, 3)) * (14, 14, 14)
    def act(s, r, u, t):
        day(r, 3.2, (-4, -6, 16), (.75, .95, 1), (.05, .26, .36), .9, 1.0); back(r, (.006, .040, .065), (.05, .36, .44), -12, 16, 30, 1.0)
        def ray(): m = Mat('ray', (0, 0, 0)); m.b.inputs['Emission Color'].default_value = (.35, .85, .90, 1); m.b.inputs['Emission Strength'].default_value = .40; m.b.inputs['Alpha'].default_value = .05; return m.m
        for i in range(16): x = -13 + i * 1.7 + .8 * math.sin(t * .7 + i); w = .5 + .35 * math.sin(i * 2.3 + t); o = obj('ray', np.array([(x - w * .4, 16, 22), (x + w * .4, 16, 22), (x + w * 2 + 5, 14, -40), (x - w * 2 + 5, 14, -40)], float), np.array([[0, 1, 2, 3]]), mat('ray', ray), parent=r); o.visible_shadow = False
        k = u / 3.3; e = empty(r, (lerp(9.5, -1.8, ss(-.35, 1.15, k)), lerp(7, -3.2, ss(0, 1, k)), lerp(2.6, -.2, k) + .25 * math.sin(t * 2)), (0, 5 * math.sin(t * 2.1), lerp(26, 34, k))); e.scale = (1.2,) * 3; ichthyo(e, t, open_=.10 + .16 * ss(1.0, 1.6, u) * (1 - ss(2.2, 2.7, u)))
        for i in range(9): R = np.random.RandomState(i); x, y, z = R.uniform(-8, 6), R.uniform(3, 12), R.uniform(-9, 9); q = empty(r, (x - u * 1.2, y, z + .3 * math.sin(t + i)), (0, 20 * math.sin(t * .8 + i), R.uniform(-40, 40))); z_ = R.uniform(.5, .95); ammonite(q, z_, AM[i % 4], seed=i); h_ = np.linspace(0, .85, 8); a = [np.array((-.60, 0, -.435)) * z_ + z_ * (h_[:, None] * (.59, 0, -.81) + (.16 * np.sin(h_ * 3 + j + t * 3) * h_ + .055 * (j - 3) * (1 + 2.2 * h_))[:, None] * np.array((.81, 0, .59)) + (.10 * np.sin(j * 2.1) * (1 + h_))[:, None] * np.array((0, 1, 0))) for j in range(7)]; obj('tent', *tubes(np.array(a), np.tile(np.linspace(.05, .012, 8), (7, 1)), 6), plain('tent', (.55, .30, .20), .4), parent=q)
        p = s.p.copy(); p[:, 2] = (p[:, 2] + u * .5 + 14) % 28 - 14; b, f = ico(.045, 1); many(r, 'motes', [(b + q, f) for q in p], plain('mote', (.55, .70, .68)))
        cam((lerp(-2.5, -3.6, k), -21, lerp(-1.5, .4, k)), (lerp(1.0, -.9, k), 0, lerp(.6, .0, k)), 38, 5, (-1, -2, 0))
def dig(r): day(r, 3.6, (-14, -8, 11), (1, .84, .62)); heaven(r, (.90, .78, .58), (.28, .44, .62), cover=.6); ledge(r, 34, 60, 6); s_ = empty(r, (0, 7.2, .86), (-90, 0, 0)); return s_
class L_:   # 1823: something even stranger
    d = (23.02, 27.36)
    def set(s, r): e = empty(dig(r), (.5, 0, -.8), (0, 64, 0)); e.scale = (.92,) * 3; plesioskel(e)
    def act(s, r, u, t):
        k = ss(1.9, 2.6, u); b = math.sin(u * 9) * (1 - k); m = empty(r, (-1.75, -2.9, 6.9), (lerp(12, 2, k), 0, lerp(26, 18, k))); W_ = V3((-.7 + .4 * b, -2.9, -2.9), (-1.3, -1.6, -3.0), k)
        woman(m, M(F('neutral', lid_up=.45), F('dread', open=.20, lid_up=1.0, smile=.1, brow_out=.12), k), u, (.9, 3.4), hem=-6.6, arms=[(W_, (-1, .3, -.6)), (V3((1.3, -2.3, -3.5), (.95, -1.45, -1.75), k), (1, .3, -.7))], hands=[(FIST, aim((.2, -.7, -.6), (1, 0, 0))), (grip(REST, OPEN, k), turn(aim((-.2, -.8, -.5), (0, 0, -1)), aim((-.35, .1, 1), (.1, 1, 0)), k))], rot=(lerp(6, 12, k), 0, lerp(6, 20, k)), gaze=(lerp(0, 12, k), -14))
        q = empty(m, tuple(np.array(W_) + (.10, -.45, -.35)), (30, 0, 0)); beam(q, (0, 0, .55), (0, 0, -.25), .13, m=mat('ash_', lambda: wood_mat('ash_', (.30, .18, .08), .6, (6, 6, .7))), n=6); R = np.random.RandomState(1); a = R.normal(0, .07, (70, 3)) * (1, 1, 0); obj('br', *tubes(np.stack([a + (0, 0, -.2), a * 1.7 + (0, 0, -.62)], 1), np.full((70, 2), .012), 4), plain('brs', (.10, .07, .045)), parent=q)
        d_ = empty(r, (2.75, -3.0, .75), (0, 0, -22)); d_.scale = (1.15,) * 3; tray(d_, .15 + .5 * k, (lerp(-10, 14, k), -10 + 5 * math.sin(u * 4)))
        z = ss(1.95, 3.6, u); cam((lerp(.3, .0, z), lerp(-17, -13.5, z), lerp(8.4, 31, z)), (lerp(.2, .1, z), lerp(0, 5.6, z), lerp(4.8, .0, z)), lerp(40, 36, z))
class N_:   # the neck is so long
    d = (27.36, 28.84)
    def set(s, r): L_.set(s, r)
    def act(s, r, u, t):
        k = ss(.0, 1.35, u); C, T = spine([(-10.6, 5.2), (-9.4, 5.6), (-8.0, 5.0), (-6.6, 3.4), (-5.0, 1.7), (-3.2, .6), (-.5, .35), (2.4, .3), (4.8, -.2), (6.9, -1.1), (8.6, -2.4)], 96); a = math.radians(64); i = lerp(44, 3, k); q = np.array([np.interp(i, range(96), C[:, j]) for j in (0, 1)]) * .92; x = q[0] * math.cos(a) + q[1] * math.sin(a) + .5; y = -q[0] * math.sin(a) + q[1] * math.cos(a) - .8 + 7.2; cam((x + 1.5, y - 7.0, 7.4), (x, y, .8), 40, 5.6, (x, y, .9))
def study(r):
    kitchen(r, .35, 1100); books(empty(r, (0, 6.2, 0)), 22, 18, 6, 2, -.2); table(empty(r, (0, -.3, 0)), 10.5, 4.2, 4.3); light('AREA', (8, -9, 13), (0, 0, 7), 1200, (1, .78, .52), 3).parent = r; E = empty(r, (-2.75, .6, 7.45), (-6, 0, 16)); box(E, (0, .12, 0), (5.4, .16, 5.7), plain('board', (.17, .09, .045), .6)); q = empty(E, (0, .02, 0), (90, 0, 0)); sheet_(q, 5.0, 5.3, bend=.05); e = empty(E, (.15, -.06, .1), (0, 22, 0)); e.scale = (.205, .012, .205); n0 = set(o.name for o in bpy.data.objects); plesioskel(e); I_k = mat('inkd', lambda: Mat('inkd', (.05, .035, .025), rough=.8).m)
    for o in bpy.data.objects:
        if o.name not in n0 and o.type == 'MESH': o.data.materials.clear(); o.data.materials.append(I_k)
    text(E, 'Plesiosaurus', (0, -.07, -2.15), .55); beam(E, (-1.4, .3, -2.9), (-1.4, .9, 2), .2); beam(E, (1.4, .3, -2.9), (1.4, .9, 2), .2)
CUV = dict(hcol=(.20, .15, .11), hair=(.95, .20, .034, 1500), who=dict(age=.75, nose=1.12, nosew=1.0, jaw=1.1, chin=1.05), coat=(.055, .022, .026), top=0, seed=9)
class O_:   # the most famous expert in Europe suspects a fake
    d = (28.84, 32.12)
    def set(s, r): study(r)
    def act(s, r, u, t):
        candle(empty(r, (3.9, -1.3, 4.45)), t, 1.15, 420); k = ss(1.55, 1.95, u); sh = 9 * math.sin((u - 2.0) * 7.5) * ss(2.0, 2.2, u) * (1 - ss(2.95, 3.2, u)); m = empty(r, (1.9, 2.5, 9.1), (lerp(8, 0, k), 0, lerp(-42, -10, k))); W_ = V3((-.95, -2.35, -.35), (-1.35, -1.9, -3.1), k)
        sir(m, M(F('neutral', squint=.6, lid_up=.5, brow_in=-.05), F('disgust', smile=-.6, sneer=.4, lid_up=.35, brow_in=-.10, brow_out=.10), k), u, (1.0, 2.6), arms=[(W_, (-1, .3, -.7)), ((1.0, -2.3, -3.6), (1, .3, -.5))], hands=[(FIST, turn(aim((.1, -.4, 1), (.7, -.5, 0)), aim((.3, -.9, .1), (1, 0, 0)), k)), (FIST, aim((-.6, -.7, 0), (0, 0, -1)))], legs=None, rot=(lerp(8, 0, k), 0, sh), gaze=(lerp(-8, 0, k), lerp(-3, 0, k)), **CUV)
        q = empty(m, tuple(np.array(W_) + V3((.05, -.35, .42), (.25, -.95, .1), k)), (lerp(12, 80, k), 0, 0)); v, f = lathe([(.44, -.05), (.54, -.05), (.54, .05), (.44, .05), (.44, -.05)], 40); v = np.array(v)[:, [0, 2, 1]]; obj('lens', v + (0, 0, 1.05), f, mat('brass', brass), parent=q); beam(q, (0, 0, -.35), (0, 0, .5), .13, m=mat('shelfw', lambda: wood_mat('shelfw', (.12, .055, .025), .5, (.7, 8, 8))), n=6)
        cam((lerp(-.8, .6, u / 3.3), lerp(-14.6, -13.4, u / 3.3), 10.0), (lerp(-.4, .1, u / 3.3), 0, 8.3), 40, 5, (1.2, 1.8, 9))
class P_:   # he was wrong
    d = (32.12, 33.03)
    def set(s, r): study(r)
    def act(s, r, u, t):
        candle(empty(r, (3.9, -1.3, 4.45)), t, 1.15, 420); k = ss(.0, .3, u); m = empty(r, (1.0, 2.2, 9.1), (2, 0, -4)); sir(m, M('neutral', F('shame', open=.05, lid_up=.55, brow_in=.16, brow_out=.02), k), u, (.55,), arms=[((-1.0, -2.3, -3.6), (-1, .3, -.5)), (V3((1.0, -2.3, -3.6), (.95, -1.45, .45), k), (1, .2, -.7))], hands=[(REST, aim((.5, -.8, 0), (0, 0, -1))), (grip(REST, OPEN, k), turn(aim((-.6, -.7, 0), (0, 0, -1)), aim((-.35, .1, 1), (-.4, 1, 0)), k))], legs=None, rot=(lerp(0, 10, k), 5, lerp(0, 10, k)), gaze=(lerp(0, 8, k), lerp(0, -6, k)), **CUV); cam((.6, lerp(-12.2, -11.6, u), 9.9), (.6, 0, 8.7), 42, 4, (1, 1.8, 9))
class Q_:   # she was right
    d = (33.03, 34.15)
    def set(s, r): day(r, 3.6, (-11, -9, 10)); heaven(r, (.92, .78, .55), (.25, .42, .62), cover=.6)
    def act(s, r, u, t):
        coast(r, t, 0, 8.5); k = ss(.0, .28, u); m = empty(r, (-.5, -.5, 10.1), (0, 0, 6)); woman(m, M('neutral', F('laugh', open=.16, squint=.25, lid_up=.58, wide=.3, brow_out=.10, brow_in=.05), k), u, (.7,), arms=[((-1.75, -.55, -3.75), (-1, .35, .1)), ((1.75, -.55, -3.75), (1, .35, .1))], hands=[(FIST, aim((.7, -.3, -.4), (0, 1, 0))), (FIST, aim((-.7, -.3, -.4), (0, 1, 0)))], rot=(lerp(0, -5, k), lerp(0, -5, k), 0)); d_ = empty(r, (2.5, -2.5, 3.5), (0, 0, -12)); d_.scale = (1.05,) * 3; tray(d_, 0, (6 * math.sin(u * 5), 8)); box(r, (2.5, -1.8, 1.7), (4.2, 4.4, 3.5), plain('boulder', (.30, .29, .26)), 4, .5); cam((.2, lerp(-15.8, -14.8, u), 8.4), (.25, 0, 8.3), 42, 5, (0, -.8, 9))
class R_:   # rich men bought her fossils
    d = (34.15, 35.95)
    def set(s, r): kitchen(r, .45, 1100); books(empty(r, (0, 6.2, 0)), 22, 18, 6, 5, -.2); light('AREA', (7, -10, 13), (0, 0, 7), 1500, (1, .80, .56), 3).parent = r; table(empty(r, (0, -1.4, 0)), 9.8, 4.2, 4.0); e = empty(r, (.65, -1.9, 5.25), (-20, 0, 0)); e.scale = (.86,) * 3; ichskull(e)
    def act(s, r, u, t):
        n = .6 * math.sin(u * 5); Gt = aim((0, -.8, .3), (1, 0, 0))
        for x, y, z, a, c, mo, w_ in ((-2.9, 2.6, 9.9, 18, (.035, .05, .035), F('wry', smile=.7, lid_up=.45), dict(who=dict(age=.6, fat=.9, chin=1.1), fat=.45, hcol=(.35, .30, .24), seed=2)), (3.0, 2.7, 10.1, -18, (.10, .035, .025), F('laugh', open=.22, squint=.7), dict(who=dict(age=.5, nose=1.15), hcol=(.05, .03, .02), seed=3, brd=None)), (.05, 3.4, 10.7, 0, (.025, .03, .06), F('neutral', squint=.4, smile=.5, brow_out=.08), dict(who=dict(age=.4, nose=.95), hcol=(.16, .08, .03), seed=8))): m = empty(r, (x, y, z), (6, 0, a + n)); sir(m, mo, u, (.5 + .2 * x % 1, 1.4), arms=[((-1.45, -1.3, -4.4), (-1, .3, -.5)), ((1.45, -1.3, -4.4), (1, .3, -.5))], hands=[(REST, aim((.4, -.6, -.6), (1, 0, -.4))), (REST, aim((-.4, -.6, -.6), (-1, 0, -.4)))], legs=None, rot=(8, 0, 3 * math.sin(u * 3 + x)), gaze=(0, -14), coat=c, **w_)
        k = ss(.35, .75, u); v, f = lathe([(.001, 0), (.7, .02), (.85, .45), (.62, .95), (.24, 1.2), (.34, 1.5), (.25, 1.5), (.1, 1.2)], 40); v = np.array(v, float); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1 + .05 * np.sin(a * 8))[:, None]; obj('bag', v, f, plain('purse', (.20, .10, .045), .6), parent=empty(r, (lerp(5.5, 3.1, k), -3.0, 4.2))); cam((lerp(-1, .8, u / 1.8), -16.2, 9.6), (.1, 0, 8.0), 40, 5.6, (0, 0, 8))
class S_:   # and wrote about them. Many never mentioned her name
    d = (35.95, 39.12)
    def set(s, r):
        kitchen(r, .5, 1300); table(empty(r, (0, 0, 0)), 14, 9, 4.0); e = empty(r, (0, .2, 4.35)); box(e, (0, 0, -.04), (7.6, 5.7, .12), plain('cover', (.16, .05, .03), .5))
        X, Y = np.meshgrid(np.linspace(-3.6, 3.6, 120), np.linspace(-2.65, 2.65, 6), indexing='ij'); z = .10 + .42 * np.exp(-((np.abs(X) - .75) / .9) ** 2) * (1 - np.exp(-(X / .28) ** 2)) + .10; obj('page', *grid(X, Y, z), mat('paper', paperm), parent=e); s.z = lambda x: float(.20 + .42 * math.exp(-((abs(x) - .75) / .9) ** 2) * (1 - math.exp(-(x / .28) ** 2)))
        q = empty(e, (-2.05, .35, .60), (-90, 0, 0)); q.scale = (.088, .012, .088); q.location[0] = -2.9; n0 = set(o.name for o in bpy.data.objects); ichthyoskel(q); K_ = mat('inkd', lambda: Mat('inkd', (.05, .035, .025), rough=.8).m)
        for o in bpy.data.objects:
            if o.name not in n0 and o.type == 'MESH': o.data.materials.clear(); o.data.materials.append(K_)
        text(e, 'A GREAT', (-1.95, 1.95, .62), .36, rot=(0, 0, 0)); text(e, 'SEA REPTILE', (-1.95, 1.5, .62), .36, rot=(0, 0, 0)); text(e, 'bought by', (1.95, 1.75, .62), .34, rot=(0, 0, 0)); text(e, 'a gentleman', (1.95, 1.30, .62), .42, rot=(0, 0, 0)); text(e, 'found by', (1.95, -.35, .62), .42, rot=(0, 0, 0)); I2 = mat('inkl', lambda: Mat('inkl', (.03, .02, .015)).m); ln = lambda x0, x1, y, w=.022: obj('ln', *grid(*[a_.reshape(2, 2) for a_ in (np.array([x0, x0, x1, x1]), np.array([y - w, y + w] * 2), np.full(4, .61))]), I2, parent=e)
        for y in (.75, .52, .29): ln(.75, 3.15 - (y < .4) * .8, y)
        for y in (-1.0, -1.25, -1.5, -1.75, -2.0): ln(-3.2, -.72 - (y < -1.9) * 1.1, y)
        ln(.85, 3.05, -1.15, .02); ln(1.0, 2.9, -2.1)
    def act(s, r, u, t):
        k = ss(1.25, 2.1, u); q = empty(r, (2.75 + .45 * math.sin(max(0, u - 1.9) * 3.2), -.35 + .06 * math.sin(u * 9), 5.05 + .5 * (1 - ss(1.5, 1.9, u))), (-28, 24, 0)); v, f = tubes(np.array([[(0, 0, 0), (.05, .02, .8), (.18, .05, 2.0), (.5, .1, 3.4)]]), np.array([[.012, .05, .05, .02]]), 8); obj('quill', v, f, plain('qs', (.60, .54, .42)), parent=q); A_, B_ = np.meshgrid(np.linspace(0, 1, 30), np.linspace(-1, 1, 12), indexing='ij'); w = .42 * np.sin(np.pi * A_ ** .7) * (1 + .05 * np.sin(A_ * 60)); obj('fth', *grid(.10 + .42 * A_ ** 1.6 + B_ * w, .06 + .12 * B_ ** 2 * w, 1.1 + 2.7 * A_ - .3 * np.abs(B_) * w), plain('fth', (.68, .64, .56)), parent=q)
        candle(empty(r, (-4.3, 3.4, 4.15)), t, 1.2, 300); cam((lerp(-.8, 1.6, k), lerp(-8.6, -3.6, k), lerp(13.6, 10.0, k)), (lerp(-.2, 1.75, k), lerp(.2, -.35, k), 4.8), lerp(36, 40, k), 8, (1, 0, 4.9))
class T_:   # London's Geological Society never let her in. She was a woman
    d = (39.12, 43.62)
    def set(s, r):
        day(r, 3.0, (-9, -13, 13), (1, .88, .70)); A_ = STONE(); q = []; R = np.random.RandomState(1)
        for i in range(17):
            for j in range(-5, 6):
                x = j * 3.6 + (i % 2) * 1.8; z = .85 + i * 1.7
                if abs(x) < 4.6 and z < 13.4: continue
                v, f = block((3.52, 1.2, 1.62), i * 20 + j, 7, .06, .02); q.append((v + (x + R.normal(0, .01), 5.2 + R.normal(0, .03), z), f))
        many(r, 'ash', q, A_); [box(r, (x, 6.2, 14), (20, .5, 40), A_) for x in (-14.7, 14.7)]; box(r, (0, 6.2, 24), (12, .5, 20), A_); [column(r, x, 3.4, 13.2, .85) for x in (-4.1, 4.1)]; box(r, (0, 3.6, 14.0), (11, 2.4, 1.5), A_, 3); box(r, (0, 3.4, 15.0), (12, 3.0, .6), A_, 4); text(r, 'GEOLOGICAL SOCIETY', (0, 2.36, 14.0), .60, (.10, .07, .04)); box(r, (0, 2.6, .25), (11.5, 5.2, .5), A_, 5); box(r, (0, -.6, -.1), (40, 30, .3), plain('pave', (.30, .28, .25)), 6); box(r, (0, 9.5, 8), (12, .5, 20), plain('dk', (.05, .035, .025))); s.D = mat('gd', lambda: wood_mat('gd', (.035, .085, .065), .4, (7, 7, .7)))
    def act(s, r, u, t):
        c = ss(1.75, 2.25, u)
        for sd in (-1, 1):
            e = empty(r, (sd * 4.2, 4.9, .5), (0, 0, -sd * lerp(78, 0, c) if sd > 0 else 0)); w = -sd * 2.09; box(e, (w, 0, 6.3), (4.14, .30, 12.4), s.D, 2)
            for z, h in ((3.2, 4.2), (8.9, 5.6)): box(e, (w, -.18, z), (3.0, .12, h), s.D, 3, .05)
            v, f = lathe([(.001, 0), (.16, .02), (.2, .2), (.12, .3), (.001, .3)], 20); v = np.array(v)[:, [0, 2, 1]] * (1, -1, 1); obj('knob', v + (w * 1.75, -.2, 6), f, mat('brass', brass), parent=e)
        if c < .97: k = ss(.35, .65, u); m = empty(r, (1.35, lerp(4.2, 7.5, c), 10.9), (0, 0, -12)); sir(m, F('disgust', sneer=.3, smile=-.5, lid_up=.3, brow_out=.12), u, (.9,), arms=[(V3(DOWN[0][0], (-1.35, -2.5, -1.0), k), (-1, .3, -.6)), DOWN[1]], hands=[(grip(REST, OPEN, k), turn(DH[0][1], aim((0, -.15, 1), (0, -1, 0)), k)), DH[1]], rot=(4, 0, -6), gaze=(-8, -8), coat=(.03, .035, .05), hose=(.30, .27, .20), who=dict(age=.6, nose=1.15, jaw=1.1), hcol=(.25, .22, .18))
        k = ss(2.7, 3.15, u); m = empty(r, (-1.7, -2.6, 9.95), (0, 0, lerp(148, 14, k))); woman(m, M(F('neutral'), F('neutral', smile=-.30, lid_up=.62, brow_in=-.04, brow_out=.08), ss(3.2, 3.5, u)), u, (3.05, 4.1), arms=[((-.9, -1.6, -3.9), (-1, .4, -.5)), ((.9, -1.6, -3.9), (1, .4, -.5))], hands=[(FIST, aim((.5, -.8, 0), (1, 0, 0))), (FIST, aim((-.5, -.8, 0), (-1, 0, 0)))], rot=(lerp(-6, 0, k), 0, 0)); b = empty(m, (0, -1.95, -5.6)); baskt(b, 1.1, 1.0); shells(b, [(-.3, -.2, 1.0, .5, (60, 20, 0), AM[0]), (.35, 0, 1.05, .48, (70, -20, 40), AM[2])])
        d_ = empty(r, (2.5, -3.2, .05), (0, 0, lerp(160, -14, ss(2.9, 3.4, u)))); d_.scale = (1.1,) * 3; tray(d_, .5, (0, 4)); z = ss(2.5, 3.6, u); cam((lerp(.8, -.2, z), lerp(-21, -16.5, z), lerp(8.2, 8.6, z)), (lerp(.1, -.2, z), 0, lerp(8.1, 7.7, z)), 38, 5.6, (0, lerp(2, -2.6, z), 8))
class U_:   # today her monsters hang in a famous museum
    d = (43.62, 46.86)
    def set(s, r):
        world((.36, .40, .48), .5); light('AREA', (-7, -14, 24), (0, 6, 10), 5200, (1, .86, .66), 6).parent = r; light('AREA', (9, -10, 14), (0, 6, 9), 1800, (.72, .84, 1), 6).parent = r; T1, T2 = plain('terra', (.50, .36, .22)), plain('terrb', (.26, .30, .36)); q, q2 = [], []
        for i in range(26):
            for j in range(-7, 8): v, f = block((2.4, .8, 1.16), i * 31 + j, 5, .04, .015); (q2 if i % 4 == 3 else q).append((v + (j * 2.45 + (i % 2) * 1.2, 8.2, .6 + i * 1.2), f))
        many(r, 'wl', q, T1); box(r, (0, 9, 18), (44, .5, 60), T1); many(r, 'wb', q2, T2); box(r, (0, -4, -.2), (44, 28, .4), plain('mosaic', (.40, .33, .24), .3))
        for x in (-8.4, 8.4): column(r, x, 6.0, 22, 1.0)
        a = np.linspace(0, np.pi, 40); [obj('arch', *tubes(np.stack([8.4 * np.cos(a), 0 * a + 6.0 - .5 * i, 22.5 + (8.4 - i * .8) * np.sin(a) * .8], 1)[None], np.full((1, 40), .75 - .2 * i), 12), (T1, T2)[i], parent=r) for i in (0, 1)]
        for z, w, h, F_, at, sc in ((15.6, 13.6, 5.0, ichthyoskel, (-4.6, .55), .40), (9.2, 13.6, 6.0, plesioskel, (.5, -.4), .60)):
            e = empty(r, (0, 7.35, z)); box(e, (0, .15, 0), (w, .5, h), plain('slabr', (.15, .155, .17), .8, (2, .5, .08)), 3); frame(e, w, h, .5, (.20, .11, .05)); q_ = empty(e, (at[0], -.2, at[1])); q_.scale = (sc,) * 3; F_(q_)
        for z, tx in ((12.62, 'ICHTHYOSAUR'), (5.55, 'PLESIOSAUR')): box(r, (0, 7.2, z), (5.4, .2, .85), plain('brassp', (.55, .40, .16), .35)); text(r, tx, (0, 7.05, z), .58)
    def act(s, r, u, t):
        for x, y, sc, c, h_, hc, kw in ((-3.0, -1.6, .52, (.50, .09, .06), (.05, .08, .16), (.10, .045, .018), dict(p=1)), (-.6, -.9, .46, (.60, .42, .06), (.06, .06, .07), (.03, .02, .012), {}), (2.7, -1.4, .74, (.05, .16, .24), (.09, .08, .07), (.05, .025, .012), {})):
            k = ss(.5, .9, u) * kw.get('p', 0); m = empty(r, (x, y, 10.25 * sc), (0, 0, 180 + 8 * x)); m.scale = (sc,) * 3; g = londoner(m, 'neutral', [DOWN[0], (V3(DOWN[1][0], (1.6, -2.3, .7), k), (1, .3, -.4))], [DH[0], (dict(curl=(.0, .8, .85, .88), thumb=.85) if k > .5 else REST, turn(DH[1][1], aim((.1, -.8, .6), (0, -.5, -1)), k))], LG, cloth=c, hose=h_, belt=h_, band=0, cuffs=0, buttons=0, hcol=hc, hair=(1.5 if x < -2 else .5, .10, .032, 1500), headkw=dict(rot=(-20, 0, 4 * math.sin(u * 1.5 + x)), dirt=0), who=dict(age=0)); g.scale = (1.2 if sc < .6 else 1,) * 3
        z = ss(0, 3.2, u); cam((lerp(-1.6, 1.2, z), lerp(-23, -25, z), 5.2), (0, 6, lerp(9.8, 11.2, z)), 32)
class V_:   # and the world knows her name. Mary Anning
    d = (46.86, 50.55)
    def set(s, r):
        world((.30, .28, .30), .5); light('AREA', (-7, -13, 17), (0, 0, 9), 3000, (1, .86, .66), 3.5).parent = r; light('AREA', (8, -12, 8), (0, 0, 8), 900, (.7, .82, 1), 5).parent = r; s.f = 1
        o = r; W_, H = 7.6, 10.6; q = plain('wallr', (.23, .035, .035), .85)
        for a, sz in (((0, .6, 9.3 + H / 2 + 10), (60, .5, 20)), ((0, .6, 9.3 - H / 2 - 10), (60, .5, 20)), ((-W_ / 2 - 15, .6, 9.3), (30, .5, H)), ((W_ / 2 + 15, .6, 9.3), (30, .5, H))): v, f = block(sz, 1, 4, .001, 0); obj('w', v + a, f, q, parent=r).visible_shadow = False
        frame(empty(r, (0, .35, 9.3)), W_, H, 1.15); box(r, (0, .2, 1.85), (5.6, .25, 1.55), plain('brassp', (.55, .40, .16), .35)); text(r, 'MARY ANNING', (0, .04, 2.12), .72); text(r, '1799 - 1847', (0, .04, 1.42), .5); heaven(r, (.90, .74, .50), (.25, .40, .56), y=150, cover=.6); light('SUN', (-9, -12, 12), (0, 0, 0), 2.2, (1, .84, .62), .05).parent = r; coast(empty(r, (-3.5, 27, 1.5)), 0, 0, 8.5, 300); ob('hill', grid(*np.meshgrid(np.linspace(-14, 14, 60), np.linspace(1.2, 13, 40), indexing='ij'), 3.6 + 0 * np.zeros((60, 40))), (.13, .16, .06), attrm('sand', .75, (2, .4, .08), (30, .5, .02)), r)
    def act(s, r, u, t):
        k = ss(1.75, 2.2, u); m = empty(r, (-.6, 3.9, 10.6), (0, 0, 8)); m.scale = (1.15,) * 3; woman(m, M(F('neutral', smile=.35, lid_up=.62, brow_out=.05, brow_in=.04), F('laugh', open=.14, squint=.25, lid_up=.60, wide=.3, brow_out=.08, brow_in=.04), k), u, (.9, 2.9), arms=[((-1.05, -1.75, -3.3), (-1, .3, -.6)), ((1.1, -1.8, -3.5), (1, .3, -.6))], hands=[(FIST, aim((.3, -.7, .5), (1, 0, 0))), (REST, aim((.3, -.8, -.5), (0, .2, -1)))], hem=-8, rot=(0, lerp(0, 4, k), lerp(-4, 0, k)), gaze=(0, 0)); q = empty(m, (-.85, -2.15, -3.2), (6, -14, 0)); hammer(q, 2.6); d_ = empty(r, (1.95, 2.2, 3.7), (0, 0, -16)); d_.scale = (1.05,) * 3; tray(d_, 0, (5 * math.sin(u * 2.2), 6)); z = ss(.1, 3.0, u); cam((lerp(-.6, .2, z), lerp(-6.5, -21.5, z), lerp(10.4, 8.6, z)), (lerp(-.5, 0, z), 0, lerp(10.0, 7.9, z)), 40)
SHOTS = [A, B, C, D, E_, F1, G, H_, I_, J, K, L_, N_, O_, P_, Q_, R_, S_, T_, U_, V_]
PAINT = 1   # film.py paints every picture over in oil
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
