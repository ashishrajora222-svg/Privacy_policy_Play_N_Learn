"""GFX library for the UPPSC investigative episode (1920x1080)."""
import sys, math, numpy as np
sys.path.insert(0, "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels")
import render_reel as rr
from PIL import Image, ImageDraw, ImageFilter
from render_reel import font, clamp, ease_out, ease_back, text_len, FB, FR, LATB

W, H = 1920, 1080
rr.W = W
RED, YEL, WHITE, GRN = (224, 0, 27), (255, 205, 60), (255, 255, 255), (40, 190, 90)
GOLD = (232, 190, 110)
PINK = (236, 72, 153)
LIB = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/library/"
_img = {}
def load(p):
    if p not in _img: _img[p] = Image.open(p).convert("RGB")
    return _img[p]

def lay(img): return Image.new("RGBA", img.size, (0, 0, 0, 0))
def card(img, box, fill=(14, 14, 18, 225), rad=16, border=None, bw=3):
    box = tuple(int(v) for v in box)
    if box[2] <= box[0] or box[3] <= box[1]: return
    L = Image.new("RGBA", (box[2] - box[0] + 8, box[3] - box[1] + 8), (0, 0, 0, 0))
    ImageDraw.Draw(L).rounded_rectangle((0, 0, box[2] - box[0], box[3] - box[1]), rad, fill=fill, outline=border, width=bw if border else 0)
    img.alpha_composite(L, (box[0], box[1]))
def text(img, xy, s, size, fill=WHITE, anchor="lm", alpha=1.0, bold=True, shadow=True):
    rr.draw_text(img, (int(xy[0]), int(xy[1])), s, font(FB if bold else FR, size), fill=fill, anchor=anchor, alpha=alpha, shadow=shadow)
def tl(s, size, bold=True): return text_len(s, font(FB if bold else FR, size))
def P(gt, t0, d=0.45): return ease_out((gt - t0) / d)
def B(gt, t0, d=0.45): return clamp(ease_back((gt - t0) / d), 0, 1.2)

def stamp(img, cx, cy, s, p, size=60, ang=-12, col=RED):
    if p <= 0: return
    f = font(FB if any("ऀ" <= ch <= "ॿ" for ch in s) else LATB, size)
    w = int(text_len(s, f) + 56); h = int(size * 1.65)
    L = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 10, w + 10, h + 10), 10, outline=col + (255,), width=7)
    rr._draw_runs(d, ((w + 20) / 2, (h + 20) / 2), s, f, col + (255,), "mm")
    # worn ink texture
    a = np.asarray(L.getchannel("A"), np.float32)
    a *= np.random.default_rng(len(s)).uniform(0.7, 1, a.shape)
    L.putalpha(Image.fromarray(a.astype(np.uint8)))
    L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    s_ = 1 + 1.5 * (1 - ease_out(p / 0.3)); al = clamp(p / 0.1)
    L = L.resize((max(1, int(L.width * s_)), max(1, int(L.height * s_))), Image.BICUBIC)
    L.putalpha(L.getchannel("A").point(lambda v: int(v * al)))
    img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))

def paste_fit(img, im, box, kb=0.0, alpha=1.0, focus=(0.5, 0.5)):
    """cover-fit im into box with ken-burns zoom kb (0..1 -> 1.0..1.12)."""
    x0, y0, x1, y1 = [int(v) for v in box]; bw, bh = x1 - x0, y1 - y0
    z = 1 + 0.12 * kb
    s = max(bw / im.width, bh / im.height) * z
    cw, ch = bw / s, bh / s
    cx = im.width * focus[0]; cy = im.height * focus[1]
    l = clamp(cx - cw / 2, 0, im.width - cw); t = clamp(cy - ch / 2, 0, im.height - ch)
    r = im.resize((bw, bh), Image.BILINEAR, box=(l, t, l + cw, t + ch)).convert("RGBA")
    if alpha < 1: r.putalpha(int(255 * alpha))
    img.alpha_composite(r, (x0, y0))

def framed(img, im, box, p, label=None, credit=None, kb=0.0, old=None, focus=(0.5, 0.5)):
    if p <= 0: return
    x0, y0, x1, y1 = box
    dy = 40 * (1 - p)
    card(img, (x0 - 8, y0 - 8 + dy, x1 + 8, y1 + 8 + dy), fill=(245, 240, 230, int(255 * p)), rad=6)
    paste_fit(img, im, (x0, y0 + dy, x1, y1 + dy), kb, alpha=p, focus=focus)
    if label:
        w = tl(label, 28)
        card(img, (x0 + 18, y0 + 18 + dy, x0 + 18 + w + 36, y0 + 66 + dy), fill=RED + (int(255 * p),), rad=6)
        text(img, (x0 + 36 + w / 2, y0 + 42 + dy), label, 28, anchor="mm", alpha=p, shadow=False)
    if old:
        w = tl(old, 26)
        card(img, (x1 - 18 - w - 36, y0 + 18 + dy, x1 - 18, y0 + 64 + dy), fill=(20, 20, 20, int(230 * p)), rad=6, border=(255, 205, 60, int(255 * p)), bw=2)
        text(img, (x1 - 36 - w / 2, y0 + 41 + dy), old, 26, fill=YEL, anchor="mm", alpha=p, shadow=False)
    if credit:
        text(img, (x1 - 14, y1 - 18 + dy), credit, 20, anchor="rm", alpha=p * 0.95, bold=False)

