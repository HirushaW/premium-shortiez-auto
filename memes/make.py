"""Premium Shortiez memes and trend posts: HTML cards rendered with Playwright.
python3 make.py  -> /mnt/project-files/memes/<post>/<nn>.jpg (1080x1350, 4:5)."""
import base64, os, random, pathlib

ROOT = pathlib.Path('/mnt/project-files/memes')
CUT = pathlib.Path('/mnt/project-files/pipeline/lib/cut')
GOLD, BG, CREAM, RED, TEAL = '#f2c14e', '#070a1c', '#f4ead5', '#e4572e', '#3fb8af'


def st(name, w, x, y, rot=0, z=2):
    d = base64.b64encode((CUT / f'{name}.png').read_bytes()).decode()
    return (f'<img src="data:image/png;base64,{d}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;'
            f'transform:rotate({rot}deg);z-index:{z};filter:drop-shadow(6px 10px 8px rgba(0,0,0,.5))">')


def emo(chars, size, x, y, rot=0, z=2):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;border-radius:50%;background:{CREAM};'
            f'border:8px solid #fff;display:flex;align-items:center;justify-content:center;font-size:{int(size*.5)}px;transform:rotate({rot}deg);'
            f'z-index:{z};box-shadow:6px 10px 8px rgba(0,0,0,.5);font-family:Noto Color Emoji">{chars}</div>')


def tape(x, y, rot, w=170):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:46px;transform:rotate({rot}deg);'
            f'background:rgba(242,193,78,.72);z-index:5;box-shadow:0 2px 3px rgba(0,0,0,.25)"></div>')


def card(html, x, y, w, rot, bg=CREAM, color='#1b1b1b', pad=34, size=54, weight=800, z=3, extra=''):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);background:{bg};'
            f'color:{color};padding:{pad}px;font-size:{size}px;font-weight:{weight};line-height:1.12;z-index:{z};'
            f'box-shadow:8px 14px 0 rgba(0,0,0,.35);border-radius:6px;{extra}">{html}</div>')


def stars(seed, h=1340):
    r = random.Random(seed)
    return ''.join(f'<div style="position:absolute;left:{r.randint(0,1070)}px;top:{r.randint(0,h)}px;width:{s}px;height:{s}px;'
                   f'background:#f4ead5;opacity:{r.uniform(.25,.8):.2f};border-radius:2px;transform:rotate({r.randint(0,45)}deg)"></div>'
                   for s in [r.choice([4, 5, 7, 9]) for _ in range(70)])


VERT = os.environ.get('VERT') == '1'


def page(body, seed=1, badge=True, n=None):
    mark = ('<div style="position:absolute;left:0;right:0;bottom:34px;text-align:center;font:700 30px Inter Display;'
            f'color:{GOLD};letter-spacing:2px;z-index:9">@premiumshortiez</div>') if badge else ''
    num = (f'<div style="position:absolute;right:46px;top:40px;font:800 30px Inter Display;color:{BG};background:{GOLD};'
           f'padding:6px 18px;border-radius:30px;z-index:9">{n}</div>') if n else ''
    return f'''<html><head><style>
body{{margin:0;width:1080px;height:{1920 if VERT else 1350}px;overflow:hidden;font-family:'Inter Display';
background:radial-gradient(ellipse at 30% 20%,#1c1f4a 0%,{BG} 70%);position:relative}}
body:after{{content:"";position:absolute;inset:0;z-index:8;pointer-events:none;opacity:.10;
background-image:repeating-linear-gradient(17deg,#fff 0 1px,transparent 1px 5px),repeating-linear-gradient(-71deg,#000 0 1px,transparent 1px 7px)}}
b{{color:{RED}}} i{{font-style:normal;color:{GOLD}}}
#wrap{{position:absolute;left:0;top:{285 if VERT else 0}px;width:1080px;height:1350px}}
</style></head><body>{stars(seed)}{stars(seed+500, 1910) if VERT else ''}<div id="wrap">{body}{mark}{num}</div></body></html>'''


POSTS = {}

# 1. Voyager 1 reply meme
POSTS['m01-voyager-reply'] = [page(
    card('Me waiting for my crush to text back:', 70, 90, 600, -3, size=60)
    + st('smartphone', 260, 760, 70, 12)
    + card('<span style="font-size:150px;line-height:1">2 hrs</span>', 150, 330, 380, 2, bg=GOLD, size=60)
    + card('NASA waiting for Voyager 1 to text back:', 360, 640, 650, 3, size=60)
    + tape(560, 620, -8)
    + st('voyager', 430, 40, 700, -10)
    + card('<span style="font-size:118px;line-height:1">24 hrs</span><br><span style="font-size:34px">each way. Every message.</span>',
           540, 930, 470, -2, bg=RED, color='#fff', size=50)
    + card('Voyager 1 is now one light-day from Earth (18 Nov 2026)', 90, 1160, 900, 0, bg='transparent', color=CREAM,
           size=32, weight=600, pad=0, extra='box-shadow:none;text-align:center'),
    seed=11)]

