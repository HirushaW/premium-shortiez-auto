"""Pictures + words -> film. comp.py <frames folder> <timeline> <audio> <out.mp4> [fps]"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageFilter
from multiprocessing import Pool
FD, TLF, AU, OUT = sys.argv[1:5]; FPS = int(sys.argv[5]) if len(sys.argv) > 5 else 30; W, H = 1080, 1920
TL = json.load(open(TLF)); FT = os.environ.get('FONTS', '/tmp/w/fonts'); BIG = f'{FT}/Rozha.ttf'; CAP = f'{FT}/InterDisplay-Black.otf'
GR = [float(x) for x in os.environ.get('GRADE', '').split(',') if x]   # colour, contrast: GRADE=1.25,1.10
def at(l, w, n=0): return [x['t0'] for x in TL['words'] if x['line'] == l and x['w'].lower().strip('.,?!').startswith(w)][n]
L = [x[0] for x in TL['lines']]
import importlib.util; _s = importlib.util.spec_from_file_location('heads', os.path.join(os.path.dirname(os.path.abspath(TLF)), 'heads.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); HEAD = _m.heads(at, L); _c = os.path.join(os.path.dirname(os.path.abspath(TLF)), 'cuts.json')   # headings live next to the timeline
if os.path.exists(_c) and not hasattr(_m, 'VOICE'):   # headings in plan times, some shots left out
    from warp import warp; _c = json.load(open(_c)); _X, _Y = warp(json.load(open(TLF.replace('timeline', 'plan'))), TL, _c); _i = lambda t: t if t < 0 or t > 90 else float(np.interp(t, _Y, _X)); HEAD = [(_i(a), _i(b), *r) for a, b, *r in HEAD if not any(p <= a and b <= q for p, q in _c)]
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
LABEL = os.environ.get('LABEL')   # words on paper labels, as on a woodblock print
def plate(im, rows, cy, k=1.):
    """rows = [([(text, colour)], font)] on one slip of paper with a carved edge"""
    out = []
    for parts, f in rows:
        while sum(f.getlength(t) for t, _ in parts) + f.size * .27 * (len(parts) - 1) > 850: f = font(f.path, f.size - 3)
        out.append((parts, f))
    wd = [sum(f.getlength(t) for t, _ in p) + f.size * .27 * (len(p) - 1) for p, f in out]; hs = [f.size * 1.16 for _, f in out]; bw, bh = max(wd) / 2 + 40, sum(hs) / 2 + 20; q = Image.new('RGBA', (W, int(bh * 2 + 30)), 0); d = ImageDraw.Draw(q); m = q.size[1] / 2; X0, X1, Y0, Y1 = W / 2 - bw, W / 2 + bw, m - bh, m + bh
    d.polygon([(X0 - 3, Y0 + 2), (W / 2, Y0 - 2), (X1 + 2, Y0 + 1), (X1 - 1, Y1 - 2), (W / 2, Y1 + 2), (X0 + 1, Y1)], fill=(240, 228, 197, 255), outline=(24, 25, 38, 255), width=5); d.rectangle((X0 + 11, Y0 + 11, X1 - 11, Y1 - 11), outline=(24, 25, 38, 255), width=2); y = Y0 + 20
    for (p, f), w, h in zip(out, wd, hs):
        x = (W - w) / 2
        for t, c in p: d.text((x, y + h / 2), t, font=f, fill=(*c, 255), anchor='lm'); x += f.getlength(t) + f.size * .27
        y += h
    if k < 1: q.putalpha(q.getchannel('A').point(lambda v: int(v * k)))
    im.paste(q, (0, int(cy - m)), q)
def frame(i, cover=False):
    t = i / FPS; im = Image.open(f'{FD}/f_{i:05d}.jpg').convert('RGB')
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS); im = im.filter(ImageFilter.UnsharpMask(1.4, 55, 2))
    if GR: im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(GR[0])).enhance(GR[1])
    if len(GR) > 2: im = im.point([min(255, round(255 * (1 - (1 - (v / 255) ** (1 / GR[2])) * 1)))for v in range(256)] * 3)   # third number: lighter middle tones
    if not LABEL: im = Image.composite(im, Image.new('RGB', (W, H), (6, 4, 6)), VI)
    for a, b, s1, s2 in HEAD:
        if a <= t < b:
            k = min(1, (t - a) / .18) if a > 0 else 1; y = 222 - int(26 * (1 - k) ** 2)
            if LABEL: plate(im, [([(s1, (24, 25, 38))], font(BIG, 92))] + ([([(s2, (190, 38, 22))], font(BIG, 92))] if s2 else []), y + (52 if s2 else 0), k); continue
            words(im, [(s1, (255, 240, 214))], y, font(BIG, 104)); 
            if s2: words(im, [(s2, (255, 196, 66))], y + 128, font(BIG, 104))
    if not cover:
        c = next((q for j, q in enumerate(CH) if t >= q[0]['t0'] - .06 and (j + 1 == len(CH) or t < CH[j + 1][0]['t0'] - .06)), None)
        if LABEL and c and t < c[-1]['t1'] + .5: plate(im, [([(w['w'], (172, 160, 136) if t < w['t0'] - .03 else (198, 40, 22) if t < w['t1'] + .06 else (24, 25, 38)) for w in c], font(CAP, 60))], 1500)
        elif c and t < c[-1]['t1'] + .5: words(im, [(w['w'], (190, 178, 165) if t < w['t0'] - .03 else (255, 205, 84) if t < w['t1'] + .06 else (255, 255, 255)) for w in c], 1500, font(CAP, 66))
    return im
def raw(i): return frame(i).tobytes()
if __name__ == '__main__':
    N = round(TL['duration'] * FPS); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', AU, '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', os.environ.get('CRF', '18'), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-t', str(TL['duration']), '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(raw, range(N), 6): p.stdin.write(b)
    p.stdin.close(); p.wait()
