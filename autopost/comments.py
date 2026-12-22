#!/usr/bin/env python3
"""Comment agent, split in two so no secret ever leaves GitHub:
  comments.py fetch   (Actions, has API tokens)  -> state/comments_pending.json   new comments + triage hint
  [daily Claude task drafts replies]             -> state/comments_replies.json   [{platform,id,reply}]
  comments.py send    (Actions, has API tokens)  -> posts vetted replies, records them, empties the replies file
Guardrails (caps, blocked words, no CTA/links/politics/kids, no duplicate openings) live in pipeline/ops/comments.py."""
import os, sys, json, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, now
os.environ['PS_STATE'] = f'{ROOT}/state'
spec_ = importlib.util.spec_from_file_location('guard', f'{ROOT}/pipeline/ops/comments.py'); G = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(G)
G.F = f'{ROOT}/state/comments.json'; G.OPS = f'{ROOT}/state'
import platforms as PF
PEND, REPL = f'{ROOT}/state/comments_pending.json', f'{ROOT}/state/comments_replies.json'
E = os.environ

def fetch():
    items = []
    try:
        if E.get('META_PAGE_TOKEN') and E.get('FB_PAGE_ID'): items += PF.fb_page_comments(E['FB_PAGE_ID'], E['META_PAGE_TOKEN'], 0)
        if E.get('META_PAGE_TOKEN') and E.get('IG_USER_ID'): items += PF.ig_comments(E['IG_USER_ID'], E['META_PAGE_TOKEN'])
        if E.get('YT_REFRESH_TOKEN') and E.get('YT_CHANNEL_ID'): items += PF.yt_comments(PF.yt_access_token(), E['YT_CHANNEL_ID'])
    except Exception as e: print('::warning::fetch problem:', e)
    S = G.load(); out = []
    for it in items:
        if it['byOwner'] or G.seen(S, it['platform'], it['id']): continue
        act, why = G.classify(it['text'])
        if act in ('reply', 'like') and G.used(S, it['platform'], 'reply') < G.LIMITS[it['platform']]['reply']:
            out.append({'platform': it['platform'], 'id': it['id'], 'post': it['post'], 'text': it['text'][:400], 'hint': act, 'why': why})
        else:
            S['entries'].append({'ts': now().strftime('%Y-%m-%dT%H:%M:%SZ'), 'platform': it['platform'], 'id': it['id'], 'action': 'skip' if act != 'flag' else 'flag'})
    G.save(S)
    json.dump(out, open(PEND, 'w'), indent=1, ensure_ascii=False); print(f'{len(out)} comments waiting for a reply draft')

def send():
    if not os.path.exists(REPL): print('no replies'); return
    todo = json.load(open(REPL)); keep = []; sent = {}
    at = PF.yt_access_token() if E.get('YT_REFRESH_TOKEN') else None
    for r in todo:
        p, cid, text = r['platform'], r['id'], r['reply'].strip(); S = G.load()
        if G.seen(S, p, cid): continue
        why = G.vet(p, text)
        if why: print('rejected', p, cid, why); S['entries'].append({'ts': now().strftime('%Y-%m-%dT%H:%M:%SZ'), 'platform': p, 'id': cid, 'action': 'skip'}); G.save(S); continue
        if sent.get(p, 0) >= G.RUN_MAX_REPLIES: keep.append(r); continue
        try:
            if p == 'facebook': PF.fb_reply(cid, E['META_PAGE_TOKEN'], text)
            elif p == 'instagram': PF.ig_reply(cid, E['META_PAGE_TOKEN'], text)
            elif p == 'youtube': PF.yt_reply(at, cid, text)
        except Exception as e: print('::warning::reply failed', p, cid, e); keep.append(r); continue
        S = G.load(); S['entries'].append({'ts': now().strftime('%Y-%m-%dT%H:%M:%SZ'), 'platform': p, 'id': cid, 'action': 'reply', 'reply': text}); G.save(S)
        sent[p] = sent.get(p, 0) + 1; print('replied', p, cid)
        import time; time.sleep(30)
    json.dump(keep, open(REPL, 'w'), indent=1, ensure_ascii=False)
    # privacy promise: comment text is not kept after its reply is handled
    if os.path.exists(PEND):
        left = {(r['platform'], r['id']) for r in keep}
        pend = [c for c in json.load(open(PEND)) if (c['platform'], c['id']) in left]
        json.dump(pend, open(PEND, 'w'), indent=1, ensure_ascii=False)

if __name__ == '__main__':
    {'fetch': fetch, 'send': send}[sys.argv[1]]()
