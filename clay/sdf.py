"""Clay as smooth distance fields: shapes that melt into each other, turned into a mesh. Units: 1 = half a head."""
import numpy as np
from skimage.measure import marching_cubes
F = np.float32
class Field:
    """Evaluates on a grid between lo and hi with step h; shapes are added one after the other."""
    def __init__(s, lo, hi, h):
        s.lo, s.h = np.array(lo, F), h
        ax = [np.arange(a, b + h, h, dtype=F) for a, b in zip(lo, hi)]
        s.x, s.y, s.z = ax[0][:, None, None], ax[1][None, :, None], ax[2][None, None, :]
        s.d = np.full([len(a) for a in ax], 9, F); s.c = np.zeros(s.d.shape + (3,), F); s.has = False
    def ell(s, p, r):
        X, Y, Z = (s.x - p[0]) / r[0], (s.y - p[1]) / r[1], (s.z - p[2]) / r[2]
        k = np.sqrt(X * X + Y * Y + Z * Z); return ((k - 1) * min(r)).astype(F)
    def rell(s, p, r, R):   # ellipsoid turned by matrix R (columns = its own axes)
        X, Y, Z = s.x - p[0], s.y - p[1], s.z - p[2]; q = 0
        for i in range(3): q = q + ((X * R[0][i] + Y * R[1][i] + Z * R[2][i]) / r[i]) ** 2
        return ((np.sqrt(q) - 1) * min(r)).astype(F)
    def cap(s, a, b, ra, rb=None):   # a cone-shaped sausage
        rb = ra if rb is None else rb; a, b = np.array(a, F), np.array(b, F); v = b - a; L = float(v @ v) or 1e-6
        X, Y, Z = s.x - a[0], s.y - a[1], s.z - a[2]
        t = np.clip((X * v[0] + Y * v[1] + Z * v[2]) / L, 0, 1)
        return (np.sqrt((X - t * v[0]) ** 2 + (Y - t * v[1]) ** 2 + (Z - t * v[2]) ** 2) - (ra + (rb - ra) * t)).astype(F)
    def path(s, pts, rs):
        d = None
        for i in range(len(pts) - 1):
            q = s.cap(pts[i], pts[i + 1], rs[i], rs[i + 1]); d = q if d is None else np.minimum(d, q)
        return d
    def plane(s, p, n):
        n = np.array(n, F); n = n / np.linalg.norm(n); return (s.x - p[0]) * n[0] + (s.y - p[1]) * n[1] + (s.z - p[2]) * n[2]
    def add(s, d, k=.1, c=None):
        t = np.clip(.5 + .5 * (s.d - d) / k, 0, 1)
        s.d = s.d * (1 - t) + d * t - k * t * (1 - t)
        if c is not None: s.c += (np.array(c, F) - s.c) * t[..., None] if s.has else 0; s.c = s.c if s.has else np.broadcast_to(np.array(c, F), s.c.shape).copy(); s.has = True
        return s
    def cut(s, d, k=.05, c=None):
        t = np.clip(.5 - .5 * (s.d + d) / k, 0, 1)
        s.d = s.d * (1 - t) - d * t + k * t * (1 - t)
        if c is not None: s.c += (np.array(c, F) - s.c) * t[..., None]
        return s
    def tint(s, d, c, soft=.15, amt=1):   # colour only, no shape
        t = np.clip(.5 - d / soft, 0, 1) * amt; s.c += (np.array(c, F) - s.c) * t[..., None]; return s
    def mesh(s, smooth=0):
        from scipy.ndimage import map_coordinates, gaussian_filter
        d = gaussian_filter(s.d, smooth) if smooth else s.d
        v, f, n, _ = marching_cubes(d, 0)
        c = np.stack([map_coordinates(s.c[..., i], v.T, order=1) for i in range(3)], 1)
        return v * s.h + s.lo, f[:, ::-1], c
def smin(a, b, k): t = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - t) + a * t - k * t * (1 - t)
def smax(a, b, k): return -smin(-a, -b, k)
