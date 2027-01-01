"""Extra card kinds for the Chinakuri episode: letter, timeline, mine, meter, chairs, quote."""
import math, random

def init(g):
    globals().update({k: g[k] for k in ("mtext", "tw", "wrap", "ease", "YEL", "RED", "WHITE", "INK", "W", "H",
                                        "Image", "ImageDraw", "ImageFilter")})

PAPER, PINK = (238, 226, 196), (60, 46, 30)

def letter(img, d, c, lt, dur, box, top, rev, full):
    """old paper evidence: source on top, our summary lines, one line marked yellow, optional stamp."""
    x0, y0, x1, y1 = box
    pw, ph = (1400, 780) if full else (820, 620)
    a = ease(lt / 0.5)
    L = Image.new("RGBA", (pw + 80, ph + 80), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rectangle((40, 48, pw + 40, ph + 48), fill=(0, 0, 0, 120))
    L = L.filter(ImageFilter.GaussianBlur(14)); ld = ImageDraw.Draw(L)
    ld.rectangle((30, 30, pw + 30, ph + 30), fill=PAPER + (255,))
    rnd = random.Random(7)
    for _ in range(260):                                  # paper grain
        px, py = rnd.randint(30, pw + 30), rnd.randint(30, ph + 30)
        ld.point((px, py), fill=(200, 186, 150, 255))
    ld.rectangle((30, 30, pw + 30, 112), fill=(60, 46, 30, 255))
    mtext(ld, (70, 72), c.get("src", ""), 36, (250, 240, 215))
    if c.get("date"): mtext(ld, (pw - 10, 72), c["date"], 34, YEL, "rm")
    y = 180
    for i, ln in enumerate(c.get("lines", [])):
        ai = ease((lt - 0.5 - i * 0.55) / 0.4)
        if ai <= 0: break
        n = 56 if full else 40
        for j, l2 in enumerate(wrap(ln, n, pw - 120)):
            if i == c.get("hi") and lt > 0.5 + i * 0.55 + 0.4:
                ww = tw(l2, n)
                ld.rectangle((66, y - 30, 66 + ww + 14, y + 30), fill=(255, 214, 40, 230))
            mtext(ld, (72, y), l2, n, PINK)
            y += int(n * 1.5)
        y += 16
    if c.get("stamp") and lt > c.get("stamp_t", dur * 0.6):
        st = c["stamp"]; sw = tw(st, 46) + 60
        S_ = Image.new("RGBA", (int(sw) + 20, 110), (0, 0, 0, 0)); sd = ImageDraw.Draw(S_)
        sd.rounded_rectangle((6, 6, sw, 100), 14, outline=(200, 30, 40), width=8)
        mtext(sd, (sw / 2 + 3, 54), st, 46, (200, 30, 40), "mm")
        S_ = S_.rotate(-9, expand=True, resample=Image.BICUBIC)
        L.alpha_composite(S_, (int(pw - S_.width + 10), int(ph - S_.height + 10)))
    L = L.rotate(c.get("rot", 1.5), expand=True, resample=Image.BICUBIC)
    L2 = L.resize((int(L.width * (0.92 + 0.08 * a)), int(L.height * (0.92 + 0.08 * a))), Image.BILINEAR)
    L2.putalpha(L2.getchannel("A").point(lambda v: int(v * a)))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + (30 if not full else 10)
    img.alpha_composite(L2, (int(cx - L2.width / 2), int(cy - L2.height / 2)))

def timeline(img, d, c, lt, dur, box, top, rev, full):
    x0, y0, x1, y1 = box
    items = c["items"]; n = len(items)
    ly = (y0 + y1) / 2 + 40
    xa, xb = x0 + 260, x1 - 260
    prog = 0
    for i in range(n):
        if lt >= rev[i]: prog = i
    span = ease((lt - rev[0]) / 0.6)
    xe = xa + (xb - xa) * (prog / max(1, n - 1)) * span if n > 1 else xa
    d.line([(xa, ly), (xb, ly)], fill=(90, 90, 100), width=6)
    d.line([(xa, ly), (xe, ly)], fill=YEL, width=8)
    for i, it in enumerate(items):
        date, txt = it[0], it[1]; hi = len(it) > 2 and it[2]
        a = ease((lt - rev[i]) / 0.45)
        if a <= 0: continue
        x = xa + (xb - xa) * i / max(1, n - 1)
        r = 22 + 6 * a
        d.ellipse((x - r, ly - r, x + r, ly + r), fill=RED if hi else YEL, outline=WHITE, width=4)
        up = i % 2 == 0
        dy = int((1 - a) * 30) * (-1 if up else 1)
        mtext(d, (x, ly + (-70 if up else 74) + dy), date, 48, YEL if not hi else (255, 110, 110), "mm", disp=True)
        fs = 40; maxw = (xb - xa) / max(1, n - 1) * 0.92
        lines = wrap(txt, fs, min(560, maxw))
        for j, l2 in enumerate(lines):
            yy = (ly - 130 - (len(lines) - 1 - j) * 54) if up else (ly + 136 + j * 54)
            mtext(d, (x, yy + dy), l2, fs, WHITE, "mm")
    if c.get("foot") and lt > c.get("foot_t", dur * 0.7):
        mtext(d, ((x0 + x1) / 2, y1 - 60), c["foot"], 44, YEL, "mm")

def mine(img, d, c, lt, dur, box, top, rev, full):
    """cut-away diagram (सांकेतिक): surface, shaft, levels, methane cloud, optional blast and CO."""
    x0, y0, x1, y1 = box
    gy = y0 + 230
    d.rectangle((x0 + 40, gy, x1 - 40, y1 - 40), fill=(34, 26, 22))
    for k in range(6):                                    # strata
        yy = gy + 60 + k * 100
        d.line([(x0 + 40, yy), (x1 - 40, yy + 14 * math.sin(k))], fill=(52, 40, 32), width=3)
    d.rectangle((x0 + 40, gy - 8, x1 - 40, gy), fill=(90, 120, 70))
    sx = x0 + 330
    d.line([(sx - 80, gy), (sx, gy - 150), (sx + 80, gy)], fill=(160, 160, 170), width=8)
    d.ellipse((sx - 26, gy - 176, sx + 26, gy - 124), outline=(160, 160, 170), width=7)
    d.rectangle((sx - 18, gy, sx + 18, y1 - 80), fill=(12, 10, 10))
    levels = c.get("levels", [("Level 3", 0.25), ("Level 9", 0.55), ("Level 13", 0.85)])
    for name, f in levels:
        yy = gy + (y1 - 80 - gy) * f
        d.rectangle((sx, yy - 14, x1 - 160, yy + 14), fill=(12, 10, 10))
        mtext(d, (x1 - 150, yy), name, 32, (200, 200, 210))
    mtext(d, (x0 + 70, gy - 40), c.get("label", "ज़मीन की सतह"), 32, (190, 210, 170))
    mtext(d, (x1 - 60, y0 + 40), "सांकेतिक", 30, (170, 170, 180), "rm")
    yb = gy + (y1 - 80 - gy) * levels[-1][1]
    if c.get("gas"):
        g = ease((lt - c["gas"]) / 2.5)
        rnd = random.Random(3)
        for k in range(int(70 * g)):
            px = rnd.uniform(sx + 60, x1 - 200); py = yb + rnd.uniform(-60, 10) - 8 * math.sin(lt * 2 + k)
            r_ = rnd.uniform(6, 16)
            d.ellipse((px - r_, py - r_, px + r_, py + r_), fill=(150, 200, 90))
        if g > 0.3: mtext(d, (sx + 120, yb - 110), "methane जमा", 40, (170, 230, 110))
    if c.get("blast") is not None and lt > c["blast"]:
        u = lt - c["blast"]; cx = (sx + x1 - 200) / 2
        r_ = 40 + 380 * ease(u / 0.6)
        al = max(0, 1 - u / 1.6)
        if al > 0:
            L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
            ld.ellipse((cx - r_, yb - r_ * 0.45, cx + r_, yb + r_ * 0.45), fill=(255, 150, 30, int(200 * al)))
            ld.ellipse((cx - r_ * 0.5, yb - r_ * 0.22, cx + r_ * 0.5, yb + r_ * 0.22), fill=(255, 240, 160, int(230 * al)))
            img.alpha_composite(L.filter(ImageFilter.GaussianBlur(10)))
        mtext(ImageDraw.Draw(img), (cx, yb + 80), c.get("blast_txt", "चिंगारी = blasting"), 44, YEL, "mm", stroke=4, sc=INK)
    if c.get("co") is not None and lt > c["co"]:
        a = ease((lt - c["co"]) / 1.5)
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.rectangle((sx + 20, gy + 40, x1 - 160, yb + 40), fill=(120, 120, 130, int(110 * a)))
        img.alpha_composite(L.filter(ImageFilter.GaussianBlur(20)))
        mtext(ImageDraw.Draw(img), ((sx + x1) / 2, gy + 120), "ज़हरीली carbon monoxide", 46, WHITE, "mm", stroke=4, sc=INK)
    if c.get("head"):
        mtext(ImageDraw.Draw(img), (x0 + 60, y0 + 70), c["head"], 64, YEL, disp=True)

def meter(img, d, c, lt, dur, box, top, rev, full):
    x0, y0, x1, y1 = box
    xa, xb = x0 + 140, x1 - 140; ly = (y0 + y1) / 2 + 60; mx = 20
    X = lambda v: xa + (xb - xa) * v / mx
    d.rounded_rectangle((xa, ly - 40, xb, ly + 40), 20, fill=(50, 54, 70))
    a = ease((lt - 0.8) / 0.8)
    if a > 0:
        d.rounded_rectangle((X(5), ly - 40, X(5) + (X(15) - X(5)) * a, ly + 40), 20, fill=(220, 50, 50))
    for v in range(0, 21, 5):
        d.line([(X(v), ly + 50), (X(v), ly + 74)], fill=WHITE, width=4)
        mtext(d, (X(v), ly + 110), f"{v}%", 40, WHITE, "mm")
    if a >= 1:
        mtext(d, ((X(5) + X(15)) / 2, ly - 90), "धमाके का दायरा: 5–15%", 54, (255, 120, 120), "mm", disp=True)
    v = min(10, 10 * ease((lt - 1.8) / 1.5))
    if lt > 1.8:
        d.polygon([(X(v), ly - 50), (X(v) - 20, ly - 86), (X(v) + 20, ly - 86)], fill=YEL)
    mtext(d, (x0 + 60, y0 + 80), c.get("head", "Methane: न रंग, न गंध"), 70, YEL, disp=True)
    if c.get("foot") and lt > 3:
        mtext(d, ((x0 + x1) / 2, y1 - 80), c["foot"], 44, WHITE, "mm")

def chairs(img, d, c, lt, dur, box, top, rev, full):
    x0, y0, x1, y1 = box
    tot, empty = c.get("total", 269), c.get("empty", 87)
    cols = 30; rows = math.ceil(tot / cols); sz = 34; gap = 10
    gw = cols * (sz + gap); gx = (x0 + x1) / 2 - gw / 2; gy = y0 + 250
    rnd = random.Random(5); idx = list(range(tot)); rnd.shuffle(idx); emp = set(idx[:empty])
    for i in range(tot):
        a = (lt - 0.3 - i * 0.004) > 0
        if not a: break
        r, k = divmod(i, cols); x = gx + k * (sz + gap); y = gy + r * (sz + gap)
        if i in emp and lt > 2.6:
            d.rounded_rectangle((x, y, x + sz, y + sz), 6, outline=(230, 60, 60), width=3)
        else:
            d.rounded_rectangle((x, y, x + sz, y + sz), 6, fill=(120, 170, 255))
    mtext(d, (x0 + 60, y0 + 80), c.get("head", "DGMS: जाँच अफ़सरों के पद"), 66, YEL, disp=True)
    if lt > 1.5: mtext(d, (x0 + 60, y1 - 130), f"कुल पद: {tot}", 52, (120, 170, 255))
    if lt > 2.8: mtext(d, (x0 + 520, y1 - 130), f"ख़ाली: {empty}", 52, (255, 100, 100))
    if lt > 4.0: mtext(d, (x1 - 60, y1 - 130), "हर 3 में से 1 कुर्सी ख़ाली", 52, YEL, "rm")
    mtext(d, (x0 + 60, y1 - 50), c.get("src", ""), 26, (170, 175, 195))

def quote(img, d, c, lt, dur, box, top, rev, full):
    x0, y0, x1, y1 = box
    items = c["items"]; k = len(items); cw = (x1 - x0 - 120 - 40 * (k - 1)) / k
    for i, (who, role, date, txt) in enumerate(items):
        a = ease((lt - rev[i]) / 0.45)
        if a <= 0: continue
        bx = x0 + 60 + i * (cw + 40); by = y0 + 120 + int((1 - a) * 40)
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.rounded_rectangle((bx, by, bx + cw, y1 - 80), 24, fill=(26, 30, 48, int(240 * a)), outline=(255, 255, 255, 50), width=2)
        img.alpha_composite(L); dd = ImageDraw.Draw(img)
        mtext(dd, (bx + 40, by + 70), who, 52, YEL, disp=True)
        mtext(dd, (bx + 40, by + 130), role + " · " + date, 30, (170, 178, 200))
        mtext(dd, (bx + 30, by + 230), "“", 120, (255, 255, 255, 120))
        for j, l2 in enumerate(wrap(txt, 42, cw - 110)):
            mtext(dd, (bx + 80, by + 250 + j * 60), l2, 42, WHITE)
    if c.get("foot"): mtext(ImageDraw.Draw(img), ((x0 + x1) / 2, y1 - 36), c["foot"], 26, (170, 175, 195), "mm")

EXTRA = {"letter": letter, "timeline": timeline, "mine": mine, "meter": meter, "chairs": chairs, "quote": quote}
