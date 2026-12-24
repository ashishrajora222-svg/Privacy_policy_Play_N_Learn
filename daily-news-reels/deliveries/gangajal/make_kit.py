"""Gangajal kit in the common format (tools/upload_kit.py) -> page/index.html"""
import os,sys,shutil
P=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,P+'../../tools')
import upload_kit as U
SIGN='Cockroach Biceps · संवाद से समाधान तक'
DISC='यह video 23-24 December 2026 तक की रिपोर्टों पर आधारित है। मौतों की संख्या बदल सकती है और मामले की जाँच चल रही है। “हत्या” शब्द Rahul Gandhi का है, ये उनका आरोप है; कानूनी फ़ैसला अदालत करेगी। BJP के स्थानीय नेता Subhankar Deogharia ने कहा है कि सड़क पर गंगाजल का कार्यक्रम पार्टी ने नहीं कराया। “सांकेतिक · AI” लिखे दृश्य AI से बने हैं।'
CRED='🎥 Video साभार: News18 Bangla, Rajasthan Patrika, हिन्दुस्तान, Indian National Congress\n📷 तस्वीरें: Rahul Gandhi (Wikimedia Commons, GODL-India), Dr. Ambedkar (Wikimedia Commons)'
SRC='''📚 स्रोत
Rahul Gandhi का बयान: https://theprint.in/india/rahul-alleges-criminal-negligence-behind-chinakuri-mine-blast-seeks-probe-punishment-for-guilty/3134409/
सड़क पर गंगाजल: https://www.deccanherald.com/india/west-bengal/wb-rahul-bjp-gangaajal-4265088
Union की चिट्ठी: https://thefederal.com/category/states/east/west-bengal/ground-report-who-failed-chinakuri-miners-a-trail-of-ignored-alerts-raises-questions-266437
DGMS के ख़ाली पद: https://business-standard.com/amp/opinion/editorial/chinakuri-mine-deaths-expose-gaps-in-safety-oversight-and-accountability-126121601566_1.html
NHRC के notice: https://www.siasat.com/bengal-mine-blast-nhrc-sends-notices-bjp-purifies-rahuls-route-3606887/
Kannauj 2024: https://www.siasat.com/bjp-workers-purify-kannauj-temple-after-puja-by-akhilesh-yadav-3023127/
Alwar 2025: https://www.deccanherald.com/india/rajasthan/temple-purification-row-bjp-expels-ex-rajasthan-mla-gyan-dev-ahuja-from-party-3513232
Haldwani 2026: https://www.outlookindia.com/national/kharge-alleges-shuddhikaran-after-haldwani-rally-nadda-condemns-incident-rejects-bjp-links
Haridwar 2016: https://www.tribuneindia.com/news/archive/features/cong-workers-clean-shah-s-rally-venue-with-ganga-jal-257780
Sambhal 2021: https://www.india.com/uttar-pradesh/sp-workers-purify-places-visited-by-up-cm-yogi-adityanath-with-gangajal-booked-4975984/
Mahad 1927: https://main.sci.gov.in/AMB/mahadsatyagraha.php
Jagjivan Ram: https://janataweekly.org/articles/why-after-80-years-polluting-touch-of-a-dalit-still-needs-purifying
गंगा की सफ़ाई: https://www.thequint.com/news/india/river-ganga-will-be-completely-clean-by-march-2020-nitin-gadkari'''
CH='''0:00 Kabir का दोहा और Asansol की सड़क
1:30 आज के चार सवाल
1:48 सवाल 1: Rahul Gandhi ने मौतों को हत्या क्यों कहा?
2:38 चेतावनी की चिट्ठी, 11 December
3:41 काफ़िला रोका गया
4:55 सवाल 2: सड़क पर गंगाजल क्यों छिड़का गया?
6:06 सवाल 3: ये राजनीति कितनी पुरानी है?
6:30 Alwar, Haldwani, Haridwar और Sambhal
8:49 1927, Mahad: Dr. Ambedkar और तालाब
9:09 1978: Jagjivan Ram और मूर्ति
10:37 संविधान का अनुच्छेद 17
10:58 गंगा का सरकारी हिसाब
11:30 सवाल 4: असल सफ़ाई किस चीज़ की हो?
13:03 1927 से 2026 तक
13:48 आख़िरी शेर'''
TAGS='rahul gandhi asansol, rahul gandhi gangajal, asansol gangajal, gangajal shuddhikaran, chinakuri mine blast, chinakuri coal mine, asansol mine blast, niyamatpur, kulti, rahul gandhi news, bjp gangajal, ecl, dgms, mahad satyagraha, dr ambedkar, jagjivan ram, article 17, untouchability in india, alwar temple gangajal, haldwani kharge rally, राहुल गांधी, गंगाजल शुद्धिकरण, hindi news explainer, cockroach biceps'
V=dict(id='v1',name='पूरा video · गंगाजल और 42 मौतें',fmt='16:9, 14:09 · thumbnail 01_Video_16x9_A.jpg',when='Unlisted में copyright check साफ़ आने के बाद, शाम 7–9 बजे',why='ख़बर 23 December की है, जितनी जल्दी जाए उतना अच्छा',
 note='दूसरे title (Test & Compare के लिए): (1) सड़क गंगाजल से धो दी, मन का मैल? | Rahul Gandhi के जाते ही “शुद्धिकरण” (2) 1927 में तालाब, 2026 में सड़क: “शुद्धिकरण” की राजनीति का पूरा सच',
 yt=[['Title','“हादसा नहीं, हत्या है”: Rahul Gandhi | फिर सड़क गंगाजल से क्यों धोई गई? | Asansol'],
 ['Description',f'''Rahul Gandhi Asansol के पास Chinakuri खदान धमाके में मारे गए मज़दूरों के परिवारों से मिलने गए। उनके जाते ही BJP समर्थकों ने Niyamatpur की सड़क पर गंगाजल छिड़का और इसे “शुद्धिकरण” कहा।

42 मज़दूरों की मौत पर सवाल पूछने से सड़क अपवित्र कैसे हो गई? इस video में चार सवालों के जवाब, सबूतों के साथ।

⏱️ Chapters
{CH}

आपकी राय: ये आस्था है या छुआछूत? Comment में ज़रूर लिखिए 👇

{DISC}

{CRED}

{SRC}

{SIGN} | Editor: Ashish Rajora
#RahulGandhi #Asansol #Gangajal #Chinakuri #HindiNews #CockroachBiceps'''],
 ['Tags',TAGS],
 ['Pinned comment','सड़क तो गंगाजल से धो ली, मन का मैल न धो पाए।\nजात पूछते रहे सभी की, ख़ुद इंसान न हो पाए॥\n\nआपकी नज़र में ये आस्था है या छुआछूत? 👇\n\nVideo साभार: News18 Bangla, Rajasthan Patrika, हिन्दुस्तान, Indian National Congress (सभी स्रोत description में)']],
 fb=[['Title','“हादसा नहीं, हत्या है”: Rahul Gandhi | फिर सड़क गंगाजल से क्यों धोई गई?'],
 ['Description',f'''Rahul Gandhi मज़दूरों के परिवारों से मिलने Asansol गए। उनके जाते ही BJP समर्थकों ने सड़क पर गंगाजल छिड़ककर उसे “शुद्धिकरण” कहा। 1927 के Mahad तालाब से 2026 की इस सड़क तक, इस राजनीति की पूरी कहानी।

ये आस्था है या छुआछूत? Comment में लिखिए 👇

{DISC}

{CRED}

{SIGN}'''],['Hashtags','#RahulGandhi #Asansol #Gangajal #Chinakuri #HindiNews #CockroachBiceps']],
 ig=[['Caption','सड़क तो गंगाजल से धो ली, मन का मैल न धो पाए।\n\nRahul Gandhi मज़दूरों के परिवारों से मिलने Asansol गए। उनके जाते ही BJP समर्थकों ने सड़क पर गंगाजल छिड़का और इसे “शुद्धिकरण” कहा।\n\nपूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।\n\nये आस्था है या छुआछूत? Comment में लिखिए 👇\n\nVideo साभार: News18 Bangla, Rajasthan Patrika, हिन्दुस्तान, Indian National Congress'],['Hashtags','#rahulgandhi #asansol #gangajal #chinakuri #ambedkar #hindinews #indianpolitics #cockroachbiceps']])
