"""Quiz pause: re-render original [249,254] with a GAP-second hold so the 3-2-1 countdown finishes before the answer."""
import sys, subprocess as sp, numpy as np
sys.argv = ["x"]; import final3 as F
GAP = 1.5
q = [s for s in F.SHOTS if (s.get("card") or {}).get("kind") == "quiz"][0]; c = q["card"]
TA = q["t0"] + c["ans_t"]                      # answer moment (original timeline)
import math, json
F0 = math.floor((TA - 2.0) * 30); F1 = math.ceil((TA + 3.0) * 30); A0, A1 = F0 / 30, F1 / 30
W, H, FPS = F.W, F.H, F.FPS
raw = sp.run(["ffmpeg", "-v", "error", "-ss", f"{A0}", "-t", f"{A1-A0+0.2}", "-i", F.ANCHOR, "-f", "rawvideo", "-pix_fmt", "rgb24", "-r", "30", "-"], capture_output=True).stdout
frs = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "patch3.mp4"], stdin=sp.PIPE)
sub = F.subtitle; ans, cd = c["ans_t"], c["cd"]
n = round((A1 - A0 + GAP) * FPS)
for i in range(n):
    to = A0 + i / FPS
    if to < TA: t = to; c["ans_t"] = 1e9; c["cd"] = cd; F.subtitle = sub
    elif to < TA + GAP: t = to; c["ans_t"] = 1e9; c["cd"] = cd; F.subtitle = lambda img, t: None
    else: t = to - GAP; c["ans_t"] = ans; c["cd"] = None; F.subtitle = sub
    k = min(len(frs) - 1, int(round((min(t, TA) - A0) * FPS)))
    enc.stdin.write(F.frame(t, frs[k], {}).tobytes())
enc.stdin.close(); enc.wait()
json.dump({"TA": TA, "GAP": GAP, "F0": F0, "F1": F1, "n": n, "IF": int(F.SENT[6][0] * 30 - 1), "MAIN_END": F.MAIN_END, "TOTAL": F.TOTAL}, open("patch3.json", "w"))
print("TA", TA, "GAP", GAP, "frames", n, F0, F1)
