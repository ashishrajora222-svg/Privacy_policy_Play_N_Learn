"""Jaati kit in the common format (tools/upload_kit.py) -> page/index.html"""
import os,sys
P=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,P+'../../tools')
import upload_kit as U
SIGN='Cockroach Biceps · संवाद से समाधान तक'; AI='“सांकेतिक दृश्य · AI” लिखे दृश्य AI से बने हैं।'
DISC='यह video 26 December 2026 तक की ख़बरों पर आधारित है। 2047 वाली बात Udaybhan Karwariya का बयान है; उन्होंने बाद में इसे अपनी निजी राय बताया। आरक्षण ख़त्म करने का कोई bill संसद में नहीं आया है। Ujjain के मामले में घोड़ी पर चढ़ने से रोकने की बात दलित परिवार का आरोप है। '+AI
CRED='🎥 Video साभार: UP Tak, TV9 भारतवर्ष, DD News, Rajasthan Patrika, ISV News\n📷 तस्वीर: Dr. B. R. Ambedkar (Wikimedia Commons)'
CH='''0:00 आरक्षण हटाने की तारीख़ 2047?
0:27 Karwariya का बयान, उन्हीं की आवाज़ में
0:59 संसद में bill आया है क्या?
1:26 BJP का जवाब और अधूरे सवाल
2:10 “आरक्षण सिर्फ़ 10 साल के लिए था”: सच क्या है?
2:35 2019 का 10% आरक्षण
2:58 Ujjain: police के पहरे में बारात
3:25 दलितों पर अपराध के आँकड़े
4:12 UP सरकार का आदेश और ब्राह्मण सम्मेलन
4:45 2027 की जनगणना में जाति
4:59 विपक्ष से भी सवाल
5:28 हमारी चुनौती: जाति हटाने का अध्यादेश
5:57 क्या अध्यादेश से जाति हट सकती है?
6:45 दूसरे पक्ष की दलील और उसका जवाब
8:01 समाधान: तीन काम
8:40 Dr. Ambedkar ने जातियों को क्या कहा था?
9:03 सत्ता से एक सवाल, एक सवाल आपसे'''
SRC='''📚 स्रोत
Karwariya का बयान: https://www.theindiadaily.com/state/uttar-pradesh/bjp-leader-udaybhan-karwariya-reservation-free-india-controversy-news-138650
उनकी सफ़ाई: https://www.outlookindia.com/elections/up-polls-2027-udaybhan-karwariya-reservation-free-india-2047-bjp-row-rahul-gandhi-yogi-adityanath
Lucknow का सम्मेलन: https://desh.thefederal.com/trending/lucknow-brahmin-conclave-turns-ugly-as-karwariya-and-kulkarni-clash-on-stage-267466
Amit Shah, 2024: https://newsonair.gov.in/amit-shah-reiterates-that-his-party-will-not-allow-any-party-to-change-reservation-of-sc-st-and-obcs
आरक्षित सीटों की सीमा: https://en.wikipedia.org/wiki/One_Hundred_and_Fourth_Amendment_of_the_Constitution_of_India
Ujjain की बारात: https://english.dainikjagranmpcg.com/states/madhya-pradesh/ujjain-dalit-groom%E2%80%99s-wedding-procession-held-under-police-protection-after/article-51837
NCRB 2024: https://www.ncrb.gov.in/uploads/files/2CrimeinIndia2024-VolumeII.pdf
SC/ST Act के मुक़दमे: https://www.scconline.com/blog/post/2026/07/31/sc-st-atrocities-act-cases-convictions-ncrb-data-2024/
UP का आदेश, September 2025: https://www.newsonair.gov.in/up-govt-prohibits-caste-based-political-rallies-public-displays-caste-related-markings-in-police-records
2027 की जनगणना: https://ddnews.gov.in/en/census-2027-centre-notifies-40-questions-caste-enumeration-included-for-first-time-since-independence/
SP का सम्मेलन: https://www.aninews.in/news/national/general-news/samajwadi-party-keeps-changing-colours-like-chameleon-mayawati-targets-akhilesh-yadav-over-pandit-in-pda20260808093524/
Mohan Bhagwat: https://www.socialnews.xyz/2026/08/06/quota-should-continue-as-long-as-social-inequality-persists-mohan-bhagwat/
Dr. Ambedkar, 25 November 1949: https://www.scobserver.in/journal/the-doctors-wise-words-on-25-november-1949/amp/'''
Q='अगर सारी जातियाँ सच में ख़त्म हो जाएँ, तो क्या आप अपने बच्चों की शादी किसी भी घर में करा देंगे? हाँ या नहीं, ईमानदारी से लिखिए'
B='Lucknow के एक ब्राह्मण सम्मेलन में BJP के पूर्व विधायक Udaybhan Karwariya ने कहा कि आज़ादी के सौ साल पूरे होने तक, यानी 2047 तक, देश को आरक्षण मुक्त हो जाना चाहिए। हमारा सवाल सीधा है: आरक्षण हटाने की तारीख़ बता दी, जाति किस दिन हटेगी?'
IT=[U.item('video','पूरा video','पूरा video · जाति किस दिन हटेगी?','Unlisted में copyright check साफ़ आने के बाद, शाम 7–9 बजे',
 [dict(src='Thumbnail_A.jpg',cap='A: मुख्य thumbnail',size='1280×720'),dict(src='Thumbnail_B.jpg',cap='B: Test & Compare के लिए',size='1280×720')],
 ['2047 तक आरक्षण हटाओ, और जाति किस दिन हटेगी? | BJP के पूर्व विधायक Karwariya का बयान','आरक्षण हटाने की तारीख़ बता दी, जाति हटाने की कब? | Udaybhan Karwariya | Reservation 2047','“आरक्षण सिर्फ़ 10 साल के लिए था”: आधा सच और पूरा सवाल | जाति किस दिन हटेगी?'],
 f'''{B}

इस video में: “सिर्फ़ 10 साल” वाली बात का सच, 2019 का 10% आरक्षण, police के पहरे में निकली एक बारात, BJP और विपक्ष दोनों से सवाल, और समाधान के तीन काम।

⏱️ Chapters
{CH}

{Q} 👇

{DISC}

{CRED}

{SRC}

{SIGN} | Editor: Ashish Rajora
#Reservation #Aarakshan #CasteSystem #UdaybhanKarwariya #HindiNews #CockroachBiceps''',
 'aarakshan, reservation, reservation 2047, udaybhan karwariya, karwariya reservation statement, aarakshan mukt bharat, brahmin sammelan lucknow, bjp reservation, caste system in india, jati kab hategi, sc st act, ews 10 percent reservation, ujjain dalit groom, dalit baraat police, caste census 2027, mohan bhagwat reservation, akhilesh yadav pda, dr ambedkar, आरक्षण, आरक्षण 2047, जाति व्यवस्था, hindi news explainer, cockroach biceps',
 f'आरक्षण हटाने की तारीख़ तो बता दी, जाति हटाने की तारीख़ कब बताएँगे?\n\n{Q} 👇\n\nVideo साभार: UP Tak, TV9 भारतवर्ष, DD News, Rajasthan Patrika, ISV News (सभी स्रोत description में)',
 f'''आरक्षण हटाने की तारीख़ बता दी, जाति किस दिन हटेगी?

{B}

{Q} 👇

{DISC}

{CRED}

{SIGN}
#Reservation #Aarakshan #CasteSystem #HindiNews #CockroachBiceps''',
 'आरक्षण की तारीख़ है, जाति की कब?',
 f'''{B}

पूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।

{Q} 👇

{CRED}
#reservation #aarakshan #castesystem #hindinews #cockroachbiceps''','जाति किस दिन हटेगी?','पहले क्या हटना चाहिए? जाति / आरक्षण',long=True)]
def sh(n,name,when,titles,body,q,cr,tag,ig,cover,poll,ai=True):
    x='\n'.join(([f'Video साभार: {cr}'] if cr else [])+([AI] if ai else [])); x=x+'\n' if x else ''
    IT.append(U.item(f'short-{n}',f'Short {n}',f'Short {n} · {name}',when,[dict(src=f'Cover_Short{n}.jpg',cap='Shorts · Reels · Story का cover',size='1080×1920',v=1)],[t+' #Shorts' for t in titles],
     f'{body}\n\nपूरा video: [पूरे video का YouTube link]\n\n{q} 👇\n\n{x}{SIGN}\n#Reservation #CasteSystem #HindiNews #Shorts',
     'aarakshan, reservation, caste system, jati, hindi news, shorts, cockroach biceps, '+tag,f'{q} 👇\nपूरा video CockroachBiceps channel पर देखें।',
     f'{titles[0]}\n\n{body}\n\nपूरा video देखने के लिए CockroachBiceps channel देखें।\n\n{q} 👇\n\n{x}#Reservation #CasteSystem #HindiNews #CockroachBiceps',ig,
     f'{body}\n\nपूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।\n\n{q} 👇\n\n{x}#reservation #castesystem #hindinews #cockroachbiceps',cover,poll))
