#!/usr/bin/env python3
"""Premium Shortiez "paper theatre" builder (v2 style, sample stage: the live pipeline does not call this).

specs/<id>.json (lines + series) + shots/<id>.js (scenes) -> voice, word timings, music, sound effects -> frames -> mp4

Usage: python3 build2.py specs/<id>.json [--only-audio] [--out DIR] [--cover thumb.jpg]
Env: PS_WORK (work folder with tts/), PS_CONC (browser pages rendering in parallel, default 2)
"""
import json, os, re, subprocess, sys, hashlib
import numpy as np, soundfile as sf
import sfx

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.environ.get('PS_WORK', '/tmp/ps_work')
SR = 24000
VOICE = {'FS': ('am_michael', 1.10), 'WI': ('am_fenrir', 1.12), 'HU': ('bm_george', 1.10)}

# "voice" in a spec picks one of the four warm narrators; without it the series keeps its old voice
WARM = {'deep': ({'am_onyx': .65, 'am_michael': .35}, 1.04), 'velvet': ({'af_bella': .6, 'af_nicole': .4}, 1.04), 'british': ({'bm_george': .6, 'am_onyx': .4}, 1.06), 'warm': ({'af_heart': .75, 'af_nicole': .25}, 1.04)}
WARM_EQ = 'equalizer=f=160:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=160,'

_k = None
def speak(text, voice, speed):
    global _k
    cache = os.path.join(SCR, 'build', '_tts'); os.makedirs(cache, exist_ok=True)
    p = os.path.join(cache, hashlib.md5(f'v2|{voice}|{speed}|{text}'.encode()).hexdigest()[:16] + '.wav')
    if not os.path.exists(p):
        if _k is None:
            from kokoro_onnx import Kokoro
            _k = Kokoro(f'{SCR}/tts/kokoro-q8.onnx', f'{SCR}/tts/voices.bin')
        if isinstance(voice, dict): voice = sum(_k.get_voice_style(n) * w for n, w in voice.items())
        a, sr = _k.create(text, voice=voice, speed=speed, lang='en-us'); sf.write(p, a, sr)
    return sf.read(p)[0].astype(np.float32)

def syllables(w):
    w = re.sub(r'[^a-z]', '', w.lower()); n = len(re.findall(r'[aeiouy]+', w))
    if w.endswith('e') and n > 1 and not w.endswith('le'): n -= 1
    return max(1, n)

def word_times(text, a):
    """Place each word in the clip: phrases are pinned to the real pauses in the audio, words share a phrase by length."""
    words = text.split(); hop = int(.01 * SR)
    env = np.array([np.sqrt(np.mean(a[i:i + hop * 2] ** 2)) for i in range(0, len(a) - hop, hop)]); quiet = env < env.max() * .035
    on = np.where(~quiet)[0]; s0, s1 = on[0] * .01, on[-1] * .01 + .02
    phrases, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r'[.,:;!?]$', w): phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    wt = [sum(syllables(w) + .35 for w in p) for p in phrases]
    gaps, i = [], on[0]
    while i < on[-1]:
        if quiet[i]:
            j = i
            while quiet[j]: j += 1
            if (j - i) * .01 >= .07: gaps.append((i * .01, j * .01))
            i = j
        i += 1
    out, t, rest = [], s0, sum(wt)
    for n, p in enumerate(phrases):
        guess = t + (s1 - t) * wt[n] / rest
        if n == len(phrases) - 1: end, nxt = s1, s1
        else:
            near = [g for g in gaps if g[0] > t + .1 and abs(g[0] - guess) < .8]
            end, nxt = max(near, key=lambda g: (g[1] - g[0]) - .25 * abs(g[0] - guess)) if near else (guess, guess)
        u = t; tot = wt[n]
        for w in p:
            d = (end - t) * (syllables(w) + .35) / tot; out.append((w, u, u + d)); u += d
        rest -= wt[n]; t = nxt
    return out

AMBIENT = dict(desert='wind', plain='wind', mountains='wind', snow='wind', sea='slosh', deep='rumble', underground='rumble', town='wind', space='rumble', moon='rumble')
def auto_sfx(shots):
    """Sounds that follow from the picture: a library Short needs no sfx list of its own."""
    out = []
    for i, s in enumerate(shots):
        at = s.get('at', 0) if i else 0
        if i: out.append(dict(fx='tear' if s.get('wipe', ['tear', 'whip', 'iris', 'whipup'][i % 4]) == 'tear' else 'whoosh', on=at, dt=-.35, vol=.4))
        if s.get('set') in AMBIENT and not s.get('loop'): out.append(dict(fx=AMBIENT[s['set']], on=at, vol=.16, args=dict(d=4)))
        for q in s.get('text', []):
            if q.get('on') != 'start': out.append(dict(fx='thud', on=q.get('on', at), vol=.4))
        for q in ([s['gauge']] if isinstance(s.get('gauge'), dict) else s.get('gauge', [])):
            if q['type'] in ('counter', 'ruler', 'dial'): out.append(dict(fx='ticks', on=q.get('on', at), vol=.3, args=dict(d=1.3, n=24)))
            elif q['type'] == 'timeline': out += [dict(fx='ping', on=m.get('on', q.get('on', at)), vol=.22, args=dict(f=1250 + 260 * k)) for k, m in enumerate(q['marks'])]
            else: out.append(dict(fx='thud', on=q.get('on', at), vol=.6))
        for f in s.get('fx', []):
            fx = dict(dust='thud', beam='chime', flash='boom', splat='boom', rain='wind', arrow='whoosh').get(f['type'])
            if fx: out.append(dict(fx=fx, on=f.get('on', at), vol=.4 if fx != 'chime' else .16))
        for a in s.get('actors', []):
            if a.get('on') and a.get('in') in ('drop', 'zoom'): out.append(dict(fx='thud', on=a['on'], dt=.25, vol=.6))
            elif a.get('on'): out.append(dict(fx='whoosh', on=a['on'], dt=-.1, vol=.2, args=dict(d=.4)))
    return out

