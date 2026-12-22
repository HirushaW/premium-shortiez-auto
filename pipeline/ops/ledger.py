#!/usr/bin/env python3
"""Premium Shortiez production ledger + gatekeeper. Stdlib only (ffmpeg/ffprobe for QC).

Single source of truth: /mnt/project-files/pipeline/ops/ledger.json  (atomic writes, idempotent commands)

  ledger.py seed                      rebuild/merge from videos/*/meta.json + videos/SCHEDULE.md (safe to re-run)
  ledger.py status                    what is booked per platform, open slots, ready and unrendered Shorts
  ledger.py plan [--days N]           JSON work plan for the daily run (open slots, candidates, renders needed)
  ledger.py qc <id> [...]             rules gate: bright frame 0, cover, meta, series, duration, label blacklist
  ledger.py check <id> <platform> <iso>   21-day topic repeat + already-booked check (exit 1 if blocked)
  ledger.py book <platform> <id> <iso> <postId> [uploadId]   record a booking (idempotent on platform+id)
  ledger.py unbook <platform> <id>    forget a booking (when a post is deleted/replaced)
  ledger.py log "<text>"              append a line to the run log in the ledger
"""
import json, os, re, sys, glob, subprocess, datetime as dt, tempfile
ROOT = '/mnt/project-files'
V = f'{ROOT}/videos'
OPS = f'{ROOT}/pipeline/ops'
LED = f'{OPS}/ledger.json'
CFG = json.load(open(f'{OPS}/slots.json'))
PLATFORMS = ['youtube', 'instagram', 'facebook']
BAD_LABEL_PICS = {  # pictures with baked-in text that is wrong outside their own Short
    'ship_wreck.png': ['s20'], 'stopwatch.png': [], 'camera_proto.png': [], 'house_fly.png': [], 'laptop.png': [],
}
STOP = {'the', 'a', 'of', 'to', 'in', 'on', 'and', 'for', 'day', 'is', 'you', 'what', 'if'}

def now(): return dt.datetime.now(dt.timezone.utc)
def parse(iso): 
    d = dt.datetime.fromisoformat(iso.replace('Z', '+00:00'))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
def utc(iso): return parse(iso).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')

def load():
    if os.path.exists(LED): return json.load(open(LED))
    return {'version': 1, 'bookings': [], 'log': []}
def save(L):
    fd, p = tempfile.mkstemp(dir=OPS, suffix='.tmp')
    with os.fdopen(fd, 'w') as f: json.dump(L, f, indent=1, sort_keys=True)
    os.replace(p, LED)

def folders():
    return sorted(os.path.basename(p.rstrip('/')) for p in glob.glob(f'{V}/s*/') if re.match(r's\d+-', os.path.basename(p.rstrip('/'))))
def num(fid): return int(re.match(r's(\d+)', fid).group(1))
def resolve(x):
    if os.path.isdir(f'{V}/{x}'): return x
    m = [f for f in folders() if f.startswith(x + '-')]
    return m[0] if len(m) == 1 else x
def meta(fid):
    p = f'{V}/{fid}/meta.json'
    return json.load(open(p)) if os.path.exists(p) else {}
def spec(fid):
    p = f'{ROOT}/pipeline/specs/{fid}.json'
    return json.load(open(p)) if os.path.exists(p) else {}
def topic_tokens(fid):
    return {t for t in re.split(r'-', fid.split('-', 1)[1]) if t not in STOP and not t.isdigit() and len(t) > 2}

def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except ValueError: return 0.0
def luma(path, t):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', path, '-frames:v', '1', '-vf', 'scale=64:114,format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    b = r.stdout
    return sum(b) / len(b) if b else -1

QCC = f'{OPS}/qc_cache.json'
def qc(fid):
    """Cached wrapper: re-runs the (slow) ffmpeg checks only when a file changed."""
    d = f'{V}/{fid}'
    sig = [os.path.getmtime(f'{d}/{f}') if os.path.exists(f'{d}/{f}') else 0 for f in ('video.mp4', 'video_cover.mp4', 'thumb.jpg', 'meta.json')] + [os.path.getmtime(f'{ROOT}/pipeline/specs/{fid}.json') if os.path.exists(f'{ROOT}/pipeline/specs/{fid}.json') else 0]
    try: C = json.load(open(QCC))
    except Exception: C = {}
    if fid in C and C[fid]['sig'] == sig: return C[fid]['ok'], C[fid]['pr']
    ok, pr = _qc(fid); C[fid] = {'sig': sig, 'ok': ok, 'pr': pr}
    fd, p = tempfile.mkstemp(dir=OPS, suffix='.tmp')
    with os.fdopen(fd, 'w') as f: json.dump(C, f)
    os.replace(p, QCC); return ok, pr

