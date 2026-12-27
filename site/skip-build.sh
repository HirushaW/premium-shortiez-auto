#!/bin/sh
# Vercel asks this before it publishes the site: 0 = skip, 1 = publish. Any other answer counts as a FAILED deployment and sends an email.
# Vercel only has the last few commits. When the last published one is older than those, git does not know it,
# so we look at all the commits that are there instead: a change in site/ is always among them when it is pushed.
from=$VERCEL_GIT_PREVIOUS_SHA
if ! git cat-file -e "$from^{commit}" 2>/dev/null; then
  from=$(git rev-list HEAD | tail -n 1)
  [ "$from" != "$(git rev-parse HEAD)" ] || exit 1   # only one commit to look at: publish, to be safe
fi
git diff --quiet "$from" HEAD -- . && exit 0
exit 1
