"""Shorts from the Rewind recording: cut-outs of the long video, layout of the 28 December reel, moving background.
RAW=<dir> python3 shorts_rw.py <1-4> plan | need | cache <i> <of> | still <out.jpg> | audio | part <k> <of>"""
import os,sys,types
HR8=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HR8,HR8+'/../episode_ai']; A8=sys.argv[1:]; NR=int(A8[0]); m8=A8[1]; RAW8=os.environ['RAW']
from shorts_plan import S as _S; RR=_S[NR]; PN8=f'plan_s{NR}'; EC=3.4; OFF=dict(D=0,C=1000,B=2000,A=3000)
import cuts
_sp=cuts.spans.__defaults__; cuts.spans.__defaults__=(-33,.17); P8=cuts.build(RR['keep'],OFF,RAW8,lo=1.10,hi=1.15,mid=.22)
s_,e_,v_,_=P8[-1][:4]; P8[-1]=(s_,e_,v_,EC/v_)
sys.modules[PN8]=types.SimpleNamespace(P0=P8,MUTE=[(3184.33,3189.)],CARDS=[],PAGE=[],SCENE=[(0,RR['pal'],'',0)],CLIPS=[],QUIET=[],SFX=[]); os.environ['PLAN']=PN8
sys.argv=['edit_rw.py','plan' if m8=='plan' else 'none']; __file__=HR8+'/edit_rw.py'; _t8=open(__file__).read().rsplit("m=ARGR[0]\n",1)
_t8=_t8[0]+_t8[1][_t8[1].index('def seen'):_t8[1].index("if m=='need'")]
_t8=_t8.replace('TT=functools.lru_cache(None)(T)','T=T8(SEG); TT=functools.lru_cache(None)(T)').replace("D+'vo.wav'","D+PN+'_vo.wav'").replace("D+'vo_n.wav'","D+PN+'_von.wav'").replace("D+'pre.wav'","D+PN+'_pre.wav'")
def T8(SEG):          # recording time -> Short time; the pieces need not be in recording order
    def f(x):
        for p in SEG:
            if p['a']<=x<=p['b']: return p['o']+(x-p['a'])/p['v']
        q=min(SEG,key=lambda p:min(abs(x-p['a']),abs(x-p['b']))); return q['o'] if abs(x-q['a'])<abs(x-q['b']) else q['o']+q['d']
    return f
_keep8=m8; exec(_t8); m8=_keep8
# ---------- layout of the reel
w9,h9,PT,PH=1080,1920,300,292; E9=TT(e_+.12); HERE=HR8
ALL=[[w[0]+OFF[z],w[1]+OFF[z],w[2]] for z in 'DCBA' for w in json.load(open(D+z+'_0w.json'))] if isinstance(json.load(open(D+'C_0w.json'))[0],list) else [[w[0]+OFF[z],w[1]+OFF[z],w[2]] for z in 'DCBA' for g in json.load(open(D+z+'_0w.json')) for w in g['w']]
CAPS=[(float(a),float(b),c) for a,b,c in (l.split('~') for l in RR['caps'].split('\n'))]+[(3178.55,3184.1,'आप देख रहे थे *CockroachBiceps,* संवाद से *समाधान* तक।')]
SHOTS=[]
for l in RR['shots'].split('\n'):
    h,r=l.split('|'); a,k=h.split(); SHOTS.append((float(a),k,[(float(p[0]),p[1],int(p[2]),p[3]) for p in (q.split(' ',3) for q in r.split('~') if q)]))
