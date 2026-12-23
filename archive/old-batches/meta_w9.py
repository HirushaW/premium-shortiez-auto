"""Metadata + Instagram plan for Shorts s110-s121 (written 12 Dec 2026). Times are Sri Lanka (+05:30).
Instagram: 24 Dec 05:30 (gap), 25 Dec 21:30, then 5 a day (05:30, 09:30, 13:30, 17:30, 21:30) 26-27 Dec, 28 Dec 05:30."""
import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
M = {
 's110-lake-peigneur': ("The Lake That Drained Down a Hole in Hours #shorts", "A Louisiana lake vanished into a salt mine in 1980.\nWould you believe it? #lakepeigneur #disaster #mystery #history", "Sources: Encyclopaedia Britannica and contemporary news reports (New York Times, Nov 1980) on the Lake Peigneur disaster (20 Nov 1980).", ['lake peigneur', 'disaster', 'whirlpool', 'finally solved']),
 's111-magellan-crew': ("Be Glad You Weren't on Magellan's Voyage #shorts", "Magellan's crew ate leather and rats to survive.\nCould you? #magellan #history #explorers #survival", "Sources: Antonio Pigafetta's journal of the voyage; Encyclopaedia Britannica, 'Ferdinand Magellan'.", ['magellan', 'history', 'you in history', 'survival']),
 's112-fall-into-jupiter': ("What If You Jumped Into Jupiter? #shorts", "What happens if you fall into Jupiter, the planet with no ground?\nBrave enough? #whatif #jupiter #space #science", "Sources: NASA, Jupiter facts (science.nasa.gov); NASA Juno mission.", ['what if', 'jupiter', 'space', 'planets']),
 's113-carrington-event': ("The Day the Sun Set Telegraphs on Fire #shorts", "The 1859 Carrington Event: the biggest solar storm on record.\nReady for the next? #carringtonevent #solarstorm #space #sun", "Sources: NASA, 'A Super Solar Flare' (science.nasa.gov); NOAA Space Weather Prediction Center.", ['carrington event', 'solar storm', 'space weather', 'finally solved']),
 's114-victorian-london': ("Why You Wouldn't Survive Victorian London #shorts", "Victorian London: cholera, sewage and the Great Stink.\nSurvive a week? #victorian #london #history #historyfacts", "Sources: UK Science Museum, John Snow and the Broad Street pump; Encyclopaedia Britannica, 'Great Stink' and Joseph Bazalgette.", ['victorian london', 'history', 'you in history', 'great stink']),
 's115-fall-into-black-hole': ("What If You Fell Into a Black Hole? #shorts", "What really happens if you fall into a black hole.\nWould you look? #whatif #blackhole #space #science", "Sources: NASA, Black holes (science.nasa.gov); NASA Goddard, 'Black hole plunge' visualisation (2024).", ['what if', 'black hole', 'space', 'spaghettification']),
 's116-oumuamua': ("The Visitor From Another Star #shorts", "Oumuamua: the first object from another star seen in our solar system.\nAlien or ice? #oumuamua #space #mystery #astronomy", "Sources: NASA, 'Oumuamua' (science.nasa.gov); Bergner & Seligman, Nature (2023).", ['oumuamua', 'interstellar object', 'space mystery', 'finally solved']),
 's117-darwin-beagle': ("27 December 1831: Darwin Set Sail #shorts", "On this day in 1831, Charles Darwin left on HMS Beagle.\nHeard this? #darwin #onthisday #history #science", "Sources: Natural History Museum (London), Darwin and the Beagle; Darwin Correspondence Project, Cambridge.", ['charles darwin', 'hms beagle', 'on this day', 'history']),
 's118-awake-11-days': ("What If You Stayed Awake for 11 Days? #shorts", "One student stayed awake 264 hours in 1963-64.\nCould you? #whatif #sleep #science #record", "Sources: Stanford sleep research (William Dement) accounts of Randy Gardner; Guinness World Records on sleep-deprivation records.", ['what if', 'no sleep', 'randy gardner', 'science']),
 's119-gladiator-life': ("Why You Wouldn't Last as a Roman Gladiator #shorts", "Roman gladiators lived on barley, beans and ash drinks.\nWould you fight? #gladiator #ancientrome #history #rome", "Sources: Lösch et al., PLOS ONE (2014), Ephesus gladiator diet; Encyclopaedia Britannica, 'Gladiator'.", ['roman gladiator', 'ancient rome', 'you in history', 'history']),
 's120-point-nemo': ("The Loneliest Place in the Ocean #shorts", "Point Nemo: the closest people are astronauts.\nScary or cool? #pointnemo #ocean #space #mystery", "Sources: NOAA Ocean Service, 'Point Nemo'; NASA/ESA, spacecraft re-entry in the South Pacific Ocean Uninhabited Area.", ['point nemo', 'ocean', 'spacecraft cemetery', 'finally solved']),
 's121-first-cinema': ("28 December 1895: The First Movie Night #shorts", "On this day in 1895, the first paying audience watched a film.\nGuess where? #onthisday #cinema #history #film", "Sources: Institut Lumière, Lyon; Encyclopaedia Britannica, 'Lumière brothers'.", ['lumiere brothers', 'first film', 'on this day', 'cinema history']),
}
ORDER = ['s110-lake-peigneur', 's111-magellan-crew', 's112-fall-into-jupiter', 's113-carrington-event', 's114-victorian-london',
         's115-fall-into-black-hole', 's116-oumuamua', 's117-darwin-beagle', 's118-awake-11-days', 's119-gladiator-life',
         's120-point-nemo', 's121-first-cinema']
SLOTS = [('24', '05:30'), ('25', '21:30')] + [('26', t) for t in ('05:30', '09:30', '13:30', '17:30', '21:30')] \
      + [('27', t) for t in ('05:30', '09:30', '13:30', '17:30')] + [('28', '05:30')]
assert sorted(ORDER) == sorted(M) and len(SLOTS) == len(ORDER)
for vid, (day, t) in zip(ORDER, SLOTS):
    ti, cap, src, tags = M[vid]
    m = dict(type='short', title=ti, cap=cap, src=src, tags=tags, when=f'2026-12-{day}T{t}:00+05:30')
    m['description'] = f"{cap}\n\n{src}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(f"# {ti}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(tags)}\n\n## Description\n\n{m['description']}\n")
    print(m['when'], vid)
