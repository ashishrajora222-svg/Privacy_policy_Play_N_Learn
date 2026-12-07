"""Monotonic take selection (DP) + gap fill + pause trimming -> pieces.json, edit_report.txt"""
import json, difflib
from align import norm, words, best_windows

W = words()
S = json.load(open("script_sents.json"))
gpos = lambda i: W[i]["fi"] * 100000 + W[i]["s"]

cands = []
for k, s in enumerate(S):
    t = norm(s["t"]); cs = best_windows(W, t, len(t))
    if not cs: cands.append([]); continue
    top = max(c[0] for c in cs)
    good = sorted([c for c in cs if c[0] >= max(0.40, top - 0.15)], key=lambda c: gpos(c[1]))
    occ = []
    for c in good:
        if occ and c[1] <= occ[-1][2]:
            if c[0] > occ[-1][0]: occ[-1] = c
            continue
        occ.append(c)
    # later takes get a small bonus (the presenter re-did it because the earlier one was wrong)
    cands.append([(r + 0.04 * n / max(1, len(occ) - 1) if len(occ) > 1 else r, r, i, j) for n, (r, i, j) in enumerate(occ)])

# DP: pick at most one candidate per sentence, positions strictly increasing
best = {(-1,): (0.0, [])}            # key: last word index used
states = [(0.0, -1, [])]             # (total, last_j, picks)
for k in range(len(S)):
    new = []
    for tot, lastj, picks in states:
        new.append((tot, lastj, picks + [None]))                       # skip
        for adj, r, i, j in cands[k]:
            if lastj < 0 or gpos(i) > gpos(lastj):
                new.append((tot + adj, j, picks + [(r, i, j)]))
    # keep best total per lastj (prune)
    keep = {}
    for st in new:
        if st[1] not in keep or st[0] > keep[st[1]][0]: keep[st[1]] = st
    states = sorted(keep.values(), key=lambda x: -x[0])[:400]
tot, _, picks = states[0]

# extend each pick backward/forward if that matches the full sentence better
def contig(a, b):
    return W[a]["f"] == W[b]["f"] and all(W[x + 1]["s"] - W[x]["e"] < 2.5 for x in range(min(a, b), max(a, b)))
def score(i, j, t):
    return difflib.SequenceMatcher(None, "".join(w["n"] for w in W[i:j + 1]), t, autojunk=False).ratio()
for k, p in enumerate(picks):
    if p is None: continue
    r, i, j = p; t = norm(S[k]["t"]); best_ = (r, i, j)
    for i2 in range(i, max(-1, i - 20), -1):
        if not contig(i2, i): break
        for j2 in range(j, min(len(W), j + 20)):
            if not contig(j, j2): break
            sc = score(i2, j2, t)
            if sc > best_[0] + 0.01: best_ = (sc, i2, j2)
    picks[k] = best_
# keep picks monotonic after extension
last = -1
for k, p in enumerate(picks):
    if p is None: continue
    if p[1] <= last: picks[k] = (p[0], last + 1, max(p[2], last + 1))
    last = picks[k][2]

def has(G, T, thr=0.62):
    """does gap text G contain (fuzzily) the short text T?"""
    if not G or not T: return False
    L = len(T)
    for x in range(0, max(1, len(G) - L + 1)):
        if difflib.SequenceMatcher(None, G[x:x + L], T, autojunk=False).ratio() >= thr: return True
    return False

spans, report = [], []
prev = None
for k, p in enumerate(picks):
    if p is None:
        report.append(f"[{k}] (gap/skip) {S[k]['t'][:70]}"); continue
    r, i, j = p
    report.append(f"[{k}] {W[i]['f']} {W[i]['s']:.1f}-{W[j]['e']:.1f} sc={r:.2f} | {S[k]['t'][:60]}")
    if prev is not None:
        pk, pi, pj = prev
        same = W[pj]["f"] == W[i]["f"] and 0 < W[i]["s"] - W[pj]["e"] < 14
        if same and i - pj > 1:
            G = [w["n"] for w in W[pj + 1:i]]
            gtxt = "".join(G)
            head = norm(S[k]["t"])[:10]
            tail = norm(S[pk]["t"])[-10:]
            # cut the gap where a false start of the next line begins; drop a repeat of the previous line's end
            cut = len(G)
            for x in range(len(G)):
                if has("".join(G[x:x + 6]), head[:min(10, len("".join(G[x:x + 6])) or 1)], 0.62) and difflib.SequenceMatcher(None, "".join(G[x:x+4]), head[:len("".join(G[x:x+4]))], autojunk=False).ratio() >= 0.6:
                    cut = x; break
            keep = G[:cut]
            ktxt = "".join(keep)
            if keep and has(ktxt, tail, 0.62):
                keep = []
            if keep and len(ktxt) >= 3:
                spans[-1] = (spans[-1][0], pj + len(keep))
                report.append(f"     + kept between-lines speech: {' '.join(w['w'] for w in W[pj+1:pj+1+len(keep)])[:90]}")
            if cut < len(G) or (G and not keep):
                report.append(f"     - dropped retake/false start: {' '.join(w['w'] for w in W[pj+1+len(keep):i])[:90]}")
    spans.append((i, j)); prev = (k, i, j)

# merge adjacent spans that are contiguous in the same file
merged = []
for i, j in spans:
    if merged and W[merged[-1][1]]["f"] == W[i]["f"] and 0 <= W[i]["s"] - W[merged[-1][1]]["e"] < 1.2 and i > merged[-1][1]:
        merged[-1] = (merged[-1][0], j)
    else:
        merged.append((i, j))

# split each merged span at long pauses (>0.55 s): keep 0.28 s of the pause
pieces = []
for i, j in merged:
    f = W[i]["f"]; a = max(0, W[i]["s"] - 0.12); cur = i
    for x in range(i, j):
        gap = W[x + 1]["s"] - W[x]["e"]
        if gap > 0.55:
            pieces.append({"f": f, "a": a, "b": W[x]["e"] + 0.14, "w0": cur, "w1": x})
            a = W[x + 1]["s"] - 0.14; cur = x + 1
    pieces.append({"f": f, "a": a, "b": W[j]["e"] + 0.2, "w0": cur, "w1": j})

# dynamic speed from syllable rate
def syl(t): return sum(1 for ch in t if ch in "अआइईउऊएऐओऔािीुूेैोौृ") + 0.5 * sum(1 for ch in t if "क" <= ch <= "ह")
rates = []
for p in pieces:
    txt = "".join(W[x]["w"] for x in range(p["w0"], p["w1"] + 1)); dur = max(0.3, p["b"] - p["a"])
    p["rate"] = syl(txt) / dur; rates.append(p["rate"])
med = sorted(rates)[len(rates) // 2]
target = med * 1.12
for p in pieces:
    p["speed"] = round(min(1.30, max(1.00, target / max(p["rate"], 0.1))), 3)
    if p["b"] - p["a"] < 0.8: p["speed"] = 1.08
json.dump(pieces, open("pieces.json", "w"), ensure_ascii=False, indent=0)
tot_in = sum(p["b"] - p["a"] for p in pieces); tot_out = sum((p["b"] - p["a"]) / p["speed"] for p in pieces)
report.append(f"\npieces={len(pieces)} source={tot_in/60:.1f} min -> after speed {tot_out/60:.1f} min; median rate {med:.2f}/s; speeds {min(p['speed'] for p in pieces)}-{max(p['speed'] for p in pieces)}")
open("edit_report.txt", "w").write("\n".join(report)); print("\n".join(report))
