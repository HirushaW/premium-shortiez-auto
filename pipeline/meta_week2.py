import json, os
V = '/mnt/project-files/videos'
CH = 'Premium Shortiez: the true story behind the strange.'
SUB = 'Subscribe for new true mysteries, what-ifs and history every week.'
AI = 'Narration uses a synthetic (AI) voice. Illustrations are original paper-collage art made for this channel.'
M = {
 'l05-blockbuster-netflix': dict(type='long', when='2026-12-07T00:30:00+05:30',
  title='How Blockbuster Lost to Netflix (and Turned Down $50 Million)',
  desc="""In 2000, a tiny DVD-by-mail company offered itself to Blockbuster for $50 million. Blockbuster said no. Ten years later Blockbuster was bankrupt. Here is how it happened.

{chapters}
Sources and further reading:
- Marc Randolph, "That Will Never Work: The Birth of Netflix" (2019)
- Reed Hastings and Erin Meyer, "No Rules Rules" (2020)
- Blockbuster Inc. annual reports (2004-2009) and Chapter 11 filing (September 2010)
- Gina Keating, "Netflixed: The Epic Battle for America's Eyeballs" (2012)

""" + AI + "\n\n" + SUB + "\n" + CH + "\n\n#blockbuster #netflix #businesshistory",
  tags=['blockbuster', 'netflix', 'blockbuster vs netflix', 'business history', 'why blockbuster failed', 'reed hastings', 'marc randolph', 'last blockbuster', 'empire files', 'company collapse']),
 'l03-earth-stops-spinning': dict(type='long', when='2026-12-09T00:30:00+05:30',
  title='What If Earth Stopped Spinning? (5 Seconds vs Forever)',
  desc="""The ground under your feet is moving at up to 1,670 km/h. What happens if Earth stops for five seconds, and what if it stops forever?

{chapters}
Sources and further reading:
- NASA: Earth's rotation and the length of day
- Witold Fraczek (Esri), "Why Earth's oceans would move to the poles if it stopped rotating" (2010)
- IERS / NIST: leap seconds and the slowing of Earth's rotation
- Stephenson et al., Proceedings of the Royal Society A (2016): changes in Earth's rotation over 2,700 years

""" + AI + "\n\n" + SUB + "\n" + CH + "\n\n#whatif #earth #space",
  tags=['what if earth stopped spinning', 'earth stops spinning', 'what if', 'earth rotation', 'physics explained', 'space documentary', 'science what if', 'leap second', 'strange space']),
 'l04-zodiac-340': dict(type='long', when='2026-12-11T00:30:00+05:30',
  title='How 3 Amateurs Cracked the Zodiac Code After 51 Years',
  desc="""In November 1969 the Zodiac killer mailed a cipher of 340 symbols to the San Francisco Chronicle. For 51 years nobody could read it. Then three amateurs in three countries cracked it, and on 11 December 2020 the FBI confirmed it.

{chapters}
Sources and further reading:
- FBI San Francisco statement on the Z340 solution (11 December 2020)
- David Oranchak, Sam Blake and Jarl Van Eycke, explanation of the Z340 solution (December 2020)
- San Francisco Chronicle archives (1969)

""" + AI + "\n\n" + SUB + "\n" + CH + "\n\n#zodiac #codebreaking #truecrime #mysterysolved",
  tags=['zodiac cipher', 'z340', 'zodiac 340 solved', 'zodiac killer code', 'codebreaking', 'cipher solved', 'david oranchak', 'finally solved', 'unsolved mysteries', 'history documentary']),
 's08-scifi-last-signal': dict(type='short', when='2026-12-08T05:30:00+05:30',
  title='The Last Signal (A Sci-Fi Short Story) #shorts',
  cap="The last radio telescope on Earth finally hears something. Would you answer? (Fiction.) #scifi #shortstory #space #voyager",
  src='An original science-fiction story. Voyager 1 and its golden record are real; the rest is fiction.', tags=['sci-fi story', 'short story', 'voyager golden record', 'sci-fi tales']),
 's09-kodak-digital': dict(type='short', when='2026-12-09T05:30:00+05:30',
  title='Kodak Invented the Digital Camera. It Killed Kodak. #shorts',
  cap="Kodak built the first digital camera in 1975. Then film won the argument inside Kodak. #business #kodak #history #emptirefiles".replace('emptire','empire'),
  src="Sources: Steven Sasson interviews (New York Times, 2015); Eastman Kodak Chapter 11 filing (January 2012).", tags=['kodak', 'digital camera', 'business history', 'empire files']),
 's11-zodiac-340': dict(type='short', when='2026-12-10T05:30:00+05:30',
  title='The Zodiac Code Nobody Could Crack for 51 Years #shorts',
  cap="A 340-symbol code that beat the FBI for 51 years, cracked by three amateurs. #zodiac #codebreaking #mysterysolved #history",
  src='Source: FBI statement, 11 December 2020. Full story on our channel.', tags=['zodiac cipher', 'z340', 'finally solved', 'codebreaking']),
 's10-gravity-off': dict(type='short', when='2026-12-11T05:30:00+05:30',
  title='What If Gravity Switched Off for 5 Seconds? #shorts',
  cap="What if gravity switched off for 5 seconds? You wouldn't fly into space. #whatif #gravity #physics #space",
  src='A thought experiment based on basic physics.', tags=['what if', 'gravity', 'physics', 'strange space']),
 's12-legionary-kit': dict(type='short', when='2026-12-12T05:30:00+05:30',
  title='Could You Carry a Roman Legionary’s Kit? #shorts'.replace('’', "'"),
  cap="Everything a Roman legionary carried on the march. Could you lift it? #history #ancientrome #romanlegion #historyfacts",
  src='Sources: Vegetius, De Re Militari, Book 1; Frontinus, Stratagems 4.1.7.', tags=['roman legionary', 'roman army', 'ancient rome', 'history unboxed']),
 's13-bootes-void': dict(type='short', when='2026-12-13T05:30:00+05:30',
  title='The Emptiest Place in the Universe #shorts',
  cap="The Bootes Void: 330 million light years across, and almost empty. #space #astronomy #universe #bootesvoid",
  src='Sources: Kirshner et al., Astrophysical Journal (1981); Kirshner et al. (1987).', tags=['bootes void', 'space', 'astronomy', 'strange space']),
 's14-nokia': dict(type='short', when='2026-12-14T05:30:00+05:30',
  title='How Nokia Went From #1 to Selling Its Phones #shorts',
  cap="In 2007 Nokia sold more phones than anyone. Then the iPhone arrived. #business #nokia #iphone #history",
  src="Sources: Stephen Elop 'burning platform' memo (2011); Microsoft-Nokia announcement (September 2013).", tags=['nokia', 'iphone', 'business history', 'empire files']),
}
for vid, m in M.items():
    d = os.path.join(V, vid); os.makedirs(d, exist_ok=True)
    if m['type'] == 'long':
        p = os.path.join(d, 'chapters.txt')
        chap = open(p).read() if os.path.exists(p) else '(chapters added after render)\n'
        m['description'] = m.pop('desc').replace('{chapters}', chap)
    else:
        m['description'] = f"{m['cap']}\n\n{m['src']}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    open(os.path.join(d, 'metadata.md'), 'w').write(
        f"# {m['title']}\n\n**Post (Sri Lanka time):** {m['when']}\n\n**Tags:** {', '.join(m['tags'])}\n\n## Description\n\n{m['description']}\n")
print('ok')
