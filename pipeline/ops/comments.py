#!/usr/bin/env python3
"""Premium Shortiez comment agent: guardrail + ledger half. Stdlib only.

The agent session reads comments (browser / vidIQ) and writes replies; THIS script decides what is safe:

  comments.py budget                       replies/likes left today per platform
  comments.py triage < items.json          items: [{platform,post,id,author,text,likes}] -> action per item
  comments.py vet <platform> "<reply>"     exit 0 if reply passes the style + spam rules, else 1 + reason
  comments.py record <platform> <id> <like|reply|skip> ["reply text"]   log it (idempotent per platform+id)
  comments.py seen <platform> <id>         exit 0 if already handled

Actions from triage: reply (good, answerable), like (heart only), skip (silent), flag (needs Hirusha: abuse/sensitive, never answer).
State: /mnt/project-files/pipeline/ops/comments.json
"""
import json, os, re, sys, tempfile, random, datetime as dt
OPS = os.environ.get('PS_STATE', '/mnt/project-files/pipeline/ops')
F = f'{OPS}/comments.json'
LIMITS = {  # per UTC day: replies, likes. Low on purpose, new accounts get spam-filtered.
    'youtube': {'reply': 15, 'like': 40}, 'instagram': {'reply': 10, 'like': 40}, 'facebook': {'reply': 10, 'like': 40}}
RUN_MAX_REPLIES = 8           # per run, per platform
MIN_GAP_NOTE = 'wait 20-60 s between posted replies (browser), never burst'

BLOCK = re.compile(r"""(
 \bhttps?://|www\.|\.com\b|\.ly\b|@\w{3,}\s*$|\bt\.me\b|whatsapp|telegram|dm\s*me|inbox|
 \bsub4sub\b|follow\s*(me|back)|check\s*(out)?\s*my|promo|giveaway|crypto|bitcoin|forex|invest|
 \bbet(ting)?\b|casino|loan|earn\s*\$|\$\d+|make\s*money|onlyfans|18\+|sex|porn|nude|
 \b(kill|die|suicide|rape|nazi|hitler|terror|isis)\b|n[i1]gg|f[a@]gg?ot|retard|
 trump|biden|putin|modi|gaza|israel|palestin|ukrain|election|vote|democrat|republican|politic|
 religio|allah|jesus|god\s+is|islam|christian|hindu|buddh|
 \bkids?\b|child|children|minor|underage|
 address|phone\s*number|password|otp|\bemail\b|gmail)""", re.I | re.X)
HATE = re.compile(r"\b(stupid|idiot|dumb|trash|garbage|scam|fake|clickbait|bot|ai\s*slop|shit|fuck|bitch|asshole|suck|hate|cringe|worst|unsubscribe|report)\b", re.I)
SPAM_ONLY = re.compile(r"^[\W\d_]*$")
QUESTION = re.compile(r"\?|\b(how|why|what|when|where|which|who|is it true|really)\b", re.I)
PRAISE = re.compile(r"\b(love|great|amazing|awesome|cool|nice|good|best|interesting|wow|thanks|thank you|fascinating|mind\s*blown|insane|crazy)\b|[❤🔥👏😍🤯]", re.I)
PROMISE = re.compile(r"\b(i promise|guarantee|will make|next video|part 2|i'?ll (make|do|post|cover)|we'?ll (make|do|post|cover)|coming soon|subscribe|follow us|link in|giveaway|dm)\b", re.I)
PERSONAL = re.compile(r"\b(my name|i live|we live|our team|my age|i am \d+|born in|my (city|country|school|job))\b", re.I)
CANNED = ['great question', 'thanks for watching', 'thank you for watching', 'glad you liked', 'as an ai', 'i appreciate your comment']

def now(): return dt.datetime.now(dt.timezone.utc)
def today(): return now().strftime('%Y-%m-%d')
def load():
    return json.load(open(F)) if os.path.exists(F) else {'entries': []}
def save(S):
    fd, p = tempfile.mkstemp(dir=OPS, suffix='.tmp')
    with os.fdopen(fd, 'w') as f: json.dump(S, f, indent=1)
    os.replace(p, F)
def used(S, plat, kind):
    return sum(1 for e in S['entries'] if e['platform'] == plat and e['action'] == kind and e['ts'][:10] == today())
