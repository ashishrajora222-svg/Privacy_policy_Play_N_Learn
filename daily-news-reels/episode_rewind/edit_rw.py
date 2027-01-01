"""Rewind 2026.  RAW=<dir> PLAN=plan_prev|plan_full python3 edit_rw.py plan | need | cache <i> <of> | still <t..> | part <n> <t0> <t1> | audio"""
import os,sys,types,importlib; HR=os.path.dirname(os.path.abspath(__file__)); ARGR=sys.argv[1:]; sys.path.insert(0,HR); PN=os.environ.get('PLAN','plan_prev'); PL_=importlib.import_module(PN)
sys.modules['script_full']=types.SimpleNamespace(P0=PL_.P0,CARDS=[],CHAP=[],EV=[],MUTE=PL_.MUTE)
E3=HR+'/../episode_ai/edit3.py'; sys.path.insert(0,HR+'/../episode_ai'); import matte; from matte2 import cut as _c2; matte.cut=_c2; matte.nearface=lambda c,a:(c,a)
_t=open(E3).read().rsplit("m=A3[0] if A3 else",1)[0]
_t=_t.replace("PF='","PF='").replace("exec(_s)\n","_s=_s.replace('BD'+'CA','DCBA').replace('SCL=1.15; MA=np.float32([[SCL,0,560-1016*SCL]','SCL=1.08; MA=np.float32([[SCL,0,548-1040*SCL]').replace('plan_ai3.json','"+PN+".json').replace('d[j]>-39','d[j]>-34').replace('c.append((float(','c.append((RCH(at(e+u))+RCH(at(s-w))+float(').replace('db>-38','db>-33')\n_s=_s.replace('def best(e,s,g):','@functools.lru_cache(9000)\\ndef RCH(k): x=tiny(k); g=x[...,1]-np.maximum(x[...,0],x[...,2]); return 900*max(0,float((g[:30]<25*1.6).mean())-.24)\\ndef best(e,s,g):',1)\nexec(_s)\n",1).replace('524,1744,104,1064','400,1840,104,1064').replace("'BDCA'","'DCBA'")
sys.argv=['edit3.py']+(['plan'] if ARGR[0]=='plan' else ['none']); __file__=E3; exec(_t)
from bg import Moving; import soundfile as sf
AISRC={'NEW':D+'../vq/','ST':D+'../stock/','AI':D+'../ai/','LV':R+'library/videos/','OR':D+'orig/'}
def fp(s): a,b=s.split('/',1); return AISRC[a]+b+('' if b.endswith('.mp4') else '.mp4')
# ---------- words
CARDS=PL_.CARDS; YELL=(255,210,31); TT=functools.lru_cache(None)(T)
def _early(c):      # the last words of a card come a little earlier when they would be on screen for less than 1.3 s
    a,b,rows=c; rows=[list(q) for q in rows]; lim=TT(b)-1.3
    for i in range(len(rows)-1,-1,-1):
        k=0
        while TT(rows[i][0])>lim and rows[i][0]>a+.1 and k<30: rows[i][0]-=.05; k+=1
        lim=TT(rows[i][0])-.25
    return a,b,[tuple(q) for q in rows]
if PN=='plan_full': CARDS=[_early(c) for c in CARDS]
def cnt(s,p):
    n=int(re.sub(r'\D','',s)); v=str(round(n*(1-(1-p)**3))); 
    if len(v)>3: h_,l=v[:-3],v[-3:]; g=[]; 
    else: return v
    while h_: g.insert(0,h_[-2:]); h_=h_[:-2]
    return ','.join(g+[l])
import re
X=1200
def rowlab(q,t): return lab(cnt(q[3],min(1,max(.02,(t-TT(q[0]))/.8))) if q[1]=='N' else q[3],q[2],'Y' if q[1]=='N' else q[1],650)
def words(im,t):
    onpage=any(a<=t<a+s_-.22 for a,_,_,s_ in PG)       # while the calendar page is up nothing else stands there
    for a,b,rows in CARDS:
        if onpage: break
        t0,t1=TT(a),TT(b)
        if not t0<=t<t1: continue
        L=Image.new('RGBA',(1920,1080),(0,0,0,0)); out=min(1,(t1-t)/.22); full=[lab(q[3],q[2],'Y' if q[1]=='N' else q[1],650) for q in rows]; Ls=[rowlab(q,t) for q in rows]
        hs=[l.height+(14 if q[1] in BOX else -14) for l,q in zip(full,rows)]; y=max(120,455-sum(hs)//2); bh=int(sum(h_*ease((t-TT(q[0]))/.45) for q,h_ in zip(rows,hs)))
        if bh>2: ImageDraw.Draw(L).rounded_rectangle((X-32,y,X-24,y+bh),4,fill=YELL)
        for q,l,h_ in zip(rows,Ls,hs): put(L,l,X,y,ease((t-TT(q[0]))/.35)); y+=h_
        if out<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*out)))
        im.alpha_composite(L)
    pages(im,t); strip(im,t); im.alpha_composite(BUG,(BX,BY_))
