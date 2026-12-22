#!/usr/bin/env python3
"""Premium Shortiez series thumbnails / covers (design system v1, 11 Dec 2026).

Usage:
  python3 thumbs.py                 # every video in /mnt/project-files/videos + memes
  python3 thumbs.py s110-foo s111-bar   # only these ids (new Shorts: run after build.py)

Writes /mnt/project-files/brand/thumbnails/out/<id>.jpg (1080x1920, <2 MB) and copies it to
/mnt/project-files/videos/<id>/thumb.jpg. One master works for YouTube Shorts thumbnail,
Instagram Reel cover, Facebook Reel thumbnail and TikTok cover: everything important sits
inside the centre 1080x1350 (IG 4:5 crop) and the centre 1080x1080 band (YT shelf/FB crop).
Series come from the spec 'series' code + meta tags. See DESIGN.md.
"""
import json, os, sys, glob, base64, html, subprocess, shutil

ROOT = '/mnt/project-files'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
CUT = f'{ROOT}/pipeline/lib/cut'
SPECS = f'{ROOT}/pipeline/specs'
GENERIC = {'question', 'money', 'newspaper', 'family', 'play_badge', 'scales'}

# Per-video overrides: (hook lines, pic). '!' marks the big line.
OVERRIDE = {
 's103-mars-no-suit': (['NO SPACESUIT', '!ON MARS'], 'desert'),
 's50-venus-day': (['1 DAY >', '!1 YEAR'], None),
 's43-andromeda': (['6× BIGGER', '!THAN THE MOON'], None),
 's21-celeste-warm-tea': (['THE WARM TEA', '!WAS FAKE'], None),
 's22-celeste-answer': (['10 PEOPLE', '!VANISHED'], None),
 's38-wow-signal': (['72 SECONDS', '!WOW!'], None),
 's17-rogue-wave': (['25 METRES', '!IMPOSSIBLE?'], None),
 's05-ancient-rome-day': (['YOU WOULDN\'T', '!SURVIVE', 'ANCIENT ROME'], None),
 's12-legionary-kit': (['COULD YOU', '!CARRY THIS?'], None),
 's36-earth-tunnel': (['JUMP', '!THROUGH EARTH'], None),
 's04-mary-celeste-today': (['4 DEC 1872', '!GHOST SHIP'], None),
 's52-great-wall-space': (['GREAT WALL', '!FROM SPACE?'], None),
 's60-mammoth-pyramids': (['MAMMOTHS', '!+ PYRAMIDS'], 'pyramid'),
 's62-dinosaur-impact': (['WHAT KILLED', '!THE DINOSAURS'], 'fireball'),
 's72-franklin-ships': (['LOST 1845', '!FOUND'], None),
 's95-hp-garage': (['$538', '!GARAGE'], None),
 's99-scifi-europa': (['EUROPA', '!2091'], None),
 'l01-7-mysteries-solved': (['7 MYSTERIES', '!SOLVED'], 'magnifier'),
}

