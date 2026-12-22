# Premium Shortiez posting ledger (times are Sri Lanka, UTC+5:30)

| When | Video | YouTube | TikTok | Facebook | Instagram |
|---|---|---|---|---|---|
| 1 Dec 00:30 | l01 7 Mysteries Finally Solved (long, 9:24) | Buffer ✓ (thumbnail to set once vidIQ verified) | | | |
| 1 Dec 05:30 | s01 Sailing stones (Short) | Buffer ✓ | Buffer ✓ | Buffer reel ✓ | pending connection |
| 2 Dec 05:30 | s02 Earth stops spinning (Short) | Buffer ✓ | Buffer ✓ | Buffer reel ✓ | pending |
| 3 Dec 05:30 | s03 Blockbuster vs Netflix (Short) | Buffer ✓ | Buffer ✓ | Buffer reel ✓ | pending |
| 4 Dec 00:30 | l02 The Mary Celeste (long, 10:09) | Buffer ✓ (thumbnail to set once vidIQ verified) | | | |
| 4 Dec 05:30 | s04 Mary Celeste, on this day (Short) | Buffer ✓ | Buffer ✓ | Buffer reel ✓ | pending |
| 5 Dec 05:30 | s05 A day in ancient Rome (Short) | Buffer ✓ | Buffer ✓ | Buffer reel ✓ | pending |
| 6 Dec 05:30 | s06 Halifax 1917 (Short) | Buffer ✓ | Buffer ✓ | Buffer reel ✓ | pending |
| 7 Dec 05:30 | s07 What if the Sun vanished (Short) | Buffer ✓ | Buffer ✓ | Buffer reel ✓ | pending |

vidIQ upload IDs (refresh signed URLs with vidiq_video_upload {uploadId}): s01 be38f6ae-1257-44aa-89d7-f59b045ca98c, s02 2171b465-ab19-4ed4-acdb-9ccfb7a2fc1c, s03 883f0b53-a246-4a04-b37c-51d9efe52298, s04 4cda4d94-c3e3-4169-a689-74437f18a3ab, s05 9df17131-4e53-4959-8f8f-623e50a52d82, s06 ebb81403-9e76-44c7-8df2-bdaaa09e8567, s07 53423628-e00c-4568-a417-9a43fd5b158f, l01 99e94474-48a9-4101-a34c-b7803e9add42 (upload.mp4, crf 23), l02 4a06a736-51d3-4a4c-9a93-2f02201e805b (upload.mp4)
Buffer free cap: 10 scheduled posts per channel.

## Shorts-only plan (from 30 Nov 2026)
Hirusha switched to Shorts only. The two finished long videos stay scheduled; no more long videos. Target: 3 Shorts a day per platform now, rising toward 5 and then up to 10 as the channel shows no spam or reused-content flags.
Buffer limit found: YouTube accepts at most 2 scheduled posts per day through Buffer, so YouTube gets 2 a day; TikTok and Facebook get 3.

| When | Short | YouTube | TikTok | Facebook |
|---|---|---|---|---|
| 1 Dec 21:30 | s08 The Last Signal | (YouTube day full) | Buffer ✓ | Buffer reel ✓ |
| 2 Dec 13:30 | s09 Kodak | later | Buffer ✓ | Buffer reel ✓ |
| 3 Dec 13:30 | s10 Gravity off | later | Buffer ✓ | Buffer reel ✓ |

Shorts upload IDs: s08 15f4a4e8-a426-46ad-8339-f4a38ef406df, s09 cf7eff0e-ff11-4986-81c3-981740332c06, s10 c1c8f2f6-3a65-4a02-8e8a-d476fc984ec6
Full plan for s08–s27 with times: pipeline/meta_shorts.py (PLAN).

## Instagram Reels (via vidIQ, scheduled 30 Nov)
| Short | SL time | vidIQ postId |
|---|---|---|
| s01 | 1 Dec 05:30 | d62ee955-2058-403d-8027-fef1f44bc59e |
| s02 | 2 Dec 05:30 | 7a5cd377-e4e9-493e-aa3d-f0ea064b92f0 |
| s03 | 3 Dec 05:30 | 5b2cc684-f70f-44cf-ab9f-791358a4b840 |
| s04 | 4 Dec 05:30 | f554aed4-635b-472f-be94-a92d43a18f8a |
| s05 | 5 Dec 05:30 | 7f50cd5b-6003-4b39-983f-adbeff7b65f8 |
| s06 | 6 Dec 05:30 | 257674f8-38cf-4a02-8995-a0648ff45982 |
| s07 | 7 Dec 05:30 | fc1624ce-1a2c-4062-b19a-baf1c0ada2ba |
| s08 | 1 Dec 21:30 | 8f502157-761a-4e5b-b824-07b603a8b324 |
| s09 | 2 Dec 13:30 | 95fe1c90-965a-4304-8f02-ceafe04d4a37 |
| s10 | 3 Dec 13:30 | a9251388-575d-45db-84a2-ac64cef24cbf |

YouTube via vidIQ direct: s09 2 Dec 13:30 (postId 1b7257fc-034d-4a29-8179-3da817906715). vidIQ free = 3 YT uploads/day (resets 08:00 UTC); Buffer = 2 YT/day. Total 5 YT Shorts/day.

## Fixes and additions (30 Nov, ~10:00 UTC)
- Renderer bug: History Unboxed strips (Rozha One font) ran off the right edge. build.py now sizes strips per font and keeps them inside the frame.
- s05 re-rendered and swapped on all 4 platforms (new vidIQ upload 2a407590-2461-4b0a-91b1-2e176337850b; Buffer YT/TT/FB posts edited; IG draft 7f50cd5b re-published). s12 re-rendered.
- YouTube via vidIQ: s08 1 Dec 21:30 (postId af8756da-58f3-4d5d-9d93-cb099c00eb25), s10 3 Dec 13:30 (postId 7287a4af-522d-42b0-a5a0-39349e1505c9). vidIQ YT quota used up for 30 Nov PT; resets 1 Dec 08:00 UTC.
- Buffer queues full: TikTok 10/10, Facebook 10/10, YouTube 9/10. Add more only as posts go out; Buffer video links last ~7 days, so schedule within 6 days.
- s28–s45 written and fact-checked (specs_w4.py, meta_w4.py), covers made, renders queued (queue7). Plan: 10–16 Dec.

