"""9:16 Shorts from the long video.  RAW=<dir> python3 shorts.py info | still <r> <out.jpg> | audio <r> | part <r> <k> <n>
Safe zone: nothing above y=144, nothing needed below y=1450 or in the right 180 px.  *word* = yellow in the caption."""
import sys,os; _A=sys.argv[1:]; sys.argv=['insert.py','none']; H1=os.path.dirname(os.path.abspath(__file__)); __file__=H1+'/insert.py'
exec(open(__file__).read().rsplit("if __name__=='__main__'",1)[0])
WD=json.load(open(H1+'/seg_words.json')); RO=D+'../shorts/'; os.makedirs(RO,exist_ok=True)
w9,h9,PT,PH,EC=1080,1920,370,570,3.6
six=lambda o:('ai',FT+'ai6.mp4',o); asn=lambda o:('ai',ASN,o); kar=lambda o:('real',KR[0],o,'crop=950:502:496:20','Video साभार: UP Tak')
# (segment, caption, [(share of the segment 0..1, picture)])
R9={
1:dict(name='Short1_Do_Tareekh',hook=('आरक्षण की तारीख़ है,','जाति की कब?'),p=[
(10,'इस देश से *जाति* किस दिन *हटेगी?*',[(0,('hook',))]),
(3,'24 December 2026 को Lucknow के एक *ब्राह्मण* *सम्मेलन* में',[(0,('card',[(0,'B','24 December 2026'),(.45,'W','Lucknow'),(.6,'Y','ब्राह्मण सम्मेलन')]))]),
(4,'BJP के पूर्व विधायक *Udaybhan* *Karwariya* ने कहा',[(0,kar(39.3))]),
(5,'कि आज़ादी के *सौ* *साल* पूरे होने तक देश को *आरक्षण* *मुक्त* हो जाना चाहिए।',[(0,('card',[(.1,'B','2047 तक'),(.55,'R','आरक्षण मुक्त देश')]))]),
(6,'उनकी दलील थी कि जब *Article* *370* हट सकता है,',[(0,('big',[(.1,'S','उनकी दलील'),(.45,'B','370 हट सकता है')]))]),
(7,'तो *आरक्षण* क्यों नहीं?',[(0,('big',[(0,'R','तो आरक्षण क्यों नहीं?')]))]),
('say','',[]),
(8,'बात तो *ठीक* है!',[(0,('big',[(0,'W','बात तो ठीक है!')]))]),
(9,'आपने *एक* *तारीख़* बता दी, तो लगे हाथ *दूसरी* *तारीख़* भी बता दीजिए।',[(0,('card',[(.1,'W','एक तारीख़: 2047'),(.55,'B','दूसरी तारीख़: ?')]))]),
(11,'ना हो पंडित, ना हो ठाकुर, ना यादव, ना जाटव, ना बनिया, ना हो कुर्मी।',[(0,('caste',))]),
(12,'हो तो सिर्फ़ *हिंदुस्तानी!*',[(0,('big',[(.2,'B','सिर्फ़ हिंदुस्तानी')]))]),
(13,'है किसी पार्टी में *दम?*',[(0,('big',[(0,'R','है किसी पार्टी में दम?')]))])]),
2:dict(name='Short2_Police_Wali_Baraat',hook=('शादी में बैंड-बाजा नहीं,','police का पहरा!'),p=[
(52,'*सोचिए,*',[(0,('hook',))]),
(53,'शादी के दिन जहाँ आदमी को *बैंड-बाजे* की व्यवस्था करनी चाहिए थी,',[]),
(54,'उसे *थाने* के चक्कर लगाने पड़ रहे हैं।',[(0,('big',[(.1,'R','थाने के चक्कर!')]))]),
(48,'इसी *December* की बात है।',[(0,('card',[(0,'B','December 2026'),(1.0,'W','Malya गाँव'),(1.6,'Y','Ujjain, Madhya Pradesh')]))]),
(49,'Madhya Pradesh के *Ujjain* ज़िले में *Malya* नाम का एक गाँव है।',[]),
(50,'वहाँ *दलित* परिवार ने *आरोप* लगाया कि कुछ प्रभावशाली लोगों ने दूल्हे को *घोड़ी* पर चढ़ने से *मना* कर दिया।',[(0,('card',[(.1,'S','दलित परिवार का आरोप'),(.6,'W','दूल्हे को घोड़ी'),(.8,'R','चढ़ने से रोका')]))]),
(51,'परिवार ने *police* से मदद माँगी, फिर police के *पहरे* में उसकी *बारात* निकाली गई।',[(0,asn(71.0))]),
(55,'*सरकारी* आँकड़े इससे भी भारी हैं।',[(0,('big',[(.1,'B','सरकारी आँकड़े')]))]),
(56,'2024 में दलितों पर अपराध के *55,698* मामले दर्ज हुए हैं,',[(0,('card',[(0,'S','2024 · दलितों पर अपराध'),(.45,'R','55,698 मामले'),(1.05,'Y','हर दिन 150 से ज़्यादा')]))]),
(57,'यानी *हर* *दिन* क़रीब 150 से ज़्यादा।',[]),
(58,'और सबसे ज़्यादा, *14,642* मामले, अकेले *Uttar* *Pradesh* में दर्ज हुए हैं।',[(0,('card',[(.05,'S','सबसे ज़्यादा'),(.25,'R','14,642 मामले'),(.55,'B','Uttar Pradesh')]))]),
(59,'*बाबाजी* के राज में,',[(0,('big',[(0,'W','बाबाजी के राज में'),(1.65,'R','सब बँटा हुआ है!')]))]),
(60,'जहाँ “कटोगे और बटोगे” चल रहा है, वहाँ *सब* *बँटा* हुआ है।',[])]),
3:dict(name='Short3_Subah_Adhyadesh',hook=('BJP समेत सब पार्टियों को','खुली चुनौती!'),p=[
(84,'तो हमारी *चुनौती* सुन लीजिए।',[(0,('hook',))]),
(85,'जब *नोट* रातों-रात बंद हो सकते हैं, जब *370* हट सकता है, तो सरकार *अध्यादेश* ले आए',[(0,('card',[(.05,'W','नोट रातों-रात बंद'),(.4,'W','370 भी हट गई'),(.75,'B','अध्यादेश ले आओ')]))]),
(86,'कि देश में अब कोई *जाति* नहीं होगी।',[(0,('big',[(.2,'R','अब कोई जाति नहीं!')]))]),
(87,'पर ज़रा उस दिन की सोचिए: *सुबह* अध्यादेश आया और *दोपहर* तक पार्टियों के दफ़्तर में *मातम* हो गया।',[(0,('big',[(.35,'B','सुबह: अध्यादेश')])),(.58,six(8.4))]),
(88,'ticket किस *आधार* पर बाँटें?',[(0,('card',[(.1,'W','ticket किस आधार पर?'),(1.1,'W','मंत्री किस आधार पर?')]))]),
(89,'*मंत्री* किस आधार पर बनाएँ?',[]),
(90,'बेचारों को पहली बार उम्मीदवार का *काम* देखना पड़ेगा!',[(0,('big',[(.45,'R','काम देखना पड़ेगा!')]))]),
(129,'सम्मेलन करना है तो *बेरोज़गार* *सम्मेलन* कीजिए ना!',[(0,six(40.4))]),
(130,'उसमें *हर* *जाति* का आदमी मिल जाएगा।',[(0,('big',[(.1,'B','हर जाति का आदमी मिलेगा')]))])]),
4:dict(name='Short4_Sirf_10_Saal',hook=('“आरक्षण सिर्फ़ 10 साल','के लिए था?”'),p=[
(38,'आपने ये बात ज़रूर सुनी होगी कि आरक्षण तो सिर्फ़ *दस* *साल* के लिए था।',[(0,('hook',))]),
(39,'वो *आधी* हक़ीक़त और *आधा* फ़साना है।',[(0,('big',[(.1,'B','आधी हक़ीक़त'),(.55,'R','आधा फ़साना')]))]),
(40,'संविधान में दस साल की सीमा *लोकसभा* और *विधानसभा* की आरक्षित सीटों के लिए थी।',[(0,('card',[(.05,'S','10 साल की सीमा थी'),(.35,'W','लोकसभा, विधानसभा'),(.7,'B','आरक्षित सीटों की')]))]),
(41,'*संसद* उसे बार-बार बढ़ाती रही है और वो भी सीमा *25* *January* *2030* तक है अब।',[(0,('card',[(.05,'W','संसद बढ़ाती रही'),(.5,'S','अभी की सीमा'),(.6,'B','25 January 2030')]))]),
(42,'*नौकरी* और *पढ़ाई* के आरक्षण पर संविधान में कोई *आख़िरी* *तारीख़* नहीं लिखी है।',[(0,('card',[(.05,'W','नौकरी और पढ़ाई'),(.6,'R','कोई आख़िरी तारीख़ नहीं')]))]),
(43,'एक और बात, जो *मंच* पर याद दिलानी चाहिए थी:',[(0,kar(17.3))]),
(44,'January 2019 में *Modi* सरकार ने ख़ुद *10%* का एक नया आरक्षण दिया था।',[(0,('card',[(0,'S','January 2019'),(.25,'W','Modi सरकार का नया आरक्षण'),(.55,'R','10%')]))]),
(45,'वो सामान्य वर्ग के ग़रीबों के लिए है, यानी उसमें *ग़रीब* *ब्राह्मण* भी आते हैं।',[(0,('big',[(.55,'B','ग़रीब ब्राह्मण भी शामिल')]))]),
(46,'तो Karwariya साहब, *2047* में वो *10%* भी जाएगा?',[(0,('card',[(.05,'W','Karwariya साहब,'),(.4,'R','ये 10% भी जाएगा?')]))]),
(47,'या *सफ़ाई* सिर्फ़ दूसरों के *घर* की होनी है?',[(0,('big',[(.2,'R','या सफ़ाई दूसरों की?')]))])]),
}
def cues(i,txt,q):      # caption pieces at the time the words are really spoken
    ws=txt.split(); W_=WD.get(str(i)) or [[q['a'],q['b'],'x']]; tot=sum(len(w[2]) for w in W_); X=[0];Y=[max(q['a'],W_[0][0])]
    for w in W_: X.append(X[-1]+len(w[2])/tot); Y.append(min(q['b'],w[1]))
    L=[len(w.replace('*','')) for w in ws]; s=sum(L); g=[];k=0
    while k<len(ws):
        n=2 if k+1<len(ws) and L[k]+L[k+1]<=17 else 1
        if n==2 and k+3==len(ws) and L[k]+L[k+1]+L[k+2]<=15: n=3
        g.append((k,k+n)); k+=n
    at_=lambda f:float(np.interp(f,X,Y)); return [(at_(sum(L[:a])/s),at_(sum(L[:b])/s),ws[a:b]) for a,b in g]
