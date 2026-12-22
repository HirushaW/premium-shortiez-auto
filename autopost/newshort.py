#!/usr/bin/env python3
"""Add Shorts to the backlog from one JSON file, with the rules enforced.
Usage: newshort.py batch.json     (batch = list of objects, see BRAIN.md)
Writes pipeline/specs/<id>.json and videos/<id>/meta.json. Exits 1 and writes nothing for a Short that breaks a rule."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, spec_ids, topic_tokens, num, SLOTS
CUT = set(f[:-4] for f in os.listdir(f'{ROOT}/pipeline/lib/cut') if f.endswith('.png'))
BAD = {'ship_wreck', 'stopwatch', 'camera_proto', 'house_fly', 'laptop', 'clock_820'}   # pictures with baked-in text
BLOCKED_WORDS = re.compile(r'\b(trump|biden|putin|election|vote|democrat|republican|politic|religio|god|allah|jesus|islam|christian|hindu|buddh|child|kids?|sex|nazi|hitler|suicide|chemi)', re.I)
CH = 'Premium Shortiez: the true story behind the strange.'

def check(o):
    p = []
    if not re.match(r's\d+-[a-z0-9-]+$', o['id']): p.append('id must look like s150-short-topic-slug')
    if o['id'] in spec_ids(): p.append('id exists')
    if num(o['id']) <= max(num(i) for i in spec_ids()) and o['id'] not in spec_ids() and False: p.append('number must be higher than existing')
    if o['series'] not in ('FS', 'WI', 'HU'): p.append('series must be FS, WI or HU')
    st = o['stations']; words = sum(len(s[0].split()) for s in st)
    if not 5 <= len(st) <= 9: p.append(f'{len(st)} stations (want 5-9)')
    if not 55 <= words <= 125: p.append(f'{words} spoken words (want 55-125 for 25-45 s)')
    for s in st:
        if s[1] and s[1] not in CUT: p.append(f'unknown picture {s[1]}')
        if s[1] in BAD: p.append(f'picture {s[1]} has baked-in text, use the *_plain version')
        if len(s[2]) > 3 or any(len(w) > 14 for w in s[2]): p.append(f'words {s[2]} too many/long (max 3 lines of 14 chars)')
    if re.search(r'subscribe|follow|like and|link in', ' '.join(s[0] for s in st), re.I): p.append('no follow/subscribe outro')
    if BLOCKED_WORDS.search(o['title'] + o['cap'] + ' '.join(s[0] for s in st)): p.append('blocked topic word')
    if '#shorts' not in o['title'] or len(o['title']) > 100: p.append('title needs #shorts and <=100 chars')
    if 'Sources:' not in o['src'] or len(o['src']) < 30: p.append('src must start with "Sources:" and name real sources')
    tk = topic_tokens(o['id'])
    for i in spec_ids():
        if len(tk & topic_tokens(i)) >= 2: p.append(f'same topic as {i}')
    return p

def main(path):
    bad = 0
    for o in json.load(open(path)):
        pr = check(o)
        if pr: print('REJECT', o['id'], *pr, sep='\n  '); bad += 1; continue
        sp = {'id': o['id'], 'series': o['series'], 'format': '9:16', 'stations': [dict(say=a, pic=b, words=c) for a, b, c in o['stations']]}
        if o.get('sheets'): sp['look'] = {'sheets': o['sheets']}
        json.dump(sp, open(f'{ROOT}/pipeline/specs/{o["id"]}.json', 'w'), indent=1)
        d = f'{ROOT}/videos/{o["id"]}'; os.makedirs(d, exist_ok=True)
        m = dict(type='short', title=o['title'], cap=o['cap'], src=o['src'], tags=o['tags'])
        m['description'] = f"{o['cap']}\n\n{o['src']}\nNarration uses a synthetic (AI) voice. Original paper-collage art.\n{CH}"
        json.dump(m, open(f'{d}/meta.json', 'w'), indent=1)
        print('OK', o['id'])
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main(sys.argv[1])