RT='rahul gandhi, asansol, gangajal, shuddhikaran, chinakuri mine blast, hindi news, shorts, cockroach biceps'
def reel(n,name,cover,when,why,title,body,q,cr,extra):
    f=f'Video साभार: {cr}\n' if cr else ''
    note='“सांकेतिक · AI” लिखे दृश्य AI से बने हैं।'
    return dict(id=f'r{n}',name=f'Reel {n} · {name}',fmt=f'9:16 · cover {cover}',when=when,why=why,
     yt=[['Title',title+' #Shorts'],['Description',f'{body}\n\nपूरा video: [पूरे video का YouTube link]\n\n{q} 👇\n\n{f}{note}\n{SIGN}\n#RahulGandhi #Asansol #Gangajal #HindiNews #Shorts'],['Tags',RT+', '+extra],['Pinned comment',f'{q} 👇\nपूरा video CockroachBiceps channel पर देखें।']],
     fb=[['Title',title],['Description',f'{body}\n\nपूरा video देखने के लिए CockroachBiceps channel देखें।\n\n{q} 👇\n\n{f}{note}'],['Hashtags','#RahulGandhi #Asansol #Gangajal #HindiNews #CockroachBiceps']],
     ig=[['Caption',f'{body}\n\nपूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।\n\n{q} 👇\n\n{f}{note}'.strip()],['Hashtags','#rahulgandhi #asansol #gangajal #hindinews #indianpolitics #reelsindia #cockroachbiceps']])
