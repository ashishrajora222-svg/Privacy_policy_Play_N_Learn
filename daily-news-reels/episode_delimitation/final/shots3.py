"""Shot plan v2 (chairperson feedback): ~33% anchor alone, 10-15% anchor at the side with a card beside him,
the rest full-screen graphics / real footage. Nothing is ever drawn over the anchor. No subtitles: keyword pop-ups only.
Types: face (anchor; zoom = punch-in; kw = keyword pop-ups beside him), side (anchor left + card right),
gfx (full-screen card on the plain background), gfxbig (full-screen big text), broll, img, r3."""
import os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AI = S + "/ai_clips/"; FT = S + "/footage/"
YEL, RED, WHITE = (255, 210, 31), (230, 30, 45), (255, 255, 255)
FILL = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"

# keyword pop-ups on face shots: sentence -> list of (text, style); style y = yellow box, w = white box, r = red box
KW = {5: [("लकीर", "y"), ("आपके घर से होकर", "w")], 7: [("5 पड़ाव", "y")], 14: [("South की आवाज़ कम?", "w")],
      17: [("27 November", "w"), ("Cabinet की मंज़ूरी", "y")], 22: [("\"Tamil Nadu First\"", "y"), ("39 → 59 सीटें", "w")],
      24: [("Lucknow से Ballia", "y")], 32: [("Delimitation Commission", "y")], 33: [("पेच", "r")],
      37: [("सबसे गर्म बहस", "r")], 48: [("असली दाँव?", "y")], 51: [("सबसे अहम पड़ाव", "y")], 54: [("Article 170", "y")],
      59: [("अपने-अपने नेता", "w")], 60: [("नक्शा बनाएगा कौन?", "y")], 61: [("नया Delimitation Commission", "y")], 64: [("चिंता किस बात की?", "w")], 65: [("Assam, 2023", "y")],
      71: [("BJP: \"काम EC का था\"", "w")], 75: [("आरोप है, फ़ैसला नहीं", "r")], 76: [("सबक", "y"), ("लकीर खींचने वाला हाथ", "w")],
      79: [("Ballia तक!", "y")], 82: [("पहली सीढ़ी: संसद", "w")], 89: [("समाधान?", "y")], 90: [("4 बातें", "w")],
      91: [("1. नियम पहले, नक्शा बाद में", "y")], 92: [("जैसे दो ज़िलों को न काटे", "w")], 93: [("2. Data खुला हो", "y")],
      94: [("हर सीट की आबादी online", "w")], 95: [("3. सुनवाई सबके सामने", "y")], 96: [("record / live-stream", "w")],
      98: [("आपत्ति दर्ज करें", "y")], 99: [("लकीर पर हक़", "y"), ("उसका, जो अंदर रहता है", "w")],
      107: [("UP की सीटें बढ़ेंगी", "w")], 108: [("आपकी सीट: लकीर तय करेगी", "y")], 109: [("Draft देखना = आपका हक़", "y")]}

