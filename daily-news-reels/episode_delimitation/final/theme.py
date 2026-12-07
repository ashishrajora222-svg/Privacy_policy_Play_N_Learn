"""Episode theme 'नक्शा और लकीर': dark map-room background with faint contour lines and one glowing red boundary line."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
W, H = 1920, 1080
def make():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    # base gradient navy -> deep maroon (bottom-right)
    t = np.clip((x / W) * 0.55 + (y / H) * 0.45, 0, 1)[..., None]
    base = np.array([10, 16, 30]) * (1 - t) + np.array([34, 10, 18]) * t
    # contour lines from smooth noise
    rng = np.random.default_rng(11)
    n = rng.normal(size=(H // 60 + 2, W // 60 + 2)).astype(np.float32)
    n = cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC); n = cv2.GaussianBlur(n, (0, 0), 25)
    n = (n - n.min()) / (n.max() - n.min())
    c = np.abs(((n * 18) % 1) - 0.5) < 0.035
    lines = cv2.GaussianBlur(c.astype(np.float32), (0, 0), 0.8)[..., None]
    img = base + lines * np.array([40, 60, 85]) * 0.55
    # vignette
    v = 1 - 0.55 * (((x - W * 0.55) / W) ** 2 + ((y - H * 0.5) / H) ** 2)[..., None]
    img = np.clip(img * v, 0, 255).astype(np.uint8)
    im = Image.fromarray(img).convert("RGBA")
    # glowing red boundary line (hand-drawn feel)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = []
    for k in range(0, 41):
        xx = W * 0.05 + k * W * 0.0225
        yy = H * 0.78 - 140 * np.sin(k / 6.0) - 60 * np.sin(k / 2.3) + rng.normal() * 6
        pts.append((xx, yy))
    d.line(pts, fill=(255, 40, 50, 255), width=5, joint="curve")
    glow = L.filter(ImageFilter.GaussianBlur(12))
    im.alpha_composite(glow); im.alpha_composite(glow); im.alpha_composite(L)
    return im.convert("RGB")
if __name__ == "__main__":
    make().save("bg.png")
