"""Whole green-screen edit. Global time x: file B as recorded, file A = 1000 + its own time.
RAW=<dir> python3 full.py plan | audio | still <t..> | part <n> <t0> <t1>     (words and cards: script_full.py)"""
import os,sys,math,json,glob,bisect,functools,subprocess as sp,numpy as np,cv2
H_=os.path.dirname(os.path.abspath(__file__)); ARG=sys.argv[1:]; sys.argv=['preview1.py','none']
exec(open(H_+'/preview1.py').read().replace('__file__',repr(H_+'/preview1.py')).split("if __name__=='__main__'")[0])
from script_full import P0,CARDS,CASTE,CT,CHAP
SC=float(os.environ.get('SC','1')); w_,h_=int(1920*SC),int(1080*SC)
K=sorted(set(sum((json.load(open(q)) for q in glob.glob(D+'B_u/k*.json')),[]))|{30000+i for q in glob.glob(D+'A_u/k*.json') for i in json.load(open(q))})
path=lambda k:D+(f'A_u/{k-30000}.jpg' if k>=30000 else f'B_u/{k}.jpg')
@functools.lru_cache(60)
def pic(k):
    f=cv2.cvtColor(cv2.imread(path(k)),cv2.COLOR_BGR2RGB); return f if SC==1 else cv2.resize(f,(w_,h_),interpolation=cv2.INTER_AREA)
@functools.lru_cache(3000)
def tiny(k):
    x=cv2.resize(cv2.imread(path(k),cv2.IMREAD_REDUCED_COLOR_8),(96,54),interpolation=cv2.INTER_AREA).astype(np.float32); x[:26]*=1.6; return x
NAT=.92
def plan():
    SEG=[];a=P0[0][0]-.12;o=0;Q=[]
    for i,(s,e,v,g,*tight) in enumerate(P0):
        if i+1==len(P0): b,n=e+g*v,0
        elif tight: b,n=e+.03,P0[i+1][0]-max(.08,g*v-.03); Q.append((round(o),-1))
        elif 0<=P0[i+1][0]-e<=NAT: b=(e+P0[i+1][0])/2; n=b
        else: m,b,n=best(e,P0[i+1][0],g*v); Q.append((round(o),round(float(m),1)))
        d=round((b-a)/v*F)/F; SEG.append(dict(a=float(a),b=float(b),v=v,o=o,d=d)); o+=d; a=n
    return SEG,Q
PF=D+'planf.json'
if ARG[0]=='plan': json.dump(plan(),open(PF,'w'))
SEG,Q=json.load(open(PF)); TOT=SEG[-1]['o']+SEG[-1]['d']
JO=[i for i in range(1,len(SEG)) if abs(SEG[i]['a']-SEG[i-1]['b'])>.02]
OO=[p['o'] for p in SEG]
def T(x):
    for p in SEG:
        if x<=p['b']: return p['o']+max(0,x-p['a'])/p['v']
    return TOT
def look(c):
    x=c.astype(np.float32)/255; x=x+.16*x*(1-x); m=x.mean(2,keepdims=True); x=m+(x-m)*1.10; x=x*np.array([1.012,1.,.985],np.float32)
    x=(x*255).clip(0,255).astype(np.uint8); g=cv2.GaussianBlur(x,(0,0),1.6*SC); return cv2.addWeighted(x,1.45,g,-.45,0)
BGS=np.asarray(BG.convert('RGB').resize((w_,h_),Image.LANCZOS)).astype(np.float32)
cv2_w,cv2_h=W,H
W,H=w_,h_; GX,GY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))   # mix/morph/head work at this size
def head(f):
    a=cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA).astype(np.int16); m=(a[...,1]-np.maximum(a[...,0],a[...,2]))<20
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); y=np.where(m[:,200:380].sum(1)>14)[0]
    if not len(y): return np.zeros(2)
    x=np.where(m[y[0]:y[0]+50].sum(0)>10)[0]; return np.array([x.mean() if len(x) else 290,y[0]])*4.*SC
