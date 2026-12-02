# Cockroach Biceps – latest standing rules (scheduled tasks read this file every run)

Naye niyam yahan jodte raho; scheduled task ka prompt badalne ki zaroorat nahi.

## 2 Dec 2026 – BRAND INTRO (user: "intro ka video hook ki tarah use karo, aage as needed")
- Har Reel ki shuruat hamare logo-reveal intro se: spec mein `"brand_intro": {"video": "<abs path>/daily-news-reels/brand/intro_fast.mp4", "dur": 2.5}`.
- Mixer: `INTRO_AUDIO=<abs path>/daily-news-reels/brand/intro_fast.wav` (default INTRO_VOL 0.35, taaki hook ki aawaz na dabe). Intro ke 2.5 sec mein mixer apne whoosh/impact SFX nahi lagata.
- Hook ki aawaz aur hook_words intro ke upar hi chalte hain; intro ke baad hook style (montage / cold open / bada number / VS / poll) waise hi rotate hota hai.
- Montage hook ho to pehli 2-3 tasveerein intro ke neeche chhupti hain: kam zaroori tasveerein pehle rakho.
- Poora 10 sec intro kabhi nahi (retention girti hai); 2.5 sec wala fast version hi. Asli 10 sec file: `library/videos/brand_logo-intro-mic-sparks_ai_01.mp4` (jaise special/weekly video ke liye).

## 2 Dec 2026 – DOHRAYE SHABD (user: 'mangalwar shabd do bar hai')
- Voice mein atka/dohraya shabd (jaise 'मंगलवार… मंगलवार रात') kaat do. Transcript mein ek shabd ke baad lamba gap ya ek hi shabd do baar dikhe to us hisse ko 1 sec ke tukdon mein dobara transcribe karke pakka karo, phir atrim/concat se pehla adhoora wala hatao aur baad ke card times utna hi khiska do.

## 1-2 Dec 2026 – baaki niyam (scheduled task prompt mein bhi hain)
- Aawaz phatni nahi chahiye: `polish_chain.txt`, har alimiter mein level=disabled.
- Music: voiceover na ho to upar, aawaz ke neeche halka (mix_audio.py default).
- Thumbnail har Reel ke saath: `make_grid_thumb.py`, 5 khabrein, tiranga + kaala rang, box ki lines apne aap fit.
- Cover: hook/collage frame + laal teer, text dhake bina.
