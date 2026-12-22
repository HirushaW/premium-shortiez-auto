#!/bin/bash
# Idempotent, resumable render queue. Usage: render_queue.sh <id-or-spec-name> [...]   (run with nohup ... &)
#  - skips Shorts whose QC already passes
#  - runs build.py by ABSOLUTE path from a throwaway cwd (build.py deletes its cwd)
#  - then thumbs.py -> cover_frame.py -> ledger qc; build.py caches audio/chapters so a killed queue resumes cheaply
#  - single-instance lock; progress in ops/render.log; one status line per id in ops/render.status
P=/mnt/project-files/pipeline; OPS=$P/ops; TH=/mnt/project-files/brand/thumbnails
export PS_WORK=${PS_WORK:-$(ls -d /tmp/claude-0/*/*/scratchpad 2>/dev/null | head -1)}
if [ -z "$PS_WORK" ] || [ ! -d "$PS_WORK/pc" ] || [ ! -f "$PS_WORK/tts/kokoro-q8.onnx" ]; then
  echo "RENDER ENV MISSING (needs \$PS_WORK/pc = paper-collage engine with npm installed, \$PS_WORK/tts = Kokoro onnx+voices). See RUNBOOK.md 'Render environment'." | tee -a $OPS/render.log; exit 2; fi
exec 9>$OPS/render.lock; flock -n 9 || { echo "render queue already running"; exit 3; }
for ID in "$@"; do
  FULL=$(ls -d /mnt/project-files/videos/${ID}* 2>/dev/null | head -1); FULL=$(basename "${FULL:-$ID}")
  if python3 $OPS/ledger.py qc "$FULL" >/dev/null 2>&1; then echo "$FULL SKIP-already-ok" >> $OPS/render.status; continue; fi
  W=$(mktemp -d /tmp/psr-XXXX); cd $W
  echo "$(date -u +%FT%TZ) build $FULL" >> $OPS/render.log
  python3 $P/build.py $P/specs/$FULL.json >> $OPS/render.log 2>&1 \
   && python3 $TH/thumbs.py $FULL >> $OPS/render.log 2>&1 \
   && python3 $TH/cover_frame.py $FULL >> $OPS/render.log 2>&1
  cd /; rm -rf $W
  if python3 $OPS/ledger.py qc "$FULL" >> $OPS/render.log 2>&1; then echo "$FULL OK $(date -u +%FT%TZ)" >> $OPS/render.status
  else echo "$FULL FAILED-QC $(date -u +%FT%TZ)" >> $OPS/render.status; fi
done
