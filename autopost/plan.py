#!/usr/bin/env python3
"""plan.py render-list [hours]  -> prints "ids=a b c" for the render workflow (Shorts needed for the next N hours of slots)
   plan.py status              -> human readable state
   plan.py youtube [hours]     -> open YouTube slots of the next N hours and the Short for each (for the vidIQ bookings)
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

if __name__ == '__main__':
    a = sys.argv[1:] or ['status']
    if a[0] == 'keep':  # asset names worth keeping in the release (needed within 72 h)
        for i in needed(72): print(i + '.mp4'); print(i + '.jpg')
    elif a[0] == 'render-list':
        print('ids=' + ' '.join(needed(int(a[1]) if len(a) > 1 else 44)[:10]))
    elif a[0] == 'youtube':
        P = load_posted(); t = now()
        sl = [s for s in slots_between('youtube', t, t + dt.timedelta(hours=int(a[1]) if len(a) > 1 else 72)) if not slot_taken(P, 'youtube', s)]
        for s, fid in assign(P, 'youtube', sl): print(iso(s), fid)
    else:
        P = load_posted(); t = now()
        for p in PLATFORMS:
            fut = sorted(v['when'] for v in P[p].values() if parse(v['when']) > t)
            fresh = [i for i in candidates(P, p) if eligible(P, p, i, t)]
            print(f'{p:10} posted/booked={len(P[p])} booked-through={fut[-1] if fut else "-"} usable backlog={len(fresh)} series waiting={sum(spec(i).get("style") == "series" for i in fresh)} new look waiting={sum(spec(i).get("style") == "v2" for i in fresh)}')