# ---------------- scenes ----------------
def g_doc(img, gt, sc):
    """official-looking 'sanketik' page; stamp '09 JAN 2020' at mark; optional highlighted line."""
    if "_paper" not in sc:
        pw, ph = 600, 760
        pg = Image.new("RGBA", (pw, ph), (240, 236, 224, 255)); d = ImageDraw.Draw(pg)
        rr.W = pw
        rr._draw_runs(d, (pw / 2, 66), "उत्तर प्रदेश लोक सेवा आयोग", font(FB, 34), (30, 30, 30, 255), "mm")
        rr._draw_runs(d, (pw / 2, 112), "कार्यालय ज्ञाप", font(FB, 28), (30, 30, 30, 255), "mm")
        d.line((56, 150, pw - 56, 150), fill=(60, 60, 60, 255), width=2)
        r = np.random.default_rng(3); y = 190
        for i in range(16):
            x1 = pw - 56 - (r.integers(0, 180) if i % 5 == 4 else r.integers(0, 30))
            d.rounded_rectangle((56, y, x1, y + 11), 5, fill=(155, 152, 144, 255)); y += 29
            if i in (5, 11): y += 16
        rr.W = W
        sc["_paper"] = pg
    pg = sc["_paper"]
    p = P(gt, 0.0, 0.7)
    x, y = int(sc.get("x", 250) - 320 * (1 - p)), 150
    z = 1 + 0.04 * clamp(gt / 8)
    pr = pg.rotate(-3 + 3 * (1 - p), expand=True, resample=Image.BICUBIC)
    pr = pr.resize((int(pr.width * z), int(pr.height * z)), Image.BICUBIC)
    sh = Image.new("RGBA", pr.size, (0, 0, 0, 0)); sh.putalpha(pr.getchannel("A").point(lambda v: int(v * 0.6)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)), (x + 18, y + 24)); img.alpha_composite(pr, (x, y))
    card(img, (x + 18, y - 6, x + 188, y + 34), fill=(0, 0, 0, 210), rad=6)
    text(img, (x + 103, y + 14), "सांकेतिक चित्र", 22, fill=(225, 225, 230), anchor="mm", bold=False, shadow=False)
    if "stamp" in sc:
        stamp(img, x + 410, y + 650, "09 JAN 2020", gt - sc["stamp"], size=54)
    if "hl" in sc:   # highlighter sweep over 3 middle lines
        q = P(gt, sc["hl"], 0.8)
        if q > 0:
            L = lay(img); d = ImageDraw.Draw(L)
            for k in range(3):
                yy = y + 400 + k * 29
                d.rectangle((x + 50, yy - 6, x + 50 + (480 - k * 60) * q, yy + 18), fill=(255, 220, 0, 110))
            img.alpha_composite(L)
    if "circle" in sc:   # red ring around date
        q = P(gt, sc["circle"], 0.6)
        if q > 0:
            L = lay(img); d = ImageDraw.Draw(L)
            d.arc((x + 260, y + 595, x + 570, y + 715), -90, -90 + 360 * q, fill=RED + (255,), width=6)
            img.alpha_composite(L)

def g_quote(img, gt, sc):
    lines = sc["lines"]          # [(text, t, style)] style: n/y/r
    x0 = sc.get("x", 70); x1 = sc.get("x1", 1010)
    top = sc.get("top", 190)
    hgt = 150 + 100 * len(lines)
    p = P(gt, 0, 0.5)
    card(img, (x0 - 60 * (1 - p), top, x1, top + hgt), fill=(12, 12, 16, int(232 * p)))
    card(img, (x0 - 60 * (1 - p), top, x0 + 10 - 60 * (1 - p), top + hgt), fill=YEL + (int(255 * p),), rad=3)
    if sc.get("head"): text(img, (x0 + 50, top + 56), sc["head"], 30, fill=(175, 175, 182), alpha=p, bold=False)
    for i, (s, t, st) in enumerate(lines):
        q = P(gt, t, 0.35)
        if q <= 0: continue
        y = top + 140 + i * 100
        size = sc.get("size", 58)
        if tl(s, size) > x1 - x0 - 110: size = int(size * (x1 - x0 - 110) / tl(s, size))
        if st == "r":
            w = tl(s, size); hl = P(gt, t + 0.2, 0.45)
            card(img, (x0 + 38, y - 46, x0 + 38 + (w + 28) * hl, y + 46), fill=RED + (255,), rad=6)
        text(img, (x0 + 52 + 30 * (1 - q), y), s, size, fill=YEL if st == "y" else WHITE, alpha=q)
    if sc.get("src"):
        text(img, (x1 - 24, top + hgt - 30), sc["src"], 24, fill=(170, 170, 178), anchor="rm", alpha=p, bold=False)

def g_notags(img, gt, sc):
    items = sc["items"]   # [(text, t, (cx,cy))]
    for s, t, (cx, cy) in items:
        if gt < t: continue
        q = B(gt, t, 0.4)
        f = 58; w = tl(s, f)
        x0, x1 = cx - w / 2 - 44, cx + w / 2 + 44
        card(img, (x0, cy - 56, x1, cy + 56), fill=(18, 18, 24, 235), rad=56, border=(130, 130, 140, 255))
        text(img, (cx, cy), s, f, anchor="mm", alpha=clamp(q))
        sl = P(gt, t + 0.45, 0.25)
        if sl > 0:
            L = lay(img); ImageDraw.Draw(L).line((x0 + 12, cy + 8, x0 + 12 + (x1 - x0 - 24) * sl, cy - 8), fill=RED + (255,), width=11); img.alpha_composite(L)

def g_stamps3(img, gt, sc):
    rows = sc["rows"]   # [(date, name, t_show, t_stamp)]
    x0, x1 = sc.get("x", 70), sc.get("x1", 1010)
    p = P(gt, 0, 0.5)
    card(img, (x0, 180, x1, 860), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 50, 255), sc.get("big", "7 दिन"), 92, fill=YEL, alpha=p)
    text(img, (x0 + 50 + tl(sc.get("big", "7 दिन"), 92) + 30, 265), sc.get("sub", "· 3 भर्तियाँ · 1 ही वजह"), 44, alpha=p)
    for i, (dt, nm, ts, tsp) in enumerate(rows):
        q = P(gt, ts, 0.4)
        if q <= 0: continue
        y = 410 + i * 145
        card(img, (x0 + 40 + 40 * (1 - q), y - 54, x1 - 40, y + 54), fill=(32, 32, 40, int(240 * q)), rad=10)
        text(img, (x0 + 72 + 40 * (1 - q), y), dt, 40, fill=YEL, alpha=q)
        text(img, (x0 + 262 + 40 * (1 - q), y), nm, 42, alpha=q)
        stamp(img, x1 - 150, y, "रद्द", gt - tsp, size=46, ang=-8)

def g_counter(img, gt, sc):
    """5,640 counter + who + what."""
    x0, x1 = sc.get("x", 70), sc.get("x1", 1010)
    cx = (x0 + x1) / 2
    p = P(gt, 0, 0.5)
    card(img, (x0, 170, x1, 900), fill=(12, 12, 16, int(232 * p)))
    n = int(sc["n"] * ease_out(clamp((gt - 0.2) / 1.6)))
    text(img, (cx, 320), f"{n:,}", 170, fill=YEL, anchor="mm", alpha=p)
    text(img, (cx, 445), "छात्र (PCS-2024 Prelims)", 40, anchor="mm", alpha=p, bold=False)
    chips = [("SC", (70, 130, 230)), ("ST", (40, 160, 120)), ("OBC", (200, 120, 30))]
    for i, (s, c) in enumerate(chips):
        q = B(gt, sc["chips_t"][i], 0.4)
        if q <= 0: continue
        bx = cx - 270 + i * 190
        card(img, (bx, 520, bx + 160, 600), fill=c + (255,), rad=40)
        text(img, (bx + 80, 560), s, 40, anchor="mm", alpha=clamp(q), shadow=False)
    q = P(gt, sc["t_marks"], 0.4)
    if q > 0:
        text(img, (cx, 680), "नंबर ≥ General के आख़िरी चयनित उम्मीदवार", 42, anchor="mm", alpha=q)
    q = P(gt, sc["t_out"], 0.4)
    if q > 0:
        w = tl("फिर भी Open Category की list से बाहर", 46)
        card(img, (cx - w / 2 - 24, 760, cx - w / 2 - 24 + (w + 48) * q, 840), fill=RED + (255,), rad=8)
        text(img, (cx, 800), "फिर भी Open Category की list से बाहर", 46, anchor="mm", alpha=q, shadow=False)

