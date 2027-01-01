"""Phineas Gage, shot by shot, painted in oil afterwards (oil.py). Sources: Harvard Medical School, Warren Anatomical Museum (13-pound tamping iron, 13 September 1848, walked to the cart, home after about ten weeks, coaches in Chile, died 21 May 1860, skull and iron in the museum); Wikipedia, Phineas Gage, quoting Harlow 1848 and 1868 (iron 3 ft 7 in long, 1 1/4 in thick, landed 80 ft away; in at the left cheek, behind the left eye, out through the top; spoke within minutes, sat upright in an ox cart; "Doctor, here is business enough for you"; coffin in readiness; left eye blind; "no longer Gage"; coach with six horses; a doctor in Chile: "no impairment whatever of his mental faculties"; the iron his constant companion). The road bed had no rails yet."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from gage import *
FL = lambda x, y: 0 * x
def trot(ph): return [((-.62, -1.2 * math.sin(ph), -10.2 + .5 * max(0, math.cos(ph))), (0, -1, 0)), ((.62, 1.2 * math.sin(ph), -10.2 + .5 * max(0, -math.cos(ph))), (0, -1, 0))]
class A:   # an iron bar has just gone through this man's head
    d = (0, 2.55)
    def set(s, r): cutting(r)
    def act(s, r, u, t):
        k = u / 2.55; m = empty(r, (0, -1, 8.6), (-8, 0, 0)); g = gage(m, F('dread', open=.42, lid_up=.95, brow_in=.22, brow_out=.12), 0, (), [((-1.9, -1.5, -2.6), (-1, .2, -.5)), ((2.0, -1.3, -2.2), (1, .2, -.5))], [(OPEN, aim((-.3, -.7, .6), (0, -1, -.3))), (OPEN, aim((.3, -.7, .6), (0, -1, -.3)))], rot=(-9, -6, lerp(-26, -18, k)), gaze=(4, 10))
        c = (IN + OUT) / 2 + AX * lerp(2.2, 4.0, k); e = along(g, c - AX, c + AX); iron(e); sm = mat('smk', lambda: softw_()); R = np.random.RandomState(3)
        for i in range(26): q = R.rand(4); b, f = ico(1, 3); o = obj('dust', b * (1 + .25 * noise3(b, 1.5, i))[:, None] * (.10 + .55 * q[0] * (.5 + k)), f, sm, parent=r); o.location = (lerp(2.6, 4.2, q[1]) + .5 * k, -1.4 + 1.6 * q[2], lerp(1.5, 7.0, q[3]) + .5 * k); o.color = (1, 1, 1, .5); o.visible_shadow = False
        sparks(r, u, (2.6, -1.0, 3.2)); cam((lerp(-1.5, -.6, k), lerp(-13.5, -12.0, k), 8.6), (.1, 0, lerp(9.0, 9.3, k)), 46, 5, (0, -1.8, 8.6))
def softw_(): m = Mat('smk', (.55, .50, .44)); nt = m.n; lw = nt.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; oi = nt.new('ShaderNodeObjectInfo'); mu = nt.new('ShaderNodeMath'); mu.operation = 'SUBTRACT'; mu.inputs[0].default_value = 1; m.l.new(lw.outputs['Facing'], mu.inputs[1]); m2 = nt.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m.l.new(mu.outputs[0], m2.inputs[0]); m.l.new(oi.outputs['Alpha'], m2.inputs[1]); m.l.new(m2.outputs[0], m.b.inputs['Alpha']); return m.m
def sparks(r, u, at, n=46):
    R = np.random.RandomState(8); m = mat('spk', lambda: labm_((1, .50, .12), 9)); L = []
    for i in range(n): d = R.normal(0, 1, 3) * (.9, .6, .5) + (0, -.2, 1.3); q = (u * .55 + R.rand() * .8) % 1.1; p = np.array(at) + d * q * 2.6 - np.array((0, 0, 2.2)) * q * q; w = d * .16 * (1 - q * .7); L.append(tubes(np.array([[p, p + w * .5, p + w]]), np.array([[.006, .035 * (1 - q * .8), .004]]), 5))
    many(r, 'spk', L, m)
class B:   # minutes later, he is talking
    d = (2.55, 5.14)
    def set(s, r): cutting(r); box(r, (0, .8, 1.1), (4.6, 3.4, 2.2), plain('seatr', (.33, .32, .31)), 4, .4)
    def act(s, r, u, t):
        q = .5 + .5 * math.sin(u * 11); sp = ss(.3, .6, u); m = empty(r, (0, -.6, 8.15), (4, 0, 4)); gage(m, M('tired', F('neutral', open=.10 + .24 * q, lid_up=.62, brow_in=.14, brow_out=.08), sp), u, (.35, 1.7), [((-1.55, -2.0, -4.2 + .5 * sp * math.sin(u * 4)), (-1, .1, -.5)), ((1.5, -2.2, -5.3), (1, .2, -.3))], [(OPEN, aim((-.1, -1, .4), (0, .3, 1))), (REST, aim((-.2, -1, -.1), (0, 0, -1)))], SIT, rot=(2, 3, lerp(-16, -6, sp)), gaze=(-12 * sp, 4), hurt=1)
        a = empty(r, (-3.9, 1.6, 10.3), (6, 0, 52)); man_(a, F('dread', open=.25, lid_up=.95, brow_in=.24), u, (1.1,), [((-1.5, -1.6, -3.3), (-1, .1, -.5)), ((1.5, -1.5, -3.4), (1, .1, -.5))], [(OPEN, aim((0, -.8, .6), (0, 0, 1))), (OPEN, aim((0, -.8, .6), (-.4, 0, 1)))], gaze=(10, -8), **WORK[0]); b = empty(r, (4.0, 1.9, 10.3), (6, 0, -50)); man_(b, F('dread', open=.35, lid_up=.95, brow_in=.2, brow_out=.1), u, (.8, 2.2), [((-1.1, -1.7, -3.4), (-1, .1, -.5)), ((1.1, -1.7, -3.4), (1, .1, -.5))], [(OPEN, aim((0, -.8, .6), (.4, 0, 1))), (OPEN, aim((0, -.8, .6), (-.4, 0, 1)))], gaze=(-10, -8), **WORK[1])
        z = u / 2.6; cam((lerp(.8, -.4, z), lerp(-21, -18, z), 8.6), (0, 0, 7.4), 38, 5, (0, -1.5, 8))
class C:   # in at the cheek, behind the eye
    d = (5.14, 7.45); k0, k1 = -9.2, -.6
    def set(s, r): world((.10, .13, .20), .5); day(r, 2.6, (-9, -12, 9), (1, .86, .68), (.20, .26, .40), .5, .95); box(r, (0, 30, 8), (120, 1, 90), plain('bk', (.060, .085, .120), .95), 1, .05)
    def act(s, r, u, t):
        L = s.d[1] - s.d[0]; z = u / L; g = empty(r, (0, 0, 0), (0, 0, lerp(-38, -30, z))); skull(g); q = lerp(s.k0, s.k1, ss(-.1, 1, z) if s.k0 < -5 else ss(0, .75, z)); c = (IN + OUT) / 2 + AX * q; iron(along(g, c - AX, c + AX)); b, f = ico(.17, 4); e = empty(g, (-.30, -.66, .0))
        cam((lerp(.5, 0, z), lerp(-8.6, -7.6, z), -.1), (.05, 0, .05), 52)
class D(C):   # and out through the top of his skull
    d = (7.45, 9.41); k0, k1 = -.6, 7.5
class E_:   # he rides into town sitting up
    d = (9.41, 11.35)
    def set(s, r): vermont(r); field(r, rollh, road=(lambda x, y: x - .73 * y + 0, 6.5)); trees(r, rollh, woods(46, (-60, 60), (15, 60), (8, 14), 4))
    def act(s, r, u, t):
        z = u / 1.94; x = lerp(5.5, 3.6, z); c = empty(r, (x, lerp(7.5, 5.5, z), .1), (0, 0, -36)); c.scale = (.92,) * 3; oxcart(c, t, t * 2.6); j = .07 * math.sin(t * 9); m = empty(c, (-.2, 3.4, 9.7 + j), (-4, 0, 22)); gage(m, F('neutral', lid_up=.5, brow_in=.12, open=.06), u, (.9,), [((-1.9, -1.4, -4.6), (-1, .2, -.3)), ((1.7, -1.7, -5.3), (1, .2, -.3))], [(FIST, aim((-.4, -.8, -.3), (0, 0, -1))), (REST, aim((-.2, -1, 0), (0, 0, -1)))], SIT, rot=(0, 4 * math.sin(t * 4.5), 6), gaze=(6, 0), hurt=1); n_ = empty(c, (0, 1.3, 3.9)); box(n_, (0, 2.3, .8), (4.8, 1.9, 1.6), plain('hay', (.50, .36, .12), .95), 3, .3)
        a = empty(c, (-5.6, -1.5, 11.2), (3, 0, 8)); man_(a, 'dread', u, (.6,), [((-1.5, -1.0, -4.6), (-1, .3, -.3)), ((1.6, -.6 + .8 * math.sin(t * 5.2), -4.9), (1, .4, -.2))], DH, trot(t * 5.2), gaze=(0, 4), rot=(0, 0, -20), **WORK[0])
        cam((lerp(1.0, .2, z), -29, lerp(12.0, 11.4, z)), (lerp(.3, -.1, z), 0, 7.2), 34)
class F1:   # and tells the doctor: here is business enough for you
    d = (11.35, 14.76)
    def set(s, r): vermont(r); porch(r); e = empty(r, (-2.9, -.6, .5), (0, 0, 24)); chair(e, 2.3, 2.3)
    def act(s, r, u, t):
        sp = ss(1.75, 1.95, u) * (1 - ss(3.1, 3.3, u)); q = abs(math.sin(u * 9.5)); m = empty(r, (-2.9, -.75, 8.55), (0, 0, 24)); up = ss(1.6, 2.0, u); gage(m, M(F('tired', lid_up=.42), F('wry', open=.05 + .20 * q * sp, lid_up=.60, smile=.75, brow_out=.12), up), u, (.7, 2.5), [(V3((-1.5, -2.0, -5.2), (-1.3, -2.2, -2.2), up), (-1, .1, -.5)), ((1.5, -2.0, -5.3), (1, .2, -.3))], [(OPEN, turn(aim((.1, -1, -.1), (0, 0, -1)), aim((.9, -.3, .9), (.2, .3, .9)), up)), (REST, aim((-.2, -1, -.1), (0, 0, -1)))], SIT, rot=(-3, 5, lerp(4, 20, up)), gaze=(10, 8), hurt=1)
        b = empty(r, (2.9, -.9, 10.9), (8, 0, -38)); man_(b, M(F('neutral', brow_in=.1), F('dread', open=.22, lid_up=.98, brow_in=.2, brow_out=.16), ss(2.0, 2.5, u)), u, (1.0,), [((-1.2, -1.5, -3.6), (-1, .1, -.5)), ((1.7, -.5, -4.7), (1, .2, -.2))], [(OPEN, aim((-.1, -.8, .6), (.3, 0, 1))), (FIST, aim((0, -.1, -1), (-1, 0, 0)))], top=1, gaze=(-8, -12), rot=(8, 0, 0), **WILL); h = empty(b, (1.7, -.5, -6.2)); box(h, (0, 0, -.35), (1.1, 2.4, 1.5), plain('bag', (.07, .035, .020), .5), 5, .22)
        z = u / 3.41; cam((lerp(.3, -.5, z), lerp(-24, -20.5, z), 9.4), (lerp(.1, -.3, z), 0, 8.1), 38)
class G:   # then the wound turns bad
    d = (14.76, 16.74)
    def set(s, r): sickroom(r); light('AREA', (6, -8, 12), (0, 3, 5), 420, (1, .74, .48), 4).parent = r
    def act(s, r, u, t):
        e = empty(r, (0, 0, 0), (0, 0, 0)); bed(e); j = .05 * math.sin(u * 7); m = empty(e, (0, 3.15, 3.75 + .03 * math.sin(u * 5)), (-76, 0, 0)); gage(m, M(F('tired', lid_up=.16, open=.12), F('effort', open=.16, lid_up=.10, brow_in=.16), .5 + .5 * math.sin(u * 4)), 0, (), [((-1.5, -1.6, -3.9), (-1, .1, -.4)), ((1.5, -1.6, -3.9), (1, .1, -.4))], [(REST, aim((.5, -.3, -.8), (0, 1, 0))), (REST, aim((-.5, -.3, -.8), (0, 1, 0)))], None, look='bed', wrap=1, rot=(14, 7 * math.sin(u * 2.6), 10 * math.sin(u * 2.6))); sweat(m)
        box(r, (5.4, 3.6, 2.0), (2.6, 2.6, 4.0), wood2(), 5, .1); candle(empty(r, (5.3, 3.0, 4.05)), t, 1.3, 520); d = empty(r, (-4.3, 2.9, 9.4), (16, 0, 58)); man_(d, F('shame', lid_up=.5, brow_in=.2), u, (.8,), [((-1.2, -1.8, -4.0), (-1, .1, -.5)), ((1.2, -2.6, -3.6), (1, .1, -.5))], [(REST, aim((.3, -.9, 0), (0, 0, -1))), (REST, aim((-.1, -1, -.2), (0, 0, -1)))], rot=(8, 0, 0), gaze=(4, -12), **HARLOW)
        z = u / 1.98; cam((lerp(2.4, 1.2, z), lerp(-10.5, -8.8, z), lerp(13.4, 12.6, z)), (-.5, 2.8, 6.0), 33)
def sweat(m): pass
class H_:   # his friends get his coffin ready
    d = (16.74, 18.62)
    def set(s, r): sickroom(r, 0, 0); coffin(empty(r, (0, 3.9, .1), (-7, 0, 0))); light('AREA', (-7, -9, 13), (0, 2, 7), 700, (1, .72, .46), 4).parent = r
    def act(s, r, u, t):
        k = ss(.2, 1.5, u); l = empty(r, (lerp(3.9, 2.9, k), 1.2, .1), (-7, 0, 0)); coffin_lid(l); c = empty(r, (-5.6, -2.5, 6.2)); candle(c, t, 1.4, 700); a = empty(r, (-3.9, .4, 10.3), (3, 0, 30)); man_(a, F('shame', lid_up=.45, brow_in=.18), u, (.9,), [((-.5, -1.7, -4.0), (-1, .1, -.5)), ((.5, -1.8, -3.9), (1, .1, -.5))], [(REST, aim((.7, -.5, -.3), (0, 1, 0))), (REST, aim((-.7, -.5, -.3), (0, 1, 0)))], rot=(14, 0, 0), gaze=(0, -12), **{**WORK[1], 'cap': None, 'vest': None}); b = empty(r, (lerp(5.3, 4.5, k), .1, 10.3), (3, 0, -34)); man_(b, F('shame', lid_up=.5, brow_in=.2, open=.05), u, (.5, 1.4), [((-1.3, -1.9, -2.6), (-1, .1, -.5)), ((-.6, -1.9, -4.8), (1, -.1, -.6))], [(grip(OPEN, FIST, .5), aim((-.2, -.3, 1), (-.2, 1, 0))), (grip(OPEN, FIST, .5), aim((-.6, -.5, .4), (-.2, 1, 0)))], rot=(8, 0, 10), gaze=(-8, -6), **{**WORK[2], 'cap': None, 'vest': None})
        z = u / 1.88; cam((lerp(.6, -.2, z), lerp(-21.5, -19, z), 8.6), (0, 0, 7.5), 40)
def coffin_lid(par):
    o = [(-1.15, 0), (-1.95, 9.4), (-1.1, 13), (1.1, 13), (1.95, 9.4), (1.15, 0)]; n = 6; V = np.array([(x, d, z) for d in (-.13, .13) for x, z in o]); obj('lid', V, [(0, i, i + 1) for i in range(1, 5)] + [(6, 7 + i, 6 + i) for i in range(1, 5)] + [q for i in range(6) for q in ((i, 6 + i, 6 + (i + 1) % 6), (i, 6 + (i + 1) % 6, (i + 1) % 6))], mat('pineb', lambda: wood_mat('pineb', (.30, .17, .075), .65, (6, 6, .5))), smooth=False, parent=par)
class I_:   # but he wakes up
    d = (18.62, 19.88)
    def set(s, r): G.set(s, r); light('AREA', (8, -6, 14), (0, 3, 4), 900, (1, .86, .66), 4).parent = r
    def act(s, r, u, t):
        k = ss(.25, .55, u); bed(r, body=0); m = empty(r, (0, 3.15, 3.75), (-76, 0, 0)); gage(m, M(F('tired', lid_up=.0, lid_lo=.1), F('neutral', lid_up=.80, brow_out=.10, brow_in=.12, open=.08), k), u, (.95,), [((-1.5, -1.3, -4.4), (-1, .1, -.4)), ((1.5, -1.3, -4.4), (1, .1, -.4))], [(REST, aim((.5, -.3, -.8), (0, 1, 0))), (REST, aim((-.5, -.3, -.8), (0, 1, 0)))], None, look='bed', wrap=1, shut=.72 * k, rot=(lerp(12, 20, k), 0, lerp(-12, 4, k)), gaze=(0, lerp(0, 8, k))); z = u / 1.26; cam((.5, lerp(-2.6, -1.9, z), lerp(11.5, 11.0, z)), (0, 3.3, 4.6), 44)
class J:   # ten weeks later, he goes home
    d = (19.88, 22.0)
    def set(s, r): vermont(r); field(r, rollh, road=(lambda x, y: x + .02 * (y - 10) ** 1 * 0, 4.4), c0=(.25, .22, .10), c1=(.46, .38, .17)); trees(r, rollh, [q for q in woods(60, (-50, 50), (-2, 70), (9, 15), 8, 8)], 5, [(.30, .17, .07), (.42, .20, .05), (.24, .15, .08)])
    def act(s, r, u, t):
        x = u / 2.12; m = empty(r, (-.9, lerp(3.5, .0, x), 10.3), (2, 0, 6)); ph = t * 5.2; gage(m, F('neutral', smile=.45, lid_up=.55, brow_in=.10, open=.04), u, (.8, 1.8), [((-1.6, -.35 - .6 * math.sin(ph), -5.1), (-.6, .7, -.3)), ((1.75, -1.5, -3.2), (1, .2, -.5))], [(REST, aim((.05, -.3, -1), (1, 0, 0))), (FIST, aim((-.2, -1, .1), (-1, 0, .1)))], trot(ph), look='after', rot=(0, 3 * math.sin(ph), 0), gaze=(0, 0)); tophat_less = 0
        e = empty(m, (1.72, -1.95, -5.55), (0, 0, 0)); iron(e); cam((lerp(1.4, .2, x), -19.5, 8.2), (.1, 0, 7.6), 38)
class K_:   # blind in one eye, and changed
    d = (22.0, 24.1)
    def set(s, r): study48(r)
    def act(s, r, u, t): k = ss(1.15, 1.45, u); m = empty(r, (0, 0, 10.2), (0, 0, lerp(10, 2, u / 2.1))); gage(m, M(F('neutral', lid_up=.55, brow_in=.05), F('disgust', lid_up=.42, squint=.25, sneer=.25, smile=-.45, brow_in=-.08, brow_out=.05), k), u, (.7,), look='after', legs=None, rot=(lerp(-2, 5, k), 0, lerp(-16, 0, k)), gaze=(0, 0)); z = u / 2.1; cam((lerp(.5, 0, z), lerp(-9.5, -8.2, z), 10.0), (.05, 0, 9.55), 46)
def study48(r): box(r, (0, 0, -.5), (60, 40, 1), wood2(), 1, .02); world((.10, .09, .09), .4); day(r, 2.4, (-9, -11, 12), (1, .80, .58), (.20, .20, .24), .5, .95); box(r, (0, 7, 9), (50, .6, 30), plain('gwall', (.14, .17, .15), .95), 1, .05); [box(r, (x, 6.6, 9), (.22, .2, 30), plain('gw2', (.20, .22, .18), .95), 1, .02) for x in np.arange(-15, 16, 3.0)]
class L_:   # rude. restless.
    d = (24.1, 25.72)
    def set(s, r): study48(r); e = empty(r, (0, .4, 0)); table48(e)
    def act(s, r, u, t):
        h = ss(.05, .16, u) * (1 - ss(.16, .24, u)); k2 = ss(.55, .75, u); q = abs(math.sin(u * 12)); m = empty(r, (0, 3.2, 10.4), (lerp(12, 4, k2), 0, lerp(-8, 14, k2))); gage(m, F('disgust', open=.22 + .3 * q, lid_up=.60, sneer=.8, wide=.4, brow_in=-.12, brow_out=.08, smile=-.5), u, (), [((-1.4, -2.3, lerp(-4.6, -3.0, h)), (-1, .1, -.4)), (V3((1.4, -2.2, -3.6), (2.5, -1.2, -1.4), k2), (1, .2, -.6))], [(FIST, aim((.1, -1, -.1), (0, 0, -1))), (grip(FIST, OPEN, k2), turn(aim((-.2, -1, .1), (-1, 0, 0)), aim((.9, -.3, .5), (0, -1, 0)), k2))], LG, look='after', rot=(3, 0, lerp(0, -16, k2)), gaze=(0, 0)); sh = h * .12; cam((sh, lerp(-14.5, -13.6, u / 1.62), 9.8 + sh), (.1, 0, 8.3), 40)
def table48(par): box(par, (0, 0, 5.3), (13, 4.4, .4), wood1(), 3, .06); [beam(par, (x, y, 0), (x, y, 5.2), .5, m=wood2(), n=8) for x in (-5.8, 5.8) for y in (-1.6, 1.6)]; v, f = lathe([(.001, 0), (.62, 0), (.66, .1), (.60, 1.3), (.54, 1.3), (.56, .15), (.001, .12)], 30); e = empty(par, (3.2, -.5, 5.5)); obj('mug', v, f, mat('pewt', lambda: Mat('pewt', (.32, .32, .33), rough=.35, metal=.8).m), parent=e)
class M_:   # his friends say, he is no longer Gage
    d = (25.72, 28.0)
    def set(s, r): vermont(r); field(r, rollh, road=(lambda x, y: x - .6, 4.2)); trees(r, rollh, woods(50, (-50, 50), (6, 60), (8, 14), 9, 8), 2)
    def act(s, r, u, t):
        q = abs(math.sin(u * 9)); ph = t * 5.0; m = empty(r, (.7, lerp(9, 17, u / 2.28), 10.3), (-2, 0, 178)); gage(m, 'neutral', look='after', arms=[((-1.6, -.35 - .6 * math.sin(ph), -5.1), (-.6, .7, -.3)), ((1.75, -1.5, -3.2), (1, .2, -.5))], hands=[(REST, aim((.05, -.3, -1), (1, 0, 0))), (FIST, aim((-.2, -1, .1), (-1, 0, .1)))], legs=trot(ph)); iron(empty(m, (1.72, -1.95, -5.55)))
        a = empty(r, (-2.7, -1, 10.3), (2, 0, 46)); man_(a, F('shame', open=.06 + .18 * q, lid_up=.55, brow_in=.18), u, (.9,), [((-1.5, -.6, -5.0), (-1, .3, -.3)), ((1.2, -1.9, -2.4), (1, .1, -.6))], [DH[0], (OPEN, aim((.1, -.5, .8), (-.6, .4, .3)))], rot=(4, 0, 6), gaze=(8, 0), **WORK[1]); b = empty(r, (2.9, -.8, 10.3), (2, 0, lerp(-46, -40, u / 2.28))); k = ss(1.0, 1.9, u); man_(b, F('shame', lid_up=.55, brow_in=.2), u, (.6, 1.7), [((-.9, -1.5, -3.6), (-1, .1, -.6)), ((.9, -1.6, -3.3), (1, .1, -.6))], [(REST, aim((.9, -.3, .1), (0, 1, 0))), (REST, aim((-.9, -.3, .1), (0, 1, 0)))], rot=(3, 0, 9 * math.sin(k * 9) * k), gaze=(-8, 0), **WORK[2]); z = u / 2.28; cam((lerp(-.4, .3, z), lerp(-19, -17.5, z), 10.2), (0, 0, 8.5), 40)
class N_:   # most people end the story there
    d = (28.0, 30.15); op = (1, 0)
    def set(s, r): world((.10, .08, .07), .4); day(r, 2.6, (-8, -9, 12), (1, .78, .52), (.24, .20, .18), .5, .95); [beam(r, (-22, y, -.75), (22, y, -.75), 2.5, .5, wood2(), i, 24) for i, y in enumerate(np.arange(-11, 30, 2.55))]
    def act(s, r, u, t):
        L = s.d[1] - s.d[0]; k = lerp(*s.op, ss(.9, 1.55, u) if L > 1.5 else ss(.05, .55, u)); e = empty(r, (0, 0, 0), (0, 0, -6)); book(e, k, end=s.op[0]); k > .25 and not s.op[0] and portrait(empty(e, (0, 0, .80 * math.sin((1 - k) * math.pi / 2)), (0, -180 * (1 - k), 0)))
        candle(empty(r, (-5.6, 4.6, -.5)), t, 1.7, 420); z = u / L; cam((lerp(.8, .4, z), lerp(-10.5, -9.5, z), 15), (.5, -.1, 0), 36)
def portrait(e):   # a small oval likeness on the right page
    portrait_(e); return
    a = np.linspace(0, 2 * np.pi, 50); v, f = tubes(np.stack([2.55 + 1.15 * np.cos(a), .2 + 1.5 * np.sin(a), 0 * a + .50], 1)[None], np.full((1, 50), .05), 7); obj('ov', v, f, mat('inkl', lambda: Mat('inkl', (.05, .035, .025)).m), parent=e); m = empty(e, (2.55, .32, .45), (-90, 0, 0)); m.scale = (.56, .16, .56); gage(m, 'neutral', look='after', legs=None, arms=[((-1.2, -.2, -3.0), (-1, .3, -.3)), ((1.2, -.2, -3.0), (1, .3, -.3))], hands=[(None, aim((0, 0, -1), (1, 0, 0))), (None, aim((0, 0, -1), (-1, 0, 0)))])
def portrait_(e):
    x0, y0 = 2.6, .25; a = np.linspace(0, 2 * np.pi, 60); v, f = tubes(np.stack([x0 + 1.75 * np.cos(a), y0 + 2.35 * np.sin(a), 0 * a + .52], 1)[None], np.full((1, 60), .10), 8); obj('ov', v, f, mat('brass', brass), parent=e); q = np.linspace(0, 1, 12); A, Q = np.meshgrid(a, q, indexing='ij'); obj('ovb', *grid(x0 + 1.75 * Q * np.cos(A), y0 + 2.35 * Q * np.sin(A), 0 * A + .50), plain('ovb', (.24, .20, .14), .9), parent=e)
    m = empty(e, (x0, y0 + .55, .56), (-90, 0, 0)); m.scale = (1.02, .22, 1.02); gage(m, 'neutral', look='after', legs=None); [bpy.data.objects.remove(o) for o in list(m.children_recursive) if o.name.startswith(('body', 'hand'))]
    X, T_ = np.meshgrid(np.linspace(-1, 1, 50), np.linspace(0, 1, 30), indexing='ij'); W = 1.70 * np.sqrt(np.clip(1 - ((-.95 - 1.39 * T_) / 2.35) ** 2, 0, 1)) * np.clip(.42 + 1.6 * T_, 0, 1); obj('shd', *grid(x0 + X * W, y0 - .95 - 1.39 * T_, .56 + .20 * np.sqrt(np.clip(1 - X ** 2, 0, 1))), plain('coatp', COAT, .9), parent=e)
class O_(N_):   # he didn't
    d = (30.15, 31.16); op = (0, 1)
class P_:   # he moves to Chile
    d = (31.16, 32.36)
    def set(s, r): andes(r, road=(lambda x, y: x - 4 * np.sin(y * .07), 5))
    def act(s, r, u, t): z = u / 1.2; c = empty(r, (4 * math.sin(44 * .07) , lerp(48, 42, z), .6), (0, 0, 14)); coach(c, t * 3); team(c, t * 7); seat(c, t); cam((-3, lerp(-14, -6, z), lerp(13, 11, z)), (0, 60, 11), 36)
def seat(c, t, mood='neutral', u=0, bl=(), **kw):
    j = .05 * math.sin(t * 13); m = empty(c, (-.1, -4.8, 12.75 + j), (4, 0, 0)); gage(m, mood, u, bl, [((-.75, -2.3, -3.6), (-1, .1, -.5)), ((.75, -2.3, -3.6), (1, .1, -.5))], [(FIST, aim((.2, -1, .1), (.9, 0, 0))), (FIST, aim((-.2, -1, .1), (-.9, 0, 0)))], SIT, look='after', **kw); hatc(m); return m
def hatc(m):
    g = [o for o in m.children_recursive if o.name.startswith('head')][0].parent; tophat(g, (.10, .065, .035), .95)
class Q_:   # and drives a coach with six horses
    d = (32.36, 34.5)
    def set(s, r): andes(r, road=(lambda x, y: x + .9 * (y + 8), 9))
    def act(s, r, u, t): z = u / 2.14; c = empty(r, (lerp(9, 5.5, z), lerp(20, 16.5, z), .1), (0, 0, -34)); coach(c, t * 3); team(c, t * 7.5); seat(c, t, F('laugh', open=.12, lid_up=.5, squint=.3, smile=.8), u, (.9,), rot=(4, 0, 0)); reins(c, (0, -7.3, 9.2)); cam((lerp(7.5, 5, z), lerp(-33, -31, z), 9.2), (lerp(-2.2, -3.2, z), 0, 7.4), 24)
class R_:   # a doctor who knew him there saw nothing wrong with his mind
    d = (34.5, 38.07)
    def set(s, r): andes(r); c = empty(r, (-3.2, 3.5, 0), (0, 0, 72)); coach(c, 0); g = empty(r, (7.6, 7.2, 0), (0, 0, 40)); horse(g, 0, 0)
    def act(s, r, u, t):
        k = ss(1.5, 2.0, u); q = abs(math.sin(u * 8.5)) * (1 - ss(1.5, 1.8, u)); m = empty(r, (-2.3, -2.0, 10.2), (0, 0, 24)); g_ = math.sin(u * 5) * .3; gage(m, M(F('neutral', open=.05 + .22 * q, lid_up=.60, smile=.3, brow_out=.05), F('neutral', smile=.9, cheeks=.5, lid_up=.52, brow_out=.05), k), u, (.8, 2.4), [((-1.7, -.4, -5.2), (-.6, .7, -.3)), ((.9, -2.1, -2.7 + g_), (1, .1, -.6))], [DH[0], (OPEN, aim((.1, -.8, .6), (-.3, .3, 1)))], look='after', rot=(0, 0, 10), gaze=(8, 0)); hatc(m)
        b = empty(r, (2.7, -1.8, 10.3), (0, 0, -32)); nd = ss(1.9, 2.1, u) * math.sin((u - 1.9) * 7) * 7 * (1 - ss(2.9, 3.2, u)); man_(b, M(F('neutral', brow_in=.04, lid_up=.55), F('neutral', smile=.8, cheeks=.4, lid_up=.5, brow_out=.08), k), u, (1.2, 3.0), [((-.6, -1.9, -3.4), (-1, .1, -.6)), ((.75, -1.9, -3.1), (1, .1, -.6))], [(REST, aim((.5, -.8, .1), (0, .1, 1))), (dict(curl=(.5, .55, .7, .75), thumb=.8), aim((-.7, -.6, -.1), (0, .3, -1)))], top=1, rot=(nd, 0, 0), gaze=(-8, 0), **CHILE); nb = empty(b, (-.05, -2.45, -3.15), (28, 0, 8)); sheet_(nb, 1.5, 2.0, seed=2); box(nb, (0, 0, -.12), (1.6, 2.1, .14), plain('nbk', (.10, .035, .025), .6), 1, .04)
        z = u / 3.57; cam((lerp(-.5, .6, z), lerp(-20.5, -18.5, z), 9.6), (.2, 0, 8.3), 41)
class S_:   # Phineas Gage lived almost twelve more years
    d = (38.07, 41.22)
    def set(s, r): study48(r); light('AREA', (8, -9, 12), (0, 0, 8), 500, (1, .80, .60), 4).parent = r
    def act(s, r, u, t): z = u / 3.15; m = empty(r, (-.3, 0, 10.2), (0, 0, lerp(-8, 2, z))); hold(m, M(F('neutral', lid_up=.52), F('neutral', smile=.55, cheeks=.3, lid_up=.55, brow_out=.06), ss(1.6, 2.4, u)), u, (1.0, 2.6)); cam((lerp(-.6, .3, z), lerp(-22, -14.5, z), lerp(7.6, 8.9, z)), (.1, 0, lerp(7.0, 8.4, z)), 42)
def hold(m, mood, u, bl, **kw):
    g = gage(m, mood, u, bl, [((.05, -1.75, -4.3), (-1, .1, -.5)), ((1.05, -1.75, -2.7), (1, .1, -.5))], [(FIST, aim((.9, -.45, .1), (.3, 1, 0))), (FIST, aim((-.35, -.9, .35), (-.8, .5, 0)))], look='after', **kw); a_, b_ = np.array((.44, -2.05, -4.25)), np.array((.90, -2.16, -2.55)); d_ = unit(b_ - a_); o_ = (a_ + b_) / 2 + d_ * .2; iron(along(m, o_ - d_, o_ + d_)); return g
class T_:   # and he kept the bar
    d = (41.22, 43.35)
    def set(s, r): S_.set(s, r)
    def act(s, r, u, t): z = ss(0, 1.5, u); m = empty(r, (-.3, 0, 10.2), (0, 0, 2)); hold(m, M(F('neutral', smile=.55, cheeks=.3, lid_up=.55, brow_out=.06), F('wry', smile=.9, lid_up=.55, brow_out=.10), ss(.6, 1.1, u)), u, (.5, 1.7), rot=(0, lerp(0, -5, z), 0)); cam((lerp(.9, .3, z), lerp(-9.5, -12.5, z), lerp(7.3, 9.3, z)), (lerp(.5, .1, z), -1, lerp(7.2, 9.0, z)), 46)
SHOTS = [A, B, C, D, E_, F1, G, H_, I_, J, K_, L_, M_, N_, O_, P_, Q_, R_, S_, T_]
PAINT = 1   # film.py paints every picture over in oil
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
