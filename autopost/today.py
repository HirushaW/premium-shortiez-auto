#!/usr/bin/env python3
"""The one list for the daily booking run (docs/BOOKING.md): what to upload, book and check today, Shorts and long stories together.
  today.py [folder of premium-shortiez-long] [--at 2026-12-28T12:20Z]
Reads only. Nothing is booked by this script: the run books what is listed through vidIQ and Buffer and writes it down."""
import os, sys, json, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import dailypost, plan

H = lambda n: dt.timedelta(hours=n)
WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

def upload_day(t):
    """vidIQ counts YouTube uploads from 08:00 to 08:00 UTC."""
    return (t - H(8)).date().isoformat()

def long_stories(folder):
    p = f'{folder}/schedule.json'
    return json.load(open(p))['stories'] if os.path.exists(p) else None

def build(t, P, posts, stories, yt, blocked):
    """-> {'youtube': [...], 'facebook': [...], 'instagram': [...], 'check': [...], 'make': [...]}, one plain line per thing to do."""
    out = {k: [] for k in ('youtube', 'facebook', 'instagram', 'check', 'make')}; L = SLOTS['long']; day = upload_day(t)
    mine = t >= parse(L['book_from'])           # does this run book the long stories already?
    S = stories or []
    # YouTube: 3 uploads by vidIQ. One is for a long story on the days its schedule says so, the rest are the nearest Shorts
    due = [s for s in S if s['youtube']['status'] == 'waiting' and s['youtube'].get('bookOn', s['day']) <= day and parse(s['youtube']['at']) > t]
    today = [s for s in S if s['youtube'].get('bookOn') == day]
    if due and mine: out['youtube'].append(f"vidIQ  LONG  {due[0]['youtube']['at']}  {due[0]['story']}: {due[0]['title']}")
    left = SLOTS['vidiq_youtube_uploads_per_day'] - (1 if due or today else 0) - sum(v.get('up') == day for v in P['youtube'].values())
    end = t + H(240); sl = [s for s in slots_between('youtube', t, end) if not slot_taken(P, 'youtube', s)]
    rows = sorted([(s, f'{iso(s)}  {fid}') for s, fid in assign(P, 'youtube', sl)] + plan.swaps(P, t, end))
    wait = sum(v.get('src') == 'buffer' and parse(v['when']) > t for v in P['youtube'].values())
    for s, r in rows:
        if SLOTS.get('buffer_youtube') and s.hour == 19 and s > t + H(36):      # these go through Buffer: one a UTC day, 10 waiting at most
            if wait < 10: out['youtube'].append('Buffer Short ' + r); wait += 1
        elif left > 0: out['youtube'].append('vidIQ  Short ' + r); left -= 1
    # Facebook and Instagram: while Meta refuses our key everything goes through Buffer (10 places) and vidIQ; otherwise `publish` does the rest
    near = t + H(32); pics = [p for p in SLOTS['posts'].get('paused_on', [])]
    # 32 h is 5 Shorts and 3 pictures, plus one long story: 9 of Buffer's 10 places, and enough until the next run
    if blocked:
        for p, how, until in (('facebook', 'Buffer', near), ('instagram', 'vidIQ ', t + H(72))):
            for s, fid in assign(P, p, [s for s in slots_between(p, t, until) if not slot_taken(P, p, s)]): out[p].append(f'{how} Short   {iso(s)}  {fid}')
        taken = {v['when'] for v in posts.values()}; dated = {w: i for w, i in dailypost.dated(posts)}; reserve = dailypost.waiting(posts)
        for s in slots_between('posts', t, near):
            if iso(s) in taken: continue
            pid = dated.get(iso(s)) or (reserve.pop(0) if reserve else None)
            for p, how in (('facebook', 'Buffer'), ('instagram', 'vidIQ ')):
                if pid and p not in pics: out[p].append(f'{how} picture {iso(s)}  {pid}')
    if mine:
        for s in S:
            if s['facebook']['status'] == 'waiting' and t < parse(s['facebook']['at']) <= t + H(40): out['facebook'].append(f"Buffer LONG    {s['facebook']['at']}  {s['story']}")
            if s['instagram']['status'] == 'waiting' and parse(s['instagram']['at']) > t: out['instagram'].append(f"vidIQ  LONG    {s['instagram']['at']}  {s['story']}")
    # What should have come out since yesterday
    for p in PLATFORMS:
        out['check'] += [f"{p:9} Short   {v['when']}  {i}  ({v.get('src', 'pipeline')} {v.get('videoId') or v.get('postId') or ''})" for i, v in sorted(P[p].items(), key=lambda a: a[1]['when']) if t - H(26) < parse(v['when']) <= t]
    out['check'] += [f"{p:9} picture {v['when']}  {i}  ({v[p]})" for i, v in sorted(posts.items()) if t - H(26) < parse(v['when']) <= t for p in ('facebook', 'instagram') if p in v and not str(v[p]).startswith('held:')]
    out['check'] += [f"{p:9} LONG    {s[p]['at']}  {s['story']}  ({s[p]['status']})" for s in S for p in PLATFORMS if t - H(26) < parse(s[p]['at']) <= t]
    out['check'] += [f"{p:9} LONG    {s[p]['at']}  {s['story']}: its day has passed and it was NEVER BOOKED. Give it a new day" for s in S if mine for p in PLATFORMS if s[p]['status'] == 'waiting' and parse(s[p]['at']) <= t]
    # YouTube against our own list. Its list is as old as the last `stats` run
    want = {parse(v['when']): i for i, v in P['youtube'].items() if v.get('src') != 'buffer'}
    want.update({parse(s['youtube']['at']): s['story'] for s in S if s['youtube']['status'] == 'booked'})
    has = {parse(v['publishAt']): v['title'] for v in yt}
    out['check'] += [f'youtube   MISSING {iso(k)}  {i}: booked here, but not waiting on YouTube at the last `stats` run' for k, i in sorted(want.items()) if k > t and k not in has]
    out['check'] += [f'youtube   UNKNOWN {iso(k)}  {n}: waits on YouTube, but is not in our lists' for k, n in sorted(has.items()) if k > t and k not in want and (stories is not None or WD[k.weekday()] not in L['days'] or f'{k:%H:%M}' != L['youtube_utc'])]
    ahead = sum(parse(s['youtube']['at']) > t for s in S)
    if stories is not None and mine and ahead < 6: out['make'].append(f'{ahead} long stories left: make the next one, at most one a day (long/docs/MAKE_A_STORY.md)')
    return out

