# Cockroach Biceps – latest standing rules (scheduled tasks read this file every run)

Naye niyam yahan jodte raho; scheduled task ka prompt badalne ki zaroorat nahi.

## 5 Dec: daily scheduled scripts BAND (user rule)
UP (3 PM) aur India (6 PM) wale dono scheduled tasks 5 Dec shaam se band (disabled, delete nahi). Ab koi script/Reel apne aap nahi banegi; user jab maangega tabhi banegi. User ke kahe bina dobara chalu mat karo.

## 4 Dec: doosre channels ka footage GitHub par nahi (user rule)
News channel / social media se kaate clips repo mein commit mat karo. Seedha user ko file bhej do (SendUserFile), wo local save karega. Library mein sirf apne/AI/CC wale assets.

## 4 Dec: copyright ka faisla user ka (user rule)
Social media / news ki real footage dhoondh kar link do, har link ke saath copyright-claim ka khatra (kam/madhyam/ooncha) likho. Khud reject mat karo; user decide karega. Crop, logo blur, chhota clip, apni awaaz upar: ye suggestions do.

## 4 Dec: koi pre-promise nahi (user rule)
Script mein aage ka vaada mat karo: na "agle episode mein dekhenge", na "aakhir mein ek baat bataunga", na "iska jawab thodi der mein", na "jo vaada kiya tha". Har episode/reel apne aap mein poora ho. CTA sirf comment/follow tak.

## 4 Dec: video poori chaudai mein (user rule)
- B-roll video kabhi chhote "stamp" frame mein nahi. Video card = full width 1080 x 608 (16:9) beech mein (y 405-1013), video poore card tak bada chalta rahe; stats video ke neeche, sub-line video ke upar-daayein patti mein.
- `render_reel.py` mein `card_vid` default hai (video wale cards; `video_wide: false` se purana). Har card ki crop `vfy` (0-1) se set karo taaki chehra/flag/building kate nahi.
- Monotony todne ke liye: card baari-baari se daayein/baayein se aata hai, zoom in/out badalta hai, har card par halka flash.

## 4 Dec: Shorts safe zone (user rule)
- YouTube Shorts ka UI (upar back/search, daayein like/comment/share, neeche channel naam + title + Share patti) Reel ke kinaron ko dhak leta hai. Reference: `brand/shorts_ui_reference_4dec.jpg`.
- Saare figures, numbers, captions aur stickers **y 210-1390 (1080x1920 frame)** ke andar rakhein; neeche ka ~28% aur upar ka ~11% khaali. Neeche wala text daayein button column (x > 920) se door, centre x = 480.
- `render_reel.py` mein ye default hai (`SAFE_ZONE=1`): logo y 265, caption y 1300, ticker band, picture/info card upar shift, collage title 1100, comment sticker 1335. Purana layout sirf `SAFE_ZONE=0` se.

## 4 Dec: video clips over 50% (user rule)
- Every Reel: **more than 50% of the screen time must be moving video**, not still photos. Count by card duration.
- When writing a script, map every khabar to a clip in `library/videos/` (see LIBRARY.md). If fewer than 6 of 10 have a clip, tell the user which ones are missing **with ready Gemini prompts** (9:16, no real faces, no text, no logos) in the script message, and try Mixkit free stock.
- A clip may be reused only for a clearly related khabar (e.g. market grid for Sensex and rupee), never more than twice in one Reel.

## 3 Dec 2026 – OPENING HAR BAAR ALAG (user: "ek sa start mat rakho, creative bano, naye tarike seekho")
- Har script (lamba episode ho ya Reel) likhne se pehle `OPENERS.md` padho: 12 opener types + USED LOG. Pichhle 3 mein jo type laga, wo nahi; use karke log update karo.
- "अगर X दिन पहले कोई कहता…" (असंभव → हुआ) mahine mein max 1 baar.
- Lambe episode ke saath 2 alternate openers bhi do (alag type), taaki user chun sake.

## 2 Dec 2026 – BRAND INTRO (user ka sudhaar: "pehle sirf 3 sec intro chalaye, fir news lagaye, merge na kare")
- Har Reel: PEHLE 3 sec sirf hamara logo-reveal intro (apni aawaz ke saath), uske upar koi voice/text NAHI. Uske BAAD normal Reel (hook voice, hook style, khabrein) shuru.
- Tarika: Reel normal render + mix karo (spec mein "brand_intro" mat daalo, mixer mein INTRO_AUDIO mat do), phir `./add_intro.sh reel.mp4 final.mp4` (brand/intro_end4s.mp4 aage jodta hai, 25 MB se chhota encode).
- **4 Dec fix (user):** intro ko kabhi speed-up mat karo ("minion voice"). Intro = original 10 s logo clip ka aakhri 3.8 s (6.2-10.0 s, logo reveal), normal speed, apni awaaz ke saath: `brand/intro_end4s.mp4`. Purana `intro_3s.mp4` (10 s ko 3 s mein daba diya tha) use NA karein.
- Cover/thumbnail: intro ke frame se nahi, Reel ke hook/collage frame se (make_cover.py mein time +3 sec).
- Asli 10 sec file: `library/videos/brand_logo-intro-mic-sparks_ai_01.mp4`. Purana overlay tarika (brand_intro spec field) ab use nahi karna.

## 2 Dec 2026 – DOHRAYE SHABD (user: 'mangalwar shabd do bar hai')
- Voice mein atka/dohraya shabd (jaise 'मंगलवार… मंगलवार रात') kaat do. Transcript mein ek shabd ke baad lamba gap ya ek hi shabd do baar dikhe to us hisse ko 1 sec ke tukdon mein dobara transcribe karke pakka karo, phir atrim/concat se pehla adhoora wala hatao aur baad ke card times utna hi khiska do.

## 1-2 Dec 2026 – baaki niyam (scheduled task prompt mein bhi hain)
- Aawaz phatni nahi chahiye: `polish_chain.txt`, har alimiter mein level=disabled.
- Music: voiceover na ho to upar, aawaz ke neeche halka (mix_audio.py default).
- Thumbnail har Reel ke saath: `make_grid_thumb.py`, 5 khabrein, tiranga + kaala rang, box ki lines apne aap fit.
- Cover: hook/collage frame + laal teer, text dhake bina.
