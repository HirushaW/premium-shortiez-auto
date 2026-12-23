import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
SUB = 'Subscribe for new true mysteries, what-ifs and history every week.'
M = {
 'l01-7-mysteries-solved': dict(type='long', when='2026-12-01T00:30:00+05:30',
  title='7 Mysteries That Were Finally Solved',
  desc="""For decades these mysteries had no answer. Rocks that crawl across a desert. A deep-sea sound louder than any animal. A waterfall of blood in Antarctica. Then someone finally solved them.

In this video:
{chapters}
Sources and further reading:
- Norris et al., "Sliding Rocks on Racetrack Playa", PLOS ONE (2014)
- NOAA Pacific Marine Environmental Laboratory, Acoustics Program: the "Bloop" (icequake)
- Badgeley et al., Journal of Glaciology (2017); Livi et al., Frontiers in Astronomy and Space Sciences (2023): Blood Falls
- Haver, "A possible freak wave event measured at the Draupner Jacket" (2004)
- University of Leicester, Richard III discovery and DNA results (2012-2013)
- South Tyrol Museum of Archaeology: Otzi the Iceman
- Falklands Maritime Heritage Trust, Endurance22 (2022)

Narration uses a synthetic (AI) voice. Illustrations are original paper-collage art made for this channel.

""" + SUB + "\n" + CH + "\n\n#mysteries #history #unsolvedmysteries",
  tags=['mysteries finally solved', 'solved mysteries', 'sailing stones', 'the bloop', 'blood falls', 'rogue waves', 'draupner wave', 'richard iii car park', 'otzi the iceman', 'endurance shipwreck', 'mysteries explained', 'history documentary']),
 'l02-mary-celeste': dict(type='long', when='2026-12-04T00:30:00+05:30',
  title='The Mary Celeste: What Really Happened to the Ghost Ship',
  desc="""On 4 December 1872 the Mary Celeste was found drifting in the Atlantic with no one aboard. Ten people had vanished. Here is the evidence, clue by clue, and the most likely answer.

{chapters}
Sources and further reading:
- Report of the Vice-Admiralty Court hearing, Gibraltar (1873)
- Brian Hicks, "Ghost Ship: The Mysterious True Story of the Mary Celeste" (2004)
- Paul Begg, "Mary Celeste: The Greatest Mystery of the Sea" (2005)
- Anne MacGregor, "The True Story of the Mary Celeste" (Smithsonian Channel, 2007)
- Andrea Sella (UCL), alcohol-vapour experiment (2006)
- Arthur Conan Doyle, "J. Habakuk Jephson's Statement", Cornhill Magazine (1884)

Narration uses a synthetic (AI) voice. Illustrations are original paper-collage art made for this channel.

""" + SUB + "\n" + CH + "\n\n#maryceleste #ghostship #history",
  tags=['mary celeste', 'ghost ship', 'mary celeste mystery', 'what happened to the mary celeste', 'mysteries of the sea', 'mystery solved', 'history documentary', 'unsolved mysteries', 'dei gratia', 'arthur conan doyle']),
 's01-sailing-stones': dict(type='short', when='2026-12-01T05:30:00+05:30',
  title="Death Valley's Moving Rocks: Mystery Solved #shorts",
  cap="These rocks moved across Death Valley by themselves. For decades, nobody saw how. #mystery #deathvalley #science #solved",
  src='Source: Norris et al., PLOS ONE (2014).', tags=['sailing stones', 'death valley', 'racetrack playa', 'mystery solved']),
 's02-earth-stops': dict(type='short', when='2026-12-02T05:30:00+05:30',
  title='What If Earth Stopped Spinning for 5 Seconds? #shorts',
  cap="What if Earth stopped spinning for just 5 seconds? You wouldn't stop. #whatif #space #physics #earth",
  src='Equator rotation speed: about 1,670 km/h (NASA).', tags=['what if', 'earth stopped spinning', 'physics', 'space']),
 's03-blockbuster-netflix': dict(type='short', when='2026-12-03T05:30:00+05:30',
  title='Blockbuster Could Have Bought Netflix for $50 Million #shorts',
  cap="In 2000, Netflix offered itself to Blockbuster for $50 million. Blockbuster said no. #business #netflix #blockbuster #history",
  src="Source: Marc Randolph, 'That Will Never Work' (2019).", tags=['blockbuster', 'netflix', 'business history', 'empire files']),
 's04-mary-celeste-today': dict(type='short', when='2026-12-04T05:30:00+05:30',
  title='The Ghost Ship Found 154 Years Ago Today #shorts',
  cap="4 December 1872: the Mary Celeste is found drifting, with no one aboard. #maryceleste #ghostship #mystery #onthisday",
  src='Full story on our channel.', tags=['mary celeste', 'ghost ship', 'on this day', 'mystery']),
 's05-ancient-rome-day': dict(type='short', when='2026-12-05T05:30:00+05:30',
  title="Why You Wouldn't Survive a Day in Ancient Rome #shorts",
  cap="Could you survive one day in ancient Rome? Watch your head. #history #ancientrome #rome #historyfacts",
  src="Sources: Suetonius, Life of Vespasian; Roman Digest 9.3 (things thrown from buildings).", tags=['ancient rome', 'roman history', 'history facts', 'history unboxed']),
 's06-halifax-1917': dict(type='short', when='2026-12-06T05:30:00+05:30',
  title='The Halifax Explosion: 6 December 1917 #shorts',
  cap="On 6 December 1917, a ship full of explosives blew up in Halifax Harbour. #halifax #history #onthisday #canada",
  src='Sources: Maritime Museum of the Atlantic; Nova Scotia Archives.', tags=['halifax explosion', '1917', 'canadian history', 'on this day']),
 's07-sun-vanished': dict(type='short', when='2026-12-07T05:30:00+05:30',
  title='What If the Sun Vanished? #shorts',
  cap="If the Sun vanished, you'd have 8 minutes and 20 seconds before you knew. #whatif #space #sun #science",
  src='Light travel time Sun to Earth: about 8 min 20 s (NASA).', tags=['what if', 'sun disappeared', 'space', 'science']),
}
for vid, m in M.items():
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    if m['type'] == 'long':
        chap = open(os.path.join(d, 'chapters.txt')).read() if os.path.exists(os.path.join(d, 'chapters.txt')) else '(chapters added after render)\n'
        m['description'] = m.pop('desc').replace('{chapters}', chap)
    else:
        m['description'] = f"{m['cap']}\n\n{m['src']}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(
        f"# {m['title']}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(m['tags'])}\n\n## Description\n\n{m['description']}\n")
print('ok')
