"""sentence -> output time, via the source windows in edit_report.txt (+ manual windows) mapped through pieces."""
import json, re
import os
P = json.load(open(os.environ.get("PIECES", "pieces_final.json"))); S = json.load(open("script_sents.json"))
src = {}
for l in open("edit_report.txt"):
    m = re.match(r"\[(\d+)\] (r\d_\d+) ([\d.]+)-([\d.]+) sc", l)
    if m: src[int(m.group(1))] = (m.group(2), float(m.group(3)), float(m.group(4)))
MAN = {8: ("r1_133903", 114.3, 127.1), 9: ("r1_133903", 136.4, 162.6), 11: ("r1_133903", 180.5, 203.4), 12: ("r1_133903", 205.6, 220.3),
       43: ("r2_135410", 73.5, 80.3), 62: ("r2_135410", 353.0, 387.8), 70: ("r2_135410", 466.6, 485.4), 80: None,
       15: ("r1_133903", 265.0, 277.7), 16: ("r1_133903", 279.0, 280.5), 18: ("r1_133903", 303.0, 318.5), 19: ("r1_133903", 320.4, 327.8),
       67: ("r2_135410", 416.2, 422.9), 68: ("r2_135410", 423.5, 434.7), 56: ("r2_135410", 266.0, 291.6), 92: ("r4_142558", 242.6, 268.0)}
src.update({k: v for k, v in MAN.items() if v}); src.pop(80, None)
t = 0; MAP = []
import subprocess as sp
def realdur(p):
    f = f"pc/{p['f']}_{p['a']:.3f}_{p['b']:.3f}_{p['speed']:.3f}.mkv"
    o = sp.run(["ffprobe","-v","error","-select_streams","v:0","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
    return max(int(o) / 30.0, (p["b"] - p["a"]) / p["speed"])
for p in P:
    d = realdur(p); MAP.append((p["f"], p["a"], p["b"], t, t + d, (p["b"]-p["a"])/d)); t += d
def o(f, x):
    for pf, a, b, t0, t1, s in MAP:
        if pf == f and a - 0.01 <= x <= b + 0.01: return t0 + (x - a) / s
    return None
ST = {}
for k, (f, a, b) in sorted(src.items()):
    ts = [t0 for pf, pa, pb, t0, t1, s in MAP if pf == f and pb > a and pa < b] + [t1 for pf, pa, pb, t0, t1, s in MAP if pf == f and pb > a and pa < b]
    if not ts: continue
    ST[k] = (min(ts), max(ts))
# make contiguous & monotonic: each sentence ends where the next begins
ks = sorted(ST)
for i, k in enumerate(ks):
    a, b = ST[k]
    if i + 1 < len(ks): b = max(a + 0.3, ST[ks[i + 1]][0])
    ST[k] = (a, b)
main_end = max(t1 for pf, a, b, t0, t1, s in MAP if not pf.startswith("r3"))
json.dump({"sent": {str(k): v for k, v in ST.items()}, "main_end": main_end, "total": t}, open(os.environ.get("STOUT", "sent_times.json"), "w"), ensure_ascii=False, indent=0)
prev = 0
for k in ks:
    flag = " <<< back" if ST[k][0] < prev - 0.5 else ""
    print(k, f"{ST[k][0]:7.2f}-{ST[k][1]:7.2f}", S[k]["t"][:50], flag); prev = ST[k][1]
print("main_end", round(main_end, 2), "total", round(t, 2))
