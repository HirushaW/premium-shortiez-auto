#!/usr/bin/env python3
"""Add Shorts to the backlog from one JSON file, with the rules enforced.
Usage: newshort.py batch.json     (batch = list of objects, see BRAIN.md)
Writes pipeline/v2/specs/<id>.json (lines + scenes, what gets rendered), pipeline/specs/<id>.json (index entry and cover) and videos/<id>/meta.json.
An item with "replace": true rebuilds a Short that is still in the old style and was never posted. Exits 1 and writes nothing for a Short that breaks a rule."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, spec_ids, topic_tokens, load_posted
sys.path.insert(0, f'{ROOT}/pipeline/v2')
import lint
CUT = set(f[:-4] for f in os.listdir(f'{ROOT}/pipeline/lib/cut') if f.endswith('.png'))
BLOCKED_WORDS = re.compile(r'\b(trump|biden|putin|election|vote|democrat|republican|politic|religio|god|allah|jesus|islam|christian|hindu|buddh|child|kids?|sex|nazi|hitler|suicide|chemi)', re.I)
CH = 'Premium Shortiez: the true story behind the strange.'

def check(o):
    p = [f'missing {k}' for k in ('id', 'series', 'title', 'cap', 'src', 'tags', 'cover', 'lines', 'shots') if not o.get(k)]
    if p: return p
    if not re.match(r's\d+-[a-z0-9-]+$', o['id']): p.append('id must look like s150-short-topic-slug')
    if o.get('replace'):
        if o['id'] not in spec_ids(): p.append('nothing to replace')
        if any(o['id'] in v for v in load_posted().values()): p.append('already posted or booked, leave it as it is')
    elif o['id'] in spec_ids(): p.append('id exists')
    if o['series'] not in ('FS', 'WI', 'HU'): p.append('series must be FS, WI or HU')
    if o.get('voice') and o['voice'] not in ('deep', 'velvet', 'british', 'warm'): p.append('voice must be deep, velvet, british or warm')
    say = [l['say'] for l in o['lines']]; words = sum(len(s.split()) for s in say)
    if not 5 <= len(say) <= 9: p.append(f'{len(say)} lines (want 5-9)')
    if not 75 <= words <= 130: p.append(f'{words} spoken words (aim for 90-110, 28-37 s; 75-130 is the limit)')
    elif not 90 <= words <= 110: print(f"note: {o.get('id')}: {words} spoken words, the target is 90-110 (28-37 s)")
    if re.search(r'\d', ' '.join(say)): p.append('write numbers as words in the lines and as digits in "captions"')
    cw, cp = o['cover']
    if not 1 <= len(cw) <= 3 or any(len(w.lstrip('!')) > 14 for w in cw): p.append(f'cover words {cw} (1-3 lines of max 14 chars)')
    if cp not in CUT or cp in lint.BAKED: p.append(f'cover picture {cp} is unknown or has baked-in text')
    p += lint.problems(o, lint.recent(skip=o['id']))
    if re.search(r'subscribe|follow|like and|link in', ' '.join(say), re.I): p.append('no follow/subscribe outro')
    if BLOCKED_WORDS.search(o['title'] + o['cap'] + ' '.join(say)): p.append('blocked topic word')
    if '#shorts' not in o['title'] or len(o['title']) > 100: p.append('title needs #shorts and <=100 chars')
    if 'Sources:' not in o['src'] or len(o['src']) < 30: p.append('src must start with "Sources:" and name real sources')
    tk = topic_tokens(o['id'])
    for i in spec_ids():
        if i != o['id'] and len(tk & topic_tokens(i)) >= 2: p.append(f'same topic as {i}')
    return p

def index_entry(o):
    """What the planner, the cover maker and the checks read: the first station carries the cover words and picture."""
    words, pic = o['cover']; st = [dict(say=l['say'], pic='', words=[]) for l in o['lines']]; st[0].update(pic=pic, words=words)
    return {'id': o['id'], 'series': o['series'], 'format': '9:16', 'style': 'v2', 'stations': st}

def main(path):
    bad = 0
    for o in json.load(open(path)):
        o['lines'] = [dict(say=l) if isinstance(l, str) else l for l in o.get('lines', [])]
        pr = check(o)
        if pr: print('REJECT', o['id'], *pr, sep='\n  '); bad += 1; continue
        v2 = {k: o[k] for k in ('id', 'series', 'voice', 'lines', 'captions', 'shots', 'sfx', 'drops', 'tail') if k in o}
        json.dump(v2, open(f'{ROOT}/pipeline/v2/specs/{o["id"]}.json', 'w'), indent=1)
        json.dump(index_entry(o), open(f'{ROOT}/pipeline/specs/{o["id"]}.json', 'w'), indent=1)
        d = f'{ROOT}/videos/{o["id"]}'; os.makedirs(d, exist_ok=True)
        m = dict(type='short', title=o['title'], cap=o['cap'], src=o['src'], tags=o['tags'])
        m['description'] = f"{o['cap']}\n\n{o['src']}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
        json.dump(m, open(f'{d}/meta.json', 'w'), indent=1)
        print('OK', o['id'])
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main(sys.argv[1])
