"""Shorts s82-s99 (written 4 Dec 2026). Facts checked against the sources listed in meta_w7.py.
Sticker notes: avoid stopwatch (38 MIN), search_box (1999/$750,000), last_store, logbook (25 Nov), university (1096),
laptop, paper_mill, ship_wreck (ENDURANCE), camera_proto (1975), vhs, pack_pole."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s82-neutron-spoon', 'WI', [
 ("What if you scooped up a sugar cube of neutron star?", 'galaxy', ['NEUTRON', '!STAR']),
 ("A neutron star is what's left after a giant star explodes. Its core collapses, crushed down to the size of a city.", 'explosion', ['A CITY-SIZED', 'STAR']),
 ("It can hold more mass than our whole Sun, packed into a ball only about twenty kilometres wide.", 'sun', ['MORE THAN', 'THE SUN']),
 ("So the matter inside is unbelievably dense.", 'scales', ['ULTRA', '!DENSE']),
 ("NASA says a sugar cube of it would weigh about a billion tonnes on Earth. About as much as a mountain.", 'mountains', ['1 CUBE =', '!1 BILLION T']),
 ("You couldn't lift it. Nothing on Earth could.", 'question', ['TOO', 'HEAVY']),
 ("A spoonful heavier than a mountain. Follow for more what ifs.", 'galaxy', ['WHAT', '!IF?'])])

S('s83-apple-wayne', 'EF', [
 ("Apple had a third founder. He sold his share for eight hundred dollars.", 'money', ['THE 3RD', '!FOUNDER']),
 ("In April 1976, Steve Jobs, Steve Wozniak and Ronald Wayne signed the papers that started Apple Computer.", 'newspaper', ['APRIL', '1976']),
 ("Wayne got ten percent. He also drew Apple's very first logo, Isaac Newton sitting under a tree.", 'fallen_trees', ['10%', 'STAKE']),
 ("Just twelve days later, worried about the risk and the debts, he sold his share back for eight hundred dollars.", 'handshake_no', ['12 DAYS', 'LATER']),
 ("Weeks later, he signed away any claim for another fifteen hundred dollars.", 'money', ['+$1,500']),
 ("Ten percent of Apple today would be worth hundreds of billions. Wayne has said he has no regrets.", 'graph_up', ['NO', '!REGRETS']),
 ("The founder who walked away. Follow for more empire files.", 'question', ['WOULD', 'YOU?'])])

S('s84-tallest-3800', 'HU', [
 ("For almost four thousand years, the tallest building on Earth was the Great Pyramid.", 'pyramid', ['TALLEST', '!3,800 YEARS']),
 ("It was finished around 2560 BC, for the pharaoh Khufu.", 'pyramid', ['~2560 BC', 'KHUFU']),
 ("It stood about one hundred and forty six metres tall, covered in smooth white limestone.", 'scales', ['146', 'METRES']),
 ("Empires rose and fell. Rome came and went. Nothing built by people was taller.", 'city_ruin', ['NOTHING', 'TALLER']),
 ("Then in 1311, England's Lincoln Cathedral got a new spire, about a hundred and sixty metres high.", 'crown', ['1311', 'LINCOLN']),
 ("That spire blew down in a storm in the 1500s. The pyramid is still standing.", 'wind', ['THE PYRAMID', '!WON']),
 ("A record held for about thirty eight centuries. Follow for more history, unboxed.", 'crown', ['HISTORY', 'UNBOXED'])])

S('s85-iss-day', 'WI', [
 ("What if you lived on the International Space Station?", 'orbit_line', ['LIFE ON', '!THE ISS']),
 ("You'd be about four hundred kilometres above Earth, moving at around twenty eight thousand kilometres an hour.", 'speed_dial', ['28,000', 'KM/H']),
 ("At that speed, you circle the whole planet about every ninety minutes.", 'earth', ['1 LAP', '~90 MIN']),
 ("That means around sixteen sunrises and sixteen sunsets, every single day.", 'sun', ['!16', 'SUNRISES']),
 ("Your body floats, so your muscles and bones weaken. Astronauts exercise about two hours a day.", 'float_person', ['2 HOURS', 'EXERCISE']),
 ("And with no up or down, you sleep strapped into a sleeping bag on the wall.", 'question', ['SLEEP ON', 'THE WALL']),
 ("Sixteen sunrises a day. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s86-hollywoodland', 'EF', [
 ("The Hollywood sign started as an advert for houses.", 'mountains', ['HOLLYWOOD', '!SIGN']),
 ("In 1923, it went up on a hill in Los Angeles, and it read Hollywoodland.", 'mountains', ['HOLLYWOOD', '!LAND']),
 ("It was built to sell homes in a new housing development, and it was only meant to last about a year and a half.", 'house_fly', ['A HOUSING', 'ADVERT']),
 ("Thousands of light bulbs made the letters flash at night.", 'sun', ['FLASHING', 'LIGHTS']),
 ("By then, Hollywood was the home of the movies, so the sign stayed.", 'film_roll', ['IT', 'STAYED']),
 ("In 1949, the last four letters were taken down, leaving just Hollywood.", 'newspaper', ['1949', 'NO LAND']),
 ("A property ad became a world famous landmark. Follow for more empire files.", 'graph_up', ['AD TO', 'ICON'])])

S('s87-hannibal-elephants', 'HU', [
 ("Over two thousand years ago, an army marched war elephants over the Alps.", 'mountains', ['ELEPHANTS', '!OVER THE ALPS']),
 ("In 218 BC, the general Hannibal led his army from Spain toward Italy to attack Rome.", 'compass', ['218 BC', 'HANNIBAL']),
 ("He brought about thirty seven elephants, according to ancient writers.", 'family', ['~37', 'ELEPHANTS']),
 ("Crossing the high mountain passes took about two weeks, through snow, cliffs and rockfalls.", 'avalanche', ['SNOW', 'AND ICE']),
 ("He lost a large part of his army on the way. Most of the elephants died within months.", 'graph_down', ['HEAVY', 'LOSSES']),
 ("But the surprise worked. Hannibal won battle after battle in Italy for years.", 'scutum', ['ROME', 'STUNNED']),
 ("The most daring march in ancient history. Follow for more history, unboxed.", 'crown', ['HISTORY', 'UNBOXED'])])

S('s88-walk-around-earth', 'WI', [
 ("What if you tried to walk all the way around the Earth?", 'earth', ['WALK', '!AROUND EARTH']),
 ("The equator is about forty thousand kilometres long.", 'orbit_line', ['40,075', 'KM']),
 ("Walking at five kilometres an hour, nonstop, with no sleep, that's about three hundred and thirty days.", 'speed_dial', ['NONSTOP:', '~334 DAYS']),
 ("Walk eight hours a day instead, and it takes nearly three years.", 'clock_820', ['8 H A DAY:', '!~3 YEARS']),
 ("You'd wear out dozens of pairs of shoes along the way.", 'rubber_boot', ['DOZENS', 'OF SHOES']),
 ("Of course, nearly eighty percent of the equator crosses ocean, so you'd need a boat too.", 'ship', ['~79%', 'OCEAN']),
 ("A very long walk. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s89-google-backrub', 'EF', [
 ("Google's first name was BackRub.", 'question', ['GOOGLE WAS', '!BACKRUB']),
 ("In 1996, two Stanford students, Larry Page and Sergey Brin, built a search engine that ranked pages by the links pointing to them.", 'magnifier', ['1996', 'STANFORD']),
 ("They called it BackRub, because it read the web's backlinks.", 'graph_up', ['BACK', 'LINKS']),
 ("In 1997 they renamed it Google, a play on googol, the number one followed by a hundred zeros.", 'question', ['1 + 100', 'ZEROS']),
 ("The idea was to organise a huge amount of information on the web.", 'newspaper', ['HUGE', 'AMOUNTS']),
 ("Google was founded as a company in September 1998, in a rented garage in California.", 'house_fly', ['1998', 'A GARAGE']),
 ("From BackRub to a verb. Follow for more empire files.", 'graph_up', ['JUST', 'GOOGLE IT'])])

S('s90-alexandria-decline', 'HU', [
 ("The Library of Alexandria didn't vanish in one great fire.", 'fire', ['NOT ONE', '!FIRE']),
 ("Built in Egypt around 300 BC, it became the ancient world's most famous collection of scrolls.", 'newspaper', ['~300 BC', 'SCROLLS']),
 ("In 48 BC, Julius Caesar's fighting in Alexandria started a fire. Some scrolls burned, but the library carried on.", 'fire', ['48 BC', 'DAMAGED']),
 ("Over the following centuries, it lost funding, and scholars were driven out by politics and war.", 'graph_down', ['SLOW', 'DECLINE']),
 ("Papyrus scrolls also rot, so they had to be copied again and again. Fewer and fewer were.", 'question', ['NOT', 'COPIED']),
 ("By the late Roman period, the great library had faded away.", 'city_ruin', ['FADED', 'AWAY']),
 ("Not a sudden blaze, but centuries of neglect. Follow for more history, unboxed.", 'crown', ['MYTH', 'UNBOXED'])])

S('s91-kola-hole', 'WI', [
 ("What if you tried to dig a hole to the centre of the Earth?", 'earth_tunnel', ['DIG TO', '!THE CORE']),
 ("Scientists actually tried. In 1970, they started drilling on the Kola Peninsula, in the far north of Russia.", 'ground_crack', ['1970', 'KOLA']),
 ("After about nineteen years, they reached just over twelve kilometres down. Still the deepest hole ever drilled.", 'ground_crack', ['12,262', 'METRES']),
 ("Down there, the rock was about a hundred and eighty degrees Celsius, too hot to keep going.", 'fire', ['180°C']),
 ("The hole is only about twenty three centimetres wide. Today it's sealed with a metal cap.", 'question', ['23 CM', 'WIDE']),
 ("And the Earth's centre is about six thousand four hundred kilometres down. They went about point two percent of the way.", 'earth_tunnel', ['ONLY', '!0.2%']),
 ("The deepest hole on Earth barely scratched it. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s92-sony-rice-cooker', 'EF', [
 ("Sony's first product was a rice cooker. It didn't work very well.", 'dish', ['A RICE', '!COOKER']),
 ("In 1946, in bombed-out Tokyo, Masaru Ibuka and Akio Morita started a small electronics company.", 'city_ruin', ['TOKYO', '1946']),
 ("One early idea was an electric rice cooker. It often burned the rice or left it undercooked.", 'fire', ['BURNT', 'RICE']),
 ("It never became a hit. So they moved on.", 'graph_down', ['A', 'FLOP']),
 ("In 1950, they made Japan's first tape recorder. Later came transistor radios and, in 1979, the Walkman.", 'soundwave', ['TAPE', 'RECORDER']),
 ("The company renamed itself Sony in 1958, from the Latin word sonus, meaning sound.", 'golden_record', ['SONUS', '= SOUND']),
 ("From burnt rice to the Walkman. Follow for more empire files.", 'graph_up', ['RICE TO', 'RADIOS'])])

S('s93-earl-sandwich', 'HU', [
 ("The sandwich is named after a real person: the Earl of Sandwich.", 'crown', ['THE EARL', '!OF SANDWICH']),
 ("John Montagu, the fourth Earl of Sandwich, was a British nobleman in the 1700s.", 'crown', ['JOHN', 'MONTAGU']),
 ("A popular story says he asked for meat between two slices of bread, so he could eat without leaving the card table.", 'hanafuda', ['THE CARD', 'TABLE']),
 ("Others say he was simply working hard at his desk. Either way, he didn't want to stop.", 'newspaper', ['TOO', 'BUSY']),
 ("Friends began ordering the same as Sandwich. And the name stuck.", 'family', ['SAME AS', 'SANDWICH']),
 ("People had eaten bread with fillings for centuries. He just gave it a name.", 'question', ['OLD FOOD', 'NEW NAME']),
 ("A lunch named after a lord. Follow for more history, unboxed.", 'crown', ['HISTORY', 'UNBOXED'])])

S('s94-saturn-float', 'WI', [
 ("What if you dropped Saturn into a giant bathtub?", 'laundry_tub', ['SATURN IN', '!A BATHTUB']),
 ("Saturn is huge. Around seven hundred and sixty Earths could fit inside it.", 'orbit_line', ['~760', 'EARTHS']),
 ("But it's made mostly of hydrogen and helium, the lightest stuff there is.", 'galaxy', ['MOSTLY', 'GAS']),
 ("On average, Saturn is less dense than water.", 'scales', ['LIGHTER', 'THAN WATER']),
 ("So, in a bathtub big enough, it would float.", 'laundry_tub', ['IT WOULD', '!FLOAT']),
 ("Of course, there's no tub that big, and the planet would leave a ring of its own.", 'question', ['A BIG', 'RING']),
 ("A planet that could float. Follow for more what ifs.", 'orbit_line', ['WHAT', '!IF?'])])

S('s95-hp-garage', 'EF', [
 ("A garage, five hundred and thirty eight dollars, and a deal with Disney.", 'house_fly', ['$538', 'GARAGE']),
 ("In 1939, Bill Hewlett and David Packard started a company in a garage in Palo Alto, California.", 'house_fly', ['1939', 'PALO ALTO']),
 ("They tossed a coin to decide whose name would go first. Hewlett won.", 'coin', ['COIN', '!TOSS']),
 ("Their first product was an audio oscillator, a machine for testing sound equipment.", 'soundwave', ['SOUND', 'TESTER']),
 ("One of their first big customers was Walt Disney's studio, which bought eight of them to work on the sound for Fantasia.", 'film_roll', ['DISNEY', 'BOUGHT 8']),
 ("Today that garage is a California historic landmark, often called the birthplace of Silicon Valley.", 'graph_up', ['SILICON', 'VALLEY']),
 ("It started in a garage. Follow for more empire files.", 'money', ['HP', 'BEGAN HERE'])])

S('s96-big-ben-bell', 'HU', [
 ("Big Ben isn't the name of the clock tower in London.", 'clock_820', ['BIG BEN', '!ISN\'T THE TOWER']),
 ("Big Ben is the name of the giant bell inside it.", 'soundwave', ['IT\'S THE', 'BELL']),
 ("The bell weighs nearly fourteen tonnes, and has rung out over London since 1859.", 'scales', ['13.7', 'TONNES']),
 ("It even has a crack. It cracked soon after it was installed, so it was turned, and given a lighter hammer.", 'ground_crack', ['IT\'S', 'CRACKED']),
 ("The tower used to be called the Clock Tower. In 2012, it was renamed the Elizabeth Tower.", 'crown', ['ELIZABETH', 'TOWER']),
 ("That cracked bell is why Big Ben's famous bong sounds the way it does.", 'soundwave', ['THE', '!BONG']),
 ("The bell, not the tower. Follow for more history, unboxed.", 'crown', ['HISTORY', 'UNBOXED'])])

S('s97-pharos-found', 'FS', [
 ("One of the Seven Wonders of the Ancient World vanished into the sea. Then divers found it.", 'lighthouse', ['A LOST', '!WONDER']),
 ("The Lighthouse of Alexandria, in Egypt, was built around 280 BC. It may have stood over a hundred metres tall.", 'lighthouse', ['~280 BC', '100 M+']),
 ("For centuries it guided ships into the harbour.", 'ship', ['GUIDING', 'SHIPS']),
 ("Then a series of earthquakes damaged it, and by the 1300s, it had fallen into ruin.", 'ground_crack', ['EARTH', 'QUAKES']),
 ("Where did it go? In 1994, French archaeologists diving in Alexandria's harbour found huge stone blocks and statues on the seabed.", 'magnifier', ['1994', 'DIVERS']),
 ("Many are thought to be pieces of the lighthouse, lying where they fell.", 'anchor', ['ON THE', '!SEABED']),
 ("A lost wonder, found under water. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s98-tut-tomb', 'FS', [
 ("By 1922, many experts believed every royal tomb in Egypt's Valley of the Kings had been found. One man disagreed.", 'desert', ['ONE MORE', '!TOMB?']),
 ("Howard Carter had spent years searching, paid for by the British aristocrat Lord Carnarvon.", 'magnifier', ['YEARS OF', 'SEARCHING']),
 ("Carnarvon was ready to stop. Carter persuaded him to fund one last season.", 'money', ['ONE LAST', 'SEASON']),
 ("On the fourth of November 1922, Carter's team uncovered a step cut into the rock.", 'skeleton_dig', ['4 NOV', '1922']),
 ("It led to the tomb of the boy king, Tutankhamun, almost untouched for over three thousand years.", 'crown', ['TUTANKH', '!AMUN']),
 ("Inside were more than five thousand objects, including his famous gold mask.", 'crown', ['5,000+', 'TREASURES']),
 ("The tomb nobody believed in. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s99-scifi-europa', 'SF', [
 ("In the year 2091, a robot drilled through the ice of Jupiter's moon Europa.", 'ice_panes', ['EUROPA', '2091']),
 ("Twenty kilometres down, it broke into a dark, hidden ocean.", 'moon_dark', ['A HIDDEN', '!OCEAN']),
 ("Its microphone picked up a sound. A slow, steady pulse.", 'soundwave', ['A', 'PULSE']),
 ("Back on Earth, the team leaned in. Was something alive down there?", 'question', ['ALIVE?']),
 ("The pulse got closer, and closer, until the camera finally lit it up.", 'magnifier', ['CLOSER']),
 ("It was another drill, with a flag nobody on Earth had ever seen.", 'question', ['ANOTHER', '!DRILL']),
 ("We weren't the first ones there. Follow for more sci-fi tales.", 'galaxy', ['NOT', 'ALONE'])])
