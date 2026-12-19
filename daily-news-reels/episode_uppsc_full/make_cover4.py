"""9:16 Reel covers, 'bold news' format (chairperson's reference): red burst bg + tinted building photo,
huge yellow headline, black brush banner, anchor face centre, megaphone + siren + lightning (drawn, no stock).
python3 make_cover3.py 1|2|3 out.jpg"""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import make_thumb as T
import make_reel as R
W, H = 1080, 1920
YEL, RED, WHITE = (255, 214, 10), (225, 20, 35), (255, 255, 255)
BLACKF = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
LIB = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/library/15-Courts-Exams/"
C = {
    "1": dict(big="5,640:", big_lat=True, banner=[("मेधावी, फिर भी ", WHITE), ("बाहर!", YEL)],
              photo=LIB + "uppsc_gate-protest-crowd_01_pressphoto.jpg", fx=0.45, fy=0.0, soft_from=(0.6, 0.85), props=("sheet", "door")),
    "2": dict(big="आरक्षण:", big_lat=False, banner=[("बस से ", WHITE), ("समझिए!", YEL)],
              photo=LIB + "uppsc_campus-memorial-wall-prayagraj_01_cc.jpg", fx=0.4, fy=0.3, props=("bus", "seat")),
    "3": dict(big="एकलव्य का अंगूठा?", big_lat=False, banner=[("क्या फिर ", WHITE), ("द्रोणाचार्य", YEL), (" ने माँग लिया?", WHITE)],
              photo=LIB + "edu_coaching-street-banners-crowd_01_ai_numbers-visible.jpg", fx=0.5, fy=0.75, soft_from=(0.6, 0.3), tag="सांकेतिक", props=("bow", "thumb")),
}

def radial():
    y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * 0.42) / H) ** 2) * 2.2
    d = np.clip(d, 0, 1)[..., None]
    c = np.array([235, 30, 30]) * (1 - d) + np.array([70, 0, 4]) * d
    return Image.fromarray(c.astype(np.uint8)).convert("RGBA")

def rays(img):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); cx, cy = W / 2, H * 0.42
    for k in range(24):
        a0 = k * 2 * math.pi / 24; a1 = a0 + math.pi / 48
        d.polygon([(cx, cy), (cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0)), (cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1))], fill=(255, 120, 90, 22))
    img.alpha_composite(L)

def photo_layer(c):
    im = Image.open(c["photo"]).convert("L")
    s = 1300 / im.height; im = im.resize((int(im.width * s), 1300), Image.LANCZOS)
    x = int((im.width - W) * c["fx"]); im = im.crop((x, 0, x + W, 1300)).filter(ImageFilter.GaussianBlur(1.5))
    g = np.asarray(im, np.float32) / 255
    rgb = np.stack([60 + 170 * g, 5 + 40 * g, 8 + 30 * g], -1)                     # red duotone
    L = Image.fromarray(rgb.astype(np.uint8)).convert("RGBA")
    a = np.concatenate([np.full(700, 120), np.linspace(120, 0, 600)])[:, None].repeat(W, 1).astype(np.uint8)
    L.putalpha(Image.fromarray(a)); return L

def bolt(d, x, y, s, col=(255, 230, 60)):
    p = [(0, 0), (0.55, 0), (0.3, 0.42), (0.7, 0.42), (0.05, 1.1), (0.25, 0.55), (-0.1, 0.55)]
    d.polygon([(x + px * s, y + py * s) for px, py in p], fill=col, outline=(0, 0, 0), width=4)

def megaphone(img, x, y, s=1.0):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    q = lambda pts: [(x + a * s, y + b * s) for a, b in pts]
    d.rounded_rectangle(q([(-20, 40), (60, 120)]) and [x - 20 * s, y + 40 * s, x + 60 * s, y + 120 * s], 14, fill=(200, 20, 25), outline=(0, 0, 0), width=5)   # back
    d.polygon(q([(40, 30), (230, -70), (230, 230), (40, 130)]), fill=(245, 245, 245), outline=(0, 0, 0), width=6)            # cone
    d.polygon(q([(40, 30), (230, -70), (230, 20), (40, 70)]), fill=(255, 255, 255))
    d.ellipse([x + 200 * s, y - 72 * s, x + 262 * s, y + 232 * s], fill=(210, 210, 215), outline=(0, 0, 0), width=6)       # rim
    d.polygon(q([(80, 125), (120, 125), (110, 230), (75, 230)]), fill=(200, 20, 25), outline=(0, 0, 0), width=5)             # handle
    for i, (bx, by, bs) in enumerate([(290, -90, 70), (300, 40, 60), (285, 150, 55)]):
        bolt(d, x + bx * s, y + by * s, bs * s, (255, 255, 255))
    img.alpha_composite(L.rotate(8, center=(x, y), resample=Image.BICUBIC))