def _qc(fid):
    pr = []; d = f'{V}/{fid}'
    sp, mt = spec(fid), meta(fid)
    if sp.get('series') in CFG['blocked_series']: pr.append(f"series {sp['series']} is blocked")
    for f in ('video.mp4', 'video_cover.mp4', 'thumb.jpg', 'meta.json'):
        if not os.path.exists(f'{d}/{f}'): pr.append(f'missing {f}')
    if pr: return False, pr
    if os.path.getmtime(f'{d}/video_cover.mp4') < os.path.getmtime(f'{d}/video.mp4'): pr.append('video_cover.mp4 older than video.mp4 (re-run cover_frame.py)')
    if os.path.getmtime(f'{d}/thumb.jpg') < os.path.getmtime(f'{d}/video.mp4') - 1: pr.append('thumb.jpg older than video.mp4 (re-run thumbs.py)')
    dur = probe(f'{d}/video_cover.mp4')
    lo, hi = CFG['duration_s']
    if not lo <= dur <= hi: pr.append(f'duration {dur:.1f}s outside {lo}-{hi}s')
    l5 = luma(f'{d}/video_cover.mp4', 0.17)   # first real frame after the 3-frame cover
    need = CFG['min_frame0_luma_v2'] if sp.get('style') == 'v2' else CFG['min_frame0_luma']   # v2 opens on a full scene, which may be space or night
    if l5 < need: pr.append(f'frame 0 too dark (luma {l5:.0f} < {need})')
    for k in ('title', 'cap', 'description', 'tags'):
        if not mt.get(k): pr.append(f'meta.json missing {k}')
    if mt.get('title') and len(mt['title']) > 100: pr.append('title > 100 chars')
    if 'synthetic' not in mt.get('description', '').lower() and 'AI) voice' not in mt.get('description', ''): pr.append('description lacks AI-voice disclosure')
    pics = {st.get('pic') for st in sp.get('stations', [])}
    for pic in pics:
        for bad, ok_ids in BAD_LABEL_PICS.items():
            if pic and f'{pic}.png' == bad and not any(fid.startswith(o + '-') for o in ok_ids): pr.append(f'picture {bad} has a baked-in label; use the *_plain version')
    return not pr, pr

def bookings(L, fid=None, platform=None):
    return [b for b in L['bookings'] if (fid is None or b['id'] == fid) and (platform is None or b['platform'] == platform)]

def topic_conflicts(L, fid, platform, when):
    out = []; w = parse(when); tk = topic_tokens(fid); tg = (meta(fid).get('tags') or [''])[0].lower()
    for b in bookings(L, platform=platform):
        if b['id'] == fid: continue
        gap = abs((parse(b['when']) - w).days)
        if gap >= CFG['min_gap_days_same_topic']: continue
        ot = topic_tokens(b['id']); otg = (meta(b['id']).get('tags') or ['-'])[0].lower()
        if len(tk & ot) >= 2 or (tg and tg == otg and tg not in ('what if', 'finally solved', 'history unboxed')):
            out.append(f"{b['id']} on {b['when']} ({gap} d apart, shared {sorted(tk & ot) or tg})")
    return out

def slots(platform, start, days):
    c = CFG[platform]; out = []
    d0 = start.replace(hour=0, minute=0, second=0, microsecond=0)
    for i in range(days + 1):
        for t in c['times_utc']:
            h, m = map(int, t.split(':'))
            s = d0 + dt.timedelta(days=i, hours=h, minutes=m)
            if s > start + dt.timedelta(minutes=30): out.append(s)
    return out

def open_slots(L, platform, days):
    bs = bookings(L, platform=platform)
    taken = {utc(b['when']) for b in bs}
    # Only slots AFTER the latest recorded booking are "open": gaps before it may be old bookings the seed could not parse.
    last = max((b['when'] for b in bs if parse(b['when']) > now()), default='')
    return [s.strftime('%Y-%m-%dT%H:%MZ') for s in slots(platform, now(), days) if s.strftime('%Y-%m-%dT%H:%MZ') not in taken and s.strftime('%Y-%m-%dT%H:%MZ') > last]

def cmd_seed():
    L = load(); have = {(b['platform'], b['id']) for b in L['bookings']}; added = 0
    ids = folders(); head = ''
    pat = re.compile(r'(\d{1,2}) Dec (\d\d:\d\d)\s*(Z|SL)?\s+(s\d+(?:-[a-z0-9-]+)?)')
    for line in open(f'{V}/SCHEDULE.md'):
        if line.startswith('#'): head = line.lower()
        m = pat.search(line)
        if not m: continue
        day, hm, tz, sid = m.groups(); fid = resolve(sid)
        if fid not in ids: continue
        low = (head + line).lower()
        plat = 'instagram' if ('instagram' in low and 'youtube' not in head) or tz == 'SL' and 'instagram' in low else 'youtube' if (tz == 'Z' or 'youtube' in low) else None
        if not plat or (plat, fid) in have: continue
        iso = f'2026-12-{int(day):02d}T{hm}:00+05:30' if tz == 'SL' else f'2026-12-{int(day):02d}T{hm}:00+00:00'
        uu = re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', line)
        L['bookings'].append({'platform': plat, 'id': fid, 'when': utc(iso), 'postId': uu[0] if uu else '', 'uploadId': uu[1] if len(uu) > 1 else '', 'src': 'seed'})
        have.add((plat, fid)); added += 1
    save(L); print(f'seed: +{added} bookings, {len(L["bookings"])} total, {len(ids)} Shorts on disk')

