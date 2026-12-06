"""Measure voice-track offset vs the original recording (ms, + = voice late) for several segments of a part."""
import numpy as np, subprocess as sp, wave, sys
import os; sys.path.insert(0, os.getcwd()); import render as R
w = wave.open(sys.argv[1]); b = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
b = np.concatenate([np.zeros(9600, np.float32), b, np.zeros(9600, np.float32)])
def lag(i):
    s = R.SEG[i]; t0 = R.T[i][0] - R.T[0][0]
    raw = sp.run(["ffmpeg", "-v", "error", "-ss", f"{s['s']:.4f}", "-t", f"{s['e'] - s['s']:.4f}", "-i", R.SRC, "-af", f"aresample=48000,atempo={s['spd']}",
                  "-f", "s16le", "-ac", "1", "-ar", "48000", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    e = lambda x: np.abs(x[:len(x) // 48 * 48]).reshape(-1, 48).mean(1)
    ea = e(a); st = int(t0 * 48000) + 9600 - 4800
    eb = e(b[st:st + len(a) + 9600])
    return max(range(-90, 91), key=lambda l: float(np.dot(ea, eb[100 + l:100 + l + len(ea)])))
idx = [int(x) for x in sys.argv[2:]] or [3, len(R.SEG) // 3, 2 * len(R.SEG) // 3, len(R.SEG) - 3]
print([lag(i) for i in idx], "ms")
