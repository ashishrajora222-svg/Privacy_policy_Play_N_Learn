"""Chinakuri Shorts v2 (true 9:16, chairperson 19 Dec: strong hook, screen moves every 2-3 s, medium music/SFX).
Layout: anchor always in the lower half (keyed, punch-in cuts), the upper half changes: GFX / card / footage /
big keyword. First 3 s: hook title + impact. Thin progress bar on top.
python3 shorts2.py N  -> S/shorts/short_N.mp4"""
import sys, os, re, subprocess as sp, numpy as np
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
        A = Image.fromarray(np.dstack([rgb, a]), "RGBA").crop((700, 0, 1620, 1080)); sc = 1.15 * zoom
    else:
        A = Image.fromarray(np.dstack([rgb, a]), "RGBA").crop((600, 0, 1740, 1080)); sc = zoom
    return A.resize((int(A.width * sc), int(A.height * sc)), Image.BILINEAR)

def top_content(t, s, fr):
    """returns (RGBA image for the upper area or None, kind)"""
    typ = s["type"] if s else "face"
    c = (s or {}).get("card") or {}
    if typ in ("gfx", "side") and c.get("reveal") and (t - s.get("c0", s["t0"])) < min(c["reveal"]) - 0.1 and c.get("kind") not in ("letter", "mine", "meter", "chairs"):
        return None, "face"                      # card still empty: show the anchor instead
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

_md = open("/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/chk/v4_tws.md").read()
BOLD = set(w.strip("।,?!\"“”") for ph in re.findall(r"\*\*(.+?)\*\*", _md) for w in ph.split())
STOP = {"के", "की", "का", "को", "में", "से", "ने", "है", "हैं", "थी", "था", "थे", "ही", "भी", "और", "पर", "ये", "यह", "वो", "इसी", "उसी", "एक", "दो", "हर", "तक", "हो", "जो", "कि", "नहीं", "अपनी", "अपना"}
BOLD = {w for w in BOLD if w not in STOP and len(w) > 1}
BOLD |= {"42", "36", "25", "19", "53", "75%", "मिलीभगत", "चाबी", "बाहर", "धमाका", "धमाका!", "रोक"}
BAND = 1500

def draw_caption(img, tl, sh):
    """running caption: 1-2 words at a time, yellow if the word was bold in the script; below the face."""
    for a, b, txt in CAPS.get(sh["n"], []):
        if not (a <= tl < b): continue
        ws = txt.split(); chunks = []; i = 0
        while i < len(ws):
            take = 1 if len(ws[i]) > 7 or i + 1 >= len(ws) else 2
            chunks.append(ws[i:i + take]); i += take
        wt = [sum(len(w) + 2 for w in c) for c in chunks]; tot = sum(wt); acc = a
        for c, w_ in zip(chunks, wt):
            e = acc + (b - a) * w_ / tot
            if acc <= tl < e:
                lt = tl - acc; sc = 0.82 + 0.18 * ease(lt / 0.12)
                d = ImageDraw.Draw(img); n = int(104 * sc); f = fnt(KH, n)
                parts = [(w, YEL if w.strip("।,?!\"“”()") in BOLD else WHITE) for w in c]
                full = " ".join(w for w, _ in parts)
                while d.textlength(full, font=f) > W - 120 and n > 50: n -= 6; f = fnt(KH, n)
                x = W / 2 - d.textlength(full, font=f) / 2
                for w, col in parts:
                    d.text((x, 1600), w, font=f, fill=col, anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0))
                    x += d.textlength(w + " ", font=f)
                return
            acc = e
        return

