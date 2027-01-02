#!/usr/bin/env python3
"""Checks a v2 spec before anything is rendered: names, spoken-word anchors, shot length, variety.
Usage: lint.py specs/<id>.json [...]   Also used by autopost/newshort.py."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_src = lambda f: open(f'{HERE}/{f}').read()
def _keys(src, name):
    body = re.search(r'^const %s = \{(.*?)^\};' % name, src, re.S | re.M)[1]
    return set(re.findall(r'^  (\w+):', body, re.M))
_a = _src('actors.js')
ACTORS = _keys(_a, 'ACT') | _keys(_a, 'LIVE') | set(re.findall(r'^ACT\.(\w+) =', _a, re.M))
ACTORS |= set(re.findall(r'^  (\w+): \(g, t, k, o\)', _src('cast.js'), re.M))  # people that act
ANIMALS = _keys(_a, 'relief')
POSES = _keys(_src('cast.js'), 'POSES')
FACES = set('calm startled strain fear relief'.split())
ERAS = _keys(_src('parts.js'), 'ERA')
SETS = set('desert plain mountains sea moon town rays space deep underground'.split())
MOODS = set('day dusk night storm snow green mars space'.split())
CAMS = set('push pull rise fall left right dive tilt hold'.split())
WIPES = set('cut whip whipup tear iris ink'.split())
ENTER = set('none rise drop pop left right zoom'.split())
ACTS = set('float spin shake sway pulse bob'.split())
FX = set('dust beam flash arrow splat snow embers rain'.split())
GAUGES = {'counter': ['value'], 'ruler': ['value', 'unit'], 'timeline': ['range', 'marks'], 'bars': ['bars'], 'dial': ['value', 'max'], 'calendar': ['top', 'big'], 'stamp': ['text']}
CUT = {f[:-4] for f in os.listdir(f'{HERE}/../lib/cut') if f.endswith('.png')}
BAKED = {'ship_wreck', 'stopwatch', 'camera_proto', 'house_fly', 'laptop', 'clock_820'}  # pictures with text in them

aslist = lambda x: [] if x is None else x if isinstance(x, list) else [x]
look = lambda s: [(q.get('set'), q.get('mood'), q.get('cam')) for q in s.get('shots', []) if not q.get('loop')]

def problems(spec, others=()):
    p, lines, shots = [], [l['say'] for l in spec['lines']], spec.get('shots') or []
    def when(v, w):
        if v is None or v == 'start': return
        m = re.fullmatch(r'(\d+)(?::([a-z0-9]+))?([+-][\d.]+)?', str(v))
        if not m: p.append(f'{w}: bad time "{v}"'); return
        if int(m[1]) >= len(lines): p.append(f'{w}: line {m[1]} does not exist'); return
        if m[2] and not any(re.sub(r'\W', '', x.lower()).startswith(m[2]) for x in lines[int(m[1])].split()): p.append(f'{w}: "{m[2]}" is not spoken in line {m[1]}')
    def known(v, ok, w):
        if v not in ok: p.append(f'{w}: unknown "{v}" (use {", ".join(sorted(ok))})')
    if not 5 <= len(shots) <= 10: p.append(f'{len(shots)} shots (want 5-10)')
    if not shots: return p
    for k in spec.get('captions', {}):
        if not any(k in l for l in lines): p.append(f'caption "{k}" is not in the script (include its punctuation)')
    last = -1
    for i, s in enumerate(shots):
        w = f'shot {i}'
        if i:
            if 'at' not in s: p.append(f'{w}: needs "at"')
            else:
                when(s['at'], w); m = re.match(r'\d+', str(s['at'])); n = int(m[0]) if m else 0
                if n < last: p.append(f'{w}: starts before the shot in front of it')
                last = n
        if s.get('wipe'): known(s['wipe'], WIPES, w + ' wipe')
        if s.get('loop'):
            if i != len(shots) - 1: p.append(f'{w}: only the last shot can loop')
        else:
            known(s.get('set'), SETS, w + ' set')
            if s.get('mood'): known(s['mood'], MOODS, w + ' mood')
            for c in (s.get('cam') or 'push').split('+'): known(c, CAMS, w + ' cam')
            if not s.get('actors') and not s.get('gauge'): p.append(f'{w}: nothing on stage')
        for a in s.get('actors', []):
            n = a.get('what', ''); v = f'{w} {n}'
            if n.startswith('cut:'):
                if n[4:] not in CUT: p.append(f'{v}: no such picture')
                if n[4:] in BAKED: p.append(f'{v}: has baked-in text, use the *_plain version')
            else: known(n, ACTORS, w + ' actor')
            if n in ('man', 'runner'): known(a.get('era'), ERAS, v + ' era')
            for x in aslist(a.get('animals')): known(x, ANIMALS, v + ' animals')
            for c in ('on', 'end'): when((a.get('watch') or {}).get(c), v + ' watch')
            for c in (a.get('cue') or {}).values():
                for x in aslist(c): when(x, v + ' cue')
            if n in ('mire', 'lift', 'thinice', 'trepan', 'caisson', 'airlock', 'ages'):
                for x in a.get('poses', [a.get('pose', 'hold')]): known(x, POSES, v + ' pose')
                for x in a.get('moods', [a.get('mood', 'calm')]): known(x, FACES, v + ' mood')
            if a.get('in'): known(a['in'], ENTER, v + ' in')
            for x in aslist(a.get('act')): known(x, ACTS, v + ' act')
            if isinstance(a.get('z'), str): known(a['z'], {'far', 'mid', 'near', 'front'}, v + ' z')
            when(a.get('on'), v)
            for q in (a.get('move') or {}, a.get('k') or {}): when(q.get('on'), v); when(q.get('end'), v)
        if len(s.get('text', [])) > 2: p.append(f'{w}: more than 2 boards')
        for q in s.get('text', []):
            when(q.get('on'), f'{w} board'); when(q.get('out'), f'{w} board')
            if len(q["t"]) > 17: p.append(f'{w}: board "{q["t"]}" is too long (max 17)')
        for f in s.get('fx', []): known(f.get('type'), FX, w + ' fx'); when(f.get('on'), w + ' fx')
        for q in aslist(s.get('gauge')):
            known(q.get('type'), set(GAUGES), w + ' gauge'); when(q.get('on'), w + ' gauge'); when(q.get('end'), w + ' gauge')
            for k in GAUGES.get(q.get('type'), []):
                if k not in q: p.append(f'{w} gauge {q["type"]}: missing "{k}"')
            for m in q.get('marks', []) + q.get('bars', []): when(m.get('on'), w + ' gauge')
    if not any(q.get('on') == 'start' for q in shots[0].get('text', [])): p.append('shot 0: a board must be up from the start ("on": "start")')
    L = look(spec)
    if len(set((a, b) for a, b, _ in L)) < 4: p.append('fewer than 4 different sets or moods')
    for i in range(1, len(L)):
        if L[i][:2] == L[i - 1][:2] and L[i][0] != 'space': p.append(f'shot {i}: same set and mood as the shot before')
    for o in others:
        if len(L) > 3 and L[:4] == look(o)[:4]: p.append(f'opens with the same scenes as {o["id"]}')
    return p

def recent(n=5, skip=None):
    num = lambda f: int(re.match(r's(\d+)', os.path.basename(f))[1])
    fs = sorted((f for f in glob.glob(f'{HERE}/specs/s*.json') if os.path.basename(f) != f'{skip}.json'), key=num)[-n:]
    return [json.load(open(f)) for f in fs]

if __name__ == '__main__':
    bad = 0
    for f in sys.argv[1:]:
        s = json.load(open(f)); pr = problems(s, recent(skip=s['id'])); bad |= bool(pr); print(s['id'], 'OK' if not pr else '\n  ' + '\n  '.join(pr))
    sys.exit(bad)
