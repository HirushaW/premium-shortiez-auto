"""Daily token health: days left on the long-lived Meta user token and its data-access window. Writes state/token_health.json."""
import os, json, time, requests
u = os.environ.get('META_USER_TOKEN', '').strip(); out = {'checked': time.strftime('%Y-%m-%d', time.gmtime())}
if u:
    try:
        d = requests.get('https://graph.facebook.com/v24.0/debug_token', params={'input_token': u, 'access_token': u}, timeout=30).json(); err = d.get('error', {}).get('code'); d = d.get('data', {})
        if err: out['refused'] = err
        now = time.time()
        out.update(valid=d.get('is_valid'), expires_days=round((d.get('expires_at', 0) - now) / 86400) if d.get('expires_at') else None,
                   data_access_days=round((d.get('data_access_expires_at', 0) - now) / 86400) if d.get('data_access_expires_at') else None)
    except Exception as e: out['error'] = str(e)[:100]
if os.environ.get('META_REFUSED'): out.setdefault('refused', os.environ['META_REFUSED'])   # what the jobs themselves were told, so this file never says fine while they skip Meta
json.dump(out, open('state/token_health.json', 'w')); print(out)
if out.get('valid') is False or min([x for x in (out.get('expires_days'), out.get('data_access_days')) if x is not None] or [99]) < 14:
    print('::warning::Meta token needs renewal soon')
