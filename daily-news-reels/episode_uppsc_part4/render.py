"""UPPSC episode part 4 renderer: green-screen 9:16 -> 16:9, keyed anchor in a light beam + GFX.
python3 render.py video <worker> <nworkers>   -> part_<worker>.mp4
python3 render.py still <t> out.jpg
python3 render.py audio                       -> audio.m4a
"""
import sys, os, json, math, subprocess as sp, numpy as np, cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gfx
from gfx import W, H, text, card, tl, clamp, ease_out, P, RED, YEL, WHITE
from keyer import key
from edl import SEG, SCENES, SPD, HOOK, SFX_EXTRA, CAPTION_OFF
import json as _json
# compile mode: BODY=1 -> no per-part hook/end card; per-scene speeds from SPEEDMAP (json {scene: spd})
BODY = os.environ.get("BODY") == "1"
if BODY: HOOK = 0.0
_SPM = _json.load(open(os.environ["SPEEDMAP"])) if os.environ.get("SPEEDMAP") else {}
for _s in SEG: _s["spd"] = float(_SPM.get(_s["scene"], SPD))

FPS = 25
SRC = HERE + "/src/part4.mp4"
BR = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/"
CROP_Y, CROP_H = 600, 1320            # source crop (1080 wide)
AS = 1080 / CROP_H                     # display scale for full-height anchor

# ---------- timeline ----------
T = []; t = HOOK
for s in SEG:
    d = (s["e"] - s["s"]) / s["spd"]
    T.append((t, t + d)); t += d
SPEECH_END = t
END = 0.0 if BODY else 4.0
TOTAL = t + END
# scenes: name -> start time (first segment) and segment-relative marks
SC_START, SC_MARKS, SC_END, SC_SEGS = {}, {}, {}, {}
for i_, ((a, b), s) in enumerate(zip(T, SEG)):
    n = s["scene"]
    SC_START.setdefault(n, a); SC_MARKS.setdefault(n, []).append(a - SC_START[n]); SC_END[n] = b; SC_SEGS.setdefault(n, []).append(i_)
import re
def _res(v, n, sh=0.0):
    if isinstance(v, str):
        m = re.fullmatch(r"m(\d+)(?:@([\d.]+))?(?:\+([\d.]+))?", v)
        if m:
            k = int(m.group(1)); x = SC_MARKS[n][k]
            if m.group(2): x += float(m.group(2)) / SEG[SC_SEGS[n][k]]["spd"]
            if m.group(3): x += float(m.group(3))
            return x - sh
        return v
    if isinstance(v, list): return [_res(x, n, sh) for x in v]
    if isinstance(v, tuple): return tuple(_res(x, n, sh) for x in v)
    if isinstance(v, dict): return {k: _res(x, n, sh) for k, x in v.items()}
    return v
for _n in list(SCENES):
    if _n in SC_MARKS:
        sc_ = SCENES[_n]
        t0 = _res(sc_.get("t0", 0), _n)
        new = {k: (_res(v, _n) if k == "sfx" else _res(v, _n, t0)) for k, v in sc_.items() if k != "t0"}
        new["t0"] = t0; new["dur"] = SC_END[_n] - SC_START[_n]
        SCENES[_n] = new
# caption groups: consecutive segments with the same caption fade as one
CAPG = []
for i, s in enumerate(SEG):
    if i and SEG[i - 1]["cap"] == s["cap"]: CAPG.append(CAPG[-1])
    else: CAPG.append(i)
def seg_at(t):
    for i, (a, b) in enumerate(T):
        if a <= t < b: return i
    return None

# ---------- background ----------
BGW = np.asarray(Image.open(HERE + "/bg_wide.png").convert("RGB"))
# widen to 3000 so the beam can follow the anchor
_pad = np.zeros((1080, 3000, 3), np.uint8) + 3
_pad[:, 200:2800] = BGW
BGW = _pad; BEAM_X = 1500
BG_PIL = Image.fromarray(BGW)
rng = np.random.default_rng(7)
DUST = rng.uniform([-200, 0, 0.2, 1], [200, H, 1.0, 3.0], (80, 4))
LOGO = Image.open(BR + "logo.png").convert("RGBA").resize((84, 84), Image.LANCZOS)