## 30 Nov 11:45 UTC check-in
- Container restarted at ~11:30 and killed the render queue at s18. Restarted as queue9 (s18–s27, s11, s28–s45), then s15 is re-rendered (queue10) because "MONSTER?" touched the edge.
- Reviewed and approved: s12 v2, s13, s14, s16, s17.
- vidIQ uploads: s12 527778e9-79e0-4009-855e-74c4dafcb797, s13 a88ee794-afb2-4e8d-88ea-a19ade186339, s14 8883cc68-98ca-4aac-84cc-dcaa9ad1a3ac, s16 ebcf361f-bc8b-4072-ba71-bb856e8907ce, s17 e0de8eab-3dd4-4abd-a324-a10ac9c4db42
- Instagram scheduled: s16 4 Dec 13:30 (e303cc5e), s12 4 Dec 21:30 (ff73e147), s17 6 Dec 13:30 (f2e1ab0a), s14 6 Dec 21:30 (25be51ec), s13 8 Dec 13:30 (4bcaf05e).
- Still to do for these: YouTube (vidIQ 3/day from 1 Dec 08:00 UTC), TikTok + Facebook (Buffer, as queue slots free up).

## 30 Nov 14:00 UTC check-in
- Container restarted again and killed the render after s18. Background renders only survive while the session is active, so renders now run as a tracked background job (queue11: s19–s27, s11, s15 v2, s28–s45).
- s18 approved; vidIQ upload e8b01caa-c45b-46cd-83d8-b49b7df8b4c5; Instagram 3 Dec 21:30 (1cafb666).

## Instagram s11, s15, s19 to s41 scheduled (30 Nov ~15:35 UTC)

All via vidIQ, times Sri Lanka. Upload ids double as library ids for YouTube/other platforms.

| Short | vidIQ upload id | IG post id | IG time |
|---|---|---|---|
| s11-zodiac-340 | c17eef93-bb34-4874-9a9d-64f2f5a10c80 | db5be4b9 | 5 Dec 13:30 |
| s15-the-bloop | a7e32af3-dd34-4d44-adf7-e508345a38a9 | bdc172e4 | 2 Dec 21:30 |
| s19-otzi-murder | 19977606-e624-4b3d-b97f-e66c42815046 | 719b5455 | 7 Dec 13:30 |
| s20-endurance-found | d661f85d-554e-4484-a13b-3325ae337708 | 9d5f8008 | 8 Dec 21:30 |
| s21-celeste-warm-tea | 3a802dae-28f4-45f0-b5a6-0e7d31186bf7 | c8acb510 | 8 Dec 05:30 |
| s22-celeste-answer | 2f806aa1-ae11-4ca3-bc56-409a42a0a43e | 72b7aef3 | 9 Dec 21:30 |
| s23-oceans-to-poles | c236e46e-c81a-461d-a743-47e87bcf9601 | f0ae3b89 | 5 Dec 21:30 |
| s24-days-19-hours | e50f323a-0e24-4361-a06b-d646f039f345 | f3292e18 | 9 Dec 13:30 |
| s25-blockbuster-late-fees | d1471fe0-990f-437d-96b8-a7b0490a5ce3 | 25a1419e | 7 Dec 21:30 |
| s26-last-blockbuster | 6bfb57b1-e6e9-47fc-9bab-ce033852289e | 4c10c53c | 9 Dec 05:30 |
| s27-celeste-ending | ec8cbb54-40fa-40b7-8d50-ce8577e30727 | 1e393e7d | 10 Dec 05:30 |
| s28-tunguska | 8f0e8747-06f2-4891-a8d2-61734f2ddf4e | f48b8412 | 10 Dec 13:30 |
| s29-dyatlov-pass | 4211382d-a03c-4316-996a-eeb6fb45d214 | 0cd83d26 | 11 Dec 21:30 |
| s30-emu-war | d2e4c01e-c30f-4bf6-8f3e-1acd6cf0eb78 | 7654ddef | 13 Dec 05:30 |
| s31-pompeii-date | 13b14e88-5d61-4f73-99ef-209cb68233d6 | d45a341d | 15 Dec 21:30 |
| s32-nintendo-cards | 265cefc3-7089-4506-bf90-ccb24684f1ed | 409d263e | 10 Dec 21:30 |
| s33-excite-google | 66c38841-375b-4af7-9245-4352e8d87887 | 66e748b3 | 12 Dec 05:30 |
| s34-instagram-13 | fbe1c5fc-8c57-4306-bf29-3b6b9995fdcb | 781ece01 | 13 Dec 13:30 |
| s35-moon-vanished | afc09193-16a5-4923-9a48-ad55f14fe09d | 8e2bb39e | 11 Dec 13:30 |
| s36-earth-tunnel | 290b6a30-0e91-491b-8ecf-46c62469dc7e | e4fdcabc | 14 Dec 05:30 |
| s37-sun-black-hole | b90d5d05-b5ce-422c-9026-5a918a1f665f | 069ecd29 | 12 Dec 21:30 |
| s38-wow-signal | 7768273f-b8af-4f7a-9392-cd9c350f1e41 | 63da609c | 13 Dec 21:30 |
| s39-cleopatra-time | c94fe7ca-cf5d-4f8f-a983-cf2b7939c328 | 0143bdfd | 11 Dec 05:30 |
| s40-oxford-aztecs | c2954076-2622-42f2-a96b-4de3813ff759 | 534d09ca | 14 Dec 13:30 |
| s41-stonehenge-scotland | 97f045f4-0e1a-478c-ab74-80bb54c6925a | 3c5a6819 | 12 Dec 13:30 |
| s42-shortest-war | 6da546ca-9eb3-49e6-b387-8973b2a0d8a3 | 2a7c3d1e | 15 Dec 05:30 |
| s43-andromeda | 45babcbc-94a3-4e67-99d8-72b7ecdbf786 | bba5a98e | 15 Dec 13:30 |
| s44-scifi-lighthouse | 9183c991-83cd-47b5-8130-6b9d86677111 | a91014d6 | 16 Dec 05:30 |
| s45-samsung-fish | 393d02d5-26dd-48ee-9026-efc22568d6fd | 95025321 | 14 Dec 21:30 |

Note (30 Nov 16:40 UTC): s44 first render clipped Caveat words at the right edge. build.py FONT_K Caveat raised 0.42 -> 0.54 and s44 re-rendered before upload. s08 (same look) checked: all words fit.

