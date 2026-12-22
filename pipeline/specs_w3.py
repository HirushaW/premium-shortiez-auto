import json, os
D = '/mnt/project-files/pipeline/specs'
def S(i, series, sheets, st):
    json.dump({"id": i, "series": series, "format": "9:16", "look": {"sheets": sheets},
               "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}, open(f'{D}/{i}.json', 'w'), indent=1)
S('s15-the-bloop', 'FS', ['ink', 'indigo', 'teal', 'ink', 'cream', 'indigo'], [
 ("In 1997, the ocean made a sound that nobody could explain.", 'hydrophone', ['1997', '!THE BLOOP']),
 ("Underwater microphones in the Pacific picked it up. It was so loud that sensors more than five thousand kilometres apart all heard it.", 'soundwave', ['HEARD', '5,000 KM APART']),
 ("Its pitch rose like a call from an animal. But it was far louder than any animal we know.", 'question', ['LOUDER THAN', 'ANY ANIMAL']),
 ("The internet decided it was a giant unknown sea monster. It even came from near where H. P. Lovecraft put his sunken monster city.", 'book_doyle', ['A SEA', '!MONSTER?']),
 ("Scientists at NOAA kept listening for years. They recorded more sounds like it, and traced them to the ice around Antarctica.", 'iceberg', ['TRACED TO', 'ANTARCTICA']),
 ("The Bloop was an icequake: a giant iceberg cracking apart. A sound that big can cross an entire ocean.", 'iceberg', ['!ICEQUAKE']),
 ("Not a monster. Just Antarctica, breaking. Follow for more mysteries that were finally solved.", 'check_stamp', ['SOLVED'])])
S('s16-blood-falls', 'FS', ['cream', 'vermilion', 'teal', 'ink', 'cream', 'vermilion'], [
 ("In Antarctica, there's a glacier that looks like it's bleeding.", 'blood_falls', ['A BLEEDING', '!GLACIER']),
 ("Geologist Griffith Taylor found it in 1911: a red stream pouring out of white ice. It's called Blood Falls.", 'blood_falls', ['1911', 'BLOOD FALLS']),
 ("Early explorers blamed red algae. Sensible guess. Wrong answer.", 'question', ['RED ALGAE?', 'NOPE']),
 ("Under the glacier is a pool of ancient, super salty water, sealed in for well over a million years. It's so salty it stays liquid below freezing.", 'iceberg', ['SEALED', '1,000,000+ YEARS']),
 ("That water is full of iron. When it seeps out and touches the air, the iron reacts with oxygen. It rusts.", 'blood_falls', ['IT', '!RUSTS']),
 ("And something lives in there: microbes, surviving in the dark, salty water with almost no oxygen.", 'dna', ['LIFE', 'IN THE DARK']),
 ("Not blood. Rust, with life inside it. Follow for more mysteries, finally solved.", 'check_stamp', ['NOT BLOOD', '!RUST'])])
S('s17-rogue-wave', 'FS', ['indigo', 'ink', 'teal', 'indigo', 'cream', 'ink'], [
 ("For centuries, sailors swore giant waves came out of nowhere. Scientists said they were exaggerating.", 'rogue_wave', ["SAILORS'", '!TALL TALES?']),
 ("Their maths said waves that big should almost never happen.", 'question', ['ALMOST', 'IMPOSSIBLE']),
 ("Then, on the first of January 1995, a laser on the Draupner gas platform, in the North Sea off Norway, was measuring a storm.", 'oil_platform', ['1 JAN 1995', 'DRAUPNER']),
 ("Most waves were about twelve metres high.", 'oil_platform', ['~12 METRES']),
 ("Then one hit at twenty five point six metres. About as tall as an eight storey building.", 'rogue_wave', ['!25.6 METRES']),
 ("It was the first hard proof that rogue waves are real. Satellites have since shown they're more common than anyone thought.", 'check_stamp', ['HARD', 'PROOF']),
 ("The sailors were right all along. Follow for more mysteries, finally solved.", 'ship', ['THE SAILORS', '!WERE RIGHT'])])
S('s18-king-car-park', 'HU', ['cream', 'vermilion', 'ink', 'cream', 'teal', 'marigold'], [
 ("A king of England was missing for five hundred years. He turned up under a car park.", 'car_park', ['UNDER A', '!CAR PARK']),
 ("Richard the Third was killed at the Battle of Bosworth in 1485, the last English king to die in battle.", 'crown', ['1485', 'RICHARD III']),
 ("He was buried in a church in Leicester. Then the church was torn down, and the grave was lost.", 'crown', ['THE GRAVE', '!WAS LOST']),
 ("Writer Philippa Langley was convinced he was still there. In 2012, a University of Leicester team started digging in a council car park.", 'car_park', ['2012', 'THE DIG']),
 ("On the very first day, they found human leg bones.", 'skeleton_dig', ['DAY ONE:', '!BONES']),
 ("A curved spine. Battle wounds to the skull. And in 2013, DNA from living relatives confirmed it.", 'dna', ['DNA', '!MATCH']),
 ("In 2015, he was reburied in Leicester Cathedral, right next to the car park. Follow for more History Unboxed.", 'crown', ['REBURIED', '2015'])])
S('s19-otzi-murder', 'HU', ['teal', 'cream', 'ink', 'teal', 'vermilion', 'cream'], [
 ("Europe's oldest mummy was murdered. It took ten years to notice.", 'arrowhead', ["EUROPE'S OLDEST", '!MURDER']),
 ("In 1991, two hikers in the Alps, near the border of Austria and Italy, found a body in the melting ice.", 'mountains', ['1991', 'A BODY IN THE ICE']),
 ("They thought he was a modern climber. He was about five thousand three hundred years old.", 'mountains', ['!5,300', 'YEARS OLD']),
 ("Scientists named him Otzi. He had a copper axe, a bow and arrows, and his last meal still in his stomach.", 'arrowhead', ['COPPER AXE', '+ ARROWS']),
 ("For years, people assumed he froze to death in a storm.", 'mountains', ['FROZE', 'TO DEATH?']),
 ("Then, in 2001, an X-ray showed a stone arrowhead buried in his left shoulder.", 'xray', ['AN ARROWHEAD', 'IN HIS SHOULDER']),
 ("It had torn a major artery. He likely bled to death quickly. A five thousand year old murder. Follow for more History Unboxed.", 'arrowhead', ['!MURDERED'])])
S('s20-endurance-found', 'FS', ['indigo', 'cream', 'ink', 'teal', 'indigo', 'cream'], [
 ("This ship sank in 1915, three kilometres under the Antarctic ice. In 2022, we found it.", 'ship_wreck', ['LOST 1915', '!FOUND 2022']),
 ("Ernest Shackleton's ship, the Endurance, was trapped and crushed by sea ice in the Weddell Sea.", 'ship_ice', ['TRAPPED', 'IN ICE']),
 ("Incredibly, all twenty eight men survived, after one of the greatest survival journeys in history.", 'lifeboat', ['ALL 28', '!SURVIVED']),
 ("Her captain, Frank Worsley, had recorded where she went down, using a sextant, the sun and the stars.", 'compass', ['FRANK', 'WORSLEY']),
 ("In 2022, the Endurance22 expedition sent underwater robots beneath the ice.", 'iceberg', ['UNDERWATER', 'ROBOTS']),
 ("They found her three thousand and eight metres down, about six kilometres from Worsley's position. Her name was still readable on the stern.", 'ship_wreck', ['3,008 M', 'DOWN']),
 ("The date? Exactly one hundred years after Shackleton's funeral. Follow for more mysteries, finally solved.", 'check_stamp', ['100 YEARS', 'TO THE DAY'])])
S('s21-celeste-warm-tea', 'FS', ['cream', 'ink', 'marigold', 'cream', 'vermilion', 'ink'], [
 ("The most famous detail of the Mary Celeste ghost ship never happened.", 'ghost_ship', ['IT NEVER', '!HAPPENED']),
 ("You've probably heard it: tea still warm in the cups, breakfast on the table, as if the crew vanished mid-meal.", 'book_doyle', ['WARM TEA?', 'BREAKFAST?']),
 ("That comes from a short story, published in 1884 without the author's name.", 'book_doyle', ['1884', 'A SHORT STORY']),
 ("The writer was a young doctor named Arthur Conan Doyle. A few years later, he created Sherlock Holmes.", 'book_doyle', ['ARTHUR', '!CONAN DOYLE']),
 ("Many readers took his story as fact. The invented details stuck.", 'question', ['FICTION', 'BECAME FACT']),
 ("The real ship was wet, untidy, and abandoned in a hurry. Her lifeboat and navigation instruments were gone.", 'lifeboat', ['THE REAL SHIP', 'WAS A MESS']),
 ("So, no warm tea. Just a mystery that a famous writer made even stranger. Follow for more.", 'check_stamp', ['NO', '!WARM TEA'])])
S('s22-celeste-answer', 'FS', ['ink', 'teal', 'cream', 'indigo', 'ink', 'cream'], [
 ("Ten people vanished from the Mary Celeste in 1872. Here's the most likely reason.", 'ghost_ship', ['10 PEOPLE', '!VANISHED']),
 ("The ship's pump had been taken apart. It was probably blocked, so the crew couldn't easily tell how much water they were taking on.", 'pump', ['THE PUMP', '!WAS BROKEN']),
 ("A sounding rod lay on deck, as if someone had been measuring the water by hand. And land was in sight: the island of Santa Maria.", 'map_azores', ['LAND', 'IN SIGHT']),
 ("So the captain, with his wife and baby daughter aboard, took the sextant, the clock and the papers, and put everyone in the lifeboat.", 'lifeboat', ['ABANDON', '!SHIP']),
 ("A heavy rope was found broken, trailing behind the ship. It may have tied the lifeboat to the Mary Celeste.", 'rope', ['A BROKEN', 'TOW ROPE?']),
 ("If it snapped in rough seas, the ship sailed away without them. She never sank. They were never seen again.", 'ghost_ship', ['SHE NEVER', 'SANK']),
 ("No monsters. Just a terrible decision on bad information. Full story on our channel.", 'check_stamp', ['THE MOST', 'LIKELY ANSWER'])])
S('s23-oceans-to-poles', 'WI', ['indigo', 'teal', 'ink', 'indigo', 'cream', 'teal'], [
 ("If Earth slowly stopped spinning, the oceans would move to the poles.", 'earth_poles', ['OCEANS', '!TO THE POLES']),
 ("Earth's spin makes it bulge at the middle. The distance to its centre is about twenty one kilometres greater at the equator.", 'earth', ['21 KM', '!BULGE']),
 ("The oceans bulge out with it. Stop the spin, and nothing holds that water there any more.", 'tsunami', ['NOTHING', 'HOLDS IT']),
 ("So the water drains towards the poles, where it now sits lowest.", 'earth_poles', ['WATER', 'FLOWS NORTH + SOUTH']),
 ("A computer model by the mapping company Esri showed the result: two huge polar oceans, and one giant continent wrapped around the middle of the planet.", 'earth_poles', ['ONE', '!GIANT CONTINENT']),
 ("And one day would last a whole year: six months of daylight, then six months of night.", 'earth_half', ['1 DAY =', '!1 YEAR']),
 ("Would you live on the giant continent? Follow Premium Shortiez for more what ifs.", 'question', ['WOULD YOU', 'LIVE THERE?'])])
S('s24-days-19-hours', 'WI', ['ink', 'indigo', 'cream', 'teal', 'ink', 'indigo'], [
 ("A day on Earth used to be less than nineteen hours long.", 'clock_820', ['DAY =', '!<19 HOURS']),
 ("Earth's spin is slowing down, very gradually. The Moon is the reason.", 'tidal_moon', ['THE MOON', 'IS THE BRAKE']),
 ("The Moon's gravity raises tides. As Earth turns, those tides drag against the sea floor, like a gentle brake.", 'tidal_moon', ['TIDES', '= BRAKES']),
 ("It's tiny: about two thousandths of a second longer per century. But over hundreds of millions of years, it adds up.", 'clock_820', ['~2 MS', 'PER CENTURY']),
 ("A 2018 study estimated that about one point four billion years ago, a day lasted under nineteen hours.", 'clock_820', ['1.4 BILLION', 'YEARS AGO']),
 ("And the Moon is drifting away from us, about three point eight centimetres a year. About as fast as your fingernails grow.", 'tidal_moon', ['3.8 CM', '!PER YEAR']),
 ("Follow Premium Shortiez for more of the strange universe.", 'earth', ['STRANGE', 'SPACE'])])
S('s25-blockbuster-late-fees', 'EF', ['marigold', 'indigo', 'cream', 'marigold', 'ink', 'indigo'], [
 ("Blockbuster made around eight hundred million dollars a year from punishing its own customers.", 'late_fee', ['~$800', '!MILLION']),
 ("Late fees. Return a tape or DVD late, and you paid extra.", 'late_fee', ['LATE', '!FEES']),
 ("In 2000, late fees reportedly made up about sixteen percent of Blockbuster's revenue.", 'money', ['16%', 'OF REVENUE']),
 ("Customers hated them. And a small startup built its whole pitch around that hate.", 'family', ['CUSTOMERS', 'HATED THEM']),
 ("In 1999, Netflix switched to subscriptions: keep the DVDs as long as you like, and no late fees, ever.", 'red_envelope', ['NO LATE FEES', '!EVER']),
 ("Blockbuster dropped late fees on many rentals at the start of 2005. By then, Netflix was already growing fast.", 'graph_up', ['2005', 'TOO LATE?']),
 ("In 2010, Blockbuster filed for bankruptcy. Follow for more Empire Files.", 'graph_down', ['BANKRUPT', '!2010'])])
S('s26-last-blockbuster', 'EF', ['indigo', 'marigold', 'cream', 'indigo', 'ink', 'marigold'], [
 ("There is one Blockbuster left on Earth.", 'last_store', ['ONE', '!LEFT']),
 ("At its peak, Blockbuster was the biggest video rental chain in the world, with thousands of stores.", 'store_closed', ['THOUSANDS', 'OF STORES']),
 ("Then came DVDs by post, one dollar rental kiosks, and streaming. In 2010, Blockbuster went bankrupt.", 'tv_stream', ['STREAMING', 'ARRIVED']),
 ("The company-run stores were all gone by early 2014. But one franchise store refused to close.", 'store_closed', ['ONE', 'REFUSED']),
 ("It's in Bend, Oregon. Since 2019, it has been the last Blockbuster on the planet.", 'last_store', ['BEND,', 'OREGON']),
 ("It became a tourist attraction, and even the subject of a documentary.", 'popcorn', ['A TOURIST', '!ATTRACTION']),
 ("Would you visit? Follow for more Empire Files.", 'question', ['WOULD YOU', 'VISIT?'])])
S('s27-celeste-ending', 'HU', ['ink', 'cream', 'vermilion', 'ink', 'teal', 'cream'], [
 ("The ghost ship Mary Celeste didn't sink at sea. Her last captain crashed her on purpose.", 'ghost_ship', ['CRASHED', '!ON PURPOSE']),
 ("After her crew vanished in 1872, she went back to work. Over twelve years she passed through a string of owners. Sailors said she was cursed.", 'ghost_ship', ['CURSED?']),
 ("In 1885, Captain Gilman Parker ran her onto a coral reef off Haiti.", 'map_azores', ['1885', 'HAITI']),
 ("The plan was insurance fraud. Claim a fortune for a cargo that was mostly worthless.", 'money', ['!INSURANCE', 'FRAUD']),
 ("It was discovered. Parker was put on trial, and died a few months later, before the case was settled.", 'scales', ['CAUGHT']),
 ("In 2001, a team said it found her wreck on that reef. Later tests on the wood suggest it came from a different ship, so it's disputed.", 'question', ['WRECK', 'FOUND?']),
 ("A ghost ship, ended by a con. Follow for more History Unboxed.", 'check_stamp', ['A GHOST SHIP', 'ENDED BY A CON'])])
print('ok')
