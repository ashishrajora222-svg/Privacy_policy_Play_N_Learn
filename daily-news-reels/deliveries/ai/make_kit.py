"""AI episode kit in the common format (tools/upload_kit.py) -> page/index.html"""
import os,sys
P=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,P+'../../tools')
import upload_kit as U
SIGN='CockroachBiceps · संवाद से समाधान तक'; AI='“सांकेतिक दृश्य · AI” लिखे दृश्य AI से बने हैं।'
DISC='ये video 28 December 2026 तक की ख़बरों पर आधारित है। Thumbnail सांकेतिक है: किस बैंक में क्या हुआ, video में सुनिए। Bank of Maharashtra की चोरी AI ने की, ये police ने अब तक नहीं कहा है। ताज़ा ख़बरों में हमले झेलने वाले बैंकों की गिनती 9 बताई गई है। '+AI
CRED='🎥 Video साभार: NDTV Profit, 60 Minutes, DWS News, MeridianBrief26, G20 South Africa 2025\n📷 ECB की तस्वीर: DXR, Wikimedia Commons, CC BY-SA 4.0'
CH='''0:00 AI: वरदान या विनाश?
0:55 इस video के पाँच सवाल
1:20 बैंकों पर हमले क्यों हो रहे हैं?
2:01 क्या चोरी AI ने की?
3:14 54 घंटे अंदर घूमता रहा AI
3:58 AI इतना ख़तरनाक क्यों?
4:12 नक़ली आवाज़: 63 बार पैसा भेजा
5:15 नौकरियों पर असर
6:05 ताक़तवर देश डरे हुए क्यों हैं?
6:46 Europe की सलाह: घर में नक़द रखिए
7:45 AI पर लगाम क्यों नहीं?
8:44 दूसरा डर: जंग
9:03 India कहाँ खड़ा है?
10:50 सरकार और विपक्ष, दोनों का पक्ष
11:35 AI के फ़ायदे: इलाज, खेती, नौकरी
13:37 क्या क़यामत आ रही है?
16:15 समाधान: सरकार और बैंकों के 4 काम
17:00 आपके घर के 4 काम
17:48 पैसा कट जाए तो 1930
18:50 आख़िरी बात और आपसे सवाल'''
SRC='''📚 स्रोत
बैंकों पर हमले: https://www.businesstoday.in/technology/news/story/cyberattacks-hit-8-indian-banks-in-14-days-what-happened-at-axis-saraswat-boi-and-others-575956-2026-12-28
9 बैंक, सरकार की बैठक: https://theprint.in/tech/regulators-agencies-meet-after-9-banks-targeted-it-secy-says-cybersecurity-highest-priority/3138524/
Bank of Maharashtra: https://www.outlookindia.com/national/bank-of-maharashtra-cyber-theft-how-hackers-siphoned-925-crore
चार गिरफ़्तारियाँ: https://www.thehawk.in/news/states-and-uts/maharashtra/bank-of-maharashtra-cyber-fraud-two-more-arrested-in-pune-total-arrests-rise-to-four
पहले से मिली चेतावनी: https://www.thequint.com/news/breaking-news/bank-maharashtra-cyberattack-flagged-ip-addresses-investigation
AI वाले हमले: https://www.group-ib.com/media-center/press-releases/ai-agent-financial-data-breach/
63 बार पैसा भेजा: https://businesstoday.in/latest/trends/story/63-transactions-rs10-crore-gone-how-a-fake-whatsapp-message-fooled-a-company-537698-2026-06-18
ECB की सलाह: https://www.france24.com/en/business/20261221-ecb-warns-people-to-keep-emergency-cash-at-home-as-cyberattacks-surge
20 देशों की अपील: https://theprint.in/theprint-essential/20-countries-eu-ai-watchdog-unga-decleration/3051474/
Nirmala Sitharaman: https://www.aninews.in/news/business/ai-darknet-complicate-digital-loan-fraud-control-as-mule-accounts-keep-re-emerging-fm-sitharaman20261228145313/
Breast cancer का अध्ययन: https://ascopost.com/articles/2026/02-february/randomized-trial-shows-ai-supported-mammography-improves-sensitivity-and-lowers-interval-cancer-rate/
नौकरियों का अनुमान: https://www.weforum.org/publications/the-future-of-jobs-report-2025/in-full/2-jobs-outlook/
Geoffrey Hinton: https://www.irishexaminer.com/world/arid-41544136.html
1930 के आँकड़े: https://pib.gov.in/PressReleasePage.aspx?PRID=2290377'''
Q='AI आपके लिए वरदान है या विनाश? Comment में एक शब्द लिखिए'
B='December 2026 में India के कम से कम 8 बैंकों ने cyber हमले या गड़बड़ी की जानकारी दी। Europe के केंद्रीय बैंक ने लोगों से कहा कि घर में थोड़ा नक़द रखिए। और AI की नींव रखने वाले एक वैज्ञानिक को डर है कि ये इंसानों को ख़त्म भी कर सकता है। तो AI वरदान है या विनाश?'
TG='#AI #CyberFraud #BankCyberAttack #HindiNews #CockroachBiceps'
IT=[U.item('video','पूरा video','पूरा video · AI वरदान है या विनाश?','Unlisted में copyright check साफ़ आने के बाद, शाम 7–9 बजे',
 [dict(src='Thumbnail_A.jpg',cap='A: मुख्य thumbnail',size='1280×720'),dict(src='Thumbnail_B.jpg',cap='B: Test & Compare के लिए',size='1280×720')],
 ['AI वरदान है या विनाश? बैंकों पर हमले, नक़ली आवाज़ और दुनिया का डर','8 बैंकों पर cyber हमला, और Europe बोला घर में cash रखो | AI कितना ख़तरनाक है?','क्या AI इंसानों को ख़त्म कर देगा? पूरा सच, डर और फ़ायदा दोनों | Hindi'],
 f'''{B}

इस video में: बैंकों पर हमलों का हिसाब, नक़ली आवाज़ से ठगी, ताक़तवर देशों का डर, AI के असली फ़ायदे, और आपके घर के लिए 4 आसान काम।

🚨 Online ठगी हो जाए तो फ़ौरन 1930 पर call करें या cybercrime.gov.in पर शिकायत करें।

⏱️ Chapters
{CH}

{Q} 👇

{DISC}

{CRED}

{SRC}

{SIGN} | Editor: Ashish Rajora
{TG}''',
 'ai vardan ya vinash, artificial intelligence hindi, ai kitna khatarnak hai, bank cyber attack india, bank of maharashtra cyber fraud, axis bank, saraswat bank, bank of india, ai voice cloning scam, 1930 cyber helpline, cyber fraud hindi, ecb cash at home, geoffrey hinton, yann lecun, ai jobs india, ai regulation india, ai ke fayde aur nuksan, hindi news explainer, cockroach biceps',
 f'{Q} 👇\n\n🚨 Online ठगी हो जाए तो फ़ौरन 1930 पर call करें। ये video अपने माता-पिता को ज़रूर भेजिए।\n\nVideo साभार: NDTV Profit, 60 Minutes, DWS News, MeridianBrief26, G20 South Africa 2025 (सभी स्रोत description में)',
 f'AI वरदान है या विनाश?\n\n{B}\n\n🚨 Online ठगी हो जाए तो फ़ौरन 1930 पर call करें।\n\n{Q} 👇\n\n{DISC}\n\n{CRED}\n\n{SIGN}\n{TG}',
 'AI वरदान है या विनाश?',
 f'{B}\n\nपूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।\n\n{Q} 👇\n\n{CRED}\n#ai #cyberfraud #hindinews #cybersafety #cockroachbiceps','AI वरदान है या विनाश?','AI क्या है? वरदान / विनाश',long=True)]