## 4 Dec 00:10 UTC check (after 3-day pause)
- Found: YouTube only had Buffer 1/day since 1 Dec (s08–s10 went out on YouTube 30 Nov, not on 1–3 Dec). TikTok/Facebook had only s05–s07 left. s15 and s18 missed their TikTok/FB/YouTube slots; they will be slotted into 8 Dec.
- YouTube via vidIQ scheduled: s16 4 Dec 13:30 (34fb6054), s12 4 Dec 21:30 (fa5990e8), s11 5 Dec 13:30 (7f687540). Next 3 after 08:00 UTC: s23 5 Dec 21:30, s17 6 Dec 13:30, s14 6 Dec 21:30.
- TikTok + Facebook (Buffer) added: s16 4 Dec 13:30, s12 4 Dec 21:30, s11 5 Dec 13:30, s23 5 Dec 21:30, s17 6 Dec 13:30, s14 6 Dec 21:30, s19 7 Dec 13:30. Both queues now 10/10.
- Instagram unchanged: scheduled through 16 Dec 05:30.

## s46–s63 (written, fact-checked, rendered 4 Dec)
Reviewed all 18; 4 re-rendering (s47, s56, s61, s63) after sticker mismatches (a "DVDs BY MAIL" laptop and an "1865" mill on the wrong stories).
vidIQ upload ids: s46 529c1ee6-7c8d-4fd0-abc8-77307ac4e5dd, s48 54fe30eb-49d9-4805-8dc3-be56df5a8555, s49 9bd9dfa8-7b4f-483b-a40c-27a3bdbe3579, s50 5371243f-2763-4c5a-8f3e-77e5ce063754, s51 52e89763-a9f8-44a9-9869-7bf17a8da6db, s52 7232a945-dbee-4a5b-afe7-aed38211bef1, s53 3a955e3f-9d83-457f-9c79-1b68a1fb775e, s54 8a36b140-d9ec-4931-a1b8-56ceadc7f14a, s55 caaa952f-5d08-4a7e-a48c-68c7f019e359, s57 5c6ebd42-84ef-4acb-8eab-0ce53c2e856a, s58 e6033abb-19c7-4371-bfee-e52df9b33748, s59 397f4c0c-42ec-44d2-86f8-a1a5c059f203, s60 b8b94cbb-9ff5-4437-8f14-c02c7d90aaad, s62 de3d2896-5957-48bb-8b2c-6a95dec395ef
Instagram scheduled (extra 09:30/17:30 slots, meta 'when'): s49 8 Dec 09:30, s46 8 Dec 17:30, s48 9 Dec 17:30, s50 10 Dec 09:30, s53 10 Dec 17:30, s51 11 Dec 09:30, s52 11 Dec 17:30, s55 12 Dec 09:30, s58 12 Dec 17:30, s57 13 Dec 17:30, s59 14 Dec 09:30, s62 14 Dec 17:30, s60 15 Dec 17:30, s54 16 Dec 17:30. Pending after re-render: s47 9 Dec 09:30, s56 13 Dec 09:30, s61 15 Dec 09:30, s63 16 Dec 09:30.
- Re-rendered and approved: s47 f651b0e9-8c87-40c5-b2fa-813a4cb5de4a, s56 86aac195-2157-4150-ae5a-efdcf0c0a1b4, s61 5043b5b2-678b-4ffc-8544-9fb91f6054fc, s63 71bb849f-0126-4b57-ad29-05334f693786. Instagram scheduled: s47 9 Dec 09:30, s56 13 Dec 09:30, s61 15 Dec 09:30, s63 16 Dec 09:30. Instagram now 5/day 8–16 Dec (all 18 extra slots filled).
- s46–s63 still to go on YouTube/TikTok/Facebook (from 8 Dec, 5/day, as quotas and Buffer slots allow).

## s64–s81 (written, rendered, checked 4 Dec 2026 UTC)
Instagram (Sri Lanka time), scheduled via vidIQ: 16 Dec 13:30 s64, 21:30 s66; 17 Dec 05:30 s67, 09:30 s65, 13:30 s70, 17:30 s71, 21:30 s72;
18 Dec 05:30 s69, 09:30 s74, 13:30 s75, 17:30 s76, 21:30 s73; 19 Dec 05:30 s78, 09:30 s79, 13:30 s81, 17:30 s77, 21:30 s68; 20 Dec 05:30 s80.
vidIQ upload ids: s64 04a92321-7e88-48e6-99ee-21f280c5722d, s65 2b816718-78f5-4f08-8360-08b7dc1ead9d, s66 cf435ffd-56dc-45a6-b615-b61d824c667e,
s67 83b1a16d-58f8-44ee-b9aa-de92097f7394, s68 5a8b428a-bd35-43d8-8d9d-d20de517b157, s70 d6b1d4bc-e743-4b63-a533-f01b3a55af8d,
s71 201c14df-2931-4704-9174-295e0aad5d95, s72 886a949f-ad5c-4eef-92e6-900934e1948e, s73 c6270a4e-0bb3-4b39-a8ee-0cd963a05b91,
s74 4da8156a-6792-4bc5-bc68-6b61f7f99313, s75 30b3d831-7329-43fd-8586-0ee8d1ffadb4, s76 d6b3acb3-c387-4ceb-a5ca-b7d145f4fd27,
s77 757d2303-5205-4c1b-aa01-7d7ffb938a68, s78 96ec81b3-add2-4841-a13c-6cc9413ea661, s80 2fbbce64-bcd9-48ee-b262-feaffac44f7e,
s81 22d56d26-caae-4fa4-9fbc-abed7b0b53ed.
Note: the stopwatch sticker shows "38 MIN"; don't use it unless the story is about 38 minutes.
s69 ba453990-9f91-46ff-b780-3dd888fac4f2, s79 6dc51e27-d8ee-4654-bad5-e4fdb3e24269 (re-rendered without the stopwatch sticker). All 18 scheduled on Instagram.

## 4 Dec 08:05 UTC daily run
- YouTube via vidIQ (public, cat 27): s23 5 Dec 16:00Z (08581c74), s17 6 Dec 08:00Z (9311dc5c), s14 6 Dec 16:00Z (cfff196d). Quota used; resets 5 Dec 08:00Z.
- YouTube via Buffer: s21 8 Dec 05:30 SL, s15 8 Dec 09:30, s26 9 Dec 05:30, s24 9 Dec 09:30 (URLs valid to ~11 Dec).
- TikTok/Facebook Buffer queues still 10/10 (through 7 Dec 08:00Z); no free slots yet.
- YouTube plan: 7 Dec 13:30 s19, 21:30 s25; 8 Dec 13:30 s13, 17:30 s18, 21:30 s20 (vidIQ, next two daily runs).

