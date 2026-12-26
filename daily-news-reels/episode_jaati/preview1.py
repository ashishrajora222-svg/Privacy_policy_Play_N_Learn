"""1-minute preview of the caste/2047 long video. RAW=<dir with B.mp4, B.48k.wav>
python3 preview1.py info | audio | still <t..> | part <n> <of>"""
import os,sys,math,json,glob,bisect,subprocess as sp,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_); from keyer import key
R=H_+'/../'; D=os.environ['RAW']+'/'; W,H,F=1920,1080,30; cv2.setNumThreads(1)
# phrase start, end, speed, pause after (s). Slow on the punches, quicker on plain information
P0=[(23.46,26.01,1.06,.30),(27.22,29.72,1.04,.32),(30.43,31.59,1.0,.62),
(32.70,38.10,1.10,.25),(38.72,41.99,1.12,.22),(42.53,47.92,1.10,.40),
(48.69,52.48,1.10,.25),(53.35,54.39,1.0,.60),
(58.71,59.80,1.05,.25),(61.12,65.30,1.08,.30),(65.92,67.98,1.0,.65),
(69.12,73.93,1.03,.25),(74.46,75.69,1.0,.45),(77.22,78.44,1.0,.75),
(81.70,85.09,1.08,.35),(86.41,90.27,1.10,.32),(91.60,94.99,1.08,.60),
(100.97,104.46,1.10,.22),(105.09,108.53,1.08,.20),(108.89,110.81,1.03,.90)]
K=sorted(set(sum((json.load(open(q)) for q in glob.glob(D+'B_u/k*.json')),[])))
@functools.lru_cache(700)
def pic(k): return cv2.cvtColor(cv2.imread(D+f'B_u/{k}.jpg'),cv2.COLOR_BGR2RGB)
@functools.lru_cache(700)
def tiny(k):
    x=cv2.resize(cv2.imread(D+f'B_u/{k}.jpg'),(96,54),interpolation=cv2.INTER_AREA).astype(np.float32); x[:26]*=1.6; return x
at=lambda x:K[max(0,bisect.bisect_right(K,x*F+.01)-1)]
def best(e,s,g):      # leave after e, enter before s, silence about g long, where head and hands match best
    c=[]
    for u in np.arange(.08,min(.62,s-e-.1),1/30):
        for w in np.arange(.08,.62,1/30):
            if s-w>e+u and abs(u+w-g)<=.16: c.append((np.abs(tiny(at(e+u))-tiny(at(s-w))).mean()+4*abs(u+w-g),e+u,s-w))
    return min(c)
def plan():
    SEG=[];a=P0[0][0]-.12;o=0;Q=[]
    for i,(s,e,v,g) in enumerate(P0):
        if i+1==len(P0): b,n=e+g*v,0
        elif P0[i+1][0]-e<=.92: b=(e+P0[i+1][0])/2; n=b          # natural pause: no cut at all
        else: m,b,n=best(e,P0[i+1][0],g*v); Q.append(round(float(m),1))
        d=round((b-a)/v*F)/F; SEG.append(dict(a=a,b=b,v=v,o=o,d=d)); o+=d; a=n
    return SEG,Q
PF=D+'plan1.json'
if len(sys.argv)>1 and sys.argv[1]=='plan': json.dump(plan(),open(PF,'w'))
SEG,Q=json.load(open(PF)); TOT=SEG[-1]['o']+SEG[-1]['d']
def T(x):
    for p in SEG:
        if x<=p['b']: return p['o']+max(0,x-p['a'])/p['v']
    return TOT
