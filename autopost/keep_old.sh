#!/usr/bin/env bash
# Before a corrected Short takes over the name <id>.mp4 in the release "series": keep the old video and cover as <id>.v1.*, .v2.* ...
# That release is the only copy of these videos, so any problem here stops the replacement. Usage: keep_old.sh <id>
set -euo pipefail
ID="$1"; T=$(mktemp -d)
names=$(gh release view series --json assets -q '.assets[].name')
grep -qxF "$ID.mp4" <<<"$names" || { echo "no old version of $ID"; exit 0; }
n=1; while grep -qxF "$ID.v$n.mp4" <<<"$names"; do n=$((n + 1)); done
for ext in jpg mp4; do   # the video last: its name marks a complete copy
  grep -qxF "$ID.$ext" <<<"$names" || continue
  gh release download series -p "$ID.$ext" -D "$T"
  mv "$T/$ID.$ext" "$T/$ID.v$n.$ext"
  gh release upload series "$T/$ID.v$n.$ext" --clobber
  want=$(stat -c %s "$T/$ID.v$n.$ext"); got=$(gh release view series --json assets -q ".assets[] | select(.name == \"$ID.v$n.$ext\") | .size")
  [ "$want" = "$got" ] || { echo "::error::the copy of $ID.$ext is not complete, nothing was replaced"; exit 1; }
done
echo "old version kept as $ID.v$n"