## s82–s99 (batch 7) — uploaded 4 Dec, Instagram scheduled 20–23 Dec
Instagram scheduled via vidIQ (all 18 status=scheduled). Last IG post: s96 23 Dec 17:30. IG needs content from 23 Dec 21:30.
| Short | vidIQ upload id | IG time (+05:30) |
|---|---|---|
| s82-neutron-spoon | 3062cd08-57b9-4a16-8731-e9e2cca32af6 | 2026-12-20 09:30 |
| s83-apple-wayne | 619391eb-1481-4981-8fbb-e67b3e9c2f7a | 2026-12-20 13:30 |
| s84-tallest-3800 | 8f478537-94fa-4410-8137-037b4e654062 | 2026-12-21 13:30 |
| s85-iss-day | 367f78ac-b899-44eb-bf88-15b746896d9b | 2026-12-21 05:30 |
| s86-hollywoodland | 936bc195-f855-4a9e-b445-e273f8bd2623 | 2026-12-21 09:30 |
| s87-hannibal-elephants | 3ca3a190-1cf0-4a94-8da5-117aed92dac1 | 2026-12-20 17:30 |
| s88-walk-around-earth | d9e531c9-3b00-4a9f-809c-7850126a17bb | 2026-12-21 21:30 |
| s89-google-backrub | 0bafd0ba-1d63-486b-8231-409ad2f830e3 | 2026-12-22 05:30 |
| s90-alexandria-decline | e90fdd53-2239-48b6-9dec-1e91df7b34ee | 2026-12-22 09:30 |
| s91-kola-hole | 9437e1a8-f139-44f4-bae0-9f6d4f9a717a | 2026-12-22 13:30 |
| s92-sony-rice-cooker | 66b6a36a-c078-4483-afd2-1680adef29e5 | 2026-12-22 17:30 |
| s93-earl-sandwich | 95064335-8744-4368-ba98-80f9955b8f4e | 2026-12-23 09:30 |
| s94-saturn-float | cc0bbac2-664d-421b-ac27-6b2f97c4f0c0 | 2026-12-23 05:30 |
| s95-hp-garage | f82cff1b-244e-4175-91a0-51b40835f0c0 | 2026-12-23 13:30 |
| s96-big-ben-bell | ab76e1df-d832-4f60-8123-73621f78a993 | 2026-12-23 17:30 |
| s97-pharos-found | bba12f71-b94f-48fe-a351-afb121efc841 | 2026-12-20 21:30 |
| s98-tut-tomb | 5282a479-b184-4b4a-a135-295114116fab | 2026-12-21 17:30 |
| s99-scifi-europa | 79344148-c4a7-4075-bb92-37d65c29418c | 2026-12-22 21:30 |

## Full re-check, 4 Dec 13:25 UTC (Hirusha asked to recheck and reschedule everything)
- Instagram (vidIQ): 89 posts scheduled, 4 Dec 21:30 to 23 Dec 17:30 Sri Lanka time, no failures, no duplicates, no gaps (3/day to 7 Dec, 5/day 8-23 Dec).
- YouTube: 3/day booked to 6 Dec (vidIQ private+publishAt and Buffer). 7 Dec: s07 05:30 + s19 13:30 (Buffer, added now). 8 Dec: s21, s15; 9 Dec: s26, s24 (Buffer).
- TikTok/Facebook (Buffer): 10/10 each, through 7 Dec 13:30, files and captions match.
- Fixed: s07 video link (7 Dec) was expiring 27 min after post time; refreshed on FB, TikTok and YouTube posts.
- Next daily run (5 Dec 08:05 UTC) vidIQ YouTube: s25 7 Dec 21:30, s13 8 Dec 13:30, s18 8 Dec 17:30 (s19 now on Buffer). Then s20 8 Dec 21:30 on 6 Dec run.

## 4 Dec 15:15 UTC — growth fix (see memory higgs-growth-strategy)
- TikTok gets 0 views on every post (account-level spam filter). TikTok now 1/day only, at 00:00 UTC: Rome day 5 Dec, Halifax 6 Dec, Sun 7 Dec. Moved to Buffer DRAFTS (not deleted): legion 4 Dec 16:00, Zodiac 5 Dec 08:00, oceans 5 Dec 16:00, rogue wave 6 Dec 08:00, Nokia 6 Dec 16:00, Otzi 7 Dec 08:00. Daily run: do NOT top TikTok back up past 1/day until TikTok posts show views.
- Facebook + TikTok captions rewritten (hook + question). New Shorts: avoid the 08:00 UTC slot; prefer 23:30–01:00, 14:00–16:00, 18:00–20:00 UTC.
- build.py: hook_mode on for 9:16 (voice + hook text on frame 1, faster, short tail). Drop the "Follow Premium Shortiez" closing station from new specs.

## Memes and trend reels (memes thread, 4 Dec 20:05 UTC) — files in /mnt/project-files/memes/<id>/reel.mp4
Slot used: 19:30 Sri Lanka (14:00Z), kept clear of the Shorts slots. vidIQ URLs expire ~11 Dec 20:00Z.
| Meme | vidIQ upload id | Instagram (vidIQ) | TikTok (Buffer) | Facebook (Buffer) | YouTube (Buffer) |
|---|---|---|---|---|---|
| m01 Voyager reply meme | 0f320019-bc96-4a66-8845-e3c522ea8e6d | 5 Dec | draft | 5 Dec | - |
| m03 GTA VI vs pyramid | c1b3d153-d4cb-4bed-976c-b66c9ec708f4 | 6 Dec | - | - | - |
| m02 Older than you think | 80cfb614-9fb9-4f2e-a7c0-d010902e9d88 | 7 Dec | draft | - | - |
| m04 Voyager 2026 Wrapped | c2f3f636-f777-409c-a6e0-1fe6e796862d | 8 Dec | - | - | - |
| m05 Animals in space | 176b59c9-ecc2-43a0-af03-56b50113f8d0 | 9 Dec | - | - | 9 Dec |
| m06 Geminids guide | a3632f45-7d85-4b1b-97b4-9789cd03041e | 11 Dec | draft | - | - |
| m07 Dunesday poll | 82829e96-715f-4aeb-aa7e-d976f6dad831 | 15 Dec | - | - | - |
TikTok meme posts are Buffer drafts (TikTok held at 1/day per growth rules); schedule them once TikTok views recover. Video links expire ~11 Dec, refresh with vidiq_video_upload uploadId.

