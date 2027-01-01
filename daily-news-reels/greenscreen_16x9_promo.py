"""UPPSC promo test: 9:16 green-screen -> 16:9 with dark light-beam background + GFX."""
import sys, math, subprocess as sp, numpy as np
sys.path.insert(0, "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels")
import render_reel as rr
from PIL import Image, ImageDraw, ImageFilter
from render_reel import font, clamp, ease_out, ease_back, text_len, FB, FR, LATB

W, H, FPS = 1920, 1080, 25
rr.W = W
BASE = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/"
SRC = BASE + "promo_gs/src/sample.mp4"
CLIP = BASE + "uppsc_clips_hold/uppsc_dharna-dec2026-crowd-sitting_01_mirror.mp4"
BR = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/"
RED, YEL, WHITE, INK = (224, 0, 27), (255, 212, 0), (255, 255, 255), (12, 12, 16)

# (src_start, src_end, layout, group, caption)
C = [
    (4.45, 5.50, "C", "open", "ये एक पन्ना है।"),
    (6.15, 9.85, "P", "open", "सरकारी, सादा, और लगभग भुला दिया गया।"),
    (11.30, 16.80, "R", "doc", "ये UPPSC का अपना बनाया एक अंदरूनी आदेश है,"),
    (17.65, 20.30, "R", "doc", "तारीख 9 January 2020।"),
    (21.55, 23.25, "C", "say", "इस पन्ने पर एक ही बात लिखी है:"),
    (35.45, 39.65, "R", "quote", "आरक्षित वर्ग का छात्र कितने भी नंबर ले आए, शुरुआती दौर में"),
    (40.30, 43.28, "R", "quote", "उसे open category की list में जगह नहीं मिलेगी।"),
    (44.70, 49.88, "C", "no", "न कोई पेपर लीक, न कोई नकल माफिया, न कोई रिश्वत।"),
    (51.45, 54.15, "P", "phir", "फिर भी इसी एक पन्ने की वजह से,"),
    (55.70, 56.98, "R", "tl", "सात दिनों के अंदर,"),
    (58.33, 59.55, "R", "tl", "UPPSC की"),
    (67.27, 69.72, "R", "tl", "तीन भर्तियों के नतीजे अदालत में गिर गए।"),
    (71.76, 75.33, "V", "vid", "और इसी पन्ने की वजह से आज Prayagraj में"),
    (79.25, 82.40, "V", "vid", "आयोग के गेट पर हज़ारों छात्र सड़क पर बैठे हैं।"),
]
END = 3.6
# output timeline
T, t = [], 0.0
for c in C:
    d = c[1] - c[0]; T.append((t, t + d)); t += d
SPEECH = t; TOTAL = t + END
GSTART = {}
for (a, b), c in zip(T, C):
    GSTART.setdefault(c[3], a)
CHUNK_START = [a for a, b in T]

# ---------- background: dark room, beam of light from the centre ----------
def make_bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.zeros((H, W, 3), np.float32) + np.array([6, 7, 11], np.float32)
    # soft glow behind centre
    r = np.sqrt(((x - W / 2) / 620) ** 2 + ((y - H * 0.48) / 520) ** 2)
    glow = np.exp(-r ** 2 * 1.6)
    base += glow[..., None] * np.array([70, 62, 58], np.float32)
    # vertical beam (cone) from top centre
    half = 90 + y * 0.42
    cone = np.clip(1 - np.abs(x - W / 2) / half, 0, 1) ** 1.8 * (1 - y / H * 0.55)
    base += cone[..., None] * np.array([58, 54, 50], np.float32)
    # thin red rim at floor + vignette
    v = np.clip(1 - (((x - W / 2) / (W * 0.62)) ** 2 + ((y - H / 2) / (H * 0.72)) ** 2) * 0.55, 0.25, 1)
    base *= v[..., None]
    floor = np.exp(-((y - H) / 60) ** 2) * np.clip(1 - np.abs(x - W / 2) / 900, 0, 1)
    base += floor[..., None] * np.array([90, 0, 10], np.float32)
    noise = np.random.default_rng(1).normal(0, 2.2, (H, W, 1))
    return np.clip(base + noise, 0, 255).astype(np.uint8)
