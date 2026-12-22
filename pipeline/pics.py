#!/usr/bin/env python3
"""Render lib/svg/*.svg (hand-drawn paper-cut illustrations) to sticker PNGs in lib/cut/ with a cream scissor margin.
Usage: python3 pics.py [name ...]   (no names = only new or changed files)"""
import os, sys, glob
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SVG, CUT = os.path.join(HERE, 'lib', 'svg'), os.path.join(HERE, 'lib', 'cut')
os.makedirs(CUT, exist_ok=True)

def sticker(png, margin=16):
    im = Image.open(png).convert('RGBA')
    a = im.split()[3]
    grown = a.filter(ImageFilter.MaxFilter(margin * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
    grown = grown.point(lambda v: 255 if v > 90 else 0)
    # wobble the margin edge slightly so it looks hand-cut
    arr = np.array(grown); h, w = arr.shape
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    base = Image.new('RGBA', im.size, (244, 236, 218, 255)); base.putalpha(Image.fromarray(arr))
    out.alpha_composite(base); out.alpha_composite(im)
    out = out.crop(out.getbbox())
    out.save(png)

def main(names):
    files = sorted(glob.glob(os.path.join(SVG, '*.svg')))
    todo = []
    for f in files:
        n = os.path.basename(f)[:-4]; dst = os.path.join(CUT, n + '.png')
        if (names and n in names) or (not names and (not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(f))):
            todo.append((f, dst))
    if not todo: print('nothing to render'); return
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'); pg = b.new_page(viewport={'width': 1200, 'height': 1200})
        for f, dst in todo:
            svg = open(f).read()
            pg.set_content(f'<html><body style="margin:0;background:transparent">'
                           f'<div id="s" style="display:inline-block;padding:40px">{svg}</div></body></html>')
            pg.locator('#s').screenshot(path=dst, omit_background=True)
            sticker(dst); print('ok', os.path.basename(dst))
        b.close()
    # contact sheet
    ims = [Image.open(os.path.join(CUT, os.path.basename(f)[:-4] + '.png')) for f, _ in todo]
    th = [im.copy() for im in ims]; [t.thumbnail((300, 300)) for t in th]
    cols = 5; rows = (len(th) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 310, rows * 310), (90, 80, 70))
    for i, t in enumerate(th): sheet.paste(t, (i % cols * 310 + 5, i // cols * 310 + 5), t)
    sheet.save(os.path.join(HERE, 'lib', '_sheet.jpg'))

if __name__ == '__main__':
    main(sys.argv[1:])
