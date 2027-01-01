"""Moving background of Rewind 2026. A 12 s loop of ribbons (kept once, without colour) takes the colours of each month;
between them blurred, slow topic pictures lie under faint ribbons.   python3 bg.py <raw dir>  builds the loop."""
import numpy as np,cv2,os,sys,subprocess as sp
LN=360; h,w=540,960
def build(D,i,n):
    p_=D+'loop.npy'; A=np.lib.format.open_memmap(p_,'r+'); y,x=np.mgrid[0:h,0:w].astype(np.float32); X,Y=x/w,y/h; x1=np.arange(w,dtype=np.float32)/w; rng=np.random.default_rng(3)
    P=[(rng.random(),rng.random(),rng.integers(1,3),rng.random()*6.28,.8+rng.random()*1.5) for _ in range(46)]
    for f in range(LN*i//n,LN*(i+1)//n):
        p=2*np.pi*f/LN
        for c,(y0,am,fr,s,ph) in enumerate([(.60,.10,1.5,1,0.),(.74,.09,1.1,-1,2.1),(.86,.07,1.9,1,4.)]):
            acc=np.zeros((h,w),np.float32); mid=y0+am*np.sin(2*np.pi*fr*x1+s*p+ph)+am*.45*np.sin(2*np.pi*fr*1.8*x1-s*2*p+ph*1.7)
            for q in range(14):
                k=q/13-.5; yl=mid+k*.20*(np.sin(2*np.pi*.8*x1+s*p+ph)*.8+.35); acc+=np.exp(-((Y-yl)/.0026)**2)*(1-abs(k)*1.2)
            acc=(acc*.5+cv2.GaussianBlur(acc,(0,0),5)*.6+np.exp(-((Y-mid)/.075)**2)*.42)*(.75+.25*np.sin(2*np.pi*x1-s*p))[None]
            A[f,c]=(np.sqrt((acc/3).clip(0,1))*255).round().astype(np.uint8)
        d=np.zeros((h,w),np.float32)
        for a,b,m,hh,r in P:
            yy=(b-m*f/LN)%1; cv2.circle(d,(int((a+.012*np.sin(p*2+hh))*w*8),int(yy*h*8)),int(r*8),float((.55+.45*np.sin(p*3+hh))*min(1,yy*6,(1-yy)*6)),-1,cv2.LINE_AA,3)
        A[f,3]=(np.sqrt(((d*.7+cv2.GaussianBlur(d,(0,0),4)*1.3)/2).clip(0,1))*255).round().astype(np.uint8)
# name: (top, bottom, glow behind the words, glow behind him, ribbon 1, ribbon 2, ribbon 3, strength)
PAL=dict(hook=((8,12,34),(16,9,30),(16,44,84),(30,34,72),(40,110,215),(120,60,200),(235,165,50),1.),
jan=((12,16,22),(16,18,24),(26,34,44),(30,36,46),(110,125,140),(80,95,115),(150,155,165),.45),
feb=((10,26,22),(20,20,14),(20,70,56),(30,52,48),(40,170,130),(170,140,50),(240,190,80),.9),
mar=((30,14,8),(24,9,8),(96,40,12),(64,36,24),(230,110,30),(190,50,30),(255,190,70),1.),
apr=((10,18,36),(24,12,14),(24,50,96),(36,42,72),(50,110,210),(210,60,50),(240,170,60),.9),
may=((20,10,38),(12,10,30),(64,28,104),(46,32,80),(130,70,220),(60,100,220),(240,150,60),1.),
jun=((8,24,28),(18,14,28),(16,72,80),(28,50,66),(40,170,180),(120,80,200),(245,190,60),1.),
jul=((34,10,14),(16,8,22),(100,26,30),(66,30,44),(225,60,60),(120,60,190),(255,185,70),1.),
aug=((13,18,25),(10,13,19),(24,34,46),(28,35,45),(90,112,135),(65,85,108),(120,135,150),.4),
sep=((10,22,30),(20,18,14),(20,58,78),(36,48,60),(50,140,190),(190,150,70),(240,200,110),.85),
oct=((9,24,30),(8,14,22),(16,56,68),(26,44,54),(40,130,150),(50,90,140),(110,160,170),.6),
nov=((32,16,8),(18,10,20),(92,46,18),(62,40,30),(225,130,40),(150,60,120),(255,200,90),1.),
dec=((10,14,34),(14,10,26),(30,44,98),(38,40,78),(80,120,225),(150,80,190),(235,205,130),.9),
coal=((13,13,15),(8,8,10),(30,28,26),(32,30,30),(95,90,85),(70,66,64),(125,110,90),.35),
end=((10,14,34),(30,16,10),(60,50,60),(48,42,66),(70,110,215),(220,110,50),(250,200,90),1.))
class Moving:
    """scenes: [(from s, palette, clip path or '', clip start s)] in video time, sorted"""
    def __init__(s,D,scenes,F=30):
        s.A=np.load(D+'loop.npy',mmap_mode='r'); s.S=scenes; s.D=D; s.c={}; s.F=F; s.b={}
        y,x=np.mgrid[0:h,0:w].astype(np.float32); X,Y=x/w,y/h; s.X,s.Y=X,Y; s.v=(1-.5*((X-.5)**2+(Y-.5)**2))[...,None]; s.dk=(1-.30*np.clip((X-.45)/.3,0,1))[...,None]; s.nz=np.random.default_rng(1).normal(0,.8,(1080+64,1920+64,1)).astype(np.float32)
    def base(s,n):
        if n not in s.b:
            p=[np.array(q,np.float32) for q in PAL[n][:4]]; Y,X=s.Y[...,None],s.X[...,None]
            s.b[n]=p[0]*(1-Y)+p[1]*Y+np.exp(-(((X-.77)/.33)**2+((Y-.4)/.42)**2))*p[2]+np.exp(-(((X-.28)/.27)**2+((Y-.4)/.44)**2))*p[3]
        return s.b[n]
    def clip(s,f,ss):
        k=(f,ss)
        if k not in s.c:
            q=sp.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-i',f,'-t','12','-vf',('crop=iw*.87:ih*.87:0:0,' if '/ai/' in f else '')+'fps=15,scale=480:270:force_original_aspect_ratio=increase,crop=480:270,gblur=sigma=2.1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
            if len(s.c)>3: s.c.pop(next(iter(s.c)))
            s.c[k]=np.frombuffer(q,np.uint8).reshape(-1,270,480,3)
        return s.c[k]
    def one(s,i,t):
        t0,n,f,ss=s.S[i]; q=t*30/1.0; g=int(q)%LN; L=[(s.A[g,c].astype(np.float32)/255)**2*3 for c in range(3)]; d=(s.A[g,3].astype(np.float32)/255)**2*2; P=PAL[n]; st=P[7]
        im=s.base(n)
        if f:
            c=s.clip(f,ss); N=len(c); u=(t-t0+.6)*15*.55; u=u%(2*(N-1)); u=u if u<=N-1 else 2*(N-1)-u; a=int(u); b=min(N-1,a+1); z=c[a]*(1-(u-a))+c[b].astype(np.float32)*(u-a); z=cv2.resize(z.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
            m=z.mean(2,keepdims=True); tint=np.array(P[2],np.float32)+np.array(P[3],np.float32); tint=tint/tint.mean(); z=(z*.62+m*.38)*(.55+.45*tint)*np.array([.52,.56,.66]); im=im*.45+z*.80*s.dk; st*=.42
        else: im=im.copy()
        for c in range(3): im=im+L[c][...,None]*np.array(P[4+c],np.float32)*(.34,.31,.236)[c]*st
        im=im+d[...,None]*np.array([190,150,70.] if P[7]>.5 else [120,130,140.],np.float32)*.55*st; return im*s.v
    def __call__(s,t):
        i=max([0]+[k for k,q in enumerate(s.S) if q[0]<=t]); im=s.one(i,t); u=(t-s.S[i][0])/.9
        if i and u<1: u=u*u*(3-2*u); im=s.one(i-1,t)*(1-u)+im*u
        o=cv2.resize(im.clip(0,255).astype(np.float32),(1920,1080),interpolation=cv2.INTER_CUBIC); r=int(t*30)*37; return (o+s.nz[r%64:r%64+1080,r*7%64:r*7%64+1920]).clip(0,255)
if __name__=='__main__':
    D=sys.argv[1]
    if len(sys.argv)<3:
        np.lib.format.open_memmap(D+'loop.npy','w+',np.uint8,(LN,4,h,w)); q=[sp.Popen([sys.executable,__file__,D,str(i)]) for i in range(3)]; [x.wait() for x in q]
    else: build(D,int(sys.argv[2]),3)
