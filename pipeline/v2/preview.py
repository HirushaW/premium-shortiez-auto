#!/usr/bin/env python3
"""Look before you commit: builds the voice timing and one contact sheet per Short (about 20 s each).
Usage: preview.py <id> [<id> ...]      -> /tmp/preview/<id>.jpg
Each shot gives a frame early on, one in the middle and one near its end, labelled with its time.
First run installs the voice model into $PS_WORK/tts."""
import json, os, re, subprocess, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.environ.setdefault('PS_WORK', '/tmp/ps_work'); OUT = '/tmp/preview'
if os.path.isdir('/opt/node-tools/node_modules'): os.environ.setdefault('NODE_PATH', '/opt/node-tools/node_modules')
B = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'

def setup():
    try: import kokoro_onnx, soundfile, numpy, PIL  # noqa
    except ImportError: subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '-r', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../requirements.txt')], check=True)
    os.makedirs(f'{W}/tts', exist_ok=True)
    for name, src in (('kokoro-q8.onnx', 'kokoro-v1.0.int8.onnx'), ('voices.bin', 'voices-v1.0.bin')):
        p = f'{W}/tts/{name}'
        if not os.path.exists(p): urllib.request.urlretrieve(B + src, p + '.part'); os.replace(p + '.part', p)

def sheet(vid):
    from PIL import Image, ImageDraw
    subprocess.run([sys.executable, f'{HERE}/build2.py', f'{HERE}/specs/{vid}.json', '--only-audio'], check=True)
    tl = f'{W}/build/{vid}-v2/timeline.json'; T = json.load(open(tl))
    def at(v):
        m = re.fullmatch(r'(\d+)(?::([a-z0-9]+))?([+-][\d.]+)?', str(v)); l = int(m[1])
        b = T['lines'][l][0] if not m[2] else next(x['t0'] for x in T['words'] if x['line'] == l and re.sub(r'\W', '', x['w'].lower()).startswith(m[2]))
        return b + float(m[3] or 0)
    S = T['shots']; a = [0] + [at(s['at']) for s in S[1:]] + [T['duration']]; ts = []
    for i in range(len(S)): d = a[i + 1] - a[i]; ts += [f'{x:.2f}' for x in (a[i] if not i else a[i] + min(.5, d * .2), a[i] + d * .55, a[i + 1] - min(.35, d * .1))]
    d = f'{OUT}/{vid}'; os.makedirs(d, exist_ok=True)
    subprocess.run(['node', f'{HERE}/render2.js', vid, tl, '--stills', d, *ts], check=True, stdout=subprocess.DEVNULL)
    c, w, h = 6, 320, 569; im = Image.new('RGB', (c * w, -(-len(ts) // c) * h))
    for i, t in enumerate(ts):
        f = Image.open(f'{d}/{t}.jpg').resize((w - 4, h - 4)); ImageDraw.Draw(f).text((8, 8), f'shot {i // 3}  {t}s', fill='white', stroke_width=2, stroke_fill='black'); im.paste(f, (i % c * w, i // c * h))
    im.save(f'{OUT}/{vid}.jpg', quality=88); print('look at', f'{OUT}/{vid}.jpg', f'({T["duration"]:.1f} s)')

if __name__ == '__main__':
    setup()
    for v in sys.argv[1:]: sheet(v)
