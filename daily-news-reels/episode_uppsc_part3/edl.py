"""Edit decision list for recording 3 (समाधान -> दोनों पक्ष -> निचोड़ -> CTA). Source seconds.
Caption with " | " splits that interval into consecutive sub-segments (time split by text length)."""
import os
SPD = float(os.environ.get("SPD", "1.12"))
HOOK = 3.4
CAPTION_OFF = False
SFX_EXTRA = []
CL = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/uppsc_clips_hold/"
LIB = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/library/"
VID = LIB + "videos/"
PS, PE = 0.08, 0.12

_raw = [
 ("samadhan", 3.42, 5.52, "Supreme Court का सिद्धांत साफ़ है।", None),
 ("samadhan", 7.03, 10.13, "UP सरकार इसे कानून या government order में लिख दे,", None),
 ("samadhan", 10.49, 13.53, "ताकि हर आयोग, हर भर्ती में एक ही नियम चले।", None),
 ("samadhan", 14.14, 16.92, "अंदरूनी memorandum से आरक्षण नहीं चलना चाहिए।", None),
 ("samadhan", 18.00, 20.80, "छह साल की देरी का जवाब भी सरकार को देना चाहिए।", None),
 ("samadhan", 22.09, 24.07, "हर भर्ती का आरक्षण audit हो।", None),
 ("samadhan", 24.63, 31.67, "हर stage पर कितने SC, ST, OBC छात्र | open category की मेरिट में आए, ये आंकड़ा सार्वजनिक हो।", None),
 ("samadhan", 37.22, 40.80, "हर stage पर category-wise cut-off और merit list public हो।", None),
 ("samadhan", 41.29, 46.25, "जब हर कोई देख सके कि open category की list में कौन है और क्यों,", None),
 ("samadhan", 46.69, 49.55, "तो केस होने से पहले ही गलती पकड़ी जाएगी।", None),
 ("samadhan", 51.03, 52.24, "भर्ती से जुड़े", None),
 ("samadhan", 53.08, 55.34, "केसों के लिए समय-सीमा वाली सुनवाई।", None),
 ("samadhan", 56.04, 61.19, "एक तय bench, तय तारीखें, ताकि फ़ैसला result से पहले आए,", None),
 ("samadhan", 62.06, 62.90, "दो साल बाद नहीं।", None),
 ("salah", 63.65, 65.29, "छात्रों के लिए हमारी सलाह:", None),
 ("salah", 65.98, 70.96, "6 December की परीक्षा ज़रूर दीजिए, High Court ने परीक्षा पक्की कर दी है।", None),
 ("salah", 71.59, 77.47, "बस result अपील के फ़ैसले के बाद आएगा। | आंदोलन अपनी जगह है, तैयारी अपनी जगह।", None),
 ("paksh1", 78.66, 80.25, "आयोग और सरकार का कहना है:", None),
 ("paksh1", 80.73, 87.64, "2020 का नियम सालों से चल रहा था, | बीच में बदलने से पूरी प्रक्रिया उलटती है,", None),
 ("paksh1", 88.12, 89.49, "और मामला अभी अदालत में है।", None),
 ("paksh1", 90.53, 97.73, "CM Yogi ने ये भी कहा कि आयोग का आरक्षण वाला तरीका | UPSC के नियमों के हिसाब से ही है।", None),
 ("lekin", 98.78, 100.36, "लेकिन सवाल बाकी है।", "P"),
 ("lekin", 100.81, 103.57, "अगर नियम सालों से गलत चल रहा था,", "P"),
 ("lekin", 104.26, 107.86, "तो उसे पुराना कहकर सही नहीं ठहराया जा सकता।", "P"),
 ("paksh2", 108.90, 113.53, "Supreme Court का फ़ैसला UP के ही केस में 2020 में", None),
 ("paksh2", 114.05, 114.68, "आया,", None),
 ("paksh2", 115.28, 117.20, "उसके बाद भी भर्तियों में", None),
 ("paksh2", 117.86, 122.53, "आरक्षित वर्ग के मेधावी छात्र open category से बाहर रखे जाते रहे।", None),
 ("paksh2", 123.30, 126.30, "छात्रों और याचिकाकर्ताओं का कहना:", None),
 ("paksh2", 127.18, 132.69, "गलती आयोग ने की है, तो उसकी कीमत SC, ST, OBC के छात्र", None),
 ("paksh2", 133.28, 135.18, "और उनके परिवार क्यों चुकाएँ?", None),
 ("nichod", 135.84, 139.70, "तो इस पूरी तहकीकात का निचोड़ क्या है?", None),
 ("eklavya", 140.46, 142.80, "ये paper leak का घोटाला नहीं है।", None),
 ("eklavya", 142.80, 148.98, "आज के कलयुग में द्रोणाचार्य ने फिर एकलव्य से उसका अंगूठा माँग लिया है।", None),
 ("soch", 150.14, 151.20, "ये मामला उस", None),
 ("soch", 151.88, 153.36, "गहरी सोच का है,", None),
 ("soch", 153.73, 155.54, "जो आज भी समाज में बैठी है,", None),
 ("soch", 156.12, 158.15, "और नहीं चाहती कि ये वर्ग", None),
 ("soch", 158.50, 160.48, "बराबरी पर आकर खड़े हों।", None),
 ("soch", 161.84, 167.33, "और इसकी कीमत हज़ारों SC, ST, OBC छात्रों के परिवार चुका रहे हैं।", None),
 ("cta", 168.07, 173.95, "आपसे एक सवाल: क्या UPPSC और UP सरकार को इन छात्रों के प्रति", None),
 ("cta", 174.60, 178.36, "जवाबदेही लेनी चाहिए? हाँ या ना, comment में ज़रूर बताइए।", None),
 ("outro", 178.89, 182.84, "आप देख रहे हैं Cockroach Biceps, संवाद से समाधान तक।", None),
 ("outro", 183.46, 184.30, "नमस्कार।", None),
]
_exp = []
for sc, s, e, cap, lay in _raw:
    parts = cap.split(" | ")
    if len(parts) == 1: _exp.append((sc, s, e, cap, lay)); continue
    tot = sum(len(p) for p in parts); t = s
    for k, p in enumerate(parts):
        t1 = e if k == len(parts) - 1 else round(t + (e - s) * len(p) / tot, 2)
        _exp.append((sc, t, t1, p, lay)); t = t1
