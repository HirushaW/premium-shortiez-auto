# Pipeline clock (starts GitHub jobs that are due)

Schedule until 29 Dec 2026: `8 4,15,19 * * *` (UTC). From 30 Dec 2026, when Instagram posting starts: `8 0,4,8,12,15,19 * * *`. A new thread on every run.

Exact copy.

## Prompt

Backup clock for the Premium Shortiez pipeline. Do exactly these steps and nothing else; keep it as short as possible and do not read other files, memory or threads.
1. Call add_repo for HirushaW/premium-shortiez-auto with access "push". Do not clone it.
2. Run: gh api repos/HirushaW/premium-shortiez-auto/contents/autopost/clock.py -H 'Accept: application/vnd.github.raw' > /tmp/clock.py && python3 /tmp/clock.py
   It starts the GitHub jobs that are due and leaves the others alone. It is safe to run at any time.
3. If a line says FAILED, run it once more. If the same job fails again, post one line naming the job and the error. Otherwise post nothing, and mark this thread resolved.
Never change files, never commit, never ask for or print tokens or passwords.
