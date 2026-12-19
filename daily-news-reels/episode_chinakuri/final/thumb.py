import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
sys.path.insert(0, "."); from keyer import key
T = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/thumb/"
KH = "../fonts/Khand.ttf"; INT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
W, H = 1280, 720
bg = Image.open(T + "bgf.png").convert("RGB").filter(ImageFilter.GaussianBlur(2))
bg = ImageEnhance.Brightness(bg).enhance(0.45)
arr = np.asarray(bg, np.float32); arr = arr * np.array([1.1, 0.85, 0.7]); y, x = np.mgrid[0:H, 0:W]
arr *= (1 - 0.55 * (x / W))[..., None] * 0 + 1
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
for i in range(W // 2 + 200): d.line([(i, 0), (i, H)], fill=(0, 0, 0, int(200 * max(0, 1 - i / (W / 2 + 200)))))
img.alpha_composite(L)
f = np.asarray(Image.open(T + "anchor.png").convert("RGB")); rgb, a = key(f)
A = Image.fromarray(np.dstack([rgb, a]), "RGBA").crop((620, 0, 1720, 1080)).resize((733, 720), Image.LANCZOS)
A = ImageEnhance.Contrast(A).enhance(1.08)
img.alpha_composite(A, (W - 733 + 60, 20))
d = ImageDraw.Draw(img)
def txt(xy, s, n, fill, font=KH, stroke=6):
    d.text(xy, s, font=ImageFont.truetype(font, n, layout_engine=ImageFont.Layout.RAQM), fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
txt((40, 40), "चेतावनी थी!", 150, (255, 210, 31))
txt((44, 215), "फिर भी", 92, (255, 255, 255))
txt((44, 290), "42", 190, (255, 60, 60), INT, 8)
txt((290, 330), "मौतें", 120, (255, 255, 255))
# letter + stamp
P = Image.new("RGBA", (330, 210), (0, 0, 0, 0)); pd = ImageDraw.Draw(P)
pd.rectangle((0, 0, 330, 210), fill=(238, 226, 196)); pd.rectangle((0, 0, 330, 44), fill=(60, 46, 30))
pd.text((14, 6), "11 Dec · चिट्ठी", font=ImageFont.truetype(KH, 34, layout_engine=ImageFont.Layout.RAQM), fill=(250, 240, 215))
for k in range(4): pd.line([(20, 72 + k * 30), (300 - k * 30, 72 + k * 30)], fill=(120, 100, 70), width=6)
pd.rounded_rectangle((120, 120, 318, 196), 10, outline=(210, 30, 40), width=7)
pd.text((140, 122), "अनसुनी", font=ImageFont.truetype(KH, 56, layout_engine=ImageFont.Layout.RAQM), fill=(210, 30, 40))
P = P.rotate(-6, expand=True, resample=Image.BICUBIC)
img.alpha_composite(P, (40, 505))
logo = Image.open("../../brand/logo.png").convert("RGBA").resize((96, 96), Image.LANCZOS); img.alpha_composite(logo, (W - 112, H - 112))
img.convert("RGB").save(T + "Chinakuri_thumb.jpg", quality=92)
