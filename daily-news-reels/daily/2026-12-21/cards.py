"""21 Dec Daily News: GFX cards for the 9:16 reel (1080x660 each, transparent corners)."""
import os
from PIL import Image, ImageDraw, ImageFont
OUT = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily21/cards/"
F = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/episode_chinakuri/fonts/"
KH, MU = F + "Khand.ttf", F + "Mukta.ttf"
INT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
YEL, WHITE, RED, INK, BLUE = (255, 210, 31), (255, 255, 255), (230, 30, 45), (12, 16, 30), (120, 170, 255)
W, H = 1020, 640
def fnt(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def base(eyebrow=None, title=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W, H), 28, fill=(12, 16, 30, 245), outline=(255, 255, 255, 50), width=2)
    d.rounded_rectangle((0, 0, 14, H), 7, fill=RED)
    y = 60
    if eyebrow: d.text((50, y), eyebrow, font=fnt(MU, 34), fill=(160, 168, 195), anchor="lm"); y += 70
    if title:
        f = fnt(KH, 80)
        while d.textlength(title, font=f) > W - 100: f = fnt(KH, f.size - 4)
        d.text((50, y + 10), title, font=f, fill=YEL, anchor="lm"); d.rectangle((52, y + 60, 230, y + 66), fill=RED); y += 110
    return im, d, y
def c(d, y, s, n, col, font=KH, x=W / 2, a="mm"):
    f = fnt(font, n)
    while d.textlength(s, font=f) > W - 90 and n > 30: n -= 4; f = fnt(font, n)
    d.text((x, y), s, font=f, fill=col, anchor=a, stroke_width=3, stroke_fill=(0, 0, 0))
cards = {}
def quote(key, eyebrow, who, l1, l2, note=None):
    im, d, y = base(eyebrow, None)
    c(d, 175, who, 58, (200, 200, 210), MU)
    c(d, 330, l1, 96, WHITE); c(d, 455, l2, 96, YEL)
    if note: c(d, 575, note, 40, (170, 175, 195), MU)
    cards[key] = im
quote("q_ncp", "Congress के साथी का जवाब", "NCP-SP", "गठबंधन सम्मान से चलता है,", "एकतरफ़ा फ़ैसलों से नहीं", "बयान, रिपोर्टों के मुताबिक़")
quote("q_rahul", "Saharanpur रैली · 17 Dec", "Rahul Gandhi, Sharad Pawar और DMK पर", "\"इन्होंने चोरी की,", "ये खड़े नहीं हो सकते\"", "रिपोर्टों के मुताबिक़")
os.makedirs(OUT, exist_ok=True)
for k, v in cards.items(): v.save(OUT + k + ".png")
print(len(cards))
