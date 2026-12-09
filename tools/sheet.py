#!/usr/bin/env python3
"""Contact sheet: sheet.py video out.jpg [start] [end] [step] [cols] [width]
Frames are labelled with their timestamp so shots can be picked precisely."""
import sys, os, subprocess, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
a = float(sys.argv[3]) if len(sys.argv)>3 else 0
b = float(sys.argv[4]) if len(sys.argv)>4 else dur
st = float(sys.argv[5]) if len(sys.argv)>5 else 1.0
cols = int(sys.argv[6]) if len(sys.argv)>6 else 6
w = int(sys.argv[7]) if len(sys.argv)>7 else 320
tiles=[]; t=a
while t < min(b,dur-0.05):
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',src,'-frames:v','1','-vf',f'scale={w}:-2','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
    if p.stdout:
        h=len(p.stdout)//(w*3); im=np.frombuffer(p.stdout,np.uint8)[:h*w*3].reshape(h,w,3).copy()
        if os.environ.get('GRID'):
            for g in range(1,10):
                x=int(w*g/10); cv2.line(im,(x,0),(x,h),(0,255,0) if g==5 else (0,160,255),1)
                cv2.putText(im,str(g),(x+2,h-6),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,255,0),1)
        cv2.putText(im,f'{t:.2f}',(4,22),cv2.FONT_HERSHEY_SIMPLEX,0.65,(0,0,0),4); cv2.putText(im,f'{t:.2f}',(4,22),cv2.FONT_HERSHEY_SIMPLEX,0.65,(0,255,255),2)
        tiles.append(im)
    t+=st
if not tiles: sys.exit('no frames')
h=max(x.shape[0] for x in tiles)
tiles=[cv2.copyMakeBorder(x,0,h-x.shape[0],0,0,cv2.BORDER_CONSTANT) for x in tiles]
while len(tiles)%cols: tiles.append(np.zeros_like(tiles[0]))
rows=[np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]
cv2.imwrite(out,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,80]); print(out,len(tiles))
