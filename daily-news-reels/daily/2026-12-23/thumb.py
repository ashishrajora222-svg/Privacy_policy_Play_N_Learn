"""23 Dec cover: five leaders (sticker cut-outs) peeking over a sealed file. python3 thumb.py"""
import os, numpy as np, onnxruntime as ort
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/"; R = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/"
KH = R + "episode_chinakuri/fonts/Khand.ttf"; MU = R + "episode_chinakuri/fonts/Mukta.ttf"; W, H = 1080, 1920; YEL, WHITE, RED = (255, 210, 31), (255, 255, 255), (214, 26, 38)
SRC = {"modi": R + "library/14-Leaders/leader_modi_01.jpg", "yogi": R + "library/14-Leaders/leader_yogi_01.jpg", "akhilesh": R + "library/14-Leaders/leader_akhilesh_01.jpg", "priyanka": R + "library/14-Leaders/leader_priyanka_01.jpg", "rahul": D + "leaders/dl/rahul_portrait.png"}
SE = None
def cut(n):
    f = D + f"daily23/cut_{n}.png"
    if os.path.exists(f): return Image.open(f)
    global SE; SE = SE or ort.InferenceSession(D + "seg/isnet-general-use.onnx"); im = Image.open(SRC[n]).convert("RGB")
    a = np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32); a = a / a.max() - .5; m = SE.run(None, {SE.get_inputs()[0].name: a.transpose(2, 0, 1)[None]})[0][0, 0]; m = (m - m.min()) / (m.max() - m.min())
    M = Image.fromarray((np.clip((m - .15) / .7, 0, 1) * 255).astype(np.uint8)).resize(im.size, Image.LANCZOS); im = im.convert("RGBA"); im.putalpha(M); im.save(f); return im
def sticker(im, w, flip=False):
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    p = 30; o = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0)); o.alpha_composite(im, (p, p)); a = o.getchannel("A").point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(255, max(0, (v - 12) * 9)))
    e = Image.new("RGBA", o.size, (255, 255, 255, 255)); e.putalpha(a); e.alpha_composite(o); return e
def font(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
if __name__ == "__main__":
    import sys
    if "cuts" in sys.argv:
        o = Image.new("RGB", (2000, 420), (0, 160, 90)); 
        for i, n in enumerate(SRC): c = cut(n); print(n, c.size); c.thumbnail((400, 420)); o.paste(c, (i * 400, 0), c)
        o.save(D + "daily23/cuts.jpg")
    y, x = np.mgrid[0:H, 0:W]; a = np.clip(np.hypot((x - 540) / 900, (y - 900) / 1000), 0, 1)[..., None]; an = np.arctan2(y - 1000, x - 540); ray = (np.sin(an * 22) > 0)[..., None] * 9.
    bg = np.array((112, 26, 30)) * (1 - a) + np.array((16, 8, 14)) * a + ray * (1 - a); img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    def put(n, w, cx, top, crop=None, er=None):
        c = cut(n).copy()
        if er: ImageDraw.Draw(c).polygon(er, fill=(0, 0, 0, 0))
        if crop: c = c.crop(crop)
        if n == "yogi": e = Image.new("RGBA", (c.width, c.height + 420)); e.paste(c.crop((0, c.height - 60, c.width, c.height)).resize((c.width, 480)), (0, c.height - 60)); e.paste(c, (0, 0)); c = e  # plain kurta continues down behind the front row
        st = sticker(c, w); sh = Image.new("RGBA", st.size, (0, 0, 0, 0)); sh.putalpha(st.getchannel("A").point(lambda v: int(v * .55)).filter(ImageFilter.GaussianBlur(10))); X, Y = int(cx - st.width / 2), int(top); s2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s2.paste(sh, (X + 8, Y + 12)); s2.paste(st, (X, Y), st); s2.paste((0, 0, 0, 0), (0, 1316, W, H)); img.alpha_composite(s2)
    FT, FB, RB = 1318, 1640, 1545
    put("modi", 800, 345, 520, er=[(0, 0), (76, 0), (76, 400), (0, 400)]); put("yogi", 480, 745, 530)
    put("rahul", 500, 205, 830); put("priyanka", 900, 850, 772, er=[(0, 0), (252, 0), (254, 128), (276, 160), (281, 200), (279, 585), (0, 585)]); put("akhilesh", 340, 548, 905)
    d = ImageDraw.Draw(img); C1, C2, C3 = (240, 200, 122, 255), (206, 158, 80, 255), (120, 78, 30, 255)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, FT - 20, W, FT + 20), fill=(0, 0, 0, 150)); img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(img)
    for i in range(3): d.rounded_rectangle((44 + i * 6, FT - 18 + i * 7, W - 44 - i * 6, FT + 60), 8, fill=(250 - i * 6, 246 - i * 6, 234 - i * 8, 255), outline=(170, 160, 140, 255), width=2)
    d.rounded_rectangle((24, FT, W - 24, FB), 26, fill=C1, outline=C3, width=7)
    d.rectangle((24, RB, W - 24, RB + 46), fill=RED + (255,)); d.rectangle((24, RB, W - 24, RB + 6), fill=(255, 90, 96, 255))
    def t(y, s, n, col, p=KH, st=8, x=W / 2, mw=W - 90, sc=(0, 0, 0)):
        fo = font(p, n)
        while d.textlength(s, font=fo) > mw: n -= 4; fo = font(p, n)
        d.text((x, y), s, font=fo, fill=col, anchor="mm", stroke_width=st, stroke_fill=sc)
    t(305, "सब इसी FILE में", 176, WHITE, st=11); t(488, "बंद है!", 200, YEL, st=12)
    t(1400, "UP की सीटें", 118, (70, 34, 10), st=0); t(1492, "Congress-SP की deal कब पक्की?", 70, (110, 40, 20), st=0, mw=860)
    cy = RB + 24; d.ellipse((W / 2 - 52, cy - 52, W / 2 + 52, cy + 52), fill=(160, 14, 26, 255), outline=(255, 120, 120, 255), width=5); d.rounded_rectangle((W / 2 - 20, cy - 4, W / 2 + 20, cy + 27), 5, fill=WHITE); d.arc((W / 2 - 15, cy - 29, W / 2 + 15, cy + 17), 180, 360, fill=WHITE, width=7)
    t(1735, "जनता के मुद्दे किस file में?", 118, WHITE, st=8)
    lg = Image.open(R + "brand/logo_v2_1024.png").convert("RGBA").resize((124, 124), Image.LANCZOS); img.alpha_composite(lg, (118, 28)); d.text((180, 178), "CockroachBiceps", font=font(MU, 40), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    img.convert("RGB").save(D + "daily23/DailyNews_23Dec2026_cover.jpg", quality=93)
