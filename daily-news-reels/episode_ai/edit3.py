"""Long video, third version: whole neck and fingers, steady edges, joins on matching poses, logo + name at the top left.
RAW=<dir> python3 edit3.py plan | audio | need | cache <i> <of> | still <t..> | part <n> <t0> <t1>
Every used picture is cut out once (matte.py), compared with its neighbours and kept in RAW/v3/c; the video is made from those."""
import os,sys; os.environ['LONG3']='1'
H3=os.path.dirname(os.path.abspath(__file__)); A3=sys.argv[1:]; sys.path.insert(0,H3)
sys.argv=['edit.py','plan' if A3 and A3[0]=='plan' else 'none']; __file__=H3+'/edit.py'
_s=open(__file__).read().rsplit("m=AR[0]",1)[0]
BEST='''
_dbc={}
def _db(z):
    if z not in _dbc:
        import soundfile as sf
        x,_=sf.read(D+z+'.48k.wav',dtype='float32'); n=len(x)//480; _dbc[z]=20*np.log10(np.sqrt((x[:n*480].reshape(n,480)**2).mean(1))+1e-9)
    return _dbc[z]
def _quiet(t,s,lim):        # how far from t (forward s=1, back s=-1) nothing is heard; a sound shorter than 30 ms at the word's own edge is its tail
    d=_db('BDCA'[int(t//1000)]); i=int((t%1000)*100); run=0; k=0
    while k<lim*100:
        j=i+s*k if s>0 else i-1-k
        if not 0<=j<len(d): break
        if d[j]>-39: run+=1
        else: run=0
        if run>=3 and k>4 or run>=2 and k>9: return max(.0,(k-run-1)/100)
        k+=1
    return lim
def best(e,s,g):
    ue=max(.03,min(_quiet(e,1,.9),(s-e-.06) if s>e else .9)); we=max(.04,_quiet(s,-1,.9)); c=[]
    for u in np.arange(.03,ue+.001,1/30):
        for w in np.arange(.04,we+.001,1/30):
            if s>e and s-w<=e+u: continue
            v=u+w-g; c.append((float(np.abs(tiny(at(e+u))-tiny(at(s-w))).mean()+(3.2*abs(v)+(60*(abs(v)-.35) if abs(v)>.35 else 0))),e+u,s-w))
    return min(c)
'''
_s=_s.replace("'plan_ai.json'","'plan_ai3.json'").replace("exec(_f.replace(","exec(_f.replace('NAT=.92\\n','NAT=.92\\n'+BEST).replace(",1)
exec(_s)
from script_full import MUTE; from matte import cut,small,fuse,nearface
AR=A3; V3=D+'v3/'; os.makedirs(V3+'c',exist_ok=True); X0,X1,Y0,Y1=524,1744,104,1064; Y1=1080
def src(p,l): return p['a']+l/F*p['v']
def pair(x):      # the two recorded pictures around source time x and how far between them
    y=x*F; i=max(0,bisect.bisect_right(K,y)-1); a=K[i]; b=K[min(i+1,len(K)-1)]
    if b-a>6 or b==a: return a,a,0.
    u=(y-a)/(b-a); return (a,a,0.) if u<.04 else (b,b,0.) if u>.96 else (a,b,u)
def frame_src(j):
    t=j/F+1e-6; i=max(0,bisect.bisect_right(OO,t+1e-5)-1); p=SEG[i]; l=int(round((t-p['o'])*F)); Ln=round(p['d']*F); return i,p,min(l,Ln-1),Ln
def need():
    r=set()
    for j in range(round(TOT*F)): i,p,l,_=frame_src(j); r|=set(pair(src(p,l))[:2])
    return sorted(r)
rd=lambda k:cv2.cvtColor(cv2.imread(path(k)),cv2.COLOR_BGR2RGB)[Y0:Y1,X0:X1]
KI={k:i for i,k in enumerate(K)}
@functools.lru_cache(7)
def raw(k): c,a=cut(rd(k)); return c,a,small(c,a)
def cache(k):
    q=V3+f'c/{k}'
    if os.path.exists(q+'.png'): return
    i=KI[k]; o=[K[j] for j in(i-2,i-1,i+1,i+2) if 0<=j<len(K) and abs(K[j]-k)<=12]; me=raw(k); c,a=fuse(me,[raw(j) for j in o]); c,a=nearface(look(c).clip(0,255).astype(np.uint8),(a*255).round().astype(np.uint8)); a=a/255.
    m=cv2.dilate((a>.004).astype(np.uint8),np.ones((11,11),np.uint8)); c=c*m[...,None]
    cv2.imwrite(q+'.jpg',c[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,96]); cv2.imwrite(q+'.t.png',(a*255).round().astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1]); os.replace(q+'.t.png',q+'.png')
