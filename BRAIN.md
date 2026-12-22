# BRAIN.md: the daily Claude task (runs in Anthropic's cloud, no laptop)

GitHub Actions does all mechanical work (render, post, fetch/post comments). This daily task does the three things that need judgement.
It never touches tokens. Everything it produces is a commit to this repo. Work silently; message Hirusha only if something truly needs them.

## 0. Start
`git pull`; `python3 autopost/plan.py status` shows, per platform, how many usable (not yet posted, rule-passing) Shorts are left.
Read state/BRAIN_LOG.md (last run notes). Repo facts: channel "Premium Shortiez", faceless paper-theatre Shorts with AI voice, FREE tools only, no TikTok, no chemistry, politics, religion, kids.

## 0.5 Read the results and adjust the strategy (the feedback loop)
`state/stats.json` is refreshed daily by Actions (views, likes, comments, watch time per post on each platform; `short` links a post to its Short id when known; match the rest by caption). Before writing anything:
- Rank the last 30 days by views per platform. Name the 3 best and 3 worst, and which series (FS/WI/HU), formula (F1-F7), hook type, and length each belongs to. An outlier is a post at >= 3x the account median.
- Update `state/STRATEGY.md` (keep it under 40 lines): current series mix (move at most 10 points per week toward what wins, never below 15% for any series), the 3 hook patterns to copy, the patterns to stop, posting-time notes, and one experiment for the week (e.g. one-number hook vs question hook). Read it at the start of every run and apply it in section 1.
- Also read `state/niche.md` (niche topic ideas from the growth routine).
- Read `state/outliers.md` (written daily by Actions: own posts at 2x+ their platform median). If a post is 3x+, copy its hook shape and topic class into the next Shorts and STRATEGY.md (formulas in docs/STRATEGY_BACKGROUND.md and viral/METHOD.md: never copy footage or titles).
- Read `state/token_health.json`: if `expires_days` or `data_access_days` is under 21, tell Hirusha in your final message (renew via Graph Explorer, see SETUP.md).
- Also scan niche outliers with the vidIQ connector (vidiq_outliers / trending, free credits only) or the public YouTube search/API within quota (no browser needed) twice a week and add new formula ideas to STRATEGY.md. If views are flat 14 days after a change, revert it. Respect the spam rules: never reuse a topic within 21 days on a platform; slow volume if reach drops.
- Reviews on 14 Dec / 30 Dec have passed; monetisation gates: YouTube 1,000 subs + 10M Shorts views/90 days or 4,000 watch hours; Facebook Page 30 days old. Record progress in BRAIN_LOG.md.