def seen(S, plat, cid): return any(e['platform'] == plat and e['id'] == cid for e in S['entries'])

def classify(t, likes=0):
    s = (t or '').strip()
    if not s or SPAM_ONLY.match(s) and not re.search(r'[❤🔥👏😍🤯😂]', s): return 'skip', 'empty/symbols'
    if BLOCK.search(s): return 'flag', 'link/scam/politics/religion/kids/sensitive keyword'
    if HATE.search(s): return 'skip', 'negative/abusive: do not feed it, never argue'
    if len(s) > 600: return 'skip', 'wall of text'
    if QUESTION.search(s) and len(s) >= 12: return 'reply', 'question'
    if PRAISE.search(s) or likes >= 2: return ('reply' if len(s) >= 25 else 'like'), 'praise'
    if len(s) >= 40: return 'reply', 'substantive comment (add a fact or a nod)'
    return 'like', 'short/neutral'

def vet(plat, reply):
    S = load(); r = reply.strip(); why = []
    words = len(r.split())
    if words < 2 or words > 38: why.append(f'length {words} words (want 3-38)')
    if len(r) > 280: why.append('over 280 chars')
    if BLOCK.search(r): why.append('contains link/sensitive keyword')
    if PROMISE.search(r): why.append('promise/CTA/subscribe ask')
    if PERSONAL.search(r): why.append('personal info')
    if any(c in r.lower() for c in CANNED): why.append('canned phrase')
    if '—' in r or '–' in r: why.append('em/en dash (reads AI)')
    if r.count('!') > 1: why.append('too many !')
    if len(re.findall(r'[\U0001F300-\U0001FAFF]', r)) > 1: why.append('more than one emoji')
    recent = [e.get('reply', '') for e in S['entries'] if e['platform'] == plat and e['action'] == 'reply'][-30:]
    if r.lower() in [x.lower() for x in recent]: why.append('exact duplicate of a recent reply')
    first = ' '.join(r.lower().split()[:2])
    if sum(1 for x in recent[-10:] if ' '.join(x.lower().split()[:2]) == first) >= 2: why.append(f'opening "{first}" used too often')
    if used(S, plat, 'reply') >= LIMITS[plat]['reply']: why.append('daily reply cap reached')
    return why

def main(a):
    if not a: print(__doc__); return 0
    cmd = a[0]; S = load()
    if cmd == 'budget':
        print(json.dumps({p: {k: LIMITS[p][k] - used(S, p, k) for k in ('reply', 'like')} for p in LIMITS} | {'run_max_replies': RUN_MAX_REPLIES, 'pacing': MIN_GAP_NOTE}, indent=1)); return 0
    if cmd == 'triage':
        items = json.load(sys.stdin); out = []; n = {}
        for it in items:
            p = it['platform']
            if seen(S, p, it['id']): out.append({**it, 'action': 'skip', 'why': 'already handled'}); continue
            if it.get('byOwner'): out.append({**it, 'action': 'skip', 'why': 'own comment'}); continue
            act, why = classify(it.get('text', ''), it.get('likes', 0))
            if act == 'reply':
                n[p] = n.get(p, 0)
                if n[p] >= RUN_MAX_REPLIES or used(S, p, 'reply') + n[p] >= LIMITS[p]['reply']: act, why = 'like', 'reply cap: like only'
                else: n[p] += 1
            if act == 'like' and used(S, p, 'like') >= LIMITS[p]['like']: act, why = 'skip', 'like cap'
            out.append({**it, 'action': act, 'why': why})
        random.shuffle(out) if False else None
        print(json.dumps(out, indent=1, ensure_ascii=False)); return 0
    if cmd == 'vet':
        why = vet(a[1], a[2])
        print('OK' if not why else 'REJECT: ' + '; '.join(why)); return 1 if why else 0
    if cmd == 'seen': return 0 if seen(S, a[1], a[2]) else 1
    if cmd == 'record':
        plat, cid, act = a[1], a[2], a[3]
        if seen(S, plat, cid): print('already recorded'); return 0
        S['entries'].append({'ts': now().strftime('%Y-%m-%dT%H:%M:%SZ'), 'platform': plat, 'id': cid, 'action': act, **({'reply': a[4]} if len(a) > 4 else {})})
        S['entries'] = S['entries'][-3000:]; save(S); print('recorded'); return 0
    print(__doc__); return 2
if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
