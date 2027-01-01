"""Puts the AI and original clips over the finished reel parts (adpv2_0..3.mp4).  RAW=<dir> python3 insert.py list | still <out.jpg> | run | sfx"""
import sys; A2=sys.argv[1:]; sys.argv=['reel.py','none']
import os; H1=os.path.dirname(os.path.abspath(__file__)); __file__=H1+'/reel.py'; exec(open(__file__).read().rsplit("m=A9[0]",1)[0])
AD=D+'../aiv/adi.mp4'; RG=D+'../aiv/rg.mp4'; RJ=D+'../aiv/rij.mp4'; G='crop=936:1664:72:0,'
# (from, to in recording time, kind, file, second, crop, credit, text time, style, size, text)
C=[(25.7,29.8,'real',RG,129.5,'crop=700:590:700:0,','Sansad TV',26.0,'B',88,'Lok Sabha में बहस'),
(80.3,85.4,'real',RJ,27,'crop=600:530:340:242,','India Today, Sansad TV',80.5,'B',96,'Rahul Gandhi'),
(129.5,133.9,'real',RJ,196,'crop=760:570:330:193,','India Today, Sansad TV',129.8,'B',96,'Kiren Rijiju'),
(257.4,260.87,'real',RG,93,'crop=640:630:600:0,','Sansad TV',257.7,'B',96,'Rahul Gandhi'),
(108.7,113.1,'ai',AD,2.95,G,'',109.6,'W',96,'घर वही, लोग वही'),
(207.76,212.3,'ai',AD,14.2,G,'',211.1,'R',104,'ज़मीन का हक़'),
(222.3,226.3,'ai',AD,21.3,G,'',222.7,'R',96,'10 लाख दावे लटके'),
(260.87,268.2,'ai',AD,28.2,G,'',0,'W',80,'')]
CL=sorted([dict(f0=round(T(a)*F),f1=round(T(b)*F),k=k,f=f,ss=ss,cr=cr,nt=nt,tt=T(tt),st=st,n=n,x=x) for a,b,k,f,ss,cr,nt,tt,st,n,x in C],key=lambda c:c['f0']); XF=5
for i,c in enumerate(CL): c['hi']=i>0 and CL[i-1]['f1']==c['f0']; c['ho']=i+1<len(CL) and CL[i+1]['f0']==c['f1']
NB3=w9*h9*3
def frames(c,skip=0):
    n=c['f1']-c['f0']-skip
    vf=f"[0:v]fps=30,{c['cr']}"+('scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1' if c['k']=='ai' else 'split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=9,scale=1080:1920,eq=brightness=-0.22:saturation=0.8[x];[b]scale=1040:-2:flags=lanczos,pad=iw+8:ih+8:4:4:white[y];[x][y]overlay=(W-w)/2:900-h/2')+',tpad=stop_mode=clone:stop_duration=2'
    p=sp.Popen(['ffmpeg','-v','error','-ss',f"{c['ss']+skip/F:.3f}",'-i',c['f'],'-filter_complex',vf,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24)
    for j in range(n):
        b=p.stdout.read(NB3); assert len(b)==NB3,(c['f'],j); yield np.frombuffer(b,np.uint8).reshape(h9,w9,3)
    p.stdout.close(); p.wait()
SH=(np.clip(1-np.arange(h9)/560,0,1)*.6)[:,None,None].astype(np.float32)
def dress(im,c,g):
    t=g/F+1e-6; im=Image.fromarray((im*(1-SH)*(1-FD*.6)).astype(np.uint8)).convert('RGBA')
    if c['x']: ctr(im,c['x'],c['n'],c['st'],1225 if '10 लाख' in c['x'] else PT+16,900,ease((t-c['tt'])/.3))
    l=lab('सांकेतिक दृश्य · AI' if c['k']=='ai' else 'Video साभार: '+c['nt'],36,'S',860); l=l.crop(l.getbbox()); im.alpha_composite(Image.new('RGBA',(l.width+36,58),(0,0,0,165)),(40,1376)); im.alpha_composite(l,(58,1405-l.height//2))
    im.alpha_composite(LGs,(LX-52,146)); im.alpha_composite(LGt,(LX-NB[0]-(NB[2]-NB[0])//2,262-NB[1])); q=next((q for q in C9 if q[0]<=t<q[1]),None)
    if q:
        ws=[(w.replace('*',''),YEL if '*' in w else WH) for w in q[2]]; nn=74; d=ImageDraw.Draw(im)
        while True:
            f=fnt(nn); tw=sum(d.textlength(w,font=f) for w,_ in ws)+20*(len(ws)-1)
            if tw<770: break
            nn-=4
        X_=CX-tw/2
        for w,col in ws: d.text((X_,232),w,font=f,fill=col,anchor='ls',stroke_width=6,stroke_fill=(0,0,0)); X_+=d.textlength(w,font=f)+20
    return np.asarray(im.convert('RGB'))
def run(n):      # one base part
    N=[int(sp.run(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',D+f'adpv2_{i}.mp4'],capture_output=True,text=True).stdout.strip().strip(',')) for i in range(4)]; a=sum(N[:n]); b=a+N[n]; o=D+f'adins_{n}.mp4'
    r=sp.Popen(['ffmpeg','-v','error','-i',D+f'adpv2_{n}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24); e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','8','-g','60','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=sp.PIPE); cur=None
    for g in range(a,b):
        x=r.stdout.read(NB3); assert len(x)==NB3,(n,g); c=next((c for c in CL if c['f0']<=g<c['f1']),None)
        if c:
            if c is not cur: cur=c; gen=frames(c,g-c['f0'])
            y=dress(next(gen),c,g); u=min(1,1 if c['hi'] else (g-c['f0']+1)/XF,1 if c['ho'] else (c['f1']-g)/XF); u=u*u*(3-2*u); x=(y if u>=1 else cv2.addWeighted(y,u,np.frombuffer(x,np.uint8).reshape(h9,w9,3),1-u,0)).tobytes()
        e.stdin.write(x)
    e.stdin.close(); assert e.wait()==0; os.replace(o+'.tmp.mp4',o)
m=A2[0]
if m=='list':
    for c in CL: print(f"{c['f0']/F:.1f}-{c['f1']/F:.1f} {(c['f1']-c['f0'])/F:.1f}s",c['f0'],c['x'])
elif m=='still':
    O=[]
    for c in CL:
        f=list(frames(c)); n=len(f); O+=[cv2.resize(dress(f[i],c,c['f0']+i),(270,480),interpolation=cv2.INTER_AREA) for i in(9,n//2,n-8)]
    O+=[O[0]*0]*(-len(O)%6); Image.fromarray(np.vstack([np.hstack(O[i:i+6]) for i in range(0,len(O),6)])).save(A2[1],quality=90)
elif m=='run': run(int(A2[1]))
elif m=='sfx':
    import soundfile as sf
    x,_=sf.read(D+'mix_ad.wav',dtype='float32'); w=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',R+'brand/whoosh.wav','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2)*10**(-24/20)
    for c in CL: i=int((c['f0']/F-.1)*48000); y=w[:len(x)-i]; x[i:i+len(y)]+=y
    sf.write(D+'final_ad.wav',x*min(1,.87/abs(x).max()),48000); print('peak',abs(x).max())
