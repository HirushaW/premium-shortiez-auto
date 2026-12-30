import os, sys; sys.path[:0] = ['/tmp/w/clay']
from bugs import *
B = [lambda e, t: bee(e, 35), lambda e, t: ladybird(e), lambda e, t: butterfly(e, 40), lambda e, t: mosquito(e, 25), lambda e, t: tit(e, .6, 25), lambda e, t: (nest(e), [chick(empty(e, (x, y, .5)), 1, 1) for x, y in ((-.6, 0), (.6, .1), (0, -.5))]), lambda e, t: flower(e, 'daisy'), lambda e, t: flower(e, 'poppy'), lambda e, t: caterpillar(e), lambda e, t: chocolate(e, 4, 4), lambda e, t: cocoaflower(empty(e, (0, 0, 1.2))), lambda e, t: pod(empty(e, (0, 0, 2.8))), lambda e, t: midge(e), lambda e, t: patch(e, 'wheat', lambda x, y: 0 * x, 1.2, 500, t), lambda e, t: patch(e, 'rice', lambda x, y: 0 * x, 1.2, 300, t), lambda e, t: patch(e, 'corn', lambda x, y: 0 * x, 1.3, 25, t, h=2.6), lambda e, t: cow(empty(e, (0, 0, 0), s_=.5) if 0 else sc_(e, .5), 0, 0), lambda e, t: pat(e), lambda e, t: dungbeetle(e)]
def sc_(e, k): g = empty(e); g.scale = (k,) * 3; return g
class A:
    d = (0, 99)
    def set(s, r): studio(r); back(r); s.r = r; v, f = block((60, 60, .2), 1, 4); obj('fl', v + (0, 0, -.1), f, mat('fl', lambda: Mat('fl', (.35, .45, .30), rough=.9).m), parent=r)
    def act(s, r, u, t):
        i = int(t); a = (t - i) * 360; e = empty(r, (0, 0, 0), (0, 0, a)); B[i](e, t); h = (.6, .4, .5, .8, 1.1, .9, 1.9, 1.9, .3, .1, 1, 1.4, .5, .9, .9, 1.4, 1.4, .1, .3)[i]; cam((2.2, -7.5, h + 3.0), (0, 0, h), 58)
main_ = main
main([A], os.path.dirname(os.path.abspath(__file__)))
