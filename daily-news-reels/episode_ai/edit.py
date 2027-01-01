"""Green-screen edit of the AI long video. Reuses the plan/morph/text engine of episode_jaati.
RAW=<dir> python3 edit.py plan | audio | still <t..> | part <n> <t0> <t1>     (words and cards: script_full.py)"""
import os,sys,math,json,glob,bisect,functools,subprocess as sp,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
HA=os.path.dirname(os.path.abspath(__file__)); HJ=HA+'/../episode_jaati'; AR=sys.argv[1:]; sys.path[:0]=[HA,HJ]
_p=open(HJ+'/preview1.py').read().split("if __name__=='__main__'")[0].replace('__file__',repr(HJ+'/preview1.py')).replace("SEG,Q=json.load(open(PF))","SEG,Q=[dict(a=0,b=1,v=1,o=0,d=1)],[]")
sys.argv=['x','none']; exec(_p); H_=HA; sys.path[:0]=[HA]
_f=open(HJ+'/full.py').read().rsplit("if __name__=='__main__'",1)[0]
_f=_f[_f.index('SC=float'):]
from script_full import P0,CARDS,CHAP,EV as SFX
ARG=AR; CASTE=[]; CT=(-1,-1)
FL='BDCA'                                    # file of each 1000 s block, 30000 pictures apart
def path(k): return D+f'{FL[k//30000]}_u/{k%30000}.jpg'
_a,_b=_f.index('K=sorted'),_f.index('@functools.lru_cache(60)')
_f=_f[:_a]+"K=sorted(set(30000*n+i for n,z in enumerate(FL) for q in glob.glob(D+z+'_u/k*.json') for i in json.load(open(q))))\n"+_f[_b:]
exec(_f.replace("'planf.json'","'plan_ai.json'").replace('elif tight: b','elif tight and tight[0]==2: b,n=e,P0[i+1][0]; Q.append((round(o),-2))\n        elif tight: b').replace('import P0,CARDS,CASTE,CT,CHAP','import P0,CARDS,CHAP').split('def audio():')[0])
_look=look
W,H=1920,1080
def make_bg():
    y,x=np.mgrid[0:H,0:W].astype(np.float32); k=(y/H)[...,None]
    im=np.array([8,14,34.])*(1-k)+np.array([14,10,30.])*k
    im+=np.exp(-(((x-1480)/640)**2+((y-430)/440)**2))[...,None]*np.array([14,50,84.])       # blue glow behind the words
    im+=np.exp(-(((x-540)/520)**2+((y-420)/470)**2))[...,None]*np.array([34,40,74.])        # softer one behind the anchor
    im+=np.exp(-(((x-1900)/420)**2+((y-1060)/300)**2))[...,None]*np.array([70,14,24.])      # a trace of red
    r=np.random.default_rng(7); c=np.zeros((H,W),np.float32)                                # circuit tracks
    for _ in range(46):
        px,py=int(r.integers(0,48))*40,int(r.integers(0,27))*40; pts=[(px,py)]
        for _ in range(int(r.integers(2,5))):
            dx,dy=[(1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1)][int(r.integers(0,6))]; l=int(r.integers(2,6))*40; px+=dx*l; py+=dy*l; pts.append((px,py))
        cv2.polylines(c,[np.array(pts,np.int32)],False,.55,2,cv2.LINE_AA); cv2.circle(c,pts[0],6,1.,-1,cv2.LINE_AA); cv2.circle(c,pts[-1],6,1.,2,cv2.LINE_AA)
    g=cv2.GaussianBlur(c,(0,0),9); c=cv2.GaussianBlur(c,(0,0),1.4); im+=(c*.75+g*1.1)[...,None]*np.array([16,46,66.])
    im*=(1-.5*(((x-W/2)/W)**2+((y-H/2)/H)**2))[...,None]
    im+=r.normal(0,.8,(H,W,1)); return im.clip(0,255).astype(np.float32)
