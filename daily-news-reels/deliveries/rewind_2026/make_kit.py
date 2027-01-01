"""Rewind 2026 kit in the common format (tools/upload_kit.py) -> page/index.html"""
import os,sys
P=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,P+'../../tools')
import upload_kit as U
SIGN='CockroachBiceps · संवाद से समाधान तक'; AI='“सांकेतिक दृश्य · AI” लिखे दृश्य AI से बने हैं।'
DISC='ये video 30 December 2026 तक की ख़बरों पर आधारित है। ढाबा, मज़दूर, छात्र और बुज़ुर्ग वाले “सोचिए” दृश्य कल्पना हैं, असली व्यक्ति नहीं। '+AI
CRED='🎥 Video साभार: Business Standard, Al Jazeera English, The Indian Express, CCTV / Reuters, The Hindu, Newslaundry, India Today / Sansad TV\n📷 Post साभार: Truth Social · Stock दृश्य: Pexels, Pixabay\n📷 Thumbnail: Narendra Modi, PMO (GODL-India); Rahul Gandhi, INC (CC BY-SA 3.0), Wikimedia Commons'
CH='''0:00 2026: कितना याद है आपको?
0:37 Rewind 2026 की शुरुआत
1:18 जनवरी: Baramati हादसा और Indore का पानी
2:15 फ़रवरी: America से deal, registry बाक़ी
3:28 मार्च: जंग Iran में, चूल्हा यहाँ
5:03 अप्रैल: Noida के मज़दूर
6:20 मई: Bengal, Vijay और आधी बारात
7:39 जून: NEET का paper बिका
8:39 जुलाई: मज़ाक़ से आंदोलन, मंत्री का इस्तीफ़ा
10:04 अगस्त: Nepal का glacier
10:53 सितंबर: SIR और voter list
11:55 अक्टूबर: Cyclone Arnab
12:56 नवंबर: विपक्ष की भीड़ का गणित
14:00 दिसंबर: Lok Sabha में 850 सीटें?
15:18 Chinakuri: वो पन्ना, जो पलटा नहीं जाता
16:00 2026 ने सिखाया क्या? तीन काम'''
SRC='''📚 स्रोत
Baramati हादसा: https://www.thestatesman.com/india/preliminary-report-on-baramati-plane-crash-probe-released-1503564434.html
Indore का पानी: https://www.fact.net.in/states/madhya-pradesh/indore-water-deaths-preventable-delayed-pipeline-tenders-contributed-to-tragedy-judicial-panel
America से deal: https://www.theweek.in/news/india/2026/12/15/rahul-gandhi-criticises-india-us-trade-deal.html
Mumbai के होटल: https://www.deccanherald.com/india/lpg-shortage-20-hotels-restaurants-shut-down-in-mumbai-operations-hit-in-bengaluru-chennai-3926080
Noida की मज़दूरी: https://www.business-standard.com/industry/news/up-hikes-minimum-wage-21-pc-after-worker-protests-noida-126041400864_1.html
ज़मानत: https://www.livelaw.in/high-court/allahabad-high-court/noida-workers-protest-allahabad-high-court-bail-satyam-verma-akriti-chaudhary-563798
NEET: https://www.newsdrum.in/national/neet-ug-2026-cancelled-govt-orders-cbi-inquiry-into-paper-leak-allegations-11826090
July का मार्च: https://www.aljazeera.com/news/2026/7/21/indias-cockroach-protest-movement-halts-marches-after-police-violence
Vikram-1: https://www.isro.gov.in/ISRO_EN/First_private_orbital_launch_lifts_from_Sriharikota.html
Nepal: https://www.malaymail.com/news/world/2026/12/03/nepal-declares-3915-missing-dead-after-august-glacier-flood-54-of-them-malaysians/245766
SIR: https://thefederal.com/category/news/one-year-sir-nearly-6-crore-names-deleted-legal-battle-19-states-ut-248122
Cyclone Arnab: https://www.orissapost.com/cyclone-arnab-claimed-seven-lives-in-andhra-losses-estimated-at-rs-4600-crore/
Ramlila Maidan: https://www.nationalheraldindia.com/politics/india-bloc-supporters-gather-at-delhis-ramlila-maidan-for-chalo-dilli-protest
Delimitation: https://www.nationalheraldindia.com/politics/parliament-passes-delimitation-bill-after-marathon-debate-177-vote-in-favour
Chinakuri: https://www.thestatesman.com/cities/kolkata/chinakuri-mine-tragedy-36-bodies-recovered-ecl-initiates-compensation-as-rescue-continues-1503680062.html'''
Q='2027 में सत्ता से आपका पहला सवाल क्या होगा? Comment में लिखिए'
B='NEET का paper बिका, 22 लाख से ज़्यादा बच्चों की परीक्षा रद्द हुई और शिक्षा मंत्री की कुर्सी गई। CBI की chargesheet में सरकारी अफ़सर कितने? एक भी नहीं। Noida में मज़दूर सड़क पर उतरे तो अगले ही दिन मज़दूरी बढ़ गई। ये सब एक ही साल में हुआ। सच बताइए, इसमें से कितना याद था?'
TG='#Rewind2026 #YearEnder2026 #HindiNews #NEET #CockroachBiceps'
IT=[U.item('video','पूरा video','पूरा video · Rewind 2026','1 January, copyright check साफ़ आने के बाद, शाम 7–9 बजे',
 [dict(src='Thumbnail_A.jpg',cap='A: मुख्य thumbnail',size='1280×720'),dict(src='Thumbnail_B.jpg',cap='B: Test & Compare के लिए',size='1280×720'),dict(src='Thumbnail_C.jpg',cap='C: Test & Compare के लिए',size='1280×720')],
 ['Modi, Rahul और 2026: पूरे साल का हिसाब, जवाब कौन देगा? | Rewind 2026','Rewind 2026: 12 महीने, 12 बड़ी ख़बरें… फिर क्या हुआ? | Year Ender Hindi','22 लाख बच्चे, paper बिका, आरोपी अफ़सर: 0 | Rewind 2026'],
 f'''{B}

January से December तक, हर महीने की वो बड़ी ख़बर, जिसने सुर्ख़ियाँ बटोरीं। तब क्या हुआ था, और अब बात कहाँ पहुँची।

⏱️ Chapters
{CH}

{Q} 👇

{DISC}

{CRED}

{SRC}

{SIGN} | Editor: Ashish Rajora
{TG}''',
 'rewind 2026, year ender 2026, 2026 recap hindi, 2026 ki badi khabrein, neet paper leak 2026, dharmendra pradhan resign, rahul gandhi, narendra modi, noida workers protest, ajit pawar plane crash, iran war lpg, sir voter list, delimitation bill 850 seats, cyclone arnab, nepal glacier flood, chinakuri coal mine, vijay tvk, happy new year 2027, hindi news, cockroach biceps',
 f'{Q} 👇\n\nहमारा पहला सवाल: paper बिका, तो chargesheet में एक भी सरकारी अफ़सर क्यों नहीं?\n\nआप सबको नया साल मुबारक। सभी स्रोत और video credits description में हैं।',
 f'Rewind 2026: पूरे साल का हिसाब, एक ही video में\n\n{B}\n\n{Q} 👇\n\n{DISC}\n\n{CRED}\n\n{SIGN}\n{TG}',
 'Rewind 2026: सवाल ज़िंदा हैं!',
 f'{B}\n\nपूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।\n\n{Q} 👇\n\n{CRED}\n#rewind2026 #yearender #hindinews #neet #cockroachbiceps','2026 REWIND: सवाल ज़िंदा हैं!','2026 में सबसे बड़ी ख़बर? NEET / महंगाई / SIR / Noida',long=True)]
