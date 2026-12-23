#!/usr/bin/env python3
"""The designed picture posts (two a day, times in pipeline/ops/slots.json) on Facebook and Instagram (specs in pipeline/posts/specs, record in state/posts.json).
  dailypost.py status             how many finished posts are waiting
  dailypost.py render             draw the pictures the next 44 h need and store them in the release "media" (render workflow)
  dailypost.py keep               release files that must not be cleaned up yet
  dailypost.py publish [--dry]    post what is due (publish workflow); a platform that failed is tried again by the next runs, 3 times at most
  dailypost.py check <id>         draw a post, let Facebook and Instagram accept the pictures, publish nothing, clean up
Env for publish/check: META_PAGE_TOKEN FB_PAGE_ID IG_USER_ID"""
import os, sys, json, glob, tempfile, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, SLOTS, now, parse, iso, slots_between, sh
SPECS = f'{ROOT}/pipeline/posts/specs'
STATE = f'{ROOT}/state/posts.json'
WINDOW_H = 12  # a missed slot is caught up for this long (the clock may only come round again in the afternoon)
TRIES = 3
BOTH = ('facebook', 'instagram')

def load(): return json.load(open(STATE)) if os.path.exists(STATE) else {}
def save(S): json.dump(S, open(STATE, 'w'), indent=1, sort_keys=True)
def spec(pid): return json.load(open(f'{SPECS}/{pid}.json'))
def ids(): return sorted((os.path.basename(f)[:-5] for f in glob.glob(f'{SPECS}/p*.json')), key=lambda i: int(i[1:].split('-')[0]))
def waiting(S): return [i for i in ids() if i not in S]
def files(pid): return [f'{pid}.{n}.jpg' for n in range(1, len(spec(pid)['slides']) + 1)]
def caption(sp): return f"{sp['cap']}\n\n{sp['src']}"

def todo(S, t):
    """What to post now: an unfinished post from the last hours, or the next waiting one if a slot has passed.
    The two slots are 13 h apart, more than WINDOW_H, so a missed one can never push two posts out in the same run."""
    recent = [(i, v) for i, v in S.items() if parse(v['when']) > t - dt.timedelta(hours=WINDOW_H)]
    for i, v in recent:
        if any(p not in v for p in BOTH) and v.get('tries', 0) < TRIES: return i, v
    due = [s for s in slots_between('posts', t - dt.timedelta(hours=WINDOW_H), t) if not any(parse(v['when']) == s for v in S.values())]
    w = waiting(S)
    return (w[0], {'when': iso(due[-1])}) if due and w else None

def needed(S, hours=44):
    t = now(); open_ = [i for i, v in S.items() if any(p not in v for p in BOTH) and v.get('tries', 0) < TRIES and parse(v['when']) > t - dt.timedelta(hours=WINDOW_H)]
    n = len([s for s in slots_between('posts', t - dt.timedelta(hours=WINDOW_H), t + dt.timedelta(hours=hours)) if not any(parse(v['when']) == s for v in S.values())])
    return open_ + waiting(S)[:n]

def draw(pid, out):
    r = sh('node', f'{ROOT}/pipeline/posts/render.js', f'{SPECS}/{pid}.json', out, check=False)
    if r.returncode: raise RuntimeError((r.stderr or r.stdout)[-800:])
    fs = [f'{out}/{n}' for n in files(pid)]
    for n, f in enumerate(fs, 1): os.replace(f'{out}/{n}.jpg', f)
    return fs

def render(S):
    bad = 0
    have = {a['name'] for a in json.loads(sh('gh', 'release', 'view', 'media', '--json', 'assets').stdout)['assets']}
    for pid in needed(S):
        if set(files(pid)) <= have: print(pid, 'is ready'); continue
        try: sh('gh', 'release', 'upload', 'media', *draw(pid, tempfile.mkdtemp()), '--clobber'); print(pid, 'drawn')
        except Exception as e: print(f'::error::{pid}: {getattr(e, "stderr", None) or e}'); bad = 1
    return bad

def fetch(pid):
    d = tempfile.mkdtemp(); sh('gh', 'release', 'download', 'media', '-p', f'{pid}.*.jpg', '-D', d); fs = [f'{d}/{n}' for n in files(pid)]
    if not all(map(os.path.exists, fs)): raise RuntimeError('pictures are missing in the release')
    return fs

def publish(S, dry):
    import platforms as PF
    if not (os.environ.get('META_PAGE_TOKEN') and os.environ.get('IG_USER_ID')): print('daily post: no credentials, skipped'); return 0
    job = todo(S, now())
    if not job: print('daily post: nothing due'); return 0
    pid, rec = job; sp = spec(pid); print('daily post:', pid)
    if dry: return 0
    page, ig, tok = os.environ['FB_PAGE_ID'], os.environ['IG_USER_ID'], os.environ['META_PAGE_TOKEN']; alts = [s['alt'] for s in sp['slides']]; bad = 0
    if rec.get('tries'):  # an earlier run got an error: look first whether the post is live after all
        for name, find in (('instagram', lambda: PF.ig_find(ig, tok, caption(sp))), ('facebook', lambda: PF.fb_find(page, tok, caption(sp)))):
            if name in rec: continue
            live = find()  # if even this fails, the run stops here: better no post than the same post twice
            if live: rec[name] = live; rec.setdefault('postedAt', iso(now())); S[pid] = rec; save(S); print(name, 'was live already ->', live)
        if all(p in rec for p in BOTH): return 0
    try: photos = PF.fb_photos(page, tok, fetch(pid), alts)   # the pictures go to Facebook once; Instagram reads them from there
    except Exception as e: print(f'::error::daily post {pid}: {e}'); photos = None; bad = 1
    rec['tries'] = rec.get('tries', 0) + 1
    for name, go in (('instagram', lambda: PF.ig_images(ig, tok, [p['url'] for p in photos], caption(sp), alts)), ('facebook', lambda: PF.fb_photo_post(page, tok, [p['id'] for p in photos], caption(sp)))):
        if name in rec or not photos: continue
        try: rec[name] = go(); rec['postedAt'] = iso(now()); print(name, '->', rec[name])
        except Exception as e: print(f'::error::daily post {name} {pid}: {e}'); bad = 1
        S[pid] = rec; save(S)
    S[pid] = rec; save(S); return bad

def check(pid):
    import platforms as PF
    page, ig, tok = os.environ['FB_PAGE_ID'], os.environ['IG_USER_ID'], os.environ['META_PAGE_TOKEN']; sp = spec(pid); alts = [s['alt'] for s in sp['slides']]
    photos = PF.fb_photos(page, tok, draw(pid, tempfile.mkdtemp()), alts); print('Facebook accepted', len(photos), 'hidden picture(s)')
    try: print('Instagram accepted the post, container', PF.ig_images(ig, tok, [p['url'] for p in photos], caption(sp), alts, publish=False), '(not published, expires in 24 h)')
    finally:
        for p in photos: PF.fb_delete(p['id'], tok)
        print('hidden pictures deleted')

if __name__ == '__main__':
    a = sys.argv[1:] or ['status']; S = load()
    if a[0] == 'render': sys.exit(render(S))
    elif a[0] == 'keep': print('\n'.join(f for i in needed(S, 72) for f in files(i)))
    elif a[0] == 'publish': sys.exit(publish(S, '--dry' in a))
    elif a[0] == 'check': check(a[1])
    else:
        last = max(S.items(), key=lambda x: x[1]['when'], default=None)
        print(f'daily posts at {SLOTS["posts"]["times_utc"]} UTC, posted={len(S)}, waiting={len(waiting(S))}', waiting(S), '| last:', last)