BG = Image.fromarray(make_bg()).convert("RGBA")
rng = np.random.default_rng(7)
DUST = rng.uniform([W / 2 - 260, 0, 0.2, 1], [W / 2 + 260, H, 1.0, 3.2], (70, 4))

def dust(img, t):
    d = ImageDraw.Draw(img)
    for x0, y0, a, s in DUST:
        y = (y0 - t * 18 * s) % H; x = x0 + math.sin(t * 0.6 + y0) * 14
        al = int(70 * a * clamp(1 - abs(x - W / 2) / 320))
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 240, 220, al))

LOGO = Image.open(BR + "logo.png").convert("RGBA").resize((84, 84), Image.LANCZOS)

# ---------- anchor frames (keyed in ffmpeg, raw RGBA) ----------
AW, AH = 985, 1350           # 1080x1480 source crop at 1.25 x 1080/1480
def anchor_reader():
    parts, labels = [], []
    for i, c in enumerate(C):
        parts.append(f"[0:v]trim={c[0]}:{c[1]},setpts=PTS-STARTPTS,fps={FPS}[v{i}]"); labels.append(f"[v{i}]")
    fc = ";".join(parts) + ";" + "".join(labels) + f"concat=n={len(C)}:v=1:a=0,crop=1080:1480:0:440," \
        "chromakey=0x23BC52:0.14:0.07,despill=type=green:mix=0.6:expand=0.1," \
        f"scale={AW}:{AH}:flags=lanczos,format=rgba[o]"
    p = sp.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-filter_complex", fc, "-map", "[o]", "-f", "rawvideo", "-"], stdout=sp.PIPE)
    sz = AW * AH * 4
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: break
        yield Image.frombytes("RGBA", (AW, AH), b)

# feather left edge (arm cut by camera frame)
FEATH = np.ones((AH, AW), np.float32)
FEATH[:, :70] = np.linspace(0, 1, 70)[None, :]
FEATH = Image.fromarray((FEATH * 255).astype(np.uint8))

