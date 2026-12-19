"""Daily News Reel (1 main + 2 short), 9:16. Anchor keyed from green screen at the bottom, GFX panel on top,
Devanagari captions inside the Shorts safe zone (y <= 1390). Logo v2.
python3 render_daily.py <workdir>   (workdir has voice_cut.mp4, caps.json, cards.json, footage clips)"""
import sys, os, json, subprocess as sp, numpy as np
from PIL import Image, ImageDraw, ImageFont

WD = sys.argv[1]
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
BR = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/"
W, H, FPS = 1080, 1920, 30
PX, PY, PW, PH = 40, 330, 1000, 520          # GFX panel
CAP_Y = 902; SHIFT = 150                     # captions centre, anchor pushed down
COL = {"W": (255, 255, 255), "Y": (255, 205, 0), "R": (255, 70, 70), "G": (80, 220, 120)}
INK = (8, 10, 18)
KH = S + "/fonts/Khand.ttf"; INTER = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"

def F(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
_fc = {}
def fnt(n, lat):
    k = (n, lat)
    if k not in _fc: _fc[k] = F(INTER, int(n * 0.72)) if lat else F(KH, n)
    return _fc[k]
def runs(s):
    out = []
    for ch in s:
        if "\u0900" <= ch <= "\u097f": lat = False
        elif (ch.isascii() and ch.isalnum()) or ch in "→+=%": lat = True
        else: lat = out[-1][1] if out else False
        if out and out[-1][1] == lat: out[-1][0] += ch
        else: out.append([ch, lat])
    return out
_d = ImageDraw.Draw(Image.new("L", (1, 1)))
def tw(s, n): return sum(_d.textlength(t, font=fnt(n, l)) for t, l in runs(s))
def mtext(d, cx, cy, s, n, fill, stroke=0):
    x = cx - tw(s, n) / 2
    for t, l in runs(s):
        f = fnt(n, l); d.text((x, cy), t, font=f, fill=fill, anchor="lm", stroke_width=stroke, stroke_fill=INK)
        x += d.textlength(t, font=f)

# ---------- static background ----------
def background():
    y = np.linspace(0, 1, H)[:, None, None]
    top = np.array([16, 22, 48]); bot = np.array([4, 6, 14])
    bg = (top * (1 - y) + bot * y) * np.ones((1, W, 1))
    im = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    for gx in range(0, W, 60): d.line([(gx, 300), (gx, 900)], fill=(255, 255, 255, 10))
    # brand bar (below the Shorts top UI)
    d.rectangle([0, 222, W, 226], fill=(255, 153, 51)); d.rectangle([0, 226, W, 230], fill=(255, 255, 255)); d.rectangle([0, 230, W, 234], fill=(19, 136, 8))
    logo = Image.open(BR + "logo.png").convert("RGBA").resize((76, 76), Image.LANCZOS)
    im.alpha_composite(logo, (40, 242))
    d.text((130, 280), "CockroachBiceps", font=F(INTER, 36), fill=(255, 255, 255), anchor="lm")
    s = "आज की 3 ख़बरें · 17 Dec"
    x = W - 40 - tw(s, 46)
    for t, l in runs(s):
        f = fnt(46, l); d.text((x, 282), t, font=f, fill=(255, 205, 0), anchor="lm"); x += d.textlength(t, font=f)
    return im

def panel_base(tag):
    im = Image.new("RGBA", (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, PW - 1, PH - 1], 28, fill=(14, 18, 34, 235), outline=(255, 205, 0, 255), width=3)
    if tag:
        w = tw(tag, 40) + 44
        d.rounded_rectangle([24, -2, 24 + w, 54], 14, fill=(215, 25, 40, 255))
        mtext(d, 24 + w / 2, 27, tag, 40, (255, 255, 255))
    return im

def layout(rows):
    """rows: [t, text, colour, size] -> y centres and scaled sizes so they fit the panel."""
    avail = PH - 90 - 30
    sizes = [r[3] for r in rows]
    for _ in range(40):
        hs = [s * 1.12 for s in sizes]
        widest = max(tw(r[1], s) for r, s in zip(rows, sizes))
        if sum(hs) <= avail and widest <= PW - 70: break
        sizes = [s * 0.95 for s in sizes]
    hs = [s * 1.12 for s in sizes]; y = 90 + (avail - sum(hs)) / 2
    out = []
    for r, s, h in zip(rows, sizes, hs): out.append((y + h / 2, int(s))); y += h
    return out

class Card:
    def __init__(self, c):
        self.t0, self.t1, self.tag = c["t0"], c["t1"], c.get("tag", "")
        self.video = c.get("video"); self.rows = c.get("rows", [])
        self.base = panel_base(self.tag)
        self.lay = layout(self.rows) if self.rows else []
        self.rimg = []
        for (t, txt, col, _), (cy, sz) in zip(self.rows, self.lay):
            im = Image.new("RGBA", (PW, int(sz * 1.5)), (0, 0, 0, 0))
            mtext(ImageDraw.Draw(im), PW / 2, im.height / 2, txt, sz, COL[col], stroke=2)
            self.rimg.append((t, im, cy))
        if self.video:
            n = int(round((self.t1 - self.t0) * FPS)) + 2
            raw = sp.run(["ffmpeg", "-v", "error", "-ss", str(self.video["ss"]), "-i", self.video["src"], "-frames:v", str(n),
                          "-vf", f"scale={PW}:-2,crop={PW}:{PH},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
            self.frames = np.frombuffer(raw, np.uint8).reshape(-1, PH, PW, 3)
            m = Image.new("L", (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, PW - 1, PH - 1], 28, fill=255)
            self.vmask = m
    def render(self, t):
        if self.video:
            k = min(int((t - self.t0) * FPS), len(self.frames) - 1)
            im = Image.fromarray(self.frames[k]).convert("RGBA"); im.putalpha(self.vmask)
            d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, PW - 1, PH - 1], 28, outline=(255, 205, 0, 255), width=3)
            return im
        im = self.base.copy()
        for ts, rim, cy in self.rimg:
            if t < ts: continue
            a = min(1.0, (t - ts) / 0.25); dy = int((1 - a) * 24)
            r = rim if a >= 1 else Image.blend(Image.new("RGBA", rim.size, (0, 0, 0, 0)), rim, a)
            im.alpha_composite(r, (0, int(cy - rim.height / 2 + dy)))
        return im

def caption_chunks(caps):
    out = []
    for a, b, txt in caps:
        ws = txt.split(); groups = []; g = []
        for w in ws:
            g.append(w)
            if len(g) >= 4 or w.endswith(",") or w.endswith(":"): groups.append(" ".join(g)); g = []
        if g: groups.append(" ".join(g))
        L = sum(len(x) for x in groups); t = a
        for x in groups:
            dt = (b - a) * len(x) / L; out.append((t, t + dt, x)); t += dt
    return out

def cap_img(txt):
    n = 66
    while tw(txt, n) > 940: n -= 2
    w = int(tw(txt, n)) + 60
    im = Image.new("RGBA", (w, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 8, w - 1, 102], 22, fill=(0, 0, 0, 185))
    mtext(d, w / 2, 55, txt, n, (255, 255, 255), stroke=0)
    return im

def key(fr):
    f = fr.astype(np.int16); r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mx = np.maximum(r, b); d = g - mx
    a = np.clip((60 - d) / 35.0, 0, 1).astype(np.float32)
    g2 = np.where(d > 0, np.minimum(g, mx + 6), g)
    out = np.stack([r, g2, b], -1).astype(np.float32)
    return out, a[..., None]

def main():
    caps = json.load(open(WD + "/caps.json")); cards = [Card(c) for c in json.load(open(WD + "/cards.json"))]
    chunks = caption_chunks(caps); cimg = {}
    bg = np.array(background().convert("RGB")).astype(np.float32)
    dur = float(sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", WD + "/voice_cut.mp4"], capture_output=True, text=True).stdout)
    N = int(dur * FPS)
    dec = sp.Popen(["ffmpeg", "-v", "error", "-i", WD + "/voice_cut.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", WD + "/video_noaudio.mp4"], stdin=sp.PIPE)
    for i in range(N):
        t = i / FPS
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        frame = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
        card = next((c for c in cards if c.t0 <= t < c.t1), None)
        if card:
            p = card.render(t); a = min(1.0, (t - card.t0) / 0.2)
            if a < 1: p = Image.blend(Image.new("RGBA", p.size, (0, 0, 0, 0)), p, a)
            frame.alpha_composite(p, (PX, PY))
        base = np.array(frame.convert("RGB")).astype(np.float32)
        fg, al = key(fr[:H - SHIFT])
        reg = base[SHIFT:]
        base[SHIFT:] = reg * (1 - al) + fg * al
        out = Image.fromarray(base.astype(np.uint8)).convert("RGBA")
        ch = next((c for c in chunks if c[0] <= t < c[1]), None)
        if ch:
            if ch[2] not in cimg: cimg[ch[2]] = cap_img(ch[2])
            ci = cimg[ch[2]]; out.alpha_composite(ci, (int(W / 2 - ci.width / 2), int(CAP_Y - 55)))
        enc.stdin.write(np.array(out.convert("RGB")).tobytes())
        if i % 300 == 0: print(f"{t:.1f}/{dur:.1f}", flush=True)
    enc.stdin.close(); enc.wait(); dec.kill()

if __name__ == "__main__":
    main()
