"""You need the toilet in ancient Rome, around AD 150, shot by shot. Sources: Koloski-Ostrow (Brandeis; The Conversation; Smithsonian 2021), Nature 533:456, Aelian, On Animals 13.6 (the octopus), Wiplinger 2012 (sponge as toilet brush), Ostia's latrine with about 20 seats."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from rome import *
YOU = dict(fat=-.28, who=dict(nose=1.05, age=.15, chin=1.0), hair=(.42, .20, .032, 1100), hcol=(.060, .030, .013), cloth=(.055, .17, .26), clavi=(.60, .50, .34), iris=(.09, .16, .09), seed=1)
BIG = dict(who=dict(nose=1.25, nosew=1.25, jaw=1.2, age=.7, fat=.75, cheek=1.1), hair=(.34, .16, .028, 900), hcol=(.022, .014, .010), brd=(.30, 2800, 5, 1, .012), cloth=(.42, .115, .045), clavi=(.62, .50, .30), fat=.75, seed=5, iris=(.10, .055, .02))
OLD = dict(fat=-.2, who=dict(nose=1.45, nosew=1.0, jaw=.92, age=1.7, chin=1.2, cheek=.8), hair=(.30, .14, .024, 700), hcol=(.42, .40, .36), cloth=(.56, .50, .40), clavi=(.24, .03, .07), toga=1, seed=7, iris=(.15, .19, .19))
DARK = dict(fat=-.12, who=dict(nose=.95, nosew=1.35, jaw=1.05, age=.5), skin=(.165, .072, .038), hair=(.28, .18, .028, 900), hcol=(.012, .009, .008), brd=(.12, 2400, 6, 1, .009), cloth=(.56, .34, .075), clavi=(.30, .03, .03), seed=2, iris=(.055, .028, .012))
RED = dict(fat=-.25, who=dict(nose=.85, nosew=1.0, jaw=.88, chin=.9, age=.1), hair=(.46, .22, .032, 1100), hcol=(.26, .085, .025), skin=(.68, .40, .29), cloth=(.10, .20, .075), clavi=(.60, .50, .32), seed=3, iris=(.12, .20, .22))
SOL = dict(fat=-.1, who=dict(nose=1.15, nosew=1.1, jaw=1.15, age=.9, chin=1.1), hair=(.28, .12, .024, 700), hcol=(.10, .085, .07), cloth=(.27, .035, .035), clavi=(.62, .50, .30), stubble=2600, seed=6, iris=(.11, .13, .10))
SL = [((-.80, -2.35, -7.05), (-.15, -1, .9)), ((.80, -2.35, -7.05), (.15, -1, .9))]; ST = [((-.62, 0, -10.2), (0, -1, 0)), ((.62, 0, -10.2), (0, -1, 0))]
Z0, Y0 = 7.55, 1.72; KN = [((-.62, -2.15, -4.15), (-.35, .5, -1)), ((.62, -2.15, -4.15), (.35, .5, -1))]; KH = [(REST, aim((.35, -.9, -.12), (0, 0, -1))), (REST, aim((-.35, -.9, -.12), (0, 0, -1)))]
FOLD = [((.42, -1.55, -3.9), (-1, .3, -.5)), ((-.42, -1.85, -3.75), (1, .3, -.5))]; FH = [(REST, aim((.9, -.35, -.1), (0, .3, -1))), (REST, aim((-.9, -.35, -.1), (0, .3, -1)))]
def sit(r, x, who, mood='neutral', arms=KN, hands=KH, y=Y0, z=Z0, turn_=0, lean=3, u=0, bl=(), legs=SL, side=None, **hk):
    e = empty(r, side[0] if side else (x, y, 0), (0, 0, side[1] if side else 0)); m = empty(e, (0, 0, z), (lean, 0, turn_)); g = roman(m, blink(mood if isinstance(mood, dict) else F(mood), u, bl), arms, hands, legs, headkw=hk, **who); return m, g
def loc_(m, p): bpy.context.view_layer.update(); return tuple(m.matrix_world.inverted() @ Vector(p))
def hold(g_, p, ax): e = empty(g_, tuple(p)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Vector(tuple(unit(np.array(ax, float)))).to_track_quat('Z', 'X'); return e
def goff(f, p): f = unit(np.array(f, float)); p = np.array(p, float); p = unit(p - f * (p @ f)); return f * .50 + p * .25   # from the wrist to what the fist closes round
def lintel(par, s, w, z, y=-.45):
    v, f = block((w, .7, 1.7), 3, 20, .06, .03); obj('lint', v + (0, y + .2, z), f, mat('trav', travm), parent=par); text(par, s, (0, y - .165, z - .05), 1.25, (.20, .02, .012), ext=.01)
class A:   # you're in ancient Rome, and you need the toilet, right now
    d = (0, 3.45)
    def set(s, r):
        world((.36, .55, .86), .85); light('SUN', (-9, -11, 15), (0, 0, 4), 4.2, (1, .87, .68), .02).parent = r; basalt(r, -9, 9, -7, 60, 2, 2.4)
        for i in range(3):
            for s_ in (-1, 1): facade(empty(r, (s_ * 9.0, 6 + i * 21, 0), (0, 0, -s_ * 90)), 20.5, 19 + (i * 2 + (s_ > 0)) % 3 * 1.6, ((-5.4, 2.1, 9.0), (1.0, 2.1, 9.0), (7.0, 1.6, 8.0)), ((-5.4, 14.6, .85, 1.5), (1.0, 14.6, .85, 1.5), (7.0, 14.6, .85, 1.5)), (CREAM, (.56, .33, .15), (.60, .42, .22))[(i + (s_ > 0)) % 3], (5.0, (POMP, (.10, .15, .13))[(i + (s_ > 0)) % 2]), i * 2 + (s_ > 0), .15, ((.06, .16, .17), (.20, .09, .04))[i % 2])
        temple(empty(r, (0, 74, 0)), 24, 17, 6); slabs(r, -30, 30, 60, 73, 4, (4.5, 3.2), 0, (.24, .21, .17)); v = np.array([(-300, 250, -20), (300, 250, -20), (300, 250, 260), (-300, 250, 260)], float); m = Mat('sky', (0, 0, 0)); x = m.n.new('ShaderNodeSeparateXYZ'); m.l.new(m.tc.outputs['Object'], x.inputs[0]); g = m.n.new('ShaderNodeMapRange'); m.l.new(x.outputs[2], g.inputs[0]); g.inputs[1].default_value = 0; g.inputs[2].default_value = 150; m.l.new(m.ramp(g.outputs[0], [(0, (.62, .74, .80)), (.35, (.24, .47, .78)), (1, (.07, .22, .60))]), m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = .85; o = obj('sky', v, np.array([[0, 1, 2, 3]]), m.m, parent=r); o.visible_diffuse = o.visible_glossy = o.visible_shadow = False
        light('AREA', (6, -12, 9), (0, 0, 8), 420, (.62, .78, 1), 4).parent = r
        for x, y, w_, a in ((-5.2, 25, OLD, 30), (5.0, 33, DARK, -20), (4.4, 21, RED, 160)): e = empty(r, (x, y, 10.5), (0, 0, a)); roman(e, 'neutral', [((-1.5, -.8, -4.4), (-1, .4, -.5)), ((1.5, -.8, -4.4), (1, .4, -.5))], [(REST, aim((0, -.3, -1), (1, 0, 0))), (REST, aim((0, -.3, -1), (-1, 0, 0)))], [((-.55, -.7, -10.2), (0, -1, 0)), ((.55, .6, -10.0), (0, -1, 0))], **dict(w_, toga=0))
    def act(s, r, u, t):
        k = ss(1.35, 1.75, u); k2 = ss(2.45, 2.7, u); hop = abs(math.sin(u * 8.5)) * .16 * (.4 + .6 * k); sw = math.sin(u * 8.5); m = empty(r, (.10 * sw, 0, 10.05 + hop), (9 + 4 * k, 2.5 * sw, 5 * sw)); mo = M(F('effort', open=.0, squint=.35, lid_up=.55, brow_in=.10), F('dread', open=.42, lid_up=1, brow_in=.14), max(.75 * k * (1 - k2), k2)); LG = [((-.34, .55 + .1 * sw, -9.75 - hop), (.75, -1, 0)), ((.34, .35, -9.95 - hop), (-.75, -1, 0))]
        roman(m, blink(mo, u, (.75, 2.2)), [((.30, -1.45, -4.75), (-1, .1, -.3)), ((-.22, -1.62, -4.35), (1, .1, -.3))], [(dict(curl=(.28, .3, .34, .4), thumb=.4), aim((.75, -.1, -.65), (0, 1, 0))), (dict(curl=(.28, .3, .34, .4), thumb=.4), aim((-.78, -.1, -.60), (0, 1, 0)))], LG, headkw=dict(rot=(-6, 5 * sw, -4 * sw), gaze=(lerp(14 * math.sin(u * 3.2), 0, k2), 0)), **YOU)
        z = ss(2.3, 2.8, u); cam((lerp(-1.0, -.35, u / 3.4), lerp(lerp(-20.5, -17.8, u / 2.5 if u < 2.5 else 1), -9.6, z), lerp(7.2, 9.3, z)), (0, 0, lerp(7.9, 9.0, z)), 40, 3.2, (0, -1, 9))
class B:   # there's one around the corner
    d = (3.45, 6.05)
    def set(s, r):
        world((.36, .55, .86), .80); light('SUN', (9, -14, 15), (0, 0, 5), 3.8, (1, .87, .68), .02).parent = r; light('AREA', (-5, -13, 8), (-1, 0, 8), 320, (.70, .82, 1), 3).parent = r; basalt(r, -12, 12, -10, 6, 4, 2.4); facade(empty(r, (3.6, 5, 0)), 22, 22, ((0, 2.3, 10.2),), ((-6.2, 9.6, .8, 1.2), (6.2, 9.6, .8, 1.2)), CREAM, (5.4, POMP), 3, .11, roof=0, inside=1); painted(empty(r, (3.6, 13, 0)), 16, 16, seed=4); slabs(r, -4, 11, 5, 13.4, 2); light('AREA', (5.2, 9.5, 10), (3.0, 13, 5), 420, (1, .72, .40), 1.2).parent = r; q = empty(r, (3.6, 5, 0)); lintel(q, 'FORICA', 6.0, 12.1); oillamp(empty(r, (.6, 4.3, 7.9)), 0, 1, 40) if 0 else None
        g = empty(r, (-6.45, -2.4, 0)); f_ = facade(g, 7.0, 22, (), (), (.56, .33, .15), (5.0, (.10, .15, .13)), 8, .11, roof=0, depth=3.0)
    def act(s, r, u, t):
        k = ss(.30, .95, u); w = 1 + .02 * math.sin(t * 5); m = empty(r, (lerp(-5.2, -1.35, k), .35, 10.35 + .05 * abs(math.sin(u * 8))), (4, 12 * k, 16)); mo = M(F('dread', open=.15), F('laugh', open=.40, squint=.35, lid_up=.72, brow_out=.10, brow_in=.10), ss(1.0, 1.4, u)); px = (-2.78, -2.62, 8.3)
        roman(m, blink(mo, u, (.95,)), [(loc_(m, px), (-1, .3, -.8)), ((.55, -1.35, -4.3), (1, .3, -.4))], [(dict(curl=(.30, .30, .32, .36), thumb=.25, spread=.14), aim((-.55, -.10, .80), (.25, 1, .1))), (dict(curl=(.28, .3, .34, .4), thumb=.4), aim((-.8, -.1, -.55), (0, 1, 0)))], ST, headkw=dict(rot=(0, 6 * k, 12), gaze=(lerp(10, 24, ss(.9, 1.2, u)), 2)), **YOU)
        cam((lerp(-1.0, -.3, u / 2.6), lerp(-19.5, -18.2, u / 2.6), 9.0), (lerp(-.3, .35, u / 2.6), 0, 9.3), 41, 4, (-1.3, 0, 9.8))
CROWD = [BIG, OLD, DARK, RED, SOL]; MOODS = ['neutral', 'tired', 'wry', 'effort', 'neutral', 'tired']
def forica(r, s):
    """The whole room: 3 seats at the end, 8 on the left, 9 on the right; one is free"""
    W = 11.6; world((.17, .21, .30), .42); painted(empty(r, (0, 4.22, 0)), 23, 27, seed=1); [obj('fill', *(lambda a: (a[0] + (s_ * 7.45, 2.1, 1.47), a[1]))(block((5.0, 4.3, 2.94), 4, 14, .08, .01)), mat('marble', marble), np.tile(MARB, (14 * 14 * 6, 1)), parent=r) for s_ in (-1, 1)]; bench(r, (-SP, 0, SP)); s.P = []; s.G = []
    v, f, c = geo('seat', seat_geo)
    for s_ in (-1, 1):
        e = empty(r, (s_ * W / 2, 0, 0), (0, 0, -s_ * 90)); n = 8 if s_ < 0 else 9; painted(empty(r, (s_ * (W / 2 + 4.22), -12.5, 0), (0, 0, -s_ * 90)), 34, 27, seed=3 + s_, n=(640, 500)); bench(e, [s_ * (1.6 + i * SP) for i in range(-1, n)])
        water(empty(r, (s_ * (W / 2 - 2.47), -14, -.16), (0, 0, 90)), 29, 1.1, 1, .022, 2.4, nx=300, ny=24); slabs(r, *sorted((s_ * (W / 2 - 1.95), s_ * (W / 2 + .05))), -30, .5, 9 + s_, (2.0, 3.0)); obj('chan', np.array([(-15, -.6, -.42), (15, -.6, -.42), (15, .6, -.42), (-15, .6, -.42)], float), np.array([[0, 1, 2, 3]]), mat('dark', darkm), parent=empty(r, (s_ * (W / 2 - 2.47), -14, 0), (0, 0, 90)))
        for z_ in (-21, -13, -5): windowr(empty(r, (s_ * (W / 2 + 4.15), z_, 0), (0, 0, -s_ * 90)), 0, 14.2)
        for i in range(n): w_ = CROWD[(i * 2 + (s_ > 0)) % 5]; m, g = sit(r, 0, w_, MOODS[(i + (s_ > 0) * 2) % 6], *((KN, KH) if i % 2 else (FOLD, FH)), side=((s_ * (W / 2 + Y0), -1.6 - i * SP, 0), -s_ * 90), dirt=.05); s.G.append((g, s_, -1.6 - i * SP, i))
    slabs(r, -W / 2 + 3.0, W / 2 - 3.0, -30, .5, 5, (2.8, 2.7)); slabs(r, -W / 2 + 3.0, W / 2 - 3.0, .0, .6, 6, (3, 1))
    for x, w_ in ((-SP, DARK), (SP, OLD)): m, g = sit(r, x, w_, 'neutral', FOLD, FH); s.G.append((g, 0, x, 1))
    for x in (-5.0, 5.0): windowr(empty(r, (0, 4.15, 0)), x * .7, 14.2)
    light('AREA', (-5, -20, 19), (1, -4, 4), 2600, (1, .86, .66), 3).parent = r; light('AREA', (4, -4, 19), (0, -6, 4), 1500, (1, .84, .64), 3).parent = r; light('AREA', (0, -26, 12), (0, -8, 5), 700, (.60, .75, 1), 5).parent = r
class C:   # bad news: everyone's already in it
    d = (6.05, 8.52)
    def set(s, r): forica(r, s)
    def act(s, r, u, t):
        cy = lerp(-37, -33, ss(0, 2.4, u))
        for g, s_, y, i in s.G:
            k = ss(.88 + .05 * (i % 4), 1.14 + .05 * (i % 4), u); a = 0
            if s_: a = -s_ * lerp(0, -min(72, math.degrees(math.atan2(-1.6 - y + 27 + y * 2 * 0, 8))) * 0 + 58, 1)
            to = (58 * (1 if s_ < 0 else -1)) if s_ else 0; to = -to if 0 else to; face_to(g, (3 - 3 * k, 0, -to * k if s_ > 0 else -to * k), ((-to / 58 * 16 * k) if s_ else 0, 0))
        cam((0, cy, 12.6), (0, -6, 5.8), 30, 7, (0, -10, 7))
class D:   # one long marble bench, twenty seats
    d = (8.52, 11.58)
    def set(s, r): forica(r, s); [face_to(g, (4, 0, ((i * 37) % 30 - 15)), (0, -4)) for g, s_, y, i in s.G]
    def act(s, r, u, t): k = ss(.5, 2.2, u); cam((lerp(.5, 0, k), lerp(-4.6, -36, k), lerp(6.4, 19.0, k)), (0, lerp(1.6, -8, k), lerp(2.5, 3.6, k)), lerp(36, 29, k), 6, V3((0, 1, 2.9), (0, -10, 6), k))
def row(r, s, off=0, **kw): hall(r, [off + i * SP for i in range(-4, 5)], 30, **kw); halllight(r)
class E:   # no doors, no walls
    d = (11.58, 13.48)
    def set(s, r): row(r, s, 1.65)
    def act(s, r, u, t):
        hallwater(r, t, 30); j = .5 + .5 * math.sin(t * 11); k = ss(.85, 1.2, u)
        sit(r, -1.65, BIG, F('laugh', open=.25 + .25 * j), [((-1.05, -2.1, -4.1), (-1, .3, -.5)), ((1.5 + .15 * math.sin(t * 6), -1.75, -2.65 + .2 * math.sin(t * 7)), (.3, -.1, -1))], [KH[0], (OPEN, aim((.2, -.45, .85), (-.7, .2, .5)))], turn_=16, u=u, rot=(0, 5, 22), gaze=(14, 0), dirt=.05)
        sit(r, 1.65, RED, M(F('neutral', smile=-.2, lid_up=.6), F('disgust', open=0), k), FOLD, FH, turn_=-3, lean=3, u=u, bl=(.5,), rot=(0, 7 * k, lerp(-18, 14, k)), gaze=(lerp(-14, -20, k), 0), dirt=.05)
        sit(r, 1.65 + 3.4, SOL, 'tired', dirt=.05); sit(r, -1.65 - 3.6, DARK, 'neutral', FOLD, FH, dirt=.05); cam((0, lerp(-17.6, -16.4, u / 1.9), 8.3), (0, 0, 6.9), 42, 3, (0, 0, 8))
def trio(r, u, t, you='neutral', big='neutral', old='neutral', yz=0, ya=None, yh=None, brot=(0, 0, 0), bg=(0, 0), orot=(0, 0, 0), og=(0, 0), yrot=(0, 0, 0), yg=(0, 0), ba=FOLD, bh=FH, oa=KN, oh=KH, bl=(.6,), gap=3.05, yy=0, yk={}, who=YOU):
    b = sit(r, -gap - .12, BIG, big, ba, bh, u=u, bl=(.35,), rot=brot, gaze=bg, dirt=.05); o = sit(r, gap, OLD, old, oa, oh, u=u, bl=(1.1,), rot=orot, gaze=og, dirt=.05); y = sit(r, 0, who, you, ya or KN, yh or KH, y=Y0 + yy, z=Z0 + yz, u=u, bl=bl, rot=yrot, gaze=yg, dirt=.05, **yk); return b, y, o
class F_:   # you sit down between two strangers
    d = (13.48, 15.86)
    def set(s, r): row(r, s)
    def act(s, r, u, t):
        hallwater(r, t, 30); k = ss(.05, .85, u); sq = math.exp(-max(0, u - .85) * 7) * math.sin(max(0, u - .85) * 22) * .12 * (u > .85); lz = 2.35 * (1 - k); yy = -1.9 * (1 - k); LG = [((-.62 - .1 * k, -2.35 - yy * 1.0 - .4 * (1 - k), -7.05 - lz), (-.1, -1, .9 * k)), ((.62 + .1 * k, -2.35 - yy - .4 * (1 - k), -7.05 - lz), (.1, -1, .9 * k))]; a = [((-.55, -1.85, -3.95), (-.6, .2, -.9)), ((.55, -1.85, -3.95), (.6, .2, -.9))]; g = ss(1.05, 1.35, u); g2 = ss(1.7, 1.95, u)
        trio(r, u, t, M(F('shame', lid_up=.6), F('dread', open=.0, lid_up=.85, smile=-.5), ss(.8, 1.1, u)), F('neutral', brow_in=-.05, lid_up=.5, smile=-.3), M(F('neutral'), F('wry', smile=.8), g), lz + sq, a, [(REST, aim((.6, -.75, -.1), (0, 0, -1))), (REST, aim((-.6, -.75, -.1), (0, 0, -1)))], (2, 0, lerp(6, 26, g)), (lerp(4, 16, g), 2), (3, 0, lerp(-6, -28, g)), (lerp(-4, -16, g), 2), (5, 0, 0), (lerp(0, -22, g) + 44 * g2, 0), yy=yy, bl=(.9, 1.65), yk=dict(legs=LG)); cam((0, lerp(-18.6, -17.0, u / 2.4), 8.5), (0, 0, 7.0), 42, 3, (0, 0, 8.4))
class G:   # your tunic is your only privacy
    d = (15.86, 18.35)
    def set(s, r): row(r, s)
    def act(s, r, u, t):
        hallwater(r, t, 30); k = ss(.35, 1.05, u); tug = .05 * math.sin(u * 16) * ss(1.0, 1.1, u) * (1 - ss(1.5, 1.7, u)); q = 2.0 + .75 * k + tug; a = [((-.72, -q, -4.35 + .1 * k), (-.3, .6, -1)), ((.72, -q, -4.35 + .1 * k), (.3, .6, -1))]; p = ss(1.2, 1.45, u) * (1 - ss(2.0, 2.2, u)); gl = ss(1.65, 1.85, u); who = dict(YOU, thigh=lerp(.62, .99, k) + tug * .3)
        trio(r, u, t, M(F('shame', lid_up=.45), F('disgust', open=0, squint=.4, lid_up=.4, sneer=.5), gl), M(F('neutral', smile=-.2), F('wry', brow_out=.10, brow_in=.08), p), F('tired'), 0, a, [(FIST, aim((.12, -.85, -.5), (0, .4, -1))), (FIST, aim((-.12, -.85, -.5), (0, .4, -1)))], (10 * p, 0, 30 * p), (14 * p, -16 * p), (6, 0, 4), (0, -4), (12 * (1 - gl), 0, -30 * gl), (-14 * gl, -8 * (1 - gl)), who=who, bl=(.3, 1.6)); cam((0, lerp(-15.0, -13.4, u / 2.5), 8.3), (-.35, 0, 6.3), 43, 2.8, (0, -.8, 7.5))
class H:   # there's no paper
    d = (18.35, 19.80)
    def set(s, r): row(r, s)
    def act(s, r, u, t):
        hallwater(r, t, 30); a = math.sin(ss(.0, 1.3, u) * 6.28); dr = ss(.6, .9, u); m, g = sit(r, 0, YOU, M(F('neutral', lid_up=.75, brow_in=.06), F('dread', open=.45, brow_in=.15), dr), [((-1.42, -2.35, -2.95 + .1 * a), (-.25, .2, -1)), ((1.42, -2.35, -2.95 - .1 * a), (.25, .2, -1))], [(OPEN, aim((-.45, -.55, .55), (.2, -.5, 1))), (OPEN, aim((.45, -.55, .55), (-.2, -.5, 1)))], u=u, bl=(.35,), rot=(2, 0, -34 * a), gaze=(-16 * a, -3), dirt=.05); sit(r, -3.25, BIG, 'tired', FOLD, FH, dirt=.05); sit(r, 3.1, OLD, 'tired', dirt=.05); cam((0, lerp(-11.4, -9.8, u / 1.45), 8.1), (0, 0, 7.35), 44, 2.2, (0, .3, 7.4))
class I:   # just a sponge, on a stick
    d = (19.80, 21.75)
    def set(s, r): slabs(r, -9, 9, -7, -.75, 3, (3.4, 2.2)); slabs(r, -9, 9, .75, 9, 8, (3.4, 2.4)); obj('ch', np.array([(-9, -.75, -1.1), (9, -.75, -1.1), (9, .75, -1.1), (-9, .75, -1.1)], float), np.array([[0, 1, 2, 3]]), mat('dark', darkm), parent=r); [beam(r, (-9, s_ * .80, -.5), (9, s_ * .80, -.5), .16, 1.0, mat('trav', travm), 3, 30) for s_ in (-1, 1)]; world((.17, .21, .30), .45); light('AREA', (-4, 3.5, 6.5), (0, 0, 1.6), 520, (1, .82, .58), 1.2).parent = r; light('AREA', (4, -4, 4), (0, 0, 1.6), 170, (.6, .76, 1), 1.6).parent = r; painted(empty(r, (0, 9.4, -3.6)), 24, 16, seed=1)
    def act(s, r, u, t):
        k = ss(.0, .75, u); z = lerp(-1.0, 1.75, k); water(empty(r, (0, 0, -.28)), 18, 1.5, t, .022, 2.6, [(0, 0, .10 * math.exp(-u * 1.5), u * 14)], 460, 44); sw = 5 * math.sin(u * 2.2) * k; g = hold(r, (0, 0, z), (math.sin(math.radians(sw - 28)), .10, .93)); g.scale = (1.05,) * 3; q = empty(g, (0, 0, 0)); sponge(q, 4.4); R = empty(g, (0, 0, 0))
        R = g; g.rotation_quaternion = Vector((math.sin(math.radians(sw - 24)), .1, -.90)).to_track_quat('Z', 'X'); h = np.array((0, 0, -2.75)); e = empty(g, (0, .0, -2.95)); v, f, c = P.hand(curl=(.66, .68, .70, .74), thumb=.92, spread=.02, side=1, h=.014, dirt=.05); w_ = empty(e, (.16, .30, -.0)); fw = np.array(g.rotation_quaternion.inverted() @ Vector((-1, .35, -.2))); fw[2] = 0; fw = unit(fw); pm = np.cross(fw, (0, 0, 1)); w_.location = tuple(-goff(fw, pm)); w_.rotation_euler = aim(tuple(fw), tuple(pm)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=w_); wr = -goff(fw, pm); forearm(e, tuple(wr - fw * .1), tuple(wr - fw * 3.6 + np.array((0, 0, -.5))))
        drops(r, (0, 0, z - .75), u, 14, spread=.5, fall=max(.1, z + .4)); cam((.3, lerp(-9.6, -8.2, u / 1.95), 3.6), (0, 0, 1.75), 45, 2.4, (0, -.5, 1.8))
def forearm(par, a, b, skin=P.SKIN):
    a, b = np.array(a, float), np.array(b, float); z = a + (b - a) * 2.1; f = P.Field(np.minimum(a, z) - .6, np.maximum(a, z) + .6, .05); f.add(f.path([a, a + (b - a) * .4, b, z], [.165, .24, .33, .36]), .1, skin); v, q, c = f.mesh(); return obj('fore', v, q, mat('skin', skin_mat), c, parent=par)
class J:   # and you're probably sharing it, with everyone here
    d = (21.75, 24.33)
    def set(s, r): row(r, s)
    def act(s, r, u, t):
        hallwater(r, t, 30); k = ss(.15, .95, u); tk = ss(1.0, 1.32, u); bk = ss(1.45, 1.95, u); let = ss(1.45, 1.75, u); ax = unit(np.array((.10, -.12, 1))); ob, oy = goff((.35, -.92, .1), (.92, .35, 0)), goff((-.25, -.95, .1), (-.95, .25, 0)); S = np.array(V3(V3((-2.75, -1.5, 5.4), (-1.55, -1.75, 6.55), k), (-1.15, -2.05, 6.5), bk)); hb = np.array(V3(S - ob, (-3.3, -1.0, 5.0), let)); hy = np.array(V3((-.8, -.9, 4.2), S - ax * .80 - oy, tk))
        mb = lambda x: empty(r, (x, Y0, Z0), (3, 0, 0)); M1, M2 = mb(-3.17), mb(0); lb = loc_(M1, tuple(hb)); ly = loc_(M2, tuple(hy))
        trio(r, u, t, M(M(F('neutral', lid_up=.7), F('dread', open=.25), k), F('disgust', open=0), ss(1.2, 1.6, u)), M(F('neutral'), F('laugh', open=.25), ss(.3, .6, u)), M(F('neutral'), F('wry', smile=.9), ss(1.3, 1.7, u)), 0, [(ly, (-1, .3, -.8)), ((.60, -2.0, -4.0), (.15, .5, -1))], [(grip(REST, GRIP, ss(1.15, 1.35, u)), aim((-.25, -.95, .1), (-.95, .25, 0))), KH[1]], (0, 0, 26 * k), (14, 2), (0, 0, -24 * ss(1.2, 1.6, u)), (-14, 2), (-4 * bk, 8 * bk, -26 * k), (-14, 3), [((-.9, -1.7, -3.9), (-1, .3, -.5)), (lb, (1, .3, -.8))], [FH[0], (grip(GRIP, REST, let), aim((.35, -.92, .1), (.92, .35, 0)))], bl=(.7, 1.5))
        g = hold(r, S + ax * 1.75, ax); g.scale = (.84,) * 3; sponge(g, 3.9); drops(r, np.array(g.location) - (0, 0, .75), u, 8, fall=4, spread=.28); cam((-.55, lerp(-15.4, -14.0, u / 2.6), 8.2), (-.75, 0, 7.2), 42, 2.8, (-1, -1.0, 7.8))
class K:   # some experts say it was only the toilet brush
    d = (24.33, 27.38)
    def set(s, r): hall(r, [i * SP for i in range(-3, 4)], 24); halllight(r, .85); light('AREA', (3.5, -5, 8), (0, 1.5, 3), 260, (1, .84, .62), 1).parent = r
    def act(s, r, u, t):
        hallwater(r, t, 24); a = u * 7.5; x, y = .52 * math.cos(a), 1.95 + .45 * math.sin(a); g = hold(r, (x, y, 3.02), (-.42 - .05 * math.cos(a), .42, -.80)); g.scale = (.82,) * 3; sponge(g, 5.0); e = empty(g, (0, 0, -3.3)); v, f, c = P.hand(curl=(.66, .68, .70, .74), thumb=.92, spread=.02, side=1, h=.014, dirt=.05, skin=SOL.get('skin', P.SKIN)); w_ = empty(e, tuple(-goff((-.12, -1, 0), (-1, .1, 0)))); w_.rotation_euler = aim((-.12, -1, 0), (-1, .1, 0)).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=w_); forearm(e, (.2, 1.1, 0), (.9, 4.4, -1.6)); drops(r, (x, y - .3, 2.6), u, 5, fall=1.2, spread=.3) if 0 else None
        cam((lerp(-3.4, -2.6, u / 3), lerp(-7.4, -6.6, u / 3), 9.6), (.35, 1.4, 3.6), 46, 2.6, (0, 1.2, 3.2))
class L_:   # let's hope they're right
    d = (27.38, 28.85)
    def set(s, r): row(r, s)
    def act(s, r, u, t):
        hallwater(r, t, 30); k = ss(.2, .7, u); w = 1 - .6 * ss(.7, 1.0, u); hy = np.array((-1.15, -1.5, 6.05)); M2 = empty(r, (0, Y0, Z0), (3, 0, 0)); ly = loc_(M2, tuple(hy)); sit(r, 0, YOU, M(F('disgust', open=0), F('shame', brow_in=.15, lid_up=.55, smile=-.6), k), [(ly, (-1, .3, -.8)), ((.60, -2.0, -4.0), (.15, .5, -1))], [(GRIP, aim((-.10, -1, .1), (-1, .1, 0))), KH[1]], u=u, bl=(.85,), rot=(-3, 9, lerp(-24, 3, k)), gaze=(lerp(-16, 0, k), 0), dirt=.05); ax = unit(np.array((-.12, -.05, 1))); g = hold(r, hy + goff((-.10, -1, .1), (-1, .1, 0)) + ax * 2.0, ax); g.scale = (.84,) * 3; sponge(g, 3.9); drops(r, np.array(g.location) - (0, 0, .75), u, 9, fall=5, spread=.28); sit(r, 3.1, OLD, F('wry'), rot=(0, 0, -26), gaze=(-14, 0), dirt=.05); sit(r, -3.25, BIG, 'tired', FOLD, FH, dirt=.05); cam((-.35, lerp(-10.8, -9.8, u / 1.5), 8.2), (-.42, 0, 7.45), 44, 2.4, (0, .3, 7.4))
def sewer(r, t, k=1):
    """Under the bench: brick walls, a stream, light falling through the seat holes"""
    W = 5.6; world((.05, .075, .085), .35)
    for s_ in (-1, 1): wall(empty(r, (s_ * W / 2, 12, -1.2), (0, 0, -s_ * 90)), 42, 7.6, 3 + s_, 17, (.25, .105, .055), .5, -.2, (1.9, 3.4), (.10, .085, .065))
    v, f, c = geo('seat', seat_geo)
    for i in range(-2, 9): o = obj('seat', v, f, mat('marble', marble), c, parent=empty(r, (-1.95, 1.65 + i * SP, 3.2), (0, 0, 90))) if 0 else None
def beamm(): m = Mat('beam', (0, 0, 0), rough=1); m.b.inputs['Specular IOR Level'].default_value = 0; m.b.inputs['Emission Color'].default_value = (1, .86, .60, 1); m.b.inputs['Emission Strength'].default_value = .55; lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; r = m.ramp(lw.outputs['Facing'], [(.10, (.13,) * 3), (.85, (0,) * 3)]); a = m.n.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; x = m.n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; m.l.new(r, x.inputs[0]); m.l.new(a.outputs[0], x.inputs[1]); m.l.new(x.outputs[0], m.b.inputs['Alpha']); return m.m
def brickm(): m = Mat('brick', rough=.85, attr=True); m.mul(m.ramp(m.noise(1.1, 5, .7), [(.3, (.42, .38, .34)), (.65, (1.2, 1.15, 1.1))])); m.b.inputs['Specular IOR Level'].default_value = .22; m.rough(m.ramp(m.noise(.8, 4), [(.36, (.55,) * 3), (.62, (.95,) * 3)])); m.bump(m.noise(3, 5, .7), .6, .06); m.bump(m.noise(26, 5, .75), .5, .02); return m.m
class M_:   # then something moves below you
    d = (28.85, 31.00)
    TOPZ = 5.2
    def set(s, r):
        mat('stone', brickm); W = 5.4; bpy.context.scene.cycles.transparent_max_bounces = 48; world((.05, .08, .09), .40)
        for s_ in (-1, 1): wall(empty(r, (s_ * W / 2, 13, -1.0), (0, 0, -s_ * 90)), 40, 7.0, 3 + s_, 15, (.27, .115, .060), .5, -.3, (1.9, 3.4), (.11, .09, .07)); beam(r, (s_ * (W / 2 - .55), -7, -.25), (s_ * (W / 2 - .55), 33, -.25), 1.15, .9, mat('trav', travm), 4, 40)
        f = P.Field([-W / 2 - .3, -SP / 2, -.05], [W / 2 + .3, SP / 2, .75], .06); f.add(box(f, (0, 0, .35), (9, 9, .32), .05), .02, (.40, .36, .29)); hl = np.minimum(np.hypot(f.x, f.y) - .72, np.maximum(np.abs(f.y) - .24, f.x)); f.cut(np.broadcast_to(hl, f.d.shape).astype(np.float32), .06, (.30, .22, .13)); v, q, c = f.mesh()
        for i in range(-2, 10): o = obj('ceil', v, q, mat('marble', marble), c, parent=r); o.location = (0, i * SP, s.TOPZ)
        n = 26
        for i in range(0, 9):
            v, q = lathe([(.70 + .10 * z, s.TOPZ + .2 - z * 5.2) for z in np.linspace(0, 1, 10)], 30); a = np.clip(1 - (s.TOPZ - v[:, 2]) / 5.4, .12, 1); o = obj('beam', v + (0, i * SP, 0), q, mat('beam', beamm), np.repeat(a[:, None] * max(.2, 1 - .16 * i), 3, 1), parent=r); o.visible_shadow = False; l = light('SPOT', (0, i * SP, s.TOPZ + 3.2), (0, i * SP, 0), 900, (1, .86, .62), .25, 26, .3); l.parent = r
        light('AREA', (0, -8.5, 3.4), (0, 4, 1.5), 210, (.55, .74, .78), 2).parent = r; l = light('AREA', (0, 28, 3), (0, 0, 1.5), 620, (.40, .70, .72), 3); l.parent = r; l.visible_camera = False; wall(empty(r, (0, 29.5, -1.0)), 8, 7.0, 9, 15, (.27, .115, .060), .5, -.3, (1.9, 3.4), (.11, .09, .07))
    def act(s, r, u, t):
        k = ss(.95, 2.0, u); y = lerp(9.5, -1.0, k) if s.__class__ is M_ else -99; x0 = .55 * math.sin(k * 7); water(empty(r, (0, 12, -.42)), 40, 3.4, t, .03, 1.7, m=None, nx=300, ny=60, flow=.6).parent.rotation_euler = (0, 0, math.radians(90))
        if y > -50 and u > .9: s.swim(r, x0, y, t, u)
        cam((lerp(.25, -.1, u / 2.1), lerp(-9.0, -7.6, u / 2.1), 2.6), (0, 6, 1.9), 34, 3.2, (0, 2, 1.5))
    def swim(s, r, x, y, t, u):   # a back just above the water, and its wake
        for q in (1,): e = empty(r, (x, y, -.38), (0, 0, 9 * math.cos(u * 7))); e.scale = (1.5,) * 3; rat(empty(e, (0, 0, -.30)), 0, 1, 0)
        n = 44
        for s_ in (-1, 1): q = np.linspace(0, 1, n); pts = np.stack([x + s_ * (.25 + 1.0 * q) + .04 * np.sin(q * 20 + t * 6), y - 1.4 + 5.5 * q, -.385 + 0 * q], 1); v, f = tubes(pts[None], (.05 * (1 - q) ** .6 + .004)[None], 8); obj('wake', v * (1, 1, 1), f, mat('rwater', waterm2), parent=r)
class N(M_):   # rats live down there
    d = (31.00, 32.62)
    def act(s, r, u, t):
        water(empty(r, (0, 12, -.42)), 40, 3.4, t, .03, 1.7, nx=300, ny=60, flow=.6).parent.rotation_euler = (0, 0, math.radians(90))
        for i, (x, y0, v, sc) in enumerate(((-2.05, 10, 4.6, 1.15), (2.1, 9, 5.0, 1.2), (-2.2, 13, 4.9, 1.05), (2.0, 13.5, 5.2, 1.1), (-2.0, 17, 5.4, 1.2), (-2.2, 6.4, 4.2, 1.0))):
            y = y0 - v * u - 3
            if y > -7.5: e = empty(r, (x + .10 * math.sin(y * 1.3 + i), y, .22), (0, 0, 6 * math.sin(y * 1.3))); e.scale = (1.25 * sc,) * 3; rat(e, u + i * .13, i)
        w = 5 * math.sin(u * 5); e = empty(r, (-2.0, -2.6, .22), (0, 0, 34 + w)); e.scale = (1.75,) * 3; rat(e, 0, 3, 0); light('AREA', (1.6, -7.5, 4.2), (-1.8, -1, .8), 260, (1, .80, .55), 1.0).parent = r; cam((lerp(1.0, .85, u / 1.6), lerp(-8.8, -8.2, u / 1.6), 2.6), (-1.35, 3, 1.1), 32, 3.2, (-1.9, -2.8, 1.0))
AEL = dict(who=dict(nose=1.2, nosew=1.0, jaw=.95, age=1.5, chin=1.1), hair=(.44, .18, .030, 900), hcol=(.36, .34, .30), brd=(.42, 3000, 5, 1, .012), cloth=(.56, .50, .40), clavi=(.24, .03, .07), toga=1, seed=8, iris=(.10, .14, .16))
class O:   # one Roman writer even told of
    d = (32.62, 34.60)
    def set(s, r):
        painted(empty(r, (0, 4.2, 0)), 24, 18, seed=6); world((.14, .16, .24), .32); table(empty(r, (0, -2.7, 0)), 7.4, 2.9, 4.0); slabs(r, -12, 12, -12, 4.2, 3); beam(r, (-3.4, -3.75, 3.35), (3.4, -3.75, 3.35), .9, .2, mat('tab', lambda: 0), 5, 14); light('AREA', (-6, -7, 12), (0, 0, 7), 520, (1, .82, .58), 1.8).parent = r; light('AREA', (6, -5, 9), (0, 0, 7), 240, (.55, .70, 1), 2.5).parent = r; T = mat('body2', lambda: terram())
        for i, (x, z) in enumerate(((2.75, .28), (2.75, .82), (3.2, .55))): scrollroll(empty(r, (x - .1 * i, -2.5 + .08 * i, 4.15 + z * .72), (0, 0, 8 * i - 6)), 1.9)
        v, f = lathe([(.001, 0), (.30, 0), (.36, .1), (.36, .55), (.26, .62), (.22, .56), (.001, .5)], 30); obj('ink', v + (-1.55, -3.2, 4.15), f, T, np.tile((.10, .09, .085), (len(v), 1)), parent=r)
    def act(s, r, u, t):
        v, f = lathe([(.001, 0), (.42, 0), (.46, .08), (.20, .18), (.15, .5), (.34, .72), (.46, .78), (.46, .84), (.001, .84)], 36); obj('stand', v + (-2.25, -1.75, 4.15), f, mat('brass', brass), parent=r); oillamp(empty(r, (-2.25, -1.75, 4.99), (0, 0, 35)), t, .95, 200); k = ss(.75, 1.05, u); w = u * 9; hw = (.35 + .26 * u + .05 * math.sin(w), -3.15, 4.62 + .04 * math.sin(w * 1.7) + .7 * k); m = empty(r, (0, .55, 7.65), (9, 0, 0)); page(r, (.25, -3.0, 4.18), u)
        roman(m, blink(M(F('neutral', lid_up=.30, smile=.1), F('wry', brow_in=.10, brow_out=.12, lid_up=.85, smile=.7), k), u, (.55, 1.4)), [(loc_(m, hw), (-1, .3, -.6)), (loc_(m, (1.75, -2.6, 4.45)), (1, .3, -.6))], [(dict(curl=(.42, .46, .56, .66), thumb=.72), aim((.45, -.62, -.55), (.45, .45, -.75))), (REST, aim((-.45, -.88, -.05), (0, 0, -1)))], SL, headkw=dict(rot=(14 - 13 * k, 5 * k, 0), gaze=(0, -14 * (1 - k))), **AEL); a = np.array(hw) + np.array((.30, -.50, -.10)); beam(r, tuple(a + (-.0, -.06, -.36)), tuple(a + (-.30, .30, 1.35)), .055, m=mat('reed', lambda: wood_mat('reed', (.34, .22, .09), .6)), n=6); cam((0, lerp(-14.4, -13.2, u / 2), 8.6), (0, 0, 7.0), 44, 2.4, (0, -.6, 7.6))
def papm(): m = Mat('papy', (.62, .47, .25), rough=.9); m.mul(m.ramp(m.noise(3, 4, .7, stretch=(1, 14, 1)), [(.35, (.78, .72, .62)), (.62, (1.08, 1.06, 1.02))])); m.mul(m.ramp(m.noise(3, 4, .7, stretch=(14, 1, 1)), [(.35, (.86, .82, .74)), (.62, (1.05, 1.04, 1.02))])); m.bump(m.noise(6, 4, stretch=(1, 9, 1)), .3, .01); return m.m
def scrollroll(g, L=2): q = np.linspace(0, 1, 160); a = q * 6.283 * 4.5; rr = .08 + .20 * q; V = np.concatenate([np.stack([np.full(160, x), rr * np.cos(a), rr * np.sin(a)], 1) for x in (-L / 2, L / 2)]); i = np.arange(320).reshape(2, 160); obj('roll', V, np.stack([i[0, :-1], i[1, :-1], i[1, 1:], i[0, 1:]], -1), mat('papy', papm), parent=g)
def page(r, p, u):
    g = empty(r, p); x = np.linspace(-1.9, 1.9, 50); y = np.linspace(-.85, .85, 12); X, Y = np.meshgrid(x, y, indexing='ij'); Z = .02 + .03 * np.sin(X * 2.2) ** 2; i = np.arange(600).reshape(50, 12); obj('page', np.stack([X, Y, Z], 2).reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), mat('papy', papm), parent=g); [scrollroll(empty(g, (s_ * 1.95, 0, .2), (0, 0, 90)), 1.8) for s_ in (-1, 1)]
    R = np.random.RandomState(1); K = mat('inkr', lambda: Mat('inkr', (.02, .015, .012), rough=.8).m)
    for col in range(3):
        for l in range(6):
            x0 = -1.6 + col * 1.1; e_ = x0 + .85 * R.uniform(.8, 1); 
            if col == 2 and l > 1: continue
            q = np.linspace(x0, e_, 60); obj('wr', *tubes(np.stack([q, .60 - l * .22 + .028 * np.sin(q * 55 + l * 3) * (np.sin(q * 17 + l) > -.5), .035 + .03 * np.sin(q * 2.2) ** 2], 1)[None], np.full((1, 60), .010), 5), K, parent=g)
class P_:   # an octopus that climbed up a sewer, to steal fish
    d = (34.60, 38.12)
    def set(s, r):
        painted(empty(r, (0, 6.5, 0)), 26, 20, seed=9, dado=5.0, panel=5.0); slabs(r, -12, -1.75, -8, 6.5, 3, (2.6, 2.4), c=(.28, .23, .165)); slabs(r, 1.75, 12, -8, 6.5, 8, (2.6, 2.4), c=(.28, .23, .165)); slabs(r, -1.75, 1.75, -8, -2.1, 5, (2.0, 2.4), c=(.28, .23, .165)); slabs(r, -1.75, 1.75, 1.5, 6.5, 6, (2.0, 2.4), c=(.28, .23, .165)); world((.12, .16, .26), .38); light('AREA', (-7, -5, 13), (0, 0, 2), 900, (.62, .78, 1), 2).parent = r; light('AREA', (6, -7, 9), (0, 0, 2), 620, (1, .74, .44), 1.6).parent = r; light('AREA', (0, 5, 10), (0, 0, 2), 300, (.7, .85, 1), 2).parent = r
        for x in (-1, 1): beam(r, (x * 1.72, -2.1, -.05), (x * 1.72, 1.5, -.05), .34, .7, mat('trav', travm), 3 + x, 12); beam(r, (-1.85, (-2.05, 1.45)[x > 0], -.05), (1.85, (-2.05, 1.45)[x > 0], -.05), .34, .7, mat('trav', travm), 5 + x, 12)
        [obj('pit', *(lambda a: (a[0] + p, a[1]))(block(z, 1, 4, .01, .01)), mat('dark', darkm), parent=r) for z, p in (((9, 9, .2), (0, 0, -3.6)), ((9, .2, 3.3), (0, 1.9, -2.1)), ((.2, 5, 3.3), (-2.1, 0, -2.1)), ((.2, 5, 3.3), (2.1, 0, -2.1)))]
        for i, (x, y, a) in enumerate(((-5.6, 4.9, 4), (-3.2, 5.2, -3), (-.8, 5.0, 2), (1.6, 5.2, -4), (4.0, 5.0, 3), (6.4, 5.1, -2))): e = empty(r, (x, y, .05), (-6, a, i * 40)); e.scale = (1.15,) * 3; amphora(e)
        e = empty(r, (6.6, 1.7, 1.0), (0, -82, 18)); e.scale = (1.1,) * 3; amphora(e, broken=1, seed=2); R = np.random.RandomState(3)
        for i in range(9): f_ = empty(r, (R.uniform(1.9, 4.6), R.uniform(-2.3, -.2), .22 + .13 * (i % 3)), (R.uniform(60, 110), 0, R.uniform(0, 360))); f_.scale = (.85,) * 3; fish(f_, (0, .5, -.5)[i % 3])
        for i in range(7): v, f = block((R.uniform(.4, .9), R.uniform(.3, .7), .13), i, 9, .04, .02); q = empty(r, (R.uniform(1.6, 4.8), R.uniform(-3.2, .6), .10), (R.uniform(-20, 20), R.uniform(-20, 20), R.uniform(0, 360))); obj('shard', v, f, mat('body2', terram), np.tile((.46, .24, .12), (len(v), 1)), parent=q)
    def act(s, r, u, t):
        k = ss(.0, 1.25, u); hd = np.array((-.15, -.25, lerp(-3.0, 1.05, k) + .05 * math.sin(t * 2.6))); g = empty(r, tuple(hd), (0, 6 * math.sin(t * 1.4), lerp(0, 14, ss(1.9, 2.4, u)))); octohead(g, (lerp(0, 26, ss(1.7, 2.1, u)), -10), math.sin(t * 3)); w = lambda i, a=1: a * math.sin(t * 2.3 + i * 1.7)
        base = hd + (0, 0, -.25); gr = ss(1.9, 2.6, u); lf = ss(2.7, 3.4, u); tipf = np.array(V3((2.75, -2.55, .70), (1.3, -2.1, 3.5), lf)); out = ss(.15, 1.3, u); UP = (0, 0, -1)
        for i, (x, y) in enumerate(((-3.6, -2.6), (-4.4, .2), (-3.0, 2.6), (2.6, 2.4), (4.2, .8), (-1.6, -3.7), (.55, -3.6))):
            e = lerp(.35, 1, ss(.1 * i, .9 + .1 * i, u)); q = np.array((x, y)) * e; n = q / np.linalg.norm(q); rim = np.array((n[0] * 1.55, n[1] * 1.55 - .3, .42)); lo = lerp(-2.4, 0, ss(0, .7, u)); pts = [base + (n[0] * .6, n[1] * .55, 0), rim * (1, 1, 1) + (0, 0, .22 + lo * .2), (q[0] * .78 + .25 * w(i), q[1] * .78 - .1, .44 + .10 * w(i + 2)), (q[0] + .35 * w(i + 1), q[1] - .15 + .3 * w(i), .30), (q[0] * 1.12 + .55 * w(i + 3), q[1] * 1.10 + .5 * w(i + 4), .22 + .35 * max(0, w(i + 5)))]
            if u > .12 * i: octarm(r, pts, .40, 1, UP)
        rx = np.array(V3((1.2, -1.2, .8), (2.70, -2.0, 1.0), gr)); tip = np.array(V3((1.6, -1.6, 1.6), tipf, gr)); 
        if u > .7: up_ = ss(.7, 1.5, u); pts = [base + (.6, -.45, .1), base + np.array((1.35, -.95, .75 + .5 * lf)) * (up_, 1, 1), base * .35 + rx * .65 + (.3, -.1, .95 + .8 * lf), tip + (.32, .10, .55), tip + (-.10, -.38, .30), tip + (-.42, -.02, .12), tip + (-.05, .34, -.05), tip + (.32, .05, -.12)]; octarm(r, pts, .42, 1, V3((0, 0, -1), (-.2, -1, -.2), lf))
        f_ = empty(r, tuple(tip + (0, 0, .10)), (90 * (1 - lf), (24 + 12 * math.sin(t * 9)) * lf, lerp(20, 10, lf) + 6 * math.sin(t * 8) * lf)); fish(f_, .5 * math.sin(t * 9) * lf if 0 else 0)
        cam((lerp(-.6, .2, u / 3.5), lerp(-14.6, -13.4, u / 3.5), 7.6), (.75, .2, 1.9), 38, 3.2, (.3, -1.2, 1.4))
def haze(par, p, s, a, seed, t):
    def hm(): m = Mat('haze', (0, 0, 0), rough=1); m.b.inputs['Specular IOR Level'].default_value = 0; lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; r = m.ramp(lw.outputs['Facing'], [(.10, (.30,) * 3), (.80, (0,) * 3)]); at = m.n.new('ShaderNodeObjectInfo'); x = m.n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; m.l.new(r, x.inputs[0]); m.l.new(at.outputs['Alpha'], x.inputs[1]); m.l.new(x.outputs[0], m.b.inputs['Alpha']); m.b.inputs['Emission Color'].default_value = (.42, .62, .13, 1); m.b.inputs['Emission Strength'].default_value = .42; return m.m
    v, f = ico(1, 4); v = v * (1 + .24 * noise3(v + (0, 0, t * .4), 1.6, seed) + .08 * noise3(v, 4, seed))[:, None]; o = obj('haze', v * s, f, mat('haze', hm), parent=par); o.location = p; o.color = (1, 1, 1, a); o.visible_shadow = False
class Q(M_):   # gas builds up under the bench
    d = (38.12, 41.05)
    def act(s, r, u, t):
        R = np.random.RandomState(5); rg = []; Wm = mat('bub', lambda: bubm())
        for i in range(26):
            x, y = R.uniform(-1.3, 1.3), R.uniform(-4.5, 6); per = R.uniform(.7, 1.3); q = ((u + R.rand() * per) % per) / per; big = R.uniform(.14, .34)
            if q < .8: k = ss(0, .8, q) * (1 + .06 * math.sin(q * 40)); v, f = ico(1, 4); v = v * (1, 1, .8); o = obj('bub', v * big * k, f, Wm, parent=r); o.location = (x, y, -.40)
            elif len(rg) < 6: rg.append((y - 12, -x, .05 * (1 - q) * 5, q * 20))
        water(empty(r, (0, 12, -.42)), 40, 3.4, t, .035, 1.7, rg, 300, 60, flow=.6).parent.rotation_euler = (0, 0, math.radians(90)); a = ss(0, 2.3, u)
        for i in range(34):
            h = (u * .32 + R.rand()) % 1; x, y = R.uniform(-1.7, 1.7), R.uniform(-4, 14); haze(r, (x * (1 - .5 * h) + .3 * math.sin(t + i), y, -.2 + 5.2 * h), R.uniform(.6, 1.3) * (.6 + .8 * h), a * math.sin(math.pi * h) ** .6 * .30, i, t)
        light('AREA', (0, 0, .2), (0, 0, 4), 60 * a, (.55, .85, .2), 3).parent = r; cam((-.1, lerp(-8.6, -7.2, u / 2.9), 2.3), (0, 6, 2.1), 34, 3.2, (0, 0, 1))
def bubm(): m = Mat('bub', (.10, .13, .05), rough=.06); m.b.inputs['Coat Weight'].default_value = 1; m.b.inputs['Alpha'].default_value = .82; return m.m
def flamem():
    m = Mat('flamec', (0, 0, 0), rough=1); m.b.inputs['Specular IOR Level'].default_value = 0; c = m.n.new('ShaderNodeVertexColor'); c.layer_name = 'Col'; lw = m.n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .35; x = m.n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; m.l.new(c.outputs[0], x.inputs[6]); m.l.new(m.ramp(lw.outputs['Facing'], [(.05, (1.0, 1.0, 1.0)), (.75, (.80, .42, .22))]), x.inputs[7]); m.l.new(x.outputs[2], m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = 1.0; return m.m
def flames(r, p, t, k, n=30, H=5.5, seed=3):
    """Clay tongues of fire: pale yellow at the foot, orange, dark red at the tips"""
    R = np.random.RandomState(seed); q = np.linspace(0, 1, 26); S_ = np.array([(1.0, .72, .20), (1.0, .46, .045), (.92, .24, .018), (.62, .10, .010)])
    for i in range(n):
        a = R.rand() * 6.28; out_ = R.rand() ** .6; h = H * k * (1.0 - .55 * out_) * R.uniform(.75, 1.1) * (1 + .16 * math.sin(t * (9 + R.rand() * 6) + R.rand() * 6)); wd = R.uniform(.30, .58) * (1.15 - .5 * out_) * k ** .5; ph = R.rand() * 6.28; f1 = R.uniform(4, 7); lean = out_ * R.uniform(.5, 1.5); sw = R.uniform(.35, .75)
        x = math.cos(a) * (.40 * out_ + lean * q ** 1.6) + sw * q * np.sin(q * f1 - t * 12 + ph); y = math.sin(a) * (.38 * out_ + .6 * lean * q ** 1.6) + sw * .6 * q * np.cos(q * f1 - t * 11 + ph); w = wd * np.interp(q, [0, .12, .35, .7, 1], [.55, .85, 1, .55, .02]) + .004; v, f = tubes(np.stack([x, y, h * q], 1)[None], w[None], 14); hh = np.clip(v[:, 2] / (H * max(k, .05)) * 1.15 + .35 * out_ * .6, 0, 1); c = np.stack([np.interp(hh, [0, .28, .62, 1], S_[:, j]) for j in range(3)], 1); o = obj('flame', v + p, f, mat('flamec', flamem), c, parent=r); o.visible_shadow = False
    def em(): m = Mat('ember', (1, .3, .05)); m.b.inputs['Emission Color'].default_value = (1, .30, .04, 1); m.b.inputs['Emission Strength'].default_value = 5; return m.m
    for i in range(30): c = (t * (.7 + .5 * R.rand()) + R.rand()) % 1; a = R.rand() * 6.28; v, f = ico(.05 * (1 - c * .7), 1); obj('ember', v + np.array(p) + ((.5 + 2.2 * c) * math.cos(a), (.4 + 1.2 * c) * math.sin(a), 1 + H * 1.3 * c * k), f, mat('ember', em), parent=r)
class R_:   # and flames shoot out of the hole
    d = (41.05, 43.00)
    def set(s, r): row(r, s, 1.55)
    def act(s, r, u, t):
        hallwater(r, t, 30); k = ss(.18, .42, u) * (1 - .55 * ss(1.35, 1.95, u)); x = 1.55
        if u > .16: flames(r, (x, 1.95, 2.55), t, k, H=8.6); l = light('POINT', (x, .4, 5.8), e=1500 * k * flick(t * 2), col=(1, .46, .14), size=.7); l.parent = r
        j = ss(.22, .45, u); w = .12 * math.sin(t * 24) * j; L = lambda s_: ((s_ * lerp(.8, 1.85, j) + w, lerp(-1.9, -1.35, j), lerp(-3.9, -.55, j)), (s_, .3, -.8)); H_ = lambda s_: (OPEN if j > .3 else REST, turn(aim((-s_ * .35, -.9, -.12), (0, 0, -1)), aim((s_ * .35, -.25, .9), (0, -1, -.1)), j)); sc = F('dread', open=.95, lid_up=1.0, wide=.05, brow_in=.12, brow_out=.10); y = lambda b: M(F(b), sc, j)
        sit(r, -1.55 - .55 * j, YOU, y('neutral'), [L(-1), L(1)], [H_(-1), H_(1)], turn_=10 * j, z=Z0 + .30 * j, u=u, rot=(-6 * j, -8 * j, 16 * j), gaze=(12 * j, 0), dirt=.05); sit(r, 4.55 + .4 * j, OLD, y('tired'), [L(-1), L(1)], [H_(-1), H_(1)], turn_=-14 * j, z=Z0 + .2 * j, rot=(-6 * j, 8 * j, -22 * j), gaze=(-12 * j, 0), dirt=.05); sit(r, -6.5, BIG, y('neutral'), [L(-1), ((lerp(.6, 1.0, j), -1.75, lerp(-3.9, -1.3, j)), (.2, .5, -1))], [H_(-1), H_(1)], turn_=8 * j, rot=(0, 0, 24 * j), gaze=(12 * j, 0), dirt=.05)
        sh = .10 * math.exp(-max(0, u - .2) * 3) * (u > .2); cam((sh * math.sin(t * 60), lerp(-20.0, -18.4, u / 1.95), 8.6 + sh * math.cos(t * 47)), (.45, 0, 7.4), 42, 3.5, (0, 0, 8))
def soot(g, par, seed=1):
    """Black marks on face and clothes after the bang"""
    for o in list(g.children) + list(par.children):
        if o.type != 'MESH' or not o.name.startswith(('head', 'body', 'hand')) or not len(o.data.color_attributes): continue
        me = o.data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = me.color_attributes[0]; c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); q = noise3(v + seed, 2.1, 2) + .5 * noise3(v, 5.3, 4) + .25 * noise3(v, 13, 5); w = np.clip((q + .10) / .7, 0, .86)[:, None]; w = np.where(((np.abs(np.abs(v[:, 0]) - .295) < .20) & (np.abs(v[:, 2] - .045) < .15) & (v[:, 1] < -.55))[:, None], w * .15, w) if o.name.startswith('head') else w * .7; c[:, :3] = c[:, :3] * (1 - w) + .012 * w; a.data.foreach_set('color', c.ravel())
class S:   # people painted the goddess of luck on the wall; you'll need her
    d = (43.00, 46.90)
    def set(s, r):
        hall(r, [i * SP for i in range(-4, 5)], 30, win=((-7, 14), (7, 14))); fresco(empty(r, (0, 4.05, 8.6)), 6.3); halllight(r, .72); light('AREA', (-3, -4, 16), (0, 4, 13), 420, (1, .80, .52), 1.2).parent = r
        for x in (-4.1, 4.1): v, f = block((1.5, 1.1, .3), 3, 10, .05, .02); obj('shelf', v + (x, 3.7, 10.4), f, mat('trav', travm), parent=r)
    def act(s, r, u, t):
        hallwater(r, t, 30); [oillamp(empty(r, (x, 3.45, 10.55), (0, 0, 0)), t + x, 1.1, 130) for x in (-4.1, 4.1)]; k = ss(2.55, 3.1, u); z = ss(1.7, 2.8, u)
        m, g = sit(r, 0, dict(YOU), M(F('dread', open=.12, lid_up=.9), F('shame', brow_in=.16, lid_up=.95, smile=-.3), k), [(V3((-.75, -1.9, -4.0), (-.16, -1.45, -2.25), k), (-1, .3, -.8)), (V3((.75, -1.9, -4.0), (.16, -1.45, -2.25), k), (1, .3, -.8))], [(OPEN if k > .3 else REST, turn(KH[0][1], aim((.10, -.25, .95), (1, 0, 0)), k)), (OPEN if k > .3 else REST, turn(KH[1][1], aim((-.10, -.25, .95), (-1, 0, 0)), k))], u=u, bl=(.7, 2.3), rot=(lerp(2, -12, k), 0, 0), gaze=(0, lerp(0, 17, k)), dirt=.05); soot(g, m)
        cam((lerp(-1.2, 0, z), lerp(-13.5, -21.5, z), lerp(12.6, 10.6, z)), (0, 2, lerp(13.2, 10.6, z)), 40, 5, V3((0, 4, 13), (0, 2.5, 10), z))
class T_:   # so, is this seat taken?
    d = (46.90, 60)
    def set(s, r): row(r, s, 1.6); bpy.context.scene.cycles.transparent_max_bounces = 96
    def act(s, r, u, t):
        hallwater(r, t, 30); x = 1.6; k = ss(.0, .5, u); m, g = sit(r, -1.6, YOU, M(F('dread', open=.0, lid_up=.95), F('tired', smile=-.6, lid_up=.55, brow_in=.12), ss(1.3, 1.6, u)), [((-.75, -1.9, -4.0), (-1, .3, -.6)), ((.75, -1.9, -4.0), (1, .3, -.6))], KH, u=u, bl=(.55, 1.7), rot=(2, 0, lerp(28, 0, ss(1.25, 1.6, u))), gaze=(lerp(16, 0, ss(1.25, 1.6, u)), 2), dirt=.05); soot(g, m)
        for i in range(16):
            q = (u + 3 - i * .19) % 3.04
            if q < 2.4: puff(r, (x + .3 * math.sin(q * 2 + i), 1.6, 3.1 + 1.9 * q), .20 + .30 * q, .55 * math.exp(-q * .9) * min(1, q * 5), i, t); puff(r, (-1.6 + .15 * math.sin(q * 3 + i), 1.6, 8.7 + 1.2 * q), .08 + .16 * q, .35 * math.exp(-q) * min(1, q * 5), i + 30, t)
        m2 = empty(r, (lerp(9.0, 4.05, k), -1.5, 9.35 + .03 * math.sin(t * 2.5)), (14, -8 * k, -34)); pt = loc_(m2, (2.15, -.35, 5.1 + .12 * math.sin(max(0, u - .6) * 11) * (u < 1.4))); roman(m2, blink(F('laugh', open=.30, squint=.4, lid_up=.60), u, (.9,)), [(V3((-1.2, -1.2, -4.0), pt, ss(.35, .7, u)), (-1, .3, -.6)), ((1.3, -1.0, -4.2), (1, .4, -.5))], [(dict(curl=(.04, .72, .78, .82), thumb=.8, spread=.05), aim((-.80, .25, -.55), (-.45, .3, -.85))), (REST, aim((0, -.4, -1), (-1, 0, 0)))], ST, headkw=dict(rot=(4, 0, -16), gaze=(-16, -4)), **SOL)
        cam((0, lerp(-20.0, -19.0, u / 2.6), 8.6), (.35, 0, 7.1), 42, 3.4, (0, 0, 8))
SHOTS = [A, B, C, D, E, F_, G, H, I, J, K, L_, M_, N, O, P_, Q, R_, S, T_]
if __name__ == '__main__': main(SHOTS, os.path.dirname(os.path.abspath(__file__)))
