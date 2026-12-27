"""Resolve the Facebook Page token for this run and export it (masked) to later steps.

Order: META_PAGE_TOKEN secret, else derive it from META_USER_TOKEN (long-lived user
token) via /me/accounts. Nothing is written to the repo. A Page token derived from a
long-lived user token does not expire, but the user token itself lasts ~60 days, so
paste a Page token as META_PAGE_TOKEN to make this permanent.
"""
import os, sys, requests
REFUSED = ''   # Meta's error code when there is a key but Meta does not accept it (the logs are public: code only)
PAGE = os.environ.get('FB_PAGE_ID', '')

def resolve():
    global REFUSED
    t = os.environ.get('META_PAGE_TOKEN', '').strip()
    if t: return t
    u = os.environ.get('META_USER_TOKEN', '').strip()
    if not u: return ''
    r = requests.get('https://graph.facebook.com/v24.0/me/accounts', params={'fields': 'id,access_token', 'access_token': u}, timeout=30).json()
    if 'error' in r: REFUSED = str(r['error'].get('code', 'unknown'))
    for p in r.get('data', []):
        if not PAGE or p['id'] == PAGE: return p['access_token']
    print('metatoken: no Page found', file=sys.stderr)
    return ''

if __name__ == '__main__':
    t = resolve()
    if t:
        print(f'::add-mask::{t}')
        with open(os.environ['GITHUB_ENV'], 'a') as f: f.write(f'META_PAGE_TOKEN={t}\n')
    elif REFUSED:   # the run goes on without Facebook and Instagram (YouTube and the state still count); its last step says so in a warning
        print(f'::warning::Meta did not accept the key, code {REFUSED}')
        with open(os.environ['GITHUB_ENV'], 'a') as f: f.write(f'META_REFUSED={REFUSED}\n')
    else:
        print('metatoken: no Meta credentials yet (skipping Facebook/Instagram)')