def g_rule(img, gt, sc):
    """Supreme Court principle: photo + quote."""
    p = P(gt, 0, 0.6)
    framed(img, load(LIB + "15-Courts-Exams/court_supreme-court-dome_01_cc.jpg"), (70, 170, 1010, 700), p,
           label="Supreme Court of India", credit="Photo: Subhashish Panigrahi / Wikimedia Commons, CC BY-SA 4.0", kb=clamp(gt / 10))
    q = P(gt, sc.get("tq", 1.0), 0.5)
    if q > 0:
        card(img, (70, 735, 1010, 900), fill=(12, 12, 16, int(235 * q)))
        card(img, (70, 735, 80, 900), fill=YEL + (int(255 * q),), rad=3)
        text(img, (110, 785), "“Open Category किसी जाति का कोटा नहीं,", 44, alpha=q)
        text(img, (110, 850), "मेरिट का मैदान है।”", 50, fill=YEL, alpha=q)

def person(d, cx, cy, s, col, alpha=255):
    d.ellipse((cx - 11 * s, cy - 30 * s, cx + 11 * s, cy - 8 * s), fill=col + (alpha,))
    d.rounded_rectangle((cx - 17 * s, cy - 6 * s, cx + 17 * s, cy + 30 * s), int(10 * s), fill=col + (alpha,))

def g_merit(img, gt, sc):
    """Open list vs reserved seats: SC topper moves into Open, next SC student gets the reserved seat."""
    x0, x1 = 60, 1020
    p = P(gt, 0, 0.5)
    card(img, (x0, 160, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 40, 210), "सही तरीका (Supreme Court)", 34, fill=YEL, alpha=p)
    # columns
    cA, cB = (x0 + 40, 260, x0 + 470, 760), (x0 + 510, 260, x1 - 40, 760)
    card(img, cA, fill=(28, 40, 30, int(240 * p)), rad=12, border=(60, 160, 90, int(255 * p)))
    card(img, cB, fill=(40, 28, 34, int(240 * p)), rad=12, border=(180, 80, 110, int(255 * p)))
    text(img, ((cA[0] + cA[2]) / 2, 300), "Open Category (मेरिट)", 34, anchor="mm", alpha=p)
    text(img, ((cB[0] + cB[2]) / 2, 300), "आरक्षित सीट (SC)", 34, anchor="mm", alpha=p)
    text(img, ((cA[0] + cA[2]) / 2, 735), "General Cut-off: 130", 26, fill=(170, 220, 180), anchor="mm", alpha=p, bold=False)
    def row(cx, cy, name, marks, cat, col, a):
        if a <= 0: return
        card(img, (cx - 190, cy - 36, cx + 190, cy + 36), fill=(255, 255, 255, int(235 * a)), rad=10)
        card(img, (cx - 176, cy - 22, cx - 106, cy + 22), fill=col + (int(255 * a),), rad=20)
        text(img, (cx - 141, cy), cat, 24, anchor="mm", alpha=a, shadow=False)
        text(img, (cx - 90, cy), name, 30, fill=(20, 20, 20), anchor="lm", alpha=a, shadow=False)
        text(img, (cx + 170, cy), marks, 32, fill=(20, 20, 20), anchor="rm", alpha=a, shadow=False)
    A_cx, B_cx = (cA[0] + cA[2]) / 2, (cB[0] + cB[2]) / 2
    gen = [("छात्र A", "150"), ("छात्र B", "141"), ("छात्र C", "133")]
    for i, (n, m) in enumerate(gen):
        row(A_cx, 380 + i * 90, n, m, "GEN", (110, 110, 120), P(gt, 0.4 + i * 0.15, 0.3))
    # SC topper: appears in middle, moves to Open
    t1 = sc["t_move"]
    q = P(gt, t1 - 0.6, 0.35)
    mv = ease_out(clamp((gt - t1) / 0.8))
    sx, sy = (W_mid := (A_cx + B_cx) / 2) + (A_cx - W_mid) * mv, 820 - (820 - 650) * mv
    row(sx, sy, "SC छात्र", "142", "SC", (70, 130, 230), q)
    if mv >= 1:
        tick(img, A_cx + 214, 650, 1.1)
    # next SC student into reserved seat
    q2 = P(gt, sc["t_next"], 0.5)
    row(B_cx, 380 + 100 * (1 - q2), "अगला SC छात्र", "118", "SC", (70, 130, 230), q2)
    q3 = P(gt, sc.get("t_two", 99), 0.4)
    if q3 > 0:
        text(img, ((x0 + x1) / 2, 830), "फ़ायदा 1: मेधावी को मेरिट का हक़    ·    फ़ायदा 2: पीछे वाले को आरक्षित सीट", 28, fill=YEL, anchor="mm", alpha=q3)

def tick(img, cx, cy, s=1.0, col=(80, 220, 120), a=1.0):
    L = lay(img); d = ImageDraw.Draw(L)
    d.line([(cx - 14 * s, cy), (cx - 4 * s, cy + 11 * s), (cx + 16 * s, cy - 13 * s)], fill=col + (int(255 * a),), width=int(6 * s), joint="curve")
    img.alpha_composite(L)

def lock(d, cx, cy, s, col):
    d.arc((cx - 14 * s, cy - 30 * s, cx + 14 * s, cy), 180, 360, fill=col, width=int(5 * s))
    d.rounded_rectangle((cx - 20 * s, cy - 8 * s, cx + 20 * s, cy + 22 * s), int(5 * s), fill=col)

