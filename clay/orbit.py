"""Kit for films in space: Earth with an ocean that follows the spin, the Moon, stars, satellites."""
from tiny import *
GRAV, VEQ, LOVE = 9.81, 465.1, .69   # LOVE: how far the sea moves against the ground when the rock itself gives a little (1 + k - h)
def eh(h):   # metres -> part of the radius; one rising curve for land and water, so the coast lies where it really would
    h = np.asarray(h, float); return np.where(h > 0, .008 * np.clip(h / 300, 0, 1) + .00030 * np.sqrt(np.maximum(h, 0)), 4.5e-6 * h - .003 * smooth(0, 60, -h))
def height():
    def go():
        h = dem('world')[::2, ::2]; h = gauss(h, .55); la = np.linspace(85, -85, h.shape[0]); top, bot = np.linspace(89.6, 85.5, 9), np.linspace(-85.5, -89.6, 9); h = np.concatenate([np.repeat(np.full((1, h.shape[1]), -3400.), 9, 0) * .6 + .4 * gauss(np.repeat(h[:1], 9, 0), (0, 40)), h, np.full((9, h.shape[1]), 2700.)]); la = np.concatenate([top, la, bot]); lo, LA = np.meshgrid(np.arange(-180, 180, .5), la); return h.astype(np.float32), lo, LA
    return geo('height', go)
_LV = {}
def level(k):
    """Height of the sea against today's, by latitude, for a spin k times as fast; the amount of water stays the same"""
    k = round(k, 3)
    if k not in _LV:
        h, lo, la = height(); w = np.cos(np.radians(la)); f = LOVE * 3 * (k * k - 1) * VEQ ** 2 / 2 / GRAV * (1 / 3 - np.sin(np.radians(la)) ** 2); V = (np.maximum(-h, 0) * w).sum(); a, b = -4e4, 4e4
        for _ in range(40): c = (a + b) / 2; a, b = (c, b) if (np.maximum(f + c - h, 0) * w).sum() < V else (a, c)
        _LV[k] = f + c
    return _LV[k]
def oceanm(): m = Mat('oceanm', rough=.16, attr=True); m.b.inputs['Coat Weight'].default_value = .35; m.b.inputs['Coat Roughness'].default_value = .08; m.bump(m.noise(9, 4, .7), .22, .012); return m.m
def groundm(): m = Mat('groundm', rough=.95, attr=True); m.b.inputs['Specular IOR Level'].default_value = .2; m.mul(m.ramp(m.noise(3, 5, .7), [(.32, (.82, .80, .78)), (.66, (1.12, 1.1, 1.08))])); m.bump(m.noise(26, 4, .7), .5, .014); return m.m
def earth(par, R=4, k=1, iced=1):
    """k = spin compared with today: the sea drains from both ends of the globe and piles up round the middle"""
    h, lo, la = height(); L = level(k); n, m = h.shape; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F_ = np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4); a, b = np.radians(lo), np.radians(la); U = np.stack([np.cos(b) * np.sin(a), -np.cos(b) * np.cos(a), np.sin(b)], 2)
    def col():
        c = biome(lo, la, h, 0)[0] * (1 + .12 * n2(lo, la, .5, 5))[..., None]; d = np.clip(-h / 5200, 0, 1)[..., None]; q = n2(lo, la, .35, 9)[..., None]; bed = np.array((.62, .50, .32)) * (1 - d ** .55) + np.array((.27, .185, .115)) * d ** .55; bed = bed * (1 + .16 * q); gy, gx = np.gradient(gauss(h, .7)); sh = np.clip(1 + (gx - gy)[..., None] / 1500, .6, 1.4); dep = (h <= 0) & (la > -84); return np.where(dep[..., None], bed * sh, c * np.clip(1 + (gx - gy)[..., None] / 2600, .75, 1.25)), n2(lo, la, .30, 12)
    c, nz = geo('earthcol', col); r = R * (1 + eh(h)); obj('ground', (U * r[..., None]).reshape(-1, 3), F_, mat('groundm', groundm), c.reshape(-1, 3), parent=par)
    dp = np.clip((L - h) / 3800, 0, 1)[..., None] ** .5; w = np.array((.030, .30, .36)) * (1 - dp) + np.array((.006, .045, .150)) * dp; ic = smooth(79.5, 82, la + 1.5 * nz) * iced * (1 - smooth(1.02, 1.15, k)); w = w * (1 - ic[..., None]) + np.array((.82, .87, .92)) * ic[..., None]; r = R * (1 + np.maximum(eh(L), -.12) + .0014 * ic); obj('oceanw', (U * r[..., None]).reshape(-1, 3), F_, mat('oceanm', oceanm), w.reshape(-1, 3), parent=par)
