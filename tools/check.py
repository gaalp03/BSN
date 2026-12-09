#!/usr/bin/env python3
"""Post-render check: python3 check.py cfg.py video.mp4 [per_shot=3]
Prints ffprobe facts + loudness and writes chk/shots_N.jpg (frames from every shot, labelled)."""
import sys, os, subprocess, json, numpy as np, cv2

cfgp, vid = sys.argv[1], sys.argv[2]
per = int(sys.argv[3]) if len(sys.argv) > 3 else 3
g = {'__file__': cfgp}; exec(open(cfgp).read(), g)
work = os.path.dirname(os.path.abspath(cfgp)); os.makedirs(f'{work}/chk', exist_ok=True)
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries',
                                'stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt:format=duration,size,bit_rate',
                                '-of', 'json', vid], capture_output=True, text=True).stdout)
for s in pr['streams']:
    print(s)
fm = pr['format']; print('duration', fm['duration'], 'size MB', round(int(fm['size']) / 1e6, 1), 'kbps', int(fm['bit_rate']) // 1000)
vd = subprocess.run(['ffmpeg', '-v', 'info', '-i', vid, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr
print([l.split('] ')[1] for l in vd.splitlines() if 'mean_volume' in l or 'max_volume' in l])
SH = g['SHOTS']; TEND = g['TEND']
bounds = [(s['t0'], s['t1'] if i < len(SH) - 1 else TEND) for i, s in enumerate(SH)]


def fr(t):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', vid, '-frames:v', '1', '-vf', 'scale=216:384',
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(384, 216, 3).copy()


tiles = []
for i, (a, b) in enumerate(bounds):
    ts = [a + 0.03 + (b - a - 0.06) * (k + 0.5) / per for k in range(per)]
    for k, t in enumerate(ts):
        im = fr(t)
        cv2.putText(im, f'#{i} {t:.2f}', (3, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 3)
        cv2.putText(im, f'#{i} {t:.2f}', (3, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
        tiles.append(im)
cols = 9
while len(tiles) % cols:
    tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
for k in range(0, len(rows), 3):
    p = f'{work}/chk/shots_{k // 3}.jpg'
    cv2.imwrite(p, np.vstack(rows[k:k + 3]), [cv2.IMWRITE_JPEG_QUALITY, 82]); print(p)
