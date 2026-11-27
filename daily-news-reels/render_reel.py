"""Cockroach Biceps daily news reel - sample/template renderer (1080x1920, 30fps).
Draws every frame with PIL (raqm shaping for Devanagari) and pipes raw frames to ffmpeg.
"""
import math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1080, 1920, 30, 15.0
OUT = sys.argv[1] if len(sys.argv) > 1 else "sample_video.mp4"
import os
BR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand") + "/"
FB = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
FR = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
LAT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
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

# ---------- static assets ----------
bg = Image.new("RGB", (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    k = y / H
    d.line([(0, y), (W, y)], fill=(int(40 + 90 * (1 - abs(k - .45) * 1.6)), int(4 + 8 * k), int(8 + 6 * k)))
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grid)
for x in range(0, W, 60): gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 10))
for y in range(0, H, 60): gd.line([(0, y), (W, y)], fill=(255, 255, 255, 10))
bg = Image.alpha_composite(bg.convert("RGBA"), grid)
vign = Image.new("L", (W, H), 0)
ImageDraw.Draw(vign).ellipse((-300, -200, W + 300, H + 200), fill=255)
vign = vign.filter(ImageFilter.GaussianBlur(200))
bg = Image.composite(bg, Image.new("RGBA", (W, H), (8, 0, 0, 255)), vign)

logo = Image.open(BR + "logo.png").convert("RGBA")
logo_small = logo.resize((120, 120), Image.LANCZOS)

LATB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
LATR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

def _is_dev(c): return "ऀ" <= c <= "ॿ" or c in "‌‍"

def runs(txt, f):
    """Split text into (segment, font) runs: Devanagari -> f (Devanagari font), other -> Latin font of same size/weight."""
    dev_f = f
    lat_f = font(LATR if f.path == FR else LATB, f.size)
    out, cur, cur_dev = [], "", None
    for c in txt:
        d = _is_dev(c) if not (c.isspace() or c.isdigit() or c in ".,%:-|!?()/") else cur_dev
        if d is None: d = True
        if cur_dev is None or d == cur_dev:
            cur += c; cur_dev = d
        else:
            out.append((cur, dev_f if cur_dev else lat_f)); cur, cur_dev = c, d
    if cur: out.append((cur, dev_f if cur_dev else lat_f))
    return out

def text_len(txt, f): return sum(ff.getlength(s) for s, ff in runs(txt, f))

def text_size(txt, f):
    asc, desc = f.getmetrics()
    w = text_len(txt, f)
    return int(w), int(f.size * 1.0), None

def _draw_runs(d, xy, txt, f, fill, anchor):
    x, y = xy
    w = text_len(txt, f)
    if anchor[0] == "m": x -= w / 2
    elif anchor[0] == "r": x -= w
    # common baseline: vertical centre of the Devanagari font's cap area
    if anchor[1] == "m": base = y + f.size * 0.36
    else: base = y
    for s, ff in runs(txt, f):
        d.text((x, base), s, font=ff, fill=fill, anchor="ls")
        x += ff.getlength(s)

def draw_text(img, xy, txt, f, fill=WHITE, anchor="mm", alpha=1.0, shadow=True):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    if shadow:
        _draw_runs(ld, (xy[0] + 4, xy[1] + 5), txt, f, (0, 0, 0, int(160 * alpha)), anchor)
    _draw_runs(ld, xy, txt, f, fill + (int(255 * alpha),), anchor)
    img.alpha_composite(layer)

