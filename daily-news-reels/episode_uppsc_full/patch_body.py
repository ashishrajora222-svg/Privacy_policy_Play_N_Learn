import sys
d=sys.argv[1]
p=d+"/render.py"; s=open(p).read()
if "BODY = " not in s:
    s=s.replace('from edl import SEG, SCENES, SPD, HOOK, SFX_EXTRA, CAPTION_OFF\n','''from edl import SEG, SCENES, SPD, HOOK, SFX_EXTRA, CAPTION_OFF
import json as _json
# compile mode: BODY=1 -> no per-part hook/end card; per-scene speeds from SPEEDMAP (json {scene: spd})
BODY = os.environ.get("BODY") == "1"
if BODY: HOOK = 0.0
_SPM = _json.load(open(os.environ["SPEEDMAP"])) if os.environ.get("SPEEDMAP") else {}
for _s in SEG: _s["spd"] = float(_SPM.get(_s["scene"], SPD))
''')
    s=s.replace('    d = (s["e"] - s["s"]) / SPD\n','    d = (s["e"] - s["s"]) / s["spd"]\n')
    s=s.replace('END = 4.0\n','END = 0.0 if BODY else 4.0\n')
    s=s.replace('''SC_START, SC_MARKS, SC_END = {}, {}, {}
for (a, b), s in zip(T, SEG):
    n = s["scene"]
    SC_START.setdefault(n, a); SC_MARKS.setdefault(n, []).append(a - SC_START[n]); SC_END[n] = b''','''SC_START, SC_MARKS, SC_END, SC_SEGS = {}, {}, {}, {}
for i_, ((a, b), s) in enumerate(zip(T, SEG)):
    n = s["scene"]
    SC_START.setdefault(n, a); SC_MARKS.setdefault(n, []).append(a - SC_START[n]); SC_END[n] = b; SC_SEGS.setdefault(n, []).append(i_)''')
    s=s.replace('            if m.group(2): x += float(m.group(2)) / SPD\n','            if m.group(2): x += float(m.group(2)) / SEG[SC_SEGS[n][k]]["spd"]\n')
    s=s.replace('src_t = SEG[i]["s"] + (t - T[i][0]) * SPD','src_t = SEG[i]["s"] + (t - T[i][0]) * SEG[i]["spd"]')
    s=s.replace('s = SEG[i]; src_t = s["s"] + (t - T[i][0]) * SPD','s = SEG[i]; src_t = s["s"] + (t - T[i][0]) * s["spd"]')
    s=s.replace('    t1 = T[i1 - 1][1] if w < n - 1 else TOTAL\n','    t1 = T[i1 - 1][1] if w < n - 1 else TOTAL\n    if BODY: out_tag = "body_"\n    else: out_tag = ""\n')
    s=s.replace('    out = f"{HERE}/part_{w}.mp4"\n','    out = f"{HERE}/{out_tag}part_{w}.mp4"\n')
    open(p,"w").write(s)
p=d+"/audio.py"; s=open(p).read()
if "BODY" not in s:
    s=s.replace("from render import SEG, SCENES, SPD, HOOK, SFX_EXTRA\n","from render import SEG, SCENES, SPD, HOOK, SFX_EXTRA, BODY\n")
    s=s.replace('''        parts.append(f"[0:a]atrim={s['s']}:{s['e']},asetpts=PTS-STARTPTS{fi}{fo}[a{i}]"); labs.append(f"[a{i}]")
    fc = ";".join(parts) + ";" + "".join(labs) + f"concat=n={len(SEG)}:v=0:a=1,aresample=48000,{CHAIN},atempo={SPD}[o]"''',
'''        parts.append(f"[0:a]atrim={s['s']}:{s['e']},asetpts=PTS-STARTPTS{fi}{fo},aresample=48000,atempo={s['spd']}[a{i}]"); labs.append(f"[a{i}]")
    fc = ";".join(parts) + ";" + "".join(labs) + f"concat=n={len(SEG)}:v=0:a=1,{CHAIN}[o]"''')
    s=s.replace('''    ev = []
    # hook slams''','''    ev = []
    if BODY:
        for n, sc in SCENES.items():
            if n not in R.SC_START: continue
            for (off, name, g) in sc.get("sfx", []): ev.append((R.SC_START[n] + off, name, g))
        return sorted(ev)
    # hook slams''')
    s=s.replace('''def build(out):
''','''def stem(out):
    """compile mode: voice + SFX only (music is laid once over the whole episode)."""
    v = HERE + "/voice_body.wav"; voice(v)
    ev = sfx_events()
    ins = ["-i", v]; fc = ["[0:a]apad=whole_dur=%f[vo]" % R.TOTAL]; mix = ["[vo]"]
    for k, (t, name, g) in enumerate(ev):
        ins += ["-i", BR + name + ".wav"]
        m, lp = TAME.get(name, (1.0, 8000))
        fc.append(f"[{k+1}:a]aresample=48000,lowpass=f={lp},volume={g*m:.3f},adelay={int(t*1000)}:all=1[s{k}]"); mix.append(f"[s{k}]")
    fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first[o]")
    open(HERE + "/sfc.txt", "w").write(";".join(fc))
    sp.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex_script", HERE + "/sfc.txt", "-map", "[o]", "-t", str(R.TOTAL), "-ar", "48000", "-ac", "1", out], check=True)

def build(out):
''')
    s=s.replace('''if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else HERE + "/audio.m4a")''','''if __name__ == "__main__":
    if BODY: stem(sys.argv[1] if len(sys.argv) > 1 else HERE + "/stem.wav")
    else: build(sys.argv[1] if len(sys.argv) > 1 else HERE + "/audio.m4a")''')
    open(p,"w").write(s)
print("ok", d)
