import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(HERE + "/pieces.json"))
CUM = []; t = 0
for p in P: CUM.append(t); t += (p["b"] - p["a"]) / p["speed"]
MAIN_END = t
def T(f, x):
    """source (file, time) -> output time; time in a dropped gap snaps to the next piece."""
    best = None
    for p, c in zip(P, CUM):
        if p["f"] != f or p.get("tz"): continue
        if p["a"] <= x <= p["b"]: return round(c + (x - p["a"]) / p["speed"], 2)
        if p["a"] > x and (best is None or p["a"] < best[0]["a"]): best = (p, c)
    return round(best[1], 2) if best else None

TZ_END = sum((p["b"] - p["a"]) / p["speed"] for p in P if p.get("tz"))
