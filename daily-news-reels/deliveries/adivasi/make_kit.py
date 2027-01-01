"""Adivasi reel kit in the common format (tools/upload_kit.py) -> page/index.html"""
import os,sys
P=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,P+'../../tools')
import upload_kit as U
SIGN='CockroachBiceps · संवाद से समाधान तक'
Q='सही शब्द कौन सा है: आदिवासी या वनवासी? एक शब्द में लिखिए'
B='28 December 2026 को Lok Sabha में क़रीब 13 घंटे बहस हुई, और सबसे बड़ा झगड़ा एक शब्द पर रहा: आदिवासी या वनवासी। शोर में असली हिसाब दब गया: जंगल की ज़मीन के 54 लाख दावों में से 25 लाख को पट्टा मिला, 18 लाख ख़ारिज हुए और 10 लाख अब भी लटके हैं।'
D='Adani को ज़मीन देने वाली बात Rahul Gandhi का आरोप है; Kiren Rijiju ने इसे झूठ बताया और सबूत माँगे। दावों के आँकड़े 31 October 2026 तक के हैं।'
CR='Video साभार: Sansad TV, India Today\n“सांकेतिक दृश्य · AI” लिखे दृश्य AI से बने हैं।'
SRC='''📚 स्रोत
Rahul Gandhi का भाषण: https://www.youtube.com/watch?v=DI7Qtgj_uLE
बहस और Rijiju का जवाब: https://thefederal.com/category/news/rahul-gandhi-adivasi-vanvasi-tribal-rights-adani-lok-sabha-debate-267744
Jual Oram का बयान: https://theprint.in/india/rahul-gandhi-insulted-tribals-by-calling-them-vanvasi-says-minister-jual-oram/3138804/
Congress के पुराने posts, BJP का दावा: https://www.aninews.in/news/national/politics/he-knows-nothing-bjps-pradeep-bhandari-hits-back-at-rahul-gandhi-after-fierce-debate-in-ls-on-vanvasi-and-adivasi20261228185425/
ज़मीन का आरोप और सबूत की माँग: https://www.deccanherald.com/india/rahul-rijiju-spar-over-tribal-rights-in-lok-sabha-as-congress-claims-bjp-handed-over-adivasi-owned-land-to-adani-4270436
दावों के आँकड़े: https://odishabytes.com/govt-opposition-face-off-in-ls-today-over-tribal-rights-amid-chhattisgarh-unrest/'''
IT=[U.item('reel','Reel','आदिवासी या वनवासी?','शाम 7–9 बजे। पहले Unlisted, copyright check साफ़ आने पर Public',
 [dict(src='Cover_A.jpg',cap='A: मुख्य cover, दोनों नेता',size='1080×1920',v=1),dict(src='Cover_B.jpg',cap='B: परिवार वाला cover',size='1080×1920',v=1)],
 ['आदिवासी या वनवासी? नाम पर 13 घंटे बहस, ज़मीन पर कब? #Shorts','Rahul Gandhi vs Kiren Rijiju: एक शब्द पर संसद में हंगामा | आदिवासी या वनवासी #Shorts','ज़मीन के 10 लाख दावे लटके, संसद नाम पर लड़ती रही | आदिवासी या वनवासी #Shorts'],
 f'{B}\n\n{Q} 👇\n\n{D}\n\n{CR}\n\n{SRC}\n\n{SIGN} | Editor: Ashish Rajora\n#Adivasi #Vanvasi #LokSabha #HindiNews #Shorts',
 'adivasi, vanvasi, adivasi ya vanvasi, rahul gandhi lok sabha, kiren rijiju, jual oram, tribal rights debate, forest rights act 2006, van adhikar kanoon, jungle zameen patta, adani tribal land, lok sabha 28 december 2026, sansad, आदिवासी, वनवासी, वन अधिकार, hindi news, shorts, cockroach biceps',
 f'नाम पर 13 घंटे बहस हो गई। ज़मीन के 10 लाख लटके दावों पर कब होगी?\n\n{Q} 👇\n\nसभी स्रोत description में हैं।',
 f'नाम पर 13 घंटे बहस, ज़मीन पर कब?\n\n{B}\n\n{Q} 👇\n\n{D}\n\n{CR}\n\n{SIGN}\n#Adivasi #Vanvasi #LokSabha #HindiNews #CockroachBiceps',
 'आदिवासी या वनवासी? ज़मीन पर कब?',
 f'नाम पर 13 घंटे बहस, ज़मीन पर कब?\n\n{B}\n\n{Q} 👇\n\n{D}\n\n{CR}\n#adivasi #vanvasi #loksabha #hindinews #cockroachbiceps',
 'आदिवासी या वनवासी?','सही शब्द कौन सा है? आदिवासी / वनवासी')]
CK=['पहले Unlisted upload करें। इसमें Sansad TV और India Today के छोटे clips हैं, इसलिए claim न आने की गारंटी नहीं है। Check साफ़ आए, तभी Public करें।',
'YouTube में “Altered or synthetic content” पर Yes चुनें, क्योंकि reel में AI से बने 4 दृश्य हैं।',
'Adani वाली बात में “आरोप” शब्द हर जगह रहने दें। एक अख़बार ने डेढ़ लाख की जगह 1.15 लाख एकड़ लिखा है।',
'YouTube Shorts: app में “Thumbnail” से cover चुनें। Instagram: “Edit cover”, फिर “Add from camera roll”। Facebook Reels: “Cover”।',
'Cover A मुख्य रखें। Cover B Instagram Story या दूसरे post में लगाएँ।']
U.build(P+'page','Upload Kit – आदिवासी या वनवासी?','आदिवासी या वनवासी?','एक reel, YouTube, Facebook और Instagram के लिए। हर box के साथ Copy button है।',CK,IT)