JO=[i for i in range(1,len(SEG)) if SEG[i]['a']-SEG[i-1]['b']>.02]
YEL,RED,WH,INK,SOFT=(255,210,31),(214,32,46),(255,255,255),(16,14,26),(214,208,226)
BOX={'R':RED,'B':YEL}; COL={'W':WH,'Y':YEL,'R':WH,'B':INK,'S':SOFT}
def fnt(n,b='Khand'): return ImageFont.truetype(R+f'episode_chinakuri/fonts/{b}.ttf',n,layout_engine=ImageFont.Layout.RAQM)
LOGO=Image.open(R+'brand/logo.png').convert('RGBA').resize((92,92),Image.LANCZOS)
ease=lambda x:1-(1-min(1,max(0,x)))**3
def make_bg():
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    k=(y/H)[...,None]; im=np.array([24,20,46.])*(1-k)+np.array([46,18,38.])*k
    im+=np.exp(-(((x-1480)/620)**2+((y-420)/430)**2))[...,None]*np.array([44,28,52.])      # glow behind the cards
    im+=np.exp(-(((x-520)/520)**2+((y-380)/460)**2))[...,None]*np.array([30,30,58.])        # and behind the anchor
    c=np.zeros((H,W),np.float32)                                                             # faint colonnade
    for i in range(13): cv2.rectangle(c,(40+i*155,250),(40+i*155+54,H),1.,-1)
    cv2.rectangle(c,(0,170),(W,222),1.,-1); c=cv2.GaussianBlur(c,(0,0),7); im+=c[...,None]*np.array([15,12,20.])
    im*=(1-.55*(((x-W/2)/W)**2+((y-H/2)/H)**2))[...,None]
    im+=np.random.default_rng(1).normal(0,.8,(H,W,1)); return Image.fromarray(im.clip(0,255).astype(np.uint8)).convert('RGBA')
BG=make_bg()
@functools.lru_cache(200)
def lab(s,n,st,mw=690):
    while True:
        f=fnt(n,'Mukta' if st=='S' else 'Khand'); b=f.getbbox(s,anchor='ls')
        if b[2]-b[0]+48<=mw or n<30: break
        n-=2
    w,h=b[2]-b[0]+60,int(n*1.5)+24; L=Image.new('RGBA',(w+8,h),(0,0,0,0)); d=ImageDraw.Draw(L); y=int(n*1.02)+14
    if st in BOX: d.rounded_rectangle((2,2,b[2]-b[0]+50,h-6),14,fill=BOX[st]+(255,)); x=26-b[0]
    else: x=4-b[0]; d.text((x+3,y+4),s,font=f,fill=(0,0,0,190),anchor='ls')
    d.text((x,y),s,font=f,fill=COL[st],anchor='ls'); return L
def put(im,L,x,y,a):
    if a<=0: return
    if a<1: L=L.copy(); L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(L,(int(x),int(y+(1-a)*22)))
# (from, to, rows(time, style, size, text))
X=1190
CARDS=[(23.3,27.0,[(23.5,'W',92,'जाति किस दिन'),(23.9,'R',112,'हटेगी?')]),
(27.1,32.5,[(27.2,'W',78,'आरक्षण हटाने की तारीख़?'),(30.4,'B',190,'2047')]),
(32.6,48.4,[(32.7,'B',72,'24 December 2026'),(35.9,'W',70,'Lucknow · ब्राह्मण सम्मेलन'),(39.9,'W',78,'Udaybhan Karwariya'),(40.2,'S',42,'BJP के पूर्व विधायक'),(42.6,'R',72,'2047 तक आरक्षण मुक्त देश')]),
(48.5,58.4,[(48.7,'S',46,'उनकी दलील'),(50.4,'W',78,'Article 370 हट सकता है'),(53.3,'R',84,'तो आरक्षण क्यों नहीं?')]),
(58.6,65.7,[(61.1,'W',78,'एक तारीख़: 2047'),(63.4,'B',78,'दूसरी तारीख़: ?')]),
(65.8,68.9,[(65.95,'W',96,'इस देश से जाति'),(66.9,'R',104,'किस दिन हटेगी?')]),
(74.3,81.4,[(74.5,'S',46,'हो तो सिर्फ़'),(74.8,'B',128,'हिंदुस्तानी'),(77.2,'R',84,'है किसी पार्टी में दम?')]),
(81.6,100.2,[(82.2,'W',74,'WhatsApp पर नहीं मिलेगा'),(86.6,'S',46,'आरक्षण ख़त्म करने का bill'),(88.9,'B',78,'संसद में नहीं आया'),(91.7,'S',46,'BJP का पार्टी के तौर पर फ़ैसला'),(93.6,'B',78,'वो भी नहीं आया')]),
(100.3,120,[(101.05,'W',88,'Amit Shah'),(102.4,'B',72,'2024 का चुनाव'),(106.3,'W',70,'दलित, आदिवासी, पिछड़े'),(107.9,'S',46,'इनका आरक्षण'),(109.0,'R',84,'हटाने नहीं देंगे')])]
CASTE=[(69.4,'पंडित'),(70.6,'ठाकुर'),(71.65,'यादव'),(72.15,'जाटव'),(72.65,'बनिया'),(73.45,'कुर्मी')]; CT=(69.0,74.3)
def words(im,t):
    for a,b,rows in CARDS:
        t0,t1=T(a),T(b) if b<115 else TOT+1
        if not t0<=t<t1: continue
        out=min(1,(t1-t)/.25); L=Image.new('RGBA',(W,H),(0,0,0,0))
        Ls=[lab(q[3],q[2],q[1]) for q in rows]; hs=[l.height+(12 if q[1] in BOX else -16) for l,q in zip(Ls,rows)]; y=max(80,425-sum(hs)//2)
        ImageDraw.Draw(L).rectangle((X-32,y,X-24,y+int(sum(h*ease((t-T(q[0]))/.45) for q,h in zip(rows,hs)))),fill=YEL)
        for q,l,h in zip(rows,Ls,hs): put(L,l,X,y,ease((t-T(q[0]))/.35)); y+=h
        if out<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*out)))
        im.alpha_composite(L)
    t0,t1=T(CT[0]),T(CT[1])
    if t0<=t<t1:
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); out=min(1,(t1-t)/.25)
        for i,(s,n) in enumerate(CASTE):
            x,y=X+(i%2)*340,190+(i//2)*170; a=ease((t-T(s))/.3); put(L,lab(n,96,'W'),x+20,y,a)
            c=ease((t-T(s)-.28)/.25)
            if c>0: w=lab(n,96,'W').width-54; d.line((x+8,y+88,x+8+(w+30)*c,y+76),fill=RED,width=11)
        if out<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*out)))
        im.alpha_composite(L)
