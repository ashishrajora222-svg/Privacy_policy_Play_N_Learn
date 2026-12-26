"""21 Dec Daily News reel (9:16). Steps: python3 reel.py pieces | rough | video W N | mix | final | still T
Rules applied: hook first (no logo intro), screen change every ~3 s, face never covered, running 1-2 word captions
(bold words yellow), adaptive speed (slow parts up to ~1.2x, fast ~1.0x), music medium + whoosh on cuts."""
import sys, os, json, math, subprocess as sp, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily21/"
RAW = S + "raw/"; CARDS = S + "cards/"; FTS = {"rahul": (S + "ft/rahul.mp4", "crop=1536:864:192:0"), "ls": (S + "ft/ls.mp4", "crop=818:460:231:70"), "lsadj": (S + "ft/ls.mp4", "crop=818:460:231:30")}
R = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/"
sys.path.insert(0, R + "episode_chinakuri/final"); from keyer import key
KH, MU = R + "episode_chinakuri/fonts/Khand.ttf", R + "episode_chinakuri/fonts/Mukta.ttf"
LOGO = Image.open(R + "brand/logo.png").convert("RGBA").resize((84, 84), Image.LANCZOS)
W, H, FPS = 1080, 1920, 30
SPMIN, SPMAX, MAXDUR = 1.10, 1.15, 180.0     # chairperson 21 Dec: dynamic speed only 1.10-1.15x, reel never over 3:00
CAPY, TOPY, KWY, FADE, SAFE_BOTTOM = 210, 290, 330, 1330, 1450     # YouTube red zone: y >= 1450 stays blank     # captions on top, then card/footage, then anchor
RN = "rough_prev.mp4" if os.environ.get("PREV") else "rough.mp4"
YEL, WHITE, RED = (255, 210, 31), (255, 255, 255), (220, 30, 40)
DROP = [(0, 3.7), (16.55, 22.4), (91.12, 91.66)]
BEAUTY = ("bilateral=sigmaS=6:sigmaR=0.06:planes=1,eq=brightness=0.02:contrast=1.04:saturation=1.05:gamma=1.03,"
          "unsharp=5:5:0.4:3:3:0")

