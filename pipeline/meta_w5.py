"""Metadata + Instagram plan for Shorts s46-s63 (written 4 Dec 2026). Times are Sri Lanka (+05:30).
Instagram gets these at 09:30 and 17:30, 8-16 Dec, on top of the 05:30/13:30/21:30 posts (5 a day)."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's46-drive-to-moon': ("How Long Would It Take to Drive to the Moon? #shorts", "384,400 km at 100 km/h, no stops. Pack snacks. #whatif #moon #space #science", "Source: NASA, Moon facts (average distance 384,400 km).", ['what if', 'drive to the moon', 'moon distance', 'space']),
 's47-youtube-dating': ("YouTube Started as a Dating Site #shorts", "Before cat videos, YouTube's founders planned a video dating site. #youtube #business #startup #history", "Sources: Jawed Karim and Steve Chen interviews; Google press release (9 October 2006).", ['youtube history', 'me at the zoo', 'startup story', 'empire files']),
 's48-napoleon-height': ("Napoleon Wasn't Actually Short #shorts", "5 foot 2 in French units is about 1.69 m. #napoleon #history #historyfacts #myths", "Sources: Encyclopaedia Britannica, 'Napoleon I'; Margaret Rose, The Napoleon Series.", ['napoleon', 'napoleon height', 'history myths', 'history unboxed']),
 's49-bermuda-triangle': ("The Bermuda Triangle, Finally Explained #shorts", "Flight 19, busy seas and fast storms. No magic required. #bermudatriangle #mystery #ocean #solved", "Sources: NOAA Ocean Service, 'What is the Bermuda Triangle?'; US Naval History and Heritage Command, Flight 19.", ['bermuda triangle', 'flight 19', 'ocean mystery', 'finally solved']),
 's50-venus-day': ("On Venus, a Day Is Longer Than a Year #shorts", "243 days to spin once, 225 days to orbit the Sun. #whatif #venus #space #science", "Source: NASA Science, 'Venus: Facts'.", ['venus', 'what if', 'planets', 'space facts']),
 's51-ikea-pens': ("IKEA Started by Selling Pens #shorts", "1943, Sweden: a 17-year-old sold pens by mail. #ikea #business #history #companyhistory", "Source: IKEA, 'History of IKEA' (ikea.com).", ['ikea history', 'ingvar kamprad', 'business history', 'empire files']),
 's52-great-wall-space': ("Can You See the Great Wall From Space? #shorts", "One of history's most repeated myths. #greatwall #space #history #myths", "Sources: NASA Earth Observatory; Yang Liwei interview (October 2003).", ['great wall of china', 'seen from space', 'history myths', 'history unboxed']),
 's53-moai-walked': ("How Easter Island's Statues Walked #shorts", "The legend said they walked. An experiment showed how. #easterisland #moai #archaeology #solved", "Source: Lipo, Hunt and Rapu Haoa, Journal of Archaeological Science (2013).", ['easter island', 'moai', 'archaeology', 'finally solved']),
 's54-scifi-time-capsule': ("A Robot Finds a Time Capsule in the Year 3000 #shorts", "A sci-fi short story about a note, a recording and a tree. (Fiction.) #scifi #shortstory #future #story", "An original fictional story.", ['sci fi story', 'short story', 'time capsule', 'sci-fi tales']),
 's55-everyone-jumps': ("What If Everyone on Earth Jumped at Once? #shorts", "8 billion people, one jump. Earth wouldn't notice. #whatif #physics #earth #science", "A thought experiment based on Newton's third law; Earth's mass about 5.97 x 10^24 kg (NASA).", ['what if', 'everyone jumps', 'physics', 'earth']),
 's56-twitter-odeo': ("Twitter Began as a Side Project #shorts", "A podcast start-up, an Apple announcement and a 2006 brainstorm. #twitter #business #startup #history", "Sources: Nick Bilton, 'Hatching Twitter' (2013); Jack Dorsey's first tweet (21 March 2006).", ['twitter history', 'odeo', 'startup story', 'empire files']),
 's57-cleopatra-greek': ("Cleopatra Wasn't Egyptian #shorts", "Egypt's most famous queen came from a Greek-speaking dynasty. #cleopatra #history #egypt #historyfacts", "Sources: Plutarch, Life of Antony 27; Encyclopaedia Britannica, 'Cleopatra'.", ['cleopatra', 'ptolemaic egypt', 'history facts', 'history unboxed']),
 's58-pisa-lean': ("Why the Leaning Tower of Pisa Leans #shorts", "Soft ground, long pauses and a 1990s rescue. #pisa #leaningtower #engineering #solved", "Source: Burland, Jamiolkowski and Viggiani, 'Leaning Tower of Pisa: behaviour after stabilization operations' (2009).", ['leaning tower of pisa', 'engineering', 'italy', 'finally solved']),
 's59-no-tilt': ("What If Earth Had No Tilt? #shorts", "No tilt, no seasons. #whatif #earth #seasons #science", "Source: NASA Space Place, 'What Causes the Seasons?'.", ['what if', 'earth tilt', 'seasons', 'science']),
 's60-mammoth-pyramids': ("Mammoths Were Alive When the Pyramids Were Built #shorts", "The last mammoths lived on Wrangel Island until about 4,000 years ago. #mammoth #history #pyramids #historyfacts", "Sources: Vartanyan et al., Nature (1993); Dehasque et al., Cell (2024).", ['woolly mammoth', 'great pyramid', 'history facts', 'history unboxed']),
 's61-bubble-wrap': ("Bubble Wrap Was Meant to Be Wallpaper #shorts", "Two failed products later, IBM came calling. #bubblewrap #business #history #invention", "Source: Sealed Air, company history.", ['bubble wrap', 'invention', 'business history', 'empire files']),
 's62-dinosaur-impact': ("How We Found What Killed the Dinosaurs #shorts", "A metal layer, a hidden crater and a 10 km space rock. #dinosaurs #asteroid #science #solved", "Sources: Alvarez et al., Science (1980); Hildebrand et al., Geology (1991).", ['dinosaur extinction', 'chicxulub', 'asteroid', 'finally solved']),
 's63-fold-paper': ("Fold Paper 42 Times and You Reach the Moon #shorts", "Every fold doubles it. 42 folds: about 440,000 km. #whatif #maths #space #science", "Simple doubling: 0.1 mm x 2^42. Moon distance from NASA.", ['what if', 'fold paper 42 times', 'exponential', 'moon']),
}
ORDER = ['s49-bermuda-triangle', 's46-drive-to-moon', 's47-youtube-dating', 's48-napoleon-height', 's50-venus-day', 's53-moai-walked',
         's51-ikea-pens', 's52-great-wall-space', 's55-everyone-jumps', 's58-pisa-lean', 's56-twitter-odeo', 's57-cleopatra-greek',
         's59-no-tilt', 's62-dinosaur-impact', 's61-bubble-wrap', 's60-mammoth-pyramids', 's63-fold-paper', 's54-scifi-time-capsule']
for k, vid in enumerate(ORDER):
    day = 8 + k // 2; t = ['09:30', '17:30'][k % 2]
    ti, cap, src, tags = M[vid]
    m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'2026-12-{day:02d}T{t}:00+05:30')
    m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    if vid.startswith('s54'): m['categoryId'] = 24
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
    print(m['when'], vid)