# 2. Things older than you think (carousel)
older = [
    ('Oxford University', 'was teaching students by 1096.', 'The Aztec city of Tenochtitlan was founded in 1325.', 'university'),
    ('Nintendo', 'was founded in 1889.', 'It started by making hand-painted hanafuda playing cards.', 'hanafuda'),
    ('Cleopatra', 'lived closer in time to the Moon landing...', '...than to the building of the Great Pyramid.', 'moon_landing'),
    ('The fax machine', 'was patented in 1843.', 'The telephone came 33 years later, in 1876.', 'telegraph'),
    ('Sharks', 'swam the oceans around 450 million years ago.', 'The first trees showed up around 385 million years ago.', 'EMO:🦈🌳'),
]
slides = [page(
    card('Things that are<br><i style="font-size:120px;line-height:1">OLDER</i><br>than you think', 90, 200, 800, -3, bg=BG,
         color=CREAM, size=92, extra=f'border:5px solid {GOLD}')
    + st('pyramid', 380, 620, 760, 6) + st('hanafuda', 300, 90, 800, -12) + tape(140, 180, -6)
    + card('Keep watching' if VERT else 'Swipe ➜', 380, 1140, 300, 2, bg=GOLD, size=48), seed=21)]
for k, (who, a, b_, s) in enumerate(older, 1):
    slides.append(page(
        (emo(s[4:], 460, 310, 150, 4) if s.startswith('EMO:') else st(s, 520, 280, 130, random.Random(k).choice([-8, -4, 5, 9])))
        + card(f'<i style="color:{RED}">{who}</i> {a}', 80, 690, 900, -2, size=62) + tape(430, 670, 4)
        + card(b_, 150, 1000, 820, 2, bg=GOLD, size=46, weight=700), seed=21 + k, n=f'{k}/5'))
slides.append(page(
    card('Which one surprised you most?<br><br><i style="color:#e4572e">Comment the number</i> 👇', 100, 380, 860, -2, size=70)
    + st('question', 260, 400, 760, 6) + tape(420, 360, -4), seed=29))
POSTS['m02-older-than-you-think'] = slides

# 3. GTA 6 vs Great Pyramid
POSTS['m03-gta-pyramid'] = [page(
    card('Ancient Egyptians building the Great Pyramid:', 70, 90, 620, -3, size=56)
    + st('pyramid', 330, 700, 60, 8)
    + card('<span style="font-size:110px;line-height:1">~20 years</span><br><span style="font-size:34px">built by hand, block by block</span>', 120, 360, 560, 2, bg=GOLD, size=40)
    + card('Gamers waiting for the next GTA after 2013:', 340, 650, 670, 3, size=56) + tape(560, 630, -7)
    + st('tv_stream', 340, 50, 760, -8)
    + card('<span style="font-size:110px;line-height:1">13 years</span><br><span style="font-size:34px">and it still felt longer</span>', 470, 940, 540, -2, bg=RED, color='#fff', size=40)
    + card('GTA VI finally launched on 19 Nov 2026', 90, 1180, 900, 0, bg='transparent', color=CREAM, size=32, weight=600, pad=0,
           extra='box-shadow:none;text-align:center'), seed=31)]

# 4. Voyager 1 "Wrapped"
rows = [('Top track', 'Johnny B. Goode<br><span style="font-size:30px">(it really is on the Golden Record)</span>'),
        ('Years on tour', '49'), ('Distance from home', '1 light-day<br><span style="font-size:30px">25.9 billion km</span>'),
        ('Reply time', '24 hours, one way')]
body = card('Voyager 1’s<br><i style="font-size:104px;line-height:1">2026 Wrapped</i>', 80, 80, 640, -3, bg=BG, color=CREAM, size=70,
            extra=f'border:5px solid {GOLD}') + st('golden_record', 330, 700, 70, 10)
for k, (a, b_) in enumerate(rows):
    body += card(f'<span style="font-size:30px;font-weight:700;color:#6a5a3a;letter-spacing:2px">{a.upper()}</span><br>{b_}',
                 110 + (k % 2) * 40, 420 + k * 205, 860, (-1.5, 1.5)[k % 2], bg=(CREAM, GOLD)[k % 2], size=56, pad=26)