def clouds(par, R, a=.0, seed=3):
    """Weather: thin streaks and swirls that stand a little above the ground; a = how far the pattern has moved"""
    def go():
        lo, la = np.meshgrid(np.arange(-180, 180, .6), np.linspace(-84, 84, 281)); x, y = np.radians(lo), np.radians(la); U = np.stack([np.cos(y) * np.sin(x), -np.cos(y) * np.cos(x), np.sin(y)], 2); p = U.reshape(-1, 3); w = np.stack([noise3(p, 1.7, seed + i) for i in range(3)], 1); q = p + .42 * w + np.stack([0 * w[:, 0], 0 * w[:, 0], .9 * p[:, 2]], 1); n = (noise3(q, 2.3, seed + 5) + .55 * noise3(q, 5.2, seed + 6) + .32 * noise3(q, 11, seed + 7) + .18 * noise3(q, 23, seed + 8)).reshape(lo.shape); b = .20 * np.exp(-(la / 9) ** 2) + .22 * np.exp(-((np.abs(la) - 50) / 13) ** 2) - .26 * np.exp(-((np.abs(la) - 24) / 9) ** 2); return U, n / n.std() * .5 + b
    U, n = geo(('cloud', seed), go); T = n - .74; h, m = n.shape; i = np.arange(h * m).reshape(h, m); j = np.roll(i, -1, 1); F_ = np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1); ok = (T[:-1] > 0) | (T[1:] > 0) | (np.roll(T, -1, 1)[1:] > 0) | (np.roll(T, -1, 1)[:-1] > 0); r = R * (1.022 + .034 * np.sqrt(np.clip(T, 0, 1)) - .012 * (T <= 0)); f = F_[ok]; u, inv = np.unique(f, return_inverse=True); o = obj('cloudm', (U * r[..., None]).reshape(-1, 3)[u], inv.reshape(-1, 4), mat('cloudm', cloudm), parent=par); o.rotation_euler = (0, 0, a); return o
def cloudm(): m = Mat('cloudm', (.86, .87, .90), rough=1); m.b.inputs['Specular IOR Level'].default_value = .0; m.b.inputs['Subsurface Weight'].default_value = .3; m.b.inputs['Subsurface Radius'].default_value = (.05, .05, .06); m.bump(m.noise(10, 5, .7), .4, .02); return m.m
def space(r, c0=(.008, .015, .050), c1=(.0015, .003, .012), n=420, y=30, seed=5):
    back(r, c0, c1, z0=-16, z1=22, y=y + 1, e=1.0); q = np.random.RandomState(seed); v, f = ico(1, 1); p = np.stack([q.uniform(-24, 24, n), 0 * q.rand(n) + y, q.uniform(-24, 26, n)], 1); s = .015 + .06 * q.rand(n) ** 4; obj('stars', (v[None] * s[:, None, None] + p[:, None]).reshape(-1, 3), (f[None] + (np.arange(n) * len(v))[:, None, None]).reshape(-1, 3), mat('star', lambda: labm((1, .93, .82))), parent=r)
def sunlit(r, at=(-13, -11, 6), e=5.2, fill=.05):
    w = bpy.context.scene.world.node_tree.nodes['Background'].inputs; w[0].default_value = (.20, .32, .62, 1); w[1].default_value = fill; light('SUN', at, (0, 0, 0), e, (1, .93, .82), .02).parent = r
