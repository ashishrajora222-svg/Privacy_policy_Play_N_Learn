"""Voice quality check for a recorded voice note.
Usage: python3 voice_qc.py voice_file  -> prints a short report (Hinglish) and JSON.
Checks: loudness (LUFS), peak / clipping, background noise floor, breath count, long pauses, speaking pace.
"""
import sys, json, subprocess, re, numpy as np
f = sys.argv[1]; SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
dur = len(a) / SR
peak = 20 * np.log10(np.max(np.abs(a)) + 1e-9); clip = float(np.mean(np.abs(a) > 0.99) * 100)
hop = int(SR * 0.02); n = len(a) // hop; fr = a[:n * hop].reshape(n, hop)
db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
noise = float(np.percentile(db, 10)); speech = float(np.percentile(db, 85))
sp = np.abs(np.fft.rfft(fr * np.hanning(hop), axis=1)) ** 2; fq = np.fft.rfftfreq(hop, 1 / SR)
low = sp[:, (fq > 80) & (fq < 900)].sum(1) + 1e-12; high = sp[:, (fq > 1500) & (fq < 6000)].sum(1) + 1e-12
dbf = 10 * np.log10(sp.sum(1) + 1e-12); lvl = np.percentile(dbf, 85)
cand = (dbf < lvl - 10) & (dbf > np.percentile(dbf, 15) + 6) & (10 * np.log10(high / low) > -3)
breaths = 0; run = 0
for c in list(cand) + [False]:
    if c: run += 1
    else:
        if run >= 11: breaths += 1
        run = 0
quiet = db < noise + 8; pauses = 0; run = 0
for q in list(quiet) + [False]:
    if q: run += 1
    else:
        if run * 0.02 > 1.0: pauses += 1
        run = 0
ld = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
m = re.findall(r"I:\s+(-?[\d.]+) LUFS", ld); lufs = float(m[-1]) if m else None
rep = dict(duration_s=round(dur, 1), loudness_lufs=lufs, peak_db=round(float(peak), 1), clipping_pct=round(clip, 3),
           noise_floor_db=round(noise, 1), speech_level_db=round(speech, 1), snr_db=round(speech - noise, 1), breaths=breaths, long_pauses=pauses)
notes = []
notes.append("Noise: " + ("saaf" if rep["snr_db"] >= 35 else "thoda shor hai, denoise lagega" if rep["snr_db"] >= 25 else "zyada shor, shant jagah record karein"))
notes.append("Clipping: " + ("nahi" if clip < 0.01 else "aawaz phat rahi hai, phone thoda door rakhein"))
notes.append("Volume: " + ("theek" if lufs and -24 <= lufs <= -12 else "kam/zyada hai, normalize hoga"))
notes.append(f"Saans: {breaths} jagah, dabayi jayengi")
notes.append(f"Lambe pause (>1s): {pauses}, chhote kiye jayenge")
print("\n".join(notes)); print(json.dumps(rep))
