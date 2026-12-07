"""Shot plan for the Delimitation UP episode (sentence indices from script v2.7)."""
import json, os, re
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AI = S + "/ai_clips/"; FT = S + "/footage/"
YEL, RED, WHITE = (255, 210, 31), (230, 30, 45), (255, 255, 255)
SCRIPT = json.load(open(S + "/raw_delim/script_sents.json"))
FILL = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
SUBS = []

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
    t0 = a(4); add(t0, b(4), "cardfull", card={"kind": "big", "title": "1 Dec Lok Sabha · 3 Dec Rajya Sabha: पास",
        "items": ["लोकसभा: 80 → करीब 120", "विधानसभा: 403 → करीब 605"], "hi": [0, 1], "size": 84, "gap": 170, "stamp": "अनुमान",
        "reveal": [3.0, 7.0]})
    add(a(5), b(5), "face")
    add(a(6), b(7), "face")
    t0 = a(8); add(t0, b(12), "side", card={"kind": "flow", "title": "आज के 5 पड़ाव", "size": 40, "gap": 112,
        "items": ["कानून में क्या है, UP को क्या मिलेगा?", "सबको डेढ़ गुना, तो लड़ाई किस बात की?", "\"UP बाँटना\": दो आवाज़ें",
                  "लकीर कौन खींचेगा? Assam का सबक", "आगे क्या, और आपके हाथ में क्या?"], "reveal": rv(t0, [8, 9, 10, 11, 12])})
    # ---- April -> December ----
    m = (a(13) + b(13)) / 2
    add(a(13), m, "broll", src=FT + "R4_stalin.mp4", ss=30.0, tag="Namakkal, 16 April · ANI / The Tribune")
    add(m, b(13), "broll", src=FT + "R4b_ndtv.mp4", ss=88.0, filt="crop=680:490:578:122," + FILL, tag="बिल की प्रति जलाकर विरोध · NDTV")
    add(a(14), b(14), "face")
    add(a(15), b(16), "broll", src=FT + "R1_april.mp4", ss=718.0, tag="17 April · Sansad TV / India Today")
    t0 = a(17); add(t0, b(17), "side", card={"kind": "flow", "title": "सात महीने बाद", "size": 44, "gap": 120,
        "items": ["27 Nov: Cabinet की मंज़ूरी", "1 Dec: Lok Sabha 363–166", "3 Dec: Rajya Sabha 177–65"], "reveal": [0.3, 1.2, 2.1], "last_hi": True})
    add(a(18), b(18), "broll", src=FT + "sr_231132.mp4", ss=6.5, tag="1 Dec · Sansad TV / DNA")
    add(a(19), b(19), "broll", src=FT + "R3_rs.mp4", ss=60.0, tag="3 Dec · Rajya Sabha · DNA")
    t0 = a(20); add(t0, b(21), "side", card={"kind": "split", "title": "DMK का यू-टर्न",
        "left": ("April", ["बिल की प्रतियाँ जलाईं"], (255, 120, 120)), "right": ("December", ["22 सांसद पक्ष में (रिपोर्ट)"], (120, 230, 150)),
        "reveal": [0.3, max(0.6, a(21) - t0 - 1.0)]})
    t0 = a(22); add(t0, b(22), "side", card={"kind": "big", "title": "Stalin: \"Tamil Nadu First\"", "items": ["TN: 39 → 59 सीटें", "हिस्सा 2051 तक सुरक्षित"],
        "size": 64, "gap": 130, "hi": [0], "reveal": [1.0, 3.0]})
    add(a(23), b(24), "face")
    # ---- पड़ाव 1 ----
    t0 = a(25); add(t0, b(30), "side", card={"kind": "list", "title": "कानून: मोटा-माटी 4 बातें", "size": 42, "gap": 118,
        "items": ["Lok Sabha अधिकतम 850 (PRS: करीब 824)", "नया नक्शा: 2011 की जनगणना से", "राज्यों का हिस्सा 2051 तक freeze", "एक-तिहाई सीटें महिलाओं की"],
        "reveal": rv(t0, [26, 28, 29, 30])})
    t0 = a(31); add(t0, b(31), "cardfull", card={"kind": "big", "title": "UP के लिए (अनुमान)",
        "items": ["लोकसभा 80 → 120", "विधानसभा 403 → 605", "महिलाएँ: ~40 + ~200 सीटें"], "size": 78, "gap": 150, "hi": [0, 1], "stamp": "अनुमान",
        "reveal": [0.5, 3.0, 6.5]})
    add(a(32), b(33), "face")
    t0 = a(34); add(t0, b(36), "side", card={"kind": "big", "title": "Article 170 का पेच", "items": ["अधिकतम: 500", "UP: 605 > 500", "नई सीमा: 650"],
        "size": 70, "gap": 150, "hi": [2], "reveal": rv(t0, [34, 35, 36])})
    add(a(37), b(37), "face")
    # ---- पड़ाव 2 ----
    t0 = a(38); cd = a(40) - t0
    add(t0, b(41), "cardfull", card={"kind": "quiz", "title": "छोटा सा सवाल", "q": "डेढ़ गुना सीटों के बाद Lok Sabha में UP का हिस्सा?",
        "opts": ["बढ़ेगा", "घटेगा", "वही रहेगा"], "cd": cd, "ans": 2, "ans_t": a(41) - t0})
    t0 = a(42); add(t0, b(43), "cardfull", card={"kind": "bars", "title": "Lok Sabha में UP का हिस्सा", "items": [("आज", 14.7), ("डेढ़ गुना बाद", 14.6)],
        "fmt": "{}%", "hi": 1, "reveal": [0.3, 2.0]})
    t0 = a(44); add(t0, b(46), "side", card={"kind": "bars", "title": "1 सांसद = कितने लोग (लाख)", "items": [("UP", 25.0), ("Tamil Nadu", 18.5), ("Kerala", 17.0)],
        "fmt": "{} लाख", "hi": 0, "reveal": [a(45) - t0 + 2.0, a(45) - t0 + 4.0, a(45) - t0 + 5.5]})
    add(a(47), b(47), "broll", src=AI + "AI4_up_aerial.mp4", ss=0.3, rate=0.7, tag="सांकेतिक")
    add(a(48), b(48), "face")
    add(a(49), b(49), "face", big=[("गिनती में नहीं,", WHITE, 110), ("लकीर में।", YEL, 140)])
    add(a(50), b(50), "broll", src=AI + "AI2_map2.mp4", ss=0.5, rate=0.8, tag="सांकेतिक")
    add(a(51), b(51), "face")
    # ---- पड़ाव 3 ----
    add(a(52), b(52), "broll", src=FT + "R5_modi.mp4", ss=101.0, tag="PM Modi, BJP HQ, 3 Dec · DNA")
    add(a(53), b(53), "img", src=FT + "R6_akhilesh_hindi.jpg", hl=(0.0, 0.53, 0.96, 0.67), hl_t=2.5, scale=1.0, tag="X: @yadavakhilesh, 3 Dec")
    add(a(54), b(54), "face")
    add(a(55), b(55), "broll", src=FT + "R5_modi.mp4", ss=229.0, tag="PM Modi, BJP HQ · DNA")
    t0 = a(56); add(t0, b(58), "side", card={"kind": "split", "title": "दो दावे, एक तथ्य",
        "left": ("PM का दावा", ["सीमा 650 करके UP को बँटने से बचाया"], (255, 170, 90)),
        "right": ("विपक्ष का दावा", ["जल्दबाज़ी", "15 साल पुराने आंकड़े", "नक्शा खींचने का तरीका"], (130, 190, 255)),
        "foot": "तथ्य: 605 के लिए सीमा बढ़ानी ही थी · \"बाँटना\" = राजनीतिक आरोप", "reveal": [0.3, 1.5]})
    add(a(59), b(60), "face")
    # ---- पड़ाव 4 ----
    t0 = a(61); add(t0, b(62), "side", card={"kind": "flow", "title": "Delimitation Commission (रिपोर्टों के मुताबिक)", "size": 40, "gap": 120,
        "items": ["अध्यक्ष: Supreme Court के जज", "सदस्य: चुनाव आयोग", "हर राज्य से सांसद-विधायक", "associate member: वोट नहीं"],
        "reveal": [0.3, 6.0, 10.0, 15.0]})
    add(a(63), b(65), "face")
    t0 = a(66); add(t0, b(68), "side", card={"kind": "list", "title": "Assam परिसीमन, 2023", "size": 44, "gap": 112,
        "items": ["कुल सीटें वही: 126 + 14", "19 सीटों के नाम बदले", "ST सीटें 16 → 19", "SC सीटें 8 → 9"], "reveal": rv(t0, [66, 67, 68]) + [a(68) - t0 + 4.0]})
    t0 = a(69); add(t0, b(69), "side", card={"kind": "split", "title": "आरोप और जवाब",
        "left": ("Scroll का विश्लेषण", ["मुस्लिम-बहुल ज़िलों में सीटें घटीं"], (255, 170, 90)), "right": ("BJP", ["ये काम Election Commission का था"], (130, 190, 255)), "reveal": [0.3, 1.0]})
    add(a(70), b(70), "broll", src=FT + "R7_assam.mp4", ss=96.0, tag="Assam 2023 · Northeast Live")
    add(a(71), b(71), "face")
    add(a(72), b(74), "broll", src=AI + "AI3_cricket.mp4", ss=0.0, rate=0.75, tag="सांकेतिक")
    add(a(75), b(76), "face")
    add(a(77), b(77), "broll", src=AI + "AI1_map_drawing.mp4", ss=0.3, rate=0.7, tag="सांकेतिक")
    add(a(78), b(79), "face")
    t0 = a(81); add(t0, b(81), "cardfull", card={"kind": "big", "title": "मिसाल के तौर पर (सांकेतिक)", "items": ["आज: 1 सीट", "कल: 2 हिस्से?"], "size": 96, "gap": 170,
        "hi": [1], "reveal": [0.5, 2.5]})
    # ---- पड़ाव 5 ----
    t0 = a(82); add(t0, b(87), "side", card={"kind": "flow", "title": "आगे का रास्ता", "size": 38, "gap": 100,
        "items": ["संसद: पास", "आधे राज्यों की विधानसभाएँ", "राष्ट्रपति", "Delimitation Commission", "Draft नक्शा + आपत्तियाँ", "लक्ष्य: 2029 चुनाव", "21–30 Dec: Winter Session"],
        "reveal": rv(t0, [82, 83, 84, 84, 85, 86, 87]), "last_hi": True})
    # ---- समाधान ----
    add(a(88), b(91), "face")
    t0 = a(92); add(t0, b(96), "side", card={"kind": "check", "title": "समाधान: 4 बातें", "size": 42, "gap": 120,
        "items": ["नियम पहले, नक्शा बाद में", "Data खुला हो", "सुनवाई सबके सामने", "Draft देखें, आपत्ति दर्ज करें"], "reveal": [0.3] + rv(t0, [93, 95]) + [a(97) - t0]})
    add(a(97), b(97), "broll", src=AI + "AI5_notice.mp4", ss=0.3, rate=0.6, tag="सांकेतिक")
    add(a(98), b(99), "face")
    t0 = a(100); add(t0, b(105), "side", card={"kind": "split", "title": "दोनों तरफ़ की दलील",
        "left": ("सरकार", ["50 साल से सीटें नहीं बढ़ीं", "सबको बराबर डेढ़ गुना", "महिलाओं को 1/3"], (120, 230, 150)),
        "right": ("विपक्ष", ["2011 की जनगणना: पुरानी", "7 महीने में लौटा, कम चर्चा", "नक्शे में पारदर्शिता"], (255, 140, 140)),
        "reveal": [0.3, a(103) - t0]})
    add(a(106), MAIN_END, "face")
    P.sort(key=lambda x: x["t0"])
    # fill holes with face
    out = []; t = 0.0
    for s in P:
        if s["t0"] > t + 0.05: out.append({"t0": t, "t1": s["t0"], "type": "face"})
        s["t0"] = max(s["t0"], t); out.append(s); t = s["t1"]
    if t < MAIN_END: out.append({"t0": t, "t1": MAIN_END, "type": "face"})
    # subtitles from the script text
    for k, (sa, sb) in sorted(SENT.items()):
        txt = re.sub(r"\*\*", "", SCRIPT[k]["t"]); ws = txt.split(); chunks, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) >= 7 or w.endswith((",", "।", "?", ":")) and len(cur) >= 3: chunks.append(" ".join(cur)); cur = []
        if cur: chunks.append(" ".join(cur))
        tot = sum(len(c) for c in chunks); x = sa
        for c in chunks:
            d = (sb - sa) * len(c) / tot; SUBS.append((x, x + d, c)); x += d
    return out
