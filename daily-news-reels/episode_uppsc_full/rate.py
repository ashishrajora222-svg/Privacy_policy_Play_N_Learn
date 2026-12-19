import sys, importlib.util, re
def load(d):
    sys.path.insert(0, d); spec = importlib.util.spec_from_file_location("edl_"+d, d+"/edl.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); sys.path.pop(0); return m
def syl(t):
    # rough syllable count: Devanagari vowels (independent + matras) + consonants w/o matra ~ count consonant clusters; Latin: vowel groups
    dev = len(re.findall(r"[क-हक़-य़](?!्)", t))
    lat = len(re.findall(r"[aeiouyAEIOUY]+", t))
    dig = sum(len(x) for x in re.findall(r"\d+", t)) * 1.5
    return dev + lat + dig
out = []
for d in sys.argv[1:]:
    m = load(d); scenes = {}
    seen = set()
    for s in m.SEG:
        sc = scenes.setdefault(s["scene"], [0.0, 0.0])
        sc[0] += s["e"] - s["s"]
        key = (s["scene"], s["cap"])
        if key not in seen: seen.add(key); sc[1] += syl(s["cap"])
    for n, (dur, sy) in scenes.items(): out.append((d, n, dur, sy / dur))
import statistics
med = statistics.median(r for *_, r in out)
print("median syl/s (source):", round(med, 2))
for d, n, dur, r in out: print(f"{d:4s} {n:10s} {dur:6.1f}s  {r:5.2f}")
