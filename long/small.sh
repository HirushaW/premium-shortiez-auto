#!/bin/bash
# small copy for Facebook and Instagram (both routes take at most 100 MB):  small.sh <in.mp4> <out.mp4>
set -e; IN=$1; OUT=$2; T=$(mktemp -d)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
K=$(python3 -c "print(int(97e6*8/$D/1000-100))")
V="-vf scale=1280:-2:flags=lanczos -c:v libx264 -preset medium -b:v ${K}k -maxrate $((K*3))k -bufsize $((K*6))k -pix_fmt yuv420p"
ffmpeg -v error -y -i "$IN" $V -pass 1 -passlogfile $T/p -an -f null /dev/null
ffmpeg -v error -y -i "$IN" $V -pass 2 -passlogfile $T/p -c:a aac -b:a 96k -ar 44100 -movflags +faststart "$OUT"
rm -rf "$T"; S=$(stat -c %s "$OUT"); echo "$OUT $S bytes"; [ "$S" -lt 104857600 ]
