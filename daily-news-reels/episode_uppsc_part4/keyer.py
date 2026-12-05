import numpy as np, cv2
K3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
K5 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
TEAL_ROW = 300   # rows of the 1320-high crop (source y >= 900); chair edges both sides of the anchor
def key(rgb, lo=14, hi=60):
    """rgb uint8 HxWx3 -> RGBA uint8.
    Green-difference matte, closed + choked 2px (phone sharpening halo), soft edge.
    Edge colour is replaced by colour pulled from the solid interior (no green/red fringe on hair)."""
    f = rgb.astype(np.float32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    d = g - np.maximum(r, b)
    a = 1 - np.clip((d - lo) / (hi - lo), 0, 1)
    # recording 2: teal chair back shows beside the shoulders/elbows -> treat as background
    if TEAL_ROW is not None:
        t = (b - r > 20) & (g - r > 12) & (r < 130) & (d < 14)
        t[:TEAL_ROW] = False
        t[:, 360:720] &= np.zeros_like(t[:, 360:720])   # never touch the face/torso column
        t = cv2.dilate(t.astype(np.uint8), K5).astype(bool)
        a[t] = 0
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, K3)
    a = cv2.erode(a, K5)
    a = cv2.GaussianBlur(a, (0, 0), 1.3)
    # despill interior
    g2 = np.minimum(g, (r + b) / 2 + np.abs(r - b) * 0.3 + 2)
    F = np.stack([r, g2, b], -1)
    core = (a > 0.985).astype(np.float32)
    core = cv2.erode(core, K3)
    num = cv2.GaussianBlur(F * core[..., None], (0, 0), 3.0)
    den = cv2.GaussianBlur(core, (0, 0), 3.0)[..., None]
    inner = num / np.maximum(den, 1e-3)
    w = np.clip((a - 0.6) / 0.38, 0, 1)[..., None] * (den > 0.02)
    w = np.where(den > 0.02, w, 1.0)
    F = F * w + inner * (1 - w)
    return np.dstack([np.clip(F, 0, 255), a * 255]).astype(np.uint8)
