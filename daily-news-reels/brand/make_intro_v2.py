"""Logo-reveal intro with the official v2 logo (brand/logo_v2_1024.png).
Audio is kept from the old intro (brand/old/intro_end4s_v1.mp4). The logo itself is never redrawn.
Usage: python3 brand/make_intro_v2.py  -> brand/intro_end4s.mp4 (9:16) and brand/intro_end4s_16x9.mp4
"""
import subprocess, numpy as np, os
from PIL import Image, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
LOGO = Image.open(os.path.join(D, "logo_v2_1024.png")).convert("RGBA")
AUD = os.path.join(D, "old", "intro_end4s_v1.mp4")
FPS, DUR = 30, 3.8
N = int(FPS * DUR)

def ease_back(t):
    t = min(max(t, 0), 1); c = 1.6
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

def render(W, H, out, logo_w, cy):
    rng = np.random.default_rng(7)
    P = 260
    px = rng.uniform(0, W, P); py = rng.uniform(0, H, P)
    vs = rng.uniform(40, 160, P); sz = rng.uniform(1.0, 3.2, P); ph = rng.uniform(0, 6.3, P)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx = W / 2
    r = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    base = np.zeros((H, W, 3), np.float32)
    vign = np.clip(1 - r / (max(W, H) * 0.75), 0, 1)
    base += vign[..., None] * np.array([38, 16, 4], np.float32)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", AUD, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                           "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", out], stdin=subprocess.PIPE)
    lg_full = LOGO.resize((logo_w, logo_w), Image.LANCZOS)
    glow_src = Image.new("RGBA", lg_full.size, (255, 140, 30, 0)); glow_src.putalpha(lg_full.split()[3])
    for i in range(N):
        t = i / FPS
        f = base.copy()
        # flash burst
        if t < 0.9:
            k = 1 - t / 0.9
            f += (np.exp(-(r / (120 + 900 * t)) ** 2) * 255 * k)[..., None] * np.array([1.0, 0.62, 0.22])
        # pulsing glow behind logo
        g = 0.55 + 0.15 * np.sin(t * 5)
        f += (np.exp(-(r / (logo_w * 0.62)) ** 2) * 120 * g)[..., None] * np.array([1.0, 0.45, 0.1])
        # embers
        ey = (py - vs * t) % H; ex = px + 12 * np.sin(ph + t * 2)
        img = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
        arr = np.array(img).astype(np.float32)
        for x, y, s, p in zip(ex.astype(int), ey.astype(int), sz, ph):
            if x < 2 or y < 2 or x > W - 3 or y > H - 3:
                continue
            a = 0.5 + 0.5 * np.sin(p + t * 6)
            x0, x1, y0, y1 = max(x - 2, 0), min(x + 3, W), max(y - 2, 0), min(y + 3, H)
            arr[y0:y1, x0:x1] += np.array([255, 170, 60]) * a * (s / 3.2)
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        # logo
        s = ease_back((t - 0.15) / 0.9) if t > 0.15 else 0
        alpha = min(max((t - 0.15) / 0.35, 0), 1)
        if s > 0.02:
            lw = max(int(logo_w * (0.55 + 0.45 * s)), 2)
            lg = lg_full.resize((lw, lw), Image.LANCZOS)
            gl = glow_src.resize((lw + 60, lw + 60), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
            ga = gl.split()[3].point(lambda v: int(v * 0.8 * alpha)); gl.putalpha(ga)
            img.alpha_composite(gl, (int(cx - (lw + 60) / 2), int(cy - (lw + 60) / 2)))
            if alpha < 1:
                la = lg.split()[3].point(lambda v: int(v * alpha)); lg.putalpha(la)
            # light sweep 1.6-2.5s
            if 1.6 < t < 2.5:
                q = (t - 1.6) / 0.9
                L = np.array(lg).astype(np.float32)
                yy2, xx2 = np.mgrid[0:lw, 0:lw]
                band = np.exp(-(((xx2 + yy2) / (2 * lw) - q * 1.4 + 0.2) / 0.05) ** 2)
                L[..., :3] = np.clip(L[..., :3] + band[..., None] * 90, 0, 255)
                lg = Image.fromarray(L.astype(np.uint8), "RGBA")
            img.alpha_composite(lg, (int(cx - lw / 2), int(cy - lw / 2)))
        ff.stdin.write(np.array(img.convert("RGB")).tobytes())
    ff.stdin.close(); ff.wait()

if __name__ == "__main__":
    render(1080, 1920, os.path.join(D, "intro_end4s.mp4"), 820, 900)
    render(1920, 1080, os.path.join(D, "intro_end4s_16x9.mp4"), 760, 540)
