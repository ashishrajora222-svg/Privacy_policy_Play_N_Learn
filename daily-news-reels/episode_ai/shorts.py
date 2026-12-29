"""Four 9:16 Shorts from the long AI video: same recording, engine and layout as the reel of 28 December.
RAW=<dir> python3 shorts.py <1-4> plan | audio | still <out.jpg> | clips <out.jpg> | part <k> <of>     Times are recording times (script_full.py)."""
import os,sys,json
HS=os.path.dirname(os.path.abspath(__file__)); A8=sys.argv[1:]; NR=int(A8[0]); sys.path.insert(0,HS)
END=[(3349,3353.9)]
R8={
1:dict(name='Short1_92_Crore',keep=[(154.7,181),(218.3,236)]+END,
caps='''154.75~163.7~सरकारी बैंक *Bank* *of* *Maharashtra* से 14 से 17 December के बीच *92* *करोड़* *54* *लाख* रुपये निकल गए।
165.57~173.8~*1,113* *बार* पैसा भेजा गया, *57* अलग-अलग बैंकों के खातों में।
175.95~180.7~28 December तक police *4* *लोगों* को *गिरफ़्तार* कर चुकी है।
218.42~220.84~अब एक बात बहुत *ध्यान* *से* सुनिएगा।
221.4~225.96~Bank of Maharashtra की चोरी *AI* ने ही की है,
228.86~230.85~ये police ने अब तक *नहीं* *कहा* है।
231.2~235.95~ये सारे हमले *एक* ही गिरोह के हैं, इसका भी कोई *सबूत* सामने नहीं आया है।
3349.0~3353.8~आप देख रहे थे *CockroachBiceps,* संवाद से *समाधान* तक।''',
shots='''154.7 hook|154.7 W 112 4 दिन, 1,113 बार,~154.95 R 116 ₹92.54 करोड़ ग़ायब!
158.13 card|158.2 S 48 14 से 17 December 2026~158.5 W 88 Bank of Maharashtra~160.6 R 120 ₹92.54 करोड़
165.57 card|165.6 B 112 1,113 बार transfer~170.6 W 92 57 बैंकों के खाते
175.95 big|177.8 B 108 4 गिरफ़्तार
218.42 big|219.2 B 108 ध्यान से सुनिए
221.4 big|223.6 W 108 चोरी AI ने की?
228.86 card|229.0 S 48 अब तक~229.3 R 96 police ने नहीं कहा~231.6 W 84 एक ही गिरोह?~234.2 R 88 कोई सबूत नहीं
3349 plain|''',
clips=[(169.67,175.95,'N9',15.4,'crop=1100:940:285:0,','',170.6,'B',88,'57 बैंकों के खाते'),(175.95,180.75,'bom',49,'crop=ih*1.05:ih,','NDTV Profit',177.8,'B',96,'4 गिरफ़्तार')],
imp=[160.6,229.3]),
2:dict(name='Short2_Raat_11_Baje',keep=[(481.4,491),(3125.6,3153.6),(3181,3186.3),(3191.7,3227.3)]+END,
caps='''481.5~487.12~सोचिए, रात के *11* *बजे* phone बजे और आपके बेटे की *आवाज़* कहे: “माँ, मैं *मुसीबत* में हूँ।”
487.85~490.7~कौन सी *माँ* उस वक़्त आवाज़ की *जाँच* करेगी?
3125.68~3129.42~और अब आपके *घर* के लिए *चार* *क़दम।*
3132.44~3135.65~एक: परिवार का एक *गुप्त* *शब्द* तय कीजिए।
3136.23~3139.83~मुसीबत का phone आए, तो पहले वो *शब्द* *पूछिए।*
3140.55~3145.98~जैसे phone *OTP* पूछता है, वो code word आपके लिए *OTP* का काम करेगा।
3148.08~3153.45~दो: phone *काटिए,* और उसी इंसान के *पुराने* *number* पर ख़ुद call कीजिए।
3181.6~3185.2~तीसरा: *OTP,* *PIN* और screen share *किसी* *को* *नहीं।*
3191.79~3198.82~चार: पैसा कट जाए, तो तुरंत बैंक को और *1930* पर dial करके बताएँ।
3199.68~3205.84~*1930* सरकार का वो number है, जहाँ online पैसे की *ठगी* की शिकायत होती है।
3206.75~3212.07~Call का कोई *पैसा* नहीं लगता। आपकी शिकायत वहाँ से *बैंकों* तक पहुँचती है,
3215.78~3219.64~ताकि पैसा *ठग* के हाथ लगने से पहले *रोका* जा सके।
3219.94~3223.03~इसलिए *शर्म* या सोच-विचार में समय मत *गँवाइए।*
3224.44~3227.22~Fraud पता चलते ही *फ़ौरन* call कीजिए।
3349.0~3353.8~आप देख रहे थे *CockroachBiceps,* संवाद से *समाधान* तक।''',
shots='''481.4 plain|
487.85 hook|487.9 W 108 आवाज़ बेटे की,~488.2 R 112 पर बेटा नहीं!
3125.68 big|3127.3 B 104 घर के 4 क़दम
3132.44 card|3132.5 S 52 क़दम 1~3133.6 B 112 गुप्त शब्द~3137.2 W 84 phone आए, तो पहले पूछिए
3140.55 big|3143.6 B 100 आपके घर का OTP
3148.08 card|3148.1 S 52 क़दम 2~3148.7 R 104 phone काटिए~3151.3 B 88 पुराने number पर ख़ुद call
3181.6 card|3181.7 S 52 क़दम 3~3182.6 W 96 OTP · PIN · Screen share~3184.3 R 104 किसी को नहीं
3191.79 card|3191.8 S 52 क़दम 4 · पैसा कट जाए तो~3195.6 R 190 1930
3206.75 card|3206.8 W 104 Call मुफ़्त है~3211 B 100 शिकायत बैंकों तक
3215.78 big|3218.9 B 104 पैसा रुक सकता है
3219.94 big|3222.2 R 108 समय मत गँवाइए
3224.44 card|3224.5 W 84 ठगी होते ही फ़ौरन~3226.2 R 150 1930
3349 plain|''',
clips=[(481.4,487.3,'N9',41.4,'crop=940:800:361:100,','',481.45,'R',92,'रात 11 बजे बेटे का phone!'),(3136.23,3139.9,'N9',23.9,'crop=1100:940:285:0,','',3136.9,'B',92,'पहले वो शब्द पूछिए')],
imp=[488.2,3195.6,3226.2]),
3:dict(name='Short3_Ghar_Mein_Cash',keep=[(1125,1134),(1146.5,1158),(1185,1195),(1201,1225.3)]+END,
caps='''1125.08~1128.02~*21* *December* को Europe के केंद्रीय बैंक
1128.39~1133.71~*ECB* ने लोगों को सलाह दी कि घर में ज़रूरत भर की *नक़दी* रखिए।
1146.94~1155.11~वजह ये थी कि इस साल वहाँ के बैंकों ने *90* *cyber* घटनाएँ notice कीं,
1155.74~1157.22~पिछले साल से *दोगुनी।*
1185.07~1189.48~उन्होंने ये भी कहा कि पैसा *ग़ायब* होने का डर रखने की ज़रूरत *नहीं,*
1190.31~1194.61~लेकिन *रुकावट* और *देरी* के लिए हमेशा तैयार रहें।
1201.18~1206.84~ज़रा सोचिए, *2016* में हमारे यहाँ रातों-रात *नोट* *बंद* हो गए,
1207.62~1209.91~और कहा गया: *cashless* बनो।
1210.99~1215.52~*10* *साल* बाद दुनिया के अमीर देश कह रहे हैं: घर में अब *cash* रखो!
1216.34~1221.59~हमारी *नानी-दादी* तो ये काम *आटे* के डिब्बे में पहले से कर रही थीं,
1222.01~1224.15~बिना किसी *केंद्रीय* *बैंक* की सलाह के।
3349.0~3353.8~आप देख रहे थे *CockroachBiceps,* संवाद से *समाधान* तक।''',
shots='''1125 hook|1125 W 112 Europe का बैंक बोला:~1125.25 R 116 घर में cash रखो!
1128.39 card|1128.5 S 48 Europe का केंद्रीय बैंक ECB~1131.2 B 104 घर में नक़द रखिए
1146.94 card|1147.0 S 48 इस साल, Europe के बैंक~1150.4 R 120 90 cyber घटनाएँ~1155.8 W 92 पिछले साल से दोगुनी
1185.07 card|1185.1 S 48 Anneli Tuominen, ECB~1186.8 B 84 पैसा ग़ायब होने का डर नहीं~1190.5 W 84 रुकावट, देरी की तैयारी
1201.18 card|1203.2 W 96 2016: नोट बंद~1208.3 B 96 “cashless बनो”
1210.99 card|1211.1 S 52 10 साल बाद~1212.2 W 88 अमीर देश~1213.8 R 112 “cash रखो”
1216.34 big|1218.3 B 100 नानी सही थीं!
3349 plain|''',
clips=[(1128.39,1132.6,'s1642',11,'crop=800:735:800:0,','MeridianBrief26',1129.2,'B',92,'ECB की सलाह'),(1216.34,1221.7,'N9',32.4,'crop=1100:940:285:0,','',1218.3,'B',92,'नानी का आटे का डिब्बा')],
imp=[1150.4,1213.8]),
4:dict(name='Short4_Kya_Khatam',keep=[(2384,2387),(2392,2424),(2427.9,2456.5),(2486,2496.6)]+END,
caps='''2384.15~2386.81~क्या *AI* इंसानों को *ख़त्म* कर देगा?
2393.18~2397.18~*Geoffrey* *Hinton* को AI का *godfather* कहा जाता है।
2397.91~2401.24~*2024* में उन्हें *Nobel* पुरस्कार मिला था।
2401.61~2404.48~उसी साल December में उन्होंने *BBC* से कहा
2405.08~2412.01~कि अगले *30* *साल* में AI से इंसानों के ख़त्म होने की *आशंका* *10* से *20* *प्रतिशत* है।
2413.24~2416.67~ये किसी प्रयोग का नतीजा नहीं है, ये उनका *अनुमान* है।
2417.44~2423.5~लेकिन जिसने मशीन की *नींव* रखी हो, अगर वो ही *डर* जाए, तो बात सुनने लायक़ है।
2428.22~2429.53~अब *दूसरी* *आवाज़* सुनिए।
2430.15~2434.85~*Yann* *LeCun,* ये भी AI की दुनिया के उतने ही बड़े *सितारे* हैं।
2436.07~2441.02~उनका कहना है कि इंसानों के ख़त्म होने की उन्हें *ज़रा* *भी* चिंता नहीं है,
2441.7~2444.01~और ये बातें *डर* फैलाने वाली हैं।
2445.3~2448.69~यानी जिन्होंने AI बनाया, वो ख़ुद *एकमत* *नहीं* हैं।
2449.31~2456.2~और हमारे *family* *group* में एक *चाचा* को पूरा *यक़ीन* है कि AI एक दिन ख़त्म ही कर देगा।
2486.13~2490.45~इसलिए हमारा जवाब सीधा है: क़यामत *कल* *सुबह* तो नहीं आ रही,
2491.17~2493.13~पर *ख़तरा* ज़्यादा दूर भी नहीं।
2493.56~2496.34~वो आपके *phone* तक तो पहुँच ही चुका है।
3349.0~3353.8~आप देख रहे थे *CockroachBiceps,* संवाद से *समाधान* तक।''',
shots='''2384 hook|2384 W 112 क्या AI इंसानों को~2384.3 R 120 ख़त्म कर देगा?
2392 card|2392.1 W 104 Geoffrey Hinton~2394.4 B 84 AI के godfather~2399.4 S 50 Nobel पुरस्कार 2024
2401.61 card|2402.5 S 48 Hinton, December 2024~2405.2 W 84 30 साल में ख़त्म होने की आशंका~2409.9 R 150 10-20%
2413.24 big|2415.7 B 104 सिर्फ़ अनुमान है
2417.44 big|2420.0 R 104 बनाने वाला ही डरा!
2428.22 card|2428.4 S 48 दूसरी आवाज़~2430.2 W 104 Yann LeCun~2439.2 B 92 ज़रा भी चिंता नहीं
2441.7 big|2442.6 W 100 “डर फैलाने वाली बातें”
2445.3 big|2447.7 R 104 ख़ुद एकमत नहीं
2449.31 big|2451 B 104 चाचा को यक़ीन है!
2486.13 card|2488.2 B 104 क़यामत कल नहीं~2493.9 R 104 ख़तरा phone तक
3349 plain|''',
clips=[(2392.95,2397.4,'hinton',262,'crop=ih*1.15:ih,','60 Minutes',2393.3,'B',92,'Geoffrey Hinton'),(2430.1,2434.95,'hinton',161,'crop=560:506:300:250,','60 Minutes',2430.5,'B',96,'Yann LeCun')],
imp=[2384.3,2409.9])}
RR=R8[NR]
def _keep():
    from script_full import P0; o=[]
    for a,b in RR['keep']:
        q=[p for p in P0 if a-.02<=p[0] and p[1]<=b+.15]; assert q,(a,b)
        for i,p in enumerate(q):
            v=1.05 if p[2]<=1 else round(1.10+min(1,max(0,(p[2]-1.03)/.09))*.05,3); g=p[3]*.62 if p[3] else 0
            o.append([p[0],p[1],v,max(.4,min(.5,g)) if i==len(q)-1 else (0 if not p[3] else min(.42,max(.18,g)))]+list(p[4:]))
    return [tuple(x) for x in o]