def g_stages(img, gt, sc):
    """Memorandum: Prelims -> Mains -> Final; reserved student locked until Final."""
    x0, x1 = 60, 1020
    p = P(gt, 0, 0.5)
    card(img, (x0, 160, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 40, 215), "UPPSC का Office Memorandum (9 Jan 2020)", 34, fill=YEL, alpha=p)
    st = [("Prelims", False), ("Mains", False), ("Final Selection", True)]
    for i, (nm, ok) in enumerate(st):
        q = P(gt, sc["t_st"] + i * 0.45, 0.4)
        if q <= 0: continue
        y = 330 + i * 175
        card(img, (x0 + 40, y - 62, x1 - 40, y + 62), fill=(30, 30, 38, int(245 * q)), rad=12, border=(GRN if ok else RED) + (int(255 * q),))
        text(img, (x0 + 80, y), nm, 44, alpha=q)
        L = lay(img); d = ImageDraw.Draw(L)
        if ok:
            text(img, (x1 - 110, y), "Open में जा सकता है", 34, fill=(120, 230, 150), anchor="rm", alpha=q)
            tick(img, x1 - 80, y, 1.2, a=q)
        else:
            lock(d, x1 - 110 - tl("सिर्फ़ अपनी category में", 34) - 40, y + 4, 0.9, RED + (int(255 * q),))
            img.alpha_composite(L)
            text(img, (x1 - 80, y), "सिर्फ़ अपनी category में", 34, fill=(255, 150, 150), anchor="rm", alpha=q)
        if i < 2:
            q2 = P(gt, sc["t_st"] + i * 0.45 + 0.3, 0.3)
            if q2 > 0:
                L = lay(img); ImageDraw.Draw(L).polygon([((x0 + x1) / 2 - 16, y + 70), ((x0 + x1) / 2 + 16, y + 70), ((x0 + x1) / 2, y + 100)], fill=(150, 150, 160, int(255 * q2))); img.alpha_composite(L)
    q = P(gt, sc.get("t_box", 99), 0.4)
    if q > 0:
        text(img, ((x0 + x1) / 2, 860), "Screening में SC, ST, OBC का topper 'आरक्षित' डिब्बे में बंद", 32, fill=YEL, anchor="mm", alpha=q)