def box_text(img, cx, cy, txt, f, bgc, fg, pad=(34, 16), alpha=1.0, radius=14, skew_in=1.0):
    w, h, b = text_size(txt, f)
    bw, bh = w + 2 * pad[0], h + 2 * pad[1] + 10
    bw_now = int(bw * skew_in)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    x0 = cx - bw // 2
    ld.rounded_rectangle((x0, cy - bh // 2, x0 + bw_now, cy + bh // 2), radius, fill=bgc + (int(255 * alpha),))
    img.alpha_composite(layer)
    if skew_in > 0.98:
        draw_text(img, (cx, cy), txt, f, fill=fg, alpha=alpha, shadow=False)

def paste_scaled(img, im, cx, cy, s, alpha=1.0):
    if s <= 0.01: return
    w, h = int(im.width * s), int(im.height * s)
    r = im.resize((max(1, w), max(1, h)), Image.LANCZOS)
    if alpha < 1:
        a = r.getchannel("A").point(lambda v: int(v * alpha)); r.putalpha(a)
    img.alpha_composite(r, (int(cx - w / 2), int(cy - h / 2)))

TICKER = "  ताज़ा खबर  •  Cockroach Biceps  •  रोज़ की 5 बड़ी खबरें, 60 सेकंड में  •  Follow करें @cockroachbiceps  "
tick_font = font(FB, 38)
tick_w = int(text_len(TICKER, tick_font))

def chrome(img, t):
    """Persistent elements: top bar, ticker, progress bar, SAMPLE tag."""
    a = ease_out(prog(t, 2.3, 0.4)) if t < 12.6 else 1 - ease_out(prog(t, 12.5, 0.3))
    if a > 0.01:
        paste_scaled(img, logo_small, 110, 130, 1.0, a)
        draw_text(img, (190, 130), "आज की 5 बड़ी खबरें", font(FB, 44), anchor="lm", alpha=a)
    # ticker strip
    d = ImageDraw.Draw(img)
    y0 = H - 210
    d.rectangle((0, y0, W, y0 + 70), fill=(255, 210, 31, 255))
    d.rectangle((0, y0, 190, y0 + 70), fill=RED + (255,))
    draw_text(img, (95, y0 + 35), "LIVE", font(LAT, 40), anchor="mm", shadow=False)
    off = int((t * 160) % tick_w)
    strip = Image.new("RGBA", (W - 190, 70), (0, 0, 0, 0))
    sd = ImageDraw.Draw(strip)
    for k in range(3):
        _draw_runs(sd, (k * tick_w - off, 35), TICKER, tick_font, DARK + (255,), "lm")
    img.alpha_composite(strip, (190, y0))
    # progress bar
    d.rectangle((0, H - 12, W, H), fill=(255, 255, 255, 40))
    d.rectangle((0, H - 12, int(W * t / DUR), H), fill=YEL + (255,))
    # sample tag
    box_text(img, W - 130, 130, "SAMPLE", font(LAT, 30), (255, 255, 255), RED, pad=(18, 6), radius=10)

def caption(img, t, words, start, per=0.38):
    """Karaoke-style caption: show the current 3-word chunk, highlight the spoken word."""
    i = int((t - start) / per)
    if i < 0 or i >= len(words): return
    chunk0 = (i // 3) * 3
    chunk = words[chunk0:chunk0 + 3]
    f = font(FB, 64)
    parts = [(w, text_len(w + " ", f)) for w in chunk]
    total = sum(p[1] for p in parts)
    x = (W - total) / 2; y = H - 330
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((x - 30, y - 60, x + total + 10, y + 60), 18, fill=(0, 0, 0, 150))
    img.alpha_composite(layer)
    for j, (w, adv) in enumerate(parts):
        col = YEL if chunk0 + j == i else WHITE
        draw_text(img, (x, y), w, f, fill=col, anchor="lm")
        x += adv

def news_card(img, t, start, end, num, place, headline, big=None, big_val=None, sub=None, src=None):
    if t < start or t > end: return
    lt = t - start
    out = ease_out(prog(t, end - 0.35, 0.35))
    a = 1 - out
    dx = -int(W * out)
    # number badge
    s = ease_back(prog(lt, 0, 0.45))
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    f_num = font(LAT, 200)
    draw_text(layer, (W // 2 + dx, 470), num, f_num, fill=YEL, alpha=a * clamp(s))
    img.alpha_composite(layer)
    # place pill
    p = ease_out(prog(lt, 0.25, 0.4))
    if p > 0.01:
        box_text(img, W // 2 + dx, 650, place, font(FB, 46), (255, 255, 255), RED, alpha=a * p, pad=(30, 8), radius=30)
    # headline lines (slide up + fade)
    for k, line in enumerate(headline):
        q = ease_out(prog(lt, 0.45 + 0.15 * k, 0.5))
        if q > 0.01:
            draw_text(img, (W // 2 + dx, 800 + k * 105 + int(60 * (1 - q))), line, font(FB, 80), alpha=a * q)
    yb = 800 + len(headline) * 105 + 70
    if big:
        q = ease_out(prog(lt, 1.0, 1.2))
        if q > 0.01:
            val = big_val * q
            txt = big.format(val)
            box_text(img, W // 2 + dx, yb + 80, txt, font(LAT, 150), YEL, DARK, alpha=a * clamp(q * 3), pad=(50, 10), radius=24)
        yb += 220
    if sub:
        q = ease_out(prog(lt, 1.6, 0.5))
        if q > 0.01:
            draw_text(img, (W // 2 + dx, yb + 40), sub, font(FB, 54), fill=(255, 235, 235), alpha=a * q)
    if src:
        q = ease_out(prog(lt, 1.9, 0.5))
        if q > 0.01:
            draw_text(img, (W // 2 + dx, yb + 130), src, font(FR, 36), fill=(230, 200, 200), alpha=a * q, shadow=False)

def lower_third(img, t, start, end):
    if t < start or t > end: return
    p = ease_out(prog(t, start, 0.5)) * (1 - ease_out(prog(t, end - 0.4, 0.4)))
    x = int(-700 + 760 * p); y = H - 470
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rectangle((x, y - 55, x + 680, y + 55), fill=(255, 255, 255, 240))
    ld.rectangle((x, y - 55, x + 14, y + 55), fill=RED + (255,))
    ld.rectangle((x, y + 55, x + 520, y + 105), fill=RED + (255,))
    img.alpha_composite(layer)
    draw_text(img, (x + 40, y), "Ashish Rajora", font(LAT, 58), fill=DARK, anchor="lm", shadow=False)
    draw_text(img, (x + 40, y + 80), "Cockroach Biceps  |  रिपोर्ट", font(FB, 34), anchor="lm", shadow=False)

def intro(img, t):
    if t > 2.6: return
    out = 1 - ease_out(prog(t, 2.25, 0.35))
    s = ease_back(prog(t, 0.05, 0.6))
    paste_scaled(img, logo, W // 2, 560, 1.0 * clamp(s, 0, 1.2), out)
    q = ease_out(prog(t, 0.5, 0.5))
    draw_text(img, (W // 2, 930 + int(50 * (1 - q))), "आज की 5 बड़ी खबरें", font(FB, 104), alpha=q * out)
    r = ease_out(prog(t, 0.85, 0.45))
    if r > 0.01:
        box_text(img, W // 2, 1090, "60 सेकंड में", font(FB, 76), YEL, DARK, alpha=out, skew_in=r)
    u = ease_out(prog(t, 1.2, 0.4))
    draw_text(img, (W // 2, 1230), "28 नवंबर 2026", font(FB, 48), fill=(255, 220, 220), alpha=u * out)

def outro(img, t):
    if t < 12.5: return
    s = ease_back(prog(t, 12.55, 0.6))
    paste_scaled(img, logo, W // 2, 600, 0.9 * clamp(s, 0, 1.2))
    q = ease_out(prog(t, 12.9, 0.5))
    draw_text(img, (W // 2, 940 + int(40 * (1 - q))), "रोज़ की खबरें, 60 सेकंड में", font(FB, 70), alpha=q)
    r = ease_out(prog(t, 13.2, 0.4))
    if r > 0.01:
        box_text(img, W // 2, 1090, "Follow करें", font(FB, 80), YEL, DARK, skew_in=r)
    u = ease_out(prog(t, 13.5, 0.4))
    draw_text(img, (W // 2, 1230), "@cockroachbiceps", font(LAT, 52), alpha=u)

CAP1 = "अक्टूबर में खुदरा महंगाई बढ़कर 6.09 प्रतिशत पर पहुँच गई".split()

def frame(t):
    img = bg.copy()
    # slow moving light sweep
    sweep = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sx = int((t * 120) % (W + 600)) - 300
    ImageDraw.Draw(sweep).polygon([(sx, 0), (sx + 160, 0), (sx - 240, H), (sx - 400, H)], fill=(255, 255, 255, 12))
    img.alpha_composite(sweep)
    intro(img, t)
    news_card(img, t, 2.5, 8.5, "01", "भारत", ["अक्टूबर में", "खुदरा महंगाई बढ़ी"],
              big="{:.2f}%", big_val=6.09, sub="RBI की 6% सीमा से ऊपर", src="स्रोत: सरकारी आँकड़े (नमूना)")
    news_card(img, t, 8.5, 12.5, "02", "दुनिया", ["दूसरी खबर की", "headline यहाँ आएगी"],
              sub="हर खबर 10-12 सेकंड", src="स्रोत यहाँ लिखा जाएगा")
    chrome(img, t)
    caption(img, t, CAP1, 3.0)
    lower_third(img, t, 8.8, 12.3)
    outro(img, t)
    return img.convert("RGB")

if __name__ == "__main__":
    n = int(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print("done", OUT)
