# Instagram scheduled reels swapped to cover-first video (video_cover.mp4)
Method: vidiq_video_upload localFile -> /tmp/th/put.sh (gcs_put with --http1.1) -> uploadId ready -> social_post_draft_update(replaceScheduled, same text/time, new media) -> social_post_publish.
Map postId -> video in /tmp/th/igmap.json (copy below). Account 29801459652878594.
DONE:
- 0cd83d26 s29 (11 Dec 16:00Z)
- ea5ffe25 s58 (12 Dec 12:00Z)
- 069ecd29 s37 (12 Dec 16:00Z)
- 5e4140b2 s55 (12 Dec 04:00Z)
- e6b53be5 s57 (13 Dec 12:00Z)
- 63da609c s38 (13 Dec 16:00Z)
- s59 6fc459ee 14 Dec 04:00Z swapped
- s40 534d09ca 14 Dec 08:00Z swapped
- s41 3c5a6819 12 Dec 08:00Z swapped (upload f9030b49)
- s30 7654ddef 13 Dec 00:00Z swapped (upload 1bb72e01)
- s36 e4fdcabc 14 Dec 00:00Z swapped (upload bedd2aa1)
- s62 871bbd46 14 Dec 12:00Z swapped (8ba068cc)
- s42 2a7c3d1e 15 Dec 00:00Z swapped (e685531d)
- s43 bba5a98e 15 Dec 08:00Z swapped (8468de33)
- s60 45161de0 15 Dec 12:00Z swapped (0ff18e32)
- s31 d45a341d 15 Dec 16:00Z swapped (ec1d5a1a)
- s63 6de3ba88 16 Dec 04:00Z swapped (b3fa029f)
- s64 4e130297 16 Dec 08:00Z swapped (35eb5760)
- s66 bc485558 16 Dec 16:00Z swapped (44668038)
- s67 583a1e15 17 Dec 00:00Z swapped (b01cb74d)
- s70 ded1c74a 17 Dec 08:00Z swapped (73054cbf)
- s71 a958bb0c 17 Dec 12:00Z swapped (c1a26a78)
- s100-s109 handled by production thread 11 Dec (cover versions); s104/s106 moved to Jan, s107 draft.
- s72 4115547e, s74 49d46dfc, s75 3ce88362, s76 8fc9db3c, s78 4191cd23, s79 44c00e26, s81 5b13bdba swapped (17-19 Dec)
- s82 3abf67c9, s87 c0ff7ee5, s97 3de989b2, s85 688a199f, s86 0b68529f, s84 06d706e8, s98 83007ae5 swapped (20-21 Dec)
- s88 583d134b, s90 08b88355, s91 2c7dc81c, s94 167d5864, s93 e084013a, s96 3f8b43e0 swapped (21-23 Dec)
- DONE 11 Dec: every scheduled Instagram Short through 25 Dec now uses the cover-first file. Not swapped: memes m07 (d630c936, 15 Dec) and Geminids (5e80e16d).
