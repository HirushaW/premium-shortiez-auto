#!/usr/bin/env python3
"""Daily performance snapshot -> state/stats.json (feeds the strategy loop in BRAIN.md). Missing credentials/metrics are skipped, never fatal."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import requests
from common import ROOT, now, iso, load_posted
import platforms as PF
E = os.environ; out = {'at': iso(now()), 'facebook': [], 'instagram': [], 'youtube': []}
P = load_posted()
DP = json.load(open(f'{ROOT}/state/posts.json')) if os.path.exists(f'{ROOT}/state/posts.json') else {}  # daily picture posts
POST = {v['instagram']: i for i, v in DP.items() if 'instagram' in v}
def short_for(platform, pid):
    for sid, v in P[platform].items():
        if v.get('postId') and v['postId'] == pid: return sid
def get(url, **k):
    try: return requests.get(url, timeout=60, **k).json()
    except Exception as e: return {'error': str(e)}

tok = E.get('META_PAGE_TOKEN')
for name, node in (('instagram', E.get('IG_USER_ID')), ('facebook', E.get('FB_PAGE_ID'))):
    if tok and node:
        j = get(f'{PF.G}/{node}', params={'fields': 'followers_count', 'access_token': tok})
        out[f'{name}_followers'] = j.get('followers_count')
        if 'error' in j: out[f'{name}_followers_error'] = str(j['error'])[:300]
if tok and E.get('IG_USER_ID'):
    j = get(f'{PF.G}/{E["IG_USER_ID"]}/media', params={'fields': 'id,caption,timestamp,like_count,comments_count,media_product_type', 'limit': 40, 'access_token': tok})
    if 'error' in j: out['instagram_error'] = str(j['error'])[:300]
    for m in j.get('data', []):
        ins = get(f'{PF.G}/{m["id"]}/insights', params={'metric': 'views,reach,saved,shares' + (',ig_reels_avg_watch_time' if m.get('media_product_type') == 'REELS' else ''), 'access_token': tok})
        if 'error' in ins: out['instagram_insights_error'] = str(ins['error'])[:300]
        vals = {i['name']: (i.get('values') or [{}])[0].get('value') for i in ins.get('data', [])}
        out['instagram'].append({'id': m['id'], **({'post': POST[m['id']]} if m['id'] in POST else {}), 'short': short_for('instagram', m['id']), 'when': m.get('timestamp'), 'caption': (m.get('caption') or '')[:80], 'likes': m.get('like_count'), 'comments': m.get('comments_count'), **vals})
if tok and E.get('FB_PAGE_ID'):
    j = get(f'{PF.G}/{E["FB_PAGE_ID"]}/video_reels', params={'fields': 'id,description,created_time,likes.summary(true).limit(0),comments.summary(true).limit(0)', 'limit': 40, 'access_token': tok})
    if 'error' in j: out['facebook_error'] = str(j['error'])[:300]
    for m in j.get('data', []):
        ins = {i['name']: (i.get('values') or [{}])[0].get('value') for i in (m.get('video_insights') or {}).get('data', [])}
        out['facebook'].append({'id': m['id'], 'short': short_for('facebook', m['id']), 'when': m.get('created_time'), 'caption': (m.get('description') or '')[:80],
                                'likes': (m.get('likes') or {}).get('summary', {}).get('total_count'), 'comments': (m.get('comments') or {}).get('summary', {}).get('total_count'), **ins})
if tok:  # the daily picture posts on Facebook (their Instagram numbers are in the instagram list, marked "post")
    out['facebook_posts'] = []
    for i, v in sorted(DP.items(), key=lambda x: x[1]['when'])[-30:]:
        if '_' not in v.get('facebook', ''): continue
        j = get(f'{PF.G}/{v["facebook"]}', params={'fields': 'shares,likes.summary(true).limit(0),comments.summary(true).limit(0)', 'access_token': tok})
        if 'error' in j: out['facebook_posts_error'] = str(j['error'])[:300]; continue
        out['facebook_posts'].append({'id': v['facebook'], 'post': i, 'when': v['when'], 'likes': j.get('likes', {}).get('summary', {}).get('total_count'), 'comments': j.get('comments', {}).get('summary', {}).get('total_count'), 'shares': j.get('shares', {}).get('count', 0)})
if E.get('YT_REFRESH_TOKEN'):
    try:
        h = {'Authorization': f'Bearer {PF.yt_access_token()}'}
        ch = get('https://www.googleapis.com/youtube/v3/channels', headers=h, params={'part': 'contentDetails,statistics', 'mine': 'true'})
        out['youtube_channel'] = ch['items'][0]['statistics']
        up = ch['items'][0]['contentDetails']['relatedPlaylists']['uploads']
        ids, page = [], None    # 50 a page: videos uploaded long ago and still waiting for their slot are on the later ones
        for _ in range(6):
            j = get('https://www.googleapis.com/youtube/v3/playlistItems', headers=h, params={'part': 'contentDetails', 'playlistId': up, 'maxResults': 50, **({'pageToken': page} if page else {})})
            ids += [i['contentDetails']['videoId'] for i in j.get('items', [])]; page = j.get('nextPageToken')
            if not page: break
        vids = [v for k in range(0, len(ids), 50) for v in get('https://www.googleapis.com/youtube/v3/videos', headers=h, params={'part': 'snippet,statistics,status', 'id': ','.join(ids[k:k + 50])}).get('items', [])]
        for v in vids:
            s = v['statistics']; out['youtube'].append({'id': v['id'], 'short': short_for('youtube', v['id']), 'when': v['snippet']['publishedAt'], 'caption': v['snippet']['title'], 'views': int(s.get('viewCount', 0)), 'likes': int(s.get('likeCount', 0)), 'comments': int(s.get('commentCount', 0)),
                                   **{k: v['status'][k] for k in ('privacyStatus', 'uploadStatus', 'rejectionReason', 'publishAt') if k in v.get('status', {})}})  # private = still waiting for its slot, leave it out of averages
    except Exception as e: out['youtube_error'] = str(e)
old = json.load(open(f'{ROOT}/state/stats.json')) if os.path.exists(f'{ROOT}/state/stats.json') else {}
for name in ('facebook', 'instagram', 'youtube'):   # a platform that gave no answer keeps its last known numbers, with the time they are from
    if out[name] or not old.get(name): continue
    for k in [k for k in old if k.startswith(name) and not k.endswith(('_error', '_from'))]: out[k] = out.get(k) or old[k]
    out[f'{name}_from'] = old.get(f'{name}_from', old['at'])
json.dump(out, open(f'{ROOT}/state/stats.json', 'w'), indent=1)
print({k: len(v) for k, v in out.items() if isinstance(v, list)})
