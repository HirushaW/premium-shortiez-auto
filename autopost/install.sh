#!/usr/bin/env bash
# Install apt packages on a GitHub machine: a hanging mirror is cut off and tried again, instead of blocking the whole run.
# Usage: install.sh ffmpeg fonts-inter ...
for try in 1 2 3; do
  sudo timeout -k 10 60 apt-get -o Acquire::http::Timeout=15 -o Acquire::Retries=2 update -qq
  sudo timeout -k 10 150 apt-get -o Acquire::http::Timeout=15 -o Acquire::Retries=2 -o DPkg::Lock::Timeout=30 install -y -qq --no-install-recommends "$@" && exit 0
  echo "install try $try failed"; sudo dpkg --configure -a; sleep 5
done
echo "::error::could not install $*"; exit 1