FW=W/640
def mix(A_,B_,u,far=130):
    g=[cv2.cvtColor(cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY) for x in(A_,B_)]
    f1,f2=[cv2.GaussianBlur(f,(0,0),1.6)*FW for f in(DIS.calc(g[0],g[1],None),DIS.calc(g[1],g[0],None))]
    X_,Y_=GX,GY; U=[cv2.resize(f,(W,H)) for f in(f1,f2)]
    wa=cv2.remap(A_,X_-U[0][...,0]*u,Y_-U[0][...,1]*u,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); wb=cv2.remap(B_,X_-U[1][...,0]*(1-u),Y_-U[1][...,1]*(1-u),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    sm=lambda i:cv2.resize(i,(640,360),interpolation=cv2.INTER_AREA); e=cv2.GaussianBlur(sm(cv2.absdiff(wa,wb).max(2)).astype(np.float32),(0,0),2.4)
    m=np.maximum(np.hypot(f1[...,0],f1[...,1]),np.hypot(f2[...,0],f2[...,1]))/SC
    c=np.clip((44-e)/16,0,1)*np.clip((far-m)/30,0,1); c=cv2.resize(cv2.GaussianBlur(cv2.erode(c.astype(np.float32),np.ones((5,5))),(0,0),2),(W,H))[...,None]
    n=A_ if u<.5 else B_; o=cv2.addWeighted(wa,1-u,wb,u,0)
    return o if c.min()>.99 else (o*c+n*(1-c)).astype(np.uint8)
def lines(t):          # full-size text layer (premultiplied, output size) and whether it is still moving
    L=Image.new('RGBA',(1920,1080),(0,0,0,0)); words(L,t); a=np.asarray(L.resize((w_,h_),Image.LANCZOS) if SC!=1 else L).astype(np.float32); al=a[...,3:]/255; return a[...,:3]*al,1-al
EV=sorted({T(q[0]) for c in CARDS for q in c[2]}|{T(c[0]) for c in CARDS}|{T(c[1]) if c[1]<5000 else TOT+1 for c in CARDS}|{T(s) for s,_ in CASTE}|{T(CT[0]),T(CT[1])})
def words(im,t):
    for a,b,rows in CARDS:
        t0,t1=T(a),T(b) if b<5000 else TOT+1
        if not t0<=t<t1: continue
        out=min(1,(t1-t)/.25); L=Image.new('RGBA',(1920,1080),(0,0,0,0))
        Ls=[lab(q[3],q[2],q[1]) for q in rows]; hs=[l.height+(12 if q[1] in BOX else -16) for l,q in zip(Ls,rows)]; y=max(80,425-sum(hs)//2)
        bh=int(sum(h*ease((t-T(q[0]))/.45) for q,h in zip(rows,hs)))
        if bh>2: ImageDraw.Draw(L).rectangle((X-32,y,X-24,y+bh),fill=YEL)       # no stray dash before the first line shows
        for q,l,h in zip(rows,Ls,hs): put(L,l,X,y,ease((t-T(q[0]))/.35)); y+=h
        if out<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*out)))
        im.alpha_composite(L)
    t0,t1=T(CT[0]),T(CT[1])
    if t0<=t<t1:
        L=Image.new('RGBA',(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(L); out=min(1,(t1-t)/.25)
        for i,(s,n) in enumerate(CASTE):
            x,y=X+(i%2)*340,190+(i//2)*170; put(L,lab(n,96,'W'),x+20,y,ease((t-T(s))/.3)); c=ease((t-T(s)-.28)/.25)
            if c>0: d.line((x+8,y+88,x+8+(lab(n,96,'W').width-24)*c,y+76),fill=RED,width=11)
        if out<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*out)))
        im.alpha_composite(L)
    for a,b,s in CHAP:
        t0,t1=T(a),T(a)+4.5
        if t0<=t<t1: put(im,lab(s,52,'R',820),70,50,min(ease((t-t0)/.4),(t1-t)/.3))
    im.alpha_composite(LOGO,(1920-128,1080-128))
DXs=DX*SC
_r=np.clip((W-1-np.arange(W))/(110*SC),0,1).astype(np.float32); FADE=(_r*_r*(3-2*_r))[None]      # the camera frame ends here: soft, not a straight line
def tidy(a):       # only the anchor: a hand the app cut off from the arm does not float
    s=cv2.resize(a.astype(np.float32),(480,270),interpolation=cv2.INTER_AREA); n,l,st,_=cv2.connectedComponentsWithStats((s>.3).astype(np.uint8))
    if n>2:
        m=(l==1+np.argmax(st[1:,4])).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5),np.uint8)).astype(np.float32); a=a*cv2.resize(m,(W,H))
    return a*FADE
def render(f0,n,sink):
    lay=None; key_=None; mov=lambda t:any(-1/F<=t-e<.95 for e in EV) or any(-.35<=t-e<=.05 for e in EV) or any(-.05<=t-T(a)<4.6 and not .6<t-T(a)<4.1 for a,_,_ in CHAP)
    for j in range(f0,f0+n):
        t=j/F+1e-6; i=max(0,bisect.bisect_right(OO,t+1e-5)-1); p=SEG[i]; l=int(round((t-p['o'])*F)); Ln=round(p['d']*F); l=min(l,Ln-1); J=4
        f=shot(src(p,l))
        if i+1 in JO and l>=Ln-J: f=morph(f,shot(src(SEG[i+1],0)),(l-(Ln-J)+.5)/(2*J))
        elif i in JO and l<J: f=morph(shot(src(SEG[i-1],round(SEG[i-1]['d']*F)-1)),f,(l+J+.5)/(2*J))
        c,a=key(f); a=tidy(a); q=int(-DXs); c=look(c[:,q:])
        im=BGS.copy(); al=a[:,q:,None].astype(np.float32); im[:,:W-q]=c*al+im[:,:W-q]*(1-al)
        if lay is None or mov(t) or key_: key_=mov(t); lay=lines(t)
        im=(im*lay[1]+lay[0]).clip(0,255).astype(np.uint8); sink(Image.fromarray(im),t)