def siren(img, x, y, s=1.0):
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    g.ellipse([x - 170 * s, y - 210 * s, x + 170 * s, y + 90 * s], fill=(255, 170, 40, 150))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(45)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 120 * s, y + 20 * s, x + 120 * s, y + 90 * s], 12, fill=(25, 25, 28), outline=(0, 0, 0), width=4)
    d.rectangle([x - 95 * s, y - 70 * s, x + 95 * s, y + 25 * s], fill=(230, 25, 20))
    d.pieslice([x - 95 * s, y - 165 * s, x + 95 * s, y + 25 * s], 180, 360, fill=(230, 25, 20))
    d.ellipse([x - 40 * s, y - 120 * s, x + 30 * s, y - 40 * s], fill=(255, 235, 150))
    d.ellipse([x - 20 * s, y - 100 * s, x + 10 * s, y - 60 * s], fill=(255, 255, 255))
    d.arc([x - 95 * s, y - 165 * s, x + 95 * s, y + 25 * s], 180, 360, fill=(0, 0, 0), width=5)
    bolt(d, x - 190 * s, y - 230 * s, 60 * s); bolt(d, x + 130 * s, y - 250 * s, 70 * s)

def _layer(): return Image.new("RGBA", (420, 480), (0, 0, 0, 0))

def answer_sheet():
    L = _layer(); d = ImageDraw.Draw(L)
    d.rectangle((40, 30, 330, 420), fill=(250, 250, 245), outline=(0, 0, 0), width=6)
    d.rectangle((40, 30, 330, 90), fill=(40, 70, 160)); 
    f = ImageFont.truetype(BLACKF, 34); d.text((185, 60), "ANSWER SHEET", font=f, fill=WHITE, anchor="mm")
    for i in range(9):
        y = 125 + i * 30; d.line((70, y, 300 - (i % 3) * 40, y), fill=(150, 150, 160), width=5)
    st = _layer(); sd = ImageDraw.Draw(st)                              # green PASS stamp
    sd.ellipse((90, 170, 330, 410), outline=(20, 150, 50), width=14)
    f2 = ImageFont.truetype(BLACKF, 64); sd.text((210, 265), "PASS", font=f2, fill=(20, 150, 50), anchor="mm")
    sd.line([(160, 320), (200, 360), (270, 300)], fill=(20, 150, 50), width=16, joint="curve")
    L.alpha_composite(st.rotate(-14, center=(210, 290), resample=Image.BICUBIC))
    return L.rotate(8, expand=False, resample=Image.BICUBIC)

def locked_door():
    L = _layer(); d = ImageDraw.Draw(L)
    d.rectangle((70, 40, 350, 450), fill=(60, 35, 20), outline=(0, 0, 0), width=6)            # frame
    d.rectangle((95, 65, 325, 450), fill=(140, 85, 45), outline=(0, 0, 0), width=4)            # door
    for x0, y0 in ((115, 160), (215, 160), (115, 300), (215, 300)):
        d.rectangle((x0, y0, x0 + 90, y0 + 120), outline=(100, 60, 30), width=5)
    d.rounded_rectangle((115, 80, 305, 140), 10, fill=(30, 160, 60), outline=(0, 0, 0), width=4)   # OPEN sign
    f = ImageFont.truetype(BLACKF, 46); d.text((210, 110), "OPEN", font=f, fill=WHITE, anchor="mm")
    for (a, b) in (((95, 200), (325, 380)), ((325, 200), (95, 380))):                         # chains
        n = 12
        for i in range(n):
            x = a[0] + (b[0] - a[0]) * i / (n - 1); y = a[1] + (b[1] - a[1]) * i / (n - 1)
            d.ellipse((x - 14, y - 9, x + 14, y + 9), outline=(200, 200, 205), width=6)
    d.arc((170, 220, 250, 310), 180, 360, fill=(180, 180, 185), width=16)                     # padlock shackle
    d.rounded_rectangle((150, 265, 270, 375), 14, fill=(240, 180, 20), outline=(0, 0, 0), width=6)
    d.ellipse((198, 300, 222, 324), fill=(0, 0, 0)); d.rectangle((205, 318, 215, 345), fill=(0, 0, 0))
    return L.rotate(-6, resample=Image.BICUBIC)

