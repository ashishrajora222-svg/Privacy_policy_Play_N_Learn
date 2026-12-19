"""Chinakuri Shorts (9:16) cut from the final long video + 9:16 thumbnails.
python3 shorts.py  -> S/shorts/short_N.mp4, thumb_N.jpg"""
import sys, os, subprocess as sp, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from tmap import T
from keyer import key
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
LONG = S + "/chk_final/Chinakuri_final.mp4"; ANCH = S + "/chk_raw/rough_v2.mp4"; OUT = S + "/shorts/"
os.makedirs(OUT, exist_ok=True)
KH = HERE + "/../fonts/Khand.ttf"; MU = HERE + "/../fonts/Mukta.ttf"; INT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
LOGO = Image.open(HERE + "/../../brand/logo.png").convert("RGBA")
YEL, WHITE, RED = (255, 210, 31), (255, 255, 255), (220, 30, 40)
W, H = 1080, 1920
SH = [
    dict(n=1, hook=None, main=(0.0, T("a", 7.4)), top=["चिट्ठी के 2 दिन बाद", "धमाका!"],
         th=["चिट्ठी आई,", "जवाब नहीं!"], th2="2 दिन बाद 42 मौतें", tht=58),
    dict(n=2, hook=(T("b", 47.0), T("b", 51.0)), main=(T("b", 4.0), T("b", 103.4)), top=["रोक वाली कंपनी को", "25 साल का ठेका?"],
         th=["रोक लगी,", "फिर भी ठेका!"], th2="Chinakuri का सच", tht=300),
    dict(n=3, hook=(T("b", 148.28), T("b", 152.3)), main=(T("b", 103.4), T("b", 199.9)), top=["हमारी नज़र में:", "मिलीभगत = भ्रष्टाचार"],
         th=["सिर्फ़ सरकारी", "प्रक्रिया?"], th2="या मिलीभगत?", tht=100),
    dict(n=4, hook=(T("b", 226.7), T("b", 231.0)), main=(T("b", 199.9), T("b", 284.6)), top=["₹500 रोज़ में", "मौत का काम"],
         th=["₹1,416 की सिफ़ारिश,", "मिले ₹500"], th2="मज़दूर की जान सस्ती?", tht=236),
]
def F(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def ctext(d, y, s, n, fill, font=KH, stroke=6):
    f = F(font, n)
    while d.textlength(s, font=f) > W - 80 and n > 40: n -= 4; f = F(font, n)
    d.text((W / 2, y), s, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=(0, 0, 0))

def base(top):
    bg = Image.open(HERE + "/bg_plain.png").convert("RGB").resize((int(1920 * 1920 / 1080), 1920))
    bg = bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((40, 150, W - 40, 190), 10, fill=RED)
    d.text((W / 2, 170), "देशभक्त.1 · CHINAKURI खदान", font=F(MU, 30), fill=WHITE, anchor="mm")
    ctext(d, 290, top[0], 96, WHITE); ctext(d, 410, top[1], 110, YEL)
    d.rectangle((0, 552, W, 1176), fill=(0, 0, 0))
    ctext(d, 1290, "पूरी कहानी, सबूतों के साथ:", 54, WHITE, MU, 3)
    ctext(d, 1370, "CockroachBiceps पर long video", 58, YEL, MU, 3)
    bg.alpha_composite(LOGO.resize((120, 120), Image.LANCZOS), (W // 2 - 60, 1430))
    return bg

def thumb(s):
    fr = sp.run(["ffmpeg", "-v", "error", "-ss", f"{s['tht']:.2f}", "-i", ANCH, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                capture_output=True).stdout
    f = np.frombuffer(fr, np.uint8).reshape(1080, 1920, 3); rgb, a = key(f)
    A = Image.fromarray(np.dstack([rgb, a]), "RGBA").crop((560, 0, 1780, 1080))
    A = ImageEnhance.Contrast(A).enhance(1.08).resize((1220 * 1150 // 1080, 1150), Image.LANCZOS)
    bgv = sp.run(["ffmpeg", "-v", "error", "-ss", "4", "-i", S + "/stock/m45321.mp4", "-frames:v", "1", "-vf", "scale=-2:1920,crop=1080:1920",
                  "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    img = Image.fromarray(np.frombuffer(bgv, np.uint8).reshape(H, W, 3)).filter(ImageFilter.GaussianBlur(3))
    img = ImageEnhance.Brightness(img).enhance(0.45).convert("RGBA")
    img.alpha_composite(A, ((W - A.width) // 2 + 40, H - A.height))
    d = ImageDraw.Draw(img)
    L = Image.new("RGBA", (W, H)); ld = ImageDraw.Draw(L)
    for y in range(700): ld.line([(0, y), (W, y)], fill=(0, 0, 0, int(190 * (1 - y / 700))))
    img.alpha_composite(L); d = ImageDraw.Draw(img)
    ctext(d, 230, s["th"][0], 130, YEL, stroke=8); ctext(d, 380, s["th"][1], 130, WHITE, stroke=8)
    d.rounded_rectangle((70, 480, W - 70, 590), 18, fill=RED)
    ctext(d, 534, s["th2"], 78, WHITE, stroke=3)
    img.alpha_composite(LOGO.resize((130, 130), Image.LANCZOS), (W - 170, 640))
    img.convert("RGB").save(OUT + f"thumb_{s['n']}.jpg", quality=92)

if __name__ == "__main__":
    for s in SH:
        if len(sys.argv) > 1 and str(s["n"]) not in sys.argv[1:]: continue
        base(s["top"]).convert("RGB").save(OUT + f"base_{s['n']}.png")
        thumb(s)
        parts = ([s["hook"]] if s["hook"] else []) + [s["main"]]
        fc = []; ins = []
        for k, (a, b) in enumerate(parts):
            fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale=1080:608[v{k}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.05:.3f}:d=0.05[a{k}]")
            ins.append(f"[v{k}][a{k}]")
        fc.append("".join(ins) + f"concat=n={len(parts)}:v=1:a=1[cv][ca]")
        fc.append("[1:v][cv]overlay=0:560:shortest=1,format=yuv420p[ov]")
        sp.run(["ffmpeg", "-v", "error", "-y", "-i", LONG, "-loop", "1", "-i", OUT + f"base_{s['n']}.png", "-filter_complex", ";".join(fc),
                "-map", "[ov]", "-map", "[ca]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", OUT + f"short_{s['n']}.mp4"], check=True)
        print("short", s["n"], flush=True)