def place_anchor(img, fr, layout, lt):
    a = fr.getchannel("A"); a = Image.fromarray((np.asarray(a, np.float32) * np.asarray(FEATH, np.float32) / 255).astype(np.uint8))
    fr = fr.copy(); fr.putalpha(a)
    if layout == "P":
        s = 1.0 + 0.03 * clamp(lt / 4)          # tight shot with slow push
        im = fr if s == 1 else fr.resize((int(AW * s), int(AH * s)), Image.BILINEAR)
        cx, top = W // 2, H - im.height + int(170 * s)
    else:
        im = fr.resize((int(AW * 0.8), int(AH * 0.8)), Image.BILINEAR)
        cx = {"C": W // 2, "R": 1430, "V": 1500}[layout]
        top = H - im.height + 30
    # soft contact shadow / rim
    img.alpha_composite(im, (int(cx - im.width / 2), int(top)))

# ---------- GFX ----------
def card(img, box, fill=(16, 16, 22, 225), rad=18, border=None):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle(box, rad, fill=fill, outline=border, width=3 if border else 0)
    img.alpha_composite(lay)

def text(img, xy, s, size, fill=WHITE, anchor="lm", alpha=1, bold=True, shadow=True):
    rr.draw_text(img, xy, s, font(FB if bold else FR, size), fill=fill, anchor=anchor, alpha=alpha, shadow=shadow)

def chrome(img, t):
    img.alpha_composite(LOGO, (48, 36))
    text(img, (148, 66), "COCKROACH BICEPS", 30, alpha=0.95)
    text(img, (148, 100), "संवाद से समाधान तक", 22, fill=(200, 200, 205), alpha=0.9, bold=False)
    lab = "खोजी रिपोर्ट  |  UPPSC"
    w = text_len(lab, font(FB, 28)) + 44
    card(img, (W - 48 - w, 44, W - 48, 96), fill=RED + (255,), rad=6)
    text(img, (W - 48 - w / 2, 70), lab, 28, anchor="mm", shadow=False)
    # live dot
    if int(t * 2) % 2 == 0:
        ImageDraw.Draw(img).ellipse((W - 48 - w - 26, 62, W - 48 - w - 10, 78), fill=RED + (255,))

def caption(img, s, lt, dur):
    f = font(FB, 40)
    a = clamp(lt / 0.15) * clamp((dur - lt) / 0.12 + 0.3)
    w = text_len(s, f)
    if w > 1500: f = font(FB, int(40 * 1500 / w)); w = text_len(s, f)
    cx, cy = W // 2, 985
    card(img, (cx - w / 2 - 26, cy - 34, cx + w / 2 + 26, cy + 34), fill=(0, 0, 0, int(165 * a)), rad=10)
    rr.draw_text(img, (cx, cy), s, f, fill=WHITE, anchor="mm", alpha=a, shadow=False)

def stamp(img, cx, cy, s, p, size=64, ang=-12, col=RED):
    if p <= 0: return
    f = font(FB if any("ऀ" <= ch <= "ॿ" for ch in s) else LATB, size)
    w = int(text_len(s, f) + 60); h = int(size * 1.7)
    lay = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, w + 10, h + 10), 10, outline=col + (255,), width=7)
    rr._draw_runs(d, ((w + 20) / 2, (h + 20) / 2), s, f, col + (255,), "mm")
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    s_ = 1 + 1.4 * (1 - ease_out(p / 0.35))
    al = clamp(p / 0.12)
    lay = lay.resize((int(lay.width * s_), int(lay.height * s_)), Image.BICUBIC)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * al)))
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def g_open(img, gt):
    p = ease_out(gt / 0.6)
    text(img, (W // 2, 205 - 20 * (1 - p)), "UPPSC: एक पन्ना, तीन नतीजे रद्द", 56, fill=YEL, anchor="mm", alpha=p)

PAPER = None
def make_paper():
    pw, ph = 620, 780
    pg = Image.new("RGBA", (pw, ph), (238, 234, 222, 255)); d = ImageDraw.Draw(pg)
    rr.W = pw
    rr._draw_runs(d, (pw / 2, 70), "उत्तर प्रदेश लोक सेवा आयोग", font(FB, 36), (30, 30, 30, 255), "mm")
    rr._draw_runs(d, (pw / 2, 122), "कार्यालय ज्ञाप", font(FB, 30), (30, 30, 30, 255), "mm")
    d.line((60, 160, pw - 60, 160), fill=(60, 60, 60, 255), width=2)
    r = np.random.default_rng(3)
    y = 200
    for i in range(17):
        x1 = pw - 60 - (r.integers(0, 180) if i % 5 == 4 else r.integers(0, 30))
        d.rounded_rectangle((60, y, x1, y + 12), 5, fill=(150, 148, 140, 255)); y += 30
        if i in (5, 11): y += 18
    rr.W = W
    return pg

def g_doc(img, gt):
    global PAPER
    if PAPER is None: PAPER = make_paper()
    p = ease_out(gt / 0.7)
    pg = PAPER.rotate(-3 + 2 * (1 - p), expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", pg.size, (0, 0, 0, 0)); sh.putalpha(pg.getchannel("A").point(lambda v: int(v * 0.55)))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    x, y = int(260 - 300 * (1 - p)), 135
    img.alpha_composite(sh, (x + 16, y + 22)); img.alpha_composite(pg, (x, y))
    card(img, (x + 20, y - 4, x + 190, y + 36), fill=(0, 0, 0, 200), rad=6)
    text(img, (x + 105, y + 16), "सांकेतिक चित्र", 22, fill=(220, 220, 225), anchor="mm", bold=False, shadow=False)
    ts = T[3][0] - GSTART["doc"]
    stamp(img, x + 420, y + 640, "09 JAN 2020", (gt - ts - 0.15), size=56)

QWORDS = [("आरक्षित वर्ग का छात्र", 0), ("कितने भी नंबर ले आए,", 1.4), ("शुरुआती दौर में", 2.9),
          ("उसे Open Category की list में", None), ("जगह नहीं मिलेगी।", None)]
def g_quote(img, gt):
    t7 = T[6][0] - GSTART["quote"]
    times = [0.1, 1.4, 2.9, t7 + 0.1, t7 + 1.7]
    p = ease_out(gt / 0.5)
    card(img, (70 - 60 * (1 - p), 200, 1000, 820), fill=(14, 14, 20, int(230 * p)), rad=16)
    d = ImageDraw.Draw(img); d.rectangle((70 - 60 * (1 - p), 200, 82 - 60 * (1 - p), 820), fill=YEL + (int(255 * p),))
    text(img, (120, 255), "“ 9 Jan 2020 के आदेश में", 30, fill=(170, 170, 178), alpha=p, bold=False)
    for i, ((s, _), tt) in enumerate(zip(QWORDS, times)):
        q = ease_out((gt - tt) / 0.35)
        if q <= 0: continue
        y = 345 + i * 98
        if i == 4:
            f = font(FB, 64); w = text_len(s, f)
            hl = ease_out((gt - tt - 0.2) / 0.45)
            card(img, (112, y - 44, 112 + (w + 24) * hl, y + 44), fill=RED + (255,), rad=6)
        text(img, (124 + 30 * (1 - q), y), s, 64 if i >= 3 else 58, fill=WHITE if i != 3 else YEL, alpha=q)

NO = [("पेपर लीक", 0.35), ("नकल माफिया", 2.0), ("रिश्वत", 3.7)]
def g_no(img, gt):
    for i, (s, tt) in enumerate(NO):
        q = ease_back((gt - tt) / 0.4)
        if gt < tt: continue
        cx, cy = 300 if i != 1 else 1620, 330 + i * 200
        if i == 2: cx = 300
        if i == 1: cy = 430
        f = font(FB, 58); w = text_len(s, f)
        x0, x1 = cx - w / 2 - 40, cx + w / 2 + 40
        card(img, (x0, cy - 55, x1, cy + 55), fill=(20, 20, 26, 230), rad=55, border=(120, 120, 130, 255))
        text(img, (cx, cy), s, 58, anchor="mm", alpha=clamp(q))
        sl = ease_out((gt - tt - 0.45) / 0.3)
        if sl > 0:
            ImageDraw.Draw(img).line((x0 + 10, cy + 6, x0 + 10 + (x1 - x0 - 20) * sl, cy - 6), fill=RED + (255,), width=10)
    if gt > 4.6:
        pass

def g_phir(img, gt):
    pass

TL = [("25 Nov", "APO-2025 Prelims"), ("27 Nov", "PCS-2025 Prelims"), ("30 Nov", "PCS-2024 Final Result")]
def g_tl(img, gt):
    p = ease_out(gt / 0.5)
    card(img, (70, 190, 1010, 860), fill=(14, 14, 20, int(230 * p)), rad=16)
    text(img, (120, 260), "7 दिन", 92, fill=YEL, alpha=p)
    text(img, (390, 268), "· 3 भर्तियाँ · 1 ही वजह", 44, alpha=p)
    t12 = T[11][0] - GSTART["tl"]
    starts = [0.9, 1.6, 2.3]
    for i, ((dt, nm), tt) in enumerate(zip(TL, starts)):
        q = ease_out((gt - tt) / 0.4)
        if q <= 0: continue
        y = 410 + i * 140
        card(img, (110 + 40 * (1 - q), y - 52, 970, y + 52), fill=(30, 30, 38, int(240 * q)), rad=10)
        text(img, (140 + 40 * (1 - q), y), dt, 40, fill=YEL, alpha=q)
        text(img, (330 + 40 * (1 - q), y), nm, 42, alpha=q)
        stamp(img, 860, y, "रद्द", gt - (t12 + 0.25 + i * 0.55), size=46, ang=-8)

VR = None
def g_vid(img, gt):
    global VR
    if VR is None: VR = rr.VidReader(CLIP, 1040, 585, FPS)
    p = ease_out(gt / 0.5)
    fr = VR.frame(gt + 2.0).convert("RGBA")
    x, y = int(60 - 80 * (1 - p)), 200
    card(img, (x - 8, y - 8, x + 1048, y + 593), fill=(255, 255, 255, int(255 * p)), rad=6)
    if p < 1: fr.putalpha(int(255 * p))
    img.alpha_composite(fr, (x, y))
    card(img, (x + 20, y + 20, x + 330, y + 70), fill=RED + (int(255 * p),), rad=6)
    text(img, (x + 175, y + 45), "Prayagraj, UPPSC गेट", 28, anchor="mm", alpha=p, shadow=False)
    text(img, (x + 1030, y + 560), "साभार: Ravendra Kumar / X", 22, anchor="rm", alpha=p * 0.9, bold=False)

def g_say(img, gt): pass

G = {"open": g_open, "doc": g_doc, "say": g_say, "quote": g_quote, "no": g_no, "phir": g_phir, "tl": g_tl, "vid": g_vid}

def endcard(img, et):
    p = ease_out(et / 0.6)
    lg = LOGO.resize((200, 200), Image.LANCZOS)
    if p < 1: lg.putalpha(lg.getchannel("A").point(lambda v: int(v * p)))
    img.alpha_composite(lg, (W // 2 - 100, 170))
    text(img, (W // 2, 470), "UPPSC: एक पन्ना, तीन नतीजे रद्द", 76, fill=YEL, anchor="mm", alpha=p)
    q = ease_out((et - 0.5) / 0.6)
    text(img, (W // 2, 580), "आरक्षित वर्ग के मेधावी छात्रों के साथ क्या हुआ? पूरी खोजी रिपोर्ट", 42, anchor="mm", alpha=q)
    r = ease_out((et - 1.1) / 0.5)
    card(img, (W // 2 - 260, 680, W // 2 + 260, 760), fill=RED + (int(255 * r),), rad=40)
    text(img, (W // 2, 720), "COCKROACH BICEPS", 40, anchor="mm", alpha=r, shadow=False)
    text(img, (W // 2, 810), "संवाद से समाधान तक", 32, fill=(200, 200, 205), anchor="mm", alpha=r, bold=False)

def main(out):
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=sp.PIPE)
    ar = anchor_reader(); n = 0; last = None
    nfr = int(round(TOTAL * FPS))
    for n in range(nfr):
        t = n / FPS
        img = BG.copy(); dust(img, t)
        if t < SPEECH:
            ci = max(i for i, s in enumerate(CHUNK_START) if s <= t + 1e-6)
            c = C[ci]; lt = t - T[ci][0]
            fr = next(ar, None) or last; last = fr
            gt = t - GSTART[c[3]]
            if c[2] in "RV" or c[3] == "no":
                G[c[3]](img, gt)
            place_anchor(img, fr, c[2], lt)
            if c[3] == "open": G["open"](img, gt)
            chrome(img, t)
            caption(img, c[4], lt, T[ci][1] - T[ci][0])
        else:
            endcard(img, t - SPEECH)
        if t < 0.25: img = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), img, t / 0.25)
        enc.stdin.write(img.convert("RGB").tobytes())
        if n % 100 == 0: print(n, nfr, flush=True)
    enc.stdin.close(); enc.wait()

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "still":
        # quick still at output time t
        t = float(sys.argv[2]); img = BG.copy(); dust(img, t)
        ci = max(i for i, s in enumerate(CHUNK_START) if s <= t) if t < SPEECH else None
        if ci is not None:
            c = C[ci]; lt = t - T[ci][0]
            src_t = c[0] + lt
            raw = sp.run(["ffmpeg", "-v", "error", "-ss", str(src_t), "-i", SRC, "-frames:v", "1", "-vf",
                          f"crop=1080:1480:0:440,chromakey=0x23BC52:0.14:0.07,despill=type=green:mix=0.6:expand=0.1,scale={AW}:{AH},format=rgba",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
            fr = Image.frombytes("RGBA", (AW, AH), raw)
            gt = t - GSTART[c[3]]
            if c[2] in "RV" or c[3] == "no": G[c[3]](img, gt)
            place_anchor(img, fr, c[2], lt)
            if c[3] == "open": G["open"](img, gt)
            chrome(img, t); caption(img, c[4], lt, T[ci][1] - T[ci][0])
        else:
            endcard(img, t - SPEECH)
        img.convert("RGB").save(sys.argv[3])
    else:
        print("speech", SPEECH, "total", TOTAL, [round(a, 2) for a, b in T])
        main(sys.argv[1])
