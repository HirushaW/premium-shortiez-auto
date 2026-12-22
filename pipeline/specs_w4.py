"""Shorts s28-s45 (written 30 Nov 2026). Facts checked against the sources listed in meta_w4.py."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s28-tunguska', 'FS', [
 ("In 1908, something flattened eighty million trees in Siberia. And left no crater.", 'fallen_trees', ['80 MILLION', '!TREES']),
 ("On the morning of the thirtieth of June, a huge explosion lit up the sky over the Tunguska River.", 'fireball', ['30 JUNE', '1908']),
 ("Trees were knocked flat across more than two thousand square kilometres, all pointing away from one spot.", 'fallen_trees', ['2,000+ KM²', 'FLATTENED']),
 ("The first scientific expedition, led by Leonid Kulik, only reached the site in 1927. He expected a giant crater. There was none.", 'magnifier', ['NO', '!CRATER']),
 ("Today, most scientists agree: a space rock, an asteroid or a comet, exploded in the air, several kilometres above the ground.", 'fireball', ['AN', '!AIRBURST']),
 ("The blast hit the forest, but the rock itself broke apart before it ever touched the ground.", 'fallen_trees', ['IT NEVER', 'HIT THE GROUND']),
 ("The biggest impact event in recorded history, and almost nobody saw it. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s29-dyatlov-pass', 'FS', [
 ("In 1959, nine hikers died in the Ural Mountains. Their tent was cut open from the inside.", 'tent', ['CUT FROM', '!THE INSIDE']),
 ("The group, led by Igor Dyatlov, camped on a snowy slope on the night of the first of February.", 'mountains', ['FEB', '1959']),
 ("Searchers later found the tent abandoned. The hikers had fled into the freezing dark, many without shoes.", 'tent', ['NO', 'SHOES']),
 ("For sixty years, people blamed everything: aliens, secret weapons, even a yeti.", 'question', ['ALIENS?', 'A YETI?']),
 ("In 2021, scientists Johan Gaume and Alexander Puzrin modelled the slope. They showed a small slab of snow could have broken loose and hit the tent.", 'avalanche', ['A SLAB', '!AVALANCHE']),
 ("Fearing a bigger avalanche, the hikers cut their way out and ran downhill, into a night that was far too cold to survive.", 'avalanche', ['THEY', 'RAN']),
 ("No yeti. A small avalanche, and a terrible night. Follow for more mysteries, finally solved.", 'check_stamp', ['THE MOST', 'LIKELY ANSWER'])])

S('s30-emu-war', 'HU', [
 ("In 1932, Australia sent soldiers with machine guns to fight birds. The birds won.", 'emu', ['THE BIRDS', '!WON']),
 ("After the First World War, many veterans farmed wheat in Western Australia.", 'emu', ['WESTERN', 'AUSTRALIA']),
 ("Then around twenty thousand emus arrived, eating and trampling the crops.", 'emu', ['~20,000', '!EMUS']),
 ("The farmers asked for help. The army sent Major Meredith, two soldiers, and two Lewis machine guns.", 'helmet', ['2 MACHINE', 'GUNS']),
 ("But emus are fast, and they scattered in small groups. The guns kept jamming.", 'emu', ['TOO', '!FAST']),
 ("Officially, nearly ten thousand rounds were fired. Fewer than a thousand emus were confirmed killed. The mission was called off.", 'graph_down', ['9,860 ROUNDS', '986 EMUS']),
 ("History calls it the Great Emu War. Follow for more History Unboxed.", 'emu', ['THE GREAT', '!EMU WAR'])])

S('s31-pompeii-date', 'HU', [
 ("We might have had the date of Pompeii's destruction wrong for centuries.", 'volcano', ['THE WRONG', '!DATE?']),
 ("In the year seventy nine, Mount Vesuvius erupted and buried the Roman town of Pompeii in ash.", 'volcano', ['79 AD', 'VESUVIUS']),
 ("For centuries, the date was given as the twenty fourth of August, based on a letter by Pliny the Younger, who watched it happen.", 'book_doyle', ['24 AUGUST?']),
 ("But people in the ruins wore warm clothes. And there were autumn fruits, like pomegranates.", 'amphora', ['AUTUMN', 'CLUES']),
 ("Then, in 2018, archaeologists found a charcoal scribble on a wall. It gives a date that works out as the seventeenth of October.", 'insula', ['17', '!OCTOBER']),
 ("It was written before the eruption, so the disaster likely happened later. Most experts now favour the twenty fourth of October.", 'volcano', ['LIKELY', '24 OCTOBER']),
 ("One charcoal note, and history moved by two months. Follow for more History Unboxed.", 'check_stamp', ['2 MONTHS', 'LATER'])])

S('s32-nintendo-cards', 'EF', [
 ("Nintendo is more than a hundred and thirty years old. It started out making playing cards.", 'hanafuda', ['PLAYING', '!CARDS']),
 ("In 1889, Fusajiro Yamauchi opened a small shop in Kyoto, Japan, selling hand-made hanafuda cards.", 'hanafuda', ['KYOTO', '1889']),
 ("The cards sold well for decades. But by the 1960s, the company needed something new.", 'graph_down', ['NEED', 'SOMETHING NEW']),
 ("Grandson Hiroshi Yamauchi tried almost everything: a taxi company, even instant rice. Most of it flopped.", 'question', ['TAXIS?', 'INSTANT RICE?']),
 ("Then an engineer named Gunpei Yokoi built a toy grabbing arm for fun. It sold over a million.", 'graph_up', ['1,000,000+', '!SOLD']),
 ("Toys led to electronic games, and games led to Game Boy and Mario.", 'graph_up', ['GAMES']),
 ("And Nintendo still sells hanafuda cards today. Follow for more Empire Files.", 'hanafuda', ['STILL', '!SOLD TODAY'])])

S('s33-excite-google', 'EF', [
 ("In 1999, someone could have bought Google for seven hundred and fifty thousand dollars. They said no.", 'search_box', ['$750,000', '!NO THANKS']),
 ("Larry Page and Sergey Brin wanted to get back to their studies at Stanford. So they tried to sell their search engine.", 'search_box', ['FOR SALE']),
 ("They offered it to Excite, one of the biggest web portals of the time, for one million dollars.", 'money', ['$1 MILLION']),
 ("Vinod Khosla, an investor who backed Excite, talked them down to seven hundred and fifty thousand.", 'handshake_no', ['$750K']),
 ("Excite's chief executive, George Bell, still turned it down.", 'handshake_no', ['TURNED', '!DOWN']),
 ("Excite went bankrupt in 2001. Google became one of the most valuable companies on Earth.", 'graph_up', ['BANKRUPT', 'VS. GIANT']),
 ("The best deal never made. Follow for more Empire Files.", 'check_stamp', ['THE BEST', '!DEAL NEVER MADE'])])

S('s34-instagram-13', 'EF', [
 ("Thirteen employees. One billion dollars.", 'photo_app', ['13 PEOPLE', '!$1 BILLION']),
 ("Kevin Systrom first built an app called Burbn, for checking in to places. It was cluttered and confusing.", 'smartphone', ['FIRST:', 'BURBN']),
 ("With Mike Krieger, he cut it down to one thing people actually used: sharing photos.", 'photo_app', ['JUST', '!PHOTOS']),
 ("They launched Instagram in October 2010. Twenty five thousand people signed up on the first day.", 'graph_up', ['25,000', 'ON DAY ONE']),
 ("Eighteen months later, in April 2012, Facebook bought it for one billion dollars.", 'money', ['APRIL 2012', '!$1 BILLION']),
 ("At the time, Instagram had just thirteen employees.", 'family', ['13', '!EMPLOYEES']),
 ("Sometimes the best move is to delete most of your idea. Follow for more Empire Files.", 'check_stamp', ['LESS', 'IS MORE'])])

S('s35-moon-vanished', 'WI', [
 ("What if the Moon vanished tonight?", 'moon_gone', ['NO', '!MOON']),
 ("First, the nights would get much darker. No moonlight, ever.", 'moon_dark', ['DARKER', 'NIGHTS']),
 ("Then the tides. Most of the pull that makes ocean tides comes from the Moon. The Sun's pull is less than half as strong.", 'tidal_moon', ['SMALLER', '!TIDES']),
 ("High and low tide would still happen, but far weaker. Coastlines and sea life adapted to big tides would change.", 'tsunami', ['WEAKER', 'TIDES']),
 ("And over very long periods, Earth's tilt could wobble far more, because the Moon helps keep it steady. That tilt is what gives us seasons.", 'earth', ['A WOBBLY', '!PLANET']),
 ("Our days would also stop slowly getting longer, since the Moon is what brakes Earth's spin.", 'clock_820', ['NO MORE', 'BRAKES']),
 ("We'd survive. But Earth would never be quite the same. Follow for more what ifs.", 'question', ['WE', 'SURVIVE'])])

S('s36-earth-tunnel', 'WI', [
 ("If you dug a tunnel straight through Earth and jumped in, how long would the fall take?", 'earth_tunnel', ['JUMP', '!THROUGH EARTH']),
 ("Ignore the heat and the air. Just gravity.", 'earth_tunnel', ['JUST', 'GRAVITY']),
 ("You'd speed up all the way to the centre, then slow down as you climbed towards the other side.", 'earth_tunnel', ['FASTER', 'THEN SLOWER']),
 ("The classic textbook answer is about forty two minutes.", 'stopwatch', ['42 MIN?']),
 ("But Earth's core is much denser than its crust. In 2015, physicist Alexander Klotz used real data on Earth's density.", 'earth', ['A DENSER', '!CORE']),
 ("His answer: about thirty eight minutes. You'd arrive just as you stopped, at the other side of the planet.", 'stopwatch', ['~38', '!MINUTES']),
 ("Then you'd fall straight back. Forever, without air. Follow for more what ifs.", 'question', ['THEN', 'BACK AGAIN'])])

S('s37-sun-black-hole', 'WI', [
 ("What if the Sun turned into a black hole, with exactly the same mass?", 'black_hole', ['SUN →', '!BLACK HOLE']),
 ("It would shrink to about six kilometres across. Smaller than many cities.", 'black_hole', ['~6 KM', 'ACROSS']),
 ("But here's the surprise: Earth's orbit would not change at all. Same mass, same gravity at our distance.", 'orbit_line', ['SAME', '!ORBIT']),
 ("We wouldn't be sucked in. We'd keep circling, once a year, as always.", 'earth', ['NOT', 'SUCKED IN']),
 ("For about eight minutes, nothing would seem wrong, because sunlight takes that long to reach us.", 'clock_820', ['8 MIN', '20 SEC']),
 ("Then the sky would go dark, and Earth would slowly freeze.", 'earth_frozen', ['DARK', '!+ FROZEN']),
 ("Gravity would be fine. Light is what we'd lose. Follow for more what ifs.", 'sun_gone', ['NO', 'LIGHT'])])

S('s38-wow-signal', 'FS', [
 ("In 1977, a telescope picked up a signal so strange, an astronomer wrote Wow! next to it.", 'wow_printout', ['!WOW!']),
 ("On the fifteenth of August, the Big Ear radio telescope in Ohio recorded a powerful burst lasting about seventy two seconds.", 'dish', ['72', 'SECONDS']),
 ("Jerry Ehman circled the numbers on the printout. Six E Q U J 5.", 'wow_printout', ['6EQUJ5']),
 ("It was never seen again. For decades, many wondered if it came from aliens.", 'question', ['ALIENS?']),
 ("In 2024, a team led by Abel Mendez, using old data from the Arecibo telescope, found similar but fainter signals from cold hydrogen clouds.", 'dish', ['HYDROGEN', '!CLOUDS']),
 ("Their idea: a sudden flash from a star briefly made one of those clouds glow very brightly.", 'galaxy', ['A COSMIC', 'FLASH']),
 ("Not proven yet, but the best answer so far. Follow for more mysteries, finally solved.", 'check_stamp', ['BEST', 'ANSWER YET'])])

S('s39-cleopatra-time', 'HU', [
 ("Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid.", 'pyramid', ['CLEOPATRA', '!VS TIME']),
 ("The Great Pyramid of Giza was built around 2560 BC.", 'pyramid', ['~2560 BC']),
 ("Cleopatra was born in 69 BC. So the pyramid was already about two and a half thousand years old.", 'crown', ['69 BC', '!2,500 YRS']),
 ("To her, it was ancient history.", 'pyramid', ['ANCIENT', 'TO HER']),
 ("The first Moon landing was in 1969. That's about two thousand and forty years after she was born.", 'moon_landing', ['1969', '~2,040 YRS']),
 ("So the gap between Cleopatra and Apollo 11 is about four hundred and fifty years shorter than the gap back to the pyramid.", 'moon_landing', ['SHORTER', '!GAP']),
 ("Ancient Egypt lasted a very, very long time. Follow for more History Unboxed.", 'check_stamp', ['MIND', '!BLOWN'])])

S('s40-oxford-aztecs', 'HU', [
 ("Oxford University is older than the Aztec Empire.", 'university', ['OXFORD', '!VS AZTECS']),
 ("Teaching was already happening in Oxford by 1096, according to the university itself.", 'university', ['1096']),
 ("It grew fast after 1167, when English students were banned from studying in Paris.", 'book_doyle', ['1167', 'GROWTH']),
 ("The Aztec city of Tenochtitlan was founded in 1325. More than two hundred years later.", 'insula', ['1325', 'TENOCHTITLAN']),
 ("And the Aztec Empire, the Triple Alliance, only formed in 1428.", 'crown', ['1428', '!EMPIRE']),
 ("Oxford is still teaching students today. The Aztec Empire fell in 1521.", 'university', ['STILL', 'TEACHING']),
 ("History overlaps in strange ways. Follow for more History Unboxed.", 'check_stamp', ['OLDER', '!THAN EMPIRES'])])

S('s41-stonehenge-scotland', 'FS', [
 ("Stonehenge's biggest mystery stone came from Scotland, over seven hundred kilometres away.", 'stonehenge', ['FROM', '!SCOTLAND']),
 ("The giant outer stones came from fairly nearby. But the smaller bluestones were hauled more than two hundred kilometres from the Preseli Hills in Wales.", 'map_britain', ['BLUESTONES:', 'WALES']),
 ("For a century, people assumed the Altar Stone, a six tonne slab at the centre, came from Wales too.", 'stonehenge', ['THE', '!ALTAR STONE']),
 ("In 2024, a team led by Anthony Clarke dated tiny mineral grains inside it.", 'magnifier', ['TINY', 'CRYSTALS']),
 ("They matched rock from the Orcadian Basin in north east Scotland.", 'map_britain', ['NORTH EAST', '!SCOTLAND']),
 ("That's the longest known journey for any Stonehenge stone. Nobody knows yet if it went by land or sea.", 'cannon_ship', ['LAND', 'OR SEA?']),
 ("One mystery solved, a bigger one opened. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED', '(MOSTLY)'])])

S('s42-shortest-war', 'HU', [
 ("The shortest war in history lasted under an hour.", 'stopwatch', ['UNDER', '!1 HOUR']),
 ("On the twenty fifth of August 1896, the Sultan of Zanzibar died, and his cousin Khalid seized the palace.", 'crown', ['ZANZIBAR', '1896']),
 ("Britain backed a different heir, and gave Khalid an ultimatum: leave by nine in the morning on the twenty seventh.", 'clock_820', ['9:00 AM', 'DEADLINE']),
 ("He didn't. At nine, British warships opened fire on the palace.", 'cannon_ship', ['9:02', '!FIRE']),
 ("Within about forty minutes, the palace was in ruins and the flag came down.", 'city_ruin', ['~40', '!MINUTES']),
 ("Sources put it between thirty eight and forty five minutes. Either way, it's the shortest war on record.", 'stopwatch', ['38-45 MIN']),
 ("A war you could fit in a lunch break. Follow for more History Unboxed.", 'check_stamp', ['SHORTEST', '!EVER'])])

S('s43-andromeda', 'WI', [
 ("If Andromeda were brighter, it would look about six times wider than the full Moon in our sky.", 'galaxy', ['6×', '!THE MOON']),
 ("Andromeda is the nearest big galaxy to ours, about two and a half million light years away.", 'galaxy', ['2.5 MILLION', 'LIGHT YEARS']),
 ("You can see it with your own eyes from a dark place. But only its bright centre, as a faint smudge.", 'magnifier', ['A FAINT', 'SMUDGE']),
 ("It's coming towards us at about a hundred and ten kilometres every second.", 'speed_dial', ['~110 KM', 'PER SECOND']),
 ("For years, astronomers said it would crash into the Milky Way in about four and a half billion years.", 'explosion', ['A CRASH?']),
 ("But a 2025 study using Hubble and Gaia data found only about a fifty fifty chance of a merger in the next ten billion years.", 'galaxy', ['!50/50']),
 ("Either way, Earth will be long gone, or fine. Follow for more what ifs.", 'question', ['MAYBE', 'NOT'])])

S('s44-scifi-lighthouse', 'SF', [
 ("At the edge of the galaxy, there's a lighthouse. And Ilo keeps it lit.", 'lighthouse', ['THE LAST', '!LIGHTHOUSE']),
 ("No ship has passed in three hundred years. Ilo polishes the lamp anyway.", 'lighthouse', ['300 YEARS', 'NO SHIPS']),
 ("Every night, it sends the same message into the dark. You are not lost. Come home.", 'soundwave', ['YOU ARE', '!NOT LOST']),
 ("Tonight, something answers. A tiny ship, damaged, drifting towards the light.", 'voyager', ['A SHIP', '!ANSWERS']),
 ("Inside is a child of a people who left long ago. The ship's log has one line, repeated. Follow the light.", 'logbook', ['FOLLOW', 'THE LIGHT']),
 ("Ilo finally understands. The lighthouse was never for ships passing by. It was for whoever came back.", 'lighthouse', ['FOR WHOEVER', '!CAME BACK']),
 ("This is a fictional story. Follow Premium Shortiez for more sci-fi tales.", 'check_stamp', ['FICTION', 'TALE'])])

S('s45-samsung-fish', 'EF', [
 ("Samsung started out selling dried fish.", 'dried_fish', ['DRIED', '!FISH']),
 ("In 1938, Lee Byung-chul opened a small trading company in Daegu, Korea, with around forty employees.", 'hours_trade', ['1938', 'DAEGU']),
 ("It sold dried fish, groceries and noodles, and shipped goods to Manchuria and Beijing.", 'dried_fish', ['FISH', 'NOODLES']),
 ("He called it Samsung, meaning three stars. Big, numerous, and powerful, everlasting.", 'sun', ['SAMSUNG =', '!THREE STARS']),
 ("After the Korean War, it moved into sugar, textiles and insurance.", 'graph_up', ['SUGAR', 'TEXTILES']),
 ("In 1969, it started Samsung Electronics, making black and white TVs.", 'tv_stream', ['1969', '!ELECTRONICS']),
 ("From dried fish to phones in your pocket. Follow for more Empire Files.", 'smartphone', ['FISH →', '!PHONES'])])
print('ok')
