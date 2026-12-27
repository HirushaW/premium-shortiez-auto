#!/usr/bin/env python3
"""Hand a finished Short of an animated series to the pipeline. These are made elsewhere, so nothing is rendered here.
Usage: addseries.py <folder> [--check | --test] [--replace]     (folder holds video.mp4, thumb.jpg and meta.json;
--check looks at the files here, --test sends them through the workflow without adding the Short; --replace = a corrected version of one that is in the pipeline but not posted yet, the old one is kept as <id>.v1; bookings at Buffer or vidIQ hold their own copy and must be changed by hand)
meta.json: {"id":"s501-orphan-tsunami","series":"Living Woodblock","title":"... #shorts","cap":"line 1\\nquestion? #tag #tag",
            "src":"Sources: ...","tags":["topic of this one video","history"],"credit":"Original woodblock-style animation."}
The files travel on a throwaway branch ready/<id>; the series workflow checks them again, puts the video in the release
"series", adds the Short to main and deletes the branch. From then on publish.py and plan.py use it before older Shorts."""
import json, os, re, subprocess, sys, tempfile
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, SLOTS, load_posted, num, spec_ids, topic_tokens, meta
from newshort import BLOCKED_WORDS, CH

REPO = 'HirushaW/premium-shortiez-auto'
MAX_MB = 95   # GitHub refuses files of 100 MB and more


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else {'streams': [], 'format': {}}


def video_problems(path):
    d = probe(path); out = []
    v = next((s for s in d['streams'] if s['codec_type'] == 'video'), None)
    if not v: return ['video.mp4 cannot be read']
    if (v['width'], v['height']) != (1080, 1920): out.append(f"size is {v['width']}x{v['height']}, want 1080x1920")
    if v['codec_name'] != 'h264' or v.get('pix_fmt') not in ('yuv420p', 'yuvj420p'): out.append('video must be h264 yuv420p')
    if not any(s['codec_type'] == 'audio' and s['codec_name'] == 'aac' for s in d['streams']): out.append('no AAC sound')
    lo, hi = SLOTS['duration_s']; sec = float(d['format'].get('duration', 0))
    if not lo <= sec <= hi: out.append(f'{sec:.1f} s long, want {lo}-{hi} s')
    if os.path.getsize(path) > MAX_MB * 1e6: out.append(f'larger than {MAX_MB} MB')
    return out


def problems(folder, m, replace=False):
    out = [f'missing {f}' for f in ('video.mp4', 'thumb.jpg') if not os.path.exists(f'{folder}/{f}')]
    out += [f'meta.json: missing {k}' for k in ('id', 'series', 'title', 'cap', 'src', 'tags', 'credit') if not m.get(k)]
    if out: return out
    fid = m['id']
    if not re.fullmatch(r's\d+-[a-z0-9-]+', fid) or not 501 <= num(fid) <= 999: return ['id must look like s501-short-topic-slug, from s501 up']
    if fid in spec_ids() and not replace: out.append('id is in the pipeline already (--replace sends a corrected version)')
    if replace:
        soon = (datetime.now(timezone.utc) + timedelta(hours=3)).strftime('%Y-%m-%dT%H:%MZ')
        for p, v in load_posted().items():
            when = (v.get(fid) or {}).get('when') if fid in v else None
            if fid in v and (not when or when < soon): out.append(f'already posted on {p} (or due within 3 hours), it cannot be replaced')
            elif fid in v and v[fid].get('src') in ('buffer', 'vidiq'): print(f'note: change the file of the {p} booking of {when} by hand too, it holds its own copy')
    if any(num(i) == num(fid) and i != fid for i in spec_ids()): out.append('number is used by another Short')
    if '#shorts' not in m['title'] or len(m['title']) > 100: out.append('title needs #shorts and at most 100 characters')
    if not m['src'].startswith('Sources:') or len(m['src']) < 30: out.append('src must start with "Sources:" and name real sources')
    if BLOCKED_WORDS.search(m['title'] + ' ' + m['cap']): out.append('blocked topic word')
    for i in spec_ids():
        if i == fid: continue
        other = (meta(i).get('tags') or [''])[0].lower()
        if len(topic_tokens(fid) & topic_tokens(i)) >= 2 or other == m['tags'][0].lower():
            print(f'note: same topic or first tag as {i}; an older Short on the same topic is kept {SLOTS["min_gap_days_same_topic"]} days away, two playlist episodes are not (plan them apart)')
    return out + video_problems(f'{folder}/video.mp4')


def add_to_repo(m):
    """Index entry and texts, in the shape the planner and the posting scripts read."""
    fid = m['id']
    with open(f'{ROOT}/pipeline/specs/{fid}.json', 'w') as f:
        json.dump({'id': fid, 'series': m['series'], 'format': '9:16', 'style': 'series'}, f, indent=1)
    os.makedirs(f'{ROOT}/videos/{fid}', exist_ok=True)
    out = {'type': 'short', **{k: m[k] for k in ('title', 'cap', 'src', 'tags', 'credit')}}
    out['description'] = f"{m['cap']}\n\n{m['src']}\nNarration uses a synthetic (AI) voice. {m['credit']}\n{CH}"
    with open(f'{ROOT}/videos/{fid}/meta.json', 'w') as f:
        json.dump(out, f, indent=1)


def send(folder, fid, test=False, replace=False):
    """Push the three files as one parentless commit, so the video never enters the history of main."""
    def git(*a, **k): return subprocess.run(['git', '-C', ROOT, *a], check=True, capture_output=True, text=True, **k).stdout.strip()
    with tempfile.TemporaryDirectory() as t:
        env = {**os.environ, 'GIT_INDEX_FILE': f'{t}/index'}
        for name in ('video.mp4', 'thumb.jpg', 'meta.json'):
            blob = git('hash-object', '-w', os.path.abspath(f'{folder}/{name}'))
            git('update-index', '--add', '--cacheinfo', f'100644,{blob},{name}', env=env)
        commit = git('commit-tree', git('write-tree', env=env), '-m', f'Finished series Short {fid}')
    git('push', '--force', 'origin', f'{commit}:refs/heads/ready/{fid}')
    subprocess.run(['gh', 'api', '-X', 'POST', f'repos/{REPO}/actions/workflows/series.yml/dispatches', '-f', 'ref=main', '-f', f'inputs[id]={fid}', '-f', f'inputs[test]={"yes" if test else ""}', '-f', f'inputs[replace]={"--replace" if replace else ""}'], check=True)


def main():
    folder, flags = sys.argv[1], sys.argv[2:]
    with open(f'{folder}/meta.json') as f: m = json.load(f)
    pr = problems(folder, m, '--replace' in flags)
    if pr: print('REJECT', m.get('id'), *pr, sep='\n  '); sys.exit(1)
    if '--check' in flags: print('OK', m['id']); return
    if '--add' in flags: add_to_repo(m); print('ADDED', m['id']); return   # used by the workflow
    send(folder, m['id'], '--test' in flags, '--replace' in flags); print('SENT', m['id'], '(the series workflow finishes it in about 2 minutes)')


if __name__ == '__main__': main()
