"""Puts the AI and original clips over the finished anchor parts.  RAW=<dir> python3 insert.py list | still <out.jpg> | chunk <n> <t0> <t1> | sfx
Clip times are source times (A = 1000 + time in file A), the same as script_full.py."""
import sys; ARG2=sys.argv[1:]; sys.argv=['full.py','none']
import os; H0=os.path.dirname(os.path.abspath(__file__))
__file__=H0+'/full.py'
exec(open(__file__).read().rsplit("if __name__=='__main__'",1)[0])
A=1000; FT=os.environ.get('FT',D+'../foot/'); AI=D+'../ai/'; LV=R+'library/videos/'
UT,T9,PT,DD,IS='UP Tak','TV9 भारतवर्ष','Rajasthan Patrika','DD News','ISV News'
KR=(FT+'s1226.mp4','crop=950:822:496:20'); six=lambda o,k=1:(FT+'ai6.mp4',o,'crop=1670:940:0:0' if k else '')
ASN=AI+'asansol.mp4'; FF='File footage · '
# (from, to, kind, file, second, crop, credit / note, [(time, text, style, size)])
C=[
(38.75,42.2,'real',KR[0],39.0,KR[1],UT,[(39.0,'Udaybhan Karwariya','B',80)]),
(102.45,106.2,'real',FT+'shah.mp4',300.0,'crop=768:500:448:86',FF+DD,[(102.6,'Amit Shah','B',80)]),
(112.3,115.9,'real',KR[0],42.3,KR[1],UT,[(113.0,'बाद में सफ़ाई: “ये मेरी निजी राय है”','W',80)]),
(144.0,149.4,'real',KR[0],51.0,'crop=950:676:496:20',UT,[(144.4,'Lucknow का वही कार्यक्रम','B',76)]),
(160.55,166.6,'real',KR[0],8.5,KR[1],UT,[(164.2,'बयान पड़ोसी का!','R',96)]),
(278.55,280.4,'ai',AI+'village.mp4',0,'auto','',[(278.7,'Malya गाँव, Ujjain','B',80)]),
(299.7,305.5,'ai',ASN,71.0,'crop=1670:940:0:0','',[(302.2,'police के पहरे में बारात','R',84)]),
(357.0,362.8,'ai',ASN,31.5,'crop=1670:940:0:0','',[(359.8,'2,87,000+ मुक़दमे अटके','R',88)]),
(399.65,403.75,'ai',*six(18.2,0),'',[(401.4,'दवा 2047 में बंद','R',88)]),
(417.55,421.0,'ai',AI+'upaerial.mp4',0,'auto','',[(417.8,'Uttar Pradesh · September 2025','B',76)]),
(460.1,465.9,'ai',*six(1.2),'',[(461.2,'2027 की जनगणना','B',84),]),
(488.75,492.6,'real',FT+'s1220.mp4',1.0,'crop=1530:728:194:134',T9,[(489.0,'Akhilesh Yadav','B',80)]),
(496.1,500.4,'real',FT+'s1220.mp4',8.6,'crop=1530:728:194:134',T9,[(498.0,'PDA का P = पंडित भी','R',84)]),
(519.85,523.3,'real',FT+'rahul.mp4',96.0,'crop=1360:765:260:70',FF+PT,[(520.0,'Rahul Gandhi','B',80)]),
(A+57.6,A+62.0,'ai',*six(8.3),'',[(A+58.0,'दोपहर तक मातम','R',96)]),
(A+102.4,A+107.9,'ai',ASN,41.5,'crop=1670:940:0:0','',[(A+105.6,'छुआछूत ख़त्म की गई','B',84)]),
(A+141.6,A+146.2,'real',FT+'s1234.mp4',24.5,'crop=864:700:0:240',FF+'April 2024 · '+IS,[(A+142.0,'Mohan Bhagwat, RSS प्रमुख','B',76)]),
(A+203.3,A+207.6,'ai',AI+'form.mp4',0.5,'auto','',[(A+205.0,'एक जैसी अर्ज़ियाँ','B',84)]),
(A+215.9,A+233.2,'ai',*six(24.2),'',[(A+216.4,'दलित नाम = कम बुलावा','R',84),(A+232.0,'दरवाज़ा बंद','R',100)]),
(A+274.0,A+278.6,'ai',*six(32.2),'',[(A+274.9,'रोटी इतनी छोटी क्यों है?','R',84)]),
(A+287.0,A+291.4,'ai',LV+'court_highcourt-dome-tricolour-drone_ai_01_16x9.mp4',0,'auto','',[(A+289.0,'फ़ैसला तय समय में आए','B',84)]),
(A+324.2,A+330.6,'ai',*six(40.4),'',[(A+325.2,'बेरोज़गार सम्मेलन कीजिए!','R',88),]),
(A+333.0,A+337.0,'photo',FT+'amb.jpg',0,'','तस्वीर: Wikimedia Commons',[(A+335.6,'Dr. B. R. Ambedkar','B',80)]),
]
CL=[]
for a,b,k,f,ss,cr,nt,tx in C:
    t0,t1=round(T(a)*F),round(T(b)*F); CL.append(dict(f0=t0,f1=t1,k=k,f=f,ss=ss,cr=cr,nt=nt,tx=[(T(q[0])*F,)+q[1:] for q in tx]))