def g_chain(img, gt, sc):
    """consequence chain: crowd on reserved seats -> cutoff up -> same-category students out."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    card(img, (x0, 160, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 40, 215), sc.get("title", ""), 40, fill=sc.get("tcol", RED), alpha=p)
    steps = sc["steps"]
    for i, (s, t) in enumerate(steps):
        q = B(gt, t, 0.4)
        if q <= 0: continue
        gap = sc.get("gap", 150); hh = min(52, gap / 2 - 10)
        y = 320 + i * gap
        card(img, (x0 + 40, y - hh, x1 - 40, y + hh), fill=(32, 32, 40, int(245 * clamp(q))), rad=12)
        sz = 40 if tl(s, 40) < x1 - x0 - 140 else int(40 * (x1 - x0 - 140) / tl(s, 40))
        text(img, (x0 + 80 + 30 * (1 - clamp(q)), y), s, sz, alpha=clamp(q))
        if i:
            ya = y - gap / 2
            L = lay(img); ImageDraw.Draw(L).polygon([((x0 + x1) / 2 - 12, ya - 9), ((x0 + x1) / 2 + 12, ya - 9), ((x0 + x1) / 2, ya + 9)], fill=(200, 200, 210, int(255 * clamp(q)))); img.alpha_composite(L)

def g_bus(img, gt, sc):
    """UP Roadways bus, 50 seats (10 back seats = महिला आरक्षित)."""
    T = sc["t"]   # dict of phase times
    p = P(gt, 0, 0.6)
    bx0, by0, bx1, by1 = 110, 330, 1810, 760
    if sc.get("small"):
        bx0, by0, bx1, by1 = 70, 360, 1020, 620
    sx = (bx1 - bx0) / 1700
    off = -900 * (1 - p)
    L = lay(img); d = ImageDraw.Draw(L)
    # body
    d.rounded_rectangle((bx0 + off, by0, bx1 + off, by1), int(60 * sx), fill=(230, 120, 40, 255), outline=(255, 255, 255, 255), width=4)
    d.rounded_rectangle((bx0 + off + 20 * sx, by0 + 20 * sx, bx1 + off - 20 * sx, by1 - 20 * sx), int(40 * sx), fill=(52, 52, 60, 255))
    # driver area (front = right)
    d.rounded_rectangle((bx1 + off - 150 * sx, by0 + 40 * sx, bx1 + off - 40 * sx, by0 + 150 * sx), 10, fill=(90, 90, 100, 255))
    img.alpha_composite(L)
    text(img, (bx1 + off - 95 * sx, by0 + 175 * sx), "ड्राइवर", max(16, int(24 * sx)), anchor="mm", alpha=p, bold=False)
    text(img, ((bx0 + bx1) / 2 + off, by0 - 34), "UP Roadways · 50 सीटें", int(40 * max(sx, 0.7)), anchor="mm", alpha=p)
    # seats: 10 columns along length, 5 rows (2 | aisle | 3)
    cols, rows = 10, 5
    sw, sh_ = 120 * sx, 62 * sx
    gx0 = bx0 + 70 * sx; gy = [by0 + 50 * sx, by0 + 120 * sx, by0 + 230 * sx, by0 + 300 * sx, by0 + 370 * sx]
    seats = []
    for c in range(cols):
        for r in range(rows):
            x = gx0 + c * 132 * sx + off; y = gy[r]
            seats.append((c, r, x, y))
    # who sits where
    allw = P(gt, T.get("all", 999), 2.2)       # "50 out of 50 can be women"
    fill_back = clamp((gt - T.get("fillback", 999)) / 1.5)
    front_men = clamp((gt - T.get("men", 999)) / 1.5)
    L = lay(img); d = ImageDraw.Draw(L)
    n_back = 0
    for k, (c, r, x, y) in enumerate(seats):
        reserved = c < 2
        base = (236, 72, 153) if reserved else (225, 225, 230)
        d.rounded_rectangle((x, y, x + sw, y + sh_), int(10 * sx), fill=base + (int(255 * p),))
        occ = None
        if allw > 0 and (k / 50) < allw: occ = PINK
        elif reserved:
            if (k / 10) < fill_back: occ = PINK
        else:
            if ((k - 10) / 40) < front_men: occ = (80, 120, 220)
        if occ:
            person(d, x + sw / 2, y + sh_ / 2 + 4 * sx, 0.78 * sx, occ if occ != PINK else (190, 30, 110))
    img.alpha_composite(L)
    if p > 0.5 and not sc.get("small") and allw <= 0:
        text(img, (bx0 + off + 140 * sx, by1 + 40), "पीछे की 10 सीटें: महिला आरक्षित", 30, fill=(255, 150, 200), anchor="lm", alpha=p)
    # the first woman: enters at front door (right), tries front seat, sent to back
    if "w1" in T and gt >= T["w1"] and allw <= 0:
        a = clamp((gt - T["w1"]) / 0.4)
        k1 = clamp((gt - T["w1"]) / 1.0)                 # walk to front seat
        k2 = clamp((gt - T.get("back", 999)) / 1.2)      # sent back
        fx, fy = bx1 + off - 160 * sx, by0 + 190 * sx
        tx, ty = gx0 + 9 * 132 * sx + off + sw / 2, by0 + 175 * sx
        bkx, bky = gx0 + 0 * 132 * sx + off + sw / 2, by0 + 175 * sx
        x = fx + (tx - fx) * ease_out(k1); y = fy + (ty - fy) * ease_out(k1)
        x = x + (bkx - x) * ease_out(k2)
        if k2 < 1:
            L = lay(img); person(ImageDraw.Draw(L), x, y, 1.5 * sx * 1.2, (190, 30, 110), int(255 * a)); img.alpha_composite(L)
        if T.get("back", 999) - 0.2 < gt < T.get("back", 999) + 2.4:
            bub = "मैडम, आगे नहीं। आपकी सीट पीछे है।"
            w = tl(bub, 36)
            cx = bx1 - 300 * sx + off; cy = by0 - 110
            card(img, (cx - w / 2 - 30, cy - 42, cx + w / 2 + 30, cy + 42), fill=(255, 255, 255, 240), rad=20)
            text(img, (cx, cy), bub, 36, fill=(20, 20, 20), anchor="mm", shadow=False)
            text(img, (cx + w / 2 + 20, cy + 70), "— Conductor", 26, fill=(220, 220, 220), anchor="rm", bold=False)
    if "full" in T and T["full"] <= gt and allw <= 0:
        q = B(gt, T["full"], 0.4)
        # second woman at the door + "बस फ़ुल है"
        L = lay(img); person(ImageDraw.Draw(L), bx1 + off + 60, by1 - 60, 1.6, (190, 30, 110), 255); img.alpha_composite(L)
        bub = "बस फ़ुल है!"
        cx, cy = bx1 - 250 * sx + off, by0 - 110
        card(img, (cx - 150, cy - 46, cx + 150, cy + 46), fill=(255, 255, 255, int(240 * clamp(q))), rad=20)
        text(img, (cx, cy), bub, 46, fill=RED, anchor="mm", alpha=clamp(q), shadow=False)
    if "front_note" in T and gt >= T["front_note"] and allw <= 0:
        q = P(gt, T["front_note"], 0.4)
        text(img, ((bx0 + bx1) / 2 + off + 160 * sx, by1 + 40), "आगे की सीटें बाद में चढ़े लोगों को", 30, fill=(160, 190, 255), anchor="mm", alpha=q)
    if allw > 0:
        q = P(gt, T["all"] + 0.3, 0.5)
        if "rule" not in T or gt < T["rule"]:
            text(img, ((bx0 + bx1) / 2, by1 + 70), "50 की 50 सवारी भी महिलाएं हो सकती हैं", 48, fill=(255, 160, 210), anchor="mm", alpha=q)
    if "rule" in T and gt >= T["rule"]:
        q = P(gt, T["rule"], 0.5)
        s1 = "आरक्षण = कम से कम की गारंटी,"; s2 = "ज़्यादा से ज़्यादा की हद नहीं"
        card(img, (360, 790, 1560, 945), fill=(12, 12, 16, int(240 * q)), rad=14, border=YEL + (int(255 * q),))
        text(img, (960, 834), s1, 46, anchor="mm", alpha=q)
        text(img, (960, 900), s2, 50, fill=YEL, anchor="mm", alpha=q)

def g_map3(img, gt, sc):
    x0, x1 = 60, 1020
    p = P(gt, 0, 0.5)
    card(img, (x0, 180, x1, 860), fill=(12, 12, 16, int(232 * p)))
    text(img, ((x0 + x1) / 2, 240), "अब बस को परीक्षा से बदलिए", 40, fill=YEL, anchor="mm", alpha=p)
    rows = [("महिला", "SC छात्र"), ("टिकट", "नंबर"), ("Conductor", "आयोग")]
    for i, (a, b) in enumerate(rows):
        q = P(gt, sc["t"][i], 0.4)
        if q <= 0: continue
        y = 370 + i * 140
        card(img, (x0 + 50, y - 50, x0 + 390, y + 50), fill=(60, 60, 70, int(250 * q)), rad=12)
        text(img, (x0 + 220, y), a, 42, anchor="mm", alpha=q)
        L = lay(img); d = ImageDraw.Draw(L); c = YEL + (int(255 * q),)
        d.line((x0 + 420, y, x0 + 500, y), fill=c, width=8); d.polygon([(x0 + 520, y), (x0 + 495, y - 18), (x0 + 495, y + 18)], fill=c)
        img.alpha_composite(L)
        card(img, (x0 + 540, y - 50, x1 - 50, y + 50), fill=RED + (int(250 * q),), rad=12)
        text(img, ((x0 + 540 + x1 - 50) / 2, y), b, 42, anchor="mm", alpha=q, shadow=False)
    q = P(gt, sc.get("t_q", 99), 0.4)
    if q > 0:
        text(img, ((x0 + x1) / 2, 800), "“तुम्हारी सीट पीछे है।”", 44, fill=(255, 150, 150), anchor="mm", alpha=q)

def g_event(img, gt, sc):
    """timeline event card: big date + title + bullets (+ optional image)."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    has_img = "img" in sc
    top = 520 if has_img else 200
    if has_img:
        framed(img, load(sc["img"]), (x0 + 10, 170, x1 - 10, 490), p, label=sc.get("label"), credit=sc.get("credit"), kb=clamp(gt / 10), old=sc.get("old"), focus=sc.get("focus", (0.5, 0.5)))
    hgt = 150 + 82 * len(sc.get("bul", []))
    card(img, (x0, top, x1, top + hgt), fill=(12, 12, 16, int(235 * p)))
    card(img, (x0, top, x0 + 10, top + hgt), fill=RED + (int(255 * p),), rad=3)
    text(img, (x0 + 40, top + 62), sc["date"], 58, fill=YEL, alpha=p)
    text(img, (x0 + 50 + tl(sc["date"], 58) + 20, top + 66), sc.get("title", ""), 38, alpha=p)
    for i, (s, t) in enumerate(sc.get("bul", [])):
        q = P(gt, t, 0.35)
        if q <= 0: continue
        y = top + 150 + i * 82
        col = YEL if s.startswith("!") else WHITE
        s = s.lstrip("!")
        L = lay(img); ImageDraw.Draw(L).polygon([(x0 + 52, y - 11), (x0 + 52, y + 11), (x0 + 70, y)], fill=RED + (int(255 * q),)); img.alpha_composite(L)
        text(img, (x0 + 90 + 20 * (1 - q), y), s, 36, fill=col, alpha=q)

