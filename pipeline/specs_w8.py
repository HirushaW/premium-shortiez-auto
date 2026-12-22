"""Shorts s100-s109 (written 11 Dec 2026), for Instagram 23-25 Dec. Growth rules: hook on frame 1 (build hook_mode),
6 stations, ~25-40 s, no follow outro, last line loops back to the opening. Facts checked against meta_w8.py sources."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s100-apollo8-earthrise', 'FS', [
 ("On Christmas Eve 1968, three people saw the Earth rise over the Moon.", 'earth', ['EARTH', '!RISE']),
 ("Apollo 8 carried Frank Borman, Jim Lovell and Bill Anders. The first humans ever to orbit the Moon.", 'moon_landing', ['APOLLO 8', 'DEC 1968']),
 ("On the fourth orbit, Earth came up over the grey lunar horizon.", 'moon_dark', ['4TH', 'ORBIT']),
 ("Anders grabbed a camera loaded with colour film and took the shot.", 'earth_half', ['ONE', '!PHOTO']),
 ("That picture, Earthrise, became one of the most famous photos ever taken.", 'newspaper', ['EARTH', 'RISE']),
 ("They circled the Moon ten times before heading home.", 'moon_dark', ['10', 'ORBITS']),
 ("All because of what they saw on Christmas Eve 1968.", 'earth', ['24 DEC', '1968'])])

S('s101-webb-launch', 'FS', [
 ("On Christmas Day 2021, a giant gold telescope left Earth.", 'galaxy', ['25 DEC', '!2021']),
 ("The James Webb Space Telescope launched on an Ariane 5 rocket from French Guiana.", 'fireball', ['JAMES', '!WEBB']),
 ("Its main mirror is six and a half metres wide, made of eighteen gold coated pieces.", 'sun', ['18', 'MIRRORS']),
 ("It had to unfold in space, behind a sunshield about the size of a tennis court.", 'orbit_line', ['TENNIS', 'COURT']),
 ("Then it flew about one and a half million kilometres from Earth to its spot in space.", 'earth', ['1.5 MILLION', 'KM']),
 ("It reached that spot about a month after launch.", 'orbit_line', ['1 MONTH', 'LATER']),
 ("Now it sees the oldest galaxies ever found. All from that Christmas Day launch.", 'galaxy', ['25 DEC', '2021'])])

S('s102-christmas-truce', 'HU', [
 ("On Christmas 1914, soldiers stopped fighting and met in the middle.", 'xmas_tree', ['CHRISTMAS', '!1914']),
 ("It was the first winter of World War One, on the Western Front.", 'map_britain', ['WESTERN', 'FRONT']),
 ("On Christmas Eve, some soldiers lit candles on small trees and sang carols across the lines.", 'xmas_tree', ['CAROLS', 'AT NIGHT']),
 ("On Christmas Day, men climbed out and swapped food, buttons and cigarettes.", 'family', ['SWAPPED', '!GIFTS']),
 ("In some places, they even kicked a football around.", 'question', ['A GAME?']),
 ("In a few places, the quiet lasted for days.", 'family', ['DAYS', 'OF QUIET']),
 ("Commanders made sure it never happened again. Not after Christmas 1914.", 'newspaper', ['NEVER', 'AGAIN'])])

S('s103-mars-no-suit', 'WI', [
 ("What if you stepped onto Mars without a spacesuit?", 'question', ['NO', '!SPACESUIT']),
 ("The air is so thin, it's less than one percent of the pressure on Earth.", 'scales', ['<1%', 'PRESSURE']),
 ("At that pressure, the water on your tongue would start to boil, even in freezing cold.", 'fire', ['BOILING', 'TONGUE']),
 ("And the average temperature is about minus sixty degrees Celsius.", 'earth_frozen', ['-60°C']),
 ("With almost no oxygen, you'd pass out in about fifteen seconds.", 'float_person', ['~15', '!SECONDS']),
 ("Your blood wouldn't boil, though. Your body keeps it under pressure.", 'xray', ['BLOOD', 'OK']),
 ("So, still want to step onto Mars without a spacesuit?", 'question', ['STILL', 'WANT TO?'])])

S('s104-light-speed', 'WI', [
 ("What if you could travel at the speed of light?", 'speed_dial', ['LIGHT', '!SPEED']),
 ("That's about three hundred thousand kilometres every second.", 'speed_dial', ['300,000', 'KM/S']),
 ("You could circle the Earth about seven and a half times in one second.", 'earth', ['7.5 LAPS', 'PER SECOND']),
 ("The Moon would take just over one second. The Sun, about eight minutes.", 'sun', ['SUN', '8 MIN']),
 ("But the nearest star after the Sun is still over four years away.", 'galaxy', ['4.2', '!YEARS']),
 ("And crossing our galaxy would take about one hundred thousand years.", 'galaxy', ['100,000', 'YEARS']),
 ("Space is that big, even at the speed of light.", 'galaxy', ['THAT', 'BIG'])])

S('s105-everest-trench', 'WI', [
 ("What if you dropped Mount Everest into the deepest part of the ocean?", 'mountains', ['EVEREST', '!IN THE SEA']),
 ("Everest stands about eight thousand eight hundred and fifty metres tall.", 'mountains', ['8,849', 'METRES']),
 ("The Challenger Deep, in the Mariana Trench, goes down nearly eleven thousand metres.", 'ship', ['~10,900', 'METRES']),
 ("So the whole mountain would sink out of sight.", 'scales', ['GONE']),
 ("Its peak would still be about two kilometres under the waves.", 'rogue_wave', ['2 KM', '!UNDER']),
 ("Only a handful of submarines have ever reached the bottom.", 'ship', ['A FEW', 'DIVES']),
 ("That's how deep the ocean gets. Deeper than Everest is tall.", 'mountains', ['DEEPER', 'THAN EVEREST'])])

S('s106-pisa-lean', 'HU', [
 ("The Leaning Tower of Pisa started leaning before it was even finished.", 'city_ruin', ['PISA', '!LEANS']),
 ("Work began in 1173. By the third floor, the soft ground under one side was sinking.", 'ground_crack', ['SOFT', 'GROUND']),
 ("Wars stopped the building for almost a hundred years, which let the soil settle.", 'ground_crack', ['~100 YEAR', 'PAUSE']),
 ("It was finished in 1372, still leaning, and it kept tilting for centuries.", 'scales', ['1372']),
 ("By 1990 it leaned about five and a half degrees.", 'scales', ['5.5°']),
 ("In 1990 it closed. Engineers removed soil from under the high side and pulled it back about forty five centimetres.", 'magnifier', ['-45 CM']),
 ("So it still leans. It just won't fall, not for a long time.", 'city_ruin', ['STILL', 'LEANING'])])

S('s107-lego-near-bankrupt', 'EF', [
 ("In 2003, LEGO was losing so much money it nearly went bankrupt.", 'graph_down', ['LEGO', '!IN TROUBLE']),
 ("The company started in 1932, when a Danish carpenter made wooden toys in Billund.", 'house_fly', ['1932', 'BILLUND']),
 ("The name comes from leg godt. Danish for play well.", 'family', ['LEG', 'GODT']),
 ("In 1949 it started making plastic bricks.", 'family', ['1949', 'BRICKS']),
 ("But by the early 2000s, it had too many products and theme parks, and the losses piled up.", 'money', ['HUGE', 'LOSSES']),
 ("A new boss cut back and went back to the bricks.", 'check_stamp', ['BACK TO', '!BRICKS']),
 ("About ten years later, it was the biggest toy company in the world. After nearly going bankrupt.", 'graph_up', ['#1', 'TOY MAKER'])])

S('s108-pantheon-dome', 'HU', [
 ("A Roman dome built almost nineteen hundred years ago is still the biggest of its kind.", 'city_ruin', ['STILL', '!STANDING']),
 ("The Pantheon in Rome was finished around 125 AD, under the emperor Hadrian.", 'toga_figure', ['~125 AD', 'HADRIAN']),
 ("Its dome is about forty three metres wide, made of concrete with no steel inside.", 'scales', ['43 M', 'NO STEEL']),
 ("The height to the top is the same as the width, so a giant ball would fit inside.", 'earth', ['A PERFECT', 'SPHERE']),
 ("At the top is an open hole, about eight metres wide, letting in sunlight and rain.", 'sun', ['OPEN', '!SKY']),
 ("Its walls at the base are about six metres thick.", 'stone', ['6 M', 'WALLS']),
 ("It's still the world's largest unreinforced concrete dome, after almost nineteen hundred years.", 'crown', ['~1,900', 'YEARS'])])

S('s109-drive-to-sun', 'WI', [
 ("What if you could drive to the Sun?", 'sun', ['DRIVE', '!TO THE SUN']),
 ("The Sun is about one hundred and fifty million kilometres away.", 'orbit_line', ['150 MILLION', 'KM']),
 ("Driving at a hundred kilometres an hour, with no stops, takes about one hundred and seventy years.", 'speed_dial', ['~170', '!YEARS']),
 ("Even a jet at a thousand kilometres an hour would need about seventeen years.", 'speed_dial', ['JET:', '~17 YEARS']),
 ("Sunlight makes the same trip in about eight minutes and twenty seconds.", 'clock_820', ['8 MIN', '20 S']),
 ("Walking, at five kilometres an hour, would take over three thousand years.", 'rubber_boot', ['WALK:', '~3,400 YEARS']),
 ("So pack snacks. A lot of snacks, if you drive to the Sun.", 'sun', ['PACK', 'SNACKS'])])