## 5 Dec 08:05 UTC daily run
- YouTube via vidIQ (private until publishAt, cat 27): s25 7 Dec 16:00Z (QH_poGijYPQ), s13 8 Dec 14:30Z (gWzr0KzYKwM), s18 10 Dec 00:00Z (itMI2EonLH8). Times moved off 08:00/12:00Z per growth rules; YouTube held at 3/day (long-range plan).
- YouTube now: 7 Dec s07, s19, s25; 8 Dec s21, s15, s13; 9 Dec s26, s24, m05; 10 Dec s18.
- Facebook (Buffer, 10/10): + s25 8 Dec 00:30Z, s21 8 Dec 14:30Z, s15 9 Dec 00:30Z (hook+question captions, links valid to ~12 Dec).
- TikTok (Buffer, 1/day 00:00Z): + s25 8 Dec 00:00Z.
- Next run 6 Dec: s20, s22, s27 on YouTube; then write s100+ batch for Instagram 23–31 Dec.

## 11 Dec 00:10 UTC catch-up run (daily runs stopped after 5 Dec; nothing scheduled 6–10 Dec run)
- Checked: everything queued for 6–10 Dec went out (Buffer 0 errors; vidIQ all completed). Buffer queues were empty; Instagram fine to 23 Dec.
- YouTube via vidIQ (private until publishAt): s20 11 Dec 14:30Z (21ea5d29), s22 11 Dec 18:30Z (08954a46), s28 12 Dec 00:00Z (06ca9336). vidIQ quota resets 08:00Z daily.
- YouTube via Buffer (2/day, 14:30Z + 18:00Z): 12 Dec s29, s30; 13 Dec s31, s32; 14 Dec s33, s27; 15 Dec s34, s35. Daily run adds 1/day via vidIQ at 00:00Z to keep 3/day.
- Facebook (Buffer, 10/10): s20 11 Dec 14:30Z; s28 12 Dec 00:30; s13 12 Dec 14:30; s22 13 Dec 00:30; s30 13 Dec 14:30; s18 14 Dec 00:30; s24 14 Dec 14:30; s29 15 Dec 00:30; s26 15 Dec 14:30; s27 16 Dec 00:30.
- TikTok (Buffer, 1/day 00:00Z): s20 12 Dec, s28 13, s30 14, s29 15, s22 16 Dec.
- All video links expire ~18 Dec 00:45Z (refresh with vidiq_video_upload uploadId before re-using).
- Buffer upload_asset now fails ("connector requires additional permissions"); video {url} in create_post still works.
- Next unused for YouTube: s36+. FB/TikTok next: s31–s35 then s36+.

## 11 Dec 08:05 UTC daily run
- Next daily run set first: 12 Dec 08:05Z.
- Checked: no failed vidIQ YouTube uploads.
- YouTube via vidIQ (private until publishAt): s36 13 Dec 00:00Z (1357a972), s37 14 Dec 00:00Z (8a1643a9), s38 15 Dec 00:00Z (deb670f8). YouTube now 3/day 12–15 Dec. Next unused for YouTube: s39.
- New batch s100–s109 written (pipeline/specs_w8.py, meta_w8.py; 7 stations, hook on frame 1, no follow outro, ending loops to the hook). Instagram plan: s105 23 Dec 21:30; s107, s103, s106, s104, s100 on 24 Dec; s108, s109, s102, s101 25 Dec 05:30–17:30 (Sri Lanka). Rendering (queue15.log).

### 11 Dec 09:55 UTC: s100–s109 on Instagram (vidIQ, all status scheduled)
| Short | upload id | IG time (SL) | UTC | postId |
|---|---|---|---|---|
| s105 everest-trench | 3dc287a4-637f-4a24-a032-06254587fcd2 | 23 Dec 21:30 | 23 Dec 16:00 | 02fe0a56 |
| s107 lego-near-bankrupt | 9d2b7c10-794b-46c2-a0f3-81f9056e3442 | 24 Dec 05:30 | 24 Dec 00:00 | 91c8833d |
| s103 mars-no-suit | df168ff9-b63c-4050-9b61-5aa0da4b6395 | 24 Dec 09:30 | 24 Dec 04:00 | 911550f7 |
| s106 pisa-lean | e04c8c84-302b-420d-b378-4d097ef69936 | 24 Dec 13:30 | 24 Dec 08:00 | 5f381460 |
| s104 light-speed | 8683bdd5-1814-4f0e-8f33-d007ba2b617b | 24 Dec 17:30 | 24 Dec 12:00 | e6e2fc22 |
| s100 apollo8-earthrise | 78c32fed-cad9-4716-85f2-2c309ae37a6e | 24 Dec 21:30 | 24 Dec 16:00 | 3f7ded0b |
| s108 pantheon-dome | 3c4ecc3a-14a8-4440-bbe3-ec28ec4a6c34 | 25 Dec 05:30 | 25 Dec 00:00 | 6fa8bbd8 |
| s109 drive-to-sun | c8afc2eb-8b4e-4a06-b2e1-97acec473a81 | 25 Dec 09:30 | 25 Dec 04:00 | 4b663dba |
| s102 christmas-truce | 2b5c1353-b6f5-4e21-acf1-76503bdd1584 | 25 Dec 13:30 | 25 Dec 08:00 | 1ff14496 |
| s101 webb-launch | 87bfdfc5-c0ab-4949-b102-e1283791043b | 25 Dec 17:30 | 25 Dec 12:00 | 9c3ae6d3 |
Instagram now booked through 25 Dec 17:30 SL. Next: s110+ for 25 Dec 21:30 → 31 Dec (~5/day). s100–s109 also usable on YouTube/FB/TikTok later (seasonal ones best 24–25 Dec).

## 11 Dec reach fix (analysis thread)
- YouTube Buffer -> drafts: Nintendo (13 Dec 18:00Z), Excite/Google (14 Dec 14:30Z), Mary Celeste insurance (14 Dec 18:00Z), Instagram/Burbn (15 Dec 14:30Z). Slots open for non-business Shorts.
- YouTube vidIQ: ABzErZYrHbE Mary Celeste moved 11 Dec 18:30Z -> 8 Jan 00:00Z. FXIzg0S751k retitled "What If You Jumped Into a Hole Through the Earth?".
- Instagram unscheduled to vidIQ drafts (19): Excite, Twitter, Burbn, Samsung, Bubble Wrap, Amazon, Nike, Toyota, Lamborghini, Starbucks, Apple/Wayne, Google, Sony, HP, LEGO, and sci-fi x4 (16 Dec x2, 19 Dec, 22 Dec).

