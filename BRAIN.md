# BRAIN.md: the daily Claude task (runs in Anthropic's cloud, no laptop)

GitHub Actions does all mechanical work (render, post, fetch/post comments). This daily task does the things that need judgement; a second daily task books the uploads (docs/BOOKING.md). The channel has two kinds of video, one pipeline: 3 Shorts a day (this file) and 3 long stories a week ([long/](long/README.md)).
It never touches tokens. **This repo is public (23 Dec 2026): never write private details, account problems or anything about real people outside the stories into a file or commit message.** Everything it produces is a commit to this repo. Work silently; message Hirusha only if something truly needs them.

## 0. Start
`git pull`; `python3 autopost/plan.py status` shows, per platform, how many usable (not yet posted, rule-passing) Shorts are left.
Read state/BRAIN_LOG.md (last run notes). Repo facts: channel "Premium Shortiez", faceless paper-theatre Shorts with AI voice, FREE tools only, no TikTok, no chemistry, politics, religion, kids.

## 0.5 Read the results and adjust the strategy (the feedback loop)
`state/stats.json` is refreshed daily by Actions (views, likes, comments, watch time per post on each platform; `short` links a post to its Short id when known; match the rest by caption). Before writing anything:
- Rank the last 30 days by views per platform. Name the 3 best and 3 worst, and which series (FS/WI/HU), formula (F1-F8), hook type, and length each belongs to. An outlier is a post at >= 3x the account median. New Shorts nearly all stop near 1,000 views on YouTube, so judge each one at 48 h by watching, not by views: good = YouTube stayed to watch over 60%, Instagram skipped under 40% AND watched over 50% on average. Where those numbers are missing, say so and do not guess.
- Update `state/STRATEGY.md` (keep it under 40 lines): current series mix (move at most 10 points per week toward what wins, never below 15% for any series), the 3 hook patterns to copy, the patterns to stop, posting-time notes, and one experiment for the week (e.g. one-number hook vs question hook). Read it at the start of every run and apply it in section 1.
- Also read `state/niche.md` (niche topic ideas from the growth routine).
- Read `state/outliers.md` (written daily by Actions: own posts at 2x+ their platform median). If a post is 3x+, copy its hook shape and topic class into the next Shorts and STRATEGY.md (formulas in docs/STRATEGY_BACKGROUND.md and viral/METHOD.md: never copy footage or titles).
- Read `state/token_health.json`: if `expires_days` or `data_access_days` is under 21, tell Hirusha in your final message (renew via Graph Explorer, see SETUP.md). If it has `refused`, follow "Meta does not accept the key" in RECOVERY.md; the Facebook and Instagram numbers in stats.json are then old (`facebook_from`, `instagram_from`).
- Also scan niche outliers with the vidIQ connector (vidiq_outliers / trending, free credits only) or the public YouTube search/API within quota (no browser needed) twice a week and add new formula ideas to STRATEGY.md. If views are flat 14 days after a change, revert it. Respect the spam rules: never reuse a topic within 21 days on a platform; slow volume if reach drops.
- Reviews on 14 Dec / 30 Dec have passed; monetisation gates: YouTube 1,000 subs + 10M Shorts views/90 days or 4,000 watch hours; Facebook Page 30 days old. Record progress in BRAIN_LOG.md.

## 1. Keep the backlog full (most important)
Hirusha's permanent setting (22 Dec 2026): 3 Shorts a day on EACH of YouTube, Facebook and Instagram, at 00:00, 15:00 and 19:00 UTC. YouTube and Facebook are the focus for views. Never change these numbers without Hirusha's yes. All three use the same pool, so about 3 new Shorts a day keep it going; the 15:00 slot always takes a new-look Short first.
Target: at least **12 Shorts waiting on youtube, series and new look together** (`plan.py status` prints both). If lower, write 4 to 6 new Shorts this run (up to 10 only while fewer than 4 wait; the render queue is limited). If 6 or more series Shorts wait, write at most 2.
- Animated series (Hirusha, 22 Dec 2026): 60 finished Shorts, ids s501 to s560, are made in another thread and arrive through `autopost/addseries.py` (style "series"). Each has a planned slot (`series_slot` in autopost/common.py) and the playlists take turns at the three times, as a fair test of posting times (`docs/POSTING_TIMES.md`; judge it on 16 Jan 2027). They go before everything else; new-look Shorts are the fallback. Never render, rewrite or renumber them, and never write a Short on one of their topics (`state/series_topics.md`). Older Shorts are the reserve now: keep them, delete nothing.
- Series mix: Finally Solved (FS, 30%), What If (WI, 35%), History Unboxed (HU, 25%, "you wouldn't survive X" / "the truth about X" / on-this-day), 10% free choice. Formulas from the project viral log: F1 old legend vs evidence, F2 you in the brutal past, F3 impossible number, F5 "what if" with a hard figure, F7 forgotten place/person, F8 a real measurement plus an everyday comparison (see state/niche.md). Hook in line 0 (a number or a claim that is wrong), 28-37 s, no follow/subscribe outro, last line is a punchline or loop line.
- **Line 1 goes straight on with the danger or the question of line 0. Never restart the story there with a date, a place or a name;** those come later, in at most half a sentence. (27 Dec 2026: the two Shorts watched past half on average did this; "She fell 3 km out of the sky" followed by "Christmas Eve, 1971" was watched 19%. Two cases, so a strong hint and not proof.)
- Prefer "you" in danger, or the viewer's own world changing. Fewer dated events, landmarks and named people. Something new on screen and in the voice every 2 to 3 seconds; "you" or a face in trouble in the first frame where the facts allow it.
- Topic must be NEW: `ls pipeline/specs` and avoid anything similar. Use web search to verify EVERY fact and write real sources (primary where possible) in `src`. If a fact cannot be confirmed, drop it. No invented numbers. Evergreen topics beat news.
- NEW LOOK (approved by Hirusha 22 Dec 2026): every new Short uses the "paper theatre" scenes. Read `pipeline/v2/README.md` first (scene words, writing rules) and study `pipeline/v2/specs/s136-gobekli-tepe-oldest.json` and `s140-moon-drifting-away.json`. Do not write old-style `stations` any more.
- Old-style Shorts that were never posted or booked (at the start: s135, s137, s141, s142, s143) must be rebuilt in the new look before new topics are written: same id, `"replace": true`, facts checked again. They count towards the 10 per run.
- **QUALITY RULE (Hirusha, 27 Dec 2026): no Short may look childish, and what it shows must be true.** New Shorts use the "Real Places" look: real satellite landscapes, real photos and maps, true-scale models. Read `real/README.md` first and start from `real/scenes/lituya`. Paper theatre is only the fallback when a slot would stay empty, and then without cartoon people. One or two finished properly beat six quick ones: the numbers in this section are a wish, this rule is not.
- Every number is checked against a primary source (survey, paper, museum, agency), and is the same in the voice, the caption and on screen.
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
(5-9 lines, aim for 90-110 spoken words, under 75 or over 130 is refused, numbers written as words in `lines` and as digits in `captions`; `cover` = words for the series cover (max 3 lines, 14 chars, "!" = big) and a picture from `ls pipeline/lib/cut` without .png.)
- LOOK AT EVERY SHORT before you commit: `python3 pipeline/v2/preview.py <id> <id> ...` writes `/tmp/preview/<id>.jpg` (three frames per shot). Open each sheet and fix: boards over faces or objects, objects cut off or floating, empty shots, wrong clothes or landscape for the story, sizes that are not true, two shots that look alike. Edit the item, rerun newshort.py with `"replace": true`, look again.
- If a story needs an object that is not in the cast, draw it once in `pipeline/v2/actors.js` (same paper style, add it to `ACT`), check it in the preview, and it is there for every later Short. After any change to the files in `pipeline/v2`, also run one full `build2.py` render of an existing Short: a broken line there stops every Short from rendering. At most 3 new objects per run. Never copy brand logos or real people's faces.
- `git add -A; git commit; git pull --rebase; git push`. The 19:06 UTC render workflow renders what the next ~44 h of slots need.

