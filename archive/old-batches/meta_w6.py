"""Metadata + Instagram plan for Shorts s64-s81 (written 4 Dec 2026). Times are Sri Lanka (+05:30).
Instagram: 16 Dec 13:30 and 21:30, then 5 a day (05:30, 09:30, 13:30, 17:30, 21:30) from 17 Dec."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's64-light-speed': ("What If You Travelled at the Speed of Light? #shorts", "7.5 laps of Earth in one second, and still 4 years to the next star. #whatif #space #light #science", "Sources: NIST (speed of light 299,792 km/s); NASA, Proxima Centauri facts.", ['what if', 'speed of light', 'space', 'proxima centauri']),
 's65-amazon-cadabra': ("Amazon Was Almost Called Cadabra #shorts", "A misheard name, a garage and a bookshop. #amazon #business #startup #history", "Sources: Brad Stone, 'The Everything Store' (2013); Amazon, 'Our history'.", ['amazon history', 'jeff bezos', 'startup story', 'empire files']),
 's66-viking-horns': ("Vikings Never Wore Horned Helmets #shorts", "Blame an 1876 opera costume. #vikings #history #myths #historyfacts", "Sources: University of Oslo, Museum of Cultural History (Gjermundbu helmet); Encyclopaedia Britannica.", ['vikings', 'viking helmet', 'history myths', 'history unboxed']),
 's67-piltdown-man': ("The Fake Fossil That Fooled Science for 40 Years #shorts", "Piltdown Man: a human skull, an orangutan jaw and a lot of stain. #piltdown #hoax #science #solved", "Sources: Natural History Museum, London; De Groote et al., Royal Society Open Science (2016).", ['piltdown man', 'science hoax', 'fossils', 'finally solved']),
 's68-scifi-last-library': ("The Last Library on Earth #shorts", "A sci-fi short story about a robot librarian and one visitor. (Fiction.) #scifi #shortstory #future #story", "An original fictional story.", ['sci fi story', 'short story', 'robot', 'sci-fi tales']),
 's69-nike-blue-ribbon': ("Nike Started by Selling Someone Else's Shoes #shorts", "Blue Ribbon Sports, a car boot and a $35 logo. #nike #business #history #startup", "Sources: Phil Knight, 'Shoe Dog' (2016); Nike, Inc. company history.", ['nike history', 'phil knight', 'swoosh logo', 'empire files']),
 's70-pyramid-workers': ("The Pyramids Were Not Built by Slaves #shorts", "Workers' tombs, bakeries and team graffiti at Giza. #pyramids #egypt #history #historyfacts", "Sources: Ancient Egypt Research Associates (Mark Lehner); Zahi Hawass, Giza workers' cemetery excavations.", ['pyramids', 'ancient egypt', 'history myths', 'history unboxed']),
 's71-sun-basketball': ("If the Sun Were a Basketball #shorts", "Earth would be a 2 mm dot, 26 metres away. #whatif #space #solarsystem #science", "Scaled from NASA planetary fact sheets (Sun diameter about 1.39 million km).", ['what if', 'solar system scale', 'sun size', 'space']),
 's72-franklin-ships': ("Two Lost Arctic Ships, Found After 160 Years #shorts", "HMS Erebus and HMS Terror, guided by Inuit knowledge. #franklin #arctic #shipwreck #solved", "Sources: Parks Canada, Wrecks of HMS Erebus and HMS Terror National Historic Site.", ['franklin expedition', 'hms erebus', 'hms terror', 'finally solved']),
 's73-toyota-looms': ("Toyota Started With Weaving Looms #shorts", "A self-stopping loom paid for a car dream. #toyota #business #history #japan", "Source: Toyota Industries and Toyota Motor Corporation, company histories.", ['toyota history', 'sakichi toyoda', 'business history', 'empire files']),
 's74-flat-earth-myth': ("Medieval People Knew the Earth Was Round #shorts", "Eratosthenes measured it around 240 BC. #history #myths #columbus #historyfacts", "Sources: Jeffrey Burton Russell, 'Inventing the Flat Earth' (1991); Encyclopaedia Britannica, 'Eratosthenes'.", ['flat earth myth', 'eratosthenes', 'history myths', 'history unboxed']),
 's75-life-on-mars': ("What If You Woke Up on Mars? #shorts", "38% gravity, 687-day years and blue sunsets. #whatif #mars #space #science", "Source: NASA Science, 'Mars: Facts'.", ['what if', 'mars', 'life on mars', 'space facts']),
 's76-nessie-photo': ("The Famous Loch Ness Photo Was a Toy #shorts", "The 1934 surgeon's photograph, explained in 1994. #lochness #nessie #mystery #solved", "Sources: David Martin and Alastair Boyd, 'Nessie: The Surgeon's Photograph Exposed' (1999); The Sunday Telegraph (March 1994).", ['loch ness', 'nessie', 'surgeons photograph', 'finally solved']),
 's77-lamborghini-tractors': ("Lamborghini Started With Tractors #shorts", "A tractor maker, a clutch complaint and a bull. #lamborghini #cars #business #history", "Source: Automobili Lamborghini, company history.", ['lamborghini history', 'ferruccio lamborghini', 'supercars', 'empire files']),
 's78-olympic-tug-of-war': ("Tug of War Was an Olympic Sport #shorts", "1900 to 1920, and police teams ruled. #olympics #history #sport #historyfacts", "Source: Olympics.com, tug-of-war results 1900-1920.", ['olympics history', 'tug of war', 'sport history', 'history unboxed']),
 's79-count-billion': ("How Long to Count to a Billion? #shorts", "One number a second, no breaks: about 32 years. #whatif #maths #numbers #science", "Simple arithmetic: 1,000,000,000 seconds is about 31.7 years.", ['what if', 'count to a billion', 'big numbers', 'maths']),
 's80-starbucks-beans': ("The First Starbucks Didn't Sell Coffee Drinks #shorts", "Beans, Moby-Dick and a trip to Milan. #starbucks #business #coffee #history", "Sources: Starbucks, 'Our heritage'; Howard Schultz, 'Pour Your Heart Into It' (1997).", ['starbucks history', 'howard schultz', 'business history', 'empire files']),
 's81-antikythera': ("The 2,000-Year-Old Computer Found in a Shipwreck #shorts", "The Antikythera mechanism predicted eclipses. #antikythera #ancientgreece #archaeology #solved", "Sources: Freeth et al., Nature (2006); Antikythera Mechanism Research Project.", ['antikythera mechanism', 'ancient computer', 'archaeology', 'finally solved']),
}
ORDER = ['s64-light-speed', 's66-viking-horns',
         's67-piltdown-man', 's65-amazon-cadabra', 's70-pyramid-workers', 's71-sun-basketball', 's72-franklin-ships',
         's69-nike-blue-ribbon', 's74-flat-earth-myth', 's75-life-on-mars', 's76-nessie-photo', 's73-toyota-looms',
         's78-olympic-tug-of-war', 's79-count-billion', 's81-antikythera', 's77-lamborghini-tractors', 's68-scifi-last-library',
         's80-starbucks-beans']
SLOTS = [('16', '13:30'), ('16', '21:30')] + [(f'{d}', t) for d in (17, 18, 19, 20) for t in ('05:30', '09:30', '13:30', '17:30', '21:30')]
assert sorted(ORDER) == sorted(M)
for vid, (day, t) in zip(ORDER, SLOTS):
    ti, cap, src, tags = M[vid]
    m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'2026-12-{day}T{t}:00+05:30')
    m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    if vid.startswith('s68'): m['categoryId'] = 24
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
    print(m['when'], vid)
