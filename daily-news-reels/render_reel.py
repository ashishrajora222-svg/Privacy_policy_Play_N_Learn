import os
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
TINT = (20, 0, 0)          # dark overlay tint on pictures
FILL, PBAR = YEL, YEL       # box/strip fill colour; progress bar
THEME = "classic"
# YouTube Shorts safe zone (user rule 4 Dec): keep text/figures in y 210-1390 and away from the right-side buttons
SAFE = os.environ.get("SAFE_ZONE", "1") != "0"
VW_W, VW_H, VW_Y = 1080, 608, 405   # wide video window (16:9, full width)
SAFE_CX = 480   # centre for bottom text, shifted left of the like/comment/share column
def set_theme(name):
    """'classic' = red/yellow on maroon; 'rwb' = brand red #E0001B + white on charcoal #111, yellow only for highlights."""
    global YEL, DARK, RED, TINT, THEME, FILL, PBAR
    THEME = name
    if name == "rwb":
        YEL, DARK, RED, TINT = (255, 212, 0), (17, 17, 17), (224, 0, 27), (10, 10, 12)
        FILL, PBAR = (255, 255, 255), (224, 0, 27)

_fc = {}

import subprocess as _sp
class VidReader:
    """Sequential frame reader for b-roll clips (loops). frame(t) -> RGB PIL image at size."""
    def __init__(self, path, w, h, fps=30):
        self.path, self.w, self.h, self.fps = path, w, h, fps; self.p = None; self.idx = -1; self.cur = None
    def _open(self):
        if self.p: self.p.kill()
        self.p = _sp.Popen(["ffmpeg", "-v", "error", "-i", self.path, "-vf", f"fps={self.fps},scale={self.w}:{self.h}",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=_sp.PIPE, stderr=_sp.DEVNULL); self.idx = -1
    def frame(self, t):
        n = max(0, int(t * self.fps))
        if getattr(self, "total", None): n %= self.total
        if self.p is None or n < self.idx: self._open()
        sz = self.w * self.h * 3
        while self.idx < n:
            b = self.p.stdout.read(sz)
            if len(b) < sz:  # end of clip: remember length, loop from the start
                self.total = self.idx + 1; n %= self.total; self._open(); continue
            self.cur = b; self.idx += 1
        return Image.frombytes("RGB", (self.w, self.h), self.cur)

def _probe_size(path):
    o = _sp.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split(",")
    return int(o[0]), int(o[1])

def _video_still(path, at=1.0):
    w, h = _probe_size(path)
    b = _sp.run(["ffmpeg", "-v", "error", "-ss", str(at), "-i", path, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (w, h), b[:w * h * 3])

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
        if THEME == "rwb":
            v = int(14 + 22 * (1 - abs(k - .45) * 1.6)); d.line([(0, y), (W, y)], fill=(v + 2, v, v))
        else:
            d.line([(0, y), (W, y)], fill=(int(40 + 90 * (1 - abs(k - .45) * 1.6)), int(4 + 8 * k), int(8 + 6 * k)))
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(grid)
    for x in range(0, W, 60): gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 10))
    for y in range(0, H, 60): gd.line([(0, y), (W, y)], fill=(255, 255, 255, 10))
    bg = Image.alpha_composite(bg.convert("RGBA"), grid)
    vign = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vign).ellipse((-300, -200, W + 300, H + 200), fill=255)
    vign = vign.filter(ImageFilter.GaussianBlur(200))
    return Image.composite(bg, Image.new("RGBA", (W, H), (TINT[0] // 2, 0, 0, 255) if THEME != "rwb" else (6, 6, 7, 255)), vign)

class Reel:
    def __init__(self, spec):
        self.s = spec
        self.dur = spec["duration"]
        set_theme(spec.get("theme", "classic"))
        self.bg = make_bg()
        self.logo = Image.open(BR + "logo.png").convert("RGBA")
        self.logo_small = self.logo.resize((120, 120), Image.LANCZOS)
        self.ticker = spec.get("ticker", "  ताज़ा खबर  •  Cockroach Biceps  •  रोज़ की 5 बड़ी खबरें, फटाफट  •  Follow करें @cockroachbiceps  ")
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
            paste_scaled(img, self.logo_small, 110, 265, 1.0, a)
            draw_text(img, (190, 265), self.s.get("top_title", "आज की 5 बड़ी खबरें"), font(FB, 44), anchor="lm", alpha=a)
        d = ImageDraw.Draw(img)
        y0 = H - 210
        if SAFE:  # YouTube Shorts UI covers the bottom ~28%: no ticker there
            d.rectangle((0, H - 12, W, H), fill=(255, 255, 255, 40)); d.rectangle((0, H - 12, int(W * t / self.dur), H), fill=PBAR + (255,)); return
        d.rectangle((0, y0, W, y0 + 70), fill=FILL + (255,))
        d.rectangle((0, y0, 190, y0 + 70), fill=RED + (255,))
        draw_text(img, (95, y0 + 35), "LIVE", font(LATB, 40), anchor="mm", shadow=False)
        off = int((t * 160) % self.tick_w)
        strip = Image.new("RGBA", (W - 190, 70), (0, 0, 0, 0)); sd = ImageDraw.Draw(strip)
        for k in range(3):
            _draw_runs(sd, (k * self.tick_w - off, 35), self.ticker, self.tick_font, DARK + (255,), "lm")
        img.alpha_composite(strip, (190, y0))
        d.rectangle((0, H - 12, W, H), fill=(255, 255, 255, 40))
        d.rectangle((0, H - 12, int(W * t / self.dur), H), fill=PBAR + (255,))

    def caption(self, img, t):
        if self.s.get("hook_words") and t < self.intro_end: return
        i = next((k for k, (w, a, b) in enumerate(self.cap) if a <= t < b), None)
        if i is None: return
        # chunk of up to 3 words within the same caption block
        chunk0 = (i // 3) * 3
        chunk = self.cap[chunk0:chunk0 + 3]
        f = font(FB, 62)
        parts = [(w, text_len(w + " ", f)) for w, _, _ in chunk]
        total = sum(p[1] for p in parts)
        if SAFE and total > 800:
            f = font(FB, int(62 * 800 / total)); parts = [(w, text_len(w + " ", f)) for w, _, _ in chunk]; total = sum(p[1] for p in parts)
        x = (SAFE_CX * 2 - total) / 2 if SAFE else (W - total) / 2; y = 1300 if SAFE else H - 330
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
                     FILL, DARK, alpha=a * clamp(q * 3), pad=(46, 8), radius=22)
            draw_text(img, (cx, y + 175), st.get("label", ""), font(FB, 44), fill=(255, 235, 235), alpha=a * q)
            y += 250
        if c.get("sub"):
            q = ease_out(prog(lt, 1.8, 0.5))
            draw_text(img, (cx, y + 30), c["sub"], font(FB, 52), fill=(255, 235, 235), alpha=a * q)


    # ---------- wide video card (user 4 Dec): b-roll full width, 16:9, centre of the screen ----------
    def _vid_wide(self, c):
        if "_vrw" not in c:
            vw, vh = _probe_size(self._vpath(c)); sc = max(VW_W * 1.1 / vw, VW_H * 1.1 / vh)
            c["_vrw"] = VidReader(self._vpath(c), int(vw * sc) // 2 * 2, int(vh * sc) // 2 * 2)
        return c["_vrw"]

    def card_vid(self, img, t, c):
        start, end = c["start"], c["end"]
        if t < start - 0.3 or t > end: return
        lt = t - start
        k = int(c.get("num", "1")) - 1
        side = 1 if k % 2 == 0 else -1                      # alternate entry side
        fin = ease_out(prog(t, start - 0.3, 0.45)); out = ease_out(prog(t, end - 0.35, 0.35))
        a = fin * (1 - out)
        if a <= 0.01: return
        # dark blurred backdrop from the clip itself
        fr = self._vid_wide(c).frame(max(0.0, lt + 0.3)).convert("RGB")
        if not hasattr(self, "_bgcache"): self._bgcache = {}
        key = (id(c), int(lt * 3))
        if key not in self._bgcache:
            bgi = fr.resize((W // 8, int(fr.height * W / fr.width) // 8)).filter(ImageFilter.GaussianBlur(4))
            bgi = self._cover(bgi, W, H).convert("RGBA")
            bgi.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 150)))
            self._bgcache = {key: bgi}
        b = self._bgcache[key]
        if a < 0.99: b = b.copy(); b.putalpha(int(255 * a))
        img.alpha_composite(b)
        # the clip: cover-crop to 16:9 full width, slow push-in or pull-out (alternating)
        z = 1.0 + 0.07 * (clamp(lt / max(1, end - start)) if k % 3 != 1 else 1 - clamp(lt / max(1, end - start)))
        cw, ch = int(VW_W / z), int(VW_H / z)
        fy = c.get("vfy", 0.5)
        x1 = (fr.width - cw) // 2; y1 = int(clamp(fy * fr.height - ch / 2, 0, fr.height - ch))
        win = fr.crop((x1, y1, x1 + cw, y1 + ch)).resize((VW_W, VW_H), Image.BILINEAR).convert("RGBA")
        slide = int(side * W * (1 - ease_out(prog(lt, -0.3, 0.45)))) - int(W * out)
        y0 = VW_Y
        if a < 0.99: win.putalpha(int(255 * a))
        img.alpha_composite(win, (slide, y0))
        d = ImageDraw.Draw(img)
        d.rectangle((slide, y0 - 6, slide + W, y0), fill=FILL + (int(255 * a),))
        d.rectangle((slide, y0 + VW_H, slide + W, y0 + VW_H + 6), fill=FILL + (int(255 * a),))
        if lt < 0.08:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - lt / 0.08)))))
        draw_text(img, (slide + W - 24, y0 + VW_H - 26), c.get("image_tag", self.s.get("image_tag", "सांकेतिक वीडियो")), font(FB, 28), fill=WHITE, anchor="rm", alpha=a * 0.9)
        # place tag, bottom-left on the clip
        pq = ease_out(prog(lt, 0.5, 0.4))
        box_text(img, slide + 40 + int(text_len(c["place"], font(FB, 40)) / 2 + 26), y0 + VW_H - 40, c["place"], font(FB, 40), WHITE, RED, alpha=a * pq, pad=(26, 6), radius=26)
        # number + headline banner over the clip's top edge
        st = ease_back(prog(lt, 0.15, 0.45))
        if st > 0.01:
            by = y0 - 60
            head = c.get("banner", " ".join(c["headline"]))
            fh = font(FB, 60)
            hw = int(text_len(head, fh)) + 60
            bx = max(30, W // 2 - (hw + 120) // 2)
            ban = Image.new("RGBA", (hw, 100), (0, 0, 0, 0))
            ImageDraw.Draw(ban).polygon([(0, 0), (hw, 0), (hw - 22, 100), (0, 100)], fill=FILL + (int(255 * a),))
            sw = int(hw * clamp(st))
            if sw > 2: img.alpha_composite(ban.crop((0, 0, sw, 100)), (bx + 110, by))
            if st > 0.95: draw_text(img, (bx + 140, by + 50), head, fh, fill=DARK, anchor="lm", alpha=a, shadow=False)
            r = int(64 * clamp(st, 0, 1.15))
            circ = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0))
            ImageDraw.Draw(circ).ellipse((4, 4, 2 * r + 4, 2 * r + 4), fill=RED + (int(255 * a),), outline=WHITE + (int(255 * a),), width=5)
            img.alpha_composite(circ, (bx + 70 - r, by + 50 - r))
            if st > 0.6: draw_text(img, (bx + 70, by + 50), c["num"], font(LATB, 64), fill=WHITE, alpha=a, shadow=False)
        # stats below the clip (video keeps playing full size)
        hold = c.get("image_hold", 2.2)
        stats = c.get("stats", [])
        xs = [W // 2] if len(stats) == 1 else [W // 4 + 20, 3 * W // 4 - 20]
        sy = y0 + VW_H + 95
        for kk, (stt, sx) in enumerate(zip(stats, xs)):
            q = ease_back(prog(lt, hold + 0.3 * kk, 0.5))
            if q <= 0.01: continue
            txt = stt["text"]
            f = font(LATB if stt.get("latin", True) else FB, int(min(stt.get("size", 110), 110) * clamp(q, 0, 1.12)))
            box_text(img, sx, sy, txt, f, FILL, DARK, alpha=a * clamp(q * 3), pad=(36, 6), radius=20)
            draw_text(img, (sx, sy + 92), stt.get("label", ""), font(FB, 40), fill=(255, 235, 235), alpha=a * clamp(q))
        if c.get("sub"):
            q = ease_out(prog(lt, hold + 0.8, 0.5))
            if q > 0.01:
                f = font(FB, 44); tw = int(text_len(c["sub"], f)) + 50
                band = Image.new("RGBA", (tw, 70), (0, 0, 0, int(170 * a * q)))
                bx2 = slide + W - 30 - tw; img.alpha_composite(band, (bx2, y0 + 64))
                draw_text(img, (bx2 + tw // 2, y0 + 99), c["sub"], f, fill=WHITE, alpha=a * q)

    # ---------- image-led card (news picture first, info card after) ----------
    def _img_assets(self, c):
        if "_img" not in c:
            if c.get("image"):
                p = c["image"] if os.path.isabs(c["image"]) else os.path.join(self.s.get("_dir", "."), c["image"])
                im = Image.open(p).convert("RGB")
            else:
                im = _video_still(self._vpath(c), c.get("video_still", 1.0))
            # blurred, darkened full-screen backdrop
            s = max(W / im.width, H / im.height)
            bg = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
            bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
            bg = bg.filter(ImageFilter.GaussianBlur(40)).convert("RGBA")
            bg = Image.alpha_composite(bg, Image.new("RGBA", (W, H), TINT + (150,)))
            c["_img"], c["_bg"] = im.convert("RGBA"), bg
        return c["_img"], c["_bg"]

    def _person(self, pe):
        """Square face crop of a person's portrait: "people": [{"img": "path", "name": "..", "face": [x0,y0,x1,y1] optional}]"""
        if "_im" not in pe:
            p = pe["img"] if os.path.isabs(pe["img"]) else os.path.join(self.s.get("_dir", "."), pe["img"])
            im = Image.open(p).convert("RGB")
            if pe.get("face"): im = im.crop(tuple(pe["face"]))
            else:  # top-centred square (portraits: face is near the top)
                sd = min(im.width, im.height); x = (im.width - sd) // 2; y = int(max(0, (im.height - sd) * 0.15))
                im = im.crop((x, y, x + sd, y + sd))
            pe["_im"] = im.resize((400, 400), Image.LANCZOS)
        return pe["_im"]

    def _vpath(self, c):
        v = c["video"]; return v if os.path.isabs(v) else os.path.join(self.s.get("_dir", "."), v)

    def _vid(self, c):
        """Reader for a card's b-roll video, decoded at a size that fits the picture frame."""
        if "_vr" not in c:
            vw, vh = _probe_size(self._vpath(c)); sc = min(1000 / vw, 1000 / vh)
            c["_vr"] = VidReader(self._vpath(c), int(vw * sc) // 2 * 2, int(vh * sc) // 2 * 2)
        return c["_vr"]

    # ---------- collage hook intro (needs image-led cards) ----------
    def _cover(self, im, w, h):
        s = max(w / im.width, h / im.height)
        r = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
        x, y = (r.width - w) // 2, (r.height - h) // 2
        return r.crop((x, y, x + w, y + h))

    def _collage_assets(self):
        if hasattr(self, "_col"): return self._col
        ims = [self._img_assets(c)[0] for c in self.cards]
        # montage can use its own text-free photos: "montage_images": [[path, stamp label], ...]
        mi = self.s.get("montage_images")
        mims = [Image.open(os.path.join(self.s.get("_dir", "."), pth)) for pth, _ in mi] if mi else ims
        self._mlabels = [lab for _, lab in mi] if mi else None
        full = [self._cover(im.convert("RGB"), int(W * 1.15), int(H * 1.15)).convert("RGBA") for im in mims]
        g = 14; m = 22
        w1 = (W - 2 * m - g) // 2; w2 = (W - 2 * m - 2 * g) // 3
        if len(ims) == 4:  # 2 x 2
            rects = [(m, 190, w1, 420), (m + w1 + g, 190, w1, 420),
                     (m, 190 + 420 + g, w1, 420), (m + w1 + g, 190 + 420 + g, w1, 420)]
        elif len(ims) >= 8:  # 3 rows for 8-10 stories: 3 / 4 / rest
            rows = [3, 4, len(ims) - 7]; hgt = 250 if SAFE else 278; rects = []; T0 = 230 if SAFE else 190
            for r, nr in enumerate(rows):
                wr = (W - 2 * m - (nr - 1) * g) // nr
                rects += [(m + i * (wr + g), T0 + r * (hgt + g), wr, hgt) for i in range(nr)]
        elif len(ims) >= 6:  # 3 on top, 3 or 4 below (6-7 stories)
            nb = len(ims) - 3; w4 = (W - 2 * m - (nb - 1) * g) // nb
            rects = [(m + i * (w2 + g), 190, w2, 430) for i in range(3)] + \
                    [(m + i * (w4 + g), 190 + 430 + g, w4, 410) for i in range(nb)]
        else:              # 2 on top, 3 below
            rects = [(m, 190, w1, 440), (m + w1 + g, 190, w1, 440),
                     (m, 190 + 440 + g, w2, 400), (m + w2 + g, 190 + 440 + g, w2, 400), (m + 2 * (w2 + g), 190 + 440 + g, w2, 400)]
        tiles = []
        for k, (im, (x, y, w, h)) in enumerate(zip(ims, rects)):
            tile = Image.new("RGBA", (w, h), WHITE + (255,))
            tile.alpha_composite(self._cover(im.convert("RGB"), w - 12, h - 12).convert("RGBA"), (6, 6))
            d = ImageDraw.Draw(tile)
            # label strip at the bottom
            lab = self.cards[k].get("tile", self.cards[k].get("banner", ""))
            f = font(FB, 40 if w > 400 else (34 if w > 300 else 26))
            lw = int(text_len(lab, f)) + 40
            d.polygon([(6, h - 70), (min(w - 6, lw + 26), h - 70), (min(w - 6, lw + 6), h - 10), (6, h - 10)], fill=FILL + (255,))
            _draw_runs(d, (24, h - 40), lab, f, DARK + (255,), "lm")
            # number badge
            br = 40 if h > 300 else 30
            d.ellipse((14, 14, 14 + 2 * br, 14 + 2 * br), fill=RED + (255,), outline=WHITE + (255,), width=4)
            _draw_runs(d, (14 + br, 14 + br), str(k + 1), font(LATB, 50 if br == 40 else 36), WHITE + (255,), "mm")
            tiles.append(((x, y, w, h), tile))
        self._col = (full, tiles)
        return self._col

    def intro_collage(self, img, t):
        e = self.intro_end
        if t > e + 0.1: return
        full, tiles = self._collage_assets()
        out = 1 - ease_out(prog(t, e - 0.35, 0.35))
        import math
        cut = self.s.get("montage_cut", 0.36)
        rep = self.s.get("montage_repeat", 1)
        mont_end = cut * len(full) * rep
        labels = self._mlabels or [c.get("tile", c.get("banner", "")) for c in self.cards]
        co = self.s.get("cold_open")
        if t < mont_end and co:
            # COLD OPEN hook: the top story's footage full-screen from frame 1 + BREAKING stamp + big headline
            if not hasattr(self, "_co_vr"):
                vp = co["video"] if os.path.isabs(co["video"]) else os.path.join(self.s.get("_dir", "."), co["video"])
                vw, vh = _probe_size(vp); sc = max(W / vw, H / vh) * 1.08
                self._co_vr = VidReader(vp, int(vw * sc) // 2 * 2, int(vh * sc) // 2 * 2)
            fr = self._co_vr.frame(t).convert("RGBA")
            z = 1.0 + 0.05 * clamp(t / max(0.1, mont_end))
            fr = fr.resize((int(fr.width * z), int(fr.height * z)), Image.BILINEAR)
            sh = 18 * math.exp(-t * 6)
            sx, sy = int(sh * math.sin(t * 70)), int(sh * math.cos(t * 60))
            img.alpha_composite(fr, ((W - fr.width) // 2 + sx, (H - fr.height) // 2 + sy))
            shade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(shade)
            for yy in range(0, H, 8):
                k2 = abs(yy - H * 0.45) / (H * 0.55); ds.rectangle((0, yy, W, yy + 8), fill=(0, 0, 0, int(40 + 120 * k2)))
            img.alpha_composite(shade)
            if t < 0.09:
                img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(230 * (1 - t / 0.09)))))
            stp = ease_back(prog(t, 0.05, 0.3))
            box_text(img, W // 2, 380 if SAFE else 330, co.get("kicker", "BREAKING"), font(LATB, max(12, int(96 * clamp(stp, 0, 1.15)))), RED, WHITE, pad=(40, 8), radius=8)
            if co.get("bignum"):
                # BIG NUMBER hook: a huge yellow number counts up fast, then lands with a punch
                tgt = int(co["bignum"]); cp = ease_out(prog(t, 0.1, 1.3))
                val = str(int(round(tgt * cp)))
                pz = 1.0 + 0.25 * math.exp(-max(0.0, t - 1.4) * 9) * (1 if t >= 1.4 else 0)
                fbig = font(LATB, int(330 * pz))
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                dl.text((W // 2, 610), val, font=fbig, fill=(0, 0, 0, 255), anchor="mm")
                img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(22)))
                img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
                ImageDraw.Draw(img).text((W // 2, 610), val, font=fbig, fill=FILL + (255,), anchor="mm", stroke_width=6, stroke_fill=DARK + (255,))
                hq = ease_back(prog(t, 1.35, 0.35))
                if hq > 0.01:
                    box_text(img, W // 2, 845, co["headline"], font(FB, max(12, int(84 * clamp(hq, 0, 1.12)))), RED, WHITE, pad=(36, 8), radius=10)
                sq = ease_out(prog(t, 1.7, 0.3))
                if sq > 0.01 and co.get("sub"):
                    box_text(img, W // 2, 960, co["sub"], font(FB, 54), DARK, WHITE, pad=(26, 4), radius=8, alpha=sq)
            else:
                hq = ease_back(prog(t, 0.25, 0.35))
                if hq > 0.01:
                    box_text(img, W // 2, 520, co["headline"], font(FB, max(12, int(110 * clamp(hq, 0, 1.12)))), FILL, DARK, pad=(40, 10), radius=14)
            box_text(img, W // 2, 265 if SAFE else 200, self.s.get("segment", "ताज़ा खबर"), font(FB, 54), WHITE, RED, pad=(28, 4), radius=6)
        if t < mont_end and not co:
            k = int(t / cut); lt = t - k * cut; ki = k % len(full)
            im = full[ki]
            z = 1.16 - 0.16 * ease_out(lt / cut)
            w, h = int(W * 1.15 * z / 1.12), int(H * 1.15 * z / 1.12)
            r = im.resize((w, h), Image.BILINEAR)
            sh = 22 * math.exp(-lt * 14)
            sx, sy = int(sh * math.sin(lt * 95)), int(sh * math.cos(lt * 80))
            img.alpha_composite(r, ((W - w) // 2 + sx, (H - h) // 2 + sy))
            img.alpha_composite(Image.new("RGBA", (W, H), (TINT[0] + 10, TINT[1], TINT[2], 95)))
            draw_text(img, (W // 2 + sx, 640 + sy), f"0{ki + 1}", font(LATB, 240), fill=YEL)
            st = ease_back(prog(lt, 0.02, 0.18))
            lab = labels[ki] if labels[ki] else self.s.get("segment", "ताज़ा खबर")
            box_text(img, W // 2 + sx, 860 + sy, lab, font(FB, max(12, int(78 * clamp(st, 0, 1.15)))), RED, WHITE, pad=(36, 6), radius=6)
            box_text(img, W // 2, 265 if SAFE else 200, self.s.get("segment", "ताज़ा खबर"), font(FB, 54), WHITE, RED, pad=(28, 4), radius=6)
            if lt < 0.07:  # white flash on every cut
                img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - lt / 0.07)))))
        bi = self.s.get("brand_intro")
        if bi and t < bi.get("dur", 2.5):
            # BRAND INTRO hook: our logo-reveal clip (sped up) full-screen, fading into the hook visuals
            if not hasattr(self, "_bi_vr"):
                vp = bi["video"] if os.path.isabs(bi["video"]) else os.path.join(self.s.get("_dir", "."), bi["video"])
                vw, vh = _probe_size(vp); sc = max(W / vw, H / vh)
                self._bi_vr = VidReader(vp, int(vw * sc) // 2 * 2, int(vh * sc) // 2 * 2)
            fr = self._bi_vr.frame(min(t, bi.get("dur", 2.5) - 0.05)).convert("RGBA")
            fo = 1 - clamp((t - (bi.get("dur", 2.5) - 0.3)) / 0.3)
            if fo < 1: fr.putalpha(int(255 * fo))
            img.alpha_composite(fr, ((W - fr.width) // 2, (H - fr.height) // 2))
        if t < mont_end:
            # kinetic hook question: words slam in on their times, wrapped into lines
            hw = self.s.get("hook_words", [])
            shown = [(wd, ts) for wd, ts in hw if t >= ts]
            if shown:
                f = font(FB, 92); lines = [[]]; lw = 0
                for wd, ts in shown:
                    adv = text_len(wd + " ", f)
                    if lw + adv > (W - 220 if SAFE else W - 120) and lines[-1]:
                        lines.append([]); lw = 0
                    lines[-1].append((wd, ts, adv)); lw += adv
                lines = lines[-2:]
                y = 1110 if SAFE else 1180
                for ln in lines:
                    tot = sum(a for _, _, a in ln); x = (W - tot) / 2
                    band = Image.new("RGBA", (int(tot + 50), 130), (0, 0, 0, 170))
                    img.alpha_composite(band, (int(x - 25), y - 65))
                    for wd, ts, adv in ln:
                        s = 1.0 + 0.6 * (1 - ease_out(prog(t, ts, 0.14)))
                        last = (wd, ts) == shown[-1]
                        draw_text(img, (x + adv / 2 - text_len(" ", f) / 2, y), wd, font(FB, int(92 * s)), fill=YEL if last else WHITE)
                        x += adv
                    y += 140
            return
        lt = t - mont_end
        if lt < 0.09:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(230 * (1 - lt / 0.09)))))
        # tiles pop in, staggered
        for k, ((x, y, w, h), tile) in enumerate(tiles):
            p = ease_back(prog(lt, 0.08 * k, 0.45))
            if p <= 0.01: continue
            s = clamp(p, 0, 1.15)
            hl = self.s.get("tile_highlights", [])
            glow = k < len(hl) and hl[k][0] <= t < hl[k][1]
            tw, th = int(w * s * (1.04 if glow else 1.0)), int(h * s * (1.04 if glow else 1.0))
            r = tile.resize((max(1, tw), max(1, th)), Image.BILINEAR)
            if out < 0.99: r.putalpha(r.getchannel("A").point(lambda v: int(v * out)))
            cx, cy = x + w // 2, y + h // 2
            if glow:
                gl = Image.new("RGBA", (tw + 24, th + 24), FILL + (int(230 * out),))
                img.alpha_composite(gl, (cx - tw // 2 - 12, cy - th // 2 - 12))
            img.alpha_composite(r, (cx - tw // 2, cy - th // 2))
        # title slam
        q = prog(lt, 0.35, 0.35)
        if q > 0:
            sc = 1.0 + 1.2 * (1 - ease_out(q))
            f = font(FB, int(150 * sc)); f5 = font(LATB, int(200 * sc))
            nn = str(len(self.cards)); ct = self.s.get("collage_title", "बड़ी खबरें")
            w5, wt = text_len(nn, f5), text_len(ct, f)
            x0 = W / 2 - (w5 + 30 * sc + wt) / 2
            draw_text(img, (x0, 1100 if SAFE else 1190), nn, f5, fill=YEL, anchor="lm", alpha=out * clamp(q * 2))
            draw_text(img, (x0 + w5 + 30 * sc, 1100 if SAFE else 1190), ct, f, anchor="lm", alpha=out * clamp(q * 2))
        r = ease_out(prog(lt, 0.8, 0.4))
        if r > 0.01:
            box_text(img, W // 2 - 50, 1230 if SAFE else 1370, self.s.get("intro_badge", "फटाफट अपडेट"), font(FB, 84), FILL, DARK, alpha=out, skew_in=r, pad=(40, 6))
            # stopwatch
            cx, cy, R = W // 2 + 290, (1230 if SAFE else 1370), 62
            sw = Image.new("RGBA", (2 * R + 30, 2 * R + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(sw)
            o = 15
            d.rectangle((R + o - 12, 0, R + o + 12, 18), fill=WHITE + (int(255 * out),))
            d.ellipse((o, 20, o + 2 * R, 20 + 2 * R), fill=WHITE + (int(255 * out),), outline=RED + (int(255 * out),), width=8)
            import math
            ang = (t * 2.0) % (2 * math.pi) - math.pi / 2
            hx, hy = o + R + int((R - 16) * math.cos(ang)), 20 + R + int((R - 16) * math.sin(ang))
            d.line((o + R, 20 + R, hx, hy), fill=RED + (int(255 * out),), width=7)
            img.alpha_composite(sw, (cx - R - o, cy - R - 20))
        u = ease_out(prog(lt, 1.1, 0.4))
        if not SAFE: draw_text(img, (W // 2, 1490), self.s["date"] + "  •  Cockroach Biceps", font(FB, 44), fill=(255, 225, 225), alpha=u * out)
        # comment-bait sticker: tilted, bouncing, with a drawn down-arrow (no emoji font needed)
        cs = self.s.get("comment_sticker", "आपका जवाब comment में")
        if cs:
            p = ease_back(prog(lt, 1.3, 0.45))
            if p > 0.01:
                bob = 6 * math.sin(lt * 7)
                f = font(FB, 50); tw = int(text_len(cs, f)) + 130
                st = Image.new("RGBA", (tw, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
                d.rounded_rectangle((0, 0, tw - 1, 109), 26, fill=WHITE + (255,), outline=RED + (255,), width=6)
                _draw_runs(d, (30, 55), cs, f, DARK + (255,), "lm")
                ax = tw - 62
                d.polygon([(ax - 22, 40), (ax + 22, 40), (ax, 78)], fill=RED + (255,)); d.rectangle((ax - 8, 18, ax + 8, 42), fill=RED + (255,))
                st = st.rotate(-4, resample=Image.BICUBIC, expand=True)
                sc = clamp(p, 0, 1.15)
                st = st.resize((max(1, int(st.width * sc)), max(1, int(st.height * sc))), Image.BILINEAR)
                if out < 0.99: st.putalpha(st.getchannel("A").point(lambda v: int(v * out)))
                if SAFE and st.width > 840: st = st.resize((840, int(st.height * 840 / st.width)), Image.BILINEAR)
                img.alpha_composite(st, ((SAFE_CX if SAFE else W // 2) - st.width // 2, int((1335 if SAFE else 1622) + bob - st.height // 2)))

    def card_img(self, img, t, c):
        start, end = c["start"], c["end"]
        if t < start - 0.3 or t > end: return
        im, bgim = self._img_assets(c)
        if c.get("video"):  # b-roll clip plays inside the picture frame
            im = self._vid(c).frame(max(0.0, t - start + 0.3)).convert("RGBA")
        fin = ease_out(prog(t, start - 0.3, 0.4))          # backdrop fade in
        out = ease_out(prog(t, end - 0.35, 0.35))
        a = fin * (1 - out)
        if a <= 0.01: return
        lt = t - start
        hold = c.get("image_hold", 3.2)
        sh = ease_out(prog(lt, hold, 0.6))                  # 0 = big picture, 1 = picture up + info card
        # backdrop
        b = bgim if a >= 0.99 else bgim.copy()
        if a < 0.99: b.putalpha(b.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(b)
        # picture with slow zoom (Ken Burns), framed
        zoom = 1.0 + 0.06 * clamp(lt / max(1, end - start))
        hA, hB = (760, 480) if SAFE else (1000, 640)
        hh = int((hA + (hB - hA) * sh) * zoom)
        ww = int(im.width * hh / im.height)
        if ww > 1000:  # landscape pictures: fit the width instead
            hh = int(hh * 1000 / ww); ww = 1000
        cy = int(700 + (545 - 700) * sh) if SAFE else int(820 + (590 - 820) * sh)
        dx = -int(W * out)
        pop = ease_back(prog(lt, -0.2, 0.5))
        hh2, ww2 = int(hh * (0.9 + 0.1 * clamp(pop, 0, 1.1))), int(ww * (0.9 + 0.1 * clamp(pop, 0, 1.1)))
        pic = im.resize((max(1, ww2), max(1, hh2)), Image.BILINEAR)
        frame = Image.new("RGBA", (ww2 + 16, hh2 + 16), (255, 255, 255, int(235 * a)))
        if a < 0.99: pic.putalpha(int(255 * a))
        frame.alpha_composite(pic, (8, 8))
        x0, y0 = W // 2 - frame.width // 2 + dx, cy - frame.height // 2
        sha = Image.new("RGBA", (frame.width + 40, frame.height + 40), (0, 0, 0, 0))
        ImageDraw.Draw(sha).rectangle((20, 26, frame.width + 20, frame.height + 26), fill=(0, 0, 0, int(120 * a)))
        img.alpha_composite(sha.filter(ImageFilter.GaussianBlur(12)), (x0 - 20, y0 - 20))
        img.alpha_composite(frame, (x0, y0))
        # "सांकेतिक तस्वीर" tag, bottom-right of picture
        draw_text(img, (x0 + frame.width - 14, y0 + frame.height - 30), c.get("image_tag", self.s.get("image_tag", "सांकेतिक तस्वीर")), font(FB, 28),
                  fill=WHITE, anchor="rm", alpha=a * 0.9)
        # people in the story: real (free-licence) portraits in round frames, 1 = single, 2 = face-off "VS"
        ppl = c.get("people") or []
        if ppl:
            pp = ease_back(prog(lt, 0.35, 0.5))
            if pp > 0.01:
                base = min(150, frame.height * 0.3) if len(ppl) == 1 else min(128, frame.width * 0.2, frame.height * 0.3)
                R = int(base * clamp(pp, 0, 1.15)); fsz = max(22, int(base * 0.28))
                by = y0 + frame.height - 40
                xs = [x0 + 40 + R] if len(ppl) == 1 else [x0 + 30 + R, x0 + frame.width - 30 - R]
                for k, (pe, cx) in enumerate(zip(ppl, xs)):
                    ph = self._person(pe)
                    circ = Image.new("RGBA", (2 * R + 16, 2 * R + 16), (0, 0, 0, 0)); dc = ImageDraw.Draw(circ)
                    dc.ellipse((0, 0, 2 * R + 15, 2 * R + 15), fill=(RED if k == 0 else (30, 90, 200)) + (int(255 * a),))
                    face = ph.resize((2 * R, 2 * R), Image.LANCZOS)
                    mk = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(mk).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=int(255 * a))
                    circ.paste(face, (8, 8), mk)
                    img.alpha_composite(circ, (int(cx - R - 8), int(by - 2 * R - 8)))
                    box_text(img, int(cx), int(by + 34), pe["name"], font(FB, fsz), WHITE, RED if k == 0 else (30, 90, 200), alpha=a, pad=(18, 4), radius=10)
                if len(ppl) == 2:
                    draw_text(img, (x0 + frame.width // 2, by - R), "VS", font(LATB, int(base * 0.85 * clamp(pp, 0, 1.1))), fill=YEL, alpha=a)
                draw_text(img, (x0 + 18, y0 + 30), "फ़ाइल फोटो", font(FB, 26), fill=WHITE, anchor="lm", alpha=a * 0.85)
        # number sticker + headline banner over the picture's top edge
        st = ease_back(prog(lt, 0.15, 0.45))
        if st > 0.01:
            by = y0 + 10
            head = c.get("banner", " ".join(c["headline"]))
            fh = font(FB, 58)
            hw = int(text_len(head, fh)) + 60
            bx = max(40, W // 2 - (hw + 120) // 2) + dx
            ban = Image.new("RGBA", (hw, 96), (0, 0, 0, 0))
            ImageDraw.Draw(ban).polygon([(0, 0), (hw, 0), (hw - 22, 96), (0, 96)], fill=FILL + (int(255 * a),))
            sw = int(hw * clamp(st))
            if sw > 2: img.alpha_composite(ban.crop((0, 0, sw, 96)), (bx + 110, by))
            if st > 0.95:
                draw_text(img, (bx + 140, by + 48), head, fh, fill=DARK, anchor="lm", alpha=a, shadow=False)
            r = int(62 * clamp(st, 0, 1.15))
            circ = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0))
            ImageDraw.Draw(circ).ellipse((4, 4, 2 * r + 4, 2 * r + 4), fill=RED + (int(255 * a),), outline=WHITE + (int(255 * a),), width=5)
            img.alpha_composite(circ, (bx + 70 - r, by + 48 - r))
            if st > 0.6:
                draw_text(img, (bx + 70, by + 48), c["num"], font(LATB, 64), fill=WHITE, alpha=a, shadow=False)
        # info card below the picture
        if sh > 0.01:
            q0 = 1.0 - sh
            yb = (870 if SAFE else 1010) + int(120 * q0)
            box_text(img, W // 2 + dx, yb - 50, c["place"], font(FB, 40), WHITE, RED, alpha=a * sh, pad=(26, 6), radius=26)
            stats = c.get("stats", [])
            xs = [W // 2] if len(stats) == 1 else [W // 4 + 20, 3 * W // 4 - 20]
            for k, (stt, sx) in enumerate(zip(stats, xs)):
                q = ease_out(prog(lt, hold + 0.3 + 0.3 * k, 0.9))
                if q <= 0.01: continue
                txt = stt["fmt"].format(stt["value"] * q) if "value" in stt else stt["text"]
                f = font(LATB if stt.get("latin", True) else FB, min(stt.get("size", 110), 100 if len(stats) > 1 else 120))
                box_text(img, sx + dx, yb + 90, txt, f, FILL, DARK, alpha=a * clamp(q * 3), pad=(36, 6), radius=20)
                draw_text(img, (sx + dx, yb + 190), stt.get("label", ""), font(FB, 40), fill=(255, 235, 235), alpha=a * q)
            if c.get("sub"):
                q = ease_out(prog(lt, hold + 0.9, 0.5))
                draw_text(img, (W // 2 + dx, yb + 280), c["sub"], font(FB, 50), fill=WHITE, alpha=a * q)

    def lower_third(self, img, t, start, end):
        if t < start or t > end: return
        p = ease_out(prog(t, start, 0.5)) * (1 - ease_out(prog(t, end - 0.4, 0.4)))
        x = int(-720 + 780 * p); y = 1140 if SAFE else H - 480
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
            box_text(img, W // 2, 1090, self.s.get("intro_badge", "फटाफट अपडेट"), font(FB, 76), FILL, DARK, alpha=out, skew_in=r)
        u = ease_out(prog(t, 1.2, 0.4))
        draw_text(img, (W // 2, 1230), self.s["date"], font(FB, 48), fill=(255, 220, 220), alpha=u * out)

    def outro(self, img, t):
        o = self.outro_start
        if t < o: return
        s = ease_back(prog(t, o + 0.05, 0.6))
        paste_scaled(img, self.logo, W // 2, 600, 0.9 * clamp(s, 0, 1.2))
        q = ease_out(prog(t, o + 0.4, 0.5))
        draw_text(img, (W // 2, 940 + int(40 * (1 - q))), "रोज़ की खबरें, फटाफट", font(FB, 70), alpha=q)
        r = ease_out(prog(t, o + 0.7, 0.4))
        if r > 0.01:
            box_text(img, W // 2, 1090, "Follow करें", font(FB, 80), FILL, DARK, skew_in=r)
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
        (self.intro_collage if self.s.get("intro_style") == "collage" else self.intro)(img, t)
        for c in self.cards:
            if c.get("video") and SAFE and self.s.get("video_wide", True): self.card_vid(img, t, c)
            else: (self.card_img if (c.get("image") or c.get("video")) else self.card)(img, t, c)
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
    spec["_dir"] = os.path.dirname(os.path.abspath(sys.argv[1]))
    if len(sys.argv) > 3 and sys.argv[3] == "--preview":
        r = Reel(spec)
        ts = [float(x) for x in sys.argv[4].split(",")]
        ims = [r.frame(t).resize((270, 480)) for t in ts]
        s = Image.new("RGB", (270 * len(ims), 480))
        for i, im in enumerate(ims): s.paste(im, (i * 270, 0))
        s.save(sys.argv[2]); print("preview", sys.argv[2])
    else:
        render(spec, sys.argv[2]); print("done", sys.argv[2])
