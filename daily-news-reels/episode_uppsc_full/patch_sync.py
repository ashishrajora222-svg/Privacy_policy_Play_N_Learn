import sys
d=sys.argv[1]
p=d+"/render.py"; s=open(p).read()
if "_probe_fps" not in s:
    s=s.replace('class SegReader:\n','''def _probe_fps(path):
    r = sp.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", path],
               capture_output=True, text=True).stdout.strip()
    a, b = r.split("/"); return float(a) / float(b)
SRC_FPS = _probe_fps(SRC)

class SegReader:
''',1)
    s=s.replace('    SFPS = 30\n','    SFPS = SRC_FPS\n')
    open(p,"w").write(s)
p=d+"/audio.py"; s=open(p).read()
if "sample-exact" not in s:
    a=s.index("def voice(out):"); b=s.index("def sfx_events():")
    s=s[:a]+'''def voice(out):
    """sample-exact voice track: each segment is sped up on its own and cut to exactly the samples its video occupies,
    so voice and lips stay locked for the whole part (no drift). Then the polish chain runs once over the whole track."""
    import numpy as np, wave
    SR = 48000
    t0 = R.T[0][0]
    N = int(round((R.SPEECH_END - t0) * SR)); buf = np.zeros(N, np.float32)
    for i, s in enumerate(SEG):
        a0 = int(round((R.T[i][0] - t0) * SR)); a1 = int(round((R.T[i][1] - t0) * SR)); n = a1 - a0
        raw = sp.run(["ffmpeg", "-v", "error", "-ss", f"{s['s']:.4f}", "-t", f"{s['e'] - s['s']:.4f}", "-i", R.SRC,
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
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"{CHAIN},aresample={SR},apad=whole_len={N},atrim=end_sample={N}",
            "-ac", "1", "-ar", str(SR), out], check=True)

'''+s[b:]
    open(p,"w").write(s)
print("ok",d)
