"""Metadata for Shorts s08+ (Shorts-only plan from 30 Nov 2026). Times are Sri Lanka (+05:30)."""
import json, os, importlib.util
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
spec = importlib.util.spec_from_file_location('w2', '/mnt/project-files/pipeline/meta_week2.py')
src = open('/mnt/project-files/pipeline/meta_week2.py').read().split('for vid, m in M.items()')[0]
ns = {}; exec(src, ns); W2 = {k: v for k, v in ns['M'].items() if v['type'] == 'short'}
NEW = {
 's15-the-bloop': ("The Bloop: The Ocean Sound Nobody Could Explain #shorts", "In 1997 the ocean made a sound louder than any animal. Here's what it really was. #thebloop #ocean #mystery #solved", "Source: NOAA Pacific Marine Environmental Laboratory, Acoustics Program.", ['the bloop', 'ocean mystery', 'icequake', 'finally solved']),
 's16-blood-falls': ("Why This Antarctic Glacier Looks Like It's Bleeding #shorts", "Blood Falls, Antarctica: not blood, not algae. Rust. #bloodfalls #antarctica #science #mystery", "Sources: Badgeley et al., Journal of Glaciology (2017); Livi et al., Frontiers in Astronomy and Space Sciences (2023).", ['blood falls', 'antarctica', 'science', 'finally solved']),
 's17-rogue-wave': ("The 25-Metre Wave Scientists Said Couldn't Exist #shorts", "Sailors said giant waves came from nowhere. In 1995, a laser proved it. #roguewave #ocean #draupner #science", "Source: Haver, Draupner wave measurement (2004).", ['rogue wave', 'draupner wave', 'ocean', 'finally solved']),
 's18-king-car-park': ("The King Found Under a Car Park #shorts", "Richard III was missing for 500 years. He was under a car park in Leicester. #history #richardiii #archaeology #historyfacts", "Source: University of Leicester, Richard III discovery and DNA results (2012-2013).", ['richard iii', 'king in the car park', 'archaeology', 'history unboxed']),
 's19-otzi-murder': ("Europe's Oldest Mummy Was Murdered #shorts", "Otzi the Iceman: 5,300 years old, and murdered. #history #otzi #archaeology #mystery", "Source: South Tyrol Museum of Archaeology.", ['otzi the iceman', 'ancient murder', 'archaeology', 'history unboxed']),
 's20-endurance-found': ("Shackleton's Lost Ship Found 3 km Under the Ice #shorts", "Endurance sank in 1915. In 2022, robots found her under the Antarctic ice. #endurance #shackleton #shipwreck #history", "Source: Falklands Maritime Heritage Trust, Endurance22 (2022).", ['endurance shipwreck', 'shackleton', 'shipwreck found', 'finally solved']),
 's21-celeste-warm-tea': ("The Mary Celeste's Most Famous Detail Is Fake #shorts", "Warm tea and breakfast on the table? That was fiction, by Arthur Conan Doyle. #maryceleste #ghostship #history #mystery", "Source: Arthur Conan Doyle, 'J. Habakuk Jephson's Statement', Cornhill Magazine (1884).", ['mary celeste', 'conan doyle', 'ghost ship', 'myth busted']),
 's22-celeste-answer': ("What Really Happened on the Mary Celeste #shorts", "Ten people vanished from the Mary Celeste. A broken pump may explain it. #maryceleste #ghostship #mysterysolved #history", "Source: Anne MacGregor, 'The True Story of the Mary Celeste' (Smithsonian Channel, 2007).", ['mary celeste', 'ghost ship', 'mystery solved', 'finally solved']),
 's23-oceans-to-poles': ("If Earth Stopped Spinning, the Oceans Would Move #shorts", "Stop Earth's spin and the oceans drain to the poles. #whatif #earth #space #science", "Source: Esri model of a non-rotating Earth (Witold Fraczek).", ['what if', 'earth stopped spinning', 'oceans', 'strange space']),
 's24-days-19-hours': ("A Day on Earth Used to Be Under 19 Hours #shorts", "The Moon is slowing Earth down. Days were once under 19 hours. #space #moon #earth #science", "Sources: Meyers and Malinverno, PNAS (2018); NASA lunar laser ranging.", ['earth rotation', 'moon', 'day length', 'strange space']),
 's25-blockbuster-late-fees': ("Blockbuster's $800 Million Late Fee Machine #shorts", "Late fees made Blockbuster rich. They also helped create Netflix. #business #blockbuster #netflix #history", "Sources: Marc Randolph, 'That Will Never Work' (2019); Gina Keating, 'Netflixed' (2012).", ['blockbuster', 'late fees', 'netflix', 'empire files']),
 's26-last-blockbuster': ("The Last Blockbuster on Earth #shorts", "Thousands of stores closed. One Blockbuster is still open, in Bend, Oregon. #blockbuster #business #nostalgia #history", "Source: The Last Blockbuster (documentary, 2020).", ['last blockbuster', 'bend oregon', 'business history', 'empire files']),
 's27-celeste-ending': ("How the Ghost Ship Mary Celeste Really Ended #shorts", "The Mary Celeste didn't sink at sea. Her last captain wrecked her for insurance. #maryceleste #history #ghostship #fraud", "Source: Brian Hicks, 'Ghost Ship' (2004).", ['mary celeste', 'ghost ship', 'insurance fraud', 'history unboxed']),
}
PLAN = [('2026-12-01', [None, 's08-scifi-last-signal']),
        ('2026-12-02', ['s09-kodak-digital', 's15-the-bloop']),
        ('2026-12-03', ['s10-gravity-off', 's18-king-car-park']),
        ('2026-12-04', ['s16-blood-falls', 's12-legionary-kit']),
        ('2026-12-05', ['s11-zodiac-340', 's23-oceans-to-poles']),
        ('2026-12-06', ['s17-rogue-wave', 's14-nokia']),
        ('2026-12-07', ['s19-otzi-murder', 's25-blockbuster-late-fees']),
        ('2026-12-08', ['s21-celeste-warm-tea', 's13-bootes-void', 's20-endurance-found']),
        ('2026-12-09', ['s26-last-blockbuster', 's24-days-19-hours', 's22-celeste-answer']),
        ('2026-12-10', ['s27-celeste-ending'])]
WHEN = {}
for day, ids in PLAN:
    times = ['13:30', '21:30'] if len(ids) == 2 else ['05:30', '13:30', '21:30']
    for vid, t in zip(ids, times):
        if vid: WHEN[vid] = f'{day}T{t}:00+05:30'
M = {}
for vid, m in W2.items(): M[vid] = dict(type='short', title=m['title'], cap=m['cap'], src=m['src'], tags=m['tags'])
M['s11-zodiac-340']['src'] = 'Source: FBI statement, 11 December 2020.'
for vid, (ti, cap, src, tags) in NEW.items(): M[vid] = dict(type='short', title=ti, cap=cap, src=src, tags=tags)
for vid, m in M.items():
    m['when'] = WHEN[vid]
    m['description'] = f"{m['cap']}\n\n{m['src']}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {m['title']}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(m['tags'])}\n\n## Description\n\n{m['description']}\n")
print(len(M), 'shorts'); [print(WHEN[k], k) for k in sorted(WHEN, key=WHEN.get)]