def g_stats(img, gt, sc):
    x0, x1 = 60, 1020
    p = P(gt, 0, 0.5)
    card(img, (x0, 180, x1, 860), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 40, 250), sc["date"], 58, fill=YEL, alpha=p)
    text(img, (x0 + 50 + tl(sc["date"], 58) + 20, 256), sc["title"], 38, alpha=p)
    for i, (num, lab, t) in enumerate(sc["items"]):
        q = P(gt, t, 0.5)
        if q <= 0: continue
        y = 400 + i * 150
        if num.isdigit():
            v = int(int(num) * ease_out(clamp((gt - t) / 1.0)))
            num_s = str(v)
        else: num_s = num
        text(img, (x0 + 60, y), num_s, 80, fill=WHITE, alpha=q)
        text(img, (x0 + 80 + tl(num_s, 80) + 10, y + 6), lab, 38, fill=(200, 200, 208), alpha=q, bold=False)

def g_calendar(img, gt, sc):
    """strip with dates; each lights up at its time with a label."""
    items = sc["items"]   # [(date, label, t)]
    x0, x1 = 60, 1860
    y = sc.get("y", 210)
    p = P(gt, 0, 0.5)
    card(img, (x0, y - 70, x1, y + 120), fill=(12, 12, 16, int(225 * p)))
    n = len(items); w = (x1 - x0 - 60) / n
    L = lay(img); d = ImageDraw.Draw(L)
    d.line((x0 + 40, y + 6, x1 - 40, y + 6), fill=(90, 90, 100, int(255 * p)), width=4)
    img.alpha_composite(L)
    for i, (dt, lab, t) in enumerate(items):
        cx = x0 + 30 + w * (i + 0.5)
        on = gt >= t
        q = P(gt, t, 0.35)
        L = lay(img); d = ImageDraw.Draw(L)
        r = 16 + 8 * q
        d.ellipse((cx - r, y + 6 - r, cx + r, y + 6 + r), fill=(RED if on else (90, 90, 100)) + (int(255 * p),))
        img.alpha_composite(L)
        text(img, (cx, y - 38), dt, 34, fill=YEL if on else (150, 150, 158), anchor="mm", alpha=p)
        if on: text(img, (cx, y + 70), lab, 28, anchor="mm", alpha=q)

def g_big(img, gt, sc):
    """big centered statement lines (full-frame moment, anchor hidden or dimmed)."""
    cx_ = sc.get("x", 960)
    for i, ln in enumerate(sc["lines"]):
        s, t, col, size = ln[:4]
        q = B(gt, t, 0.35) if gt >= t else 0
        if q <= 0: continue
        y = ln[4] if len(ln) > 4 else sc.get("y", 380) + i * (size * 1.5)
        if sc.get("card"):
            w = tl(s, size); a_ = clamp(q)
            card(img, (cx_ - w / 2 - 30, y - size * 0.85, cx_ + w / 2 + 30, y + size * 0.85), fill=(0, 0, 0, int(205 * a_)), rad=10, border=(224, 0, 27, int(255 * a_)), bw=3)
        text(img, (cx_, y), s, size, fill=col, anchor="mm", alpha=clamp(q))

def g_chapter(img, gt, sc):
    """chapter title band (over the anchor shot)."""
    d = sc.get("cdur", 2.4)
    if gt > d + 0.4: return
    p = P(gt, 0, 0.4) * (1 - P(gt, d, 0.4))
    L = lay(img); dr = ImageDraw.Draw(L)
    w = 1920 * ease_out(clamp(gt / 0.45))
    dr.rectangle((0, 400, w, 640), fill=(0, 0, 0, int(200 * p)))
    dr.rectangle((0, 400, w, 406), fill=RED + (int(255 * p),)); dr.rectangle((0, 634, w, 640), fill=RED + (int(255 * p),))
    img.alpha_composite(L)
    text(img, (960, 470), sc.get("num", ""), 34, fill=(200, 200, 205), anchor="mm", alpha=p, bold=False)
    text(img, (960, 548), sc["title"], 78, fill=YEL, anchor="mm", alpha=p)


# ---------------- part 2 scenes ----------------
def g_dalil(img, gt, sc):
    """commission's argument (struck + stamped) -> court's correct order (2 steps)."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    card(img, (x0, 165, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 40, 215), "आयोग की दलील", 34, fill=(175, 175, 182), alpha=p, bold=False)
    for i, (s_, t) in enumerate(sc["arg"]):
        q = P(gt, t, 0.35)
        if q > 0: text(img, (x0 + 40 + 20 * (1 - q), 285 + i * 62), s_, 40, alpha=q)
    sl = P(gt, sc["t_x"], 0.3)
    if sl > 0:
        L = lay(img); ImageDraw.Draw(L).line((x0 + 30, 340, x0 + 30 + (x1 - x0 - 60) * sl, 330), fill=RED + (255,), width=6); img.alpha_composite(L)
    stamp(img, x1 - 170, 250, "ख़ारिज", gt - sc["t_x"], size=44, ang=-10)
    q = P(gt, sc["t_head"], 0.4)
    if q > 0: text(img, (x0 + 40, 480), "High Court: सही तरीका", 38, fill=YEL, alpha=q)
    for i, (s_, t) in enumerate(sc["steps"]):
        q = B(gt, t, 0.4)
        if q <= 0: continue
        y = 590 + i * 150
        card(img, (x0 + 40, y - 56, x1 - 40, y + 56), fill=(GRN if i == 0 else (60, 60, 72)) + (int(235 * clamp(q)),), rad=12)
        text(img, (x0 + 80, y), f"{i + 1}", 54, fill=WHITE, alpha=clamp(q))
        text(img, (x0 + 140 + 30 * (1 - clamp(q)), y), s_, 40, alpha=clamp(q))

def g_twonum(img, gt, sc):
    """5,640 (prelims) + 938 (mains) counters, condition line, red verdict, source."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    card(img, (x0, 160, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, ((x0 + x1) / 2, 215), "PCS-2024 · आरक्षित वर्ग के उम्मीदवार", 36, fill=(190, 190, 198), anchor="mm", alpha=p, bold=False)
    for i, (n, lab, t) in enumerate(sc["nums"]):
        q = P(gt, t, 0.4)
        if q <= 0: continue
        cx = x0 + (x1 - x0) * (0.27 + 0.46 * i)
        v = int(n * ease_out(clamp((gt - t) / 1.2)))
        card(img, (cx - 200, 260, cx + 200, 520), fill=(32, 32, 40, int(240 * q)), rad=14)
        text(img, (cx, 370), f"{v:,}", 120, fill=YEL, anchor="mm", alpha=q)
        text(img, (cx, 470), lab, 40, anchor="mm", alpha=q)
    q = P(gt, sc["t_cond"], 0.4)
    if q > 0:
        text(img, ((x0 + x1) / 2, 600), "नंबर: आख़िरी चुने गए General के बराबर या ज़्यादा", 36, anchor="mm", alpha=q)
    q = P(gt, sc["t_out"], 0.4)
    if q > 0:
        s_ = "फिर भी Open list में नहीं गिना गया"; w = tl(s_, 44); cx = (x0 + x1) / 2
        card(img, (cx - w / 2 - 24, 650, cx - w / 2 - 24 + (w + 48) * q, 730), fill=RED + (255,), rad=8)
        text(img, (cx, 690), s_, 44, anchor="mm", alpha=q, shadow=False)
    q = P(gt, sc["t_src"], 0.4)
    if q > 0:
        stamp(img, (x0 + x1) / 2, 815, "आयोग का अपना आंकड़ा", gt - sc["t_src"], size=40, ang=-3, col=YEL)

