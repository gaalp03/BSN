#!/usr/bin/env python3
"""Vertical beat-edit renderer (1080x1920, 60 fps), grown out of kit/reference/render3.py.

Usage:  python3 edit.py work/NN_x/cfg.py [preview]

The config file is plain Python and defines:
  SOURCES = {'a': dict(path=..., crop=(w,h,x,y) or None, flip=False)}
  TEND    = total length in seconds
  SHOTS   = [dict(t0,t1,src,ss, sp, cx, cy, mode, z, fitw, inn, out, pre, shake, ...)]
  CAPS    = [dict(t0,t1,lines,sizes,y, font, pop)]
  FLASH   = [(t, amp, frames)]      PULSE = [(t, amp)]
  LEAK    = [(t, dur, (r,g,b))]     GLITCH = [(t, frames, strength)]
  GRADE   = dict(pre=dict(...), main=dict(...), vig=0.32)
  OUT     = output path
Keyframe values are either a number or a list of (fraction_of_shot, value).
"""
import numpy as np, cv2, subprocess, math, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from PIL import Image, ImageDraw, ImageFont

cv2.setNumThreads(4)
W, H, FPS = 1080, 1920, 60
FONTDIR = '/home/user/fonts'


def sm(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def kfl(k, x):
    """linear keyframes (used for speed ramps)"""
    if not isinstance(k, (list, tuple)):
        return k
    if x <= k[0][0]:
        return k[0][1]
    for (a, va), (b, vb) in zip(k, k[1:]):
        if x <= b:
            return va if b == a else va + (vb - va) * (x - a) / (b - a)
    return k[-1][1]


def kfs(k, x):
    """smooth (Hermite / Catmull-Rom style) keyframes, used for framing so pans never jerk"""
    if not isinstance(k, (list, tuple)):
        return k
    if len(k) == 1:
        return k[0][1]
    if x <= k[0][0]:
        return k[0][1]
    if x >= k[-1][0]:
        return k[-1][1]
    xs = [a for a, _ in k]; vs = [v for _, v in k]; n = len(k)

    def tan(i):
        if i == 0 or i == n - 1:
            return 0.0
        return (vs[i + 1] - vs[i - 1]) / max(1e-6, xs[i + 1] - xs[i - 1])
    for i in range(n - 1):
        if x <= xs[i + 1]:
            h = xs[i + 1] - xs[i]
            if h <= 0:
                return vs[i + 1]
            u = (x - xs[i]) / h
            h00 = 2 * u**3 - 3 * u**2 + 1; h10 = u**3 - 2 * u**2 + u
            h01 = -2 * u**3 + 3 * u**2; h11 = u**3 - u**2
            return h00 * vs[i] + h10 * h * tan(i) + h01 * vs[i + 1] + h11 * h * tan(i + 1)
    return vs[-1]


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                          'stream=width,height,r_frame_rate:format=duration', '-of', 'default=nw=1', path],
                         capture_output=True, text=True).stdout
    d = dict(l.split('=', 1) for l in out.strip().splitlines() if '=' in l)
    return int(d['width']), int(d['height']), Fraction(d['r_frame_rate']), float(d['duration'])


class Source:
    def __init__(self, path, crop=None, flip=False, fh=1920):
        self.path = path
        w, h, fps, dur = probe(path)
        self.fps = float(fps); self.dur = dur
        cw, ch, x, y = crop if crop else (w, h, 0, 0)
        self.crop = (cw, ch, x, y); self.flip = flip
        self.FH = fh
        self.FW = max(1080, int(round(cw * fh / ch / 2)) * 2)
        self.native_scale = fh / ch          # >1 means the source is being upscaled