_f0=HS+'/../daily/2026-12-28_adivasi_reel/reel.py'; r9=open(_f0).read()
def rep(a,b):
    global r9; assert a in r9,a; r9=r9.replace(a,b)
rep("exec(open(HERE+'/reel_script.py').read())","")
rep("from cuts import build as _build","P8=_keep(); sys.modules.pop('script_full',None)")
rep("m9.P0=_build(KEEP,dict(E=0),RAW9,1.10,1.15,.2)","m9.P0=P8")
rep('''.replace("FL='BDCA'","FL='E'")''',''); rep("'plan_ad.json'",f"'plan_s{NR}.json'"); rep("'vo_ad.wav'",f"'vo_s{NR}.wav'"); rep("'mix_ad.wav'",f"'mix_s{NR}.wav'")
rep("ALL=[w for g in json.load(open(D+'E_0.json')) for w in g['w']]","ALL=json.load(open(HS+'/short_words.json'))")
rep("HP=headx()","HPS=heads(); HP=HPS[int(SEG[0]['a']//1000)]")
def heads():      # one steady head position for each recording used
    o={}
    for n in {int(p['a']//1000) for p in SEG}: q=[k for k in K if k//30000==n]; o[n]=np.median([head(pic(k)) for k in q[::max(1,len(q)//24)]],0)
    return o
rep("f=shot(src(p,l))","f=shot(src(p,l)); globals()['HP']=HPS[int(p['a']//1000)]")
rep("[('CockroachBiceps',124,'R',790,.1),('Follow कीजिए',104,'B',1010,.35),('संवाद से समाधान तक',56,'W',1200,.6)]","[('पूरा video देखने के लिए',84,'W',760,0),('CockroachBiceps',124,'R',890,.2),('channel देखें',104,'B',1100,.4),('संवाद से समाधान तक',56,'W',1280,.6)]")
FIX=[]; EV=[('impact',t,-20) for t in RR['imp']]; CAPS=[(float(a),float(b),c) for a,b,c in (l.split('~') for l in RR['caps'].split('\n'))]; SHOTS=[]
for l in RR['shots'].split('\n'):
    h,r=l.split('|'); a,k=h.split(); SHOTS.append((float(a),k,[(float(p[0]),p[1],int(p[2]),p[3]) for p in (q.split(' ',3) for q in r.split('~') if q)]))
EV+=[('whoosh',a,-26) for a,k,_ in SHOTS[1:] if k=='card']
sys.argv=['reel.py','plan' if A8[1]=='plan' else 'none']; __file__=_f0; exec(r9.rsplit("m=A9[0]",1)[0])
# clips: the reel's own framing and dressing
_i=open(HS+'/../daily/2026-12-28_adivasi_reel/insert.py').read(); FN=dict(N9='clips',bom='bom',s1642='s1642',hinton='hinton')
C=[(a,b,'real',D+f'../aiv/{FN[f]}.mp4',ss,cr,nt,tt,st,n,x) for a,b,f,ss,cr,nt,tt,st,n,x in RR['clips']]
_i=_i[_i.index('CL=sorted'):_i.index('def run(n)')].replace("'सांकेतिक दृश्य · AI' if c['k']=='ai'","'सांकेतिक दृश्य · AI' if not c['nt']"); exec(_i)
def film(js,sink):
    st=dict(c=None,g=None)
    def put_(im,t):
        g=int(t*F); c=next((c for c in CL if c['f0']<=g<c['f1']),None)
        if c:
            if c is not st['c']: st['c']=c; st['g']=frames(c,g-c['f0'])
            y=dress(next(st['g']),c,g); u=min(1,1 if c['hi'] or not c['f0'] else (g-c['f0']+1)/XF,1 if c['ho'] else (c['f1']-g)/XF); u=u*u*(3-2*u); im=Image.fromarray(y if u>=1 else cv2.addWeighted(y,u,np.asarray(im),1-u,0))
        sink(im,t)
    go(js,put_)
m=A8[1]; OUT=D+f'../ai_shorts/'; os.makedirs(OUT,exist_ok=True)
if m=='plan':
    print(NR,'total',round(TOT,2),'speeds',min(p['v'] for p in SEG),max(p['v'] for p in SEG),'joins',len(JO)); print(' shots',[(round(x[0],1),x[1],round(x[3]-x[0],1)) for x in S9 if not 1.2<=x[3]-x[0]<=8]); print(' late',[(r[3]) for x in S9 for r in x[2] if not x[0]-.05<=r[0]<x[3]-.4]); print(' fast caps',[(round(a,1),round(b-a,2),' '.join(w)) for a,b,w in C9 if b-a<.22]); print(' clips',[(round(c['f0']/F,1),round(c['f1']/F,1)) for c in CL])
elif m=='audio':
    audio(); import soundfile as sf
    x,_=sf.read(D+f'mix_s{NR}.wav',dtype='float32'); w=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',R+'brand/whoosh.wav','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2)*10**(-24/20)
    for c in CL: i=max(0,int((c['f0']/F-.1)*48000)); y=w[:len(x)-i]; x[i:i+len(y)]+=y
    sf.write(OUT+f'{NR}.wav',x*min(1,.87/abs(x).max()),48000); print(NR,'peak',abs(x).max(),len(x)/48000)
elif m=='still':
    G=[round((x[0]+(x[3]-x[0])*.85)*F) for x in S9]+[round((E9+2)*F)]; O=[]; go(G,lambda im,t:O.append(np.asarray(im.resize((270,480),Image.LANCZOS))))
    for c in CL: f=list(frames(c)); n=len(f); O+=[cv2.resize(dress(f[i],c,c['f0']+i),(270,480),interpolation=cv2.INTER_AREA) for i in(9,n-8)]
    O+=[O[0]*0]*(-len(O)%9); Image.fromarray(np.vstack([np.hstack(O[i:i+9]) for i in range(0,len(O),9)])).save(A8[2],quality=88)
elif m=='part':
    k,n=int(A8[2]),int(A8[3]); T9=round(TOT*F); per=-(-T9//n); o=OUT+f'{NR}_{k}.mp4'
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-g','60','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=sp.PIPE); film(range(k*per,min(T9,(k+1)*per)),lambda im,t:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; os.replace(o+'.tmp.mp4',o)
