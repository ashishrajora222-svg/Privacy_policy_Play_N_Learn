"""Calm edit of the long video: anchor stays on the left, text on the right, joins morph, clips cross-fade.
python3 flow.py joins | still <t..> | part <n> <t0> <t1>"""
import os,sys
A0=sys.argv[1:]; sys.argv=['final.py','none']
exec(open(os.path.dirname(os.path.abspath(__file__))+'/final.py').read().split("\nif __name__=='__main__':")[0].replace('__file__',repr(os.path.abspath('final.py'))))
CEN=[82.1,286.7,356.4,596.3,719.5,835.7]      # start of the few shots where the anchor glides to the centre
DROP=[41.2]                                    # cutaways that only added cuts
CUT={f:[c for c in json.load(open(D+f+'_cuts.json')) if not(f=='a' and 402<c<404)] for f in 'ab'}   # cuts already inside the recording (tools: raw scan)
_n=[];SLV=[]
for p in SEG:   # split a piece at each of them so that they morph like every other join
    if p['k']=='v':
        for c in CUT[p['f']]:
            if not p['a']<c<p['b']: continue
            k=math.ceil((c-p['a'])/p['speed']*F-1e-6); L=round(p['d']*F)
            if k<10 or L-k<10:   # a few stray frames at the edge: hold the good neighbour frame instead
                SLV.append((round(p['o']+k/F,2),k,L-k)); p={**p,**({'lo':round(c*F)} if k<10 else {'lim':round(c*F)-1})}; continue
            _n.append({**p,'d':k/F,'lim':round(c*F)-1}); p={**{x:y for x,y in p.items() if x!='lo'},'a':p['a']+k/F*p['speed'],'o':p['o']+k/F,'d':(L-k)/F}
    _n.append(p)
SEG=_n
VO=[p for p in SEG if p['k']=='v']; JO=[p['o'] for p in SEG]+[END]
near=lambda t,L,e=.15: any(abs(t-x)<e for x in L)
def snap(t,m=1.0):
    q=min(JO,key=lambda x:abs(x-t)); return q if abs(q-t)<=m else t
SH2=[]
for s in ST:
    s=dict(s)
    if s.get('src')=='ai': s['ss']=max(s['ss'],int(s['ss']/10)*10+.2)
    if near(s['t0'],DROP): SH2[-1]['t1']=s['t0']; SH2.append({**s,'k':'side','i':[]}); continue
    if s['k']=='face' and not near(s['t0'],CEN): s['k']='side'; s['i']=[q[:3] for q in s['i']]
    SH2.append(s)
for x,y in zip(SH2,SH2[1:]):
    if {x['k'],y['k']}&{'ai','real'}: x['t1']=y['t0']=snap(y['t0'])
OV=[s for s in SH2 if s['k'] in('ai','real','say')]; TX=[s for s in SH2 if s['k'] not in('ai','real','say')]; FD=.4
sm=lambda x:(lambda v:v*v*v*(v*(6*v-15)+10))(min(1,max(0,x)))
def cpos(t):
    return max([min(sm((t-s['t0'])/1.1),1-sm((t-s['t1']+1.1)/1.1) if s['t1']<END-.1 else 1) for s in TX if s['k']=='face' and s['t0']<=t<=s['t1']]+[0])
@functools.lru_cache(400)
def nj(oa,ob):   # longer blend where the head moved more
    p=next(q for q in VO if q['o']==oa); d=np.hypot(*(head_xy(one(ob,0))-head_xy(one(oa,round(p['d']*F)-1)))); return 5 if d<40 else 9
@functools.lru_cache(24)
def one(o,j):   # frame j of the voice piece that starts at o
    p=next(q for q in VO if q['o']==o); r=Rd(['-ss',f"{max(0,min(max(p['a']+j/F*p['speed'],p.get('lo',0)/F),p.get('lim',9e9)/F)-.5/F):.4f}",'-i',D+p['f']+'.mp4','-vf','transpose=2','-frames:v','1'],(720,1280)); f=r.to(0); r.close(); return f
def head_xy(f):
    a=cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA).astype(np.int16); m=((a[...,1]-np.maximum(a[...,0],a[...,2]))<14)&(a.sum(2)>20); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)))
    y=np.where(m.sum(1)>12)[0]
    if not len(y): return np.zeros(2)
    y0=y[0]; x=np.where(m[y0:y0+34].sum(0)>8)[0]; return np.array([x.mean() if len(x) else 160,y0])*4.
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); GX,GY=np.meshgrid(np.arange(1280,dtype=np.float32),np.arange(720,dtype=np.float32))
def morph(a,b,u):
    d=head_xy(b)-head_xy(a); d=np.clip(d,-260,260)
    mv=lambda f,v:cv2.warpAffine(f,np.float32([[1,0,v[0]],[0,1,v[1]]]),(1280,720),borderMode=cv2.BORDER_REPLICATE)
    A_,B_=mv(a,d*u),mv(b,-d*(1-u)); g=[cv2.cvtColor(cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY) for x in(A_,B_)]
    f1=DIS.calc(g[0],g[1],None); f2=DIS.calc(g[1],g[0],None); up=lambda f:cv2.resize(cv2.GaussianBlur(f,(0,0),3),(1280,720))*2
    f1,f2=up(f1),up(f2); wa=cv2.remap(A_,GX-f1[...,0]*u,GY-f1[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); wb=cv2.remap(B_,GX-f2[...,0]*(1-u),GY-f2[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(wa,1-u,wb,u,0)
def glide(z,x): return z,x
def base(im,f,c): anchor(im,f,1+.05*c,-430*(1-c)-90*c)
def words(im,s,t):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); out=min(1,max(0,(s['t1']-(.9 if s['k']=='face' else 0)-t)/.3))
    if out<=0: return
    if s['k']=='side': stack(L,s['i'],t,bar=s.get('bar'))
    elif s['k']=='face':
        for q in s['i']: b=lab(q[2],84,q[1],500); put(L,b,70 if q[3]=='L' else W-70-b.width+8,330,ease((t-q[0]-.5)/.35))
    elif s['k']=='list':
        put(L,lab(s['title'],80,'B',745),1110,190,ease((t-s['t0']-.3)/.35)); y=350
        for q in s['i']:
            a=ease((t-q[0])/.35)
            if q[1]: put(L,lab(q[1],68,'R',150),1110,y,a)
            put(L,lab(q[2],68,'W',660),1215 if q[1] else 1110,y,a); y+=138
    if s.get('chap'): put(L,lab(s['chap'],64,'R',500),70,60,ease((t-s['t0'])/.4))
    if out<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*out)))
    im.alpha_composite(L)