_raw = _exp
SEG = []
for i, (sc, s, e, cap, lay) in enumerate(_raw):
    ps = 0 if (i and abs(_raw[i - 1][2] - s) < 0.01) else PS
    pe = 0 if (i + 1 < len(_raw) and abs(_raw[i + 1][1] - e) < 0.01) else PE
    d = {"scene": sc, "s": round(s - ps, 3), "e": round(e + pe, 3), "cap": cap}
    if lay: d["lay"] = lay
    SEG.append(d)

Y, W_, R_ = (255, 205, 60), (255, 255, 255), (255, 120, 120)
YOGI = LIB + "14-Leaders/leader_yogi_01.jpg"
SCENES = {
 "samadhan": {"g": "points", "lay": "R", "chap": "समाधान", "title": "समाधान क्या है?",
              "items": [("कानून / Government Order में लिखो, memo से नहीं", "m1"), ("हर भर्ती का आरक्षण audit, आंकड़े सार्वजनिक", "m5"),
                        ("हर stage पर category-wise cut-off और list public", "m8"), ("भर्ती केसों की समय-सीमा वाली सुनवाई", "m11")],
              "over": {"g": "chapter", "title": "समाधान क्या है?", "num": "अध्याय 10", "cdur": 1.6},
              "sfx": [(0.0, "whoosh", 0.6), (0.15, "boom", 0.4), ("m1", "tick", 0.7), ("m5", "tick", 0.7), ("m8", "tick", 0.7), ("m11", "tick", 0.7)]},
 "salah": {"g": "quote", "lay": "R", "head": "छात्रों के लिए हमारी सलाह", "chap": "समाधान",
           "lines": [("6 December की परीक्षा ज़रूर दीजिए", "m1", "y"), ("result अपील के फ़ैसले के बाद", "m2", "n"), ("आंदोलन अपनी जगह,", "m3", "n"), ("तैयारी अपनी जगह", "m3@1.2", "r")],
           "sfx": [(0.0, "whoosh", 0.5), ("m3@1.2", "ding", 0.4)]},
 "paksh1": {"g": "photoquote", "lay": "R", "chap": "दोनों पक्ष", "img": YOGI, "who": "CM Yogi Adityanath", "credit": "फ़ोटो: Wikimedia (GODL-India)",
            "lines": [("आयोग और सरकार:", 0.3, "y"), ("2020 का नियम सालों से चल रहा", "m1", "n"), ("बीच में बदलना = प्रक्रिया उलटना", "m2", "n"),
                      ("मामला अदालत में", "m3", "n"), ("CM: तरीका UPSC नियमों जैसा", "m4@1.0", "r")],
            "over": {"g": "chapter", "title": "दोनों पक्ष", "num": "अध्याय 11", "cdur": 1.4},
            "sfx": [(0.0, "whoosh", 0.6), (0.15, "boom", 0.4), ("m4@1.0", "ding", 0.4)]},
 "lekin": {"g": "big", "lay": "P", "under": False, "y": 880, "card": True, "chap": "दोनों पक्ष",
           "lines": [("पुराना है, इसलिए सही?", "m2@0.8", Y, 56)], "sfx": [(0.0, "riser", 0.4), ("m2@0.8", "impact", 0.5)]},
 "paksh2": {"g": "quote", "lay": "R", "head": "छात्र और याचिकाकर्ता", "chap": "दोनों पक्ष",
            "lines": [("SC का फ़ैसला: 2020, UP का ही केस", 0.4, "n"), ("फिर भी मेधावी आरक्षित बाहर रखे गए", "m3", "n"),
                      ("गलती आयोग की,", "m5", "y"), ("कीमत छात्र क्यों चुकाएँ?", "m6", "r")],
            "sfx": [(0.0, "whoosh", 0.5), ("m6", "impact", 0.5)]},
 "nichod": {"g": "big", "lay": "N", "y": 470, "chap": "निचोड़",
            "lines": [("निचोड़", 0.1, Y, 120)], "sfx": [(0.0, "riser", 0.5), (0.1, "boom", 0.6)]},
 "eklavya": {"g": "strike", "lay": "R", "chap": "निचोड़", "a": "Paper leak का घोटाला", "a_note": "", "t_a": 0.2, "t_x": 1.1,
             "b": "आज का एकलव्य, फिर अंगूठा", "t_b": "m1@3.0",
             "sfx": [(0.2, "whoosh", 0.4), (1.1, "glitch", 0.4), ("m1@3.0", "boom", 0.6)]},
 "soch": {"g": "quote", "lay": "R", "head": "मामला किस बात का?", "chap": "निचोड़",
          "lines": [("एक गहरी सोच का,", "m1", "y"), ("जो नहीं चाहती कि ये वर्ग", "m3", "n"), ("बराबरी पर आकर खड़ा हो", "m4", "n"),
                    ("कीमत: हज़ारों SC/ST/OBC परिवार", "m5@1.5", "r")],
          "sfx": [(0.0, "whoosh", 0.5), ("m5@1.5", "impact", 0.5)]},
 "cta": {"g": "big", "lay": "L", "x": 1400, "y": 380, "chap": "आपकी राय",
         "lines": [("जवाबदेही लेनी चाहिए?", 0.6, Y, 64, 360), ("हाँ  या  ना", "m1@2.0", W_, 100, 500), ("Comment में बताइए", "m1@3.0", R_, 50, 630)],
         "sfx": [(0.6, "whoosh", 0.5), ("m1@2.0", "ding", 0.5)]},
 "outro": {"g": "none", "lay": "C", "chap": "Cockroach Biceps", "sfx": [(0.0, "riser", 0.4)]},
}
