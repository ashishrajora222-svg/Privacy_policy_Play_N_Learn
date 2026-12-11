"""9:16 Reel covers for the Delimitation reels, in the approved UPPSC-v4 'bold news' format:
red burst + rays, big top tag, huge yellow headline, black brush banner, theme photo panel, anchor centre, story props.
python3 covers.py 1|2|3"""
import sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
W, H = 1080, 1920
YEL, RED, WHITE, INK = (255, 214, 10), (225, 20, 35), (255, 255, 255), (0, 0, 0)
KH = S + "/fonts/Khand.ttf"; INTER = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
LOGO = Image.open("/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/logo.png").convert("RGBA")

def F(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def runs(s):
    out = []
    for ch in s:
        if "ऀ" <= ch <= "ॿ": lat = False
        elif (ch.isascii() and ch.isalnum()) or ch in "→": lat = True
        else: lat = out[-1][1] if out else False
        if out and out[-1][1] == lat: out[-1][0] += ch
        else: out.append([ch, lat])
    return out
def fnt(n, lat): return F(INTER, int(n * 0.72)) if lat else F(KH, n)
_d = ImageDraw.Draw(Image.new("L", (1, 1)))
def tw(s, n): return sum(_d.textlength(t, font=fnt(n, l)) for t, l in runs(s))
def mtext(d, xy, s, n, fill, anchor="m", stroke=0, sc=INK):
    x = xy[0] - (tw(s, n) / 2 if anchor == "m" else 0)
    for t, l in runs(s):
        f = fnt(n, l); d.text((x, xy[1]), t, font=f, fill=fill, anchor="lm", stroke_width=stroke, stroke_fill=sc); x += d.textlength(t, font=f)

C = {
    "1": dict(top="DELIMITATION", big="Voter ID", banner=[("2029 तक ", WHITE), ("आपकी सीट बदलेगी?", YEL)],
              photo=[(S + "/prop/voter_card_sample_2x.png", 0.5, 0.5)], tag="सांकेतिक (नमूना card)", anchor="a30", ay=1300, props=("ballot", "pin")),
    "2": dict(top="DELIMITATION", big="लकीर कौन खींचेगा?", banner=[("Election Commission ", WHITE), ("किसकी है?", YEL)],
              photo=[(S + "/reels_delim/th_ai1.jpg", 0.5, 0.45)], tag="सांकेतिक", anchor="a13", props=("bat", "stumps")),
    "3": dict(top="DELIMITATION", big="\"UP बाँटना\"?", banner=[("दो दावे, ", WHITE), ("एक तथ्य", YEL)],
              photo=[(S + "/reels_delim/th_modi.jpg", 0.5, 0.25), (S + "/footage/R6_akhilesh_hindi.jpg", 0.5, 0.42)],
              tag="DNA · X: @yadavakhilesh", anchor="a24", props=("scales", "bubbles")),
}

def radial():
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * 0.42) / H) ** 2) * 2.2, 0, 1)[..., None]
    return Image.fromarray((np.array([235, 30, 30]) * (1 - d) + np.array([70, 0, 4]) * d).astype(np.uint8)).convert("RGBA")
def rays(img):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); cx, cy = W / 2, H * 0.42
    for k in range(24):
        a0 = k * 2 * math.pi / 24; a1 = a0 + math.pi / 48
        d.polygon([(cx, cy), (cx + 2200 * math.cos(a0), cy + 2200 * math.sin(a0)), (cx + 2200 * math.cos(a1), cy + 2200 * math.sin(a1))], fill=(255, 120, 90, 22))
    img.alpha_composite(L)

def outline(a, r, col):
    al = np.asarray(a.getchannel("A")); big = cv2.dilate(al, np.ones((2 * r + 1, 2 * r + 1), np.uint8))
    o = Image.new("RGBA", a.size, col + (0,)); o.putalpha(Image.fromarray(big)); o.alpha_composite(a); return o

PX, PY, PW, PH = 70, 900, 940, 390
def cover_crop(path, fx, fy, w, h):
    im = Image.open(path).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