def moonball(par, R=1):
    def go():
        v, f = ico(1, 6); v = v / np.linalg.norm(v, axis=1)[:, None]; q = np.random.RandomState(11); d = np.zeros(len(v)); c = np.ones((len(v), 1)) * np.array((.40, .385, .36)); w = v + .045 * np.stack([noise3(v, 5, i) for i in range(3)], 1); w = w / np.linalg.norm(w, axis=1)[:, None]; pt = lambda lo, la: np.array((math.cos(math.radians(la)) * math.sin(math.radians(lo)), -math.cos(math.radians(la)) * math.cos(math.radians(lo)), math.sin(math.radians(la)))); an = lambda p, lo, la: np.degrees(np.arccos(np.clip(p @ pt(lo, la), -1, 1))); mr = np.zeros(len(v))
        for lo, la, s in ((-16, 33, 18), (17, 27, 11), (30, 8, 13), (59, 17, 7.5), (51, -6, 10.5), (35, -15, 5.5), (-16, -20, 10), (-39, -24, 6.5), (-55, 20, 13), (-50, 6, 13), (-57, 38, 8), (-22, -8, 9), (-34, 12, 10), (4, 3, 5), (-28, 56, 5), (-12, 58, 5), (4, 57, 5), (20, 56, 5), (34, 54, 4)): mr = np.maximum(mr, 1 - smooth(s * 1.22 - 2.2, s * 1.22 + 2.2, an(w, lo, la)))   # the seas of the near side, where they really are
        c = c * (1 - .60 * mr[:, None]); d -= .004 * mr
        for lo, la, s, L in ((-11, -43, 1.6, 26), (-20, 10, 1.9, 9), (-38, 8, 1.1, 7)): g_ = an(v, lo, la); e1 = unit(np.cross(pt(lo, la), (0, 0, 1))[None])[0]; e2 = np.cross(pt(lo, la), e1); th = np.arctan2(v @ e2, v @ e1); ray = np.clip(np.sin(th * 5 + 1) * np.sin(th * 13 + 2) + .15, 0, 1) * np.exp(-g_ / L) + np.exp(-(g_ / (s * 1.9)) ** 2); c = c * (1 + .75 * np.clip(ray, 0, 1))[:, None]   # Tycho, Copernicus, Kepler
        for i in range(620):
            u = unit(q.normal(0, 1, 3)[None])[0]; s = .016 + .10 * q.rand() ** 6; t = np.arccos(np.clip(v @ u, -1, 1)) / s; b = t < 2.6
            d[b] += s * (np.where(t[b] < 1, .26 * (t[b] ** 2 - 1) + .06, .06 * np.exp(-((t[b] - 1) / .35) ** 2)));
            if s > .05: c[b] *= (1 + .35 * np.exp(-(t[b] / 1.4) ** 2) * (q.rand() > .5))[:, None]
        return v * (1 + d + .004 * noise3(v, 9, 2))[:, None], f, c
    v, f, c = geo('moonball', go); return obj('moonball', v * R, f, mat('moonm', lambda: moonm()), c, parent=par)
def moonm(): m = Mat('moonm', rough=1, attr=True); m.b.inputs['Specular IOR Level'].default_value = .1; m.bump(m.noise(14, 5, .75), .35, .015); return m.m
def satellite(par, s=1):
    """A television satellite: gold foil box, two long solar wings, two dishes. The dishes look along -z"""
    g = empty(par); g.scale = (s,) * 3; G = mat('goldf', lambda: (lambda m: (m.bump(m.noise(5, 4, .8), .9, .06), m.m)[1])(Mat('goldf', (.85, .50, .12), rough=.24, metal=1))); W_ = mat('satw', lambda: Mat('satw', (.72, .72, .70), rough=.4).m); D = mat('satd', lambda: Mat('satd', (.10, .10, .11), rough=.45, metal=.6).m)
    v, f = block((.9, .9, 1.25), 3, 20, .05, .03); obj('box', v, f, G, parent=g); v, f = block((.94, .94, .16), 3, 8, .03, .01); obj('lid', v + (0, 0, -.62), f, W_, parent=g)
    def cell(): m = Mat('cell', (.010, .030, .13), rough=.16); m.b.inputs['Coat Weight'].default_value = 1; return m.m
    for s_ in (-1, 1):
        beam(g, (s_ * .45, 0, 0), (s_ * .95, 0, 0), .05, m=D, n=5)
        for i in range(3):
            v, f = block((1.14, .05, 1.0), 3, 6, .02, .0); obj('fr', v + (s_ * (1.55 + i * 1.22), .03, 0), f, W_, parent=g)
            for a in range(4):
                for b in range(3): v, f = block((.25, .03, .29), 1, 3, .01, 0); obj('cell', v + (s_ * (1.55 + i * 1.22) - .405 + a * .27, -.01, -.32 + b * .32), f, mat('cell', cell), parent=g)
        q = np.linspace(0, 1, 10); a_ = empty(g, (s_ * .62, -.1, -.78), (0, s_ * -16, 0)); v, f = lathe([(.001, .02)] + [(.46 * t, -.20 * t * t) for t in q[1:]] + [(.46, -.225)] + [(.46 * t, -.20 * t * t + .03) for t in q[::-1][:-1]], 36); obj('dish', np.array(v, float), f, W_, parent=a_); beam(a_, (0, 0, .0), (0, 0, -.42), .022, m=D, n=4); v, f = ico(.05, 2); obj('horn', v + (0, 0, -.42), f, D, parent=a_)
    beam(g, (0, 0, .6), (0, 0, .95), .03, m=D, n=4); return g
