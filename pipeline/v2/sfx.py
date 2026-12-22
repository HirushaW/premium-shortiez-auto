"""Sound effects and score made in code: no samples, no licences."""
import numpy as np
SR = 24000
def _t(d): return np.arange(int(d * SR)) / SR
def _noise(n, seed): return np.random.default_rng(seed).standard_normal(n).astype(np.float32)
def _band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); F *= 1 / (1 + (f / hi) ** 6) * (1 - 1 / (1 + (f / max(lo, 1)) ** 6)); return np.fft.irfft(F, len(x))
def _n(x): return (x / (np.abs(x).max() + 1e-9)).astype(np.float32)

def rumble(seed=1, d=4, rise=.6):
    t = _t(d); x = _band(_noise(len(t), seed), 25, 130) * (1 + .5 * np.sin(2 * np.pi * 3.1 * t)); return _n(x * np.minimum(1, t / (d * rise)) ** 1.5 * np.minimum(1, (d - t) / .35))
def whoosh(seed=1, d=.6):
    t = _t(d); n = _noise(len(t), seed); e = np.sin(np.pi * t / d) ** 2; return _n((_band(n, 250, 1100) * (1 - t / d) + _band(n, 900, 5200) * t / d) * e)
def tear(seed=1, d=.55):
    t = _t(d); r = np.random.default_rng(seed); crackle = (r.random(len(t)) > .985) * r.standard_normal(len(t)) * 5; return _n((_band(_noise(len(t), seed), 1200, 7000) * .6 + _band(crackle, 700, 6000)) * np.sin(np.pi * t / d) ** .8)
def boom(seed=1, d=2.4):
    t = _t(d); ph = 2 * np.pi * np.cumsum(34 + 90 * np.exp(-t * 14)) / SR; return _n(np.sin(ph) * np.exp(-t * 2.4) + .5 * _n(_band(_noise(len(t), seed), 60, 2500)) * np.exp(-t * 6) + .25 * _n(_band(_noise(len(t), seed + 5), 40, 300)) * np.exp(-t * 1.6))
def ping(seed=1, d=.5, f=1900):
    t = _t(d); r = np.random.default_rng(seed); x = sum(np.sin(2 * np.pi * f * k * (1 + r.random() * .01) * t) * np.exp(-t * (9 + 5 * k)) / k for k in (1, 1.48, 2.31, 3.17)); x += _n(_noise(len(t), seed)) * np.exp(-t * 160) * 1.5; return _n(x)
def thud(seed=1, d=.35):
    t = _t(d); return _n(np.sin(2 * np.pi * np.cumsum(70 + 110 * np.exp(-t * 40)) / SR) * np.exp(-t * 14) + .35 * _n(_band(_noise(len(t), seed), 200, 3000)) * np.exp(-t * 45))
def ticks(seed=1, d=1.6, n=22):
    out = np.zeros(int((d + .1) * SR), np.float32)
    for i in range(n):
        k = int(d * (1 - (1 - i / n) ** 1.8) * SR); m = int(.02 * SR); out[k:k + m] += _noise(m, seed + i) * np.exp(-np.arange(m) / SR * 300) * .8
    return _n(out)
def gloop(seed=1, d=.7):
    t = _t(d); f = 150 + 260 * (t / d) ** 2; return _n(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2 * (1 + .6 * np.sin(2 * np.pi * 11 * t)))
def slosh(seed=1, d=2.5):
    t = _t(d); x = _band(_noise(len(t), seed), 90, 900) * (.55 + .45 * np.sin(2 * np.pi * 1.7 * t + 1)); return _n(x * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .6))
def creak(seed=1, d=.9):
    t = _t(d); f = 95 + 40 * np.sin(2 * np.pi * 1.3 * t) + 60 * t; ph = np.cumsum(f) / SR; return _n(_band((ph % 1 - .5) * (np.random.default_rng(seed).random(len(t)) * .3 + .7), 300, 2600) * np.sin(np.pi * t / d))
def chime(seed=1, d=2.6, f=659.3):
    t = _t(d); return _n(sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 1.8), (2.76, .4, 3.2), (5.4, .2, 6))) * np.minimum(1, t / .004))
def wind(seed=1, d=4):
    t = _t(d); return _n(_band(_noise(len(t), seed), 250, 800) * (.6 + .4 * np.sin(2 * np.pi * .4 * t)) * np.sin(np.pi * t / d))

MOODS = {'HU': (92, [[73.4, 110, 146.8, 174.6], [58.3, 116.5, 146.8, 174.6], [65.4, 98, 130.8, 164.8], [55, 110, 138.6, 164.8]]),
         'FS': (96, [[55, 110, 130.8, 164.8], [49, 98, 116.5, 146.8], [43.7, 87.3, 110, 130.8], [41.2, 82.4, 98, 123.5]]),
         'WI': (84, [[65.4, 98, 130.8, 196], [73.4, 110, 146.8, 220], [61.7, 92.5, 123.5, 185], [58.3, 87.3, 116.5, 174.6]])}
def score(dur, series, drops=()):
    """Pulse, low strings and a soft heartbeat. The band stops for a moment at each drop."""
    bpm, ch = MOODS[series]; beat = 60 / bpm; n = int((dur + 1) * SR); t = np.arange(n) / SR; out = np.zeros(n, np.float32)
    for b in range(int(dur / beat) + 1):
        c = ch[(b // 8) % 4]
        for h in (0, .5):  # plucked eighths
            i = int((b + h) * beat * SR); tt = _t(.42); f = c[1 + (b * 2 + int(h * 2)) % 3] * 2; s = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(4 * np.pi * f * tt) + .15 * np.sin(6 * np.pi * f * tt)) * np.exp(-tt * 9) * .3 * (1 if h == 0 else .6)
            m = min(len(s), n - i); out[i:i + m] += s[:m]
        if b % 2 == 0: s = thud(3) * .5; i = int(b * beat * SR); m = min(len(s), n - i); out[i:i + m] += s[:m]
        if b % 8 == 0:
            d = beat * 8.5; tt = _t(d); s = sum((np.sin(2 * np.pi * f * tt) + .33 * np.sin(4 * np.pi * f * tt + 1) + .2 * np.sin(6 * np.pi * f * tt)) * (1 + .15 * np.sin(2 * np.pi * 5 * tt)) for f in c[:3]) * np.sin(np.pi * np.clip(tt / d, 0, 1)) ** .7 * .16
            i = int(b * beat * SR); m = min(len(s), n - i); out[i:i + m] += s[:m]
    for d in drops: out *= 1 - np.clip(1 - np.abs(t - d + .15) / .45, 0, 1)
    return _n(out)
