"""manual editor pass on top of the automatic take selection (retakes the ASR could not see)."""
import json
P = json.load(open("pieces.json"))
DROP = {  # file: [(a, b)]  retakes / false starts / junk
 "r1_133903": [(483.7, 488.3), (570.0, 577.5)],
 "r2_135410": [(278.1, 285.9), (57.8, 62.3), (84.4, 91.9), (190.8, 202.2), (219.5, 221.7), (394.4, 404.2), (407.6, 412.2), (420.5, 421.6)],
 "r4_142558": [(98.0, 103.1), (112.0, 124.7), (143.8, 152.3), (166.5, 175.8), (183.7, 188.0), (226.5, 229.6), (273.4, 278.1), (329.5, 331.0)],
}
ADD = {  # continuations the auto pass wrongly dropped
 "r4_142558": [(77.85, 80.7), (262.75, 267.9)],
 "r1_133903": [(71.35, 75.65), (76.55, 83.45), (114.35, 115.65), (118.35, 120.55), (123.25, 127.05), (136.45, 137.35), (180.55, 181.55), (184.55, 188.65), (200.05, 203.35), (205.65, 206.75), (210.25, 211.25)],
}
def cut(p, a, b):
    if b <= p["a"] or a >= p["b"]: return [p]
    out = []
    if a - p["a"] > 0.3: out.append({**p, "b": a})
    if p["b"] - b > 0.3: out.append({**p, "a": b})
    return out
for f, rs in DROP.items():
    for a, b in rs:
        NP = []
        for p in P: NP += cut(p, a, b) if p["f"] == f else [p]
        P = NP
for f, rs in ADD.items():
    for a, b in rs:
        if any(p["f"] == f and p["a"] <= a + 0.1 and p["b"] >= b - 0.1 for p in P): continue
        idx = max(n for n, p in enumerate(P) if p["f"] == f and p["b"] <= a + 0.3)
        P.insert(idx + 1, {"f": f, "a": a, "b": b, "speed": 1.1, "w0": -1, "w1": -1})
P = [p for p in P if p["b"] - p["a"] > 0.25]
# remove pieces fully inside another piece; trim partial overlaps
Q = []
for n, p in enumerate(P):
    if any(m != n and q["f"] == p["f"] and q["a"] <= p["a"] + 0.05 and q["b"] >= p["b"] - 0.05 and (q["b"] - q["a"]) > (p["b"] - p["a"]) for m, q in enumerate(P)):
        continue
    Q.append(dict(p))
for x in range(1, len(Q)):
    a, b = Q[x - 1], Q[x]
    if a["f"] == b["f"] and b["a"] < a["b"] and b["a"] > a["a"]: b["a"] = a["b"]
P = [p for p in Q if p["b"] - p["a"] > 0.25]
P.append({"f": "r3_141246", "a": 0.0, "b": 135.5, "speed": 1.0, "w0": -1, "w1": -1})
json.dump(P, open("pieces_final.json", "w"), ensure_ascii=False, indent=0)
print(len(P), "pieces", round(sum((p["b"]-p["a"])/p["speed"] for p in P)/60, 2), "min")
