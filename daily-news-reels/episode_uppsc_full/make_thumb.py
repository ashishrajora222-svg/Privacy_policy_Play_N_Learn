"""UPPSC episode thumbnails (1280x720): real anchor frame (keyed) + protest still + 3-4 word text.
python3 make_thumb.py A|B out.jpg"""
import sys, subprocess as sp, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
sys.path.insert(0, S + "/ep2")
from keyer import key
W, H = 1280, 720
DEV = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
LAT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
YEL, RED, WHITE = (255, 214, 10), (225, 20, 35), (255, 255, 255)
LOGO = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/logo.png"

def frame(src, t):
    raw = sp.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)

def anchor(src, t):
    rgb = frame(src, t)[560:1620]
    rgba = key(rgb)
    im = Image.fromarray(rgba)
    # light grade: brighter face, a touch more contrast
    rgb_ = ImageEnhance.Contrast(ImageEnhance.Brightness(im.convert("RGB")).enhance(1.06)).enhance(1.08)
    rgb_.putalpha(im.getchannel("A"))
    return rgb_

def outline(im, px, col):
    a = np.array(im.getchannel("A"))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (px * 2 + 1, px * 2 + 1))
    d = cv2.dilate(a, k)
    L = Image.new("RGBA", im.size, col + (0,)); L.putalpha(Image.fromarray(d))
    L.alpha_composite(im); return L

def txt(d, xy, s, size, fill, stroke=8, sc=(0, 0, 0), anchor="la", font=DEV):
    f = ImageFont.truetype(font, size, layout_engine=ImageFont.Layout.RAQM)
    d.text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)
    return d.textbbox(xy, s, font=f, stroke_width=stroke, anchor=anchor)

def background():
    raw = sp.run(["ffmpeg", "-v", "error", "-ss", "12", "-i", S + "/uppsc_clips_hold/uppsc_dharna-dec2026-crowd-sitting_01_mirror.mp4",
                  "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    bg = Image.fromarray(np.frombuffer(raw, np.uint8).reshape(H, W, 3)).filter(ImageFilter.GaussianBlur(3))
    g = np.asarray(bg, np.float32); g = g * 0.35 + g.mean(-1, keepdims=True) * 0.65; g *= 0.42
    g[..., 0] += 18                                   # maroon cast
    bg = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")
    # dark gradient on the text side
    grad = np.linspace(235, 40, W)[None, :].repeat(H, 0).astype(np.uint8)
    L = Image.new("RGBA", (W, H), (8, 4, 6, 0)); L.putalpha(Image.fromarray(grad)); bg.alpha_composite(L)
    return bg

def build(kind, out):
    img = background()
    if kind == "C":
        a = anchor(S + "/ep4/src/part4.mp4", 127.0)     # mouth closed, serious, eyes to camera (chairperson: no wide-open mouth)
    elif kind == "A":
        a = anchor(S + "/ep2/src/part2.mp4", 280.0)
    else:
        a = anchor(S + "/ep2/src/part2.mp4", 319.2)
    s = 860 / a.height
    a = a.resize((int(a.width * s), int(a.height * s)), Image.LANCZOS)
    a = outline(a, 6, (255, 255, 255))
    img.alpha_composite(a, (W - a.width + 170, H - a.height + 90))
    d = ImageDraw.Draw(img)
    # UPPSC badge
    d.rounded_rectangle((40, 34, 300, 108), 12, fill=RED)
    txt(d, (170, 71), "UPPSC", 54, WHITE, stroke=0, anchor="mm", font=LAT)
    if kind == "A":
        txt(d, (36, 250), "5,640", 210, YEL, stroke=10, anchor="lm", font=LAT)
        txt(d, (44, 430), "मेधावी बाहर", 104, WHITE, stroke=9, anchor="lm")
        txt(d, (44, 560), "क्यों?", 120, YEL, stroke=9, anchor="lm")
    elif kind == "C":
        txt(d, (40, 190), "क्या फिर", 78, WHITE, stroke=8, anchor="lm")
        txt(d, (40, 300), "द्रोणाचार्य ने", 108, YEL, stroke=10, anchor="lm")
        txt(d, (40, 420), "माँग लिया", 100, WHITE, stroke=9, anchor="lm")
        f = ImageFont.truetype(DEV, 82, layout_engine=ImageFont.Layout.RAQM)
        bb = d.textbbox((60, 560), "एकलव्य का अंगूठा?", font=f, anchor="lm")
        d.rounded_rectangle((bb[0] - 20, bb[1] - 16, bb[2] + 20, bb[3] + 16), 14, fill=RED)
        d.text((60, 560), "एकलव्य का अंगूठा?", font=f, fill=WHITE, anchor="lm")
    else:
        txt(d, (40, 230), "मेरिट: पास", 120, (120, 235, 120), stroke=10, anchor="lm")
        txt(d, (40, 390), "गिनती: फ़ेल", 120, (255, 90, 90), stroke=10, anchor="lm")
        txt(d, (44, 540), "5,640 छात्र बाहर", 76, WHITE, stroke=8, anchor="lm")
    # small "3 नतीजे रद्द" stamp
    st = Image.new("RGBA", (420, 120), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, 414, 114), 12, outline=RED, width=8)
    txt(sd, (210, 62), "3 नतीजे रद्द", 64, RED, stroke=0, anchor="mm")
    st = st.rotate(0, expand=True, resample=Image.BICUBIC).resize((300, 86), Image.LANCZOS)
    img.alpha_composite(st, (318, 28))
    lg = Image.open(LOGO).convert("RGBA").resize((96, 96), Image.LANCZOS)
    img.alpha_composite(lg, (W - 116, 20))
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
