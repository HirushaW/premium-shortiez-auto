"""Shorts s64-s81 (written 4 Dec 2026). Facts checked against the sources listed in meta_w6.py."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s64-light-speed', 'WI', [
 ("What if you could travel at the speed of light?", 'sun', ['LIGHT', '!SPEED']),
 ("Light moves at about three hundred thousand kilometres every second.", 'speed_dial', ['300,000', 'KM/S']),
 ("At that speed, you'd circle the Earth about seven and a half times in one second.", 'earth', ['7.5 LAPS', '1 SECOND']),
 ("The Moon would be just over one second away. The Sun, about eight minutes and twenty seconds.", 'clock_820', ['SUN:', '!8 MIN 20']),
 ("But the nearest star after the Sun, Proxima Centauri, would still take over four years.", 'galaxy', ['4.2', 'YEARS']),
 ("And crossing our galaxy, the Milky Way, would take about a hundred thousand years.", 'galaxy', ['100,000', 'YEARS']),
 ("Even at light speed, space is huge. Follow for more what ifs.", 'orbit_line', ['WHAT', '!IF?'])])

S('s65-amazon-cadabra', 'EF', [
 ("Amazon almost had a very different name: Cadabra.", 'question', ['CADABRA', '!.COM?']),
 ("Jeff Bezos started the company in 1994, working out of a garage near Seattle.", 'money', ['1994', 'A GARAGE']),
 ("He picked Cadabra, as in abracadabra. But his lawyer misheard it on the phone as cadaver.", 'smartphone', ['CADAVER?']),
 ("So he looked for a new name, and chose the Amazon, the biggest river on Earth.", 'compass', ['THE', '!AMAZON']),
 ("The site went live in July 1995, selling only one thing: books.", 'newspaper', ['ONLY', 'BOOKS']),
 ("Within a month, it had shipped orders to all fifty US states and dozens of other countries.", 'ship', ['50 STATES', '1 MONTH']),
 ("A garage bookshop became an online giant. Follow for more empire files.", 'graph_up', ['FROM BOOKS', 'TO EVERYTHING'])])

S('s66-viking-horns', 'HU', [
 ("Vikings never wore horned helmets.", 'question', ['NO', '!HORNS']),
 ("Only one fairly complete Viking age helmet has ever been found. It was dug up in Norway in 1943.", 'skeleton_dig', ['NORWAY', '1943']),
 ("It's a simple, rounded iron cap with a guard around the eyes. No horns at all.", 'magnifier', ['IRON', 'CAP']),
 ("Horns would be useless in a fight. They're just something for an enemy's axe to catch.", 'question', ['USELESS', 'IN BATTLE']),
 ("The horned look really took off in 1876, when costume designer Carl Emil Doepler put horns on the singers in Wagner's opera, The Ring.", 'soundwave', ['1876', 'OPERA']),
 ("Painters, films and cartoons copied it, and the image stuck.", 'film_roll', ['COPIED', 'EVERYWHERE']),
 ("A costume from an opera rewrote a whole people. Follow for more history, unboxed.", 'crown', ['MYTH', 'UNBOXED'])])

S('s67-piltdown-man', 'FS', [
 ("For forty years, scientists believed in a missing link that never existed.", 'skeleton_dig', ['THE MISSING', '!LINK']),
 ("In 1912, Charles Dawson announced skull pieces and a jaw from a gravel pit at Piltdown, in England.", 'stone', ['PILTDOWN', '1912']),
 ("It looked like a human brain case with an ape-like jaw. Many experts called it an early human.", 'question', ['HUMAN', 'OR APE?']),
 ("But as more real fossils turned up around the world, Piltdown fitted with none of them.", 'magnifier', ['IT DIDN\'T', 'FIT']),
 ("In 1953, scientists tested it properly. The skull was human, the jaw came from an orangutan, and the teeth had been filed down and stained to look old.", 'magnifier', ['A', '!FAKE']),
 ("A 2016 study found the pieces were most likely faked by one person, Dawson himself.", 'scales', ['DAWSON', 'DID IT']),
 ("One of science's biggest hoaxes. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s68-scifi-last-library', 'SF', [
 ("In the year 2400, the last paper library on Earth had one worker: a robot called Page.", 'question', ['THE LAST', '!LIBRARY']),
 ("Every morning, Page dusted two million books that nobody came to read.", 'newspaper', ['2,000,000', 'BOOKS']),
 ("For eighty years, the door never opened. Page kept dusting anyway.", 'clock_820', ['80 YEARS', 'NO ONE']),
 ("Then one rainy night, the door creaked. A traveller stood there, soaked, holding a dead tablet.", 'smartphone', ['A', '!VISITOR']),
 ("The world's networks had crashed. Every digital file was gone.", 'graph_down', ['ALL DATA', 'GONE']),
 ("The traveller asked, quietly, do you have anything on how to grow food?", 'question', ['HOW TO', 'GROW FOOD?']),
 ("Page smiled, for the first time in eighty years. Aisle seven. Follow for more sci-fi tales.", 'newspaper', ['AISLE', '!7'])])

S('s69-nike-blue-ribbon', 'EF', [
 ("Nike didn't start as Nike. It started by selling someone else's shoes.", 'question', ['BEFORE', '!NIKE']),
 ("In 1964, runner Phil Knight and his old coach Bill Bowerman started Blue Ribbon Sports.", 'family', ['BLUE RIBBON', 'SPORTS']),
 ("They imported running shoes from the Japanese company Onitsuka Tiger, and Knight sold them out of his car.", 'ship', ['IMPORTED', 'SHOES']),
 ("In 1971, they launched their own brand, named after Nike, the Greek goddess of victory.", 'crown', ['GODDESS', 'OF VICTORY']),
 ("The swoosh logo was drawn by a design student, Carolyn Davidson. She was paid thirty five dollars.", 'money', ['!$35', 'LOGO']),
 ("Years later, the company also gave her shares, as a thank you.", 'boston_heart', ['A LATE', 'THANK YOU']),
 ("From car-boot sales to a global giant. Follow for more empire files.", 'graph_up', ['JUST', 'DID IT'])])

S('s70-pyramid-workers', 'HU', [
 ("The pyramids were not built by slaves.", 'pyramid', ['NOT', '!SLAVES']),
 ("In 1990, archaeologists found a cemetery of pyramid workers right next to the Giza pyramids.", 'skeleton_dig', ['GIZA', '1990']),
 ("They were buried with honour, in their own tombs, close to the king's pyramid. Slaves would never get that.", 'pyramid', ['BURIED', 'WITH HONOUR']),
 ("Nearby, a whole workers' town turned up, with bakeries and the bones of cattle, sheep and goats.", 'city_ruin', ['BREAD', 'AND MEAT']),
 ("Work gangs even left graffiti with team names, like Friends of Khufu.", 'stone', ['FRIENDS', 'OF KHUFU']),
 ("Many were paid farmers and skilled builders, working in rotating crews.", 'family', ['PAID', 'CREWS']),
 ("Builders, not slaves. Follow for more history, unboxed.", 'crown', ['MYTH', 'UNBOXED'])])

S('s71-sun-basketball', 'WI', [
 ("What if the Sun was shrunk down to the size of a basketball?", 'sun', ['SUN =', '!BASKETBALL']),
 ("The Sun is about a hundred and nine times wider than Earth.", 'earth', ['109x', 'WIDER']),
 ("So next to a basketball Sun, Earth would be a tiny dot, about two millimetres across.", 'earth', ['EARTH:', '~2 MM']),
 ("And you'd have to put that dot about twenty six metres away.", 'orbit_line', ['26', 'METRES']),
 ("Jupiter would be the size of a big marble, more than a hundred and thirty metres away.", 'orbit_line', ['JUPITER:', '130 M+']),
 ("The nearest star? Another basketball about seven thousand kilometres away.", 'galaxy', ['NEXT STAR:', '!7,000 KM']),
 ("Space is mostly empty space. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s72-franklin-ships', 'FS', [
 ("In 1845, two British ships sailed into the Arctic and vanished.", 'ship_ice', ['1845', 'VANISHED']),
 ("Sir John Franklin led a hundred and twenty nine men on HMS Erebus and HMS Terror, hunting for the Northwest Passage.", 'ship', ['129', 'MEN']),
 ("The ships got trapped in sea ice. Not one man came home.", 'iceberg', ['TRAPPED', 'IN ICE']),
 ("For more than a hundred and sixty years, searchers couldn't find the ships.", 'magnifier', ['160+', 'YEARS']),
 ("Inuit stories had described the ships for generations. Searchers finally used them as a guide.", 'compass', ['INUIT', 'KNEW']),
 ("Erebus was found on the seabed in 2014. Terror turned up in 2016, after an Inuit hunter pointed the way.", 'anchor', ['!FOUND', '2014 + 2016']),
 ("The answer was in the local stories all along. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s73-toyota-looms', 'EF', [
 ("Before Toyota made cars, it made weaving looms.", 'question', ['TOYOTA', '!LOOMS']),
 ("Inventor Sakichi Toyoda built a loom that stopped itself the moment a thread broke.", 'magnifier', ['SELF', 'STOPPING']),
 ("His company, Toyoda Automatic Loom Works, opened in 1926.", 'graph_up', ['1926']),
 ("In 1929, the rights to his loom were sold to a British firm. That money helped start a car project.", 'money', ['LOOM MONEY', 'CAR DREAM']),
 ("His son, Kiichiro, set up a car division, and Toyota Motor Company followed in 1937.", 'speed_dial', ['CARS', '1937']),
 ("The name changed from Toyoda to Toyota partly because it sounded clearer, and was written with a lucky eight strokes.", 'question', ['TOYODA', '!TOYOTA']),
 ("From threads to the road. Follow for more empire files.", 'graph_up', ['LOOMS', 'TO CARS'])])

S('s74-flat-earth-myth', 'HU', [
 ("People in the Middle Ages did not think the Earth was flat.", 'earth', ['NOT', '!FLAT']),
 ("Over two thousand years ago, around 240 BC, the Greek scholar Eratosthenes measured the size of the round Earth, using shadows.", 'sun', ['240 BC', 'SHADOWS']),
 ("His answer came remarkably close to the real distance around the Earth.", 'scales', ['REMARKABLY', 'CLOSE']),
 ("Medieval scholars, like the English monk Bede, wrote about a round Earth in their books.", 'newspaper', ['MEDIEVAL', 'BOOKS']),
 ("And the idea that Columbus had to prove the Earth was round? A story, popularised in 1828 by the writer Washington Irving.", 'ship', ['1828', 'A STORY']),
 ("Columbus's real argument was about how big the Earth was. And he got that wrong.", 'question', ['HE WAS', 'WRONG']),
 ("They knew it was round. Follow for more history, unboxed.", 'crown', ['MYTH', 'UNBOXED'])])

S('s75-life-on-mars', 'WI', [
 ("What if you woke up tomorrow on Mars?", 'desert', ['LIFE ON', '!MARS']),
 ("First, you'd feel light. Mars gravity is only about thirty eight percent of Earth's.", 'scales', ['38%', 'GRAVITY']),
 ("A day there is about twenty four hours and forty minutes. Almost normal.", 'clock_820', ['24H', '40M']),
 ("But a year lasts six hundred and eighty seven Earth days. Your birthday would come less often.", 'orbit_line', ['687', 'DAYS']),
 ("It's freezing. The average temperature is about minus sixty degrees Celsius.", 'earth_frozen', ['!-60°C']),
 ("And at sunset, the sky near the Sun turns blue, the opposite of Earth.", 'sun', ['BLUE', 'SUNSETS']),
 ("Light, cold and very far from home. Follow for more what ifs.", 'orbit_line', ['WHAT', '!IF?'])])

S('s76-nessie-photo', 'FS', [
 ("The most famous photo of the Loch Ness Monster was a fake.", 'question', ['NESSIE', '!PHOTO']),
 ("In April 1934, a London newspaper printed a picture of a long neck rising out of the loch.", 'newspaper', ['1934', 'FRONT PAGE']),
 ("It was credited to a respected doctor, so it became known as the surgeon's photograph.", 'photo_app', ['THE SURGEON\'S', 'PHOTO']),
 ("For sixty years, it was the best evidence that Nessie was real.", 'magnifier', ['60 YEARS', 'OF PROOF']),
 ("Then in 1994, a man named Christian Spurling admitted he'd helped make it.", 'scales', ['1994', 'CONFESSION']),
 ("The monster was a toy submarine, with a sculpted head and neck stuck on top.", 'ship', ['A TOY', '!SUBMARINE']),
 ("The world's most famous monster photo, solved. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])

S('s77-lamborghini-tractors', 'EF', [
 ("Lamborghini started by making tractors.", 'question', ['LAMBORGHINI', '!TRACTORS']),
 ("After the Second World War, Ferruccio Lamborghini built tractors from leftover military parts in Italy.", 'speed_dial', ['TRACTORS', 'ITALY']),
 ("They sold well, and he became rich enough to buy sports cars, including Ferraris.", 'money', ['RICH']),
 ("The story goes, he complained to Enzo Ferrari about a faulty clutch, and Ferrari brushed him off.", 'handshake_no', ['BRUSHED', 'OFF']),
 ("So in 1963, Lamborghini started his own car company, to build a better grand tourer.", 'graph_up', ['1963', 'NEW RIVAL']),
 ("He was born under the sign of Taurus, which is why the badge shows a charging bull.", 'crown', ['THE', '!BULL']),
 ("A tractor maker built a supercar legend. Follow for more empire files.", 'graph_up', ['TRACTOR', 'TO SUPERCAR'])])

S('s78-olympic-tug-of-war', 'HU', [
 ("Tug of war used to be an Olympic sport.", 'rope', ['OLYMPIC', '!TUG OF WAR']),
 ("It was part of the Summer Olympics from 1900 to 1920.", 'rope', ['1900', 'TO 1920']),
 ("Two teams pulled on a rope, each trying to drag the other side six feet.", 'rope', ['6 FEET', 'TO WIN']),
 ("Britain won five medals, and police teams were the ones to beat.", 'family', ['POLICE', 'TEAMS']),
 ("The City of London Police team won gold in 1908 and again in 1920.", 'crown', ['!GOLD', '1908 + 1920']),
 ("After 1920 it was dropped, along with several other sports, to slim down the Games.", 'graph_down', ['DROPPED']),
 ("A playground game with Olympic gold. Follow for more history, unboxed.", 'crown', ['HISTORY', 'UNBOXED'])])

S('s79-count-billion', 'WI', [
 ("What if you tried to count to one billion, out loud?", 'question', ['COUNT TO', '!1 BILLION']),
 ("Say one number every second, with no breaks for food or sleep.", 'clock_820', ['1 NUMBER', 'PER SECOND']),
 ("Counting to a million would take about eleven and a half days.", 'graph_up', ['MILLION:', '11.5 DAYS']),
 ("But one billion is a thousand millions. That's about thirty two years, nonstop.", 'orbit_line', ['BILLION:', '!32 YEARS']),
 ("And a trillion? Around thirty two thousand years. Longer than all of written history.", 'pyramid', ['TRILLION:', '32,000 YEARS']),
 ("So the gap between a million and a billion is a lot bigger than it sounds.", 'scales', ['MILLION', '≠ BILLION']),
 ("Big numbers are bigger than they sound. Follow for more what ifs.", 'earth', ['WHAT', '!IF?'])])

S('s80-starbucks-beans', 'EF', [
 ("The first Starbucks didn't sell coffee drinks at all.", 'question', ['NO', '!LATTES']),
 ("It opened in Seattle in 1971, selling coffee beans and coffee equipment.", 'money', ['SEATTLE', '1971']),
 ("Its name comes from Starbuck, a sailor in the novel Moby-Dick.", 'ship', ['MOBY', 'DICK']),
 ("In 1983, a manager called Howard Schultz visited Milan, and fell in love with Italian espresso bars.", 'compass', ['MILAN', '1983']),
 ("The owners didn't want to sell drinks. So he left, and opened his own coffee bars.", 'handshake_no', ['HE', 'LEFT']),
 ("In 1987, he bought Starbucks and turned it into a coffee house chain.", 'graph_up', ['1987', 'HE BOUGHT IT']),
 ("A bean shop became a global habit. Follow for more empire files.", 'money', ['BEANS', 'TO BILLIONS'])])

S('s81-antikythera', 'FS', [
 ("Divers found a lump of corroded bronze in an ancient shipwreck. It turned out to be a computer.", 'amphora', ['ANCIENT', '!COMPUTER']),
 ("Sponge divers found the wreck in 1900, off the Greek island of Antikythera.", 'anchor', ['1900', 'GREECE']),
 ("Among the statues and pots were broken pieces of a box with tiny bronze gear wheels.", 'magnifier', ['TINY', 'GEARS']),
 ("For decades, nobody could explain it. The gears were hidden inside the crusted metal.", 'question', ['WHAT', 'IS IT?']),
 ("In 2005, scientists used X-ray scans to see inside. They found writing and around thirty gears.", 'xray', ['X-RAY', '~30 GEARS']),
 ("It tracked the Sun and Moon, the phases of the Moon, and predicted eclipses. And it's over two thousand years old.", 'moon_dark', ['ECLIPSE', '!PREDICTOR']),
 ("The world's oldest known computer. Follow for more mysteries, finally solved.", 'check_stamp', ['SOLVED'])])