BGS=make_bg()
GRN=np.array([22,166,79],np.float32); _key=key
def unchair(f):
    """The phone app sometimes leaves a pale mint piece of the chair beside the neck: paint it back to flat green."""
    r,g,b=[f[...,i].astype(np.int16) for i in range(3)]; lo,ex=np.minimum(r,b),g-np.maximum(r,b)
    p=((ex>3)&(lo>92)&(b>r-8)).astype(np.uint8); p=cv2.morphologyEx(p,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(p)
    bg=cv2.dilate((np.abs(f.astype(np.int16)-GRN.astype(np.int16)).max(2)<26).astype(np.uint8),np.ones((25,25),np.uint8)); ok=[i for i in range(1,n) if st[i,4]>60 and bg[l==i].any()]
    if not ok: return f
    m=np.isin(l,ok).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    m&=(ex>-14)&(g>62); f=f.copy(); f[m>0]=GRN.astype(np.uint8); return f                        # skin and jacket are never touched
def key(f):
    """Old outline key, but anything well inside the body stays as recorded: the anchor wears a green T-shirt."""
    f=unchair(f); c,a=_key(f); d=np.abs(f.astype(np.float32)-GRN).max(2)
    n,l,st,_=cv2.connectedComponentsWithStats((d<26).astype(np.uint8)); big=np.isin(l,[i for i in range(1,n) if st[i,4]>140]).astype(np.uint8)
    far=cv2.distanceTransform(1-big,cv2.DIST_L2,5); u=np.clip((far-14)/10,0,1)
    a=np.maximum(a,u); u=np.clip((far-20)/14,0,1)[...,None]
    return (c*(1-u)+f*u).astype(np.uint8),a
def look(c):
    """Light, colour and gentle skin clean-up; eyes, beard and glasses keep their detail."""
    s=cv2.resize(c,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); b=cv2.bilateralFilter(s,9,26,7); yc=cv2.cvtColor(s,cv2.COLOR_RGB2YCrCb)
    m=cv2.inRange(yc,(70,134,85),(245,178,130)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),4)
    df=cv2.resize((b.astype(np.float32)-s)*m[...,None]*.7,(c.shape[1],c.shape[0])); x=(c+df)/255; mk=cv2.resize(m,(c.shape[1],c.shape[0]))[...,None]
    x=x.clip(0,1); x=x+(.05+mk*.20)*x*(1-x); q=x.mean(2,keepdims=True); x=q+(x-q)*1.09; x=x*np.array([1.015,1.,.985],np.float32)
    x=(x*255).clip(0,255).astype(np.uint8); g=cv2.GaussianBlur(x,(0,0),1.8); return cv2.addWeighted(x,1.5,g,-.5,0)
SCL=1.15; MA=np.float32([[SCL,0,560-1016*SCL],[0,SCL,H*(1-SCL)+34]])
def anchor_on(im,f):
    c,a=key(f); a=tidy(a); c=look(c); c=cv2.warpAffine(c,MA,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(a.astype(np.float32),MA,(W,H),flags=cv2.INTER_LINEAR)
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(480,270)),(0,0),9),(W,H))[...,None]           # soft shadow parts him from the background
    a=np.clip(a,0,1)[...,None]; im*=(1-.30*sh*(1-a)); return c*a+im*(1-a)
PICS={'robot':Image.open(D+'robot.webp').convert('RGB')}
def frame_pic(n,p,w=700):
    s=PICS[n]; h=int(w*9/16); z=1.02+.05*p; iw=s.width/z; ih=iw*9/16; x0,y0=(s.width-iw)/2,(s.height-ih)/2
    return s.resize((w,h),Image.LANCZOS,box=(x0,y0,x0+iw,y0+ih))
X=1185
def words(im,t):
    for card in CARDS:
        a,b,rows=card[:3]; t0,t1=T(a),T(b) if b<9000 else TOT+1
        if not t0<=t<t1: continue
        rows=sorted(rows,key=lambda q:0); out=min(1,(t1-t)/.25); L=Image.new('RGBA',(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(L); ph=0
        Ls=[lab(q[3],q[2],q[1],660) for q in rows]; hs=[l.height+(12 if q[1] in BOX else -16) for l,q in zip(Ls,rows)]
        if len(card)>3: ph=394+34
        y=max(60,(470 if ph else 440)-(sum(hs)+ph)//2)
        if ph:
            e=ease((t-t0)/.5); p=frame_pic(card[3],(t-t0)/(t1-t0),690); mk=Image.new('L',p.size,0); ImageDraw.Draw(mk).rounded_rectangle((0,0,p.width-1,p.height-1),18,fill=int(255*e))
            yy=int(y+(1-e)*24); d.rounded_rectangle((X-5,yy-5,X+694,yy+p.height+4),22,fill=(255,210,31,int(255*e))); L.paste(p,(X,yy),mk)
            d.rounded_rectangle((X+10,yy+p.height-46,X+172,yy+p.height-10),8,fill=(8,12,26,int(225*e))); d.text((X+91,yy+p.height-19),'सांकेतिक चित्र',font=fnt(25,'Mukta'),fill=(235,235,240,int(255*e)),anchor='ms'); y+=ph
        else: d.rectangle((X-32,y,X-24,y+int(sum(h*ease((t-T(q[0]))/.45) for q,h in zip(rows,hs)))),fill=YEL)
        for q,l,h in zip(rows,Ls,hs): put(L,l,X,y,ease((t-T(q[0]))/.35)); y+=h
        if out<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*out)))
        im.alpha_composite(L)
    for a,_,s in CHAP:
        t0=T(a)
        if t0<=t<t0+4.5: put(im,lab(s,54,'R',900),70,56,min(ease((t-t0)/.4),(t0+4.5-t)/.3))
    im.alpha_composite(LOGO,(1920-128,1080-128))
EV=sorted({T(q[0]) for c in CARDS for q in c[2]}|{T(c[0]) for c in CARDS}|{T(c[1]) if c[1]<9000 else TOT+1 for c in CARDS}); PT=[(T(c[0]),T(c[1])) for c in CARDS if len(c)>3]
def lines(t):
    L=Image.new('RGBA',(1920,1080),(0,0,0,0)); words(L,t); a=np.asarray(L).astype(np.float32); al=a[...,3:]/255; return a[...,:3]*al,1-al
