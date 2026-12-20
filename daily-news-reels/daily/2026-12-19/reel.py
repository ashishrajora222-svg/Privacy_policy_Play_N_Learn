"""19 Dec Daily News reel (9:16). Steps: python3 reel.py pieces | rough | video W N | mix | final | still T
Rules applied: hook first (no logo intro), screen change every ~3 s, face never covered, running 1-2 word captions
(bold words yellow), adaptive speed (slow parts up to ~1.2x, fast ~1.0x), music medium + whoosh on cuts."""
import sys, os, json, math, subprocess as sp, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily19/"
RAW = S + "raw/"; CARDS = S + "cards/"; FT = S + "ft/law.mp4"
R = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/"
sys.path.insert(0, R + "episode_chinakuri/final"); from keyer import key
KH, MU = R + "episode_chinakuri/fonts/Khand.ttf", R + "episode_chinakuri/fonts/Mukta.ttf"
LOGO = Image.open(R + "brand/logo.png").convert("RGBA").resize((84, 84), Image.LANCZOS)
W, H, FPS = 1080, 1920, 30
YEL, WHITE, RED = (255, 210, 31), (255, 255, 255), (220, 30, 40)
DROP = [(0, 8.3), (145.6, 148.3), (204.2, 999)]
BEAUTY = ("bilateral=sigmaS=6:sigmaR=0.06:planes=1,eq=brightness=0.02:contrast=1.04:saturation=1.05:gamma=1.03,"
          "unsharp=5:5:0.4:3:3:0")

# ---------------- captions (corrected text, source times) ----------------
CAP = [(8.56, 11.0, "आपका challan ग़लत कटा है?"), (11.0, 13.42, "तो court जाने से पहले"), (14.29, 16.45, "आधा पैसा जमा कराना होगा!"),
 (18.27, 20.31, "दिल्ली में यही नियम आया था"), (20.88, 23.11, "और वकील सड़क पर उतर आए"),
 (24.51, 27.73, "मामला traffic challan के नए नियम का है"), (30.2, 33.6, "अगर आपने challan को ग़लत बताया"),
 (33.6, 36.17, "और अफ़सर ने आपकी बात ठुकरा दी"), (36.53, 41.13, "तो court जाने से पहले challan की 50 प्रतिशत रक़म"),
 (41.55, 42.9, "जमा करानी पड़ेगी"), (43.75, 49.6, "वकीलों का कहना है कि ये आम आदमी के रास्ते में पैसे की दीवार है"),
 (50.49, 53.1, "और challan की सुनवाई court से हटाकर"), (53.73, 56.6, "SDM और अफ़सरों को दी जा रही है"),
 (57.28, 62.55, "Karkardooma court के बाहर 10 December से धरना चल रहा था"), (62.72, 66.0, "18 December की रात वकीलों की CM"),
 (66.07, 69.0, "Rekha Gupta से मुलाक़ात हुई"), (69.0, 71.79, "और सरकार ने नया system फ़िलहाल रोक दिया"),
 (72.39, 74.0, "जाँच के लिए कमेटी भी बनेगी"), (74.61, 79.88, "लेकिन 19 December को Karkardooma Bar के वकील फिर भी सड़क पर उतर आए"),
 (81.09, 84.31, "Police के मुताबिक़ कुछ लोगों ने barricade तोड़ने की"), (84.48, 90.48, "कोशिश की, और धक्का-मुक्की में East Delhi के DCP घायल हो गए"),
 (91.25, 94.51, "सवाल ये है, नियम रोका गया है"), (94.92, 96.23, "या हटाया गया है?"),
 (97.0, 105.82, "जब तक लिखित में साफ़ नहीं, तब तक हर गाड़ी वाले के सिर पर ये तलवार लटकी है"),
 (106.26, 109.0, "दिल्ली की Rouse Avenue court ने"), (109.4, 111.74, "Sonia Gandhi के ख़िलाफ़ FIR"),
 (112.31, 114.2, "दर्ज करने के आदेश दिए हैं"), (114.39, 118.69, "शिकायत ये है कि उनका नाम 1980 की voter list में था"),
 (119.57, 124.02, "जबकि उन्हें भारत की नागरिकता 1983 में मिली"), (124.97, 128.4, "Police को 22 December तक रिपोर्ट देनी है"),
 (128.96, 132.5, "याद रखिएगा, FIR का मतलब दोषी होना नहीं है"), (133.0, 137.54, "Sonia Gandhi इस मामले को राजनीति से प्रेरित बता चुकी हैं"),
 (139.08, 145.17, "और अब UP का, दोस्ती पक्की, सीटें कच्ची वाला खेल"), (148.43, 151.01, "Congress ने समाजवादी पार्टी को"),
 (151.29, 155.67, "सीटों पर फ़ैसले के लिए 17 December तक का वक़्त दिया था"), (156.66, 157.94, "वक़्त निकल गया"),
 (158.1, 164.74, "अब Congress ने UP की सभी 403 सीटों के लिए उम्मीदवारों से आवेदन माँगे हैं"),
 (165.69, 170.26, "रिपोर्टों के मुताबिक़ SP ने पहले 26 सीटों का offer दिया था"), (170.82, 175.3, "Congress ने उन्हें 121 सीटों की list थमा दी"),
 (176.45, 180.33, "उधर Akhilesh Yadav कह रहे हैं, गठबंधन मज़बूत है"), (180.7, 181.6, "यानी"),
 (181.81, 187.84, "मंच पर हाथ मिले, और टेबल के नीचे सीटों की खींचतान जारी है"),
 (188.57, 193.12, "आपकी राय बताइए, challan पर court जाने से पहले"), (193.46, 196.4, "आधा पैसा जमा कराना सही है या ग़लत?"),
 (197.52, 199.0, "Comment में लिखिएगा"), (199.08, 203.55, "नमस्कार, आप देख रहे थे CockroachBiceps, संवाद से समाधान तक")]
