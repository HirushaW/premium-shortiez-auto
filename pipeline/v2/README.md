# v2 look: "paper theatre"

Live since 22 Dec 2026 (approved by Hirusha). `autopost/newshort.py` writes the specs, `autopost/render.sh` renders any Short that has one here. Shorts without one use the older `pipeline/build.py`.

- `kit.js`, `parts.js`: cut-paper sprites, multiplane camera, cut-out lettering, captions, light, people and buildings.
- `actors.js`: the drawn cast. `scenes.js`: sets, cameras, wipes, effects and number displays. Both are driven by the `shots` list of a spec, so a Short needs no code.
- `cast.js`: people with adult proportions and acting faces (`figure`: moods calm, startled, strain, fear, relief), and the sets built round them (`mire`, `hungcar`). Use and extend these instead of `man` for anyone seen close up. Clothes: `wear` hiker, winter, office or operator. Frozen lake: `thinice` (cut open, from the front), `icetop` (from above), `iceslide` (from the side); copy `specs/s151-fall-through-ice.json`. Inca Peru: clothes `inca` and `healer`, actors `trepan` (people: op, club, cup, or ten heads of whom some turn grey), `bonecut` (scalp, bone, membrane, brain) and `skulls`; copy `specs/s152-inca-skull-surgery.json`. `soldier` = American Civil War. Caisson work in 1872: clothes `sandhog` and `sandhog2`, actors `caisson` (dig, wide, pain, count), `airlock` (modern: true = treatment chamber), `vein` (fizz: true) and `knee`; they fill the whole screen; copy `specs/s153-bridge-caisson-bends.json`. Ages of Earth: actor `ages` (mode gasp, breath, archean, rust, coal, hot, rex, stack, today; fills the screen), with a griffinfly and a T. rex at true size next to an adult; copy `specs/s154-random-day-earths-past.json`. Also here: `lift` (a car in its shaft, falling, caught or landed), `governor` (the wheel that times it) and `tower` (Empire State Building, 1945). Their times sit in `cue`, explained above the code; copy `specs/s150-elevator-cables-snap.json`.
- `shots/<id>.js`: only for a hand-made Short (s138). If the file exists it is used instead of the library.
- `sfx.py`: music and effects made in code. `build2.py`: voice, word timing, mix, render. Speech stays about 14 dB clear of everything else. Sounds follow from the shots.

Run: `python3 pipeline/v2/build2.py pipeline/v2/specs/<id>.json --out /tmp/out [--cover thumb.jpg]`
Check the names and times: `python3 lint.py specs/<id>.json`. Check the pictures: `python3 preview.py <id>` gives `/tmp/preview/<id>.jpg`.

## Writing the shots
Copy the shape of `specs/s136-gobekli-tepe-oldest.json` or `specs/s140-moon-drifting-away.json`.

- Times: `"3"` = line 3 starts, `"3:flint"` = the word "flint" in line 3, `"3:flint+0.2"` = a bit later. Lines count from 0. Use the spoken word ("nineteen"), not the caption digits.
- `set`: desert, plain, mountains, sea, moon, town, rays, space, deep, underground. `mood`: day, dusk, night, storm, snow, green.
- `cam`: push, pull, rise, fall, left, right, dive, tilt, hold (join two with `+`). `wipe`: cut, whip, whipup, tear, iris, ink.
- `actors`: `what` is any name in `ACT` or `LIVE` in `actors.js`, or `cut:<name>` for a picture in `pipeline/lib/cut`. `x` runs -1..1. Leave `y` out to stand on the ground. `h` = share of screen height. `z` = far, mid, near, front. `in` = rise, drop, pop, left, right, zoom. `act` = float, spin, shake, sway, pulse, bob. `move` = {on, end, x, y, scale, rot}.
- `scan` on an underground shot = {on, end}; actors with `scan: true` appear as the light passes them. `loop: true` on the last shot returns to the first picture.
- People (`man`, `runner`) need an `era`: victorian, stone, ancient, medieval, modern. It must fit the story.
- `voice` (top level of a batch item): deep, velvet, british or warm. The four warm narrators, take turns and match the story.
- `gauge`: counter {value}, ruler {value, max, unit}, timeline {range: [from, to], marks: [{at, label, on, up}]}, bars {bars: [{label, value, on}]}, dial {value, max}, calendar {top, big, sub}, stamp {text}. All take `on`, `end`, `x`, `y`. `fx`: dust, beam, flash, arrow, splat, snow, embers, rain.
- `text`: at most two boards per shot.

## Rules for every Short
1. Shot 0 shows the event itself with its boards already up (`"on": "start"`). No empty first frame.
2. One shot per spoken line. Something new enters or moves at least every 2 to 3 seconds.
3. Never the same set twice in a row, at least 4 different sets or moods per Short, and not the same set, camera and wipe order as the last 5 Shorts.
4. Show the number: use a gauge or a size comparison for the main figure. A scale must be true (18 ft pillar next to a 6 ft person = 3 to 1).
5. Every fact has a source. If experts disagree, say whose estimate it is.
6. Keep actors clear of the boards (y under 0.25) and of the captions (y about 0.76).
7. Finish with a line that leads back to the opening. No "follow" outro.
8. Before committing, look at one still per shot, plus one in the middle of every movement. Fix overlaps, wrong clothes, and anything cut off.