R=[reel(1,'सड़क धुल जाएगी, हिसाब नहीं','03_Reel1_9x16.jpg','पूरा video आने के 2–3 घंटे बाद','सबसे सीधा hook और हमारा शेर; लोगों को पूरे video तक लाएगी','Rahul Gandhi सवाल पूछने आए, BJP समर्थकों ने सड़क गंगाजल से धो दी!','गंगाजल से सड़क धुल सकती है, मज़दूरों के ख़ून का हिसाब नहीं। Rahul Gandhi परिवारों से मिलकर निकले और BJP समर्थकों ने Asansol के पास उसी सड़क का “शुद्धिकरण” कर दिया।','सवाल पूछने से सड़क अपवित्र होती है क्या?','News18 Bangla','kabir ke dohe'),
 reel(2,'चिट्ठी आई थी, फिर भी 42 मौतें','04_Reel2_9x16.jpg','अगले दिन सुबह 9–10 बजे','Rahul Gandhi का बयान और चिट्ठी, दोनों सबूत के साथ','11 December को चिट्ठी, 13 को धमाका: Rahul Gandhi ने कहा “हत्या की गई है”','11 December को union ने ख़तरे की चिट्ठी लिखी। 13 December को Chinakuri खदान में धमाका हुआ और 42 मज़दूरों की जान गई। Rahul Gandhi का आरोप है कि ये हादसा नहीं, हत्या है। मामले की जाँच चल रही है।','चिट्ठी के बाद खदान क्यों नहीं रोकी गई?','Rajasthan Patrika','dgms, ecl, coal mine india'),
 reel(3,'एक गंगाजल, दो असर','05_Reel3_9x16.jpg','अगले दिन शाम 7–8 बजे','तुलना साफ़ है, share सबसे ज़्यादा हो सकती है','विपक्ष गंगाजल छिड़के तो FIR, सत्ता के समर्थक छिड़कें तो “शुद्धिकरण”!','2021 में Sambhal में SP के युवा नेता ने गंगाजल छिड़का, तो मुक़दमा और गिरफ़्तारी हुई। Asansol में BJP समर्थकों ने छिड़का, तो उसे “शुद्धिकरण” कहा गया। गंगाजल एक ही है, असर अलग-अलग।','क़ानून सबके लिए एक जैसा है क्या?','','sambhal, alwar temple, tikaram jully'),
 reel(4,'1927 का तालाब, 2026 की सड़क','06_Reel4_9x16.jpg','दो दिन बाद सुबह 9–10 बजे','Dr. Ambedkar और Raidas का दोहा; इतिहास पसंद करने वाले दर्शक','1927: पानी पिया, तालाब का “शुद्धिकरण” | 2026: सवाल पूछा, सड़क का “शुद्धिकरण”','20 March 1927 को Dr. Ambedkar हज़ारों दलितों के साथ Mahad के तालाब पर गए और पानी पिया। उसके बाद तालाब का “शुद्धिकरण” कराया गया। 2026 में सवाल पूछने पर सड़क का “शुद्धिकरण” हुआ।','सौ साल में हम कितना बदले?','','mahad satyagraha, dr ambedkar, sant raidas'),
 reel(5,'सोच पुरानी, मुखौटा नया','07_Reel5_9x16.jpg','दो दिन बाद शाम 7–8 बजे','सबसे तीखी reel, इसलिए सबसे आख़िर में','जिसने देश की रक्षा की, उसके छूने से मूर्ति “अपवित्र”? | सोच पुरानी, मुखौटा नया','January 1978 में रक्षा मंत्री Jagjivan Ram ने Varanasi में एक मूर्ति का अनावरण किया। उनकी बेटी Meira Kumar ने बताया कि उनके जाने के बाद मूर्ति को गंगाजल से धोया गया। ख़बरों में धोने वालों को पुजारी और छात्र बताया गया। 2026 में वही रस्म एक सड़क पर दिखी।','क्या सोच बदली है, या सिर्फ़ मुखौटा?','News18 Bangla','jagjivan ram, meira kumar, rss, bjp')]

