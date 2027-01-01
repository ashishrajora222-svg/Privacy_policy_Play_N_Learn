"""Chinakuri theme: charcoal -> deep rust, faint coal-seam strata, ember glow at the bottom, mine headframe silhouette (left)."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
W, H = 1920, 1080
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
t = np.clip((x / W) * 0.35 + (y / H) * 0.65, 0, 1)[..., None]
base = np.array([16, 16, 20]) * (1 - t) + np.array([46, 20, 12]) * t
v = 1 - 0.55 * (((x - W * 0.5) / W) ** 2 + ((y - H * 0.45) / H) ** 2)[..., None]
img = base * v
# strata: soft wavy darker/lighter bands
for k in range(9):
    yy = 140 + k * 115 + 18 * np.sin(x / 260 + k)
    band = np.exp(-((y - yy) / 6) ** 2)[..., None]
    img = img + band * (np.array([5, 3, 2]) if k % 2 else np.array([-3, -3, -3]))
plain = np.clip(img, 0, 255)
Image.fromarray(plain.astype(np.uint8)).save("bg_plain.png")
# ember glow
glow = np.exp(-((y - H) / 230) ** 2)[..., None] * np.array([90, 34, 8]) * 0.55
im = np.clip(plain + glow, 0, 255).astype(np.uint8)
P = Image.fromarray(im).convert("RGBA")
L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
c = (0, 0, 0, 95); bx, by = 120, 1080
# headframe: two legs, cross braces, wheel on top
d.line([(bx, by), (bx + 150, 470)], fill=c, width=14); d.line([(bx + 300, by), (bx + 150, 470)], fill=c, width=14)
d.line([(bx + 300, by), (bx + 420, 620)], fill=c, width=12)
for k in range(5):
    yy = by - 110 - k * 110; w = (by - yy) / (by - 470) * 150
    d.line([(bx + 150 - (150 - w) - 0, yy), (bx + 150 + (150 - w), yy)], fill=c, width=8)
d.ellipse((bx + 90, 410, bx + 210, 530), outline=c, width=12)
d.line([(bx + 150, 470), (bx + 420, 620)], fill=c, width=8)
d.rectangle((0, 1000, 700, 1080), fill=c)
L = L.filter(ImageFilter.GaussianBlur(1.2))
P.alpha_composite(L)
P.convert("RGB").save("bg.png")
