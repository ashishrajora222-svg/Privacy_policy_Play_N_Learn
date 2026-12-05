"""9:16 Reel covers (1080x1920). Text kept inside the centre 3:4 zone (y 240-1680) so the Instagram grid crop keeps it.
python3 make_cover.py 1|2|3 out.jpg"""
import sys, subprocess as sp, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import make_thumb as T
import make_reel as R
W, H = 1080, 1920
YEL, RED, WHITE = T.YEL, T.RED, T.WHITE
LINES = {
    "1": [("5,640", 230, YEL), ("मेधावी छात्र", 120, WHITE), ("फिर भी Open से बाहर!", 84, WHITE)],
    "2": [("आरक्षण को", 110, WHITE), ("बस से समझिए", 130, YEL), ("UPPSC ने गलती कहाँ की?", 76, WHITE)],
    "3": [("क्या फिर द्रोणाचार्य ने", 92, WHITE), ("माँग लिया", 128, YEL), ("एकलव्य का अंगूठा?", 96, "BOX")],
}
def bg():
    raw = sp.run(["ffmpeg", "-v", "error", "-ss", "12", "-i", T.S + "/uppsc_clips_hold/uppsc_dharna-dec2026-crowd-sitting_01_mirror.mp4",
                  "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    im = Image.fromarray(np.frombuffer(raw, np.uint8).reshape(H, W, 3)).filter(ImageFilter.GaussianBlur(4))
    g = np.asarray(im, np.float32); g = g * 0.35 + g.mean(-1, keepdims=True) * 0.65; g *= 0.38; g[..., 0] += 18
    im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")
    grad = np.concatenate([np.full(1000, 200), np.linspace(200, 40, H - 1000)])[:, None].repeat(W, 1).astype(np.uint8)
    L = Image.new("RGBA", (W, H), (8, 4, 6, 0)); L.putalpha(Image.fromarray(grad)); im.alpha_composite(L)
    return im
def build(k, out):
    img = bg()
    a = T.anchor(T.S + "/ep4/src/part4.mp4", 127.0)          # closed mouth (chairperson rule)
    s = 1500 / a.width; a = a.resize((int(a.width * s), int(a.height * s)), Image.LANCZOS)
    a = T.outline(a, 6, (255, 255, 255))
    img.alpha_composite(a, ((W - a.width) // 2, 560))
    d = ImageDraw.Draw(img)
    # UPPSC badge + logo
    f = R.font(56, True); w = R.tw("UPPSC", f)
    d.rounded_rectangle((W / 2 - w / 2 - 30, 268, W / 2 + w / 2 + 30, 348), 14, fill=RED)
    R.mtext(d, (W / 2, 308), "UPPSC", f, WHITE)
    img.alpha_composite(R.LOGO, (W - 150, 254))
    y = 470
    for txt, sz, col in LINES[k]:
        while R.tw(txt, R.font(sz)) > 960: sz -= 4
        f = R.font(sz)
        if col == "BOX":
            w = R.tw(txt, f); d.rounded_rectangle((W / 2 - w / 2 - 26, y - sz * .62, W / 2 + w / 2 + 26, y + sz * .62), 16, fill=RED)
            R.mtext(d, (W / 2, y), txt, f, WHITE)
        else:
            R.mtext(d, (W / 2, y), txt, f, col, stroke=9)
        y += int(sz * (0.95 if sz > 180 else 1.12)) + 10
    # stamp left of the face, below the headline (never over the face)
    f = R.font(50); w = R.tw("3 नतीजे रद्द", f)
    d.rounded_rectangle((40, 1560, 40 + w + 44, 1640), 14, fill=(12, 12, 16), outline=RED, width=6)
    R.mtext(d, (62, 1600), "3 नतीजे रद्द", f, YEL, anchor="lm")
    img.convert("RGB").save(out, quality=93)
if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
