"""Times of the finished voice <-> times the shots were planned on"""
import difflib
def warp(a, b, cuts=()):
    wa, wb = a['words'], b['words']; key = lambda w: [x['w'].lower().strip('.,?!') for x in w]; ka, kb = key(wa), key(wb)
    P = [(wb[j + n]['t0'], wa[i + n]['t0']) for i, j, m in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_matching_blocks() for n in range(m)]; assert len(P) == len(kb), 'new words that have no shot'
    first = [(0, max(0, P[0][1] - P[0][0]))]; out = [p for p in P if not any(c <= p[1] < d for c, d in cuts)]
    for c, d in cuts: n, p = min(q for q in out if q[1] >= d); x = n - min(p - d, .3); first, add = ([], [(0, d + 1e-6)]) if c == 0 else (first, [(x - 1e-4, c - 1e-3), (x, d + 1e-6)]); out += add
    out = sorted(first + out + [(wb[-1]['t1'], wa[-1]['t1']), (b['duration'], a['duration'])]); return [q[0] for q in out], [q[1] for q in out]
