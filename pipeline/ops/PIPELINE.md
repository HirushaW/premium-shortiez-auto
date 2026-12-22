# Premium Shortiez pipeline: spec + daily runbook (v1, 20 Dec 2026)

Platforms: YouTube (vidIQ), Instagram (vidIQ), Facebook (Buffer). FREE plans only. No TikTok, no business/sci-fi, no chemistry/politics/kids.

## Stages and who does them
| # | Stage | Tool | Automated by |
|---|---|---|---|
| 1 | Ideas | viral-log.md formulas F1-F7, `ledger.py plan` says how many are needed | agent (judgement) |
| 2 | Script/spec + meta | `specs_wNN.py` + `meta_wNN.py` (copy meta_w11.py pattern; facts + sources checked) | agent |
| 3 | Render | `render_queue.sh <ids>` = build.py -> thumbs.py -> cover_frame.py -> QC (idempotent, resumable, one instance) | script |
| 4 | QC gate | `ledger.py qc <id>`: bright frame 0 (luma>=100 at first real frame), cover newer than video, thumb, meta, AI-voice disclosure, 20-60 s, blocked series, baked-in-label pictures | script |
| 5 | Pre-book check | `ledger.py check <id> <platform> <iso>`: not already booked, 21-day topic repeat, QC | script |
| 6 | Upload + schedule | vidIQ `vidiq_video_upload` localFile + `gcs_put.sh`, then `vidiq_social_post_*` (YT public cat 27, IG reel); Facebook via Buffer `upload_asset` (blocked since 13 Dec) | agent (MCP calls) |
| 7 | Record | `ledger.py book <platform> <id> <iso> <postId> [uploadId]` immediately after EACH booking, then one line in SCHEDULE.md | agent |
| 8 | Performance | Buffer metrics (YT/FB), vidIQ free analytics, IG grid, viral-log.md; handled by "Daily growth routine" (19:41 SL) | existing task |

State lives in `ops/ledger.json` (bookings, run log), `ops/slots.json` (slots, rules), `ops/render.status`.
Slots: YouTube 1/day 00:00Z (vidIQ allows 3 uploads/day, resets 08:00Z, so book 3 days per run), Instagram 5/day (05:30, 09:30, 13:30, 17:30, 21:30 SL), Facebook 2/day (15:00Z, 19:00Z; Buffer cap 10).

## Robustness rules (why the chain broke before)
1. The daily task is now a RECURRING cron task (08:05 UTC), not a one-shot that each run must re-arm. A run cut off mid-way can no longer stop tomorrow's run.
2. Every run still begins with `ledger.py log "run start"` and ends with `ledger.py log "run end: ..."`; a missing "run end" tells the next run the last one was cut off.
3. Everything is idempotent: `plan` recomputes open slots from the ledger; `book` is keyed on platform+id; `render_queue.sh` skips finished Shorts; `check` refuses double booking.
4. Book first, write notes second: record each booking in the ledger right after the vidIQ/Buffer call returns.
5. Render before booking, in the background (`nohup render_queue.sh ... &`), and never wait on it longer than the run needs.

## Daily run (08:05 UTC), in order
1. `python3 /mnt/project-files/pipeline/ops/ledger.py log "run start"`; read the tail of ledger run log (was there a "run end"?).
2. `ledger.py plan` -> JSON: per platform `open_slots`, `ready_unbooked_new`, `ready_legacy_verify_first`, `needs_rerender_or_fix`, and `write_new_shorts`.
3. Render: queue every `needs_rerender_or_fix` id that fills an open slot plus any new specs: `nohup render_queue.sh id1 id2 ... > /dev/null 2>&1 &`. Exit code 2 = render environment missing (see below).
4. If `write_new_shorts` > 0: write specs_wNN/meta_wNN for that many Shorts (formula-weighted: WI 35%, HU 25%, FS 30%, OTD 10%), run `python3 specs_wNN.py; python3 meta_wNN.py`, then queue them.
5. For each open slot, take a candidate, run `ledger.py check <id> <platform> <iso>`. On OK: upload and schedule it; `ledger.py book ...`. A "legacy" candidate must first be grepped in SCHEDULE.md for that platform.
6. Buffer test once per run (`upload_asset`); if it works, book Facebook slots (2/day) and note it.
7. Comments: follow COMMENTS.md (Chrome route, `comments.py` guardrails; skip silently if Chrome is unreachable).
8. `ledger.py log "run end: <what was booked, what remains>"`; append the same to SCHEDULE.md; update memory only if something non-obvious changed.
Silent unless a login/permission truly needs Hirusha.

## Render environment
build.py needs `$PS_WORK/pc` (paper-collage Remotion engine, `npm install` done) and `$PS_WORK/tts` (Kokoro onnx model + voices.bin). These live on the persistent run session's disk (scratchpad), not in /mnt/project-files. If they are gone, `render_queue.sh` exits 2: rebuild them from the paper-collage-video skill template and the kokoro-onnx release files, then re-run. (Not yet automated; see "Remaining manual".)

## Remaining manual / not automatable
- vidIQ and Buffer are MCP tools: only a Claude session can call them, so upload+scheduling is an agent step, not a cron script.
- Facebook: Buffer media upload still fails ("requires additional permissions"); Hirusha must reconnect Buffer with media permission. No other free route exists (vidIQ has no Facebook account).
- Render environment is not persisted; rebuild if the session disk is lost.
- Topic ideas and fact-checked scripts need judgement; the ledger only enforces the rules.
- Hirusha: link Instagram to the Facebook Page, verify Google recovery email, monetisation gates (YouTube 1,000 subs).
