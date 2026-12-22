# One-time setup (about 30 minutes, once)

**Done on 22 Dec 2026.** Only needed again for a rebuild. For problems, renewing keys and going back to a working version, see `RECOVERY.md`.

Everything below is free. Nothing here needs your laptop on afterwards.

## 1. Instagram must be a Professional account linked to the Facebook Page
Instagram app > Settings > Account type and tools > Switch to professional (Creator is fine). Then Facebook Page > Settings > Linked accounts > Instagram > Connect. (This is also needed for monetisation checks.)

## 2. Facebook + Instagram tokens (one Meta developer app, in Development mode, no app review needed for your own Page)
1. developers.facebook.com > My Apps > Create app > use case "Other" > type "Business". Name it anything.
2. Tools > Graph API Explorer. Pick your app, "Get User Access Token", tick: pages_show_list, pages_read_engagement, pages_manage_posts, pages_manage_engagement, instagram_basic, instagram_content_publish, instagram_manage_comments, instagram_manage_insights, read_insights, business_management. Choose the Premium Shortiez Page when asked. Copy the token.
3. Open the Access Token Debugger, paste the token, press "Extend Access Token". Copy the long one.
4. GitHub repo > Settings > Secrets and variables > Actions > New repository secret: name `META_USER_TOKEN`, value = the long token. The Page token is worked out from it on every run. The Page and Instagram ids are written in the workflows, so do not add them as secrets.

## 3. YouTube (comments now, uploads later)
1. console.cloud.google.com > new project > APIs & Services > enable "YouTube Data API v3".
2. OAuth consent screen: External, add yourself as test user, then click **Publish app** (otherwise the token dies every 7 days). Unverified-app warning on sign-in is expected, choose Advanced > continue.
3. Credentials > Create OAuth client ID > Desktop app. Copy client id and secret.
4. `python3 tools/google_setup.py CLIENT_ID CLIENT_SECRET` (opens a browser, sign in as the channel owner). Add secrets YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN, (the channel id is written in the workflow).
5. YouTube uploads: Google locks videos uploaded through an unaudited API project to PRIVATE. Submit the free "YouTube API Services audit and quota extension" form for the project. Until it is approved, YouTube keeps posting through the vidIQ connector via the daily Claude task (BRAIN.md section 3). When approved, add repository variable `YT_API_UPLOAD` = `1` and the GitHub workflow takes over.

## 4. Done
Workflows start by themselves: render (19:06 UTC daily), publish (slot times), comments (3 times a day), stats (twice a day). GitHub's own timer is unreliable for this repo, so set up a second clock too, see `RECOVERY.md`. The daily Claude scheduled task writes new Shorts and comment replies. Check progress any time: repo > Actions, or `state/BRAIN_LOG.md`.

## Costs and limits
GitHub private repo: 2,000 Actions minutes/month free. The repo stays private (Hirusha's choice). Meta API: 100 Instagram and 30 Facebook API posts per day, we use 4 and 4 (3 Shorts and the picture post).

## Security notes (22 Dec 2026)
- The one-time `yt-token` workflow prints the YouTube refresh token in its run log. After the token is saved as the secret `YT_REFRESH_TOKEN`, delete that run (Actions -> the run -> "..." -> Delete workflow run). Do this BEFORE the repo is ever made public; old logs would otherwise be readable.
- No token is ever committed to the repo. Meta: the Page token is derived at run time from the secret `META_USER_TOKEN` (long-lived, expires 20 Feb 2027, renew before then).
