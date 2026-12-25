#!/usr/bin/env bash
# Install apt packages on a GitHub machine: a hanging mirror is cut off and tried again, instead of blocking the whole run.
# Usage: install.sh ffmpeg fonts-inter ...
for try in 1 2 3; do
  sudo timeout -k 10 60 apt-get -o Acquire::http::Timeout=15 -o Acquire::Retries=2 update -qq
  sudo timeout -k 10 150 apt-get -o Acquire::http::Timeout=15 -o Acquire::Retries=2 -o DPkg::Lock::Timeout=30 install -y -qq "$@" && exit 0
  echo "install try $try failed"; sudo dpkg --configure -a
  if [ "$*" = ffmpeg ]; then   # npm has the same programs, for days when the apt mirror is slow
    d=$(mktemp -d) && timeout 200 npm install --silent --prefix "$d" ffprobe-static@3.1.0 ffmpeg-static@5.3.0 \
      && sudo install -m 755 "$d/node_modules/ffprobe-static/bin/linux/x64/ffprobe" "$d/node_modules/ffmpeg-static/ffmpeg" /usr/local/bin/ \
      && ffprobe -version | head -1 && ffmpeg -version | head -1 && exit 0
  fi
  sleep 5
done
echo "::error::could not install $*"; exit 1