def sh(n,name,when,titles,body,q,cr,src,tag,ig,cover,poll):
    x=(f'Video साभार: {cr}\n' if cr else '')+AI+'\n'
    IT.append(U.item(f'short-{n}',f'Short {n}',f'Short {n} · {name}',when,[dict(src=f'Cover_Short{n}.jpg',cap='Shorts · Reels · Story का cover',size='1080×1920',v=1)],[t+' #Shorts' for t in titles],
     f'{body}\n\nपूरा video: [पूरे video का YouTube link]\n\n{q} 👇\n\n{x}\nस्रोत: {src}\n\n{SIGN}\n#Rewind2026 #HindiNews #Shorts',
     'rewind 2026, hindi news, shorts, cockroach biceps, '+tag,f'{q} 👇\nपूरे साल का हिसाब CockroachBiceps channel पर देखें।',
     f'{titles[0]}\n\n{body}\n\nपूरा video देखने के लिए CockroachBiceps channel देखें।\n\n{q} 👇\n\n{x}#Rewind2026 #HindiNews #CockroachBiceps',ig,
     f'{body}\n\nपूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।\n\n{q} 👇\n\n{x}#rewind2026 #hindinews #cockroachbiceps',cover,poll))
sh(1,'NEET: paper किस गली से निकला?','पूरा video आने के 2–3 घंटे बाद',['Pizza map पर दिखता है, NEET का paper किस गली से निकला?','NEET chargesheet में सरकारी अफ़सर कितने? 0','ताला टूटा, सामान गया, चौकीदार का नाम पर्चे में नहीं | NEET 2026'],
 'क़रीब 22 लाख बच्चों ने NEET का form भरा। 3 May की परीक्षा paper leak की वजह से 12 May को रद्द हुई, और 21 June को वही बच्चे फिर परीक्षा देने बैठे। CBI ने 14 लोगों को आरोपी बनाया, और November में अदालत ने आरोप तय किए। सभी आरोपियों ने आरोपों से इनकार किया है, फ़ैसला अदालत का होगा। पर chargesheet में किसी सरकारी अफ़सर का नाम नहीं है।','घर आपका होता, तो आप मान लेते?','','https://www.newsdrum.in/national/neet-ug-2026-cancelled-govt-orders-cbi-inquiry-into-paper-leak-allegations-11826090','neet 2026, neet paper leak, neet ug, cbi chargesheet, nta, re exam','NEET का paper किस गली से निकला?','Paper किस गली से निकला?','जवाबदेही तय हुई? हाँ / नहीं')
