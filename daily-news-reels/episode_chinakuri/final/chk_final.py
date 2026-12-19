"""Delimitation UP final compositor.
python3 final.py video <worker> <nworkers>  -> part_<w>.mp4 (silent)
python3 final.py still <t> out.jpg
Timeline = rough_edit_v2.mp4 (speed-edited green-screen anchor + clean voice) + shots.py plan."""
import sys, os, json, subprocess as sp, numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from keyer import key
from shots import build_shots
from tmap import MAIN_END as _ME
W, H, FPS = 1920, 1080, 30
S = os.path.dirname(HERE)
ANCHOR = os.environ.get("ANCHOR", "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/chk_raw/rough_v3.mp4")
BR = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/"
DEV = S + "/fonts/Mukta.ttf"
DISP = S + "/fonts/Khand.ttf"
DEVR = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
LAT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
YEL, RED, WHITE, INK = (255, 210, 31), (230, 30, 45), (255, 255, 255), (10, 14, 26)

MAIN_END = _ME; END_DUR = 6.0; TOTAL = MAIN_END + END_DUR
SHOTS = build_shots(MAIN_END)

_fc = {}
def font(n, lat=False, reg=False, disp=False):
    k = (n, lat, reg, disp)
    if k not in _fc: _fc[k] = ImageFont.truetype(SYM if lat == 2 else LAT if lat else (DISP if disp else DEVR if reg else DEV), n, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
def runs(s):
    out = []
    for ch in s:
        if ch == "→": lat = 2
        elif "ऀ" <= ch <= "ॿ": lat = False
        elif (ch.isascii() and ch.isalpha()) or ch in "·→×%": lat = True
        else: lat = out[-1][1] if out else False
        if out and out[-1][1] == lat: out[-1][0] += ch
        else: out.append([ch, lat])
    return out
_dm = ImageDraw.Draw(Image.new("L", (1, 1)))
def _f(n, lat, reg, disp):
    # display (Khand) text: Latin/numbers in Inter at ~0.8 size so x-heights match the condensed Devanagari
    return font(int(n * 0.78) if (disp and lat) else n, lat, reg and not lat, disp and not lat)
def tw(s, n, reg=False, disp=False): return sum(_dm.textlength(t, font=_f(n, lat, reg, disp)) for t, lat in runs(s))
def mtext(d, xy, s, n, fill, anchor="lm", stroke=0, sc=(0, 0, 0), reg=False, disp=False):
    x0 = xy[0] - (tw(s, n, reg, disp) / 2 if anchor[0] == "m" else tw(s, n, reg, disp) if anchor[0] == "r" else 0)
    for t, lat in runs(s):
        f = _f(n, lat, reg, disp)
        d.text((x0, xy[1]), t, font=f, fill=fill, anchor="l" + anchor[1], stroke_width=stroke, stroke_fill=sc)
        x0 += d.textlength(t, font=f)
def wrap(s, n, maxw, disp=False):
    ws, lines, cur = s.split(), [], ""
    for w in ws:
        t = (cur + " " + w).strip()
        if tw(t, n, disp=disp) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
ease = lambda x: 1 - (1 - max(0, min(1, x))) ** 3

BG = Image.open(HERE + "/bg.png").convert("RGB")
BGP0 = Image.open(HERE + "/bg_plain.png").convert("RGB")
_y, _x = np.mgrid[0:H, 0:W]
SPOT = np.exp(-(((_x - W * 0.5) / 520) ** 2 + ((_y - H * 0.48) / 430) ** 2))[..., None]
BGA = np.clip(np.asarray(BG, np.float32) + SPOT * np.array([30, 38, 60]), 0, 255).astype(np.uint8)
SPOT_L = np.exp(-(((_x - W * 0.27) / 470) ** 2 + ((_y - H * 0.52) / 420) ** 2))[..., None]
BGL = np.clip(np.asarray(BG, np.float32) + SPOT_L * np.array([30, 38, 60]), 0, 255).astype(np.uint8)
SPOT_C = np.exp(-(((_x - W * 0.5) / 800) ** 2 + ((_y - H * 0.45) / 520) ** 2))[..., None]
BGP = np.clip(np.asarray(BGP0, np.float32) + SPOT_C * np.array([16, 22, 40]), 0, 255).astype(np.uint8)
LOGO = Image.open(BR + "logo.png").convert("RGBA").resize((92, 92), Image.LANCZOS)

# ---------- assets ----------
class Reader:
    def __init__(self, path, start, filt):
        self.p = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", path, "-vf", filt + f",fps={FPS}",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
        self.last = None
    def read(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return self.last
    def close(self):
        try: self.p.kill()
        except Exception: pass
FILL = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
_img = {}
def still(path):
    if path not in _img: _img[path] = Image.open(path).convert("RGB")
    return _img[path]

# ---------- drawing helpers ----------
def panel(img, box, alpha=252, accent=True):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 10, y0 + 14, x1 + 10, y1 + 14), 26, fill=(0, 0, 0, 120))
    L = L.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(L)
    d.rounded_rectangle(box, 26, fill=(12, 16, 30, alpha), outline=(255, 255, 255, 40), width=2)
    if accent: d.rounded_rectangle((x0, y0, x0 + 12, y1), 6, fill=RED + (255,))
    img.alpha_composite(L)

