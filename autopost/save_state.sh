#!/usr/bin/env bash
# Save state/ to main from a workflow. Several jobs can finish at the same moment, so a refused push is tried again.
# If two jobs changed the same lines, what this run just did wins (a lost posting record would mean a double post).
# Usage: save_state.sh posts
git config user.name "premium-shortiez-bot"; git config user.email "bot@users.noreply.github.com"
git add state; git diff --cached --quiet && exit 0
git commit -qm "state: $1 $(date -u +%FT%H:%MZ)" || exit 1
for try in 1 2 3 4 5 6; do
  git pull --rebase -q || { git rebase --abort; git pull --rebase -q -X theirs || git rebase --abort; }
  git push -q origin HEAD:main && python3 -c 'import glob, json; [json.load(open(f)) for f in glob.glob("state/*.json")]' && exit 0
  sleep $((try * 3))
done
echo "::error::could not save the state to main"; exit 1
