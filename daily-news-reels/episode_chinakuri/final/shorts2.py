"""Chinakuri Shorts v2 (true 9:16, chairperson 19 Dec: strong hook, screen moves every 2-3 s, medium music/SFX).
Layout: anchor always in the lower half (keyed, punch-in cuts), the upper half changes: GFX / card / footage /
big keyword. First 3 s: hook title + impact. Thin progress bar on top.
python3 shorts2.py N  -> S/shorts/short_N.mp4"""
import sys, os, subprocess as sp, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv, ARGS = ["x"], sys.argv[1:]
import chk_final as F
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from tmap import T, P as TP, CUM as TCUM
import captions as CAP
def LT(f, x):
    if f.startswith("tz"):
        k = int(f[2:]) - 1; tz = [(p, c) for p, c in zip(TP, TCUM) if p.get("tz")][k]
        return tz[1] + (x - tz[0]["a"]) / tz[0]["speed"]
    return T(f, x)
CAPS = {}
from shorts import SH, OUT, KH, MU, LOGO, YEL, WHITE, RED
W, H, FPS = 1080, 1920, 30
LONG = F.S and "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/chk_final/Chinakuri_final.mp4"
B = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/"
BGV = Image.open(HERE + "/bg_plain.png").convert("RGB").resize((int(1920 * 1920 / 1080), 1920))
BGV = BGV.crop(((BGV.width - W) // 2, 0, (BGV.width - W) // 2 + W, H))
def fnt(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def ctext(d, y, s, n, fill, font=KH, stroke=6, maxw=W - 90):
    f = fnt(font, n)
    while d.textlength(s, font=f) > maxw and n > 36: n -= 4; f = fnt(font, n)
    d.text((W / 2, y), s, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=(0, 0, 0))
ease = F.ease

def anchor_img(fr, zoom, big):
    rgb, a = F.key(fr)
    if big:      # face mode: person fills the width
        A = Image.fromarray(np.dstack([rgb, a]), "RGBA").crop((760, 0, 1560, 1080)); sc = 1080 / 800 * zoom
    else:
        A = Image.fromarray(np.dstack([rgb, a]), "RGBA").crop((600, 0, 1740, 1080)); sc = zoom
    return A.resize((int(A.width * sc), int(A.height * sc)), Image.BILINEAR)

def top_content(t, s, fr):
    """returns (RGBA image for the upper area or None, kind)"""
    typ = s["type"] if s else "face"
    if typ in ("gfx", "gfxbig", "broll", "img"):
        readers = {}
        if typ == "broll": readers[id(s)] = F.Reader(s["src"], s.get("ss", 0) + (t - s["t0"]) * s.get("rate", 1.0), s.get("filt", F.FILL))
        im = F.frame(t, None, readers)
        for r in readers.values(): r.close()
        return im.crop((90, 50, 1830, 1030)).resize((W, int(980 * W / 1740)), Image.BILINEAR).convert("RGBA"), "frame"
    if typ == "side":
        im = F.frame(t, None, {})
        return im.crop((900, 110, 1880, 920)).resize((W, int(810 * W / 980)), Image.BILINEAR).convert("RGBA"), "card"
    return None, "face"

def draw_caption(img, tl, sh):
    for a, b, txt in CAPS.get(sh["n"], []):
        if a <= tl < b:
            d = ImageDraw.Draw(img); f = fnt(KH, 78)
            words = txt.split(); lines = []; cur = ""
            for w_ in words:
                tt = (cur + " " + w_).strip()
                if d.textlength(tt, font=f) <= W - 140 or not cur: cur = tt
                else: lines.append(cur); cur = w_
            lines.append(cur); lines = lines[:2]
            y = 1440 - (len(lines) - 1) * 50
            for i, ln in enumerate(lines):
                tw_ = d.textlength(ln, font=f)
                d.rounded_rectangle((W / 2 - tw_ / 2 - 26, y + i * 100 - 52, W / 2 + tw_ / 2 + 26, y + i * 100 + 48), 16, fill=(0, 0, 0, 190))
                d.text((W / 2, y + i * 100), ln, font=f, fill=YEL if i == len(lines) - 1 and len(lines) > 1 else WHITE, anchor="mm")
            return

def compose(t_long, tl, dur, s, fr, sh, hook_on):
    img = BGV.copy().convert("RGBA")
    top, kind = top_content(t_long, s, fr)
    if kind == "face":
        A = anchor_img(fr, (s or {}).get("zoom", 1.0), True)
        ax = (W - A.width) // 2 + 10; ay = max(H - A.height, 480)
    else:
        A = anchor_img(fr, 0.86, False)
        ax = (W - A.width) // 2 + 20; ay = H - A.height + 40
    img.alpha_composite(A, (ax, ay))
    d = ImageDraw.Draw(img)
    if top is not None:
        y0 = 250 if kind == "frame" else 210
        sh_ = Image.new("RGBA", (top.width + 40, top.height + 40), (0, 0, 0, 0))
        ImageDraw.Draw(sh_).rectangle((20, 24, top.width + 20, top.height + 24), fill=(0, 0, 0, 150))
        img.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(12)), (-20, y0 - 20))
        img.alpha_composite(top, (0, y0)); d = ImageDraw.Draw(img)
    else:
        # face: live keyword boxes, big; otherwise the short's title, small
        y = 200
        if not hook_on and not any(a_ <= t_long < b_ for a_, b_, _, _ in (s or {}).get("kws", [])):
            ctext(d, 215, sh["top"][0], 64, WHITE); ctext(d, 300, sh["top"][1], 74, YEL)
        kws = [(a, b, txt, st) for a, b, txt, st in (s or {}).get("kws", []) if a <= t_long < b]
        for a, b, txt, st in kws[:2]:
            L = F.kw_box(txt, st); lt = t_long - a
            sc = (0.6 + 0.6 * ease(lt / 0.16)) if lt < 0.16 else 1.2 - 0.08 * ease((lt - 0.16) / 0.12)
            L2 = L.resize((max(2, int(L.width * sc * 1.25)), max(2, int(L.height * sc * 1.25))), Image.BILINEAR)
            img.alpha_composite(L2, ((W - L2.width) // 2, y)); y += L2.height + 20
        d = ImageDraw.Draw(img)
    # header + progress
    d.rectangle((0, 0, W, 10), fill=(40, 40, 50)); d.rectangle((0, 0, int(W * tl / dur), 10), fill=YEL)
    d.rounded_rectangle((40, 60, W - 40, 118), 12, fill=RED)
    d.text((W / 2, 89), "देशभक्त.1 · CHINAKURI खदान", font=fnt(MU, 34), fill=WHITE, anchor="mm")
    if hook_on:
        a = ease(tl / 0.25)
        L = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.rectangle((0, 0, W, 330), fill=(0, 0, 0, int(170 * a)))
        img.alpha_composite(L, (0, 130)); d = ImageDraw.Draw(img)
        ctext(d, 215, sh["top"][0], int(100 * (0.8 + 0.2 * a)), WHITE)
        ctext(d, 345, sh["top"][1], int(118 * (0.8 + 0.2 * a)), YEL)
    img.alpha_composite(LOGO.resize((96, 96), Image.LANCZOS), (W - 130, 140 if not hook_on else 480))
    draw_caption(img, tl, sh)
    return img.convert("RGB")

def build(sh):
    parts = ([sh["hook"]] if sh["hook"] else []) + [sh["main"]]
    dur = sum(b - a for a, b in parts); HOOK = 3.0
    src = getattr(CAP, f"C{sh['n']}", []); caps = []; off = 0.0
    for pa, pb in parts:
        for f, s0, s1, txt in src:
            a_, b_ = LT(f, s0), LT(f, s1)
            if b_ > pa and a_ < pb: caps.append((max(a_, pa) - pa + off, min(b_ + 0.15, pb) - pa + off, txt))
        off += pb - pa
    CAPS[sh["n"]] = caps
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", OUT + f"v_{sh['n']}.mp4"], stdin=sp.PIPE)
    tl = 0.0; cuts = []; prev = None
    for a, b in parts:
        anc = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-i", F.ANCHOR, "-t", f"{b - a:.3f}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
        n = int(round((b - a) * FPS)); last = None
        for i in range(n):
            t = a + i / FPS
            buf = anc.stdout.read(1920 * 1080 * 3)
            fr = np.frombuffer(buf, np.uint8).reshape(1080, 1920, 3) if len(buf) == 1920 * 1080 * 3 else last
            last = fr; s = F.shot_at(t)
            key_ = (id(s), s["type"] if s else None)
            if key_ != prev: cuts.append(tl); prev = key_
            enc.stdin.write(compose(t, tl, dur, s, fr, sh, tl < HOOK).tobytes())
            tl += 1 / FPS
        anc.kill(); cuts.append(tl)
    enc.stdin.close(); enc.wait()
    # audio: long mix segments + impact at 0 + light whoosh on cuts
    fc = []; ins = []
    for k, (a, b) in enumerate(parts):
        fc.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.05:.3f}:d=0.05[a{k}]"); ins.append(f"[a{k}]")
    fc.append("".join(ins) + f"concat=n={len(parts)}:v=0:a=1[base]")
    inp = ["-i", LONG, "-i", B + "impact.wav"]; fx = ["[1:a]volume=-12dB,adelay=50:all=1[i0]"]; mixin = ["[base]", "[i0]"]
    last_w = -9
    for c in cuts[1:-1]:
        if c - last_w < 2.0: continue
        last_w = c; k = len(inp) // 2
        inp += ["-i", B + "whoosh.wav"]; fx.append(f"[{k}:a]volume=-27dB,adelay={int(max(0, c - 0.1) * 1000)}:all=1[w{k}]"); mixin.append(f"[w{k}]")
    fc += fx
    fc.append("".join(mixin) + f"amix=inputs={len(mixin)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[out]")
    sp.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "48000", OUT + f"a_{sh['n']}.wav"], check=True)
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + f"v_{sh['n']}.mp4", "-i", OUT + f"a_{sh['n']}.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-shortest", "-movflags", "+faststart", OUT + f"short_{sh['n']}.mp4"], check=True)
    print("short", sh["n"], round(dur, 1), "cuts", len(cuts), flush=True)

if __name__ == "__main__":
    if ARGS and ARGS[0] == "still":
        sh = SH[int(ARGS[1]) - 1]; t = float(ARGS[2]); tl = float(ARGS[3]) if len(ARGS) > 3 else 5.0
        fr = sp.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", F.ANCHOR, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr = np.frombuffer(fr, np.uint8).reshape(1080, 1920, 3)
        compose(t, tl, 80, F.shot_at(t), fr, sh, tl < 3).save(OUT + f"st_{ARGS[1]}_{t}.jpg", quality=88)
    else:
        for sh in SH:
            if str(sh["n"]) in ARGS: build(sh)
