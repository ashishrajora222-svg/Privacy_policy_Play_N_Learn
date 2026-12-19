"""Chinakuri final audio: voice + ducked music beds + light SFX -> mix.wav"""
import subprocess as sp, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from tmap import T, MAIN_END
from shots import build_shots
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
ANCHOR = S + "/chk_raw/rough_v2.mp4"; B = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand"; M = S + "/music/"
TOTAL = MAIN_END + 6.0
SH = build_shots(MAIN_END)
beds = [("black_thorns", 0, T("a", 131.8)), ("hovering_thoughts", T("a", 131.8), T("a", 358.5)),
        ("future_ancient_now", T("a", 358.5), T("b", 199.9)), ("surrender", T("b", 199.9), T("b", 337.6)),
        ("rights_of_man", T("b", 337.6), TOTAL)]
ev = []; prev = None
for s in SH:
    ty = s["type"]; c = s.get("card") or {}
    if ty in ("gfx", "gfxbig") and ty != prev and s["t0"] > 1: ev.append(("whoosh", s["t0"] - 0.12, -24))
    if c.get("stamp"): ev.append(("impact", s["t0"] + (c.get("reveal") or [0])[-1] + 0.6, -21))
    if ty == "gfxbig": ev.append(("impact", s["t0"] + 0.1, -19))
    if c.get("kind") == "mine" and c.get("blast") is not None: ev.append(("boom", s["t0"] + c["blast"], -18))
    for t_on, t_off, txt, st in s.get("kws", []): ev.append(("pop", t_on, -22))
    prev = ty
ev.sort(key=lambda e: e[1]); ev2 = []
for e in ev:
    if ev2 and e[0] == "whoosh" and ev2[-1][0] == "whoosh" and e[1] - ev2[-1][1] < 2.5: continue
    ev2.append(e)
inp = ["-i", ANCHOR]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={TOTAL:.3f},asplit=2[v][sc]"]
mus = []
for n, (f, t0, t1) in enumerate(beds):
    d = t1 - t0 + 2.0; inp += ["-stream_loop", "-1", "-i", M + f + ".mp3"]
    fc.append(f"[{n+1}:a]atrim=0:{d:.3f},aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=1.5,afade=t=out:st={d-2.0:.3f}:d=2.0,volume=-21dB,adelay={int(max(0,t0-0.5)*1000)}:all=1[m{n}]")
    mus.append(f"[m{n}]")
fc.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0:duration=longest,apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[mb]")
fc.append("[mb][sc]sidechaincompress=threshold=0.015:ratio=6:attack=30:release=500:makeup=1[md]")
base = len(beds) + 1; sx = []
for k, (f, t, g) in enumerate(ev2):
    inp += ["-i", HERE + "/pop.wav" if f == "pop" else B + "/" + f + ".wav"]
    fc.append(f"[{base+k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={int(max(0,t)*1000)}:all=1[x{k}]"); sx.append(f"[x{k}]")
fc.append("[v][md]" + "".join(sx) + f"amix=inputs={2+len(sx)}:normalize=0:duration=first,atrim=0:{TOTAL:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[out]")
sp.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "48000", HERE + "/mix.wav"], check=True)
print("events", len(ev2), "total", round(TOTAL, 1))
