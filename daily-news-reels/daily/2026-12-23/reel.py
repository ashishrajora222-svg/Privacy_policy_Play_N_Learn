"""23 Dec Daily News, audio-only reel (1080x1920, 30fps). python3 reel.py audio | shot N | all | mix | final | still T [T..]
No anchor. Corner logo always on, y>=1450 black, captions under the logo row, every AI clip tagged."""
import sys, os, json, math, random, subprocess as sp, functools, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
R = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/"
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily23/"
RAW = S + "raw/"; MUS = S + "../music/"; B = R + "brand/"
KH, MU = R + "episode_chinakuri/fonts/Khand.ttf", R + "episode_chinakuri/fonts/Mukta.ttf"
W, H, FPS = 1080, 1920, 30
FADE, SAFE = 1330, 1450; CAPY = 336
YEL, WHITE, RED, ORG = (255, 210, 31), (255, 255, 255), (226, 38, 46), (255, 140, 40)
CLIPS = {"bus": RAW + "ai_untitled.mp4", "pedal": RAW + "ai_brake.mp4", "veg": RAW + "ai_veg.mp4"}

# ---- voice pieces (source seconds) and gap after each in output seconds; dynamic speed 1.10-1.15x from speaking rate
RAWP = [(6.08, 10.66, .06), (10.90, 12.96, .04), (13.12, 18.78, .12), (19.20, 21.86, .08), (22.12, 25.50, .26), (26.58, 29.06, .06), (29.28, 30.34, 0), (30.52, 31.58, .03), (31.72, 34.68, .06), (34.92, 38.42, .04), (38.60, 41.04, .26),
 (41.86, 44.74, .04), (44.84, 47.76, .04), (48.02, 50.84, .06), (51.06, 53.02, .26), (53.62, 57.08, .02), (57.58, 63.62, .06), (63.80, 70.54, .14), (70.94, 76.40, .10), (76.74, 82.54, .04), (82.78, 83.42, 0), (83.52, 88.00, .16),
 (88.94, 92.52, .03), (92.64, 95.64, .05), (95.86, 99.40, .10), (99.68, 100.88, .04), (100.98, 104.0, .03), (104.36, 110.08, .08), (110.30, 111.98, .08), (112.20, 114.0, .34), (115.10, 117.72, .04), (117.84, 121.12, .02), (121.32, 122.48, .10),
 (122.90, 127.92, .02), (128.06, 131.68, .06), (132.12, 135.68, .08), (136.30, 142.0, .05), (142.20, 144.84, .14), (145.64, 146.36, 0), (146.48, 149.78, .02), (149.94, 154.40, .10), (155.04, 156.0, .02), (156.24, 158.80, .02), (158.98, 162.70, .24),
 (163.98, 168.50, .06), (168.86, 175.30, .06), (175.64, 180.96, .06), (181.28, 184.44, .02), (184.56, 187.36, .02), (187.52, 189.70, .16), (190.54, 194.12, .03), (194.30, 196.78, .08), (197.24, 202.0, .10), (202.58, 208.96, .06), (209.40, 213.18, .04),
 (213.44, 215.42, .02), (215.62, 217.76, .12), (218.42, 223.92, .14), (224.82, 226.66, .04), (226.96, 230.08, .26), (231.36, 232.98, 0), (233.06, 235.20, .02), (235.36, 239.86, .10), (240.22, 244.62, .02), (244.88, 247.22, .02), (247.34, 249.48, .08), (249.78, 253.06, .9)]
CAP = [(10.96, "और उसी दिन"), (11.96, "*Gurugram* में"), (13.18, "एक flat में"), (14.5, "*आग* लग गई"), (15.26, "और उससे"), (15.96, "बचते हुए"), (16.7, "एक महिला की"), (17.82, "*मौत* हो गई"),
       (19.28, "दोनों हादसों का"), (20.42, "सवाल *एक ही* है"), (26.65, "*21 December*"), (28.03, "*Sangam Vihar*"), (29.34, "DTC की"), (30.54, "एक *electric* बस"),
       (31.79, "कई गाड़ियों"), (32.87, "और लोगों को"), (33.51, "*कुचलती* चली गई"), (34.98, "इसमें अभी तक"), (36.36, "*8* लोगों की"), (37.42, "*मौत* हो चुकी है"), (38.64, "और *30* से"), (39.3, "ज़्यादा लोग"), (40.14, "*घायल* हैं"),
 (41.92, "पहले कहा"), (42.5, "गया था कि"), (43.5, "*brake fail* हुए हैं"), (44.89, "और अब"), (45.83, "driver का"), (46.49, "*बयान* सामने"), (47.2, "आया है"), (48.09, "brake की जगह"), (49.05, "*accelerator*"), (49.95, "दब गया था"), (51.13, "जाँच अभी"), (52.2, "*जारी* है"),
 (53.68, "और उसी दिन"), (54.66, "*Gurugram*"), (55.44, "*Sector 37*"), (57.66, "*ILD Grand*"), (58.82, "society की"), (60.16, "*16वीं* मंज़िल के"), (61.4, "एक flat में"), (62.32, "*भीषण आग*"), (63.06, "लग गई"), (63.85, "बचने की"), (64.57, "कोशिश में"), (65.63, "*42 साल* की"), (66.73, "एक महिला"), (67.31, "ऊपर से गिर गईं"), (68.89, "और उनकी"), (69.57, "*जान* चली गई"),
 (71.0, "लोगों का"), (71.72, "*आरोप* है"), (72.46, "कि ना तो"), (72.98, "*fire alarm* बजा"), (74.32, "और ना ही"), (75.1, "*sprinkler* चालू हुआ"), (76.8, "ख़बर ये भी है"), (77.96, "कि सरकार की"), (79.24, "*42 मीटर* वाली"), (80.92, "सीढ़ी भी"), (81.62, "*ख़राब* थी"), (82.83, "और"), (83.57, "ऊँची मंज़िल तक"), (84.89, "पहुँचने वाली गाड़ी"), (86.27, "*दो घंटे*"), (87.23, "बाद आई"),
 (88.99, "अब क़रीब"), (89.85, "*74 flat*"), (90.97, "ख़ाली कराए गए"), (92.69, "अब society के"), (93.73, "*दो अधिकारी*"), (94.51, "*हिरासत* में हैं"), (95.9, "लेकिन police को"), (97.2, "*builder* अब तक"), (98.48, "नहीं मिला है"), (99.72, "*और सुनिए*"), (101.03, "building के पास"), (102.31, "*fire NOC* थी"), (103.3, "यानी"), (104.41, "आग से सुरक्षा की"), (105.95, "*सरकारी मंज़ूरी*"), (107.47, "जो तो"), (108.05, "*2027* तक"), (109.03, "चलनी थी"),
 (115.54, "अब चलते हैं"), (116.54, "*राजनीति* की तरफ़"), (117.87, "जहाँ चुनाव"), (118.77, "आते ही"), (119.59, "सरकार की"), (120.37, "*रफ़्तार*"), (121.35, "*बदल* जाती है"), (122.95, "UP में"), (123.61, "*चुनाव* से"), (124.21, "ठीक पहले"), (125.11, "*Modi* ने"), (125.79, "महिलाओं को"), (126.65, "*पैसे* देने वाली"), (128.09, "*CM KAMAL* योजना"), (129.73, "पहली किस्त"), (130.77, "जारी की"), (132.15, "*एक करोड़*"), (132.97, "महिलाओं को"), (133.83, "*दस-दस हज़ार*"), (134.93, "रुपये मिले"),
 (136.33, "*15 December* को"), (137.71, "form खुले थे"), (138.89, "और *22 December* को"), (140.73, "पैसे भी आ गए"), (142.23, "मतलब"), (142.73, "*सात दिन* में"), (143.79, "काम ख़तम!"), (145.68, "और"), (146.51, "उसी UP में"), (147.77, "चुनाव अधिकारी"), (148.73, "का कहना है"), (149.97, "*एक करोड़* से"), (151.17, "ज़्यादा लोग"), (152.01, "अभी भी"), (152.65, "*voter list*"), (153.4, "से बाहर हैं"), (155.08, "यानी"), (156.27, "एक करोड़ *खाते*"), (157.95, "तो मिल गए"), (159.01, "लेकिन"), (159.55, "एक करोड़ *वोटर*"), (160.93, "वो अभी तक"), (161.95, "नहीं मिले!"),
 (164.02, "ये तो थी"), (164.76, "*सरकार* की बात"), (165.76, "और"), (166.3, "*विपक्ष* का हाल"), (167.56, "भी सुन लीजिए"), (168.9, "UP चुनाव"), (169.84, "साथ लड़ने के लिए"), (171.16, "*Congress* और"), (172.02, "*समाजवादी पार्टी* में"), (173.36, "*सीटों* का बँटवारा"), (174.4, "चल रहा है"), (175.67, "*Priyanka Gandhi* ने"), (176.75, "*Akhilesh Yadav* को"), (178.23, "अपनी सीटों की"), (179.33, "*नई list*"), (180.11, "दे दी है"), (181.32, "जब पत्रकारों ने"), (182.52, "पूछा"), (182.96, "क्या *deal पक्की*?"), (184.6, "तो Akhilesh ने"), (185.48, "*file* दिखाई"), (186.5, "और कहा"), (187.55, "सब इसी"), (188.47, "*file में बंद* है"),
 (190.57, "तो Congress ने"), (191.55, "माँगी थीं"), (192.21, "*181 सीटें*"), (194.32, "SP ने"), (195.06, "शुरू किया"), (195.82, "*26* से"), (197.28, "*India Today* के"), (198.22, "सूत्र बताते हैं"), (199.78, "बात अब क़रीब"), (200.94, "*80* पर है"), (202.62, "*22 December* को"), (204.04, "Congress ने"), (204.98, "*X* पर"), (206.28, "Priyanka और"), (207.22, "Akhilesh की"), (207.94, "*तस्वीर* डाली"), (209.43, "साथ में"), (210.09, "दोनों के"), (210.61, "चुनाव चिह्न"), (211.53, "*हाथ* और"), (212.51, "*साइकिल*"), (213.46, "यानी *इशारा*"), (214.66, "मिल गया"), (215.64, "सीटों का *ऐलान*"), (216.76, "बाक़ी है"),
 (218.46, "अब ये समझ"), (219.3, "नहीं आ रहा कि"), (220.24, "ये *गठबंधन* है"), (221.8, "या *सब्ज़ी mandi*"), (222.84, "का मोलभाव?"), (224.86, "सीटें तो"), (225.52, "*file में बंद* हैं"), (226.99, "परंतु"), (227.59, "*जनता के मुद्दे*"), (228.75, "किस file में हैं?"), (231.43, "तो *चुनाव* की किस्त"), (233.1, "*सात दिन* में"), (234.16, "पहुँच सकती है"), (235.39, "परंतु"), (236.03, "आग बुझाने वाली"), (237.21, "*सीढ़ी*"), (237.67, "वक़्त पर"), (238.49, "*क्यों नहीं*"), (238.97, "पहुँच सकती?"),
 (240.25, "क्या आपकी"), (241.05, "building में"), (241.73, "*fire alarm*"), (242.43, "आख़िरी बार"), (243.63, "जाँचा गया था?"), (246.13, "तो *कब* जाँचा"), (246.95, "गया था?"), (247.37, "हमें *comment* में"), (248.35, "ज़रूर बताइएगा"), (249.8, "नमस्कार"), (250.74, "आप देख रहे थे"), (251.98, "*CockroachBiceps*")]