def bus():
    L = _layer(); d = ImageDraw.Draw(L)
    d.rounded_rectangle((20, 150, 400, 360), 26, fill=(235, 225, 200), outline=(0, 0, 0), width=6)   # body
    d.rectangle((20, 280, 400, 315), fill=(200, 30, 35))                                               # stripe
    for i in range(5):
        d.rounded_rectangle((45 + i * 62, 175, 95 + i * 62, 245), 6, fill=(120, 180, 220), outline=(0, 0, 0), width=3)
    d.rounded_rectangle((340, 175, 390, 275), 6, fill=(120, 180, 220), outline=(0, 0, 0), width=3)   # door
    for cx in (100, 320):
        d.ellipse((cx - 42, 320, cx + 42, 404), fill=(30, 30, 30), outline=(0, 0, 0), width=4)
        d.ellipse((cx - 16, 346, cx + 16, 378), fill=(170, 170, 175))
    d.rectangle((395, 300, 410, 330), fill=(255, 220, 60))                                             # headlight
    return L

def seat():
    L = _layer(); d = ImageDraw.Draw(L)
    d.rounded_rectangle((150, 170, 330, 380), 30, fill=(40, 90, 180), outline=(0, 0, 0), width=6)     # back
    d.rounded_rectangle((130, 350, 350, 420), 20, fill=(30, 70, 150), outline=(0, 0, 0), width=6)     # cushion
    d.rectangle((160, 420, 180, 470), fill=(60, 60, 60)); d.rectangle((300, 420, 320, 470), fill=(60, 60, 60))
    d.rounded_rectangle((150, 60, 340, 130), 10, fill=(255, 255, 255), outline=(0, 0, 0), width=5)    # tag
    R.mtext(d, (245, 95), "आरक्षित", R.font(46), (200, 20, 30))
    d.line((245, 130, 245, 170), fill=(0, 0, 0), width=5)
    d.arc((10, 200, 170, 420), 100, 260, fill=YEL, width=22)                                           # arrow back
    d.polygon([(40, 400), (110, 420), (45, 460)], fill=YEL, outline=(0, 0, 0))
    return L

def bow():
    L = _layer(); d = ImageDraw.Draw(L)
    d.arc((60, 30, 300, 450), 270, 90, fill=(235, 170, 60), width=26)                                    # bow
    d.line((180, 40, 180, 440), fill=(240, 240, 240), width=5)                                          # string
    d.line((60, 240, 380, 240), fill=(250, 235, 200), width=12)                                            # arrow shaft
    d.polygon([(380, 215), (420, 240), (380, 265)], fill=(180, 180, 190), outline=(0, 0, 0))
    for dy in (-1, 1):
        d.polygon([(60, 240), (100, 240), (75, 240 + dy * 35), (40, 240 + dy * 35)], fill=(230, 40, 40), outline=(0, 0, 0))
    return L

def thumbprint():
    """red-ink thumb impression (procedural ridges, whorl), plus a big question mark"""
    L = _layer(); h, w = 340, 250
    y, x = np.mgrid[-h // 2:h // 2, -w // 2:w // 2].astype(np.float32)
    x2, y2 = x / (w / 2), (y + 20) / (h / 2)
    r = np.sqrt(x2 ** 2 + (y2 * 0.85) ** 2); th = np.arctan2(y2, x2)
    ridge = np.sin(r * 42 + 0.9 * np.sin(th * 2 + r * 3) + 0.4 * np.sin(x2 * 7)) > 0.1
    mask = (x / (w / 2)) ** 2 + (y / (h / 2)) ** 2 <= 1
    rng = np.random.default_rng(5); speck = rng.random((h, w)) > 0.06
    a = (ridge & mask & speck).astype(np.uint8) * 235
    ink = Image.new("RGBA", (w, h), (200, 20, 35, 0)); ink.putalpha(Image.fromarray(a))
    L.alpha_composite(ink.rotate(-12, expand=True, resample=Image.BICUBIC), (40, 70))
    d = ImageDraw.Draw(L); f = ImageFont.truetype(BLACKF, 190)
    d.text((350, 140), "?", font=f, fill=YEL, anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))
    return L

TOP = sys.argv[3] if len(sys.argv) > 3 else "आरक्षण घोटाला"

PROPS = {"sheet": answer_sheet, "door": locked_door, "bus": bus, "seat": seat, "bow": bow, "thumb": thumbprint}

def headline(img, txt, lat, y, maxw=980):
    sz = 280
    while True:
        f = ImageFont.truetype(BLACKF if lat else R.DEV, sz, layout_engine=ImageFont.Layout.RAQM)
        bb = ImageDraw.Draw(img).textbbox((0, 0), txt, font=f, stroke_width=16)
        if bb[2] - bb[0] <= maxw or sz < 90: break
        sz -= 8
    L = Image.new("RGBA", (W, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2 + 12, 314), txt, font=f, fill=(0, 0, 0, 230), anchor="mm", stroke_width=16, stroke_fill=(0, 0, 0))   # drop shadow
    d.text((W / 2, 300), txt, font=f, fill=YEL, anchor="mm", stroke_width=16, stroke_fill=(0, 0, 0))
    img.alpha_composite(L.rotate(4, resample=Image.BICUBIC), (0, y - 300))