LAYOUT_X = {"C": 960, "P": 960, "R": 1430, "L": 490, "B": 960, "N": 960}
def bg_at(ax):
    off = int(clamp(BEAM_X - ax, 0, 3000 - W))
    return BG_PIL.crop((off, 0, off + W, H)).convert("RGBA"), BEAM_X - off

def dust(img, t, beam_x):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for x0, y0, a, s in DUST:
        y = (y0 - t * 14 * s) % H; x = beam_x + x0 + math.sin(t * 0.5 + y0) * 12
        al = int(80 * a * clamp(1 - abs(x - beam_x) / 230) * clamp(1 - y / 900))
        if al > 2: d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 235, 200, al))
    img.alpha_composite(L)

# ---------- anchor look: skin smoothing, grade, warm top light, rim ----------
YY = np.linspace(0, 1, CROP_H, dtype=np.float32)[:, None]
TOPLIGHT = (1.10 - 0.22 * YY)                 # brighter at the head, falls off to the waist
LUT = np.clip(255 * (np.linspace(0, 1, 256) ** 0.95), 0, 255)
SC_ = np.linspace(0, 1, 256); LUT = np.clip(255 * (SC_ + 0.06 * np.sin(2 * np.pi * (SC_ - 0.5)) * 0.5 * (1 - abs(SC_ - .5) * 2)), 0, 255)
def look(rgba):
    rgb = rgba[..., :3]; a = rgba[..., 3].astype(np.float32) / 255
    sm = cv2.bilateralFilter(rgb, 9, 28, 7)
    rgb = cv2.addWeighted(rgb, 0.45, sm, 0.55, 0)
    bl = cv2.GaussianBlur(rgb, (0, 0), 1.2)
    rgb = cv2.addWeighted(rgb, 1.35, bl, -0.35, 0)          # gentle sharpen back on eyes/beard
    f = rgb.astype(np.float32)
    f = f * TOPLIGHT[..., None]
    f[..., 0] *= 1.04; f[..., 1] *= 1.0; f[..., 2] *= 0.93     # warm, matches the beam
    f = (f - 128) * 1.06 + 128 + 3
    # warm rim light from above on the edges
    er = cv2.erode(a, np.ones((9, 9), np.uint8))
    rim = cv2.GaussianBlur(np.clip(a - er, 0, 1), (0, 0), 3) * np.clip(1.25 - YY * 1.6, 0, 1)
    f += rim[..., None] * np.array([120, 95, 60], np.float32)
    out = np.dstack([np.clip(f, 0, 255), a * 255]).astype(np.uint8)
    # feather the frame-cut edges (left/right/bottom of the camera frame)
    out[..., 3] = (out[..., 3].astype(np.float32) * EDGE).astype(np.uint8)
    return out
EDGE = np.ones((CROP_H, 1080), np.float32)
EDGE[:, :40] *= np.linspace(0, 1, 40)[None]; EDGE[:, -40:] *= np.linspace(1, 0, 40)[None]

def _probe_fps(path):
    r = sp.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", path],
               capture_output=True, text=True).stdout.strip()
    a, b = r.split("/"); return float(a) / float(b)
SRC_FPS = _probe_fps(SRC)

