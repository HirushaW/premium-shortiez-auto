"""Official-API publishers: Facebook Page Reels, Instagram Reels (Facebook Login path), YouTube Data API.
Only needs `requests`. Tokens come from environment variables (GitHub secrets). Nothing here uses a browser."""
import datetime as dt, os, time, json, requests
GV = os.environ.get('META_GRAPH_VERSION', 'v24.0')
G = f'https://graph.facebook.com/{GV}'
RU = 'https://rupload.facebook.com'


def _chk(r):
    try: j = r.json()
    except Exception: j = {'raw': r.text[:300]}
    if r.status_code >= 400 or (isinstance(j, dict) and 'error' in j): raise RuntimeError(f'{r.request.method} {r.url.split("?")[0]} -> {r.status_code} {json.dumps(j)[:400]}')
    return j


# ---------- Facebook Page Reel ----------
def fb_reel(page_id, token, mp4, description, title='', at=None):
    """Post a reel now, or give it to Facebook to post at the time `at` (10 minutes to 29 days ahead)."""
    j = _chk(requests.post(f'{G}/{page_id}/video_reels', data={'upload_phase': 'start', 'access_token': token}, timeout=60))
    vid = j['video_id']; size = os.path.getsize(mp4)
    with open(mp4, 'rb') as f:
        _chk(requests.post(f'{RU}/video-upload/{GV}/{vid}', data=f, timeout=900,
                           headers={'Authorization': f'OAuth {token}', 'offset': '0', 'file_size': str(size)}))
    d = {'access_token': token, 'video_id': vid, 'upload_phase': 'finish', 'video_state': 'PUBLISHED', 'description': description, 'title': title[:100]}
    if at:
        d.update(video_state='SCHEDULED', scheduled_publish_time=int(at.timestamp()))
        try: _chk(requests.post(f'{G}/{page_id}/video_reels', timeout=120, data=d))
        except (requests.Timeout, requests.ConnectionError): print('no clear answer, looking whether it is scheduled')
        fb_confirm(vid, token, at); return vid
    _chk(requests.post(f'{G}/{page_id}/video_reels', timeout=120, data=d))
    for _ in range(20):  # wait until Facebook says the reel is live
        st = _chk(requests.get(f'{G}/{vid}', params={'fields': 'status', 'access_token': token}, timeout=60)).get('status', {})
        ps = (st.get('publishing_phase') or {}).get('status') or st.get('video_status')
        if ps in ('complete', 'ready', 'published'): break
        if ps == 'error': raise RuntimeError(f'facebook reel error {st}')
        time.sleep(15)
    return vid


def _when(t):
    return float(t) if str(t).isdigit() else dt.datetime.strptime(t, '%Y-%m-%dT%H:%M:%S%z').timestamp()


def fb_video(vid, token):
    return _chk(requests.get(f'{G}/{vid}', params={'fields': 'id,status,published,scheduled_publish_time,permalink_url', 'access_token': token}, timeout=60))


def fb_confirm(vid, token, at):
    """Only a time that Facebook itself reports back counts. Right after sending, it can still say that the video does not exist."""
    last = ''
    for _ in range(18):
        try:
            v = fb_video(vid, token); last = json.dumps(v); t = v.get('scheduled_publish_time')
            if t and abs(_when(t) - at.timestamp()) < 90: return
        except (RuntimeError, requests.RequestException) as e: last = str(e).replace(token, '***')
        time.sleep(10)
    raise RuntimeError(f'facebook did not confirm the time of {vid}: {last[:300]}')


def fb_page_comments(page_id, token, since_ts):
    """Recent comments on the Page's newest posts/reels: [{id, post, text, from_page}]"""
    out = []
    j = _chk(requests.get(f'{G}/{page_id}/posts', params={'fields': 'id,message,comments.limit(25){id,message,created_time,from}', 'limit': 12, 'access_token': token}, timeout=60))
    for p in j.get('data', []):
        for c in (p.get('comments') or {}).get('data', []):
            out.append({'platform': 'facebook', 'id': c['id'], 'post': p['id'], 'text': c.get('message', ''), 'byOwner': (c.get('from') or {}).get('id') == page_id, 'created': c.get('created_time', '')})
    return out


def fb_reply(comment_id, token, text):
    return _chk(requests.post(f'{G}/{comment_id}/comments', data={'message': text, 'access_token': token}, timeout=60))['id']