### 11 Dec 12:10 UTC: reach fixes (from reach-analysis thread)
- build.py: bright finished frame 0 (coldOpen). Re-rendering s36–s42, s100–s106, s108, s109.
- Buffer YouTube backfill of freed business slots (re-rendered, new vidIQ uploads):
  s41 Stonehenge 13 Dec 18:00Z (6b1be759…3d70, upload 3c77c470-7ea5-4de3-82b5-cc996ffb750b)
  s39 Cleopatra 14 Dec 14:30Z (6b1be75a…3d71, upload 411f1b3e-0566-4041-9262-d9e0d4c1e49b)
  s42 Shortest war 14 Dec 18:00Z (6b1be75b…55aa, upload 7ac4363c-ee86-417d-a083-1893d14c51a2)
  s40 Oxford/Aztecs 15 Dec 14:30Z (6b1be75b…5aa0, upload f1d5ef30-3338-4c08-a3a0-006ec5dce7d1)
- Instagram: s107 LEGO pulled to vidIQ draft (business). s104 light-speed moved to draft for 8 Jan, s106 Pisa to draft for 3 Jan (repeat of s64/s58 within 21 days). Not yet republished.
- 12:35 UTC: all re-renders done + cover_frame.py run (video_cover.mp4). New vidIQ uploads (cover versions):
  s36 6faaa783-ba33-4f4c-b33d-198cbc004a3c, s37 19f3da9e-1ee0-41fc-ac2d-64ceebadb96d, s38 f5d9edb1-77b2-4e74-9e70-4f2b6ffbe90a,
  s39 bb156d19-666f-4ce0-a4a1-ce37e4abec5c, s40 7ab8c2a5-1e62-4acf-bcc3-649da372de93, s41 c73e4a31-97e9-418e-9357-7a06df7736bd, s42 8887c91d-2bd6-4afa-9347-8d69360d0d6c,
  s100 f9154047-25ab-47e9-a86c-f4964b99e304, s101 e324d929-fd8a-4159-8db0-287f76de5a60, s102 53d96d8f-df1d-45e8-8685-aafdc734571d, s103 7d1eb764-9f2b-45d5-a76e-7f384364b549,
  s104 04ada77c-b7da-4b52-86b7-c3be4966ad9f, s105 faca843b-7923-42ac-b1b7-e15356424bb8, s106 4daa9f25-4569-4a15-b8f3-ac4999ca8f17, s108 92f6442a-2383-4a55-b74f-c1362f74bfb1, s109 0d52cdaa-74f4-489f-8895-c4cd5b2e5830
- Buffer YT s39–s42 now use the cover versions (same times).
- Instagram re-scheduled with cover versions (same times): s105, s103, s100, s108, s109, s102, s101. s104 → 8 Jan 05:30 SL, s106 → 3 Jan 09:30 SL (scheduled). s107 LEGO stays a draft.
- vidIQ YouTube s36–s38 left as is: already uploaded to YouTube (private until publish); thumbnails thread sets their custom thumbnails in Studio. s36/s37/s38 cover versions above are for FB/TikTok later.

## 12 Dec 08:30 UTC: daily run (all cover versions, bright frame 0)
YouTube via vidIQ (public, cat 27):
- 16 Dec 00:00Z s49-bermuda-triangle  post 8ed21047-3565-483c-a985-527c4e062e77  upload 505c89d4-507e-467d-b159-6215ab80d054
- 17 Dec 00:00Z s43-andromeda         post d4a60038-1f6f-48ee-924f-81b4eae3dfcf  upload 9c0e80d7-db29-4046-bfc9-51ab1f2c091a
- 18 Dec 00:00Z s48-napoleon-height   post c72bb471-9ed2-448c-a9df-29e17933936c  upload a00dbb63-6af3-4e6e-8a1c-394dfba82ab4
YouTube via Buffer:
- 16 Dec 14:30Z s52-great-wall-space  6b1d063e6424bceeb206dffc  upload 70a308d5-10b9-48a6-8962-65cdce434a1e
- 16 Dec 18:00Z s46-drive-to-moon     6b1d063e669944ad5fc16fe5  upload ab382d3b-142e-4a3b-8e66-b9bcc594d7eb
Rendered with covers, not yet scheduled on YouTube: s50-venus-day, s53-moai-walked (use for Buffer 17 Dec).
Next unused YouTube after that: s55 (skip s54 sci-fi, s56 business).
Instagram batch s110-s121 written (specs_w9.py / meta_w9.py), slots 24 Dec 05:30 SL to 28 Dec 05:30 SL; rendering.

## 12 Dec 09:20 UTC: s110-s121 on Instagram (vidIQ, cover versions; times Sri Lanka)
- 24 Dec 05:30 s110-lake-peigneur      post cf6190e8-c542-40b9-b390-25e191a8a3c3
- 25 Dec 21:30 s111-magellan-crew      post 3a1128d6-d8db-4a68-bc94-512cd9b5d4e8
- 26 Dec 05:30 s112-fall-into-jupiter  post 5c672361-e4e7-4021-adc7-b9f05ab7da62
- 26 Dec 09:30 s113-carrington-event   post cb5d611a-f07b-4cc7-9bfd-0993ca89cec4
- 26 Dec 13:30 s114-victorian-london   post 052a6caa-5b3f-458e-8ff4-85ddaa509fcf
- 26 Dec 17:30 s115-fall-into-black-hole post 775c2df8-19e5-4bd6-80f6-575be8592f0c
- 26 Dec 21:30 s116-oumuamua           post f3d725eb-2f93-414c-a2ba-dfc4d0ac1626
- 27 Dec 05:30 s117-darwin-beagle      post 3f43f9f1-ae6b-43e0-8616-7c96cbf4d82c
- 27 Dec 09:30 s118-awake-11-days      post 763a3c1f-5c0e-4ef0-b141-88fc5280002c
- 27 Dec 13:30 s119-gladiator-life     post 5fdc70b8-e48e-4878-8ff4-2c52ac05966e
- 27 Dec 17:30 s120-point-nemo         post 694f80b0-9403-4cf4-bf0b-d7ab5a86799a
- 28 Dec 05:30 s121-first-cinema       post c3ed855b-4057-43e5-a29c-bfdc0a318969
Instagram now booked through 28 Dec 05:30 SL. Next free: 28 Dec 09:30 SL onward (5/day to 31 Dec = 17 slots, batch s122+).
Picture fix: lib/cut/stopwatch_plain.png and camera_plain.png (originals carry "38 MIN" / "1975" labels; never use those for other topics).