class SegReader:
    """Reads source frames of one segment (native 30 fps) on demand; frame(t_src) -> nearest frame at/below t_src."""
    SFPS = SRC_FPS
    def __init__(self): self.i = None; self.p = None
    def get(self, i, src_t):
        s = SEG[i]
        if self.i != i:
            if self.p: self.p.kill(); self.p.wait()
            self.p = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{s['s']:.3f}", "-i", SRC, "-t", f"{s['e'] - s['s'] + 0.3:.3f}",
                               "-vf", f"crop=1080:{CROP_H}:0:{CROP_Y},hqdn3d=1.5:1.5:4:4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                              stdout=sp.PIPE, stderr=sp.DEVNULL)
            self.i = i; self.idx = -1; self.cur = None
        want = int((src_t - s["s"]) * self.SFPS + 1e-6)
        sz = 1080 * CROP_H * 3
        while self.idx < want:
            b = self.p.stdout.read(sz)
            if len(b) < sz: break
            self.cur = b; self.idx += 1
        if self.cur is None: raise RuntimeError(f"no frame for segment {i}")
        return np.frombuffer(self.cur, np.uint8).reshape(CROP_H, 1080, 3)

def place_anchor(img, rgba, layout, lt, ax):
    im = Image.fromarray(rgba)
    if layout == "P":
        s = AS * (1.28 + 0.03 * clamp(lt / 5))
        im = im.resize((int(1080 * s), int(CROP_H * s)), Image.BILINEAR)
        img.alpha_composite(im, (int(ax - im.width / 2), int(H - im.height + 330 * s / AS * 0.55)))
    else:
        s = AS
        im = im.resize((int(1080 * s), int(CROP_H * s)), Image.BILINEAR)
        img.alpha_composite(im, (int(ax - im.width / 2), H - im.height + 10))

# ---------- overlays ----------
def chrome(img, t, chap):
    img.alpha_composite(LOGO, (44, 32))
    text(img, (142, 62), "COCKROACH BICEPS", 28, alpha=0.95)
    text(img, (142, 96), "संवाद से समाधान तक", 21, fill=(200, 200, 205), alpha=0.9, bold=False)
    lab = "खोजी रिपोर्ट  |  UPPSC"
    w = tl(lab, 26) + 40
    card(img, (W - 44 - w, 40, W - 44, 90), fill=RED + (255,), rad=6)
    text(img, (W - 44 - w / 2, 65), lab, 26, anchor="mm", shadow=False)
    if chap:
        text(img, (W - 44, 120), chap, 22, fill=(190, 190, 196), anchor="rm", bold=False)

def caption(img, s, lt, dur, layout):
    if not s: return
    size = 40
    w = tl(s, size)
    if w > 1500: size = int(size * 1500 / w); w = tl(s, size)
    a = clamp(lt / 0.12) * clamp((dur - lt) / 0.1)
    cx, cy = 960, 1000
    card(img, (cx - w / 2 - 24, cy - 33, cx + w / 2 + 24, cy + 33), fill=(0, 0, 0, int(170 * a)), rad=10)
    text(img, (cx, cy), s, size, anchor="mm", alpha=a, shadow=False)

VR = {}
def broll(img, spec, gt):
    """full-frame b-roll: image (ken burns) or video, with tags."""
    pth = spec["src"]
    if pth.endswith(".mp4"):
        if pth not in VR: VR[pth] = gfx.rr.VidReader(pth, W, H, FPS)
        fr = VR[pth].frame(gt + spec.get("ss", 0)).convert("RGBA")
        img.alpha_composite(fr)
    else:
        gfx.paste_fit(img, gfx.load(pth), (0, 0, W, H), kb=clamp(gt / spec.get("kbd", 7)), focus=spec.get("focus", (0.5, 0.5)))
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for y in range(760, H, 4): d.rectangle((0, y, W, y + 4), fill=(0, 0, 0, int(200 * (y - 760) / (H - 760))))
    img.alpha_composite(L)
    p = P(gt, 0.15, 0.4)
    if spec.get("label"):
        w = tl(spec["label"], 30)
        card(img, (60, 150, 60 + w + 40, 202), fill=RED + (int(255 * p),), rad=6)
        text(img, (80 + w / 2, 176), spec["label"], 30, anchor="mm", alpha=p, shadow=False)
    if spec.get("old"):
        w = tl(spec["old"], 30)
        card(img, (60, 216, 60 + w + 40, 268), fill=(0, 0, 0, int(200 * p)), rad=6, border=YEL + (int(255 * p),), bw=2)
        text(img, (80 + w / 2, 242), spec["old"], 30, fill=YEL, anchor="mm", alpha=p, shadow=False)
    if spec.get("credit"):
        text(img, (W - 50, 935), spec["credit"], 22, anchor="rm", alpha=0.95, bold=False)
    if spec.get("big"):
        for i, (s, t0, col, size) in enumerate(spec["big"]):
            q = gfx.B(gt, t0, 0.35)
            if q > 0: text(img, (960, spec.get("by", 470) + i * size * 1.45), s, size, fill=col, anchor="mm", alpha=clamp(q))

