#!/usr/bin/env python3
"""Subject tracking for 9:16 reframing (YOLO).  Used by edit.py when a shot has cx='auto'.

auto_cx(path, crop, ss, srcdur, classes) -> (keyframes [(frac,cx)], info)
  - samples ~8 frames/s of the shot, detects the given COCO classes,
  - follows one subject (largest + most central at the start, then nearest to previous),
  - returns smoothed horizontal centre keyframes (0..1 of the cropped frame width).
CLI: track.py video ss dur [classes]  -> prints keyframes and writes a framing preview."""
import sys, os, json, subprocess, numpy as np, cv2, hashlib

_model = None
_pose = None
CACHE = '/home/user/BSN/work/_track_cache.json'


def model():
    global _model
    if _model is None:
        from ultralytics import YOLO
        _model = YOLO('/home/user/models/yolo11s.pt')
    return _model


def pose():
    global _pose
    if _pose is None:
        from ultralytics import YOLO
        _pose = YOLO('/home/user/models/yolo11s-pose.pt')
    return _pose


def frames(path, crop, ss, dur, fps=8, w=960):
    vf = f'fps={fps},scale={w}:-2'
    if crop:
        cw, ch, x, y = crop
        vf = f'crop={cw}:{ch}:{x}:{y},' + vf
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', path, '-t', f'{dur:.3f}', '-vf', vf,
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                         '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip().split(',')
    sw, sh = int(pr[0]), int(pr[1])
    cw, ch = (crop[0], crop[1]) if crop else (sw, sh)
    h = int(round(ch * w / cw / 2)) * 2
    n = len(p.stdout) // (w * h * 3)
    return [np.frombuffer(p.stdout, np.uint8)[i * w * h * 3:(i + 1) * w * h * 3].reshape(h, w, 3) for i in range(n)], w, h


def auto_cx(path, crop, ss, dur, classes=(0,), bias=0.0, head=True, pick='center'):
    key = hashlib.md5(json.dumps([path, crop, round(ss, 3), round(dur, 3), list(classes), bias, head] + ([pick] if pick != 'center' else [])).encode()).hexdigest()
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    if key in cache:
        return cache[key]['kf'], cache[key]['info']
    fr, w, h = frames(path, crop, ss, max(dur, 0.15))
    if not fr:
        return 0.5, {'n': 0}
    usepose = tuple(classes) == (0,)
    if usepose:
        res = pose().predict(fr, conf=0.25, verbose=False, imgsz=640)
    else:
        res = model().predict(fr, conf=0.25, classes=list(classes), verbose=False, imgsz=640)
    xs = []; prev = None; widths = []
    for r in res:
        b = r.boxes.xyxy.cpu().numpy() if r.boxes is not None else np.zeros((0, 4))
        if len(b) == 0:
            xs.append(None); continue
        cxs = (b[:, 0] + b[:, 2]) / 2 / w; area = (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1]) / (w * h)
        if prev is None and pick == 'right':
            score = cxs * (area > 0.3 * area.max())
        elif prev is None and pick == 'left':
            score = (1 - cxs) * (area > 0.3 * area.max())
        elif prev is None:
            score = area * (1.2 - np.abs(cxs - 0.5))
        else:
            score = area * 0.3 + (1 - np.minimum(1, np.abs(cxs - prev) * 3))
        i = int(np.argmax(score)); bx = b[i]
        x = (bx[0] + bx[2]) / 2 / w
        if usepose and r.keypoints is not None and len(r.keypoints.data) > i:
            kp = r.keypoints.data[i].cpu().numpy()[:5]      # nose, eyes, ears
            vis = kp[kp[:, 2] > 0.5]
            if len(vis):
                hx = vis[:, 0].mean() / w
                x = 0.7 * hx + 0.3 * x                      # keep the face in, lean to the body
        xs.append(x); prev = x; widths.append((bx[2] - bx[0]) / w)
    idx = [i for i, v in enumerate(xs) if v is not None]
    if not idx:
        out = (0.5, {'n': len(xs), 'found': 0})
    else:
        arr = np.interp(np.arange(len(xs)), idx, [xs[i] for i in idx])
        # smooth (moving average ~0.4 s) and clamp per-frame speed
        k = 3
        if len(arr) > 2 * k:
            pad = np.pad(arr, k, mode='edge'); arr = np.convolve(pad, np.ones(2 * k + 1) / (2 * k + 1), 'valid')
        arr = arr + bias
        n = len(arr)
        step = max(1, n // 6)
        kf = [(round(i / max(1, n - 1), 3), round(float(arr[i]), 4)) for i in range(0, n, step)]
        if kf[-1][0] < 1.0:
            kf.append((1.0, round(float(arr[-1]), 4)))
        info = {'n': n, 'found': len(idx), 'maxw': round(float(max(widths)), 3) if widths else 0,
                'aspect': round(w / h, 3)}
        out = (kf, info)
    cache[key] = {'kf': out[0], 'info': out[1]}
    json.dump(cache, open(CACHE, 'w'))
    return out


if __name__ == '__main__':
    path, ss, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    cls = tuple(int(c) for c in sys.argv[4].split(',')) if len(sys.argv) > 4 else (0,)
    print(auto_cx(path, None, ss, dur, cls))
