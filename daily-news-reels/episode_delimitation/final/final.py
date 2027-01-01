"""Delimitation UP final compositor.
python3 final.py video <worker> <nworkers>  -> part_<w>.mp4 (silent)
python3 final.py still <t> out.jpg
Timeline = rough_edit_v2.mp4 (speed-edited green-screen anchor + clean voice) + shots.py plan."""
import sys, os, json, subprocess as sp, numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from keyer import key
from shots import build_shots, SUBS
W, H, FPS = 1920, 1080, 30
S = os.path.dirname(HERE)
ANCHOR = S + "/raw_delim/rough_edit_v2.mp4"
BR = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/"
DEV = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
DEVR = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
LAT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
YEL, RED, WHITE, INK = (255, 210, 31), (230, 30, 45), (255, 255, 255), (10, 14, 26)

ST = json.load(open(S + "/raw_delim/sent_times.json"))
SENT = {int(k): tuple(v) for k, v in ST["sent"].items()}
MAIN_END = ST["main_end"]; END_DUR = 6.0; TOTAL = MAIN_END + END_DUR
SHOTS = build_shots(SENT, MAIN_END)

_fc = {}
def font(n, lat=False, reg=False):
    k = (n, lat, reg)
    if k not in _fc: _fc[k] = ImageFont.truetype(SYM if lat == 2 else LAT if lat else (DEVR if reg else DEV), n, layout_engine=ImageFont.Layout.RAQM)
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
def tw(s, n, reg=False): return sum(_dm.textlength(t, font=font(n, lat, reg and not lat)) for t, lat in runs(s))
def mtext(d, xy, s, n, fill, anchor="lm", stroke=0, sc=(0, 0, 0), reg=False):
    x0 = xy[0] - (tw(s, n, reg) / 2 if anchor[0] == "m" else tw(s, n, reg) if anchor[0] == "r" else 0)
    for t, lat in runs(s):
        f = font(n, lat, reg and not lat)
        d.text((x0, xy[1]), t, font=f, fill=fill, anchor="l" + anchor[1], stroke_width=stroke, stroke_fill=sc)
        x0 += d.textlength(t, font=f)
def wrap(s, n, maxw):
    ws, lines, cur = s.split(), [], ""
    for w in ws:
        t = (cur + " " + w).strip()
        if tw(t, n) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
ease = lambda x: 1 - (1 - max(0, min(1, x))) ** 3

BG = Image.open(HERE + "/bg.png").convert("RGB")
_y, _x = np.mgrid[0:H, 0:W]
SPOT = np.exp(-(((_x - W * 0.5) / 520) ** 2 + ((_y - H * 0.48) / 430) ** 2))[..., None]
BGA = np.clip(np.asarray(BG, np.float32) + SPOT * np.array([30, 38, 60]), 0, 255).astype(np.uint8)
SPOT_L = np.exp(-(((_x - W * 0.27) / 470) ** 2 + ((_y - H * 0.52) / 420) ** 2))[..., None]
BGL = np.clip(np.asarray(BG, np.float32) + SPOT_L * np.array([30, 38, 60]), 0, 255).astype(np.uint8)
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