## 12 Dec 18:27 UTC: TikTok stopped (Hirusha: YouTube, Facebook, Instagram only)
- Buffer TikTok posts 13-16 Dec (Tunguska, Emu War, Dyatlov, Mary Celeste) moved to drafts, not deleted. Daily run prompt updated: no TikTok.

## 18 Dec 00:10 UTC: chain recovery (daily chain broke 13-17 Dec)
- Buffer posts (YT + FB, 13-16 Dec) all ended in status "error": "media URL not publicly accessible" (vidIQ signed URLs unusable by Buffer). Buffer video route NOT reliable; use vidIQ for YT/IG; Facebook route still to be solved.
- YouTube via vidIQ (public, cat 27, cover versions): 19 Dec 00:00Z s50-venus-day post 95bf1ad8-2e42-453c-a90a-fdc08d43221b upload fdda860f-2bea-4432-bee3-65e42e43b6b6
- 20 Dec 00:00Z s53-moai-walked post 79de6af1-56be-48e0-a980-67d55d69e380 upload e44363a2-d772-4fc8-a0ea-1c9bb19d02f2
- vidIQ YT quota: 1 left until 08:00Z reset. Next: 21 Dec onward needs more renders (s55+, viral topics Lake Nyos / Kola), Facebook gap, Instagram batch s122+ (28 Dec 09:30 SL on).
- 21 Dec 00:00Z s91-kola-hole (re-rendered bright frame 0 + cover) post 1a61de5a-f41b-4deb-b986-3a9d780effdb upload 5d89970c-9631-4ef0-93e4-f2c45113ca58. vidIQ YT quota used up until 08:00Z reset.
- Buffer: upload_asset/upload_client_file say "connection can't upload yet: reconnect Buffer". Facebook blocked until Hirusha reconnects Buffer (Settings > Connectors). vidIQ has no Facebook account.
- Render queue started 04:56Z (s91,s98,s81,s72,s62,s60) log scratchpad/q18.log; after each: thumbs.py + cover_frame.py, check luma frame0 >100.

## 18 Dec 05:20 UTC: re-rendered with bright frame 0 + covers (luma 160-200, all checked)
Ready for YouTube 22/23/24 Dec via vidIQ after 08:00Z quota reset: s98-tut-tomb, s81-antikythera, s72-franklin-ships; spare: s62-dinosaur-impact, s60-mammoth-pyramids. YouTube booked through 21 Dec. Reminder trig_01KKKFTXeB4Q1tLjdRDgrrBH (08:05Z) updated.

## 18 Dec 08:10 UTC: daily run (vidIQ YouTube, public, cat 27, cover versions, bright frame 0)
- 22 Dec 00:00Z s98-tut-tomb post c371d573-597f-4938-8a55-ca4fa9b4dbc0 upload a21cb4d2-ba76-48ad-8786-52a3fa12f188
- 23 Dec 00:00Z s81-antikythera post cba6927d-10cb-40ee-aa5c-f19183c75b4d upload 26e893be-72b5-4146-a159-0b144198001f
- 24 Dec 00:00Z s72-franklin-ships post 1bf9603f-4d97-435e-ae86-8079af3369b1 upload 46f02349-7e7b-44b8-8e78-51b7f95ed6d7
YouTube now booked through 24 Dec. Next 25-27 Dec: s62-dinosaur-impact, s60-mammoth-pyramids (ready) + s90-alexandria-decline (re-rendering). Quota resets 19 Dec 08:00Z. Next reminder 19 Dec 08:05Z. Instagram batch s122+ still to write (due before 28 Dec 09:30 SL). Facebook blocked (Buffer reconnect).
- s90-alexandria-decline re-rendered + cover ready (18 Dec 08:20Z).

## 19 Dec 08:15 UTC: daily run (vidIQ YouTube, public, cat 27, covers, bright frame 0)
- 25 Dec 00:00Z s62-dinosaur-impact post aa765eff-0e78-4046-b053-c03b7638a109 upload 40b1adb4-bdfd-4316-9e60-8414142046b7
- 26 Dec 00:00Z s60-mammoth-pyramids post 428c6d00-e87b-4256-88dd-d0f394dfc70f upload 7828f0b0-c0df-4030-8972-b6efcd3feb01
- 27 Dec 00:00Z s90-alexandria-decline post 6d2da48d-154b-469b-a4b3-9f69c6be2aff upload cbee9f81-0581-4898-a63f-55158ac5db3d
YouTube booked through 27 Dec. Buffer upload_asset still "requires additional permissions" (19 Dec): Facebook still blocked. Rendering s87, s94, s85 for 28-30 Dec. Next reminder 20 Dec 08:05Z. Note: vidIQ draft shows containsSyntheticMedia unset; descriptions already disclose AI voice.
- 19 Dec: specs_w10.py/meta_w10.py written (s122-s127, IG 28 Dec 09:30 to 29 Dec 09:30 SL); rendering queued (/tmp/r19b.log). Still needed: s128+ for 29 Dec 13:30 to 31 Dec 21:30 SL (11 slots).

## 19 Dec 09:00 UTC: Instagram s122-s127 booked via vidIQ (cover versions, times Sri Lanka)
- 28 Dec 09:30 s122-lake-nyos post 9a821deb-09e2-429e-b334-2a91571c47f5 upload 504ff234-25b0-4111-8d3e-22a9c741d517
- 28 Dec 13:30 s123-krakatoa-sound post bbccd6d1-18e8-48de-b496-323919095786 upload 5d24923c-ef54-4cba-8baf-d2ba9d84cee7
- 28 Dec 17:30 s124-betelgeuse post 0972efd8-1048-4f87-a1aa-8949026b3d6b upload f866e212-0363-4709-ba84-915e48d0213c
- 28 Dec 21:30 s125-apophis post 44757967-3c2d-4b32-9fa3-9642c7f6b4d7 upload b7b0029e-664c-4880-af9b-13ac7f916906
- 29 Dec 05:30 s126-voyager-edge post 29e755db-1d5e-4363-97cc-1e879d5655b7 upload c671edc0-c281-44ae-87b3-5139e2f56aa4
- 29 Dec 09:30 s127-52-hertz-whale post 509c0689-2c0b-473a-9c3a-6144d2127beb upload 63df189f-dbfe-494f-aa12-515f2f6b58cd
Instagram booked through 29 Dec 09:30 SL. Next free: 29 Dec 13:30 SL (write s128+ in specs_w10b/meta_w10b: 11 slots to 31 Dec 21:30).
YouTube ready, covers made, unscheduled: s87-hannibal-elephants, s94-saturn-float, s85-iss-day (for 28, 29, 30 Dec 00:00Z after 20 Dec 08:00Z quota reset).
Render gotcha: build.py deletes its cwd; run it via scratchpad/queue.sh (absolute paths), not from the pipeline dir in a loop.