# ---------- calendar page of the month
HN=['जनवरी','फ़रवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितंबर','अक्टूबर','नवंबर','दिसंबर']
@functools.lru_cache(None)
def leaf(m):
    W_,H_=560,560; p=Image.new('RGBA',(W_,H_),(0,0,0,0)); d=ImageDraw.Draw(p); d.rounded_rectangle((0,0,W_-1,H_-1),22,fill=(247,244,236,255)); d.rounded_rectangle((0,0,W_-1,132),22,fill=(200,30,44,255)); d.rectangle((0,80,W_-1,132),fill=(200,30,44,255))
    d.text((W_//2,92),'2026',font=fnt(92),fill=(255,255,255),anchor='ms')
    for x in (120,W_-120): d.ellipse((x-15,14,x+15,44),fill=(60,12,18)); d.rounded_rectangle((x-6,-14,x+6,34),6,fill=(205,205,210))
    if m: 
        n=HN[m-1]; f=230 if len(n)<4 else 176 if len(n)<6 else 150; d.text((W_//2,360),n,font=fnt(f),fill=(24,22,34),anchor='ms')
        for i in range(12): x=62+i*39.6; d.ellipse((x-9,450,x+9,468),fill=(200,30,44) if i+1==m else (120,116,124) if i+1<m else (214,209,198))
        d.text((W_//2,528),f'पन्ना {m} / 12',font=fnt(44,'Mukta'),fill=(90,86,98),anchor='ms')
    return p
def persp(p,k):      # k 0 flat .. 1 turned up over the top edge
    a=np.asarray(p).astype(np.float32); W_,H_=p.size; c=np.cos(k*np.pi/2*.97); s_=np.sin(k*np.pi/2); w2=W_*(1+.16*s_); hh_=H_*c; dst=np.float32([[80,40],[80+W_,40],[80+(W_+w2)/2,40+hh_],[80+(W_-w2)/2,40+hh_]])
    M_=cv2.getPerspectiveTransform(np.float32([[0,0],[W_,0],[W_,H_],[0,H_]]),dst); a[...,:3]*=(1-.35*s_); return Image.fromarray(cv2.warpPerspective(a,M_,(W_+160,H_+80),flags=cv2.INTER_AREA).clip(0,255).astype(np.uint8))
PG=[(TT(a),m,n,s_) for a,m,n,s_ in PL_.PAGE]
def pages(im,t):
    for a,m,n,s_ in PG:
        u=t-a
        if not 0<=u<s_: continue
        al=min(1,u/.18,(s_-u)/.22); L=Image.new('RGBA',(1920,1080),(0,0,0,0)); x,y=1200,190; sh=Image.new('RGBA',(740,740),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((90,90,650,650),30,fill=(0,0,0,150)); sh=Image.fromarray(cv2.GaussianBlur(np.asarray(sh),(0,0),22)); L.alpha_composite(sh,(x-80,y-60))
        L.alpha_composite(leaf(m),(x,y)); k=(u-.22)/.55; k=min(1,max(0,k)); k=k*k*(3-2*k)
        if k<.995: L.alpha_composite(persp(leaf(m-1),k),(x-80,y-40))
        if al<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*al)))
        im.alpha_composite(L)
def strip(im,t):     # small row of twelve months, top right
    c=[q for q in PG if q[0]<=t]
    if not c: return
    m=c[-1][1]; q=ease((t-c[-1][0])/.5); d=ImageDraw.Draw(im); x0,w_=1208,52
    for i in range(12):
        x=x0+i*(w_+3); on=i+1==m; d.rounded_rectangle((x,44,x+w_,50),3,fill=(255,210,31,255) if i+1<=m else (255,255,255,60))
    f=fnt(30,'Mukta'); d.text((x0,90),f'{HN[m-1]} 2026',font=f,fill=(255,255,255,int(235*q)),anchor='ls')
STILLS=[]
EV=sorted({TT(q[0]) for c in CARDS for q in c[2]}|{TT(c[k]) for c in CARDS for k in(0,1)})
# ---------- background, clips
SCN=[(TT(a) if a else -1,p,fp(f) if f else '',s_) for a,p,f,s_ in PL_.SCENE]; MV=Moving(D,SCN)
CLP=[dict(f0=round(TT(a)*F),f1=round(TT(b)*F),f=fp(f),ss=ss,v=v,k=k,tx=[(TT(q[0]),)+tuple(q[1:]) for q in tx]) for a,b,f,ss,v,k,tx in PL_.CLIPS]; XF=6
for c_ in CLP: c_['a']=any(q['f1']==c_['f0'] for q in CLP); c_['b']=any(q['f0']==c_['f1'] for q in CLP)      # clip straight after clip: plain cut
TAGS=dict(ai='सांकेतिक दृश्य · AI',st='सांकेतिक दृश्य')
class Rd:
    def __init__(s,c,g):
        n=c['f1']-c['f0']+30; s.g=g; s.p=sp.Popen(['ffmpeg','-nostdin','-v','error','-ss',f"{c['ss']+(g-c['f0'])/F*c['v']:.3f}",'-i',c['f'],'-vf',(c['k'].split(':',1)[1]+',' if ':' in c['k'] else '')+f"setpts=(PTS-STARTPTS)/{c['v']},"+('minterpolate=fps=30:mi_mode=blend,' if c['v']!=1 else 'fps=30,')+"scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:.45,tpad=stop_mode=clone:stop_duration=6",'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24)
    def get(s): b=s.p.stdout.read(1920*1080*3); return np.frombuffer(b,np.uint8).reshape(1080,1920,3)
yy_=np.mgrid[0:1080,0:1920][0].astype(np.float32); SHD=(1-.62*np.clip((yy_-560)/520,0,1)**1.3)[...,None].astype(np.float32); SHD*=(1-.35*np.clip((190-yy_)/190,0,1))[...,None]
def tagpos(k):
    k=k.split(':')[0]
    if k in ('ai','st'): return TAGS[k]
    return k[1:] if k[0]=='=' else 'Video साभार: '+k
def dress(x,c,t):
    im=Image.fromarray((x*SHD).astype(np.uint8)).convert('RGBA'); l=lab(tagpos(c['k']),32,'S',1100); l=l.crop(l.getbbox()); im.alpha_composite(l,(1920-l.width-48,1080-58)); y=980
    for q in reversed(c['tx']): l=lab(q[1],q[3],q[2],1500); y-=l.height+6; put(im,l,90,y,ease((t-q[0])/.35))
    if c['k'].split(':')[0] in TAGS: strip(im,t)          # a news clip keeps its own logo there
    im.alpha_composite(BUG,(BX,BY_)); return np.asarray(im.convert('RGB'))
def render(f0,n,sink):
    global BGS
    lay=None; key_=None; cur=rd_=None
    mov=lambda t:any(-1/F<=t-e<.95 for e in EV) or any(-.35<=t-e<=.05 for e in EV) or any(-.05<=t-a<=s_+.1 for a,_,_,s_ in PG)
    for j in range(f0,f0+n):
        t=j/F+1e-6; c=next((c for c in CLP if c['f0']<=j<c['f1']),None); u=0
        if c: u=min(1,1 if c['a'] else (j-c['f0']+1)/XF,1 if c['b'] else (c['f1']-j)/XF); u=u*u*(3-2*u)
        if u<1:
            i,p,l,Ln=frame_src(j); f=at3(p,l)
            if i+1 in JO and l>=Ln-JN: f=joint(f,at3(SEG[i+1],0),(l-(Ln-JN)+.5)/(2*JN))
            elif i in JO and l<JN: f=joint(at3(SEG[i-1],round(SEG[i-1]['d']*F)-1),f,(l+JN+.5)/(2*JN))
            BGS=MV(t); im=compose(f); m=mov(t)
            if lay is None or m or key_: key_=m; lay=lines(t)
            im=(im*lay[1]+lay[0]).clip(0,255)
        else: lay=None
        if c:
            if c is not cur: cur=c; rd_=Rd(c,j)
            y=dress(rd_.get(),c,t); im=y if u>=1 else im*(1-u)+y*u
        sink(Image.fromarray(np.asarray(im).astype(np.uint8)),t)
# ---------- sound
def synth(n):
    sr=48000; r=np.random.default_rng(5); from scipy.signal import butter,sosfilt
    bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
    if n=='page': t=np.arange(int(.75*sr))/sr; e=np.exp(-((t-.30)/.13)**2)+.5*np.exp(-((t-.58)/.035)**2); x=bp(r.normal(0,1,len(t)),900,7500)*e*(.7+.3*np.sin(2*np.pi*23*t)); return x/abs(x).max()*.8
    if n=='gas':
        t=np.arange(int(3.2*sr))/sr; x=np.zeros(len(t))
        for k in (.05,.22,.39): i=int(k*sr); m=int(.012*sr); x[i:i+m]+=r.normal(0,1,m)*np.exp(-np.arange(m)/90)*1.3
        w=bp(r.normal(0,1,len(t)),90,900)*(np.clip((t-.5)/.06,0,1)*(1.6*np.exp(-(t-.5).clip(0)/.18)+.45))*np.clip((3.2-t)/.6,0,1); x+=w*2.2; return x/abs(x).max()*.8
    if n=='stamp': t=np.arange(int(.35*sr))/sr; x=np.sin(2*np.pi*(95*np.exp(-t*9)+48)*t)*np.exp(-t*17)+bp(r.normal(0,1,len(t)),300,3000)*np.exp(-t*70)*.8; return x/abs(x).max()*.9
def sound(n):
    if n.startswith('clip:'):
        _,f,a,d=n.split(':'); y=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-ss',a,'-t',d,'-i',fp(f),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); k=int(.35*48000); y[:k]*=np.linspace(0,1,k)[:,None]; y[-k:]*=np.linspace(1,0,k)[:,None]; q=np.sqrt((y**2).mean()); return y*min(8,.03/(q+1e-6))    # levelled to -30 dB, gain in the table adds to it
    if os.path.exists(R+f'brand/{n}.wav'): return np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-i',R+f'brand/{n}.wav','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    return np.repeat(synth(n)[:,None],2,1)
def music():
    y=np.frombuffer(sp.run(['ffmpeg','-nostdin','-v','error','-stream_loop','-1','-i',R+'brand/music.mp3','-t',str(TOT+1),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2); return y[:round(TOT*48000)].copy()
def mix():
    global SFX
    SFX=[]; audio3(); sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'vo.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=8','-ar','48000',D+'vo_n.wav'],check=True)
    v=sf.read(D+'vo_n.wav',dtype='float32')[0]; v=v if v.ndim==1 else v[:,0]; N=round(TOT*48000); v=np.pad(v,(0,max(0,N-len(v))))[:N]; h_=480; n=N//h_
    e=np.sqrt((v[:n*h_].reshape(n,h_)**2).mean(1)); on=np.convolve((e>.02).astype(np.float32),np.ones(30)/30,'same'); on=np.convolve(on,np.ones(40)/40,'same')
    g=np.full(n,10**(-15/20)); tt=np.arange(n)/100
    for a,b in PL_.QUIET: g=np.where((tt>TT(a)-.3)&(tt<TT(b)),10**(-22/20),g)
    g=np.convolve(np.pad(g,60,'edge'),np.ones(121)/121,'valid')*(1-.62*on.clip(0,1)); G=np.interp(np.arange(N),np.arange(n)*h_+240,g)[:,None]; mu=music()*G; k=int(1.2*48000); mu[:k//2]*=np.linspace(0,1,k//2)[:,None]; mu[-k:]*=np.linspace(1,0,k)[:,None]
    o=v[:,None]+mu
    for s_,a,db in PL_.SFX: y=sound(s_)*10**(db/20); i=max(0,int((TT(a)-.04)*48000)); y=y[:N-i]; o[i:i+len(y)]+=y
    sf.write(D+'pre.wav',o,48000); sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',D+'pre.wav','-af','alimiter=limit=0.84:level=disabled',D+PN+'.wav'],check=True)
m=ARGR[0]
if m=='plan': print('total',round(TOT,2),'joins',len(JO)); print([q for q in Q]); print([(round(TT(c[0]),1),c[2][0][3]) for c in CARDS])
def seen():       # recorded pictures that are really shown (not those under a full-screen clip)
    r=set(); cov=np.zeros(round(TOT*F)+9,bool)
    for c in CLP: cov[c['f0']+(0 if c['a'] else XF):c['f1']-(0 if c['b'] else XF)]=True
    for j in range(round(TOT*F)):
        i,p,l,Ln=frame_src(j)
        if not cov[max(0,j-9):j+10].all(): r|=set(pair(src(p,l))[:2])
    return sorted(r)
if m=='need': json.dump(seen(),open(V3+PN+'_need.json','w')); print(len(need()))
elif m=='cache': r_=json.load(open(V3+PN+'_need.json')); i,n=int(ARGR[1]),int(ARGR[2]); r_=[k for k in r_ if not os.path.exists(V3+f'c/{k}.png')]; q_=(len(r_)+n-1)//n; [cache(k) for k in r_[i*q_:(i+1)*q_]]
elif m=='still':
    for t in map(float,ARGR[1:]): render(round(t*F),1,lambda im,_:im.save(V3+f'r_{t:07.2f}.jpg',quality=93))
elif m=='part':
    n,a,b=ARGR[1],round(float(ARGR[2])*F),min(round(float(ARGR[3])*F),round(TOT*F))
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-g','60','-pix_fmt','yuv420p',V3+f'{PN}{n}.tmp.mp4'],stdin=sp.PIPE)
    render(a,b-a,lambda im,_:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(V3+f'{PN}{n}.tmp.mp4',V3+f'{PN}{n}.mp4')
elif m=='audio': mix()
