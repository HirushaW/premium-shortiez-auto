"""Metadata + Instagram plan for Shorts s122-s127 (written 19 Dec 2026). Times Sri Lanka (+05:30).
Instagram: 28 Dec 09:30, 13:30, 17:30, 21:30; 29 Dec 05:30, 09:30."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's122-lake-nyos': ("The Lake That Killed 1,700 People in One Night #shorts", "In 1986 a gas cloud from Lake Nyos in Cameroon killed about 1,700 people.\nHeard of it? #lakenyos #disaster #mystery #history", "Sources: USGS, Lake Nyos gas disaster; Encyclopaedia Britannica, 'Lake Nyos'.", ['lake nyos', 'disaster', 'cameroon', 'finally solved']),
 's123-krakatoa-sound': ("The Sound Heard 4,800 km Away #shorts", "Krakatoa, 1883: the loudest sound in recorded history.\nCould you have heard it? #krakatoa #volcano #history #mystery", "Sources: Encyclopaedia Britannica, 'Krakatoa'; NOAA / Royal Society Krakatoa Committee report (1888).", ['krakatoa', 'volcano', 'loudest sound', 'finally solved']),
 's124-betelgeuse': ("What If Betelgeuse Exploded Tomorrow? #shorts", "Betelgeuse dimmed in 2019. What if it exploded?\nWould you watch? #whatif #betelgeuse #space #science", "Sources: NASA, Betelgeuse; Montarges et al., Nature (2021), the Great Dimming.", ['what if', 'betelgeuse', 'supernova', 'space']),
 's125-apophis': ("The Asteroid That Will Pass Closer Than Our Satellites #shorts", "Apophis passes Earth on 13 April 2029.\nWill you look up? #apophis #asteroid #space #nasa", "Sources: NASA Planetary Defense Coordination Office, Apophis; NASA JPL Center for Near Earth Object Studies.", ['apophis', 'asteroid', '2029', 'space']),
 's126-voyager-edge': ("The 1977 Spacecraft Still Sending Messages #shorts", "Voyager 1 left the Sun's bubble in 2012 and is still talking.\nAmazing? #voyager #space #nasa #mystery", "Sources: NASA JPL, Voyager mission status; Gurnett et al., Science (2013).", ['voyager 1', 'interstellar space', 'nasa', 'space']),
 's127-52-hertz-whale': ("The Whale That Sings a Note No Other Whale Does #shorts", "In 1989 the navy heard a whale calling at 52 hertz.\nLonely or free? #whale #ocean #mystery #52hertz", "Sources: Woods Hole Oceanographic Institution; Watkins et al., Deep Sea Research (2004).", ['52 hertz whale', 'ocean', 'mystery', 'whale']),
}
ORDER = list(M)
SLOTS = [('28', t) for t in ('09:30', '13:30', '17:30', '21:30')] + [('29', t) for t in ('05:30', '09:30')]
assert len(SLOTS) == len(ORDER)
for vid, (day, t) in zip(ORDER, SLOTS):
    ti, cap, src, tags = M[vid]
    m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'2026-12-{day}T{t}:00+05:30')
    m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
    print(m['when'], vid)
