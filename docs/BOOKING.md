# The daily booking run: Shorts and long stories together

A scheduled Claude task, every day at 12:17 UTC (5:47 PM in Sri Lanka). It puts videos and picture posts on YouTube, Facebook and Instagram wherever GitHub Actions cannot do it alone, and checks that yesterday's posts really came out. **It is the only task that books anything**, so nothing goes out twice. Hirusha has approved scheduling at our chosen times without asking first. Free plans only.

## 1. Get the list
`git pull` here and in `../premium-shortiez-long` (private: finished stories and `schedule.json`). Then run

```bash
python3 autopost/today.py
```

It prints everything to book and to check today, both kinds of video. Do what it says, from top to bottom, and write each booking down **at once** (section 4), then run it again: it must say "nothing" for each platform. It works from our own lists, so before booking look at what vidIQ (`vidiq_social_post_list`) and Buffer (`list_posts`, scheduled) hold at that time: if the time is taken already, correct the list instead of booking again.

## 2. Book

| | YouTube | Facebook | Instagram |
|---|---|---|---|
| Shorts | vidIQ (Buffer for the 19:00 UTC slots only while `buffer_youtube` in `pipeline/ops/slots.json` is true) | `publish` posts them; Buffer while Meta refuses our key | `publish` posts them; vidIQ while Meta refuses our key |
| Picture posts | not possible | the same | the same; `paused_on` in `slots.json` = skip |
| Long stories | vidIQ, 17:00 UTC | Buffer, type `post`, 21:30 UTC | vidIQ, 21:30 UTC |

**Shorts by vidIQ.** `vidiq_video_upload` with the public link of the finished file, `https://github.com/HirushaW/premium-shortiez-auto/releases/download/series/<id>.mp4` (ids below s501: release `media`), `vidiq_upload_image` with the same link ending in `.jpg`. Use the full id, for example `s509-dragon-with-a-real-skull`. Then `vidiq_social_post_draft_create` with title, description and tags from `videos/<id>/meta.json`, public, category 27, `publishAt` = the slot, the cover as `thumbnailImageId`; then publish, then read the status until it is `completed` and note the video id. If a file is not in `media` yet, start `render.yml` with `inputs[ids]=<id>` (about 7 minutes).

**Shorts and pictures by Buffer.** `upload_asset` takes the same public links; pictures are in the release `posts-001` as `<id>.<n>.jpg`. YouTube: type `short`, public, category 27, not made for kids. Facebook: type `reel` for Shorts, `post` for pictures (caption = `cap`, empty line, `src`; `alt` as alt text).

**Long stories.** `schedule.json` holds the ids of the video and cover already waiting in vidIQ. Buffer deletes files that no post uses after about a week (seen 1 Jan 2027: every `asset` id there was gone), so upload the Facebook copy on the day you book it: `<name>-small.mp4` from the release `videos` of the storeroom, `upload_asset` with `file` (name and exact size), then one `curl -X PUT --data-binary`; the texts are in `stories/<name>/meta.json` (YouTube) and `social.txt` (Facebook, Instagram). After the YouTube upload add the video to the playlist: workflow `yt-playlist.yml`, title `The World's Strangest Stories`, its id under `videos`.

**A line with SWAP** means an older Short holds that slot. Book the new one first, and only when that worked start the `yt-move` it names, so the slot is never empty.

