"""Fake 'SAMPLE' voter card prop for the delimitation episode opener. No emblem, no logo, no real number.
Card 85.6x54 mm @300dpi = 1011x638 px; print sheet A4 @300dpi with 2 actual-size + 1 enlarged (2x) card."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
DEV = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
DEVR = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
LAT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F = lambda p, n: ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
W, H = 1011, 638

def runs(t):
    out = []
    for ch in t:
        if "\u0900" <= ch <= "\u097F": lat = False
        elif (ch.isascii() and ch.isalpha()) or ch == "·": lat = True
        else: lat = out[-1][1] if out else False
        if out and out[-1][1] == lat: out[-1][0] += ch
        else: out.append([ch, lat])
    return out

def mt(d, xy, t, path, n, fill, anchor="la"):
    """mixed Devanagari/Latin text; anchor 'la' or 'mm' (horizontal centre)"""
    fonts = [(r, F(LAT, n) if lat else F(path, n)) for r, lat in runs(t)]
    tw = sum(d.textlength(r, font=f) for r, f in fonts)
    x = xy[0] - (tw / 2 if anchor[0] == "m" else 0)
    for r, f in fonts:
        d.text((x, xy[1]), r, font=f, fill=fill, anchor="l" + anchor[1]); x += d.textlength(r, font=f)

def card(scale=2):
    w, h = W * scale, H * scale; s = scale
    g = np.linspace(0, 1, w)[None, :, None]
    arr = (np.array([232, 240, 252]) * (1 - g) + np.array([252, 236, 222]) * g).repeat(h, 0).astype(np.uint8)
    im = Image.fromarray(arr).convert("RGBA"); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 36 * s, outline=(90, 90, 110), width=4 * s)
    d.rectangle((0, 0, w, 110 * s), fill=(40, 60, 120))
    d.text((w / 2, 40 * s), "मतदाता पहचान पत्र (नमूना)", font=F(DEV, 44 * s), fill="white", anchor="mm")
    d.text((w / 2, 88 * s), "VOTER CARD · SAMPLE ONLY", font=F(LAT, 26 * s), fill=(220, 225, 245), anchor="mm")
    # photo placeholder: grey silhouette, no face
    px0, py0 = 40 * s, 150 * s
    d.rounded_rectangle((px0, py0, px0 + 230 * s, py0 + 290 * s), 14 * s, fill=(205, 210, 220), outline=(120, 120, 140), width=3 * s)
    d.ellipse((px0 + 75 * s, py0 + 45 * s, px0 + 155 * s, py0 + 135 * s), fill=(160, 165, 180))
    d.pieslice((px0 + 30 * s, py0 + 150 * s, px0 + 200 * s, py0 + 380 * s), 180, 360, fill=(160, 165, 180))
    rows = [("नाम", "नमूना मतदाता"), ("पिता/पति का नाम", "— — —"), ("जन्म तिथि", "XX / XX / XXXX"),
            ("विधानसभा क्षेत्र", "000 – सांकेतिक"), ("लोकसभा क्षेत्र", "00 – सांकेतिक")]
    y = 165 * s
    for k, v in rows:
        d.text((300 * s, y), k + ":", font=F(DEVR, 30 * s), fill=(70, 70, 90))
        col = (200, 20, 30) if "क्षेत्र" in k else (20, 20, 30)
        mt(d, (560 * s, y), v, DEV, 32 * s, col)
        y += 62 * s
    d.text((300 * s, y + 6 * s), "SAMPLE0000000", font=F(LAT, 30 * s), fill=(90, 90, 110))
    d.rectangle((0, h - 60 * s, w, h), fill=(230, 232, 240))
    mt(d, (w / 2, h - 30 * s), "केवल वीडियो के लिए नमूना · असली दस्तावेज़ नहीं · Cockroach Biceps", DEVR, 24 * s, (90, 90, 110), "mm")
    # diagonal SAMPLE watermark
    wm = Image.new("RGBA", (w, h), (0, 0, 0, 0)); wd = ImageDraw.Draw(wm)
    mt(wd, (w / 2, h / 2), "SAMPLE · नमूना", DEV, 120 * s, (220, 30, 40, 70), "mm")
    im.alpha_composite(wm.rotate(18, resample=Image.BICUBIC))
    return im.convert("RGB")

big = card(2); big.save("voter_card_sample_2x.png")                     # for screen GFX / close-up
one = big.resize((W, H), Image.LANCZOS)
A4 = Image.new("RGB", (2480, 3508), "white"); d = ImageDraw.Draw(A4)
A4.paste(one, (150, 150)); A4.paste(one, (1300, 150))
two = big.resize((W * 2, H * 2), Image.LANCZOS); A4.paste(two, (229, 1000))
mt(d, (1240, 2400), "ऊपर: असली साइज़ (85.6 × 54 mm) · नीचे: बड़ा (2x), camera close-up के लिए", DEVR, 50, (60, 60, 60), "mm")
mt(d, (1240, 2480), "Print: A4, 100% scale (Fit to page बंद) · मोटे कागज़/card पर", DEVR, 50, (60, 60, 60), "mm")
A4.save("voter_card_print_A4.pdf", resolution=300); A4.save("voter_card_print_A4.png")
print("ok")
