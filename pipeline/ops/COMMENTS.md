# Comment agent (added 21 Dec 2026)
Goal: reply to / like comments on YouTube, Instagram, Facebook (Page identity only). Free tools only. TikTok excluded.

## Feasibility (checked 21 Dec)
- Everygen read_new_comments: needs paid plan, read-only anyway. NOT used.
- vidIQ: vidiq_video_comments (5 credits) + vidiq_reply_to_comment (1 credit) work for YouTube, but free credits are ~2 until 29 Dec reset. Use only when credits >= 6.
- Likes/hearts and IG/FB replies: only via Chrome (Hirusha signed in; no passwords). Reading IG comments via vidIQ costs 5 credits, so use browser.
- Default route (free): Chrome. YouTube Studio > Comments (studio.youtube.com/channel/UCnUDjkboQDXLe53kORkDP2A/comments/inbox), Instagram post page / Meta Business Suite inbox, Facebook Page (act as the Page only).

## Run (inside the Daily growth routine, step E; skip silently if Chrome unreachable)
1. `python3 comments.py budget`
2. Collect new comments per platform (last 3 days) into JSON [{platform,post,id,author,text,likes,byOwner}]; id = comment id/permalink.
3. `python3 comments.py triage < items.json` -> action per item: reply / like / skip / flag.
4. For each `reply`: write a 3-30 word reply in brand voice (below), `comments.py vet <platform> "<reply>"` must print OK, post it, wait 20-60 s, then `comments.py record <platform> <id> reply "<text>"`. For `like`: click heart/like, record `like`. skip/flag: record `skip` (flag: mention in daily summary only, never answer, never hide/delete).
5. Stop at the caps in `budget` (YT 15 replies/day, IG 10, FB 10; max 8 replies per platform per run). Likes 40/platform/day.

## Voice
Curious, warm, plain, short. Add one tiny fact or a nod to the Short's topic. No "thanks for watching", no subscribe/follow asks, no links, no promises (no "part 2 soon"), no personal info, no politics/religion/kids/health advice. Max one emoji, no em dashes, vary openings (vet enforces). Questions: answer in one or two sentences only if sure of the fact; if unsure reply "Good one, still digging into that" or like only. Negative/abusive: ignore. Scam/link/sensitive: flag, never reply.
Disclosure: replies are written by the channel's assistant; never claim to be a human with a personal life or deny being automated if sincerely asked.

## Tested 21 Dec (Browser 1, signed in)
- Best free route: Meta Business Suite inbox (business.facebook.com/latest/inbox/facebook and /instagram), acts as Premium Shortiez. Facebook comments tab lists posts with comments; open one, `find` the "Reply as Premium Shortiez" box, click, type, Enter. Works.
- YouTube Studio comments inbox (filter Unresponded) read fine: 0 pending. Browser 2 is NOT signed in; use Browser 1.
- Instagram comments tab in Business Suite empty: IG account is not linked to the Page yet (Hirusha's pending task), so IG replies must wait for linking or use instagram.com directly.
- First live reply: Facebook, gravity post, 21 Dec.