# Series look. bg = page, ink = hook text, strip = hook strip fill, label = chip text.
SERIES = {
 'WI':  dict(name='WHAT IF?',        bg='#070a1c', bg2='#1b2160', strip='#f2c14e', ink='#070a1c', big='#f2c14e', bigink='#070a1c', chip='#f2c14e', chipink='#070a1c', motif='stars'),
 'HU':  dict(name='YOU IN HISTORY',  bg='#efe3c6', bg2='#d9c79c', strip='#7a1e14', ink='#fff4dc', big='#070a1c', bigink='#f2c14e', chip='#7a1e14', chipink='#f2c14e', motif='parchment'),
 'FS':  dict(name='FINALLY SOLVED',  bg='#0b0f14', bg2='#1f2a33', strip='#efe3c6', ink='#0b0f14', big='#f2c14e', bigink='#0b0f14', chip='#d9381e', chipink='#fff4dc', motif='casefile'),
 'OTD': dict(name='ON THIS DAY',     bg='#f2c14e', bg2='#e0a722', strip='#070a1c', ink='#f2c14e', big='#fff4dc', bigink='#070a1c', chip='#070a1c', chipink='#f2c14e', motif='calendar'),
 'EF':  dict(name='EMPIRE FILES',    bg='#0d2a20', bg2='#123d2e', strip='#f2c14e', ink='#0d2a20', big='#fff4dc', bigink='#0d2a20', chip='#f2c14e', chipink='#0d2a20', motif='ledger'),
 'SF':  dict(name='SCI-FI TALES',    bg='#160a2e', bg2='#3a1466', strip='#55e0d0', ink='#160a2e', big='#f2c14e', bigink='#160a2e', chip='#55e0d0', chipink='#160a2e', motif='stars'),
 'MEME':dict(name='PREMIUM SHORTIEZ',bg='#070a1c', bg2='#1b2160', strip='#f2c14e', ink='#070a1c', big='#f2c14e', bigink='#070a1c', chip='#f2c14e', chipink='#070a1c', motif='stars'),
}


def b64(p, mime='image/png'):
    return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()


def series_of(vid, spec, meta):
    tags = ' '.join(meta.get('tags', [])).lower()
    if 'on this day' in tags or 'onthisday' in meta.get('cap', '').lower():
        return 'OTD'
    s = spec.get('series', 'FS')
    return s if s in SERIES else 'FS'


def stations(spec):
    st = spec.get('stations')
    if not st:
        st = [s for ch in spec.get('chapters', []) for s in ch.get('stations', [])]
    return st


def pick(vid, spec):
    st = stations(spec)
    ov = OVERRIDE.get(vid)
    words = list(ov[0]) if ov else list(st[0].get('words', []))
    pic = ov[1] if ov and ov[1] else None
    if not pic:
        for s in st:
            p = s.get('pic')
            if p and p not in GENERIC and os.path.exists(f'{CUT}/{p}.png'):
                pic = p; break
    if not pic:
        pic = st[0].get('pic') or 'question'
    if len(words) > 3:
        words = words[:3]
    if not any(w.startswith('!') for w in words):
        words[-1] = '!' + words[-1]
    return words, pic


MOTIF_CSS = {
 'stars': lambda c: f"radial-gradient(ellipse at 50% 38%, {c['bg2']} 0%, {c['bg']} 62%)",
 'parchment': lambda c: f"radial-gradient(ellipse at 50% 40%, {c['bg']} 40%, {c['bg2']} 100%)",
 'casefile': lambda c: f"radial-gradient(ellipse at 50% 38%, {c['bg2']} 0%, {c['bg']} 65%)",
 'calendar': lambda c: f"radial-gradient(ellipse at 50% 40%, {c['bg']} 45%, {c['bg2']} 100%)",
 'ledger': lambda c: f"repeating-linear-gradient(0deg, transparent 0 58px, rgba(242,193,78,.10) 58px 60px), radial-gradient(ellipse at 50% 40%, {c['bg2']} 0%, {c['bg']} 70%)",
}

STAR_SVG = ''.join(
    f'<circle cx="{(i*397)%1080}" cy="{(i*733)%1920}" r="{1.2+(i%4)*0.9}" fill="#fff" opacity="{0.25+(i%5)*0.12:.2f}"/>'
    for i in range(1, 140))


def motif_layer(c):
    m = c['motif']
    if m == 'stars':
        return f'<svg class="layer" viewBox="0 0 1080 1920">{STAR_SVG}</svg>'
    if m == 'casefile':  # manila folder behind the sticker + red SOLVED stamp
        return '<div class="folder"></div>'
    if m == 'calendar':
        return '<div class="calpage"><div class="rings"></div></div>'
    if m == 'parchment':
        return '<div class="frame"></div>'
    if m == 'ledger':
        return '<div class="coinrow">$ $ $</div>'
    return ''


