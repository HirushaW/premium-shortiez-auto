# "Real Places" look

Made on 27 Dec 2026, after Hirusha said the drawn Shorts look like preschool videos and are not accurate enough. The rule behind it: **show the real thing, not a drawing of it.** Example: `scenes/lituya` (s514).

## What we show, best first
1. The real place: measured heights and a satellite picture (`place.py`), flown over in 3D.
2. The real object or person: a free photo, engraving, map or document (public domain or CC0; CC BY with the name on screen), moved slowly. Write the link and licence in `meta.json`.
3. A true-scale model (a building, a boat, an animal) standing in the real place, with its size written next to it.
4. A chart or map drawn from real numbers.

Never: cartoon faces, big eyes, clay or toy-block people, flowers and ornaments, bouncing letters, coloured text boxes. No made-up portrait of a real person: use their photo, or show the place, the object or the view they had.

## Honest pictures
- The corner line names the source of the picture and says what is a reconstruction.
- Scale is true. If something must be bigger to be seen, say so on screen.
- A label may only point at what is really there. Look at the picture at full size first. (On Lituya Bay the first label pointed at a "lighter band" that is not visible in true colour. The infrared picture does show it.)
- Every number on screen, spoken or in the caption is the same number, from a primary source (survey report, paper, museum, space agency). Wikipedia is for finding the source, not for being it.

## Steps
```bash
cd real && npm install --ignore-scripts
python3 place.py 58.655 -137.53 26 22 scenes/<name>/data --months 7,8    # add --mix 9 for cloudy places
PS_WORK=~/ps python3 audio/voice.py audio/<name>.json --only-audio        # voice model: long/tools/get_voice.py ~/ps/tts
cp ~/ps/build/<name>-v2/timeline.json scenes/<name>/
CHROME_PATH=/opt/pw-browsers/chromium node render.mjs <name> --sheet=0,2,4,6   # look at out/<name>/sheet.jpg, fix, look again
./film.sh <name> ~/ps/build/<name>-v2/audio.m4a out/<name>.mp4            # about 12 minutes on 4 cores
```
Cover: `node render.mjs <name> --sheet=2.6 --cover` gives the same picture without captions.

Copy `scenes/lituya/scene.js` as a start: `shots` is the list of pictures with start times taken from spoken words. `lib/terrain.js` has land, water, sky and haze; `lib/type.js` has the lettering, pins, captions and credit line. `place.json` holds the numbers `place()` needs.

## Before it goes out
- Frame 0 shows the event with its headline. A new picture at least every four seconds, something moving all the time.
- Nothing covers the captions (y 1400 to 1540) or the headline (y 130 to 480). Every label is fully on screen.
- Look at two frames of every shot at full size, then watch the finished file once from start to end.