sh(2,'Voter list: “बेटा, मैं सामने खड़ा हूँ”','अगले दिन सुबह 9–10 बजे',['“बेटा, मैं आपके सामने खड़ा हूँ” “पर काग़ज़ दिखाइए” | Voter list और SIR','एक साल में voter list से क़रीब 6 करोड़ नाम हटे: SIR का पूरा हिसाब','ज़िंदा हैं, पर काग़ज़ पर नहीं | SIR और voter list'],
 'SIR यानी voter list की गहरी जाँच। Media reports के हिसाब से एक साल में देशभर की list से क़रीब 6 करोड़ नाम हटे। चुनाव आयोग कहता है कि सब क़ानून से हुआ, और हटे हुए ज़्यादातर लोग गुज़र चुके थे, पता बदल चुके थे या दो जगह दर्ज थे। Supreme Court इस प्रक्रिया को सही ठहरा चुका है। विपक्ष का आरोप है कि असली voter भी कटे। बुज़ुर्ग वाला “सोचिए” दृश्य कल्पना है, असली व्यक्ति नहीं।','आपने voter list में अपना नाम जाँचा? हाँ या नहीं लिखिए','','https://thefederal.com/category/news/one-year-sir-nearly-6-crore-names-deleted-legal-battle-19-states-ut-248122','sir voter list, voter list name check, election commission, supreme court sir, 6 crore names','ज़िंदा हैं, पर काग़ज़ पर नहीं','बेटा, मैं सामने खड़ा हूँ','Voter list में नाम जाँचा? हाँ / नहीं')
