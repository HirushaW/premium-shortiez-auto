"""Embroidered folk art: a rendered 3D picture becomes silk stitches on dark cloth. The threads are laid in the shapes' own coordinates (pass 'thr'), so they move with a wing or a face instead of swimming over it; a couched cord follows every outline, taken from depth, folds and object numbers."""
import os, numpy as np, cv2
from neon import exr, rgb, G, mag
_T = {}
CORD = np.float32((.93, .70, .34)); NIGHTC = np.float32((.075, .045, .125))
def hsh(a, b=0., c=0.): q = np.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return q - np.floor(q)
def cloth(h, w):
    """Woven ground and the stitched border, the same all through the film"""
    if (h, w) in _T: return _T[h, w]
    s = w / 864; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); p = 3.4 * s; i, j = np.floor(xx / p), np.floor(yy / p); fx, fy = np.abs(np.sin(np.pi * xx / p)), np.abs(np.sin(np.pi * yy / p)); over = ((i + j) % 2) < 1; R = np.random.RandomState(4)
    w1 = R.rand(int(w / p) + 2)[i.astype(int)] - .5; w2 = R.rand(int(h / p) + 2)[j.astype(int)] - .5; sl = cv2.resize(cv2.GaussianBlur(R.rand(40, 24).astype(np.float32), (0, 0), 1.2), (w, h), interpolation=cv2.INTER_CUBIC); sl = (sl - sl.mean()) / sl.std()
    wv = np.where(over, .80 + .32 * fx ** .6 + .16 * w1, .74 + .32 * fy ** .6 + .16 * w2) + .035 * sl
    # border: a cord, and a row of small lozenges and stitches inside it
    d = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) / s; al = np.where(np.minimum(xx, w - 1 - xx) < np.minimum(yy, h - 1 - yy), np.abs(yy - h / 2), np.abs(xx - w / 2)) / s
    rope = np.clip(1.2 - np.abs(d - 11) / 3.4, 0, 1) * (.72 + .28 * np.sin((al + d) * 1.15)); a = al % 30 - 15; loz = np.clip((6.2 - np.abs(a) - np.abs(d - 23)) / 1.6 + .5, 0, 1); tick = np.clip(2.2 - np.abs(np.abs(a) - 15) * 1.0, 0, 1) * np.clip((4.5 - np.abs(d - 23)) / 1.5, 0, 1)
    out = np.clip((8 - d) / 1.5, 0, 1); _T[h, w] = r = tuple(q.astype(np.float32) for q in (wv, rope, loz * (.75 + .25 * np.sin(a * 2.4)), tick, out)); return r