def _speeds():
    syl = lambda t: sum(1 for c in t if c in "अआइईउऊएऐओऔािीुूेैोौृ") + .5 * sum(1 for c in t if "क" <= c <= "ह") + .6 * sum(1 for c in t if c.isascii() and c.isalpha())
    r = [sum(syl(x) for t, x in CAP if a - .1 <= t < b) / (b - a) for a, b, _ in RAWP]; ok = sorted(x for x in r if x > 0); hi = ok[int(.8 * len(ok))]; lo = ok[int(.15 * len(ok))]
    raw = [1.155 - .04 * max(0., min(1., (x - lo) / (hi - lo))) if x > 0 else 1.12 for x in r]
    return [round(max(1.10, min(1.15, .6 * raw[i] + .2 * raw[max(0, i - 1)] + .2 * raw[min(len(raw) - 1, i + 1)])), 3) for i in range(len(raw))]
def _tight():
    """split pieces at pauses > 0.13 s and leave 0.11 s of each, trim silent edges; no words are removed"""
    f = S + "tight.json"
    if os.path.exists(f): return [tuple(x) for x in json.load(open(f))]
    x = np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-i", RAW + "v.16k.wav", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); h = 160
    e = np.convolve(20 * np.log10(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-9), np.ones(3) / 3, "same"); out = []
    for (a, b, g), v in zip(RAWP, _speeds()):
        cur = a; i0 = int(a * 100); q = e[i0:int(b * 100)] < -36; i = 0
        while i < len(q):
            if not q[i]: i += 1; continue
            j = i
            while j < len(q) and q[j]: j += 1
            if i <= 8: cur = max(cur, a + j / 100 - .05)
            elif j >= len(q) - 2: b = min(b, a + i / 100 + .07)
            elif j - i > 13: out.append((cur, a + i / 100 + .055, 0., v)); cur = a + j / 100 - .055
            i = j
        out.append((cur, b, g, v))
    json.dump(out, open(f, "w")); return out
_P = [x for x in _tight() if not 244.7 < x[0] < 246.0];  # one repeat of the alarm question removed (chairperson, 22 Dec)
RAWP = [x[:3] for x in _P]; SPS = [x[3] for x in _P]
def tl():
    t = 0; o = []
    for (a, b, g), v in zip(RAWP, SPS): d = (b - a) / v; o.append((a, b, t, t + d)); t += d + g
    return o, t
_TL = tl()
def T(x):
    for a, b, t0, t1 in _TL[0]:
        if x < a: return t0
        if x <= b: return t0 + (x - a) / (b - a) * (t1 - t0)
    return _TL[1]
END = _TL[1]
NOCAP = [(0, 10.8), (21.9, 26.4), (110.2, 114.9), (143.7, 145.5), (249.7, 254)]

# ---- helpers
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
eo = lambda x: 1 - (1 - clamp(x)) ** 3
def back(x): x = clamp(x); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
@functools.lru_cache(None)
def F(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def text(img, xy, s, n, col, font=KH, st=0, anchor="mm", alpha=1., glow=None, scale=1., sc=(0, 0, 0)):
    n = max(8, int(n * scale)); f = F(font, n); d0 = ImageDraw.Draw(img); bb = d0.textbbox(xy, s, font=f, anchor=anchor, stroke_width=st)
    pad = 60 if glow else 14; x0, y0 = int(bb[0]) - pad, int(bb[1]) - pad; L = Image.new("RGBA", (int(bb[2] - bb[0]) + 2 * pad, int(bb[3] - bb[1]) + 2 * pad), (0, 0, 0, 0))
    p = (xy[0] - x0, xy[1] - y0)
    if glow:
        g = Image.new("RGBA", L.size, glow + (0,)); ImageDraw.Draw(g).text(p, s, font=f, fill=glow + (210,), anchor=anchor); L = Image.alpha_composite(L, g.filter(ImageFilter.GaussianBlur(22)))
    ImageDraw.Draw(L).text(p, s, font=f, fill=col + (255,), anchor=anchor, stroke_width=st, stroke_fill=sc + (255,))
    if alpha < 1: L.putalpha(L.getchannel("A").point(lambda v: int(v * max(0, alpha))))
    paste(img, L, x0, y0)
def paste(img, L, x, y):
    x, y = int(x), int(y); cx, cy = max(0, -x), max(0, -y); cw, ch = min(L.width, img.width - x), min(L.height, img.height - y)
    if cw > cx and ch > cy: img.alpha_composite(L.crop((cx, cy, cw, ch)), (x + cx, y + cy))
def tw(s, n, font=KH): return F(font, n).getlength(s)
def pill(img, cx, cy, s, n, bg, fg, font=KH, a=1., px=30, scale=1.):
    n = int(n * scale); w = tw(s, n, font) / 2 + px; h = n * .66; L = Image.new("RGBA", (int(2 * w) + 4, int(2 * h) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((1, 1, 2 * w, 2 * h), 16, fill=bg + (int(255 * a),)); d.text((w, h), s, font=F(font, n), fill=fg + (int(255 * a),), anchor="mm"); paste(img, L, cx - w, cy - h)
def dark(img, a, col=(6, 7, 14)): img.alpha_composite(Image.new("RGBA", img.size, col + (int(255 * a),)))
_yy, _xx = np.mgrid[0:H // 4, 0:W // 4]
def vign(col, k):
    r = np.hypot((_xx - W / 8) / (W / 8), (_yy - 180) / 260); a = (np.clip(r - .55, 0, 1) * 255 * k).clip(0, 255).astype(np.uint8)
    L = Image.new("RGBA", (W, H), col + (0,)); L.putalpha(Image.fromarray(a).resize((W, H), Image.BILINEAR)); return L
class Clip:
    """9:16 source shown from y=470 of the clip so the AI mark stays visible above the black zone."""
    def __init__(s, k, ss, rate=1.):
        s.k = k; s.w, s.h = (864, 1920) if k == "stage" else (W, H); s.p = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss}", "-i", CLIPS[k], "-vf", f"setpts=(PTS-STARTPTS)/{rate}" + (",minterpolate=fps=30:mi_mode=blend" if rate < 1 else "") + (",scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" if k != "stage" else "") + ",fps=30", "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE); s.f = None
    def next(s):
        b = s.p.stdout.read(s.w * s.h * 3)
        if len(b) == s.w * s.h * 3: s.f = Image.frombuffer("RGB", (s.w, s.h), b)
        return s.f
def view(fr, z=1., cx=.5, cy=.5, shift=470):
    """camera on the clip: z zoom around (cx, cy) of the visible window"""
    w, h = W / z, 1450 / z; x = clamp(cx * W - w / 2, 0, W - w); y = clamp(shift + cy * 1450 - h / 2, 0, H - h)
    o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); o.paste(fr.resize((W, 1450), Image.LANCZOS if z > 1.01 else Image.BILINEAR, box=(x, y, x + w, y + h)), (0, 0)); return o
def grade(img, r=1., g=1., b=1., c=1.):
    lut = []
    for k in (r, g, b): lut += [int(clamp((v / 255 - .5) * c + .5) * 255 * k) if k <= 1 else min(255, int(clamp((v / 255 - .5) * c + .5) * 255 * k)) for v in range(256)]
    return img.convert("RGB").point(lut).convert("RGBA")

# ---- GFX worlds
@functools.lru_cache(None)
def mapbg():
    rnd = random.Random(7); s = 2; M = Image.new("RGB", (1800 * s, 2200 * s), (11, 16, 30)); d = ImageDraw.Draw(M)
    def road(p, q, w, c, j=60, n=14):
        pts = [(p[0] + (q[0] - p[0]) * i / n + rnd.uniform(-j, j), p[1] + (q[1] - p[1]) * i / n + rnd.uniform(-j, j)) for i in range(n + 1)]
        d.line([(x * s, y * s) for x, y in pts], fill=c, width=w * s, joint="curve")
    for i in range(46): road((-50, rnd.uniform(0, 2200)), (1850, rnd.uniform(0, 2200)), 2, (28, 38, 62), 22)
    for i in range(40): road((rnd.uniform(0, 1800), -50), (rnd.uniform(0, 1800), 2250), 2, (28, 38, 62), 22)
    for i in range(7): road((-50, 200 + i * 300 + rnd.uniform(-80, 80)), (1850, 100 + i * 310 + rnd.uniform(-160, 160)), 7, (44, 60, 96), 30)
    for i in range(6): road((100 + i * 320, -50), (60 + i * 330 + rnd.uniform(-160, 160), 2250), 7, (44, 60, 96), 30)
    road((1500, -50), (1640, 2250), 38, (18, 44, 74), 55, 10)
    return M.resize((1800, 2200), Image.LANCZOS)
SV, GG = (1230, 860), (560, 1180)       # Sangam Vihar and Gurugram Sector 37: relative direction is true, distance schematic
def mapview(cx, cy, z):
    w, h = W / z, 1450 / z; x = clamp(cx - w / 2, 0, 1800 - w); y = clamp(cy - h / 2, 0, 2200 - h); o = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    o.paste(mapbg().resize((W, 1450), Image.BICUBIC, box=(x, y, x + w, y + h)), (0, 0)); return o, lambda p: ((p[0] - x) * z, (p[1] - y) * z)
def pin(img, p, t, col=RED, r=30):
    d = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); q = ImageDraw.Draw(d)
    for k in range(3):
        u = (t * .9 + k / 3) % 1
        if t > .25: q.ellipse((210 - 190 * u, 210 - 190 * u, 210 + 190 * u, 210 + 190 * u), outline=col + (int(200 * (1 - u)),), width=5)
    paste(img, d, p[0] - 210, p[1] - 210); dy = -300 * (1 - back(t / .35)); x, y = p[0], p[1] + dy
    P = Image.new("RGBA", (r * 8, r * 12), (0, 0, 0, 0)); q = ImageDraw.Draw(P); c = r * 4; k = r * 2
    q.polygon([(c - k * .86, r * 4 + k * .5), (c + k * .86, r * 4 + k * .5), (c, r * 11)], fill=col + (255,)); q.ellipse((c - k, r * 2, c + k, r * 6), fill=col + (255,)); q.ellipse((c - k * .42, r * 4 - k * .42, c + k * .42, r * 4 + k * .42), fill=(255, 255, 255, 255))
    P = P.resize((r * 4, r * 6), Image.LANCZOS); paste(img, P, x - r * 2, y - r * 5.5)
