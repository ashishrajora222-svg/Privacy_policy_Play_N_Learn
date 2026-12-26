"""Clean a voice note for a news reel: suppress breaths, shorten long pauses, speed up.
Usage: python3 clean_voice.py in_audio out.wav tempo "t1,t2,..."  -> prints mapped times as JSON
Speech = 20 ms frames louder than SPEECH_DB, padded by PAD s; everything else is ducked by DUCK dB
(breaths, mouth noise). Gaps longer than MAXGAP are cut down to KEEPGAP. Then atempo=tempo.
"""
import sys, json, subprocess, numpy as np
inp, out, tempo = sys.argv[1], sys.argv[2], float(sys.argv[3])
marks = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else []
SR = 48000; SPEECH_DB = -26.0; PAD = 0.12; DUCK = -34.0; MAXGAP = 0.40; KEEPGAP = 0.28
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", inp, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32).copy()
hop = int(SR * 0.02); n = len(a) // hop
fr = a[:n * hop].reshape(n, hop)
db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
sp = db > SPEECH_DB
padf = int(PAD / 0.02)
spd = np.convolve(sp.astype(int), np.ones(2 * padf + 1, int), mode="same") > 0
# breath detector: quiet (>=10 dB under speech level), noisy frames (more 1.5-6 kHz energy than 80-900 Hz),
# lasting >= 120 ms. Inhales right before a phrase sit inside the "speech" padding, so find them separately.
win = fr * np.hanning(hop)
sp_ = np.abs(np.fft.rfft(win, axis=1)) ** 2; fq = np.fft.rfftfreq(hop, 1 / SR)
low = sp_[:, (fq > 80) & (fq < 900)].sum(1) + 1e-12; high = sp_[:, (fq > 1500) & (fq < 6000)].sum(1) + 1e-12
dbf = 10 * np.log10(sp_.sum(1) + 1e-12); lvl = np.percentile(dbf, 85)
cand = (dbf < lvl - 10) & (dbf > np.percentile(dbf, 15) + 6) & (10 * np.log10(high / low) > -3)
breath = np.zeros(n, bool); s0 = None
for i in range(n + 1):
    c = cand[i] if i < n else False
    if c and s0 is None: s0 = i
    if not c and s0 is not None:
        if i - s0 >= 11: breath[s0:i] = True  # > 0.2 s: real breaths; short noisy bits are s/sh/ch sounds
        s0 = None
print("breaths ducked:", int(np.sum(np.diff(np.concatenate([[0], breath.astype(int)])) == 1)), file=sys.stderr)
# gain envelope: 1 in speech, DUCK elsewhere, smoothed over ~30 ms
g = np.where(spd, 1.0, 10 ** (DUCK / 20))
g = np.where(breath, np.minimum(g, 10 ** (-20 / 20)), g)
g = np.repeat(g, hop)
g = np.concatenate([g, np.full(len(a) - len(g), g[-1])])
k = int(SR * 0.03); g = np.convolve(g, np.ones(k) / k, mode="same")
a = a * g
# shorten long gaps (runs of non-speech frames)
keep = np.ones(len(a), bool); removed = []  # (orig_start, length) in seconds
i = 0
while i < n:
    if not spd[i]:
        j = i
        while j < n and not spd[j]: j += 1
        L = (j - i) * 0.02
        if L > MAXGAP and i > 0 and j < n:
            cut = L - KEEPGAP
            s0 = int((i * 0.02 + KEEPGAP / 2) * SR)
            keep[s0:s0 + int(cut * SR)] = False
            removed.append((i * 0.02 + KEEPGAP / 2, cut))
        i = j
    else:
        i += 1
b = a[keep]
def mapt(t):
    r = sum(min(L, max(0.0, t - s)) for s, L in removed)
    return (t - r) / tempo
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                "-af", f"atempo={tempo}", "-ar", str(SR), out], input=b.astype(np.float32).tobytes(), check=True)
print(json.dumps({"removed_s": round(sum(L for _, L in removed), 2), "orig_len": round(len(a) / SR, 2),
                  "new_len": round(len(b) / SR / tempo, 2), "marks": [round(mapt(t), 2) for t in marks]}))