## 3. Never forget
- **Before publishing a vidIQ draft, look at `scheduledFor`.** Without the right time there, the video goes public at once.
- vidIQ takes 3 YouTube uploads from 08:00 to 08:00 UTC, both kinds together. Not right after 08:00 UTC: on 27 Dec 2026 YouTube answered "rateLimitExceeded" for more than ten minutes, and vidIQ got it through by itself on the sixth try. Never make a second draft while one is still trying. Instagram files up to 104,857,600 bytes. Buffer: files up to 100 MB, 10 waiting per channel, one YouTube Short per day. Its day is not the Sri Lankan one: on 26 Dec 2026 a post at 15:00 UTC went out and the one at 19:00 UTC was refused ("daily posting limit"). So never two Buffer YouTube posts on one UTC day.
- Since 29 Dec 2026 Buffer's free plan refuses new automatic YouTube posts ("not available on the Free plan right now"). Facebook still works. So vidIQ takes all three YouTube Shorts of a day, and the long stories are uploaded on days when an older Short already holds a slot (`bookOn` in `schedule.json`). Never upgrade. Posts that were already waiting there fail too: 29 and 30 Dec at 19:00 UTC both ended with "daily posting limit", the second one 48 hours after Buffer's last YouTube post. So nothing for YouTube is left in Buffer; the drafts there are old copies: never publish those. To find the uploads, two older Shorts keep their slots (`keep_older_youtube` in `slots.json`) and the new ones planned there come later. Try one again now and then; if it is taken, set `buffer_youtube` to true.
- `vidiq_social_post_draft_get` shows an empty `scheduledFor` for a YouTube draft, also when the time is saved (seen 30 Dec 2026). If the time is not on screen from the last create or update, send `publishAt` once more with `vidiq_social_post_draft_update`: its answer shows the time. Publish only with that answer's revision.
- A post can be live although vidIQ or Buffer reports an error (it happened twice on Instagram). Look at the account first, never post again blindly.
- To move or change a vidIQ booking, send text and media again with it, or the booking is lost. A YouTube video that is already uploaded is moved with `yt-move.yml`. To put a better version in its place (only one Hirusha said yes to): upload the new one first, then `vidiq_social_post_draft_update` on the old post with `replaceScheduled`, `publishAt` null and private. The old video stays, private and without a time. On 29 Dec 2026 vidIQ said "temporarilyUnavailable" once and did it on the second try; never publish that draft, and check `state/yt_schedule.json` after `stats`.
- Reels given directly to Facebook (`facebook-schedule` in `state/posted.json`) are not booked anywhere else. Add one in Buffer only after its time has passed and it did not appear.
- When Meta accepts our key again (no `refused` in `state/token_health.json` after a `stats` run), run `fb-schedule` with `inputs[what]=25`; from then on `publish` does Shorts and pictures by itself and this run is short.
- When Google has approved the YouTube audit (`YT_API_UPLOAD` = 1), `publish` uploads the Shorts too, and only the long stories stay here.

## 4. Write it down
- Short: `state/posted.json`, platform, id: `when`, `src` (`vidiq` or `buffer`), `postId`, and for YouTube by vidIQ `videoId` and `up` (the allowance day, `YYYY-MM-DD` of the 08:00 UTC it began; `today.py` counts uploads with it).
- Picture post: `state/posts.json`: `when`, `tries` 1, `"facebook": "buffer:<id>"`, `"instagram": "vidiq:<id>"`.
- Long story: `schedule.json` in `premium-shortiez-long`: `status` `booked`, `postId`, and the YouTube `id`; after its day `status` `out` and the link.

Then start `stats`, look in `state/yt_schedule.json` whether YouTube shows the same times, run `python3 autopost/selfcheck.py`, commit and push both repos.

## 5. Check yesterday
Open what `today.py` lists under CHECK (vidIQ status and analytics, Buffer `sent`, the YouTube link). Buffer's `list_posts` also shows what it did not post itself (`via` = `network`), for Facebook and YouTube: that is how to see a reel given directly to Facebook without Meta's key. Ask by time, without a status filter, so that posts with `error` show too. That list has gaps: on 29 Dec 2026 a reel was live on Facebook but not in it. So being in the list proves a reel is out, being absent proves nothing. Before booking a `facebook-schedule` reel again, open facebook.com/reel/<its id> in the signed-in browser and wait about 20 seconds; without that look, leave it. Any other missing post: look twice, then book it again the same day. The day after a long story came out, also look at its cover on YouTube: a private video does not show it, so a wrong or missing one is only seen then. `vidiq_get_images` (free, kind `youtube_video`) shows it.

A long story that is out on all three platforms is no longer secret: copy its folder from the storeroom to `long/stories/<name>/` here.

## 6. Make the next long story
Only when `today.py` says so under MAKE. Follow `long/docs/MAKE_A_STORY.md`; ideas and what we learned are in `docs/IDEAS.md` of the storeroom. From about 8 January 2027 compare views and watch time by style and subject first, and make more of what works. With fewer than nine stories, treat differences as hints, not proof.

## 7. Tell Hirusha
Only a first-time result, something missing on a platform, or a question that needs an answer.
