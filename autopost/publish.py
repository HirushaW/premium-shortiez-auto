#!/usr/bin/env python3
"""Post whatever slot is due, on every platform whose credentials are present. Idempotent: state/posted.json is the record.
Env: META_PAGE_TOKEN FB_PAGE_ID IG_USER_ID (Facebook+Instagram), YT_CLIENT_ID YT_CLIENT_SECRET YT_REFRESH_TOKEN + YT_API_UPLOAD=1 (YouTube).
Usage: publish.py [--dry]"""
import os, sys, json, datetime as dt
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import platforms as PF

DRY = '--dry' in sys.argv
WINDOW_H = 9
MEDIA = '/tmp/media'; os.makedirs(MEDIA, exist_ok=True)

def have(platform):
    e = os.environ
    return {'facebook': bool(e.get('META_PAGE_TOKEN') and e.get('FB_PAGE_ID')),
            'instagram': bool(e.get('META_PAGE_TOKEN') and e.get('IG_USER_ID')),
            'youtube': bool(e.get('YT_REFRESH_TOKEN') and e.get('YT_CLIENT_ID') and e.get('YT_API_UPLOAD') == '1')}[platform]

def assets():
    r = sh('gh', 'release', 'view', 'media', '--json', 'assets', check=False)
    if r.returncode: return set()
    return {a['name'] for a in json.loads(r.stdout)['assets']}

def fetch(fid):
    sh('gh', 'release', 'download', 'media', '-p', f'{fid}.*', '-D', MEDIA, '--clobber')
    return f'{MEDIA}/{fid}.mp4', f'{MEDIA}/{fid}.jpg'

def post(platform, fid, slot):
    m = meta(fid); mp4, jpg = fetch(fid)
    cap = m['cap'] + '\n\nAI-narrated, original paper-collage art. #premiumshortiez'
    if DRY: return 'dry-run'
    if platform == 'facebook': return PF.fb_reel(os.environ['FB_PAGE_ID'], os.environ['META_PAGE_TOKEN'], mp4, m['cap'] + '\n\nAI-narrated, original paper-collage art.', m['title'].replace('#shorts', '').strip())
    if platform == 'instagram': return PF.ig_reel(os.environ['IG_USER_ID'], os.environ['META_PAGE_TOKEN'], mp4, cap)
    vid, priv = PF.yt_short(mp4, m['title'], m['description'], m.get('tags', []), jpg)
    if priv != 'public': print(f'::warning::YouTube stored {fid} as {priv} (API project not audited yet)')
    return vid

def main():
    P = load_posted(); t = now(); have_assets = assets(); done = 0
    for p in PLATFORMS:
        if not have(p): print(f'{p}: no credentials, skipped'); continue
        due = [s for s in slots_between(p, t - dt.timedelta(hours=WINDOW_H), t) if not slot_taken(P, p, s)]
        for s in due:
            ok = [f for f in candidates(P, p, s) if eligible(P, p, f, s) and f'{f}.mp4' in have_assets]
            if not ok: print(f'{p} {iso(s)}: nothing rendered and eligible, skipped (plan.py render-list shows what is needed)'); continue
            fid = ok[0]
            try: pid = post(p, fid, s)
            except Exception as e:
                print(f'::error::{p} {fid}: {e}'); continue
            P[p][fid] = {'when': iso(s), 'postId': pid, 'src': 'api', 'postedAt': iso(now())}
            if not DRY: save_posted(P)
            print(f'{p} {iso(s)}: posted {fid} -> {pid}'); done += 1
    print(f'posted {done}')

if __name__ == '__main__': main()
