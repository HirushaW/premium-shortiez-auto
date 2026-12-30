# dayfix.py <frames> <from> <to>: in a day-by-day time lapse, turn one-picture nights (a flash) into a soft blend of the days around them
import sys, os, shutil, numpy as np; from PIL import Image
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); P = lambda i: f'{d}/f_{i:05d}.jpg'; os.makedirs(d + '/orig', exist_ok=True)
I = [i for i in range(a, b)]; src = {i: (d + '/orig/f_%05d.jpg' % i if os.path.exists(d + '/orig/f_%05d.jpg' % i) else P(i)) for i in I}
m = np.array([np.asarray(Image.open(src[i]).convert('L').resize((108, 192)))[90:].mean() for i in I]); med = np.array([np.median(m[max(0, k - 9):k + 10]) for k in range(len(m))]); bad = m < med - 2.0; print([(i, round(float(x - y), 1)) for i, x, y, q in zip(I, m, med, bad) if q])
for k, i in enumerate(I):
    if not bad[k] or k == 0 or k == len(I) - 1: continue
    lo = k; hi = k
    while lo > 0 and bad[lo]: lo -= 1
    while hi < len(I) - 1 and bad[hi]: hi += 1
    if not os.path.exists(d + '/orig/' + os.path.basename(P(i))): shutil.copy(P(i), d + '/orig/')
    w = (k - lo) / (hi - lo); x = np.asarray(Image.open(src[I[lo]]), float) * (1 - w) + np.asarray(Image.open(src[I[hi]]), float) * w; Image.fromarray(x.round().astype('uint8')).save(P(i), quality=95)