def g_strike(img, gt, sc):
    """'X बनाम Y' struck out -> the real framing highlighted."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020); cx = (x0 + x1) / 2
    p = P(gt, 0, 0.5)
    card(img, (x0, 230, x1, 800), fill=(12, 12, 16, int(232 * p)))
    q = B(gt, sc["t_a"], 0.4) if gt >= sc["t_a"] else 0
    if q > 0:
        s_ = sc["a"]; w = tl(s_, 64)
        card(img, (cx - w / 2 - 40, 330, cx + w / 2 + 40, 450), fill=(40, 40, 48, 240), rad=60, border=(130, 130, 140, 255))
        text(img, (cx, 390), s_, 64, anchor="mm", alpha=clamp(q))
        sl = P(gt, sc["t_x"], 0.3)
        if sl > 0:
            L = lay(img); ImageDraw.Draw(L).line((cx - w / 2 - 30, 410, cx - w / 2 - 30 + (w + 60) * sl, 370), fill=RED + (255,), width=12); img.alpha_composite(L)
        if gt > sc["t_x"]: text(img, (cx, 495), sc.get("a_note", ""), 32, fill=(180, 180, 188), anchor="mm", alpha=P(gt, sc["t_x"], 0.4), bold=False)
    q = B(gt, sc["t_b"], 0.45) if gt >= sc["t_b"] else 0
    if q > 0:
        s_ = sc["b"]; w = tl(s_, 60)
        card(img, (cx - w / 2 - 40, 590, cx + w / 2 + 40, 700), fill=RED + (int(255 * clamp(q)),), rad=12)
        text(img, (cx, 645), s_, 60, anchor="mm", alpha=clamp(q), shadow=False)

def g_bars(img, gt, sc):
    """UP reservation shares as horizontal bars."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    card(img, (x0, 165, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 40, 220), sc.get("title", "UP में आरक्षण"), 40, fill=YEL, alpha=p)
    for i, (lab, pct, col, t) in enumerate(sc["rows"]):
        q = P(gt, t, 0.6)
        if q <= 0: continue
        y = 330 + i * 120
        text(img, (x0 + 40, y), lab, 40, alpha=q)
        bw = (x1 - x0 - 380) * pct / 27 * q
        card(img, (x0 + 200, y - 34, x0 + 200 + max(bw, 12), y + 34), fill=col + (255,), rad=8)
        text(img, (x0 + 220 + max(bw, 12), y), f"{int(round(pct * q))}%", 42, alpha=q)
    q = P(gt, sc.get("t_note", 99), 0.4)
    if q > 0:
        s_ = sc["note"]; w = tl(s_, 40)
        card(img, ((x0 + x1) / 2 - w / 2 - 24, 790, (x0 + x1) / 2 + w / 2 + 24, 860), fill=RED + (int(255 * q),), rad=8)
        text(img, ((x0 + x1) / 2, 825), s_, 40, anchor="mm", alpha=q, shadow=False)

def g_qmarks(img, gt, sc):
    """5,640 = SC ? + ST ? + OBC ? -> 'सार्वजनिक नहीं' stamp."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020); cx = (x0 + x1) / 2
    p = P(gt, 0, 0.5)
    card(img, (x0, 165, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (cx, 300), "5,640", 140, fill=YEL, anchor="mm", alpha=p)
    text(img, (cx, 400), "में से कितने?", 40, anchor="mm", alpha=p, bold=False)
    chips = [("SC", (70, 130, 230)), ("ST", (40, 160, 120)), ("OBC", (200, 120, 30))]
    for i, (s_, c) in enumerate(chips):
        q = B(gt, sc["t"][i], 0.4)
        if q <= 0: continue
        bx = cx - 400 + i * 280
        card(img, (bx, 470, bx + 240, 620), fill=c + (255,), rad=20)
        text(img, (bx + 120, 515), s_, 44, anchor="mm", alpha=clamp(q), shadow=False)
        text(img, (bx + 120, 578), "?", 60, anchor="mm", alpha=clamp(q), shadow=False)
    stamp(img, cx, 760, "सार्वजनिक नहीं", gt - sc["t_stamp"], size=58, ang=-6)

def g_claim(img, gt, sc):
    """politician's claim: real photo + number + 'दावा, पुष्टि नहीं'."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    card(img, (x0, 165, x1, 905), fill=(12, 12, 16, int(232 * p)))
    framed(img, load(sc["img"]), (x0 + 40, 205, x0 + 360, 640), p, credit=None, focus=(0.5, 0.3))
    text(img, (x0 + 200, 680), sc["who"], 34, anchor="mm", alpha=p)
    text(img, (x0 + 200, 720), sc["credit"], 20, fill=(160, 160, 168), anchor="mm", alpha=p, bold=False)
    text(img, (x0 + 410, 250), sc["head"], 38, fill=(190, 190, 198), alpha=p, bold=False)
    q = P(gt, sc["t_num"], 0.4)
    if q > 0:
        v = int(sc["n"] * ease_out(clamp((gt - sc["t_num"]) / 1.2)))
        s_ = f"{v:,}" if v < 100000 else f"{v // 100000},{(v % 100000) // 1000:02d},{v % 1000:03d}"
        text(img, (x0 + 410, 380), s_, 110, fill=YEL, alpha=q)
        text(img, (x0 + 410, 480), sc["lab"], 40, alpha=q)
    stamp(img, x0 + 640, 620, "दावा", gt - sc["t_num"] - 0.6, size=50, ang=-8, col=YEL)
    q = P(gt, sc["t_note"], 0.4)
    if q > 0:
        s_ = sc["note"]; w = tl(s_, 36)
        card(img, (x0 + 40, 780, x0 + 40 + (w + 48) * q, 850), fill=RED + (255,), rad=8)
        text(img, (x0 + 64, 815), s_, 36, alpha=q, shadow=False)