def look(c):      # gentle grade: a little light and colour in the face, jacket not blown out
    x=c.astype(np.float32)/255; x=x+.10*x*(1-x)*1.6; m=x.mean(2,keepdims=True); x=m+(x-m)*1.10; x=x*np.array([1.012,1.,.985])
    x=(x*255).clip(0,255).astype(np.uint8); g=cv2.GaussianBlur(x,(0,0),1.6); return cv2.addWeighted(x,1.45,g,-.45,0)
DX=-600
def anchor(im,f,t):
    c,a=key(f); c=look(c); z=1.0+.012*math.sin(t/TOT*math.pi)       # almost still, no visible zoom
    M=np.float32([[z,0,DX+1170*(1-z)],[0,z,1080*(1-z)]]); c=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR); a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)
    im.alpha_composite(Image.fromarray(np.dstack([c,(a*255).astype(np.uint8)]),'RGBA'))
def src(p,l): return p['a']+l/F*p['v']
def shot(x):        # picture at source time x, motion-interpolated between the two real ones around it
    y=x*F; i=max(0,bisect.bisect_right(K,y)-1); a=K[i]; b=K[min(i+1,len(K)-1)]
    if b-a>6 or b==a: return pic(a)
    u=(y-a)/(b-a); return pic(a) if u<.04 else pic(b) if u>.96 else mix(pic(a),pic(b),u)
