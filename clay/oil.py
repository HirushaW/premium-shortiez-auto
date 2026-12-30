"""Oil paint for a rendered picture: layers of bristle strokes that follow the shapes, with thick paint that catches the light."""
import sys, numpy as np, cv2
from numba import njit
def brushes(w, L, n_ang=36, n_var=5, seed=0):
    """Stroke stamps: alpha and height, for every angle"""
    R = np.random.RandomState(seed + int(w * 10)); S = int(np.ceil(np.hypot(L, w))) + 3; S += 1 - S % 2; c = S // 2; y, x = np.mgrid[-c:c + 1, -c:c + 1].astype(np.float32); A = np.zeros((n_ang, n_var, S, S), np.float32); H = A.copy()
    for v in range(n_var):
        nb = max(4, int(w * 1.1)); br = cv2.resize(R.rand(1, nb).astype(np.float32), (256, 1), interpolation=cv2.INTER_CUBIC)[0]; st, en = R.rand(256) * .16, R.rand(256) * .30; st = cv2.GaussianBlur(st[None].astype(np.float32), (0, 0), 6)[0] * 1.6; en = cv2.GaussianBlur(en[None].astype(np.float32), (0, 0), 5)[0] * 1.6; bow = R.normal(0, .10)
        for a in range(n_ang):
            t = np.pi * a / n_ang; u = (x * np.cos(t) + y * np.sin(t)) / L + .5; q = (-x * np.sin(t) + y * np.cos(t)) / w + .5 + bow * ((u - .5) ** 2 * 4 - .4); k = np.clip(q * 255, 0, 255).astype(int); ed = np.clip(np.minimum(q, 1 - q) * w * .9, 0, 1); al = ed * np.clip((u - st[k]) * L * .5, 0, 1) * np.clip((1 - en[k] - u) * L * .35, 0, 1)
            A[a, v] = al * (.80 + .20 * (br[k] > .25)); H[a, v] = al * (.35 + .65 * br[k] + .55 * np.exp(-(np.minimum(q, 1 - q) * w / 1.2) ** 2) + .4 * np.exp(-((1 - en[k] - u) * L / (w * .35 + 1)) ** 2))
    return A, H
@njit(cache=True, fastmath=True)
def stamp(C, Z, X, Y, Q, V, K, A, H, op, hz):
    h, w, _ = C.shape; S = A.shape[2]; c = S // 2
    for i in range(len(X)):
        a, v = Q[i], V[i]; x0, y0 = X[i] - c, Y[i] - c; k0, k1, k2 = K[i, 0], K[i, 1], K[i, 2]
        for j in range(max(0, -y0), min(S, h - y0)):
            for m in range(max(0, -x0), min(S, w - x0)):
                al = A[a, v, j, m] * op
                if al > .004:
                    y, x = y0 + j, x0 + m; hh = H[a, v, j, m]; f = .93 + .14 * hh; C[y, x, 0] += (k0 * f - C[y, x, 0]) * al; C[y, x, 1] += (k1 * f - C[y, x, 1]) * al; C[y, x, 2] += (k2 * f - C[y, x, 2]) * al; Z[y, x] += (hh * hz - Z[y, x]) * al