def card(img, c, lt, dur, box, full=False):
    """generic animated card. c: {kind,title,items,...}; lt = local time in shot. full=True: full-screen graphic (no panel)."""
    if full:
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle(box, 30, fill=(8, 12, 24, 120), outline=(255, 255, 255, 22), width=2)
        img.alpha_composite(L)
    else:
        panel(img, box)
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box; cw = x1 - x0
    title = c.get("title", ""); ey = c.get("eyebrow")
    if ey:
        mtext(d, (x0 + 60, y0 + 56), ey, 32 if full else 26, (150, 160, 190))
    if title:
        n = 100 if full else 60
        while tw(title, n, disp=True) > cw - 110 and n > 34: n -= 2
        ty = y0 + ((140 if full else 112) if ey else (90 if full else 70))
        mtext(d, (x0 + 58, ty), title, n, YEL, disp=True)
        d.rectangle((x0 + 60, ty + n * 0.55, x0 + 60 + min(cw - 120, 160), ty + n * 0.55 + 6), fill=RED)
        y0 = ty - 64
    items = c.get("items", []); rev = c.get("reveal") or [dur * (i + 0.3) / max(1, len(items)) for i in range(len(items))]
    kind = c.get("kind", "list")
    top = y0 + (140 if title else 60) + (50 if full and title else 0)
    if kind in ("list", "check", "flow"):
        n = c.get("size", 50); gap = c.get("gap", 96)
        for i, it in enumerate(items):
            a = ease((lt - rev[i]) / 0.4)
            if a <= 0: continue
            y = top + 40 + i * gap; dx = int((1 - a) * 60)
            if kind == "check":
                d.rounded_rectangle((x0 + 50 + dx, y - 26, x0 + 102 + dx, y + 26), 10, outline=YEL, width=5)
                if lt - rev[i] > 0.35: d.line([(x0 + 60 + dx, y), (x0 + 74 + dx, y + 14), (x0 + 96 + dx, y - 16)], fill=(90, 230, 120), width=8)
                mtext(d, (x0 + 130 + dx, y), it, n, WHITE)
            elif kind == "flow":
                r = 28; cx = x0 + 78 + dx
                d.ellipse((cx - r, y - r, cx + r, y + r), fill=RED); mtext(d, (cx, y + 2), str(i + 1), 34, WHITE, "mm")
                if i: d.line([(cx, y - gap + r), (cx, y - r)], fill=(255, 255, 255, 120), width=4)
                mtext(d, (x0 + 130 + dx, y), it, n, WHITE if i < len(items) - 1 or not c.get("last_hi") else YEL)
            else:
                d.ellipse((x0 + 60 + dx, y - 9, x0 + 78 + dx, y + 9), fill=RED)
                mtext(d, (x0 + 100 + dx, y), it, n, WHITE)
    elif kind == "big":
        n = c.get("size", 88); gap = c.get("gap", 140)
        for i, it in enumerate(items):
            a = ease((lt - rev[i]) / 0.45)
            if a <= 0: continue
            y = top + 70 + i * gap
            col = YEL if (c.get("hi") and i in c["hi"]) else WHITE
            ni = n
            while tw(it, ni) > cw - 100 and ni > 30: ni -= 4
            mtext(d, ((x0 + x1) / 2, y + int((1 - a) * 40)), it, ni, col, "mm", stroke=4, sc=INK)
        if c.get("stamp") and lt > rev[-1] + 0.4:
            st = c["stamp"]; sw = tw(st, 40) + 50
            L = Image.new("RGBA", (int(sw) + 20, 90), (0, 0, 0, 0)); sd = ImageDraw.Draw(L)
            sd.rounded_rectangle((6, 6, sw, 80), 12, outline=YEL, width=6); mtext(sd, (sw / 2 + 3, 44), st, 40, YEL, "mm")
            L = L.rotate(8, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(L, (int(x1 - L.width - 40), int(y1 - L.height - 30)))
    elif kind == "ba":
        k = len(items); cols = k if k <= 3 else 2; rows = (k + cols - 1) // cols
        gx, gy = 34, 34; tx0 = x0 + 60; tw_ = (cw - 120 - gx * (cols - 1)) / cols
        avail = (y1 - 60) - (top + 40); th = min(380, (avail - gy * (rows - 1)) / rows)
        top = top + (avail - (th * rows + gy * (rows - 1))) / 2 - 10
        for i, (lab, bf, af) in enumerate(items):
            a = ease((lt - rev[i]) / 0.45)
            if a <= 0: continue
            r_, c_ = divmod(i, cols); bx = tx0 + c_ * (tw_ + gx); by = top + 40 + r_ * (th + gy) + int((1 - a) * 40)
            L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
            ld.rounded_rectangle((bx, by, bx + tw_, by + th), 22, fill=(26, 32, 56, int(235 * a)), outline=(255, 255, 255, int(40 * a)), width=2)
            ld.rectangle((bx, by + 24, bx + 6, by + th - 24), fill=YEL + (int(255 * a),))
            img.alpha_composite(L); d = ImageDraw.Draw(img)
            mtext(d, (bx + 40, by + 62), lab, 46, (185, 192, 215))
            big = int(min(170, th * 0.45)); yb = by + th * 0.62
            def need(b_): return (tw(bf, int(b_ * 0.62)) + 44 + tw("→", int(b_ * 0.55)) if bf else 0) + tw(af, b_) + 80
            while need(big) > tw_ and big > 40: big -= 4
            if bf:
                mtext(d, (bx + 36, yb), bf, int(big * 0.62), (150, 158, 185))
                xx = bx + 36 + tw(bf, int(big * 0.62)) + 22
                mtext(d, (xx, yb), "→", int(big * 0.55), (150, 158, 185)); xx += tw("→", int(big * 0.55)) + 22
            else:
                xx = bx + 36
            mtext(d, (xx, yb), af, big, YEL if i in c.get("hi", range(9)) else WHITE)
        if c.get("stamp") and lt > rev[-1] + 0.6:
            st = c["stamp"]; sw = tw(st, 40) + 50
            L = Image.new("RGBA", (int(sw) + 20, 90), (0, 0, 0, 0)); sd = ImageDraw.Draw(L)
            sd.rounded_rectangle((6, 6, sw, 80), 12, outline=RED, width=6); mtext(sd, (sw / 2 + 3, 44), st, 40, (255, 90, 90), "mm")
            L = L.rotate(8, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(L, (int(x1 - L.width - 50), int(box[1] + 40)))
    elif kind == "map":
        src = still(c["src"]); ks = c["keys"]
        if not hasattr(card, "_mapbg"):
            card._mapbg = {}
        if c["src"] not in card._mapbg:
            im = Image.open(c["src"]).convert("RGBA"); bgm = Image.new("RGBA", im.size, (250, 247, 235, 255)); bgm.alpha_composite(im); card._mapbg[c["src"]] = bgm.convert("RGB")
        M = card._mapbg[c["src"]]
        bx0, by0, bx1, by1 = x0 + 40, top + 10, x1 - 40, y1 - 70; bw_, bh_ = int(bx1 - bx0), int(by1 - by0)
        k = 0
        while k + 1 < len(ks) - 1 and lt > ks[k + 1][0]: k += 1
        (ta, xa, ya, wa), (tb, xb, yb, wb) = ks[k], ks[min(k + 1, len(ks) - 1)]
        u = ease((lt - ta) / max(0.01, tb - ta)) if lt > ta else 0.0
        if lt >= ks[-1][0]: (xa, ya, wa), u = ks[-1][1:], 0.0
        cx_, cy_, w_ = xa + (xb - xa) * u, ya + (yb - ya) * u, wa * (wb / wa) ** u
        h_ = w_ * bh_ / bw_
        crop = M.crop((int(cx_ - w_ / 2), int(cy_ - h_ / 2), int(cx_ + w_ / 2), int(cy_ + h_ / 2))).resize((bw_, bh_), Image.BICUBIC)
        img.paste(crop, (int(bx0), int(by0))); d = ImageDraw.Draw(img)
        d.rectangle((bx0, by0, bx1, by1), outline=(255, 255, 255), width=3)
        rx, ry, rt = c["ring"]
        if lt > rt:
            a_ = ease((lt - rt) / 0.4); px = bx0 + (rx - (cx_ - w_ / 2)) / w_ * bw_; py = by0 + (ry - (cy_ - h_ / 2)) / h_ * bh_
            r_ = 70 + 40 * (1 - a_)
            d.ellipse((px - r_, py - r_, px + r_, py + r_), outline=YEL, width=7)
            mtext(d, (px + r_ + 14, py - 10), "Ballia", 64, YEL, stroke=5, sc=INK, disp=True)
        mtext(d, (bx0, by1 + 32), c.get("credit", ""), 22, (170, 175, 195))
    elif kind == "bars":
        vals = [v for _, v in items]; mx = max(vals) * 1.1
        lw = max(tw(lab, 56 if full else 46) for lab, _ in items) + 50
        bx_ = x0 + 50 + lw; bw = (x1 - 200) - bx_
        for i, (lab, v) in enumerate(items):
            a = ease((lt - rev[i]) / 0.7)
            if a <= 0: continue
            y = top + (110 if full else 50) + i * (170 if full else 120)
            mtext(d, (x0 + 50, y), lab, 56 if full else 46, WHITE)
            L = int(bw * v / mx * a)
            col = YEL if c.get("hi") == i else (120, 170, 255)
            bh_ = 44 if full else 30
            d.rounded_rectangle((bx_, y - bh_, bx_ + max(12, L), y + bh_), 10, fill=col)
            mtext(d, (bx_ + 20 + L, y), c.get("fmt", "{}").format(v), 60 if full else 44, WHITE)
    elif kind == "split":
        L_, R_ = c["left"], c["right"]; mid = (x0 + x1) / 2
        d.line([(mid, top), (mid, y1 - 50)], fill=(255, 255, 255, 90), width=3)
        for side, (hd, its, col) in enumerate([L_, R_]):
            bx = x0 + 50 if side == 0 else mid + 40
            a0 = rev[side] if len(rev) > 1 else 0
            if lt < a0: continue
            mtext(d, (bx, top + 30), hd, 60 if full else 46, col, disp=full)
            for i, it in enumerate(its):
                ai = ease((lt - a0 - 0.3 - i * 0.5) / 0.4)
                if ai <= 0: continue
                fs = 48 if full else 36
                for j, ln in enumerate(wrap(it, fs, (x1 - x0) / 2 - 110)):
                    mtext(d, (bx + int((1 - ai) * 30), top + 130 + i * (150 if full else 110) + j * (fs + 12)), ln, fs, WHITE)
        if c.get("foot") and lt > dur * 0.6:
            mtext(d, ((x0 + x1) / 2, y1 - 50), c["foot"], 42 if full else 38, YEL, "mm")
    elif kind in EXTRA:
        EXTRA[kind](img, d, c, lt, dur, box, top, rev, full)
    elif kind == "quiz":
        q = c["q"]; opts = c["opts"]
        qs = 66 if full else 50
        for j, ln in enumerate(wrap(q, qs, cw - 300)): mtext(d, (x0 + 60, top + 50 + j * (qs + 16)), ln, qs, WHITE)
        for i, o in enumerate(opts):
            bx = x0 + 60 + i * (cw - 120) / 3; by = y1 - 230
            hi = c.get("ans") == i and lt > c.get("ans_t", 1e9)
            d.rounded_rectangle((bx, by, bx + (cw - 120) / 3 - 30, by + 110), 18, fill=(40, 140, 70) if hi else (40, 48, 80), outline=YEL if hi else (255, 255, 255, 80), width=4)
            mtext(d, (bx + ((cw - 120) / 3 - 30) / 2, by + 56), o, 56 if full else 46, WHITE, "mm")
        cd0 = c.get("cd")
        if cd0 is not None and cd0 <= lt < cd0 + 3:
            k = 3 - int(lt - cd0); fr = (lt - cd0) % 1
            r = 70 + 20 * (1 - fr)
            cx, cy = x1 - 110, y0 + 110
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=YEL, width=8); mtext(d, (cx, cy + 4), str(k), 90, YEL, "mm")
    return img

from cards_extra import EXTRA, init as _xinit
_xinit(globals())

def bigtext(img, lines, lt):
    d = ImageDraw.Draw(img)
    for i, (s_, col, n) in enumerate(lines):
        a = ease((lt - i * 0.45) / 0.4)
        if a <= 0: continue
        mtext(d, (W / 2, H / 2 - 90 + i * 190 + int((1 - a) * 30)), s_, n, col, "mm", stroke=6, sc=INK, disp=True)

KWC = {"y": (YEL, INK), "w": (WHITE, INK), "r": (RED, WHITE)}
_kwc = {}
def kw_box(txt, st):
    k = (txt, st)
    if k not in _kwc:
        bg, fg = KWC[st]; n = 78
        lines = wrap(txt, n, 470, disp=True)
        while len(lines) > 2 and n > 54: n -= 6; lines = wrap(txt, n, 470, disp=True)
        lh = int(n * 1.02); w = max(tw(l, n, disp=True) for l in lines) + 56; h = lh * len(lines) + 34
        L = Image.new("RGBA", (int(w) + 16, int(h) + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rounded_rectangle((10, 12, w + 10, h + 12), 14, fill=(0, 0, 0, 110))
        L = L.filter(ImageFilter.GaussianBlur(5)); d = ImageDraw.Draw(L)
        d.rounded_rectangle((2, 2, w, h), 14, fill=bg)
        for j, l in enumerate(lines): mtext(d, (28, 2 + 17 + lh * j + lh / 2 + 4), l, n, fg, disp=True)
        _kwc[k] = L
    return _kwc[k]

def keywords(img, kws, t, x=70, y=300):
    for t_on, t_off, txt, st in sorted(kws):
        if not (t_on <= t < t_off): continue
        L = kw_box(txt, st); lt = t - t_on
        sc = 0.55 + 0.53 * ease(lt / 0.16) if lt < 0.16 else 1.08 - 0.08 * ease((lt - 0.16) / 0.12)
        if t_off - t < 0.18: sc *= max(0.05, (t_off - t) / 0.18)
        L2 = L.resize((max(2, int(L.width * sc)), max(2, int(L.height * sc))), Image.BILINEAR)
        img.alpha_composite(L2, (int(x + (L.width - L2.width) / 2), int(y + (L.height - L2.height) / 2)))
        y += L.height + 22

def headline(img, src, txt, lt):
    a = ease(lt / 0.35); d = ImageDraw.Draw(img); dx = int((1 - a) * -700)
    n = 46; w = tw(txt, n) + 60; y = H - 190
    sw = tw(src, 26) + 36
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rectangle((60 + dx, y, 60 + dx + sw, y + 46), fill=RED)
    ld.rectangle((60 + dx, y + 46, 60 + dx + w, y + 46 + 76), fill=(250, 250, 250, 245))
    ld.rectangle((60 + dx, y + 46 + 76, 60 + dx + w, y + 46 + 82), fill=YEL)
    img.alpha_composite(L); d = ImageDraw.Draw(img)
    mtext(d, (60 + dx + 18, y + 24), src, 26, WHITE)
    mtext(d, (60 + dx + 30, y + 46 + 40), txt, n, INK)

try:
    _EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
except Exception:
    _EMO = None
def like_pop(img, lt):
    if lt < 0 or lt > 3.0: return
    a = ease(lt / 0.25) * (1 if lt < 2.7 else max(0, (3.0 - lt) / 0.3))
    L = Image.new("RGBA", (420, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, 410, 120), 60, fill=(245, 245, 245))
    d.ellipse((12, 12, 108, 108), fill=RED)
    if _EMO:
        e = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(e).text((6, 6), "👍", font=_EMO, embedded_color=True)
        L.alpha_composite(e.resize((70, 70), Image.LANCZOS), (25, 24))
    mtext(d, (135, 62), "LIKE करें", 52, INK, disp=True)
    L2 = L.resize((max(2, int(420 * (0.7 + 0.3 * a))), max(2, int(130 * (0.7 + 0.3 * a)))), Image.BILINEAR)
    L2.putalpha(L2.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(L2, (70, H - 230))

def tag(img, s, pos="tr"):
    d = ImageDraw.Draw(img); n = 30; w = tw(s, n) + 36
    x = W - w - 40 if pos == "tr" else 40
    y = 40 if pos == "tr" else 40
    d.rounded_rectangle((x, y, x + w, y + 52), 10, fill=(0, 0, 0, 170))
    mtext(d, (x + 18, y + 27), s, n, WHITE)

def subtitle(img, t):
    for a, b, s in SUBS:
        if a <= t < b:
            d = ImageDraw.Draw(img); n = 46
            lines = wrap(s, n, 1500)[:2]
            y = H - 70 - (len(lines) - 1) * 62
            for i, ln in enumerate(lines):
                w = tw(ln, n)
                d.rounded_rectangle((W / 2 - w / 2 - 22, y + i * 62 - 34, W / 2 + w / 2 + 22, y + i * 62 + 30), 12, fill=(0, 0, 0, 165))
                mtext(d, (W / 2, y + i * 62), ln, n, WHITE, "mm")
            return

# ---------- anchor ----------
FACE_DX = 0
def anchor_layer(fr, mode, zoom=1.0):
    rgb, a = key(fr)
    A = Image.fromarray(np.dstack([rgb, a]), "RGBA")
    if mode == "side":
        A = A.resize((int(W * 0.78), int(H * 0.78)), Image.LANCZOS); return A, (int(-W * 0.23), H - A.height)
    if zoom != 1.0:
        cx, cy = 1170, 300                                   # keep the head in place
        A = A.resize((int(W * zoom), int(H * zoom)), Image.BILINEAR)
        return A, (int(cx + FACE_DX - cx * zoom), int(cy - cy * zoom))
    return A, (FACE_DX, 0)

def shot_at(t):
    for s in SHOTS:
        if s["t0"] <= t < s["t1"]: return s
    return None

def frame(t, fr, readers):
    s = shot_at(t)
    typ = s["type"] if s else "end"
    if typ in ("broll",):
        rd = readers.get(id(s))
        im = rd.read() if rd else None
        img = Image.fromarray(im if im is not None else np.asarray(BG)).convert("RGBA")
        if s.get("blur"):
            x0, y0, x1, y1 = s["blur"]; reg = img.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(18)); img.paste(reg, (x0, y0))
        if s.get("tag"): tag(img, s["tag"])
    elif typ == "img":
        lt = t - s["t0"]; z = 1.0 + 0.06 * lt / max(1, s["t1"] - s["t0"])
        base = Image.fromarray(BGA).convert("RGBA")
        im = still(s["src"]); r = min((W - 200) / im.width, (H - 220) / im.height) * s.get("scale", 1.0) * z
        im2 = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        x = (W - im2.width) // 2; y = (H - im2.height) // 2 - 20
        sh = Image.new("RGBA", (im2.width + 60, im2.height + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((30, 30, im2.width + 30, im2.height + 30), fill=(0, 0, 0, 160))
        base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), (x - 20, y - 10)); base.paste(im2, (x, y))
        if s.get("hl") and lt > s.get("hl_t", 0.8):
            hx0, hy0, hx1, hy1 = s["hl"]; L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(L).rounded_rectangle((x + hx0 * im2.width, y + hy0 * im2.height, x + hx1 * im2.width, y + hy1 * im2.height), 10, outline=YEL + (255,), width=7, fill=(255, 210, 31, 50))
            base.alpha_composite(L)
        img = base
        if s.get("tag"): tag(img, s["tag"])
    elif typ == "r3":
        rd = readers.get(id(s)); f3 = rd.read() if rd else None
        img = Image.fromarray(BGA).convert("RGBA")
        if f3 is not None:
            A, pos = anchor_layer(f3, "face"); img.alpha_composite(A, pos)
    elif typ == "end":
        img = Image.fromarray(BGA).convert("RGBA"); lt = t - MAIN_END
        d = ImageDraw.Draw(img)
        big = LOGO.resize((220, 220), Image.LANCZOS); img.alpha_composite(big, (W // 2 - 110, 200))
        mtext(d, (W / 2, 520), "Cockroach Biceps", 80, WHITE, "mm")
        mtext(d, (W / 2, 610), "संवाद से समाधान तक", 52, YEL, "mm")
        a = ease((lt - 0.8) / 0.5)
        if a > 0:
            d.rounded_rectangle((W / 2 - 230, 700, W / 2 + 230, 790), 20, fill=RED); mtext(d, (W / 2, 746), "Subscribe करें", 50, WHITE, "mm")
            mtext(d, (W / 2, 880), "आपकी राय: खतरनाक खदानें निजी ठेके पर? comment करें", 42, WHITE, "mm")
        return img.convert("RGB")
    elif typ in ("gfx", "gfxbig"):
        img = Image.fromarray(BGP).convert("RGBA"); lt = t - s.get("c0", s["t0"])
        if typ == "gfx": card(img, s["card"], lt, s.get("cdur", s["t1"] - s["t0"]), (130, 90, 1790, 990), full=True)
        else: bigtext(img, s["big"], lt)
    else:
        mode = "side" if typ == "side" else "face"
        img = Image.fromarray(BGL if mode == "side" else BGA).convert("RGBA")
        if fr is not None:
            A, pos = anchor_layer(fr, mode, s.get("zoom", 1.0)); img.alpha_composite(A, pos)
        lt = t - s.get("c0", s["t0"]); dur = s.get("cdur", s["t1"] - s["t0"])
        if typ == "side": card(img, s["card"], lt, dur, (1000, 110, 1870, 880))
        if s.get("like"): like_pop(img, lt - 0.6)
    if s and s.get("kws"): keywords(img, s["kws"], t)
    if s and s.get("head") and typ == "broll": headline(img, s["head"][0], s["head"][1], t - s["t0"])
    img.alpha_composite(LOGO, (W - 128, H - 128)) if typ != "end" else None
    return img.convert("RGB")

def run(worker, nw):
    nf = int(TOTAL * FPS); per = math.ceil(nf / nw); f0, f1 = worker * per, min(nf, (worker + 1) * per)
    t0 = f0 / FPS
    anc = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-i", ANCHOR, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", HERE + f"/p_{worker}.mp4"], stdin=sp.PIPE)
    readers = {}; last = None
    for fi in range(f0, f1):
        t = fi / FPS
        b = anc.stdout.read(W * H * 3)
        fr = np.frombuffer(b, np.uint8).reshape(H, W, 3) if len(b) == W * H * 3 else last
        last = fr
        s = shot_at(t)
        for sid in list(readers):
            if not s or sid != id(s): readers.pop(sid).close()
        if s and s["type"] in ("broll", "r3") and id(s) not in readers:
            readers[id(s)] = Reader(s["src"], s.get("ss", 0) + (t - s["t0"]) * s.get("rate", 1.0), s.get("filt", FILL))
        if t >= MAIN_END: fr = None
        enc.stdin.write(frame(t, fr, readers).tobytes())
        if fi % 300 == 0: print(worker, fi, f1, flush=True)
    enc.stdin.close(); enc.wait(); anc.kill()

if __name__ == "__main__":
    if sys.argv[1] == "video": run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "still":
        t = float(sys.argv[2]); fr = sp.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", ANCHOR, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr = np.frombuffer(fr, np.uint8).reshape(H, W, 3) if len(fr) == W * H * 3 else None
        s = shot_at(t); readers = {}
        if s and s["type"] in ("broll", "r3"): readers[id(s)] = Reader(s["src"], s.get("ss", 0) + (t - s["t0"]) * s.get("rate", 1.0), s.get("filt", FILL))
        frame(t, fr, readers).save(sys.argv[3], quality=90)
        for r in readers.values(): r.close()
