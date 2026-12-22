#!/usr/bin/env python3
"""Put the series thumbnail on the first frames of a Short so every platform that takes its cover
from frame 0 (Instagram via API, TikTok via Buffer, Facebook Reels, grid previews) shows the branded cover.

Usage: python3 cover_frame.py <id> [<id> ...]
Reads  videos/<id>/video.mp4 + videos/<id>/thumb.jpg (run thumbs.py first)
Writes videos/<id>/video_cover.mp4  (original kept). The cover shows for 3 frames (0.1 s), then the
video starts exactly as before; audio is delayed 0.1 s so the voice stays in sync.
"""
import sys, os, subprocess
V = '/mnt/project-files/videos'
FR = 3  # frames of cover at 30 fps


def run(vid):
    d = f'{V}/{vid}'
    src, img, out = f'{d}/video.mp4', f'{d}/thumb.jpg', f'{d}/video_cover.mp4'
    if not (os.path.exists(src) and os.path.exists(img)):
        print('skip', vid); return
    ms = int(FR * 1000 / 30)
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', f'{FR/30:.4f}', '-i', img, '-i', src,
           '-filter_complex',
           f'[0:v]scale=1080:1920,setsar=1,format=yuv420p,fps=30[c];[1:v]scale=1080:1920,setsar=1,format=yuv420p,fps=30[m];'
           f'[c][m]concat=n=2:v=1:a=0[v];[1:a]adelay={ms}|{ms}[a]',
           '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    print('cover', out)


if __name__ == '__main__':
    for v in sys.argv[1:]:
        run(v)
