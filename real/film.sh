#!/bin/bash
# film.sh <scene> <audio> <out.mp4> : frames in 4 parallel ranges, one encode
cd "$(dirname "$0")"; export CHROME_PATH=/opt/pw-browsers/chromium; S=$1; D=$(python3 -c "import json;print(json.load(open('scenes/$S/timeline.json'))['duration'])"); N=$(python3 -c "print(round($D*30))"); J=${JOBS:-4}
[ -n "$RESUME" ] || rm -rf out/$S/frames; for ((i=0;i<J;i++)); do node render.mjs $S --video --dur=$D --from=$((N*i/J)) --to=$((N*(i+1)/J)) --noenc ${RESUME:+--resume} > out/$S-$i.log 2>&1 & done; wait
[ $(ls out/$S/frames | wc -l) = $N ] || { echo frames missing; exit 1; }
ffmpeg -v error -y -framerate 30 -i out/$S/frames/f_%04d.jpg -i $2 -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -vf scale=out_color_matrix=bt709:out_range=tv -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -t $D -movflags +faststart $3