BOLD = {"ग़लत", "आधा", "पैसा", "50", "प्रतिशत", "दीवार", "SDM", "अफ़सरों", "10", "18", "19", "रोक", "घायल", "रोका", "हटाया", "तलवार",
        "FIR", "1980", "1983", "22", "दोषी", "17", "403", "26", "121", "मज़बूत", "खींचतान", "सही", "ग़लत?", "कटा", "court"}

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
        if P and 0 <= s - P[-1]["_e"] <= 0.6: P[-1]["_e"] = e
        else: P.append({"_s": s, "_e": e})
    Wd = [w for c in C for w in c["words"]]
    syl = lambda t: sum(1 for ch in t if ch in "अआइईउऊएऐओऔािीुूेैोौृ") + 0.5 * sum(1 for ch in t if "क" <= ch <= "ह") + 0.6 * sum(1 for ch in t if ch.isascii() and ch.isalpha())
    rates = []
    for p in P:
        ws = [w for w in Wd if w["s"] >= p["_s"] - 0.05 and w["e"] <= p["_e"] + 0.05]; sp_ = p["_e"] - p["_s"]
        p["_r"] = syl("".join(w["w"] for w in ws)) / sp_ if sp_ > 1.0 and ws else None
        if p["_r"]: rates.append(p["_r"])
    rates.sort(); TGT = rates[int(0.88 * (len(rates) - 1))]
    raw = [min(1.22, max(1.0, TGT / p["_r"])) if p["_r"] else 1.1 for p in P]
    out = []
    for i, p in enumerate(P):
        nb = [raw[j] for j in (i - 1, i + 1) if 0 <= j < len(P)]
        pre = min(0.2, (p["_s"] - P[i - 1]["_e"]) / 2) if i else 0.2
        post = min(0.24, (P[i + 1]["_s"] - p["_e"]) / 2) if i + 1 < len(P) else 0.3
        out.append({"a": round(p["_s"] - pre, 3), "b": round(p["_e"] + post, 3), "speed": round(0.6 * raw[i] + 0.4 * sum(nb) / len(nb), 3)})
    out[-1]["b"] = 205.45; out[-1]["speed"] = 1.0        # keep the full salute at the end
    json.dump(out, open(S + "pieces.json", "w"), indent=0)
    sp_ = sorted(p["speed"] for p in out)
    print(len(out), "pieces, dur", round(sum((p["b"] - p["a"]) / p["speed"] for p in out), 1), "speed med", sp_[len(sp_) // 2])

def load_p():
    P = json.load(open(S + "pieces.json")); cum = []; t = 0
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
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000", S + "rough.mp4"], check=True)
    print("rough done")

# ---------------- shot plan (source times) ----------------
def plan():
    P, cum, END = load_p()
    sh = []
    def add(a, b, typ, **kw): sh.append({"t0": T(a), "t1": T(b), "type": typ, **kw})
    add(8.3, 14.0, "face", zoom=1.1, hook=True)
    add(14.0, 17.5, "card", src="50pct")
    add(17.5, 20.6, "ft", ss=21.0)
    add(20.6, 24.3, "ft", ss=28.0)
    add(24.3, 30.0, "face", zoom=1.0, kw="नया challan नियम")
    add(30.0, 36.4, "face", zoom=1.1)
    add(36.4, 43.5, "card", src="50pct")
    add(43.5, 50.3, "face", zoom=1.06, kw="पैसे की दीवार")
    add(50.3, 57.0, "card", src="court_sdm")
    add(57.0, 62.6, "ft", ss=45.0)
    add(62.6, 72.2, "card", src="timeline")
    add(72.2, 80.5, "ft", ss=51.0)
    add(80.5, 84.4, "ft", ss=31.0)
    add(84.4, 90.9, "ft", ss=76.5, tag="DCP घायल")
    add(90.9, 96.6, "card", src="roka_hataya")
    add(96.6, 106.0, "face", zoom=1.1, kw="हर गाड़ी वाले पर तलवार")
    add(106.0, 112.1, "card", src="sonia")
    add(112.1, 119.3, "face", zoom=1.0, kw="FIR का आदेश")
    add(119.3, 128.7, "card", src="sonia")
    add(128.7, 138.5, "card", src="fir_not_guilty")
    add(138.5, 151.1, "card", src="deadline")
    add(151.1, 158.0, "face", zoom=1.1, kw="17 Dec की deadline")
    add(158.0, 165.4, "card", src="deadline")
    add(165.4, 176.0, "card", src="26vs121")
    add(176.0, 182.0, "card", src="akhilesh")
    add(182.0, 188.3, "face", zoom=1.1, kw="सीटों की खींचतान")
    add(188.3, 197.2, "card", src="poll")
    add(197.2, 204.2, "face", zoom=1.0)
    sh.sort(key=lambda s: s["t0"]); out = []; cur = 0.0
    for s in sh:
        s["t0"] = max(s["t0"], cur)
        if s["t1"] > s["t0"]: out.append(s); cur = s["t1"]
    out[-1]["t1"] = END
    # split long shots: card <-> face punch-in every ~3.2 s; footage alternates with face
    res = []
    for s in out:
        d = s["t1"] - s["t0"]
        if d <= 4.2 or s.get("hook"): res.append(s); continue
        n = max(2, round(d / 3.2)); L = d / n
        for k in range(n):
            p = dict(s); p["t0"] = s["t0"] + k * L; p["t1"] = s["t0"] + (k + 1) * L
            if s["type"] in ("card", "ft") and k % 2 == 1 and k != n - 1: p["type"] = "face"; p["zoom"] = 1.08
            elif s["type"] == "face": p["zoom"] = [1.0, 1.1, 1.04, 1.13][k % 4]
            if s["type"] == "ft" and p["type"] == "ft": p["ss"] = s["ss"] + k * L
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
    if big: z = 0.95 * zoom; cx, cy = 540, 560            # head centre lands here; hands stay above the band
    else: z = 0.58; cx, cy = 540, 980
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
                d = ImageDraw.Draw(img); lt = t - acc; n = int(104 * (0.82 + 0.18 * min(1, lt / 0.12))); f = fnt(KH, n)
                full = " ".join(c)
                while d.textlength(full, font=f) > W - 120 and n > 50: n -= 6; f = fnt(KH, n)
                x = W / 2 - d.textlength(full, font=f) / 2
                for w in c:
                    col = YEL if w.strip("।,?!\"“”()") in BOLD else WHITE
                    d.text((x, 1600), w, font=f, fill=col, anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0)); x += d.textlength(w + " ", font=f)
                return
            acc = e
        return

class FtReader:
    def __init__(self, ss):
        self.p = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", FT, "-vf", "crop=1000:563:20:110,scale=1020:574,fps=30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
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
            top = top.convert("RGBA"); lt = t - s["t0"]; a = min(1, lt / 0.18)
            T2 = top.resize((int(top.width * (0.94 + 0.06 * a)), int(top.height * (0.94 + 0.06 * a))), Image.BILINEAR)
            sh = Image.new("RGBA", (T2.width + 40, T2.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((20, 24, T2.width + 20, T2.height + 24), fill=(0, 0, 0, 150))
            img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), ((W - T2.width) // 2 - 20, 150 - 20))
            img.alpha_composite(T2, ((W - T2.width) // 2, 150))
            if typ == "ft":
                d = ImageDraw.Draw(img); tg = s.get("tag", "दिल्ली · 19 Dec")
                d.rounded_rectangle((60, 170, 60 + d.textlength(tg, font=fnt(MU, 34)) + 40, 222), 10, fill=(220, 30, 40, 230)); d.text((80, 196), tg, font=fnt(MU, 34), fill=WHITE, anchor="lm")
    d = ImageDraw.Draw(img)
    if typ == "face" and not s.get("hook"):
        if s.get("kw"):
            lt = t - s["t0"]; sc = 0.7 + 0.3 * min(1, lt / 0.15); n = int(84 * sc); f = fnt(KH, n); tw = d.textlength(s["kw"], font=f)
            d.rounded_rectangle((W / 2 - tw / 2 - 30, 210 - n * 0.62, W / 2 + tw / 2 + 30, 210 + n * 0.62), 16, fill=YEL); d.text((W / 2, 210), s["kw"], font=f, fill=(12, 14, 26), anchor="mm")
    if s.get("hook"):
        lt = t - s["t0"]; a = min(1, lt / 0.25)
        ctext(d, 230, "Challan ग़लत?", int(118 * (0.8 + 0.2 * a)), WHITE); ctext(d, 370, "पहले आधा पैसा भरो!", int(120 * (0.8 + 0.2 * a)), YEL)
    L = Image.new("RGBA", (W, H - BAND + 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for yy in range(40): ld.line([(0, yy), (W, yy)], fill=(10, 10, 14, int(235 * yy / 40)))
    ld.rectangle((0, 40, W, H), fill=(10, 10, 14, 235)); img.alpha_composite(L, (0, BAND - 40)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 10), fill=(40, 40, 50)); d.rectangle((0, 0, int(W * t / END), 10), fill=YEL)
    d.rounded_rectangle((40, 40, W - 40, 96), 12, fill=RED); d.text((W / 2, 68), "आज की 3 ख़बरें · CockroachBiceps", font=fnt(MU, 32), fill=WHITE, anchor="mm")
    img.alpha_composite(LOGO, (W - 120, BAND + 10))
    caption(img, t, caps)
    return img.convert("RGB")

def caps_out():
    return [(T(a), T(b) + 0.12, txt) for a, b, txt in CAP]

def video(w, nw):
    shots, END = plan(); caps = caps_out(); nf = int(END * FPS); per = math.ceil(nf / nw); f0, f1 = w * per, min(nf, (w + 1) * per)
    anc = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{f0 / FPS:.4f}", "-i", S + "rough.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", S + f"v_{w}.mp4"], stdin=sp.PIPE)
    rd = None; rid = None; last = None
    for fi in range(f0, f1):
        t = fi / FPS; b = anc.stdout.read(W * H * 3)
        fr = np.frombuffer(b, np.uint8).reshape(H, W, 3) if len(b) == W * H * 3 else last; last = fr
        s = next((x for x in shots if x["t0"] <= t < x["t1"]), shots[-1])
        if s["type"] == "ft" and rid != id(s):
            if rd: rd.close()
            rd = FtReader(s["ss"] + (t - s["t0"])); rid = id(s)
        enc.stdin.write(compose(t, s, fr, rd if s["type"] == "ft" else None, caps, END).tobytes())
    enc.stdin.close(); enc.wait(); anc.kill()

def mix():
    shots, END = plan(); B = R + "brand/"; M = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/music/"
    inp = ["-i", S + "rough.mp4", "-stream_loop", "-1", "-i", M + "black_thorns.mp3", "-i", B + "impact.wav"]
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
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", S + "DailyNews_19Dec2026.mp4"], check=True)

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pieces": pieces()
    elif c == "rough": rough()
    elif c == "video": video(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "mix": mix()
    elif c == "final": final()
    elif c == "still":
        shots, END = plan(); t = float(sys.argv[2])
        b = sp.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", S + "rough.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr = np.frombuffer(b, np.uint8).reshape(H, W, 3); s = next(x for x in shots if x["t0"] <= t < x["t1"])
        rd = FtReader(s["ss"] + (t - s["t0"])) if s["type"] == "ft" else None
        compose(t, s, fr, rd, caps_out(), END).save(S + f"st_{t}.jpg", quality=88)
