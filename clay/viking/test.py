import os, sys; sys.path[:0] = ['/tmp/w/clay']
from viking import *
DN = [((-1.62, -.35, -5.45), (-.6, .7, -.3)), ((1.62, -.35, -5.45), (.6, .7, -.3))]; DH = [(REST, aim((.05, -.25, -1), (1, 0, 0))), (REST, aim((-.05, -.25, -1), (-1, 0, 0)))]; LG = [((-.60, 0, -10.2), (0, -1, 0)), ((.60, 0, -10.2), (0, -1, 0))]
def stage_(r): world((.5, .55, .65), .6); light('AREA', (-7, -10, 14), (0, 0, 4), 1400, (1, .9, .78), 4).parent = r; light('AREA', (8, -8, 6), (0, 0, 4), 500, (.7, .8, 1), 5).parent = r; v, f = block((60, 60, .2), 1, 4); obj('fl', v + (0, 0, -.1), f, mat('fl', lambda: Mat('fl', (.35, .33, .30), rough=.9).m), parent=r)
def a0(r, t): stage_(r); m = empty(r, (0, 0, 10.5)); norse(m, 'neutral', DN, DH, LG, who=dict(nose=.80, nosew=.85, jaw=.84, chin=.82, age=0)); cam((3, -13, 9.5), (0, 0, 8.6), 50)
def a1(r, t): stage_(r); vcow(empty(r, (0, 0, 0), (0, 0, 18)), 0, up=.6); cam((2.5, -15, 6.5), (0, -1, 3.8), 50)
def a2(r, t):
    longhouse(r); bench_(r, -1, -12, 24); bench_(r, 1, -12, 24); skin_fur(empty(r, (-7.4, 6, 2.4)), 3.6, 5, (.55, .48, .36), 2); hearth(empty(r, (0, 6, .05)), t); plume(empty(r, (0, 6, 1.2)), t, 16); haze(r, t); world((.10, .13, .20), .35); light('AREA', (0, 5.8, 21), (0, 5.8, 0), 2600, (.70, .84, 1), 3).parent = r; light('AREA', (0, -13, 14), (0, 8, 5), 500, (.8, .85, 1), 6).parent = r
    for x in (-3, 2.6): vcow(sc_(r, (x, 30, 0), 1.5, (0, 0, 5 * x)), 0, up=.5)
    wattle(empty(r, (0, 25.5, 0)), 10, 4.4); cam((0, -21, 8.5), (0, 6, 7.2), 30)
def a3(r, t): stage_(r); comb(empty(r, (0, 0, 2), (0, 0, 20))); louse(empty(r, (0, 0, 5), (55, 0, 30))); cam((0, -12, 4.5), (0, 0, 3.4), 60)
def a4(r, t): stage_(r); whipegg(empty(r, (-1.1, 0, 2), (0, 35, 0)), 1); roundegg(empty(r, (1.2, 0, 2.3)), 1); cauldron(empty(r, (0, 0, 3.6)), t, .9, 1, 5); cam((0, -12, 5.6), (0, 0, 3.4), 50)
def a5(r, t): stage_(r); bigtub(empty(r, (-1, 0, 0)), t=t); haystack(empty(r, (3.5, 6, 0))); wattle(empty(r, (-4, 5, 0)), 7, 4); steam(empty(r, (-1, 0, 3)), t); cam((0, -20, 9), (0, 0, 3), 45)
T = [a0, a1, a2, a3, a4, a5]
class A:
    d = (0, 99)
    def set(s, r): pass
    def act(s, r, u, t): T[int(t)](r, t)
main([A], os.path.dirname(os.path.abspath(__file__)))
