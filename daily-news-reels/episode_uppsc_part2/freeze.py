"""report runs where the anchor region does not change (frozen video) in a rendered file."""
import sys, subprocess as sp, numpy as np
f = sys.argv[1]; W, H = 192, 108
p = sp.Popen(["ffmpeg", "-v", "error", "-i", f, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], stdout=sp.PIPE)
prev = None; k = 0; run = 0; runs = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    a = np.frombuffer(b, np.uint8).astype(np.int16)
    if prev is not None:
        d = np.abs(a - prev).mean()
        if d < 0.15: run += 1
        else:
            if run >= 25: runs.append(((k - run) / 25, k / 25))
            run = 0
    prev = a; k += 1
if run >= 25: runs.append(((k - run) / 25, k / 25))
print("frames", k, "frozen runs >1s:", [(round(a, 1), round(b, 1)) for a, b in runs])