_r=open(HR8+'/../daily/2026-12-28_adivasi_reel/reel.py').read(); T=TT; FIX=[]
exec(_r[_r.index('def cues'):_r.index('HX=[]')].replace('q=cues(a,b,tx)','q=even(a,b,cues(a,b,tx))').replace('C9=[]\n','''C9=[]
def even(a,b,q):          # unclear word times: share the sentence out by length
    if len(q)<2 or min(y[0]-x[0] for x,y in zip(q,q[1:]+[(b,0)]))>=.27: return q
    L=[sum(len(w) for w in ws)+2 for _,ws in q]; s=sum(L); return [(a+(b-a)*sum(L[:i])/s,ws) for i,(_,ws) in enumerate(q)]
''',1))
bgv=lambda t:cv2.resize(MV(t)[:,1180:1788],(w9,h9),interpolation=cv2.INTER_CUBIC)
HPS={}
def heads():          # one steady head position for each recording used
    for n in {int(p['a']//1000) for p in SEG}:
        q=[k for k in {pair(src(p,l))[0] for p in SEG for l in range(0,round(p['d']*F),25)} if k//30000==n and os.path.exists(V3+f'c/{k}.png')]; HPS[n]=np.median([hd(lay3(k)) for k in sorted(q)[::max(1,len(q)//24)]],0)
def person(c):
    L,n,t=c; s=ZM; M=np.float32([[s,0,w9/2-10-HPS[n][0]*s],[0,s,TY-HPS[n][1]*s]]); L=cv2.warpAffine(L,M,(w9,h9),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); a=L[...,3].clip(0,1)
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(270,480)),(0,0),9),(w9,h9))[...,None]; a=a[...,None]; return L[...,:3].clip(0,255)+bgv(t)*(1-.3*sh*(1-a))*(1-a)
_f=_r[_r.index('def fr('):_r.index('def go(')].replace('B9.clip','(bgv(t)*.8).clip').replace("[('CockroachBiceps',124,'R',790,.1),('Follow कीजिए',104,'B',1010,.35),('संवाद से समाधान तक',56,'W',1200,.6)]","[('पूरे साल का हिसाब देखने के लिए',80,'W',760,0),('CockroachBiceps',124,'R',890,.2),('channel देखें',104,'B',1100,.4),('संवाद से समाधान तक',56,'W',1280,.6)]")
_f=_f.replace('PT-14+i*120','PT-22+i*138'); exec(_f)
# ---------- clips
CC=[(a,b,'real',fp(f),ss,(f'setpts=PTS/{v},minterpolate=fps=30:mi_mode=blend,' if v!=1 else '')+cr,nt,tt,st,n,x) for a,b,f,ss,v,cr,nt,tt,st,n,x in RR['clips']]
_i=open(HR8+'/../daily/2026-12-28_adivasi_reel/insert.py').read(); VV={c[10]:c[4] for c in RR['clips']}; C=CC; exec(_i[_i.index('CL=sorted'):_i.index('def run(n)')].replace("'सांकेतिक दृश्य · AI' if c['k']=='ai'","'सांकेतिक दृश्य · AI' if not c['nt']").replace("skip/F:","skip/F*VV[c['x']]:"))
def film(js,sink):
    cur=None; g9=None
    for j in js:
        t=j/F+1e-6; c=next((c for c in CL if c['f0']<=j<c['f1']),None); u=0
        if c: u=min(1,1 if c['hi'] else (j-c['f0']+1)/XF,1 if c['ho'] else (c['f1']-j)/XF); u=u*u*(3-2*u)
        if u<1:
            f=None
            if t<E9:
                i,p,l,Ln=frame_src(j); f=at3(p,l)
                near=i+1 in JO and l>=Ln-JN,i in JO and l<JN; same=lambda q:int(SEG[q]['a']//1000)==int(p['a']//1000)
                if near[0] and same(i+1): f=joint(f,at3(SEG[i+1],0),(l-(Ln-JN)+.5)/(2*JN))
                elif near[1] and same(i-1): f=joint(at3(SEG[i-1],round(SEG[i-1]['d']*F)-1),f,(l+JN+.5)/(2*JN))
                f=(f,int(p['a']//1000),t)
            im=np.asarray(fr(t,f))
        if c:
            if c is not cur: cur=c; g9=frames(c,j-c['f0'])
            y=dress(next(g9),c,j); im=y if u>=1 else cv2.addWeighted(y,u,im,1-u,0)
        sink(im,t)
OUT=D+'../rw_shorts/'; os.makedirs(OUT,exist_ok=True)
def used():
    r=set()
    for j in range(round(E9*F)):
        i,p,l,Ln=frame_src(j)
        if not any(c['f0']+XF+9<j<c['f1']-XF-9 for c in CL): r|=set(pair(src(p,l))[:2])
    return sorted(r)
if m8=='plan':
    print(NR,'total',round(TOT,2),'speeds',min(p['v'] for p in SEG),max(p['v'] for p in SEG),'joins',len(JO),'pictures to cut',len([k for k in used() if not os.path.exists(V3+f'c/{k}.png')]))
    print(' shots',[(round(x[0],1),x[1],round(x[3]-x[0],1)) for x in S9 if not 1.2<=x[3]-x[0]<=8]); print(' late',[(r[3],round(r[0],1),round(x[0],1),round(x[3],1)) for x in S9 for r in x[2] if not x[0]-.05<=r[0]<x[3]-.5]); print(' fast',[(round(a,1),round(b-a,2),' '.join(w)) for a,b,w in C9 if b-a<.22]); print(' clips',[(round(c['f0']/F,1),round(c['f1']/F,1)) for c in CL])
elif m8=='cache': r=[k for k in used() if not os.path.exists(V3+f'c/{k}.png')]; i,n=int(A8[2]),int(A8[3]); [cache(k) for k in r[len(r)*i//n:len(r)*(i+1)//n]]
elif m8=='audio':          # own file names, so the long video's sound files stay
    PV=lambda a:[x.replace(D+'vo.wav',D+PN+'_vo.wav').replace(D+'mix.wav',D+PN+'_mix.wav') if isinstance(x,str) else x for x in a]; _w,_u=sf.write,sp.run
    def _sw(f,x,*a,**k):
        if str(f).endswith('/vo.wav'): x=x.copy(); x[int((TT(3184.33)+.05)*48000):]=0      # nothing of the next word under the end card
        _w(PV([f])[0],x,*a,**k)
    sf.write=_sw; sp.run=lambda a,*b,**k:_u(PV(a),*b,**k)
    PL_.SFX=list(RR['sfx'])+[('whoosh',a,-27) for a,k,_ in SHOTS[1:] if k=='card']+[('whoosh',c[0],-25) for c in RR['clips']]; mix(); print(NR,'audio',sf.info(D+PN+'.wav').duration)
elif m8=='still':
    heads(); G=sorted({round((x[0]+(x[3]-x[0])*.85)*F) for x in S9}|{round((c['f0']*.25+c['f1']*.75)) for c in CL}|{round((E9+2)*F)}); O=[]; film(G,lambda im,t:O.append(cv2.resize(np.asarray(im),(360,640),interpolation=cv2.INTER_AREA))); O+=[O[0]*0]*(-len(O)%8); Image.fromarray(np.vstack([np.hstack(O[i:i+8]) for i in range(0,len(O),8)])).save(A8[2],quality=88)
elif m8=='part':
    heads(); k,n=int(A8[2]),int(A8[3]); T9=round(TOT*F); per=-(-T9//n); o=OUT+f'{NR}_{k}.mp4'
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','14','-g','60','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=sp.PIPE); film(range(k*per,min(T9,(k+1)*per)),lambda im,t:e.stdin.write(np.asarray(im).tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(o+'.tmp.mp4',o)
