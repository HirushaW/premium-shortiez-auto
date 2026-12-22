"""Metadata + Instagram plan for Shorts s128-s133 (20 Dec 2026). Sri Lanka time. IG: 29 Dec 13:30, 17:30, 21:30; 30 Dec 05:30, 09:30, 13:30."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's128-fermat-358': ("The Maths Problem That Took 358 Years #shorts", "Fermat's margin note, 1637, solved in 1994.\nCould you have cracked it? #fermat #maths #history #solved", "Sources: Simon Singh, 'Fermat's Last Theorem' (1997); Wiles, Annals of Mathematics (1995).", ['fermat', 'maths', 'andrew wiles', 'finally solved']),
 's129-trial-by-ordeal': ("Why You Wouldn't Survive a Medieval Trial #shorts", "Trial by ordeal: hot iron, water and a priest.\nInnocent or guilty? #medieval #history #historyfacts #trial", "Sources: Encyclopaedia Britannica, 'Ordeal'; Fourth Lateran Council (1215), canon 18.", ['trial by ordeal', 'medieval', 'history facts', 'history unboxed']),
 's130-mummy-70-days': ("Why You Wouldn't Want to Be an Egyptian Embalmer #shorts", "Making a mummy took about 70 days.\nStill want the job? #egypt #mummy #history #historyfacts", "Sources: Herodotus, Histories, Book 2; British Museum, 'Mummification'.", ['mummy', 'ancient egypt', 'embalming', 'history unboxed']),
 's131-yellowstone': ("What If the Yellowstone Supervolcano Erupted? #shorts", "Yellowstone: last big eruption about 630,000 years ago.\nShould we worry? #whatif #yellowstone #volcano #science", "Sources: USGS Yellowstone Volcano Observatory, 'Yellowstone supervolcano' FAQs.", ['what if', 'yellowstone', 'supervolcano', 'earth']),
 's132-violet-jessop': ("The Woman Who Survived Three Sinking Ships #shorts", "Violet Jessop survived the Olympic, Titanic and Britannic.\nLucky or not? #titanic #history #survival #historyfacts", "Sources: Encyclopaedia Britannica, 'Violet Jessop'; Jessop, 'Titanic Survivor' (memoir, 1997).", ['violet jessop', 'titanic', 'britannic', 'history unboxed']),
 's133-fast-radio-burst': ("The Radio Flash From Billions of Light Years Away #shorts", "A millisecond flash, found in 2007, still partly unexplained.\nWhat is it? #fastradioburst #space #mystery #astronomy", "Sources: Lorimer et al., Science (2007); CHIME/FRB and STARE2, Nature (2020).", ['fast radio burst', 'space', 'mystery', 'finally solved']),
}
ORDER = list(M)
SLOTS = [('29', t) for t in ('13:30', '17:30', '21:30')] + [('30', t) for t in ('05:30', '09:30', '13:30')]
assert len(SLOTS) == len(ORDER)
for vid, (day, t) in zip(ORDER, SLOTS):
    ti, cap, src, tags = M[vid]
    m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'2026-12-{day}T{t}:00+05:30')
    m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
    print(m['when'], vid)
