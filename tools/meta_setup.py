#!/usr/bin/env python3
"""One-time: turn a short-lived Facebook token into the three values the pipeline needs.
Run anywhere with Python 3 + `pip install requests` (laptop, Colab). Prints values to paste into GitHub Secrets.
  python3 meta_setup.py <APP_ID> <APP_SECRET> <SHORT_LIVED_USER_TOKEN> [page name]
The user token comes from developers.facebook.com > Tools > Graph API Explorer (your app, User token, permissions:
pages_show_list, pages_read_engagement, pages_manage_posts, pages_manage_engagement, instagram_basic,
instagram_content_publish, instagram_manage_comments, business_management). The Page token it derives does not expire."""
import sys, requests
app, secret, tok = sys.argv[1:4]; want = (sys.argv[4] if len(sys.argv) > 4 else 'Premium Shortiez').lower()
G = 'https://graph.facebook.com/v24.0'
r = requests.get(f'{G}/oauth/access_token', params={'grant_type': 'fb_exchange_token', 'client_id': app, 'client_secret': secret, 'fb_exchange_token': tok}).json()
if 'access_token' not in r: sys.exit(f'exchange failed: {r}')
pages = requests.get(f'{G}/me/accounts', params={'fields': 'id,name,access_token,instagram_business_account', 'limit': 50, 'access_token': r['access_token']}).json()
for p in pages.get('data', []):
    if want in p['name'].lower():
        ig = (p.get('instagram_business_account') or {}).get('id')
        print('\nPage:', p['name'])
        print('FB_PAGE_ID =', p['id']); print('IG_USER_ID =', ig or 'NOT LINKED: link Instagram to this Page first'); print('META_PAGE_TOKEN =', p['access_token'])
        d = requests.get(f'{G}/debug_token', params={'input_token': p['access_token'], 'access_token': f'{app}|{secret}'}).json().get('data', {})
        print('token expires_at (0 = never):', d.get('expires_at'), '| scopes:', ','.join(d.get('scopes', [])))
        break
else: sys.exit(f'No Page matching "{want}" in {[p["name"] for p in pages.get("data", [])]}: did you tick the Page when granting the token?')