def render(f0,n,sink):
    lay=None; key_=None; mov=lambda t:any(-1/F<=t-e<.95 for e in EV) or any(-.35<=t-e<=.05 for e in EV) or any(a<=t<=b for a,b in PT) or any(-.05<=t-T(a)<4.6 and not .6<t-T(a)<4.1 for a,_,_ in CHAP)
    for j in range(f0,f0+n):
        t=j/F+1e-6; i=max(0,bisect.bisect_right(OO,t+1e-5)-1); p=SEG[i]; l=int(round((t-p['o'])*F)); Ln=round(p['d']*F); l=min(l,Ln-1); J=4; f=shot(src(p,l))
        if i+1 in JO and l>=Ln-J: f=morph(f,shot(src(SEG[i+1],0)),(l-(Ln-J)+.5)/(2*J))
        elif i in JO and l<J: f=morph(shot(src(SEG[i-1],round(SEG[i-1]['d']*F)-1)),f,(l+J+.5)/(2*J))
        im=anchor_on(BGS.copy(),f); m=mov(t)
        if lay is None or m or key_: key_=m; lay=lines(t)
        sink(Image.fromarray((im*lay[1]+lay[0]).clip(0,255).astype(np.uint8)),t)
def audio():
    import soundfile as sf
    S_={}
    for z in sorted({FL[int(p['a']//1000)] for p in SEG}):
        if not os.path.exists(D+z+'.gate.wav'):
            sp.run(['ffmpeg','-v','error','-y','-i',D+z+'.48k.wav','-af',open(R+'polish_chain.txt').read().strip(),'-ar','48000','-ac','1',D+z+'.clean.wav'],check=True)
            y,sr=sf.read(D+z+'.clean.wav',dtype='float32'); x,_=sf.read(D+z+'.48k.wav',dtype='float32'); h=480; n=len(x)//h
            db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9); v=np.convolve(db>-38,np.ones(23),'same')>0
            g=np.convolve(np.where(v,1,10**(-18/20)).astype(np.float32),np.ones(7)/7,'same'); m=min(len(y),n*h); sf.write(D+z+'.gate.wav',y[:m]*np.interp(np.arange(m),np.arange(n)*h+h/2,g),sr)
        S_[z]=sf.read(D+z+'.gate.wav',dtype='float32')[0]
    N=round(TOT*48000); out=np.zeros(N+4800,np.float32)
    for p in SEG:
        a=p['a']%1000; x=S_[FL[int(p['a']//1000)]][int(a*48000):int((a+p['b']-p['a'])*48000)]
        r=sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f"atempo={p['v']}",'-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True).stdout
        y=np.frombuffer(r,np.float32).copy(); n=min(len(y),round(p['d']*48000)); y=y[:n]; k=480; y[:k]*=np.linspace(0,1,k); y[-k:]*=np.linspace(1,0,k); o=round(p['o']*48000); out[o:o+n]+=y
    sf.write(D+'vo.wav',out[:N],48000)
    inp=['-i',D+'vo.wav','-stream_loop','-1','-i',R+'brand/music.mp3']; fc=['[0:a]loudnorm=I=-15:TP=-1.5:LRA=8,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc]',f'[1:a]atrim=0:{TOT},volume=-19dB,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=1,afade=t=out:st={TOT-1.5}:d=1.5[m]','[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=500[md]']
    for j,(s,at_,gn) in enumerate(SFX): inp+=['-i',R+f'brand/{s}.wav']; fc.append(f'[{2+j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={gn}dB,adelay={int(max(0,T(at_)-.05)*1000)}:all=1[x{j}]')
    fc.append('[v][md]'+''.join(f'[x{j}]' for j in range(len(SFX)))+f'amix=inputs={2+len(SFX)}:normalize=0:duration=first,atrim=0:{TOT},alimiter=limit=0.84:level=disabled[o]')
    sp.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',D+'mix.wav'],check=True)
m=AR[0]
if m=='plan': print('total',round(TOT,2),'s; joins',len(JO)); print('joins score',Q); [print(round(p['o'],2),round(p['a'],2),round(p['b'],2),p['v']) for p in SEG]
elif m=='audio': audio()
elif m=='jt': print(' '.join(f"{SEG[i]['o']+k/F:.3f}" for i in JO for k in(-5,-1,1,5)))
elif m=='pics':      # key check on given source pictures
    for k in map(int,AR[1:]): Image.fromarray(anchor_on(BGS.copy(),pic(k)).clip(0,255).astype(np.uint8)).save(D+f'pk_{k}.png')
elif m=='still':
    for t in map(float,AR[1:]): render(round(t*F),1,lambda im,_:im.save(D+f'fs_{t:07.2f}.png'))
elif m=='part':
    n,a,b=AR[1],round(float(AR[2])*F),min(round(float(AR[3])*F),round(TOT*F))
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-g','60','-pix_fmt','yuv420p',D+f'part{n}.tmp.mp4'],stdin=sp.PIPE)
    render(a,b-a,lambda im,_:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(D+f'part{n}.tmp.mp4',D+f'part{n}.mp4')
