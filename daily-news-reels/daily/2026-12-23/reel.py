"""23 Dec Daily News, audio-only reel (1080x1920, 30fps). python3 reel.py audio | shot N | all | mix | final | still T [T..]
No anchor. Corner logo always on, y>=1450 black, captions under the logo row, every AI clip tagged."""
import sys, os, json, math, random, subprocess as sp, functools, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
R = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/"
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily23/"
RAW = S + "raw/"; MUS = S + "../music/"; B = R + "brand/"
KH, MU = R + "episode_chinakuri/fonts/Khand.ttf", R + "episode_chinakuri/fonts/Mukta.ttf"
W, H, FPS = 1080, 1920, 30
FADE, SAFE = 1330, 1450; CAPY = 318; SP = 1.12
YEL, WHITE, RED, ORG = (255, 210, 31), (255, 255, 255), (226, 38, 46), (255, 140, 40)
CLIPS = {"bus": RAW + "ai_untitled.mp4", "pedal": RAW + "ai_brake.mp4", "veg": RAW + "ai_veg.mp4"}

# ---- voice pieces (source seconds); gap after each piece in output seconds
PIECES = [(6.08, 10.66, .10), (10.90, 12.96, .06), (13.12, 18.78, .16), (19.20, 21.86, .10), (22.12, 25.50, .32),
          (26.58, 29.06, .08), (29.28, 30.34, 0), (30.52, 31.58, .05), (31.72, 34.68, .10), (34.92, 38.42, .06), (38.60, 41.04, .5)]
def tl():
    t = 0; o = []
    for a, b, g in PIECES: d = (b - a) / SP; o.append((a, b, t, t + d)); t += d + g
    return o, t
def T(x):
    o, end = tl()
    for a, b, t0, t1 in o:
        if x < a: return t0
        if x <= b: return t0 + (x - a) / SP
    return end
END = tl()[1]
CAP = [(10.96, "और उसी दिन"), (11.96, "*Gurugram* में"), (13.18, "एक flat में"), (14.5, "*आग* लग गई"), (15.26, "और उससे"), (15.96, "बचते हुए"), (16.7, "एक महिला की"), (17.82, "*मौत* हो गई"),
       (19.28, "दोनों हादसों का"), (20.42, "सवाल *एक ही* है"), (26.65, "*21 December*"), (28.03, "*Sangam Vihar*"), (29.34, "DTC की"), (30.54, "एक *electric* बस"),
       (31.79, "कई गाड़ियों"), (32.87, "और लोगों को"), (33.51, "*कुचलती* चली गई"), (34.98, "इसमें अभी तक"), (36.36, "*8* लोगों की"), (37.42, "*मौत* हो चुकी है"), (38.64, "और *30* से"), (39.3, "ज़्यादा लोग"), (40.14, "*घायल* हैं")]
NOCAP = [(0, 10.8), (21.9, 26.4)]

