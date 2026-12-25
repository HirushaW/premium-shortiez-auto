"""Checks a finished story: length, picture size, sound level, black or frozen parts, title and text rules.  python3 tools/check.py <story>"""
import json, os, re, subprocess, sys
S = f'stories/{sys.argv[1]}'; V = f'{S}/video.mp4'; bad = []
p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', V], capture_output=True, text=True, check=True).stdout)
v = next(s for s in p['streams'] if s['codec_type'] == 'video'); dur = float(p['format']['duration'])
if (v['width'], v['height']) != (1920, 1080): bad.append(f"picture is {v['width']}x{v['height']}")
if not 480 <= dur <= 660: bad.append(f'{dur:.0f} seconds, wanted 480 to 660')
if not any(s['codec_type'] == 'audio' for s in p['streams']): bad.append('no sound')
log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', V, '-vf', 'scale=320:-2,blackdetect=d=0.3:pix_th=0.05,freezedetect=n=0.0004:d=3',
                      '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
bad += re.findall(r'black_start\S*|freeze_start\S* \S+', log)
if m := re.search(r'I:\s+(-?[\d.]+) LUFS', log[log.rfind('Summary'):]):
    lufs = float(m[1])
    if not -17 <= lufs <= -13: bad.append(f'sound level {lufs} LUFS, wanted about -15')
else: lufs = None; bad.append('sound level not found')
m = json.load(open(f'{S}/meta.json'))
if len(m['title']) > 100: bad.append('title over 100 characters')
if 'Sources:' not in m['description'] or '(AI) voice' not in m['description']: bad.append('description lacks sources or the AI voice line')
for f in ('thumb.jpg', 'social.txt', 'build/captions.srt'):
    if not os.path.exists(f'{S}/{f}'): bad.append(f'{f} is missing')
print(f'{S}: {dur:.1f} s, {os.path.getsize(V)} bytes, {lufs} LUFS')
print('PROBLEMS: ' + '; '.join(bad) if bad else 'all checks passed'); sys.exit(bool(bad))
