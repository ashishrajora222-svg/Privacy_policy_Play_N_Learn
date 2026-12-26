"""9:16 Reels cut from the final 16:9 episode (v6): title bar, the episode picture, big captions, end card.
python3 make_reel.py 1|2 out.mp4"""
import os, sys, subprocess as sp, numpy as np, importlib
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
SRC = S + "/comp/UPPSC_full_16x9_v6.mp4"
W, H, FPS = 1080, 1920, 25
DEV = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
YEL, RED, WHITE = (255, 214, 10), (225, 20, 35), (255, 255, 255)
LOGO = Image.open("/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/logo.png").convert("RGBA").resize((110, 110), Image.LANCZOS)
END = 3.0

REELS = {
    "1": dict(ep="ep2", off=293.56, a=320.51, b=365.71,
              title=[("5,640 मेधावी छात्र", YEL), ("फिर भी Open से बाहर!", WHITE)], tag="UPPSC खोजी रिपोर्ट"),
    "2": dict(ep="ep1", off=15.0, a=159.0, b=214.72,
              title=[("UP Roadways की बस से", YEL), ("समझिए UPPSC का खेल", WHITE)], tag="UPPSC खोजी रिपोर्ट"),
    "3": dict(ep="ep3", off=914.8, a=1005.75, b=1046.53,
              title=[("क्या फिर द्रोणाचार्य ने", YEL), ("माँग लिया एकलव्य का अंगूठा?", WHITE)], tag="UPPSC खोजी रिपोर्ट"),
}

LAT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
_fc = {}
def font(n, lat=False):
    k = (n, lat)
    if k not in _fc: _fc[k] = ImageFont.truetype(LAT if lat else DEV, n, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
import re as _re
def runs(s):
    """split into (text, is_latin) runs; spaces/punct/digits stay with the current run."""
    out = []
    for ch in s:
        if "\u0900" <= ch <= "\u097F": lat = False
        elif ch.isascii() and ch.isalpha(): lat = True
        else: lat = out[-1][1] if out else False
        if out and out[-1][1] == lat: out[-1][0] += ch
        else: out.append([ch, lat])
    return out
def tw(s, f):
    n = f.size; d = ImageDraw.Draw(Image.new("L", (1, 1)))
    return sum(d.textlength(t, font=font(n, lat)) for t, lat in runs(s))
def mtext(d, xy, s, f, fill, anchor="mm", stroke=0, sc=(0, 0, 0)):
    n = f.size; x0 = xy[0] - (tw(s, f) / 2 if anchor[0] == "m" else 0)
    for t, lat in runs(s):
        ft = font(n, lat)
        d.text((x0, xy[1]), t, font=ft, fill=fill, anchor="l" + anchor[1], stroke_width=stroke, stroke_fill=sc)
        x0 += d.textlength(t, font=ft)

def captions(cfg):
    """caption groups (start, end, text) in reel time, from the part's own timeline."""
    os.environ["BODY"] = "1"; os.environ["SPEEDMAP"] = f"{S}/{cfg['ep']}/speedmap.json"
    sys.path.insert(0, f"{S}/{cfg['ep']}"); os.chdir(f"{S}/{cfg['ep']}")
    R = importlib.import_module("render")
    out = []
    for i, s in enumerate(R.SEG):
        a = R.T[i][0] + cfg["off"] - cfg["a"]; b = R.T[i][1] + cfg["off"] - cfg["a"]
        if b <= 0 or a >= cfg["b"] - cfg["a"]: continue
        a = max(a, 0)
        if out and out[-1][2] == s["cap"]: out[-1][1] = b
        else: out.append([a, b, s["cap"]])
    return out

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

def base():
    g = np.linspace(0, 1, H)[:, None]
    top = np.array([42, 6, 10]); bot = np.array([8, 6, 8])
    arr = (top * (1 - g) + bot * g)[:, None, :].repeat(W, 1).astype(np.uint8)
    return Image.fromarray(arr).convert("RGBA")

def render(kind, out):
    cfg = REELS[kind]; caps = captions(cfg)
    dur = cfg["b"] - cfg["a"]; total = dur + END
    BG = base(); d0 = ImageDraw.Draw(BG)
    # title (stays on screen) inside the Shorts safe zone
    y = 250
    for s, col in cfg["title"]:
        sz = 78
        while tw(s, font(sz)) > 800: sz -= 2
        f = font(sz)
        mtext(d0, (W / 2, y), s, f, col, stroke=6); y += 100
    tag = cfg["tag"]; f = font(34); w = tw(tag, f)
    d0.rounded_rectangle((W / 2 - w / 2 - 22, 152, W / 2 + w / 2 + 22, 202), 8, fill=RED)
    mtext(d0, (W / 2, 177), tag, f, WHITE)
    BG.alpha_composite(LOGO, (40, 140))
    VY = 470                                             # episode picture (cropped above its own small captions)
    rd = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{cfg['a']:.3f}", "-t", f"{dur:.3f}", "-i", SRC,
                   "-vf", f"fps={FPS},crop=1920:950:0:0,scale=1080:534", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-ss", f"{cfg['a']:.3f}", "-t", f"{dur:.3f}", "-i", SRC,
                    "-filter_complex", f"[1:a]afade=t=in:d=0.15,afade=t=out:st={dur - 0.4:.2f}:d=0.4,apad=whole_dur={total:.2f}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], stdin=sp.PIPE)
    sz = 1080 * 534 * 3; last = None; cf = font(56)
    for k in range(int(total * FPS)):
        t = k / FPS
        img = BG.copy()
        if t < dur:
            b = rd.stdout.read(sz)
            if len(b) == sz: last = Image.fromarray(np.frombuffer(b, np.uint8).reshape(534, 1080, 3))
        if last is not None:
            fr = last.convert("RGBA")
            if t >= dur:                                   # end card: dim the last frame
                fr = Image.blend(fr, Image.new("RGBA", fr.size, (0, 0, 0, 255)), 0.6)
            img.alpha_composite(fr, (0, VY))
        d = ImageDraw.Draw(img)
        d.rectangle((0, VY - 6, W, VY - 2), fill=RED); d.rectangle((0, VY + 536, W * min(1, t / dur), VY + 542), fill=YEL)
        if t < dur:
            for a, b_, s in caps:
                if a <= t < b_:
                    lines = wrap(s, cf, 900)[:3]
                    y0 = 1130
                    for i, ln in enumerate(lines):
                        mtext(d, (W / 2, y0 + i * 80), ln, cf, WHITE, stroke=5)
                    break
        else:
            q = min(1, (t - dur) / 0.4)
            f1, f2 = font(64), font(46)
            d.rounded_rectangle((90, 1080, 990, 1330), 24, fill=(12, 12, 16, int(240 * q)), outline=RED, width=5)
            mtext(d, (W / 2, 1160), "पूरी पड़ताल देखें", f1, YEL)
            mtext(d, (W / 2, 1250), "Cockroach Biceps पर लंबा वीडियो", f2, WHITE)
        enc.stdin.write(img.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); rd.kill()
    print(kind, "done", round(total, 2))

if __name__ == "__main__":
    render(sys.argv[1], os.path.abspath(sys.argv[2]))