FL = 24; FH = 92; TWX = 640
@functools.lru_cache(None)
def tower():
    rnd = random.Random(3); hh = FL * FH + 260; I = Image.new("RGBA", (TWX, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(I); d.rectangle((0, 60, TWX, hh), fill=(36, 42, 60, 255)); d.rectangle((0, 60, 26, hh), fill=(52, 60, 84, 255)); d.rectangle((TWX - 26, 60, TWX, hh), fill=(24, 28, 42, 255)); d.rectangle((220, 10, 420, 60), fill=(30, 35, 52, 255))
    for f in range(FL):
        y = hh - 200 - (f + 1) * FH; d.rectangle((0, y + FH - 9, TWX, y + FH), fill=(58, 66, 92, 255))
        for c in range(4):
            x = 48 + c * 140; lit = rnd.random() < .34; col = (252, 214, 140) if lit else (18, 24, 40); d.rectangle((x, y + 14, x + 112, y + FH - 22), fill=col + (255,)); d.line((x + 56, y + 14, x + 56, y + FH - 22), fill=(48, 56, 80, 255), width=4)
            d.line((x - 4, y + FH - 34, x + 116, y + FH - 34), fill=(92, 102, 132, 255), width=3)
    d.rectangle((250, hh - 190, 390, hh), fill=(14, 18, 30, 255)); return I
def floor_y(n): return FL * FH + 260 - 200 - n * FH      # top of floor n in tower image
def sky(): 
    a = np.linspace(0, 1, 1450)[:, None, None]; g = (np.array([12, 16, 34]) * (1 - a) + np.array([58, 36, 44]) * a).astype(np.uint8); o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); o.paste(Image.fromarray(np.repeat(g, W, 1)), (0, 0)); return o
SKY = sky()
@functools.lru_cache(None)
def puff(r, col, a):
    n = r * 2; y, x = np.mgrid[0:n, 0:n]; q = np.clip(1 - np.hypot(x - r, y - r) / r, 0, 1) ** 1.6; L = np.zeros((n, n, 4), np.uint8); L[..., :3] = col; L[..., 3] = (q * a).astype(np.uint8); return Image.fromarray(L)
def fire(img, x, y, t, k=1.):
    rnd = random.Random(11); g = puff(330, ORG, int(210 * k * (0.85 + .15 * math.sin(t * 17)))); paste(img, g, x - 330, y - 330)
    for i in range(46):
        ph, sp_, dx = rnd.random(), rnd.uniform(.35, .6), rnd.uniform(-60, 60); u = (t * sp_ + ph) % 1; r = int((60 + 150 * u) / 10) * 10; paste(img, puff(r, (96, 92, 98), int(190 * k * (1 - u) * min(1, u * 6) / 12) * 12), x + dx + 130 * u + 26 * math.sin(3 * u + i) - r, y - 30 - 620 * u - r)
    for i in range(30):
        ph, sp_, dx = rnd.random(), rnd.uniform(1.2, 2.0), rnd.uniform(-58, 58); u = (t * sp_ + ph) % 1; r = max(10, int(74 * (1 - u) / 6) * 6); paste(img, puff(r, (255, 170 if i % 3 else 220, 60 if i % 3 else 130), int(200 * k * (1 - u) / 20) * 20), x + dx * (1 - .4 * u) - r, y + 26 - 120 * u - r)
def bldg(floor, z=1., cy=860):
    """tower with floor n at screen y=cy"""
    o = SKY.copy(); t = tower(); ty = floor_y(floor) + FH / 2; w, h = int(TWX * z), int(t.height * z); top = cy - ty * z
    y0 = max(0, int(-top / z)); y1 = min(t.height, int((1450 - top) / z) + 1); cr = t.crop((0, y0, TWX, y1)); cr = cr.resize((w, int(cr.height * z)), Image.LANCZOS); paste(o, cr, (W - w) // 2 + 60, top + y0 * z); return o
def lamp(on, t, s=1.):
    I = Image.new("RGBA", (440, 440), (0, 0, 0, 0))
    if on > 0:
        fl = 1 + .07 * math.sin(t * 13) + .04 * math.sin(t * 29); g = puff(200, (255, 150, 50), int(130 * on)); I.alpha_composite(g, (20, 0)); q = Image.new("RGBA", (440, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(q); hh = 96 * fl * on; sw = 5 * math.sin(t * 7)
        d.polygon([(220 + sw, 236 - hh), (246, 206), (238, 236), (220, 246), (202, 236), (194, 206)], fill=(255, 176, 50, 255)); d.polygon([(220 + sw * .6, 236 - hh * .6), (234, 218), (220, 240), (206, 218)], fill=(255, 244, 200, 255)); I.alpha_composite(q.filter(ImageFilter.GaussianBlur(2.2)))
    d = ImageDraw.Draw(I); d.pieslice((120, 176, 320, 326), 0, 180, fill=(150, 74, 40, 255)); d.ellipse((120, 232, 320, 270), fill=(108, 50, 28, 255)); d.ellipse((136, 238, 304, 264), fill=(70, 32, 20, 255)); return I.resize((int(440 * s),) * 2, Image.LANCZOS)

# ---- shots: (src_start, name). each draws f(lt, d, clip_frame)
def s_hook1(t, d, fr):
    o = grade(view(fr, 1.06 + .10 * t / d, .62, .36), 1., .93, .95, 1.12); o.alpha_composite(vign((90, 0, 0), .7)); u = t - .25
    if u > 0: text(o, (W / 2, 640), "बेक़ाबू बस", 210, WHITE, st=10, scale=1.7 - .7 * eo(u / .16), alpha=u / .1, glow=(200, 20, 20))
    return o
def s_hook2(t, d, fr):
    z = 1.75 + .10 * t / d; sh = 14 * math.exp(-t * 9); o = grade(view(fr, z, .72 + sh / 900 * math.sin(t * 90), .37 + sh / 1200 * math.cos(t * 80)), 1.05, .72, .72, 1.2); dark(o, .30, (40, 0, 0))
    text(o, (300, 700), "8", 520, YEL, st=12, scale=2.2 - 1.2 * eo(t / .18), alpha=t / .08, glow=(220, 30, 20)); u = t - .30
    if u > 0: x = 60 * (1 - eo(u / .2)); text(o, (500 + x, 630), "लोगों की", 130, WHITE, st=8, anchor="lm", alpha=u / .15); text(o, (500 + x, 780), "जान गई", 170, WHITE, st=9, anchor="lm", alpha=u / .15, glow=(200, 20, 20))
    return o
def s_map2(t, d, fr):
    e = eo(t / .9); cx, cy = SV[0] + (GG[0] + 60 - SV[0]) * e, SV[1] + (GG[1] - 90 - SV[1]) * e; o, m = mapview(cx, cy, 1.25 + .25 * e); a, b = m(SV), m(GG); L = Image.new("RGBA", o.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); n = int(40 * eo(t / .7)); mid = ((a[0] + b[0]) / 2, min(a[1], b[1]) - 260)
    pt = lambda u: ((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * mid[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * mid[1] + u * u * b[1])
    for i in range(n):
        if i % 2 == 0: q.line([pt(i / 40), pt((i + 1) / 40)], fill=YEL + (255,), width=9)
    o.alpha_composite(L); pin(o, a, 9, (120, 130, 160)); 
    if t > .55: pin(o, b, t - .55); pill(o, b[0], b[1] + 95, "Gurugram · Sector 37", 74, RED, WHITE, a=clamp((t - .7) / .15), scale=.8 + .2 * back((t - .7) / .3))
    return o
def s_fire(t, d, fr):
    e = eo(t / 1.5); fl = 3 + 13 * e; z = 1.0 + .45 * clamp((t - 1.5) / (d - 1.5)) * .6; o = bldg(fl, z, 800); x = W / 2 + 60 + (48 + 140 + 56 - TWX / 2) * z
    if t > .9: fire(o, x, 800 + (16 - 0 - fl) * -FH * z, t, clamp((t - .9) / .7))
    o.alpha_composite(vign((0, 0, 0), .8)); n = int(round(fl)); cx = 158
    text(o, (cx, 790), str(n), 190, YEL if n == 16 else WHITE, st=8, scale=1 + .12 * (n == 16) * math.exp(-max(0, t - 1.3) * 5)); text(o, (cx, 915), "वीं मंज़िल", 66, WHITE, st=5)
    u = t - (T(16.7) - T(13.12))
    if u > 0:
        a = clamp(u / .35); L = Image.new("RGBA", (W, 190), (8, 9, 16, int(225 * a))); ImageDraw.Draw(L).rectangle((0, 0, 14, 190), fill=RED + (int(255 * a),)); paste(o, L, -60 * (1 - eo(u / .35)), 1110); text(o, (80, 1165), "ILD Grand society, Gurugram", 54, (200, 206, 222), anchor="lm", alpha=a); text(o, (80, 1245), "42 साल की महिला की मौत", 88, WHITE, anchor="lm", alpha=a)
    return o
def s_split(t, d, fr):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); e = eo(t / .35); a = grade(fr.convert("RGBA"), .8, .82, .9, 1.1).crop((0, 700, W, 1190)).resize((W, 490)); b = bldg(16, 1.0, 330); fire(b, W / 2 + 60 + 244 - TWX / 2, 330, t + 2, 1); b = b.crop((0, 60, W, 550))
    o.paste(a, (int(-W * (1 - e)), 385)); o.paste(b, (int(W * (1 - e)), 885)); ImageDraw.Draw(o).rectangle((0, 872, W, 888), fill=YEL)
    pill(o, 190, 445, "Delhi", 66, RED, WHITE, a=e); pill(o, 220, 1030, "Gurugram", 66, RED, WHITE, a=e); u = t - (T(20.42) - T(19.2))
    if u > 0: pill(o, W / 2, 880, "सवाल एक ही है", 120, YEL, (12, 14, 26), scale=.6 + .4 * back(u / .28), a=clamp(u / .1), px=44)
    return o
def s_ques(t, d, fr):
    o = view(fr, 1.3 + .1 * t / d, .6, .4).filter(ImageFilter.GaussianBlur(16)); dark(o, .72); p = 1 + .035 * math.sin(t * 5.2); text(o, (W / 2, 830), "?", 1000, (120, 20, 26), scale=p, alpha=.55)
    for w0, s, y, n, c in ((22.2, "लोगों की", 560, 150, WHITE), (22.86, "सुरक्षा", 735, 230, WHITE), (24.0, "किसकी", 930, 190, YEL), (24.5, "ज़िम्मेदारी है?", 1110, 190, YEL)):
        u = t - (T(w0) - T(22.12))
        if u > 0: text(o, (W / 2, y + 30 * (1 - eo(u / .2))), s, n, c, st=8, scale=1.25 - .25 * eo(u / .18), alpha=u / .12, glow=(180, 20, 20) if c == YEL else None)
    return o
def s_loc(t, d, fr):
    e = eo(t / 1.6); o, m = mapview(SV[0] - 160 * (1 - e), SV[1] + 40, .95 + 1.15 * e); p = m(SV); 
    if t > .3: pin(o, p, t - .3, r=38)
    o.alpha_composite(vign((0, 0, 0), .8)); u = t - .1; x = -500 * (1 - eo(u / .35)); L = Image.new("RGBA", (430, 230), (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.rounded_rectangle((0, 0, 429, 229), 22, fill=(248, 246, 238, 255)); q.rounded_rectangle((0, 0, 429, 70), 22, fill=RED + (255,)); q.rectangle((0, 40, 429, 70), fill=RED + (255,)); q.text((215, 36), "DECEMBER 2026", font=F(MU, 40), fill=WHITE, anchor="mm"); q.text((215, 152), "21", font=F(KH, 170), fill=(16, 18, 30), anchor="mm"); paste(o, L, 60 + x, 400)
    v = t - (T(28.03) - T(26.58))
    if v > 0: pill(o, p[0], p[1] + 150, "Sangam Vihar, Delhi", 104, YEL, (12, 14, 26), a=clamp(v / .1), scale=.7 + .3 * back(v / .3))
    return o
def s_dtc(t, d, fr):
    o = view(fr, 1.35, .60, .34); u = t - .35; bx = 200 + 0 * t
    if u > 0:
        L = Image.new("RGBA", o.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); e = eo(u / .3); q.line([(720, 640), (720 - 90 * e, 640 + 150 * e)], fill=YEL + (255,), width=7); q.ellipse((706, 626, 734, 654), fill=YEL + (255,)); o.alpha_composite(L); pill(o, 540, 850, "DTC की electric बस", 104, (12, 14, 26), YEL, a=clamp((u - .15) / .12), scale=.8 + .2 * back((u - .15) / .3))
    return o
def s_run(t, d, fr):
    sh = 5 * math.sin(t * 40); z = 1.25 + .35 * t / d; o = grade(view(fr, z, .72 + sh / 2000, .36 + sh / 2600), 1.05, .80, .80, 1.18); a = np.asarray(o.convert("RGB").resize((W // 2, H // 2))).astype(np.float32); k = 1 + int(9 * clamp(t / d)); acc = a.copy()
    for i in range(1, k): acc += np.roll(a, i * 3, 1)
    bl = Image.fromarray((acc / k).astype(np.uint8)).resize((W, H)).convert("RGBA"); o = Image.blend(o, bl, .55 * clamp(t / d)); o.alpha_composite(vign((120, 0, 0), .5 + .5 * t / d)); u = t - (T(33.51) - T(31.72))
    if u > 0: dark(o, .82 * eo(u / .5))
    if u > .1: text(o, (W / 2, 760), "कई गाड़ियाँ, कई लोग चपेट में", 104, WHITE, alpha=(u - .1) / .3, st=5)
    return o
def s_lamps(t, d, fr):
    o = Image.new("RGBA", (W, H), (9, 8, 13, 255)); u0 = .35; n = int(clamp((t - u0) / .13 + 1, 0, 8)) if t > u0 else 0
    for i in range(8):
        on = clamp((t - u0 - i * .13) / .25); L = lamp(on, t + i * 1.7, .60); paste(o, L, 4 + (i % 4) * 268 - 2 + 6, 400 + (i // 4) * 235)
    v = clamp(t / .3); w = clamp((t - u0 - 1.0) / .2); n and text(o, (300, 1050), str(n), 420, YEL, scale=1 + .06 * math.exp(-((t - u0) % .13) * 20) * (n < 8), alpha=v, glow=(190, 90, 20)); w and text(o, (470 + 40 * (1 - eo(w)), 950), "लोगों की", 120, WHITE, anchor="lm", alpha=w); w and text(o, (470 + 40 * (1 - eo(w)), 1130), "मौत", 200, WHITE, anchor="lm", alpha=w); return o
def s_inj(t, d, fr):
    o = Image.new("RGBA", (W, H), (9, 10, 18, 255)); L = Image.new("RGBA", o.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L)
    for x in range(0, W, 60): q.line((x, 380, x, 1330), fill=(30, 36, 54, 255), width=1)
    for y in range(390, 1331, 60): q.line((0, y, W, y), fill=(30, 36, 54, 255), width=1)
    def ecg(x):
        u = (x % 430) / 430; return -210 * math.exp(-((u - .5) / .018) ** 2) + 90 * math.exp(-((u - .55) / .02) ** 2) - 34 * math.exp(-((u - .3) / .04) ** 2) - 44 * math.exp(-((u - .75) / .05) ** 2)
    hx = int(W * 1.05 * clamp(t / (d * .8))); pts = [(x, 1110 + ecg(x)) for x in range(0, min(W, hx), 3)]
    if len(pts) > 1: g = Image.new("RGBA", o.size, RED + (0,)); ImageDraw.Draw(g).line(pts, fill=RED + (230,), width=18); L.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); q = ImageDraw.Draw(L); q.line(pts, fill=(255, 96, 96, 255), width=7, joint="curve"); q.ellipse((pts[-1][0] - 11, pts[-1][1] - 11, pts[-1][0] + 11, pts[-1][1] + 11), fill=(255, 255, 255, 255))
    o.alpha_composite(L); n = int(30 * eo(t / .8)); text(o, (W / 2, 610), f"{n}" + ("+" if n >= 30 else ""), 420, YEL, st=6, glow=(200, 70, 20), scale=1 + .1 * math.exp(-max(0, t - .75) * 7) * (n >= 30)); text(o, (W / 2, 860), "लोग घायल", 160, WHITE, st=6, alpha=t / .3); return o

CLIPS.update({"alarm": RAW + "ai_combo.mp4", "stage": RAW + "sr1.mp4", "parl": R + "library/videos/india_parliament-drone-golden_ai_01.mp4"}); CLIPS["ladder"] = CLIPS["phone"] = CLIPS["file"] = CLIPS["alarm"]
# item: (source time, kind, x, y, text, size, colour); kinds: t text, p yellow pill, r red pill, k dark pill, s stamp
def items(o, its, x0, t):
    for a, kd, x, y, tx, n, *c in its:
        u = t - (T(a) - T(x0) + .05)
        if u <= 0: continue
        if kd == "t": text(o, (x, y + 24 * (1 - eo(u / .2))), tx, n, c[0] if c else WHITE, st=max(5, n // 22), scale=1.18 - .18 * eo(u / .16), alpha=u / .1, glow=c[1] if len(c) > 1 else None)
        elif kd in "prk": bg, fg = {"p": (YEL, (12, 14, 26)), "r": (RED, WHITE), "k": ((10, 12, 24), YEL)}[kd]; pill(o, x, y, tx, n, bg, fg, a=clamp(u / .08), scale=.65 + .35 * back(u / .26), px=36)
        elif kd == "s":
            col = c[0] if c else RED; w = tw(tx, n) + 90; L = Image.new("RGBA", (int(w) + 20, int(n * 1.6) + 20), (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.rounded_rectangle((10, 10, w + 8, n * 1.6 + 8), 20, fill=(255, 255, 255, 236), outline=col + (255,), width=11); q.text((L.width / 2, L.height / 2), tx, font=F(KH, n), fill=col + (255,), anchor="mm")
            z = 2.4 - 1.4 * eo(u / .13); L = L.resize((int(L.width * z), int(L.height * z)), Image.BILINEAR).rotate(7, expand=True, resample=Image.BICUBIC); L.putalpha(L.getchannel("A").point(lambda v: int(v * clamp(u / .08)))); paste(o, L, x - L.width / 2, y - L.height / 2)
def C(z0=1.0, z1=1.1, cx=.5, cy=.5, shift=470, g=(1, 1, 1, 1.06), dk=0., v=None, blur=0):
    def f(t, d, fr):
        o = view(fr, z0 + (z1 - z0) * t / d, cx, cy, shift)
        if blur: o = o.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(blur)).resize((W, H), Image.BICUBIC)
        o = grade(o, *g)
        if dk: dark(o, dk)
        if v: o.alpha_composite(vign(v, .7))
        return o
    return f
BASE = Image.new("RGBA", (W, H), (10, 11, 20, 255))
@functools.lru_cache(None)
def bgcol(c1, c2):
    y, x = np.mgrid[0:H // 4, 0:W // 4]; a = np.clip(np.hypot((x - W / 8) / 190, (y - 190) / 260), 0, 1)[..., None]; g = np.array(c1) * (1 - a) + np.array(c2) * a; return Image.fromarray(g.astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
def stage(t, d, fr):
    o = bgcol((92, 50, 20), (16, 10, 14)).copy(); z = 1 + .05 * t / d; a = fr.crop((0, 606, 770, 1118)); w, h = int(1040 * z), int(692 * z); a = a.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)).crop(((w - 1040) // 2, (h - 692) // 2, (w + 1040) // 2, (h + 692) // 2)); q = ImageDraw.Draw(o); q.rectangle((14, 414, 1066, 1118), fill=YEL + (255,)); o.paste(a, (20, 420)); return o
PH = Image.open(RAW + "xpost.jpg").convert("RGB").crop((0, 38, 1211, 696))
def photo(x0, x1, z0, z1, y=.42):
    """slow camera on the leaders' photo; x in 0..1"""
    def f(t, d, fr):
        e = t / d; e = e * e * (3 - 2 * e); z = z0 + (z1 - z0) * e; h = 658 / z; w = h * W / 960; cx = clamp((x0 + (x1 - x0) * e) * 1211, w / 2, 1211 - w / 2); cy = clamp(y * 658, h / 2, 658 - h / 2); o = bgcol((40, 34, 60), (10, 10, 18)).copy(); o.paste(PH.resize((W, 960), Image.LANCZOS, box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)), (0, 400)); q = ImageDraw.Draw(o); q.rectangle((0, 392, W, 400), fill=YEL); q.rectangle((0, 1354, W, 1362), fill=YEL); return o
    return f
def g_pedals(t, d, fr):
    o = bgcol((44, 48, 62), (10, 11, 16)).copy(); q = ImageDraw.Draw(o); pr = eo((t - (T(49.05) - T(48.02))) / .25)
    for cx, lab, col, dy, on in ((300, "BRAKE", (96, 100, 112), 0, 0), (770, "ACCELERATOR", (196, 44, 44), 70 * pr, pr)):
        q.rectangle((cx - 14, 440, cx + 14, 640 + dy), fill=(70, 74, 86, 255)); q.rounded_rectangle((cx - 130, 620 + dy, cx + 130, 960 + dy), 34, fill=col + (255,), outline=(20, 20, 24, 255), width=8)
        for i in range(6): q.rounded_rectangle((cx - 96, 660 + dy + i * 48, cx + 96, 682 + dy + i * 48), 9, fill=tuple(int(c * .6) for c in col) + (255,))
        text(o, (cx, 1110), lab, 78, WHITE if on < .5 else YEL, st=5); q = ImageDraw.Draw(o)
    q.arc((470, 1150, 610, 1290), 150, 390, fill=(90, 96, 112, 255), width=16); an = math.radians(150 + 240 * (0.08 + .9 * pr) + (4 * math.sin(t * 40) if pr > .9 else 0)); q.line((540, 1220, 540 + 58 * math.cos(an), 1220 + 58 * math.sin(an)), fill=RED + (255,), width=11)
    if pr > .05: a = clamp(pr); L = Image.new("RGBA", o.size, (0, 0, 0, 0)); z = ImageDraw.Draw(L); z.line((195, 640, 405, 940), fill=RED + (int(255 * a),), width=26); z.line((405, 640, 195, 940), fill=RED + (int(255 * a),), width=26); z.polygon([(770, 610), (700, 520), (745, 520), (745, 430), (795, 430), (795, 520), (840, 520)], fill=YEL + (int(255 * a),)); o.alpha_composite(L)
    return o
def g_fire2(t, d, fr):
    e = eo(t / 1.2); z = 1.0 + .9 * e + .12 * t / d; o = bldg(16, z, 860); fire(o, W / 2 + 60 + (244 - TWX / 2) * z, 860, t + 3, 1); 
    fire(o, W / 2 + 60 + (300 - TWX / 2) * z, 880, t + 5, .8); o.alpha_composite(vign((60, 10, 0), .8)); return o
def g_lamp1(t, d, fr):
    o = Image.new("RGBA", (W, H), (8, 8, 12, 255)); L = lamp(clamp(t / .5) * (1 - .0 * t), t, 1.9); paste(o, L, (W - L.width) / 2, 300 - 10 * t); return o
def g_clock(t, d, fr):
    o = bldg(16, .8, 1080); fire(o, W / 2 + 60 + (244 - TWX / 2) * .8, 1080, t + 4, .8); dark(o, .45); cx, cy, R0 = 540, 730, 270; q = ImageDraw.Draw(o); q.ellipse((cx - R0, cy - R0, cx + R0, cy + R0), fill=(244, 242, 234, 255), outline=(20, 22, 34, 255), width=18)
    e = clamp((t - .3) / (d * .62)); e = e * e * (3 - 2 * e)
    q.pieslice((cx - 236, cy - 236, cx + 236, cy + 236), -90, -90 + 60 * e, fill=(255, 190, 190, 255))
    for i in range(12): a = math.radians(i * 30); q.line((cx + 232 * math.sin(a), cy - 232 * math.cos(a), cx + 204 * math.sin(a), cy - 204 * math.cos(a)), fill=(20, 22, 34, 255), width=11)
    for an, ln, w, c in ((e * 60, 130, 22, (20, 22, 34)), (e * 720, 200, 13, RED)): a = math.radians(an); q.line((cx, cy, cx + ln * math.sin(a), cy - ln * math.cos(a)), fill=c + (255,), width=w)
    q.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), fill=(20, 22, 34, 255)); return o
def g_74(t, d, fr):
    o = bgcol((30, 36, 58), (9, 10, 18)).copy(); q = ImageDraw.Draw(o); n = int(74 * clamp((t - .3) / (d * .5)))
    for i in range(74):
        c, r_ = i % 10, i // 10; x, y = 92 + c * 90, 420 + r_ * 66; off = i < n; q.rounded_rectangle((x, y, x + 74, y + 50), 6, fill=(26, 31, 48, 255) if off else (252, 206, 122, 255), outline=(66, 76, 106, 255), width=3)
        if off: q.line((x + 20, y + 12, x + 54, y + 38), fill=(120, 60, 66, 255), width=5); q.line((x + 54, y + 12, x + 20, y + 38), fill=(120, 60, 66, 255), width=5)
    text(o, (310, 1130), f"{n}", 330, YEL, st=9); text(o, (500, 1070), "flat", 130, WHITE, st=6, anchor="lm"); text(o, (500, 1200), "ख़ाली", 160, WHITE, st=6, anchor="lm"); return o
def man(o, cx, y, s, col, a=1.):
    L = Image.new("RGBA", (int(420 * s), int(640 * s)), (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.ellipse((130 * s, 0, 290 * s, 190 * s), fill=col); q.rounded_rectangle((30 * s, 215 * s, 390 * s, 800 * s), int(110 * s), fill=col); paste(o, L, cx - 210 * s, y)
def g_held(t, d, fr):
    o = bgcol((66, 70, 84), (14, 15, 22)).copy(); man(o, 330, 520, 1.05, (20, 22, 32, 255)); man(o, 750, 520, 1.05, (20, 22, 32, 255)); q = ImageDraw.Draw(o); e = eo((t - .5) / .3)
    for i in range(9): x = 60 + i * 120; h = 1200 * e; q.rectangle((x - 13, 395, x + 13, 395 + h), fill=(136, 142, 158, 255)); q.rectangle((x - 13, 395, x - 6, 395 + h), fill=(196, 202, 216, 255))
    return o
def g_missing(t, d, fr):
    o = Image.new("RGBA", (W, H), (7, 8, 14, 255)); lx = 540 + 300 * math.sin(t * 1.5 - 1.2); L = Image.new("L", (W // 2, H // 2), 0); q = ImageDraw.Draw(L); q.ellipse((lx / 2 - 150, 250, lx / 2 + 150, 550), fill=255); L = L.filter(ImageFilter.GaussianBlur(26)).resize((W, H)); a = bgcol((226, 206, 150), (120, 100, 66)).copy(); man(a, 540, 520, 1.15, (30, 30, 42, 255)); text(a, (540, 640), "?", 200, YEL); o.paste(a, (0, 0), L); text(o, (540, 640), "?", 200, (90, 80, 40), alpha=.7); return o
@functools.lru_cache(None)
def noc():
    I = Image.new("RGBA", (860, 1080), (248, 244, 230, 255)); q = ImageDraw.Draw(I); q.rectangle((26, 26, 834, 1054), outline=(150, 118, 60, 255), width=7); q.rectangle((40, 40, 820, 1040), outline=(150, 118, 60, 255), width=2); q.text((430, 150), "FIRE NOC", font=F(KH, 150), fill=(28, 34, 60), anchor="mm"); q.text((430, 262), "आग से सुरक्षा की सरकारी मंज़ूरी", font=F(MU, 46), fill=(70, 74, 96), anchor="mm"); q.line((120, 320, 740, 320), fill=(150, 118, 60), width=4)
    for i, w in enumerate((600, 660, 560, 640, 420)): q.rounded_rectangle((110, 380 + i * 62, 110 + w, 402 + i * 62), 9, fill=(206, 200, 186))
    q.text((110, 770), "वैधता", font=F(MU, 50), fill=(70, 74, 96), anchor="lm"); q.text((110, 856), "2027 तक", font=F(KH, 120), fill=(196, 32, 40), anchor="lm"); q.ellipse((590, 740, 790, 940), outline=(40, 90, 170, 255), width=9); q.text((690, 840), "मंज़ूर", font=F(KH, 66), fill=(40, 90, 170), anchor="mm"); return I
def g_noc(mode):
    def f(t, d, fr):
        o = bgcol((52, 60, 84), (10, 11, 18)).copy(); e = eo(t / .5); z, cy, rot = {"in": (.86, 860, -3 + 3 * e), "mid": (1.02 + .06 * t / d, 1010, 0), "date": (1.25 + .08 * t / d, 420, 0), "ok": (.8, 880, -2)}[mode]
        if mode == "in": cy += 900 * (1 - e); z += .04 * t / d
        I = noc().resize((int(860 * z), int(1080 * z)), Image.LANCZOS)
        if rot: I = I.rotate(rot, expand=True, resample=Image.BICUBIC)
        cx = 540 if mode != "date" else 640; sh = Image.new("RGBA", I.size, (0, 0, 0, 0)); sh.putalpha(I.getchannel("A").point(lambda v: int(v * .5))); paste(o, sh, cx - I.width / 2 + 18, cy - I.height / 2 + 24); paste(o, I, cx - I.width / 2, cy - I.height / 2)
        return o
    return f
def g_speedo(t, d, fr):
    o = bgcol((90, 42, 20), (14, 9, 14)).copy(); u = T(121.32) - T(117.84); e = .10 + .02 * math.sin(t * 6) + .80 * back(clamp((t - u) / .45)) + (.015 * math.sin(t * 60) if t > u + .4 else 0); cx, cy, Rr = 540, 950, 400; q = ImageDraw.Draw(o)
    for i in range(40): a0 = 180 + i * 4.5; c = (70, 190, 110) if i < 16 else (240, 180, 40) if i < 29 else (226, 38, 46); q.arc((cx - Rr, cy - Rr, cx + Rr, cy + Rr), a0, a0 + 3.4, fill=c if i / 40 < e else tuple(int(v * .3) for v in c), width=64)
    a = math.radians(180 + 180 * clamp(e, 0, 1.02)); q.line((cx, cy, cx + 330 * math.cos(a), cy + 330 * math.sin(a)), fill=(255, 255, 255, 255), width=20); q.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), fill=(255, 255, 255, 255)); text(o, (540, 1060), "सरकार की रफ़्तार", 96, WHITE, st=5); text(o, (540, 1190), "चुनाव आते ही TURBO!" if t > u else "आम दिनों में", 104, YEL if t > u else (190, 190, 200), st=6); return o
LK = Image.open(R + "library/01-UP-Politics/up_lucknow-vidhan-bhawan-night-lights_01_cc.jpg").convert("RGB")
def g_lko(t, d, fr):
    h = LK.height / (1 + .08 * t / d); w = h * W / 1450; cx = LK.width * (.40 + .16 * t / d); cx = clamp(cx, w / 2, LK.width - w / 2); o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); o.paste(LK.resize((W, 1450), Image.LANCZOS, box=(cx - w / 2, (LK.height - h) / 2, cx + w / 2, (LK.height + h) / 2)), (0, 0)); return o
def g_cal(t, d, fr):
    o = bgcol((34, 60, 70), (9, 14, 20)).copy(); q = ImageDraw.Draw(o); u = T(138.89) - T(136.30); n = 15 if t < u else min(22, 15 + int((t - u) / .13)); q.rounded_rectangle((50, 420, 1030, 1050), 34, fill=(248, 246, 238, 255)); q.rounded_rectangle((50, 420, 1030, 520), 34, fill=RED + (255,)); q.rectangle((50, 480, 1030, 520), fill=RED + (255,)); q.text((540, 470), "DECEMBER 2026", font=F(MU, 58), fill=WHITE, anchor="mm")
    for i in range(14):
        dd = 13 + i; x, y = 120 + (i % 7) * 140, 640 + (i // 7) * 240; act = 15 <= dd <= n
        if act: q.rounded_rectangle((x - 62, y - 84, x + 62, y + 84), 20, fill=(YEL if dd not in (15, 22) else RED) + (255,))
        q.text((x, y), str(dd), font=F(KH, 100), fill=WHITE if act and dd in (15, 22) else (22, 24, 36), anchor="mm")
    return o
def g_roll(mode):
    def f(t, d, fr):
        o = bgcol((36, 44, 70), (9, 10, 18)).copy(); q = ImageDraw.Draw(o); q.rounded_rectangle((70, 410, 1010, 1330), 18, fill=(246, 243, 232, 255)); q.text((540, 474), "VOTER LIST", font=F(KH, 92), fill=(28, 34, 60), anchor="mm"); q.line((110, 530, 970, 530), fill=(150, 150, 160), width=4); sc = (t * 150) % 116; rnd = random.Random(5); u = 0 if mode == "in" else clamp((t - (T(151.17) - T(149.94))) / .8)
        L = Image.new("RGBA", (900, 790), (0, 0, 0, 0)); z = ImageDraw.Draw(L)
        for i in range(-1, 8):
            y = i * 116 - sc + 116; k = i + int(t * 150 // 116); ms = (k * 7) % 5 < 2; g = u if ms else 0; c = lambda v: tuple(int(a + (232 - a) * g) for a in v) + (255,); z.rounded_rectangle((20, y, 100, y + 92), 10, fill=c((150, 160, 186))); z.ellipse((42, y + 14, 78, y + 50), fill=c((92, 102, 132))); w = 300 + (k * 97) % 220; z.rounded_rectangle((130, y + 16, 130 + w, y + 40), 8, fill=c((108, 114, 134))); z.rounded_rectangle((130, y + 56, 130 + w * .6, y + 74), 8, fill=c((176, 178, 190)))
            if g > .1: z.line((14, y + 46, 860, y + 46), fill=RED + (int(255 * g),), width=9); z.text((800, y + 46), "?", font=F(KH, 90), fill=RED + (int(255 * g),), anchor="mm")
        paste(o, L, 90, 536); return o
    return f
def g_flip(t, d, fr):
    e = clamp((t - (T(165.76) - T(163.98))) / .35); e = e * e * (3 - 2 * e); o = bgcol((150, 70, 14), (40, 16, 6)).copy(); b = bgcol((24, 84, 70), (6, 22, 24)); text(o, (540, 780), "सरकार की बात", 190, WHITE, st=9); k = b.copy(); text(k, (540, 700), "विपक्ष का", 190, WHITE, st=9); text(k, (540, 910), "हाल", 300, YEL, st=10); x = int(W * (1 - e))
    if e > 0: o.paste(k.crop((0, 0, W - x, H)), (x, 0)); ImageDraw.Draw(o).rectangle((x - 10, 0, x, H), fill=YEL)
    return o
def g_seats(t, d, fr):
    o = bgcol((44, 40, 64), (10, 10, 18)).copy(); q = ImageDraw.Draw(o); sw = .5 + .22 * math.sin(t * 3.2); 
    for i in range(403):
        c, r_ = i % 26, i // 26; x, y = 60 + c * 38.4, 470 + r_ * 38.4; col = (226, 46, 52) if c / 26 < sw + .02 * math.sin(r_ * 1.7 + t * 4) else (60, 140, 230); q.ellipse((x - 14, y - 14, x + 14, y + 14), fill=col + (255,))
    text(o, (250, 1170), "SP", 150, (255, 96, 96), st=7); text(o, (800, 1170), "Congress", 130, (120, 184, 255), st=7); text(o, (530, 1290), "UP: कुल 403 सीटें", 62, WHITE, st=4); return o
def g_bars(t, d, fr):
    o = bgcol((40, 46, 72), (9, 10, 18)).copy(); q = ImageDraw.Draw(o); e1 = eo((t - .25) / 1.5); e2 = eo((t - (T(195.5) - T(190.54))) / .25)
    for cx, n, lab, col, e in ((300, 181, "Congress ने माँगीं", (60, 140, 230), e1), (780, 26, "SP ने शुरू किया", (226, 46, 52), e2)):
        h = 3.3 * n * e; q.rounded_rectangle((cx - 130, 1180 - h - 6, cx + 130, 1190), 14, fill=col + (255,)); text(o, (cx, 1240), lab, 60, WHITE, st=4)
        if e > 0: text(o, (cx, 1180 - h - 80), str(int(n * e)), 170, YEL, st=8)
        q = ImageDraw.Draw(o)
    q.line((90, 1190, 990, 1190), fill=(200, 206, 222, 255), width=6); return o
def g_xcard(t, d, fr):
    o = bgcol((40, 44, 60), (8, 9, 14)).copy(); e = eo(t / .45); y = 430 + 190 * (1 - e); L = Image.new("RGBA", (960, 800), (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.rounded_rectangle((0, 0, 959, 799), 34, fill=(250, 250, 252, 255)); q.text((44, 70), "Congress ने X पर डाली तस्वीर", font=F(KH, 72), fill=(16, 18, 28), anchor="lm"); q.text((44, 138), "22 December 2026", font=F(MU, 42), fill=(110, 114, 130), anchor="lm"); z = 1 + .06 * t / d; w = 1100 / z; L.paste(PH.resize((880, 540), Image.LANCZOS, box=(605 - w / 2, 0 + 4 * z, 605 + w / 2, 4 * z + w * 540 / 880 if w * 540 / 880 < 650 else 654)), (40, 200)); paste(o, L, 60, y); return o
def hand(s, col):
    I = Image.new("RGBA", (600, 700), (0, 0, 0, 0)); q = ImageDraw.Draw(I); q.rounded_rectangle((150, 300, 450, 640), 110, fill=col)
    for x, y in ((150, 110), (228, 50), (306, 60), (382, 130)): q.rounded_rectangle((x, y, x + 68, 460), 34, fill=col)
    T_ = Image.new("RGBA", (600, 700), (0, 0, 0, 0)); ImageDraw.Draw(T_).rounded_rectangle((60, 330, 130, 560), 35, fill=col); I.alpha_composite(T_.rotate(28, center=(130, 560), translate=(62, 10), resample=Image.BICUBIC)); return I.resize((int(600 * s), int(700 * s)), Image.LANCZOS)
def cycle(s, col, t):
    I = Image.new("RGBA", (1000, 700), (0, 0, 0, 0)); q = ImageDraw.Draw(I)
    for cx in (230, 770):
        q.ellipse((cx - 180, 270, cx + 180, 630), outline=col, width=24)
        for i in range(8): a = t * 5 + i * math.pi / 4; q.line((cx, 450, cx + 170 * math.cos(a), 450 + 170 * math.sin(a)), fill=col, width=6)
    for l in (((230, 450), (380, 230), (680, 230), (470, 450), (230, 450)), ((380, 230), (470, 450)), ((770, 450), (670, 170)), ((670, 170), (760, 130)), ((380, 230), (355, 170))): q.line(l, fill=col, width=24, joint="curve")
    q.rounded_rectangle((280, 140, 440, 176), 18, fill=col); return I.resize((int(1000 * s), int(700 * s)), Image.LANCZOS)
def g_symb(t, d, fr):
    o = bgcol((52, 50, 74), (10, 10, 18)).copy(); u1 = t - (T(211.53) - T(209.40)); u2 = t - (T(212.51) - T(209.40))
    if u1 > 0: I = hand(.62, (90, 170, 255, 255)); paste(o, I, 60 - 300 * (1 - back(u1 / .3)), 520)
    if u1 > .2: text(o, (480, 740), "+", 200, YEL, st=8)
    if u2 > 0: I = cycle(.44, (255, 84, 84, 255), t); paste(o, I, 604 + 400 * (1 - back(u2 / .3)), 580)
    return o
FOL = ["महँगाई", "रोज़गार", "सुरक्षा", "सेहत", "पढ़ाई"]
def g_folders(t, d, fr):
    o = bgcol((70, 48, 30), (12, 9, 10)).copy()
    for i, n in enumerate(FOL):
        u = t - .1 - i * .22
        if u <= 0: continue
        L = Image.new("RGBA", (760, 260), (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.rounded_rectangle((0, 0, 260, 90), 18, fill=(206, 160, 84, 255)); q.rounded_rectangle((0, 34, 759, 259), 18, fill=(236, 192, 110, 255), outline=(150, 108, 50, 255), width=5); q.text((380, 104), n, font=F(KH, 110), fill=(60, 34, 16), anchor="mm"); L = L.rotate((-3, 2, -2, 3, -1)[i], expand=True, resample=Image.BICUBIC); paste(o, L, 150 + (-20, 24, -10, 16, 0)[i], 400 + i * 158 - 500 * (1 - eo(u / .25)))
    u = t - (T(228.75) - T(226.96)); u > 0 and text(o, (880, 860), "?", 620, RED, st=14, scale=1.5 - .5 * eo(u / .2), alpha=u / .1); return o
def g_race(t, d, fr):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); a = view(fr, 1.1 + .1 * t / d, .5, .45); return a
def g_comment(t, d, fr):
    o = bgcol((34, 52, 90), (8, 10, 20)).copy(); L = Image.new("RGBA", (940, 330), (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.rounded_rectangle((0, 0, 939, 260), 50, fill=(250, 250, 252, 255)); q.polygon([(130, 250), (240, 250), (130, 328)], fill=(250, 250, 252, 255)); s_ = "मेरी building में..."; n = int(len(s_) * clamp(t / .9)); q.text((60, 130), s_[:n] + ("|" if int(t * 4) % 2 == 0 else ""), font=F(MU, 84), fill=(40, 44, 60), anchor="lm"); paste(o, L, 70, 520 + 200 * (1 - back(t / .3))); return o
def g_out(t, d, fr):
    o = bgcol((60, 34, 26), (8, 7, 10)).copy(); z = back(t / .45); n = int(430 * max(.05, z)); I = LOGOB.resize((n, n), Image.LANCZOS); g = puff(420, (255, 150, 60), int(90 * clamp(t / .5))); paste(o, g, 120, 270); paste(o, I, 540 - n / 2, 690 - n / 2); u = t - (T(251.98) - T(249.78)); text(o, (540, 1010), "CockroachBiceps", 118, WHITE, MU, st=5, alpha=t / .4); u > .2 and text(o, (540, 1150), "संवाद से समाधान तक", 110, YEL, st=6, alpha=(u - .2) / .3); return o
LOGOB = Image.open(B + "logo_v2_1024.png").convert("RGBA")
K = (12, 14, 26); GLR = (180, 20, 20)
SHOTS = [(6.08, s_hook1, ("bus", 2.2, 1.0)), (8.72, s_hook2, ("bus", 4.0, .8)), (10.90, s_map2, None), (13.12, s_fire, None), (19.20, s_split, ("bus", 2.6, 1.0)), (22.12, s_ques, ("bus", 5.0, .7)),
 (26.58, s_loc, None), (29.28, s_dtc, ("bus", 3.3, .75)), (31.72, s_run, ("bus", 4.6, 1.3)), (34.92, s_lamps, None), (38.60, s_inj, None),
 (41.86, C(1.0, 1.12, .55, .45), ("pedal", 0, 1.), [(42.5, "k", 540, 1130, "पहला दावा", 74), (43.5, "t", 540, 1250, "Brake fail?", 150, YEL)]), (44.84, C(1.1, 1.25, .5, .45, g=(1.05, .9, .9, 1.1)), ("pedal", 3.6, .9), [(45.83, "r", 540, 1190, "Driver का बयान", 120)]), (48.02, g_pedals, None), (51.06, C(1.15, 1.3, .55, .5, dk=.35), ("pedal", 7.5, .9), [(51.2, "s", 540, 850, "जाँच जारी", 170)]),
 (53.62, C(1.0, 1.08, .5, .4, shift=150), ("ladder", 13.4, .55), [(54.66, "r", 540, 900, "Gurugram · Sector 37", 100), (57.66, "t", 540, 1060, "ILD Grand society", 128)]), (60.10, g_fire2, None, [(60.3, "p", 540, 1230, "16वीं मंज़िल", 130)]), (63.80, C(1.2, 1.3, .5, .4, shift=0, dk=.5, blur=5), ("alarm", 4., .7), [(65.63, "t", 540, 760, "42 साल की महिला", 150), (66.5, "t", 540, 920, "बचने की कोशिश में थीं", 100, (210, 214, 226))]), (67.31, g_lamp1, None, [(69.4, "t", 540, 1200, "जान चली गई", 150)]),
 (70.94, C(1.15, 1.3, .5, .42, shift=150), ("alarm", .5, .8), [(71.72, "r", 230, 480, "आरोप", 84), (72.98, "t", 540, 1130, "Alarm नहीं बजा", 160, YEL)]), (74.32, C(1.45, 1.6, .75, .40, shift=150), ("alarm", 5.6, .8), [(74.5, "r", 230, 480, "आरोप", 84), (75.1, "t", 540, 1130, "Sprinkler नहीं चला", 146, YEL)]),
 (76.74, C(1.05, 1.15, .5, .45), ("ladder", 10.15, .62), [(79.24, "k", 540, 1060, "42 मीटर की सीढ़ी", 116), (81.62, "s", 540, 760, "ख़राब", 230)]), (82.78, g_clock, None, [(84.5, "k", 540, 1100, "ऊँची मंज़िल वाली गाड़ी", 84), (86.27, "t", 540, 1230, "2 घंटे बाद!", 170, YEL, GLR)]),
 (88.94, g_74, None), (92.64, g_held, None, [(93.73, "p", 540, 1090, "society के 2 अधिकारी", 104), (94.51, "t", 540, 1240, "हिरासत में", 140)]), (95.86, g_missing, None, [(97.2, "t", 540, 1130, "Builder", 150), (98.48, "s", 540, 1270, "अब तक नहीं मिला", 96)]),
 (99.68, g_noc("in"), None, []), (104.0, g_noc("mid"), None, []), (107.40, g_noc("date"), None, [(108.05, "s", 600, 1090, "काग़ज़ पर वैध", 140)]), (110.30, g_noc("ok"), None, [(110.4, "s", 540, 880, "काग़ज़ सुरक्षित", 140, (24, 130, 70))]), (112.20, g_lamp1, None, [(112.6, "t", 540, 1160, "इंसान नहीं।", 210, WHITE, GLR)]),
 (115.10, C(1.0, 1.15, .5, .5, shift=200, g=(1.05, .96, .86, 1.12)), ("parl", .3, .9), [(116.54, "p", 540, 1080, "अब राजनीति", 170)]), (117.84, g_speedo, None), (122.90, g_lko, None, [(123.2, "r", 540, 960, "Uttar Pradesh", 110), (123.61, "t", 540, 1120, "चुनाव से ठीक पहले", 128, YEL)]), (125.05, stage, ("stage", 8.32, .62), [(126.65, "p", 540, 1220, "महिलाओं को पैसे", 116)]), (128.06, stage, ("stage", 44.02, .42), [(128.5, "k", 540, 1190, "CM KAMAL योजना", 104), (129.73, "p", 540, 1300, "पहली किस्त", 92)]),
 (132.12, C(1.0, 1.12, .5, .5), ("phone", 19.8, 1.0), [(132.3, "k", 540, 520, "1 करोड़ महिलाएँ", 116), (133.83, "t", 540, 1180, "₹10,000", 250, YEL, (20, 120, 50))]), (136.30, g_cal, None, [(137.71, "r", 300, 1180, "Form खुले", 100), (140.73, "p", 780, 1180, "पैसा आया", 100)]), (142.20, C(1.3, 1.4, .5, .4, dk=.45, blur=4), ("phone", 23., 1.), [(142.73, "t", 540, 660, "7 दिन", 300, YEL), (143.79, "s", 540, 980, "काम ख़त्म!", 190, (24, 130, 70))]),
 (145.64, g_roll("in"), None, [(147.77, "k", 540, 1120, "चुनाव अधिकारी के मुताबिक़", 80)]), (149.94, g_roll("out"), None, [(150.4, "t", 540, 860, "1 करोड़+ लोग", 170, YEL), (152.65, "s", 540, 1080, "list से बाहर", 140)]), (155.04, C(1.05, 1.2, .5, .5), ("phone", 22.6, .8), [(156.27, "t", 540, 1040, "1 करोड़ खाते", 160), (157.95, "s", 540, 1220, "मिल गए ✓".replace(" ✓", ""), 130, (24, 130, 70))]), (158.98, g_roll("out"), None, [(159.55, "t", 540, 800, "1 करोड़ वोटर", 170, YEL), (161.9, "s", 540, 1040, "नहीं मिले!", 180)]),
 (163.98, g_flip, None), (168.86, photo(.50, .60, 1.0, 1.12), None, [(171.16, "k", 800, 1240, "Congress", 92), (172.02, "r", 300, 1240, "समाजवादी पार्टी", 92)]), (173.30, g_seats, None), (175.64, photo(.74, .53, 1.45, 1.5, .36), None, [(175.8, "k", 540, 1130, "Priyanka ने Akhilesh को दी", 96), (179.33, "p", 540, 1260, "सीटों की नई list", 108)]), (181.28, C(1.0, 1.08, .5, .5, dk=.15), ("file", 26.3, .5), [(181.5, "r", 540, 500, "पत्रकारों का सवाल", 84), (183.2, "t", 540, 1160, "Deal पक्की?", 190, YEL)]), (184.56, photo(.53, .53, 1.35, 1.75, .36), None, [(185.48, "p", 540, 1220, "Akhilesh ने file दिखाई", 104)]), (187.52, C(1.0, 1.15, .5, .5), ("file", 28.9, 1.), [(187.6, "k", 540, 500, "Akhilesh Yadav बोले:", 76), (188.0, "t", 540, 1180, "\"सब इसी file में बंद है\"", 122, YEL)]),
 (190.54, g_bars, None), (197.24, C(1.0, 1.1, .5, .3, shift=150), ("veg", .3, 1.), [(197.4, "k", 540, 1240, "सूत्र: India Today", 72), (200.94, "t", 540, 1060, "क़रीब 80 सीटें", 170, YEL)]), (202.58, g_xcard, None), (209.40, g_symb, None, [(209.5, "k", 540, 460, "दोनों के चुनाव चिह्न", 100), (211.7, "t", 246, 1060, "Congress", 96), (212.7, "t", 830, 1060, "SP", 110)]), (213.44, photo(.60, .60, 1.2, 1.4), None, [(214.0, "p", 540, 1230, "इशारा मिल गया", 128)]), (215.62, C(1.1, 1.2, .5, .5), ("file", 33.6, .9), [(216.6, "s", 540, 1130, "ऐलान बाक़ी", 170)]),
 (218.42, photo(.60, .60, 1.1, 1.25), None, [(220.24, "t", 540, 1220, "गठबंधन है?", 170)]), (221.62, C(1.05, 1.18, .5, .3, shift=150), ("veg", 3.6, 1.1), [(221.8, "k", 540, 1040, "या", 90), (222.0, "t", 540, 1200, "मोलभाव?", 220, YEL)]), (224.82, C(1.2, 1.3, .5, .5), ("file", 30.8, 1.1), [(225.52, "p", 540, 1200, "सीटें file में बंद", 124)]), (226.96, g_folders, None),
 (231.36, C(1.0, 1.1, .5, .5), ("phone", 20.6, 1.1), [(231.71, "k", 540, 520, "चुनाव की किस्त", 116), (233.1, "t", 540, 1170, "7 दिन में", 210, YEL)]), (235.36, C(1.05, 1.18, .5, .45, g=(1.05, .92, .9, 1.1)), ("ladder", 10.2, .72), [(236.4, "k", 540, 1020, "आग बुझाने वाली सीढ़ी", 104), (238.49, "t", 540, 1190, "वक़्त पर क्यों नहीं?", 150, YEL, GLR)]),
 (240.22, C(1.1, 1.3, .5, .42, shift=150), ("alarm", 1.2, .8), [(241.05, "k", 540, 1060, "आपकी building का", 104), (241.9, "t", 540, 1210, "Fire alarm", 190, YEL)]), (246.06, C(1.4, 1.5, .5, .4, shift=150, dk=.45), ("alarm", 6., .8), [(246.13, "t", 540, 850, "कब जाँचा गया?", 180, YEL, GLR)]), (247.34, g_comment, None, [(248.35, "p", 540, 1030, "Comment में बताइए", 124)]), (249.78, g_out, None)]
SHOTS = [x if len(x) == 4 else (*x, None) for x in SHOTS]
AIK = {"bus", "pedal", "veg", "alarm", "ladder", "phone", "file", "parl"}
_TS = None
def times():
    global _TS
    if _TS is None: _TS = [0 if i == 0 else round((T(x[0]) - .05) * FPS) for i, x in enumerate(SHOTS)] + [round(END * FPS)]
    return _TS
LOGO = Image.open(B + "logo.png").convert("RGBA").resize((104, 104), Image.LANCZOS)
def overlay(o, gt, shot, lt):
    L = Image.new("RGBA", (W, 420)); a = (np.linspace(1, 0, 420) ** 1.2 * 175).astype(np.uint8)[:, None].repeat(W, 1); L.putalpha(Image.fromarray(a)); o.alpha_composite(L, (0, 0))
    b = np.clip((np.arange(FADE, H) - FADE) / (SAFE - FADE), 0, 1); K = Image.new("RGBA", (W, H - FADE), (0, 0, 0, 0)); K.putalpha(Image.fromarray((b * 255).astype(np.uint8)[:, None].repeat(W, 1))); o.alpha_composite(K, (0, FADE))
    o.alpha_composite(LOGO, (108, 148)); text(o, (160, 270), "CockroachBiceps", 36, WHITE, MU, st=3)
    if shot[2] and shot[2][0] in AIK: text(o, (40, 1330), "सांकेतिक दृश्य · AI", 34, (235, 235, 235), MU, st=3, anchor="lm")
    elif shot[1] in (s_fire, s_map2, s_loc, g_fire2, g_clock): text(o, (40, 1334), "सांकेतिक चित्र" if shot[1] in (s_fire, g_fire2, g_clock) else "सांकेतिक नक्शा", 32, (190, 196, 212), MU, st=3, anchor="lm")
    cur = None
    for i, (x, s) in enumerate(CAP):
        a_ = T(x); b_ = T(CAP[i + 1][0]) if i + 1 < len(CAP) else END
        if a_ <= gt < min(b_, a_ + 1.7): cur = (s, gt - a_)
    if cur and not any(T(p) - .02 <= gt < T(q_) for p, q_ in NOCAP):
        s, u = cur; parts = s.split("*"); n = int(78 * (.84 + .16 * eo(u / .12))); f = F(KH, n); x = W / 2 - sum(f.getlength(p) for p in parts) / 2
        for k, p in enumerate(parts): text(o, (x, CAPY), p, n, YEL if k % 2 else WHITE, st=6, anchor="lm") if p else None; x += f.getlength(p)
    if lt < 5 / 30 and gt > .2: k = 1 - lt / (5 / 30); o.alpha_composite(Image.new("RGBA", o.size, (255, 255, 255, int(70 * k * k))))
    return o
def frame(i, k, n, fr):
    lt = k / FPS; o = SHOTS[i][1](lt, n / FPS, fr); SHOTS[i][3] and items(o, SHOTS[i][3], SHOTS[i][0], lt)
    if i and k < 4: z = 1 + .10 * (1 - k / 4) ** 2; o = o.resize((W, H), Image.BILINEAR, box=(W / 2 - W / 2 / z, 725 - 725 / z, W / 2 + W / 2 / z, 725 + (H - 725) / z))
    return overlay(o, times()[i] / FPS + lt, SHOTS[i], lt).convert("RGB")
def shot(i):
    ts = times(); n = ts[i + 1] - ts[i]; c = Clip(*SHOTS[i][2]) if SHOTS[i][2] else None
    e = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", S + f"sh_{i:02d}.mp4"], stdin=sp.PIPE)
    for k in range(n): e.stdin.write(frame(i, k, n, c.next() if c else None).tobytes())
    e.stdin.close(); e.wait(); c and c.p.kill(); print("shot", i, n, flush=True)
def audio():
    ch = open(R + "episode_delimitation/chain.txt").read().strip(); fc = [f"[0:a]{ch},aformat=sample_rates=48000:channel_layouts=mono,asplit={len(RAWP)}" + "".join(f"[s{i}]" for i in range(len(RAWP)))]
    for i, ((a, b, t0, t1)) in enumerate(_TL[0]): d = t1 - t0; SP = SPS[i]; fc.append(f"[s{i}]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={SP},afade=t=in:d=0.012,afade=t=out:st={d - .02:.3f}:d=0.02,adelay={int(t0 * 1000)}:all=1[p{i}]")
    fc.append("".join(f"[p{i}]" for i in range(len(RAWP))) + f"amix=inputs={len(RAWP)}:normalize=0,apad,atrim=0:{END:.3f},loudnorm=I=-15:TP=-1.5:LRA=9[o]"); sp.run(["ffmpeg", "-v", "error", "-y", "-i", RAW + "voice.m4a", "-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", S + "voice.wav"], check=True)
def mix():
    ts = [t / FPS for t in times()]; ev = [("impact", .22, -9), ("boom", ts[1], -5), ("riser", T(22.12) - 1.0, -22), ("heartbeat", ts[5] + .2, -9), ("boom", T(24.0), -12), ("impact", ts[2] + .72, -17), ("impact", ts[6] + .5, -16), ("boom", ts[9], -14), ("boom", ts[10] + .72, -14)]
    ev += [("whoosh", x - .1, -21) for x in ts[2:-1]] + [("tick", ts[3] + .1 + k * .13, -20) for k in range(9)] + [("ding", ts[9] + .35 + k * .13, -30) for k in range(8)] + [("tick", ts[10] + k * .08, -22) for k in range(9)]
    K_ = {"s": ("impact", -13), "p": ("ding", -27), "r": ("tick", -15), "k": ("tick", -17), "t": ("drop", -24)}; sob = T(115)
    for x in SHOTS[11:]:
        for a, kd, *_ in x[3] or []:
            n, v = K_[kd]
            if T(a) < sob and n in ("ding", "drop"): n, v = "tick", -20
            ev.append((n, T(a) - .02, v))
    ev += [("riser", T(117.9), -20), ("impact", T(121.35), -11), ("boom", T(68.2), -13), ("heartbeat", T(97.2), -13), ("boom", T(112.5), -8), ("riser", T(162.7) - 1.0, -24), ("impact", T(165.76), -14), ("impact", T(192.25), -15), ("impact", T(195.5), -17), ("boom", T(228.75), -10), ("ding", T(211.55), -24), ("ding", T(212.55), -24), ("intro_fast", T(251.5), -20)]
    ev += [("tick", T(49.05), -12)] + [("tick", T(82.9) + .3 + k * .25, -18) for k in range(8)] + [("tick", T(89.1) + .3 + k * .09, -23) for k in range(16)] + [("tick", T(138.89) + k * .13, -16) for k in range(8)] + [("drop", T(227) + .1 + k * .22, -20) for k in range(5)] + [("tick", T(247.4) + k * .07, -24) for k in range(12)]
    inp = ["-i", S + "voice.wav", "-ss", "8", "-i", MUS + "surrender.mp3", "-ss", "4", "-i", MUS + "desert_sky.mp3"]; fc = ["[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc]", f"[1:a]atrim=0:{sob + 1},aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=900,afade=t=in:d=1.5,afade=t=out:st={sob - 1}:d=1.5,volume=-30dB[ma]", f"[2:a]atrim=0:{END - sob},aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.8,afade=t=out:st={END - sob - 1.2}:d=1.2,volume=-23dB,adelay={int(sob * 1000)}:all=1[mb]", "[ma][mb]amix=inputs=2:normalize=0:duration=longest[m0]", "[m0][sc]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=500[md]"]; mx = "[v][md]"
    for i, (n, t, v) in enumerate(ev): inp += ["-i", B + n + ".wav"]; fc.append(f"[{i + 3}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={v}dB,adelay={int(max(0, t) * 1000)}:all=1[e{i}]"); mx += f"[e{i}]"
    fc.append(mx + f"amix=inputs={len(ev) + 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[o]"); sp.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", S + "mix.wav"], check=True)
def final():
    open(S + "cat.txt", "w").write("".join(f"file '{S}sh_{i:02d}.mp4'\n" for i in range(len(SHOTS)))); sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", S + "cat.txt", "-i", S + "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", S + "Reel_23Dec_v2.mp4"], check=True)
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "audio": audio(); print("END", END, [t / 30 for t in times()])
    elif c == "all":
        from concurrent.futures import ThreadPoolExecutor
        ids = [int(x) for x in sys.argv[2:]] or range(len(SHOTS))
        with ThreadPoolExecutor(4) as ex: list(ex.map(lambda i: sp.run([sys.executable, __file__, "shot", str(i)], check=True), ids))
    elif c == "shot": shot(int(sys.argv[2]))
    elif c == "mix": mix()
    elif c == "final": final()
    elif c == "still":
        ims = []
        for x in sys.argv[2:]:
            t = float(x); ts = times(); i = max(j for j in range(len(SHOTS)) if ts[j] / 30 <= t); k = int(t * 30) - ts[i]; fr = None
            if SHOTS[i][2]: n_, ss, r = SHOTS[i][2]; c_ = Clip(n_, ss + k / 30 * r); fr = c_.next(); c_.p.kill()
            ims.append(frame(i, k, ts[i + 1] - ts[i], fr).crop((0, 0, W, 1450)).resize((324, 435)))
        n = 8; o = Image.new("RGB", (324 * n, 435 * math.ceil(len(ims) / n)))
        for j, m in enumerate(ims): o.paste(m, (324 * (j % n), 435 * (j // n)))
        o.save(S + os.environ.get("OUT", "stills") + ".jpg", quality=85)