def audio():
    import soundfile as sf
    for z in 'AB':
        if os.path.exists(D+z+'.gate.wav') and os.path.exists(D+z+'.ok'): continue
        sp.run(['ffmpeg','-v','error','-y','-i',D+z+'.48k.wav','-af',open(R+'polish_chain.txt').read().strip(),'-ar','48000','-ac','1',D+z+'.clean.wav'],check=True)
        y,sr=sf.read(D+z+'.clean.wav',dtype='float32'); x,_=sf.read(D+z+'.48k.wav',dtype='float32'); h=480; n=len(x)//h
        db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9); v=np.convolve(db>-38,np.ones(23),'same')>0
        g=np.where(v,1,10**(-18/20)).astype(np.float32); g=np.convolve(g,np.ones(7)/7,'same'); m=min(len(y),n*h); sf.write(D+z+'.gate.wav',y[:m]*np.interp(np.arange(m),np.arange(n)*h+h/2,g),sr); open(D+z+'.ok','w').write('1')
    N=round(TOT*48000); out=np.zeros(N+4800,np.float32); S_={z:sf.read(D+z+'.gate.wav',dtype='float32')[0] for z in 'AB'}
    for p in SEG:
        z,a=('A',p['a']-1000) if p['a']>=1000 else ('B',p['a']); x=S_[z][int(a*48000):int((a+p['b']-p['a'])*48000)]
        r=sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f"atempo={p['v']}",'-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True).stdout
        y=np.frombuffer(r,np.float32).copy(); n=min(len(y),round(p['d']*48000)); y=y[:n]; k=480; y[:k]*=np.linspace(0,1,k); y[-k:]*=np.linspace(1,0,k); o=round(p['o']*48000); out[o:o+n]+=y
    sf.write(D+'vo.wav',out[:N],48000); mixdown(D+'vo.wav',D+'full.wav',TOT,T)
def mixdown(vo,res,TOT,T):
    ev=[('impact',T(30.43)-.05,-14)]+[('pop',T(s),-20) for s,_ in CASTE]+[('ding',T(74.8),-22)]+[('whoosh',T(a)-.1,-22) for a,_,_ in CHAP]
    inp=['-i',vo,'-stream_loop','-1','-i',R+'brand/music.mp3']; fc=['[0:a]loudnorm=I=-15:TP=-1.5:LRA=8,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc]',f'[1:a]atrim=0:{TOT},volume=-19dB,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=1,afade=t=out:st={TOT-2.5}:d=2.5[m]','[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=500[md]']
    for j,(s,at_,gn) in enumerate(ev): inp+=['-i',R+('episode_chinakuri/final/pop.wav' if s=='pop' else f'brand/{s}.wav')]; fc.append(f'[{2+j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={gn}dB,adelay={int(max(0,at_)*1000)}:all=1[x{j}]')
    fc.append('[v][md]'+''.join(f'[x{j}]' for j in range(len(ev)))+f'amix=inputs={2+len(ev)}:normalize=0:duration=first,atrim=0:{TOT},alimiter=limit=0.84:level=disabled[o]')
    sp.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',res],check=True)
if __name__=='__main__':
    m=ARG[0]
    if m=='plan': print('total',round(TOT/60,2),'min; joins',len(JO),'pictures',len(K)); print('joins with a big change',[q for q in Q if q[1]>14])
    elif m=='audio': audio()
    elif m=='times': print(' '.join(f'{(T(b) if b<5000 else TOT-.5)-.4:.2f}' for a,b,r in CARDS))
    elif m=='jt': print(' '.join(f"{SEG[i]['o']+k/F:.3f}" for i in JO for k in(-6,-1,0,6)))
    elif m=='still':
        for t in map(float,ARG[1:]): render(round(t*F),1,lambda im,_:im.resize((960,540),Image.LANCZOS).save(D+f'fs_{t:07.2f}.jpg',quality=88))
    elif m=='part':
        n,a,b=ARG[1],round(float(ARG[2])*F),min(round(float(ARG[3])*F),round(TOT*F))
        e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w_}x{h_}','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-g','60','-pix_fmt','yuv420p',D+f'full{n}.tmp.mp4'],stdin=sp.PIPE)
        render(a,b-a,lambda im,_:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(D+f'full{n}.tmp.mp4',D+f'full{n}.mp4')
