"""Shorts s110-s121 (written 12 Dec 2026), for Instagram 24-28 Dec. New series mix (11 Dec reach analysis):
What If with "you", You-in-history survival, scary ocean/space mystery, On this day. No business, no sci-fi.
Hook on frame 0 (build hook_mode + coldOpen), 7 stations, ~30-40 s, no follow outro, last line loops to the opening.
Facts checked against the sources listed in meta_w9.py."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s110-lake-peigneur', 'FS', [
 ("In 1980, a whole lake in Louisiana drained down a hole in just a few hours.", 'ground_crack', ['LAKE', '!GONE']),
 ("An oil rig was drilling in Lake Peigneur. Right under it was a salt mine.", 'oil_platform', ['OIL RIG', 'SALT MINE']),
 ("The drill punched through the roof of the mine, and the lake started pouring in.", 'ground_crack', ['DRILL', '!THROUGH']),
 ("A giant whirlpool pulled down the rig, eleven barges and a tugboat.", 'anchor', ['11', 'BARGES']),
 ("Every miner underground got out alive. And nine barges later popped back up.", 'check_stamp', ['ALL', 'ESCAPED']),
 ("The canal to the sea ran backwards, making a waterfall about fifty metres tall.", 'mountains', ['50 M', '!WATERFALL']),
 ("The lake refilled, now with salt water. A lake that once drained down a hole.", 'question', ['DOWN', 'A HOLE'])])

S('s111-magellan-crew', 'HU', [
 ("Be glad you weren't a sailor on Magellan's voyage around the world.", 'ship', ['MAGELLAN', '!1519']),
 ("In 1519, five ships left Spain with about two hundred and seventy men.", 'compass', ['5 SHIPS', '~270 MEN']),
 ("Crossing the Pacific took over three months, with no fresh food.", 'ship_ice', ['3 MONTHS', 'NO FOOD']),
 ("They ate leather soaked in seawater, sawdust, and rats.", 'dried_fish', ['LEATHER', 'RATS']),
 ("Scurvy killed many of them. Then Magellan himself was killed in the Philippines.", 'skeleton_dig', ['SCURVY']),
 ("Three years later, one ship made it back to Spain, with just eighteen of the men.", 'ship_wreck_plain', ['1 SHIP', '!18 MEN']),
 ("Still want to be a sailor on Magellan's voyage?", 'ship', ['STILL', 'WANT TO?'])])

S('s112-fall-into-jupiter', 'WI', [
 ("What if you jumped into Jupiter?", 'galaxy', ['JUMP INTO', '!JUPITER']),
 ("There's nothing to land on. Jupiter is mostly hydrogen and helium gas, with no solid surface.", 'question', ['NO', 'GROUND']),
 ("It's so big that about thirteen hundred Earths could fit inside.", 'earth', ['1,300', 'EARTHS']),
 ("You'd fall through freezing clouds, in winds faster than four hundred kilometres an hour.", 'wind', ['400+', 'KM/H']),
 ("The deeper you go, the more the pressure crushes everything around you.", 'scales', ['CRUSHING', '!PRESSURE']),
 ("Near the centre, it's thought to be hotter than the surface of the Sun.", 'sun', ['HOTTER', 'THAN THE SUN']),
 ("And you'd never hit the bottom. So, still want to jump into Jupiter?", 'question', ['STILL', 'JUMPING?'])])

S('s113-carrington-event', 'FS', [
 ("In 1859, the Sun hit Earth so hard that telegraph wires threw sparks.", 'sun', ['1859', '!SOLAR STORM']),
 ("On the first of September, astronomer Richard Carrington saw a blinding flash on the Sun.", 'magnifier', ['A FLASH', 'ON THE SUN']),
 ("The next day, a huge storm from the Sun slammed into Earth's magnetic field.", 'earth_poles', ['THE NEXT', 'DAY']),
 ("Northern lights glowed as far south as the Caribbean.", 'galaxy', ['AURORA', 'CARIBBEAN']),
 ("Telegraph operators got electric shocks. Some lines kept working with the batteries unplugged.", 'telegraph', ['SPARKS', '!SHOCKS']),
 ("A storm that big today could knock out power grids and satellites.", 'graph_down', ['TODAY?', 'BLACKOUTS']),
 ("And scientists say it will happen again. Just like 1859.", 'sun', ['AGAIN?'])])

S('s114-victorian-london', 'HU', [
 ("Why you wouldn't survive a week in Victorian London.", 'city_ruin', ['VICTORIAN', '!LONDON']),
 ("Toilets drained straight into the River Thames, and people drank that water.", 'laundry_tub', ['DIRTY', 'WATER']),
 ("In 1854, cholera killed over six hundred people around one street pump in Soho.", 'pump', ['1854', '!CHOLERA']),
 ("A doctor, John Snow, mapped the deaths and had the pump handle taken off.", 'magnifier', ['JOHN', 'SNOW']),
 ("In the hot summer of 1858, the river smelled so bad it was called the Great Stink.", 'fumes', ['THE GREAT', '!STINK']),
 ("Only then did London build huge new sewers, over a thousand miles of them.", 'ground_crack', ['NEW', 'SEWERS']),
 ("Until then, good luck surviving a week in Victorian London.", 'city_ruin', ['GOOD', 'LUCK'])])

S('s115-fall-into-black-hole', 'WI', [
 ("What if you fell into a black hole?", 'black_hole', ['INTO A', '!BLACK HOLE']),
 ("Past its edge, called the event horizon, nothing can escape. Not even light.", 'void_bubble', ['NO', 'ESCAPE']),
 ("Near a small black hole, gravity pulls your feet much harder than your head.", 'black_hole', ['FEET', 'FIRST']),
 ("You'd be stretched out like spaghetti. Scientists really call it spaghettification.", 'rope', ['SPAGHETTI-', '!FICATION']),
 ("But a giant black hole is gentler. You could cross the edge without feeling a thing.", 'galaxy', ['GIANT', '= GENTLE']),
 ("To someone watching from far away, you'd seem to slow down, turn red and fade.", 'stopwatch_plain', ['SLOWING', 'DOWN']),
 ("They'd never see you go in. So, still want to fall into a black hole?", 'question', ['STILL', 'WANT TO?'])])

S('s116-oumuamua', 'FS', [
 ("In 2017, something from another star flew right through our solar system.", 'galaxy', ['NOT FROM', '!HERE']),
 ("A telescope in Hawaii spotted it, and named it Oumuamua. Hawaiian for scout.", 'magnifier', ['OUMUAMUA', 'SCOUT']),
 ("It was the first object ever seen visiting from outside our solar system.", 'orbit_line', ['1ST', 'VISITOR']),
 ("It was long and thin, and it tumbled end over end.", 'stone', ['LONG', 'AND THIN']),
 ("Then, as it left, it sped up. With no tail of gas anyone could see.", 'speed_dial', ['IT SPED', '!UP']),
 ("Some even asked if it was an alien probe. Most scientists think it was gas from ice, too faint to see.", 'question', ['ALIEN', 'PROBE?']),
 ("It's gone now, heading back out to the stars it came from.", 'galaxy', ['GONE', 'FOREVER'])])

S('s117-darwin-beagle', 'HU', [
 ("On the twenty seventh of December 1831, a seasick twenty two year old set sail.", 'ship', ['27 DEC', '!1831']),
 ("His name was Charles Darwin, and the ship was HMS Beagle.", 'book_doyle', ['CHARLES', 'DARWIN']),
 ("The trip was meant to take two years. It took almost five.", 'compass', ['ALMOST', '5 YEARS']),
 ("He was seasick for much of it, and spent most of the trip exploring on land.", 'tent', ['ON', 'LAND']),
 ("In 1835 he reached the Galapagos Islands, and saw mockingbirds and tortoises that differed from island to island.", 'house_fly', ['GALAPAGOS', '1835']),
 ("Years later, he wrote On the Origin of Species, about how life changes over time.", 'book_doyle', ['ORIGIN OF', '!SPECIES']),
 ("It all began with that ship leaving on the twenty seventh of December 1831.", 'ship', ['27 DEC', '1831'])])

S('s118-awake-11-days', 'WI', [
 ("What if you stayed awake for eleven days?", 'stopwatch_plain', ['11 DAYS', '!NO SLEEP']),
 ("In the winter of 1963, a seventeen year old student in San Diego actually did it.", 'clock_820', ['1963', 'AGE 17']),
 ("Randy Gardner stayed awake for two hundred and sixty four hours.", 'stopwatch_plain', ['264', 'HOURS']),
 ("He grew moody, struggled to focus, and forgot things.", 'question', ['MOODY', 'FORGETFUL']),
 ("He even started seeing things that weren't there.", 'ghost_ship', ['SEEING', '!THINGS']),
 ("When it ended, he slept for about fourteen hours. Today, record books won't accept attempts.", 'check_stamp', ['14 HOUR', 'SLEEP']),
 ("Too dangerous. So, would you stay awake for eleven days?", 'stopwatch_plain', ['WOULD', 'YOU?'])])

S('s119-gladiator-life', 'HU', [
 ("Why you wouldn't last long as a Roman gladiator.", 'helmet', ['GLADIATOR', '!LIFE']),
 ("Most gladiators were slaves, prisoners of war or criminals, sold to gladiator schools.", 'rope', ['SLAVES', 'PRISONERS']),
 ("They trained every day, and ate mostly barley and beans.", 'amphora', ['BARLEY', 'BEANS']),
 ("Their bones show they drank plant ash, likely to make their bones stronger.", 'skeleton_dig', ['ASH', '!DRINK']),
 ("Not every fight ended in death. Trained fighters were too expensive to lose.", 'coin', ['TOO', 'EXPENSIVE']),
 ("But the crowd could still decide whether a beaten fighter lived or died.", 'scutum', ['LIVE', 'OR DIE?']),
 ("So, how long would you last as a Roman gladiator?", 'helmet', ['HOW', 'LONG?'])])

S('s120-point-nemo', 'FS', [
 ("This is the loneliest spot in the ocean. The nearest people are often in space.", 'rogue_wave', ['POINT', '!NEMO']),
 ("Point Nemo is in the South Pacific, more than two thousand six hundred kilometres from any land.", 'compass', ['2,688', 'KM']),
 ("When the space station flies over, it's only about four hundred kilometres up.", 'orbit_line', ['ISS', '~400 KM UP']),
 ("So the closest humans are often astronauts.", 'float_person', ['CLOSEST', 'HUMANS']),
 ("It's so empty that space agencies crash old spacecraft there on purpose.", 'fireball', ['SPACECRAFT', '!GRAVEYARD']),
 ("Over two hundred and sixty spacecraft rest on the sea floor, including Russia's Mir station.", 'ship_wreck_plain', ['260+', 'CRAFT']),
 ("So if you're ever lost at Point Nemo, look up. The closest help is in space.", 'rogue_wave', ['LOOK', 'UP'])])

S('s121-first-cinema', 'HU', [
 ("On the twenty eighth of December 1895, people paid to watch a movie for the first time.", 'film_roll', ['28 DEC', '!1895']),
 ("The Lumiere brothers rented a room under a cafe in Paris.", 'popcorn', ['LUMIERE', 'BROTHERS']),
 ("Their machine, the Cinematographe, was a camera and a projector in one box.", 'camera_plain', ['CAMERA +', 'PROJECTOR']),
 ("They showed ten short films. Each was less than a minute long.", 'stopwatch_plain', ['10 FILMS', '<1 MIN']),
 ("The first showed workers walking out of their factory.", 'family', ['WORKERS', 'LEAVING']),
 ("Only a few dozen people came that night. Within weeks, crowds queued down the street.", 'graph_up', ['HUGE', '!QUEUES']),
 ("Every film you watch goes back to that night, the twenty eighth of December 1895.", 'film_roll', ['28 DEC', '1895'])])
