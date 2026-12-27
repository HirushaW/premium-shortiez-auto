"""Flag own posts at 2x+ their platform's median (last 14 days). Writes state/outliers.md for the daily brain."""
import json, statistics, datetime as dt
d = json.load(open('state/stats.json'))
now = dt.datetime.now(dt.timezone.utc)
cut = now - dt.timedelta(days=14)
# YouTube began to show nearly every new Short to far more people on 24 Dec 2026, whatever the hook. Against older posts
# each new one would look like a winner, so Shorts are compared only with others posted since then.
SINCE = {'youtube': dt.datetime(2026, 12, 24, 15, tzinfo=dt.timezone.utc)}
MIN = 5   # with a median of 0 or 1, one single like would already make a "winner"
def counts(p, k):
    """Public, a day old (a fresh post has not had its views yet) and a Short: a booked video has 0 views and would drag the median down."""
    w = when(p)
    return (w is None or max(cut, SINCE.get(k, cut)) <= w <= now - dt.timedelta(days=1)) \
        and p.get('privacyStatus', 'public') == 'public' and not p.get('post')
def score(p, k): return p.get('views', 0) if k == 'youtube' else p.get('likes', 0) + 3 * p.get('comments', 0)
def when(p):
    try: return dt.datetime.fromisoformat(p['when'].replace('Z', '+00:00').replace('+0000', '+00:00'))
    except Exception: return None
out = ['# Own outliers (auto, from stats.json)', f'Generated {dt.datetime.now(dt.timezone.utc):%F}. Score: YouTube views; FB/IG likes+3*comments. Flag = 2x platform median over last 14 days (no verdict when the median is under 5). Only public Shorts at least a day old; YouTube only since 24 Dec 2026 15:00 UTC, when its reach rose for all of them.', '']
for k in ('youtube', 'facebook', 'instagram'):
    ps = [p for p in d.get(k, []) if counts(p, k)]
    if len(ps) < 5: out.append(f'- {k}: only {len(ps)} recent posts, no verdict'); continue
    m = statistics.median(score(p, k) for p in ps)
    if m < MIN: out.append(f'- {k}: median {m}, {len(ps)} posts: too small to tell a winner from chance, no verdict'); continue
    hits = sorted((p for p in ps if score(p, k) >= 2 * m), key=lambda p: -score(p, k))
    out.append(f'- {k}: median {m}, {len(ps)} posts, {len(hits)} outliers')
    for p in hits[:5]: out.append(f"  - {score(p, k)} ({score(p, k)/m:.1f}x) {p['caption'][:70]!r}")
open('state/outliers.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
