"""Pictures + words -> film. comp.py <frames folder> <timeline> <audio> <out.mp4> [fps]"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
FD, TLF, AU, OUT = sys.argv[1:5]; FPS = int(sys.argv[5]) if len(sys.argv) > 5 else 30; W, H = 1080, 1920
TL = json.load(open(TLF)); FT = os.environ.get('FONTS', os.path.expanduser('~/fonts')); BIG = f'{FT}/Rozha.ttf'; CAP = f'{FT}/InterDisplay-Black.otf'
def at(l, w): return next(x['t0'] for x in TL['words'] if x['line'] == l and x['w'].lower().strip('.,?!').startswith(w))
L = [x[0] for x in TL['lines']]
HEAD = [(-1, L[1] - .25, 'YOUR JOB TONIGHT', 'EMPTY THE TOILETS'), (at(1, 'gong'), at(1, 'means') - .1, 'GONG FARMER', None), (at(2, 'from'), at(2, 'so') - .15, '9 PM TO 5 AM', None), (at(3, 'knees'), at(3, 'waist') - .15, 'KNEES', None), (at(3, 'waist'), at(3, 'neck') - .15, 'WAIST', None), (at(3, 'neck'), L[4] - .1, 'NECK', None), (at(4, 'thirteen'), at(4, 'fell') - .1, 'LONDON, 1326', None), (at(5, 'barrel'), at(5, 'filled') - .1, 'HIS OWN BARREL', None), (at(6, 'sixpence'), L[7] - .15, 'SIX PENNIES', 'A DAY'), (at(7, 'take'), 99, 'WOULD YOU?', None)]
def chunks(caps):
    C, q = [], []
    for w in caps:
        if q and (q[0]['line'] != w['line'] or len(q) >= 4 or len(' '.join(x['w'] for x in q)) + len(w['w']) > 18): C.append(q); q = []
        q.append(w)
        if w['w'][-1] in '.,?!': C.append(q); q = []
    return C + ([q] if q else [])
CH = chunks(TL['caps']); fc = {}
def font(p, s): return fc.setdefault((p, s), ImageFont.truetype(p, s))
def words(im, parts, cy, f, maxw=950):
    """parts = [(text, colour)] centred on one line with a soft shadow"""
    sp = f.size * .27; ws = [f.getlength(t) for t, _ in parts]; tw = sum(ws) + sp * (len(parts) - 1)
    if tw > maxw: return words(im, parts, cy, font(f.path, int(f.size * maxw / tw)), maxw + 9)
    x0 = int((W - tw) / 2) - 40; box = (max(0, x0), int(cy - f.size), min(W, W - x0), int(cy + f.size)); sh = Image.new('L', (box[2] - box[0], box[3] - box[1]), 0); d = ImageDraw.Draw(sh); x = (W - tw) / 2; P = []
    for (t, c), w in zip(parts, ws): P.append((x, t, c)); d.text((x - box[0], f.size + 4), t, font=f, fill=255, anchor='lm', stroke_width=5, stroke_fill=255); x += w + sp
    a = sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(215, int(v * 1.25))); im.paste((12, 7, 5), box, a); d = ImageDraw.Draw(im)
    for x, t, c in P: d.text((x, cy), t, font=f, fill=c, anchor='lm', stroke_width=2, stroke_fill=(24, 13, 8))
yy, xx = np.mgrid[0:H // 4, 0:W // 4]; VG = 1 - .30 * np.clip(np.hypot((xx - W / 8) / (W / 8), (yy - H / 8) / (H / 8)) - .55, 0, 1) ** 1.5
VI = Image.fromarray((VG * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
def frame(i, cover=False):
    t = i / FPS; im = Image.open(f'{FD}/f_{i:05d}.jpg').convert('RGB')
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS); im = im.filter(ImageFilter.UnsharpMask(1.4, 55, 2))
    im = Image.composite(im, Image.new('RGB', (W, H), (6, 4, 6)), VI)
    for a, b, s1, s2 in HEAD:
        if a <= t < b:
            k = min(1, (t - a) / .18) if a > 0 else 1; y = 222 - int(26 * (1 - k) ** 2); words(im, [(s1, (255, 240, 214))], y, font(BIG, 104)); 
            if s2: words(im, [(s2, (255, 196, 66))], y + 128, font(BIG, 104))
    if not cover:
        c = next((q for j, q in enumerate(CH) if t >= q[0]['t0'] - .06 and (j + 1 == len(CH) or t < CH[j + 1][0]['t0'] - .06)), None)
        if c and t < c[-1]['t1'] + .5: words(im, [(w['w'], (190, 178, 165) if t < w['t0'] - .03 else (255, 205, 84) if t < w['t1'] + .06 else (255, 255, 255)) for w in c], 1500, font(CAP, 66))
    return im
def raw(i): return frame(i).tobytes()
if __name__ == '__main__':
    N = round(TL['duration'] * FPS); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', AU, '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', os.environ.get('CRF', '18'), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-t', str(TL['duration']), '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(raw, range(N), 6): p.stdin.write(b)
    p.stdin.close(); p.wait()