## 20 Dec 08:15 UTC: daily run (vidIQ YouTube, public, cat 27, covers, bright frame 0)
- 28 Dec 00:00Z s87-hannibal-elephants post e28a31f2-ca60-4ab4-a8f0-49d5fa532379 upload 77706d26-a722-4e98-8d47-2187cc4ab4f4
- 29 Dec 00:00Z s94-saturn-float post c9025d91-8d30-4659-b155-4a62578e3394 upload 144b748f-645c-49ad-9577-e138a43b2931
- 30 Dec 00:00Z s85-iss-day post a10b951a-7789-44d1-9b33-d81e5d3f63f0 upload d9dae942-eec9-4446-9cc2-66096acd3c05
YouTube booked through 30 Dec. Buffer upload still blocked (20 Dec). Next reminder 21 Dec 08:05Z. Writing specs_w11 (s128-s133) for IG 29 Dec 13:30 onward.
- 20 Dec: specs_w11/meta_w11 s128-s133 written (IG 29 Dec 13:30 to 30 Dec 13:30 SL), rendering (scratchpad q20.log). Still needed after: s134+ for 30 Dec 17:30 to 31 Dec 21:30 (5 slots).
- 20 Dec: FOUND ship_wreck.png has baked-in 'ENDURANCE' label (used in s111 Magellan, s120 Point Nemo already scheduled on IG, s132). Made lib/cut/ship_wreck_plain.png; re-rendering s111, s120, s132; replace scheduled IG posts. Never use ship_wreck.png outside s20.

## 20 Dec 08:45Z - Instagram batch 2 booked (vidIQ, published/scheduled)
- 29 Dec 13:30 SL s128 Fermat 4ec9b152-757e-44a3-ae14-22c92fcedb25
- 29 Dec 17:30 SL s129 Trial by ordeal 9aec81cf-0583-47a2-bcde-6c7f9035a1e3
- 29 Dec 21:30 SL s130 Mummy d542c577-ad45-4ba6-8848-28d28a16b095
- 30 Dec 05:30 SL s131 Yellowstone 3518fa30-c2e8-4e63-838d-7325f3cbd34e
- 30 Dec 09:30 SL s132 Violet Jessop a37e990a-c5a3-4e3c-b1bf-8c956cfa2c92 (cannon_ship/anchor pictures, not Endurance)
- 30 Dec 13:30 SL s133 Fast radio burst 0756633a-3025-4d6d-a22d-d0084cafe927
- Pending: re-render s111/s120 with ship_wreck_plain (queue q20c) and replace posts 3a1128d6 (s111) and 694f80b0 (s120). Then s134+ for 30 Dec 17:30 to 31 Dec 21:30 SL (5 slots).

## 20 Dec 09:00Z - s111/s120 replaced on Instagram
- Re-rendered with ship_wreck_plain (no ENDURANCE label). s111 now upload 8bcfb041 (25 Dec 21:30 SL), s120 upload dd4560a0 (27 Dec 17:30 SL). Same post ids (3a1128d6, 694f80b0), republished.
- Remaining: s134+ for 30 Dec 17:30 to 31 Dec 21:30 SL (5 slots). YouTube next window 21 Dec 08:00Z (for 31 Dec on).

## 20 Dec 14:00Z - Facebook restarted via Buffer (reels, channel 6b0ca9778541f09ecbeb98bd)
Buffer upload works again (upload_asset file -> curl PUT to uploads.buffer.com, host allowed in environment). Buffer free cap 10 scheduled: all used.
- 20 Dec 21:30 SL s128 Fermat 6b27d972425e7504c4aa0100 (TEST: check it was sent)
- 21 Dec 13:30 s122 Nyos 6b27ddf4544619e160105537; 21:30 s123 Krakatoa 6b27ddf41ade8fa5409b3ce7
- 22 Dec 13:30 s124 Betelgeuse 6b27ddf4c7a6e541bd3cab6a; 21:30 s125 Apophis 6b27ddf5ba690c34a14cdfcd
- 23 Dec 13:30 s126 Voyager 6b27ddf567ef00e8584db7dc; 21:30 s127 whale 6b27ddf51ade8fa5409b3cf8
- 24 Dec 13:30 s129 ordeal 6b27ddf5cdca2b4c2a8af46e; 21:30 s130 mummy 6b27ddf61ade8fa5409b3d0e
- 25 Dec 13:30 s131 Yellowstone 6b27ddf6cdca2b4c2a8af4c3
Next Facebook slot to fill: 25 Dec 21:30 SL onward (s132, s133, ...) as Buffer slots free up.
- 20 Dec 18:25Z: FB test s128 SENT 16:01Z (https://www.facebook.com/reel/4221096434854794/). Added s132 FB 25 Dec 21:30 SL (6b281cc4d041768ecbcc2232). Buffer full again (10). Next FB: s133 when a slot frees.

## 21 Dec 08:15Z daily run (schedule only)
- Facebook: test s128 SENT 20 Dec 16:01Z; 21 Dec s122 Nyos SENT 08:01Z. Added s133 FB 26 Dec 13:30 SL (6b28de0ff2c012c1b7b55e3a).
- YouTube (vidIQ, 00:00Z): 31 Dec s133 FRB 397af2c9-769f-4137-b58f-ae98d406248d (MUFTCXuqk-s); 1 Jan s132 Jessop 8bc8973b-f3c6-4a07-b5cd-f8f09fc11804 (-34ofGif3cI; first try hit rateLimitExceeded, retried itself OK). 1 vidIQ upload left today.
- Not scheduled (nothing ready): further YouTube from 2 Jan (needs re-renders of dark-frame old Shorts, or new production); Instagram 30 Dec 17:30 SL onward; Facebook after 26 Dec 13:30 once Buffer slots free.

## 22 Dec 08:15Z daily run
- Nothing ready to book. Facebook s123 and s124 verified SENT. Open: YT from 2 Jan, IG from 30 Dec 17:30 SL, FB from 26 Dec 21:30 SL (need new production, on hold).
- Comment step skipped this run: two browsers connected, asked Hirusha (decision card) which to use.
