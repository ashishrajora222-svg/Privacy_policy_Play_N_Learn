"""Cockroach Biceps daily news reel renderer (1080x1920, 30fps).

Usage: python3 render_reel.py spec.json out_video_only.mp4
The spec gives the timeline (seconds on the reel clock) for the intro, each news card,
the outro, the caption words per section, and the editor's name.
Frames are drawn with PIL (raqm shaping for Devanagari, Noto Sans for Latin runs)
and piped to ffmpeg. Audio is mixed separately (see mix_audio.py).
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
BR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand") + "/"
NOTO = "/usr/share/fonts/truetype/noto/"
FB, FR = NOTO + "NotoSansDevanagari-Bold.ttf", NOTO + "NotoSansDevanagari-Regular.ttf"
LATB, LATR = NOTO + "NotoSans-Bold.ttf", NOTO + "NotoSans-Regular.ttf"
YEL, WHITE, DARK, RED = (255, 210, 31), (255, 255, 255), (20, 6, 6), (200, 20, 30)

_fc = {}
def font(path, size):
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def prog(t, start, dur): return clamp((t - start) / dur)

# ---------- mixed-script text ----------
def _is_dev(c): return "ऀ" <= c <= "ॿ" or c in "‌‍"
def runs(txt, f):
    lat_f = font(LATR if f.path == FR else LATB, f.size)
    out, cur, cur_dev = [], "", None
    for c in txt:
        d = cur_dev if (c.isspace() or c.isdigit() or c in ".,%:-|!?()/") else _is_dev(c)
        if d is None: d = True
        if cur_dev is None or d == cur_dev:
            cur += c; cur_dev = d
        else:
            out.append((cur, f if cur_dev else lat_f)); cur, cur_dev = c, d
    if cur: out.append((cur, f if cur_dev else lat_f))
    return out
def text_len(txt, f): return sum(ff.getlength(s) for s, ff in runs(txt, f))

def _draw_runs(d, xy, txt, f, fill, anchor):
    x, y = xy
    w = text_len(txt, f)
    if anchor[0] == "m": x -= w / 2
    elif anchor[0] == "r": x -= w
    base = y + f.size * 0.36 if anchor[1] == "m" else y
    for s, ff in runs(txt, f):
        d.text((x, base), s, font=ff, fill=fill, anchor="ls")
        x += ff.getlength(s)

def draw_text(img, xy, txt, f, fill=WHITE, anchor="mm", alpha=1.0, shadow=True):
    if alpha <= 0.01: return
    pad = int(f.size * 1.3)
    top = int(xy[1]) - pad
    band = Image.new("RGBA", (W, 2 * pad), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    p = (xy[0], xy[1] - top)
    if shadow:
        _draw_runs(bd, (p[0] + 4, p[1] + 5), txt, f, (0, 0, 0, int(160 * alpha)), anchor)
    _draw_runs(bd, p, txt, f, fill + (int(255 * alpha),), anchor)
    img.alpha_composite(band, (0, max(0, top)), (0, max(0, -top)))

def box_text(img, cx, cy, txt, f, bgc, fg, pad=(34, 16), alpha=1.0, radius=14, skew_in=1.0):
    if alpha <= 0.01: return
    w = text_len(txt, f)
    bw, bh = int(w + 2 * pad[0]), int(f.size + 2 * pad[1] + 10)
    layer = Image.new("RGBA", (bw + 4, bh + 4), (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle((0, 0, int(bw * skew_in), bh), radius, fill=bgc + (int(255 * alpha),))
    img.alpha_composite(layer, (int(cx - bw / 2), int(cy - bh / 2)))
    if skew_in > 0.98:
        draw_text(img, (cx, cy), txt, f, fill=fg, alpha=alpha, shadow=False)

def paste_scaled(img, im, cx, cy, s, alpha=1.0):
    if s <= 0.01 or alpha <= 0.01: return
    w, h = int(im.width * s), int(im.height * s)
    r = im.resize((max(1, w), max(1, h)), Image.LANCZOS)
    if alpha < 1:
        r.putalpha(r.getchannel("A").point(lambda v: int(v * alpha)))
    img.alpha_composite(r, (int(cx - w / 2), int(cy - h / 2)))

# ---------- static assets ----------
def make_bg():
    bg = Image.new("RGB", (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(40 + 90 * (1 - abs(k - .45) * 1.6)), int(4 + 8 * k), int(8 + 6 * k)))
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(grid)
    for x in range(0, W, 60): gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 10))
    for y in range(0, H, 60): gd.line([(0, y), (W, y)], fill=(255, 255, 255, 10))
    bg = Image.alpha_composite(bg.convert("RGBA"), grid)
    vign = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vign).ellipse((-300, -200, W + 300, H + 200), fill=255)
    vign = vign.filter(ImageFilter.GaussianBlur(200))
    return Image.composite(bg, Image.new("RGBA", (W, H), (8, 0, 0, 255)), vign)

class Reel:
    def __init__(self, spec):
        self.s = spec
        self.dur = spec["duration"]
        self.bg = make_bg()
        self.logo = Image.open(BR + "logo.png").convert("RGBA")
        self.logo_small = self.logo.resize((120, 120), Image.LANCZOS)
        self.ticker = spec.get("ticker", "  ताज़ा खबर  •  Cockroach Biceps  •  रोज़ की 5 बड़ी खबरें, 60 सेकंड में  •  Follow करें @cockroachbiceps  ")
        self.tick_font = font(FB, 38)
        self.tick_w = int(text_len(self.ticker, self.tick_font))
        # captions: list of (word, start, end) on reel clock
        self.cap = []
        for sec in spec["captions"]:
            words = sec["text"].split()
            a, b = sec["start"], sec["end"]
            weights = [max(2, len(w)) for w in words]
            tot = sum(weights); t = a
            for w, k in zip(words, weights):
                d = (b - a) * k / tot
                self.cap.append((w, t, t + d)); t += d
        self.cards = spec["cards"]
        self.intro_end = self.cards[0]["start"]
        self.outro_start = spec["outro_start"]

    def chrome(self, img, t):
        a = ease_out(prog(t, self.intro_end - 0.2, 0.4)) * (1 - ease_out(prog(t, self.outro_start - 0.1, 0.3)))
        if a > 0.01:
            paste_scaled(img, self.logo_small, 110, 130, 1.0, a)
            draw_text(img, (190, 130), self.s.get("top_title", "आज की 5 बड़ी खबरें"), font(FB, 44), anchor="lm", alpha=a)
        d = ImageDraw.Draw(img)
        y0 = H - 210
        d.rectangle((0, y0, W, y0 + 70), fill=YEL + (255,))
        d.rectangle((0, y0, 190, y0 + 70), fill=RED + (255,))
        draw_text(img, (95, y0 + 35), "LIVE", font(LATB, 40), anchor="mm", shadow=False)
        off = int((t * 160) % self.tick_w)
        strip = Image.new("RGBA", (W - 190, 70), (0, 0, 0, 0)); sd = ImageDraw.Draw(strip)
        for k in range(3):
            _draw_runs(sd, (k * self.tick_w - off, 35), self.ticker, self.tick_font, DARK + (255,), "lm")
        img.alpha_composite(strip, (190, y0))
        d.rectangle((0, H - 12, W, H), fill=(255, 255, 255, 40))
        d.rectangle((0, H - 12, int(W * t / self.dur), H), fill=YEL + (255,))

    def caption(self, img, t):
        i = next((k for k, (w, a, b) in enumerate(self.cap) if a <= t < b), None)
        if i is None: return
        # chunk of up to 3 words within the same caption block
        chunk0 = (i // 3) * 3
        chunk = self.cap[chunk0:chunk0 + 3]
        f = font(FB, 62)
        parts = [(w, text_len(w + " ", f)) for w, _, _ in chunk]
        total = sum(p[1] for p in parts)
        x = (W - total) / 2; y = H - 330
        layer = Image.new("RGBA", (int(total + 60), 130), (0, 0, 0, 0))
        ImageDraw.Draw(layer).rounded_rectangle((0, 0, int(total + 40), 120), 18, fill=(0, 0, 0, 150))
        img.alpha_composite(layer, (int(x - 30), y - 60))
        for j, (w, adv) in enumerate(parts):
            draw_text(img, (x, y), w, f, fill=YEL if chunk0 + j == i else WHITE, anchor="lm")
            x += adv

    def card(self, img, t, c):
        start, end = c["start"], c["end"]
        if t < start or t > end: return
        lt = t - start
        out = ease_out(prog(t, end - 0.35, 0.35)); a = 1 - out; dx = -int(W * out)
        cx = W // 2 + dx
        s = ease_back(prog(lt, 0, 0.45))
        draw_text(img, (cx, 450), c["num"], font(LATB, 190), fill=YEL, alpha=a * clamp(s))
        p = ease_out(prog(lt, 0.25, 0.4))
        box_text(img, cx, 625, c["place"], font(FB, 46), WHITE, RED, alpha=a * p, pad=(30, 8), radius=30)
        y = 770
        for k, line in enumerate(c["headline"]):
            q = ease_out(prog(lt, 0.45 + 0.15 * k, 0.5))
            draw_text(img, (cx, y + int(60 * (1 - q))), line, font(FB, 76), alpha=a * q)
            y += 100
        y += 40
        for k, st in enumerate(c.get("stats", [])):
            q = ease_out(prog(lt, 1.0 + 0.5 * k, 1.0))
            if q <= 0.01: y += 200; continue
            if "value" in st:
                txt = st["fmt"].format(st["value"] * q)
            else:
                txt = st["text"]
            box_text(img, cx, y + 70, txt, font(LATB if st.get("latin", True) else FB, st.get("size", 120)),
                     YEL, DARK, alpha=a * clamp(q * 3), pad=(46, 8), radius=22)
            draw_text(img, (cx, y + 175), st.get("label", ""), font(FB, 44), fill=(255, 235, 235), alpha=a * q)
            y += 250
        if c.get("sub"):
            q = ease_out(prog(lt, 1.8, 0.5))
            draw_text(img, (cx, y + 30), c["sub"], font(FB, 52), fill=(255, 235, 235), alpha=a * q)

    def lower_third(self, img, t, start, end):
        if t < start or t > end: return
        p = ease_out(prog(t, start, 0.5)) * (1 - ease_out(prog(t, end - 0.4, 0.4)))
        x = int(-720 + 780 * p); y = H - 480
        layer = Image.new("RGBA", (720, 170), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        ld.rectangle((0, 0, 700, 110), fill=(255, 255, 255, 240))
        ld.rectangle((0, 0, 14, 110), fill=RED + (255,))
        ld.rectangle((0, 110, 560, 160), fill=RED + (255,))
        img.alpha_composite(layer, (x, y - 55))
        draw_text(img, (x + 40, y), self.s["editor"], font(LATB, 58), fill=DARK, anchor="lm", shadow=False)
        draw_text(img, (x + 40, y + 80), self.s.get("editor_role", "Editor  |  Cockroach Biceps"), font(FB, 34), anchor="lm", shadow=False)

    def intro(self, img, t):
        e = self.intro_end
        if t > e + 0.1: return
        out = 1 - ease_out(prog(t, e - 0.35, 0.35))
        s = ease_back(prog(t, 0.05, 0.6))
        paste_scaled(img, self.logo, W // 2, 560, clamp(s, 0, 1.2), out)
        q = ease_out(prog(t, 0.5, 0.5))
        draw_text(img, (W // 2, 930 + int(50 * (1 - q))), self.s.get("intro_title", "आज की 5 बड़ी खबरें"), font(FB, 104), alpha=q * out)
        r = ease_out(prog(t, 0.85, 0.45))
        if r > 0.01:
            box_text(img, W // 2, 1090, self.s.get("intro_badge", "60 सेकंड में"), font(FB, 76), YEL, DARK, alpha=out, skew_in=r)
        u = ease_out(prog(t, 1.2, 0.4))
        draw_text(img, (W // 2, 1230), self.s["date"], font(FB, 48), fill=(255, 220, 220), alpha=u * out)

    def outro(self, img, t):
        o = self.outro_start
        if t < o: return
        s = ease_back(prog(t, o + 0.05, 0.6))
        paste_scaled(img, self.logo, W // 2, 600, 0.9 * clamp(s, 0, 1.2))
        q = ease_out(prog(t, o + 0.4, 0.5))
        draw_text(img, (W // 2, 940 + int(40 * (1 - q))), "रोज़ की खबरें, 60 सेकंड में", font(FB, 70), alpha=q)
        r = ease_out(prog(t, o + 0.7, 0.4))
        if r > 0.01:
            box_text(img, W // 2, 1090, "Follow करें", font(FB, 80), YEL, DARK, skew_in=r)
        u = ease_out(prog(t, o + 1.0, 0.4))
        draw_text(img, (W // 2, 1230), "@cockroachbiceps", font(LATB, 52), alpha=u)
        v = ease_out(prog(t, o + 1.3, 0.4))
        draw_text(img, (W // 2, 1320), "Editor: " + self.s["editor"], font(LATR, 40), fill=(255, 220, 220), alpha=v)

    def frame(self, t):
        img = self.bg.copy()
        sweep = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sx = int((t * 120) % (W + 600)) - 300
        ImageDraw.Draw(sweep).polygon([(sx, 0), (sx + 160, 0), (sx - 240, H), (sx - 400, H)], fill=(255, 255, 255, 12))
        img.alpha_composite(sweep)
        self.intro(img, t)
        for c in self.cards: self.card(img, t, c)
        self.chrome(img, t)
        self.caption(img, t)
        for lt in self.s.get("lower_thirds", []): self.lower_third(img, t, lt[0], lt[1])
        self.outro(img, t)
        return img.convert("RGB")

def render(spec, out):
    r = Reel(spec)
    n = int(r.dur * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(r.frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    if len(sys.argv) > 3 and sys.argv[3] == "--preview":
        r = Reel(spec)
        ts = [float(x) for x in sys.argv[4].split(",")]
        ims = [r.frame(t).resize((270, 480)) for t in ts]
        s = Image.new("RGB", (270 * len(ims), 480))
        for i, im in enumerate(ims): s.paste(im, (i * 270, 0))
        s.save(sys.argv[2]); print("preview", sys.argv[2])
    else:
        render(spec, sys.argv[2]); print("done", sys.argv[2])