# ---------- did it go out after all? ----------
def _recent(url, token, text_key, time_key, text, hours):
    """Id of a post with this text from the last hours, or None. Meta sometimes answers with an error although the post is live
    (Instagram, 23 Dec 2026: "Action is blocked", 403, but published), so nothing is tried again before looking here."""
    key = ' '.join(text.split())[:90]; now = dt.datetime.now(dt.timezone.utc)
    for m in _chk(requests.get(url, params={'fields': f'id,{text_key},{time_key}', 'limit': 15, 'access_token': token}, timeout=60)).get('data', []):
        age = now - dt.datetime.strptime(m[time_key], '%Y-%m-%dT%H:%M:%S%z')
        if key and age < dt.timedelta(hours=hours) and ' '.join((m.get(text_key) or '').split())[:90] == key: return m['id']

def ig_find(ig_id, token, caption, hours=24): return _recent(f'{G}/{ig_id}/media', token, 'caption', 'timestamp', caption, hours)
def fb_find(page_id, token, message, hours=24): return _recent(f'{G}/{page_id}/posts', token, 'message', 'created_time', message, hours)


# ---------- Instagram Reel ----------
def ig_publish(ig_id, token, cid, caption):
    """Make a finished container public. After an error it looks for a minute whether the post is live before giving up."""
    try: return _chk(requests.post(f'{G}/{ig_id}/media_publish', data={'creation_id': cid, 'access_token': token}, timeout=120))['id']
    except Exception as e:
        print('instagram answered with an error, checking if the post is live:', str(e)[:300])
        for _ in range(6):
            time.sleep(10)
            try:
                live = ig_find(ig_id, token, caption, hours=1)
                if live: return live
                if _chk(requests.get(f'{G}/{cid}', params={'fields': 'status_code', 'access_token': token}, timeout=60)).get('status_code') == 'PUBLISHED': return 'unconfirmed'
            except Exception as q: print('check failed:', str(q)[:200])
        raise e


def ig_reel(ig_id, token, mp4, caption):
    j = _chk(requests.post(f'{G}/{ig_id}/media', data={'media_type': 'REELS', 'upload_type': 'resumable', 'caption': caption, 'share_to_feed': 'true', 'access_token': token}, timeout=60))
    cid = j['id']; size = os.path.getsize(mp4)
    with open(mp4, 'rb') as f:
        _chk(requests.post(f'{RU}/ig-api-upload/{GV}/{cid}', data=f, timeout=900,
                           headers={'Authorization': f'OAuth {token}', 'offset': '0', 'file_size': str(size)}))
    for _ in range(30):
        st = _chk(requests.get(f'{G}/{cid}', params={'fields': 'status_code,status', 'access_token': token}, timeout=60))
        if st.get('status_code') == 'FINISHED': break
        if st.get('status_code') in ('ERROR', 'EXPIRED'): raise RuntimeError(f'instagram container {st}')
        time.sleep(20)
    else: raise RuntimeError('instagram container not FINISHED in time')
    return ig_publish(ig_id, token, cid, caption)


def ig_comments(ig_id, token):
    out = []
    j = _chk(requests.get(f'{G}/{ig_id}/media', params={'fields': 'id,caption,comments.limit(25){id,text,timestamp,username}', 'limit': 12, 'access_token': token}, timeout=60))
    for m in j.get('data', []):
        for c in (m.get('comments') or {}).get('data', []):
            out.append({'platform': 'instagram', 'id': c['id'], 'post': m['id'], 'text': c.get('text', ''), 'byOwner': False, 'created': c.get('timestamp', '')})
    return out


def ig_reply(comment_id, token, text):
    return _chk(requests.post(f'{G}/{comment_id}/replies', data={'message': text, 'access_token': token}, timeout=60))['id']


# ---------- picture posts (one picture or a carousel) ----------
def fb_photos(page_id, token, jpgs, alts):
    """Upload pictures to the Page without showing them -> [{id, url}]. Unused ones are removed by Facebook after about a day."""
    out = []
    for f, alt in zip(jpgs, alts):
        with open(f, 'rb') as h:
            pid = _chk(requests.post(f'{G}/{page_id}/photos', data={'published': 'false', 'alt_text_custom': alt, 'access_token': token}, files={'source': ('post.jpg', h, 'image/jpeg')}, timeout=180))['id']
        im = _chk(requests.get(f'{G}/{pid}', params={'fields': 'images', 'access_token': token}, timeout=60))['images']
        out.append({'id': pid, 'url': max(im, key=lambda i: i['width'])['source']})
    return out