def build(n):
    seg=[];caps=[];sh=[];t=0
    for i,tx,ss in R9[n]['p']:
        if i=='say': seg.append(dict(i=-1,o=t,d=HN/F,a=SAY[0],b=SAY[1],v=1.0)); sh.append([t,('say',)]); caps+=[(t+(u-SAY[0]),t+(v-SAY[0]),w.split()) for u,v,w in [(17.27,17.72,'हम धारा'),(17.72,18.95,'*370* को'),(18.95,19.52,'कश्मीर से'),(19.52,20.95,'हटा सकते हैं,'),(21.06,21.66,'लेकिन क्या'),(21.66,22.3,'भारत से'),(22.3,22.98,'*आरक्षण* को'),(22.98,24.16,'नहीं *हटा* सकते?')]]; t+=HN/F; continue
        p=SEG[i]; v=min(1.15,1.10+max(0,p['v']-1)*.42); d=round((p['b']-p['a'])/v*F)/F; q=dict(i=i,o=t,d=d,a=p['a'],b=p['b'],v=v); seg.append(q); m=lambda x:t+(x-p['a'])/v
        C_=cues(i,tx,q); caps+=[(m(a) if j else t,m(C_[j+1][0]) if j+1<len(C_) else t+d,w) for j,(a,b,w) in enumerate(C_)]
        for f,z in ss:
            t0=t+f*d; z=list(z)
            if z[0] in('card','big'): z[1]=[(t+u*d,c,s) for u,c,s in z[1]]
            sh.append([t0,z])
        t+=d
    for a,b in zip(sh,sh[1:]+[[t]]): a.append(b[0])
    return seg,caps,sh,t
