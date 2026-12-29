"""Puts the AI and original clips over the finished anchor parts (part00..15.mp4, 78 s each).
RAW=<dir> python3 insert.py list | still <out.jpg> | chunk <n> | sfx      Times are recording times, as in script_full.py."""
import sys; ARG2=sys.argv[1:]; sys.argv=['edit.py','none']
import os; H0=os.path.dirname(os.path.abspath(__file__)); __file__=H0+'/edit.py'; exec(open(__file__).read())
LV=R+'library/videos/'; N9=D+'../aiv/clips.mp4'; AI=D+'../ai/'; OR=D+'../aiv/'; EC='crop=1380:735:272:0'; G='crop=1670:940:0:0'; PL=78
# (from, to, kind ai|real, file, second, crop, credit, [(time, text, style, size)])
C=[
(18.8,23.35,'ai',N9,.4,G,'',[(21.0,'न सोता है','W',96),(22.5,'न छुट्टी माँगता है','W',96)]),
(75.8,79.4,'real',OR+'s1642.mp4',22.5,EC,'MeridianBrief26',[(76.0,'Europe का केंद्रीय बैंक','B',72),(77.6,'घर में नक़द रखिए','B',88)]),
(81.4,84.9,'real',OR+'hinton.mp4',274,'','60 Minutes',[(82.0,'AI के वैज्ञानिक की चेतावनी','B',80)]),
(175.9,181.3,'real',OR+'bom.mp4',49,'','NDTV Profit',[(177.0,'28 December तक 4 गिरफ़्तार','B',84)]),
(248.6,253.9,'ai',N9,7.5,G,'',[(250.3,'Crafty Falcon','B',110),(252.2,'यानी चालाक बाज़','W',72)]),
(398.1,404.6,'ai',N9,15.4,G,'',[(398.4,'AI: हज़ारों दरवाज़े, एक साथ','R',92)]),
(481.4,487.15,'ai',N9,41.4,'crop=1422:800:120:100','',[(482.2,'रात के 11 बजे','W',92),(485.7,'“माँ, मैं मुसीबत में हूँ”','B',88)]),
(1091.0,1096.2,'ai',LV+'edu_exam-hall-students_ai_01.mp4',0,'auto','',[(1093.0,'paper ही समय पर नहीं','R',84)]),
(1126.2,1130.2,'real',OR+'s1642.mp4',11,EC,'MeridianBrief26',[(1128.0,'Europe का केंद्रीय बैंक ECB','B',76)]),
(1363.2,1367.0,'real',OR+'s1629.mp4',20,'crop=1535:700:192:0','DWS News',[(1363.5,'Trump, Xi की मुलाक़ात','B',84)]),
(1456.8,1461.6,'real',OR+'modi.mp4',46,'','G20 South Africa 2025',[(1457.0,'PM Narendra Modi','B',84),(1458.0,'November 2025 · G20','B',60)]),
(2393.0,2397.3,'real',OR+'hinton.mp4',262,'','60 Minutes',[(2393.4,'Geoffrey Hinton','B',88),(2395.4,'AI के godfather · Nobel 2024','B',68)]),
(2429.9,2434.9,'real',OR+'hinton.mp4',161,'crop=720:506:300:250','60 Minutes',[(2430.4,'Yann LeCun','B',88),(2432.4,'AI के उतने ही बड़े नाम','B',68)]),
(1216.4,1222.6,'ai',N9,32.4,G,'',[(1217.2,'नानी का आटे का डिब्बा','B',92)]),
(2127.9,2132.9,'ai',LV+'business_rbi-building-flag_ai_01.mp4',0,'auto','',[(2128.4,'सरकार का पक्ष','B',80),(2129.6,'RBI, बैंकों के साथ सुरक्षा','W',72)]),
(2246.7,2250.4,'ai',AI+'village.mp4',0,'crop=1200:675:720:0','',[(2247.5,'जहाँ doctor नहीं, वहाँ पहला इशारा','B',72)]),
(3012.65,3024.6,'ai',N9,23.6,G,'',[(3014.0,'असल में: बेटे की आवाज़','R',92)]),
(3024.6,3029.3,'ai',N9,51.6,G,'',[(3025.0,'आग से रोटी भी','B',92),(3027.4,'आग से घर भी','R',92)]),
(3278.4,3282.1,'ai',N9,3.4,G,'',[]),
]
CL=[]
for a,b,k,f,ss,cr,nt,tx in C: CL.append(dict(f0=round(T(a)*F),f1=round(T(b)*F),k=k,f=f,ss=ss,cr=cr,nt=nt,tx=[(T(q[0])*F,)+q[1:] for q in tx]))
CL.sort(key=lambda c:c['f0']); XF=6
for i,c in enumerate(CL): c['hi']=i>0 and CL[i-1]['f1']==c['f0']; c['ho']=i+1<len(CL) and CL[i+1]['f0']==c['f1']
def frames(c,skip=0):
    n=c['f1']-c['f0']; blur='scale=480:270:force_original_aspect_ratio=increase,crop=480:270,gblur=14,scale=1920:1080,eq=brightness=-0.22:saturation=0.8'; crop='' if c['cr'] in('','auto') else c['cr']+','
    if c['k']=='ai':
        w,h=map(int,sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',c['f']],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
        vf=f'[0:v]fps=30,{crop}'+('scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,setsar=1' if w>h else f'split[a][b];[a]{blur}[x];[b]scale=-2:1080:flags=lanczos[y];[x][y]overlay=(W-w)/2:0')
    else: vf=f'[0:v]fps=30,{crop}split[a][b];[a]{blur}[x];[b]scale=1840:1000:force_original_aspect_ratio=decrease:flags=lanczos,unsharp=5:5:0.5,pad=iw+8:ih+8:4:4:white[y];[x][y]overlay=(W-w)/2:(H-h)/2'
    p=sp.Popen(['ffmpeg','-v','error','-ss',f"{c['ss']+skip/F:.3f}",'-i',c['f'],'-filter_complex',vf+',tpad=stop_mode=clone:stop_duration=3','-frames:v',str(n-skip),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24); N=1920*1080*3
    for j in range(skip,n):
        b=p.stdout.read(N); assert len(b)==N,(c['f'],j,n); yield np.frombuffer(b,np.uint8).reshape(1080,1920,3)
    p.stdout.close(); p.wait()
TAG=lambda c:'सांकेतिक दृश्य · AI' if c['k']=='ai' else 'Video साभार: '+c['nt']
def dress(im,c,g):
    im=Image.fromarray(im).convert('RGBA'); l=lab(TAG(c),32,'S',1100); l=l.crop(l.getbbox()); im.alpha_composite(Image.new('RGBA',(l.width+36,54),(0,0,0,160)),(1920-l.width-70,34)); im.alpha_composite(l,(1920-l.width-52,61-l.height//2)); y=1000
    for q in reversed(c['tx']): l=lab(q[1],q[3],q[2],1500); y-=l.height+6; put(im,l,80,y,ease((g-q[0])/F/.35))
    im.alpha_composite(LOGO,(1920-128,1080-128)); return np.asarray(im.convert('RGB'))
def chunk(n):
    a,b=n*PL*F,min((n+1)*PL*F,round(TOT*F)); out=D+f'ins{n:02d}.mp4'; N=1920*1080*3; gen=cur=None
    if not any(c['f0']<b and c['f1']>a for c in CL): print('no clip in',n); return
    r=sp.Popen(['ffmpeg','-v','error','-i',D+f'part{n:02d}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24)
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','8','-g','60','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=sp.PIPE)
    for g in range(a,b):
        x=r.stdout.read(N); assert len(x)==N,(n,g); c=next((c for c in CL if c['f0']<=g<c['f1']),None)
        if c:
            if c is not cur: cur=c; gen=frames(c,g-c['f0'])
            y=dress(next(gen),c,g); u=min(1,1 if c['hi'] else (g-c['f0']+1)/XF,1 if c['ho'] else (c['f1']-g)/XF); u=u*u*(3-2*u); x=(y if u>=1 else cv2.addWeighted(y,u,np.frombuffer(x,np.uint8).reshape(1080,1920,3),1-u,0)).tobytes()
        e.stdin.write(x)
    e.stdin.close(); assert e.wait()==0; r.kill(); os.replace(out+'.tmp.mp4',out)
m=ARG2[0]
if m=='list':
    for i,c in enumerate(CL): print(i,f"{c['f0']/F:.1f}-{c['f1']/F:.1f} {(c['f1']-c['f0'])/F:.1f}s part{c['f0']//(PL*F)}",c['k'],os.path.basename(c['f']),c['ss'],TAG(c),[(round((q[0]-c['f0'])/F,1),q[1]) for q in c['tx']])
    print('too close',[(p['f1']/F,q['f0']/F) for p,q in zip(CL,CL[1:]) if 0!=q['f0']-p['f1']<30])
    for c in CL:      # a card that starts under a clip or is cut by it
        for k in CARDS:
            a,b=T(k[0])*F,(T(k[1]) if k[1]<9000 else TOT)*F
            if a<c['f1'] and b>c['f0'] and (0<c['f0']-a<30 or 0<b-c['f1']<36): print('short card',round(a/F,1),round(b/F,1),'clip',round(c['f0']/F,1),round(c['f1']/F,1),k[2][0][3])
elif m=='still':
    from concurrent.futures import ThreadPoolExecutor
    def one(c):
        f=list(frames(c)); n=len(f); return np.hstack([cv2.resize(dress(f[i],c,c['f0']+i),(480,270),interpolation=cv2.INTER_AREA) for i in(8,n//2,n-8)])
    L=list(ThreadPoolExecutor(3).map(one,[CL[int(i)] for i in ARG2[2].split(',')] if len(ARG2)>2 else CL)); h=(len(L)+1)//2; L+=[L[0]*0]*(2*h-len(L)); Image.fromarray(np.hstack([np.vstack(L[:h]),np.vstack(L[h:])])).save(ARG2[1],quality=85)
elif m=='chunk': chunk(int(ARG2[1]))
elif m=='sfx':
    import soundfile as sf
    x,_=sf.read(D+'mix.wav',dtype='float32'); w=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',R+'brand/whoosh.wav','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2)*10**(-24/20)
    for c in CL: i=int((c['f0']/F-.1)*48000); y=w[:len(x)-i]; x[i:i+len(y)]+=y
    sf.write(D+'final.wav',x*min(1,.87/abs(x).max()),48000); print('peak',abs(x).max())
