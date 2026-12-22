#!/usr/bin/env python3
"""The backup clock. GitHub's own timer is not reliable for this repo (0 timed runs in its first 7 hours, 22 Dec 2026),
so anything that can call this script, or site/api/clock.js which holds the same rules, starts the jobs instead.

For each job it finds the last time the job should have started. If no run has started since then, it starts one.
Safe to call at any time and as often as you like: a job that already ran is left alone, a missed one is caught up.
Usage: clock.py [--dry]      Needs `gh` signed in with access to the repo's Actions."""
import datetime as dt, json, re, subprocess, sys

REPO = 'HirushaW/premium-shortiez-auto'
JOBS = {  # UTC times; keep the same as the cron lines in .github/workflows and the table in site/api/clock.js
    'publish.yml': ['00:06', '04:06', '15:06', '17:06', '19:06'],
    'comments.yml': ['04:06', '15:06', '19:06'],
    'stats.yml': ['04:06', '15:06'],
    'render.yml': ['19:06'],
}

def last_due(times, now):
    d = [dt.datetime.combine(now.date() - dt.timedelta(days=k), dt.time(*map(int, t.split(':'))), dt.timezone.utc) for t in times for k in (0, 1)]
    return max(x for x in d if x <= now)

def gh(*a):
    r = subprocess.run(['gh', 'api', *a], text=True, capture_output=True)
    if r.returncode: raise RuntimeError(r.stderr.strip()[:300])
    return json.loads(r.stdout) if r.stdout.strip() else {}

def main(dry=False, now=None):
    now = now or dt.datetime.now(dt.timezone.utc); bad = 0
    for wf, times in JOBS.items():
        due = last_due(times, now)
        try:
            runs = gh(f'repos/{REPO}/actions/workflows/{wf}/runs?per_page=10&branch=main')['workflow_runs']
            # not counted: renders asked for by id, tests, and runs that were cancelled before they did anything
            runs = [r for r in runs if not re.search(r'\bs\d+-|\btest\b', r['display_title']) and r['conclusion'] != 'cancelled']
            last = dt.datetime.fromisoformat(runs[0]['created_at'].replace('Z', '+00:00')) if runs else None
            if last and last >= due: print(f'{wf}: ran {last:%d %b %H:%M}, fine'); continue
            if not dry: gh('-X', 'POST', f'repos/{REPO}/actions/workflows/{wf}/dispatches', '-f', 'ref=main')
            print(f'{wf}: was due {due:%d %b %H:%M}, ' + ('would start' if dry else 'started'))
        except Exception as e: print(f'{wf}: FAILED {e}'); bad = 1
    return bad

if __name__ == '__main__': sys.exit(main('--dry' in sys.argv))