def strip_html(words, c):
    out, rots = [], [-3, 2.5, -1.5]
    for i, w in enumerate(words):
        big = w.startswith('!'); w = w.lstrip('!')
        fill, ink = (c['big'], c['bigink']) if big else (c['strip'], c['ink'])
        size = (130 if big else 80) if len(words) > 2 else (150 if big else 92)
        out.append(f'<div class="w{" big" if big else ""}" data-s="{size}" style="font-size:{size}px;background:{fill};color:{ink};'
                   f'transform:rotate({rots[i % 3]}deg)">{html.escape(w)}</div>')
    return ''.join(out)


def page(vid, words, pic, sk, logo):
    c = SERIES[sk]
    pic_src = b64(f'{CUT}/{pic}.png')
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}
body{{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Inter Display','Inter',sans-serif;background:{MOTIF_CSS[c['motif']](c)}}}
.layer{{position:absolute;inset:0;width:1080px;height:1920px}}
.grain{{position:absolute;inset:0;opacity:.20;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/></filter><rect width='300' height='300' filter='url(%23n)' opacity='.9'/></svg>")}}
.chip{{position:absolute;left:50%;top:318px;transform:translateX(-50%) rotate(-2deg);background:{c['chip']};color:{c['chipink']};font-weight:900;font-size:58px;letter-spacing:.06em;padding:14px 38px 16px;white-space:nowrap;
 clip-path:polygon(0 8%,3% 0,20% 6%,40% 1%,62% 7%,83% 0,100% 5%,98% 50%,100% 94%,80% 100%,58% 94%,37% 100%,16% 95%,0 100%,2% 50%);filter:drop-shadow(0 8px 6px rgba(0,0,0,.35))}}
.pic{{position:absolute;left:50%;top:430px;transform:translateX(-50%) rotate(-3deg);max-width:820px;max-height:700px;filter:drop-shadow(10px 18px 14px rgba(0,0,0,.5))}}
.words{{position:absolute;left:60px;right:60px;top:1150px;display:flex;flex-direction:column;align-items:center;gap:10px}}
.w{{font-weight:900;line-height:1.02;letter-spacing:-.01em;padding:.10em .34em .14em;white-space:nowrap;text-transform:uppercase;
 clip-path:polygon(0 6%,4% 0,25% 5%,50% 0,75% 6%,100% 1%,99% 48%,100% 96%,76% 100%,51% 94%,27% 100%,2% 95%,1% 50%);filter:drop-shadow(0 10px 8px rgba(0,0,0,.4))}}
.brand{{position:absolute;left:50%;top:1592px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;color:{'#070a1c' if c['motif'] in ('parchment','calendar') else '#f2c14e'};font-weight:800;font-size:34px;letter-spacing:.14em;white-space:nowrap}}
.brand img{{width:64px;height:64px;border-radius:50%;border:3px solid #f2c14e}}
.folder{{position:absolute;left:110px;top:400px;width:860px;height:760px;background:#c9a86a;transform:rotate(2deg);border-radius:10px;box-shadow:0 16px 30px rgba(0,0,0,.55)}}
.folder:before{{content:'';position:absolute;left:30px;top:-46px;width:300px;height:60px;background:#c9a86a;border-radius:12px 12px 0 0}}
.stamp{{position:absolute;z-index:5;right:60px;top:930px;transform:rotate(-14deg);border:10px solid #d9381e;color:#d9381e;font-weight:900;font-size:84px;padding:4px 24px;letter-spacing:.08em;opacity:.92;background:rgba(255,244,220,.0)}}
.calpage{{position:absolute;left:120px;top:400px;width:840px;height:740px;background:#fff4dc;transform:rotate(-2deg);box-shadow:0 16px 30px rgba(0,0,0,.35);border-top:70px solid #d9381e}}
.rings{{position:absolute;left:80px;right:80px;top:-95px;height:50px;background:radial-gradient(circle at 25px 25px,#070a1c 14px,transparent 15px) 0 0/120px 50px repeat-x}}
.frame{{position:absolute;inset:250px 40px 300px;border:6px double #7a1e14;opacity:.55}}
.coinrow{{position:absolute;left:0;right:0;top:1090px;text-align:center;color:rgba(242,193,78,.18);font-weight:900;font-size:120px;letter-spacing:.6em}}
</style></head><body>
{motif_layer(c)}
<div class="grain"></div>
<div class="chip">{html.escape(c['name'])}</div>
<img class="pic" src="{pic_src}">{'<div class="stamp">SOLVED</div>' if c['motif']=='casefile' else ''}
<div class="words">{strip_html(words, c)}</div>
<div class="brand"><img src="{logo}">PREMIUM SHORTIEZ</div>
</body></html>'''


def meme_page(mdir, logo):
    c = SERIES['MEME']
    card = b64(f'{mdir}/01.jpg', 'image/jpeg')
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Inter Display',sans-serif;background:{MOTIF_CSS['stars'](c)}}}
.layer{{position:absolute;inset:0}}
.card{{position:absolute;left:40px;top:285px;width:1000px;transform:rotate(-1.5deg);box-shadow:0 18px 30px rgba(0,0,0,.6);border:10px solid #fff4dc}}
.chip{{position:absolute;left:50%;top:200px;transform:translateX(-50%) rotate(-2deg);background:#f2c14e;color:#070a1c;font-weight:900;font-size:54px;padding:12px 36px;letter-spacing:.06em}}
.brand{{position:absolute;left:50%;top:1600px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;color:#f2c14e;font-weight:800;font-size:34px;letter-spacing:.14em;white-space:nowrap}}
.brand img{{width:64px;height:64px;border-radius:50%;border:3px solid #f2c14e}}
</style></head><body><svg class="layer" viewBox="0 0 1080 1920">{STAR_SVG}</svg>
<div class="chip">MEME DROP</div><img class="card" src="{card}">
<div class="brand"><img src="{logo}">PREMIUM SHORTIEZ</div></body></html>'''


def jobs(only):
    logo = b64(f'{ROOT}/brand/youtube-avatar-800x800.png')
    todo = []
    for vdir in sorted(glob.glob(f'{ROOT}/videos/*/')):
        vid = os.path.basename(vdir.rstrip('/'))
        if only and vid not in only: continue
        sp = f'{SPECS}/{vid}.json'
        if not os.path.exists(sp) or not os.path.exists(f'{vdir}/meta.json'): continue
        spec, meta = json.load(open(sp)), json.load(open(f'{vdir}/meta.json'))
        sk = series_of(vid, spec, meta)
        words, pic = pick(vid, spec)
        todo.append(dict(id=vid, series=sk, words=words, pic=pic, html=page(vid, words, pic, sk, logo), dest=f'{vdir}/thumb.jpg'))
    for mdir in sorted(glob.glob(f'{ROOT}/memes/m*/')):
        mid = os.path.basename(mdir.rstrip('/'))
        if only and mid not in only: continue
        if os.path.exists(f'{mdir}/01.jpg'):
            todo.append(dict(id=mid, series='MEME', words=[], pic='', html=meme_page(mdir, logo), dest=f'{mdir}/thumb.jpg'))
    return todo


def main():
    only = set(sys.argv[1:])
    os.makedirs(f'{OUT}/html', exist_ok=True)
    todo = jobs(only)
    for j in todo:
        open(f'{OUT}/html/{j["id"]}.html', 'w').write(j['html'])
    subprocess.run(['node', os.path.join(HERE, 'render.js'), f'{OUT}/html', OUT] + [j['id'] for j in todo], check=True)
    index = {}
    if os.path.exists(f'{OUT}/index.json'):
        index = json.load(open(f'{OUT}/index.json'))
    for j in todo:
        shutil.copy(f'{OUT}/{j["id"]}.jpg', j['dest'])
        index[j['id']] = dict(series=j['series'], words=j['words'], pic=j['pic'])
    json.dump(index, open(f'{OUT}/index.json', 'w'), indent=1)
    print('done', len(todo))


if __name__ == '__main__':
    main()
