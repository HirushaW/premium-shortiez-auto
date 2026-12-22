# v2 look: "paper theatre" (sample stage)

The live pipeline does not use this folder yet. It waits for Hirusha's yes.

- `kit.js`: reusable parts. Cut-paper sprites, multiplane camera, cut-out lettering, spoken captions, thick liquid, light, wipes.
- `shots/<id>.js`: the scenes of one Short (`setup()` draws the pieces once, `draw(g, t)` paints any moment).
- `specs/<id>.json`: spoken lines, caption digits, sound cues tied to spoken words (`"3:burst"` = the word "burst" in line 3).
- `sfx.py`: music and sound effects made in code. `build2.py`: voice, word timing, mix, render. The mix keeps speech about 14 dB clear of everything else.
- `render2.js`: Chromium canvas to ffmpeg. `--stills <dir> t1 t2` checks single frames in seconds.

Run: `python3 pipeline/v2/build2.py pipeline/v2/specs/<id>.json --out /tmp/out [--cover thumb.jpg]`
