#!/usr/bin/env python3
"""One-time: Google OAuth for YouTube (comments now, uploads once Google audits the API project). Needs a browser on this machine.
  python3 google_setup.py <CLIENT_ID> <CLIENT_SECRET>
Create the client in console.cloud.google.com: enable "YouTube Data API v3", OAuth consent screen = External, then
PUBLISH the app (status "In production", otherwise Google expires the token every 7 days), Credentials > OAuth client ID > Desktop app.
Sign in with the Google account that owns the @premiumshortiez channel. Prints YT_REFRESH_TOKEN and the channel id."""
import sys, http.server, urllib.parse, webbrowser, requests, threading
cid, sec = sys.argv[1:3]; port = 8765; redirect = f'http://localhost:{port}/'
scope = 'https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.force-ssl'
url = 'https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({'client_id': cid, 'redirect_uri': redirect, 'response_type': 'code', 'scope': scope, 'access_type': 'offline', 'prompt': 'consent'})
box = {}
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        box['code'] = urllib.parse.parse_qs(urllib.parse.urlparse(s.path).query).get('code', [''])[0]
        s.send_response(200); s.end_headers(); s.wfile.write(b'Done, you can close this tab.')
    def log_message(*a): pass
srv = http.server.HTTPServer(('localhost', port), H); print('Opening browser...'); webbrowser.open(url); print('If it did not open:', url)
while 'code' not in box: srv.handle_request()
t = requests.post('https://oauth2.googleapis.com/token', data={'code': box['code'], 'client_id': cid, 'client_secret': sec, 'redirect_uri': redirect, 'grant_type': 'authorization_code'}).json()
if 'refresh_token' not in t: sys.exit(f'no refresh token: {t}')
ch = requests.get('https://www.googleapis.com/youtube/v3/channels', params={'part': 'id,snippet', 'mine': 'true'}, headers={'Authorization': f'Bearer {t["access_token"]}'}).json()
print('\nYT_CLIENT_ID =', cid); print('YT_CLIENT_SECRET =', sec); print('YT_REFRESH_TOKEN =', t['refresh_token'])
print('YT_CHANNEL_ID (a repo VARIABLE, not secret) =', [(i['id'], i['snippet']['title']) for i in ch.get('items', [])])