# ---------------- captions (corrected text, source times) ----------------
CAP = [(3.9, 9.07, "एक तरफ़ Rahul Gandhi ने कहा, Pawar ने चोरी की, वो खड़े नहीं हो सकते"),
 (9.42, 12.6, "दूसरी तरफ़ उन्हीं की साथी पार्टियाँ कह रही हैं"), (13.14, 16.45, "गठबंधन सम्मान से चलता है, एकतरफ़ा फ़ैसलों से नहीं"),
 (22.54, 25.5, "ये तकरार शुरू हुई UP के Saharanpur से"), (26.16, 29.45, "17 December को वहाँ Congress की बड़ी रैली हुई"),
 (30.75, 33.1, "रिपोर्टों के मुताबिक़ Rahul Gandhi ने"), (34.85, 36.9, "अपने ही साथियों पर निशाना साधा"),
 (37.29, 39.7, "Sharad Pawar, DMK, इन पर कहा"), (40.14, 41.55, "इन्होंने चोरी की है"), (41.85, 43.2, "ये खड़े नहीं हो सकते"),
 (44.28, 46.6, "Owaisi और Chandrashekhar Azad पर भी बोले"), (50.34, 53.0, "कि वो Modi सरकार के सामने टिक नहीं पाए"),
 (54.59, 60.3, "वजह? इन पार्टियों ने संसद में परिसीमन वाले बिलों के पक्ष में वोट दिया था"), (61.01, 62.4, "अब जवाब भी आने लगे हैं"),
 (64.69, 67.6, "NCP-SP ने कड़ी आपत्ति जताई"), (68.59, 72.3, "समाजवादी पार्टी के सांसद Virendra Singh ने भी कहा"),
 (73.19, 75.3, "साथियों पर निजी टिप्पणी न की जाए"), (75.37, 79.3, "और BJP बोली, Congress के साथी अब दूर हो रहे हैं"),
 (82.77, 84.2, "सबसे दिलचस्प बात?"), (84.69, 86.5, "पूरी रैली में Rahul Gandhi"), (87.25, 89.8, "समाजवादी पार्टी पर एक शब्द नहीं बोले"),
 (90.74, 91.12, "वही"), (91.66, 93.84, "SP, जिसके साथ UP में सीटों का बँटवारा"), (94.27, 95.3, "अब तक अटका हुआ"),
 (96.16, 98.1, "बाद में UP Congress अध्यक्ष"), (98.29, 100.1, "Aradhana Misra को कहना पड़ा"), (100.68, 103.2, "गठबंधन क़ायम है, बात चल रही है"),
 (105.92, 109.2, "यानी दोस्ती भी चल रही है, और ताने भी"), (109.82, 110.9, "अब संसद की बात"), (111.37, 114.0, "Winter Session, 21 से 30 December"),
 (114.92, 116.2, "और बैठकें सिर्फ़ 7"), (117.11, 121.6, "रिपोर्टों के मुताबिक़ 2004 के बाद का सबसे छोटा Winter Session है"),
 (122.74, 125.4, "और पहला ही दिन हंगामे में बर्बाद हो गया"),
 (128.17, 132.9, "विपक्ष ने placards के साथ आदिवासी अधिकार, voter list की SIR, महँगाई"), (132.9, 136.5, "Chinakuri खदान हादसे के मुद्दे उठाए"),
 (137.28, 139.5, "Lok Sabha दिन भर के लिए स्थगित हो गई"), (143.83, 146.8, "Speaker Om Birla: सदन चलना चाहिए"),
 (147.17, 148.6, "सरकार का आरोप है"), (149.04, 152.3, "विपक्ष आदिवासी मुद्दे पर राजनीति कर रहा है"),
 (156.16, 160.0, "यानी 7 में से 1 बैठक गई, बाक़ी बचीं 6"), (160.43, 163.0, "सवाल वही है, बहस कब होगी?"),
 (166.24, 168.6, "और अब UP की कमल योजना"), (169.34, 176.2, "सरकार की CM KAMAL योजना में 3 करोड़ महिलाओं को आर्थिक मदद और बिना ब्याज के loan का वादा है"),
 (176.76, 181.5, "सरकार का दावा है, 1 करोड़ से ज़्यादा महिलाएँ registration करा चुकी हैं"), (181.96, 185.4, "लेकिन portal बार-बार बैठ रहा है, और एक"),
 (186.29, 187.8, "नक़ली website भी निकल आई"), (188.68, 190.9, "Akhilesh Yadav इसे महिलाओं के लिए"),
 (191.15, 195.5, "कर्ज़ का जाल बता रहे हैं, उनका आरोप है, सरकार मदद नहीं"), (195.95, 197.8, "साहूकार का काम कर रही है"),
 (199.13, 202.4, "यानी चुनाव से पहले UP में सवाल एक ही है"), (203.42, 205.6, "कमल खिलेगा, या कर्ज़ बनेगा?"),
 (206.04, 209.9, "Congress का अपने ही साथियों पर हमला: हिम्मत है या ग़लती?"), (210.12, 211.0, "Comment में लिखिएगा"),
 (211.2, 213.3, "आप देख रहे थे CockroachBiceps"), (213.43, 215.3, "संवाद से समाधान तक")]