B9=BG.convert('RGBA').crop((656,0,1264,1080)).resize((w9,h9),Image.LANCZOS); DK=np.array([6,10,18],np.float32)
_y=np.clip((np.arange(h9)-1290)/160,0,1)**1.4; FD9=_y[:,None,None].astype(np.float32); B9a=np.asarray(B9.convert('RGB')).astype(np.float32)
def ctr(im,s,n,st,cx,y,mw,a): L=lab(s,n,st,mw); put(im,L,cx-(L.width-(8 if st in BOX else 56))/2,y,a)
def pill(im,s,x,y): L=lab(s,30,'S',900); Q_=Image.new('RGBA',(L.width-34,48),(0,0,0,165)); im.alpha_composite(Q_,(x,y)); im.alpha_composite(L,(x+10,y-9))
LG=Image.open(R+'brand/logo.png').convert('RGBA'); LGs=LG.resize((92,92),Image.LANCZOS); LGb=LG.resize((330,330),Image.LANCZOS); LGt=lab('CockroachBiceps',44,'W',500)
HP={}
def person(f,big,zz,dy):
    c,a=key(f); a=tidy(a); c=look(c); rows=np.where((a>.5).sum(1)>40)[0]; top=rows[0]; hd=a[top+20:top+220]; cx=np.where((hd>.5).sum(0)>60)[0]; cx=cx.mean() if len(cx) else 1160
    pm=HP.setdefault('p',[top,cx]); pm[0]+=(top-pm[0])*.08; pm[1]+=(cx-pm[1])*.06
    s=(1.18 if big else .84)*zz; ty=602+dy if big else PT+PH+18; M=np.float32([[s,0,w9/2-pm[1]*s],[0,s,ty-pm[0]*s]])
    c=cv2.warpAffine(c,M,(w9,h9),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); a=cv2.warpAffine(a.astype(np.float32),M,(w9,h9),flags=cv2.INTER_LINEAR)[...,None]; return B9a*(1-a)+c*a
