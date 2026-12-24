#!/usr/bin/env python3
"""Make a public YouTube playlist, or put videos in one (run by yt-playlist.yml). Running it twice changes nothing.
Usage: yt_playlist.py "Playlist title" "Description" [VIDEO_ID ...]"""
import sys
import requests
from platforms import yt_access_token

API = 'https://www.googleapis.com/youtube/v3'


def call(method, path, h, **k):
    r = requests.request(method, f'{API}/{path}', headers=h, timeout=60, **k)
    if r.status_code >= 400: sys.exit(f'YouTube refused: {r.status_code} {r.text[:300]}')
    return r.json()


def every(path, h, **params):
    token = None
    while True:
        j = call('GET', path, h, params={**params, 'maxResults': 50, **({'pageToken': token} if token else {})})
        yield from j.get('items', [])
        token = j.get('nextPageToken')
        if not token: return


def main(title, description, *videos):
    h = {'Authorization': f'Bearer {yt_access_token()}'}
    pid = next((p['id'] for p in every('playlists', h, part='snippet', mine='true') if p['snippet']['title'] == title), None)
    if pid: print('exists already:', pid)
    else:
        pid = call('POST', 'playlists', h, params={'part': 'snippet,status'}, json={
            'snippet': {'title': title, 'description': description, 'defaultLanguage': 'en'}, 'status': {'privacyStatus': 'public'}})['id']
        print('made:', pid)
    have = {i['snippet']['resourceId']['videoId'] for i in every('playlistItems', h, part='snippet', playlistId=pid)} if videos else set()
    for v in videos:
        if v in have: print(v, 'is in it already'); continue
        call('POST', 'playlistItems', h, params={'part': 'snippet'}, json={'snippet': {'playlistId': pid, 'resourceId': {'kind': 'youtube#video', 'videoId': v}}})
        have.add(v); print(v, 'added')
    print(f'https://www.youtube.com/playlist?list={pid}')


if __name__ == '__main__': main(*sys.argv[1:])
