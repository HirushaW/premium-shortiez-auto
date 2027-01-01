"""Woodblock print: a rendered 3D picture becomes flat printed colours in three tones, a carved ink line round every shape, printed gradients in the sky, the grain of the block and a paper edge. Uses the shapes behind the picture (depth, folds, own colours), so faces and hands stay true while they move."""
import sys, os, numpy as np, cv2
from neon import exr, rgb, G, mag
INK = np.float32((.060, .068, .120)); PAPER = np.float32((.955, .905, .790)); _T = {}
def tex(h, w):
    if (h, w) in _T: return _T[h, w]
    R = np.random.RandomState(5); s = w / 864; n = lambda a, b: (lambda q: (q - q.mean()) / q.std())(cv2.resize(cv2.GaussianBlur(R.rand(a, b).astype(np.float32), (0, 0), 1), (w, h), interpolation=cv2.INTER_CUBIC))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); q = xx / s + 26 * n(7, 5) + 5 * n(40, 12); grain = np.sin(q * .55) * .5 + np.sin(q * .21 + 1) * .4 + .7 * n(h // 60 + 2, w // 2); fib = .6 * n(h // 2, w // 2) + .5 * n(h // 9, w // 9)
    # the print's edge, a little uneven, and the paper round it
    m = 26 * s; d = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) - m + 1.6 * s * n(60, 34) * .7; _T[h, w] = r = grain, fib, np.clip(d / (1.2 * s) + .5, 0, 1), np.clip(1.25 - np.abs(d - 3.0 * s) / (1.5 * s), 0, 1); return r
def wood(C, A, N, Z, E, seed=0, line=1., edge=1, tone=1., far=130., inkk=1., fog=None, sat=1.10, fold=1., M=None, skin=1.35):
    """C light, A own colour, N normal, Z distance, E emission: all linear. Gives uint8 RGB"""
    h, w = Z.shape; sc = w / 864; s = 1.05 * sc; sky = Z > 9000; L = np.log(np.clip(Z, .5, 9000)); em = E.max(-1) > .004; lw = np.float32([.3, .59, .11]); C = np.maximum(C - E, 0)
    la = A @ lw; sh = (C @ lw) / (la + .012) * tone; sh = np.where(em | sky, 1.2, sh); sh = cv2.bilateralFilter(np.clip(sh, 0, 3).astype(np.float32), 0, .30, 2.6 * sc); grain, fib, inn, key = tex(h, w)
    q = sh + .016 * grain; st = lambda a, b: np.clip((q - a) / (b - a) + .5, 0, 1); t = .0 + st(.21, .245) * .52 + st(.62, .66) * .48    # three printed tones
    sk = np.zeros((h, w), np.float32) if M is None else G((np.abs(M - 1) < .3).astype(np.float32), .8 * sc); cl = lambda i: 0 * sk if M is None else G((np.abs(M - i) < .3).astype(np.float32), .8 * sc); hr, lf, no, wh = cl(2), cl(3), cl(4), cl(5); t = np.maximum(t, wh * .70); no = np.clip(cv2.dilate(no, np.ones((int(5 * sc) | 1,) * 2, np.uint8)), 0, 1); hr = np.maximum(hr, no); t = t + (.55 - .55 * np.clip(t, 0, .55) / .55) * sk * .55; A_ = A * (1 + (skin - 1) * sk)[..., None]   # skin: a lighter shade tone
    c = np.clip(A_, 0, 1) ** (1 / 2.2); c = np.clip(c * 1.06 + .02, 0, 1); g = c @ lw; c = np.clip(g[..., None] + (c - g[..., None]) * sat, 0, 1)
    dk = c * np.float32((.40, .44, .60)) + INK * .30; c = dk + (c - dk) * t[..., None]; e = np.clip(E, 0, 1.4) ** (1 / 2.2); c = np.where((em | sky)[..., None], np.where(sky[..., None] & ~em[..., None], np.clip(C, 0, 1) ** (1 / 2.2), e), c)
    if fog: f_ = (np.clip((Z - fog[1]) / (fog[2] - fog[1]), 0, 1) * fog[3] * (~em) * (~sky))[..., None]; c = c + (np.float32(fog[0]) - c) * f_   # far things fade into the colour of the air
    P_ = c * PAPER / PAPER.max() * (1 + .018 * grain + .012 * fib)[..., None] + (.010 * np.clip(fib, 0, 3) * (1 - c.max(-1)))[..., None]; P_ = P_ + (PAPER * .028) * np.clip(grain - 1.0, 0, 1)[..., None] * (1 - c.max(-1, keepdims=True))   # the block shows through in dark flat colour
    dz = mag(L, s); d2 = np.abs(cv2.Laplacian(G(L, s), cv2.CV_32F)) * 4 * s; near = np.clip(1.15 - Z / far, .0, 1)
    e1 = np.clip((np.minimum(dz, d2) - .012) / .030, 0, 1); al = np.concatenate([A / (la[..., None] + .02) * .40, np.log(la + .03)[..., None] * .5], -1); e2 = np.clip((mag(N, s) - .17 - .20 * sk) / .22, 0, 1) * (~em) * fold * (1 - .45 * sk) * (1 - hr) * (1 - .8 * lf) * (1 - .45 * wh); e3 = np.clip((mag(al, s) - .11) / .16, 0, 1) * (~em) * (1 - .5 * hr) * (1 - lf)
    e1 = e1 * (1 - .75 * hr) * (1 - no) * (1 - .35 * sk) * (1 - np.clip(G(cv2.dilate((em & (Z < 100)).astype(np.float32), np.ones((3, 3), np.uint8)), 1.0 * sc) * 1.6, 0, 1)) * (~em)
    sil = cv2.dilate(G(e1, .5 * sc), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(1, int(round(2.6 * sc))) | 1,) * 2)); k = np.maximum(sil, np.maximum(e2 * .80, e3 * .72)) * np.where(sky, 1, near) * line; k = G(k.astype(np.float32), .55 * sc); k = np.clip((k - .20) / .42, 0, 1) * (.96 - .05 * np.clip(grain, 0, 2))
    P_ = P_ * (1 - (k * inkk)[..., None]) + INK * (k * inkk)[..., None]
    if edge: P_ = P_ * (1 - key[..., None] * .9) + INK * key[..., None] * .9; P_ = P_ * inn[..., None] + (PAPER * (1 + .012 * fib[..., None])) * (1 - inn[..., None])
    return (np.clip(P_, 0, 1) * 255 + .5).astype(np.uint8)
def file(p, out, **k):
    d = exr(p); C, A, E, N, Z = rgb(d['Combined']), rgb(d['Diffuse Color']), rgb(d['Emission']) if 'Emission' in d else 0 * rgb(d['Combined']), rgb(d['Normal'], 'XYZ'), list(d['Depth'].values())[0]
    m = d.get('Material Index') or d.get('IndexMA'); cv2.imwrite(out, wood(C, A, N, Z, E, M=list(m.values())[0] if m else None, **k)[..., ::-1], [1, 95])
