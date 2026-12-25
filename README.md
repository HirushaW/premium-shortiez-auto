![Premium Shortiez: true stories behind the strange](docs/images/hero.jpg)

**An automatic studio for Shorts and long animated stories.** It finds true, strange stories, checks the facts, writes and animates them, posts them on YouTube, Facebook and Instagram, and learns from the results. It runs on free plans, with no laptop switched on.

[Watch on YouTube](https://www.youtube.com/@premiumshortiez) · [How it works](#how-it-works) · [Six playlists](#six-playlists-six-kinds-of-animation) · [Long stories](#long-stories) · [What goes where](#what-goes-where) · [Find your way around](#find-your-way-around)

## How it works

![Claude plans and writes once a day, GitHub makes and posts the videos, and the results from YouTube, Facebook and Instagram go back to Claude](docs/images/how-it-works.jpg)

- **Claude** reads the results once a day, picks topics, checks every fact against real sources, and writes the next Shorts and picture posts.
- **GitHub Actions** records the voice, draws the scenes, checks the finished video and posts it when its time comes.
- **The results** (views, likes, comments) are collected twice a day and steer what is made next.

The two only talk through the files in [`state/`](state), so every step can be followed and nothing is posted twice.

## Six playlists, six kinds of animation

![Moving clips from the first episode of each playlist](docs/images/playlists.gif)

Sixty Shorts, three a day from 25 December 2026. From left to right:

| Playlist | Look | First episode |
|---|---|---|
| Deep Sea + Signals | light painting | This fish has a see-through head |
| Disasters, Solved | Japanese woodblock print | The tsunami that hit Japan with no earthquake |
| Where Myths Come From | folk art | Unicorn horns were real, just not from unicorns |
| What If | tiny 3D world | What if all the ice on Earth melted? |
| You in the Brutal Past | claymation | You're a sailor in 1740, and your old scars are opening |
| One True Story | oil paint | She fell 3 kilometres from a plane and lived |

## Long stories

Three a week, 8 to 10 minutes, wide screen: old legends, ancient worlds and remarkable lives, each in its own hand-made look (ink wash, stained glass, shadow puppets, comic book and more). They have their own engine in [`long/`](long/README.md) and share everything else with the Shorts: the daily booking run, the checks and the rules. A story appears here after it has been published.

## Picture posts

![Three picture posts: the walking statues of Easter Island, the deepest hole, and the Bermuda Triangle](docs/images/picture-posts.jpg)

Two a day on Facebook and Instagram, between the Shorts: picture stories to swipe, one big number, or a magazine page. Code draws them all.

## What goes where

Times are Sri Lanka time (UTC+5:30).

| | YouTube | Facebook | Instagram |
|---|:---:|:---:|:---:|
| 5:30 AM | Short | Reel | Reel |
| 9:30 AM | | Picture post | Picture post |
| 8:30 PM | Short | Reel | Reel |
| 10:30 PM | | Picture post | Picture post |
| 10:30 PM on Sunday, Tuesday, Friday | Long story | | |
| 12:30 AM | Short | Reel | Reel |
| 3:00 AM, the night after | | Long story | Long story |
| **How it gets there** | vidIQ and Buffer, until Google approves direct uploads | Meta's official API or Buffer | Meta's official API or vidIQ |
| **Comments** | replies drafted by Claude | replies drafted by Claude | replies drafted by Claude |

## Find your way around

| Folder | What is inside |
|---|---|
| [`autopost/`](autopost) | the planner, posting, comments, statistics and the self-check |
| [`pipeline/`](pipeline) | how videos and picture posts are drawn, with the script of every Short |
| [`long/`](long) | the long stories: engine and how to make one |
| [`videos/`](videos) | title, caption and sources of every Short |
| [`state/`](state) | what was posted, the results and the current strategy |
| [`docs/`](docs) | what we learned about posting times and viral topics, and the scheduled tasks |
| [`brand/`](brand), [`site/`](site) | logo, banner and covers; the small website |
| [`engine/`](engine) | the first paper-collage animation engine |
| [`viral/`](viral) | how we study what makes a Short take off |
| [`archive/`](archive) | old tools and records, no longer used |

The guides:

- [RECOVERY.md](RECOVERY.md): repair it, go back to the stable version, or rebuild it from nothing
- [BRAIN.md](BRAIN.md): the rules Claude follows every day when it writes
- [docs/BOOKING.md](docs/BOOKING.md): the daily run that books Shorts and long stories
- [SETUP.md](SETUP.md): connecting the Facebook, Instagram and YouTube accounts

## Good to know

- **Real facts, open about AI.** Each Short lists its sources in `videos/<id>/meta.json`. The voice is AI-generated, and Facebook and Instagram captions say so.
- **No keys in this repo.** They are stored as GitHub secrets, and a self-check looks for leaked ones twice a day.
- **Credits.** Voice: [Kokoro](https://github.com/hexgrad/kokoro). First engine: paper-collage-video by satyasanatan989 (MIT). Playlist animation started from [code-animation-skill](https://github.com/krisuuu2/code-animation-skill) (MIT). Fonts: Inter, Rozha One and Zilla Slab (SIL Open Font License).
