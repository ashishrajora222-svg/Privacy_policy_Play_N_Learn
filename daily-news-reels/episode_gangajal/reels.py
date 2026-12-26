"""9:16 reels cut from the long video.  python3 reels.py info | audio <r> | still <r> <t..> | video <r>
Safe zone: nothing above y=144, nothing needed below y=1450 or in the right 180 px."""
import sys,os
_A=sys.argv[1:]; sys.argv=['x','none']; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
exec(open(HERE+'/final.py').read().replace("os.path.abspath(__file__)","'"+HERE+"/x'").split("if __name__=='__main__'")[0])
RO=S+'gj/reels/'; os.makedirs(RO,exist_ok=True); w9,h9=1080,1920; PT,PH=370,570; EC=3.6
A=lambda n,o=0:('ai',n*10+o)
# piece: (index, start or None, end or None, captions [(src time, text)], shots [(src time, spec)])
# spec: ('big',[items]) anchor large + box | ('card',[items]) | ('clip',src,ss,label) ; item (src time, style, text)
REELS={
1:{'name':'Reel1_Man_Ka_Mail','music':'eastern_thought','hook':('ख़ून का हिसाब','नहीं धुलेगा!'),'p':[
 (165,None,None,[(439.1,'*गंगाजल* से सड़कें धुल सकती हैं,'),(441.6,'मज़दूरों के *ख़ून* का *हिसाब*'),(443.4,'नहीं धुल सकता।')],[(439.1,('hook',))]),
 (0,None,None,[(21.6,'नहाये धोये क्या हुआ,'),(24.4,'जो *मन* *मैल* न जाए।')],[(21.6,('card',[(21.8,'W','नहाये धोये क्या हुआ,'),(24.4,'Y','जो मन मैल न जाए।'),(27.03,'W','मीन सदा जल में रहे,'),(28.9,'Y','धोये बास न जाए॥'),(29.4,'S','संत कबीर')]))]),
 (1,None,None,[(26.9,'मीन सदा *जल* में रहे,'),(28.9,'धोये *बास* न जाए॥')],[]),
 (5,None,None,[(44.6,'23 December 2026,'),(46.1,'West Bengal के *Asansol* के पास'),(49.4,'Niyamatpur की एक सड़क पर'),(51.4,'BJP के समर्थक *गंगाजल* छिड़क रहे थे।')],[(44.53,('card',[(44.7,'B','23 December 2026'),(47.6,'W','Asansol के पास'),(49.4,'Y','Niyamatpur')])),(50.9,('clip','gj',8,'Video साभार: News18 Bangla'))]),
 (6,None,None,[(55.1,'उस सड़क पर न कोई *गंदगी* फैली,'),(57.2,'न कोई *पूजा* होनी थी।')],[(55.06,('big',[(56.0,'R','न गंदगी'),(57.4,'R','न पूजा')]))]),
 (13,None,None,[(87.2,'और जवाब में *सत्ता* में बैठी'),(89.1,'BJP के *समर्थकों* ने')],[(87.19,('clip','gj',14.6,'Video साभार: News18 Bangla'))]),
 (14,None,None,[(91.3,'उस सड़क पर *गंगाजल* छिड़का')],[(91.28,('clip','gj',19.6,'Video साभार: News18 Bangla'))]),
 (15,None,None,[(93.5,'जहाँ से Rahul Gandhi गुज़रे थे')],[(93.45,('big',[(94.0,'B','जहाँ से Rahul Gandhi गुज़रे')]))]),
 (16,None,None,[(96.4,'और उसे सड़क का *शुद्धिकरण*'),(97.9,'नाम दिया गया।')],[(96.35,('big',[(97.2,'R','“शुद्धिकरण”')]))]),
 (170,None,None,[(471.1,'सड़क तो *गंगाजल* से धो ली,'),(473.4,'*मन* का *मैल* न धो पाए।')],[(471.07,('card',[(471.3,'W','सड़क तो गंगाजल से धो ली,'),(473.3,'Y','मन का मैल न धो पाए।'),(476.0,'W','जात पूछते रहे सभी की,'),(477.8,'Y','ख़ुद इंसान न हो पाए॥')]))]),
 (171,None,479.45,[(475.8,'*जात* पूछते रहे सभी की,'),(477.8,'ख़ुद *इंसान* न हो पाए॥')],[])]},
2:{'name':'Reel2_Chitthi','music':'black_thorns','hook':('“हत्या की गई है”','Rahul Gandhi'),'p':[
 ('h',None,None,[(0,'“...एक प्रकार से ये'),(1.6,'इन लोगों की *हत्या* की गई है”')],[(0,('say',))]),
 (18,None,112.95,[(107.0,'ये शब्द *उनके* हैं,'),(108.4,'मामले की *जाँच* चल रही है,'),(110.4,'और फ़ैसला *अदालत* को करना है।')],[(107.0,('big',[(107.3,'W','ये शब्द उनके हैं'),(108.8,'B','जाँच जारी है')]))]),
 (26,None,None,[(151.2,'उस वक़्त अंदर *61* मज़दूर थे।'),(154.1,'इस धमाके में *42*')],[(151.14,('clip','ai',13,'सांकेतिक दृश्य · AI'))]),
 (27,None,None,[(156.8,'मज़दूरों की *जान* जा चुकी है')],[(156.73,('clip','up',4.4,'सांकेतिक दृश्य · AI'))]),
 (35,None,None,[(197.2,'दूसरी बात *चेतावनी* की है')],[(197.19,('big',[(197.9,'R','चेतावनी मिली थी')]))]),
 (36,None,None,[(199.6,'धमाके से ठीक *दो* *दिन* पहले,'),(201.4,'*11* *December* को'),(202.8,'मज़दूर union ने ECL')],[(199.49,('clip','ai',30.5,'सांकेतिक दृश्य · AI'))]),
 (37,None,None,[(205.3,'और DGMS को *चिट्ठी* लिखी थी।'),(207.5,'DGMS वो सरकारी विभाग है,'),(209.7,'जो खदानों की *सुरक्षा* देखता है।')],[(205.21,('card',[(205.4,'B','DGMS'),(208.2,'W','सरकारी विभाग'),(210.0,'Y','खदानों की सुरक्षा')]))]),
 (38,None,None,[(212.0,'उस चिट्ठी में *ख़तरा* बताया गया था,'),(214.1,'*तुरंत* जाँच की माँग की गई थी।')],[(211.96,('big',[(212.9,'B','ख़तरा बताया गया'),(214.3,'R','तुरंत जाँच की माँग')]))]),
 (166,None,None,[(445.8,'सत्ता से हमारा *एक* ही *सवाल* है।')],[(445.7,('big',[(446.6,'B','सत्ता से एक सवाल')]))]),
 (167,None,None,[(448.5,'11 December की *चिट्ठी* पढ़कर')],[(448.42,('card',[(448.6,'B','11 December की चिट्ठी'),(451.4,'W','उसी दिन खदान रुकती,'),(454.6,'Y','तो मज़दूर घर होते?')]))]),
 (168,None,457.15,[(451.0,'अगर *उसी* *दिन* खदान'),(452.8,'रोक दी जाती,'),(454.1,'तो क्या वो मज़दूर आज'),(455.8,'*अपने* *घर* नहीं होते?')],[])]},
3:{'name':'Reel3_Ek_Gangajal_Do_Asar','music':'hovering_thoughts','hook':('एक ही गंगाजल','दो अलग असर!'),'p':[
 (94,None,None,[(74.1,'*गंगाजल* एक है,'),(75.5,'लेकिन असर *अलग-अलग* है।')],[(74.0,('hook',))]),
 (92,58.8,None,[(58.8,'*2021* में Uttar Pradesh के'),(60.8,'*Sambhal* में Samajwadi Party के'),(63.0,'एक युवा नेता ने भी'),(64.3,'Yogi Adityanath के दौरे के बाद'),(66.6,'*गंगाजल* छिड़का था')],[(58.8,('card',[(58.9,'B','2021, Sambhal (UP)'),(61.8,'W','SP के युवा नेता'),(66.7,'R','गंगाजल छिड़का')])),(63.9,('clip','ai',1,'सांकेतिक दृश्य · AI'))]),
 (93,None,None,[(69.7,'तब उन पर *मुक़दमा* हुआ'),(71.2,'और उन्हें *गिरफ़्तार* कर लिया गया।')],[(69.68,('big',[(70.4,'B','मुक़दमा'),(71.6,'R','और गिरफ़्तारी')]))]),
 (95,None,None,[(78.2,'अगर *विपक्ष* छिड़के,'),(79.6,'तो *FIR* बनती है।'),(81.3,'और अगर *सत्ता* के समर्थक छिड़क दें,'),(83.8,'तो उसे *शुद्धिकरण* कहते हैं।')],[(78.1,('duo',78.3,79.8,81.8,84.2))]),
 (74,None,None,[(458.6,'April 2025, Rajasthan का *Alwar*।'),(461.8,'Congress के *दलित* नेता Tikaram Jully'),(464.6,'राम मंदिर के एक कार्यक्रम में गए,'),(466.9,'वो विधानसभा में *विपक्ष* के नेता हैं।')],[(458.56,('card',[(458.7,'B','April 2025, Alwar'),(461.8,'W','Tikaram Jully'),(464.8,'Y','राम मंदिर गए')])),(464.6,('big',[(467.0,'B','विपक्ष के नेता')]))]),
 (75,None,None,[(469.5,'अगले मोड़ पर BJP नेता')],[(469.43,('card',[(469.6,'B','BJP नेता'),(472.0,'W','Gyandev Ahuja'),(473.4,'R','गंगाजल छिड़का')]))]),
 (76,None,None,[(472.0,'*Gyandev* *Ahuja* ने'),(473.3,'उसी मंदिर में *गंगाजल* छिड़क दिया।')],[]),
 (79,490.75,None,[(490.9,'हंगामा *बढ़ा*,'),(491.8,'तो BJP ने Ahuja को'),(493.1,'पहले *निलंबित* किया,'),(494.6,'और फिर पार्टी से *निकाल* दिया।')],[(490.75,('big',[(492.6,'W','पहले निलंबित'),(495.0,'R','फिर पार्टी से बाहर')]))]),
 (82,None,None,[(503.2,'तो जो Alwar में *ग़लत* था,'),(505.1,'वो Niyamatpur में *सही* कैसे हो गया?')],[(503.16,('duo2',503.4,505.2))])]},
4:{'name':'Reel4_1927_Se_2026','music':'surrender','hook':('जाति-जाति में','जाति हैं...'),'p':[
 (97,None,None,[(94.4,'*जाति-जाति* में जाति हैं,'),(96.6,'जो *केतन* के *पात*।')],[(94.36,('hook',))]),
 (98,None,None,[(98.6,'रैदास मनुष ना *जुड़* सके,'),(100.8,'जब तक *जाति* न *जात*॥')],[(98.54,('card',[(98.6,'W','रैदास मनुष ना जुड़ सके,'),(100.8,'Y','जब तक जाति न जात॥'),(101.6,'S','संत रैदास')]))]),
 (102,None,None,[(115.3,'*20* *March* *1927*,'),(117.5,'Maharashtra के *Mahad* में'),(119.3,'*Dr.* *Ambedkar* हज़ारों दलितों के साथ'),(122.0,'एक सार्वजनिक *तालाब* पर गए')],[(115.27,('card',[(115.5,'B','20 March 1927'),(117.8,'W','Mahad, Maharashtra'),(119.4,'Y','Dr. Ambedkar')])),(120.8,('clip','ai',41,'सांकेतिक दृश्य · AI'))]),
 (103,None,None,[(123.9,'और वहाँ का *पानी* पिया।')],[]),
 (104,None,None,[(125.6,'उस तालाब में *जानवर*'),(127.0,'पानी पी सकते थे,')],[(125.59,('big',[(126.6,'B','जानवर: हाँ'),(129.0,'R','दलित: नहीं')]))]),
 (105,None,None,[(128.7,'लेकिन *दलित* नहीं')],[]),
 (106,None,None,[(130.6,'उनके जाने के बाद ख़ुद को'),(132.3,'*ऊँची* *जाति* का मानने वालों ने'),(134.3,'उस तालाब का *शुद्धिकरण* करवाया')],[(130.57,('clip','ai',44.5,'सांकेतिक दृश्य · AI')),(134.3,('big',[(134.9,'R','तालाब का “शुद्धिकरण”')]))]),
 (162,None,None,[(413.6,'*1927* में तालाब का'),(415.9,'*शुद्धिकरण* हुआ था,')],[(413.58,('years',413.7,416.0,419.9,421.6,423.0,425.8))]),
 (163,None,None,[(418.4,'क्योंकि कुछ इंसानों ने'),(419.8,'वहाँ *पानी* पिया था।'),(421.2,'और *2026* में एक सड़क का *शुद्धिकरण*'),(424.2,'क्योंकि एक नेता वहाँ से'),(425.7,'*सवाल* पूछने गया था।')],[]),
 (164,None,None,[(428.7,'लगभग *सौ* *साल* में देश'),(430.3,'कहाँ से कहाँ पहुँच गया,'),(431.9,'लेकिन कुछ लोग आज भी'),(433.3,'उसी *तालाब* के *किनारे* खड़े हैं।')],[(428.5,('clip','ai',44,'सांकेतिक दृश्य · AI')),(432.8,('big',[(433.0,'R','उसी तालाब के किनारे')]))])]},
5:{'name':'Reel5_Soch_Purani','music':'future_ancient_now','hook':('रक्षा मंत्री ने छुआ','मूर्ति “अपवित्र”!'),'p':[
 (107,None,None,[(137.4,'*January* *1978*')],[(137.3,('hook',))]),
 (108,None,None,[(139.6,'देश के *रक्षा* *मंत्री*'),(140.9,'*Jagjivan* *Ram* ने'),(142.4,'Varanasi में एक *मूर्ति* का'),(144.1,'अनावरण किया।')],[(140.8,('card',[(140.9,'B','Jagjivan Ram'),(141.6,'W','रक्षा मंत्री'),(143.6,'Y','मूर्ति का अनावरण')]))]),
 (109,None,None,[(145.9,'वो *दलित* थे,'),(146.8,'उनकी बेटी *Meira* *Kumar* ने बताया')],[(145.8,('big',[(147.2,'B','बेटी Meira Kumar ने बताया')]))]),
 (110,None,None,[(149.6,'कि उनके जाने के बाद उस मूर्ति को'),(151.7,'*गंगाजल* से धो लिया गया।')],[(149.54,('clip','ai',51,'सांकेतिक दृश्य · AI'))]),
 (111,None,None,[(154.2,'जो आदमी पूरे *देश* की'),(155.6,'सीमाओं की *रक्षा* कर रहा था,')],[(154.12,('big',[(155.7,'B','देश की रक्षा की'),(159.3,'R','छूने से पत्थर अपवित्र')]))]),
 (112,None,None,[(158.1,'उसके *छूने* से एक पत्थर'),(159.8,'*अपवित्र* मान लिया गया।')],[]),
 (113,None,None,[(162.5,'1978 में *BJP* नहीं बनी थी')],[(162.44,('card',[(162.6,'W','1978: BJP नहीं थी'),(166.3,'Y','RSS तब भी था')]))]),
 (114,None,None,[(165.8,'लेकिन *RSS* तब भी था,')],[]),
 (115,None,None,[(168.8,'और तब मूर्ति *धोने* वालों को'),(171.0,'ख़बरों में *पुजारी* और'),(172.2,'*छात्र* बताया गया।')],[(168.67,('clip','ai',55,'सांकेतिक दृश्य · AI'))]),
 (116,None,None,[(174.0,'दो साल बाद, *1980* में')],[(173.82,('card',[(174.0,'B','1980: Janata Party'),(178.5,'W','RSS का सदस्य'),(181.0,'R','साथ नहीं रह सकता')]))]),
 (117,None,None,[(176.5,'*Janata* *Party* ने तय किया'),(178.4,'कि उसका कोई *सदस्य* साथ में')],[]),(118,None,None,[(180.9,'*RSS* का सदस्य'),(182.1,'नहीं रह सकता।')],[]),
 (119,None,None,[(183.6,'इसी *झगड़े* में'),(184.4,'जो *अलग* हुए,')],[(183.45,('big',[(184.0,'B','जो अलग हुए'),(186.2,'R','उन्होंने BJP बनाई')]))]),
 (120,None,None,[(185.8,'उन्होंने *BJP* बनाई।')],[]),
 (121,None,None,[(188.1,'आज उसी *BJP* के समर्थक'),(190.3,'गंगाजल वाली *वही* *रस्म*'),(192.1,'दोहरा रहे हैं।')],[(188.0,('clip','gj',19.6,'Video साभार: News18 Bangla')),(191.7,('big',[(191.8,'B','वही रस्म')]))]),
 (122,None,None,[(195.3,'यानी *सोच* पुरानी है,'),(197.0,'बस *मुखौटा* नया है।')],[(195.21,('card',[(195.5,'W','सोच पुरानी,'),(197.1,'R','मुखौटा नया')]))])]},
}

