"""Resolve the Facebook Page token for this run and export it (masked) to later steps.

Order: META_PAGE_TOKEN secret, else derive it from META_USER_TOKEN (long-lived user
token) via /me/accounts. Nothing is written to the repo. A Page token derived from a
long-lived user token does not expire, but the user token itself lasts ~60 days, so
paste a Page token as META_PAGE_TOKEN to make this permanent.
"""
import os, sys, requests
PAGE = os.environ.get('FB_PAGE_ID', '')

def resolve():
    t = os.environ.get('META_PAGE_TOKEN', '').strip()
    if t: return t
    u = os.environ.get('META_USER_TOKEN', '').strip()
    if not u: return ''
    r = requests.get('https://graph.facebook.com/v24.0/me/accounts', params={'fields': 'id,access_token', 'access_token': u}, timeout=30).json()
    for p in r.get('data', []):
        if not PAGE or p['id'] == PAGE: return p['access_token']
    print('metatoken: no Page found', r.get('error', {}).get('message', ''), file=sys.stderr)
    return ''

if __name__ == '__main__':
    t = resolve()
    if t:
        print(f'::add-mask::{t}')
        with open(os.environ['GITHUB_ENV'], 'a') as f: f.write(f'META_PAGE_TOKEN={t}\n')
    else:
        print('metatoken: no Meta credentials yet (skipping Facebook/Instagram)')
