"""Shorts s46-s63 (written 4 Dec 2026). Facts checked against the sources listed in meta_w5.py."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s46-drive-to-moon', 'WI', [
 ("What if you could drive a car straight up to the Moon?", 'moon_landing', ['DRIVE TO', '!THE MOON']),
 ("The Moon is, on average, about three hundred and eighty four thousand kilometres away.", 'orbit_line', ['384,400', 'KM']),
 ("Now set your speed to a steady one hundred kilometres an hour, and never stop.", 'speed_dial', ['100', 'KM/H']),
 ("That's three thousand eight hundred hours of driving. About one hundred and sixty days.", 'stopwatch', ['!160', 'DAYS']),
 ("No toilet breaks, no sleep, no traffic. Just over five months behind the wheel.", 'clock_820', ['5+', 'MONTHS']),
 ("The Apollo astronauts did the same trip in about three days, travelling thousands of kilometres an hour.", 'moon_landing', ['APOLLO:', '~3 DAYS']),
 ("So pack snacks. A lot of snacks. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s47-youtube-dating', 'EF', [
 ("YouTube didn't start as a place for cat videos. It started as a dating idea.", 'play_badge', ['A DATING', '!SITE?']),
 ("In early 2005, three PayPal alumni, Chad Hurley, Steve Chen and Jawed Karim, started building it.", 'money', ['2005', 'PAYPAL ALUMNI']),
 ("The co-founders later said the first plan was a video dating site, where people would upload videos about themselves.", 'smartphone', ['VIDEO', 'DATING']),
 ("Almost nobody uploaded dating videos. So they opened the site to any video at all.", 'question', ['NOBODY', 'CAME']),
 ("The first video ever, Me at the zoo, went up on the twenty third of April, 2005. It's nineteen seconds long.", 'play_badge', ['ME AT', '!THE ZOO']),
 ("Just eighteen months later, Google bought YouTube for one point six five billion dollars.", 'money', ['!$1.65', 'BILLION']),
 ("A failed dating site became the biggest video platform on Earth. Follow for more empire files.", 'graph_up', ['PLAN B', 'WON'])])

S('s48-napoleon-height', 'HU', [
 ("Napoleon wasn't short. History just got the units wrong.", 'crown', ['NOT', '!SHORT']),
 ("After he died in 1821, his height was recorded as five feet two inches.", 'scales', ['5 FT', '2 IN']),
 ("But those were French feet and inches, which were longer than English ones.", 'question', ['FRENCH', 'INCHES']),
 ("Converted properly, Napoleon stood about one metre sixty nine. Average, or a little taller, for a Frenchman of his time.", 'scales', ['~1.69 M', 'AVERAGE']),
 ("British cartoonists, like James Gillray, loved drawing him as a tiny, angry little man.", 'newspaper', ['THE', '!CARTOONS']),
 ("And his nickname, the little corporal, was a term of affection from his soldiers, not a comment on his height.", 'helmet', ['LITTLE', 'CORPORAL']),
 ("A myth made of bad maths and good cartoons. Follow for more history, unboxed.", 'crown', ['MYTH', 'UNBOXED'])])

S('s49-bermuda-triangle', 'FS', [
 ("Ships and planes vanish in the Bermuda Triangle. Or do they?", 'ship', ['THE BERMUDA', '!TRIANGLE']),
 ("The legend grew after the fifth of December, 1945, when five US Navy bombers, Flight 19, disappeared on a training flight.", 'compass', ['FLIGHT', '!19']),
 ("Radio messages show the flight leader got lost, flew the wrong way, and the planes ran out of fuel over the open sea.", 'compass', ['LOST', 'NO FUEL']),
 ("The area is one of the busiest stretches of ocean in the world, with storms that build fast.", 'rogue_wave', ['BUSY', 'STORMY']),
 ("The US Coast Guard and the insurer Lloyd's of London have both said it is not unusually dangerous.", 'scales', ['NO MORE', 'DANGEROUS']),
 ("More traffic means more accidents. Not monsters, not magnets, not lost cities.", 'question', ['NO', 'MAGIC']),
 ("Just a busy, stormy sea. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s50-venus-day', 'WI', [
 ("What if you lived on Venus? Your birthday would come before tomorrow.", 'sun', ['LIFE ON', '!VENUS']),
 ("Venus spins very slowly. One full turn takes two hundred and forty three Earth days.", 'stopwatch', ['243', 'DAYS']),
 ("But it goes around the Sun in only about two hundred and twenty five Earth days.", 'orbit_line', ['YEAR:', '225 DAYS']),
 ("So a single spin of Venus lasts longer than its whole year.", 'clock_820', ['DAY >', '!YEAR']),
 ("It also spins backwards, compared with most planets. On Venus, the Sun would rise in the west.", 'sun', ['SUN RISES', 'IN THE WEST']),
 ("Of course, with clouds this thick, you'd never actually see the sunrise.", 'earth_half', ['NO', 'VIEW']),
 ("A world where a day outlasts a year. Follow for more what ifs.", 'orbit_line', ['WHAT', '!IF?'])])

S('s51-ikea-pens', 'EF', [
 ("Before IKEA sold furniture, it sold pens.", 'money', ['IKEA SOLD', '!PENS']),
 ("Ingvar Kamprad started the company in Sweden in 1943, when he was just seventeen.", 'family', ['1943', 'AGE 17']),
 ("The name is his initials, I K, plus E for Elmtaryd, his family farm, and A for Agunnaryd, his village.", 'question', ['I.K.', 'E.A.']),
 ("At first he sold small things by mail: pens, wallets, picture frames and watches.", 'newspaper', ['PENS', 'WALLETS']),
 ("Furniture arrived in 1948, and the first IKEA catalogue followed in 1951.", 'newspaper', ['FURNITURE', '1948']),
 ("Flat packs came later, after an employee took the legs off a table so it would fit in a car.", 'last_store', ['FLAT', '!PACK']),
 ("From pens to the world's biggest furniture brand. Follow for more empire files.", 'graph_up', ['EMPIRE', 'FILES'])])

S('s52-great-wall-space', 'HU', [
 ("You can see the Great Wall of China from space. That's one of history's best known myths.", 'earth', ['GREAT WALL', 'FROM SPACE?']),
 ("The wall is long, but it's narrow, mostly only a few metres wide, and the same colour as the land around it.", 'mountains', ['ONLY', 'METRES WIDE']),
 ("From the Moon, it's completely invisible. You can't even pick out a single country's buildings.", 'moon_landing', ['FROM THE MOON?', '!NO']),
 ("In 2003, Yang Liwei, China's first astronaut, said he looked for it and could not see it.", 'magnifier', ['2003', 'YANG LIWEI']),
 ("From low orbit, astronauts say it's extremely hard to spot without a camera zoom, and roads and airports are easier.", 'magnifier', ['HARD', 'TO SPOT']),
 ("The myth was printed long before anyone had actually been to space.", 'newspaper', ['MYTH', 'FIRST']),
 ("An amazing wall, just not a space landmark. Follow for more history, unboxed.", 'question', ['MYTH', 'UNBOXED'])])

S('s53-moai-walked', 'FS', [
 ("How did Easter Island's giant statues get across the island? The islanders said they walked.", 'stone', ['THE STATUES', '!WALKED']),
 ("The Rapa Nui people carved nearly a thousand statues, called moai, mostly from one volcanic quarry.", 'volcano', ['~1,000', 'MOAI']),
 ("Some weigh many tonnes, and the island had no wheels and no large animals to pull them.", 'stone', ['NO', 'WHEELS']),
 ("Rapa Nui stories said the moai walked to their platforms.", 'stone_trail', ['THEY', 'WALKED']),
 ("In 2012, archaeologists Carl Lipo and Terry Hunt tested it with a replica and a small team pulling ropes from each side.", 'rope', ['ROPES', 'EACH SIDE']),
 ("Rocked side to side, the statue waddled forward, upright. It really did look like it was walking.", 'stone_trail', ['IT', '!WADDLED']),
 ("The legend was a description of the method. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s54-scifi-time-capsule', 'SF', [
 ("In the year three thousand, a robot dug up a box with a note inside.", 'skeleton_dig', ['YEAR', '!3000']),
 ("Dear future, the note said. We hope you still have trees, and music, and long summer evenings.", 'newspaper', ['DEAR', 'FUTURE']),
 ("The robot had never seen a tree. The forests had moved underground, long ago.", 'mountains', ['NO', 'TREES']),
 ("But it knew what music was. So it played the old recording tucked inside the box.", 'golden_record', ['THE', '!RECORDING']),
 ("It was a child laughing, and somebody humming along, off key.", 'soundwave', ['LAUGHTER']),
 ("The robot saved the sound and sent it to every machine on the planet.", 'earth', ['SEND', 'TO ALL']),
 ("And the next morning, for the first time in centuries, the machines planted a tree. Follow for more sci-fi tales.", 'xmas_tree', ['A NEW', '!TREE'])])

S('s55-everyone-jumps', 'WI', [
 ("What if every person on Earth jumped at the exact same moment?", 'family', ['EVERYONE', '!JUMPS']),
 ("That's about eight billion people. Together we weigh somewhere around four hundred million tonnes.", 'scales', ['8 BILLION', 'PEOPLE']),
 ("Sounds like a lot. But Earth weighs about six thousand billion billion tonnes.", 'earth', ['EARTH:', '!HUGE']),
 ("When we push off, Earth moves the other way, but by far less than the width of an atom.", 'float_person', ['LESS THAN', 'AN ATOM']),
 ("And when we all land, we push it right back to where it was.", 'earth', ['NET', '!ZERO']),
 ("No earthquake, no orbit change. Just a lot of very tired people.", 'graph_down', ['NOTHING', 'HAPPENS']),
 ("The planet would not even notice. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s56-twitter-odeo', 'EF', [
 ("Twitter was a side project at a podcast company.", 'soundwave', ['A PODCAST', '!COMPANY']),
 ("In 2005, a start-up called Odeo was building a podcast platform in San Francisco.", 'soundwave', ['ODEO', '2005']),
 ("Then Apple added podcasts to iTunes, and Odeo's business suddenly looked doomed.", 'graph_down', ['APPLE', 'MOVED IN']),
 ("The team held brainstorms for new ideas. Jack Dorsey pitched sharing short status updates by text message.", 'smartphone', ['STATUS', 'UPDATES']),
 ("On the twenty first of March, 2006, he posted the first one: just setting up my twttr.", 'smartphone', ['TWTTR', '2006']),
 ("The podcast company faded. The side project went global.", 'graph_up', ['THE SIDE', '!PROJECT']),
 ("Sometimes your plan B is the real plan. Follow for more empire files.", 'smartphone', ['PLAN B', 'WON'])])

S('s57-cleopatra-greek', 'HU', [
 ("Cleopatra ruled Egypt. But her family wasn't Egyptian.", 'crown', ['NOT', '!EGYPTIAN']),
 ("She came from the Ptolemies, a Greek speaking dynasty from Macedonia.", 'amphora', ['THE', 'PTOLEMIES']),
 ("They took over Egypt after Alexander the Great died, in 323 BC.", 'scutum', ['323 BC']),
 ("For about three hundred years, the royal family spoke Greek and ran Egypt from Alexandria.", 'city_ruin', ['GREEK', 'SPEAKERS']),
 ("The ancient writer Plutarch says Cleopatra was the first of her family to learn the Egyptian language.", 'book_doyle', ['THE FIRST', 'TO LEARN']),
 ("She was also the last ruler of the dynasty. After her death in 30 BC, Egypt became part of Rome.", 'crown', ['THE', '!LAST']),
 ("Egypt's most famous queen, and a Greek. Follow for more history, unboxed.", 'pyramid', ['HISTORY', 'UNBOXED'])])

S('s58-pisa-lean', 'FS', [
 ("Why does the Leaning Tower of Pisa lean, and why hasn't it fallen?", 'ground_crack', ['WHY DOES', '!IT LEAN?']),
 ("Building started in 1173. By the time workers reached the third floor, it was already tilting.", 'stone', ['1173']),
 ("The ground under it is soft clay and sand, and one side sank more than the other.", 'ground_crack', ['SOFT', 'GROUND']),
 ("Wars stopped the work for long stretches, which let the soil settle and probably saved it.", 'clock_820', ['LONG', 'PAUSES']),
 ("By 1990 the tilt was so bad that the tower was closed to visitors.", 'graph_down', ['CLOSED', '1990']),
 ("Engineers carefully removed soil from under the high side. The tower straightened by about forty centimetres.", 'check_stamp', ['~40 CM', 'STRAIGHTER']),
 ("It still leans, on purpose now. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s59-no-tilt', 'WI', [
 ("What if Earth stood perfectly straight, with no tilt at all?", 'earth_poles', ['NO', '!TILT']),
 ("Right now, Earth leans about twenty three and a half degrees. That tilt is what gives us seasons.", 'earth', ['23.5°']),
 ("Straighten it up, and every day would get roughly the same sunlight all year round.", 'sun', ['NO', '!SEASONS']),
 ("No summer holidays, no winter snow days. Each place would stay in one season forever.", 'xmas_tree', ['ONE SEASON', 'FOREVER']),
 ("The poles would stay cold all year, and the Sun would always sit on their horizon.", 'earth_frozen', ['FROZEN', 'POLES']),
 ("Day and night would be about twelve hours each, everywhere on the planet.", 'clock_820', ['12 HOURS', '12 HOURS']),
 ("A steady, boring planet. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s60-mammoth-pyramids', 'HU', [
 ("When the Great Pyramid was being built, woolly mammoths were still alive.", 'pyramid', ['PYRAMIDS', '+ MAMMOTHS']),
 ("Most mammoths died out around ten thousand years ago, at the end of the last ice age.", 'iceberg', ['ICE AGE', 'ENDS']),
 ("But a small group survived on Wrangel Island, in the Arctic Ocean off Siberia.", 'iceberg', ['WRANGEL', '!ISLAND']),
 ("Remains show they lived there until about four thousand years ago.", 'skeleton_dig', ['UNTIL', '~4,000 YRS AGO']),
 ("The Great Pyramid of Giza was finished around 2560 BC. That's about four and a half thousand years ago.", 'pyramid', ['~2560 BC']),
 ("So for centuries, pyramids and mammoths shared the same planet.", 'earth', ['SAME', '!PLANET']),
 ("History is closer together than it feels. Follow for more history, unboxed.", 'pyramid', ['HISTORY', 'UNBOXED'])])

S('s61-bubble-wrap', 'EF', [
 ("Bubble wrap was supposed to be wallpaper.", 'question', ['BUBBLE', '!WALLPAPER']),
 ("In 1957, two engineers, Al Fielding and Marc Chavannes, sealed two shower curtains together, trapping air bubbles.", 'magnifier', ['1957']),
 ("They hoped people would want textured wallpaper. Almost nobody did.", 'graph_down', ['NOBODY', 'WANTED IT']),
 ("They tried selling it as greenhouse insulation. That flopped too.", 'graph_down', ['FLOP', '#2']),
 ("Then IBM needed a way to protect its new computers during shipping.", 'ship', ['IBM', 'CALLED']),
 ("Their company, Sealed Air, became a packaging giant, and bubble wrap ended up everywhere.", 'graph_up', ['SEALED', '!AIR']),
 ("A failed wallpaper that everyone loves to pop. Follow for more empire files.", 'money', ['POP', 'POP'])])

S('s62-dinosaur-impact', 'FS', [
 ("What really wiped out the dinosaurs? For decades, nobody knew.", 'skeleton_dig', ['WHAT KILLED', 'THE DINOSAURS?']),
 ("In 1980, Luis and Walter Alvarez found a thin layer of rare metal in rocks around the world, sixty six million years old.", 'stone', ['66 MILLION', 'YEARS AGO']),
 ("That metal is common in asteroids, but rare on Earth's surface. They proposed a giant impact.", 'fireball', ['AN', '!ASTEROID']),
 ("The problem was, where was the crater?", 'magnifier', ['WHERE', 'IS IT?']),
 ("It turned up buried under Mexico's Yucatan Peninsula: the Chicxulub crater, about one hundred and eighty kilometres wide.", 'ground_crack', ['CHICXULUB', '~180 KM']),
 ("The impact threw so much dust and debris into the sky that the climate collapsed.", 'explosion', ['CLIMATE', 'COLLAPSE']),
 ("A space rock about ten kilometres wide ended their era. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s63-fold-paper', 'WI', [
 ("What if you folded a sheet of paper in half forty two times?", 'newspaper', ['FOLD IT', '!42 TIMES']),
 ("A normal sheet is about a tenth of a millimetre thick.", 'newspaper', ['0.1 MM']),
 ("Every fold doubles the thickness. Ten folds, and it's already about ten centimetres.", 'graph_up', ['10 FOLDS', '~10 CM']),
 ("Twenty folds, and it's taller than a hundred metre skyscraper.", 'graph_up', ['20 FOLDS', '100 M+']),
 ("Forty two folds, and the stack is about four hundred and forty thousand kilometres tall.", 'orbit_line', ['42 FOLDS', '440,000 KM']),
 ("That's farther than the Moon. In real life, nobody has folded paper much past twelve times.", 'moon_landing', ['PAST', '!THE MOON']),
 ("That's the power of doubling. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])
