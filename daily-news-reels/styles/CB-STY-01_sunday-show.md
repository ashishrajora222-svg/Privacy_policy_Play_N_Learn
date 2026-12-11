# CB-STY-01 · Sunday Show · v1.0
- **Type:** LONG-16x9 (YouTube long video, 10–15 min, single topic explainer)
- **Status:** approved by chairperson, 8 Dec 2026 ("its final, good work")
- **पहला episode:** परिसीमन (Delimitation) – UP angle, Final v3 (12:00)
- **Code:** `episode_delimitation/final/` (final3.py, shots3.py, theme2.py, keyer.py, mix3.py, patch3.py, assemble3.sh, run_v3.sh) + `episode_delimitation/recut4.py`, `render.py`, `sent_timeline.py`

## 1. Screen balance (सबसे ज़रूरी)
| Layout | हिस्सा | कब |
|---|---|---|
| सिर्फ़ anchor (face) | ~30% | hook, अपनी राय, व्यंग्य, समाधान, निष्कर्ष |
| Anchor बाईं तरफ़ + GFX card दाईं तरफ़ (side) | ~25% | जहाँ anchor समझा रहा है: list, timeline, छोटे chart, नक्शा |
| पूरी screen GFX / असली footage / AI clip | ~45% | आंकड़े, quiz, बहस (split), खबर का footage |
- **कभी भी anchor के ऊपर कोई card/GFX नहीं।** या तो पूरी screen GFX, या anchor के बगल में।
- Face shots में वाक्य बदलते ही हल्का punch-in zoom (1.0 ↔ 1.14), jump-cut जैसा।

## 2. Background और theme
- गहरा नीला → maroon gradient, vignette, कोई लकीर नहीं।
- नीचे UP धरोहरों की lilac skyline: ताजमहल, आगरा किला, बुलंद दरवाज़ा, बड़ा इमामबाड़ा, रूमी दरवाज़ा, सारनाथ स्तूप, बनारस घाट (vidIQ AI illustration, `final/monuments_raw.jpg`, theme2.py)। दूसरे राज्य की कहानी हो तो उस राज्य की धरोहरें लें; कोई धार्मिक या राजनीतिक रूप से संवेदनशील इमारत नहीं।
- Full-screen GFX पर सादा gradient (`bg_plain.png`), monuments नहीं।
- Logo नीचे-दाएँ।

## 3. Text और fonts
- **Captions/subtitles नहीं।**
- **Keyword pop-ups:** मुख्य शब्द anchor के बाईं तरफ़, कभी चेहरे या शरीर पर नहीं। Pop animation के साथ हल्की "pop" आवाज़।
  - Box पीला (मुख्य), सफ़ेद (सहायक) या लाल (चेतावनी/पेच)।
  - Font Khand Bold; Latin/अंक Inter ExtraBold।
- **Card titles:** Khand, पीला, नीचे छोटी लाल पट्टी।
- **Body text:** Mukta ExtraBold; अंक Inter ExtraBold।
- Fonts: `scratchpad/fonts` (Google Fonts, OFL)। नए session में fonts.googleapis.com / fonts.gstatic.com से दोबारा लें।

## 4. GFX के प्रकार
- `ba`: पहले → बाद tiles (80 → ~120), "अनुमान" का ठप्पा
- `flow`: क्रमांक वाली timeline
- `list` / `check`: बिंदु / checklist
- `bars`: छोटे bar chart
- `split`: दो पक्ष, आमने-सामने
- `quiz`: 3-2-1 countdown, फिर 1.5 सेकंड का असली ठहराव, फिर जवाब हरे में
- `big`: बड़ा punchline text (impact sound के साथ)
- `map`: असली नक्शे पर zoom/pan, फिर पीला घेरा (Wikimedia, credit नीचे)
- **Footage पर news-style headline पट्टी:** लाल source tag (channel का नाम) + सफ़ेद पट्टी में हिंदी headline।
- AI clips पर "सांकेतिक" tag।
- बीच में एक बार "LIKE करें" pop-up।

## 5. आवाज़ और रफ़्तार
- Raw → WPE dereverb + chain.txt (noise, EQ, de-ess, compression) → loudnorm -16 LUFS।
- **एक-सी रफ़्तार:** लक्ष्य ~5.9 syllable/सेकंड, speed 1.0–1.32x, पड़ोसी हिस्सों से औसत करके smooth। ठहराव हर तरफ़ +0.10 s।
- Retake और दोहराव हटें, improvisation रहें। Final से पहले संदिग्ध जगहों का दोबारा transcript निकालकर जाँचें।

## 6. Music और SFX
- Music bed -20 dB, आवाज़ पर sidechain duck (ratio 7)। सुनाई दे, पर हल्ला नहीं।
- SFX हल्के:
  - full-screen पर जाते समय whoosh -24 dB
  - keyword pop -21 dB
  - quiz में tick/ding
  - stamp/punchline पर impact
  - बड़े मोड़ पर एक sting

## 7. ढाँचा
1. Cold open (prop/footage)
2. Hook
3. Brand intro (`comp/intro16.mp4`, opener के बाद)
4. "आज के पड़ाव" side card
5. पड़ाव-दर-पड़ाव
6. समाधान (keyword pop-ups)
7. दोनों पक्षों की दलील
8. सीधा निष्कर्ष, "नमस्कार, आप देख रहे हैं Cockroach Biceps।"
9. 6 s end screen (Subscribe + comment prompt)

## 7b. Promo pack (thumbnail + Reels)
- **Video thumbnail 16:9:** दो versions, A = Sunday Show look (gradient, धरोहरें, नक्शा, सवाल वाला headline) और B = लाल-पीला news look। Chairperson चुनते हैं।
- **Reels 9:16:**
  - 45–75 s के हिस्से final video से (`promo/make_reels.py`)।
  - ऊपर title, बीच में episode picture (1080x608), नीचे बड़े captions: Khand, 2-3 शब्द, अंक और key words पीले।
  - Reels में captions ज़रूरी हैं; long video में नहीं।
  - Caption timing: हर वाक्य की खिड़की में whisper + script alignment। अंक शब्दों में मिलाए जाते हैं। जो हिस्सा बोला ही नहीं गया, वह caption में नहीं।
  - अंत में 3 s का "पूरी video देखें" card।
- **Viral word Roman में:** thumbnail, covers और Reel tag पर "परिसीमन" की जगह "DELIMITATION" (Roman, Inter Black) लिखें। Chairperson, 8 Dec: "वो वर्ड वायरल है"।
- **Reel covers:** UPPSC v4 format (`promo/covers.py`); हर cover की theme photo और props कहानी के हिसाब से अलग।

## 8. Shoot
- Phone edit-app की virtual green screen, landscape। File ghumi aati hai → `transpose=2`।
- Key colour 0x16A64F (`keyer.py`)।

## बदलाव
- v1.0 (8 Dec 2026): परिसीमन Final v3 से बना। v1 → v3 में chairperson के सुधार:
  - anchor के ऊपर GFX नहीं
  - captions हटाए, keyword pop-ups आए
  - एक-सी रफ़्तार
  - monuments background
  - side-by-side balance
  - नक्शा zoom
  - music थोड़ा ऊपर
