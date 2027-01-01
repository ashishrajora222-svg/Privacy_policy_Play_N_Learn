"""python3 final.py info | audio | still <t..> | video <w> <n>"""
import json,sys,math,os,subprocess as sp,numpy as np,cv2,functools
from PIL import Image,ImageDraw
sys.argv,ARG=[sys.argv[0],'none'],sys.argv[1:]
import importlib.util
src=open(os.path.dirname(os.path.abspath(__file__))+'/preview.py').read().replace('\nmain()\n','\n'); exec(src)
from shots import SH
V=S+'gj/src/'; OUT=S+'gj/fin/'; os.makedirs(OUT,exist_ok=True)
AFTER={('b',17):'h',('b',31):'b',('b',50):'c'}
PP=json.load(open(R+'episode_gangajal/pieces.json')); CL={x[1]:x[3] for x in SH if x[0]=='CLIP'}
SEG=[];t=0
for n,p in enumerate(PP):
    d=round((p['b']-p['a'])/p['speed']*F)/F; SEG.append({**p,'o':t,'d':d,'k':'v'}); t+=d
    c=AFTER.get((p['f'],n))
    if c: SEG.append({'k':'c','c':c,'o':t,'d':round(CL[c]['d']*F)/F}); t+=SEG[-1]['d']
END=t; TOT=t+7
def T(f,s):
    q=[p for p in SEG if p['k']=='v' and p['f']==f]
    for p in q:
        if s<=p['b']: return p['o']+max(0,s-p['a'])/p['speed']
    return q[-1]['o']+q[-1]['d']
ST=[]
for f,s,k,o in SH:
    t0=next(x['o'] for x in SEG if x['k']=='c' and x['c']==s) if f=='CLIP' else T(f,s)
    ST.append({'t0':round(t0*F)/F,'k':k,**o,'i':[(T(f,q[0]),)+tuple(q[1:]) for q in o.get('i',[])],'f':f})
    for z in('L','R'):
        if k=='cols': ST[-1][z]=(T(f,o[z][0]),)+o[z][1:]
    if k in('bars','chairs','prog'): ST[-1]['t']=[T(f,q) for q in o['t']]; ST[-1]['x4']=T(f,o['x4']) if 'x4' in o else 0
for x,y in zip(ST,ST[1:]+[{'t0':END}]): x['t1']=y['t0']
def at(t): return next((x for x in reversed(ST) if t>=x['t0']-1e-6))
INK=(12,16,26); COL={'W':WH,'Y':YEL,'R':WH,'B':INK,'S':(200,228,236)}; BOX={'R':RED,'B':YEL}
@functools.lru_cache(400)
def lab(s,n,st,mw,big=False):
    while True:
        f=fnt(n,'Mukta' if st=='S' else 'Khand'); b=f.getbbox(s,anchor='ls')
        if b[2]-b[0]+(48 if st in BOX else 0)<=mw or n<30: break
        n-=2
    w,h=b[2]-b[0]+60,int(n*1.5)+24; L=Image.new('RGBA',(w+8,h),(0,0,0,0)); d=ImageDraw.Draw(L); y=int(n*1.02)+14
    if st in BOX: d.rounded_rectangle((2,2,b[2]-b[0]+50,h-6),14,fill=BOX[st]+(255,)); x=26-b[0]
    else: x=4-b[0]; d.text((x+3,y+4),s,font=f,fill=(0,0,0,190),anchor='ls')
    d.text((x,y),s,font=f,fill=COL[st],anchor='ls'); return L
def put(im,L,x,y,a):
    if a<=0: return
    if a<1: L=L.copy(); L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(L,(int(x),int(y+(1-a)*22)))
