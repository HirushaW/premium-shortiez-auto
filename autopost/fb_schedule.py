#!/usr/bin/env python3
"""Give finished playlist Shorts to Facebook ahead of time; Facebook then posts them itself, even if every clock here stands still.
Each one is written to state/posted.json, so publish.py leaves its slot alone.
Usage: fb_schedule.py book [how many] [id ...]   next playlist Shorts, or only the given ids. Meta allows 30 reels a day by API: stay at 25.
       fb_schedule.py book ID=VIDEOID ...        already sent, but the answer got lost: ask Facebook again and write it down
       fb_schedule.py check                      did the ones that were due really go out?
Env: META_PAGE_TOKEN FB_PAGE_ID"""
import os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import platforms as PF
import publish as PB

SRC = 'facebook-schedule'

def book(limit, only):
    P = load_posted()
    for x in [x for x in only if '=' in x]:
        fid, vid = x.split('='); PF.fb_confirm(vid, os.environ['META_PAGE_TOKEN'], series_slot(fid))
        P['facebook'][fid] = {'when': iso(series_slot(fid)), 'postId': vid, 'src': SRC}; save_posted(P); print(f'{fid}: confirmed, {iso(series_slot(fid))} -> {vid}')
    if any('=' in x for x in only): return 0
    have = PB.assets(); t = now(); done = 0
    todo = [f for f in (only or [i for i in spec_ids() if is_series(i)]) if f not in P['facebook']]
    for fid in sorted(todo, key=series_slot):
        slot = series_slot(fid)
        if done >= limit: break
        if not t + dt.timedelta(hours=1) < slot < t + dt.timedelta(days=28): print(f'{fid}: {iso(slot)} is too near or too far, left alone'); continue
        if slot_taken(P, 'facebook', slot): print(f'{fid}: slot {iso(slot)} is taken, left alone'); continue
        if f'{fid}.mp4' not in have: print(f'{fid}: no finished video, left alone'); continue
        m = meta(fid); mp4, jpg = PB.fetch(fid, have[f'{fid}.mp4'])
        text = m['cap'] + '\n\nAI-narrated. ' + m.get('credit', 'Original paper-collage art.')
        try: vid = PF.fb_reel(os.environ['FB_PAGE_ID'], os.environ['META_PAGE_TOKEN'], mp4, text, m['title'].replace('#shorts', '').strip(), at=slot)
        except Exception as e: print(f'::error::{fid}: {e}'); return 1   # stop at the first problem: look before anything is tried twice
        P['facebook'][fid] = {'when': iso(slot), 'postId': vid, 'src': SRC}; save_posted(P); done += 1
        print(f'{fid}: Facebook posts it at {iso(slot)} -> {vid}', flush=True)
        os.remove(mp4)
    print(f'scheduled {done}'); return 0

def check():
    if os.environ.get('META_REFUSED'):   # without the key nothing can be seen: that is not the same as "not out"
        print("Meta did not accept the key, so Facebook can't be asked. Look with Buffer's list_posts (docs/BOOKING.md)."); return 0
    t = now(); bad = 0
    for fid, v in load_posted()['facebook'].items():
        if v.get('src') != SRC: continue
        age = t - parse(v['when'])
        if not dt.timedelta(minutes=30) < age < dt.timedelta(hours=48): continue
        try: live = PF.fb_video(v['postId'], os.environ['META_PAGE_TOKEN']).get('published')
        except Exception as e: live = False; print(e)
        print(fid, v['when'], 'is out' if live else 'NOT OUT')
        if not live: print(f'::error::Facebook did not post {fid}, planned for {v["when"]}'); bad = 1
    return bad

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['check']: sys.exit(check())
    if a[:1] != ['book']: sys.exit(__doc__)
    n = [int(x) for x in a[1:] if x.isdigit()]
    sys.exit(book(n[0] if n else 25, [x for x in a[1:] if not x.isdigit()]))
