"""Full-screen GFX: the February trade-deal post, highlighted line, and the 50% sum. RAW=<dir> PLAN=plan_prev python3 trump_gfx.py"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.argv=['edit_rw.py','none']; __file__=HERE+'/edit_rw.py'; exec(open(__file__).read())
P=Image.open(D+'orig/trump.png').convert('RGB'); P=P.crop((3,4,775,900)); k=900/P.height; P=P.resize((round(P.width*k),900),Image.LANCZOS); a0=np.asarray(P).astype(np.float32)
HL=[(459,512,722,548,2.9,3.6),(16,549,74,585,3.6,3.85)]; yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32); bgk=np.stack([18+26*np.exp(-((xx-1400)/900)**2-((yy-300)/600)**2)*q for q in(1.3,1.1,3.2)],-1)
PX,PY=1920-P.width-90,96; sh=np.zeros((1080,1920),np.float32); sh[PY-6:PY+906,PX-6:PX+P.width+6]=1; bgk*=(1-.6*cv2.GaussianBlur(sh,(0,0),26))[...,None]
R_=[(.35,'S',58,'Donald Trump की post'),(3.5,'W',128,'25% से 18%'),(4.9,'S',56,'25% tax + Russia के तेल की वजह से 25%'),(5.2,'R',92,'कुल 50% तक था')]
def frame(t):
    x=bgk.copy(); q=a0.copy()
    for x0,y0,x1,y1,s,e in HL:
        u=min(1,max(0,(t-s)/(e-s))); X0,Y0,X1,Y1=[round((v-d)*k) for v,d in((x0,3),(y0,4),(x1,3),(y1,4))]; X1=X0+round((X1-X0)*u); q[Y0:Y1,X0:X1]*=np.float32([1,.86,.18])
    u=ease(min(1,t/.45)); dy=round((1-u)*40); h=min(900,1080-PY-dy); x[PY+dy:PY+dy+h,PX:PX+P.width]=q[:h]*u+x[PY+dy:PY+dy+h,PX:PX+P.width]*(1-u)
    im=Image.fromarray(x.clip(0,255).astype(np.uint8)).convert('RGBA'); y=330
    for s,st,z,tx in R_: l=lab(tx,z,st,980); put(im,l,90,y,ease((t-s)/.35)) if t>s else None; y+=l.height+22
    return im.convert('RGB')
e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',D+'orig/trump.mp4'],stdin=sp.PIPE)
for j in range(300): e.stdin.write((frame(j/30) if j<200 else L_).tobytes()); L_=frame(j/30) if j==199 else (L_ if j>199 else None)
e.stdin.close(); e.wait(); frame(6.5).save(D+'orig/trump_t.jpg')