def build(spec_path, only_audio=False, out=None, cover=None):
    spec = json.load(open(spec_path)); vid = spec['id']; voice, speed = WARM[spec['voice']] if spec.get('voice') else VOICE[spec['series']]
    work = os.path.join(SCR, 'build', vid + '-v2'); os.makedirs(work, exist_ok=True); out = out or work; os.makedirs(out, exist_ok=True)
    t = .05; words, lines, chunks = [], [], [np.zeros(int(t * SR), np.float32)]
    for i, ln in enumerate(spec['lines']):
        a = speak(ln['say'], voice, speed)
        lines.append([round(t, 3), round(t + len(a) / SR, 3)])
        words += [dict(w=w, t0=round(t + a0, 3), t1=round(t + a1, 3), line=i) for w, a0, a1 in word_times(ln['say'], a)]
        gap = ln.get('gap', .18); chunks += [a, np.zeros(int(gap * SR), np.float32)]; t += len(a) / SR + gap
    chunks.append(np.zeros(int(spec.get('tail', .5) * SR), np.float32)); v = np.concatenate(chunks); dur = len(v) / SR
    caps, i = [], 0  # numbers are spoken as words but read better as digits
    subs = sorted(((k.split(), v) for k, v in spec.get('captions', {}).items()), key=lambda x: -len(x[0]))
    while i < len(words):
        hit = next(((k, v) for k, v in subs if [w['w'] for w in words[i:i + len(k)]] == k), None); n = len(hit[0]) if hit else 1
        caps.append(dict(words[i], w=hit[1] if hit else words[i]['w'], t1=words[i + n - 1]['t1'])); i += n
    tl = dict(id=vid, fps=30, frames=int(round(dur * 30)), duration=dur, lines=lines, words=words, caps=caps, shots=spec.get('shots'))

    def when(c):  # "4:burst" = when that word of line 4 is spoken, "4" = when line 4 starts; "+0.3" or dt shifts it
        m = re.fullmatch(r'(\d+)(?::([a-z0-9]+))?([+-][\d.]+)?', str(c['on'])); l, wd = int(m[1]), m[2]; c = dict(c, dt=c.get('dt', 0) + float(m[3] or 0))
        base = lines[l][0] if not wd else next(x['t0'] for x in words if x['line'] == l and re.sub(r'\W', '', x['w'].lower()).startswith(wd))
        return base + c.get('dt', 0)
    fx = np.zeros(len(v) + SR * 8, np.float32)
    for n, c in enumerate(spec.get('sfx', []) + auto_sfx(spec.get('shots') or [])):
        s = getattr(sfx, c['fx'])(seed=n + 1, **c.get('args', {})) * c.get('vol', .5); i = max(0, int(when(c) * SR)); m = min(len(s), len(fx) - i); fx[i:i + m] += s[:m]
    fx = fx[:len(v)]
    bed = sfx.score(dur, spec['series'], drops=[when(c) for c in spec.get('drops', [])])[:len(v)]
    # the voice always wins: while a line is spoken, everything else is pulled down until speech sits 14 dB clear in the 300-4000 Hz band
    def speech_band(x):
        F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); F[(q < 300) | (q > 4000)] = 0; return np.fft.irfft(F, len(x))
    bg = bed * .2 + fx * .85; vb, bb = speech_band(v), speech_band(bg); gain = np.ones(len(v)); rms = lambda x: np.sqrt(np.mean(x ** 2) + 1e-12)
    for a0, a1 in lines:
        i, j = max(0, int((a0 - .06) * SR)), int(a1 * SR); gain[i:j] = min(.8, rms(vb[i:j]) / rms(bb[i:j]) * 10 ** (-14 / 20))
    k = int(.09 * SR); gain = np.convolve(np.pad(gain, k, mode='edge'), np.ones(k) / k, 'same')[k:-k]
    mix = v * .95 + bg * gain; f = int(.12 * SR); mix[-f:] *= np.linspace(1, 0, f)
    if os.environ.get('PS_DEBUG'): np.savez(f'{work}/stems.npz', v=v, bg=bg * gain)
    mix = np.tanh(mix * 1.05); sf.write(f'{work}/mix.wav', mix, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{work}/mix.wav', '-af', (WARM_EQ if spec.get('voice') else '') + 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', f'{work}/audio.m4a'], check=True)
    json.dump(tl, open(f'{work}/timeline.json', 'w'), indent=1); print(f'{dur:.1f}s, {len(words)} words')
    if only_audio: return
    subprocess.run(['node', f'{HERE}/render2.js', vid, f'{work}/timeline.json', f'{work}/audio.m4a', f'{out}/video.mp4', os.environ.get('PS_CONC', '2'), cover or ''], check=True)
    print('done', f'{out}/video.mp4')

if __name__ == '__main__':
    a = sys.argv[1:]; opt = lambda k: a[a.index(k) + 1] if k in a else None
    build(a[0], '--only-audio' in a, opt('--out'), opt('--cover'))
