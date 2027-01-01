"""Final audio: voice (rough_edit_v2) + ducked music beds + light SFX -> mix.wav (48k stereo)"""
import json, subprocess as sp, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["x"]; import final2 as F
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
B = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand"
M = S + "/music/"
SENT, MAIN_END, TOTAL = F.SENT, F.MAIN_END, F.TOTAL
GAP = 1.5
q = [x for x in F.SHOTS if (x.get("card") or {}).get("kind") == "quiz"][0]; TA = q["t0"] + q["card"]["ans_t"]
sh = lambda t: t + GAP if t >= TA - 0.01 else t
TOT2 = TOTAL + GAP
a = lambda k: SENT[k][0]
beds = [("rights_of_man", 0, a(25)), ("future_ancient_now", a(25), sh(a(72))), ("black_thorns", sh(a(72)), sh(a(77))),
        ("hovering_thoughts", sh(a(77)), sh(a(92))), ("surrender", sh(a(92)), TOT2)]
ev = []                                      # (file, time, gain_db)
prev = None
for s in F.SHOTS:
    ty = s["type"]
    if ty in ("gfx", "gfxbig", "broll", "img", "r3") and ty != prev and s["t0"] > 1: ev.append(("whoosh", s["t0"] - 0.12, -24))
    c = s.get("card") or {}
    if c.get("kind") == "quiz":
        for i in range(3): ev.append(("tick", s["t0"] + c["cd"] + i, -14))
        ev.append(("ding", s["t0"] + c["ans_t"], -16))
    if c.get("stamp"): ev.append(("impact", s["t0"] + (c.get("reveal") or [0, 0])[-1] + 0.6, -20))
    if ty == "gfxbig": ev.append(("impact", s["t0"] + 0.1, -18))
    for t_on, t_off, txt, st in s.get("kws", []): ev.append(("pop", t_on, -21))
    if s.get("like"): ev.append(("ding", s["t0"] + 0.6, -24))
    prev = ty
ev.append(("recon_sting", a(76) - 0.2, -14))
ev = [(f, t if f == "tick" else sh(t), g) for f, t, g in ev]
ev = sorted(ev, key=lambda e: e[1]); ev2 = []
for e in ev:                                  # no two whooshes closer than 2.5 s
    if ev2 and e[0] == "whoosh" and ev2[-1][0] == "whoosh" and e[1] - ev2[-1][1] < 2.5: continue
    ev2.append(e)
inp = ["-i", F.ANCHOR]; fc = ["[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[va][vb]",
      "[va]atrim=0:%.3f,asetpts=PTS-STARTPTS[v1]" % TA,
      "aevalsrc=0|0:s=48000:d=%.3f[gap]" % GAP,
      "[vb]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS[v2]" % (TA, MAIN_END),
      "[v1][gap][v2]concat=n=3:v=0:a=1,apad=whole_dur=%.3f,asplit=2[v][sc]" % TOT2]
mus = []
for n, (f, t0, t1) in enumerate(beds):
    d = t1 - t0 + 2.0; inp += ["-stream_loop", "-1", "-i", M + f + ".mp3"]; i = len(inp) // 2 - 1 if False else n + 1
    fc.append(f"[{i}:a]atrim=0:{d:.3f},aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=1.5,afade=t=out:st={d-2.0:.3f}:d=2.0,volume=-23dB,adelay={int(max(0,t0-0.5)*1000)}:all=1[m{n}]")
    mus.append(f"[m{n}]")
fc.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0:duration=longest,apad=whole_dur={TOT2:.3f},atrim=0:{TOT2:.3f}[mb]")
fc.append("[mb][sc]sidechaincompress=threshold=0.012:ratio=10:attack=30:release=600:makeup=1[md]")
base = len(beds) + 1; sx = []
for k, (f, t, g) in enumerate(ev2):
    p = M + f + ".mp3" if f == "recon_sting" else (HERE + "/pop.wav" if f == "pop" else B + "/" + f + ".wav")
    inp += ["-i", p]
    fc.append(f"[{base+k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={int(max(0,t)*1000)}:all=1[x{k}]"); sx.append(f"[x{k}]")
fc.append("[v][md]" + "".join(sx) + f"amix=inputs={2+len(sx)}:normalize=0:duration=first,atrim=0:{TOT2:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[out]")
open("mix2_events.txt", "w").write("\n".join(f"{t:8.2f} {f} {g}" for f, t, g in ev2))
sp.run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "48000", "mix2.wav"], check=True)
print("events", len(ev2), "total", TOTAL)
