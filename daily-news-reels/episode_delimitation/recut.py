"""v3: one constant speaking pace for the whole video + slightly longer pauses -> pieces_v3.json"""
import json
P = json.load(open("pieces_final.json"))
W = {f: [w for seg in json.load(open(f + ".json")) for w in seg["words"]] for f in ["r1_133903", "r2_135410", "r4_142558"]}
syl = lambda t: sum(1 for ch in t if ch in "अआइईउऊएऐओऔािीुूेैोौृ") + 0.5 * sum(1 for ch in t if "क" <= ch <= "ह")
TARGET, LO, HI, PAD = 6.2, 1.0, 1.45, 0.07
out = []
for n, p in enumerate(P):
    q = dict(p)
    if p["f"] in W:
        # pad pauses where the neighbour in the same file leaves room
        prv = P[n - 1] if n else None; nxt = P[n + 1] if n + 1 < len(P) else None
        a, b = p["a"] - PAD, p["b"] + PAD
        if prv and prv["f"] == p["f"] and prv["b"] > p["a"] - 0.6: a = max(a, prv["b"] + 0.0 if prv["b"] < p["a"] else p["a"])
        if nxt and nxt["f"] == p["f"] and nxt["a"] < p["b"] + 0.6: b = min(b, nxt["a"] if nxt["a"] > p["b"] else p["b"])
        q["a"], q["b"] = round(max(0, a), 3), round(b, 3)
        ws = [w for w in W[p["f"]] if w["s"] >= p["a"] - 0.05 and w["e"] <= p["b"] + 0.05]
        sp_ = ws[-1]["e"] - ws[0]["s"] if ws else 0
        if sp_ >= 1.0:
            q["speed"] = round(min(HI, max(LO, TARGET / (syl("".join(w["w"] for w in ws)) / sp_))), 3)
        else:
            q["speed"] = 1.2
    out.append(q)
json.dump(out, open("pieces_v3.json", "w"), ensure_ascii=False, indent=0)
sp = sorted(q["speed"] for q in out if q["f"] != "r3_141246")
print("pieces", len(out), "speed p10/med/p90", sp[len(sp)//10], sp[len(sp)//2], sp[9*len(sp)//10],
      "main out", round(sum((q["b"] - q["a"]) / q["speed"] for q in out if q["f"] != "r3_141246"), 1))