def build_shots(SENT, MAIN_END):
    def a(k): return SENT[k][0]
    def b(k): return SENT[k][1]
    def rv(t0, ks): return [max(0.0, a(k) - t0) for k in ks]
    P = []
    def add(t0, t1, typ, **kw):
        if t1 - t0 > 0.2: P.append({"t0": t0, "t1": t1, "type": typ, **kw})
    # ---- opener ----
    add(a(0), b(0), "r3", src=S + "/raw_delim/r3_141246.mp4", ss=6.6, filt="transpose=2")
    add(a(1), b(2), "img", src=S + "/prop/voter_card_sample_2x.png", hl=(0.28, 0.52, 0.80, 0.62), hl_t=1.2, tag="सांकेतिक (नमूना card)")
    add(a(3), b(3), "broll", src=AI + "AI8_village.mp4", ss=0.5, rate=0.9, tag="सांकेतिक")
    t0 = a(4); add(t0, b(4), "gfx", card={"kind": "ba", "eyebrow": "संविधान संशोधन · 1 DEC LOK SABHA · 3 DEC RAJYA SABHA",
        "title": "UP के लिए क्या बदलेगा", "items": [("लोकसभा", "80", "~120"), ("विधानसभा", "403", "~605")], "stamp": "अनुमान", "reveal": [3.0, 7.0]})
    add(a(5), b(7), "face")
    t0 = a(8); add(t0, b(12), "side", card={"kind": "flow", "title": "आज के 5 पड़ाव", "size": 40, "gap": 112,
        "items": ["कानून में क्या है, UP को क्या मिलेगा?", "सबको डेढ़ गुना, तो लड़ाई किस बात की?", "\"UP बाँटना\": दो आवाज़ें",
                  "लकीर कौन खींचेगा? Assam का सबक", "आगे क्या, और आपके हाथ में क्या?"], "reveal": rv(t0, [8, 9, 10, 11, 12])})
    # ---- April -> December ----
    m = (a(13) + b(13)) / 2
    add(a(13), m, "broll", src=FT + "R4_stalin.mp4", ss=30.0, head=("ANI / THE TRIBUNE", "16 April: Tamil Nadu में काले झंडे"))
    add(m, b(13), "broll", src=FT + "R4b_ndtv.mp4", ss=88.0, filt="crop=680:490:578:122," + FILL, head=("NDTV", "बिल की प्रतियाँ जलाकर विरोध"))
    add(a(14), b(14), "face")
    add(a(15), b(16), "broll", src=FT + "R1_april.mp4", ss=718.0, head=("SANSAD TV / INDIA TODAY", "17 April: दो-तिहाई बहुमत नहीं, बिल गिरा"))
    add(a(17), b(17), "face")
    add(a(18), b(18), "broll", src=FT + "sr_231132.mp4", ss=6.5, head=("SANSAD TV / DNA", "1 December: Lok Sabha 363–166"))
    add(a(19), b(19), "broll", src=FT + "R3_rs.mp4", ss=60.0, head=("DNA", "3 December: Rajya Sabha 177–65"))
    t0 = a(20); add(t0, b(21), "side", card={"kind": "split", "title": "DMK का यू-टर्न",
        "left": ("April", ["बिल की प्रतियाँ जलाईं"], (255, 120, 120)), "right": ("December", ["22 सांसद पक्ष में (रिपोर्ट)"], (120, 230, 150)),
        "reveal": [0.3, max(0.6, a(21) - t0 - 1.0)]})
    add(a(22), b(24), "face")
    # ---- पड़ाव 1 ----
    t0 = a(25); add(t0, b(30), "side", card={"kind": "list", "title": "कानून: मोटा-माटी 4 बातें", "size": 40, "gap": 118,
        "items": ["Lok Sabha अधिकतम 850 (PRS: करीब 824)", "नया नक्शा: 2011 की जनगणना से", "राज्यों का हिस्सा 2051 तक freeze", "एक-तिहाई सीटें महिलाओं की"],
        "reveal": rv(t0, [26, 28, 29, 30])})
    t0 = a(31); add(t0, b(31), "gfx", card={"kind": "ba", "eyebrow": "UTTAR PRADESH · अनुमान (PRS / रिपोर्टें)", "title": "UP के लिए इसका मतलब",
        "items": [("लोकसभा", "80", "~120"), ("विधानसभा", "403", "~605"), ("महिलाओं की सीटें", "", "~40 + ~200")], "stamp": "अनुमान", "reveal": [0.5, 3.0, 6.5]})
    add(a(32), b(33), "face")
    t0 = a(34); add(t0, b(36), "gfx", card={"kind": "ba", "eyebrow": "संविधान · ARTICLE 170", "title": "विधानसभा की अधिकतम सीमा",
        "items": [("सीमा अब तक", "", "500"), ("UP की नई सीटें", "", "~605"), ("नई सीमा", "500", "650")], "reveal": rv(t0, [34, 35, 36])})
    add(a(37), b(37), "face")
    # ---- पड़ाव 2 ----
    t0 = a(38); cd = a(40) - t0
    add(t0, b(41), "gfx", card={"kind": "quiz", "title": "छोटा सा सवाल", "q": "डेढ़ गुना सीटों के बाद Lok Sabha में UP का हिस्सा?",
        "opts": ["बढ़ेगा", "घटेगा", "वही रहेगा"], "cd": cd, "ans": 2, "ans_t": a(41) - t0})
    t0 = a(42); add(t0, b(43), "side", card={"kind": "bars", "title": "Lok Sabha में UP का हिस्सा", "items": [("आज", 14.7), ("डेढ़ गुना बाद", 14.6)],
        "fmt": "{}%", "hi": 1, "reveal": [0.3, 2.0]})
    t0 = a(44); add(t0, b(46), "gfx", card={"kind": "bars", "title": "1 सांसद = कितने लोग (लाख, 2011)", "items": [("UP", 25.0), ("Tamil Nadu", 18.5), ("Kerala", 17.0)],
        "fmt": "{} लाख", "hi": 0, "reveal": [a(45) - t0 + 2.0, a(45) - t0 + 4.0, a(45) - t0 + 5.5]})
    add(a(47), b(47), "broll", src=AI + "AI4_up_aerial.mp4", ss=0.3, rate=0.7, tag="सांकेतिक")
    add(a(48), b(48), "face")
    add(a(49), b(49), "gfxbig", big=[("गिनती में नहीं,", WHITE, 120), ("लकीर में।", YEL, 160)])
    add(a(50), b(50), "broll", src=AI + "AI2_map2.mp4", ss=0.5, rate=0.8, tag="सांकेतिक")
    add(a(51), b(51), "face", like=True)
    # ---- पड़ाव 3 ----
    add(a(52), b(52), "broll", src=FT + "R5_modi.mp4", ss=101.0, head=("DNA", "3 December: PM Modi, BJP headquarters"))
    add(a(53), b(53), "img", src=FT + "R6_akhilesh_hindi.jpg", hl=(0.0, 0.53, 0.96, 0.67), hl_t=2.5, scale=1.0, tag="X: @yadavakhilesh, 3 Dec")
    add(a(54), b(54), "face")
    add(a(55), b(55), "broll", src=FT + "R5_modi.mp4", ss=229.0, head=("DNA", "PM Modi: \"500 पर UP बँट जाता\""))
    t0 = a(56); add(t0, b(58), "gfx", card={"kind": "split", "title": "दो दावे, एक तथ्य",
        "left": ("PM का दावा", ["सीमा 650 करके UP को बँटने से बचाया"], (255, 170, 90)),
        "right": ("विपक्ष का दावा", ["जल्दबाज़ी", "15 साल पुराने आंकड़े", "नक्शा खींचने का तरीका"], (130, 190, 255)),
        "foot": "तथ्य: 605 के लिए सीमा बढ़ानी ही थी · \"बाँटना\" = राजनीतिक आरोप", "reveal": [0.3, 1.5]})
    add(a(59), b(60), "face")
    # ---- पड़ाव 4 ----
    t0 = a(61); add(t0, b(62), "side", card={"kind": "flow", "title": "नया Delimitation Commission", "size": 34, "gap": 118,
        "items": ["अध्यक्ष: SC के मौजूदा या पूर्व जज", "सदस्य: चुनाव आयोग से", "हर राज्य से सांसद-विधायक", "associate member: वोट नहीं"],
        "reveal": [a(62) - t0 + x for x in (0.3, 1.5, 5.5, 10.5)]})
    add(a(63), b(65), "face")
    t0 = a(66); add(t0, b(68), "side", card={"kind": "list", "title": "Assam परिसीमन, 2023", "size": 40, "gap": 112,
        "items": ["कुल सीटें वही: 126 + 14", "19 सीटों के नाम बदले", "ST सीटें 16 → 19", "SC सीटें 8 → 9"], "reveal": rv(t0, [66, 67, 68]) + [a(68) - t0 + 4.0]})
    t0 = a(69); add(t0, b(69), "gfx", card={"kind": "split", "title": "आरोप और जवाब",
        "left": ("Scroll का विश्लेषण", ["मुस्लिम-बहुल ज़िलों में सीटें घटीं"], (255, 170, 90)), "right": ("BJP", ["ये काम Election Commission का था"], (130, 190, 255)), "reveal": [0.3, 1.0]})
    add(a(70), b(70), "broll", src=FT + "R7_assam.mp4", ss=96.0, head=("NORTHEAST LIVE", "Assam 2023: 9 दल Supreme Court पहुँचे"))
    add(a(71), b(71), "face")
    add(a(72), b(74), "broll", src=AI + "AI3_cricket.mp4", ss=0.0, rate=0.75, tag="सांकेतिक")
    add(a(75), b(76), "face")
    add(a(77), b(77), "broll", src=AI + "AI1_map_drawing.mp4", ss=0.3, rate=0.7, tag="सांकेतिक")
    t0 = a(78); t9 = a(79) - t0
    add(t0, b(79), "side", card={"kind": "map", "title": "Editor साहब, ज़ूम!", "src": os.path.dirname(os.path.abspath(__file__)) + "/up_map_ballia.png",
        "keys": [(0.0, 880, 800, 900), (min(1.8, t9 - 0.1), 870, 790, 520), (t9 + 0.3, 870, 790, 520), (t9 + 1.5, 1070, 872, 250)],
        "ring": (1070, 872, t9 + 1.6), "credit": "नक्शा: Wikimedia Commons / Haros, CC BY-SA"})
    t0 = a(81); add(t0, b(81), "gfx", card={"kind": "big", "title": "मिसाल के तौर पर (सांकेतिक)", "items": ["आज: 1 सीट", "कल: 2 हिस्से?"], "size": 110, "gap": 190,
        "hi": [1], "reveal": [0.5, 2.5]})
    # ---- पड़ाव 5 ----
    t0 = a(82); add(t0, b(87), "side", card={"kind": "flow", "title": "आगे का रास्ता", "size": 36, "gap": 96,
        "items": ["संसद: पास", "आधे राज्यों की विधानसभाएँ", "राष्ट्रपति", "Delimitation Commission", "Draft नक्शा + आपत्तियाँ", "लक्ष्य: 2029 चुनाव", "21–30 Dec: Winter Session"],
        "reveal": [0.2] + rv(t0, [83, 84, 84, 85, 86, 87]), "last_hi": True})
    # ---- समाधान (anchor + keyword pop-ups) ----
    add(a(88), b(96), "face")
    add(a(97), b(97), "broll", src=AI + "AI5_notice.mp4", ss=0.3, rate=0.6, tag="सांकेतिक", kw=[("4. Draft खुद देखिए", "y")])
    add(a(98), b(99), "face")
    t0 = a(100); add(t0, b(105), "gfx", card={"kind": "split", "title": "दोनों तरफ़ की दलील",
        "left": ("सरकार", ["50 साल से सीटें नहीं बढ़ीं", "सबको बराबर डेढ़ गुना", "महिलाओं को 1/3"], (120, 230, 150)),
        "right": ("विपक्ष", ["2011 की जनगणना: पुरानी", "7 महीने में लौटा, कम चर्चा", "नक्शे में पारदर्शिता"], (255, 140, 140)),
        "reveal": [0.3, a(103) - t0]})
    add(a(106), MAIN_END, "face")
    P.sort(key=lambda x: x["t0"])
    out = []; t = 0.0
    for s in P:
        if s["t0"] > t + 0.05: out.append({"t0": t, "t1": s["t0"], "type": "face"})
        s["t0"] = max(s["t0"], t); out.append(s); t = s["t1"]
    if t < MAIN_END: out.append({"t0": t, "t1": MAIN_END, "type": "face"})
    # split face shots at sentence starts -> alternate punch-in (jump-cut feel), attach keyword pop-ups
    res = []; n = 0
    starts = sorted(set(round(v[0], 3) for v in SENT.values()))
    for s in out:
        if s["type"] != "face":
            if s.get("kw"): s["kws"] = [(s["t0"] + 0.4, s["t1"], txt, st) for txt, st in s["kw"]]
            res.append(s); continue
        cuts = [s["t0"]] + [x for x in starts if s["t0"] + 1.2 < x < s["t1"] - 1.2] + [s["t1"]]
        for i in range(len(cuts) - 1):
            q = dict(s); q["t0"], q["t1"] = cuts[i], cuts[i + 1]
            if "zoom" not in s: q["zoom"] = 1.0 if n % 2 == 0 else 1.14
            q["like"] = s.get("like") and i == 0
            n += 1; res.append(q)
    # keyword pop-ups by sentence (only on face shots)
    for k, kws in KW.items():
        if k not in SENT: continue
        sa, sb = SENT[k]
        for s in res:
            if s["type"] == "face" and s["t0"] - 0.05 <= sa < s["t1"]:
                s.setdefault("kws", [])
                for i, (txt, st) in enumerate(kws):
                    t_on = sa + 0.35 + i * min(1.2, (sb - sa) * 0.35)
                    s["kws"].append((t_on, min(s["t1"], sb + 1.5), txt, st))
    return res