def banner(img, parts, y):
    sz = 96
    while sum(R.tw(t, R.font(sz)) for t, _ in parts) > 900: sz -= 4
    f = R.font(sz); tw = sum(R.tw(t, f) for t, _ in parts); w = tw + 90; h = 150
    L = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0 = (W - w) / 2; rng = np.random.default_rng(3)
    top = [(x0 + i * w / 30, 125 + rng.uniform(-10, 10)) for i in range(31)]
    bot = [(x0 + w - i * w / 30, 125 + h + rng.uniform(-10, 10)) for i in range(31)]
    d.polygon([(x0 - 25, 150)] + top + [(x0 + w + 30, 190)] + bot, fill=(12, 10, 12, 250))
    x = (W - tw) / 2
    for t, col in parts:
        R.mtext(d, (x, 200), t, f, col, anchor="lm", stroke=3); x += R.tw(t, f)
    img.alpha_composite(L.rotate(4, resample=Image.BICUBIC), (0, y - 200))

PX, PY, PW, PH = 70, 900, 940, 390                                     # theme photo panel (centre)

def panel(c):
    im = Image.open(c["photo"]).convert("RGB")
    s = max(PW / im.width, PH / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - PW) * c["fx"]); y = int((im.height - PH) * c.get("fy", 0))
    im = im.crop((x, y, x + PW, y + PH))
    if c.get("soft_from"):                                              # soften close-up faces / phone numbers
        a, b = c["soft_from"]; bl = im.filter(ImageFilter.GaussianBlur(6))
        m = np.clip((np.arange(PH) / PH - a) / (b - a), 0, 1)[:, None].repeat(PW, 1)
        im = Image.composite(bl, im, Image.fromarray((m * 255).astype(np.uint8)))
    fr = Image.new("RGBA", (PW + 20, PH + 20), (255, 255, 255, 255)); fr.paste(im, (10, 10))
    sh = Image.new("RGBA", (PW + 60, PH + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((30, 30, PW + 30, PH + 30), fill=(0, 0, 0, 170))
    return fr, sh.filter(ImageFilter.GaussianBlur(14))

def build(k, out):
    c = C[k]; img = radial(); rays(img)
    fr, sh = panel(c)
    img.alpha_composite(sh, (PX - 30 + 14, PY - 30 + 16)); img.alpha_composite(fr, (PX - 10, PY - 10))
    if c.get("tag"):
        d = ImageDraw.Draw(img); f = R.font(34); w = R.tw(c["tag"], f)
        d.rounded_rectangle((PX + 14, PY + 14, PX + 14 + w + 30, PY + 64), 8, fill=(0, 0, 0, 210))
        R.mtext(d, (PX + 29, PY + 39), c["tag"], f, WHITE, anchor="lm")
    a = T.anchor(T.S + "/ep4/src/part4.mp4", 127.0)                    # closed mouth (chairperson rule)
    s = 780 / a.width; a = a.resize((int(a.width * s), int(a.height * s)), Image.LANCZOS)
    a = T.outline(a, 7, (255, 255, 255))
    lp, rp = c["props"]
    img.alpha_composite(PROPS[lp]().resize((300, 343), Image.LANCZOS), (18, 1290))
    img.alpha_composite(PROPS[rp]().resize((300, 343), Image.LANCZOS), (W - 318, 1290))
    img.alpha_composite(a, ((W - a.width) // 2, 1150))
    headline(img, c["big"], c["big_lat"], 570)
    banner(img, c["banner"], 790)
    d = ImageDraw.Draw(img)
    f = R.font(98); t = TOP; w = R.tw(t, f)                              # top tag (chairperson, 6 Dec: bigger)
    d.rounded_rectangle((W / 2 - w / 2 - 36, 238, W / 2 + w / 2 + 36, 362), 18, fill=(200, 15, 25), outline=YEL, width=7)
    R.mtext(d, (W / 2, 300), t, f, WHITE, stroke=5)
    f = R.font(34); t = "UPPSC खोजी रिपोर्ट"; w = R.tw(t, f)
    d.rounded_rectangle((W / 2 - w / 2 - 22, 376, W / 2 + w / 2 + 22, 422), 12, fill=(0, 0, 0, 220))
    R.mtext(d, (W / 2, 399), t, f, WHITE)
    img.alpha_composite(R.LOGO.resize((96, 96)), (W - 118, 250))
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
