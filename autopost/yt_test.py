"""Manual API upload test for the Google audit recording. Uploads ONE short test clip as PRIVATE through the YouTube Data API.
Touches no schedule and no state files (never reads or writes posted.json)."""
import os, sys, time, requests
sys.path.insert(0, os.path.dirname(__file__))
import platforms as PF
mp4 = sys.argv[1]
at = PF.yt_access_token(); h = {'Authorization': f'Bearer {at}'}
ch = requests.get('https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true', headers=h, timeout=60).json()
print('Authorised as channel:', ch['items'][0]['snippet']['title'])
title = 'API upload test (private) ' + time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())
body = {'snippet': {'title': title, 'description': 'Private test upload from Premium Shortiez Automation for the YouTube API audit. Safe to delete.', 'categoryId': '27'},
        'status': {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False}}
r = requests.post('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', headers={**h, 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(os.path.getsize(mp4))}, json=body, timeout=60)
print('init', r.status_code)
r.raise_for_status()
j = requests.put(r.headers['Location'], data=open(mp4, 'rb'), headers={'Content-Type': 'video/mp4'}, timeout=600).json()
print('UPLOADED video id:', j['id'], '| privacy:', j['status']['privacyStatus'], '| title:', j['snippet']['title'])
print('Open in Studio: https://studio.youtube.com/video/%s/edit' % j['id'])
