#!/bin/bash
# Render one or more Shorts end to end in CI, then QC. New look (pipeline/v2/specs/<id>.json exists): thumbs.py -> build2.py with the cover baked in.
# Older Shorts: build.py -> thumbs.py -> cover_frame.py. Usage: render.sh id [id...]
set -u
R=$(cd "$(dirname "$0")/.." && pwd)
for ID in "$@"; do
  echo "::group::render $ID"
  W=$(mktemp -d); cd "$W"
  if [ -f "$R/pipeline/v2/specs/$ID.json" ]; then
    D=$R/videos/$ID
    python3 $R/brand/thumbnails/thumbs.py $ID && python3 $R/pipeline/v2/build2.py $R/pipeline/v2/specs/$ID.json --out "$D" --cover "$D/thumb.jpg" \
      && touch "$D/thumb.jpg" && cp "$D/video.mp4" "$D/video_cover.mp4"
  else
    python3 $R/pipeline/build.py $R/pipeline/specs/$ID.json && python3 $R/brand/thumbnails/thumbs.py $ID && python3 $R/brand/thumbnails/cover_frame.py $ID
  fi
  rc=$?; cd /; rm -rf "$W"
  if [ $rc -eq 0 ] && python3 $R/pipeline/ops/ledger.py qc $ID; then echo "RENDER_OK $ID"; else echo "RENDER_FAIL $ID"; fi
  echo "::endgroup::"
done