POSTS['m04-voyager-wrapped'] = [page(body + tape(470, 400, 5), seed=41)]

# 5. Animals that went to space before you (carousel)
animals = [('1947', 'Fruit flies', 'rode a V-2 rocket and came back alive. The first animals sent to space on purpose.', '🪰'),
           ('1957', 'Laika the dog', 'was the first animal to orbit Earth, aboard Sputnik 2.', '🐕'),
           ('1961', 'Ham the chimp', 'flew on a Mercury rocket and pulled levers on cue. Then he got a banana pellet.', '🐒'),
           ('1963', 'Félicette', 'became the first cat in space, on a French rocket.', '🐈'),
           ('1968', 'Two tortoises', 'flew around the Moon on Zond 5. They beat humans there by three months.', '🐢')]
slides = [page(
    card('Animals that went to <i>space</i><br>before you did', 80, 230, 900, -3, bg=BG, color=CREAM, size=92, extra=f'border:5px solid {GOLD}')
    + st('earth', 420, 560, 760, 8) + emo('🐕', 240, 150, 800, -10) + emo('🐢', 200, 420, 980, 8) + tape(420, 210, 5)
    + card('Keep watching' if VERT else 'Swipe ➜', 140, 1150, 300, -2, bg=GOLD, size=48), seed=51)]
for k, (yr, who, what, s) in enumerate(animals, 1):
    slides.append(page(
        card(f'<span style="font-size:150px;line-height:1">{yr}</span>', 80, 110, 470, -4, bg=GOLD, size=60)
        + emo(s, 380, 620, 120, random.Random(k * 3).choice([-9, 6, 10]))
        + card(f'<i style="color:{RED}">{who}</i> {what}', 90, 640, 890, 2, size=60) + tape(440, 620, -5),
        seed=51 + k, n=f'{k}/5'))
slides.append(page(
    card('Which one would you send next?<br><br><i style="color:#e4572e">Wrong answers only</i> 👇', 100, 400, 860, -2, size=70)
    + st('question', 260, 400, 780, -6) + tape(400, 380, 5), seed=59))
POSTS['m05-animals-in-space'] = slides

# 6. Geminids guide (save-able)
POSTS['m06-geminids'] = [page(
    card('Save this 📌<br><i style="font-size:110px;line-height:1">Geminids</i><br>meteor shower', 80, 80, 640, -3, bg=BG, color=CREAM,
         size=66, extra=f'border:5px solid {GOLD}') + st('fireball', 330, 700, 60, 18)
    + card('<span style="font-size:30px;color:#6a5a3a;letter-spacing:2px">WHEN</span><br>Night of 13 Dec into 14 Dec', 110, 480, 860, -1.5, size=56, pad=26)
    + card('<span style="font-size:30px;color:#6a5a3a;letter-spacing:2px">HOW MANY</span><br>Up to 150 meteors an hour<br><span style="font-size:32px">in very dark skies</span>', 150, 690, 820, 1.5, bg=GOLD, size=56, pad=26)
    + card('<span style="font-size:30px;color:#6a5a3a;letter-spacing:2px">BEST TIME</span><br>After midnight. The thin Moon sets early.', 110, 950, 860, -1.5, size=52, pad=26)
    + tape(460, 460, 5) + st('moon_dark', 170, 880, 1110, 0), seed=61)]

# 7. Dunesday poll
POSTS['m07-dunesday'] = [page(
    card('18 December 2026.<br>One ticket.<br><i>Choose wisely.</i>', 80, 90, 700, -3, bg=BG, color=CREAM, size=80, extra=f'border:5px solid {GOLD}')
    + st('popcorn', 260, 790, 80, 12)
    + st('desert', 420, 40, 560, -6) + card('🅰 Dune: Part Three', 40, 930, 470, -3, bg=GOLD, size=50)
    + st('explosion', 400, 620, 540, 7) + card('🅱 Avengers: Doomsday', 560, 950, 480, 3, bg=RED, color='#fff', size=48)
    + card('VS', 460, 700, 160, 0, bg=CREAM, size=70, extra='text-align:center;border-radius:50%')
    + card('Comment A or B 👇', 300, 1150, 480, -1, bg=CREAM, size=48, extra='text-align:center'), seed=71)]


if __name__ == '__main__':
    for pid, pages in POSTS.items():
        d = ROOT / pid
        d.mkdir(parents=True, exist_ok=True)
        for i, html in enumerate(pages, 1):
            (d / (f'v{i:02d}.html' if VERT else f'{i:02d}.html')).write_text(html)
        print(pid, len(pages))