def folk(C, A, N, Z, E, T, I, M=None, focal=1.0, sat=1.28, thr=5.6, cord=1., fog=None, seed=0, line=1., border=1, tone=1., skin=1.25):
    """C light, A own colour, N normal, Z distance, E emission, T stitch coordinates, I object number, M kind (1 skin 2 hair 5 smooth light). Linear in, uint8 RGB out"""
    h, w = Z.shape; sc = w / 864; sky = Z > 9000; lw = np.float32([.3, .59, .11]); em = E.max(-1) > .004; C = np.maximum(C - E, 0); la = A @ lw; I = np.round(I); M = 0 * Z if M is None else np.round(M); sk = G((M == 1).astype(np.float32), .8 * sc); hr = G((M == 2).astype(np.float32), .8 * sc)
    # light: soft, but in clear steps, as threads of a few shades give it
    sh = (C @ lw) / (la + .012) * tone; sh = cv2.bilateralFilter(np.clip(np.where(em | sky, 1, sh), 0, 3).astype(np.float32), 0, .25, 2.4 * sc)
    # stitches: 'across' counts the threads, 'along' the length of a stitch
    at = T[..., 2] < -400; a_ = I * 2.399; ca, sa = np.cos(.35 * np.sin(a_)), np.sin(.35 * np.sin(a_)); x, y, z = T[..., 0], T[..., 1], T[..., 2]; u = np.where(at, x, z * ca + (x + .35 * y) * sa); v = np.where(at, y, x * ca + .8 * y - z * sa)
    pxu = focal * w / np.clip(Z, .3, 9000); lv = np.log2(np.clip(pxu / (thr * sc), 1e-4, 1e5)) + .25 * sk; l0 = np.floor(lv); k = lv - l0; k = np.clip((k - .5) / .30 + .5, 0, 1); tex = 0; hi = 0; du = np.hypot(cv2.Sobel(u.astype(np.float32), cv2.CV_32F, 1, 0), cv2.Sobel(u.astype(np.float32), cv2.CV_32F, 0, 1)) / 8
    for l, wt in ((l0, 1 - k), (l0 + 1, k)):
        f = np.exp2(l); q = u * f; n = np.floor(q); r = q - n; ln = 9.0 + 5 * hsh(n, 3); b = v * f / ln + hsh(n, I); m = np.floor(b); e = b - m; pr = np.sqrt(np.clip(1 - (2 * r - 1) ** 2, 0, 1)); end = np.clip(np.minimum(e, 1 - e) * ln / 1.3, 0, 1); ok = np.clip((.42 - du * f) / .20, 0, 1)
        g = (.50 + .62 * pr) * (.66 + .34 * end) + .13 * (hsh(n, m, I) - .5); g = 1 + (g - 1) * ok; tex = tex + wt * g; hi = hi + wt * ok * np.clip(1 - np.abs(r - .38) / .22, 0, 1) * np.clip(1 - np.abs(e - .5) / .34, 0, 1)
    am = np.where(em, np.where(Z > 100, .16, .50), 1) * (1 - .74 * sk) * (1 - .55 * hr) * (~sky); tex = 1 + (tex - 1) * am
    st = lambda a, b: np.clip((sh - a) / (b - a), 0, 1); t = .30 * st(.05, .16) + .34 * st(.20, .34) + .24 * st(.46, .66) + .12 * st(.85, 1.15); t = np.maximum(t, .58 * sk + .42 * sk * t)
    c = np.clip(A * (1 + (skin - 1) * sk)[..., None], 0, 1) ** (1 / 2.2); g = c @ lw; c = np.clip(g[..., None] + (c - g[..., None]) * sat, 0, 1); dk = c * np.float32((.34, .27, .46)) + NIGHTC * .55; c = dk + (c * 1.06 - dk) * t[..., None]
    e = np.clip(E, 0, 1.6) ** (1 / 2.2); c = np.where(em[..., None], e, c); wv, rope, loz, tick, out = cloth(h, w); bg = np.clip(C, 0, 1) ** (1 / 2.2); c = np.where(sky[..., None] & ~em[..., None], bg, c)
    if fog: f_ = (np.clip((Z - fog[1]) / (fog[2] - fog[1]), 0, 1) * fog[3] * (~em) * (~sky))[..., None]; c = c + (np.float32(fog[0]) - c) * f_
    c = c * tex[..., None] + (hi * (.05 + .13 * np.clip(sh - .35, 0, 1)) * am)[..., None] * (c + .25)
    gl = G((em & (Z < 130)).astype(np.float32)[..., None] * c, 13 * sc); c = 1 - (1 - np.clip(c, 0, 1)) * (1 - .38 * gl * (~em)[..., None])   # bright silk throws a little light on the cloth
    far = Z > 120; c = np.where((far | sky)[..., None], c * wv[..., None], c)
    # outlines: a dark groove and a cord in a lighter thread of the same colour
    L = np.log(np.clip(Z, .5, 200)); s = 1.0 * sc; dz = np.minimum(mag(L, s), np.abs(cv2.Laplacian(G(L, s), cv2.CV_32F)) * 4 * s); Id = I.astype(np.float32); ei = (cv2.dilate(Id, np.ones((3, 3), np.uint8)) != cv2.erode(Id, np.ones((3, 3), np.uint8))).astype(np.float32) * np.clip((mag(L, s) - .0006) / .002, 0, 1)
    near = np.clip(1.25 - Z / 90, 0, 1); near = cv2.dilate(near.astype(np.float32), np.ones((5, 5), np.uint8)); nh = cv2.dilate(hr, np.ones((3, 3), np.uint8)); e1 = np.clip((dz - .010) / .030, 0, 1) * (1 - .85 * nh); e1 = e1 * (1 - np.clip(G(cv2.dilate((em & (Z < 125)).astype(np.float32), np.ones((3, 3), np.uint8)), 1.2 * sc) * 1.6, 0, 1)); r1 = lambda q: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(1, int(round(q * sc))) | 1,) * 2)
    e2 = np.clip((mag(N, s) - .20 - .22 * sk) / .22, 0, 1) * (~em) * (1 - hr) * (1 - .3 * sk); al = A / (la[..., None] + .02) * .40; e3 = np.clip((mag(np.concatenate([al, np.log(la + .03)[..., None] * .5], -1), s) - .13) / .16, 0, 1) * (~em) * (1 - hr)
    fold = np.clip(G(np.maximum(e2, .7 * e3).astype(np.float32), .6 * sc) * 1.3, 0, 1) * near * line * .62; c = c * (1 - fold[..., None]) + (c * .30 + NIGHTC * .35) * fold[..., None]
    si = G(cv2.dilate(e1.astype(np.float32), r1(2.0)), .75 * sc) * near; gr = G(cv2.dilate(e1.astype(np.float32), r1(5.0)), 1.2 * sc) * near; loc = cv2.dilate(np.where((sky | em)[..., None], 0, np.clip(A, 0, 1) ** (1 / 2.2)).astype(np.float32), r1(4.0)); loc = G(loc, 1.5 * sc)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); tw = .82 + .18 * np.sin((xx * .8 + yy) / sc * 1.25); cc = (loc * .72 + CORD * .36) * tw[..., None]; ho = np.clip((si - .30) / .38, 0, 1) * cord; gr = np.clip(gr * 1.1, 0, 1) * line
    c = c * (1 - .72 * gr[..., None]) + NIGHTC * .45 * gr[..., None]; c = c * (1 - ho[..., None]) + np.clip(cc, 0, 1) * (.70 + .42 * np.clip((si - .45) / .5, 0, 1))[..., None] * ho[..., None]
    if border: c = c * (1 - .80 * np.clip(loz + tick, 0, 1)[..., None]) + (np.float32((.88, .26, .20)) * loz[..., None] + CORD * tick[..., None]) * .85; c = c * (1 - np.clip(rope * 1.6, 0, 1)[..., None]) + CORD * rope[..., None]; c = c * (1 - out[..., None]) + NIGHTC * .5 * out[..., None]
    return (np.clip(c, 0, 1) * 255 + .5).astype(np.uint8)
def file(p, out, focal=1., **k):
    d = exr(p); C, A, E, N, Z = rgb(d['Combined']), rgb(d['Diffuse Color']), rgb(d['Emission']) if 'Emission' in d else 0 * rgb(d['Combined']), rgb(d['Normal'], 'XYZ'), list(d['Depth'].values())[0]
    T = rgb(d['thr']); o = d.get('Object Index') or d.get('IndexOB'); m = d.get('Material Index') or d.get('IndexMA'); one = lambda q: list(q.values())[0]; cv2.imwrite(out, folk(C, A, N, Z, E, T, one(o), one(m), focal, **k)[..., ::-1], [1, 95])
