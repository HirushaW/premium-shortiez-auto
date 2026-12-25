#!/usr/bin/env python3
"""Checks that the pipeline still fits together. Runs after `stats` twice a day and before every stable version.
A red run here means: something was changed in one place and forgotten in another, a slot is booked twice, or a key got into a file.
Usage: selfcheck.py      Reads only, needs no keys (stdlib only)."""
import glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import clock

KEY = re.compile(r'EAA[A-Za-z0-9]{60,}|GOCSPX-[\w-]{20,}|\b1//0[\w-]{30,}|ya29\.[\w-]{30,}|\bgh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{40,}|\bAIza[\w-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY')
bad = []

def cron_times(text):
    return sorted(f'{int(h):02d}:{int(m):02d}' for m, hs in re.findall(r'cron: "(\d+) ([\d,]+) \* \* \*"', text) for h in hs.split(','))

# 1. The three clocks know the same times, and a posting run follows every slot
js = open(f'{ROOT}/site/api/clock.js').read()
for wf, times in clock.JOBS.items():
    cron = cron_times(open(f'{ROOT}/.github/workflows/{wf}').read())
    m = re.search(rf"'{re.escape(wf)}': \[(.*?)\]", js); site = sorted(re.findall(r'\d\d:\d\d', m.group(1))) if m else []
    if not sorted(times) == cron == site: bad.append(f'{wf}: times differ: clock.py {times}, cron {cron}, clock.js {site}')
hours = {t[:2] for t in clock.JOBS['publish.yml']}
for p in PLATFORMS + ['posts']:
    for t in SLOTS[p]['times_utc']:
        if t[:2] not in hours: bad.append(f'{p}: no publish run follows the {t} slot')

# 2. Files can be read, scripts compile
for f in glob.glob(f'{ROOT}/state/*.json') + glob.glob(f'{ROOT}/pipeline/specs/*.json') + glob.glob(f'{ROOT}/videos/*/meta.json'):
    try: json.load(open(f))
    except Exception as e: bad.append(f'{os.path.relpath(f, ROOT)}: {e}')
for f in glob.glob(f'{ROOT}/autopost/*.py') + glob.glob(f'{ROOT}/pipeline/*.py') + glob.glob(f'{ROOT}/pipeline/v2/*.py') + glob.glob(f'{ROOT}/long/**/*.py', recursive=True):
    try: compile(open(f).read(), f, 'exec')
    except Exception as e: bad.append(f'{os.path.relpath(f, ROOT)}: {e}')

# 3. Bookings: one Short per slot, all of them known
P = load_posted()
for p in PLATFORMS:
    seen = {}
    for fid, v in P[p].items():
        if parse(v['when']) < parse(SLOTS[p]['from']): continue
        if v['when'] in seen: bad.append(f'{p} {v["when"]}: booked twice, {seen[v["when"]]} and {fid}')
        seen[v['when']] = fid
        if not meta(fid): bad.append(f'{p} {fid}: booked, but videos/{fid}/meta.json is missing')

# Long stories: their times keep clear of Shorts and picture posts, and nothing is here before its day (this repo is public)
for p in PLATFORMS + ['posts']:
    for t in (SLOTS['long']['youtube_utc'],) if p == 'youtube' else (SLOTS['long']['social_utc'],):
        if t in SLOTS[p]['times_utc']: bad.append(f'{p}: a long story and another post share the {t} slot')
for f in glob.glob(f'{ROOT}/long/stories/*/'):
    m = f'{f}meta.json'
    if not os.path.exists(m) or parse(json.load(open(m))['publishAt']) > now(): bad.append(f'{os.path.relpath(f, ROOT)}: this story is not published yet and must stay in the private repo')

# 4. No key and no personal email in any file (names the file only, never what was found: job logs are public)
MAIL = re.compile(r'[\w.+-]+@(?:gmail|yahoo|outlook|hotmail|icloud|proton)\.\w+', re.I)
for f in subprocess.run(['git', '-C', ROOT, 'ls-files', '-z'], capture_output=True, text=True, check=True).stdout.split('\0'):
    if not f or f.endswith(('.svg', '.otf', '.woff2', '.png', '.jpg', '.gif', '.mp3', '.mp4')) or not os.path.isfile(f'{ROOT}/{f}'): continue
    text = open(f'{ROOT}/{f}', errors='ignore').read()
    if KEY.search(text): bad.append(f'{f}: looks like it holds a key. Take it out and renew that key')
    if any(m.lower() != 'premiumshortiez@gmail.com' for m in MAIL.findall(text)): bad.append(f'{f}: holds a personal email address')

for b in bad: print(f'::error::{b}')
print('selfcheck: ' + (f'{len(bad)} problem(s)' if bad else 'everything fits'))
sys.exit(bool(bad))