def full(s,clp,t):
    return frame(max(t,s['t0']),None,clp).convert('RGBA') if s['k']!='say' else say(s,clp,t)
def over(s,clp,t):
    global at
    k=at; at=lambda _:s
    try: return frame(min(max(t,s['t0']),END-.1),None,clp).convert('RGBA')
    finally: at=k
def render(t0,n,sink):
    ar=None; ai=None; rd={}
    for j in range(n):
        t=t0+j/F+1e-6
        ov=[(s,min(1,(t-s['t0']+e/2)/e,(s['t1']+e/2-t)/e)) for s in OV for e in [.9 if s['k']=='say' else FD] if s['t0']-e/2<t<s['t1']+e/2]; 
        ov=[(s,1 if any(o['t0']==s['t1'] for o in OV) and t>s['t0']+FD else a) for s,a in ov]; hid=any(a>=.999 for s,a in ov)
        im=BG.copy()
        if not hid:
            i=max(q for q,p in enumerate(SEG) if t>=p['o']-1e-5); p=SEG[i]
            if p['k']=='c':
                q=SEG[i-1] if t<p['o']+p['d']/2 else SEG[i+1]; f=one(q['o'],round(q['d']*F)-1 if q is SEG[i-1] else 0)
            else:
                l=int(round((t-p['o'])*F)); L=round(p['d']*F)
                if ai!=i or ar is None:
                    if ar: ar.close()
                    j0=l; b0=math.ceil((p['a']+l/F*p['speed'])*F-.5-1e-3); ar=Rd(['-ss',f"{max(0,p['a']+l/F*p['speed']-.5/F):.4f}",'-i',D+p['f']+'.mp4','-vf','transpose=2'],(720,1280)); ai=i
                f=ar.to(min(max(int(round((l-j0)*p['speed'])),p.get('lo',0)-b0),max(0,p.get('lim',10**9)-b0)))
                nx=SEG[i+1] if i+1<len(SEG) else None; pv=SEG[i-1] if i else None
                n1=nj(p['o'],nx['o']) if nx and nx['k']=='v' and l>=L-9 else 0; n0=nj(pv['o'],p['o']) if pv and pv['k']=='v' and l<9 else 0
                if n1 and l>=L-n1: f=morph(f,one(nx['o'],0),(l-(L-n1)+.5)/(2*n1))
                elif n0 and l<n0: f=morph(one(pv['o'],round(pv['d']*F)-1),f,(l+n0+.5)/(2*n0))
            sy=[1-2*max(0,a) for s,a in ov if s['k']=='say']; pl=im.copy(); base(im,f,cpos(t))
            if sy: im=Image.blend(pl,im,max(0,sy[0]))
            for s in TX:
                if s['t0']<=t<s['t1']: words(im,s,t)
            im.alpha_composite(LOGO,(W-128,H-128))
        elif ar: ar.close(); ar=None
        for s,a in ov:
            r=rd.get(id(s))
            if not r: st=max(0,t-s['t0']); r=rd[id(s)]=(clip_reader(s,st),t if t>s['t0'] else s['t0'])
            x=over(s,r[0].to(max(0,int(round((t-r[1])*F)))),t)
            if s['k']=='say': a=max(0,2*a-1)
            if a<=0: continue
            if a<.999: x.putalpha(int(255*sm(a)))
            im.alpha_composite(x)
        for s in OV:
            if id(s) in rd and t>s['t1']+.6: rd.pop(id(s))[0].close()
        sink(im.convert('RGB'),t)
    if ar: ar.close()
if __name__=='__main__':
    if A0[0]=='joins':
        v=[(SEG[i-1],SEG[i]) for i in range(1,len(SEG)) if SEG[i]['k']==SEG[i-1]['k']=='v']
        d=[np.hypot(*(head_xy(one(b['o'],0))-head_xy(one(a['o'],round(a['d']*F)-1)))) for a,b in v]; d=np.array(d); print(len(d),'median',np.median(d),'>40px',(d>40).sum(),'>100px',(d>100).sum(),[(round(b['o'],1),int(x)) for (a,b),x in zip(v,d) if x>100])
    elif A0[0]=='slivers': print(len(VO),'pieces, short bits left',SLV)
    elif A0[0]=='still':
        for t in map(float,A0[1:]): render(round(t*F)/F,1,lambda im,_: im.resize((640,360),Image.LANCZOS).save(OUT+f'fl_{t:07.2f}.jpg',quality=88))
    else:
        n,a,b=A0[1],round(float(A0[2])*F),round(float(A0[3])*F)
        e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-g','60','-pix_fmt','yuv420p',OUT+f'fl{n}.mp4'],stdin=sp.PIPE)
        render(a/F,b-a,lambda im,_:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0
