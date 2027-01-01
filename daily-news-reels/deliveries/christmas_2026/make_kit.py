"""Christmas wish (27 s, made by the chairperson) -> page/index.html"""
import os,sys
P=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,P+'../../tools')
import upload_kit as U
Q='आप ये Christmas किसके साथ मना रहे हैं? Comment में लिखिए 👇'
IT=[U.item('video','Christmas video','Merry Christmas · CockroachBiceps परिवार की तरफ़ से','25 December, जितनी जल्दी हो सके। अगले दिन इसका असर नहीं रहेगा।',[dict(src='cover_9x16.jpg',cap='Shorts · Reels · Story',size='1080×1920',v=1)],
['Merry Christmas! 🎄 CockroachBiceps परिवार की तरफ़ से शुभकामनाएँ #Shorts','साल भर ख़बरें, आपके लिए बस एक दुआ: Merry Christmas 🎅 #Shorts','Merry Christmas 2026 🎄 ख़ुश रहिए, सलामत रहिए | CockroachBiceps #Shorts'],
f'''CockroachBiceps परिवार की तरफ़ से आपको और आपके परिवार को Merry Christmas! 🎄

ये Christmas आपके घर में शांति, ख़ुशी और उम्मीद लेकर आए। ख़ुश रहिए, सलामत रहिए।

साल भर आपने हमारी ख़बरें देखीं, सवाल पूछे और अपनी राय दी, इसके लिए दिल से शुक्रिया। ❤️

{Q}

इस video के दृश्य AI से बने हैं।
CockroachBiceps · संवाद से समाधान तक
#MerryChristmas #Christmas2026 #CockroachBiceps #Shorts''',
'merry christmas, merry christmas 2026, christmas 2026, christmas wishes, christmas wishes in hindi, happy christmas, christmas status, christmas shorts, santa claus, christmas tree, क्रिसमस, मेरी क्रिसमस, क्रिसमस की शुभकामनाएँ, cockroachbiceps, cockroach biceps',
'आप सबको Merry Christmas! 🎄 '+Q,
f'''🎄 Merry Christmas!

CockroachBiceps परिवार की तरफ़ से आपको और आपके परिवार को Christmas की हार्दिक शुभकामनाएँ। आपके घर में शांति, ख़ुशी और उम्मीद बनी रहे।

{Q}

#MerryChristmas #Christmas2026 #CockroachBiceps''',
'Merry Christmas 🎄 CockroachBiceps परिवार की तरफ़ से',
f'''Merry Christmas! 🎄🎅
आपको और आपके परिवार को शांति, ख़ुशी और उम्मीद मिले। ख़ुश रहिए, सलामत रहिए।

{Q}
जिसे wish करना है, उसे ये Reel भेज दीजिए ❤️

#MerryChristmas #Christmas2026 #ChristmasWishes #ReelsIndia #CockroachBiceps''','Merry Christmas 🎄','Christmas कैसे मना रहे हैं?  घर पर 🏠 / बाहर 🎉')]
CK=['14 से 17 सेकंड पर ग़लत text “LHES I SN BERY” दिख रहा है और “Merry Christmas” दो बार लिखा है। हो सके तो upload से पहले ये हिस्सा ठीक करें।',
'पहले और आख़िरी दृश्यों में नीचे दाईं तरफ़ AI tool का चमकता निशान दिखता है।',
'YouTube Shorts: app में “Thumbnail” से 9:16 image चुनें। Instagram: “Edit cover”, फिर “Add from camera roll”। Facebook Reels: “Cover” में 9:16 image।',
'YouTube में “Altered or synthetic content” का सवाल आए, तो उसकी शर्त पढ़कर चुनें। ये video साफ़ तौर पर animation है; Yes चुनने में नुक़सान नहीं है।',
'Video का संगीत किस library से है, ये देख लें। Upload के बाद YouTube का copyright check साफ़ आए, तभी Public करें।']
U.build(P+'page','Upload Kit – Merry Christmas','Merry Christmas','CockroachBiceps परिवार की तरफ़ से 27 सेकंड का Christmas video। Cover, title, description और tags, हर box के साथ Copy button है।',CK,IT)
