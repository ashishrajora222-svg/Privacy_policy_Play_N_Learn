# Cockroach Biceps: daily news Reels

Faceless daily news Reels (1080x1920, ~60 s): the host's recorded voice, the channel logo and name,
animated Hindi graphics, captions, sound effects and one fixed background music track.

## Daily flow
1. **~1:50 PM IST, News Hunter:** 3 segment Reels a day, 4-5 stories each, from the last 24 hours, each fact
   checked against 2 reliable sources. Reel 1 UP Politics, Reel 2 Business & Share Market (daily);
   Reel 3: Mon/Thu Duniya aur India, Tue/Fri India Politics, Wed/Sat Aapke Kaam Ki Khabar, Sun Sports & Entertainment.
2. **Script Writer:** 3 reporter-style Hindi scripts (facts only, no opinion), ~130-145 words each.
   - Reel 1: "आज की 5 बड़ी खबरें, 60 सेकंड में"
   - Reels 2 and 3: the day's 1-2 biggest stories
3. **Host:** records 3 voice notes and shares a Google Drive link ("Anyone with the link").
4. **Editor:** renders each Reel with `render_reel.py` (voice + music ducked under it + SFX + cards +
   captions + name strip + logo). Previews go to the host for approval.
5. **Upload:** after approval, at the best slot the next day (8 AM, 1 PM or 7:30 PM IST).

## Rules
- No TV channel footage or news photos (copyright). Graphics, numbers and icons only.
- Nothing is published without the host's approval.

## Files
- `render_reel.py`: spec-driven frame renderer (PIL with raqm for Devanagari, piped to ffmpeg).
  `python3 render_reel.py specs/<spec>.json video.mp4` (add `--preview 4,14,32` for a frame strip).
- `mix_audio.py`: voice (cleaned, loudness -16 LUFS) + music ducked under the voice + SFX at card changes.
  `python3 mix_audio.py voice.mp3 <offset> <duration> <card starts csv incl. outro> audio.m4a`
- `clean_voice.py`: ducks breaths/mouth noise (-28 dB outside speech), cuts pauses over 0.4 s down to
  0.28 s and speeds up with atempo (default for quick news: 1.16). Prints where given times land after cleaning.
  `python3 clean_voice.py voice.mp3 clean.wav 1.16 "t1,t2,..."`
- Image-led cards: give a card `"image": "path.png"` (+ optional `"banner"`, `"image_hold"`). The picture shows
  big with a number sticker and headline banner, then moves up while the info card slides in. Pass the same
  hold (default 3.2) as the 6th argument to `mix_audio.py` for the matching SFX. AI pictures carry a
  "सांकेतिक तस्वीर" tag. Images come from the editor (ChatGPT/Gemini, from the prompts in the nightly script).
- Collage hook: `"intro_style": "collage"` (needs image cards). Flash montage of the card images (0.36 s each,
  white flash + whoosh), then a 2+3 tile collage with number badges and labels (`"tile"` per card),
  "5 बड़ी खबरें" slam, "फटाफट अपडेट" badge with a stopwatch; `"tile_highlights"` glows tiles in turn.
  Mix with `mix_audio.py ... 3.2 collage`. No "60 सेकंड" claim anywhere (Reels run ~70-75 s).
- Segment Reels: collage works with 4 or 5 cards (2x2 or 2+3). Set `"segment"` (montage strip, e.g. "UP Politics"),
  `"top_title"`, `"collage_title"` (default "बड़ी खबरें"; the count comes from the number of cards) and `"ticker"`.
- `"image_tag"` sets the picture tag (use "सांकेतिक तस्वीर (AI)" for AI pictures). For a 4-image collage run the
  mixer with `NIMG=4`. Cut any countdown ("3, 2, 1") at the start with the voice offset.
- `library/`: backup copy of reusable b-roll images (same folder names as the editor's Drive asset library).
  Check here and in the Drive library before asking for new images.
- Voice quality (always): `voice_qc.py` report on the raw voice, then `clean_voice.py` (breaths over 0.2 s
  ducked by 20 dB, never cut), then the polish chain in `mix_audio.py` (de-clip, denoise, EQ, de-esser,
  compressor, -16 LUFS), then `voice_qc.py` again; confirm with whisper that no words were lost.
- Hook v2 (29 Nov): `"montage_cut": 0.6, "montage_repeat": 2` (8 fast cuts with shake, number, stamp, flash), `"hook_words"`
  [[word, time], ...] slam in with the voice (captions hide during the intro), collage slams with a bass drop when the
  voice says "N बड़ी खबरें", `"comment_sticker"` (default "आपका जवाब comment में", set "" to hide).
  Mix: `PREPOLISHED=1 NIMG=4 MONT_CUT=0.6 MONT_REP=2 python3 mix_audio.py voice_polished.wav <offset> <dur> <starts> out.m4a 3.2 collage`.
- `make_kit_page.py`: turns the day's scripts .md into a phone-friendly upload-kit web page with Copy buttons
  (publish it as an artifact and share the link; .md files do not open well on phones).
- `specs/`: one JSON per Reel (card timings, card text, captions, editor name).
- Name strip shows the editor ("Ashish Rajora | Editor"); the voice can be any reporter.
- Timing: transcribe the voice with faster-whisper (`small`, `HF_HUB_DISABLE_XET=1`, decode audio with
  ffmpeg to 16 kHz first) and use the word times plus pauses to set each card's start.
- `brand/logo.png`: round channel logo with transparency.
- `brand/music.mp3`: channel news music bed (68 s, generated once with vidIQ, royalty-free).
- `brand/*.wav`: synthesized sound effects (whoosh, ding, tick, boom).

## Requirements
- `ffmpeg`, Python 3 with Pillow built with raqm.
- Fonts: `apt-get install -y fonts-noto-core` (Noto Sans Devanagari + Noto Sans).

