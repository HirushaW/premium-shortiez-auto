#!/usr/bin/env python3
"""Move a YouTube video that waits for its publish time to another time. Uploads nothing, so it costs none of the daily uploads.
Usage: yt_move.py VIDEO_ID 2027-01-20T00:00:00Z     Only touches private videos that have a publish time; run by yt-move.yml."""
import datetime as dt, sys, time
import requests
from platforms import yt_access_token

API = 'https://www.googleapis.com/youtube/v3/videos'


def status(h, vid):
    r = requests.get(API, headers=h, params={'part': 'status', 'id': vid}, timeout=60)
    r.raise_for_status()
    items = r.json()['items']
    if not items: sys.exit(f'{vid}: not found')
    return items[0]['status']


def main(vid, when):
    new = dt.datetime.fromisoformat(when.replace('Z', '+00:00'))
    if new < dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1): sys.exit('the new time must be at least an hour away')
    h = {'Authorization': f'Bearer {yt_access_token()}'}
    old = status(h, vid)
    if old['privacyStatus'] != 'private' or not old.get('publishAt'): sys.exit(f'{vid}: not waiting for a publish time, left alone')
    # an update replaces the whole status part, so everything that can be set is sent back as it was
    keep = {k: old[k] for k in ('embeddable', 'license', 'publicStatsViewable', 'selfDeclaredMadeForKids', 'containsSyntheticMedia') if k in old}
    r = requests.put(API, headers=h, params={'part': 'status'}, json={'id': vid, 'status': {**keep, 'privacyStatus': 'private', 'publishAt': when}}, timeout=60)
    if r.status_code >= 400: sys.exit(f'{vid}: YouTube refused: {r.status_code} {r.text[:300]}')
    for _ in range(6):   # YouTube shows the old time for a few seconds after an update
        time.sleep(5); got = status(h, vid)
        if got.get('publishAt') and dt.datetime.fromisoformat(got['publishAt'].replace('Z', '+00:00')) == new: break
    print(vid, 'was', old['publishAt'], 'now', got.get('publishAt'), got['privacyStatus'], got.get('uploadStatus'))
    if not got.get('publishAt') or dt.datetime.fromisoformat(got['publishAt'].replace('Z', '+00:00')) != new: sys.exit('the new time was not stored')


if __name__ == '__main__': main(*sys.argv[1:3])
