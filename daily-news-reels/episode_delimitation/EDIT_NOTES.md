# Basic edit v1: परिसीमन UP (7 Dec 2026)
Raw: Drive folder 1A0ORIZK97al2D4xC9Ma0Upr2ydd-CTcd (4 files: 133903, 135410, 141246 = special shots, 142558).
Output: rough_edit.mp4 (1920x1080, 30 fps, 13:10 = main 10:54 + special shots 2:16 at the end).

Pipeline
1. Audio: WPE dereverb (nara_wpe, 80% wet) -> chain.txt (HPF 75, afftdn, de-mud 250 Hz, presence 3.5 kHz, air 8 kHz, de-esser, gentle comp) -> loudnorm -16 LUFS.
2. ASR: faster-whisper small on energy-split chunks (chunk_tr.py); whole-file VAD missed ~25% of speech.
3. Takes: align2.py = script-sentence matching + monotonic DP (later take preferred) + gap keep/drop; overrides.py = manual editor pass (retakes the ASR missed, continuations).
4. Pauses >0.55 s trimmed to ~0.26 s. Speed per piece from syllable rate: target = median*1.12, clamp 1.00-1.30 (avg 1.12).
5. Video: transpose=2, bilateral skin smooth + eq/colorbalance + unsharp; setpts = audio atempo (same factor, lip sync kept). Green screen kept.