_B = {}
def paint(im, seed=1, detail=None, sizes=((46, 3.0), (24, 3.4), (12, 3.6), (6.5, 3.6), (3.6, 3.2)), light=.55, sc=1.0, canvas=.5):
    """im: uint8 RGB. detail: 0..1 map, where finer strokes are wanted (faces, hands, text)"""
    ref = im.astype(np.float32) / 255; h, w, _ = ref.shape; R = np.random.RandomState(seed); hsv = cv2.cvtColor(ref, cv2.COLOR_RGB2HSV); hsv[..., 1] = np.clip(hsv[..., 1] * 1.12, 0, 1); ref = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB); g = cv2.cvtColor(ref, cv2.COLOR_RGB2LAB); C = cv2.GaussianBlur(ref, (0, 0), 30 * sc) * .9; Z = np.zeros((h, w), np.float32)
    J = [0, 0, 0]
    for ch, m in ((0, 1.), (1, 1.4), (2, 1.4)): s = cv2.GaussianBlur(g[..., ch], (0, 0), 1.6 * sc); gx = cv2.Sobel(s, cv2.CV_32F, 1, 0); gy = cv2.Sobel(s, cv2.CV_32F, 0, 1); J[0] += m * gx * gx; J[1] += m * gx * gy; J[2] += m * gy * gy
    low = cv2.GaussianBlur(R.rand(h // 40 + 2, w // 40 + 2).astype(np.float32), (0, 0), 1.5); low = cv2.resize(low, (w, h), interpolation=cv2.INTER_CUBIC); low = (low - low.mean()) / (low.std() + 1e-6)
    for li, (bw, lr) in enumerate(sizes):
        bw = bw * sc; L = bw * lr; key = (round(bw, 2), lr)
        if key not in _B: _B[key] = brushes(bw, L)
        A, H = _B[key]; sg = max(1.5, bw * .42); j = [cv2.GaussianBlur(x, (0, 0), sg * 1.3) for x in J]; coh = np.sqrt((j[0] - j[2]) ** 2 + 4 * j[1] ** 2); th = .5 * np.arctan2(2 * j[1], j[0] - j[2]) + np.pi / 2; b = cv2.GaussianBlur(ref, (0, 0), max(.6, bw * .22))
        sp = bw * (.62 if li == 0 else .58); gy, gx = np.mgrid[0:h + sp:sp, 0:w + sp:sp]; X = (gx + R.uniform(-.5, .5, gx.shape) * sp).ravel(); Y = (gy + R.uniform(-.5, .5, gx.shape) * sp).ravel(); o = R.permutation(len(X)); X = np.clip(X[o], 0, w - 1).astype(int); Y = np.clip(Y[o], 0, h - 1).astype(int); n1, n2 = R.normal(0, 1, (2, len(X))); V = R.randint(0, A.shape[1], len(X)); cj = R.normal(0, 1, (len(X), 3)); u_ = R.rand(len(X))
        if li:
            e = np.abs(cv2.GaussianBlur(C, (0, 0), bw * .18) - ref).sum(2); e = cv2.GaussianBlur(e, (0, 0), bw * .45); lim = (.0, .07, .085, .10, .10)[li]
            if detail is not None: e = e * (1 + 1.8 * detail); 
            keep = e[Y, X] > lim * (.7 + .6 * u_)
            if li == 1: keep |= u_ > .35
            X, Y, n1, n2, V, cj = X[keep], Y[keep], n1[keep], n2[keep], V[keep], cj[keep]
        t = th[Y, X]; free = 1 / (1 + (coh[Y, X] * (3 + bw * .5)) ** 1); t = t + free * (low[Y, X] * .7) + n1 * .10; Q = np.round(t / np.pi * A.shape[0]).astype(int) % A.shape[0]
        amp = (.030, .024, .016, .009, .005)[li]; K = np.clip(b[Y, X] * (1 + n2[:, None] * amp * 1.4) + cj * amp * .7, 0, 1).astype(np.float32); stamp(C, Z, X, Y, Q, V, K, A, H, (1., .92, .92, .94, .95)[li], (1., .85, .75, .6, .45)[li])
    Z = cv2.GaussianBlur(Z, (0, 0), .7 * sc); zx = cv2.Sobel(Z, cv2.CV_32F, 1, 0) * .25; zy = cv2.Sobel(Z, cv2.CV_32F, 0, 1) * .25; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cv_ = (np.sin(xx * 2.1 / sc) * np.sin(yy * 2.1 / sc)) * .035 * canvas
    sh = (zx * .75 + zy * .95); lum = C @ np.array([.3, .59, .11], np.float32); out = C * (1 + light * np.clip(sh, -.55, .75))[..., None] + (np.clip(sh - .10, 0, .6) ** 1.3 * light * .35 * (.25 + lum))[..., None] + (cv_ * (.4 + lum))[..., None]
    return (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    import time
    for p, q in zip(sys.argv[1::2], sys.argv[2::2]):
        im = cv2.imread(p)[..., ::-1]; t = time.time(); o = paint(im, sc=im.shape[1] / 864); print(q, round(time.time() - t, 1), 's'); cv2.imwrite(q, o[..., ::-1], [1, 94])
