#!/bin/bash
# Render one or more Shorts end to end in CI: build.py -> thumbs.py -> cover_frame.py -> QC. Usage: render.sh id [id...]
set -u
R=$(cd "$(dirname "$0")/.." && pwd)
for ID in "$@"; do
  echo "::group::render $ID"
  W=$(mktemp -d); cd "$W"
  python3 $R/pipeline/build.py $R/pipeline/specs/$ID.json && python3 $R/brand/thumbnails/thumbs.py $ID && python3 $R/brand/thumbnails/cover_frame.py $ID
  rc=$?; cd /; rm -rf "$W"
  if [ $rc -eq 0 ] && python3 $R/pipeline/ops/ledger.py qc $ID; then echo "RENDER_OK $ID"; else echo "RENDER_FAIL $ID"; fi
  echo "::endgroup::"
done