if __name__ == '__main__':
    a = sys.argv[1:]; t = now()
    if '--at' in a: k = a.index('--at'); t = parse(a[k + 1]); del a[k:k + 2]
    st = long_stories(a[0] if a else f'{ROOT}/../premium-shortiez-long')
    health = json.load(open(f'{ROOT}/state/token_health.json')); blocked = bool(health.get('refused'))
    r = build(t, load_posted(), dailypost.load(), st, json.load(open(f'{ROOT}/state/yt_schedule.json')), blocked)
    print(f'{iso(t)}  Meta ' + ('refuses our key: Facebook by Buffer, Instagram by vidIQ' if blocked else 'accepts our key: `publish` posts Shorts and pictures by itself'))
    if st is None: print('WARNING: premium-shortiez-long is not here, so long stories are missing from this list. Clone it first.')
    elif t < parse(SLOTS['long']['book_from']): print(f"Long stories are booked by their own thread until {SLOTS['long']['book_from']}: leave one upload a day and one Buffer place for them.")
    for k, title in (('youtube', 'YOUTUBE, book now'), ('facebook', 'FACEBOOK, book now'), ('instagram', 'INSTAGRAM, book now'), ('check', 'CHECK on the platform'), ('make', 'MAKE')):
        print(f'\n{title}'); print('\n'.join('  ' + x for x in r[k]) or '  nothing')
