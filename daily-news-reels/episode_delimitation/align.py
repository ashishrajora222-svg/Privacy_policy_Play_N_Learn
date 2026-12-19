"""Pick the best (last good) take of every script sentence from the 3 main raw files,
keep improvised bits that sit inside a chosen continuous take, drop false starts/repeats.
Writes edl.json: [{file, a, b, sent_idx|null, note}] in script order + report lines."""
import json, re, difflib, sys

FILES = ["r1_133903", "r2_135410", "r4_142558"]          # main takes, in shooting order (r3 = special shots)
ROMAN = {"voter": "वोटर", "id": "आईडी", "card": "कार्ड", "lok": "लोक", "sabha": "सभा", "rajya": "राज्य", "up": "यूपी",
         "december": "दिसंबर", "april": "अप्रैल", "november": "नवंबर", "cabinet": "कैबिनेट", "tamil": "तमिल", "nadu": "नाडु",
         "dmk": "डीएमके", "stalin": "स्टालिन", "south": "साउथ", "lucknow": "लखनऊ", "ballia": "बलिया", "prs": "पीआरएस",
         "legislative": "लेजिस्लेटिव", "research": "रिसर्च", "article": "आर्टिकल", "north": "नॉर्थ", "kerala": "केरल",
         "pm": "पीएम", "modi": "मोदी", "bjp": "बीजेपी", "headquarters": "हेडक्वार्टर्स", "samajwadi": "समाजवादी", "party": "पार्टी",
         "akhilesh": "अखिलेश", "yadav": "यादव", "x": "एक्स", "delimitation": "डीलिमिटेशन", "commission": "कमीशन",
         "supreme": "सुप्रीम", "court": "कोर्ट", "assam": "असम", "election": "इलेक्शन", "st": "एसटी", "sc": "एससी",
         "scroll": "स्क्रॉल", "yogendra": "योगेंद्र", "gerrymandering": "जेरीमैंडरिंग", "match": "मैच", "boundary": "बाउंड्री",
         "editor": "एडिटर", "winter": "विंटर", "session": "सेशन", "draft": "ड्राफ्ट", "data": "डेटा", "online": "ऑनलाइन",
         "record": "रिकॉर्ड", "live": "लाइव", "stream": "स्ट्रीम", "cockroach": "कॉकरोच", "biceps": "बाइसेप्स",
         "ashish": "आशीष", "rajora": "राजोरा", "first": "फर्स्ट", "cricket": "क्रिकेट"}

def norm(s):
    s = s.lower()
    s = re.sub(r"[a-z]+", lambda m: ROMAN.get(m.group(0), m.group(0)), s)
    s = s.replace("़", "")                                   # nukta
    s = re.sub(r"[ँंः]", "", s)                   # chandrabindu, anusvara, visarga
    for a, b in [("ी", "ि"), ("ू", "ु"), ("ै", "े"), ("ौ", "ो"), ("आ", "अ"), ("ई", "इ"), ("ऊ", "उ"), ("ा", "")]:
        s = s.replace(a, b)
    for a, b in [("ब", "व"), ("ष", "स"), ("श", "स"), ("ड", "र"), ("ढ", "र"), ("ण", "न"), ("ख", "क"), ("घ", "ग"), ("छ", "च"), ("झ", "ज"), ("थ", "त"), ("ध", "द"), ("फ", "प"), ("भ", "प"), ("ठ", "ट")]:
        s = s.replace(a, b)
    s = re.sub(r"[0-9]+", lambda m: m.group(0), s)
    return re.sub(r"[^ऀ-ॿ0-9a-z]", "", s)

def words():
    out = []
    for fi, f in enumerate(FILES):
        for seg in json.load(open(f + ".json")):
            if "विधानसभा क्षेत्र, Lok Sabha" in seg["text"] or "Kriya Sabha" in seg["text"]: continue   # prompt echo
            if sum(ord(ch) > 0x2000 and not (0x900 <= ord(ch) <= 0x97f) for ch in seg["text"]) > 3: continue  # junk script
            for w in seg["words"]:
                n = norm(w["w"])
                if n:
                    out.append({"f": f, "fi": fi, "s": w["s"], "e": w["e"], "w": w["w"].strip(), "n": n})
    return out

def best_windows(W, target, tlen):
    """all windows whose similarity to target >= thr, as (score, i, j)."""
    res = []
    for i in range(len(W)):
        if W[i]["n"][:1] == "" : continue
        acc = ""
        for j in range(i, min(len(W), i + 60)):
            if W[j]["f"] != W[i]["f"] or (j > i and W[j]["s"] - W[j - 1]["e"] > 2.5): break
            acc += W[j]["n"]
            if len(acc) > tlen * 1.5: break
            if len(acc) >= tlen * 0.6:
                r = difflib.SequenceMatcher(None, acc, target, autojunk=False).ratio()
                res.append((r, i, j))
    return res

def main():
    S = json.load(open("script_sents.json"))
    W = words()
    chosen, report = [], []
    for k, s in enumerate(S):
        t = norm(s["t"]); cands = best_windows(W, t, len(t))
        if not cands:
            report.append(f"[{k}] NOT FOUND: {s['t'][:60]}"); chosen.append(None); continue
        top = max(c[0] for c in cands)
        good = [c for c in cands if c[0] >= max(0.42, top - 0.08)]
        if not good:
            report.append(f"[{k}] LOW {top:.2f}: {s['t'][:60]}"); chosen.append(None); continue
        # non-overlapping occurrences; keep the LAST take (latest file, latest time)
        good.sort(key=lambda c: (W[c[1]]["fi"], W[c[1]]["s"]))
        occ = []
        for c in good:
            if occ and c[1] <= occ[-1][2]:
                if c[0] > occ[-1][0]: occ[-1] = c
                continue
            occ.append(c)
        r, i, j = occ[-1]
        if top - r > 0.12:                                      # last take clearly worse: use the best one
            r, i, j = max(occ)
        chosen.append({"k": k, "f": W[i]["f"], "i": i, "j": j, "a": W[i]["s"], "b": W[j]["e"], "score": round(r, 2), "takes": len(occ)})
        report.append(f"[{k}] takes={len(occ)} use={W[i]['f']} {W[i]['s']:.1f}-{W[j]['e']:.1f} score={r:.2f} | {s['t'][:50]}")
    json.dump({"chosen": chosen, "words": W}, open("align.json", "w"), ensure_ascii=False)
    open("align_report.txt", "w").write("\n".join(report))
    print("\n".join(report))

if __name__ == "__main__":
    main()
