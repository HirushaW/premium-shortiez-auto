"""Metadata + Instagram plan for Shorts s82-s99 (written 4 Dec 2026). Times are Sri Lanka (+05:30).
Instagram: 20 Dec 09:30-21:30, then 5 a day (05:30, 09:30, 13:30, 17:30, 21:30) on 21-23 Dec."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's82-neutron-spoon': ("A Sugar Cube of Neutron Star Weighs a Billion Tonnes #shorts", "A spoonful heavier than a mountain. #whatif #space #neutronstar #science", "Source: NASA Goddard, 'Neutron Stars' (sugar-cube comparison).", ['what if', 'neutron star', 'space', 'astronomy']),
 's83-apple-wayne': ("Apple's Third Founder Sold Out for $800 #shorts", "Ronald Wayne owned 10% of Apple for 12 days. #apple #business #startup #history", "Sources: Apple Computer partnership agreement (1 April 1976); Ronald Wayne interviews.", ['apple history', 'ronald wayne', 'startup story', 'empire files']),
 's84-tallest-3800': ("The Great Pyramid Was the Tallest Building for 3,800 Years #shorts", "Until a cathedral spire in 1311. #pyramid #history #egypt #historyfacts", "Sources: Encyclopaedia Britannica, 'Pyramids of Giza'; Lincoln Cathedral history.", ['great pyramid', 'tallest building', 'history facts', 'history unboxed']),
 's85-iss-day': ("What If You Lived on the Space Station? #shorts", "16 sunrises a day at 28,000 km/h. #whatif #iss #space #science", "Source: NASA, International Space Station facts and figures.", ['what if', 'international space station', 'astronaut life', 'space']),
 's86-hollywoodland': ("The Hollywood Sign Was an Ad for Houses #shorts", "It said Hollywoodland until 1949. #hollywood #history #losangeles #business", "Source: The Hollywood Sign Trust, history of the sign.", ['hollywood sign', 'hollywoodland', 'los angeles history', 'empire files']),
 's87-hannibal-elephants': ("Hannibal Marched Elephants Over the Alps #shorts", "218 BC: an army, 37 elephants and the Alps. #hannibal #history #rome #historyfacts", "Sources: Polybius, Histories, Book 3; Encyclopaedia Britannica, 'Hannibal'.", ['hannibal', 'elephants alps', 'ancient history', 'history unboxed']),
 's88-walk-around-earth': ("How Long to Walk Around the Earth? #shorts", "40,075 km of equator, about 334 days nonstop. #whatif #earth #travel #maths", "Equator length from NASA Earth fact sheet; simple arithmetic at 5 km/h.", ['what if', 'walk around the world', 'equator', 'earth']),
 's89-google-backrub': ("Google's First Name Was BackRub #shorts", "Two Stanford students, a lot of links and a big number. #google #business #startup #history", "Source: Google, 'Our story' (about.google).", ['google history', 'backrub', 'startup story', 'empire files']),
 's90-alexandria-decline': ("The Library of Alexandria Didn't Burn in One Fire #shorts", "Not one blaze, but centuries of decline. #alexandria #history #library #historyfacts", "Sources: Encyclopaedia Britannica, 'Library of Alexandria'; Roger Bagnall, 'Alexandria: Library of Dreams' (2002).", ['library of alexandria', 'ancient egypt', 'history myths', 'history unboxed']),
 's91-kola-hole': ("The Deepest Hole Ever Dug #shorts", "12,262 metres down, and only 0.2% of the way. #whatif #earth #kola #science", "Source: Kola Superdeep Borehole records (SG-3, 1989).", ['what if', 'kola superdeep borehole', 'deepest hole', 'earth']),
 's92-sony-rice-cooker': ("Sony's First Product Was a Rice Cooker #shorts", "It burned the rice. Then came tape recorders. #sony #business #japan #history", "Source: Sony Group, corporate history.", ['sony history', 'rice cooker', 'business history', 'empire files']),
 's93-earl-sandwich': ("The Sandwich Is Named After a Real Earl #shorts", "John Montagu, 4th Earl of Sandwich. #history #food #sandwich #historyfacts", "Sources: Pierre-Jean Grosley, 'Londres' (1765); Encyclopaedia Britannica, 'Sandwich'.", ['earl of sandwich', 'food history', 'history facts', 'history unboxed']),
 's94-saturn-float': ("Saturn Would Float in Water #shorts", "Huge, but less dense than water. #whatif #saturn #space #science", "Source: NASA Science, 'Saturn: Facts'.", ['what if', 'saturn', 'planets', 'space facts']),
 's95-hp-garage': ("HP Started in a Garage With $538 #shorts", "A coin toss, a sound tester and Disney's Fantasia. #hp #business #siliconvalley #history", "Source: HP, 'HP Garage' history (hp.com).", ['hp history', 'hp garage', 'silicon valley', 'empire files']),
 's96-big-ben-bell': ("Big Ben Isn't the Tower #shorts", "It's the bell, and it's cracked. #bigben #london #history #historyfacts", "Source: UK Parliament, 'Big Ben' and the Elizabeth Tower.", ['big ben', 'elizabeth tower', 'london history', 'history unboxed']),
 's97-pharos-found': ("A Lost Wonder of the World Was Found Underwater #shorts", "The Lighthouse of Alexandria, on the seabed. #pharos #alexandria #archaeology #solved", "Sources: Centre d'Etudes Alexandrines (Jean-Yves Empereur, 1994-); Encyclopaedia Britannica, 'Pharos of Alexandria'.", ['lighthouse of alexandria', 'seven wonders', 'archaeology', 'finally solved']),
 's98-tut-tomb': ("The Tomb Nobody Believed Existed #shorts", "4 November 1922: Tutankhamun's tomb is found. #tutankhamun #egypt #archaeology #solved", "Source: Griffith Institute, University of Oxford, Howard Carter archive.", ['tutankhamun', 'howard carter', 'archaeology', 'finally solved']),
 's99-scifi-europa': ("A Robot Drills Into Europa's Hidden Ocean #shorts", "A sci-fi short story about a pulse under the ice. (Fiction.) #scifi #shortstory #space #story", "An original fictional story.", ['sci fi story', 'short story', 'europa', 'sci-fi tales']),
}
ORDER = ['s82-neutron-spoon', 's83-apple-wayne', 's87-hannibal-elephants', 's97-pharos-found',
         's85-iss-day', 's86-hollywoodland', 's84-tallest-3800', 's98-tut-tomb', 's88-walk-around-earth',
         's89-google-backrub', 's90-alexandria-decline', 's91-kola-hole', 's92-sony-rice-cooker', 's99-scifi-europa',
         's94-saturn-float', 's93-earl-sandwich', 's95-hp-garage', 's96-big-ben-bell']
SLOTS = [('20', t) for t in ('09:30', '13:30', '17:30', '21:30')] + [(f'{d}', t) for d in (21, 22, 23) for t in ('05:30', '09:30', '13:30', '17:30', '21:30')]
assert sorted(ORDER) == sorted(M)
for vid, (day, t) in zip(ORDER, SLOTS):
    ti, cap, src, tags = M[vid]
    m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'2026-12-{day}T{t}:00+05:30')
    m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    if vid.startswith('s99'): m['categoryId'] = 24
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
    print(m['when'], vid)
