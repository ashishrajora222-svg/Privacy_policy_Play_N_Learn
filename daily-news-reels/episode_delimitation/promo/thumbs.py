"""Delimitation (UP) long-video thumbnails, 16:9.
A = Sunday Show look (navy-maroon + UP heritage skyline, map with the line and Ballia ring)
B = bold red/yellow news look (radial burst, map panel, brush banner, drawn props)
python3 thumbs.py  -> thumb_A.jpg, thumb_B.jpg (1280x720) + _full.png (1920x1080)"""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
W, H = 1920, 1080
YEL, RED, WHITE, INK = (255, 214, 10), (225, 20, 35), (255, 255, 255), (10, 12, 20)
KH = HERE + "/fonts/Khand.ttf"; MU = HERE + "/fonts/Mukta.ttf"; INTER = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
MAP = HERE + "/final/up_map_ballia.png"; BALLIA = (1070, 872)
LOGO = Image.open("/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/logo.png").convert("RGBA")

def F(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def text(d, xy, s, path, n, fill, anchor="lm", stroke=0, sc=INK):
    d.text(xy, s, font=F(path, n), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sc)
def tlen(s, path, n): return ImageDraw.Draw(Image.new("L", (1, 1))).textlength(s, font=F(path, n))

def outline(a, r, col):
    al = np.asarray(a.getchannel("A")); k = np.ones((2 * r + 1, 2 * r + 1), np.uint8)
    import cv2
    big = cv2.dilate(al, k); o = Image.new("RGBA", a.size, col + (0,)); o.putalpha(Image.fromarray(big))
    o.alpha_composite(a); return o

def pad(a, p):
    b = Image.new("RGBA", (a.width + 2 * p, a.height + 2 * p), (0, 0, 0, 0)); b.alpha_composite(a, (p, p)); return b

def map_crop(cx, cy, w, h, out_w, out_h):
    im = Image.open(MAP).convert("RGBA"); bg = Image.new("RGBA", im.size, (250, 247, 235, 255)); bg.alpha_composite(im)
    c = bg.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((out_w, out_h), Image.LANCZOS)
    s = out_w / w; return c.convert("RGBA"), (lambda x, y: ((x - (cx - w / 2)) * s, (y - (cy - h / 2)) * s))

def boundary(d, pts, width=12):
    d.line(pts, fill=(255, 40, 50), width=width, joint="curve")

def shadowed(img, layer, pos, blur=18, off=(14, 18), alpha=170):
    sh = Image.new("RGBA", (layer.width + 80, layer.height + 80), (0, 0, 0, 0))
    m = layer.getchannel("A").point(lambda v: min(alpha, v)); blk = Image.new("RGBA", layer.size, (0, 0, 0, 255)); blk.putalpha(m)
    sh.alpha_composite(blk, (40, 40)); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(sh, (pos[0] - 40 + off[0], pos[1] - 40 + off[1])); img.alpha_composite(layer, pos)

def map_panel(pw, ph, zoom_w=560):
    m, tr = map_crop(880, 800, zoom_w, zoom_w * ph / pw, pw, ph)
    d = ImageDraw.Draw(m)
    # a hand-drawn red "line" slicing across UP, and Ballia ring
    rng = np.random.default_rng(4); pts = []
    for k in range(14):
        x = 640 + k * 34; y = 640 + 230 * (k / 13) + 25 * math.sin(k * 1.3) + rng.normal() * 6
        pts.append(tr(x, y))
    boundary(d, pts, 11)
    bx, by = tr(*BALLIA); r = 44
    d.ellipse((bx - r, by - r, bx + r, by + r), outline=YEL, width=9)
    fr = Image.new("RGBA", (pw + 16, ph + 16), WHITE + (255,)); fr.alpha_composite(m, (8, 8))
    return fr, (bx + 8, by + 8)

# ---------------- A: Sunday Show look ----------------
def build_A():
    img = Image.open(HERE + "/final/bg.png").convert("RGBA")
    y, x = np.mgrid[0:H, 0:W]
    spot = np.exp(-(((x - W * 0.3) / 600) ** 2 + ((y - H * 0.5) / 520) ** 2))[..., None]
    arr = np.clip(np.asarray(img, np.float32)[..., :3] + spot * np.array([40, 46, 80]), 0, 255).astype(np.uint8)
    img = Image.fromarray(arr).convert("RGBA")
    # map panel right, slight tilt
    pnl, (bx, by) = map_panel(780, 540)
    pr = pnl.rotate(-4, expand=True, resample=Image.BICUBIC)
    shadowed(img, pr, (1040, 405))
    d = ImageDraw.Draw(img)
    # Ballia label near ring (approx after rotation)
    text(d, (1040 + bx - 70, 400 + by + 118), "Ballia", KH, 72, YEL, "mm", stroke=7)
    # anchor left
    a = Image.open(HERE + "/thumbs_delim/a24.png"); s = 1020 / a.height; a = a.resize((int(a.width * s), 1020), Image.LANCZOS)
    a = outline(pad(a, 12), 9, WHITE)
    img.alpha_composite(a, (-60, H - a.height + 18))
    d = ImageDraw.Draw(img)
    # headline
    text(d, (1010, 150), "आपकी सीट", KH, 196, YEL, stroke=10)
    text(d, (1010, 330), "बदलेगी?", KH, 196, WHITE, stroke=10)
    # badge
    bt = "UP: 80 → 120"; n = 64; w = tlen(bt, INTER, n) + 60
    d.rounded_rectangle((1060, 880, 1060 + w, 990), 18, fill=RED, outline=WHITE, width=5)
    text(d, (1090, 935), bt, INTER, n, WHITE)
    img.alpha_composite(LOGO.resize((120, 120), Image.LANCZOS), (W - 150, 24))
    return img

# ---------------- B: bold red/yellow ----------------
def build_B():
    y, x = np.mgrid[0:H, 0:W]; dd = np.clip(np.sqrt(((x - W * 0.55) / W) ** 2 + ((y - H * 0.45) / H) ** 2) * 2.0, 0, 1)[..., None]
    img = Image.fromarray((np.array([235, 30, 30]) * (1 - dd) + np.array([70, 0, 4]) * dd).astype(np.uint8)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); cx, cy = W * 0.55, H * 0.45
    for k in range(28):
        a0 = k * 2 * math.pi / 28; a1 = a0 + math.pi / 56
        d.polygon([(cx, cy), (cx + 2600 * math.cos(a0), cy + 2600 * math.sin(a0)), (cx + 2600 * math.cos(a1), cy + 2600 * math.sin(a1))], fill=(255, 120, 90, 24))
    img.alpha_composite(L)
    # map panel centre-right
    pnl, (bx, by) = map_panel(900, 520, 600)
    shadowed(img, pnl.rotate(3, expand=True, resample=Image.BICUBIC), (760, 330))
    # drawn props: pencil + scissors (the line being drawn / cut)
    P = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(P)
    px, py = 1590, 760
    pd.polygon([(px, py), (px + 260, py - 260), (px + 300, py - 220), (px + 40, py + 40)], fill=(255, 196, 30), outline=INK, width=6)
    pd.polygon([(px, py), (px + 40, py + 40), (px - 30, py + 70)], fill=(240, 210, 170), outline=INK, width=5)
    pd.polygon([(px - 30, py + 70), (px - 10, py + 50), (px - 5, py + 60)], fill=INK)
    pd.polygon([(px + 260, py - 260), (px + 300, py - 220), (px + 330, py - 250), (px + 290, py - 290)], fill=(240, 120, 150), outline=INK, width=5)
    img.alpha_composite(P)
    # anchor right? -> left, thinking pose
    a = Image.open(HERE + "/thumbs_delim/a13.png"); s = 900 / a.height; a = a.resize((int(a.width * s), 900), Image.LANCZOS)
    a = outline(pad(a, 12), 9, WHITE)
    img.alpha_composite(a, (-40, H - a.height + 12))
    d = ImageDraw.Draw(img)
    # top tag + huge headline
    t = "DELIMITATION"; n = 170
    while tlen(t, INTER, n) > 1060: n -= 4
    Lh = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); ld = ImageDraw.Draw(Lh)
    text(ld, (1220 + 14, 175 + 14), t, INTER, n, (0, 0, 0, 230), "mm", stroke=14, sc=(0, 0, 0))
    text(ld, (1220, 175), t, INTER, n, YEL, "mm", stroke=14, sc=(0, 0, 0))
    img.alpha_composite(Lh.rotate(3, resample=Image.BICUBIC), (0, -20))
    # black brush banner
    parts = [("आपकी सीट पर ", WHITE), ("नई लकीर!", YEL)]; n = 92
    tw_ = sum(tlen(s_, KH, n) for s_, _ in parts); bw = tw_ + 90; x0 = 1220 - bw / 2; yb = 880
    rng = np.random.default_rng(3); B = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(B)
    top = [(x0 + i * bw / 30, yb + rng.uniform(-10, 10)) for i in range(31)]
    bot = [(x0 + bw - i * bw / 30, yb + 140 + rng.uniform(-10, 10)) for i in range(31)]
    bd.polygon([(x0 - 25, yb + 30)] + top + [(x0 + bw + 30, yb + 60)] + bot, fill=(12, 10, 12, 250))
    xx = 1220 - tw_ / 2
    for s_, col in parts:
        text(bd, (xx, yb + 70), s_, KH, n, col, stroke=3); xx += tlen(s_, KH, n)
    img.alpha_composite(B.rotate(2, resample=Image.BICUBIC, center=(1220, yb + 70)))
    d = ImageDraw.Draw(img)
    bt = "UP: 80 → 120"; n = 54; w = tlen(bt, INTER, n) + 50
    d.rounded_rectangle((1430, 330, 1430 + w, 420), 16, fill=YEL, outline=INK, width=5)
    text(d, (1455, 375), bt, INTER, n, INK)
    img.alpha_composite(LOGO.resize((110, 110), Image.LANCZOS), (W - 140, H - 140))
    return img

if __name__ == "__main__":
    for k, f in (("A", build_A), ("B", build_B)):
        im = f().convert("RGB"); im.save(HERE + f"/thumbs_delim/thumb_{k}_full.png")
        im.resize((1280, 720), Image.LANCZOS).save(HERE + f"/thumbs_delim/thumb_{k}.jpg", quality=92)
    print("ok")
