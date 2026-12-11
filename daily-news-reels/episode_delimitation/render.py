"""Basic edit render: pieces.json -> rough_edit.mp4
Each piece: {f, a, b, speed}. Video: rotate 90° CCW to 16:9, light beautify, speed, 30 fps.
Audio: cleaned wav (WPE + chain) cut at the same times, atempo = speed, 15 ms fades. Then concat + loudnorm."""
import json, subprocess as sp, os, sys

BEAUTY = ("bilateral=sigmaS=6:sigmaR=0.06:planes=1,eq=brightness=0.025:contrast=1.04:saturation=1.06:gamma=1.03,"
          "colorbalance=rs=0.02:gs=-0.005:bs=-0.02:rm=0.015:bm=-0.01,unsharp=5:5:0.45:3:3:0")
P = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "pieces.json"))
os.makedirs("pc", exist_ok=True)
lst = []
SH = int(os.environ.get("SHARD", "-1")); NS = int(os.environ.get("NSH", "1"))
for n, p in enumerate(P):
    out = f"pc/{p['f']}_{p['a']:.3f}_{p['b']:.3f}_{p['speed']:.3f}.mkv"; lst.append(out)
    if SH >= 0 and n % NS != SH: continue
    if os.path.exists(out) and not os.environ.get("FORCE"): continue
    d = p["b"] - p["a"]; s = p["speed"]; od = d / s
    vf = f"transpose=2,{BEAUTY},setpts=(PTS-STARTPTS)/{s:.4f},fps=30"
    af = (f"atempo={s:.4f},afade=t=in:d=0.015,afade=t=out:st={max(0, od - 0.015):.4f}:d=0.015,"
          f"apad,atrim=0:{od:.4f}")
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{p['a']:.3f}", "-t", f"{d:.3f}", "-i", p["f"] + ".mp4",
           "-ss", f"{p['a']:.3f}", "-t", f"{d:.3f}", "-i", p["f"] + ".clean.wav",
           "-filter_complex", f"[0:v]{vf}[v];[1:a]{af}[a]", "-map", "[v]", "-map", "[a]",
           "-t", f"{od:.4f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1", out]
    tmp = out + ".part.mkv"; cmd[-1] = tmp; sp.run(cmd, check=True); os.replace(tmp, out)
    print(n, p["f"], round(p["a"], 2), round(p["b"], 2), s, flush=True)
if SH >= 0: sys.exit(0)
open("concat.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c:v", "copy",
        "-af", "aresample=async=1:first_pts=0,loudnorm=I=-16:TP=-1.5:LRA=9", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
        "-movflags", "+faststart", os.environ.get("OUT", "rough_edit.mp4")], check=True)
print("done rough_edit.mp4")