def compose(t_long, tl, dur, s, fr, sh, hook_on):
    img = BGV.copy().convert("RGBA")
    top, kind = top_content(t_long, s, fr)
    if hook_on: top, kind = None, "face"          # hook title alone on top, no overlapping graphic
    if kind == "face":
        A = anchor_img(fr, (s or {}).get("zoom", 1.0), True)
        ax = (W - A.width) // 2 + 10; ay = 500 if hook_on else 360
    else:
        A = anchor_img(fr, 0.6, False)
        ax = (W - A.width) // 2 + 15; ay = 810
    img.alpha_composite(A, (ax, ay))
    d = ImageDraw.Draw(img)
    if top is not None:
        if top.height > 640: top = top.resize((int(top.width * 640 / top.height), 640), Image.BILINEAR)
        x0 = (W - top.width) // 2; y0 = 150
        sh_ = Image.new("RGBA", (top.width + 40, top.height + 40), (0, 0, 0, 0))
        ImageDraw.Draw(sh_).rectangle((20, 24, top.width + 20, top.height + 24), fill=(0, 0, 0, 150))
        img.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(12)), (x0 - 20, y0 - 20))
        img.alpha_composite(top, (x0, y0)); d = ImageDraw.Draw(img)
    elif not hook_on:
        kws = [(a, b, txt, st) for a, b, txt, st in (s or {}).get("kws", []) if a <= t_long < b]
        if not kws:
            ctext(d, 200, sh["top"][0], 60, WHITE); ctext(d, 280, sh["top"][1], 70, YEL)
        y = 150
        for a, b, txt, st in kws[:1]:
            L = F.kw_box(txt, st); lt = t_long - a
            sc = (0.6 + 0.5 * ease(lt / 0.16)) if lt < 0.16 else 1.1 - 0.06 * ease((lt - 0.16) / 0.12)
            L2 = L.resize((max(2, int(L.width * sc)), max(2, int(L.height * sc))), Image.BILINEAR)
            img.alpha_composite(L2, ((W - L2.width) // 2, y))
        d = ImageDraw.Draw(img)
    # bottom band (captions live here, never over the face)
    L = Image.new("RGBA", (W, H - BAND + 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for yy in range(40): ld.line([(0, yy), (W, yy)], fill=(10, 10, 14, int(235 * yy / 40)))
    ld.rectangle((0, 40, W, H), fill=(10, 10, 14, 235))
    img.alpha_composite(L, (0, BAND - 40)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 10), fill=(40, 40, 50)); d.rectangle((0, 0, int(W * tl / dur), 10), fill=YEL)
    d.rounded_rectangle((40, 40, W - 40, 96), 12, fill=RED)
    d.text((W / 2, 68), "देशभक्त.1 · CHINAKURI खदान", font=fnt(MU, 32), fill=WHITE, anchor="mm")
    if hook_on:
        a = ease(tl / 0.25)
        ctext(d, 230, sh["top"][0], int(100 * (0.8 + 0.2 * a)), WHITE)
        ctext(d, 370, sh["top"][1], int(118 * (0.8 + 0.2 * a)), YEL)
    img.alpha_composite(LOGO.resize((84, 84), Image.LANCZOS), (W - 120, BAND + 10))
    draw_caption(img, tl, sh)
    return img.convert("RGB")

def make_caps(sh, parts):
    src = getattr(CAP, f"C{sh['n']}", []); caps = []; off = 0.0
    for pa, pb in parts:
        for f, s0, s1, txt in src:
            a_, b_ = LT(f, s0), LT(f, s1)
            if b_ > pa and a_ < pb: caps.append((max(a_, pa) - pa + off, min(b_ + 0.15, pb) - pa + off, txt))
        off += pb - pa
    CAPS[sh["n"]] = caps

def build(sh):
    parts = ([sh["hook"]] if sh["hook"] else []) + [sh["main"]]
    dur = sum(b - a for a, b in parts); HOOK = 3.0
    make_caps(sh, parts)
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
    # end card: guide viewers from the Short to the long video (chairperson rule, 19 Dec)
    sp.run(["python3", HERE + "/endcard.py", OUT + "end.mp4"], check=True)
    o = OUT + f"short_{sh['n']}.mp4"; tmp = o + ".end.mp4"
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", o, "-i", OUT + "end.mp4", "-filter_complex",
            "[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]fps=30,format=yuv420p,setsar=1[v1];[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];"
            "[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]",
            "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, o)
    print("short", sh["n"], round(dur, 1), "cuts", len(cuts), flush=True)

if __name__ == "__main__":
    if ARGS and ARGS[0] == "still":
        sh = SH[int(ARGS[1]) - 1]; t = float(ARGS[2]); tl = float(ARGS[3]) if len(ARGS) > 3 else 5.0
        make_caps(sh, ([sh["hook"]] if sh["hook"] else []) + [sh["main"]])
        fr = sp.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", F.ANCHOR, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr = np.frombuffer(fr, np.uint8).reshape(1080, 1920, 3)
        compose(t, tl, 80, F.shot_at(t), fr, sh, tl < 3).save(OUT + f"st_{ARGS[1]}_{t}.jpg", quality=88)
    else:
        for sh in SH:
            if str(sh["n"]) in ARGS: build(sh)
