"""9:16 Reel covers (1080x1920), a different photo on each. Text, photo and face kept inside the centre 3:4 zone (y 240-1680).
python3 make_cover.py 1|2|3 out.jpg"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import make_thumb as T
import make_reel as R
W, H = 1080, 1920
YEL, RED, WHITE = T.YEL, T.RED, T.WHITE
LIB = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/library/15-Courts-Exams/"
C = {
    "1": dict(lines=[("5,640", 170, YEL, 360), ("मेधावी छात्र", 100, WHITE, 515), ("फिर भी Open से बाहर!", 72, WHITE, 622)],
              photo=LIB + "uppsc_gate-protest-crowd_01_pressphoto.jpg", fx=0.46, fy=0.0, blur_from=0.55, tag=None),
    "2": dict(lines=[("आरक्षण को", 100, WHITE, 350), ("बस से समझिए", 120, YEL, 478), ("UPPSC ने गलती कहाँ की?", 68, WHITE, 612)],
              photo=LIB + "uppsc_campus-memorial-wall-prayagraj_01_cc.jpg", fx=0.4, fy=0.25, blur_from=None, tag=None),
    "3": dict(lines=[("क्या फिर द्रोणाचार्य ने", 82, WHITE, 340), ("माँग लिया", 112, YEL, 460), ("एकलव्य का अंगूठा?", 84, "BOX", 598)],
              photo=LIB + "edu_coaching-street-banners-crowd_01_ai_numbers-visible.jpg", fx=0.5, fy=0.75, blur_top=0.6, tag="सांकेतिक"),
}
PY, PW, PH = 720, 1080, 608                                   # photo panel

def panel(c):
    im = Image.open(c["photo"]).convert("RGB")
    s = max(PW / im.width, PH / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - PW) * c["fx"]); y = int((im.height - PH) * c["fy"])
    im = im.crop((x, y, x + PW, y + PH))
    def soft(im, a, b, r):                                     # blend in a blurred copy, mask ramps a->b (fractions of height)
        bl = im.filter(ImageFilter.GaussianBlur(r))
        m = np.clip((np.arange(PH) / PH - a) / (b - a), 0, 1)[:, None].repeat(PW, 1)
        return Image.composite(bl, im, Image.fromarray((m * 255).astype(np.uint8)))
    if c.get("blur_from"): im = soft(im, c["blur_from"], c["blur_from"] + 0.25, 5)      # close-up faces of the press photo
    if c.get("blur_top"): im = soft(im, c["blur_top"], c["blur_top"] - 0.3, 6)          # banner phone numbers unreadable
    im = Image.fromarray(np.clip(np.asarray(im, np.float32) * 0.92, 0, 255).astype(np.uint8)).convert("RGBA")
    g = np.concatenate([np.zeros(PH - 220), np.linspace(0, 210, 220)])[:, None].repeat(PW, 1).astype(np.uint8)
    L = Image.new("RGBA", (PW, PH), (12, 5, 8, 0)); L.putalpha(Image.fromarray(g)); im.alpha_composite(L)
    return im

def build(k, out):
    c = C[k]
    g = np.linspace(0, 1, H)[:, None]
    arr = (np.array([46, 7, 12]) * (1 - g) + np.array([10, 5, 8]) * g)[:, None, :].repeat(W, 1).astype(np.uint8)
    img = Image.fromarray(arr).convert("RGBA")
    img.alpha_composite(panel(c), (0, PY))
    d = ImageDraw.Draw(img)
    d.rectangle((0, PY - 8, W, PY - 2), fill=RED)
    if c["tag"]:
        f = R.font(36); w = R.tw(c["tag"], f)
        d.rounded_rectangle((24, PY + 20, 24 + w + 32, PY + 72), 10, fill=(0, 0, 0, 200))
        R.mtext(d, (40, PY + 46), c["tag"], f, WHITE, anchor="lm")
    a = T.anchor(T.S + "/ep4/src/part4.mp4", 127.0)          # closed mouth (chairperson rule)
    s = 900 / a.width; a = a.resize((int(a.width * s), int(a.height * s)), Image.LANCZOS)
    a = T.outline(a, 6, (255, 255, 255))
    img.alpha_composite(a, (W - a.width + 170, 1010))
    d = ImageDraw.Draw(img)
    img.alpha_composite(R.LOGO, (W - 140, 250))
    for txt, sz, col, y in c["lines"]:
        while R.tw(txt, R.font(sz)) > 900: sz -= 4
        f = R.font(sz)
        if col == "BOX":
            w = R.tw(txt, f); d.rounded_rectangle((W / 2 - w / 2 - 26, y - sz * .62, W / 2 + w / 2 + 26, y + sz * .62), 16, fill=RED)
            R.mtext(d, (W / 2, y), txt, f, WHITE)
        else:
            R.mtext(d, (W / 2, y), txt, f, col, stroke=9)
    # stamp bottom-left, never over the face
    f = R.font(50); w = R.tw("3 नतीजे रद्द", f)
    d.rounded_rectangle((36, 1560, 36 + w + 44, 1640), 14, fill=(12, 12, 16), outline=RED, width=6)
    R.mtext(d, (58, 1600), "3 नतीजे रद्द", f, YEL, anchor="lm")
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