def card(img, c, lt, dur, box):
    """generic animated card. c: {kind,title,items,...}; lt = local time in shot"""
    panel(img, box)
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box; cw = x1 - x0
    title = c.get("title", "")
    if title:
        n = 50
        while tw(title, n) > cw - 90 and n > 30: n -= 2
        mtext(d, (x0 + 50, y0 + 64), title, n, YEL)
        d.rectangle((x0 + 50, y0 + 100, x0 + 50 + min(cw - 100, tw(title, n)), y0 + 104), fill=RED)
    items = c.get("items", []); rev = c.get("reveal") or [dur * (i + 0.3) / max(1, len(items)) for i in range(len(items))]
    kind = c.get("kind", "list")
    top = y0 + (140 if title else 60)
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
            mtext(d, ((x0 + x1) / 2, y + int((1 - a) * 40)), it, n, col, "mm", stroke=4, sc=INK)
        if c.get("stamp") and lt > rev[-1] + 0.4:
            st = c["stamp"]; sw = tw(st, 40) + 50
            L = Image.new("RGBA", (int(sw) + 20, 90), (0, 0, 0, 0)); sd = ImageDraw.Draw(L)
            sd.rounded_rectangle((6, 6, sw, 80), 12, outline=YEL, width=6); mtext(sd, (sw / 2 + 3, 44), st, 40, YEL, "mm")
            L = L.rotate(8, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(L, (int(x1 - L.width - 40), int(y1 - L.height - 30)))
    elif kind == "bars":
        vals = [v for _, v in items]; mx = max(vals) * 1.1; bw = cw - 420
        for i, (lab, v) in enumerate(items):
            a = ease((lt - rev[i]) / 0.7)
            if a <= 0: continue
            y = top + 50 + i * 120
            mtext(d, (x0 + 50, y), lab, 46, WHITE)
            L = int(bw * v / mx * a)
            col = YEL if c.get("hi") == i else (120, 170, 255)
            d.rounded_rectangle((x0 + 300, y - 30, x0 + 300 + max(12, L), y + 30), 10, fill=col)
            mtext(d, (x0 + 320 + L, y), c.get("fmt", "{}").format(v), 44, WHITE)
    elif kind == "split":
        L_, R_ = c["left"], c["right"]; mid = (x0 + x1) / 2
        d.line([(mid, top), (mid, y1 - 50)], fill=(255, 255, 255, 90), width=3)
        for side, (hd, its, col) in enumerate([L_, R_]):
            bx = x0 + 50 if side == 0 else mid + 40
            a0 = rev[side] if len(rev) > 1 else 0
            if lt < a0: continue
            mtext(d, (bx, top + 30), hd, 46, col)
            for i, it in enumerate(its):
                ai = ease((lt - a0 - 0.3 - i * 0.5) / 0.4)
                if ai <= 0: continue
                for j, ln in enumerate(wrap(it, 36, (x1 - x0) / 2 - 110)):
                    mtext(d, (bx + int((1 - ai) * 30), top + 110 + i * 110 + j * 46), ln, 36, WHITE)
        if c.get("foot") and lt > dur * 0.6:
            mtext(d, ((x0 + x1) / 2, y1 - 40), c["foot"], 38, YEL, "mm")
    elif kind == "quiz":
        q = c["q"]; opts = c["opts"]
        for j, ln in enumerate(wrap(q, 50, cw - 100)): mtext(d, (x0 + 50, top + 30 + j * 64), ln, 50, WHITE)
        for i, o in enumerate(opts):
            bx = x0 + 60 + i * (cw - 120) / 3; by = y1 - 230
            hi = c.get("ans") == i and lt > c.get("ans_t", 1e9)
            d.rounded_rectangle((bx, by, bx + (cw - 120) / 3 - 30, by + 110), 18, fill=(40, 140, 70) if hi else (40, 48, 80), outline=YEL if hi else (255, 255, 255, 80), width=4)
            mtext(d, (bx + ((cw - 120) / 3 - 30) / 2, by + 56), o, 46, WHITE, "mm")
        cd0 = c.get("cd")
        if cd0 is not None and cd0 <= lt < cd0 + 3:
            k = 3 - int(lt - cd0); fr = (lt - cd0) % 1
            r = 70 + 20 * (1 - fr)
            cx, cy = x1 - 110, y0 + 110
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=YEL, width=8); mtext(d, (cx, cy + 4), str(k), 90, YEL, "mm")
    return img

def bigtext(img, lines, lt):
    d = ImageDraw.Draw(img)
    for i, (s, col, n) in enumerate(lines):
        a = ease((lt - i * 0.45) / 0.4)
        if a <= 0: continue
        mtext(d, (W / 2, H / 2 - 70 + i * 150 + int((1 - a) * 30)), s, n, col, "mm", stroke=8, sc=INK)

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
def anchor_layer(fr, mode):
    rgb, a = key(fr)
    A = Image.fromarray(np.dstack([rgb, a]), "RGBA")
    if mode == "side":
        A = A.resize((int(W * 0.78), int(H * 0.78)), Image.LANCZOS); return A, (int(-W * 0.12), H - A.height)
    return A, (0, 0)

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
            mtext(d, (W / 2, 880), "अपने ज़िले का नाम और राय comment में लिखें", 42, WHITE, "mm")
        return img.convert("RGB")
    else:
        mode = "side" if typ in ("side", "bigside") else "face"
        img = Image.fromarray(BGL if mode == "side" else BGA).convert("RGBA")
        if fr is not None:
            A, pos = anchor_layer(fr, mode); img.alpha_composite(A, pos)
        lt = t - s["t0"]; dur = s["t1"] - s["t0"]
        if typ == "side": card(img, s["card"], lt, dur, (900, 150, 1860, 900))
        if typ == "face" and s.get("big"): bigtext(img, s["big"], lt)
        if typ == "full": pass
    if typ == "cardfull":
        lt = t - s["t0"]; card(img, s["card"], lt, s["t1"] - s["t0"], (220, 120, 1700, 920))
    img.alpha_composite(LOGO, (W - 128, H - 128)) if typ != "end" else None
    subtitle(img, t)
    return img.convert("RGB")

def run(worker, nw):
    nf = int(TOTAL * FPS); per = math.ceil(nf / nw); f0, f1 = worker * per, min(nf, (worker + 1) * per)
    t0 = f0 / FPS
    anc = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-i", ANCHOR, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", HERE + f"/part_{worker}.mp4"], stdin=sp.PIPE)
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
