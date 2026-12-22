#!/usr/bin/env python3
"""Paper-collage thumbnails. Usage: python3 thumb.py <out.png> <16:9|9:16> <sheet> <pic[,pic2]> "WORD|WORD2|!BIG" [accent]
Text: max 3 strips, 1-3 words each. '!' = biggest strip."""
import sys, os, base64
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
TEX = '/tmp/claude-0/-home-user/a3d54266-28fa-5333-b88e-cd7c7d514032/scratchpad/pc/public/tex'
FONT = '/tmp/claude-0/-home-user/a3d54266-28fa-5333-b88e-cd7c7d514032/scratchpad/pc/node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2'
CHROME = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'
PAL = {'cream': ('#EFE6D2', '#1B1A17'), 'vermilion': ('#D9381E', '#FFF4DC'), 'marigold': ('#F2A71B', '#1B1A17'), 'indigo': ('#1F2F6B', '#FFE7A8'),
       'ink': ('#1B1A17', '#F2A71B'), 'teal': ('#167A72', '#FFF4DC')}

def b64(p, mime): return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()

def make(out, fmt, sheet, pics, text, order=('marigold', 'vermilion', 'cream')):
    W, H = (1280, 720) if fmt == '16:9' else (1080, 1920)
    strips = text.split('|')
    imgs = ''.join(f'<img class="pic p{i}" src="{b64(os.path.join(HERE, "lib", "cut", p + ".png"), "image/png")}">' for i, p in enumerate(pics.split(',')))
    words = ''
    for i, s in enumerate(strips):
        big = s.startswith('!'); s = s.lstrip('!'); key = order[i % len(order)]
        sz = (150 if big else 104) if fmt == '16:9' else (210 if big else 150)
        rot = [-4, 3, -2][i % 3]
        words += (f'<div class="w" style="transform:rotate({rot}deg);font-size:{sz}px;color:{PAL[key][1]};'
                  f'background-image:url({b64(os.path.join(TEX, f"strip_{key}.webp"), "image/webp")})">{s}</div>')
    badge = b64(os.path.join(HERE, 'lib', 'cut', 'play_badge.png'), 'image/png')
    land = fmt == '16:9'
    html = f'''<html><head><style>
@font-face{{font-family:A;src:url({b64(FONT, "font/woff2")})}}
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:url({b64(os.path.join(TEX, f"sheet_{sheet}.webp"), "image/webp")}) center/cover}}
.pic{{position:absolute;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.45))}}
{'.p0{left:30px;top:40px;height:640px;transform:rotate(-4deg)} .p1{left:330px;top:330px;height:340px;transform:rotate(6deg)}' if land else '.p0{left:90px;top:120px;width:900px;transform:rotate(-3deg)} .p1{left:560px;top:700px;width:440px;transform:rotate(6deg)}'}
.words{{position:absolute;{'left:600px;top:60px;width:660px' if land else 'left:60px;top:1060px;width:960px'};display:flex;flex-direction:column;align-items:flex-start;gap:14px}}
.w{{font-family:A;line-height:1.18;padding:.04em .42em .12em;background-size:100% 100%;white-space:nowrap;filter:drop-shadow(5px 10px 7px rgba(0,0,0,.45))}}
.badge{{position:absolute;{'right:22px;bottom:18px;width:96px' if land else 'right:40px;top:40px;width:130px'}}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 60%,rgba(20,10,0,.38))}}
</style></head><body><div class="vig"></div>{imgs}<div class="words">{words}</div><img class="badge" src="{badge}"></body></html>'''
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME); pg = b.new_page(viewport={'width': W, 'height': H})
        pg.set_content(html); pg.wait_for_timeout(300)
        # shrink any strip wider than its column
        pg.evaluate('''()=>{const c=document.querySelector('.words');for(const w of document.querySelectorAll('.w')){let s=parseFloat(w.style.fontSize);while(w.scrollWidth>c.clientWidth&&s>40){s-=4;w.style.fontSize=s+'px'}}}''')
        pg.screenshot(path=out); b.close()
    print('thumb', out)

if __name__ == '__main__':
    a = sys.argv[1:]
    make(a[0], a[1], a[2], a[3], a[4], tuple(a[5].split(',')) if len(a) > 5 else ('marigold', 'vermilion', 'cream'))