class Reader:
    def __init__(self, src, ss, dur):
        self.src = src
        n = int(dur * src.fps) + 4
        cw, ch, x, y = src.crop
        vf = f'crop={cw}:{ch}:{x}:{y},scale={src.FW}:{src.FH}:flags=lanczos'
        if src.flip:
            vf += ',hflip'
        ss = max(0.0, ss)
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', src.path, '-frames:v', str(n),
                                   '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                                  stdout=subprocess.PIPE, bufsize=src.FW * src.FH * 3 * 2)
        self.sz = src.FW * src.FH * 3; self.buf = {}; self.next = 0; self.last = None

    def frame(self, i):
        while self.next <= i:
            b = self.p.stdout.read(self.sz)
            if len(b) < self.sz:
                break
            self.last = np.frombuffer(b, np.uint8).reshape(self.src.FH, self.src.FW, 3)
            self.buf[self.next] = self.last; self.next += 1
            for k in [k for k in self.buf if k < self.next - 4]:
                del self.buf[k]
        return self.buf.get(i, self.last)

    def get(self, t, blend):
        x = t * self.src.fps
        i = int(math.floor(x + 1e-6)); f = x - i
        a = self.frame(i)
        if not blend or f < 0.06:
            return a
        if f > 0.94:
            return self.frame(i + 1)
        b = self.frame(i + 1)
        return cv2.addWeighted(a, 1 - f, b, f, 0)

    def close(self):
        try:
            self.p.stdout.close(); self.p.kill(); self.p.wait()
        except Exception:
            pass


# ---------------------------------------------------------------- grading
XS = np.linspace(0, 1, 256, dtype=np.float32)


def mklut(con=1.1, lift=(0, 0, 0), gain=(1, 1, 1), gamma=(1, 1, 1)):
    base = np.clip(0.5 + (XS - 0.5) * con - ((XS - 0.5) ** 3) * (con - 1) * 1.6, 0, 1)
    l = np.zeros((256, 3), np.float32)
    for c in range(3):
        v = base ** (1.0 / gamma[c])
        v = v * gain[c] + lift[c] * (1 - v)
        l[:, c] = np.clip(v, 0, 1) * 255
    return l.astype(np.uint8)


class Grader:
    def __init__(self, cfg):
        g = cfg.get('GRADE', {})
        self.p = dict(sat=0.72, con=1.18, lift=(0, .025, .05), gain=(.9, .95, 1.0), gamma=(1, 1, 1), bright=0.88)
        self.p.update(g.get('pre', {}))
        self.m = dict(sat=1.10, con=1.12, lift=(0, .012, .02), gain=(1.02, 1.0, .97), gamma=(1, 1, 1), bright=1.0)
        self.m.update(g.get('main', {}))
        self.lp = mklut(self.p['con'], self.p['lift'], self.p['gain'], self.p['gamma'])
        self.lm = mklut(self.m['con'], self.m['lift'], self.m['gain'], self.m['gamma'])
        vig = g.get('vig', 0.32)
        yy, xx = np.mgrid[0:H:4, 0:W:4]
        rr = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        v = cv2.resize(np.clip(1 - vig * np.clip(rr - 0.6, 0, 1) ** 1.6, 0, 1).astype(np.float32), (W, H))
        self.vig3 = np.repeat((v * 255).astype(np.uint8)[..., None], 3, axis=2)
        self.lp3 = self.lp.reshape(1, 256, 3); self.lm3 = self.lm.reshape(1, 256, 3)

    def __call__(self, img, pre, satmul=1.0):
        q = self.p if pre else self.m
        s = q['sat'] * satmul
        if abs(s - 1) > 0.01:
            g3 = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB)
            img = cv2.addWeighted(img, s, g3, 1 - s, 0)
        out = cv2.LUT(img, self.lp3 if pre else self.lm3)
        out = cv2.multiply(out, self.vig3, scale=1 / 255)
        if q['bright'] != 1.0:
            out = cv2.convertScaleAbs(out, alpha=q['bright'])
        return out


# ---------------------------------------------------------------- captions
def font(name, size):
    f = ImageFont.truetype(os.path.join(FONTDIR, name), size)
    return f


