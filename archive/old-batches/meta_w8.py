"""Metadata + Instagram plan for Shorts s100-s109 (written 11 Dec 2026). Times are Sri Lanka (+05:30).
Instagram: 23 Dec 21:30, then 5 a day (05:30, 09:30, 13:30, 17:30, 21:30) on 24-25 Dec."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's100-apollo8-earthrise': ("Christmas Eve 1968: Earth Rose Over the Moon #shorts", "24 December 1968: Apollo 8 photographs Earthrise. Have you seen it? #apollo8 #earthrise #space #onthisday", "Sources: NASA, 'Apollo 8: Earthrise' (nasa.gov); NASA Apollo 8 mission overview.", ['apollo 8', 'earthrise', 'on this day', 'space history']),
 's101-webb-launch': ("Christmas Day 2021: The Webb Telescope Launched #shorts", "25 December 2021: a gold mirror leaves Earth. Seen its pictures? #jameswebb #space #nasa #onthisday", "Sources: NASA, James Webb Space Telescope launch and mission facts (webb.nasa.gov); ESA Webb factsheet.", ['james webb telescope', 'jwst', 'on this day', 'space']),
 's102-christmas-truce': ("The Christmas Truce of 1914 #shorts", "Christmas 1914: enemies met in no man's land. Had you heard? #christmastruce #history #ww1 #onthisday", "Sources: Imperial War Museums, 'The Christmas Truce'; Encyclopaedia Britannica, 'Christmas Truce'.", ['christmas truce', '1914', 'history', 'on this day']),
 's103-mars-no-suit': ("What If You Stood on Mars Without a Spacesuit? #shorts", "Thin air, freezing cold, 15 seconds. Would you try? #whatif #mars #space #science", "Sources: NASA, Mars facts (science.nasa.gov); NASA, effects of vacuum exposure on the human body.", ['what if', 'mars', 'space', 'astronaut']),
 's104-light-speed': ("What If You Traveled at the Speed of Light? #shorts", "7.5 laps of Earth every second. Where would you go? #whatif #lightspeed #space #science", "Sources: NIST, speed of light in vacuum; NASA, Proxima Centauri distance.", ['what if', 'speed of light', 'space', 'physics']),
 's105-everest-trench': ("What If Everest Fell Into the Deepest Ocean? #shorts", "Everest vs the Mariana Trench. Guess who wins? #whatif #everest #ocean #science", "Sources: Nepal-China Everest survey, 8,848.86 m (2020); NOAA, Challenger Deep depth.", ['what if', 'mount everest', 'mariana trench', 'ocean']),
 's106-pisa-lean': ("Why the Leaning Tower of Pisa Leans #shorts", "It was leaning before it was finished. Ever visited? #pisa #history #italy #historyfacts", "Sources: Encyclopaedia Britannica, 'Leaning Tower of Pisa'; Burland et al., stabilisation of the Tower (1990-2001).", ['leaning tower of pisa', 'italy history', 'history facts', 'history unboxed']),
 's107-lego-near-bankrupt': ("LEGO Almost Went Bankrupt #shorts", "In 2003 LEGO nearly went under. What saved it? #lego #business #history #empirefiles", "Sources: LEGO Group history (lego.com); David Robertson, 'Brick by Brick' (2013).", ['lego history', 'business comeback', 'near bankruptcy', 'empire files']),
 's108-pantheon-dome': ("A 1,900-Year-Old Roman Dome Still Holds the Record #shorts", "The Pantheon's concrete dome has no steel inside. Been there? #pantheon #rome #history #historyfacts", "Sources: Encyclopaedia Britannica, 'Pantheon'; Pantheon, Rome (pantheonroma.com).", ['pantheon rome', 'roman concrete', 'ancient rome', 'history unboxed']),
 's109-drive-to-sun': ("How Long to Drive to the Sun? #shorts", "150 million km at 100 km/h. Got 170 years? #whatif #sun #space #science", "Source: NASA, Sun facts (mean Earth-Sun distance about 150 million km).", ['what if', 'the sun', 'space', 'astronomy']),
}
ORDER = ['s105-everest-trench', 's107-lego-near-bankrupt', 's103-mars-no-suit', 's106-pisa-lean', 's104-light-speed',
         's100-apollo8-earthrise', 's108-pantheon-dome', 's109-drive-to-sun', 's102-christmas-truce', 's101-webb-launch']
SLOTS = [('23', '21:30')] + [('24', t) for t in ('05:30', '09:30', '13:30', '17:30', '21:30')] + [('25', t) for t in ('05:30', '09:30', '13:30', '17:30')]
assert sorted(ORDER) == sorted(M)
for vid, (day, t) in zip(ORDER, SLOTS):
    ti, cap, src, tags = M[vid]
    m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'2026-12-{day}T{t}:00+05:30')
    m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
    print(m['when'], vid)