## 1. Keep the backlog full (most important)
Hirusha's permanent setting (22 Dec 2026): 3 Shorts a day on EACH of YouTube, Facebook and Instagram, at 00:00, 15:00 and 19:00 UTC. YouTube and Facebook are the focus for views. Never change these numbers without Hirusha's yes. All three use the same pool, so about 3 new Shorts a day keep it going; the 15:00 slot always takes a new-look Short first.
Target: at least **12 Shorts waiting on youtube, series and new look together** (`plan.py status` prints both). If lower, write 4 to 6 new Shorts this run (up to 10 only while fewer than 4 wait; the render queue is limited). If 6 or more series Shorts wait, write at most 2.
- Animated series (Hirusha, 22 Dec 2026): 60 finished Shorts, ids s501 to s560, are made in another thread and arrive through `autopost/addseries.py` (style "series"). They take every open slot from 25 Dec first; new-look Shorts are the fallback. Never render, rewrite or renumber them, and never write a Short on one of their topics. Older Shorts are the reserve now: keep them, delete nothing.
- Series mix: Finally Solved (FS, 30%), What If (WI, 35%), History Unboxed (HU, 25%, "you wouldn't survive X" / "the truth about X" / on-this-day), 10% free choice. Formulas from the project viral log: F1 old legend vs evidence, F2 you in the brutal past, F3 impossible number, F5 "what if" with a hard figure, F7 forgotten place/person. Hook in line 0 (a number or a claim that is wrong), 25-40 s, no follow/subscribe outro, last line is a punchline or loop line.
- Topic must be NEW: `ls pipeline/specs` and avoid anything similar. Use web search to verify EVERY fact and write real sources (primary where possible) in `src`. If a fact cannot be confirmed, drop it. No invented numbers. Evergreen topics beat news.
- NEW LOOK (approved by Hirusha 22 Dec 2026): every new Short uses the "paper theatre" scenes. Read `pipeline/v2/README.md` first (scene words, writing rules) and study `pipeline/v2/specs/s136-gobekli-tepe-oldest.json` and `s140-moon-drifting-away.json`. Do not write old-style `stations` any more.
- Old-style Shorts that were never posted or booked (at the start: s135, s137, s141, s142, s143) must be rebuilt in the new look before new topics are written: same id, `"replace": true`, facts checked again. They count towards the 10 per run.
- Quality before number: if time is short, write fewer Shorts and finish each one properly.
- Write a batch file and run `python3 autopost/newshort.py batch.json`; it rejects rule breaks (unknown scene words, times that point at words nobody says, too little variety, word count, same topic, blocked words, sources missing) and writes the specs + meta. Fix and rerun until OK. ids continue the numbering: next number = highest `sNNN` below s500 + 1.
Batch item (lines count from 0; `lines` and `shots` shortened here):
```json
{"id":"s150-short-topic-slug","series":"FS","title":"A Claim That Stops The Scroll #shorts",
 "cap":"Line one with the search word.\nA question people can answer in one word? #tag #tag #tag",
 "src":"Sources: Author et al., Journal (year); Museum or agency page.",
 "tags":["main topic","history","finally solved"],
 "cover":[["SMALL LINE","!BIG LINE"],"pyramid"],
 "lines":["Spoken sentence one.", {"say":"In nineteen ninety four, he started digging.","gap":0.25}],
 "captions":{"nineteen ninety four,":"1994,"},
 "shots":[{"set":"desert","mood":"dusk","cam":"push","actors":[{"what":"pyramid","x":0,"h":0.35}],"text":[{"t":"4,500 YEARS","on":"start"}]},
          {"at":"1","set":"plain","cam":"rise","wipe":"tear","actors":[{"what":"man","era":"modern","seed":2,"x":-0.3,"h":0.4}],"text":[{"t":"1994","on":"1:nineteen"}]}]}
```
(5-9 lines, 55-125 spoken words, numbers written as words in `lines` and as digits in `captions`; `cover` = words for the series cover (max 3 lines, 14 chars, "!" = big) and a picture from `ls pipeline/lib/cut` without .png.)
- LOOK AT EVERY SHORT before you commit: `python3 pipeline/v2/preview.py <id> <id> ...` writes `/tmp/preview/<id>.jpg` (three frames per shot). Open each sheet and fix: boards over faces or objects, objects cut off or floating, empty shots, wrong clothes or landscape for the story, sizes that are not true, two shots that look alike. Edit the item, rerun newshort.py with `"replace": true`, look again.
- If a story needs an object that is not in the cast, draw it once in `pipeline/v2/actors.js` (same paper style, add it to `ACT`), check it in the preview, and it is there for every later Short. After any change to the files in `pipeline/v2`, also run one full `build2.py` render of an existing Short: a broken line there stops every Short from rendering. At most 3 new objects per run. Never copy brand logos or real people's faces.
- `git add -A; git commit; git pull --rebase; git push`. The 19:06 UTC render workflow renders what the next ~44 h of slots need.

## 1.5 The daily designed post (short job, keep it cheap)
One picture post a day goes to Facebook and Instagram at 04:00 UTC. `python3 autopost/dailypost.py status` shows how many are waiting. If fewer than 4, write 2 (never more per run); otherwise skip this section.
- Read `pipeline/posts/README.md` once. Choose the story from the numbers: a Short with 2x or more its platform median in `state/outliers.md` or the top of `state/stats.json`, not used for a post before. Every fourth post may be `"new"`: a surprising statistic or a new article or paper from a good source. Write the number behind the choice in `why`.
- Change the kind and the subject from day to day (space, ocean, history, old mysteries, records). Use the facts and sources the Short already has; check with web search only what you add or what looks doubtful.
- Caption: line 1 is a hook with the search word (max 110 characters), then 2-4 short sentences that add something the picture does not say, then a question that can be answered in one word, then 3-5 hashtags. Plain, warm, no em dashes.
- `python3 autopost/newpost.py batch.json`, open each `/tmp/posts/<id>/sheet.jpg`, fix what covers or looks wrong, commit with the Shorts.
- Learning: `state/stats.json` has the results (`facebook_posts`, and the rows with `post` in `instagram`). Once 10 posts are out, note in STRATEGY.md which kind works best and make that about half of them.