def build(n):
    seg=[];t=0;caps=[];sh=[]
    for i,a,b,cp,ss in REELS[n]['p']:
        if i=='h': o=CL['h']; q={'k':'c','a':o['ss'],'b':o['ss']+o['d'],'speed':1.0,'f':'police'}; base=o['ss']
        else:
            p=PP[i]; q={'k':'v','f':p['f'],'a':a or p['a'],'b':b or p['b'],'speed':p['speed'] if p['speed']==1.04 else min(1.15,max(1.10,p['speed']))}; base=0
        q['o']=t; q['d']=round((q['b']-q['a'])/q['speed']*F)/F; seg.append(q); m=lambda x:q['o']+max(0,x+base-q['a'])/q['speed']
        for j,(ct,tx) in enumerate(cp):
            c0=m(ct); c1=m(cp[j+1][0]) if j+1<len(cp) else q['o']+q['d']; ws=tx.split(); g=[ws[k:k+2] for k in range(0,len(ws),2)]
            if len(g)>1 and len(g[-1])==1 and len(' '.join(g[-2]+g[-1]))<17: k_=g.pop(); g[-1]=g[-1]+k_
            L=[len(' '.join(x)) for x in g]; u=c0
            for x,l in zip(g,L): e=u+(c1-c0)*l/sum(L); caps.append((u,e,x)); u=e
        for x in ss:
            sp_=x[1]; z=[sp_[0]]
            if sp_[0] in('card','big'): z.append([(m(y[0]) if y[0]<=q['b'] else ('late',y[0]),y[1],y[2]) for y in sp_[1]])
            elif sp_[0] in('duo','duo2','years'): z+=[(m(y) if y<=q['b'] else ('late',y)) for y in sp_[1:]]
            else: z+=list(sp_[1:])
            sh.append([m(x[0]) if x[0]+base>q['a']+.01 else q['o'],z])
        t+=q['d']
    def res(y):
        if not isinstance(y,tuple) or y[0]!='late': return y
        q=[q for q in seg if q['k']=='v' and q['a']-.6<=y[1]<=q['b']+.3][-1]; return q['o']+max(0,y[1]-q['a'])/q['speed']
    for x in sh:
        z=x[1]
        if z[0] in('card','big'): z[1]=[(res(y[0]),)+y[1:] for y in z[1]]
        elif z[0] in('duo','duo2','years'): z[1:]=[res(y) for y in z[1:]]
    for a,b in zip(sh,sh[1:]+[[t]]): a.append(b[0])
    return seg,caps,sh,t
