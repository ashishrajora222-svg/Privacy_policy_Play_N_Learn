"""Pre-clean each recording's audio once: notch the 800 Hz electrical whine (and its harmonics), remove the phone ring
in part 4 (time-limited notches), FFT denoise tuned per recording. Output: ep*/src_clean.wav (48 kHz mono)."""
import subprocess as sp, sys
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
SRC = {"ep1": "ep1/src/rec1.mp4", "ep2": "ep2/src/part2.mp4", "ep3": "ep3/src/part3.mp4", "ep4": "ep4/src/part4.mp4"}
NR = {"ep1": (14, -50), "ep2": (10, -62), "ep3": (10, -60), "ep4": (10, -60)}     # noise reduction dB, noise floor dB
RING = {"ep4": [(294.0, 297.0, [1746, 2013, 2036]), (307.3, 312.2, [387, 469, 773, 943, 990, 1017, 1157, 1415, 1886, 2314, 2722, 2830])]}
def chain(k):
    f = ["aresample=48000:async=1:min_hard_comp=0.001:first_pts=0"]   # fill timestamp gaps exactly (keeps lips in sync)
    for h in range(1, 11):                       # 800 Hz whine + harmonics
        f.append(f"equalizer=f={800 * h}:t=h:w={10 + 2 * h}:g=-24")
    if k in ("ep3", "ep4"):
        f += ["equalizer=f=111:t=h:w=8:g=-12", "equalizer=f=170:t=h:w=8:g=-12"]
    for a, b, fr in RING.get(k, []):
        for x in fr:
            f.append(f"equalizer=f={x}:t=h:w=24:g=-30:enable='between(t,{a},{b})'")
    nr, nf = NR[k]
    f.append(f"afftdn=nr={nr}:nf={nf}:tn=1")
    return ",".join(f)
for k in (sys.argv[1:] or SRC):
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/{SRC[k]}", "-af", chain(k), "-ac", "1", "-ar", "48000", f"{S}/{k}/src_clean.wav"], check=True)
    print(k, "clean")
