"""v2 background: same navy->maroon gradient, no lines; UP heritage skyline band (vidIQ AI illustration) along the bottom.
Writes bg.png (with monuments, for anchor shots) and bg_plain.png (for full-screen graphics)."""
import numpy as np, cv2
from PIL import Image
W, H = 1920, 1080
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
t = np.clip((x / W) * 0.55 + (y / H) * 0.45, 0, 1)[..., None]
base = np.array([12, 20, 40]) * (1 - t) + np.array([38, 12, 22]) * t
v = 1 - 0.5 * (((x - W * 0.5) / W) ** 2 + ((y - H * 0.45) / H) ** 2)[..., None]
plain = np.clip(base * v, 0, 255)
Image.fromarray(plain.astype(np.uint8)).save("bg_plain.png")
m = cv2.cvtColor(cv2.imread("monuments_raw.jpg"), cv2.COLOR_BGR2RGB).astype(np.float32)
lum = m.max(axis=2)
rows = np.where(lum.max(axis=1) > 60)[0]; y0, y1 = rows.min() - 4, rows.max() + 2
m = m[y0:y1]; lum = lum[y0:y1]
s = W / m.shape[1]; bh = int(m.shape[0] * s)
m = cv2.resize(m, (W, bh), interpolation=cv2.INTER_AREA); lum = cv2.resize(lum, (W, bh), interpolation=cv2.INTER_AREA)
a = np.clip((lum - 25) / 60.0, 0, 1)[..., None] * 0.62          # muted, like a backdrop
col = m * 0.85 + np.array([20, 10, 40]) * 0.15
img = plain.copy(); yb = H - bh - 6
img[yb:yb + bh] = img[yb:yb + bh] * (1 - a) + col * a
# soft glow behind the skyline
glow = np.zeros((H, W), np.float32); glow[yb:yb + bh] = a[..., 0]
glow = cv2.GaussianBlur(glow, (0, 0), 30)[..., None]
img = np.clip(img + glow * np.array([40, 30, 80]) * 0.5, 0, 255)
Image.fromarray(img.astype(np.uint8)).save("bg.png")
print("band height", bh)