def head(f):
    a=cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA).astype(np.int16); m=(a[...,1]-np.maximum(a[...,0],a[...,2]))<20
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); y=np.where(m[:,200:380].sum(1)>14)[0]
    if not len(y): return np.zeros(2)
    x=np.where(m[y[0]:y[0]+50].sum(0)>10)[0]; return np.array([x.mean() if len(x) else 290,y[0]])*4.
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); GX,GY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def mix(A_,B_,u,far=130):      # warp both ways; where they disagree (a fast hand) take the nearer real picture, never a ghost
    g=[cv2.cvtColor(cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY) for x in(A_,B_)]
    up=lambda f:cv2.resize(cv2.GaussianBlur(f,(0,0),1.6),(W,H))*3; f1,f2=up(DIS.calc(g[0],g[1],None)),up(DIS.calc(g[1],g[0],None))
    rm=lambda I,f,v:cv2.remap(I,GX-f[...,0]*v,GY-f[...,1]*v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    wa,wb=rm(A_,f1,u),rm(B_,f2,1-u)
    e=cv2.GaussianBlur(cv2.absdiff(wa,wb).max(2).astype(np.float32),(0,0),7); m=np.maximum(np.hypot(f1[...,0],f1[...,1]),np.hypot(f2[...,0],f2[...,1]))
    c=np.clip((44-e)/16,0,1)*np.clip((far-m)/30,0,1); c=cv2.GaussianBlur(cv2.erode(c,np.ones((15,15))),(0,0),6)[...,None]
    n=A_ if u<.5 else B_; o=cv2.addWeighted(wa,1-u,wb,u,0); return (o*c+n*(1-c)).astype(np.uint8)
def morph(a,b,u):
    d=np.clip(head(b)-head(a),-300,300); mv=lambda f,v:cv2.warpAffine(f,np.float32([[1,0,v[0]],[0,1,v[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return mix(mv(a,d*u),mv(b,-d*(1-u)),u,70)
def render(f0,n,sink):
    for j in range(f0,f0+n):
        t=j/F+1e-6; i=max(q for q,p in enumerate(SEG) if t>=p['o']-1e-5); p=SEG[i]; l=int(round((t-p['o'])*F)); Ln=round(p['d']*F); l=min(l,Ln-1); J=4
        f=shot(src(p,l))
        if i+1 in JO and l>=Ln-J: f=morph(f,shot(src(SEG[i+1],0)),(l-(Ln-J)+.5)/(2*J))
        elif i in JO and l<J: f=morph(shot(src(SEG[i-1],round(SEG[i-1]['d']*F)-1)),f,(l+J+.5)/(2*J))
        im=BG.copy(); anchor(im,f,t); words(im,t); im.alpha_composite(LOGO,(W-128,H-128)); sink(im.convert('RGB'),t)
def audio():
    import soundfile as sf
    sp.run(['ffmpeg','-v','error','-y','-i',D+'B.48k.wav','-af',open(R+'polish_chain.txt').read().strip(),'-ar','48000','-ac','1',D+'B.clean.wav'],check=True)
    y,sr=sf.read(D+'B.clean.wav',dtype='float32'); x,_=sf.read(D+'B.48k.wav',dtype='float32'); h=480; n=len(x)//h
    db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9); v=np.convolve(db>-38,np.ones(23),'same')>0
    g=np.where(v,1,10**(-18/20)).astype(np.float32); g=np.convolve(g,np.ones(7)/7,'same'); m=min(len(y),n*h); y=y[:m]*np.interp(np.arange(m),np.arange(n)*h+h/2,g); sf.write(D+'B.gate.wav',y,sr)
    inp=[];fc=[]
    for i,p in enumerate(SEG):
        inp+=['-ss',f"{p['a']:.4f}",'-t',f"{p['b']-p['a']:.4f}",'-i',D+'B.gate.wav']; fc.append(f"[{i}:a]atempo={p['v']},apad,atrim=0:{p['d']:.4f},afade=t=in:d=0.012,afade=t=out:st={p['d']-.02:.4f}:d=0.02[p{i}]")
    n=len(SEG); fc.append(''.join(f'[p{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=8,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc]')
    inp+=['-stream_loop','-1','-i',R+'brand/music.mp3']; fc+=[f'[{n}:a]atrim=0:{TOT},aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-34:TP=-8,aresample=48000,afade=t=in:d=1,afade=t=out:st={TOT-1.5}:d=1.5[m]','[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=500[md]']
    ev=[('impact',T(30.43)-.05,-20),('whoosh',T(65.92)-.15,-28)]+[('pop',T(s),-26) for s,_ in CASTE]+[('ding',T(74.8),-28)]
    for j,(s,at,gn) in enumerate(ev): inp+=['-i',R+('episode_chinakuri/final/pop.wav' if s=='pop' else f'brand/{s}.wav')]; fc.append(f'[{n+1+j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={gn+6}dB,adelay={int(max(0,at)*1000)}:all=1[x{j}]')
    fc.append('[v][md]'+''.join(f'[x{j}]' for j in range(len(ev)))+f'amix=inputs={2+len(ev)}:normalize=0:duration=first,atrim=0:{TOT},alimiter=limit=0.84:level=disabled[o]')
    sp.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',D+'pv.wav'],check=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m in('info','plan'): print(Q,'total',round(TOT,2),'joins',len(JO)); [print(round(p['o'],2),round(p['a'],2),round(p['b'],2),p['v'],'JOIN' if i in JO else '') for i,p in enumerate(SEG)]
    elif m=='audio': audio()
    elif m=='still':
        for t in map(float,sys.argv[2:]): render(round(t*F),1,lambda im,_:im.resize((960,540),Image.LANCZOS).save(D+f'st_{t:06.2f}.jpg',quality=90))
    else:
        w,n=int(sys.argv[2]),int(sys.argv[3]); N=round(TOT*F); per=math.ceil(N/n); a,b=w*per,min(N,(w+1)*per)
        e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','fast','-crf','16','-g','60','-pix_fmt','yuv420p',D+f'pv{w}.mp4'],stdin=sp.PIPE)
        render(a,b-a,lambda im,_:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0