sh(1,'आरक्षण की तारीख़ है, जाति की कब?','पूरा video आने के 2–3 घंटे बाद',['आरक्षण हटाने की तारीख़ 2047, जाति हटाने की कब? | Karwariya का बयान','370 हट सकता है तो आरक्षण क्यों नहीं? BJP के पूर्व विधायक से एक सवाल','ना पंडित, ना ठाकुर, ना यादव, सिर्फ़ हिंदुस्तानी: है किसी पार्टी में दम?'],
 'BJP के पूर्व विधायक Udaybhan Karwariya ने कहा कि 2047 तक देश को आरक्षण मुक्त हो जाना चाहिए। एक तारीख़ बता दी, तो दूसरी भी बता दीजिए: इस देश से जाति किस दिन हटेगी?','पहले क्या हटना चाहिए, आरक्षण या जाति?','UP Tak','udaybhan karwariya, reservation 2047, article 370, brahmin sammelan','आरक्षण की तारीख़ है, जाति की कब?','जाति किस दिन हटेगी?','पहले क्या हटे? जाति / आरक्षण',ai=False)
sh(2,'police के पहरे में बारात','अगले दिन सुबह 9–10 बजे',['दलित दूल्हे की बारात police के पहरे में! | Ujjain, Madhya Pradesh','शादी में बैंड-बाजा नहीं, police का पहरा: December 2026 का हाल','हर दिन 150 से ज़्यादा मामले: दलितों पर अपराध के सरकारी आँकड़े'],
 'Ujjain ज़िले के Malya गाँव में दलित परिवार ने आरोप लगाया कि कुछ प्रभावशाली लोगों ने दूल्हे को घोड़ी पर चढ़ने से मना किया। परिवार ने police से मदद माँगी, फिर बारात police के पहरे में निकली। सरकारी आँकड़ों में 2024 में दलितों पर अपराध के 55,698 मामले दर्ज हुए, सबसे ज़्यादा 14,642 Uttar Pradesh में।','बारात को police की ज़रूरत क्यों पड़ रही है?','','ujjain dalit groom, dalit baraat, ncrb 2024, uttar pradesh','बारात निकली police के पहरे में','police के पहरे में बारात!','जाति सिर्फ़ काग़ज़ पर है? हाँ / नहीं')
