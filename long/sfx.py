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

def pluck(f, d=1.6, seed=1, bright=.5):
    n = int(SR / f); r = np.random.default_rng(seed); buf = r.uniform(-1, 1, n); buf = bright * buf + (1 - bright) * np.convolve(np.r_[buf, buf], np.ones(5) / 5, 'same')[:n]; out = np.empty(int(d * SR))
    for i in range(0, len(out), n):
        m = min(n, len(out) - i); out[i:i + m] = buf[:m]; buf = .996 * .5 * (buf + np.roll(buf, 1))
    return _n(out * np.exp(-_t(d)[:len(out)] * 1.2))
def taiko(seed=1, d=1.3, f=62):
    t = _t(d); return _n(np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-t * 30)) / SR) * np.exp(-t * 4.5) + .3 * _n(_band(_noise(len(t), seed), 100, 1800)) * np.exp(-t * 40))
def score(dur, series, drops=()):
    if series == 'DS': return score_ds(dur, drops)
    if series == 'OT': return score_ot(dur, drops)
    if series == 'BP': return score_bp(dur, drops)
    if series == 'WI': return score_wi(dur, drops)
    if series == 'FM': return score_fm(dur, drops)
    """Koto-like plucks in the in scale (D Eb G A Bb) over taiko and a low drone. Drops leave one beat of silence."""
    n = int((dur + 2) * SR); out = np.zeros(n, np.float32); beat = 60 / 88; S = [146.8, 155.6, 196, 220, 233.1, 293.7, 311.1, 392, 440]
    def add(x, t, v):
        i = int(t * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += x[:m] * v
    mel = [5, None, 4, 3, None, 2, 3, None, 1, None, 0, None, 2, 3, None, None, 7, None, 6, 5, None, 4, 3, None, 4, None, 3, 1, None, 0, None, None]
    for b in range(int(dur / beat * 2)):
        t = b * beat / 2; k = mel[b % 32]
        if k is not None: add(pluck(S[k], seed=b), t + .008 * (b % 3), .5); add(pluck(S[k] / 2, seed=b + 99), t, .22)
        if b % 8 == 0: add(taiko(b), t, .9)
        if b % 8 in (5, 6) and b % 32 > 15: add(taiko(b, .7, 84), t, .4)
    t = np.arange(n) / SR; out += (.10 * np.sin(2 * np.pi * 73.4 * t) + .06 * np.sin(2 * np.pi * 110.2 * t)) * (1 + .3 * np.sin(2 * np.pi * .13 * t))
    for d in drops: out *= 1 - np.clip(1.4 - np.abs(t - d) / .5, 0, 1)
    return _n(out)

def score_ds(dur, drops=()):
    """Deep water: slow glass pads, a far sonar ping, low swells."""
    n = int((dur + 6) * SR); out = np.zeros(n, np.float32); bar = 4.4
    def add(x, t, v):
        i = int(t * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += x[:m] * v
    CH = [[55, 110, 164.8, 220, 261.6], [43.65, 130.8, 174.6, 220, 329.6], [65.4, 98, 164.8, 246.9, 329.6], [49, 98, 146.8, 246.9, 293.7]]
    for b in range(int(dur / bar) + 1):
        d = bar * 1.6; t = _t(d); e = np.sin(np.pi * t / d) ** 1.2
        add(sum(np.sin(2 * np.pi * f * (1 + dt) * t + k) * (.5 if k else 1) for k, f in enumerate(CH[b % 4]) for dt in (-.0016, .0019)) * e, b * bar - .6 if b else 0, .13)
        for h, k in ((0, 4), (1.1, 3), (2.2, 2), (3.3, 4)):
            f = CH[b % 4][k] * 2; tt = _t(2.2); add(np.sin(2 * np.pi * f * tt + 1.5 * np.sin(2 * np.pi * f * 2.01 * tt) * np.exp(-tt * 5)) * np.exp(-tt * 2.4), b * bar + h, .13)
        if b % 2 == 0: p = ping(3, 1.8, 880); add(p, b * bar + 2.2, .10); add(p, b * bar + 2.75, .04)
    for d in drops: t = np.arange(n) / SR; out *= 1 - .85 * np.clip(1.3 - np.abs(t - d) / .5, 0, 1)
    return _n(out)

def score_fm(dur, drops=()):
    """Village dance in 3/4: plucked lute tune, low drone, frame drum, small bells."""
    n = int((dur + 4) * SR); out = np.zeros(n, np.float32); b = 60 / 138
    def add(x, t, v):
        i = int(t * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += x[:m] * v
    D = 146.83; sc = [0, 2, 3, 5, 7, 9, 10, 12, 14, 15, 17]
    tune = [7, None, 8, 9, 8, 7, 6, None, 4, 6, 5, 4, 3, None, 4, 5, 4, 3, 2, None, 1, 0, None, None, 7, None, 9, 10, 9, 8, 9, 8, 7, 6, None, 4, 3, 4, 5, 4, 2, 1, 0, None, None, 0, None, None]
    bass = [0, 0, 5, 3, 0, 5, 7, 0, 0, 0, 5, 3, 0, 5, 7, 0]
    for i in range(int(dur / b) + 1):
        t = i * b; q = tune[i % len(tune)]; bar = i // 3
        if q is not None: add(pluck(2 * D * 2 ** (sc[q] / 12), 1.1, i, .55), t, .34); add(pluck(4 * D * 2 ** (sc[q] / 12), .7, i + 9, .7), t + .012, .07)
        if i % 3 == 0: add(pluck(D / 2 * 2 ** (bass[bar % 16] / 12), 1.6, i, .35), t, .5); add(taiko(i, .7, 78), t, .34)
        else: add(pluck(D * 2 ** ((bass[bar % 16] + 7) / 12), .6, i, .4), t, .16); add(taiko(i, .35, 150), t, .12)
        if i % 6 == 5: add(chime(1, .9, 2349), t, .05)
    t = np.arange(n) / SR; out += .05 * (np.sin(2 * np.pi * D / 2 * t) + .6 * np.sin(2 * np.pi * D * .75 * t) + .4 * np.sin(2 * np.pi * D * t)).astype(np.float32) * (1 + .3 * np.sin(2 * np.pi * .7 * t))
    for d in drops: out *= 1 - .9 * np.clip(1.3 - np.abs(t - d) / .4, 0, 1)
    return _n(out)

def score_wi(dur, drops=()):
    """Toy orchestra: marimba pattern that climbs through four chords, soft bass, shaker and claps that join in."""
    n = int((dur + 4) * SR); out = np.zeros(n, np.float32); b = 60 / 116 / 2
    def add(x, t, v):
        i = int(t * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += x[:m] * v
    def mar(f, d=.5): t = _t(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + .35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 26)).astype(np.float32)
    CH = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67]]; hz = lambda m: 440 * 2 ** ((m - 69) / 12); pat = [0, 2, 1, 3, 2, 1, 3, 2]
    for i in range(int(dur / b) + 1):
        t = i * b; c = CH[(i // 16) % 4]; lift = 12 if (i // 64) % 2 else 0
        add(mar(hz(c[pat[i % 8]] + 12 + lift)), t, .30 if i % 4 else .4)
        if i % 4 == 2: add(mar(hz(c[3] + 24), .7), t, .10)
        if i % 8 in (0, 3, 6): add(pluck(hz(c[0] - 12), .7, i, .3), t, .5)
        if t > 4 and i % 2: s = _band(_noise(int(.05 * SR), i), 5000, 11000); add(_n(s) * np.exp(-np.arange(len(s)) / SR * 70), t, .07)
        if t > 8 and i % 8 == 4: s = _band(_noise(int(.12 * SR), i), 900, 3800); add(_n(s) * np.exp(-np.arange(len(s)) / SR * 40), t, .14)
        if i % 16 == 0: add(taiko(i, .5, 60), t, .35); add(np.sin(2 * np.pi * hz(c[0]) * _t(16 * b)) * np.sin(np.pi * _t(16 * b) / (16 * b)), t, .07)
    t = np.arange(n) / SR
    for d in drops: out *= 1 - .9 * np.clip(1.3 - np.abs(t - d) / .4, 0, 1)
    return _n(out)

def score_bp(dur, drops=()):
    """Below deck: a slow sea-shanty bass on plucked strings, squeezebox chords, foot stomps, creaking swell."""
    n = int((dur + 4) * SR); out = np.zeros(n, np.float32); b = 60 / 96
    def add(x, t, v):
        i = int(t * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += x[:m] * v
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def reed(ms, d):
        t = _t(d); e = np.minimum(1, t / .06) * np.minimum(1, (d - t) / .10); return sum(((2 * ((hz(m) * k * t) % 1) - 1) * .5 for m in ms for k in (1, 1.004)), 0) * e
    CH = [(38, [50, 57, 62, 65]), (38, [50, 57, 62, 65]), (36, [48, 55, 60, 64]), (33, [49, 57, 61, 64]), (38, [50, 57, 62, 65]), (34, [46, 53, 58, 62]), (36, [48, 55, 60, 64]), (38, [50, 57, 62, 65])]
    mel = [62, None, 65, 67, 69, None, 67, 65, 64, None, 60, 64, 61, None, 64, 57, 62, 62, 65, 69, 70, None, 69, 67, 64, 67, 65, 64, 62, None, None, None]
    for i in range(int(dur / b) + 1):
        t = i * b; r, c = CH[(i // 4) % 8]
        if i % 2 == 0: add(pluck(hz(r + (7 if i % 4 == 2 else 0)), 1.2, i, .3), t, .75); add(taiko(i, .5, 66), t, .45)
        else:
            x = _band(reed(c, .26), 180, 2600); add(_n(x), t, .10)
        m = mel[i % 32]
        if m is not None and t > 3: x = _band(reed([m + 12], .5 * b + .25), 300, 3600); add(_n(x), t, .10)
        if i % 8 == 7: add(creak(i, .8), t, .06)
    t = np.arange(n) / SR; out += _n(_band(_noise(n, 5), 60, 420)) * .05 * (1 + .8 * np.sin(2 * np.pi * .22 * t))
    for d in drops: out *= 1 - .9 * np.clip(1.3 - np.abs(t - d) / .4, 0, 1)
    return _n(out)

def score_ot(dur, drops=()):
    """Slow felt piano over low strings; opens out in the second half."""
    n = int((dur + 6) * SR); out = np.zeros(n, np.float32); b = 60 / 72
    def add(x, t, v):
        i = int(t * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += x[:m] * v
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def pno(m, d=2.6): t = _t(d); f = hz(m); return sum(np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-t * (1.3 + .9 * k)) / k ** 1.5 for k in range(1, 7)) * np.minimum(1, t / .006)
    def st(m, d):
        t = _t(d); e = np.sin(np.pi * t / d) ** .7; return sum(np.sin(2 * np.pi * hz(m) * k * q * t + .25 * np.sin(2 * np.pi * 4.6 * t)) / k ** 1.4 for k in range(1, 6) for q in (.997, 1.003)) * e
    CH = [[45, 57, 60, 64, 71], [41, 53, 57, 60, 67], [48, 55, 60, 64, 71], [43, 55, 59, 62, 69], [38, 53, 57, 62, 65], [41, 53, 60, 64, 69], [36, 55, 60, 64, 67], [43, 55, 59, 62, 67]]
    for i in range(int(dur / (4 * b)) + 1):
        t = i * 4 * b; c = CH[i % 8]; g = .7 + .5 * min(1, t / (dur * .6))
        for m in c[:3]: add(st(m, 4 * b * 1.25), t - .2 if i else 0, .055 * g)
        for j, k in enumerate((1, 3, 2, 4, 3, 2, 3, 4)): add(pno(c[k] + 12), t + j * b / 2 + .004 * (j % 3), (.17 if j else .24) * g)
        add(pno(c[0], 3.4), t, .30 * g)
    t = np.arange(n) / SR
    for d in drops: out *= 1 - .9 * np.clip(1.3 - np.abs(t - d) / .5, 0, 1)
    return _n(out)

def upsweep(seed=1, d=6, n=4, lo=210, hi=620):
    """Our own recreation of the NOAA 'Upsweep' pattern (speeded up): narrow rising tones, one after another."""
    out = np.zeros(int((d + 1) * SR), np.float32); L = d / n * 1.12
    for k in range(n):
        t = _t(L); f = lo + (hi - lo) * (t / L) ** 1.4; ph = 2 * np.pi * np.cumsum(f) / SR; e = np.sin(np.pi * t / L) ** .7
        x = (np.sin(ph) + .35 * np.sin(2 * ph + .4) + .12 * np.sin(3 * ph)) * e; i = int(k * d / n * SR); m = min(len(x), len(out) - i); out[i:i + m] += x[:m]
        j = int(.33 * SR); q = i + j; m = min(len(x), len(out) - q); out[q:q + m] += .3 * x[:m]
    return _n(out)
def chalk(seed=1, d=.7):
    t = _t(d); r = np.random.default_rng(seed); e = np.zeros(len(t)); p = 0.
    while p < d - .05:
        w = .06 + r.random() * .11; i, j = int(p * SR), min(len(t), int((p + w) * SR)); q = np.linspace(0, np.pi, j - i); e[i:j] = np.sin(q) ** .5 * (.55 + .45 * r.random()); e[i:i + 40] += .8; p += w + .02 + r.random() * .05
    n = _noise(len(t), seed); return _n((_band(n, 1700, 5200) + .5 * _band(n, 300, 900)) * e)
def wipe(seed=1, d=.55):
    t = _t(d); return _n(_band(_noise(len(t), seed), 200, 1500) * np.abs(np.sin(3 * np.pi * t / d)) ** .7 * np.minimum(1, (d - t) / .1))
