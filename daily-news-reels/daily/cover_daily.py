"""Cover 1080x1920 for the 17 Dec daily reel. python3 cover_daily.py WORKDIR t"""
import sys, subprocess as sp, numpy as np
from PIL import Image, ImageDraw
sys.argv += [] ; WD, T = sys.argv[1], float(sys.argv[2])
sys.argv = ['x', WD]
import render_daily as R
raw = sp.run(['ffmpeg','-v','error','-ss',str(T),'-i',WD+'/voice_cut.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr = np.frombuffer(raw,np.uint8).reshape(1920,1080,3)
bg = R.background(); d = ImageDraw.Draw(bg)
rows=[("मंत्री जी","W",150),("ख़ुद धरने पर!","Y",150),("सरकार vs सरकार","R",96),("+ India-EU डील · Chandigarh","W",58)]
y=430
for t,c,n in rows:
    R.mtext(d,540,y,t,n,R.COL[c],stroke=4); y+=n*1.08
base=np.array(bg.convert('RGB')).astype(np.float32); SH=330
fg,al=R.key(fr[:1920-SH]); base[SH:]=base[SH:]*(1-al)+fg*al
Image.fromarray(base.astype(np.uint8)).save(WD+'/cover.jpg',quality=92)