sh(3,'खुली चुनौती: जाति हटाने का अध्यादेश','अगले दिन शाम 7–8 बजे',['जाति हटाने का अध्यादेश आया, तो पार्टियों के दफ़्तर में मातम! | खुली चुनौती','नोट रातों-रात बंद हो सकते हैं, तो जाति क्यों नहीं? सब पार्टियों को चुनौती','ब्राह्मण सम्मेलन नहीं, बेरोज़गार सम्मेलन कीजिए!'],
 'सोचिए, सुबह अध्यादेश आया कि देश में अब कोई जाति नहीं होगी, और दोपहर तक पार्टियों के दफ़्तर में मातम हो गया। ticket किस आधार पर बाँटें? मंत्री किस आधार पर बनाएँ? बेचारों को पहली बार उम्मीदवार का काम देखना पड़ेगा!','ticket जाति देखकर मिलना चाहिए या काम देखकर?','','caste politics, berozgar, election ticket, political satire','सुबह अध्यादेश, दोपहर तक मातम','जाति हटी, पार्टियाँ परेशान!','ticket किस पर? जाति / काम')
sh(4,'“आरक्षण सिर्फ़ 10 साल के लिए था?”','दो दिन बाद शाम 7–8 बजे',['“आरक्षण सिर्फ़ 10 साल के लिए था”: आधी हक़ीक़त, आधा फ़साना','10 साल की सीमा किस आरक्षण पर थी? पूरा सच 45 सेकंड में','2019 का 10% आरक्षण भी 2047 में जाएगा? Karwariya से सवाल'],
 'संविधान में 10 साल की सीमा लोकसभा और विधानसभा की आरक्षित सीटों के लिए थी, जिसे संसद बढ़ाती रही है। अभी ये 25 January 2030 तक है। नौकरी और पढ़ाई के आरक्षण पर संविधान में कोई आख़िरी तारीख़ नहीं लिखी है। और January 2019 में Modi सरकार ने ख़ुद 10% का नया आरक्षण दिया था।','आपको ये पूरा सच पहले पता था?','UP Tak','ews reservation, 10 percent reservation, article 334, constitution of india','“सिर्फ़ 10 साल” वाली बात का सच','आधी हक़ीक़त, आधा फ़साना','आपको ये सच पता था? हाँ / नहीं',ai=False)
CK=['पूरा video, Short 1 और Short 4 पहले Unlisted upload करें। Copyright check साफ़ आए, तभी Public करें। इनमें दूसरों के छोटे clips हैं, इसलिए claim न आने की गारंटी नहीं है।',
'YouTube में “Altered or synthetic content” पर पूरे video, Short 2 और Short 3 के लिए Yes चुनें, क्योंकि इनमें AI से बने दृश्य हैं।',
'2047 वाली बात Karwariya का बयान है, BJP का फ़ैसला नहीं। Title बदलें तो ये फ़र्क़ बना रहे।',
'Ujjain में “परिवार का आरोप” शब्द रहने दें। FIR की ख़बर नहीं मिली है।',
'NCRB के 55,698 और 14,642 वाले आँकड़े एक विश्लेषण से लिए हैं। Public करने से पहले NCRB की table से मिला लें।',
'पूरा video Public होने के बाद Shorts में [पूरे video का YouTube link] की जगह असली link डालें, और “Related video” चुनें।',
'YouTube Shorts: app में “Thumbnail” से 9:16 cover चुनें। Instagram: “Edit cover”, फिर “Add from camera roll”। Facebook Reels: “Cover”।',
'Thumbnail A मुख्य रखें। B को Test & Compare में लगाएँ।']
U.build(P+'page','Upload Kit – जाति किस दिन हटेगी?','जाति किस दिन हटेगी?','आरक्षण 2047 वाले बयान पर पूरा video और 4 Shorts। नीचे video या Short चुनें, हर box के साथ Copy button है।',CK,IT)
