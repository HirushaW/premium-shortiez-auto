"""Writes state/yt_schedule.json: what YouTube itself says is waiting to go public (id, title, time).

vidIQ hides the publish time once a video is uploaded, so this is the only check that a YouTube booking is right.
Read only. Run by stats.yml.
"""
import json, requests
from platforms import yt_access_token

API = 'https://www.googleapis.com/youtube/v3/'


def get(path, h, **params):
    r = requests.get(API + path, headers=h, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def main():
    h = {'Authorization': f'Bearer {yt_access_token()}'}
    uploads = get('channels', h, part='contentDetails', mine='true')['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    ids, page = [], {}      # 50 a page: videos uploaded long ago and still waiting are on the later ones
    for _ in range(20):
        r = get('playlistItems', h, part='contentDetails', playlistId=uploads, maxResults=50, **page)
        ids += [i['contentDetails']['videoId'] for i in r['items']]
        if not r.get('nextPageToken'): break
        page = {'pageToken': r['nextPageToken']}
    # YouTube's list of uploads sometimes leaves one out (1 Jan 2027: a Short that was waiting as booked), so ask for our own bookings by id too
    with open('state/posted.json') as f: booked = [b['videoId'] for b in json.load(f)['youtube'].values() if isinstance(b, dict) and b.get('videoId')]
    ids = list(dict.fromkeys(ids + booked))
    videos = [v for k in range(0, len(ids), 50) for v in get('videos', h, part='snippet,status', id=','.join(ids[k:k + 50]))['items']]
    waiting = [{'publishAt': v['status']['publishAt'], 'videoId': v['id'], 'title': v['snippet']['title']}
               for v in videos if v['status'].get('publishAt') and v['status']['privacyStatus'] == 'private']
    waiting.sort(key=lambda v: v['publishAt'])
    with open('state/yt_schedule.json', 'w') as f:
        json.dump(waiting, f, indent=1, ensure_ascii=False)
    print(len(waiting), 'YouTube videos waiting')
    for v in waiting:
        print(v['publishAt'], v['videoId'], v['title'])


if __name__ == '__main__':
    main()
