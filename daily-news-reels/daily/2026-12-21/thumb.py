"""21 Dec Daily News 9:16 cover, option A: Rahul vs Pawar, no anchor photo. python3 thumb.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/"
F = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/episode_chinakuri/fonts/"; KH = F + "Khand.ttf"; MU = F + "Mukta.ttf"
LOGO = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/logo.png"
W, H = 1080, 1920; YEL, WHITE, RED = (255, 210, 31), (255, 255, 255), (220, 30, 40)
def fit(im, w, h, cx=0.5, cy=0.3):
    r = w / h
    if im.width / im.height > r: nw = int(im.height * r); x0 = int((im.width - nw) * cx); im = im.crop((x0, 0, x0 + nw, im.height))
    else: nh = int(im.width / r); y0 = int((im.height - nh) * cy); im = im.crop((0, y0, im.width, y0 + nh))
    return im.resize((w, h), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (14, 10, 12))
L = fit(Image.open(D + "daily21/ft/rahul_point.png").convert("RGB"), 560, 1000, 0.42, 0.0)
R = fit(Image.open(D + "leaders/dl/pawar.orig").convert("RGB"), 560, 1000, 0.5, 0.0)
R = ImageEnhance.Contrast(R).enhance(1.08)
top = 640
bg.paste(L, (-20, top)); bg.paste(R, (540, top))
img = bg.convert("RGBA"); d = ImageDraw.Draw(img)
# diagonal split with red slash
sl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sl)
sd.polygon([(520, top), (580, top), (560, top + 1000), (500, top + 1000)], fill=RED + (255,)); img.alpha_composite(sl)
# fade top and bottom of photos
G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
for y in range(top, top + 160): gd.line([(0, y), (W, y)], fill=(14, 10, 12, int(255 * (1 - (y - top) / 160))))
for y in range(top + 760, H): gd.line([(0, y), (W, y)], fill=(14, 10, 12, int(255 * min(1, (y - top - 760) / 240))))
img.alpha_composite(G); d = ImageDraw.Draw(img)
def f(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def t(y, s, n, col, font=KH, st=8, x=W / 2):
    fo = f(font, n)
    while d.textlength(s, font=fo) > W - 70: n -= 4; fo = f(font, n)
    d.text((x, y), s, font=fo, fill=col, anchor="mm", stroke_width=st, stroke_fill=(0, 0, 0))
t(225, "Rahul बोले:", 96, WHITE)
t(390, "\"Pawar ने चोरी की!\"", 150, YEL, KH, 10)
t(540, "अपने ही साथियों पर हमला", 76, WHITE, MU, 6)
# VS badge
d.ellipse((W / 2 - 95, top + 330, W / 2 + 95, top + 520), fill=RED, outline=WHITE, width=8)
d.text((W / 2, top + 428), "VS", font=f(KH, 110), fill=WHITE, anchor="mm")
# name tags
for x, s in ((270, "Rahul Gandhi"), (810, "Sharad Pawar")):
    fo = f(MU, 46); tw = d.textlength(s, font=fo)
    d.rounded_rectangle((x - tw / 2 - 22, top + 790, x + tw / 2 + 22, top + 860), 14, fill=(0, 0, 0, 210))
    d.text((x, top + 825), s, font=fo, fill=WHITE, anchor="mm")
d.rounded_rectangle((50, 1560, W - 50, 1680), 22, fill=RED)
t(1620, "हिम्मत या ग़लती?", 84, WHITE, KH, 3)
img.alpha_composite(Image.open(LOGO).convert("RGBA").resize((110, 110), Image.LANCZOS), (W - 140, 40))
img.convert("RGB").save(D + "daily21/DailyNews_21Dec2026_cover_A.jpg", quality=92)
