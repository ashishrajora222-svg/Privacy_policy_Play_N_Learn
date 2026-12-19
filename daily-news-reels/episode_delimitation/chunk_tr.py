"""energy-based speech chunks (split at >=0.45 s pauses, max 14 s), each transcribed on its own."""
import sys, json, subprocess as sp, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
prompt = open("prompt.txt").read()
for f in sys.argv[1:]:
    x = np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f+".16k.wav","-f","f32le","-"],capture_output=True).stdout, np.float32)
    hop = 160; fr = x[:len(x)//hop*hop].reshape(-1, hop)
    db = 20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
    sm = np.convolve(db, np.ones(5)/5, "same"); sp_ = sm > -40
    chunks = []; i = 0; n = len(sp_)
    while i < n:
        if not sp_[i]: i += 1; continue
        j = i; quiet = 0
        while j < n:
            if sp_[j]: quiet = 0
            else:
                quiet += 1
                if quiet >= 45: break
            if (j - i) > 1400 and quiet >= 15: break
            j += 1
        a, b = max(0, i - 15), min(n, j - quiet + 15)
        if b - a > 25: chunks.append((a/100, b/100))
        i = j
    out = []
    for a, b in chunks:
        seg = x[int(a*16000):int(b*16000)]
        ss, _ = m.transcribe(seg, language="hi", initial_prompt=prompt, word_timestamps=True, vad_filter=False,
                             condition_on_previous_text=False, beam_size=5, no_speech_threshold=0.9)
        words = []; text = ""
        for s in ss:
            text += s.text
            for w in (s.words or []):
                words.append({"s": a + w.start, "e": a + w.end, "w": w.word, "p": w.probability})
        out.append({"start": a, "end": b, "text": text.strip(), "words": words})
        print(f, f"{a:7.2f}-{b:7.2f}", text.strip()[:150], flush=True)
    json.dump(out, open(f + ".json", "w"), ensure_ascii=False)
