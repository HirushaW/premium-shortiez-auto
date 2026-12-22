# Daily Shorts run (check of old bookings)

Schedule: `5 8 * * *` (UTC). Runs in the thread "Produce and schedule daily Shorts".

Exact copy.

## Prompt

Daily check run, recurring 08:05 UTC. Do NOT re-arm; this is a cron task. The cloud pipeline (repo HirushaW/premium-shortiez-auto) now writes, renders, books and answers comments, so this task does NOT book new Shorts in slots the cloud pipeline fills (Facebook after 26 Dec, Instagram after 30 Dec, YouTube from 2 Jan) and does NOT reply to comments. Do not delete or change existing bookings. Steps: (1) `python3 /mnt/project-files/pipeline/ops/ledger.py log "check run start"`. (2) Verify the already-booked posts due since the last run were actually sent: Facebook via Buffer get_post/list_posts (ids in /mnt/project-files/videos/SCHEDULE.md and ledger.json), Instagram and YouTube via vidIQ vidiq_social_post_status; report any error or missed post to Hirusha with the exact message, and fix only by re-posting that same booking if clearly safe. (3) Retest Buffer upload only if a Facebook post errored. (4) Append a short line to SCHEDULE.md and `ledger.py log "check run end: ..."`. Stay silent unless something failed or input is truly needed.
