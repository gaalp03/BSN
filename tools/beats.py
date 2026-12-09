#!/usr/bin/env python3
"""Beat grid + drop finder.  beats.py music.wav [drop_time]
Without drop_time: prints tempo and the strongest drop candidates (bass energy jump after a dip).
With drop_time: prints the onset-snapped beat grid around that drop (video time = music time - start)."""
import sys, numpy as np, librosa

path = sys.argv[1]
y, sr = librosa.load(path, sr=22050, mono=True)
dur = len(y) / sr
hop = 256
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop))
f = librosa.fft_frequencies(sr=sr, n_fft=2048)
ts = librosa.frames_to_time(np.arange(S.shape[1]), sr=sr, hop_length=hop)
low = S[f < 150].sum(0); full = S.sum(0)
oenv = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
tempo, beats = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, hop_length=hop, units='time')
tempo = float(np.atleast_1d(tempo)[0])
on = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, hop_length=hop, units='time')
fps = sr / hop


def win(a, b, arr):
    i0 = max(0, int(a * fps)); i1 = max(i0 + 1, int(b * fps))
    return arr[i0:i1].mean()


print(f'duration {dur:.2f}s  tempo {tempo:.1f} bpm  (beat {60 / tempo:.4f}s)')
if len(sys.argv) < 3:
    lowmax = np.percentile(low, 95)
    cands = []
    for t in np.arange(2.5, dur - 3, 0.02):
        before = win(t - 1.2, t - 0.05, low); after = win(t, t + 2.0, low)
        if after > 0.45 * lowmax:
            cands.append((after / (before + 0.05 * lowmax), t))
    cands.sort(reverse=True)
    picked = []
    for sc, t in cands:
        if all(abs(t - p) > 4 for _, p in picked):
            picked.append((sc, t))
        if len(picked) >= 6:
            break
    for sc, t in sorted(picked, key=lambda x: x[1]):
        o = min(on, key=lambda x: abs(x - t)) if len(on) else t
        print(f'  drop candidate {t:6.2f}s (onset {o:6.2f})  jump x{sc:5.2f}')
    # energy overview (per second)
    print('low-energy per 1s:', ' '.join(f'{int(t)}:{int(100 * win(t, t + 1, low) / lowmax)}' for t in range(int(dur))))
else:
    d = float(sys.argv[2])
    o = min(on, key=lambda x: abs(x - d)); print('drop snapped to onset', round(o, 3))
    near = [x for x in on if o - 8 < x < o + 22]
    print('onsets:', ' '.join(f'{x:.2f}' for x in near))
    print('beats :', ' '.join(f'{x:.2f}' for x in beats if o - 8 < x < o + 22))
    # estimate period from onsets after drop that lie on the tempo grid
    P = 60 / tempo
    post = [x for x in on if o <= x < o + 16]
    grid = [x for x in post if abs(((x - o) / P) - round((x - o) / P)) < 0.12]
    if len(grid) > 3:
        k = np.array([round((x - o) / P) for x in grid]); v = np.array(grid)
        A = np.vstack([k, np.ones_like(k)]).T
        per, off = np.linalg.lstsq(A, v, rcond=None)[0]
        print(f'fitted period {per:.4f}s  offset {off:.3f}  (bpm {60 / per:.2f})')
