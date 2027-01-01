"""10-second hook for the full UPPSC episode + end card.
A (0-2.4s): protest clip, three slams.  B: anchor soundbite from recording 3 (paper leak? -> Eklavya line), punched in, with GFX.
python3 hook.py video | audio | end
"""
import os, sys, subprocess as sp, numpy as np
os.environ["BODY"] = "1"
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
sys.path.insert(0, S + "/ep3")
import render as R
import gfx
from gfx import W, H, text, card, tl, clamp, ease_out, P, B, RED, YEL, WHITE
from PIL import Image, ImageDraw
from keyer import key

FPS = 25
HERE = S + "/comp"
SRC = S + "/ep3/src/part3.mp4"
A_DUR = 2.4
VS, VE = 140.30, 149.05          # "ये paper leak का घोटाला नहीं है। आज के कलयुग में द्रोणाचार्य ने फिर एकलव्य से उसका अंगूठा माँग लिया है।"
SPD = 1.12
B_DUR = (VE - VS) / SPD
TOTAL = A_DUR + B_DUR
T_EK = (142.80 - VS) / SPD        # Eklavya sentence starts (output s into B)
CL = S + "/uppsc_clips_hold/uppsc_dharna-dec2026-crowd-sitting_01_mirror.mp4"
BR = R.BR

def part_a(img, t):
    if "a" not in R.VR: R.VR["a"] = gfx.rr.VidReader(CL, W, H, FPS)
    fr = R.VR["a"].frame(t + 6.0)
    g = np.asarray(fr, np.float32); g = g * 0.5 + g.mean(-1, keepdims=True) * 0.5; g *= 0.5
    img.alpha_composite(Image.fromarray(g.astype(np.uint8)).convert("RGBA"))
    for s, t0, col, size, y in [("7 दिन में", 0.15, WHITE, 70, 300), ("3 भर्तियों के नतीजे रद्द", 0.75, YEL, 96, 450),
                               ("5,640 मेधावी छात्र बाहर", 1.45, (255, 120, 120), 90, 620)]:
        q = B(t, t0, 0.3) if t >= t0 else 0
        if q > 0: text(img, (960, y), s, size, fill=col, anchor="mm", alpha=clamp(q))
    text(img, (W - 50, 1030), "वीडियो: Ravendra Kumar / X", 22, anchor="rm", bold=False)
    if t > A_DUR - 0.12:
        img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(255 * clamp((t - (A_DUR - 0.12)) / 0.12)))))

def part_b(img, bt, rgba):
    bg, bx = R.bg_at(960); img.alpha_composite(bg); R.dust(img, bt + 50, bx)
    R.place_anchor(img, rgba, "P", bt, 960)
    # flash out of the white
    if bt < 0.15: img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(255 * (1 - bt / 0.15)))))
    # 1) "PAPER LEAK?" chip, struck through
    q = B(bt, 0.25, 0.35) if bt >= 0.25 else 0
    if q > 0 and bt < T_EK + 0.3:
        a = clamp(q) * (1 - clamp((bt - T_EK) / 0.3))
        s = "PAPER LEAK का घोटाला?"; w = tl(s, 62); cx, cy = 960, 200
        card(img, (cx - w / 2 - 40, cy - 56, cx + w / 2 + 40, cy + 56), fill=(18, 18, 24, int(235 * a)), rad=56, border=(140, 140, 150, int(255 * a)))
        text(img, (cx, cy), s, 62, anchor="mm", alpha=a)
        sl = P(bt, 1.15, 0.25)
        if sl > 0:
            L = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(L).line((cx - w / 2 - 30, cy + 18, cx - w / 2 - 30 + (w + 60) * sl, cy - 18), fill=RED + (int(255 * a),), width=12)
            img.alpha_composite(L)
        if bt > 1.3:
            gfx.stamp(img, cx + w / 2 + 10, cy - 60, "नहीं", bt - 1.3, size=46, ang=-10)
    # 2) Eklavya line, word by word in a lower band
    if bt >= T_EK:
        words = [("द्रोणाचार्य", 1.6, YEL), ("एकलव्य", 3.3, WHITE), ("अंगूठा", 5.1, (255, 120, 120))]
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(L).rectangle((0, 760, W, 900), fill=(0, 0, 0, int(170 * P(bt, T_EK, 0.3))))
        img.alpha_composite(L)
        xs = [560, 960, 1360]
        for (s, t0, col), x in zip(words, xs):
            q = B(bt, T_EK + t0 / SPD, 0.3) if bt >= T_EK + t0 / SPD else 0
            if q > 0: text(img, (x, 830), s, 84, fill=col, anchor="mm", alpha=clamp(q))
    # 3) title sting over the last 0.9 s
    tq = P(bt, B_DUR - 0.9, 0.25)
    if tq > 0:
        L = Image.new("RGBA", img.size, (0, 0, 0, int(150 * tq))); img.alpha_composite(L)
        card(img, (360, 380, 1560, 700), fill=(12, 12, 16, int(240 * tq)), rad=18, border=RED + (int(255 * tq),), bw=4)
        text(img, (960, 460), "खोजी रिपोर्ट", 44, fill=(220, 220, 226), anchor="mm", alpha=tq, bold=False)
        text(img, (960, 560), "UPPSC: 3 नतीजे रद्द, किसकी गलती?", 70, fill=YEL, anchor="mm", alpha=tq)
        text(img, (960, 645), "पूरी पड़ताल", 40, anchor="mm", alpha=tq)