def hook(img, t):
    """cold teaser before the first word: protest clip + slams."""
    pth = HERE + "/../uppsc_clips_hold/uppsc_dharna-dec2026-crowd-sitting_01_mirror.mp4"
    if "hook" not in VR: VR["hook"] = gfx.rr.VidReader(pth, W, H, FPS)
    fr = VR["hook"].frame(t + 6.0)
    g = np.asarray(fr, np.float32); g = g * 0.55 + g.mean(-1, keepdims=True) * 0.45; g *= 0.55
    img.alpha_composite(Image.fromarray(g.astype(np.uint8)).convert("RGBA"))
    for s, t0, col, size, y in [("5,640 छात्र", 0.25, YEL, 120, 330), ("नंबर General से ज़्यादा", 1.05, WHITE, 76, 500),
                               ("फिर भी Open list से बाहर", 1.9, (255, 120, 120), 76, 650), ("क्यों?", 2.5, YEL, 110, 800)]:
        q = gfx.B(t, t0, 0.3)
        if q > 0: text(img, (960, y), s, size, fill=col, anchor="mm", alpha=clamp(q))
    text(img, (W - 50, 1030), "वीडियो: Ravendra Kumar / X", 22, anchor="rm", bold=False)
    # flash/glitch out
    if t > HOOK - 0.18:
        L = Image.new("RGBA", img.size, (255, 255, 255, int(255 * clamp((t - (HOOK - 0.18)) / 0.18)))); img.alpha_composite(L)

