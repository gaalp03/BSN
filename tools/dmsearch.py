#!/usr/bin/env python3
"""Dailymotion search: dmsearch.py "query" [limit]  -> id height aspect duration owner title (only >=1080p, landscape)"""
import sys, json, urllib.parse, urllib.request
q = urllib.parse.quote(sys.argv[1]); lim = sys.argv[2] if len(sys.argv) > 2 else '30'
u = f'https://api.dailymotion.com/videos?search={q}&fields=id,title,duration,owner.username,height,aspect_ratio,views_total&limit={lim}'
d = json.load(urllib.request.urlopen(u, timeout=20))
for v in d.get('list', []):
    ar = v.get('aspect_ratio') or 0
    if (v['height'] or 0) >= 1000 and ar > 1.2:
        print(f"{v['id']:9s} {v['height']:5d} {ar:4.2f} {v['duration']:6d}s {v['views_total']:>9} {v['owner.username'][:16]:16s} | {v['title'][:70]}")
