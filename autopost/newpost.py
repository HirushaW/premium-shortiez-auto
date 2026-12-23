#!/usr/bin/env python3
"""Add daily picture posts from one JSON file (a list of posts, see pipeline/posts/README.md), with the rules enforced.
Usage: newpost.py batch.json     Draws each post too: look at /tmp/posts/<id>/sheet.jpg before you commit.
A post that breaks a rule, or whose text does not fit, is not saved. "replace": true changes one that has not been posted yet."""
import datetime as dt, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, spec_ids, parse, slots_between
from newshort import BLOCKED_WORDS
from dailypost import SPECS, ids, load, spec
KINDS = ('story', 'number', 'article', 'versus', 'quiz')
LAYOUTS = ('scene', 'depth', 'article', 'versus', 'art')
LOOKS = ('deep', 'wood', 'folk', 'tiny', 'clay', 'oil')
ART = f'{ROOT}/pipeline/posts/art'

def texts(v, k=''):
    if isinstance(v, str): return [] if k in ('id', 'from', 'why', 'layout', 'src', 'what', 'color', 'art', 'look', 'when') else [v]
    if isinstance(v, dict): return [t for q, x in v.items() for t in texts(x, q)]
    return [t for x in v for t in texts(x, k)] if isinstance(v, list) else []

def check(o):
    p = [f'missing {k}' for k in ('id', 'kind', 'from', 'why', 'cap', 'src', 'slides') if not o.get(k)]
    if p: return p
    old = [i for i in ids() if i != o['id']]
    if not re.fullmatch(r'p\d{3,}-[a-z0-9-]+', o['id']): p.append('id must look like p004-short-topic-slug')
    elif o.get('replace'):
        if o['id'] in load(): p.append('already posted')
    elif o['id'] in ids(): p.append('id exists')
    elif old and int(o['id'][1:].split('-')[0]) <= int(old[-1][1:].split('-')[0]): p.append(f'number must be higher than {old[-1]}')
    if o['kind'] not in KINDS: p.append(f'kind must be one of {KINDS}')
    n = int(re.sub(r'\D', '', o['id'].split('-')[0]) or 0); before = [i for i in old if int(i[1:].split('-')[0]) < n and ('when' in spec(i)) == ('when' in o)]
    if before and spec(before[-1])['kind'] == o['kind']: p.append(f'same kind as the post before it ({before[-1]})')
    if o['from'] != 'new' and o['from'] not in spec_ids(): p.append('"from" must be the id of the Short it comes from, or "new"')
    p += [f'{i} already used this Short' for i in old if o['from'] != 'new' and spec(i)['from'] == o['from']]
    if 'when' in o:
        try: w = parse(o['when']); ok = slots_between('posts', w - dt.timedelta(minutes=1), w) == [w]
        except ValueError: ok = False
        if not ok: p.append('"when" must be the exact time of a picture post slot, like 2027-01-20T04:00Z')
        else: p += [f'{i} already has this slot' for i in old if parse(spec(i).get('when', '2000-01-01T00:00Z')) == w]
    if o.get('look', 'deep') not in LOOKS: p.append(f'look must be one of {LOOKS}')
    cap = o['cap']; tags = re.findall(r'#\w+', cap)
    if len(cap.split('\n')[0]) > 110: p.append('first caption line is over 110 characters')
    if '?' not in cap: p.append('the caption needs a question')
    if not 3 <= len(tags) <= 5: p.append(f'{len(tags)} hashtags (want 3-5)')
    if not 150 <= len(cap) <= 900: p.append(f'caption has {len(cap)} characters (want 150-900)')
    if re.search(r'subscribe|follow us|follow for|link in|part 2|\u2014', cap, re.I): p.append('no follow/link/part 2 lines and no em dashes in the caption')
    if not o['src'].startswith('Sources:') or len(o['src']) < 30: p.append('src must start with "Sources:" and name real sources')
    if not 1 <= len(o['slides']) <= 7: p.append('1-7 slides')
    for k, s in enumerate(o['slides'], 1):
        if s.get('layout') not in LAYOUTS: p.append(f'slide {k}: layout must be one of {LAYOUTS}')
        if s.get('layout') == 'art' and not s.get('art'): p.append(f'slide {k}: "art" is missing')
        if s.get('layout') == 'art' and not o.get('look'): p.append(f'slide {k}: layout art needs a "look" for the post')
        if s.get('art') and not os.path.exists(f'{ART}/{s["art"]}.webp'): p.append(f'slide {k}: pipeline/posts/art/{s["art"]}.webp does not exist')
        if not 20 <= len(s.get('alt', '')) <= 400: p.append(f'slide {k}: needs "alt", one sentence that describes it (20-400 characters)')
    m = BLOCKED_WORDS.search(' '.join(texts(o)))
    if m: p.append(f'blocked topic word "{m[0]}"')
    return p

def main(path):
    bad = 0
    for o in json.load(open(path)):
        pr = check(o)
        if pr: print('REJECT', o.get('id'), *pr, sep='\n  '); bad = 1; continue
        f = f'{SPECS}/{o["id"]}.json'; prev = open(f).read() if os.path.exists(f) else None; o.pop('replace', None)
        with open(f, 'w') as h: json.dump(o, h, indent=1, ensure_ascii=False)
        r = subprocess.run(['node', f'{ROOT}/pipeline/posts/render.js', f, f'/tmp/posts/{o["id"]}'], text=True, capture_output=True)
        if r.returncode:
            print('REJECT', o['id'], r.stderr.strip()[-900:], sep='\n  '); bad = 1
            open(f, 'w').write(prev) if prev else os.remove(f); continue
        print('OK', o['id'], f'-> look at /tmp/posts/{o["id"]}/sheet.jpg')
    sys.exit(bad)

if __name__ == '__main__': main(sys.argv[1])
