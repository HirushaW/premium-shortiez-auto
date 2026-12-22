"""Metadata + posting plan for Shorts s28-s45. Times are Sri Lanka (+05:30)."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's28-tunguska': ("Something Flattened 80 Million Trees, and Left No Crater #shorts", "The Tunguska event, 1908: the biggest impact in recorded history. #tunguska #space #mystery #solved", "Sources: NASA Planetary Defense, 'The Tunguska Impact, 100 Years Later' (2008); Leonid Kulik expedition (1927).", ['tunguska event', 'asteroid airburst', 'siberia 1908', 'finally solved']),
 's29-dyatlov-pass': ("Dyatlov Pass: The Most Likely Answer #shorts", "Nine hikers, a tent cut from inside, 60 years of theories. Here's what science says. #dyatlovpass #mystery #history #solved", "Source: Gaume and Puzrin, 'Mechanisms of slab avalanche release and impact in the Dyatlov Pass incident in 1959', Communications Earth & Environment (2021).", ['dyatlov pass', 'unsolved mystery', 'avalanche', 'finally solved']),
 's30-emu-war': ("The War Australia Lost to Birds #shorts", "In 1932 soldiers with machine guns took on 20,000 emus. The emus won. #emuwar #history #australia #historyfacts", "Sources: National Archives of Australia; Murray Johnson, 'Feathered foes', Journal of Australian Studies (2006).", ['great emu war', 'emus', 'australian history', 'history unboxed']),
 's31-pompeii-date': ("We Got Pompeii's Date Wrong #shorts", "A charcoal note found in 2018 moved Pompeii's destruction by two months. #pompeii #history #archaeology #vesuvius", "Source: Pompeii Archaeological Park, inscription from Regio V (October 2018).", ['pompeii', 'vesuvius', 'archaeology', 'history unboxed']),
 's32-nintendo-cards': ("Nintendo Started as a Playing Card Shop #shorts", "In 1889, Nintendo sold hand-made hanafuda cards in Kyoto. It still does. #nintendo #business #history #companyhistory", "Source: Nintendo corporate history.", ['nintendo history', 'hanafuda', 'business history', 'empire files']),
 's33-excite-google': ("They Could Have Bought Google for $750,000 #shorts", "In 1999, Excite turned down Google for $750,000. #google #business #startup #history", "Sources: Fortune (29 Sept 2010); TechCrunch (29 Sept 2010).", ['google history', 'excite', 'worst business decisions', 'empire files']),
 's34-instagram-13': ("13 Employees, $1 Billion: How Instagram Was Born #shorts", "Instagram began as a cluttered app called Burbn. Cutting it down changed everything. #instagram #startup #business #history", "Sources: Sarah Frier, 'No Filter' (2020); Facebook announcement (9 April 2012).", ['instagram history', 'burbn', 'startup story', 'empire files']),
 's35-moon-vanished': ("What If the Moon Vanished Tonight? #shorts", "Darker nights, weaker tides and a wobbly Earth. #whatif #moon #space #science", "Sources: NASA Science, 'Tides'; Laskar et al., Nature (1993), 'Stabilization of the Earth's obliquity by the Moon'.", ['what if', 'no moon', 'tides', 'space science']),
 's36-earth-tunnel': ("How Long to Fall Through the Earth? #shorts", "Jump into a tunnel through the planet. The answer isn't 42 minutes. #whatif #physics #earth #science", "Source: Alexander Klotz, 'The gravity tunnel in a non-uniform Earth', American Journal of Physics (2015).", ['gravity tunnel', 'what if', 'physics', 'earth']),
 's37-sun-black-hole': ("What If the Sun Became a Black Hole? #shorts", "Earth wouldn't get sucked in. Here's what really happens. #whatif #blackhole #space #science", "Source: NASA, 'Black Holes' (science.nasa.gov).", ['sun black hole', 'what if', 'black hole', 'space']),
 's38-wow-signal': ("The Wow! Signal May Finally Have an Answer #shorts", "72 seconds in 1977 that puzzled astronomers for decades. #wowsignal #space #aliens #mystery", "Source: Mendez et al., 'Arecibo Wow! I: An Astrophysical Explanation for the Wow! Signal' (arXiv, 2024).", ['wow signal', 'big ear telescope', 'space mystery', 'finally solved']),
 's39-cleopatra-time': ("Cleopatra Is Closer to the Moon Landing Than the Pyramids #shorts", "The Great Pyramid was ancient even to Cleopatra. #history #cleopatra #egypt #historyfacts", "Sources: Encyclopaedia Britannica (Great Pyramid of Giza; Cleopatra); NASA Apollo 11.", ['cleopatra', 'great pyramid', 'history facts', 'history unboxed']),
 's40-oxford-aztecs': ("Oxford University Is Older Than the Aztec Empire #shorts", "Teaching at Oxford by 1096. Tenochtitlan founded 1325. #history #oxford #aztecs #historyfacts", "Sources: University of Oxford, 'Introduction and history'; Encyclopaedia Britannica, 'Aztec'.", ['oxford university', 'aztec empire', 'history facts', 'history unboxed']),
 's41-stonehenge-scotland': ("Stonehenge's Altar Stone Came From Scotland #shorts", "A six-tonne stone, moved over 700 km. #stonehenge #archaeology #history #mystery", "Source: Clarke et al., 'A Scottish provenance for the Altar Stone of Stonehenge', Nature (2024).", ['stonehenge', 'altar stone', 'archaeology', 'finally solved']),
 's42-shortest-war': ("The Shortest War in History #shorts", "The Anglo-Zanzibar War, 27 August 1896: under an hour. #history #historyfacts #zanzibar #war", "Source: Encyclopaedia Britannica; Guinness World Records, 'Shortest war'.", ['shortest war', 'anglo zanzibar war', 'history facts', 'history unboxed']),
 's43-andromeda': ("Andromeda Is Bigger in Our Sky Than the Moon #shorts", "And it may not crash into us after all. #andromeda #space #galaxy #science", "Sources: NASA; Sawala et al., Nature Astronomy (2025).", ['andromeda galaxy', 'milky way collision', 'space', 'what if']),
 's44-scifi-lighthouse': ("The Last Lighthouse in the Galaxy #shorts", "A sci-fi short story: a keeper, a light, and a ship that answers. #scifi #shortstory #space #story", "An original fictional story.", ['sci fi story', 'short story', 'space story', 'sci-fi tales']),
 's45-samsung-fish': ("Samsung Started by Selling Dried Fish #shorts", "1938, Daegu: dried fish, groceries and noodles. #samsung #business #history #companyhistory", "Sources: Samsung corporate history; Encyclopaedia Britannica, 'Samsung'.", ['samsung history', 'business history', 'lee byung-chul', 'empire files']),
}
PLAN = [('2026-12-10', ['s28-tunguska', 's32-nintendo-cards'], ['13:30', '21:30']),
        ('2026-12-11', ['s39-cleopatra-time', 's35-moon-vanished', 's29-dyatlov-pass']),
        ('2026-12-12', ['s33-excite-google', 's41-stonehenge-scotland', 's37-sun-black-hole']),
        ('2026-12-13', ['s30-emu-war', 's34-instagram-13', 's38-wow-signal']),
        ('2026-12-14', ['s36-earth-tunnel', 's40-oxford-aztecs', 's45-samsung-fish']),
        ('2026-12-15', ['s42-shortest-war', 's43-andromeda', 's31-pompeii-date']),
        ('2026-12-16', ['s44-scifi-lighthouse'], ['05:30'])]
for p in PLAN:
    day, ids = p[0], p[1]; times = p[2] if len(p) > 2 else ['05:30', '13:30', '21:30']
    for vid, t in zip(ids, times):
        ti, cap, src, tags = M[vid]
        m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'{day}T{t}:00+05:30')
        m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
        d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
        json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
        open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
        print(m['when'], vid)