v=lambda it,p,h:dict(it[p])[h]
LT=['सड़क गंगाजल से धो दी, मन का मैल? | Rahul Gandhi के जाते ही “शुद्धिकरण” | Asansol','1927 में तालाब, 2026 में सड़क: “शुद्धिकरण” की राजनीति का पूरा सच']
# reel: extra titles, ig title, cover text, poll
X={1:(['सड़क गंगाजल से धुल गई, मज़दूरों के ख़ून का हिसाब कौन देगा? #Shorts','मज़दूरों के घर से लौटे Rahul Gandhi, पीछे सड़क का “शुद्धिकरण” #Shorts'],'सड़क धुल गई, हिसाब कौन देगा?','सड़क धुली, हिसाब नहीं!','सड़क पर गंगाजल: आस्था या छुआछूत?'),
2:(['चिट्ठी आई थी, खदान नहीं रुकी, 42 मज़दूर नहीं लौटे #Shorts','42 मौतें: Rahul Gandhi ने क्यों कहा “हत्या की गई है”? #Shorts'],'11 December को चिट्ठी, 13 को धमाका','चिट्ठी आई थी, फिर भी 42 मौतें!','चिट्ठी के बाद खदान रुकनी चाहिए थी? हाँ / नहीं'),
3:(['एक ही गंगाजल: किसी पर FIR, किसी का “शुद्धिकरण” #Shorts','Sambhal में FIR, Asansol में “शुद्धिकरण”: क़ानून एक, असर दो? #Shorts'],'एक ही गंगाजल, दो अलग असर','एक गंगाजल, दो असर!','क़ानून सबके लिए एक जैसा है? हाँ / नहीं'),
4:(['Dr. Ambedkar ने पानी पिया, तालाब का “शुद्धिकरण” हुआ! #Shorts','लगभग सौ साल बाद भी वही “शुद्धिकरण”? Mahad से Asansol तक #Shorts'],'1927 का तालाब, 2026 की सड़क','1927 का तालाब, 2026 की सड़क','सौ साल में सोच बदली? हाँ / नहीं'),
5:(['रक्षा मंत्री Jagjivan Ram के जाते ही मूर्ति गंगाजल से क्यों धोई गई? #Shorts','1978 में मूर्ति, 2026 में सड़क: सोच वही, मुखौटा नया? #Shorts'],'सोच पुरानी, मुखौटा नया','सोच पुरानी, मुखौटा नया!','सोच बदली है या सिर्फ़ मुखौटा?')}
TH=['03_Reel1_9x16','04_Reel2_9x16','05_Reel3_9x16','06_Reel4_9x16','07_Reel5_9x16']
IT=[U.item('video','पूरा video',V['name'],V['when'],[dict(src='01_Video_16x9_A.jpg',cap='A: मुख्य thumbnail',size='1280×720'),dict(src='02_Video_16x9_B.jpg',cap='B: Test & Compare के लिए',size='1280×720')],
 [v(V,'yt','Title')]+LT,v(V,'yt','Description'),v(V,'yt','Tags'),v(V,'yt','Pinned comment'),v(V,'fb','Title')+'\n\n'+v(V,'fb','Description')+'\n'+v(V,'fb','Hashtags'),
 'सड़क धुल गई, मन का मैल?',v(V,'ig','Caption')+'\n'+' '.join(v(V,'ig','Hashtags').split()[:4]+['#cockroachbiceps']),'मन का मैल न धो पाए!','सड़क पर गंगाजल: आस्था या छुआछूत?',long=True)]