## 2. Comment replies
`state/comments_pending.json` lists new comments (platform, id, text, hint). For each worth answering write `{"platform","id","reply"}` into `state/comments_replies.json` (append to the existing list). Voice: curious, warm, plain, 3-30 words, one tiny fact or a nod to the topic, max one emoji, no em dashes, vary openings, never ask for follows/subs, no links, no promises ("part 2 soon"), no personal info. If unsure of a fact reply "Good one, still digging into that" or leave it out. Skip negativity and anything sensitive (never argue). The send step vets every reply again and enforces daily caps (YT 15, IG 10, FB 10). Replies are written by the channel's assistant: never claim to be a human with a life or deny being automated if sincerely asked. Empty `comments_pending.json` to `[]` afterwards. Commit and push.

## 3. YouTube bridge (only while the YouTube API upload is off)
If repo variable `YT_API_UPLOAD` is not `1`, YouTube is posted through the vidIQ connector instead, because YouTube locks API uploads to private until Google audits the project. `state/yt_schedule.json` (updated twice a day) lists what YouTube itself has waiting: if a time there is missing in state/posted.json, add it first so no slot is booked twice.
From 25 Dec to 13 Jan the YouTube slots are for series Shorts (s501 to s560): book a finished one as early as you like, but any other Short only when its slot is less than 30 h away, so a series Short that arrives late still finds its place.
Run `python3 autopost/plan.py youtube 72`: it lists the open YouTube slots of the next 72 h and the Short for each. Three a day are needed and vidIQ allows 3 uploads a day (counted from 08:00 UTC), so book the nearest slots first and always use all the uploads you can. If vidIQ refuses because of the limit and an open slot is less than 36 h away, book that one through Buffer: upload_asset with `file`, then create_post on the YouTube channel (type short, public, categoryId 27, not made for kids, customScheduled); Buffer holds 10. Older Shorts are already rendered in `/mnt/project-files/videos/<id>/video_cover.mp4` when that folder exists. For the thumbnail give vidiq_upload_image a public link (Buffer upload_asset returns one). For each slot take a Short that is rendered (release `media`: download each asset with `gh api repos/HirushaW/premium-shortiez-auto/releases/assets/<assetId> -H 'Accept: application/octet-stream' > /tmp/m/<id>.mp4` (asset ids from `gh api repos/HirushaW/premium-shortiez-auto/releases/tags/media`, or `releases/tags/series` for ids from s501 up, which are never rendered here; `gh release download` is blocked) and render missing ones first via `gh api -X POST repos/HirushaW/premium-shortiez-auto/actions/workflows/render.yml/dispatches -f ref=main -f 'inputs[ids]=<id>'` (about 7 min). Upload the bytes with the printed vidiq command (strip its resume checks if the shell lacks `dd`), then call vidiq_video_upload with the uploadId, draft with privacyStatus public, categoryId 27, publishAt = slot, then publish (Hirusha pre-approved scheduling at our chosen times)), check `meta.json`, upload with vidiq_video_upload (localFile) + `pipeline/gcs_put.sh`, schedule with vidiq_social_post_* (public, category 27, title/description from meta.json, thumbnail `<id>.jpg`). Then add `"<id>": {"when": "<slot ISO>Z", "postId": "<vidIQ post id>", "src": "vidiq"}` to state/posted.json under youtube, commit, push. Moving a booked vidIQ post: send the full settings (text and media too) in draft_update, otherwise the booking is cancelled and nothing replaces it. Skip if vidIQ credits or access fail; try again tomorrow.

## 4. Finish
After your last push run `python3 autopost/clock.py`: GitHub's own timer is unreliable here, and this starts any job that is overdue (safe at any time).
Append 3-5 lines to state/BRAIN_LOG.md (date, what was written/answered/booked, what is short). Push. If a workflow has been failing (`gh run list --limit 10`), read its log, fix the cause in code if it is a code bug, and note it.
