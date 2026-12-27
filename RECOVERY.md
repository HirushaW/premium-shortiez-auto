# Recovery guide

For Hirusha, or for a Claude who has never seen this project. It explains what runs where, how to undo a bad change, and how to rebuild everything from nothing. No passwords or tokens are in this repo, only their names.

## The quick answers

| What happened | What to do |
|---|---|
| New Shorts look broken or nothing renders after a change | [Go back to the stable version](#go-back-to-the-stable-version) |
| Nothing is posted, no runs under Actions | [Start the jobs by hand](#start-the-jobs-by-hand), then check [the clock](#the-clock) |
| Facebook and Instagram stopped, "token" in the log | [Renew the Meta token](#keys-names-only-and-how-to-renew-them) |
| YouTube stopped, "invalid_grant" in the log | [Renew the YouTube token](#keys-names-only-and-how-to-renew-them) |
| The repo, or the Claude project, is gone | [Rebuild from nothing](#rebuild-from-nothing) |

The easiest way in every case: open the Claude project, and write "Read RECOVERY.md in premium-shortiez-auto and fix it".

## How it works

1. **The brain** is a scheduled Claude task, once a day at 11:17 AM Sri Lanka time. It reads the results, adjusts the strategy, writes new Shorts and drafts comment replies. Its rules are in `BRAIN.md`.
   **The booking run**, a second task at 5:47 PM, puts Shorts and long stories on the platforms wherever Actions cannot. Its rules are in `docs/BOOKING.md`, and `python3 autopost/today.py` prints its list.
2. **The muscle** is GitHub Actions in this repo. It renders the videos, posts them, collects comments and statistics.
3. **The clock** starts the muscle on time. See below.

They only talk through files in `state/`. No laptop is involved.

| Job (Actions tab) | Does | Times in UTC |
|---|---|---|
| `render` | makes the Shorts needed for the next 44 hours | 19:06 |
| `publish` | posts what is due, and the two daily designed posts (04:00 and 17:00 slots) | 00:06, 04:06, 15:06, 17:06, 19:06 |
| `comments` | sends drafted replies, collects new comments | 04:06, 15:06, 19:06 |
| `stats` | views, likes, followers, token health | 04:06, 15:06 |
| `snapshot` | by hand: marks a stable version | |
| `fb-schedule` | by hand or by the brain: gives playlist Shorts to Facebook ahead of time | |
| `v2-sample`, `yt-api-upload-test`, `yt-move`, `yt-playlist` | by hand: test render, YouTube upload test, moving a planned YouTube video to another time, making a YouTube playlist and filling it | |

## What is in this repo

| Folder | Content |
|---|---|
| `BRAIN.md`, `docs/BOOKING.md` | rules for the two daily Claude tasks: writing, and booking |
| `autopost/` | planner, posting, comments, statistics, `newshort.py`, `clock.py` |
| `long/` | the long stories (3 a week): engine and guide. Stories that are not out yet, their schedule and all finished long videos are in the private repo `premium-shortiez-long` (the storeroom) |
| `pipeline/v2/` | the "paper theatre" look: scenes, cast, sound, fonts, all scripts written in it |
| `pipeline/posts/` | the designed picture posts (two a day) for Facebook and Instagram: layouts, pictures and all posts written; p010 to p049 have fixed times from 25 Dec 2026 to 13 Jan 2027 |
| `pipeline/specs/`, `pipeline/build.py`, `engine/` | scripts of every Short and the older look |
| `pipeline/lib/` | picture library. Music and sound effects are made by code (`pipeline/v2/sfx.py`, `pipeline/build.py`) |
| `brand/` | logo, banner, covers, cover rules |
| `videos/<id>/` | title, caption, description, sources of every Short (not the video) |
| `state/` | what was posted, strategy, results, brain log. **Never roll this back**, or things get posted twice |
| `site/` | the small website (privacy, terms) and the Vercel clock |
| `docs/tasks/` | the prompts of the scheduled Claude tasks |
| `docs/STRATEGY_BACKGROUND.md`, `viral/` | what we learned, how to find viral formulas |
| `docs/images/` | the pictures of the README; `node docs/images/src/draw.js` draws them again |
| `archive/` | nothing here is used any more: old batch scripts, meme reel tools, records of the 5 first long videos of November (an older format, not the stories in `long/`), first market research |
| `docs/youtube-audit/` | what was sent to Google for the YouTube audit |

**Not in the repo, because of size:** the finished videos (7 GB). They are in the Claude project's files under `videos/<id>/` (`video.mp4`, `video_cover.mp4`), and everything already posted is on the channels too. A lost video can be made again from its script with the `render` job. Videos waiting to be posted sit in the release called `media` and delete themselves afterwards. The 60 playlist videos (s501 to s560) are in the release called `series`. **It holds the only full set: never delete it or overwrite its files without a backup.** The long stories are in the release `videos` of `premium-shortiez-long`, a big and a small copy of each: the same rule.

**Outside parts** that a render downloads: the voice model Kokoro, Python packages, npm packages, the Chromium browser and ffmpeg. Versions are fixed in `requirements.txt` and the two `package-lock.json` files. Each stable release also holds our own copy of the voice model and the Python packages, and `render` uses that copy of the voice model by itself if the public one disappears.

## Go back to the stable version

The stable version is the newest `stable-v…` under **Releases**. It never changes. `stable-v2.0` is the first with Shorts and long stories in one pipeline. This brings back the code but keeps `state/` and all Shorts written since:

```bash
git clone https://github.com/HirushaW/premium-shortiez-auto && cd premium-shortiez-auto
git checkout stable-v2.0 -- .github autopost engine brand site tools long docs package.json package-lock.json requirements.txt BRAIN.md
git checkout stable-v2.0 -- pipeline/build.py pipeline/ops pipeline/lib pipeline/v2 pipeline/posts
git commit -m "Back to stable-v2.0" && git push
```

`git checkout <tag> -- folder` does not remove newer files, so newer scripts stay. A newer script that uses a scene added later may then fail to render; the brain has to rewrite it.

**Mark a new stable version:** after a `render` run on main has passed and you have looked at the videos, open Actions > `snapshot` > Run workflow, and give it the next name, for example `stable-v2.1`. It first runs the self-check and stops if something does not fit.

## The self-check

`python3 autopost/selfcheck.py` runs by itself after `stats` (twice a day) and before every stable version. It checks that all clocks know the same times, that no slot is booked twice, that all files can be read, and that no key got into a file. A red `stats` run whose last step is "Check the pipeline itself" says in plain words what does not fit; the statistics are saved all the same.

## Who may see this repo

Hirusha chose on 23 Dec 2026 to make it public, so friends can look at it with just the link. Everyone can read and copy it; only Hirusha can change it. So:

- Never add someone as a collaborator only to look: GitHub gives a collaborator **write** access, and they could post to the channels.
- Job logs are public too. No workflow may print a key. Never add a workflow that starts on `pull_request_target`, because strangers could then reach the keys.
- Private details (addresses, phone numbers, personal email) never go into a file, a commit message or `state/`.

## Start the jobs by hand

Actions tab > pick the job > **Run workflow**. Or, on a computer with `gh` signed in, `python3 autopost/clock.py` starts everything that is due and leaves the rest alone. Both are safe at any time: `state/posted.json` records every post, so nothing is posted twice.

## The clock

GitHub's own timer did not start one single job in this repo's first 7 hours on 22 Dec 2026. Others report the same for private repos on the free plan, and GitHub gives no guarantee. So the Vercel clock starts the jobs, with others behind it. They do not get in each other's way:

1. GitHub's own timer (the `cron` lines in the workflows). Check with Actions > filter "Event: schedule".
2. The scheduled Claude task "Pipeline clock" (`docs/tasks/pipeline-clock.md`). **Switched off since 23 Dec 2026**, kept as a spare: turn it on again if the Vercel clock ever fails. The daily brain also runs `autopost/clock.py` once at its end. The job times are grouped so that 5 short runs a day are enough (00:08, 04:08, 15:08, 17:08, 19:08). If the Claude limit is reached, a run is skipped and the next one catches up (a post can wait up to 9 hours, then its slot is skipped).
3. The Vercel clock, `site/api/clock.js`. **This is the one doing the work now** (first jobs started by itself on 23 Dec 2026, 15:08 UTC). It runs twice an hour (48 daily lines in `site/vercel.json`, because the free plan runs each line once a day at any minute of its hour; a job starts at most about an hour late). It needs a key called `GH_CLOCK_TOKEN`, which starts with `github_pat_`. https://premium-shortiez-hirusha-s-projects1.vercel.app/api/clock says how it is doing: "fine" or "started" for each job, "no key yet", "the saved key is not a GitHub key", or "GitHub answered 401" when the key is wrong or has expired. The Vercel project is linked to this repo with Root Directory `site`: a push that changes `site/` publishes it by itself, any other push is skipped (`site/skip-build.sh`), and other branches are never published. Without that Root Directory every push takes the website offline (it happened on 23 Dec 2026). After changing the key, press Redeploy in Vercel or change something in `site/`. `keyExpires` on that address is the last day of the key: make a new one before then.

If the times change, change them in the workflow, in `autopost/clock.py` and in `site/api/clock.js`.

## Booked ahead

The playlist Shorts are handed to the platforms early, so they go out even if every clock here stands still. `state/posted.json` lists all of it (`src` says where it waits).

| Platform | Where it waits | Limit |
|---|---|---|
| Instagram | vidIQ | none met so far; all 60 are in |
| Facebook | Facebook itself, by the `fb-schedule` job (first 6 in Buffer) | 25 a day, 28 days ahead |
| YouTube | YouTube, uploaded through vidIQ; and Buffer for the 19:00 UTC slots | vidIQ 3 a day; Buffer 1 per day, 10 waiting |

To change a booked Short: Facebook in Meta Business Suite > Planner, the others in vidIQ or Buffer; then correct `state/posted.json`.

## The two daily designed posts

Platforms listed under `posts`, `paused_on` in `pipeline/ops/slots.json` get no picture posts; empty the list to start them again.

On Facebook and Instagram at 04:00 and 17:00 UTC (9:30 AM and 10:30 PM in Sri Lanka), in the gaps between the Shorts. A missed one is caught up for 12 hours. The daily brain keeps 8 waiting. Finished pictures and captions of all posts, published or waiting, are under **Releases** in `posts-001` (then `posts-101`, and so on). They are never cleaned up.

Pause it: set `"times_utc": []` under `posts` in `pipeline/ops/slots.json`. Test one without publishing: Actions > `publish` > Run workflow, and give the post's id. The pictures go to Facebook first as hidden photos and Instagram reads them from there.

## Keys: names only, and how to renew them

Repo secrets are under Settings > Secrets and variables > Actions. Only Hirusha pastes keys. Never put one in a file or a chat.

| Name | For | How to renew |
|---|---|---|
| `META_USER_TOKEN` (repo secret) | Facebook and Instagram | **Renew before 20 Feb 2027.** developers.facebook.com > Tools > Graph API Explorer > app "Premium Shortiez Auto" > Generate Access Token with the permissions listed below, choose the Page and the Instagram account. Then open the Access Token Debugger > Extend Access Token, and paste the long token as the secret |
| `YT_CLIENT_ID`, `YT_CLIENT_SECRET` (repo secrets) | YouTube sign-in | console.cloud.google.com > project `premium-shortiez-auto` > Credentials > the Desktop client |
| `YT_REFRESH_TOKEN` (repo secret) | YouTube | `python3 tools/google_setup.py CLIENT_ID CLIENT_SECRET` on a computer, signed in as the channel owner. (A `yt-token` job that printed the token in its log was removed on 23 Dec 2026: anyone who can open the repo could have read it) |
| `GH_CLOCK_TOKEN` (Vercel environment variable, project `premium-shortiez`) | the Vercel clock | github.com > Settings > Developer settings > Fine-grained tokens: only this repo, only "Actions: Read and write". Paste in Vercel > Settings > Environment Variables, then redeploy |
| `YT_API_UPLOAD` (repo **variable**, not secret) | set to `1` only after Google approves the YouTube audit | until then YouTube goes through vidIQ, because Google keeps API uploads private |

Meta permissions: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `pages_manage_engagement`, `instagram_basic`, `instagram_content_publish`, `instagram_manage_comments`, `business_management`, and for the statistics `instagram_manage_insights` and `read_insights`. The last two are missing on the token of 22 Dec 2026, so views on Instagram and Facebook are not in the statistics yet.

`state/token_health.json` shows how long the Meta token still lasts. The brain warns 21 days ahead.

Fixed ids, not secret, written in the workflows: Facebook Page 1468225873041192, Instagram 17841461189500263, YouTube channel UCnUDjkboQDXLe53kORkDP2A. Do not add them as secrets: a wrong one there once broke posting.

## Meta does not accept the key

If Meta does not accept the key, `publish`, `comments`, `stats` and `fb-schedule` skip Facebook and Instagram, still do the rest, save, and end green with a warning that has Meta's error code (not red, because GitHub sends an email for every red run). `state/stats.json` keeps the last known numbers (`facebook_from`, `instagram_from` say from when) and `state/token_health.json` has the code under `refused` (200 = the app or account is blocked, 190 = the key has expired or was reset).

1. Look at the app page on developers.facebook.com for an alert, and follow what it asks. Do not make a second app to get around it.
2. Until it is lifted, book by hand in advance: Facebook in Buffer, Instagram in vidIQ. Record every booking in `state/posted.json` (Shorts) or `state/posts.json` (picture posts), so nothing goes out twice.
3. When it is lifted, run `stats`: when `refused` is gone from `state/token_health.json`, Meta lets us in again.

## The long stories

Three a week: Sunday, Tuesday, Friday, YouTube 17:00 UTC, Facebook and Instagram 21:30 UTC. `schedule.json` in `premium-shortiez-long` is their one list. To make a video again: Actions > `make` in that repo, with the story's folder name; it takes the engine from `long/` here, and replaces a finished video only if you tick `replace`. If that repo is ever lost, the engine and all published stories are here, and every booked video also waits in vidIQ and Buffer.

## Rebuild from nothing

1. **Repo.** Create a GitHub repo and push a copy of this one to it. If the name or owner changes, change it in `autopost/clock.py`, `site/api/clock.js`, `BRAIN.md` and `docs/tasks/`.
2. **Keys.** Add the secrets from the table. First-time setup of the Meta and Google apps: `SETUP.md`.
3. **Test the machine.** Actions > `stats` > Run workflow: it should be green, `state/stats.json` should have fresh numbers and `state/token_health.json` should have no `refused`. Then Actions > `render` with an id, for example `s138-boston-molasses-wave`: green in about 5 to 10 minutes, and the video appears in the `media` release.
4. **Brain, booking run and clock.** In a Claude project with GitHub, vidIQ and Buffer connected, create the tasks from `docs/tasks/`.
5. **Website.** Deploy `site/` to Vercel as project `premium-shortiez`, and add `GH_CLOCK_TOKEN`. Google's audit points at this website, so keep the address alive.
6. **Check after a day.** `python3 autopost/plan.py status` shows what is posted and how many Shorts are left; Actions should show runs at the times above.

## Limits of the free plans

- GitHub: Actions minutes are free and unlimited while the repo is public; a private repo gets 2,000 a month. A Short in the new look takes about 2 minutes plus about 1 minute of preparation per run.
- vidIQ: 3 YouTube uploads a day, Shorts and long stories together.
- Never upgrade a plan. If minutes run short, post less often or render fewer Shorts.

## Posting plan (Hirusha's permanent setting, 22 Dec 2026)

3 Shorts a day on each of YouTube, Facebook and Instagram, from 24 Dec 2026, at 00:00, 15:00 and 19:00 UTC (5:30 AM, 8:30 PM and 12:30 AM in Sri Lanka). The two picture posts a day on Facebook and Instagram are extra. The numbers live in `pipeline/ops/slots.json`; `state/posted.json` lists every booking, so one missing there can be posted twice. YouTube goes through vidIQ, which allows exactly 3 uploads a day, until Google approves the project; Buffer is the spare route.