def caption(lines, sizes, fontname='Montserrat_800ExtraBold.ttf', stroke=None, color=(255, 255, 255),
            spacing=1.25, tracking=0, shadow=True):
    h = sum(int(s * spacing) for s in sizes) + 80
    im = Image.new('RGBA', (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 36
    for ln, sz in zip(lines, sizes):
        f = font(fontname, sz)
        sw = stroke if stroke is not None else max(4, int(sz * 0.085))
        if tracking:
            # manual letter spacing
            widths = [d.textlength(ch, font=f) + tracking for ch in ln]
            tot = sum(widths) - tracking
            x = (W - tot) / 2
            for ch, wd in zip(ln, widths):
                if shadow:
                    d.text((x + 4, y + 6), ch, font=f, fill=(0, 0, 0, 110), stroke_width=sw, stroke_fill=(0, 0, 0, 110))
                d.text((x, y), ch, font=f, fill=color + (255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
                x += wd
        else:
            bb = d.textbbox((0, 0), ln, font=f, stroke_width=sw)
            x = (W - (bb[2] - bb[0])) / 2 - bb[0]
            if shadow:
                d.text((x + 4, y + 6 - bb[1]), ln, font=f, fill=(0, 0, 0, 110), stroke_width=sw, stroke_fill=(0, 0, 0, 110))
            d.text((x, y - bb[1]), ln, font=f, fill=color + (255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        y += int(sz * spacing)
    a = np.array(im).astype(np.float32) / 255
    # soften the shadow a touch
    return a


def paste_caption(img, cap, cy, scale=1.0, alpha=1.0, dy=0):
    if scale != 1.0:
        c2 = cv2.resize(cap, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
        hh, ww = cap.shape[:2]; h2, w2 = c2.shape[:2]
        canvas = np.zeros_like(cap); ox = (ww - w2) // 2; oy = (hh - h2) // 2
        sx0 = max(0, -ox); sy0 = max(0, -oy); dx0 = max(0, ox); dy0 = max(0, oy)
        w_ = min(w2 - sx0, ww - dx0); h_ = min(h2 - sy0, hh - dy0)
        canvas[dy0:dy0 + h_, dx0:dx0 + w_] = c2[sy0:sy0 + h_, sx0:sx0 + w_]; cap = canvas
    hh = cap.shape[0]
    y0 = int(cy - hh // 2 + dy); y0 = min(max(0, y0), H - hh)
    al = cap[..., 3:4] * alpha; rgb = cap[..., :3] * 255
    reg = img[y0:y0 + hh].astype(np.float32)
    img[y0:y0 + hh] = np.clip(reg * (1 - al) + rgb * al, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- effects
def window(fr, src, cx, cy, mode, z, fitw, rot=0, sx=0, sy=0, bgdim=0.45):
    """returns uint8 RGB HxW"""
    FW, FH = src.FW, src.FH
    cw = 1080.0 / z if mode == 'fill' else max(1080.0, fitw * FW) / z
    wh = min(FH, cw * 16 / 9)
    cxp = float(np.clip(cx * FW, cw / 2, FW - cw / 2)); cyp = float(np.clip(FH * cy, wh / 2, FH - wh / 2))
    if mode == 'fit':
        cyp = FH / 2
    s = W / cw
    # source rectangle that maps onto the output canvas
    x0 = cxp - (W / 2 + sx) / s; y0 = cyp - (H / 2 + sy) / s; rw = W / s; rh = H / s
    if not rot and x0 >= -0.5 and x0 + rw <= FW + 0.5:
        if abs(s - 1) < 1e-3 and y0 >= -0.5 and y0 + rh <= FH + 0.5:
            ix = int(round(x0)); iy = int(round(y0)); ix = min(max(ix, 0), FW - W); iy = min(max(iy, 0), FH - H)
            return fr[iy:iy + H, ix:ix + W].copy()
        ys0 = max(0.0, y0); ys1 = min(float(FH), y0 + rh)
        ix0 = int(round(x0)); ix1 = int(round(x0 + rw)); ix0 = max(0, ix0); ix1 = min(FW, max(ix0 + 2, ix1))
        iy0 = int(round(ys0)); iy1 = int(round(ys1))
        dy0 = int(round((ys0 - y0) * s)); dy1 = int(round((ys1 - y0) * s)); dy0 = max(0, dy0); dy1 = min(H, max(dy0 + 2, dy1))
        crop = fr[iy0:iy1, ix0:ix1]
        interp = cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA
        fg = cv2.resize(crop, (W, dy1 - dy0), interpolation=interp)
        if dy0 <= 0 and dy1 >= H:
            return fg
        out = _blurbg(fr, cxp, FW, bgdim)
        out[dy0:dy1] = fg
        _soften(out, fg, dy0, dy1)
        return out
    M = np.array([[s, 0, W / 2 - s * cxp + sx], [0, s, H / 2 - s * cyp + sy]], np.float64)
    if rot:
        R = cv2.getRotationMatrix2D((W / 2, H / 2), rot, 1.0); M = (R @ np.vstack([M, [0, 0, 1]]))[:2]
    band = FH * s
    if mode == 'fit' and band < H - 2:
        out = _blurbg(fr, cxp, FW, bgdim)
        fg = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        dy0 = max(0, int(round(H / 2 - band / 2 + sy))); dy1 = min(H, int(round(H / 2 + band / 2 + sy)))
        out[dy0:dy1] = fg[dy0:dy1]
        return out
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def _blurbg(fr, cxp, FW, bgdim):
    bx = int(np.clip(cxp, 540, FW - 540)); sl = fr[:, max(0, bx - 540):bx + 540]
    small = cv2.resize(sl, (108, 192), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 3.2)
    return cv2.convertScaleAbs(cv2.resize(small, (W, H), interpolation=cv2.INTER_CUBIC), alpha=bgdim)


def _soften(out, fg, dy0, dy1, e=14):
    """feather the band edges into the blurred background"""
    if dy0 > 0:
        a = np.linspace(0, 1, e + 2)[1:-1, None, None].astype(np.float32)
        r = out[dy0:dy0 + e].astype(np.float32); bgr = out[max(0, dy0 - 1):max(0, dy0 - 1) + 1].astype(np.float32)
        out[dy0:dy0 + e] = (r * a + bgr * (1 - a)).astype(np.uint8)
    if dy1 < H:
        a = np.linspace(1, 0, e + 2)[1:-1, None, None].astype(np.float32)
        r = out[dy1 - e:dy1].astype(np.float32); bgr = out[dy1:dy1 + 1].astype(np.float32)
        out[dy1 - e:dy1] = (r * a + bgr * (1 - a)).astype(np.uint8)


def ca(img, d):
    if d < 0.5:
        return img
    M1 = np.float32([[1, 0, d], [0, 1, 0]]); M2 = np.float32([[1, 0, -d], [0, 1, 0]])
    o = img.copy()
    o[..., 0] = cv2.warpAffine(img[..., 0], M1, (W, H), borderMode=cv2.BORDER_REPLICATE)
    o[..., 2] = cv2.warpAffine(img[..., 2], M2, (W, H), borderMode=cv2.BORDER_REPLICATE)
    return o


def mblur(img, k, vertical=False):
    k = int(k) | 1
    if k < 3:
        return img
    ker = np.zeros((k, k), np.float32)
    if vertical:
        ker[:, k // 2] = 1 / k
    else:
        ker[k // 2, :] = 1 / k
    return cv2.filter2D(img, -1, ker)


def zblur(img, amt):
    """cheap radial zoom blur: average of a few scaled copies"""
    if amt < 0.004:
        return img
    acc = img.astype(np.float32); n = 1
    for i in range(1, 5):
        s = 1 + amt * i / 4
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
        acc += cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); n += 1
    return np.clip(acc / n, 0, 255).astype(np.uint8)


def glitch(img, strength, seed):
    rng = np.random.default_rng(seed)
    img = img.astype(np.float32)
    out = img.copy()
    d = int(26 * strength) + 2
    out[..., 0] = np.roll(img[..., 0], d, axis=1); out[..., 2] = np.roll(img[..., 2], -d, axis=1)
    for _ in range(int(10 * strength) + 3):
        y0 = int(rng.integers(0, H - 60)); hh = int(rng.integers(10, 160)); dx = int(rng.integers(-140, 140) * strength)
        out[y0:y0 + hh] = np.roll(out[y0:y0 + hh], dx, axis=1)
        if rng.random() < 0.3:
            out[y0:y0 + hh, :, int(rng.integers(0, 3))] *= 1.35
    out[::3] *= 0.86
    return np.clip(out, 0, 255).astype(np.uint8)


def leak_tex(u, seed, color):
    """warm light-leak texture (float 0..255), u = 0..1 progress"""
    rng = np.random.default_rng(seed)
    sm_ = np.zeros((192, 108, 3), np.float32)
    for k in range(3):
        x0 = rng.uniform(-20, 128); y0 = rng.uniform(0, 192); vx = rng.uniform(-60, 60); vy = rng.uniform(-90, 90)
        r = rng.uniform(40, 90)
        x = x0 + vx * u; y = y0 + vy * u
        yy, xx = np.mgrid[0:192, 0:108]
        g = np.exp(-(((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)))[..., None]
        col = np.array(color, np.float32) * rng.uniform(0.7, 1.0)
        sm_ += g * col
    return cv2.resize(np.clip(sm_, 0, 255), (W, H), interpolation=cv2.INTER_CUBIC)


def screen(img, tex, a):
    t = np.clip(tex * a, 0, 255).astype(np.uint8)
    return 255 - cv2.multiply(255 - img, 255 - t, scale=1 / 255)


def sharpen(img, amt, sigma=1.3):
    if amt <= 0:
        return img
    b = cv2.GaussianBlur(img, (0, 0), sigma)
    return cv2.addWeighted(img, 1 + amt, b, -amt, 0)


# ---------------------------------------------------------------- main render
def render(cfg, preview=False, only=None):
    SOURCES = {k: Source(**v) for k, v in cfg['SOURCES'].items()}
    SHOTS = cfg['SHOTS']; TEND = cfg['TEND']; NF = round(TEND * FPS)
    CAPS = cfg.get('CAPS', []); FLASH = cfg.get('FLASH', []); PULSE = cfg.get('PULSE', [])
    LEAK = cfg.get('LEAK', []); GLITCH = cfg.get('GLITCH', []); SHAKE = cfg.get('SHAKE', [])
    FADEIN = cfg.get('FADEIN', 0.25); FADEOUT = cfg.get('FADEOUT', 0.45)
    grade = Grader(cfg)
    capimgs = []
    for c in CAPS:
        im = caption(c['lines'], c['sizes'], c.get('font', 'Montserrat_800ExtraBold.ttf'), c.get('stroke'),
                     tuple(c.get('color', (255, 255, 255))), c.get('spacing', 1.25), c.get('tracking', 0), c.get('shadow', True))
        capimgs.append(im)
    out = cfg['OUT'] if not preview else cfg['OUT'].replace('.mp4', '_preview.mp4')
    crf = cfg.get('CRF', 18)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                            '-i', '-', '-c:v', 'libx264', '-preset', 'medium' if not preview else 'ultrafast', '-crf', str(crf),
                            '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                            '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    fi = 0; t_start = time.time()
    for si, S in enumerate(SHOTS):
        t0 = S['t0']; t1 = S['t1'] if si < len(SHOTS) - 1 else TEND
        f0 = round(t0 * FPS); f1 = round(t1 * FPS) if si < len(SHOTS) - 1 else NF
        n = f1 - f0
        src = SOURCES[S['src']]
        sp = S.get('sp', 1.0); cxk = S.get('cx', 0.5); cyk = S.get('cy', 0.5)
        mode = S.get('mode', 'fill'); zk = S.get('z', 1.0); fwk = S.get('fitw', 1.0)
        inn = S.get('inn', 'cut'); outfx = S.get('out', None); pre = S.get('pre', False)
        shk = S.get('shake', 0); satm = S.get('sat', 1.0); bri = S.get('bright', 1.0)
        sharp = S.get('sharp', 0.25 if src.native_scale > 1.25 else 0.0)
        # source time integration (speed ramps)
        ts = []; acc = 0.0
        for j in range(n):
            ts.append(acc); acc += kfl(sp, (j + .5) / n) / FPS
        if isinstance(cxk, dict) or cxk == 'auto':
            import track
            o = cxk if isinstance(cxk, dict) else {}
            kfx, info = track.auto_cx(src.path, S_crop(cfg, S['src']), S['ss'], acc, tuple(o.get('cls', S.get('cls', (0,)))), o.get('bias', S.get('bias', 0.0)), pick=S.get('pick', 'center'))
            if src.flip and isinstance(kfx, list):
                kfx = [(a, 1 - v) for a, v in kfx]
            print(f'   auto cx {S["src"]}@{S["ss"]}: {kfx} {info}', flush=True)
            cxk = kfx
            if mode == 'auto':
                wfrac = 1080.0 / src.FW
                mw = info.get('maxw', 0)
                if mw > wfrac * 1.3:
                    mode = 'fit'; fwk = S.get('fitw', min(0.5, max(0.36, mw * 1.05)))
                else:
                    mode = 'fill'
                print(f'   auto mode -> {mode} (subject {mw:.2f} vs window {wfrac:.2f})', flush=True)
        if mode == 'auto':
            mode = 'fill'
        if S.get('rev'):
            ts = ts[::-1]
        rd = Reader(src, S['ss'], acc + 0.3)
        for j in range(n):
            gt = (f0 + j) / FPS; u = j / max(1, n - 1)
            spd = kfl(sp, u)
            fr = rd.get(ts[j], blend=spd < 0.8)
            cx = kfs(cxk, u); cy = kfs(cyk, u); z = kfs(zk, u); fitw = kfs(fwk, u)
            age = j; rem = n - 1 - j
            sx = sy = rot = 0.0; flash = 0.0; cad = 0.0; mbk = 0; zb = 0.0; gl = 0.0; vb = False
            # ---- entry effects
            if inn == 'hit':
                p = 1 - sm(age / 12); z *= 1 + 0.20 * p; cad = max(cad, 9 * p)
                if age < 3: mbk = [45, 25, 11][age]
                if age < 7: flash = max(flash, (1 - age / 7) ** 1.5)
                if age < 18:
                    a = (1 - age / 18) ** 2; sx += 22 * math.sin(age * 2.1) * a; sy += 16 * math.cos(age * 2.7) * a; rot += 1.0 * math.sin(age * 1.7) * a
            elif inn == 'cut':
                p = 1 - sm(age / 9); z *= 1 + 0.085 * p; cad = max(cad, 4.5 * p)
                if age < 2: mbk = [21, 9][age]
                if age < 3: flash = max(flash, 0.22 * (1 - age / 3))
            elif inn == 'soft':
                p = 1 - sm(age / 10); z *= 1 + 0.035 * p; cad = max(cad, 2 * p)
            elif inn == 'whip':
                if age < 6:
                    p = 1 - sm(age / 6); sx += -S.get('dir', 1) * W * 0.45 * p; mbk = max(mbk, int(70 * p))
                    cad = max(cad, 6 * p)
            elif inn == 'whipv':
                if age < 6:
                    p = 1 - sm(age / 6); sy += -S.get('dir', 1) * H * 0.35 * p; mbk = max(mbk, int(70 * p)); vb = True
            elif inn == 'zoomin':
                if age < 9:
                    p = 1 - sm(age / 9); z *= 1 + 0.45 * p; zb = max(zb, 0.10 * p); cad = max(cad, 6 * p)
            elif inn == 'zoomout':
                if age < 9:
                    p = 1 - sm(age / 9); z *= 1 - 0.25 * p; zb = max(zb, 0.08 * p)
            elif inn == 'glitch':
                if age < 6:
                    gl = max(gl, 1 - age / 6); cad = max(cad, 8 * (1 - age / 6))
            elif inn == 'fade':
                pass
            # ---- exit effects
            if outfx == 'whip' and rem < 6:
                p = sm((6 - rem) / 6); sx += S.get('dir', 1) * W * 0.45 * p; mbk = max(mbk, int(70 * p))
            elif outfx == 'whipv' and rem < 6:
                p = sm((6 - rem) / 6); sy += S.get('dir', 1) * H * 0.35 * p; mbk = max(mbk, int(70 * p)); vb = True
            elif outfx == 'zoom' and rem < 7:
                p = sm((7 - rem) / 7); z *= 1 + 0.5 * p; zb = max(zb, 0.12 * p)
            elif outfx == 'glitch' and rem < 4:
                gl = max(gl, (4 - rem) / 4)
            # ---- continuous shake
            if shk:
                sx += shk * (math.sin(gt * 37.0) * 0.6 + math.sin(gt * 23.0 + 1) * 0.4)
                sy += shk * (math.cos(gt * 31.0) * 0.6 + math.sin(gt * 17.0 + 2) * 0.4)
                rot += shk * 0.025 * math.sin(gt * 13.0)
            for (tk, amp, dur) in SHAKE:
                d = gt - tk
                if 0 <= d < dur:
                    a = (1 - d / dur) ** 2
                    sx += amp * math.sin(d * 60 * 2.1) * a; sy += amp * 0.8 * math.cos(d * 60 * 2.7) * a
                    rot += amp * 0.05 * math.sin(d * 60 * 1.7) * a
            # ---- global events
            for (tk, amp) in PULSE:
                d = (gt - tk) * FPS
                if 0 <= d < 9:
                    p = 1 - sm(d / 9); z *= 1 + amp * p; cad = max(cad, 3 * p * amp / 0.04)
            for (tk, amp, frames) in FLASH:
                d = (gt - tk) * FPS
                if 0 <= d < frames:
                    flash = max(flash, amp * (1 - d / frames) ** 1.5)
            for (tk, frames, strength) in GLITCH:
                d = (gt - tk) * FPS
                if 0 <= d < frames:
                    gl = max(gl, strength * (1 - d / frames * 0.5))
            img = window(fr, src, cx, cy, mode, z, fitw, rot, sx, sy)
            if mbk:
                img = mblur(img, mbk, vb)
            if zb:
                img = zblur(img, zb)
            if sharp:
                img = sharpen(img, sharp)
            if gl > 0:
                img = glitch(img, gl, seed=f0 + j)
            img = ca(img, cad)
            img = grade(img, pre, satm)
            if bri != 1.0:
                img = cv2.convertScaleAbs(img, alpha=bri)
            for li, (tk, dur, col) in enumerate(LEAK):
                if tk - dur / 2 <= gt < tk + dur / 2:
                    uu = (gt - (tk - dur / 2)) / dur
                    img = screen(img, leak_tex(uu, li * 7 + 3, col), math.sin(math.pi * uu) ** 1.2 * 0.85)
            for c, cim in zip(CAPS, capimgs):
                if c['t0'] <= gt < c['t1']:
                    k = (gt - c['t0']) * FPS; ko = (c['t1'] - gt) * FPS
                    pop = c.get('pop', 0.18)
                    sc = 1 + pop * (1 - sm(k / 6)) if k < 6 else 1.0
                    al = min(1.0, k / 3) if c.get('fadein', True) else 1.0
                    if c.get('fadeout', False):
                        al *= min(1.0, ko / 8)
                    paste_caption(img, cim, c['y'], sc, al)
            if flash > 0:
                img = cv2.convertScaleAbs(img, alpha=1 - flash, beta=255 * flash)
            if gt < FADEIN:
                img = cv2.convertScaleAbs(img, alpha=gt / FADEIN)
            if gt > TEND - FADEOUT:
                img = cv2.convertScaleAbs(img, alpha=max(0.0, (TEND - gt) / FADEOUT))
            enc.stdin.write(np.ascontiguousarray(img).tobytes())
            fi += 1
        rd.close()
        el = time.time() - t_start
        print(f'shot {si:2d} [{t0:6.2f}-{t1:6.2f}] {S["src"]}@{S["ss"]:.2f} done  frames={fi}/{NF}  {fi / el:.1f} fps', flush=True)
    enc.stdin.close(); enc.wait(); print('done', fi, out)


def S_crop(cfg, key):
    return cfg['SOURCES'][key].get('crop')


def load(path):
    g = {'__file__': path}
    exec(open(path).read(), g)
    return g


if __name__ == '__main__':
    cfg = load(sys.argv[1])
    render(cfg, preview=len(sys.argv) > 2 and sys.argv[2] == 'preview')
