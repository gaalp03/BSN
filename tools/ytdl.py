#!/usr/bin/env python3
"""YouTube downloader that copes with a rotating egress IP.

googlevideo stream URLs are bound to the IP that requested them, while the session's proxy
picks a different egress IP per connection. So: extract with yt-dlp, then keep opening fresh
connections until one is accepted (HTTP 206) and pull the whole stream over that kept-alive
connection in range chunks.

Usage: ytdl.py URL OUT_BASENAME [format] [--audio]
  video: default format 'bv*[height<=2160][vcodec^=avc1]/bv*[height<=2160]' -> OUT.mp4 (video only)
  --audio: best audio -> OUT.m4a/webm, then converted to OUT.wav (44.1k stereo)
"""
import sys, json, subprocess, time, os, requests

CHUNK = 6 * 1024 * 1024


def extract(url, fmt):
    for attempt in range(4):
        p = subprocess.run(['yt-dlp', '--js-runtimes', 'node', '-j', '--no-warnings', '-f', fmt, url],
                           capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip():
            d = json.loads(p.stdout.splitlines()[0])
            fmts = d.get('requested_formats') or [d]
            return d, fmts
        print('extract failed, retry', p.stderr[-300:], flush=True); time.sleep(3)
    raise SystemExit('extract failed')


def grab(f, out):
    url = f['url']; hdr = dict(f.get('http_headers') or {})
    size = f.get('filesize') or f.get('filesize_approx')
    pos = os.path.getsize(out) if os.path.exists(out) else 0
    fails = 0; t0 = time.time()
    with open(out, 'ab') as fh:
        while True:
            s = requests.Session(); ok = False
            try:
                while True:
                    end = pos + CHUNK - 1
                    if size:
                        end = min(end, size - 1)
                    h = dict(hdr); h['Range'] = f'bytes={pos}-{end}'
                    r = s.get(url, headers=h, timeout=40, stream=True)
                    if r.status_code == 403:
                        r.close(); break
                    if r.status_code == 416:
                        return True
                    if r.status_code not in (200, 206):
                        print('status', r.status_code, flush=True); r.close(); break
                    ok = True; got = 0
                    for b in r.iter_content(256 * 1024):
                        fh.write(b); got += len(b)
                    pos += got
                    if got == 0 or (size and pos >= size) or (r.status_code == 200):
                        if size is None and got < CHUNK and r.status_code == 206:
                            return True
                        if size and pos >= size:
                            return True
                        if r.status_code == 200:
                            return True
                    fails = 0
                    sys.stdout.write(f'\r  {pos / 1e6:7.1f} MB' + (f' / {size / 1e6:.1f}' if size else '') +
                                     f'  {pos / 1e6 / max(1e-3, time.time() - t0):.1f} MB/s'); sys.stdout.flush()
            except requests.RequestException as e:
                print('net err', str(e)[:120], flush=True)
            finally:
                s.close()
            if not ok:
                fails += 1
                if fails > 120:
                    return False


def main():
    url, base = sys.argv[1], sys.argv[2]
    audio = '--audio' in sys.argv
    args = [a for a in sys.argv[3:] if not a.startswith('--')]
    fmt = args[0] if args else ('ba[ext=m4a]/ba' if audio else 'bv*[height<=2160][fps>=50]/bv*[height<=2160]')
    for attempt in range(3):
        d, fmts = extract(url, fmt)
        f = fmts[0]
        ext = f.get('ext', 'mp4')
        out = f'{base}.{ext}.part'
        print(f"{d['id']} {d.get('title', '')[:60]} | fmt {f['format_id']} {f.get('width')}x{f.get('height')}@{f.get('fps')} "
              f"{f.get('vcodec')} {f.get('acodec')} size={f.get('filesize') or f.get('filesize_approx')}", flush=True)
        if grab(f, out):
            final = f'{base}.{ext}'
            os.replace(out, final); print('\nsaved', final)
            if audio:
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', final, '-ar', '44100', '-ac', '2', f'{base}.wav'], check=True)
                print('wav', f'{base}.wav')
            return
        print('\nretrying with fresh extraction', flush=True)
    raise SystemExit('download failed')


if __name__ == '__main__':
    main()