for n,r in enumerate(R,1):
    t,i,c,q=X[n]; IT.append(U.item(f'reel-{n}',f'Reel {n}',r['name'],r['when'],[dict(src=TH[n-1]+'.jpg',cap='Shorts · Reels · Story',size='1080×1920',v=1)],[v(r,'yt','Title')]+t,v(r,'yt','Description'),v(r,'yt','Tags'),v(r,'yt','Pinned comment'),v(r,'fb','Title')+'\n\n'+v(r,'fb','Description')+'\n'+v(r,'fb','Hashtags'),i,v(r,'ig','Caption')+'\n'+' '.join(v(r,'ig','Hashtags').split()[:4]+['#cockroachbiceps']),c,q))
CK=['पूरा video और Reel 1, 2, 5 पहले Unlisted upload करें। Copyright check साफ़ आए, तभी Public करें। इनमें दूसरों के छोटे clips हैं, इसलिए claim न आने की गारंटी नहीं है।',
'YouTube Shorts: app में “Thumbnail” से 9:16 image चुनें। Instagram: “Edit cover”, फिर “Add from camera roll”। Facebook Reels: “Cover” में 9:16 image।',
'YouTube में “Altered or synthetic content” पर Yes चुनें, क्योंकि कुछ दृश्य AI से बने हैं।',
'“हत्या” Rahul Gandhi का आरोप है। Title में उनका नाम ज़रूर रहने दें।',
'पूरा video Public होने के बाद reels में [पूरे video का YouTube link] की जगह असली link डालें, और Shorts में “Related video” चुनें।',
'Dr. Ambedkar की तस्वीर Wikimedia Commons से है, पर उसका licence अभी पक्का नहीं हुआ है (Reel 4 का cover)।',
'Upload से पहले मौतों की ताज़ा संख्या देख लें।']
U.build(P+'page','Upload Kit – गंगाजल और 42 मौतें','गंगाजल और 42 मौतें','Rahul Gandhi का Asansol दौरा और सड़क का “शुद्धिकरण”: पूरा video और 5 reels। नीचे video या reel चुनें, हर box के साथ Copy button है।',CK,IT)
