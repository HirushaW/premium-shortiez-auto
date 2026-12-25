# Long stories

Animated stories of 8 to 10 minutes, wide screen, spoken, for the playlist **The World's Strangest Stories**. Three a week on YouTube, Facebook and Instagram, next to the three Shorts a day. Same channel, same daily booking run, same rules.

| | Sunday, Tuesday, Friday | Sri Lanka time |
|---|---|---|
| YouTube | 17:00 UTC | 10:30 PM |
| Facebook and Instagram | 21:30 UTC | 3:00 AM the next morning |

649 long videos from 55 channels showed no day or hour that is proven better, so these times are a sensible pick that keeps clear of the Shorts and picture posts. Change them only when our own results show a clear difference.

## Where things are

| | |
|---|---|
| here, `long/` | the engine: voice, music, sounds, drawing, checks |
| [docs/MAKE_A_STORY.md](docs/MAKE_A_STORY.md) | how to make a story, from idea to finished video |
| [../docs/BOOKING.md](../docs/BOOKING.md) | how stories and Shorts are booked, every day, in one run |
| `stories/` | appears with the first published story: script, drawings, cover and texts |
| the **storeroom**, private repo `premium-shortiez-long` | stories that are not out yet, `schedule.json` (days, ids, what is booked: the one source of truth), ideas, and the finished videos in its release `videos` (master copies, never delete them) |

The storeroom is private only so that nobody can watch or copy a story before its day. It has no engine of its own: its workflow `make` takes the engine from here, so there is one version of everything.

## Rules

- Free tools only. Every fact has a source in the description. Anything invented or uncertain is said to be so in the story.
- Always say that the voice is synthetic (AI). No chemistry, politics or content for children.