BOLD = {"Pawar", "चोरी", "सम्मान", "एकतरफ़ा", "Saharanpur", "17", "बड़ी", "रैली", "अपने", "साथियों", "निशाना", "Sharad", "DMK,", "DMK", "Pawar,", "Owaisi", "Azad", "परिसीमन", "पक्ष", "कड़ी", "आपत्ति", "निजी", "दूर", "एक", "शब्द", "अटका", "क़ायम", "ताने", "21", "30", "7", "2004", "छोटा", "हंगामे", "बर्बाद", "SIR,", "Chinakuri", "स्थगित", "राजनीति", "6", "बहस", "KAMAL", "3", "करोड़", "1", "बार-बार", "नक़ली", "कर्ज़", "जाल", "साहूकार", "खिलेगा,", "बनेगा?", "हिम्मत", "ग़लती?", "CockroachBiceps"}
HOOK = ("Rahul: \"Pawar ने चोरी की\"", "साथी बोले: सम्मान दो!")
FTAG = "Saharanpur · 17 Dec"

# ---------------- pieces ----------------
def pieces():
    C = json.load(open(RAW + "d.json")); segs = []
    for c in C:
        parts = [(c["start"], c["end"])]
        for a, b in DROP:
            np_ = []
            for s, e in parts:
                if e <= a or s >= b: np_.append((s, e))
                else:
                    if s < a: np_.append((s, a))
                    if e > b: np_.append((b, e))
            parts = np_
        segs += [(s, e) for s, e in parts if e - s > 0.25]
    P = []
    for s, e in segs:
        if P and 0 <= s - P[-1]["_e"] <= 0.6 and not any(P[-1]["_e"] <= da < s or P[-1]["_e"] < db <= s for da, db in DROP): P[-1]["_e"] = e
        else: P.append({"_s": s, "_e": e})
    Wd = [w for c in C for w in c["words"]]
    syl = lambda t: sum(1 for ch in t if ch in "अआइईउऊएऐओऔािीुूेैोौृ") + 0.5 * sum(1 for ch in t if "क" <= ch <= "ह") + 0.6 * sum(1 for ch in t if ch.isascii() and ch.isalpha())
    rates = []
    for p in P:
        ws = [w for w in Wd if w["s"] >= p["_s"] - 0.05 and w["e"] <= p["_e"] + 0.05]; sp_ = p["_e"] - p["_s"]
        p["_r"] = syl("".join(w["w"] for w in ws)) / sp_ if sp_ > 1.0 and ws else None
        if p["_r"]: rates.append(p["_r"])
    rates.sort(); TGT = rates[int(0.88 * (len(rates) - 1))]
    raw = [min(SPMAX, max(SPMIN, TGT / p["_r"])) if p["_r"] else SPMIN for p in P]
    out = []
    for i, p in enumerate(P):
        nb = [raw[j] for j in (i - 1, i + 1) if 0 <= j < len(P)]
        pre = min(0.2, (p["_s"] - P[i - 1]["_e"]) / 2) if i else 0.2
        if any(abs(p["_s"] - db) < 0.01 for da, db in DROP): pre = 0.0
        cut_after = any(abs(p["_e"] - da) < 0.01 for da, db in DROP)
        post = min(0.24, (P[i + 1]["_s"] - p["_e"]) / 2) if i + 1 < len(P) else 0.3
        if cut_after: post = 0.0
        out.append({"a": round(p["_s"] - pre, 3), "b": round(p["_e"] + post, 3), "speed": round(0.6 * raw[i] + 0.4 * sum(nb) / len(nb), 3)})
    out[-1]["b"] = 219.3; out[-1]["speed"] = SPMIN        # keep the full salute at the end
    tot = sum((p["b"] - p["a"]) / p["speed"] for p in out)
    assert all(SPMIN - 1e-6 <= p["speed"] <= SPMAX + 1e-6 for p in out) and tot <= MAXDUR, ("speed/duration rule broken", tot)
    json.dump(out, open(S + "pieces.json", "w"), indent=0)
    sp_ = sorted(p["speed"] for p in out)
    print(len(out), "pieces, dur", round(sum((p["b"] - p["a"]) / p["speed"] for p in out), 1), "speed med", sp_[len(sp_) // 2])

def load_p():
    P = json.load(open(S + "pieces.json")); cum = []; t = 0
    if os.environ.get("PREV"): P = [p for p in P if p["a"] < float(os.environ["PREV"])]
    for p in P: cum.append(t); t += (p["b"] - p["a"]) / p["speed"]
    return P, cum, t
def T(x):
    P, cum, _ = load_p(); best = None
    for p, c in zip(P, cum):
        if p["a"] <= x <= p["b"]: return c + (x - p["a"]) / p["speed"]
        if p["a"] > x and best is None: best = c
    return best if best is not None else load_p()[2]

def rough():
    P, _, _ = load_p(); os.makedirs(S + "pc", exist_ok=True); lst = []
    for n, p in enumerate(P):
        out = S + f"pc/{n:03d}.mkv"; lst.append(out); d = p["b"] - p["a"]; s = p["speed"]; od = d / s
        sp.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{p['a']:.3f}", "-t", f"{d:.3f}", "-i", RAW + "d.mp4", "-ss", f"{p['a']:.3f}", "-t", f"{d:.3f}",
                "-i", RAW + "d.clean2.wav", "-filter_complex", f"[0:v]{BEAUTY},setpts=(PTS-STARTPTS)/{s:.4f},fps=30[v];[1:a]atempo={s:.4f},afade=t=in:d=0.015,afade=t=out:st={max(0, od - 0.015):.4f}:d=0.015,apad,atrim=0:{od:.4f}[a]",
                "-map", "[v]", "-map", "[a]", "-t", f"{od:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1", out], check=True)
    open(S + "concat.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
    sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", S + "concat.txt", "-c:v", "copy", "-af", "aresample=async=1:first_pts=0,loudnorm=I=-15:TP=-1.5:LRA=9",
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000", S + RN], check=True)
    print("rough done")

# ---------------- shot plan (source times) ----------------
def plan():
    P, cum, END = load_p()
    sh = []
    def add(a, b, typ, **kw): sh.append({"t0": T(a), "t1": T(b), "type": typ, **kw})
    add(3.6, 6.5, "face", zoom=1.1, hook=True)
    add(6.5, 9.3, "ft", ft="rahul", ss=6.0, tag="Rahul Gandhi · Saharanpur")
    add(9.3, 13.0, "face", zoom=1.0, kw="साथी पार्टी का जवाब")
    add(13.0, 16.7, "card", src="q_ncp")
    add(22.3, 24.4, "ft", ft="rahul", ss=3.05, rate=0.75)
    add(24.4, 26.1, "face", zoom=1.08, kw="Saharanpur, UP")
    add(26.1, 30.6, "ft", ft="rahul", ss=9.6)
    add(30.6, 34.7, "face", zoom=1.0, kw="अपने ही साथियों पर निशाना")
    add(34.7, 37.2, "ft", ft="rahul", ss=16.0, tag="Rahul Gandhi · 17 Dec")
    add(37.2, 43.6, "card", src="q_rahul")
    add(43.6, 53.2, "card", src="q_owaisi")
    add(53.2, 60.7, "card", src="delim")
    add(60.7, 64.3, "face", zoom=1.1, kw="अब जवाब")
    add(64.3, 79.6, "card", src="reactions")
    add(79.6, 84.5, "face", zoom=1.12, kw="सबसे दिलचस्प बात?")
    add(84.5, 87.2, "ft", ft="rahul", ss=60.0, tag="Saharanpur · 17 Dec")
    add(87.2, 95.8, "card", src="sp_silent")
    add(95.8, 103.6, "card", src="q_aradhana")
    add(103.6, 109.6, "face", zoom=1.08, kw="दोस्ती भी, ताने भी")
    add(109.6, 122.4, "card", src="session")
    add(122.4, 125.8, "ft", ft="ls", ss=2.2, tag="Lok Sabha · 21 Dec", credit="साभार: Sansad TV")
    add(125.8, 128.0, "face", zoom=1.1, kw="पहला दिन हंगामा")
    add(128.0, 133.0, "card", src="issues")
    add(133.0, 136.8, "ft", ft="ls", ss=20.5, tag="Lok Sabha · 21 Dec", credit="साभार: Sansad TV")
    add(136.8, 140.0, "ft", ft="lsadj", ss=14.0, tag="", credit="साभार: Sansad TV")
    add(140.0, 147.0, "ft", ft="ls", ss=6.0, tag="Speaker Om Birla", credit="साभार: Sansad TV")
    add(147.0, 152.8, "card", src="govt")
    add(152.8, 163.5, "card", src="six")
    add(163.5, 168.9, "face", zoom=1.1, kw="UP की \"कमल\" योजना")
    add(168.9, 176.5, "card", src="kamal")
    add(176.5, 188.2, "card", src="kamal_status")
    add(188.2, 198.3, "card", src="karz")
    add(198.3, 205.8, "card", src="kamal_q")
    add(205.8, 210.0, "card", src="poll")
    add(210.0, 999, "face", zoom=1.0)
    sh.sort(key=lambda s: s["t0"]); out = []; cur = 0.0
    for s in sh:
        s["t0"] = max(s["t0"], cur)
        if s["t1"] > s["t0"]: out.append(s); cur = s["t1"]
    out[-1]["t1"] = END
    for i in range(len(out) - 1): out[i]["t1"] = out[i + 1]["t0"]      # no gaps
    out[0]["t0"] = 0.0
    # split long shots: card <-> face punch-in every ~3.2 s; footage alternates with face
    res = []
    for s in out:
        d = s["t1"] - s["t0"]
        lim = 4.2 if s["type"] == "face" else 5.6
        if d <= lim or s.get("hook"): res.append(s); continue
        n = max(2, round(d / 3.2)); L = d / n
        for k in range(n):
            p = dict(s); p["t0"] = s["t0"] + k * L; p["t1"] = s["t0"] + (k + 1) * L
            if s["type"] in ("card", "ft") and k % 2 == 1: p["type"] = "face"; p["zoom"] = 1.08
            elif s["type"] == "face": p["zoom"] = [1.0, 1.1, 1.04, 1.13][k % 4]
            if s["type"] == "ft" and p["type"] == "ft": p["ss"] = s["ss"] + k * L * s.get("rate", 1.0)
            res.append(p)
    return res, END

# ---------------- render ----------------
def fnt(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
BG = Image.new("RGB", (W, H)); _y = np.linspace(0, 1, H)[:, None]
BG = Image.fromarray(np.clip(np.array([16, 16, 22]) * (1 - _y[..., None]) + np.array([46, 18, 14]) * _y[..., None], 0, 255).astype(np.uint8).repeat(W, 1))
_cards = {}
def card(k):
    if k not in _cards: _cards[k] = Image.open(CARDS + k + ".png").convert("RGBA")
    return _cards[k]
BAND = 1500
def anchor(fr, zoom, big):
    rgb, a = key(fr); A = Image.fromarray(np.dstack([rgb, a]), "RGBA")
    if big: z = 0.92 * zoom; cx, cy = 540, 470            # head centre lands here; hands stay above the band
    else: z = 0.55; cx, cy = 540, 900
    A = A.resize((int(W * z), int(H * z)), Image.BILINEAR)
    return A, (int(cx - 540 * z), int(cy - 870 * z))

def ctext(d, y, s, n, col, font=KH, st=7):
    f = fnt(font, n)
    while d.textlength(s, font=f) > W - 90 and n > 36: n -= 4; f = fnt(font, n)
    d.text((W / 2, y), s, font=f, fill=col, anchor="mm", stroke_width=st, stroke_fill=(0, 0, 0))

def caption(img, t, caps):
    for a, b, txt in caps:
        if not (a <= t < b): continue
        ws = txt.split(); ch = []; i = 0
        while i < len(ws):
            k = 1 if len(ws[i]) > 7 or i + 1 >= len(ws) else 2; ch.append(ws[i:i + k]); i += k
        wt = [sum(len(w) + 2 for w in c) for c in ch]; tot = sum(wt); acc = a
        for c, w_ in zip(ch, wt):
            e = acc + (b - a) * w_ / tot
            if acc <= t < e:
                d = ImageDraw.Draw(img); lt = t - acc; n = int(74 * (0.82 + 0.18 * min(1, lt / 0.12))); f = fnt(KH, n)
                full = " ".join(c)
                while d.textlength(full, font=f) > W - 120 and n > 50: n -= 6; f = fnt(KH, n)
                x = W / 2 - d.textlength(full, font=f) / 2
                for w in c:
                    col = YEL if w.strip("।,?!\"“”()") in BOLD else WHITE
                    d.text((x, CAPY), w, font=f, fill=col, anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0)); x += d.textlength(w + " ", font=f)
                return
            acc = e
        return

class FtReader:
    def __init__(self, ft, ss, rate=1.0):
        path, crop = FTS[ft]
        self.p = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", path, "-vf", f"{crop},scale=1020:574,setpts=PTS/{rate},fps=30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
        self.last = None
    def read(self):
        b = self.p.stdout.read(1020 * 574 * 3)
        if len(b) == 1020 * 574 * 3: self.last = Image.fromarray(np.frombuffer(b, np.uint8).reshape(574, 1020, 3))
        return self.last
    def close(self): self.p.kill()

def compose(t, s, fr, rd, caps, END):
    img = BG.copy().convert("RGBA"); typ = s["type"]
    if typ == "face":
        A, pos = anchor(fr, s.get("zoom", 1.0), True); img.alpha_composite(A, pos)
    else:
        A, pos = anchor(fr, 1.0, False); img.alpha_composite(A, pos)
        top = card(s["src"]) if typ == "card" else (rd.read() if rd else None)
        if top is not None:
            top = top.convert("RGBA"); lt = max(0.0, t - s["t0"]); a = min(1, lt / 0.18)
            sc_ = 0.92 * (0.94 + 0.06 * a); T2 = top.resize((int(top.width * sc_), int(top.height * sc_)), Image.BILINEAR)
            sh = Image.new("RGBA", (T2.width + 40, T2.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((20, 24, T2.width + 20, T2.height + 24), fill=(0, 0, 0, 150))
            img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), ((W - T2.width) // 2 - 20, TOPY - 20))
            img.alpha_composite(T2, ((W - T2.width) // 2, TOPY))
            if typ == "ft" and s.get("credit"):
                d = ImageDraw.Draw(img); cr = s["credit"]; fc_ = fnt(MU, 28)
                d.text((W / 2 + T2.width / 2 - 16, TOPY + T2.height - 14), cr, font=fc_, fill=(235, 235, 235), anchor="rs", stroke_width=3, stroke_fill=(0, 0, 0))
            if typ == "ft" and s.get("tag", FTAG):
                d = ImageDraw.Draw(img); tg = s.get("tag", FTAG)
                d.rounded_rectangle((70, TOPY + 20, 70 + d.textlength(tg, font=fnt(MU, 34)) + 40, TOPY + 72), 10, fill=(220, 30, 40, 230)); d.text((90, TOPY + 46), tg, font=fnt(MU, 34), fill=WHITE, anchor="lm")
    d = ImageDraw.Draw(img)
    if typ == "face" and not s.get("hook"):
        if s.get("kw"):
            lt = t - s["t0"]; sc = 0.7 + 0.3 * min(1, lt / 0.15); n = int(84 * sc); f = fnt(KH, n); tw = d.textlength(s["kw"], font=f)
            d.rounded_rectangle((W / 2 - tw / 2 - 30, KWY - n * 0.62, W / 2 + tw / 2 + 30, KWY + n * 0.62), 16, fill=YEL); d.text((W / 2, KWY), s["kw"], font=f, fill=(12, 14, 26), anchor="mm")
    if s.get("hook"):
        lt = t - s["t0"]; a = min(1, lt / 0.25)
        ctext(d, 320, HOOK[0], int(92 * (0.8 + 0.2 * a)), WHITE); ctext(d, 425, HOOK[1], int(96 * (0.8 + 0.2 * a)), YEL)
    L = Image.new("RGBA", (W, H - FADE), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for yy in range(H - FADE): ld.line([(0, yy), (W, yy)], fill=(10, 9, 13, int(255 * min(1, yy / (SAFE_BOTTOM - FADE)))))
    img.alpha_composite(L, (0, FADE)); d = ImageDraw.Draw(img)
    caption(img, t, caps)
    return img.convert("RGB")

def caps_out():
    return [(T(a), T(b) + 0.12, txt) for a, b, txt in CAP]

def video(w, nw):
    shots, END = plan(); caps = caps_out(); nf = int(END * FPS); per = math.ceil(nf / nw); f0, f1 = w * per, min(nf, (w + 1) * per)
    anc = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{f0 / FPS:.4f}", "-i", S + RN, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", S + f"v_{w}.mp4"], stdin=sp.PIPE)
    rd = None; rid = None; last = None
    for fi in range(f0, f1):
        t = fi / FPS; b = anc.stdout.read(W * H * 3)
        fr = np.frombuffer(b, np.uint8).reshape(H, W, 3) if len(b) == W * H * 3 else last; last = fr
        s = next((x for x in shots if x["t0"] <= t < x["t1"]), shots[-1])
        if s["type"] == "ft" and rid != id(s):
            if rd: rd.close()
            rd = FtReader(s["ft"], s["ss"] + (t - s["t0"]) * s.get("rate", 1.0), s.get("rate", 1.0)); rid = id(s)
        enc.stdin.write(compose(t, s, fr, rd if s["type"] == "ft" else None, caps, END).tobytes())
    enc.stdin.close(); enc.wait(); anc.kill()

def mix():
    shots, END = plan(); B = R + "brand/"; M = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/music/"
    inp = ["-i", S + RN, "-stream_loop", "-1", "-i", M + "black_thorns.mp3", "-i", B + "impact.wav"]
    fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc]",
          f"[1:a]atrim=0:{END:.2f},aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=1.0,afade=t=out:st={END - 2:.2f}:d=2,volume=-21dB[m0]",
          "[m0][sc]sidechaincompress=threshold=0.015:ratio=6:attack=30:release=450:makeup=1[md]", "[2:a]volume=-12dB,adelay=40:all=1[i0]"]
    mixin = ["[v]", "[md]", "[i0]"]; last = -9; prev = None
    for s in shots:
        key_ = (s["type"], s.get("src"), s.get("ss"))
        if key_ != prev and s["t0"] > 1 and s["t0"] - last >= 2.0:
            k = sum(1 for x in inp if x == "-i"); inp += ["-i", B + "whoosh.wav"]; fc.append(f"[{k}:a]volume=-27dB,adelay={int((s['t0'] - 0.1) * 1000)}:all=1[w{k}]"); mixin.append(f"[w{k}]"); last = s["t0"]
        prev = key_
    fc.append("".join(mixin) + f"amix=inputs={len(mixin)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[out]")
    sp.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "48000", S + "mix.wav"], check=True)

def final():
    open(S + "vcat.txt", "w").write("".join(f"file '{S}v_{i}.mp4'\n" for i in range(4)))
    sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", S + "vcat.txt", "-i", S + "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", S + "DailyNews_21Dec2026.mp4"], check=True)

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pieces": pieces()
    elif c == "rough": rough()
    elif c == "video": video(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "mix": mix()
    elif c == "final": final()
    elif c == "still":
        shots, END = plan(); t = float(sys.argv[2])
        b = sp.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", S + RN, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr = np.frombuffer(b, np.uint8).reshape(H, W, 3); s = next(x for x in shots if x["t0"] <= t < x["t1"])
        rd = FtReader(s["ft"], s["ss"] + (t - s["t0"]) * s.get("rate", 1.0), s.get("rate", 1.0)) if s["type"] == "ft" else None
        compose(t, s, fr, rd, caps_out(), END).save(S + f"st_{t}.jpg", quality=88)