@functools.lru_cache(8)
def lay3(k):       # colour x alpha and alpha, recording size
    cache(k) if not os.path.exists(V3+f'c/{k}.png') else None
    c=cv2.imread(V3+f'c/{k}.jpg')[...,::-1].astype(np.float32); a=cv2.imread(V3+f'c/{k}.png',0).astype(np.float32)/255; return np.dstack([c*a[...,None],a]).astype(np.float32)
@functools.lru_cache(8)
def gry(k): L=lay3(k); return cv2.resize((L[...,0]*.3+L[...,1]*.59+L[...,2]*.11+70*(1-L[...,3])),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8)
hh,ww=Y1-Y0,X1-X0; GX3,GY3=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
@functools.lru_cache(6)
def flows(a,b): g=[gry(a),gry(b)]; return [cv2.resize(cv2.GaussianBlur(f,(0,0),1.5),(ww,hh))*2 for f in(DIS.calc(g[0],g[1],None),DIS.calc(g[1],g[0],None))]
_rf=None
def rife(A_,B_,u):      # neural in-between for hands the flow cannot follow; works on both layers over grey at half size
    global _rf
    if _rf is None:
        import onnxruntime as ort; o=ort.SessionOptions(); o.intra_op_num_threads=1; o.inter_op_num_threads=1; _rf=ort.InferenceSession(D+'../mt/rife.onnx',o,providers=['CPUExecutionProvider'])
    h,w=A_.shape[:2]; h2,w2=(h//2+63)//64*64,(w//2+63)//64*64
    def P(L,k): z=np.zeros((h2,w2,3),np.float32); q=cv2.resize(L[...,:3]/255 if k==0 else cv2.merge([L[...,3]]*3),(w//2,h//2),interpolation=cv2.INTER_AREA); z[:h//2,:w//2]=q; return z.transpose(2,0,1)[None]
    r=[_rf.run(None,dict(img0=P(A_,k),img1=P(B_,k),timestep=np.array([u],np.float32)))[0][0].transpose(1,2,0)[:h//2,:w//2] for k in(0,1)]
    return np.dstack([cv2.resize(r[0],(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)*255,cv2.resize(r[1][...,1],(w,h),interpolation=cv2.INTER_LINEAR).clip(0,1)]).astype(np.float32)
@functools.lru_cache(4)
def between(a,b,u):
    if a==b: return lay3(a)
    A_,B_=lay3(a),lay3(b); f1,f2=flows(a,b)
    wa=cv2.remap(A_,GX3-f1[...,0]*u,GY3-f1[...,1]*u,cv2.INTER_LINEAR); wb=cv2.remap(B_,GX3-f2[...,0]*(1-u),GY3-f2[...,1]*(1-u),cv2.INTER_LINEAR)
    q=lambda i:cv2.resize(i,(ww//4,hh//4),interpolation=cv2.INTER_AREA); e=cv2.GaussianBlur(np.abs(q(wa)-q(wb))[...,:3].max(2),(0,0),1.6); mv=q(np.maximum(np.hypot(f1[...,0],f1[...,1]),np.hypot(f2[...,0],f2[...,1])))
    bad=np.maximum(np.clip((e-22)/14,0,1),np.clip((mv-60)/30,0,1)); o=wa*(1-u)+wb*u
    if (bad>.5).sum()<40: return o
    bad=cv2.dilate(bad,np.ones((9,9),np.uint8)); bad=cv2.GaussianBlur(bad,(0,0),3); y,x=np.where(bad>.02); y0,y1,x0,x1=max(0,y.min()*4-64),min(hh,y.max()*4+68),max(0,x.min()*4-64),min(ww,x.max()*4+68)
    y1-=(y1-y0)%2; x1-=(x1-x0)%2; r=rife(A_[y0:y1,x0:x1],B_[y0:y1,x0:x1],u); m=cv2.resize(bad,(ww,hh))[y0:y1,x0:x1,None]; o=o.copy(); o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-m)+r*m; return o
def at3(p,l): return between(*pair(src(p,l)))
def hd(L):        # top middle of the head
    a=cv2.resize(L[...,3],(ww//4,hh//4),interpolation=cv2.INTER_AREA)>.5; y=np.where(a[:,60:240].sum(1)>10)[0]
    if not len(y): return np.zeros(2)
    x=np.where(a[y[0]:y[0]+50,60:240].sum(0)>10)[0]+60; return np.array([x.mean(),y[0]])*4.
JN=4
def joint(A_,B_,u):      # u 0..1 over the join: heads laid over each other, then a short soft change
    d=np.clip(hd(B_)-hd(A_),-90,90); s=u; mv=lambda f,v:cv2.warpAffine(f,np.float32([[1,0,v[0]],[0,1,v[1]]]),(ww,hh))
    a,b=mv(A_,d*s),mv(B_,-d*(1-s)); q=lambda i:cv2.resize(i,(ww//4,hh//4),interpolation=cv2.INTER_AREA)
    dif=np.abs(q(a)-q(b))[...,:3].max(2); big=float((dif>45).mean())
    if JM=='rife' or JM=='auto' and big<.10: return rife(a,b,s)*.75+(a*(1-s)+b*s)*.25 if 0 else rife(a,b,s)
    return a*(1-s)+b*s
JM="rife"
M3=MA.copy(); M3[0,2]+=SCL*X0; M3[1,2]+=SCL*Y0
def compose(L):
    L=cv2.warpAffine(L,M3,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); a=L[...,3].clip(0,1); sh=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(480,270)),(0,0),9),(W,H))[...,None]; a=a[...,None]
    return L[...,:3]+BGS*(1-.30*sh*(1-a))*(1-a)
LG1=Image.open(R+'brand/logo.png').convert('RGBA').resize((104,104),Image.LANCZOS); _n=lab('CockroachBiceps',36,'W',500); _n=_n.crop(_n.getbbox())
BUG=Image.new('RGBA',(300,190),(0,0,0,0)); BUG.alpha_composite(LG1,(150-52,8)); BUG.alpha_composite(_n,(150-_n.width//2,118))
_g=BUG.getchannel('A').resize((75,48)); _g=Image.fromarray(cv2.GaussianBlur(np.asarray(_g),(0,0),3)).resize(BUG.size,Image.BICUBIC).point(lambda v:int(v*.45)); _z=Image.new('RGBA',BUG.size,(0,0,0,0)); _z.putalpha(_g); _z.alpha_composite(BUG); BUG=_z; BX,BY_=14,18
_w=words
class _No:       # the old corner logo is not drawn any more
    pass
LOGO=Image.new('RGBA',(4,4),(0,0,0,0)); _put=put
def put(im,L,x,y,a): return _put(im,L,330 if (x,y)==(70,56) else x,y,a)       # chapter names start right of the logo
def words(im,t): _w(im,t); im.alpha_composite(BUG,(BX,BY_))
def render(f0,n,sink):
    lay=None; key_=None; mov=lambda t:any(-1/F<=t-e<.95 for e in EV) or any(-.35<=t-e<=.05 for e in EV) or any(a<=t<=b for a,b in PT) or any(-.05<=t-T(a)<4.6 and not .6<t-T(a)<4.1 for a,_,_ in CHAP)
    for j in range(f0,f0+n):
        t=j/F+1e-6; i,p,l,Ln=frame_src(j); f=at3(p,l)
        if i+1 in JO and l>=Ln-JN: f=joint(f,at3(SEG[i+1],0),(l-(Ln-JN)+.5)/(2*JN))
        elif i in JO and l<JN: f=joint(at3(SEG[i-1],round(SEG[i-1]['d']*F)-1),f,(l+JN+.5)/(2*JN))
        im=compose(f); m=mov(t)
        if lay is None or m or key_: key_=m; lay=lines(t)
        sink(Image.fromarray((im*lay[1]+lay[0]).clip(0,255).astype(np.uint8)),t)
def audio3():
    import soundfile as sf; g={}; _r=sf.read
    def read(f,**k):
        x,sr=_r(f,**k); z=os.path.basename(str(f))
        if z.endswith('.gate.wav'):
            o=1000*'BDCA'.index(z[0]); x=x.copy()
            for a,b in MUTE:
                if o<=a<o+1000: i,j=int((a-o)*sr),int((b-o)*sr); e=np.ones(j-i,np.float32)*.03; n=int(.03*sr); e[:n]=np.linspace(1,.03,n); e[-n:]=np.linspace(.03,1,n); x[i:j]*=e
        return x,sr
    sf.read=read; audio()
m=A3[0] if A3 else 'none'
if m=='plan': print('total',round(TOT,2),'joins',len(JO)); q=sorted([v for o,v in Q if v>0]); print('scores',q)
elif m=='audio': D0=D; audio3()
elif m=='need': r=need(); json.dump(r,open(V3+'need.json','w')); print(len(r))
elif m=='cache':
    r=json.load(open(V3+'need.json')); i,n=int(A3[1]),int(A3[2]); s=len(r)*i//n; [cache(k) for k in r[s:len(r)*(i+1)//n]]
elif m=='still':
    for t in map(float,A3[1:]): render(round(t*F),1,lambda im,_:im.save(V3+f's_{t:07.2f}.png'))
elif m=='part':
    n,a,b=A3[1],round(float(A3[2])*F),min(round(float(A3[3])*F),round(TOT*F))
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-g','60','-pix_fmt','yuv420p',V3+f'part{n}.tmp.mp4'],stdin=sp.PIPE)
    render(a,b-a,lambda im,_:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(V3+f'part{n}.tmp.mp4',V3+f'part{n}.mp4')