def ctr(im,s,n,st,cx,y,mw,a): L=lab(s,n,st,mw); put(im,L,cx-(L.width-(8 if st in BOX else 50))/2,y,a)
def stack(im,items,t,X=1140,mw=745,bar=False):
    hs=[lab(q[2],{'S':44}.get(q[1],80),q[1],mw).height-(4 if q[1] in BOX else 14) for q in items]; y=max(120,430-sum(hs)//2)
    if bar and items: ImageDraw.Draw(im).rectangle((X-30,y,X-22,y+int(sum(hs)*ease((t-items[0][0])/.8))),fill=YEL)
    for q,h in zip(items,hs): put(im,lab(q[2],{'S':44}.get(q[1],80),q[1],mw),X,y,ease((t-q[0])/.35)); y+=h
def small(im,s,x,y,right=False):
    L=lab(s,32,'S',900); w=L.width-50; x=x-w if right else x
    P_=Image.new('RGBA',(w+28,54),(0,0,0,150)); im.alpha_composite(P_,(int(x-14),int(y))); put(im,L,x,y-10,1)
class Rd:
    def __init__(s,cmd,sh): s.p=sp.Popen(['ffmpeg','-v','error']+cmd+['-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24); s.sh=sh; s.k=-1; s.f=None
    def to(s,k):
        n=s.sh[0]*s.sh[1]*3
        while s.k<k:
            b=s.p.stdout.read(n)
            if len(b)<n: break
            s.f=np.frombuffer(b,np.uint8).reshape(s.sh+(3,)); s.k+=1
        return s.f
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
CR={'ai':'crop=1670:940:0:0','gj':'crop=830:467:12:300,eq=saturation=1.15:brightness=0.03','police':'crop=1560:878:90:120','kn':'crop=1480:832:100:5','up':'crop=1670:940:0:0','inc1':'crop=848:477:16:488','inc2':'crop=836:470:0:362'}
FN={'ai':'ai','gj':'scr1','police':'police','kn':'kannauj','up':'up','inc1':'rg1','inc2':'rg2'}
def clip_reader(s,off):
    if s['k']=='say': return Rd(['-ss',f"{s['ss']+off:.3f}",'-i',V+'police.mp4','-vf','fps=30,crop=680:690:610:50,scale=880:-2:flags=lanczos,crop=880:890'],(890,880))
    return Rd(['-ss',f"{s['ss']+off:.3f}",'-i',V+FN[s['src']]+'.mp4','-vf',f"fps=30,{CR[s['src']]},scale=1920:1080:flags=lanczos,setsar=1"],(H,W))
def head(im,s,t):
    if s.get('chap'): put(im,lab(s['chap'],64,'R',500),70,60,ease((t-s['t0'])/.4))
def frame(t,cur,clp):
    if t>=END-1e-6:
        im=BG.copy(); l=t-END; g=Image.open(R+'brand/logo.png').convert('RGBA').resize((250,250),Image.LANCZOS); im.alpha_composite(g,(W//2-125,110))
        ctr(im,'CockroachBiceps',96,'W',W/2,370,1500,1); ctr(im,'संवाद से समाधान तक',62,'Y',W/2,500,1500,1)
        ctr(im,'Subscribe करें',60,'R',W/2,630,900,ease((l-.6)/.4)); ctr(im,'आस्था या छुआछूत? जवाब comment में लिखिए',50,'W',W/2,760,1600,ease((l-1.1)/.4))
        ctr(im,'Video साभार: News18 Bangla · Rajasthan Patrika · हिन्दुस्तान · Indian National Congress',38,'S',W/2,910,1700,1); return im.convert('RGB')
    s=at(t); k=s['k']; lt=t-s['t0']
    if k in('ai','real'):
        im=Image.fromarray(clp).convert('RGBA'); small(im,'सांकेतिक दृश्य · AI' if k=='ai' else 'Video साभार: '+s['cr'],W-60,40,True)
        for q in s['i']: put(im,lab(q[2],88,q[1],1300),80,860,ease((t-q[0])/.35))
    elif k=='say':
        im=BG.copy(); z=Image.fromarray(clp).convert('RGBA'); m=Image.new('L',z.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,879,889),26,fill=255); z.putalpha(m)
        ImageDraw.Draw(im).rounded_rectangle((92,82,988,988),32,fill=YEL); im.alpha_composite(z,(100,90)); small(im,'Video साभार: '+s['cr'],120,1002)
        put(im,lab('Rahul Gandhi',60,'B',760),1060,300,1)
        for j,x in enumerate(s['t']): put(im,lab(x,92,'W',780),1060,420+j*120,ease((lt-.25-.2*j)/.35))
    elif k in('side','face'):
        im=BG.copy(); i,p,f=cur; z=(1.0 if k=='side' else 1.04+.07*(i%2))+.012*min(1,(t-p['o'])/6)
        anchor(im,f,z,(-430 if k=='side' else 0)+DX[p['f']])
        if k=='side': stack(im,s['i'],t,bar=s.get('bar'))
        else:
            seen={}
            for q in s['i']:
                sd=q[3]; nx=[r[0] for r in s['i'] if r[3]==sd and r[0]>q[0]]
                if nx and t>=nx[0]: continue
                L=lab(q[2],84 if q[1]!='S' else 50,q[1],560 if sd=='L' else 470); put(im,L,70 if sd=='L' else W-70-L.width+8,330,ease((t-q[0])/.35))
        head(im,s,t)
    else:
        im=BG.copy(); d=ImageDraw.Draw(im)
        if k=='list':
            ctr(im,s['title'],96,'B',W/2,90,1500,ease(lt/.35)); y=300
            for q in s['i']:
                a=ease((t-q[0])/.35)
                if q[1]: put(im,lab(q[1],84,'R',200),250,y,a)
                put(im,lab(q[2],84,'W',1300),390 if q[1] else 250,y,a); y+=155
        elif k=='cols':
            for z,cx,c in(('L',W*.27,(24,74,90)),('R',W*.73,(120,24,34))):
                a=ease((t-s[z][0])/.4)
                if a<=0: continue
                B=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(B).rounded_rectangle((cx-420,190,cx+420,850),34,fill=c+(int(225*a),)); im.alpha_composite(B)
                ctr(im,s[z][1],78,'B',cx,240,780,a); n=s[z][2]
                for j,x in enumerate(n): ctr(im,x,96 if len(n)==1 else 80,'W',cx,(500 if len(n)==1 else 440)+j*150,790,ease((t-s[z][0]-.35-.3*j)/.35))
        elif k=='bars':
            ctr(im,'Rahul Gandhi का आरोप',80,'B',W/2,60,1300,ease(lt/.35))
            for cx,h,c,l,n,q in((620,125,(70,170,190),'इजाज़त','4 blast',s['t'][0]),(1300,500,RED,'हुए','15–17 blast',s['t'][1])):
                a=ease((t-q)/.7)
                if a>0: d.rectangle((cx-150,890-h*a,cx+150,890),fill=c); ctr(im,n,84,'W',cx,890-h*a-125,600,a); ctr(im,l,58,'S',cx,900,500,a)
            put(im,lab('क़रीब 4 गुना',90,'R',600),1480,470,ease((t-s['x4'])/.35))
        elif k=='chairs':
            ctr(im,'DGMS के जाँच अफ़सर · January 2025',74,'B',W/2,60,1600,ease(lt/.35))
            for j in range(12):
                x=330+(j%6)*230; y=270+(j//6)*250; e=j%3==2; a=ease((lt-.5-j*.12)/.4)
                if a<=0: continue
                em=e and t>=s['t'][1]; c=(60,72,84) if em else (70,170,190)
                d.rounded_rectangle((x,y,x+110,y+95),14,fill=c); d.rounded_rectangle((x-8,y+105,x+118,y+130),8,fill=c); d.line((x+8,y+130,x+2,y+185),fill=c,width=10); d.line((x+102,y+130,x+108,y+185),fill=c,width=10)
                if not em: d.ellipse((x+33,y-32,x+77,y+12),fill=(235,240,242)); d.pieslice((x+12,y+10,x+98,y+130),180,360,fill=(235,240,242))
                else: d.line((x+22,y+18,x+88,y+80),fill=RED,width=10); d.line((x+88,y+18,x+22,y+80),fill=RED,width=10)
            put(im,lab('269 पद',90,'W',500),420,830,ease((t-s['t'][0])/.35)); put(im,lab('87 ख़ाली',90,'R',500),760,830,ease((t-s['t'][1])/.35)); put(im,lab('हर तीसरी कुर्सी',84,'Y',700),1130,832,ease((t-s['t'][2])/.35))
        elif k=='prog':
            ctr(im,'February 2026 तक',84,'B',W/2,120,1200,ease((t-s['t'][0])/.35)); d.rounded_rectangle((260,430,1660,560),30,fill=(36,60,76))
            a=ease((t-s['t'][2])/1.0)
            if a>.03: d.rounded_rectangle((260,430,260+1400*355/524*a,560),30,fill=(60,190,210))
            ctr(im,'कुल 524 project',72,'W',1340,600,800,ease((t-s['t'][1])/.35)); ctr(im,'355 पूरे',100,'Y',600,590,800,ease((t-s['t'][2])/.35))
            ctr(im,'169 अब भी बाक़ी',84,'R',W/2,770,1000,ease((t-s['t'][2]-1.4)/.35))
    im.alpha_composite(LOGO,(W-128,H-128)); return im.convert('RGB')
DX={'b':0,'a':0}
def seg(t): return next((i,p) for i,p in reversed(list(enumerate(SEG))) if t>=p['o']-1e-6)
def run(t0,n,sink):
    ar=cr=None; ai=cs=None
    for j in range(n):
        t=t0+j/F; cur=clp=None
        if t<END-1e-6:
            s=at(t+1e-6)
            if s['k'] in('side','face'):
                i,p=seg(t+1e-6)
                if ai!=i or ar is None:
                    if ar: ar.close()
                    ab=p['a']+(t-p['o'])*p['speed']; ar=Rd(['-ss',f'{ab:.4f}','-i',D+p['f']+'.mp4','-vf','transpose=2'],(720,1280)); ai=i
                cur=(i,p,ar.to(int(round((p['a']+(t-p['o'])*p['speed']-ab)*F))))
            else:
                if ar: ar.close(); ar=None
                if s['k'] in('ai','real','say'):
                    if cs is not s:
                        if cr: cr.close()
                        cb=t; cr=clip_reader(s,t-s['t0']); cs=s
                    clp=cr.to(int(round((t-cb)*F)))
        sink(frame(t,cur,clp),t)
    for r in(ar,cr):
        if r: r.close()
def audio():
    def sh(p):
        o=OUT+f"s_{p['o']:.3f}.wav"; d=p['d']; fd=f"apad,atrim=0:{d:.4f},afade=t=in:d=0.012,afade=t=out:st={d-.02:.4f}:d=0.02"
        i=(['-ss',str(p['a']),'-t',f"{p['b']-p['a']:.3f}",'-i',D+p['f']+'.gate.wav'],f"atempo={p['speed']},"+fd) if p['k']=='v' else (['-ss',str(CL[p['c']]['ss']),'-t',str(d),'-i',V+'police.mp4'],'highpass=f=90,volume='+GC[p['c']]+'dB,alimiter=limit=0.7:level=disabled,'+fd)
        sp.run(['ffmpeg','-v','error','-y']+i[0]+['-vn','-af',i[1],'-ar','48000','-ac','1',o],check=True); return o
    from concurrent.futures import ThreadPoolExecutor
    import soundfile as sf
    lv=lambda x: 20*np.log10(np.sqrt((x[np.abs(x)>.02]**2).mean())+1e-9)
    ref=lv(sf.read(D+'b.gate.wav',dtype='float32',start=48000*30,stop=48000*90)[0]); GC={}
    for c,o in CL.items():
        sp.run(['ffmpeg','-v','error','-y','-ss',str(o['ss']),'-t',str(o['d']),'-i',V+'police.mp4','-vn','-ac','1','-ar','48000',OUT+'c.wav'],check=True); GC[c]=f"{ref-lv(sf.read(OUT+'c.wav',dtype='float32')[0]):.1f}"
    print('clip gain',GC); L=list(ThreadPoolExecutor(4).map(sh,SEG))
    x=np.concatenate([sf.read(o,dtype='float32')[0] for o in L]+[np.zeros(int(7*48000),np.float32)]); sf.write(OUT+'voice.wav',x,48000)
    cut=[0,T('b',144.1),T('b',351.3),T('a',86.7),T('a',265.4),T('a',413.5),TOT]; mus=['eastern_thought','black_thorns','hovering_thoughts','surrender','future_ancient_now','rights_of_man']
    inp=['-i',OUT+'voice.wav'];fc=['[0:a]loudnorm=I=-16:TP=-2:LRA=8,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc]']
    for n,m in enumerate(mus):
        d=cut[n+1]-cut[n]+1.5; inp+=['-stream_loop','-1','-i',S+f'music/{m}.mp3']; fc.append(f'[{n+1}:a]atrim=0:{d:.3f},loudnorm=I=-22:TP=-4,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=1.5,afade=t=out:st={d-2:.3f}:d=2,volume=-9dB,adelay={int(cut[n]*1000)}:all=1[m{n}]')
    fc.append(''.join(f'[m{n}]' for n in range(6))+f'amix=inputs=6:normalize=0:duration=longest[mb]'); fc.append('[mb][sc]sidechaincompress=threshold=0.015:ratio=5:attack=30:release=600[md]')
    ev=[];lw=-9
    for s in ST:
        if s['k'] not in('side','face') and s['t0']-lw>6 and s['t0']>1: ev.append(('whoosh',s['t0']-.1,-28)); lw=s['t0']
        for q in s['i']:
            if q[1]=='R': ev.append(('impact' if s['k'] in('ai','real') else 'pop',q[0],-23))
            elif q[1]=='B' and s['k']=='face': ev.append(('pop',q[0],-24))
        if s['k']=='bars': ev.append(('impact',s['x4'],-22))
    # sfx laid down with numpy, one stereo track
    X=np.zeros((int(TOT*48000)+96000,2),np.float32); C={}
    for n,at_,g in ev:
        if n not in C:
            y=sp.run(['ffmpeg','-v','error','-i',R+('episode_chinakuri/final/pop.wav' if n=='pop' else f'brand/{n}.wav'),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout; C[n]=np.frombuffer(y,np.float32).reshape(-1,2)
        i=int(at_*48000); y=C[n][:len(X)-i]; X[i:i+len(y)]+=y*10**(g/20)
    sf.write(OUT+'sfx.wav',X,48000); inp+=['-i',OUT+'sfx.wav']
    fc.append(f'[v][md][7:a]amix=inputs=3:normalize=0:duration=first,atrim=0:{TOT:.3f},alimiter=limit=0.84:level=disabled[o]')
    sp.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',OUT+'mix.wav'],check=True); print('sfx',len(ev))
if __name__=='__main__':
    m=ARG[0]
    if m=='info':
        print('END',round(END,1),'TOT',round(TOT,1),'shots',len(ST)); 
        for x in ST:
            d=x['t1']-x['t0']
            if d<1.5 or d>13 or (x['k'] in('ai','real') and d>(6.2 if x['k']=='ai' else 4.6)): print(round(x['t0'],1),x['k'],round(d,1))
        bad=[(round(x['t0'],1),q[2]) for x in ST for q in x['i'] if q[0]<x['t0']-.4 or q[0]>x['t1']-.6]; print('late items',bad)
        r={}; [r.__setitem__(x['cr'],round(r.get(x['cr'],0)+x['t1']-x['t0'],1)) for x in ST if 'cr' in x]; print(r)
    elif m=='audio': audio()
    elif m=='still':
        for t in map(float,ARG[1:]): run(round(t*F)/F,1,lambda im,t: im.resize((640,360),Image.LANCZOS).save(OUT+f'st_{t:07.2f}.jpg',quality=88))
    elif m in('video','part'):   # part <name number> <t0> <t1>
        w,n=int(ARG[1]),int(ARG[2]) if m=='video' else 0; N=round(TOT*F)
        if m=='video': per=math.ceil(N/n); f0,f1=w*per,min(N,(w+1)*per)
        else: f0,f1=round(float(ARG[2])*F),round(float(ARG[3])*F)
        e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-g','60','-pix_fmt','yuv420p',OUT+f'v{w:02d}.part.mp4'],stdin=sp.PIPE); c=[0]
        def sink(im,t):
            e.stdin.write(im.tobytes()); c[0]+=1
            if c[0]%300==0: print(w,c[0],f1-f0,flush=True)
        run(f0/F,f1-f0,sink); e.stdin.close(); assert e.wait()==0; os.replace(OUT+f'v{w:02d}.part.mp4',OUT+f'v{w:02d}.mp4')