# ---------------- part 3/4 scenes ----------------
def g_scale(img, gt, sc):
    """तराज़ू: left vs right pans, then a 'common principle' strip."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020); cx = (x0 + x1) / 2
    p = P(gt, 0, 0.5)
    card(img, (x0, 165, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (cx, 215), sc.get("title", "फ़ैसले आमने-सामने"), 40, fill=YEL, anchor="mm", alpha=p)
    tilt = 24 * P(gt, sc.get("t_tilt", 99), 0.8)
    L = lay(img); d = ImageDraw.Draw(L); c = (200, 200, 210, int(255 * p))
    d.line((cx, 270, cx, 330), fill=c, width=6)
    d.polygon([(cx - 26, 268), (cx + 26, 268), (cx, 250)], fill=c)
    d.line((cx - 330, 330 + tilt, cx + 330, 330 - tilt), fill=c, width=6)
    img.alpha_composite(L)
    for side, (head, lines, t) in zip((-1, 1), sc["pans"]):
        q = B(gt, t, 0.45)
        if q <= 0: continue
        px = cx + side * 220; py = 330 - side * tilt
        L = lay(img); d = ImageDraw.Draw(L)
        d.line((px - 150 * side, py, px, py + 70), fill=c, width=3); d.line((px + 50 * side, py, px, py + 70), fill=c, width=3)
        img.alpha_composite(L)
        col = (70, 130, 230) if side < 0 else (200, 120, 30)
        card(img, (px - 205, py + 70, px + 205, py + 330), fill=(28, 28, 36, int(245 * clamp(q))), rad=14, border=col + (255,), bw=3)
        text(img, (px, py + 112), head, 34, fill=col, anchor="mm", alpha=clamp(q))
        for i, s_ in enumerate(lines):
            sz = 30 if tl(s_, 30) < 380 else int(30 * 380 / tl(s_, 30))
            text(img, (px, py + 168 + i * 48), s_, sz, anchor="mm", alpha=clamp(q))
    q = P(gt, sc.get("t_common", 99), 0.45)
    if q > 0:
        s_ = sc["common"]; w = tl(s_, 36)
        card(img, (cx - w / 2 - 26, 790, cx - w / 2 - 26 + (w + 52) * q, 860), fill=GRN + (255,), rad=8)
        text(img, (cx, 825), s_, 36, anchor="mm", alpha=q, shadow=False)

def g_photoquote(img, gt, sc):
    """file photo (real, credited) + quote lines."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    card(img, (x0, 165, x1, 905), fill=(12, 12, 16, int(232 * p)))
    framed(img, load(sc["img"]), (x0 + 40, 205, x0 + 330, 600), p, focus=sc.get("focus", (0.5, 0.3)))
    text(img, (x0 + 185, 640), sc["who"], 32, anchor="mm", alpha=p)
    text(img, (x0 + 185, 676), sc["credit"], 19, fill=(160, 160, 168), anchor="mm", alpha=p, bold=False)
    text(img, (x0 + 185, 712), "फ़ाइल फोटो", 22, fill=YEL, anchor="mm", alpha=p, bold=False)
    for i, (s_, t, st) in enumerate(sc["lines"]):
        q = P(gt, t, 0.35)
        if q <= 0: continue
        y = 260 + i * 92
        size = 44 if tl(s_, 44) < x1 - x0 - 420 else int(44 * (x1 - x0 - 420) / tl(s_, 44))
        if st == "r":
            w = tl(s_, size); card(img, (x0 + 370, y - 40, x0 + 370 + (w + 30) * P(gt, t + 0.2, 0.4), y + 40), fill=RED + (255,), rad=6)
        text(img, (x0 + 385 + 20 * (1 - q), y), s_, size, fill=YEL if st == "y" else WHITE, alpha=q)

def g_shot(img, gt, sc):
    """news headline screenshot in a frame + caption line."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    im_ = load(sc["img"]); bh = min(450, int((x1 - x0 - 20) * im_.height / im_.width))
    framed(img, im_, (x0 + 10, 190, x1 - 10, 190 + bh), p, label=sc.get("label"), credit=sc.get("credit"), kb=0.0, focus=sc.get("focus", (0.5, 0.3)))
    q = P(gt, sc.get("t_line", 0.6), 0.4)
    if q > 0:
        ty = 190 + bh + 50
        card(img, (x0, ty, x1, ty + 90 * len(sc["lines"]) + 30), fill=(12, 12, 16, int(235 * q)))
        for i, (s_, col) in enumerate(sc["lines"]):
            size = 40 if tl(s_, 40) < x1 - x0 - 80 else int(40 * (x1 - x0 - 80) / tl(s_, 40))
            text(img, (x0 + 40, ty + 60 + i * 90), s_, size, fill=col, alpha=q)

def g_points(img, gt, sc):
    """numbered solution points (big number + text), each lights up at its time."""
    x0, x1 = sc.get("x", 60), sc.get("x1", 1020)
    p = P(gt, 0, 0.5)
    card(img, (x0, 160, x1, 905), fill=(12, 12, 16, int(232 * p)))
    text(img, (x0 + 40, 215), sc.get("title", "समाधान"), 42, fill=YEL, alpha=p)
    n = len(sc["items"]); gap = min(160, 640 / n)
    for i, (s_, t) in enumerate(sc["items"]):
        q = B(gt, t, 0.4) if gt >= t else 0
        if q <= 0: continue
        on = i == max((k for k, (_, tt) in enumerate(sc["items"]) if gt >= tt), default=-1)
        y = 320 + i * gap
        card(img, (x0 + 40, y - gap / 2 + 10, x1 - 40, y + gap / 2 - 10), fill=((60, 40, 10) if on else (32, 32, 40)) + (int(245 * clamp(q)),), rad=12,
             border=(YEL + (255,)) if on else None, bw=2)
        text(img, (x0 + 90, y), str(i + 1), 56, fill=YEL, anchor="mm", alpha=clamp(q))
        sz = 36 if tl(s_, 36) < x1 - x0 - 200 else int(36 * (x1 - x0 - 200) / tl(s_, 36))
        text(img, (x0 + 140, y), s_, sz, alpha=clamp(q))

def g_none(img, gt, sc): pass

G = {k[2:]: v for k, v in globals().items() if k.startswith("g_")}