CL.sort(key=lambda c:c['f0']); XF=6
# his own voice, between two of the anchor's phrases: base frame G0, HN frames, original sound
G0=next(p['o'] for p in SEG if p['a']>=54.5 or p['o']>27.6); G0=round(G0*F); SAY=(17.27,24.16); HN=round((SAY[1]-SAY[0])*F)
sy=lambda s:G0+(s-SAY[0])*F
SC_=dict(f0=G0,f1=G0+HN,k='real',f=KR[0],ss=SAY[0],cr=KR[1],nt=UT,tx=[(sy(17.0),'“हम धारा 370 को कश्मीर से हटा सकते हैं,','W',72),(sy(21.1),'लेकिन क्या भारत से आरक्षण को नहीं हटा सकते?”','R',72)])
TS=lambda x:T(x)+(HN/F if T(x)>=G0/F-1e-3 else 0)
def frames(c,skip=0):
    n=c['f1']-c['f0']; blur='scale=480:270:force_original_aspect_ratio=increase,crop=480:270,gblur=14,scale=1920:1080,eq=brightness=-0.22:saturation=0.8'
    crop='' if c['cr'] in('','auto') else c['cr']+','
    if c['k']=='ai':
        w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',c['f']],capture_output=True,text=True).stdout.strip().strip(',').split(','))
        vf=f'fps=30,{crop}'+('scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,setsar=1' if w>h else f'split[a][b];[a]{blur}[x];[b]scale=-2:1080:flags=lanczos[y];[x][y]overlay=(W-w)/2:0')
    else: vf=f'fps=30,{crop}split[a][b];[a]{blur}[x];[b]scale=1840:1000:force_original_aspect_ratio=decrease:flags=lanczos,unsharp=5:5:0.5,pad=iw+8:ih+8:4:4:white[y];[x][y]overlay=(W-w)/2:(H-h)/2'
    inp=['-loop','1','-t','30','-i',c['f']] if c['k']=='photo' else ['-ss',f"{c['ss']+skip/F:.3f}",'-i',c['f']]
    p=sp.Popen(['ffmpeg','-v','error']+inp+['-filter_complex',vf+',tpad=stop_mode=clone:stop_duration=3','-frames:v',str(n-skip),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24); N=1920*1080*3
    for j in range(skip,n):
        b=p.stdout.read(N); assert len(b)==N,(c['f'],j,n); yield np.frombuffer(b,np.uint8).reshape(1080,1920,3)
    p.stdout.close(); p.wait()
TAG=lambda c:'सांकेतिक दृश्य · AI' if c['k']=='ai' else (c['nt'] if c['k']=='photo' else ('Video साभार: '+c['nt'] if not c['nt'].startswith(FF) else c['nt'].replace(FF,'File footage · साभार: ',1) if 'April' not in c['nt'] else 'File footage · April 2024 · साभार: '+IS))
def dress(im,c,g):
    im=Image.fromarray(im).convert('RGBA'); l=lab(TAG(c),32,'S',1100); w=l.width-50; B=Image.new('RGBA',(w+30,54),(0,0,0,160)); im.alpha_composite(B,(1920-w-70,34)); im.alpha_composite(l,(1920-w-55,24))
    y=1000
    for q in reversed(c['tx']): l=lab(q[1],q[3],q[2],1500); y-=l.height+6; put(im,l,80,y,ease((g-q[0])/F/.35))
    im.alpha_composite(LOGO,(1920-128,1080-128)); return np.asarray(im.convert('RGB'))
def chunk(n,t0,t1):
    a,b=round(t0*F),min(round(t1*F),round(TOT*F)); out=D+f'ins{n:02d}.mp4'
    r=sp.Popen(['ffmpeg','-v','error','-i',D+f'full{n:02d}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24)
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','5','-g','60','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=sp.PIPE); cur=gen=None
    for g in range(a,b):
        x=r.stdout.read(1920*1080*3); assert len(x)==1920*1080*3,(n,g)
        if g==G0:
            for j,y in enumerate(frames(SC_)):
                y=dress(y,SC_,G0+j); u=min(1,(j+1)/XF,(HN-j)/XF); u=u*u*(3-2*u); e.stdin.write((y if u>=1 else cv2.addWeighted(y,u,np.frombuffer(last if j<HN/2 else x,np.uint8).reshape(1080,1920,3),1-u,0)).tobytes())
        last=x
        c=next((c for c in CL if c['f0']<=g<c['f1']),None)
        if c:
            if c is not cur: cur=c; gen=frames(c,g-c['f0'])
            y=dress(next(gen),c,g); u=min(1,(g-c['f0']+1)/XF,(c['f1']-g)/XF); u=u*u*(3-2*u)
            x=(y if u>=1 else cv2.addWeighted(y,u,np.frombuffer(x,np.uint8).reshape(1080,1920,3),1-u,0)).tobytes()
        e.stdin.write(x)
    e.stdin.close(); assert e.wait()==0; r.kill(); os.replace(out+'.tmp.mp4',out)
if __name__=='__main__':
    m=ARG2[0]
    if m=='list':
        print('own voice at',G0/F,HN/F)
        for i,c in enumerate(CL): print(i,f"{c['f0']/F:.1f}-{c['f1']/F:.1f} {(c['f1']-c['f0'])/F:.1f}s",c['k'],os.path.basename(c['f']),c['ss'],TAG(c),[(round(q[0]/F-c['f0']/F,1),q[1]) for q in c['tx']])
        bad=[(p['f1'],q['f0']) for p,q in zip(CL,CL[1:]) if q['f0']-p['f1']<30]; print('too close',bad)
    elif m=='still':
        from concurrent.futures import ThreadPoolExecutor
        def one(c):
            f=list(frames(c)); n=len(f); return np.hstack([cv2.resize(dress(f[i],c,c['f0']+i),(480,270),interpolation=cv2.INTER_AREA) for i in(8,n//2,n-8)])
        L=list(ThreadPoolExecutor(3).map(one,CL)); h=(len(L)+1)//2; L+=[L[0]*0]*(2*h-len(L)); Image.fromarray(np.hstack([np.vstack(L[:h]),np.vstack(L[h:])])).save(ARG2[1],quality=85)
    elif m=='chunk': chunk(int(ARG2[1]),float(ARG2[2]),float(ARG2[3]))
    elif m=='sfx':
        import soundfile as sf
        v,_=sf.read(D+'vo.wav',dtype='float32'); z=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(SAY[0]),'-t',f'{HN/F:.4f}','-i',KR[0],'-af','highpass=f=90,apad','-t',f'{HN/F:.4f}','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,np.float32).copy()
        lv=lambda q:np.sqrt((q[np.abs(q)>.02]**2).mean()); z*=lv(v[:48000*60])/lv(z); q=2400; z[:q]*=np.linspace(0,1,q); z[-q:]*=np.linspace(1,0,q); g=G0*1600; sf.write(D+'vo2.wav',np.concatenate([v[:g],z.clip(-.95,.95),v[g:]]),48000)
        mixdown(D+'vo2.wav',D+'full2.wav',TOT+HN/F,TS); x,_=sf.read(D+'full2.wav',dtype='float32'); w=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',R+'brand/whoosh.wav','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2)*10**(-26/20)
        for c in CL: i=int(((c['f0']+(HN if c['f0']>=G0 else 0))/F-.1)*48000); y=w[:len(x)-i]; x[i:i+len(y)]+=y
        sf.write(D+'final.wav',x*min(1,.87/abs(x).max()),48000); print('peak',abs(x).max())
