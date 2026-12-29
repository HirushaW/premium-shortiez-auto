"""A London street of the 1300s to 1500s: timber frames, jetties, cobbles."""
from pit import *
def plaster(lit): m = Mat('pl%s' % lit, (.62, .52, .36), rough=.95); m.mul(m.ramp(m.noise(.18, 8, .7), [(.32, (.45, .40, .34)), (.62, (1.1, 1.08, 1.02))])); m.bump(m.noise(.9, 8, .7), .5, .12); m.bump(m.noise(9, 4), .3, .03); return m.m
def oak(): return wood_mat('oak', (.055, .036, .024), .85, (3, 3, .25))
def rooft(): m = Mat('roof', (.10, .050, .035), rough=.9); m.mul(m.ramp(m.noise(.5, 6), [(.35, (.4,) * 3), (.65, (1.2,) * 3)])); m.bump(m.noise(1.2, 4, stretch=(1, 1, 3)), .8, .2); return m.m
def glow(): m = Mat('glow', (.2, .1, .03)); m.b.inputs['Emission Color'].default_value = (1, .48, .14, 1); m.b.inputs['Emission Strength'].default_value = 2.2; return m.m
def house(par, w=26, seed=0, lit=1, h1=16, h2=14):
    R = np.random.RandomState(seed); O = mat('oak', oak); pm = mat('plaster', lambda: plaster(0)); dark = mat('dark', lambda: Mat('dark', (.008, .007, .007), rough=.4).m)
    for k, (z0, h, y) in enumerate(((0, h1, 0), (h1, h2, -2.6))):
        v, f = block((w, 6, h), seed + k, 26, .1, .10); obj('pl', v + (0, 3 + y, z0 + h / 2), f, pm, parent=par); n = max(3, int(w / 6)); xs = np.linspace(-w / 2 + .6, w / 2 - .6, n + 1)
        for x in xs: beam(par, (x, y - .05, z0), (x, y - .05, z0 + h), 1.15, .7, O, R.randint(99), 10)
        for q in (.02, .52, .98): beam(par, (-w / 2, y - .12, z0 + h * q), (w / 2, y - .12, z0 + h * q), 1.05, .7, O, R.randint(99), 10)
        if k: 
            for x in np.arange(-w / 2 + 1, w / 2, 2.3): beam(par, (x, y - .3, z0 - .5), (x, 1, z0 - .5), .8, .8, O, R.randint(99), 6)
        for i in range(n):
            a, b = xs[i], xs[i + 1]; m = (a + b) / 2
            if (i + k + seed) % 2 == 0 and not (k == 0 and i == 1):
                on = lit and R.rand() < .45; zc = z0 + h * .74; ww = (b - a) * .60; v, f = block((ww, .3, h * .30), 1, 4, .02, 0); obj('win', v + (m, y - .15, zc), f, mat('glow', glow) if on else dark, parent=par)
                for x in np.linspace(-ww / 2, ww / 2, 4): beam(par, (m + x, y - .4, zc - h * .16), (m + x, y - .4, zc + h * .16), .28, m=O, n=6)
                for z in (-h * .16, 0, h * .16): beam(par, (m - ww / 2 - .2, y - .42, zc + z), (m + ww / 2 + .2, y - .42, zc + z), .3, m=O, n=6)
            elif k == 0 and i == 1:
                for j in range(4): beam(par, (a + .9 + (b - a - 1.6) * (j + .3) / 4, y - .35, 0), (a + .9 + (b - a - 1.6) * (j + .3) / 4, y - .35, 11.5), (b - a - 1.6) / 4 * .97, .3, mat('wood', wood_mat), j)
            else: s = 1 if i < n / 2 else -1; beam(par, (a if s > 0 else b, y - .08, z0 + h * .05), (b if s > 0 else a, y - .08, z0 + h * .5), .95, .6, O, R.randint(99), 8)
    y = -2.6; H = h1 + h2; v = np.array([(-w / 2 - 1.5, y - 2, H - 1), (w / 2 + 1.5, y - 2, H - 1), (w / 2 + 1.5, 9, H + 13), (-w / 2 - 1.5, 9, H + 13)], float); obj('roof', v, np.array([[0, 1, 2, 3]]), mat('roof', rooft), parent=par)
