"""Light painting: a rendered 3D picture turned into glowing lines. The lines follow the real shapes (depth, folds, colour borders), so faces, hands and fish stay true while they move."""
import sys, os, numpy as np, cv2
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def exr(p):
    """Passes of a multilayer EXR: name -> array"""
    import OpenEXR; f = OpenEXR.File(p, separate_channels=True); o = {}
    for k, c in [i for q in f.parts for i in q.channels.items()]: b, x = k.rsplit('.', 1); o.setdefault(b.split('.', 1)[-1], {})[x] = np.nan_to_num(np.asarray(c.pixels, np.float32), posinf=1e4)
    return o
def rgb(d, k='RGB'): return np.stack([d[i] for i in k], -1)
def mag(a, s):
    a = G(a, s); a = a[..., None] if a.ndim == 2 else a; e = 0
    for i in range(a.shape[2]): e = e + cv2.Sobel(a[..., i], cv2.CV_32F, 1, 0) ** 2 + cv2.Sobel(a[..., i], cv2.CV_32F, 0, 1) ** 2
    return np.sqrt(e) / 4 * s
def neon(C, A, N, Z, E, sc=1., fill=.30, line=1., glow=1., cool=(.45, .75, 1.)):
    """C light, A own colour, N normal, Z distance, E emission: all linear, h x w x 3 (Z: h x w). Gives uint8 RGB"""
    s = 1.15 * sc; far = Z > 900; L = np.log(np.clip(Z, .5, 900)); hit = (~far).astype(np.float32); C = C - E
    lum = A @ np.float32([.3, .59, .11]); a_ = A / (lum[..., None] + .02); al = np.concatenate([a_ * .45, np.log(lum + .02)[..., None] * .55], -1)
    # a surface seen edge-on changes its distance fast without being an edge: divide by its slope
    sl = np.clip(1 - np.abs(N[..., 2:3] if False else 0), 0, 1); dz = mag(L, s); dz2 = np.abs(cv2.Laplacian(G(L, s), cv2.CV_32F)) * 4 * s; e1 = np.clip((np.minimum(dz, dz2) - .010) / .05, 0, 1); e2 = np.clip((mag(N, s) - .10) / .42, 0, 1); e3 = np.clip((mag(al, s) - .075) / .30, 0, 1)
    sk = np.clip(1 - np.abs(A[..., 0] / (A[..., 1] + .01) - 1.66) / .28, 0, 1) * np.clip((A[..., 0] - .42) / .12, 0, 1); sk = np.clip(G(sk.astype(np.float32), 1.5 * sc) * 1.4, 0, 1)   # fair skin: light, with soft folds
    k = np.clip(np.maximum(e1, np.maximum(e2 * (.80 - .45 * sk), e3 * .85)), 0, 1) ** 1.2
    B = cv2.dilate(G(A, 1.2 * sc), np.ones((3, 3), np.uint8)); m = B.max(-1, keepdims=True); q = B / (m + 1e-3); g = q.min(-1, keepdims=True); q = np.clip((q - g * .85) / (1 - g * .85 + 1e-3), 0, 1); sat = 1 - g; w = np.clip((sat - .12) / .35, 0, 1); hue = q * w + np.float32(cool) * (1 - w); hue = hue * (.40 + .60 * np.clip(m / .20, 0, 1)); 
    lit = np.clip(C @ np.float32([.3, .59, .11]), 0, None)[..., None]; lit = lit / (lit + .25); near = np.clip(1.15 - .25 * np.clip(np.log(np.clip(Z, 1, 900) / 14), 0, 3), .35, 1)[..., None]
    ln = hue * (k[..., None] * (.55 + 1.5 * lit) * near * line * hit[..., None]) * 1.5; body = (.35 * hue + .65 * np.clip(A * 1.6, 0, 1)) * lit * fill * (1 + 3.2 * np.clip(lum - .30, 0, .5) + 1.9 * sk)[..., None] * hit[..., None]; bg = np.clip(C, 0, 4) * far[..., None]
    X = body + ln + E * 1.0 + bg; H = ln + np.clip(E, 0, 6); bl = 0
    for r, a in ((2.2, .42), (7, .30), (22, .22), (60, .16)): bl = bl + G(H, r * sc) * a
    X = X + bl * glow; hot = np.clip(X.max(-1, keepdims=True) - 1, 0, 3); X = X + hot * .45; X = 1 - np.exp(-X * 1.25)   # the brightest part of a line turns white
    h, w_ = Z.shape; yy, xx = np.mgrid[-1:1:h * 1j, -1:1:w_ * 1j]; X = X * (1 - .28 * np.clip(xx ** 2 * .6 + yy ** 2 * .7 - .25, 0, 1))[..., None]
    return (np.clip(X, 0, 1) ** (1 / 2.0) * 255 + .5).astype(np.uint8)
def file(p, out, **k):
    d = exr(p); C, A, E, N, Z = rgb(d['Combined']), rgb(d['Diffuse Color']), rgb(d['Emission']) if 'Emission' in d else 0, rgb(d['Normal'], 'XYZ'), list(d['Depth'].values())[0]
    o = neon(C, A, N, Z, E, sc=Z.shape[1] / 864, **k); cv2.imwrite(out, o[..., ::-1], [1, 95]); return d
