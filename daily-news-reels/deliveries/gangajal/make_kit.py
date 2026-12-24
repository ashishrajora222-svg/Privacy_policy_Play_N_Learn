"""Builds upload_kit.html for the Gangajal video from the fixed kit template (deliveries/chinakuri)."""
import json,os
P=os.path.dirname(os.path.abspath(__file__))+'/'
T=open(P+'../chinakuri/upload_kit.html').read()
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
a=T.index('const DISC'); b=T.index('\n];',a)
T=T[:a]+'const items = '+json.dumps([V]+R,ensure_ascii=False,indent=1)[:-2]+T[b:]
h=T.index('<h1>'); e=T.index('<div id="items">')
T=T[:h]+'''<h1>Upload Kit · <b>गंगाजल और 42 मौतें</b> · पूरा video + 5 reels</h1>
<p class="sub">Rahul Gandhi का Asansol दौरा और सड़क का “शुद्धिकरण” (16:9, 14:09)। YouTube, Facebook और Instagram के लिए title, description, tags, pinned comment और caption। हर box में Copy button है।</p>

<div class="order" id="order"></div>

<section class="check">
<h2>Upload से पहले</h2>
<ul>
<li><b>पहले Unlisted:</b> पूरा video और Reel 1, 2, 5 पहले Unlisted upload करें। Copyright check साफ़ आए, तभी Public करें। इनमें News18 Bangla, Rajasthan Patrika, हिन्दुस्तान और Indian National Congress के छोटे clips हैं, इसलिए claim न आने की गारंटी नहीं है।</li>
<li><b>Thumbnail:</b> <code>01_Video_16x9_A.jpg</code> मुख्य; <code>02_Video_16x9_B.jpg</code> को “Test &amp; Compare” में डालें।</li>
<li><b>AI की जानकारी:</b> YouTube में “Altered or synthetic content” पर <b>Yes</b> चुनें, क्योंकि कुछ दृश्य AI से बने हैं।</li>
<li><b>“हत्या” शब्द:</b> title में “: Rahul Gandhi” ज़रूर रहने दें। ये उनका आरोप है, हमारा फ़ैसला नहीं।</li>
<li><b>Reels में link:</b> पूरा video Public होने के बाद <code>[पूरे video का YouTube link]</code> की जगह असली link डालें, और Shorts में “Related video” में पूरा video चुनें।</li>
<li><b>Dr. Ambedkar की तस्वीर:</b> Wikimedia Commons से है, पर उसका licence अभी पक्का नहीं हुआ है।</li>
<li><b>मौतों की संख्या:</b> upload से पहले एक बार ताज़ा संख्या देख लें।</li>
</ul>
</section>

'''+T[e:]
import re; T=re.sub(r'<title>.*?</title>','<title>Gangajal upload kit</title>',T)
open(P+'upload_kit.html','w').write(T)
for it in [V]+R:
    d=dict(it['yt']); print(it['id'],'title',len(d['Title']),'desc',len(d['Description']),'tags',len(d['Tags']),'ig',len(it['ig'][0][1]))
    assert len(d['Title'])<=100 and len(d['Description'])<=5000 and len(d['Tags'])<=500 and '<' not in d['Description']