# ---- helpers
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
eo = lambda x: 1 - (1 - clamp(x)) ** 3
def back(x): x = clamp(x); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
@functools.lru_cache(None)
def F(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def text(img, xy, s, n, col, font=KH, st=0, anchor="mm", alpha=1., glow=None, scale=1., sc=(0, 0, 0)):
    n = max(8, int(n * scale)); f = F(font, n); d0 = ImageDraw.Draw(img); bb = d0.textbbox(xy, s, font=f, anchor=anchor, stroke_width=st)
    pad = 60 if glow else 14; x0, y0 = int(bb[0]) - pad, int(bb[1]) - pad; L = Image.new("RGBA", (int(bb[2] - bb[0]) + 2 * pad, int(bb[3] - bb[1]) + 2 * pad), (0, 0, 0, 0))
    p = (xy[0] - x0, xy[1] - y0)
    if glow:
        g = Image.new("RGBA", L.size, glow + (0,)); ImageDraw.Draw(g).text(p, s, font=f, fill=glow + (210,), anchor=anchor); L = Image.alpha_composite(L, g.filter(ImageFilter.GaussianBlur(22)))
    ImageDraw.Draw(L).text(p, s, font=f, fill=col + (255,), anchor=anchor, stroke_width=st, stroke_fill=sc + (255,))
    if alpha < 1: L.putalpha(L.getchannel("A").point(lambda v: int(v * max(0, alpha))))
    paste(img, L, x0, y0)
def paste(img, L, x, y):
    x, y = int(x), int(y); cx, cy = max(0, -x), max(0, -y); cw, ch = min(L.width, img.width - x), min(L.height, img.height - y)
    if cw > cx and ch > cy: img.alpha_composite(L.crop((cx, cy, cw, ch)), (x + cx, y + cy))
def tw(s, n, font=KH): return F(font, n).getlength(s)
def pill(img, cx, cy, s, n, bg, fg, font=KH, a=1., px=30, scale=1.):
    n = int(n * scale); w = tw(s, n, font) / 2 + px; h = n * .66; L = Image.new("RGBA", (int(2 * w) + 4, int(2 * h) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((1, 1, 2 * w, 2 * h), 16, fill=bg + (int(255 * a),)); d.text((w, h), s, font=F(font, n), fill=fg + (int(255 * a),), anchor="mm"); paste(img, L, cx - w, cy - h)
def dark(img, a, col=(6, 7, 14)): img.alpha_composite(Image.new("RGBA", img.size, col + (int(255 * a),)))
_yy, _xx = np.mgrid[0:H // 4, 0:W // 4]
def vign(col, k):
    r = np.hypot((_xx - W / 8) / (W / 8), (_yy - 180) / 260); a = (np.clip(r - .55, 0, 1) * 255 * k).clip(0, 255).astype(np.uint8)
    L = Image.new("RGBA", (W, H), col + (0,)); L.putalpha(Image.fromarray(a).resize((W, H), Image.BILINEAR)); return L
class Clip:
    """9:16 source shown from y=470 of the clip so the AI mark stays visible above the black zone."""
    def __init__(s, k, ss, rate=1.):
        s.p = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss}", "-i", CLIPS[k], "-vf", f"setpts=(PTS-STARTPTS)/{rate}" + (",minterpolate=fps=30:mi_mode=blend" if rate < 1 else "") + ",fps=30", "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE); s.f = None
    def next(s):
        b = s.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: s.f = Image.frombuffer("RGB", (W, H), b)
        return s.f
def view(fr, z=1., cx=.5, cy=.5, shift=470):
    """camera on the clip: z zoom around (cx, cy) of the visible window"""
    w, h = W / z, 1450 / z; x = clamp(cx * W - w / 2, 0, W - w); y = clamp(shift + cy * 1450 - h / 2, 0, H - h)
    o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); o.paste(fr.resize((W, 1450), Image.LANCZOS if z > 1.01 else Image.BILINEAR, box=(x, y, x + w, y + h)), (0, 0)); return o
def grade(img, r=1., g=1., b=1., c=1.):
    lut = []
    for k in (r, g, b): lut += [int(clamp((v / 255 - .5) * c + .5) * 255 * k) if k <= 1 else min(255, int(clamp((v / 255 - .5) * c + .5) * 255 * k)) for v in range(256)]
    return img.convert("RGB").point(lut).convert("RGBA")

# ---- GFX worlds
@functools.lru_cache(None)
def mapbg():
    rnd = random.Random(7); s = 2; M = Image.new("RGB", (1800 * s, 2200 * s), (11, 16, 30)); d = ImageDraw.Draw(M)
    def road(p, q, w, c, j=60, n=14):
        pts = [(p[0] + (q[0] - p[0]) * i / n + rnd.uniform(-j, j), p[1] + (q[1] - p[1]) * i / n + rnd.uniform(-j, j)) for i in range(n + 1)]
        d.line([(x * s, y * s) for x, y in pts], fill=c, width=w * s, joint="curve")
    for i in range(46): road((-50, rnd.uniform(0, 2200)), (1850, rnd.uniform(0, 2200)), 2, (28, 38, 62), 22)
    for i in range(40): road((rnd.uniform(0, 1800), -50), (rnd.uniform(0, 1800), 2250), 2, (28, 38, 62), 22)
    for i in range(7): road((-50, 200 + i * 300 + rnd.uniform(-80, 80)), (1850, 100 + i * 310 + rnd.uniform(-160, 160)), 7, (44, 60, 96), 30)
    for i in range(6): road((100 + i * 320, -50), (60 + i * 330 + rnd.uniform(-160, 160), 2250), 7, (44, 60, 96), 30)
    road((1500, -50), (1640, 2250), 38, (18, 44, 74), 55, 10)
    return M.resize((1800, 2200), Image.LANCZOS)
SV, GG = (1230, 860), (560, 1180)       # Sangam Vihar and Gurugram Sector 37: relative direction is true, distance schematic
def mapview(cx, cy, z):
    w, h = W / z, 1450 / z; x = clamp(cx - w / 2, 0, 1800 - w); y = clamp(cy - h / 2, 0, 2200 - h); o = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    o.paste(mapbg().resize((W, 1450), Image.BICUBIC, box=(x, y, x + w, y + h)), (0, 0)); return o, lambda p: ((p[0] - x) * z, (p[1] - y) * z)
def pin(img, p, t, col=RED, r=30):
    d = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); q = ImageDraw.Draw(d)
    for k in range(3):
        u = (t * .9 + k / 3) % 1
        if t > .25: q.ellipse((210 - 190 * u, 210 - 190 * u, 210 + 190 * u, 210 + 190 * u), outline=col + (int(200 * (1 - u)),), width=5)
    paste(img, d, p[0] - 210, p[1] - 210); dy = -300 * (1 - back(t / .35)); x, y = p[0], p[1] + dy
    P = Image.new("RGBA", (r * 8, r * 12), (0, 0, 0, 0)); q = ImageDraw.Draw(P); c = r * 4; k = r * 2
    q.polygon([(c - k * .86, r * 4 + k * .5), (c + k * .86, r * 4 + k * .5), (c, r * 11)], fill=col + (255,)); q.ellipse((c - k, r * 2, c + k, r * 6), fill=col + (255,)); q.ellipse((c - k * .42, r * 4 - k * .42, c + k * .42, r * 4 + k * .42), fill=(255, 255, 255, 255))
    P = P.resize((r * 4, r * 6), Image.LANCZOS); paste(img, P, x - r * 2, y - r * 5.5)