sh(3,'Noida: 1 दिन और 8 महीने','अगले दिन शाम 7–8 बजे',['मज़दूरी बढ़ी 1 दिन में, ज़मानत मिली 8 महीने में | Noida','महीना 30 दिन का, तनख़्वाह 20 दिन की | Noida के मज़दूर','₹11,313 से ₹13,690: Noida के मज़दूरों की पूरी कहानी'],
 '13 April को Noida में हज़ारों मज़दूर सड़क पर उतरे। न्यूनतम मज़दूरी 11,313 रुपये थी। प्रदर्शन हिंसक हुआ और क़रीब 300 लोग गिरफ़्तार हुए। हिंसा ग़लत थी। अगले ही दिन UP सरकार ने मज़दूरी 13,690 रुपये कर दी। सरकार ने साज़िश का कोण बताया और एक पत्रकार और एक छात्र कार्यकर्ता पर NSA लगाया। Allahabad High Court ने NSA हटाया, UP सरकार इसे Supreme Court में चुनौती दे रही है। दोनों को 22 December को ज़मानत मिली।','आपके शहर में ₹13,690 में महीना चल सकता है?','Business Standard','https://www.business-standard.com/industry/news/up-hikes-minimum-wage-21-pc-after-worker-protests-noida-126041400864_1.html','noida workers protest, minimum wage up, nsa, allahabad high court, majdoor','मज़दूरी 1 दिन में, ज़मानत 8 महीने में','1 दिन बनाम 8 महीने','₹13,690 में महीना चलेगा? हाँ / नहीं')
sh(4,'850 सांसद और महिला आरक्षण','दो दिन बाद शाम 7–8 बजे',['850 सांसद: सवाल बढ़ेंगे या canteen का bill? | Delimitation','महिला आरक्षण या वो रिश्तेदार, जो कहे “बस पाँच मिनट!”','Lok Sabha में 543 से 850 सीटें? महिला आरक्षण कब मिलेगा?'],
 'December में संविधान बदलने वाला bill क़ानून बना: पक्ष में 363 vote, ख़िलाफ़ 166। Lok Sabha की सीटें 543 से 850 तक हो सकती हैं, और एक-तिहाई महिलाओं के लिए होंगी। पर कब? Delimitation पूरा होने के बाद। दक्षिण के राज्यों को डर है कि उनकी आवाज़ घट जाएगी। Amit Shah ने भरोसा दिया है कि ऐसा नहीं होगा।','850 सांसद बैठेंगे तो सवाल बढ़ेंगे, या सिर्फ़ canteen का bill?','India Today / Sansad TV','https://www.nationalheraldindia.com/politics/parliament-passes-delimitation-bill-after-marathon-debate-177-vote-in-favour','delimitation bill, 850 seats lok sabha, mahila aarakshan, women reservation, amit shah, kharge','850 सांसद: क्या बढ़ेगा?','सवाल या canteen का bill?','850 सांसद से क्या बढ़ेगा? सवाल / canteen का bill')
CK=['पूरा video और चारों Shorts पहले Unlisted upload करें। Copyright check साफ़ आए, तभी Public करें। पूरे video, Short 3 और Short 4 में दूसरों के छोटे clips हैं, इसलिए claim न आने की गारंटी नहीं है।',
'YouTube में “Altered or synthetic content” पर पूरे video और चारों Shorts के लिए Yes चुनें। इनमें AI से बने दृश्य हैं।',
'Public करने से पहले Chinakuri की ताज़ा ख़बर एक बार देख लें। Video में 30 December तक की स्थिति है।',
'Thumbnail A मुख्य रखें। B और C को Test & Compare में लगाएँ।',
'Title में किसी को दोषी न लिखें। NEET मामले में आरोप तय हुए हैं, फ़ैसला अभी अदालत को देना है।',
'Upload के बाद chapters का समय एक बार जाँच लें, और pinned comment लगा दें।',
'पूरा video Public होने के बाद Shorts में [पूरे video का YouTube link] की जगह असली link डालें, और “Related video” चुनें।',
'YouTube Shorts: app में “Thumbnail” से 9:16 cover चुनें। Instagram: “Edit cover”, फिर “Add from camera roll”। Facebook Reels: “Cover”।']
if __name__=='__main__': U.build(P+'page','Upload Kit – Rewind 2026','Rewind 2026','पूरे साल का recap, 17 मिनट 28 सेकंड, और 4 Shorts। नीचे video या Short चुनें, हर box के साथ Copy button है।',CK,IT)
