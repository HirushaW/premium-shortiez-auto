# When to post (analysis of 22 December 2026)
Asked by Hirusha: use our own results to choose the times with the best views. Data: `docs/data/posting_times_2026-12-22.csv` (YouTube views, Facebook impressions, taken 22 Dec).

## What our results say
Typical (median) result by posting time. A Short counts once it is 36 hours old.

| Posted (UTC) | YouTube, 33 Shorts | Facebook, 27 Shorts |
|---|---|---|
| 00:00 to 01:00 | 54 (17 Shorts) | 235 (10) |
| 04:00 | 292 (2) | none |
| 08:00 | 197 (5) | 239 (7) |
| 14:00 to 19:00 | 39 (9) | 229 (10) |

- **No time wins.** A shuffle test gives p = 0.46 on YouTube and 0.50 on Facebook: differences this size turn up about half the time by pure chance.
- The YouTube 04:00 and 08:00 numbers look better only because all those Shorts are from 3 to 9 December, when every time did better. Inside those days the times are level (p = 0.88, business topics left out).
- **The story decides.** At the same 00:00 slot YouTube gave 1,341 (Ancient Rome) and 0 to 15 (Napoleon, Tunguska). Facebook gives nearly every Short 200 to 300; the two exceptions, Bloop (6,521) and Tunguska (7,658), were both posted at 00:30, but so were eight ordinary ones.
- **Instagram:** no per-Short view numbers with times (the Meta key lacks the insights permission). Reels sit around 110 views whatever the time.

## What large studies say
- YouTube: posting time makes little difference to views over the following weeks (Search Engine Land on YouTube's guidance).
- Buffer (1.8 million videos): Shorts do best in the viewers' evening, about 6 to 11 PM; afternoons are weakest. Facebook does best 8 AM to 12 PM, Instagram about 9 AM and 6 PM.

## The times from 25 December
The same on YouTube, Facebook and Instagram, because the data gives no reason to split them. They catch three evenings:

| UTC | Sri Lanka | Who it reaches |
|---|---|---|
| 00:00 | 5:30 AM | evening on the US east coast (7 PM) |
| 15:00 | 8:30 PM | evening in South Asia; morning in the US (10 AM), Facebook's and Instagram's better part of the day |
| 19:00 | 12:30 AM | evening in the UK (7 PM) and western Europe (8 PM) |

Which countries our viewers are in is not known yet, so this is a reasoned choice, not a measured one.

## The test, 25 December to 13 January
The six playlists take turns at the three times (`series_slot` in `autopost/common.py`), so each playlist has 3 or 4 Shorts at each time. On 16 January compare views at the same age (72 h), as a ratio to the playlist's own median, per platform. Change a time only if one is at least 1.5x another **and** the shuffle test gives p < 0.05. Otherwise keep the times and put the effort into stories and first seconds.
