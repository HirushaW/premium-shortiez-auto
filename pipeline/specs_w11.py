"""Shorts s128-s133 (written 20 Dec 2026), for Instagram 29-30 Dec. Formulas F2 (you in the brutal past), F3, F5, F7, F1.
Facts checked against sources in meta_w11.py. Hook on frame 0, 7 stations, no follow outro."""
import json
D = '/mnt/project-files/pipeline/specs'
def S(i, series, st, sheets=None):
    d = {"id": i, "series": series, "format": "9:16", "stations": [dict(say=a, pic=b, words=c) for a, b, c in st]}
    if sheets: d["look"] = {"sheets": sheets}
    json.dump(d, open(f'{D}/{i}.json', 'w'), indent=1)

S('s128-fermat-358', 'FS', [
 ("A maths problem sat unsolved for three hundred and fifty eight years.", 'cipher_grid', ['358', '!YEARS']),
 ("In 1637, Pierre de Fermat scribbled a note in the margin of a book.", 'book_doyle', ['FERMAT', '1637']),
 ("He said he had a wonderful proof, but the margin was too small to write it.", 'magnifier', ['TOO', 'SMALL']),
 ("He never wrote it down. And for centuries, the best mathematicians failed to find it.", 'question', ['NO ONE', 'COULD']),
 ("In 1994, Andrew Wiles finally proved it, after working in secret for about seven years.", 'check_stamp', ['WILES', '!1994']),
 ("His proof used mathematics that didn't exist in Fermat's time. So Fermat's own proof was probably wrong.", 'scales', ['NOT', 'FERMAT\'S']),
 ("A margin note, three and a half centuries, one answer.", 'stopwatch_plain', ['SOLVED', 'AT LAST'])])

S('s129-trial-by-ordeal', 'HU', [
 ("Why you wouldn't want to be accused of a crime in medieval Europe.", 'toga_figure', ['ACCUSED', '!1000 AD']),
 ("Without strong evidence, courts sometimes let God decide, with a test called an ordeal.", 'scales', ['TRIAL', 'BY ORDEAL']),
 ("In the ordeal by hot iron, you carried a red-hot bar a few steps.", 'fire', ['RED-HOT', 'IRON']),
 ("Your hand was bandaged, and after three days a priest checked the burn.", 'rope', ['3 DAYS', 'LATER']),
 ("If it was healing, you were innocent. If it was infected, you were guilty.", 'check_stamp', ['HEALING', '= FREE']),
 ("In the water ordeal, if you floated you were guilty. If you sank, you were innocent.", 'laundry_tub', ['FLOAT?', '!GUILTY']),
 ("The Church banned priests from joining these ordeals in 1215. Be glad you live now.", 'crown', ['BANNED', '!1215'])])

S('s130-mummy-70-days', 'HU', [
 ("If you were a mummy-maker in ancient Egypt, here's your job for the next seventy days.", 'pyramid', ['70', '!DAYS']),
 ("Embalmers made a mummy slowly, and the whole process took around seventy days.", 'stopwatch_plain', ['ABOUT', '70 DAYS']),
 ("They pulled the brain out through the nose, using a long hook.", 'magnifier', ['THROUGH', 'THE NOSE']),
 ("The liver, lungs, stomach and intestines were removed and stored in special jars.", 'amphora', ['ORGANS', 'IN JARS']),
 ("The heart was usually left inside, because Egyptians believed you'd need it in the afterlife.", 'boston_heart', ['KEEP', 'THE HEART']),
 ("The body was packed with natron salt to dry it, then wrapped in linen.", 'desert', ['NATRON', '!SALT']),
 ("Still want that job?", 'question', ['STILL', 'WANT IT?'])])

S('s131-yellowstone', 'WI', [
 ("What if the supervolcano under Yellowstone erupted?", 'volcano', ['YELLOW-', '!STONE']),
 ("Yellowstone sits on a giant pool of hot rock, deep under the park in Wyoming.", 'ground_crack', ['A HUGE', 'MAGMA POOL']),
 ("It has had three huge eruptions, the last one about six hundred and thirty thousand years ago.", 'stopwatch_plain', ['630,000', 'YEARS AGO']),
 ("A big eruption would bury nearby land in ash, and cool the planet for a while.", 'fumes', ['ASH', 'EVERYWHERE']),
 ("But scientists say there's no sign it's about to happen.", 'check_stamp', ['NO SIGN', 'OF IT']),
 ("The odds of a huge eruption in any one year are about one in seven hundred thousand.", 'scales', ['1 IN', '730,000']),
 ("A sleeping giant, watched every day.", 'volcano', ['WATCHED', 'DAILY'])])

S('s132-violet-jessop', 'HU', [
 ("She survived the Titanic. And she survived two more ships that were also sinking.", 'ship', ['3 SHIPS', '!SURVIVED']),
 ("Violet Jessop was a stewardess on the giant ocean liner Olympic, in 1911.", 'compass', ['VIOLET', 'JESSOP']),
 ("The Olympic collided with a warship, but stayed afloat, and she was fine.", 'cannon_ship', ['1911', 'COLLISION']),
 ("In 1912 she was on the Titanic. She got into a lifeboat as it sank.", 'lifeboat', ['TITANIC', '!1912']),
 ("In 1916 she was a nurse on the Britannic, a hospital ship that struck a mine.", 'munitions_ship', ['BRITANNIC', '1916']),
 ("The Britannic sank in under an hour, and she survived that one too.", 'anchor', ['SURVIVED', 'AGAIN']),
 ("Three ships, three disasters, and she lived. Would you have stepped onto another ship?", 'question', ['WOULD YOU', 'SAIL?'])])

S('s133-fast-radio-burst', 'FS', [
 ("In 2007, astronomers found a flash of radio waves that lasted just a few thousandths of a second.", 'soundwave', ['A FLASH', '!2007']),
 ("It came from billions of light years away, and nobody knew what made it.", 'galaxy', ['BILLIONS', 'OF LY']),
 ("They called it a fast radio burst, and soon found many more.", 'dish', ['FAST', 'RADIO BURST']),
 ("Some of them even repeat, again and again, from the same place in the sky.", 'orbit_line', ['IT', 'REPEATS']),
 ("In 2020, one burst was traced to a magnetar, a dead star with a super strong magnetic field, in our own galaxy.", 'sun', ['A DEAD', 'STAR']),
 ("But scientists still can't explain every burst, and some come from much farther away.", 'question', ['NOT ALL', 'SOLVED']),
 ("A flash across the universe, and we still don't fully know why.", 'galaxy', ['WHY?'])])