def sh(n,name,when,titles,body,q,cr,tag,ig,cover,poll):
    x=(f'Video साभार: {cr}\n' if cr else '')+(AI+'\n' if n!=4 else '')
    IT.append(U.item(f'short-{n}',f'Short {n}',f'Short {n} · {name}',when,[dict(src=f'Cover_Short{n}.jpg',cap='Shorts · Reels · Story का cover',size='1080×1920',v=1)],[t+' #Shorts' for t in titles],
     f'{body}\n\nपूरा video: [पूरे video का YouTube link]\n\n{q} 👇\n\n{x}{SIGN}\n#AI #CyberFraud #HindiNews #Shorts',
     'ai, artificial intelligence, cyber fraud, hindi news, shorts, cockroach biceps, '+tag,f'{q} 👇\nपूरा video CockroachBiceps channel पर देखें।',
     f'{titles[0]}\n\n{body}\n\nपूरा video देखने के लिए CockroachBiceps channel देखें।\n\n{q} 👇\n\n{x}#AI #CyberFraud #HindiNews #CockroachBiceps',ig,
     f'{body}\n\nपूरा video CockroachBiceps YouTube channel पर देखें (link bio में)।\n\n{q} 👇\n\n{x}#ai #cyberfraud #hindinews #cockroachbiceps',cover,poll))
sh(1,'₹92.54 करोड़ की चोरी','पूरा video आने के 2–3 घंटे बाद',['Bank of Maharashtra से ₹92.54 करोड़ निकले: क्या चोरी AI ने की?','4 दिन, 1,113 बार transfer, 57 बैंकों के खाते: ₹92.54 करोड़ की पूरी कहानी','AI ने बैंक लूटा? police ने अब तक क्या कहा है'],
 '14 से 17 December 2026 के बीच Bank of Maharashtra से 92 करोड़ 54 लाख रुपये निकल गए। 1,113 बार पैसा भेजा गया, 57 अलग-अलग बैंकों के खातों में। 28 December तक police 4 लोगों को गिरफ़्तार कर चुकी थी। चोरी AI ने की, ये police ने अब तक नहीं कहा है।','क्या आपको अपने बैंक की सुरक्षा पर भरोसा है?','NDTV Profit','bank of maharashtra, bank cyber attack, 92 crore, pune police, cyber theft','₹92.54 करोड़: चोरी AI ने की?','चोरी AI ने की?','बैंक पर भरोसा है? हाँ / नहीं')