def caption_b(img, bt):
    caps = [(0.0, (142.80 - VS) / SPD, "ये paper leak का घोटाला नहीं है।"),
            ((142.80 - VS) / SPD, B_DUR - 0.9, "आज के कलयुग में द्रोणाचार्य ने फिर एकलव्य से उसका अंगूठा माँग लिया है।")]
    for a, b, s in caps:
        if a <= bt < b: R.caption(img, s, bt - a, b - a, "P")

def video():
    out = HERE + "/hook_v.mp4"
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=sp.PIPE)
    rd = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{VS:.3f}", "-i", SRC, "-t", f"{VE - VS + 0.3:.3f}",
                   "-vf", f"crop=1080:{R.CROP_H}:0:{R.CROP_Y},hqdn3d=1.5:1.5:4:4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    sz = 1080 * R.CROP_H * 3; idx = -1; cur = None
    for k in range(int(round(TOTAL * FPS))):
        t = k / FPS
        img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        if t < A_DUR:
            part_a(img, t)
        else:
            bt = t - A_DUR
            want = int(bt * SPD * R.SRC_FPS)
            while idx < want:
                b = rd.stdout.read(sz)
                if len(b) < sz: break
                cur = b; idx += 1
            rgba = R.look(key(np.frombuffer(cur, np.uint8).reshape(R.CROP_H, 1080, 3)))
            part_b(img, bt, rgba)
            R.chrome(img, t, None)
            caption_b(img, bt)
        enc.stdin.write(img.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); rd.kill()
    print("hook video", TOTAL)

def audio():
    """hook audio, mixed in numpy (ffmpeg amix cut it short): voice (polished, sped up) + protest ambience + SFX."""
    import wave
    chain = open(HERE + "/soft_chain.txt").read().strip()
    def dec(args, af):
        raw = sp.run(["ffmpeg", "-v", "error", *args, "-af", af, "-f", "s16le", "-ac", "1", "-ar", "48000", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    N = int(round(TOTAL * FPS)) * 48000 // FPS; out = np.zeros(N, np.float32)
    def add(x, t, g=1.0):
        i = int(t * 48000); n = min(len(x), N - i)
        if n > 0: out[i:i + n] += x[:n] * g
    vo = dec(["-ss", f"{VS - 0.05:.3f}", "-t", f"{VE - VS + 0.1:.3f}", "-i", S + "/ep3/src_clean.wav"], f"aresample=48000,afade=t=in:d=0.03,{chain},aresample=48000,atrim=start=0.024,asetpts=PTS-STARTPTS,atempo={SPD}")
    add(vo, A_DUR)
    amb = dec(["-ss", "6", "-t", f"{A_DUR}", "-i", CL], f"aresample=48000,afade=t=out:st={A_DUR - 0.4}:d=0.4")
    add(amb, 0, 0.45)
    ev = [(0.15, "impact", 0.35), (0.75, "impact", 0.35), (1.45, "boom", 0.5), (0.0, "heartbeat", 0.45), (A_DUR - 0.15, "whoosh", 0.3),
          (A_DUR + 1.15, "glitch", 0.25), (A_DUR + 1.3, "impact", 0.3), (A_DUR + T_EK, "riser", 0.35),
          (A_DUR + T_EK + 1.6 / SPD, "impact", 0.3), (A_DUR + T_EK + 5.1 / SPD, "boom", 0.55), (TOTAL - 0.9, "whoosh", 0.35)]
    lp = {"whoosh": 4000, "glitch": 4500, "impact": 6000, "riser": 5000, "heartbeat": 6000, "boom": 6000}
    for t, n, g in ev:
        add(dec(["-i", BR + n + ".wav"], f"aresample=48000,lowpass=f={lp.get(n, 7000)}"), t, g)
    pk = np.abs(out).max()
    if pk > 0.95: out *= 0.95 / pk
    w = wave.open(HERE + "/hook_a.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
    w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
    print("hook audio", N / 48000, "peak", round(float(pk), 3))

def end():
    out = HERE + "/end_v.mp4"; dur = 5.0
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=sp.PIPE)
    for k in range(int(dur * FPS)):
        et = k / FPS
        img, bx = R.bg_at(960); R.dust(img, et, bx)
        p = ease_out(et / 0.6)
        lg = R.LOGO.resize((220, 220), Image.LANCZOS)
        if p < 1: lg.putalpha(lg.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(lg, (W // 2 - 110, 150))
        text(img, (W // 2, 460), "पूरी पड़ताल देखने के लिए शुक्रिया", 64, fill=YEL, anchor="mm", alpha=p)
        text(img, (W // 2, 545), "आपकी राय comment में ज़रूर बताइए", 40, anchor="mm", alpha=p, bold=False)
        r = ease_out((et - 0.8) / 0.5)
        card(img, (W // 2 - 300, 640, W // 2 + 300, 730), fill=RED + (int(255 * r),), rad=45)
        text(img, (W // 2, 685), "SUBSCRIBE करें · COCKROACH BICEPS", 36, anchor="mm", alpha=r, shadow=False)
        text(img, (W // 2, 790), "संवाद से समाधान तक", 34, fill=(200, 200, 205), anchor="mm", alpha=r, bold=False)
        if et > dur - 0.6: img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, int(255 * clamp((et - (dur - 0.6)) / 0.6)))))
        enc.stdin.write(img.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("end", dur)

if __name__ == "__main__":
    {"video": video, "audio": audio, "end": end}[sys.argv[1]]()
