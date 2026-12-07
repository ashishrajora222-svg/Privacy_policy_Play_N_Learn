# Basic edit v1: परिसीमन UP (7 Dec 2026)
Raw: Drive folder 1A0ORIZK97al2D4xC9Ma0Upr2ydd-CTcd (4 files: 133903, 135410, 141246 = special shots, 142558).
Output: rough_edit.mp4 (1920x1080, 30 fps, 13:10 = main 10:54 + special shots 2:16 at the end).

Pipeline
1. Audio: WPE dereverb (nara_wpe, 80% wet) -> chain.txt (HPF 75, afftdn, de-mud 250 Hz, presence 3.5 kHz, air 8 kHz, de-esser, gentle comp) -> loudnorm -16 LUFS.
2. ASR: faster-whisper small on energy-split chunks (chunk_tr.py); whole-file VAD missed ~25% of speech.
3. Takes: align2.py = script-sentence matching + monotonic DP (later take preferred) + gap keep/drop; overrides.py = manual editor pass (retakes the ASR missed, continuations).
4. Pauses >0.55 s trimmed to ~0.26 s. Speed per piece from syllable rate: target = median*1.12, clamp 1.00-1.30 (avg 1.12).
5. Video: transpose=2, bilateral skin smooth + eq/colorbalance + unsharp; setpts = audio atempo (same factor, lip sync kept). Green screen kept.

## Final video v1 (Dec 2026)
- Theme "नक्शा और लकीर": navy→maroon background, contour lines, red boundary line (`final/theme.py`).
- Anchor keyed off the green screen (`final/keyer.py`); about 35% face, the rest cards/B-roll (`final/shots.py`).
- Cards: list, flow, check, big+stamp, bars, split, quiz with a 3-2-1 countdown. Subtitles are on throughout.
- Quiz: a 1.5 s hold was added so the countdown finishes before the answer (`final/patch.py`).
- Audio (`final/mix.py`): five music beds, ducked under the voice; whoosh on shot changes; tick/ding for the quiz; sting at "सबक साफ़"; loudnorm -16.
- `final/assemble.sh` joins the parts, puts in the quiz patch, inserts the brand intro after the opener (44.9 s) and ends with the 6 s end screen.
- Third-party footage stays out of git.

## Final video v2 (chairperson feedback on v1)
- No graphic is ever drawn over the anchor. The screen shows either the anchor (~31%), the anchor at the side with a card beside him (~12%), or full-screen graphics/footage (~57%).
- No subtitles. Key words pop up beside the anchor (Khand font from Google Fonts, OFL) with a soft pop sound.
- One speaking pace for the whole video (`recut.py`): constant syllable rate, speed 1.0–1.45, pauses padded by 0.07 s per side.
- Background: same gradient with the lines removed; UP heritage skyline (vidIQ AI illustration, 12 credits) along the bottom (`final/theme2.py`).
- Music is 6 dB lower and ducks harder under the voice. Footage gets a news-style headline bar with its source; there is one LIKE pop-up.

## Final video v3
- Dropped the wrong first take "विपक्ष के 9 दल्ले" (r2 466.8–469.3); only the retake at 469.4 stays (`recut4.py`).
- Pace: max speed 1.32 (was 1.45), each speed averaged with its neighbours, pauses padded 0.10 s per side.
- Balance: about 29% anchor alone, 25% anchor + card side by side (UP share, Commission, Assam, आगे का रास्ता, map), 46% full-screen.
- Map zoom on "Editor साहब…Ballia तक": UP district map from Wikimedia Commons (User:Haros, CC BY-SA), credited on screen.
- Music up 3 dB (-20 dB bed) with lighter ducking.
