#!/usr/bin/env python3
"""Premium Shortiez video builder.

spec.json -> voice (Kokoro, local) -> music bed -> paper-collage storyboard(s) -> Remotion render
-> captions.srt + final.mp4 in the output folder.

Usage: python3 build.py specs/<id>.json [--only-audio] [--no-render] [--frames 0-89]
"""
import json, os, re, subprocess, sys, shutil, math, hashlib
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.environ.get('PS_WORK', '/tmp/ps_work')
TTS = os.path.join(SCR, 'tts')
ENGINE = os.path.join(SCR, 'pc')  # copy of the paper-collage-video template, npm installed
CHROME = os.environ.get('PS_CHROME', '')  # empty = let Remotion use its own headless shell
SR = 24000

# series looks: palette order, font, voice, music mood. Change 2+ of these between series (anti-template rule)
LOOKS = {
    'FS': dict(sheets=['ink', 'cream', 'teal', 'cream', 'vermilion', 'cream'], font='Anton', voice='am_michael', speed=1.05, mood='mystery'),
    'WI': dict(sheets=['indigo', 'ink', 'marigold', 'indigo', 'cream', 'ink'], font='Anton', voice='am_fenrir', speed=1.08, mood='space'),
    'EF': dict(sheets=['cream', 'vermilion', 'ink', 'marigold', 'cream', 'teal'], font='Anton', voice='am_eric', speed=1.08, mood='business'),
    'HU': dict(sheets=['marigold', 'cream', 'vermilion', 'cream', 'teal', 'ink'], font='Rozha One', voice='bm_george', speed=1.05, mood='history'),
    'SF': dict(sheets=['ink', 'indigo', 'teal', 'ink', 'pink', 'indigo'], font='Caveat', voice='af_heart', speed=1.0, mood='space'),
}
CHORDS = {  # Hz roots of a slow 4-chord loop per mood
    'mystery': [[110, 130.8, 164.8], [98, 116.5, 146.8], [87.3, 110, 130.8], [82.4, 98, 123.5]],
    'space': [[65.4, 98, 130.8, 196], [73.4, 110, 146.8, 220], [61.7, 92.5, 123.5, 185], [58.3, 87.3, 116.5, 174.6]],
    'business': [[130.8, 164.8, 196], [110, 130.8, 164.8], [87.3, 110, 130.8], [98, 123.5, 146.8]],
    'history': [[73.4, 110, 146.8], [65.4, 98, 130.8], [58.3, 87.3, 116.5], [55, 82.4, 110]],
}

_k = None
def kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(TTS, 'kokoro-q8.onnx'), os.path.join(TTS, 'voices.bin'))
    return _k

def speak(text, voice, speed, cache):
    key = hashlib.md5(f'{voice}|{speed}|{text}'.encode()).hexdigest()[:16]
    p = os.path.join(cache, key + '.wav')
    if not os.path.exists(p):
        say = re.sub(r'\[[^\]]*\]', '', text)  # [notes] are not spoken
        s, sr = kokoro().create(say, voice=voice, speed=speed, lang='en-us')
        sf.write(p, s, sr)
    a, _ = sf.read(p)
    return a.astype(np.float32)