def cmd_status():
    L = load(); print(f'{len(folders())} Shorts on disk, {len(L["bookings"])} bookings')
    for p in PLATFORMS:
        bs = sorted(bookings(L, platform=p), key=lambda b: b['when'])
        fut = [b for b in bs if parse(b['when']) > now()]
        print(f'{p:9} booked-through {fut[-1]["when"] if fut else "NOTHING FUTURE"}  future={len(fut)}')

def frontier(L, platform):
    return max((num(b['id']) for b in bookings(L, platform=platform)), default=0)

def candidates(L, platform):
    """Unbooked Shorts, newest first. Those numbered below the platform's frontier (highest booked id) may have been
    posted before the ledger existed (seed is best effort): flagged legacy, verify in SCHEDULE.md before booking."""
    out = []
    for fid in reversed(folders()):
        sp = spec(fid)
        if sp.get('series') in CFG['blocked_series'] or not sp: continue
        if bookings(L, fid, platform): continue
        out.append(fid)
    return out

def cmd_plan(days):
    L = load(); plan = {'generated': now().strftime('%Y-%m-%dT%H:%MZ'), 'platforms': {}}
    for p in PLATFORMS:
        c = CFG[p]; need = open_slots(L, p, c["book_ahead_days"] + (0 if p == "youtube" else 0))
        cands = []
        for fid in candidates(L, p):
            ok, pr = qc(fid)
            cands.append({'id': fid, 'qc_ok': ok, 'problems': pr, 'legacy_unverified': num(fid) < frontier(L, p)})
        ready = [c_ for c_ in cands if c_['qc_ok']]; fresh = [r for r in ready if not r['legacy_unverified']]; todo = [c_ for c_ in cands if not c_['qc_ok'] and c_['problems'] != ['series EF is blocked']]
        plan['platforms'][p] = {'via': c['via'], 'open_slots': need[:c.get('max_new_per_run', 99) if p == 'youtube' else 99],
                                'ready_unbooked_new': [r['id'] for r in fresh][:len(need) + 3], 'ready_legacy_verify_first': [r['id'] for r in ready if r['legacy_unverified']][:6], 'frontier': 's%d' % frontier(L, p), 'needs_rerender_or_fix': todo[:8], 'shortfall': max(0, len(need) - len(fresh))}
    tot = max(v['shortfall'] for v in plan['platforms'].values())
    plan['write_new_shorts'] = tot
    print(json.dumps(plan, indent=1))

def cmd_check(fid, platform, when):
    fid = resolve(fid); L = load(); bad = False
    if bookings(L, fid, platform): print('ALREADY BOOKED', bookings(L, fid, platform)[0]['when']); bad = True
    c = topic_conflicts(L, fid, platform, when)
    if c: print('TOPIC REPEAT within 21 days:', *c, sep='\n  '); bad = True
    ok, pr = qc(fid)
    if not ok: print('QC FAIL:', *pr, sep='\n  '); bad = True
    if not bad: print('OK')
    sys.exit(1 if bad else 0)

def cmd_book(platform, fid, when, post, upload=''):
    assert platform in PLATFORMS; fid = resolve(fid); L = load()
    for b in L['bookings']:
        if b['platform'] == platform and b['id'] == fid:
            b.update(when=utc(when), postId=post, uploadId=upload or b.get('uploadId', '')); save(L); print('updated', platform, fid); return
    L['bookings'].append({'platform': platform, 'id': fid, 'when': utc(when), 'postId': post, 'uploadId': upload, 'src': 'run'}); save(L); print('booked', platform, fid, utc(when))

def cmd_unbook(platform, fid):
    fid = resolve(fid); L = load(); n = len(L['bookings'])
    L['bookings'] = [b for b in L['bookings'] if not (b['platform'] == platform and b['id'] == fid)]; save(L); print('removed', n - len(L['bookings']))

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    c = a[0]
    if c == 'seed': cmd_seed()
    elif c == 'status': cmd_status()
    elif c == 'plan': cmd_plan(int(a[a.index('--days') + 1]) if '--days' in a else 6)
    elif c == 'qc':
        rc = 0
        for x in a[1:]:
            ok, pr = qc(resolve(x)); print(('PASS ' if ok else 'FAIL ') + resolve(x), *pr, sep='\n  ' if pr else ''); rc |= (not ok)
        sys.exit(rc)
    elif c == 'check': cmd_check(*a[1:4])
    elif c == 'book': cmd_book(*a[1:])
    elif c == 'unbook': cmd_unbook(*a[1:3])
    elif c == 'log':
        L = load(); L['log'].append(f'{now():%Y-%m-%dT%H:%MZ} {a[1]}'); L['log'] = L['log'][-200:]; save(L)
    else: print(__doc__)
