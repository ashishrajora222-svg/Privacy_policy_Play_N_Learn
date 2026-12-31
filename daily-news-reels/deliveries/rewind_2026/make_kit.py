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
CK=['पहले Unlisted upload करें। Copyright check साफ़ आए, तभी Public करें। इसमें दूसरों के छोटे clips हैं, इसलिए claim न आने की गारंटी नहीं है।',
'YouTube में “Altered or synthetic content” पर Yes चुनें। इसमें AI से बने दृश्य हैं।',
'Public करने से पहले Chinakuri की ताज़ा ख़बर एक बार देख लें। Video में 30 December तक की स्थिति है।',
'Thumbnail A मुख्य रखें। B और C को Test & Compare में लगाएँ।',
'Title में किसी को दोषी न लिखें। NEET मामले में आरोप तय हुए हैं, फ़ैसला अभी अदालत को देना है।',
'Upload के बाद chapters का समय एक बार जाँच लें, और pinned comment लगा दें।']
if __name__=='__main__': U.build(P+'page','Upload Kit – Rewind 2026','Rewind 2026','पूरे साल का recap, 17 मिनट 28 सेकंड। हर box के साथ Copy button है।',CK,IT)
