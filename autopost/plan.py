#!/usr/bin/env python3
"""plan.py render-list [hours]  -> prints "ids=a b c" for the render workflow (Shorts needed for the next N hours of slots)
   plan.py status              -> human readable state
   plan.py youtube [hours]     -> open YouTube slots of the next N hours and the Short for each (for the vidIQ bookings).
                                  SWAP lines: the slot is held by an older Short, but the series Short planned for it is ready
"""
import sys, datetime as dt
sys.path.insert(0, __import__('os').path.dirname(__file__))
from common import *

def needed(hours=44):
    P = load_posted(); t = now(); ids = []
    for p in PLATFORMS:
        sl = [s for s in slots_between(p, t - dt.timedelta(hours=6), t + dt.timedelta(hours=hours)) if not slot_taken(P, p, s)]
        for s, fid in assign(P, p, sl):
            if fid not in ids and spec(fid).get('style') != 'series': ids.append(fid)   # series Shorts arrive finished
    return ids

def swaps(P, start, end):
    """YouTube slots held by an older Short although the series Short planned for them is ready. The older one is moved
    to a free time after the series (yt-move, no upload needed), never deleted."""
    Y = P['youtube']; held = {parse(v['when']): i for i, v in Y.items()}
    with open(f'{ROOT}/state/yt_schedule.json') as f: vid = {parse(x['publishAt']): x['videoId'] for x in json.load(f)}
    late = parse(SLOTS['series_from']) + dt.timedelta(days=21); out = []   # 15 Jan 2027, right after the last series Short: these need no upload, which leaves uploads for the long stories
    for fid in spec_ids():
        if spec(fid).get('style') != 'series' or fid in Y: continue
        s = series_slot(fid); old = held.get(s)
        if iso(s) in SLOTS.get('keep_older_youtube', []): continue   # the older one stays there, to save an upload; this one gets a later free slot
        if not start <= s <= end or not old or spec(old).get('style') == 'series': continue
        while late in held or late in vid: late += dt.timedelta(days=1)
        out.append((s, f'{iso(s)} {fid}  SWAP: book this one first, then yt-move {vid.get(s, "(id not in yt_schedule.json)")}={late:%Y-%m-%dT%H:%M:%SZ} ({old}) and correct its time in posted.json'))
        held[late] = old
    return out

if __name__ == '__main__':
    a = sys.argv[1:] or ['status']
    if a[0] == 'keep':  # asset names worth keeping in the release (needed within 72 h)
        for i in needed(72): print(i + '.mp4'); print(i + '.jpg')
    elif a[0] == 'render-list':
        print('ids=' + ' '.join(needed(int(a[1]) if len(a) > 1 else 44)[:10]))
    elif a[0] == 'youtube':
        P = load_posted(); t = now()
        sl = [s for s in slots_between('youtube', t, t + dt.timedelta(hours=int(a[1]) if len(a) > 1 else 72)) if not slot_taken(P, 'youtube', s)]
        rows = [(s, f'{iso(s)} {fid}') for s, fid in assign(P, 'youtube', sl)]
        print('\n'.join(r for _, r in sorted(rows + swaps(P, t, t + dt.timedelta(hours=int(a[1]) if len(a) > 1 else 72)))))
    else:
        P = load_posted(); t = now()
        for p in PLATFORMS:
            fut = sorted(v['when'] for v in P[p].values() if parse(v['when']) > t)
            fresh = [i for i in candidates(P, p) if eligible(P, p, i, t)]
            print(f'{p:10} posted/booked={len(P[p])} booked-through={fut[-1] if fut else "-"} usable backlog={len(fresh)} series waiting={sum(spec(i).get("style") == "series" for i in fresh)} new look waiting={sum(spec(i).get("style") == "v2" for i in fresh)}')