FL = 24; FH = 92; TWX = 640
@functools.lru_cache(None)
def tower():
    rnd = random.Random(3); hh = FL * FH + 260; I = Image.new("RGBA", (TWX, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(I); d.rectangle((0, 60, TWX, hh), fill=(36, 42, 60, 255)); d.rectangle((0, 60, 26, hh), fill=(52, 60, 84, 255)); d.rectangle((TWX - 26, 60, TWX, hh), fill=(24, 28, 42, 255)); d.rectangle((220, 10, 420, 60), fill=(30, 35, 52, 255))
    for f in range(FL):
        y = hh - 200 - (f + 1) * FH; d.rectangle((0, y + FH - 9, TWX, y + FH), fill=(58, 66, 92, 255))
        for c in range(4):
            x = 48 + c * 140; lit = rnd.random() < .34; col = (252, 214, 140) if lit else (18, 24, 40); d.rectangle((x, y + 14, x + 112, y + FH - 22), fill=col + (255,)); d.line((x + 56, y + 14, x + 56, y + FH - 22), fill=(48, 56, 80, 255), width=4)
            d.line((x - 4, y + FH - 34, x + 116, y + FH - 34), fill=(92, 102, 132, 255), width=3)
    d.rectangle((250, hh - 190, 390, hh), fill=(14, 18, 30, 255)); return I
def floor_y(n): return FL * FH + 260 - 200 - n * FH      # top of floor n in tower image
def sky(): 
    a = np.linspace(0, 1, 1450)[:, None, None]; g = (np.array([12, 16, 34]) * (1 - a) + np.array([58, 36, 44]) * a).astype(np.uint8); o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); o.paste(Image.fromarray(np.repeat(g, W, 1)), (0, 0)); return o
SKY = sky()
@functools.lru_cache(None)
def puff(r, col, a):
    n = r * 2; y, x = np.mgrid[0:n, 0:n]; q = np.clip(1 - np.hypot(x - r, y - r) / r, 0, 1) ** 1.6; L = np.zeros((n, n, 4), np.uint8); L[..., :3] = col; L[..., 3] = (q * a).astype(np.uint8); return Image.fromarray(L)
def fire(img, x, y, t, k=1.):
    rnd = random.Random(11); g = puff(330, ORG, int(210 * k * (0.85 + .15 * math.sin(t * 17)))); paste(img, g, x - 330, y - 330)
    for i in range(46):
        ph, sp_, dx = rnd.random(), rnd.uniform(.35, .6), rnd.uniform(-60, 60); u = (t * sp_ + ph) % 1; r = int((60 + 150 * u) / 10) * 10; paste(img, puff(r, (96, 92, 98), int(190 * k * (1 - u) * min(1, u * 6) / 12) * 12), x + dx + 130 * u + 26 * math.sin(3 * u + i) - r, y - 30 - 620 * u - r)
    for i in range(30):
        ph, sp_, dx = rnd.random(), rnd.uniform(1.2, 2.0), rnd.uniform(-58, 58); u = (t * sp_ + ph) % 1; r = max(10, int(74 * (1 - u) / 6) * 6); paste(img, puff(r, (255, 170 if i % 3 else 220, 60 if i % 3 else 130), int(200 * k * (1 - u) / 20) * 20), x + dx * (1 - .4 * u) - r, y + 26 - 120 * u - r)
def bldg(floor, z=1., cy=860):
    """tower with floor n at screen y=cy"""
    o = SKY.copy(); t = tower(); ty = floor_y(floor) + FH / 2; w, h = int(TWX * z), int(t.height * z); top = cy - ty * z
    y0 = max(0, int(-top / z)); y1 = min(t.height, int((1450 - top) / z) + 1); cr = t.crop((0, y0, TWX, y1)); cr = cr.resize((w, int(cr.height * z)), Image.LANCZOS); paste(o, cr, (W - w) // 2 + 60, top + y0 * z); return o
def lamp(on, t, s=1.):
    I = Image.new("RGBA", (440, 440), (0, 0, 0, 0))
    if on > 0:
        fl = 1 + .07 * math.sin(t * 13) + .04 * math.sin(t * 29); g = puff(200, (255, 150, 50), int(130 * on)); I.alpha_composite(g, (20, 0)); q = Image.new("RGBA", (440, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(q); hh = 96 * fl * on; sw = 5 * math.sin(t * 7)
        d.polygon([(220 + sw, 236 - hh), (246, 206), (238, 236), (220, 246), (202, 236), (194, 206)], fill=(255, 176, 50, 255)); d.polygon([(220 + sw * .6, 236 - hh * .6), (234, 218), (220, 240), (206, 218)], fill=(255, 244, 200, 255)); I.alpha_composite(q.filter(ImageFilter.GaussianBlur(2.2)))
    d = ImageDraw.Draw(I); d.pieslice((120, 176, 320, 326), 0, 180, fill=(150, 74, 40, 255)); d.ellipse((120, 232, 320, 270), fill=(108, 50, 28, 255)); d.ellipse((136, 238, 304, 264), fill=(70, 32, 20, 255)); return I.resize((int(440 * s),) * 2, Image.LANCZOS)

# ---- shots: (src_start, name). each draws f(lt, d, clip_frame)
def s_hook1(t, d, fr):
    o = grade(view(fr, 1.06 + .10 * t / d, .62, .36), 1., .93, .95, 1.12); o.alpha_composite(vign((90, 0, 0), .7)); u = t - .25
    if u > 0: text(o, (W / 2, 640), "बेक़ाबू बस", 210, WHITE, st=10, scale=1.7 - .7 * eo(u / .16), alpha=u / .1, glow=(200, 20, 20))
    return o
def s_hook2(t, d, fr):
    z = 1.75 + .10 * t / d; sh = 14 * math.exp(-t * 9); o = grade(view(fr, z, .72 + sh / 900 * math.sin(t * 90), .37 + sh / 1200 * math.cos(t * 80)), 1.05, .72, .72, 1.2); dark(o, .30, (40, 0, 0))
    text(o, (300, 700), "8", 520, YEL, st=12, scale=2.2 - 1.2 * eo(t / .18), alpha=t / .08, glow=(220, 30, 20)); u = t - .30
    if u > 0: x = 60 * (1 - eo(u / .2)); text(o, (500 + x, 630), "लोगों की", 130, WHITE, st=8, anchor="lm", alpha=u / .15); text(o, (500 + x, 780), "जान गई", 170, WHITE, st=9, anchor="lm", alpha=u / .15, glow=(200, 20, 20))
    return o
def s_map2(t, d, fr):
    e = eo(t / .9); cx, cy = SV[0] + (GG[0] + 60 - SV[0]) * e, SV[1] + (GG[1] - 90 - SV[1]) * e; o, m = mapview(cx, cy, 1.25 + .25 * e); a, b = m(SV), m(GG); L = Image.new("RGBA", o.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); n = int(40 * eo(t / .7)); mid = ((a[0] + b[0]) / 2, min(a[1], b[1]) - 260)
    pt = lambda u: ((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * mid[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * mid[1] + u * u * b[1])
    for i in range(n):
        if i % 2 == 0: q.line([pt(i / 40), pt((i + 1) / 40)], fill=YEL + (255,), width=9)
    o.alpha_composite(L); pin(o, a, 9, (120, 130, 160)); 
    if t > .55: pin(o, b, t - .55); pill(o, b[0], b[1] + 95, "Gurugram · Sector 37", 74, RED, WHITE, a=clamp((t - .7) / .15), scale=.8 + .2 * back((t - .7) / .3))
    return o
def s_fire(t, d, fr):
    e = eo(t / 1.5); fl = 3 + 13 * e; z = 1.0 + .45 * clamp((t - 1.5) / (d - 1.5)) * .6; o = bldg(fl, z, 800); x = W / 2 + 60 + (48 + 140 + 56 - TWX / 2) * z
    if t > .9: fire(o, x, 800 + (16 - 0 - fl) * -FH * z, t, clamp((t - .9) / .7))
    o.alpha_composite(vign((0, 0, 0), .8)); n = int(round(fl)); cx = 158
    text(o, (cx, 790), str(n), 190, YEL if n == 16 else WHITE, st=8, scale=1 + .12 * (n == 16) * math.exp(-max(0, t - 1.3) * 5)); text(o, (cx, 915), "वीं मंज़िल", 66, WHITE, st=5)
    u = t - (T(16.7) - T(13.12))
    if u > 0:
        a = clamp(u / .35); L = Image.new("RGBA", (W, 190), (8, 9, 16, int(225 * a))); ImageDraw.Draw(L).rectangle((0, 0, 14, 190), fill=RED + (int(255 * a),)); paste(o, L, -60 * (1 - eo(u / .35)), 1110); text(o, (80, 1165), "ILD Grand society, Gurugram", 54, (200, 206, 222), anchor="lm", alpha=a); text(o, (80, 1245), "42 साल की महिला की मौत", 88, WHITE, anchor="lm", alpha=a)
    return o
def s_split(t, d, fr):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 255)); e = eo(t / .35); a = grade(fr.convert("RGBA"), .8, .82, .9, 1.1).crop((0, 700, W, 1190)).resize((W, 490)); b = bldg(16, 1.0, 330); fire(b, W / 2 + 60 + 244 - TWX / 2, 330, t + 2, 1); b = b.crop((0, 60, W, 550))
    o.paste(a, (int(-W * (1 - e)), 385)); o.paste(b, (int(W * (1 - e)), 885)); ImageDraw.Draw(o).rectangle((0, 872, W, 888), fill=YEL)
    pill(o, 190, 445, "Delhi", 66, RED, WHITE, a=e); pill(o, 220, 1030, "Gurugram", 66, RED, WHITE, a=e); u = t - (T(20.42) - T(19.2))
    if u > 0: pill(o, W / 2, 880, "सवाल एक ही है", 120, YEL, (12, 14, 26), scale=.6 + .4 * back(u / .28), a=clamp(u / .1), px=44)
    return o
def s_ques(t, d, fr):
    o = view(fr, 1.3 + .1 * t / d, .6, .4).filter(ImageFilter.GaussianBlur(16)); dark(o, .72); p = 1 + .035 * math.sin(t * 5.2); text(o, (W / 2, 830), "?", 1000, (120, 20, 26), scale=p, alpha=.55)
    for w0, s, y, n, c in ((22.2, "लोगों की", 560, 150, WHITE), (22.86, "सुरक्षा", 735, 230, WHITE), (24.0, "किसकी", 930, 190, YEL), (24.5, "ज़िम्मेदारी है?", 1110, 190, YEL)):
        u = t - (T(w0) - T(22.12))
        if u > 0: text(o, (W / 2, y + 30 * (1 - eo(u / .2))), s, n, c, st=8, scale=1.25 - .25 * eo(u / .18), alpha=u / .12, glow=(180, 20, 20) if c == YEL else None)
    return o
def s_loc(t, d, fr):
    e = eo(t / 1.6); o, m = mapview(SV[0] - 160 * (1 - e), SV[1] + 40, .95 + 1.15 * e); p = m(SV); 
    if t > .3: pin(o, p, t - .3, r=38)
    o.alpha_composite(vign((0, 0, 0), .8)); u = t - .1; x = -500 * (1 - eo(u / .35)); L = Image.new("RGBA", (430, 230), (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.rounded_rectangle((0, 0, 429, 229), 22, fill=(248, 246, 238, 255)); q.rounded_rectangle((0, 0, 429, 70), 22, fill=RED + (255,)); q.rectangle((0, 40, 429, 70), fill=RED + (255,)); q.text((215, 36), "DECEMBER 2026", font=F(MU, 40), fill=WHITE, anchor="mm"); q.text((215, 152), "21", font=F(KH, 170), fill=(16, 18, 30), anchor="mm"); paste(o, L, 60 + x, 400)
    v = t - (T(28.03) - T(26.58))
    if v > 0: pill(o, p[0], p[1] + 150, "Sangam Vihar, Delhi", 104, YEL, (12, 14, 26), a=clamp(v / .1), scale=.7 + .3 * back(v / .3))
    return o
def s_dtc(t, d, fr):
    o = view(fr, 1.35, .60, .34); u = t - .35; bx = 200 + 0 * t
    if u > 0:
        L = Image.new("RGBA", o.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); e = eo(u / .3); q.line([(720, 640), (720 - 90 * e, 640 + 150 * e)], fill=YEL + (255,), width=7); q.ellipse((706, 626, 734, 654), fill=YEL + (255,)); o.alpha_composite(L); pill(o, 540, 850, "DTC की electric बस", 104, (12, 14, 26), YEL, a=clamp((u - .15) / .12), scale=.8 + .2 * back((u - .15) / .3))
    return o
def s_run(t, d, fr):
    sh = 5 * math.sin(t * 40); z = 1.25 + .35 * t / d; o = grade(view(fr, z, .72 + sh / 2000, .36 + sh / 2600), 1.05, .80, .80, 1.18); a = np.asarray(o.convert("RGB").resize((W // 2, H // 2))).astype(np.float32); k = 1 + int(9 * clamp(t / d)); acc = a.copy()
    for i in range(1, k): acc += np.roll(a, i * 3, 1)
    bl = Image.fromarray((acc / k).astype(np.uint8)).resize((W, H)).convert("RGBA"); o = Image.blend(o, bl, .55 * clamp(t / d)); o.alpha_composite(vign((120, 0, 0), .5 + .5 * t / d)); u = t - (T(33.51) - T(31.72))
    if u > 0: dark(o, .82 * eo(u / .5))
    if u > .1: text(o, (W / 2, 760), "कई गाड़ियाँ, कई लोग चपेट में", 104, WHITE, alpha=(u - .1) / .3, st=5)
    return o
def s_lamps(t, d, fr):
    o = Image.new("RGBA", (W, H), (9, 8, 13, 255)); u0 = .35; n = int(clamp((t - u0) / .13 + 1, 0, 8)) if t > u0 else 0
    for i in range(8):
        on = clamp((t - u0 - i * .13) / .25); L = lamp(on, t + i * 1.7, .60); paste(o, L, 4 + (i % 4) * 268 - 2 + 6, 400 + (i // 4) * 235)
    v = clamp(t / .3); w = clamp((t - u0 - 1.0) / .2); n and text(o, (300, 1050), str(n), 420, YEL, scale=1 + .06 * math.exp(-((t - u0) % .13) * 20) * (n < 8), alpha=v, glow=(190, 90, 20)); w and text(o, (470 + 40 * (1 - eo(w)), 950), "लोगों की", 120, WHITE, anchor="lm", alpha=w); w and text(o, (470 + 40 * (1 - eo(w)), 1130), "मौत", 200, WHITE, anchor="lm", alpha=w); return o
def s_inj(t, d, fr):
    o = Image.new("RGBA", (W, H), (9, 10, 18, 255)); L = Image.new("RGBA", o.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L)
    for x in range(0, W, 60): q.line((x, 380, x, 1330), fill=(30, 36, 54, 255), width=1)
    for y in range(390, 1331, 60): q.line((0, y, W, y), fill=(30, 36, 54, 255), width=1)
    def ecg(x):
        u = (x % 430) / 430; return -210 * math.exp(-((u - .5) / .018) ** 2) + 90 * math.exp(-((u - .55) / .02) ** 2) - 34 * math.exp(-((u - .3) / .04) ** 2) - 44 * math.exp(-((u - .75) / .05) ** 2)
    hx = int(W * 1.05 * clamp(t / (d * .8))); pts = [(x, 1110 + ecg(x)) for x in range(0, min(W, hx), 3)]
    if len(pts) > 1: g = Image.new("RGBA", o.size, RED + (0,)); ImageDraw.Draw(g).line(pts, fill=RED + (230,), width=18); L.alpha_composite(g.filter(ImageFilter.GaussianBlur(12))); q = ImageDraw.Draw(L); q.line(pts, fill=(255, 96, 96, 255), width=7, joint="curve"); q.ellipse((pts[-1][0] - 11, pts[-1][1] - 11, pts[-1][0] + 11, pts[-1][1] + 11), fill=(255, 255, 255, 255))
    o.alpha_composite(L); n = int(30 * eo(t / .8)); text(o, (W / 2, 610), f"{n}" + ("+" if n >= 30 else ""), 420, YEL, st=6, glow=(200, 70, 20), scale=1 + .1 * math.exp(-max(0, t - .75) * 7) * (n >= 30)); text(o, (W / 2, 860), "लोग घायल", 160, WHITE, st=6, alpha=t / .3); return o
SHOTS = [(6.08, s_hook1, ("bus", 2.2, 1.0)), (8.72, s_hook2, ("bus", 4.0, .8)), (10.90, s_map2, None), (13.12, s_fire, None), (19.20, s_split, ("bus", 2.6, 1.0)), (22.12, s_ques, ("bus", 5.0, .7)),
         (26.58, s_loc, None), (29.28, s_dtc, ("bus", 3.3, .75)), (31.72, s_run, ("bus", 4.6, 1.3)), (34.92, s_lamps, None), (38.60, s_inj, None)]
def times():
    ts = [0 if i == 0 else round((T(a) - .05) * FPS) for i, (a, _, _) in enumerate(SHOTS)] + [round(END * FPS)]; return ts
LOGO = Image.open(B + "logo.png").convert("RGBA").resize((104, 104), Image.LANCZOS)
def overlay(o, gt, shot, lt):
    L = Image.new("RGBA", (W, 420)); a = (np.linspace(1, 0, 420) ** 1.2 * 175).astype(np.uint8)[:, None].repeat(W, 1); L.putalpha(Image.fromarray(a)); o.alpha_composite(L, (0, 0))
    b = np.clip((np.arange(FADE, H) - FADE) / (SAFE - FADE), 0, 1); K = Image.new("RGBA", (W, H - FADE), (0, 0, 0, 0)); K.putalpha(Image.fromarray((b * 255).astype(np.uint8)[:, None].repeat(W, 1))); o.alpha_composite(K, (0, FADE))
    o.alpha_composite(LOGO, (36, 150)); text(o, (156, 204), "CockroachBiceps", 44, WHITE, MU, st=3, anchor="lm")
    if shot[2]: text(o, (40, 1300), "सांकेतिक दृश्य · AI", 34, (235, 235, 235), MU, st=3, anchor="lm")
    elif shot[1] in (s_fire, s_map2, s_loc): text(o, (40, 1334 if shot[1] is s_fire else 1300), "सांकेतिक चित्र" if shot[1] is s_fire else "सांकेतिक नक्शा", 32, (190, 196, 212), MU, st=3, anchor="lm")
    cur = None
    for i, (x, s) in enumerate(CAP):
        a_ = T(x); b_ = T(CAP[i + 1][0]) if i + 1 < len(CAP) else END
        if a_ <= gt < min(b_, a_ + 1.7): cur = (s, gt - a_)
    if cur and not any(T(p) - .02 <= gt < T(q_) for p, q_ in NOCAP):
        s, u = cur; parts = s.split("*"); n = int(78 * (.84 + .16 * eo(u / .12))); f = F(KH, n); x = W / 2 - sum(f.getlength(p) for p in parts) / 2
        for k, p in enumerate(parts): text(o, (x, CAPY), p, n, YEL if k % 2 else WHITE, st=6, anchor="lm") if p else None; x += f.getlength(p)
    if lt < 5 / 30 and gt > .2: k = 1 - lt / (5 / 30); o.alpha_composite(Image.new("RGBA", o.size, (255, 255, 255, int(70 * k * k))))
    return o
def frame(i, k, n, fr):
    lt = k / FPS; o = SHOTS[i][1](lt, n / FPS, fr)
    if i and k < 4: z = 1 + .10 * (1 - k / 4) ** 2; o = o.resize((W, H), Image.BILINEAR, box=(W / 2 - W / 2 / z, 725 - 725 / z, W / 2 + W / 2 / z, 725 + (H - 725) / z))
    return overlay(o, times()[i] / FPS + lt, SHOTS[i], lt).convert("RGB")
def shot(i):
    ts = times(); n = ts[i + 1] - ts[i]; c = Clip(*SHOTS[i][2]) if SHOTS[i][2] else None
    e = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", S + f"sh_{i:02d}.mp4"], stdin=sp.PIPE)
    for k in range(n): e.stdin.write(frame(i, k, n, c.next() if c else None).tobytes())
    e.stdin.close(); e.wait(); c and c.p.kill(); print("shot", i, n, flush=True)
def audio():
    ch = open(R + "episode_delimitation/chain.txt").read().strip(); fc = [f"[0:a]{ch},aformat=sample_rates=48000:channel_layouts=mono,asplit={len(PIECES)}" + "".join(f"[s{i}]" for i in range(len(PIECES)))]
    for i, ((a, b, t0, t1)) in enumerate(tl()[0]): d = (b - a) / SP; fc.append(f"[s{i}]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={SP},afade=t=in:d=0.012,afade=t=out:st={d - .02:.3f}:d=0.02,adelay={int(t0 * 1000)}:all=1[p{i}]")
    fc.append("".join(f"[p{i}]" for i in range(len(PIECES))) + f"amix=inputs={len(PIECES)}:normalize=0,apad,atrim=0:{END:.3f},loudnorm=I=-15:TP=-1.5:LRA=9[o]"); sp.run(["ffmpeg", "-v", "error", "-y", "-i", RAW + "voice.m4a", "-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", S + "voice.wav"], check=True)
def mix():
    ts = [t / FPS for t in times()]; ev = [("impact", .22, -9), ("boom", ts[1], -5), ("riser", T(22.12) - 1.0, -22), ("heartbeat", ts[5] + .2, -9), ("boom", T(24.0), -12), ("impact", ts[2] + .72, -17), ("impact", ts[6] + .5, -16), ("boom", ts[9], -14), ("boom", ts[10] + .72, -14)]
    ev += [("whoosh", x - .1, -21) for x in ts[2:-1]] + [("tick", ts[3] + .1 + k * .13, -20) for k in range(9)] + [("ding", ts[9] + .35 + k * .13, -30) for k in range(8)] + [("tick", ts[10] + k * .08, -22) for k in range(9)]
    inp = ["-i", S + "voice.wav", "-ss", "8", "-i", MUS + "surrender.mp3"]; fc = ["[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc]", f"[1:a]atrim=0:{END},aformat=sample_rates=48000:channel_layouts=stereo,lowpass=f=900,afade=t=in:d=1.5,afade=t=out:st={END - 1}:d=1,volume=-30dB[m0]", "[m0][sc]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=500[md]"]; mx = "[v][md]"
    for i, (n, t, v) in enumerate(ev): inp += ["-i", B + n + ".wav"]; fc.append(f"[{i + 2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={v}dB,adelay={int(max(0, t) * 1000)}:all=1[e{i}]"); mx += f"[e{i}]"
    fc.append(mx + f"amix=inputs={len(ev) + 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[o]"); sp.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", S + "mix.wav"], check=True)
def final():
    open(S + "cat.txt", "w").write("".join(f"file '{S}sh_{i:02d}.mp4'\n" for i in range(len(SHOTS)))); sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", S + "cat.txt", "-i", S + "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", S + "Preview_23Dec_30s.mp4"], check=True)
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "audio": audio(); print("END", END, [t / 30 for t in times()])
    elif c == "all":
        from concurrent.futures import ThreadPoolExecutor
        ids = [int(x) for x in sys.argv[2:]] or range(len(SHOTS))
        with ThreadPoolExecutor(4) as ex: list(ex.map(lambda i: sp.run([sys.executable, __file__, "shot", str(i)], check=True), ids))
    elif c == "shot": shot(int(sys.argv[2]))
    elif c == "mix": mix()
    elif c == "final": final()
    elif c == "still":
        ims = []
        for x in sys.argv[2:]:
            t = float(x); ts = times(); i = max(j for j in range(len(SHOTS)) if ts[j] / 30 <= t); k = int(t * 30) - ts[i]; fr = None
            if SHOTS[i][2]: n_, ss, r = SHOTS[i][2]; fr = Clip(n_, ss + k / 30 * r).next()
            ims.append(frame(i, k, ts[i + 1] - ts[i], fr).resize((432, 768)))
        n = 6; o = Image.new("RGB", (432 * n, 768 * math.ceil(len(ims) / n)))
        for j, m in enumerate(ims): o.paste(m, (432 * (j % n), 768 * (j // n)))
        o.save(S + "stills.jpg", quality=88)
