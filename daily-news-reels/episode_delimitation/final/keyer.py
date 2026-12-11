import numpy as np, cv2
def key(rgb):
    """flat virtual green (22,166,79) -> RGBA with despill and soft edge."""
    f = rgb.astype(np.int16)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    gr = g - np.maximum(r, b)                       # greenness
    a = np.clip((90 - gr) / 55.0, 0, 1)             # gr>=90 -> bg, gr<=35 -> fg
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.0)
    a = cv2.erode(a, np.ones((3, 3), np.uint8))
    lim = np.maximum(r, b) + 6
    g2 = np.where(g > lim, lim, g)                  # despill
    out = np.dstack([r, g2, b]).clip(0, 255).astype(np.uint8)
    return out, (a * 255).astype(np.uint8)
