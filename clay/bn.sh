#!/bin/bash
# bn.sh old.mp4 new.mp4 out.mp4 : old and new side by side, with the sound of the new one
F=/tmp/w/fonts/InterDisplay-Black.otf; T="drawtext=fontfile=$F:fontsize=44:fontcolor=white:borderw=3:x=(w-tw)/2:y=26:text"
ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "[0:v]scale=540:960,fps=30,tpad=stop_mode=clone:stop_duration=60,$T=BEFORE[a];[1:v]scale=540:960,fps=30,$T=NOW[b];[a][b]hstack=shortest=1" -map 1:a -c:v libx264 -crf 24 -preset medium -pix_fmt yuv420p -c:a aac -b:a 128k -shortest "$3"
