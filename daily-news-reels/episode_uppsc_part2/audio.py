"""Build the episode audio: cleaned voice (polish chain), speed-up, hook ambience, music bed (ducked), SFX."""
import sys, os, subprocess as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render as R
from render import SEG, SCENES, SPD, HOOK, SFX_EXTRA, BODY
BR = R.BR
# v3: user found transition SFX (whoosh/glitch "t"/"shh") too loud and harsh -> gain trims + top-end cut
TAME = {"whoosh": (0.45, 4000), "glitch": (0.3, 4500), "impact": (0.55, 6000), "riser": (0.45, 5000),
        "heartbeat": (0.7, 6000), "tick": (0.5, 5000), "ding": (0.6, 7000), "boom": (0.85, 6000)}
CHAIN = open("/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/comp/soft_chain.txt").read().strip()   # softer than the reel chain: user found the voice harsh ("phat")
SRC_CLEAN = HERE + "/src_clean.wav"           # whine/ring/noise removed by comp/preclean.py

def voice(out):
    """sample-exact voice track: each segment is sped up on its own and cut to exactly the samples its video occupies,
    so voice and lips stay locked for the whole part (no drift). Then the polish chain runs once over the whole track."""
    import numpy as np, wave
    SR = 48000
    t0 = R.T[0][0]
    N = int(round((R.SPEECH_END - t0) * SR)); buf = np.zeros(N, np.float32)
    for i, s in enumerate(SEG):
        a0 = int(round((R.T[i][0] - t0) * SR)); a1 = int(round((R.T[i][1] - t0) * SR)); n = a1 - a0
        raw = sp.run(["ffmpeg", "-v", "error", "-ss", f"{s['s']:.4f}", "-t", f"{s['e'] - s['s']:.4f}", "-i", SRC_CLEAN,
                      "-af", f"aresample={SR},atempo={s['spd']}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
        x = x[:n] if len(x) >= n else np.concatenate([x, np.zeros(n - len(x), np.float32)])
        f = int(0.025 * SR)
        if not (i and abs(SEG[i - 1]['e'] - s['s']) < 0.01): x[:f] *= np.linspace(0, 1, f)
        if not (i + 1 < len(SEG) and abs(SEG[i + 1]['s'] - s['e']) < 0.01): x[-f:] *= np.linspace(1, 0, f)
        buf[a0:a1] = x
    tmp = HERE + "/voice_raw.wav"
    w = wave.open(tmp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(buf, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"{CHAIN},aresample={SR},atrim=start=0.024,asetpts=PTS-STARTPTS,apad=whole_len={N},atrim=end_sample={N}",
            "-ac", "1", "-ar", str(SR), out], check=True)

def sfx_events():
    ev = []
    if BODY:
        for n, sc in SCENES.items():
            if n not in R.SC_START: continue
            for (off, name, g) in sc.get("sfx", []): ev.append((R.SC_START[n] + off, name, g))
        return sorted(ev)
    # hook slams
    for t0 in (0.25, 1.05, 2.0, 2.5): ev.append((t0, "impact", 0.55))
    ev.append((0.0, "heartbeat", 0.6)); ev.append((1.5, "heartbeat", 0.5))
    ev.append((HOOK - 0.3, "glitch", 0.7))
    prev = None
    for n, sc in SCENES.items():
        if n not in R.SC_START: continue
        t0 = R.SC_START[n]
        for (off, name, g) in sc.get("sfx", []):
            ev.append((t0 + off, name, g))
    for (t, name, g) in SFX_EXTRA: ev.append((t, name, g))
    ev.append((R.SPEECH_END, "whoosh", 0.5)); ev.append((R.SPEECH_END + 0.8, "boom", 0.4))
    return sorted(ev)

def stem(out):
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
    v = HERE + "/voice.wav"; voice(v)
    ev = sfx_events()
    ins = ["-i", v, "-stream_loop", "-1", "-i", BR + "music.mp3",
           "-ss", "6", "-t", str(R.HOOK), "-i", HERE + "/../uppsc_clips_hold/uppsc_dharna-dec2026-crowd-sitting_01_mirror.mp4"]
    fc = [f"[0:a]adelay={int(HOOK*1000)}:all=1,apad=whole_dur={R.TOTAL}[vo]",
          f"[1:a]atrim=0:{R.TOTAL},volume=0.10,afade=t=in:d=1.5,afade=t=out:st={R.TOTAL-2.5}:d=2.5[mu]",
          "[vo]asplit=2[vo1][vo2]",
          "[mu][vo2]sidechaincompress=threshold=0.02:ratio=9:attack=15:release=500[mud]",
          f"[2:a]volume=0.5,afade=t=out:st={R.HOOK-0.6}:d=0.6,aresample=48000[amb]"]
    mix = ["[vo1]", "[mud]", "[amb]"]
    for k, (t, name, g) in enumerate(ev):
        ins += ["-i", BR + name + ".wav"]
        m, lp = TAME.get(name, (1.0, 8000))
        fc.append(f"[{k+3}:a]aresample=48000,lowpass=f={lp},volume={g*m:.3f},adelay={int(t*1000)}:all=1[s{k}]"); mix.append(f"[s{k}]")
    fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,alimiter=limit=0.9[o]")
    open(HERE + "/afc.txt", "w").write(";".join(fc))
    sp.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex_script", HERE + "/afc.txt", "-map", "[o]", "-t", str(R.TOTAL), "-c:a", "aac", "-b:a", "192k", out], check=True)

if __name__ == "__main__":
    if BODY: stem(sys.argv[1] if len(sys.argv) > 1 else HERE + "/stem.wav")
    else: build(sys.argv[1] if len(sys.argv) > 1 else HERE + "/audio.m4a")