def fb_photo_post(page_id, token, photo_ids, message):
    d = {'message': message, 'access_token': token, **{f'attached_media[{n}]': json.dumps({'media_fbid': i}) for n, i in enumerate(photo_ids)}}
    try: return _chk(requests.post(f'{G}/{page_id}/feed', data=d, timeout=120))['id']
    except (requests.Timeout, requests.ConnectionError): return 'unconfirmed'  # it may be live: never post it a second time


def fb_delete(node, token):
    _chk(requests.delete(f'{G}/{node}', params={'access_token': token}, timeout=60))


def ig_images(ig_id, token, urls, caption, alts, publish=True):
    def make(**d): return _chk(requests.post(f'{G}/{ig_id}/media', data={**d, 'access_token': token}, timeout=120))['id']
    def status(cid): return _chk(requests.get(f'{G}/{cid}', params={'fields': 'status_code,status', 'access_token': token}, timeout=60))
    def ready(cid):
        for _ in range(20):
            st = status(cid)
            if st.get('status_code') == 'FINISHED': return cid
            if st.get('status_code') in ('ERROR', 'EXPIRED'): raise RuntimeError(f'instagram picture {st}')
            time.sleep(6)
        raise RuntimeError('instagram picture not ready in time')
    if len(urls) == 1: cid = ready(make(image_url=urls[0], caption=caption, alt_text=alts[0]))
    else:
        kids = [ready(make(image_url=u, is_carousel_item='true', alt_text=a)) for u, a in zip(urls, alts)]
        cid = ready(make(media_type='CAROUSEL', children=','.join(kids), caption=caption))
    if not publish: return cid
    return ig_publish(ig_id, token, cid, caption)


# ---------- YouTube Data API ----------
def yt_access_token():
    r = requests.post('https://oauth2.googleapis.com/token', timeout=60, data={
        'client_id': os.environ['YT_CLIENT_ID'], 'client_secret': os.environ['YT_CLIENT_SECRET'],
        'refresh_token': os.environ['YT_REFRESH_TOKEN'], 'grant_type': 'refresh_token'})
    return _chk(r)['access_token']


def yt_short(mp4, title, description, tags, thumb=None, publish_at=None):
    """Resumable upload. NOTE: until the API project passes Google's audit, YouTube locks API uploads to private."""
    at = yt_access_token(); h = {'Authorization': f'Bearer {at}'}
    body = {'snippet': {'title': title[:100], 'description': description[:4900], 'tags': tags[:15], 'categoryId': '27'},
            'status': {'privacyStatus': 'public' if not publish_at else 'private', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True}}
    if publish_at: body['status']['publishAt'] = publish_at
    r = requests.post('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', headers={**h, 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(os.path.getsize(mp4))}, json=body, timeout=60)
    if r.status_code >= 400: raise RuntimeError(f'youtube init {r.status_code} {r.text[:300]}')
    with open(mp4, 'rb') as f:
        j = _chk(requests.put(r.headers['Location'], data=f, headers={'Content-Type': 'video/mp4'}, timeout=1800))
    vid = j['id']
    if thumb:
        try: _chk(requests.post(f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}', headers={**h, 'Content-Type': 'image/jpeg'}, data=open(thumb, 'rb'), timeout=120))
        except Exception as e: print('thumbnail not set:', e)
    return vid, j.get('status', {}).get('privacyStatus')


def yt_comments(token_at, channel_id, max_threads=40):
    r = requests.get('https://www.googleapis.com/youtube/v3/commentThreads', headers={'Authorization': f'Bearer {token_at}'},
                     params={'part': 'snippet', 'allThreadsRelatedToChannelId': channel_id, 'maxResults': max_threads, 'order': 'time', 'textFormat': 'plainText'}, timeout=60)
    out = []
    for it in _chk(r).get('items', []):
        top = it['snippet']['topLevelComment']; sn = top['snippet']
        if it['snippet'].get('totalReplyCount', 0) > 0: continue  # already answered (by us or anyone)
        out.append({'platform': 'youtube', 'id': top['id'], 'post': sn.get('videoId', ''), 'text': sn.get('textDisplay', ''), 'byOwner': (sn.get('authorChannelId') or {}).get('value') == channel_id, 'created': sn.get('publishedAt', '')})
    return out


def yt_reply(token_at, parent_id, text):
    r = requests.post('https://www.googleapis.com/youtube/v3/comments?part=snippet', headers={'Authorization': f'Bearer {token_at}'}, json={'snippet': {'parentId': parent_id, 'textOriginal': text}}, timeout=60)
    return _chk(r)['id']