def cobbles(par, x0, x1, y0, y1, seed=0, s=1.05, gap=None, dip=.30, sub=2):
    def cm(): m = Mat('cob', rough=.5, attr=True); m.mul(m.ramp(m.noise(.28, 6, .7), [(.36, (.50, .36, .22)), (.62, (1.15, 1.1, 1.0))]), .9); m.rough(m.ramp(m.noise(.35, 5), [(.42, (.30,) * 3), (.60, (.85,) * 3)])); m.bump(m.noise(3, 7, .7), .5, .05); return m.m
    R = np.random.RandomState(seed); b, f = ico(1, sub); V, F_, C = [], [], []; k = 0
    for j, y in enumerate(np.arange(y0, y1, s * .86)):
        for x in np.arange(x0, x1, s): 
            p = np.array([x + (j % 2) * s / 2 + R.normal(0, .08), y + R.normal(0, .08), 0]); 
            if gap and abs(p[0] - gap[0]) < gap[2] and abs(p[1] - gap[1]) < gap[3]: continue
            d = -dip * np.exp(-((p[0]) / 1.5) ** 2); v = b * (s * .53 * R.uniform(.88, 1.08), s * .47 * R.uniform(.88, 1.08), .34 * R.uniform(.8, 1.2)); v = v * (1 + .07 * noise3(v, 3, k % 50))[:, None]; V.append(v + p + (0, 0, d)); F_.append(f + k * len(b)); C.append(np.tile(np.array((.085, .076, .068)) * R.uniform(.55, 1.3), (len(b), 1))); k += 1
    obj('cob', np.concatenate(V), np.concatenate(F_), mat('cob', cm), np.concatenate(C), parent=par); w = x1 - x0; d = y1 - y0; v, f = block((w + 2, d + 2, .4), 1, 20, .01, .05); obj('earth', v + ((x0 + x1) / 2, (y0 + y1) / 2, -.24), f, mat('earth', lambda: Mat('earth', (.018, .013, .009), rough=.6).m), parent=par)
def sky(par, day):
    w = bpy.context.scene.world.node_tree.nodes['Background'].inputs
    if day: w[0].default_value = (.40, .56, .80, 1); w[1].default_value = .95; return
    w[0].default_value = (.0065, .012, .027, 1); w[1].default_value = 1
    m = Mat('moon', (1, 1, 1)); m.b.inputs['Emission Strength'].default_value = 1; m.l.new(m.ramp(m.noise(.11, 5, .6), [(.38, (.42, .46, .55)), (.6, (1.0, .97, .88))]), m.b.inputs['Emission Color']); v, f = ico(6, 5); o = obj('moon', v, f, m.m, parent=par); o.location = (-14, 330, 118); o.visible_diffuse = o.visible_glossy = False
    B = mat('far', lambda: Mat('far', (.004, .005, .009), rough=1).m); R = np.random.RandomState(4)   # roofs and a church tower far off
    for i in range(9): v, f = block((22, 4, 30 + 14 * R.rand()), i, 2, .01, 0); obj('far', v + (-70 + i * 17, 205 + R.rand() * 20, 12), f, B, parent=par)
    v, f = block((15, 5, 92), 1, 2, .01, 0); obj('tower', v + (16, 214, 30), f, B, parent=par); v, f = lathe([(10, 76), (.1, 128)], 4); obj('spire', v + (16, 214, 0), f, B, parent=par)
def street(par, lit=1, L=5, gap=None):
    sky(par, not lit)
    for i in range(L):
        for s in (-1, 1): house(empty(par, (s * 15.5, 4 + i * 27 + (5 if s > 0 else 0), 0), (0, 0, -s * 90)), 26, i * 2 + (s > 0) + 3, lit, 15 + (i * 3 + s) % 3, 13)
    cobbles(par, -14, 14, -13, 46, gap=gap); v, f = block((400, 420, .4), 3, 30, .01, .3); obj('ground', v + (0, 180, -.75), f, mat('earth', lambda: 0), parent=par)
    if not lit:   # by day the street ends in more houses
        for i in range(3): house(empty(par, (-24 + i * 25, 62 + (i % 2) * 5, 0)), 24, 20 + i, 0, 15, 14)
def drain(par, x, y, w=1.45, d=1.25):
    """An opening in the paving: worn kerb stones round a dark hole, three iron bars"""
    g = empty(par, (x, y, 0)); v = np.array([(-w, -d, .03), (w, -d, .03), (w, d, .03), (-w, d, .03)], float); obj('hole', v, np.array([[0, 1, 2, 3]]), mat('hole', lambda: Mat('hole', (.002, .002, .002), rough=1).m), parent=g)
    for i, (cx, cy, sx, sy) in enumerate(((-w - .3, 0, .75, 2 * d + 1.2), (w + .3, 0, .75, 2 * d + 1.2), (0, -d - .3, 2 * w, .7), (0, d + .3, 2 * w, .7))): v, f = block((sx, sy, .8), 30 + i, 12, .14, .05); obj('kerb', v + (cx, cy, .05), f, mat('stone', stone_mat), np.tile((.14, .125, .11), (len(v), 1)), parent=g)
    for q in (-.75, 0, .75): beam(g, (q, -d - .1, .22), (q, d + .1, .22), .16, m=mat('iron', iron_mat), n=8)
