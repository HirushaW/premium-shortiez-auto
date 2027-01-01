"""Puts a whole clay person together in the scene."""
from stage import *; import people as P
from concurrent.futures import ThreadPoolExecutor
MATS = {}
def mat(k, fn):
    if k not in MATS: MATS[k] = fn()
    return MATS[k]
def empty(par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    e = bpy.data.objects.new('e', None); bpy.context.collection.objects.link(e); e.parent = par; e.location = loc; e.rotation_euler = [math.radians(a) for a in rot]; return e
def wetmat(name, attr=1, r=.35):
    def go():
        m = Mat(name, rough=r, attr=True); m.bump(m.noise(6, 4), .3, .03); m.bump(m.noise(45, 3), .2, .01); return m.m
    return mat(name, go)
def head(par, mood, gaze=(0, 0), rot=(0, 0, 0), who=None, hair=(.030, .017, .010), stubble=4200, hoodc=(.16, .055, .035), hoodup=1, coif=1, dirt=.6, bald=1, loc=(0, 0, 0), hood=1, iris=(.10, .16, .14)):
    p = P.face(mood) if not isinstance(mood, dict) else mood
    piv = empty(par, (loc[0], loc[1] + .16, loc[2] - 1.25), rot); g = empty(piv, (0, -.16, 1.25)); v, f, c = P.head(p, who, dirt=dirt); obj('head', v, f, mat('skin', skin_mat), c, parent=g); H = mat('hair%s' % (hair,), lambda: Mat('hair', hair, rough=.55).m)
    for s in (-1, 1): eye(P.EYE(s), P.ER, gaze, g, iris)
    if stubble: bristles(roots(v, f, lambda q: (q[:, 1] < .15) & (q[:, 2] < -.40 - .25 * np.clip(.3 - np.abs(q[:, 0]), 0, 1)) & (q[:, 2] > -1.45) & ~((np.abs(q[:, 0]) < .33 + .06 * p['wide']) & (np.abs(q[:, 2] + .64 + p['open'] * .13) < .10 + .26 * p['open']) & (q[:, 1] < -.6)) & ~((np.abs(q[:, 0]) < .2) & (q[:, 2] > -.45)), stubble, 3), .046, .0030, H, g, seed=3)
    bw = (who or {}).get('brow', 1)
    def brow(s):
        a = p['asym'] * (s > 0) * .06
        def m(q): x = np.abs(q[:, 0]); L = .275 + a + p['brow_in'] + (p['brow_out'] - p['brow_in']) * (x - .1) / .46 - .45 * (x - .33) ** 2; return (q[:, 0] * s > .09) & (x < .58) & (np.abs(q[:, 2] - L) < .05 * bw * np.clip((x - .06) / .09, .25, 1) - .03 * np.clip((x - .35) / .2, 0, 1)) & (q[:, 1] < -.4)
        return m
    for s in (-1, 1): bristles(roots(v, f, brow(s), int(1300 * bw), 5), .095 * (.5 + .5 * bw), .0042, H, g, seed=5, grav=(s * 1.0, .12, .16), bend=2.6, var=.18)
    if coif: v, f, c = P.coif(); obj('coif', v, f, mat('linen', lambda: cloth_mat('linen', (.40, .34, .25), 70, .8)), parent=g)
    if hood: v, f, c = P.hood(up=hoodup, jd=p['open'] * .24); obj('hood', v, f, mat('hood%s' % (hoodc,), lambda: cloth_mat('hood', hoodc)), parent=g if hoodup else par)
    return g
def aim(fwd, palm):
    """Rotation for a hand whose fingers point along fwd and whose palm faces palm"""
    z = Vector(fwd).normalized(); y = -Vector(palm); y = (y - z * y.dot(z)).normalized(); x = y.cross(z); return Matrix((x, y, z)).transposed()
def person(par, mood='neutral', arms=None, legs=None, hands=None, cloth=(.11, .12, .075), headkw={}, body={}, skin=P.SKIN):
    """arms = [(wrist, elbow hint)] ; hands = [(dict for P.hand, rotation matrix columns or euler deg)]"""
    v, f, c = P.body(arms, legs, col=cloth, skin=skin, **body)
    m = mat('body', body_mat); o = obj('body', v, f, m, c, parent=par); o.data.materials.append(mat('skin', skin_mat)); bare = np.abs(c - np.array(skin)).max(1) < min(.09, .35 * skin[0]); o.data.polygons.foreach_set('material_index', bare[f].all(1).astype(np.int32))
    for s, (w, _), (kw, rot) in zip((-1, 1), arms, hands):
        if kw is None: continue
        v, f, c = P.hand(side=s, skin=skin, **kw); e = empty(par, w); e.rotation_euler = (rot if isinstance(rot, Matrix) else Matrix([[1,0,0],[0,1,0],[0,0,1]])).to_euler(); obj('hand', v, f, mat('skin', skin_mat), c, parent=e)
    headkw = dict(headkw); headkw.setdefault('loc', (0, -.05, -.38)); return head(par, mood, **headkw)
def body_mat():
    m = Mat('body', rough=.92, attr=True); m.b.inputs['Sheen Weight'].default_value = .25
    m.mul(m.ramp(m.noise(2.2, 6, .65), [(.30, (.45, .40, .36)), (.62, (1.15, 1.12, 1.1))]), .7); m.mul(m.ramp(m.noise(30, 4, .7), [(.35, (.72,) * 3), (.65, (1.12,) * 3)]), .7)
    for st in ((1, .12, .12), (.12, .12, 1)): m.bump(m.noise(46, 2, .6, stretch=st), .3, .014)
    m.bump(m.noise(130, 2), .3, .008); return m.m
