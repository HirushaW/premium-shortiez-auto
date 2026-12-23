"""Shared helpers for the Premium Shortiez automation (stdlib only)."""
import json, os, re, subprocess, datetime as dt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SLOTS = json.load(open(f'{ROOT}/pipeline/ops/slots.json'))
POSTED = f'{ROOT}/state/posted.json'
PLATFORMS = ['youtube', 'instagram', 'facebook']
STOP = {'the', 'a', 'of', 'to', 'in', 'on', 'and', 'for', 'day', 'is', 'you', 'what', 'if'}


def now():
    return dt.datetime.now(dt.timezone.utc)

def parse(iso):
    d = dt.datetime.fromisoformat(iso.replace('Z', '+00:00'))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)

def iso(d):
    return d.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')

def load_posted():
    P = json.load(open(POSTED)) if os.path.exists(POSTED) else {}
    for p in PLATFORMS: P.setdefault(p, {})
    return P

def save_posted(P):
    json.dump(P, open(POSTED, 'w'), indent=1, sort_keys=True)

def num(fid):
    return int(re.match(r's(\d+)', fid).group(1))

def spec_ids():
    return sorted((f[:-5] for f in os.listdir(f'{ROOT}/pipeline/specs') if re.match(r's\d+-.*\.json$', f)), key=num)

def spec(fid):
    return json.load(open(f'{ROOT}/pipeline/specs/{fid}.json'))

def meta(fid):
    p = f'{ROOT}/videos/{fid}/meta.json'
    return json.load(open(p)) if os.path.exists(p) else {}

def is_series(fid):
    p = f'{ROOT}/pipeline/specs/{fid}.json'
    return os.path.exists(p) and spec(fid).get('style') == 'series'

def topic_tokens(fid):
    return {t for t in fid.split('-', 1)[1].split('-') if t not in STOP and not t.isdigit() and len(t) > 2}

def slots_between(platform, start, end):
    """All slot datetimes of a platform with start < slot <= end (UTC)."""
    c = SLOTS[platform]; out = []
    d = start.replace(hour=0, minute=0, second=0, microsecond=0) - dt.timedelta(days=1)
    while d <= end:
        for t in c['times_utc']:
            h, m = map(int, t.split(':'))
            s = d + dt.timedelta(hours=h, minutes=m)
            if start < s <= end and all(s >= parse(f) for f in (c.get('from'), c.get('time_from', {}).get(t)) if f): out.append(s)
        d += dt.timedelta(days=1)
    return sorted(out)

def slot_taken(P, platform, slot):
    # posted.json lists every booking exactly (checked against vidIQ, Buffer and YouTube on 22 Dec 2026).
    return any(abs((parse(v['when']) - slot).total_seconds()) < 1800 for v in P[platform].values())

def eligible(P, platform, fid, slot, extra=()):
    """Rules gate (metadata level): not posted here, series allowed, meta present, no same topic within 21 days."""
    if fid in P[platform] or not meta(fid): return False
    try: sp = spec(fid)
    except Exception: return False
    if sp.get('series') in SLOTS['blocked_series']: return False
    tk = topic_tokens(fid); tg = (meta(fid).get('tags') or [''])[0].lower()
    others = [(i, v['when']) for i, v in P[platform].items()] + list(extra)
    for oid, when in others:
        if oid == fid: continue
        if sp.get('style') == 'series' and num(oid) >= 501 and is_series(oid): continue   # playlist episodes are planned by hand: never let one push out another
        if abs((parse(when) - slot).days) >= SLOTS['min_gap_days_same_topic']: continue
        otg = (meta(oid).get('tags') or ['-'])[0].lower() if meta(oid) else '-'
        if len(tk & topic_tokens(oid)) >= 2 or (tg and tg == otg and tg not in ('what if', 'finally solved', 'history unboxed')):
            return False
    return True

def series_slot(fid):
    """Planned slot of an animated-series Short. s501 to s506 are the first episodes of the six playlists, s507 to s512
    the second ones, and so on: three playlists on one day, the other three on the next. Inside a day the order moves on by one
    each round, so every playlist gets every posting time and times can be compared fairly (docs/POSTING_TIMES.md)."""
    n = num(fid) - 501; rnd = n // 6; day = rnd * 2 + n % 6 // 3
    h, m = map(int, SLOTS['youtube']['times_utc'][(n % 3 + rnd) % 3].split(':'))
    return parse(SLOTS['series_from']) + dt.timedelta(days=day, hours=h, minutes=m)

def candidates(P, platform, slot=None):
    """Order in which Shorts are used: everything this platform may take and has not had yet (slots.json: min_id, also).
    Finished Shorts of the animated series (addseries.py) come first: the one planned for this slot, then any that
    missed its own slot. A later episode waits for its own slot. After them:
    New look (style v2) first, oldest first. Slots other than the daily new-look time use the older Shorts
    while only a few new ones are waiting, so that every day has at least one new-look Short."""
    c = SLOTS[platform]
    ids = [i for i in spec_ids() if (num(i) >= c['min_id'] or i in c.get('also', [])) and i not in P[platform]]
    style = {i: spec(i).get('style') for i in ids}
    series = sorted((i for i in ids if style[i] == 'series' and (not slot or series_slot(i) <= slot)), key=lambda i: (series_slot(i) != slot, series_slot(i)))
    new = [i for i in ids if style[i] == 'v2']; old = [i for i in ids if style[i] not in ('v2', 'series')]
    if slot and slot.strftime('%H:%M') != SLOTS['new_look_time'] and len(new) <= SLOTS['new_look_reserve']: return series + old + new
    return series + new + old

def assign(P, platform, slots):
    """Deterministic fill of the given slots with candidates -> [(slot, id)]."""
    out = []; used = []
    for s in slots:
        for fid in candidates(P, platform, s):
            if fid in [u[0] for u in used]: continue
            if eligible(P, platform, fid, s, extra=used):
                out.append((s, fid)); used.append((fid, iso(s))); break
    return out

def sh(*a, check=True, **k):
    return subprocess.run(a, check=check, text=True, capture_output=True, **k)