def endcard(img, et):
    p = ease_out(et / 0.6)
    lg = LOGO.resize((200, 200), Image.LANCZOS)
    if p < 1: lg.putalpha(lg.getchannel("A").point(lambda v: int(v * p)))
    img.alpha_composite(lg, (W // 2 - 100, 170))
    text(img, (W // 2, 470), "आगे: क्या जजों में टकराव है?", 70, fill=YEL, anchor="mm", alpha=p)
    r = ease_out((et - 0.8) / 0.5)
    card(img, (W // 2 - 260, 680, W // 2 + 260, 760), fill=RED + (int(255 * r),), rad=40)
    text(img, (W // 2, 720), "COCKROACH BICEPS", 40, anchor="mm", alpha=r, shadow=False)
    text(img, (W // 2, 810), "संवाद से समाधान तक", 32, fill=(200, 200, 205), anchor="mm", alpha=r, bold=False)

# ---------- frame ----------
STATE = {"ax": 960.0, "last_t": -1}
def ax_target(layout): return LAYOUT_X.get(layout, 960)
def frame(t, rgba):
    if t < HOOK:
        img = Image.new("RGBA", (W, H), (0, 0, 0, 255)); hook(img, t); return img
    if t >= SPEECH_END:
        img, bx = bg_at(960); dust(img, t, bx); endcard(img, t - SPEECH_END); return img
    i = seg_at(t); s = SEG[i]; a, b = T[i]; lt = t - a
    sc = SCENES[s["scene"]]; gt = t - SC_START[s["scene"]]
    layout = s.get("lay", sc.get("lay", "C"))
    tgt = ax_target(layout)
    # smooth camera move between layouts
    if STATE["last_t"] < 0 or abs(t - STATE["last_t"]) > 0.5: STATE["ax"] = tgt
    STATE["ax"] += (tgt - STATE["ax"]) * 0.22; STATE["last_t"] = t
    ax = STATE["ax"]
    if layout == "B":
        img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        if "broll" in s: broll(img, s["broll"], lt)
        else: broll(img, sc["broll"], gt)
    else:
        img, bx = bg_at(ax); dust(img, t, bx)
        kind = sc.get("g", "none")
        g2 = gt - sc.get("t0", 0)
        under = sc.get("under", True) and kind != "chapter"
        if under and g2 >= 0: gfx.G[kind](img, g2, sc)
        if layout != "N": place_anchor(img, rgba, layout, lt, ax)
        if not under and g2 >= 0: gfx.G[kind](img, g2, sc)
    if sc.get("over"): gfx.G[sc["over"]["g"]](img, gt, sc["over"])
    chrome(img, t, sc.get("chap"))
    g0 = CAPG[i]; g1 = max(k for k in range(len(SEG)) if CAPG[k] == g0)
    caption(img, s.get("cap", ""), t - T[g0][0], T[g1][1] - T[g0][0], layout)
    # white flash on hard transitions into a new scene
    if i > 0 and SEG[i - 1]["scene"] != s["scene"] and lt < 0.08 and sc.get("flash"):
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 120)))
    return img

def groups(n):
    """split segments into n contiguous groups of ~equal duration (hook goes with group 0, end with last)."""
    tot = SPEECH_END - HOOK; out = []; cur = 0; acc = 0
    bounds = [0]
    for i, (a, b) in enumerate(T):
        acc += b - a
        if acc >= tot * len(bounds) / n and len(bounds) < n: bounds.append(i + 1)
    bounds.append(len(SEG))
    return [(bounds[k], bounds[k + 1]) for k in range(n)]

def render_video(w, n):
    i0, i1 = groups(n)[w]
    t0 = HOOK if w else 0.0
    if w: t0 = T[i0][0]
    t1 = T[i1 - 1][1] if w < n - 1 else TOTAL
    if BODY: out_tag = "body_"
    else: out_tag = ""
    out = f"{HERE}/{out_tag}part_{w}.mp4"
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=sp.PIPE)
    rd = SegReader(); cur = None; got = {}
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    for k in range(n0, n1):
        t = k / FPS
        if HOOK <= t < SPEECH_END:
            i = seg_at(t)
            if i is not None:
                src_t = SEG[i]["s"] + (t - T[i][0]) * SEG[i]["spd"]
                cur = look(key(rd.get(i, src_t))); got[i] = rd.idx
        img = frame(t, cur)
        enc.stdin.write(img.convert("RGB").tobytes())
        if k % 250 == 0: print(w, f"{t:.1f}/{t1:.1f}", flush=True)
    enc.stdin.close(); enc.wait()
    print("segments read:", len(got), "of", i1 - i0, flush=True)

def still(t, out):
    i = seg_at(t)
    rgba = None
    if i is not None:
        s = SEG[i]; src_t = s["s"] + (t - T[i][0]) * s["spd"]
        raw = sp.run(["ffmpeg", "-v", "error", "-ss", str(src_t), "-i", SRC, "-frames:v", "1", "-vf", f"crop=1080:{CROP_H}:0:{CROP_Y}",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        rgba = look(key(np.frombuffer(raw, np.uint8).reshape(CROP_H, 1080, 3)))
    STATE["last_t"] = -1
    frame(t, rgba).convert("RGB").save(out)

if __name__ == "__main__":
    if sys.argv[1] == "video": render_video(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "still": still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "info":
        print("total", TOTAL, "speech", SPEECH_END - HOOK)
        for n in SC_START: print(f"{SC_START[n]:7.2f} {SC_END[n]-SC_START[n]:6.2f} {n} marks={[round(m,2) for m in SC_MARKS[n]]}")
