# Clay films

Claymation in Blender Cycles, all in Python. Same clay style as before, better made (Hirusha, 27 Dec 2026).

- `sdf.py` shapes that melt together; `people.py` heads that act (`MOOD`), hoods, hands with joints, bodies; `man.py` puts a person together; `pit.py`, `town.py` sets and props; `stage.py` materials, light, camera.
- `gong/` one film: `shots.py` (every shot has `set()` once and `act(u, t)` per picture), `plan.json` (word times the shots are planned on), `timeline.json` (word times of the voice in use; same words, `retime()` fits the shots to it), `voice.json` (script and sounds).
- `dentist/` second film (15 shots). `film.py` helpers every film shares and the `main()` that films it; `stone.py` Stone Age kit: hair, beards, fur, fire, flint, teeth, bow drill, goats, mud-brick houses. Headings for the words on screen are in `<film>/heads.py`.
- `plague/` third film (16 shots, London 1665). `london.py` its kit: clothes of the 1660s, hats, a house front with a door, a candle-lit room, dog, cat, rat, horse and cart, shrouds, printed notices.
- `green/` fourth film: tiny worlds instead of people. `tiny.py` its kit: blocks of ground with grass, trees, rain and clouds; elephant, giraffe, hippo, camel; relief maps and a globe from measured heights (`green/dem.npz`, AWS Terrain Tiles). Lake outlines are real: the land below a given height, not drawn by hand.
- `rome/` fifth film (20 shots, a public toilet in ancient Rome). `rome.py` its kit: tunics with stripes, togas, a marble bench with keyhole seats, painted walls, water channels, street, temple, amphorae, fish, octopus, sewer, sponge on a stick, a wall painting of Fortuna.
- `insect/` sixth film (13 shots, a world without insects). `bugs.py` its kit: bee, ladybird, butterfly, mosquito, midge, dung beetle, caterpillar, chickadee, chicks and nest, flowers that open, cocoa pod and flower, chocolate, wheat, rice, corn, cow.
- `spin/` seventh film (15 shots, Earth spinning twice as fast). `orbit.py` its kit: Earth whose ocean follows the spin (measured heights, same amount of water), weather, the Moon with its seas and craters in the right places, stars, a television satellite. `spin/sealevel_check.py` prints which cities would be dry or under water.
- `viking/` eighth film (20 shots, a Viking longhouse in winter). `viking.py` its kit: the house with thatch, posts and a hole in the roof, long fire, soft smoke (`puff`), benches, furs, plaits, strap dress with brooches and beads, horned cows, antler comb, louse, whipworm eggs, cauldron, hay, wattle, bath tub.
- `anning/` ninth film (21 shots, the fossil hunter Mary Anning), finished as an oil painting: `PAINT = 1` in its shots.py makes film.py paint every picture over with `oil.py` (layers of bristle strokes that follow the shapes; the same strokes all through a shot, so only what moves is painted anew). `mary.py` its kit: Blue Lias cliff, beach, sea with foam, sky, bonnets, shawls, top hats, ichthyosaur skull and skeleton, plesiosaur skeleton, living ichthyosaur, ammonites, books, gilt frame; `soften` turns a clay head into a child's or a young woman's face.
- `fish/` tenth film (26 shots, the coelacanth of 1938), drawn in light: `NEON = 1` in its shots.py makes film.py save the shapes behind each picture (distance, folds, own colours) and `neon.py` turns them into glowing lines. `deep.py` its kit: the living coelacanth (paired fins move like legs), its fossil and drawing, a tyrannosaur, trawler, night sea of light strokes, net, canoe, 1930s taxi, cave, Marjorie Courtenay-Latimer. It switches off all surface grain, because every bump would become a line.
- `comp.py` takes `GRADE=colour,contrast,middle tones` (1.28,1.18,1.12 suits the tiny worlds) and `CRF`. `bn.sh` puts the old and the new video side by side. `dayfix.py` mends single dark pictures, only where the camera stands still.
- Stills: `python shots.py stills 1.0,7.4 out%06d.jpg 30 12` (percent of 1080x1920, samples).
- Do not start a full film in the half hour before 00:00, 04:00, 15:00, 17:00 or 19:00 UTC: the daily jobs need machines then.
- Whole film: change `clay/film.txt` (percent, samples, pictures a second, film folder, and if only some shots changed their seconds: `80 16 30 dentist 5.4-9.5,31-33`) on a `claude/` branch and push: 16 machines film it and put the pictures in the release `clay-work`. Then `comp.py` adds words and sound.

Colours: `GRADE=1.35,1.12` before `comp.py` gives more colour and contrast (used for `green`).

Film it small first (`36 6 10 dentist`, about 10 minutes): movement, timing and holes in the hair show there, not in single stills. `jump.py` lists sudden changes between pictures.

Before a film goes out, look at every shot at full size: feet on the ground, wrists joined, teeth, fingers, nothing cut off, no jumps between two pictures, and the picture shows what the voice says.
