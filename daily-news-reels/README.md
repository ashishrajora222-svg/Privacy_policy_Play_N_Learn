# Cockroach Biceps: daily news Reels

Faceless daily news Reels (1080x1920, ~60 s): the host's recorded voice, the channel logo and name,
animated Hindi graphics, captions, sound effects and one fixed background music track.

## Daily flow
1. **~10:50 PM IST, News Hunter:** top 10 India + World stories from the last 24 hours, each fact
   checked against 2 reliable sources.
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
- `render_reel.py`: frame-by-frame renderer (PIL with raqm for Devanagari, piped to ffmpeg).
  Currently the 15 s look sample; it gets extended to take a script + voice file per Reel.
- `brand/logo.png`: round channel logo with transparency.
- `brand/music.mp3`: channel news music bed (68 s, generated once with vidIQ, royalty-free).
- `brand/*.wav`: synthesized sound effects (whoosh, ding, tick, boom).

## Requirements
- `ffmpeg`, Python 3 with Pillow built with raqm.
- Fonts: `apt-get install -y fonts-noto-core` (Noto Sans Devanagari + Noto Sans).

## Render the sample
```
cd daily-news-reels
python3 render_reel.py video_only.mp4
```
