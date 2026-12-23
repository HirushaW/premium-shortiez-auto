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
    """File name -> release: "media" holds what render.yml made, "series" the finished animated series."""
    out = {}
    for rel in ('media', 'series'):
        r = sh('gh', 'release', 'view', rel, '--json', 'assets', check=False)
        if r.returncode == 0: out.update({a['name']: rel for a in json.loads(r.stdout)['assets']})
    return out

def fetch(fid, release):
    sh('gh', 'release', 'download', release, '-p', f'{fid}.*', '-D', MEDIA, '--clobber')
    return f'{MEDIA}/{fid}.mp4', f'{MEDIA}/{fid}.jpg'

def post(platform, fid, release):
    m = meta(fid); mp4, jpg = fetch(fid, release)
    note = '\n\nAI-narrated. ' + m.get('credit', 'Original paper-collage art.')
    cap = m['cap'] + note + ' #premiumshortiez'
    if DRY: return 'dry-run'
    if platform == 'facebook': return PF.fb_reel(os.environ['FB_PAGE_ID'], os.environ['META_PAGE_TOKEN'], mp4, m['cap'] + note, m['title'].replace('#shorts', '').strip())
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
            try: pid = post(p, fid, have_assets[f'{fid}.mp4'])
            except Exception as e:
                print(f'::error::{p} {fid}: {e}'); pid = None
                if p == 'facebook':  # an error does not always mean it is not live (platforms._recent); Instagram checks this itself
                    try: time.sleep(30); pid = PF.fb_find(os.environ['FB_PAGE_ID'], os.environ['META_PAGE_TOKEN'], meta(fid)['cap'], hours=1)
                    except Exception as q: print('check failed:', q)
                if not pid: continue
            P[p][fid] = {'when': iso(s), 'postId': pid, 'src': 'api', 'postedAt': iso(now())}
            if not DRY: save_posted(P)
            print(f'{p} {iso(s)}: posted {fid} -> {pid}'); done += 1
    print(f'posted {done}')

if __name__ == '__main__': main()
