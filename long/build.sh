#!/bin/bash
# ./build.sh <story> [crf]: renders the film in parallel parts, joins them, adds the sound and checks the result.
# ONLY="2 3" ./build.sh <story> renders only those parts again (0 to 3).
set -e; cd "$(dirname "$0")"; S=stories/$1; CRF=${2:-20}; T=${TMPDIR:-/tmp}/long-$1; mkdir -p "$T"
N=$(python3 -c "import json;print(int(json.load(open('$S/build/timeline.json'))['duration']*24))")
P=(); for i in ${ONLY:-0 1 2 3}; do node render.mjs $S --from=$((N*i/4)) --to=$((N*(i+1)/4)) --crf=$CRF --out="$T/$i.mp4" & P+=($!); done; for p in ${P[@]}; do wait $p; done
printf "file '%s'\n" "$T"/{0,1,2,3}.mp4 > "$T/l.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$T/l.txt" -i $S/build/audio.m4a -c copy -shortest -movflags +faststart $S/video.mp4
python3 tools/check.py $1
