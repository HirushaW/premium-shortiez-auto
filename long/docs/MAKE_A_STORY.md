# Make a story

The engine is this folder (`long/`). The stories are in the storeroom, the private repo `premium-shortiez-long`, until they are published. To work on one, put both side by side and link the stories in:

```bash
git clone https://github.com/HirushaW/premium-shortiez-auto && git clone https://github.com/HirushaW/premium-shortiez-long
cd premium-shortiez-auto/long && rm -rf stories && cp -r ../../premium-shortiez-long/stories stories   # copy finished work back, never commit it here
pip install -r requirements.txt && npm ci && python tools/get_voice.py      # also needs ffmpeg and Playwright with Chromium
```

1. **Check the facts first.** Read at least two good sources, note what is known, what is told, and what is made up. Drop a story whose best part turns out to be false.
2. **Copy the nearest style** from `stories/` into `stories/<new-name>/`. Keep `kit.js` (the drawing kit) and write new `script.py`, `sound.py`, `a.js`, `b.js`.
3. **`script.py`**: chapters of short spoken lines with a pause after each. About 1,500 words gives 8 to 9 minutes. The first line is the hook; no greeting. Simple words, short sentences. End with an honest "what is true" part.
4. **`sound.py`**: voice, speed, music and effects. `SAY` changes how a word is spoken, `CAP` how it is written in captions.
5. `python voice.py stories/<name>` makes the voice and the word times. Length must be over 480 seconds. `--voice` stops before the music.
6. **Draw.** Each `shot({at:'chapter.line'})` starts on a spoken line; `p('word')` ties a movement to a spoken word. `python cues.py stories/<name> a.js b.js` finds cues that match no word.
7. **Look at it**: `node render.mjs stories/<name> --sheet=1 --shots --at=.6` draws one still per shot. Look for text over text, clipped words, things floating, empty pictures. `--cover` writes `thumb.jpg`.
8. `./build.sh <name>` renders and checks. `./small.sh` makes the copy for Facebook and Instagram.
9. Write `meta.json` (title to 100 characters, chapters at least 10 seconds apart, sources, AI voice line) and `social.txt`.
10. Add the story to `schedule.json` in the storeroom, push, and start the storeroom's workflow `make` with its folder name: GitHub makes the video again and keeps both copies in the release `videos`.

## Styles and voices

Two stories in each look so far. The voice names are Kokoro voices.

| Style | Voices used |
|---|---|
| Ancient mural | bm_george |
| Ink wash | bf_emma |
| Chalkboard | af_heart, af_bella |
| Woodblock | af_bella, af_heart |
| Stained glass | bm_george, bf_emma |
| Comic book | am_fenrir |
| Folk art | bf_emma, af_heart |
| Shadow puppets | af_heart, bm_george |
| Old cartoon | am_puck |

## Traps

- Do not tie a cue to a word that `SAY` or `Said()` respells: it is not found when the picture is drawn.
- `at` is already a name in `lib/core.js`: do not reuse it in a story.
- Chapter titles and labels can cover each other: look at the first second of every chapter.
- The film is still for more than 3 seconds or black for 0.3 seconds: `tools/check.py` reports it.
- Changing a line in `script.py` moves all later word times: run `voice.py` and `cues.py` again.
- Rendering uses four processes. Do not run two stories at once on a small computer.