B9=BG.crop((656,0,1264,1080)).resize((w9,h9),Image.LANCZOS).convert('RGBA')
LG=Image.open(R+'brand/logo.png').convert('RGBA').resize((92,92),Image.LANCZOS)
FD=Image.new('L',(w9,h9),0); ImageDraw.Draw(FD).rectangle((0,1450,w9,h9),fill=255)
for y in range(1290,1450): ImageDraw.Draw(FD).line((0,y,w9,y),fill=int(255*((y-1290)/160)**1.4))
DARK=Image.new('RGBA',(w9,h9),(6,10,18,255))
def person(im,f,big,z=1.0,dy=0):
    c,a=key(f); rows=np.where((a>.5).sum(1)>24)[0]; top=rows[0]; hd=a[top+20:top+150]; cx=(np.where((hd>.5).sum(0)>40)[0]).mean()
    pm=person.m.setdefault(big,[top,cx]); pm[0]+= (top-pm[0])*.05; pm[1]+=(cx-pm[1])*.05
    s=(1.52 if big else 1.02)*z; ty=560+dy if big else PT+PH+22
    M=np.float32([[s,0,w9/2-pm[1]*s],[0,s,ty-pm[0]*s]]); c=cv2.warpAffine(c,M,(w9,h9),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(a,M,(w9,h9),flags=cv2.INTER_LINEAR)
    c=cv2.addWeighted(c,1.3,cv2.GaussianBlur(c,(0,0),2),-.3,0); im.alpha_composite(Image.fromarray(np.dstack([c,(a*255).astype(np.uint8)]),'RGBA'))
person.m={}
def panel(im,col=(9,30,46)):
    P_=Image.new('RGBA',(w9,PH),(0,0,0,0)); ImageDraw.Draw(P_).rounded_rectangle((36,0,w9-36,PH-6),30,fill=col+(255,),outline=(255,210,31,255),width=4); im.alpha_composite(P_,(0,PT))
def pill(im,s,x,y,right=False):
    L=lab(s,30,'S',900); P_=Image.new('RGBA',(L.width-34,48),(0,0,0,165)); im.alpha_composite(P_,(x,y)); im.alpha_composite(L,(x+10,y-9))
def fr(n,t,seg,caps,sh,END9,cur,clp):
    im=B9.copy()
    if t>=END9:
        l=t-END9; g=Image.open(R+'brand/logo.png').convert('RGBA').resize((330,330),Image.LANCZOS); im.alpha_composite(g,(w9//2-165,330))
        C=lambda s,k,st,y,d: ctr(im,s,k,st,w9/2,y,940,ease((l-d)/.35))
        C('पूरा video देखने के लिए',88,'W',720,0); C('CockroachBiceps',124,'R',870,.25); C('channel देखें',104,'Y',1080,.5); C('संवाद से समाधान तक',52,'W',1260,.8); return im.convert('RGB')
    x=next(x for x in reversed(sh) if t>=x[0]-1e-6); k=x[1][0]; z=x[1]; big=k in('hook','big')
    if cur is not None: person(im,cur,big,1+.015*min(1,(t-x[0])/4),130 if k=='hook' else 0)
    im.paste(DARK,(0,0),FD)
    if k=='say':
        q=Image.fromarray(clp).convert('RGBA'); m=Image.new('L',q.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,q.width-1,q.height-1),30,fill=255); q.putalpha(m)
        ImageDraw.Draw(im).rounded_rectangle((92,PT-8,988,PT+908),36,fill=YEL); im.alpha_composite(q,(100,PT)); pill(im,'Video साभार: Rajasthan Patrika',120,PT+18)
        ctr(im,'Rahul Gandhi का आरोप',74,'R',w9/2,PT+775,840,1)
    elif k=='clip':
        im.paste(Image.fromarray(clp),(0,PT)); ImageDraw.Draw(im).rectangle((0,PT+PH-5,w9,PT+PH),fill=YEL); pill(im,z[3],28,PT+16)
    elif k=='card':
        panel(im); its=z[1]; hs=[150 if q[1] in 'RB' else 106 if q[1]!='S' else 62 for q in its]; y=PT+(PH-sum(hs))//2-8
        for q,h in zip(its,hs): ctr(im,q[2],{'S':42}.get(q[1],84),q[1],w9/2,y,900,ease((t-q[0])/.3)); y+=h
    elif k in('duo','duo2'):
        L_=('विपक्ष छिड़के','FIR','सत्ता के समर्थक','शुद्धिकरण') if k=='duo' else ('Alwar','ग़लत','Niyamatpur','सही कैसे?')
        tt=z[1:] if k=='duo' else (z[1],z[1]+.5,z[2],z[2]+.6)
        for j,(xx,c) in enumerate(((290,(24,84,102)),(790,(140,22,34)))):
            a=ease((t-tt[j*2])/.3)
            if a<=0: continue
            Q=Image.new('RGBA',(w9,h9),(0,0,0,0)); ImageDraw.Draw(Q).rounded_rectangle((xx-240,PT,xx+240,PT+PH-6),30,fill=c+(int(255*a),)); im.alpha_composite(Q)
            ctr(im,L_[j*2],70,'B',xx,PT+60,450,a); ctr(im,L_[j*2+1],130 if len(L_[j*2+1])<5 else 100,'W',xx,PT+270,450,ease((t-tt[j*2+1])/.3))
    elif k=='years':
        for j,(xx,c,yr,a1,a2) in enumerate(((290,(24,84,102),'1927','तालाब का','पानी पिया'),(790,(140,22,34),'2026','सड़क का','सवाल पूछा'))):
            a=ease((t-z[1+j*3])/.3)
            if a<=0: continue
            Q=Image.new('RGBA',(w9,h9),(0,0,0,0)); ImageDraw.Draw(Q).rounded_rectangle((xx-240,PT,xx+240,PT+PH-6),30,fill=c+(int(255*a),)); im.alpha_composite(Q)
            ctr(im,yr,110,'B',xx,PT+24,450,a); b=ease((t-z[2+j*3])/.3); ctr(im,a1,70,'W',xx,PT+215,450,b); ctr(im,'शुद्धिकरण',84,'W',xx,PT+300,450,b); ctr(im,a2,80,'Y',xx,PT+430,450,ease((t-z[3+j*3])/.3))
    elif k=='hook':
        h=REELS[n]['hook']; ctr(im,h[0],104,'W',w9/2,PT-30,960,1); ctr(im,h[1],104,'R',w9/2,PT+122,960,ease((t-.25)/.25))
    elif k=='big':
        its=[q for q in z[1] if t>=q[0]]
        if its: q=its[-1]; ctr(im,q[2],116,q[1],w9/2,PT+10,900,ease((t-q[0])/.3))
    im.alpha_composite(LG,(36,150)); im.alpha_composite(lab('CockroachBiceps',44,'W',500),(140,158))
    c=next((c for c in caps if c[0]<=t<c[1]),None)
    if c:
        ws=[(w.replace('*',''),YEL if '*' in w else WH) for w in c[2]]; nn=72; f=fnt(nn); d=ImageDraw.Draw(im); sp_=20; tw=sum(d.textlength(w,font=f) for w,_ in ws)+sp_*(len(ws)-1); X=w9/2-tw/2
        for w,col in ws: d.text((X,325),w,font=f,fill=col,anchor='ls',stroke_width=6,stroke_fill=(0,0,0)); X+=d.textlength(w,font=f)+sp_
    return im.convert('RGB')
def go(n,t0,N,sink):
    seg,caps,sh,E9=build(n); ar=cr=None; ai=cs=None; person.m={}
    for j in range(N):
        t=t0+j/F; cur=clp=None
        if t<E9-1e-6:
            i,p=next((i,p) for i,p in reversed(list(enumerate(seg))) if t+1e-6>=p['o']); x=next(x for x in reversed(sh) if t+1e-6>=x[0]); z=x[1]
            if p['k']=='v':
                if ai!=i:
                    if ar: ar.close()
                    ab=p['a']+(t-p['o'])*p['speed']; ar=Rd(['-ss',f'{ab:.4f}','-i',D+p['f']+'.mp4','-vf','transpose=2'],(720,1280)); ai=i
                cur=ar.to(int(round((p['a']+(t-p['o'])*p['speed']-ab)*F)))
            if z[0] in('clip','say'):
                if cs is not x:
                    if cr: cr.close()
                    cs=x; cb=t; o=t-x[0]
                    if z[0]=='clip': cr=Rd(['-ss',f'{z[2]+o:.3f}','-i',V+FN[z[1]]+'.mp4','-vf',f'fps=30,{CR[z[1]]},scale=-2:{PH}:flags=lanczos,crop={w9}:{PH-0}' if False else f'fps=30,{CR[z[1]]},scale={w9}:-2:flags=lanczos,crop={w9}:{PH}'],(PH,w9))
                    else: cr=Rd(['-ss',f'{p["a"]+o:.3f}','-i',V+'police.mp4','-vf','fps=30,crop=680:690:610:50,scale=880:-2:flags=lanczos,crop=880:890'],(890,880))
                clp=cr.to(int(round((t-cb)*F)))
        sink(fr(n,t,seg,caps,sh,E9,cur,clp),t)
    for r in(ar,cr):
        if r: r.close()
def aud9(n):
    import soundfile as sf
    seg,caps,sh,E9=build(n); T9=E9+EC; X=[]
    for p in seg:
        d=p['d']; o=RO+f'{n}_s.wav'; src_=V+'police.mp4' if p['k']=='c' else D+p['f']+'.gate.wav'; pre='highpass=f=90,volume=4.4dB,alimiter=limit=0.7:level=disabled,' if p['k']=='c' else f"atempo={p['speed']},"
        sp.run(['ffmpeg','-v','error','-y','-ss',str(p['a']),'-t',f"{p['b']-p['a']:.3f}",'-i',src_,'-vn','-af',pre+f'apad,atrim=0:{d:.4f},afade=t=in:d=0.012,afade=t=out:st={d-.02:.4f}:d=0.02','-ar','48000','-ac','1',o],check=True); X.append(sf.read(o,dtype='float32')[0])
    X=np.concatenate(X+[np.zeros(int(EC*48000),np.float32)]); sf.write(RO+f'{n}_v.wav',X,48000)
    ev=[('impact',.25,-20),('ding',E9+.15,-18)]; lw=-9
    for x in sh[1:]:
        if x[0]-lw>2.5: ev.append(('whoosh',x[0]-.1,-27)); lw=x[0]
        if x[1][0] in('card','big'): ev+=[('pop',q[0],-24) for q in x[1][1] if q[1] in 'RB']
    Y=np.zeros((len(X)+96000*3,2),np.float32)
    for nm,at_,g in ev:
        y=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',R+('episode_chinakuri/final/pop.wav' if nm=='pop' else f'brand/{nm}.wav'),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2); i=max(0,int(at_*48000)); y=y[:len(Y)-i]; Y[i:i+len(y)]+=y*10**(g/20)
    sf.write(RO+f'{n}_x.wav',Y,48000)
    sp.run(['ffmpeg','-v','error','-y','-i',RO+f'{n}_v.wav','-stream_loop','-1','-i',S+f"music/{REELS[n]['music']}.mp3",'-i',RO+f'{n}_x.wav','-filter_complex',f'[0:a]loudnorm=I=-15:TP=-2:LRA=8,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc];[1:a]atrim=0:{T9:.3f},loudnorm=I=-22:TP=-4,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st={T9-1.5:.3f}:d=1.5,volume=-7dB[m];[m][sc]sidechaincompress=threshold=0.015:ratio=5:attack=30:release=500[md];[v][md][2:a]amix=inputs=3:normalize=0:duration=first,atrim=0:{T9:.3f},alimiter=limit=0.84:level=disabled[o]','-map','[o]','-ar','48000',RO+f'{n}_mix.wav'],check=True)
m=_A[0]
if m=='info':
    for n in REELS:
        s_,c_,h_,e_=build(n); print(n,REELS[n]['name'],'END',round(e_,1),'total',round(e_+EC,1),'long shots',[(round(x[0],1),x[1][0],round(x[2]-x[0],1)) for x in h_ if x[2]-x[0]>6 or x[2]-x[0]<1.2])
elif m=='audio': aud9(int(_A[1]))
elif m=='still':
    n=int(_A[1]); e_=build(n)[3]
    for t in ([e_+2 if q=='end' else float(q) for q in _A[2:]] if _A[2]!='auto' else [x[0]+(x[2]-x[0])*.8 for x in build(n)[2]]+[e_+2]): go(n,round(t*F)/F,1,lambda im,t: im.resize((360,640),Image.LANCZOS).save(RO+f'st{n}_{t:05.2f}.jpg',quality=88))
elif m=='video':
    n=int(_A[1]); T9=build(n)[3]+EC; out=RO+f"CockroachBiceps_{REELS[n]['name']}_1080x1920.mp4"
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',RO+f'{n}_mix.wav','-c:v','libx264','-threads','1','-preset','veryfast','-crf','19','-maxrate','8M','-bufsize','16M','-g','60','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=sp.PIPE)
    go(n,0,round(T9*F),lambda im,t:e.stdin.write(im.tobytes())); e.stdin.close(); assert e.wait()==0; print(out)
