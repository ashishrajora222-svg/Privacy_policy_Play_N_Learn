import numpy as np, cv2
def key(rgb):
    """Chinakuri green (24,178,85) -> RGBA with despill and soft edge."""
    f = rgb.astype(np.int16)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    gr = g - np.maximum(r, b)
    a = np.clip((72 - gr) / 42.0, 0, 1)
    a = cv2.erode(a.astype(np.float32), np.ones((3, 3), np.uint8), iterations=2)
    a = cv2.GaussianBlur(a, (0, 0), 1.2)
    lim = (r + b) // 2 + 4
    g2 = np.where(g > lim, lim, g)
    out = np.dstack([r, g2, b]).clip(0, 255).astype(np.uint8)
    return out, (a * 255).astype(np.uint8)
