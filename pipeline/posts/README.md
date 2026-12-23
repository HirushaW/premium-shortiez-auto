# The daily designed posts

Two picture posts or carousels (1080x1350) a day on Facebook and Instagram, next to the Shorts. Same paper style, different shapes.

- `specs/<id>.json`: the posts. One with `when` goes out at exactly that slot; the slots without a post of their own take the oldest one without `when`. `state/posts.json` records what was posted.
- `art/`: clean pictures (1080x1350) taken from the scenes of the animated playlists, for the layout `art`.
- `page.js`, `page.css`: the slide layouts. `cast.js`: extra objects for posts. Scenes, people, lettering and paper come from `pipeline/v2`.
- `render.js`: draws a post and fails if words do not fit or cover each other.
- `autopost/newpost.py`: checks and saves new posts. `autopost/dailypost.py`: draws and posts them.
- Finished pictures (`<id>.1.jpg`, ...) and captions (`<id>.txt`) of every post are kept for good under Releases: `posts-001` holds p001 to p100, `posts-101` the next hundred. The 19:06 UTC render job adds new and changed posts by itself; a published post is never changed.

**YouTube is not included.** The official way to make picture posts (`posts.insert`) is a closed pilot for selected partners; Google plans to open it in 2027 (developers.google.com/youtube/data/reference/rest/v3/posts, read 22 Dec 2026). When it opens: upload with `posts.imageUpload`, then `posts.insert`.

## Writing a post
Copy the shape of the three samples: `p001` (story carousel), `p002` (one number, one picture), `p003` (magazine article). Put a list of posts in a file and run `python3 autopost/newpost.py batch.json`, then open `/tmp/posts/<id>/sheet.jpg` and look.

Top level: `id` (next `pNNN`), `kind` (story, number, article, versus, quiz; never the same as the post before), `from` (id of the Short whose story it retells, each Short once, or `"new"`), `why` (the number that made you choose it), `cap`, `src`, `slides`. `*word*` makes a word bold red. Every slide has `layout` and `alt` (describes the picture for blind readers).

| layout | fields |
|---|---|
| `scene` | `head` (1-2 lines of big letters, about 12 characters each), `say` (up to 4 lines of text), `choice` (two short answers, for the last slide), `scene`, `ropes` |
| `depth` | true-scale comparison. `head`, `items` [{label, value, shape: peak, trench, drill, wave, none (only the label, for an object from `on`), or leave it out for a bar, main}], `unit`, `tick`, `dir: "up"` for heights, `say` (one line), `on` [{what, item, px}] objects on the ground line |
| `article` | first slide of an article: `title`, `stand` (one or two lines), `date`, `body` (about 60-75 words in paragraphs), `scene`, `crop` (moves the picture up or down) |
| `art` | a finished picture with big letters on it. `art` (file name in `art/` without .webp), `head` (1-2 lines), `say`, `choice`. The post needs `look` and `series` |
| `versus` | `head` (one line), `sides`, `rows` (3 pairs, short), `scene` |

`scene` = `set`, `mood`, `sunx`, `actors` as in `pipeline/v2/README.md`, plus set `ocean` (no land) and actors `moai`, `crater`, `rig`, `bomber`, `iceberg`, `insula` (Roman flats), `arch` (amphitheatre), `jar`, `arrowhead`, `axe`, `fallen` (tree), `fireball`. The set `town` is modern: never use it for old times. Move the sun or moon out of the picture with `sunx: 3`. Nothing moves, so leave out times. Objects that stand on the ground are placed just above the text by themselves.

Rules: slide 1 must make sense alone and show the subject. One idea per slide. The last slide or the caption asks a question that can be answered in one word. Sizes in `depth` are drawn from `value`, so the values must be right. If experts disagree, say so. Never draw brand logos or real people's faces. A post must not look like a real newspaper's page.

## The playlist posts (25 Dec 2026 to 13 Jan 2027)
p010 to p049 belong to the six animated playlists: each one tells the story of a Short that goes out in the same days, in the same look, and the playlists take turns. All 40 have a fixed `when`. Extra fields of such a post: `when` (UTC, must be a picture post slot), `series` (name shown on slide 1), `look` (deep, wood, folk, tiny, clay or oil: letters, colours and boxes in `page.css`).
- If a run is missed, the post still goes out up to 12 hours later. If its slot is lost completely, it waits and goes out when no other post is left. It never goes out early and never takes the slot of another.
- An `article` slide can use `art` instead of `scene`.
- To change one before it is out, edit it with `"replace": true` in newpost.py. If only a picture in `art/` changes, change something in the text file too: the stored pictures are redrawn when the text file changes.
- The pictures came from the code of the Shorts, drawn once more without captions. The tools for that are in the project files: `animated-series/kit/picture-post-stills.tgz`.

## When a platform answers with an error
An error does not always mean the post is missing. On 23 Dec 2026 Instagram answered "Action is blocked" (403, code 4, subcode 2207051) and still published p001. So `autopost/platforms.py` looks at the newest posts on the account for the same caption after every error, and `dailypost.py` looks again before each retry. If a run is red, check `state/posts.json` and `state/stats.json` before posting anything by hand.