def fr(n,t,x,caps,E9,cur,clp):
    if t>=E9:
        im=B9.copy(); l=t-E9; im.alpha_composite(LGb,(w9//2-165,330)); C=lambda s,k,st,y,d:ctr(im,s,k,st,w9/2,y,940,ease((l-d)/.35))
        C('पूरा video देखने के लिए',88,'W',720,0); C('CockroachBiceps',124,'R',870,.25); C('channel देखें',104,'B',1080,.5); C('संवाद से समाधान तक',52,'W',1260,.8); return im.convert('RGB')
    k=x[1][0]; z=x[1]; big=k in('hook','big','caste'); base=person(cur,big,1+.012*min(1,(t-x[0])/4),(105 if k in('hook','caste') else 0)) if cur is not None else B9a
    im=Image.fromarray((base*(1-FD9)+DK*FD9).clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im)
    if k=='say':
        d.rounded_rectangle((92,PT-8,988,PT+768),36,fill=YEL); q=Image.fromarray(clp).convert('RGBA'); m=Image.new('L',q.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,q.width-1,q.height-1),30,fill=255); q.putalpha(m); im.alpha_composite(q,(100,PT)); pill(im,'Video साभार: UP Tak',120,PT+18)
        ctr(im,'Udaybhan Karwariya',84,'R',w9/2,PT+800,880,1); ctr(im,'BJP के पूर्व विधायक',52,'S',w9/2,PT+945,880,1)
    elif k in('ai','real'):
        im.paste(Image.fromarray(clp),(0,PT)); ImageDraw.Draw(im).rectangle((0,PT+PH-5,w9,PT+PH),fill=YEL); pill(im,'सांकेतिक दृश्य · AI' if k=='ai' else z[4],28,PT+16)
    elif k=='card':
        d.rounded_rectangle((36,PT,w9-36,PT+PH-6),30,fill=(34,16,58),outline=(255,210,31),width=4); its=z[1]; hs=[156 if q[1] in 'RB' else 118 if q[1]!='S' else 70 for q in its]; y=PT+(PH-sum(hs))//2-6
        for q,h in zip(its,hs): ctr(im,q[2],{'S':48}.get(q[1],92),q[1],w9/2,y,900,ease((t-q[0])/.3)); y+=h
    elif k=='hook':
        h=R9[n]['hook']; ctr(im,h[0],104,'W',w9/2,PT-20,960,1); ctr(im,h[1],108,'R',w9/2,PT+126,960,ease((t-.2)/.25))
    elif k=='caste':
        W5=[w[0] for w in WD['11']]; nm=['पंडित','ठाकुर','यादव','जाटव','बनिया','कुर्मी']; q=next(s for s in x[3] if s['i']==11)
        for i,(s,nn) in enumerate(zip([69.4,70.6,71.65,72.15,72.65,73.1],nm)):
            tt=q['o']+(s-q['a'])/q['v']; xx=250+(i%3)*290; yy=PT+(i//3)*150; L=lab(nn,92,'W',400); put(im,L,xx-(L.width-56)/2,yy,ease((t-tt)/.25)); c=ease((t-tt-.22)/.2)
            if c>0: ww=L.width-30; d.line((xx-ww/2,yy+92,xx-ww/2+ww*c,yy+76),fill=RED,width=12)
    elif k=='big':
        its=[q for q in z[1] if t>=q[0]]
        if its: q=its[-1]; ctr(im,q[2],{'S':64}.get(q[1],112),q[1],w9/2,PT+10,900,ease((t-q[0])/.3))
    im.alpha_composite(LGs,(36,150)); im.alpha_composite(LGt,(140,158)); c=next((c for c in caps if c[0]<=t<c[1]),None)
    if c:
        ws=[(w.replace('*',''),YEL if '*' in w else WH) for w in c[2]]; nn=74; d=ImageDraw.Draw(im)
        while True:
            f=fnt(nn); tw=sum(d.textlength(w,font=f) for w,_ in ws)+20*(len(ws)-1)
            if tw<900: break
            nn-=4
        X_=w9/2-tw/2
        for w,col in ws: d.text((X_,325),w,font=f,fill=col,anchor='ls',stroke_width=6,stroke_fill=(0,0,0)); X_+=d.textlength(w,font=f)+20
    return im.convert('RGB')
def go(n,ts,sink):      # ts: frame numbers
    seg,caps,sh,E9=build(n); rd=None; rx=None
    for x in sh: x.append(seg)
    for g in ts:
        t=g/F+1e-6; cur=clp=x=None
        if t<E9:
            i=max(j for j,q in enumerate(seg) if t>=q['o']-1e-5); q=seg[i]; l=min(int(round((t-q['o'])*F)),round(q['d']*F)-1); x=[*next(x for x in reversed(sh) if t>=x[0]-1e-5)]; J=4; Ln=round(q['d']*F); fs=lambda s,l_:shot(s['a']+l_/F*s['v'])
            if q['i']>=0:
                if HP.get('i') not in(q['i'],q['i']-1) or HP.get('g',g-1)!=g-1: HP.pop('p',None)
                HP['i']=q['i']; HP['g']=g
                cur=fs(q,l); nx=seg[i+1] if i+1<len(seg) else None; pv=seg[i-1] if i else None
                if nx and nx['i']==q['i']+1 and abs(nx['a']-q['b'])>.02 and l>=Ln-J: cur=morph(cur,fs(nx,0),(l-(Ln-J)+.5)/(2*J))
                elif pv and pv['i']==q['i']-1 and abs(q['a']-pv['b'])>.02 and l<J: cur=morph(fs(pv,round(pv['d']*F)-1),cur,(l+J+.5)/(2*J))
            z=x[1]
            if z[0] in('ai','real','say'):
                sz=(PH,w9) if z[0]!='say' else (762,880); k_=int(round((t-x[0])*F))
                if rx!=x[0] or rd is None or rd[1]!=k_:
                    if rd: rd[0].kill()
                    f_,ss,vf=(KR[0],SAY[0],KR[1]+',scale=880:762:flags=lanczos,unsharp=5:5:0.5') if z[0]=='say' else (z[1],z[2],('crop=1670:940:0:0' if z[0]=='ai' else z[3])+f',scale={w9}:{PH}:force_original_aspect_ratio=increase:flags=lanczos,crop={w9}:{PH}')
                    rd=[sp.Popen(['ffmpeg','-v','quiet','-ss',f'{ss+k_/F:.3f}','-i',f_,'-vf','fps=30,'+vf+',tpad=stop_mode=clone:stop_duration=5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<23),k_]; rx=x[0]
                clp=np.frombuffer(rd[0].stdout.read(sz[0]*sz[1]*3),np.uint8).reshape(sz+(3,)); rd[1]+=1
        sink(fr(n,t,x,caps,E9,cur,clp),t)
    if rd: rd[0].kill()
def aud(n):
    import soundfile as sf
    seg,caps,sh,E9=build(n); T9=E9+EC; X_=[]; A_={z:sf.read(D+z+'.gate.wav',dtype='float32')[0] for z in 'AB'}; lv=lambda q:np.sqrt((q[np.abs(q)>.02]**2).mean()); ref=lv(A_['B'][48000*30:48000*90])
    for q in seg:
        if q['i']<0: r=sp.run(['ffmpeg','-v','error','-ss',str(q['a']),'-t',str(q['d']+.05),'-i',KR[0],'-vn','-af','highpass=f=90','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout; y=np.frombuffer(r,np.float32).copy(); y=(y*ref/lv(y)).clip(-.95,.95)
        else:
            zz,a=('A',q['a']-1000) if q['a']>=1000 else ('B',q['a']); r=sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f"atempo={q['v']}",'-f','f32le','-'],input=A_[zz][int(a*48000):int((a+q['b']-q['a'])*48000)].tobytes(),capture_output=True).stdout; y=np.frombuffer(r,np.float32).copy()
        N=round(q['d']*48000); y=np.pad(y[:N],(0,max(0,N-len(y)))); y[:480]*=np.linspace(0,1,480); y[-480:]*=np.linspace(1,0,480); X_.append(y)
    X_=np.concatenate(X_+[np.zeros(int(EC*48000),np.float32)]); sf.write(RO+f'{n}_v.wav',X_,48000); ev=[('impact',.2,-20),('ding',E9+.15,-18)]; lw=0
    for x in sh[1:]:
        if x[0]-lw>2.5: ev.append(('whoosh',x[0]-.1,-27)); lw=x[0]
        if x[1][0] in('card','big'): ev+=[('pop',q[0],-24) for q in x[1][1] if q[1] in 'RB']
    Y=np.zeros((len(X_)+200000,2),np.float32)
    for nm,a,g in ev:
        y=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',R+('episode_chinakuri/final/pop.wav' if nm=='pop' else f'brand/{nm}.wav'),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2); i=max(0,int(a*48000)); y=y[:len(Y)-i]; Y[i:i+len(y)]+=y*10**(g/20)
    sf.write(RO+f'{n}_x.wav',Y,48000)
    sp.run(['ffmpeg','-v','error','-y','-i',RO+f'{n}_v.wav','-stream_loop','-1','-i',R+'brand/music.mp3','-i',RO+f'{n}_x.wav','-filter_complex',f'[0:a]loudnorm=I=-15:TP=-1.5:LRA=8,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc];[1:a]atrim=0:{T9:.3f},volume=-19dB,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st={T9-1.5:.3f}:d=1.5[m];[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=500[md];[v][md][2:a]amix=inputs=3:normalize=0:duration=first,atrim=0:{T9:.3f},alimiter=limit=0.84:level=disabled[o]','-map','[o]','-ar','48000',RO+f'{n}_mix.wav'],check=True)
m=_A[0]
if m=='info':
    for n in R9:
        s,c,h,e=build(n); print(n,R9[n]['name'],'total',round(e+EC,1),'speeds',round(min(q['v'] for q in s if q['i']>=0),3),round(max(q['v'] for q in s),3)); print('  shots',[(round(x[0],1),x[1][0],round(x[2]-x[0],1)) for x in h if not 1.2<=x[2]-x[0]<=6.5]); print('  fast captions',[(round(a,1),round(b-a,2),' '.join(w)) for a,b,w in c if b-a<.22])
elif m=='still':
    n=int(_A[1]); s,c,h,e=build(n); G_=[round((x[0]+(x[2]-x[0])*f)*F) for x in h for f in(.85,)]+[round((e+2)*F)]; O=[]; go(n,G_,lambda im,t:O.append(np.asarray(im.resize((324,576),Image.LANCZOS)))); O+=[O[0]*0]*(-len(O)%7); Image.fromarray(np.vstack([np.hstack(O[i:i+7]) for i in range(0,len(O),7)])).save(_A[2],quality=88)
elif m=='audio': aud(int(_A[1]))
elif m=='part':
    n,k,N=map(int,_A[1:4]); T9=round((build(n)[3]+EC)*F); per=math.ceil(T9/N); g=range(k*per,min(T9,(k+1)*per)); o=RO+f'{n}_{k:02d}.mp4'
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-g','60','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=sp.PIPE); go(n,g,lambda im,t:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(o+'.tmp.mp4',o)
