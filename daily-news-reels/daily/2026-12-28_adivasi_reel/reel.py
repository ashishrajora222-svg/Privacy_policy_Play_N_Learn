"""9:16 reel from the green-screen recording (file E). Same plan, key and look as episode_ai/edit.py.
RAW=<dir> python3 reel.py plan | audio | still <out.jpg> | frame <t..> | part <n> <t0> <t1>
Safe zone: nothing above y=144, nothing needed below y=1450 or in the right 180 px. *word* = yellow in the caption."""
import os,sys,types,json,math
HERE=os.path.dirname(os.path.abspath(__file__)); EA=HERE+'/../../episode_ai'; A9=sys.argv[1:]; sys.path.insert(0,EA); RAW9=os.environ['RAW']
exec(open(HERE+'/reel_script.py').read())
from cuts import build as _build
m9=types.ModuleType('script_full'); m9.P0=_build(KEEP,dict(E=0),RAW9,1.10,1.15,.2)
s_,e_,v_,_g=m9.P0[-1][:4]; EC=3.4; m9.P0[-1]=(s_,e_,v_,EC/v_)
m9.CARDS=[(0,0.01,[])]; m9.CHAP=[]; m9.EV=EV; sys.modules['script_full']=m9
sys.argv=['edit.py','plan' if A9[0]=='plan' else 'none']; __file__=EA+'/edit.py'
_s=open(__file__).read().replace("exec(_f.replace(","exec(_f.replace('NAT=.92','NAT=.4').replace(",1).replace("FL='BDCA'","FL='E'").replace("'plan_ai.json'","'plan_ad.json'").replace("'vo.wav'","'vo_ad.wav'").replace("'mix.wav'","'mix_ad.wav'")
exec(_s.rsplit("m=AR[0]",1)[0])
w9,h9,PT,PH=1080,1920,300,292; E9=T(e_+.12)   # card kept small, so the anchor stays big and high
ALL=[w for g in json.load(open(D+'E_0.json')) for w in g['w']]
for a,b,x in FIX: ALL=[w for w in ALL if not a<=w[0]<b]+[(float(q[0]),float(q[1]),q[2]) for q in (z.split() for z in x.split('|'))]
ALL.sort(key=lambda w:w[0])
def cues(a,b,txt):      # caption pieces at the time the words are really spoken
    ws=txt.split(); W_=[w for w in ALL if w[0]>=a-.15 and w[1]<=b+.25] or [[a,b,'x']]; tot=sum(len(w[2]) for w in W_); X_=[0];Y_=[max(a,W_[0][0])]
    for w in W_: X_.append(X_[-1]+len(w[2])/tot); Y_.append(min(b,w[1]))
    L=[len(w.replace('*','')) for w in ws]; s=sum(L); g=[];k=0
    while k<len(ws):
        n=2 if k+1<len(ws) and L[k]+L[k+1]<=17 else 1
        if n==2 and k+3==len(ws) and L[k]+L[k+1]+L[k+2]<=15: n=3
        g.append((k,k+n)); k+=n
    f=lambda u:float(np.interp(u,X_,Y_)); return [(f(sum(L[:p])/s),ws[p:q]) for p,q in g]
C9=[]
for a,b,tx in CAPS:
    q=cues(a,b,tx)
    for j,(u,ws) in enumerate(q): C9.append([T(u if j else a),0,ws])
    C9[-1][1]=T(b)+.12
for x,y in zip(C9,C9[1:]):
    if x[1]==0 or x[1]>y[0]: x[1]=y[0]
