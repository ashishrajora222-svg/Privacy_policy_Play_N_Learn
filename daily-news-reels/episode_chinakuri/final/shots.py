"""Chinakuri shot plan (देशभक्त.1). Anchors are source times (file, sec) mapped through pieces.json.
Types: face, side (anchor left + card right), gfx (full-screen card), gfxbig (big text), broll, img.
Nothing is drawn over the anchor; no subtitles, keyword pop-ups only."""
import os
from tmap import T
YEL, RED, WHITE = (255, 210, 31), (230, 30, 45), (255, 255, 255)
GREY = (200, 200, 210)
FT = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/chk_ft/"
CROP = "crop=1066:600:150:118,scale=1920:1080"
REFRAIN = [("चेतावनी ऊपर तक पहुँची थी,", WHITE, 92), ("जवाब नीचे कभी नहीं आया।", YEL, 104)]

def build_shots(MAIN_END):
    P = []
    def add(t0, t1, typ, **kw):
        if t1 - t0 > 0.2: P.append({"t0": t0, "t1": t1, "type": typ, **kw})
    def kw(items):   # [(file, src_on, text, style, dur)]
        return [(T(f, s), T(f, s) + d, txt, st) for f, s, txt, st, d in items]
    def rv(t0, pts): return [max(0.0, T(f, s) - t0) for f, s in pts]
    A = lambda s: T("a", s); B = lambda s: T("b", s); C = lambda s: T("c", s)

    # ---------- cold open ----------
    t0 = A(11.0); add(t0, A(49.4), "gfx", card={"kind": "letter", "src": "स्रोत: The Federal · यूनियन की चिट्ठी", "date": "11 Dec 2026",
        "lines": ["Kulti, पश्चिम बंगाल: खदान मज़दूरों की यूनियन ने ECL, DGMS और श्रम अधिकारियों को लिखा",
                  "खदान में methane gas जमा हो रही है", "काम ख़तरनाक तरीके से हो रहा है", "तुरंत जाँच की जाए"],
        "hi": 3, "rot": -1.2})
    t0 = A(49.4); add(t0, A(55.8), "gfx", card={"kind": "ba", "eyebrow": "CHINAKURI NO. 3 · KULTI", "title": "चिट्ठी के सिर्फ़ 2 दिन बाद",
        "items": [("चिट्ठी → धमाका", "11 Dec", "13 Dec, शाम")], "stamp": "2 दिन", "reveal": [0.6]})
    t0 = A(64.0); add(t0, A(78.2), "side", card={"kind": "big", "title": "धमाके में मौतें", "items": ["42", "19 Dec की रिपोर्टों तक"],
        "size": 150, "gap": 170, "hi": [0], "reveal": [0.5, 1.6]})
    add(A(55.8), A(63.9), "broll", src=FT + "r1.mp4", ss=34.0, filt=CROP, tag="Asansol · 13 Dec की रात")
    add(A(78.2), A(85.9), "broll", src=FT + "r2.mp4", ss=5.0, filt=CROP, tag="Chinakuri · 15 Dec")
    add(A(85.9), A(7.4), "gfxbig", big=REFRAIN)
    add(A(7.4), A(93.6), "face", kws=kw([("a", 7.5, "आशीष राजौरा", "y", 2.2)]))
    # ---------- बड़ा सवाल ----------
    t0 = A(93.6); add(t0, A(111.5), "side", card={"kind": "big", "eyebrow": "परिवारों का आरोप", "title": "हादसा या हत्या?",
        "items": ["“ये हादसा नहीं,", "हत्या है”"], "size": 84, "gap": 120, "reveal": [rv(t0, [("a", 96.9)])[0], rv(t0, [("a", 99.0)])[0]],
        "stamp": "पहले सबूत देखिए"})
    add(A(111.5), A(130.0), "face", kws=kw([("a", 117.0, "पहले से चेतावनी", "y", 3.0), ("a", 123.0, "रोकने का पूरा मौका", "w", 3.5),
                                            ("a", 127.4, "सरकार ने गँवाया", "r", 2.5)]))
    t0 = A(131.8); add(t0, A(150.5), "gfx", card={"kind": "flow", "title": "आज के 5 सवाल", "size": 48, "gap": 120,
        "items": ["खदान के अंदर क्या हुआ?", "चेतावनी क्यों अनसुनी हुई?", "खदान नई कंपनी को कैसे मिली?",
                  "मौत के काम के लिए सिर्फ़ ₹500 क्यों?", "अब क्या बदलना चाहिए?"],
        "reveal": rv(t0, [("a", 136.2), ("a", 138.5), ("a", 140.3), ("a", 143.0), ("a", 147.4)])})
    # ---------- सवाल 1 ----------
    add(A(150.5), A(153.0), "gfxbig", big=[("सवाल 1", YEL, 70), ("खदान के अंदर क्या हुआ?", WHITE, 96)])
    t0 = A(153.0); add(t0, A(175.5), "side", card={"kind": "list", "title": "Chinakuri No. 3", "size": 42, "gap": 120,
        "items": ["DGMS: \"Degree-III gassy mine\"", "methane सबसे ज़्यादा", "करीब 2 साल बंद, फिर खुली (PTI)"],
        "reveal": rv(t0, [("a", 156.1), ("a", 162.1), ("a", 167.0)])})
    add(A(175.5), A(189.5), "gfx", card={"kind": "meter", "head": "Methane: न रंग, न गंध", "foot": "एक छोटी चिंगारी भी काफ़ी"})
    t0 = A(189.5); add(t0, A(203.5), "gfx", card={"kind": "mine", "head": "जानकारों का अंदाज़ा", "gas": 0.5,
        "blast": rv(t0, [("a", 194.8)])[0], "blast_txt": "methane भड़की + कोयले की धूल"})
    add(A(203.5), A(217.9), "face", kws=kw([("a", 209.6, "रसोई में gas leak", "w", 3.0), ("a", 215.2, "\"एक बार माचिस जलाकर देखो\"", "y", 3.0)]))
    t0 = A(217.9); add(t0, A(227.5), "gfx", card={"kind": "mine", "head": "खदान की माचिस = blasting", "gas": 0.0,
        "blast": 1.6, "blast_txt": "blasting"})
    t0 = A(227.5); add(t0, A(236.0), "gfx", card={"kind": "mine", "head": "धमाके के बाद", "co": 0.4,
        "levels": [("Level 3", 0.25), ("Level 9", 0.55), ("Level 13: बचाव टीम यहीं अटकी", 0.85)]})
    add(A(236.0), A(242.5), "broll", src=FT + "r1.mp4", ss=127.0, filt=CROP, tag="बचाव टीमें · Chinakuri")
    # ---------- सवाल 2 ----------
    add(A(242.5), A(245.0), "gfxbig", big=[("सवाल 2", YEL, 70), ("चेतावनी थी, तो सुनी क्यों नहीं?", WHITE, 92)])
    add(A(245.0), A(258.8), "gfx", card={"kind": "letter", "src": "स्रोत: The Federal (ground report)", "date": "11 Dec 2026",
        "lines": ["यूनियन अध्यक्ष Sudipta Pal ने ECL और DGMS को लिखा", "माँग: तुरंत safety inspection"], "hi": 1, "rot": 1.4})
    add(A(258.8), A(269.8), "face", kws=kw([("a", 262.0, "बार-बार शिकायत", "y", 3.0), ("a", 265.5, "अनसुनी", "r", 2.5)]))
    t0 = A(269.8); add(t0, A(294.0), "gfx", card={"kind": "bars", "eyebrow": "मज़दूरों का आरोप (PTI से बातचीत)", "title": "एक shift में कितने blast",
        "items": [("ECL के समय", 4.5), ("निजी कंपनी के बाद", 15.5)], "fmt": "", "hi": 1,
        "reveal": rv(t0, [("a", 275.5), ("a", 281.3)])})
    t0 = A(294.0); add(t0, A(311.3), "side", card={"kind": "flow", "title": "काग़ज़ पर दर्ज", "size": 44, "gap": 130, "last_hi": True,
        "items": ["11 Dec: चिट्ठी सरकारी दफ़्तरों तक", "13 Dec: धमाका"], "reveal": rv(t0, [("a", 305.5), ("a", 307.0)])})
    add(A(311.3), A(320.2), "gfxbig", big=REFRAIN)
    t0 = A(320.2); add(t0, A(330.5), "side", card={"kind": "big", "eyebrow": "खदानों की निगरानी", "title": "DGMS किसका?",
        "items": ["केंद्र सरकार", "श्रम मंत्रालय"], "size": 80, "gap": 120, "hi": [0], "reveal": [1.5, 3.5]})
    add(A(330.5), A(348.6), "gfx", card={"kind": "chairs", "head": "DGMS: जाँच अफ़सरों के पद (January 2025)", "total": 269, "empty": 87,
        "src": "स्रोत: Business Standard"})
    add(A(348.6), A(358.5), "face", zoom=1.08, kws=kw([("a", 350.5, "ख़ुद कमज़ोर रखा", "r", 3.5)]))
    # ---------- सवाल 3 ----------
    add(A(358.5), A(361.6), "gfxbig", big=[("सवाल 3", YEL, 70), ("कुछ ही दिन पुरानी कंपनी को खदान कैसे मिली?", WHITE, 74)])
    t0 = A(361.6); add(t0, A(400.6), "gfx", card={"kind": "timeline", "title": "इतिहास का आईना",
        "items": [("1958", "Chinakuri में धमाका, करीब 176 मौतें · खदान निजी कंपनी की", True), ("1973", "कोयला खदानों का राष्ट्रीयकरण पूरा"),
                  ("2020s", "MDO: चलाने का काम फिर निजी हाथों में", True)],
        "reveal": rv(t0, [("a", 365.5), ("a", 389.2), ("a", 394.9)])})
    t0 = A(400.6); add(t0, B(4.0), "side", card={"kind": "split", "title": "MDO मॉडल",
        "left": ("खदान का मालिक", ["ECL", "(केंद्र सरकार की कंपनी)"], (120, 170, 255)),
        "right": ("चलाने वाला", ["निजी कंपनी"], (255, 120, 120)), "reveal": [rv(t0, [("a", 405.5)])[0], rv(t0, [("a", 410.5)])[0]]})
    add(B(4.0), B(19.2), "face", kws=kw([("b", 15.3, "BKB Transport", "y", 3.4), ("b", 17.2, "नाम याद रखिए", "w", 2.2)]))
    t0 = B(19.2); add(t0, B(47.0), "gfx", card={"kind": "timeline", "title": "सबूत की कड़ियाँ · 1",
        "items": [("24 Mar 2022", "BCCL ने BKB Transport पर 2 साल की रोक लगाई (Indian PSU)", True),
                  ("23 Dec 2022", "उसी रोक के दौरान ECL ने 25 साल का ठेका दिया (Lok Sabha में मंत्रालय का जवाब)", True)],
        "reveal": rv(t0, [("b", 19.3), ("b", 35.6)])})
    t0 = B(47.0); add(t0, B(59.6), "side", card={"kind": "big", "title": "Coal India की दो कंपनियाँ", "items": ["एक ने बाहर किया", "दूसरी ने चाबी सौंपी"],
        "size": 70, "gap": 120, "hi": [1], "reveal": rv(t0, [("b", 50.8), ("b", 55.5)])})
    t0 = B(59.6); add(t0, B(85.0), "gfx", card={"kind": "timeline", "title": "सबूत की कड़ियाँ · 2",
        "items": [("23 Feb 2023", "Jharkhand HC ने रोक हटाई"), ("+19 दिन", "Innovative Mining Projects बनी", True),
                  ("+53 दिन", "ECL से Chinakuri No. 3 का समझौता", True)],
        "reveal": rv(t0, [("b", 62.0), ("b", 68.7), ("b", 75.9)])})
    t0 = B(85.0); add(t0, B(103.4), "gfx", card={"kind": "ba", "eyebrow": "स्रोत: CRISIL document", "title": "नई कंपनी किसकी?",
        "items": [("Innovative Mining में BKB Transport का हिस्सा", "", "75%"), ("खदान चलाना शुरू", "", "June 2025")], "reveal": [1.0, rv(t0, [("b", 97.9)])[0]]})
    add(B(103.4), B(117.4), "face", kws=kw([("b", 104.0, "gas connection: हफ़्ते", "w", 3.5), ("b", 112.7, "सबसे ख़तरनाक खदान: 25 साल", "y", 4.0)]))
    t0 = B(117.4); add(t0, B(128.0), "side", card={"kind": "split", "title": "दोनों केंद्र सरकार के",
        "left": ("ठेका दिया", ["ECL", "केंद्र की कंपनी"], (120, 170, 255)), "right": ("निगरानी", ["DGMS", "केंद्र का विभाग"], (120, 170, 255)),
        "reveal": [0.3, rv(t0, [("b", 122.3)])[0]]})
    add(B(128.0), B(147.6), "face", kws=kw([("b", 136.0, "फिर भी ठेका", "r", 3.0), ("b", 142.4, "सिर्फ़ सरकारी प्रक्रिया?", "y", 4.0)]))
    t0 = B(147.6); add(t0, B(164.0), "gfx", card={"kind": "big", "eyebrow": "हमारी नज़र में", "title": "", "items": ["मिलीभगत", "=", "भ्रष्टाचार"],
        "size": 120, "gap": 150, "hi": [2], "reveal": rv(t0, [("b", 151.0), ("b", 153.0), ("b", 156.9)]), "stamp": "स्वतंत्र जाँच हो"})
    add(B(164.0), B(174.0), "face", kws=kw([("b", 165.5, "स्वतंत्र एजेंसी से जाँच", "y", 4.0), ("b", 169.5, "मंत्रालय की कमेटी से नहीं", "w", 3.5)]))
    t0 = B(174.0); add(t0, B(195.0), "side", card={"kind": "check", "title": "अब तक की कार्रवाई", "size": 40, "gap": 112,
        "items": ["HR director समेत 3 गिरफ़्तार", "मालिक पकड़ से बाहर (The Statesman)", "ECL अफ़सर: कोई कार्रवाई नहीं"],
        "reveal": rv(t0, [("b", 177.0), ("b", 185.9), ("b", 189.3)])})
    add(B(195.0), B(199.9), "face", zoom=1.08, kws=kw([("b", 195.5, "छोटी मछलियाँ जाल में", "w", 2.4), ("b", 197.5, "जाल बुनने वाले बाहर", "r", 2.4)]))
    # ---------- सवाल 4 ----------
    add(B(199.9), B(202.2), "gfxbig", big=[("सवाल 4", YEL, 70), ("₹500 रोज़ में मौत का काम", WHITE, 96)])
    t0 = B(202.2); add(t0, B(237.6), "gfx", card={"kind": "bars", "eyebrow": "मज़दूरों/लोगों के आरोप: ThePrint, The Wire", "title": "दिहाड़ी: सिफ़ारिश बनाम हक़ीक़त",
        "items": [("मिलते थे (ThePrint)", 500), ("मिलते थे (The Wire)", 600), ("सिफ़ारिश (HPC)", 1416)], "fmt": "₹{}", "hi": 2,
        "reveal": rv(t0, [("b", 205.6), ("b", 222.9), ("b", 218.6)])})
    add(B(237.6), B(244.6), "broll", src=FT + "r2.mp4", ss=100.0, filt=CROP, tag="Chinakuri · 15 Dec")
    t0 = B(244.6); add(t0, B(256.4), "side", card={"kind": "big", "eyebrow": "परिवारों का आरोप", "title": "गिनती मेल नहीं खाती",
        "items": ["कई नाम", "register में दर्ज ही नहीं"], "size": 70, "gap": 110, "hi": [1], "reveal": rv(t0, [("b", 250.0), ("b", 251.5)])})
    add(B(256.4), B(265.0), "face", zoom=1.1)
    t0 = B(265.0); add(t0, B(284.6), "side", card={"kind": "big", "title": "अब मुआवज़ा", "items": ["₹97 लाख", "+ एक नौकरी"], "size": 100, "gap": 140,
        "hi": [0], "reveal": [1.0, 4.5], "stamp": "पहले दिहाड़ी, फिर चिट्ठी?"})
    t0 = B(284.6); add(t0, B(313.4), "gfx", card={"kind": "quote", "foot": "स्रोत: Outlook, ANI, The Week · बयान और आरोप, जैसे रिपोर्ट हुए",
        "items": [("Suvendu Adhikari", "मुख्यमंत्री", "Dec 2026", "खदान के इलाके में आम लोगों के जाने पर रोक"),
                  ("Mamata Banerjee", "पूर्व मुख्यमंत्री", "16 Dec 2026", "आरोप: गेट पर इंतज़ार कर रहे परिवारों से पुलिस ने बदसलूकी की")],
        "reveal": [0.3, rv(t0, [("b", 294.8)])[0]]})
    t0 = B(313.4); add(t0, B(329.4), "gfx", card={"kind": "flow", "title": "तीन सरकारी हाथ, एक ग़लती", "size": 50, "gap": 130, "last_hi": True,
        "items": ["केंद्र की कंपनी (ECL): ठेका दिया", "केंद्र का विभाग (DGMS): चेतावनी अनसुनी", "राज्य की पुलिस: सवाल पूछने वालों को धकेला"],
        "reveal": rv(t0, [("b", 313.5), ("b", 316.5), ("b", 319.8)])})
    add(B(329.4), B(337.6), "face", kws=kw([("b", 334.5, "ग़लती सरकार की", "r", 3.0)]))
    # ---------- सवाल 5 ----------
    t0 = B(337.6); add(t0, B(393.5), "gfx", card={"kind": "check", "title": "अब क्या बदलना चाहिए", "size": 44, "gap": 150,
        "items": ["ठेके की पूरी फ़ाइल की स्वतंत्र जाँच; नई underground खदान निजी ठेके पर नहीं",
                  "हर shift की methane reading online; ख़तरे पर blasting अपने आप बंद",
                  "DGMS की ख़ाली कुर्सियाँ भरें; शिकायत पर 48 घंटे में जाँच",
                  "ज़िम्मेदारी ECL की; हर मज़दूर register में, पूरी दिहाड़ी"],
        "reveal": rv(t0, [("b", 337.8), ("b", 352.8), ("b", 369.0), ("b", 379.7)])})
    # ---------- निचोड़ ----------
    t0 = B(393.5); add(t0, C(28.0), "gfx", card={"kind": "letter", "src": "1958 का सबक · 2026 की चिट्ठी", "date": "11 Dec 2026",
        "lines": ["मुनाफ़े के आगे मज़दूर की जान सस्ती नहीं", "चिट्ठी धमाके से 2 दिन पहले आई थी"], "hi": 0, "rot": -2.0,
        "stamp": "अब भी मेज़ पर", "stamp_t": max(0.5, C(24.6) - t0)})
    add(C(28.0), C(36.5), "gfxbig", big=REFRAIN)
    add(C(36.5), C(48.3), "face", kws=kw([("c", 42.0, "जवाब अदालत से?", "y", 3.0), ("c", 45.9, "या अगली चिट्ठी से?", "r", 2.6)]))
    t0 = C(48.3); add(t0, C(66.6), "side", card={"kind": "big", "eyebrow": "आपकी राय, comment में", "title": "आप बताइए",
        "items": ["ख़तरनाक खदानें", "निजी ठेके पर?", "हाँ या ना, और क्यों?"], "size": 64, "gap": 104, "hi": [2], "reveal": [0.5, 2.2, 6.0]})
    add(C(66.6), MAIN_END, "face")
    P.sort(key=lambda s: s["t0"])
    # fill gaps with plain anchor, clip overlaps
    out = []; cur = 0.0
    for s in P:
        if s["t0"] > cur + 0.05: out.append({"t0": cur, "t1": s["t0"], "type": "face"})
        s["t0"] = max(s["t0"], cur)
        if s["type"] == "gfxbig" and s["t1"] - s["t0"] < 2.6: s["t1"] = s["t0"] + 2.6
        if s["t1"] > s["t0"]: out.append(s); cur = s["t1"]
    if cur < MAIN_END: out.append({"t0": cur, "t1": MAIN_END, "type": "face"})
    return out