def music(seconds, mood, seed=1):
    """Soft evolving pad, generated in code (no licence issues)."""
    sr = SR; n = int(seconds * sr); t = np.arange(n) / sr
    ch = CHORDS.get(mood, CHORDS['mystery']); bar = 6.0
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(seed)
    for i in range(int(seconds // bar) + 2):
        notes = ch[i % len(ch)]; s0 = int(i * bar * sr); s1 = min(n, int((i + 1.25) * bar * sr))
        if s0 >= n: break
        tt = t[s0:s1] - i * bar; env = np.sin(np.clip(tt / (bar * 1.25), 0, 1) * np.pi) ** 1.5
        for f in notes:
            for det in (-0.6, 0.6):
                out[s0:s1] += (env * np.sin(2 * np.pi * (f + det) * tt + rng.random() * 6)).astype(np.float32) * .05
    # slow filtered noise "air"
    noise = rng.standard_normal(n).astype(np.float32)
    k = 400; noise = np.convolve(noise, np.ones(k) / k, mode='same') * 3
    out += noise * .03 * (0.6 + 0.4 * np.sin(2 * np.pi * t / 17)).astype(np.float32)
    return out / (np.abs(out).max() + 1e-6)

FONT_K = {'Anton': 0.47, 'Rozha One': 0.6, 'Caveat': 0.54}
def fit_size(text, maxw, cap, font='Anton'):
    # strip width ~ size*(k*len + 0.92); k depends on the font (Rozha One is much wider than Anton)
    k = FONT_K.get(font, 0.5)
    return int(max(84, min(cap, maxw / (k * len(text) + 0.92))))
def strip_w(text, size, font='Anton'):
    return size * (FONT_K.get(font, 0.5) * len(text) + 0.92)

def word_time(word, text, start, dur):
    low = text.lower(); i = low.find(word.lower().split()[0].strip('?!.,"\''))
    r = (i / max(1, len(low))) if i >= 0 else 0.3
    return round(start + 0.12 + r * dur * 0.92, 2)

def layout_station(st, si, start, dur, look, fmt, pics_dir):
    W, H = (1080, 1920) if fmt == '9:16' else (1920, 1080)
    sheet = st.get('sheet') or look['sheets'][si % len(look['sheets'])]
    dark = sheet in ('ink', 'indigo', 'teal', 'vermilion')
    els = []
    seed = int(hashlib.md5(f'{si}{st.get("say","")}'.encode()).hexdigest()[:6], 16)
    rots = [-4, 3, -2, 4, -3]
    wordcols = ['cream', 'marigold', 'vermilion'] if dark else ['ink', 'vermilion', 'teal']
    # background life
    els.append({'type': 'dots', 'x': (seed % 300) + (80 if fmt == '9:16' else 200), 'y': (seed % 200) + 120, 'd': 820 if fmt == '9:16' else 760,
                'color': 'rgba(255,255,255,.07)' if dark else 'rgba(0,0,0,.08)', 'in': 'none'})
    pic = st.get('pic'); words = st.get('words', [])
    if fmt == '9:16':
        pic_box = (90, 170, 900, 860) if words else (90, 300, 900, 1200)
        word_y0, word_x = (1060 if pic else 380), [80, 200, 110, 230]
        maxw, cap = 920, 190
    else:
        pic_box = (110, 120, 820, 840) if words else (460, 120, 1000, 840)
        word_y0, word_x = (200 if pic else 260), [980, 1060, 1000, 1080] if pic else [260, 420, 300, 460]
        maxw, cap = (820 if pic else 1400), (170 if pic else 210)
    if pic:
        for j, p in enumerate(pic if isinstance(pic, list) else [pic]):
            path = os.path.join(pics_dir, f'{p}.png')
            if not os.path.exists(path):
                print('  ! missing picture', p); continue
            from PIL import Image
            iw, ih = Image.open(path).size
            n = len(pic) if isinstance(pic, list) else 1
            bw, bh = pic_box[2] / n, pic_box[3]
            w = min(bw * .95, bh * iw / ih); h = w * ih / iw
            x = pic_box[0] + j * bw + (bw - w) / 2; y = pic_box[1] + (bh - h) / 2
            els.append({'type': 'image', 'src': f'cut/{p}.png', 'w': int(w), 'x': int(x), 'y': int(y), 'rot': [-3, 2.5, -1.5][(seed + j) % 3],
                        'at': round(start + 0.08 + j * 0.5, 2), 'float': 5 if (seed % 3 == 0) else 0, 'in': 'slap' if j == 0 else 'pop'})
            if j == 0: tape_xy = (int(x + w * .4), int(y - 22))
        if 'tape_xy' in dir() or True:
            try: els.append({'type': 'tape', 'x': tape_xy[0], 'y': tape_xy[1], 'w': 200, 'rot': -6 + seed % 9, 'at': round(start + .3, 2), 'z': 3})
            except NameError: pass
    y = word_y0
    font = look.get('font', 'Anton')
    ws = [(w.lstrip('!'), fit_size(w.lstrip('!'), min(maxw, W - 50 - word_x[j % 4]), cap * (1.25 if w.startswith('!') else 1), font)) for j, w in enumerate(words[:4])]
    room = ((1640 if fmt == '9:16' else 1000) - word_y0)
    tot = sum(int(s * 1.32) + 18 for _, s in ws)
    k = min(1.0, room / tot) if tot else 1
    for j, (txt, size) in enumerate(ws):
        size = int(size * k)
        early = (0.0 + j * 0.12) if (si == 0 and start == 0 and fmt == '9:16') else (start + 0.35 + j * 0.75)
        wx = word_x[j % 4]; sw = strip_w(txt, size, font)
        if wx + sw > W - 40: wx = int(max(40, W - 40 - sw))
        els.append({'type': 'word', 'text': txt, 'x': wx, 'y': y, 'size': size, 'color': wordcols[(j + seed) % 3], 'rot': rots[(j + seed) % 5],
                    'at': round(min(word_time(txt, st.get('say', ''), start, dur), early), 2)})
        y += int(size * 1.32) + 18
    if st.get('note'):
        els.append({'type': 'text', 'text': st['note'], 'x': 120 if fmt == '9:16' else 1000, 'y': (1560 if fmt == '9:16' else 900), 'size': 64,
                    'textColor': '#FFF4DC' if dark else '#1B1A17', 'at': round(start + dur * .5, 2)})
    for el in st.get('props', []):  # raw engine elements; 'at' given relative to station start as 'rt'
        el = dict(el)
        if 'rt' in el: el['at'] = round(start + el.pop('rt'), 2)
        els.append(el)
    return {'start': round(start, 2), 'sheet': sheet, 'elements': els}

def srt_time(s):
    h = int(s // 3600); m = int(s % 3600 // 60); sec = s % 60
    return f'{h:02}:{m:02}:{int(sec):02},{int((sec % 1) * 1000):03}'

def captions(segments):
    out = []; n = 1
    for (t0, t1, text) in segments:
        text = re.sub(r'\[[^\]]*\]', '', text).strip()
        parts = re.split(r'(?<=[.!?])\s+', text)
        chunks = []
        for p in parts:
            words = p.split(); cur = ''
            for w in words:
                if len(cur) + len(w) > 42: chunks.append(cur.strip()); cur = ''
                cur += w + ' '
            if cur.strip(): chunks.append(cur.strip())
        total = sum(len(c) for c in chunks) or 1; t = t0
        for c in chunks:
            d = (t1 - t0) * len(c) / total
            out.append(f'{n}\n{srt_time(t)} --> {srt_time(t + d)}\n{c}\n'); n += 1; t += d
    return '\n'.join(out)

def render_chapter(job, sb, audio_path, out_mp4, frames=None):
    proj = os.path.join(SCR, 'jobs', job)
    if not os.path.exists(proj):
        os.makedirs(proj)
        for d in ('src', 'package.json', 'tsconfig.json'):
            s = os.path.join(ENGINE, d); dst = os.path.join(proj, d)
            shutil.copytree(s, dst) if os.path.isdir(s) else shutil.copy(s, dst)
        os.symlink(os.path.join(ENGINE, 'node_modules'), os.path.join(proj, 'node_modules'))
        os.makedirs(os.path.join(proj, 'public'))
        os.symlink(os.path.join(ENGINE, 'public', 'tex'), os.path.join(proj, 'public', 'tex'))
        os.symlink(os.path.join(HERE, 'lib', 'cut'), os.path.join(proj, 'public', 'cut'))
    eng = os.path.join(HERE, 'lib', 'Collage.tsx')  # patched engine (11 Dec: coldOpen = no black fade-in)
    if os.path.exists(eng): shutil.copy(eng, os.path.join(proj, 'src', 'Collage.tsx'))
    shutil.copy(audio_path, os.path.join(proj, 'public', 'audio.mp3'))
    json.dump(sb, open(os.path.join(proj, 'src', 'storyboard.json'), 'w'))
    json.dump({'beats': [round(i * .5, 2) for i in range(int(sb['duration'] * 2) + 4)]}, open(os.path.join(proj, 'src', 'beats.json'), 'w'))
    cmd = ['npx', 'remotion', 'render', 'Collage', out_mp4] + ([f'--browser-executable={CHROME}'] if CHROME else []) + ['--crf=20', f'--concurrency={os.environ.get("PS_CONC", "4")}', '--log=error']
    if frames: cmd.append(f'--frames={frames}')
    subprocess.run(cmd, cwd=proj, check=True)

def build(spec_path, only_audio=False, no_render=False, frames=None):
    spec = json.load(open(spec_path))
    vid = spec['id']; fmt = spec.get('format', '9:16'); look = dict(LOOKS[spec['series']], **spec.get('look', {}))
    out = os.path.join('/mnt/project-files/videos', spec.get('folder', vid)); os.makedirs(out, exist_ok=True)
    work = os.path.join(SCR, 'build', vid); os.makedirs(work, exist_ok=True)
    cache = os.path.join(SCR, 'build', '_tts'); os.makedirs(cache, exist_ok=True)
    chapters = spec.get('chapters') or [{'title': None, 'stations': spec['stations']}]
    gap, lead, tail = spec.get('gap', 0.32), 0.45, 1.6
    hook = fmt == '9:16' and spec.get('hook_mode', True)  # 4 Dec 2026 growth fix: voice on frame 1, faster pace, short tail for loops
    if hook:
        gap, lead, tail = spec.get('gap', 0.2), 0.05, 0.7
        look['speed'] = round(look['speed'] + 0.07, 2)
    all_segments, chap_marks, chap_files, offset = [], [], [], 0.0
    for ci, ch in enumerate(chapters):
        pieces = [np.zeros(int(lead * SR), np.float32)]; t = lead; sts = []
        for si, st in enumerate(ch['stations']):
            a = speak(st['say'], look['voice'], look['speed'], cache) if st.get('say') else np.zeros(int(st.get('hold', 2) * SR), np.float32)
            d = len(a) / SR
            if hook and si == 0 and ci == 0 and not st.get('sheet'):
                st = dict(st, sheet=spec.get('cover_sheet', 'cream'))  # bright cover frame (IG uses frame 0)
            stn = layout_station(st, si, t - 0.1 if si else 0, d, look, fmt, os.path.join(HERE, 'lib', 'cut'))
            if hook and si == 0 and ci == 0:  # 11 Dec reach fix: finished hook card on frame 0, no pop-in
                for el in stn['elements']:
                    if el.get('type') in ('word', 'image', 'tape', 'dots', 'text') and el.get('at', 0) <= 1.0:
                        el['at'] = 0; el['in'] = 'none'
            sts.append(stn)
            if st.get('say'): all_segments.append((offset + t, offset + t + d, st['say']))
            pieces += [a, np.zeros(int((st.get('pause', gap)) * SR), np.float32)]; t += d + st.get('pause', gap)
        pieces.append(np.zeros(int(tail * SR), np.float32)); t += tail
        voice = np.concatenate(pieces)
        bed = music(t, look['mood'], seed=ci + 1)
        bed = np.pad(bed, (0, max(0, len(voice) - len(bed))))[:len(voice)]
        env = np.ones_like(bed); env[:SR] = np.linspace(0, 1, SR); env[-SR:] = np.linspace(1, 0, SR)
        mix = voice * 0.92 + bed * env * spec.get('music_level', 0.075)
        mix = mix / max(1.0, np.abs(mix).max() / 0.97)
        wav = os.path.join(work, f'ch{ci}.wav'); mp3 = os.path.join(work, f'ch{ci}.mp3')
        sf.write(wav, mix, SR)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '44100', '-b:a', '160k', mp3], check=True)
        sb = {'format': fmt, 'fps': 30, 'duration': round(t, 2), 'audio': 'audio.mp3', 'font': look['font'], 'columns': spec.get('columns', 3),
              'finale': {'at': round(t - tail - .1, 2), 'dur': 1.3}, 'stations': sts, 'coldOpen': bool(hook)}
        json.dump(sb, open(os.path.join(work, f'ch{ci}.storyboard.json'), 'w'), indent=1)
        chap_marks.append((offset, ch.get('title'))); offset += t
        chap_files.append((sb, mp3))
        print(f'chapter {ci}: {t:.1f}s, {len(sts)} stations')
    open(os.path.join(out, 'captions.srt'), 'w').write(captions(all_segments))
    if any(c[1] for c in chap_marks):
        lines = [f'{int(o // 60)}:{int(o % 60):02} {tt}' for o, tt in chap_marks if tt]
        lines[0] = '0:00 ' + lines[0].split(' ', 1)[1]
        open(os.path.join(out, 'chapters.txt'), 'w').write('\n'.join(lines) + '\n')
    print(f'total {offset/60:.2f} min')
    if only_audio or no_render: return
    parts = []
    for ci, (sb, mp3) in enumerate(chap_files):
        mp4 = os.path.join(work, f'ch{ci}.mp4')
        if not (os.path.exists(mp4) and os.path.getmtime(mp4) > os.path.getmtime(mp3)) or frames:
            render_chapter(f'{vid}-{ci}' if not frames else f'{vid}-test', sb, mp3, mp4, frames)
        parts.append(mp4)
        if frames: break
    final = os.path.join(out if not frames else work, 'video.mp4' if not frames else 'test.mp4')
    if len(parts) == 1: shutil.copy(parts[0], final)
    else:
        lst = os.path.join(work, 'concat.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', final], check=True)
    print('done', final)

if __name__ == '__main__':
    a = sys.argv[1:]
    fr = a[a.index('--frames') + 1] if '--frames' in a else None
    build(a[0], '--only-audio' in a, '--no-render' in a, fr)