S9=[[T(a) if i else 0,k,[(T(u),s,n,w) for u,s,n,w in r]] for i,(a,k,r) in enumerate(SHOTS)]
for x,y in zip(S9,S9[1:]+[[E9]]): x.append(y[0])
ZM,TY,BY=1.15,624,1385       # size of the anchor, head line, start of the dark foot
B9=cv2.resize(BGS[:,740:1348],(w9,h9),interpolation=cv2.INTER_CUBIC); DK=np.array([6,10,18],np.float32); _y=np.clip((np.arange(h9)-BY)/65,0,1)**1.4; FD=_y[:,None,None].astype(np.float32)
LG=Image.open(R+'brand/logo.png').convert('RGBA'); LGs=LG.resize((104,104),Image.LANCZOS); LGb=LG.resize((330,330),Image.LANCZOS); LGt=lab('CockroachBiceps',34,'W',500); NB=LGt.getbbox()
LX=142; CX=660       # logo column (name under the logo), caption centre
def ctr(im,s,n,st,y,mw,a): L=lab(s,n,st,mw); put(im,L,w9/2-(L.width-(8 if st in BOX else 56))/2,y,a)
HX=[]
def headx():            # one steady position for the whole reel: median of the head over the recording
    q=[head(pic(k)) for k in K[::max(1,len(K)//40)]]; return np.median(q,0)
HP=headx()
def person(f):
    c,a=key(f); a=tidy(a); c=look(c); s=ZM; ty=TY
    M=np.float32([[s,0,w9/2-10-HP[0]*s],[0,s,ty-HP[1]*s]]); c=cv2.warpAffine(c,M,(w9,h9),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); a=cv2.warpAffine(a.astype(np.float32),M,(w9,h9),flags=cv2.INTER_LINEAR)
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(270,480)),(0,0),9),(w9,h9))[...,None]; a=np.clip(a,0,1)[...,None]; return B9*(1-.3*sh*(1-a))*(1-a)+c*a
def fr(t,cur):
    if t>=E9:
        im=Image.fromarray(B9.clip(0,255).astype(np.uint8)).convert('RGBA'); l=t-E9; im.alpha_composite(LGb,(w9//2-165,400))
        for s,k,st,y,d in [('CockroachBiceps',124,'R',790,.1),('Follow कीजिए',104,'B',1010,.35),('संवाद से समाधान तक',56,'W',1200,.6)]: ctr(im,s,k,st,y,880,ease((l-d)/.35))
        return im.convert('RGB')
    x=next(x for x in reversed(S9) if t>=x[0]-1e-5); k=x[1]; base=person(cur)
    im=Image.fromarray((base*(1-FD)+DK*FD).clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im); rows=x[2]
    if k=='card':
        n=len(rows); ln=[[i] for i in range(n)]; z_=1.      # four rows: two of them share a line, so the words stay large
        if n==4: ln=[[0,1],[2,3]] if rows[0][1]!='S' else [[0],[1,2],[3]] if rows[3][1]=='S' else [[0],[1],[2,3]]
        if n==3 and rows[1][1]+rows[2][1]=='BR': ln=[[0],[1,2]]
        G=[1 if not i else ease((t-r[0])/.3) for i,r in enumerate(rows)]
        while True:             # rows packed by what is really drawn
            Ls=[lab(r[3],int(r[2]*z_) if r[1]!='S' else max(42,int(r[2]*z_)),r[1],900) for r in rows]; Ls=[l.crop(l.getbbox()) for l in Ls]
            hs=[max(Ls[i].height for i in q)+16 for q in ln]; ws=[sum(Ls[i].width+26 for i in q)-26 for q in ln]
            if sum(hs)-16<=PH-44 and max(ws)<=w9-72-40: break
            z_-=.02
        hh=44-16+sum(h*(1 if not q[0] else G[q[0]]) for h,q in zip(hs,ln))      # the card grows with its rows
        d.rounded_rectangle((36,PT,w9-36,PT+int(hh)),30,fill=(9,20,46),outline=(255,210,31),width=4); y=PT+22
        for q,h,wd in zip(ln,hs,ws):
            xx=(w9-sum((Ls[i].width+26)*(G[i] if i!=q[0] else 1) for i in q)+26)/2      # a line stays centred while it fills
            for i in q: put(im,Ls[i],xx,y+(h-16-Ls[i].height)/2,G[i]); xx+=Ls[i].width+26
            y+=h
    elif k=='hook':
        for i,r in enumerate(rows): ctr(im,r[3],int(r[2]*.9),r[1],PT-14+i*120,960,1 if not i else ease((t-r[0])/.25))
    else:
        q=[r for r in rows if t>=r[0]]
        if q: r=q[-1]; ctr(im,r[3],r[2],r[1],PT+16,900,ease((t-r[0])/.3))
    im.alpha_composite(LGs,(LX-52,146)); im.alpha_composite(LGt,(LX-NB[0]-(NB[2]-NB[0])//2,262-NB[1])); c=next((c for c in C9 if c[0]<=t<c[1]),None)
    if c:
        ws=[(w.replace('*',''),YEL if '*' in w else WH) for w in c[2]]; nn=74; d=ImageDraw.Draw(im)
        while True:
            f=fnt(nn); tw=sum(d.textlength(w,font=f) for w,_ in ws)+20*(len(ws)-1)
            if tw<770: break
            nn-=4
        X_=CX-tw/2
        for w,col in ws: d.text((X_,232),w,font=f,fill=col,anchor='ls',stroke_width=6,stroke_fill=(0,0,0)); X_+=d.textlength(w,font=f)+20
    return im.convert('RGB')
def go(js,sink):
    for j in js:
        t=j/F+1e-6; f=None
        if t<E9:
            i=max(0,bisect.bisect_right(OO,t+1e-5)-1); p=SEG[i]; Ln=round(p['d']*F); l=min(int(round((t-p['o'])*F)),Ln-1); J=4; f=shot(src(p,l))
            if i+1 in JO and l>=Ln-J: f=morph(f,shot(src(SEG[i+1],0)),(l-(Ln-J)+.5)/(2*J))
            elif i in JO and l<J: f=morph(shot(src(SEG[i-1],round(SEG[i-1]['d']*F)-1)),f,(l+J+.5)/(2*J))
        sink(fr(t,f),t)
m=A9[0]
if m=='plan':
    print('total',round(TOT,2),'speeds',min(p['v'] for p in SEG),max(p['v'] for p in SEG),'joins',len(JO),Q); print('shots',[(round(x[0],1),x[1],round(x[3]-x[0],1)) for x in S9 if not 1.2<=x[3]-x[0]<=8]); print('late',[(r[3]) for x in S9 for r in x[2] if not x[0]-.05<=r[0]<x[3]-.4]); print('fast caps',[(round(a,1),round(b-a,2),' '.join(w)) for a,b,w in C9 if b-a<.22])
elif m=='audio': audio()
elif m=='still':
    G=[round((x[0]+(x[3]-x[0])*.85)*F) for x in S9]+[round((E9+2)*F)]; O=[]; go(G,lambda im,t:O.append(np.asarray(im.resize((270,480),Image.LANCZOS)))); O+=[O[0]*0]*(-len(O)%8); Image.fromarray(np.vstack([np.hstack(O[i:i+8]) for i in range(0,len(O),8)])).save(A9[1],quality=90)
elif m=='frame': go([round(float(t)*F) for t in A9[1:]],lambda im,t:im.save(D+f'ad_{t:06.2f}.png'))
elif m=='part':
    n,a,b=A9[1],round(float(A9[2])*F),min(round(float(A9[3])*F),round(TOT*F)); o=D+f'adp{n}'
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-g','60','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=sp.PIPE); go(range(a,b),lambda im,t:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(o+'.tmp.mp4',o+'.mp4')
