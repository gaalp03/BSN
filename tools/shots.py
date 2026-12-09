#!/usr/bin/env python3
"""Shot detection + sheet: shots.py video out.jpg [min_len=0.5] [thr=0.32] [cols=8] [w=240]
Writes one tile per shot (first/mid/last frames side by side are too big, so: mid frame) labelled 'start-end'.
Also prints the shot list.  Grid lines (tenths of width) help to pick crop centres."""
import sys, subprocess, re, numpy as np, cv2

src, out = sys.argv[1], sys.argv[2]
minlen = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
thr = float(sys.argv[4]) if len(sys.argv) > 4 else 0.32
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 8
w = int(sys.argv[6]) if len(sys.argv) > 6 else 240
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                           capture_output=True, text=True).stdout)
p = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-an', '-vf', f"scale=320:-2,select='gt(scene,{thr})',showinfo",
                    '-f', 'null', '-'], capture_output=True, text=True)
cuts = [0.0] + [float(x) for x in re.findall(r'pts_time:([0-9.]+)', p.stderr)] + [dur]
shots = [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a >= minlen]
print(f'{len(cuts) - 2} cuts, {len(shots)} shots >= {minlen}s')
tiles = []
for a, b in shots:
    t = (a + b) / 2
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', f'scale={w}:-2',
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    h = len(r.stdout) // (w * 3)
    if h == 0:
        continue
    im = np.frombuffer(r.stdout, np.uint8)[:h * w * 3].reshape(h, w, 3).copy()
    for g in range(1, 10):
        x = int(w * g / 10); cv2.line(im, (x, 0), (x, h), (0, 255, 0) if g == 5 else (0, 140, 255), 1)
    lab = f'{a:.2f}-{b:.2f}'
    cv2.putText(im, lab, (3, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 3)
    cv2.putText(im, lab, (3, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
    tiles.append(im); print(f'  {a:7.2f} - {b:7.2f}  ({b - a:.2f}s)')
hh = max(t.shape[0] for t in tiles)
tiles = [cv2.copyMakeBorder(t, 0, hh - t.shape[0], 0, 0, cv2.BORDER_CONSTANT) for t in tiles]
while len(tiles) % cols:
    tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
per = max(1, 1800 // hh)
for k in range(0, len(rows), per):
    o = out.replace('.jpg', f'_{k // per}.jpg')
    cv2.imwrite(o, np.vstack(rows[k:k + per]), [cv2.IMWRITE_JPEG_QUALITY, 80]); print(o)