## 1.5 The two daily designed posts (short job, keep it cheap)
Hirusha's setting (22 Dec 2026): 2 picture posts a day on Facebook and Instagram, at 04:00 and 17:00 UTC, in the gaps between the 3 Shorts. `python3 autopost/dailypost.py status` shows how many are waiting. **25 Dec to 13 Jan is complete:** 40 posts that match the playlists (p010 to p049) have a fixed time and go out by themselves. The `waiting` ones have no fixed time: they are the reserve and go out from 14 Jan. So skip this section until 9 Jan 2027, unless fewer than 4 are waiting. From 9 Jan keep **8 waiting** (4 days): if there are fewer, write the missing ones, at most 4 per run; otherwise skip this section. Never change or remove a post with a fixed time, and give new ones no `when`.
- Read `pipeline/posts/README.md` once. Choose the story from the numbers: a Short with 2x or more its platform median in `state/outliers.md` or the top of `state/stats.json`, not used for a post before. Every fourth post may be `"new"`: a surprising statistic or a new article or paper from a good source. Write the number behind the choice in `why`.
- Change the kind and the subject from day to day (space, ocean, history, old mysteries, records). Use the facts and sources the Short already has; check with web search only what you add or what looks doubtful.
- Caption: line 1 is a hook with the search word (max 110 characters), then 2-4 short sentences that add something the picture does not say, then a question that can be answered in one word, then 3-5 hashtags. Plain, warm, no em dashes.
- Not a topic from `state/series_topics.md`. The two posts of one day should be about different subjects.
- `python3 autopost/newpost.py batch.json` (never two at the same time), open each `/tmp/posts/<id>/sheet.jpg`, fix what covers or looks wrong, commit with the Shorts.
- Learning: `state/stats.json` has the results (`facebook_posts`, and the rows with `post` in `instagram`). Once 10 posts are out, note in STRATEGY.md which kind works best and make that about half of them.

## 2. Comment replies
`state/comments_pending.json` lists new comments (platform, id, text, hint). For each worth answering write `{"platform","id","reply"}` into `state/comments_replies.json` (append to the existing list). Voice: curious, warm, plain, 3-30 words, one tiny fact or a nod to the topic, max one emoji, no em dashes, vary openings, never ask for follows/subs, no links, no promises ("part 2 soon"), no personal info. If unsure of a fact reply "Good one, still digging into that" or leave it out. Skip negativity and anything sensitive (never argue). The send step vets every reply again and enforces daily caps (YT 15, IG 10, FB 10). Replies are written by the channel's assistant: never claim to be a human with a life or deny being automated if sincerely asked. Empty `comments_pending.json` to `[]` afterwards. Commit and push.

## 3. Booking: not here
Uploads and bookings on YouTube, Facebook and Instagram, for Shorts and long stories, belong to the **daily booking run** ([docs/BOOKING.md](docs/BOOKING.md)), a separate task a few hours later. Do not upload or book anything in this run, so nothing goes out twice. What you write here must be rendered in time for it: the render job does that by itself.

## 4. Finish
After your last push run `python3 autopost/clock.py`: GitHub's own timer is unreliable here, and this starts any job that is overdue (safe at any time).
Append 3-5 lines to state/BRAIN_LOG.md (date, what was written/answered/booked, what is short). Push. If a workflow has been failing (`gh run list --limit 10`), read its log, fix the cause in code if it is a code bug, and note it.
