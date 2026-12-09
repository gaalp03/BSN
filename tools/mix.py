#!/usr/bin/env python3
"""Audio mix + final mux, based on kit/reference/mix.sh.

Usage: python3 mix.py work/NN_x/cfg.py final.mp4
cfg needs MUSIC, MSTART, TEND, SFX=[(name, t, vol)], optional MFADEIN/MFADEOUT, MVOL.
SFX names: impact / whoosh (kit/sfx) or boom / riser / glitch / tape (synthesised here, original).
"""
import sys, os, subprocess, numpy as np, soundfile as sf

KIT_SFX = '/home/user/BSN/kit/sfx'
GEN = '/home/user/BSN/work/_sfx'
SR = 48000


def gen_sfx():
    os.makedirs(GEN, exist_ok=True)
    rng = np.random.default_rng(7)
    # sub boom: pitch-dropping sine with soft click
    t = np.arange(int(SR * 1.6)) / SR
    f = 62 * np.exp(-t * 1.4) + 28
    ph = 2 * np.pi * np.cumsum(f) / SR
    boom = np.sin(ph) * np.exp(-t * 2.6) + 0.25 * np.sin(2 * ph) * np.exp(-t * 6)
    boom[:200] *= np.linspace(0, 1, 200)
    sf.write(f'{GEN}/boom.wav', np.stack([boom, boom], 1) * 0.9, SR)
    # riser: band-limited noise sweeping upwards, crescendo, ends abruptly
    n = int(SR * 1.3); t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    out = np.zeros(n); y1 = 0.0; y2 = 0.0
    for i in range(n):              # simple resonant 2-pole sweep
        fc = 300 * (8000 / 300) ** (t[i] / t[-1]); w = 2 * np.pi * fc / SR; r = 0.97
        y = noise[i] + 2 * r * np.cos(w) * y1 - r * r * y2
        out[i] = y; y2 = y1; y1 = y
    out /= np.abs(out).max(); out *= (t / t[-1]) ** 2.2
    tone = np.sin(2 * np.pi * np.cumsum(200 * (4 ** (t / t[-1]))) / SR) * (t / t[-1]) ** 3 * 0.35
    r_ = out * 0.8 + tone
    sf.write(f'{GEN}/riser.wav', np.stack([r_, r_], 1) * 0.8, SR)
    # glitch: short bit-crushed bursts
    n = int(SR * 0.28); g = np.zeros(n)
    for k in range(5):
        a = int(rng.integers(0, n - 2000)); L = int(rng.integers(600, 2500))
        g[a:a + L] += np.sign(np.sin(2 * np.pi * rng.uniform(200, 1800) * np.arange(L) / SR)) * rng.uniform(.3, .7)
    g = np.round(g * 6) / 6
    sf.write(f'{GEN}/glitch.wav', np.stack([g, g], 1) * 0.5, SR)
    # tape stop / swoosh down
    t = np.arange(int(SR * 0.5)) / SR
    f = 900 * np.exp(-t * 7) + 40
    ts = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4) * 0.6
    sf.write(f'{GEN}/tape.wav', np.stack([ts, ts], 1), SR)


def path_of(name):
    if name in ('impact', 'whoosh'):
        return f'{KIT_SFX}/{name}.mp3'
    p = f'{GEN}/{name}.wav'
    if not os.path.exists(p):
        gen_sfx()
    return p


def main(cfgp, final):
    g = {'__file__': cfgp}; exec(open(cfgp).read(), g)
    work = os.path.dirname(os.path.abspath(cfgp))
    TEND = g['TEND']; MS = g['MSTART']; SFX = g.get('SFX', [])
    fin = g.get('MFADEIN', 0.15); fout = g.get('MFADEOUT', 0.5); mvol = g.get('MVOL', 1.0)
    inputs = ['-ss', f'{MS:.3f}', '-t', f'{TEND:.3f}', '-i', g['MUSIC']]
    filt = [f'[0:a]aresample={SR},aformat=channel_layouts=stereo,afade=t=in:st=0:d={fin},afade=t=out:st={TEND - fout:.3f}:d={fout},volume={mvol}[m]']
    labels = ['[m]']
    for i, (name, t, vol) in enumerate(SFX):
        inputs += ['-i', path_of(name)]
        ms = max(0, int(round(t * 1000)))
        filt.append(f'[{i + 1}:a]aresample={SR},aformat=channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[s{i}]')
        labels.append(f'[s{i}]')
    filt.append(f'{"".join(labels)}amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95,'
                f'loudnorm=I=-13:TP=-1.2:LRA=9,aresample={SR}[o]')
    mixwav = os.path.join(work, 'mix.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(filt), '-map', '[o]',
                    '-t', f'{TEND:.3f}', '-ar', str(SR), '-c:a', 'pcm_s16le', mixwav], check=True)
    vid = g['OUT']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', mixwav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', final], check=True)
    print('wrote', final)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
