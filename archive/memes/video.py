"""Turn rendered vertical meme frames (vNN.png) into 9:16 MP4 reels with an upbeat code-made beat.
python3 video.py -> memes/<post>/reel.mp4"""
import glob, os, subprocess, wave, numpy as np

ROOT = '/mnt/project-files/memes'
SR = 44100
BPM = 112
# slide timings (s): single memes hold long enough to read; carousels: cover, facts, ending
TIMES = {
    'm01-voyager-reply': [9.0], 'm03-gta-pyramid': [9.0], 'm04-voyager-wrapped': [10.0],
    'm06-geminids': [9.5], 'm07-dunesday': [8.0],
    'm02-older-than-you-think': [2.6, 5, 5, 5.5, 5, 5, 3.5],
    'm05-animals-in-space': [2.6, 5, 5, 5.5, 5, 5.5, 3.5],
}
ROOTS = [[220, 277.2, 329.6], [196, 246.9, 293.7], [174.6, 220, 261.6], [196, 246.9, 293.7]]  # A, G, F, G


def beat(seconds, seed):
    n = int(seconds * SR); t = np.arange(n) / SR; out = np.zeros(n, np.float32)
    rng = np.random.default_rng(seed); spb = 60 / BPM
    for k in range(int(seconds / spb) + 1):
        s0 = int(k * spb * SR)
        if s0 >= n: break
        L = min(n - s0, int(.25 * SR)); tt = np.arange(L) / SR
        out[s0:s0 + L] += .55 * np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)  # soft kick
        h0 = int((k + .5) * spb * SR)
        if h0 < n:
            L2 = min(n - h0, int(.05 * SR))
            out[h0:h0 + L2] += .07 * rng.standard_normal(L2) * np.exp(-np.arange(L2) / SR * 80)  # hat
        if k % 2 == 1:  # light clap
            L3 = min(n - s0, int(.12 * SR))
            out[s0:s0 + L3] += .12 * rng.standard_normal(L3) * np.exp(-np.arange(L3) / SR * 35)
        chord = ROOTS[(k // 4) % 4]
        for j, f in enumerate([chord[0], chord[1], chord[2], chord[1]]):  # 16th pluck arpeggio
            p0 = int((k + j / 4) * spb * SR)
            if p0 >= n: break
            L4 = min(n - p0, int(.22 * SR)); tt = np.arange(L4) / SR
            out[p0:p0 + L4] += .10 * np.sign(np.sin(2 * np.pi * f * 2 * tt)) * np.exp(-tt * 18) * .5 + .08 * np.sin(2 * np.pi * f * 2 * tt) * np.exp(-tt * 12)
        L5 = min(n - s0, int(spb * SR)); tt = np.arange(L5) / SR  # bass
        out[s0:s0 + L5] += .16 * np.sin(2 * np.pi * chord[0] / 2 * tt) * np.exp(-tt * 3)
    fade = np.minimum(1, np.minimum(t / .3, (seconds - t) / .8)).astype(np.float32)
    out *= fade
    return out / (np.abs(out).max() + 1e-6) * .7


def build(pid):
    d = os.path.join(ROOT, pid); frames = sorted(glob.glob(f'{d}/v[0-9][0-9].png')); times = TIMES[pid]
    assert len(frames) == len(times), (pid, len(frames), len(times))
    total = sum(times); wav = f'{d}/beat.wav'
    a = (beat(total, sum(map(ord, pid))) * 32767).astype(np.int16)
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
    inputs, filt = [], []
    for i, (f, dur) in enumerate(zip(frames, times)):
        fr = int(dur * 30)
        inputs += ['-i', f]
        # gentle push-in, plus a quick 0.25 s pop-in on each new slide
        filt.append(f'[{i}:v]scale=1188:2112,zoompan=z=\'min(1.0+0.0006*on,1.06)\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d={fr}:s=1080x1920:fps=30,'
                    f'fade=t=in:st=0:d=0.18,setsar=1[v{i}]')
    filt.append(''.join(f'[v{i}]' for i in range(len(frames))) + f'concat=n={len(frames)}:v=1:a=0[v]')
    out = f'{d}/reel.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-i', wav, '-filter_complex', ';'.join(filt),
                    '-map', '[v]', '-map', f'{len(frames)}:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], check=True)
    print(pid, f'{total:.1f}s', os.path.getsize(out) // 1024, 'KB')


if __name__ == '__main__':
    for pid in TIMES:
        build(pid)