sh(2,'रात 11 बजे बेटे का phone','अगले दिन सुबह 9–10 बजे',['रात 11 बजे बेटे का phone: “माँ, मैं मुसीबत में हूँ” | नक़ली आवाज़ से बचने के 4 क़दम','आवाज़ बेटे की, पर बेटा नहीं! घर का गुप्त शब्द आज ही तय कीजिए','1930 याद रखिए: AI की नक़ली आवाज़ वाली ठगी से घर को बचाइए'],
 'AI अब आपके अपनों की आवाज़ की नक़ल कर सकता है। चार क़दम याद रखिए: 1. परिवार का एक गुप्त शब्द तय कीजिए। 2. phone काटिए और पुराने number पर ख़ुद call कीजिए। 3. OTP, PIN और screen share किसी को नहीं। 4. पैसा कट जाए तो फ़ौरन बैंक और 1930 पर बताइए।','क्या आपने घर का गुप्त शब्द तय किया? हाँ या नहीं लिखिए, शब्द मत लिखिए','','voice cloning scam, 1930 helpline, otp fraud, family code word, cyber safety','घर के 4 क़दम, ठगी से बचाव','आवाज़ बेटे की, पर बेटा नहीं!','घर का गुप्त शब्द है? हाँ / नहीं')
sh(3,'घर में cash रखो','अगले दिन शाम 7–8 बजे',['Europe का बैंक बोला: घर में cash रखो! नानी सही थीं','2016 में कहा cashless बनो, 2026 में सलाह: घर में नक़द रखो','आटे के डिब्बे वाली नानी, Europe के केंद्रीय बैंक से आगे निकलीं'],
 '21 December 2026 को Europe के केंद्रीय बैंक ECB ने लोगों को सलाह दी कि घर में ज़रूरत भर की नक़दी रखिए, क्योंकि cyber हमले बढ़े हैं। ECB ने ये भी कहा कि पैसा ग़ायब होने का डर नहीं है, तैयारी रुकावट और देरी के लिए है। हमारी नानी-दादी तो ये काम आटे के डिब्बे में पहले से कर रही थीं!','आपकी नानी-दादी पैसे कहाँ छुपाती थीं?','MeridianBrief26 (ECB की तस्वीर: DXR, CC BY-SA 4.0)','ecb, cash at home, notebandi, cashless, nani dadi','नानी सही थीं!','घर में cash रखो!','घर में cash रखते हैं? हाँ / नहीं')
sh(4,'क्या AI इंसानों को ख़त्म कर देगा?','दो दिन बाद शाम 7–8 बजे',['क्या AI इंसानों को ख़त्म कर देगा? AI के godfather की चेतावनी','10 से 20 प्रतिशत: Geoffrey Hinton का डर, Yann LeCun का जवाब','क़यामत कल सुबह नहीं आ रही, पर ख़तरा आपके phone तक आ चुका है'],
 'AI के godfather कहे जाने वाले Geoffrey Hinton ने December 2024 में कहा था कि अगले 30 साल में AI से इंसानों के ख़त्म होने की आशंका 10 से 20 प्रतिशत है। ये उनका अनुमान है। उतने ही बड़े वैज्ञानिक Yann LeCun को ज़रा भी चिंता नहीं है। यानी जिन्होंने AI बनाया, वो ख़ुद एकमत नहीं हैं।','आप किसकी बात मानते हैं, Hinton या LeCun?','60 Minutes','geoffrey hinton, yann lecun, ai danger, ai extinction, nobel','AI के godfather का डर','क्या AI हमें ख़त्म करेगा?','किसकी बात सही? Hinton / LeCun')
CK=['पूरा video, Short 1, Short 3 और Short 4 पहले Unlisted upload करें। Copyright check साफ़ आए, तभी Public करें। इनमें दूसरों के छोटे clips हैं, इसलिए claim न आने की गारंटी नहीं है।',
'YouTube में “Altered or synthetic content” पर पूरे video और Short 1, 2, 3 के लिए Yes चुनें। इनमें AI से बने दृश्य हैं। Short 4 के cover में भी AI की तस्वीर है।',
'Public करने से पहले बैंकों की ताज़ा ख़बर एक बार देख लें: गिरफ़्तारियों की गिनती और बैंकों की संख्या बदल सकती है।',
'Bank of Maharashtra की चोरी को title में “AI ने की” न लिखें, सवाल ही रहने दें। police ने ऐसा नहीं कहा है।',
'पूरा video Public होने के बाद Shorts में [पूरे video का YouTube link] की जगह असली link डालें, और “Related video” चुनें।',
'YouTube Shorts: app में “Thumbnail” से 9:16 cover चुनें। Instagram: “Edit cover”, फिर “Add from camera roll”। Facebook Reels: “Cover”।',
'Thumbnail A मुख्य रखें। B को Test & Compare में लगाएँ।']
U.build(P+'page','Upload Kit – AI वरदान है या विनाश?','AI वरदान है या विनाश?','पूरा video और 4 Shorts। नीचे video या Short चुनें, हर box के साथ Copy button है।',CK,IT)
