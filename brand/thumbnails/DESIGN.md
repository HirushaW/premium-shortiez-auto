# Premium Shortiez thumbnail / cover system (v1, 11 Dec 2026)

One 1080x1920 master per video serves every platform:
- YouTube Shorts custom thumbnail (Studio > video > Thumbnail > Upload file; 9:16, max 2160x3840).
- Instagram Reel cover (profile grid crops to the centre 3:4 / 4:5).
- Facebook Reel thumbnail, TikTok cover (both take frame 0 unless set by hand).

## Layout (all series)
- Keep everything inside y 285–1665 (IG 4:5 crop) and the centre width; nothing in the top 250 or bottom 250 (platform UI).
- Series chip (torn paper label) top-centre at y 318.
- One focal sticker (paper cut-out from pipeline/lib/cut) centred, y 430–1130, max 820x700, tilted −3°.
- Hook text: 2 lines (3 max) of torn-paper strips, Inter Display Black, uppercase; the `!` line is the big one (150 px).
  Default hook = station 0 words of the video (same as the video's opening card), override in thumbs.py OVERRIDE.
- Brand mark: round logo + "PREMIUM SHORTIEZ" in gold at y 1592.
- Paper grain overlay on every cover for the hand-made look.

## Series patterns
| Series | Chip | Background | Hook strips | Motif |
|---|---|---|---|---|
| What If (WI) | WHAT IF? gold | navy #070a1c → #1b2160, stars | gold #f2c14e / navy text | starfield |
| You in History / History Unboxed (HU) | YOU IN HISTORY, oxblood #7a1e14 | parchment cream | oxblood + navy/gold big line | double-rule frame |
| Finally Solved (FS) | FINALLY SOLVED red #d9381e | near-black case file | cream + gold big line | manila folder + red SOLVED stamp |
| On This Day (OTD, tag "on this day") | ON THIS DAY navy | gold #f2c14e | navy/gold + cream big line | tear-off calendar page |
| Empire Files (EF, paused) | EMPIRE FILES gold | money green #0d2a20, ledger lines | gold + cream big line | faint $ row |
| Sci-Fi Tales (SF, paused) | SCI-FI TALES teal #55e0d0 | violet #160a2e → #3a1466, stars | teal + gold big line | starfield |
| Memes | MEME DROP gold | navy starfield | the meme's own card 01.jpg | framed card |

## Files
- `thumbs.py` builds covers: `python3 thumbs.py` (all) or `python3 thumbs.py <id> ...` (new Shorts). Output `out/<id>.jpg` and a copy at `videos/<id>/thumb.jpg`. `out/index.json` records series, hook and sticker.
- `cover_frame.py <id>` writes `videos/<id>/video_cover.mp4`: the cover shown for the first 3 frames (0.1 s), audio delayed 0.1 s. Upload this file to Instagram / TikTok / Facebook so the grid shows the cover.
- `render.js` is the headless renderer (node + playwright).

## Routine for every new Short
1. build.py renders `videos/<id>/video.mp4`.
2. `python3 /mnt/project-files/brand/thumbnails/thumbs.py <id>` then check the JPG.
3. `python3 /mnt/project-files/brand/thumbnails/cover_frame.py <id>`, then upload `video_cover.mp4` (not video.mp4) everywhere.
4. YouTube: after the upload exists in Studio, set `thumb.jpg` as the custom thumbnail (Studio > Upload file; from the cloud, host the JPG on a vidIQ storage URL and set the file input from the page, see memory brand-thumbnails).