def panel(c):
    ph = c["photo"]; fr = Image.new("RGBA", (PW + 20, PH + 20), (255, 255, 255, 255))
    if len(ph) == 1:
        fr.paste(cover_crop(ph[0][0], ph[0][1], ph[0][2], PW, PH), (10, 10))
    else:
        w1 = PW // 2 - 5
        fr.paste(cover_crop(ph[0][0], ph[0][1], ph[0][2], w1, PH), (10, 10))
        fr.paste(cover_crop(ph[1][0], ph[1][1], ph[1][2], PW - w1 - 10, PH), (10 + w1 + 10, 10))
        d = ImageDraw.Draw(fr); cx = 10 + w1 + 5
        d.rectangle((cx - 5, 10, cx + 5, PH + 10), fill=WHITE)
        d.ellipse((cx - 56, PH - 112, cx + 56, PH), fill=RED, outline=WHITE, width=6)
        mtext(d, (cx, PH - 52), "VS", 58, WHITE, stroke=3)
    sh = Image.new("RGBA", (PW + 60, PH + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((30, 30, PW + 30, PH + 30), fill=(0, 0, 0, 170))
    return fr, sh.filter(ImageFilter.GaussianBlur(14))

# ---------- story props (drawn, no stock) ----------
def _L(): return Image.new("RGBA", (420, 480), (0, 0, 0, 0))
def ballot():
    L = _L(); d = ImageDraw.Draw(L)
    d.polygon([(60, 200), (360, 200), (390, 440), (30, 440)], fill=(30, 80, 170), outline=INK, width=6)
    d.rectangle((60, 170, 360, 205), fill=(20, 60, 140), outline=INK, width=5); d.rectangle((140, 180, 280, 194), fill=INK)
    d.rectangle((160, 40, 260, 190), fill=WHITE, outline=INK, width=5)                       # ballot paper going in
    d.line([(180, 110), (205, 140), (245, 80)], fill=(20, 150, 50), width=12)
    mtext(d, (210, 330), "मतदान", 70, WHITE, stroke=3)
    return L
def pin():
    L = _L(); d = ImageDraw.Draw(L)
    d.ellipse((90, 40, 330, 280), fill=RED, outline=INK, width=6); d.polygon([(110, 210), (310, 210), (210, 430)], fill=RED, outline=INK)
    d.ellipse((90, 40, 330, 280), outline=INK, width=6); d.ellipse((160, 110, 260, 210), fill=WHITE, outline=INK, width=5)
    d.text((210, 160), "?", font=F(INTER, 80), fill=RED, anchor="mm")
    return L
def bat():
    L = _L(); d = ImageDraw.Draw(L)
    B = Image.new("RGBA", (420, 480), (0, 0, 0, 0)); bd = ImageDraw.Draw(B)
    bd.rounded_rectangle((170, 120, 250, 440), 22, fill=(235, 200, 140), outline=INK, width=6)
    bd.rectangle((196, 20, 224, 125), fill=(40, 40, 40), outline=INK, width=4)
    L.alpha_composite(B.rotate(-28, resample=Image.BICUBIC, center=(210, 260)))
    d.ellipse((300, 330, 380, 410), fill=(200, 20, 30), outline=INK, width=5); d.arc((310, 340, 370, 400), 300, 60, fill=WHITE, width=4)
    return L
def stumps():
    L = _L(); d = ImageDraw.Draw(L)
    for x in (130, 200, 270): d.rounded_rectangle((x, 120, x + 26, 440), 8, fill=(240, 230, 200), outline=INK, width=5)
    d.rounded_rectangle((120, 100, 230, 120), 6, fill=(200, 160, 90), outline=INK, width=4); d.rounded_rectangle((200, 100, 310, 120), 6, fill=(200, 160, 90), outline=INK, width=4)
    pts = [(20, 470), (120, 455), (220, 468), (320, 452), (410, 466)]                            # boundary rope
    d.line(pts, fill=WHITE, width=16, joint="curve"); d.line(pts, fill=(220, 220, 220), width=6, joint="curve")
    return L
def scales():
    L = _L(); d = ImageDraw.Draw(L)
    d.rectangle((203, 90, 217, 420), fill=(240, 190, 40), outline=INK, width=4); d.rounded_rectangle((130, 410, 290, 450), 10, fill=(240, 190, 40), outline=INK, width=5)
    d.line([(60, 150), (360, 110)], fill=(240, 190, 40), width=16); d.ellipse((195, 110, 225, 140), fill=INK)
    for cx, cy in ((60, 150), (360, 110)):
        d.line([(cx, cy), (cx - 50, cy + 130)], fill=INK, width=4); d.line([(cx, cy), (cx + 50, cy + 130)], fill=INK, width=4)
        d.pieslice((cx - 70, cy + 70, cx + 70, cy + 190), 0, 180, fill=(240, 190, 40), outline=INK, width=5)
    return L
def bubbles():
    L = _L(); d = ImageDraw.Draw(L)
    d.rounded_rectangle((20, 40, 300, 200), 40, fill=WHITE, outline=INK, width=6); d.polygon([(80, 195), (130, 195), (60, 260)], fill=WHITE, outline=INK)
    d.text((160, 120), "!", font=F(INTER, 110), fill=RED, anchor="mm")
    d.rounded_rectangle((130, 250, 410, 410), 40, fill=YEL, outline=INK, width=6); d.polygon([(330, 405), (370, 405), (390, 470)], fill=YEL, outline=INK)
    d.text((270, 330), "?", font=F(INTER, 110), fill=INK, anchor="mm")
    return L
PROPS = {"ballot": ballot, "pin": pin, "bat": bat, "stumps": stumps, "scales": scales, "bubbles": bubbles}

def headline(img, txt, y, maxw=990):
    n = 230
    while tw(txt, n) > maxw - 40 and n > 100: n -= 6
    L = Image.new("RGBA", (W, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    mtext(d, (W / 2 + 12, 314), txt, n, (0, 0, 0, 230), stroke=16)
    mtext(d, (W / 2, 300), txt, n, YEL, stroke=16)
    img.alpha_composite(L.rotate(4, resample=Image.BICUBIC), (0, y - 300))

def banner(img, parts, y):
    n = 96
    while sum(tw(t, n) for t, _ in parts) > 900: n -= 4
    tw_ = sum(tw(t, n) for t, _ in parts); w = tw_ + 90; h = 150
    L = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x0 = (W - w) / 2; rng = np.random.default_rng(3)
    top = [(x0 + i * w / 30, 125 + rng.uniform(-10, 10)) for i in range(31)]
    bot = [(x0 + w - i * w / 30, 125 + h + rng.uniform(-10, 10)) for i in range(31)]
    d.polygon([(x0 - 25, 150)] + top + [(x0 + w + 30, 190)] + bot, fill=(12, 10, 12, 250))
    x = (W - tw_) / 2
    for t, col in parts:
        mtext(d, (x, 200), t, n, col, anchor="l", stroke=3); x += tw(t, n)
    img.alpha_composite(L.rotate(4, resample=Image.BICUBIC), (0, y - 200))

def build(k):
    c = C[k]; img = radial(); rays(img)
    fr, sh = panel(c)
    img.alpha_composite(sh, (PX - 30 + 14, PY - 30 + 16)); img.alpha_composite(fr, (PX - 10, PY - 10))
    d = ImageDraw.Draw(img); n = 32; w = tw(c["tag"], n)
    d.rounded_rectangle((PX + 14, PY + 14, PX + 14 + w + 30, PY + 62), 8, fill=(0, 0, 0, 210)); mtext(d, (PX + 29, PY + 38), c["tag"], n, WHITE, anchor="l")
    a = Image.open(S + f"/thumbs_delim/{c['anchor']}.png"); s = 760 / a.width; a = a.resize((int(a.width * s), int(a.height * s)), Image.LANCZOS)
    b = Image.new("RGBA", (a.width + 24, a.height + 24), (0, 0, 0, 0)); b.alpha_composite(a, (12, 12)); a = outline(b, 7, WHITE)
    lp, rp = c["props"]
    img.alpha_composite(PROPS[lp]().resize((300, 343), Image.LANCZOS), (18, 1290))
    img.alpha_composite(PROPS[rp]().resize((300, 343), Image.LANCZOS), (W - 318, 1290))
    img.alpha_composite(a, ((W - a.width) // 2, c.get("ay", 1300)))
    headline(img, c["big"], 570)
    banner(img, c["banner"], 790)
    d = ImageDraw.Draw(img); n = 150; t = c["top"]
    while tw(t, n) > 700: n -= 4
    w = tw(t, n)
    d.rounded_rectangle((W / 2 - w / 2 - 40, 236, W / 2 + w / 2 + 40, 366), 18, fill=(200, 15, 25), outline=YEL, width=7)
    mtext(d, (W / 2, 302), t, n, WHITE, stroke=5)
    n = 36; t = "UP की सीटें · Sunday Show".replace(" · Sunday Show", ""); w = tw(t, n)
    d.rounded_rectangle((W / 2 - w / 2 - 22, 380, W / 2 + w / 2 + 22, 428), 12, fill=(0, 0, 0, 220)); mtext(d, (W / 2, 404), t, n, WHITE)
    img.alpha_composite(LOGO.resize((96, 96), Image.LANCZOS), (W - 118, 250))
    out = S + f"/reels_delim/Reel{k}_cover.jpg"; img.convert("RGB").save(out, quality=93); print(out)

if __name__ == "__main__":
    for k in sys.argv[1:]: build(k)
