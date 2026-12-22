"""Shorts s122-s127 (written 19 Dec 2026), for Instagram 28-29 Dec. Viral formulas F1/F3 (real disaster or unexplained
event literally in second 1). Facts checked against sources listed in meta_w10.py. Hook on frame 0, 7 stations, no follow outro."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s122-lake-nyos', 'FS', [
 ("In 1986, a quiet lake in Cameroon killed about seventeen hundred people in one night.", 'fumes', ['1986', '!ONE NIGHT']),
 ("Lake Nyos sits in an old volcanic crater, with a huge amount of carbon dioxide dissolved deep in its water.", 'volcano', ['LAKE', 'NYOS']),
 ("On the twenty first of August, the lake suddenly released that gas in one giant burst.", 'explosion', ['21 AUG', '!BURST']),
 ("Carbon dioxide is heavier than air, so the cloud rolled down the valleys like water.", 'wind', ['HEAVIER', 'THAN AIR']),
 ("It travelled for kilometres, and people and animals in nearby villages simply stopped breathing.", 'tent', ['VILLAGES', '!SILENT']),
 ("Scientists later worked out the cause, and put pipes in the lake to let the gas out slowly.", 'pump', ['SLOW', 'RELEASE']),
 ("A calm lake, a hidden gas, and no warning at all.", 'question', ['NO', 'WARNING'])])

S('s123-krakatoa-sound', 'FS', [
 ("In 1883, a volcano made a sound that was heard almost five thousand kilometres away.", 'soundwave', ['HEARD', '!4,800 KM']),
 ("Krakatoa is a volcanic island in Indonesia. On the twenty seventh of August, it blew itself apart.", 'volcano', ['KRAKATOA', '!1883']),
 ("People on Rodrigues Island, near Mauritius, wrote that they heard it like distant gunfire.", 'cannon_ship', ['LIKE', 'GUNFIRE']),
 ("The blast sent a pressure wave around the whole planet, and instruments recorded it again and again.", 'earth', ['AROUND', 'THE WORLD']),
 ("The eruption also caused huge tsunamis that killed over thirty thousand people.", 'tsunami', ['30,000+', 'LOST']),
 ("It is often called the loudest sound in recorded history.", 'hydrophone', ['LOUDEST', 'EVER']),
 ("And a whole island vanished with it.", 'volcano', ['ISLAND', 'GONE'])])

S('s124-betelgeuse', 'WI', [
 ("What if the star Betelgeuse exploded tomorrow?", 'sun', ['BETEL-', '!GEUSE']),
 ("It's a red supergiant in Orion, hundreds of light years away, and it is dying.", 'galaxy', ['A DYING', 'STAR']),
 ("In 2019 it suddenly dimmed, and the whole world wondered if it was about to blow.", 'graph_down', ['2019', '!DIMMED']),
 ("Astronomers found the cause was a cloud of dust, thrown out by the star itself.", 'fumes', ['DUST', 'CLOUD']),
 ("But one day it will explode as a supernova. Experts say probably not for around a hundred thousand years.", 'stopwatch_plain', ['100,000', 'YEARS?']),
 ("When it does, it would shine in our sky, even in daytime, for months.", 'moon_dark', ['SHINING', 'BY DAY']),
 ("And it's far too distant to hurt us. Just one very bright goodbye.", 'earth', ['SAFE', 'FOR US'])])

S('s125-apophis', 'WI', [
 ("On the thirteenth of April 2029, a huge asteroid will fly closer than our satellites.", 'fireball', ['13 APRIL', '!2029']),
 ("It's called Apophis, and it's about three hundred and forty metres wide.", 'stone', ['APOPHIS', '340 M']),
 ("When it was found in 2004, early estimates said it might hit Earth.", 'question', ['WILL IT', 'HIT?']),
 ("Better measurements ruled out an impact in 2029, and NASA now says no risk for at least a hundred years.", 'check_stamp', ['NO', 'IMPACT']),
 ("It will pass about thirty two thousand kilometres from the surface, closer than the highest satellites.", 'orbit_line', ['32,000', 'KM']),
 ("You'll even be able to see it with your own eyes, in parts of the world.", 'magnifier', ['NAKED', 'EYE']),
 ("A giant rock, passing close enough to wave at.", 'earth', ['CLOSE', 'BUT SAFE'])])

S('s126-voyager-edge', 'FS', [
 ("A spacecraft from 1977 is still talking to us, from outside our solar system.", 'voyager', ['1977', '!STILL ON']),
 ("Voyager 1 launched in 1977 to visit Jupiter and Saturn, then kept going.", 'orbit_line', ['VOYAGER', '1']),
 ("In 2012 it crossed the edge of the Sun's bubble, and entered interstellar space.", 'sun', ['2012', '!THE EDGE']),
 ("Its instruments sensed the space around it change, with denser gas and different waves.", 'soundwave', ['SPACE', 'CHANGED']),
 ("It's now more than twenty four billion kilometres from Earth.", 'galaxy', ['24 BILLION', 'KM']),
 ("A message takes about a day to reach it, and about a day for the reply to return.", 'stopwatch_plain', ['1 DAY', 'ONE WAY']),
 ("And it carries a golden record, in case anyone ever finds it.", 'golden_record', ['GOLDEN', 'RECORD'])])

S('s127-52-hertz-whale', 'FS', [
 ("In 1989, the navy heard a whale singing at a note no other whale used.", 'hydrophone', ['1989', '!52 HERTZ']),
 ("Underwater microphones, built to track submarines, picked up a strange repeating call.", 'soundwave', ['STRANGE', 'CALL']),
 ("Most big whales call lower, somewhere between about ten and forty hertz.", 'graph_down', ['OTHERS', 'LOWER']),
 ("This one called at fifty two hertz, and scientists tracked it for years.", 'map_azores', ['TRACKED', 'FOR YEARS']),
 ("Because no other whale answered, the press called it the loneliest whale in the world.", 'ice_panes', ['LONELY?', '!WHALE']),
 ("Scientists still can't say for sure what kind of whale it is.", 'question', ['WHAT', 'KIND?']),
 ("Is it lonely, or just singing its own song?", 'hydrophone', ['LONELY', 'OR FREE?'])])
