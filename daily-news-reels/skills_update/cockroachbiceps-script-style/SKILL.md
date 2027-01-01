---
name: "cockroachbiceps-script-style"
description: "Use whenever writing or revising any Hindi/Hinglish video script for the CockroachBiceps channel, including Weekly News Roundup, explainers and single-topic episodes."
---

# CockroachBiceps Script Style Guide

Channel: CockroachBiceps — tagline "Samvaad se Samadhan Tak". Pan-India, Hindi-speaking audience. 20–30 min, anchor face-to-camera on mic, infographics/motion graphics, opinion-based but credible, podcast/educational-explainer feel (not plain news).

Style learned from studying a high-performing long-form Hindi news-analysis video. Learn the techniques; never copy anyone's lines.

## Hard formatting rules (always)
1. **Script language:** Hindi in Devanagari. Every English word and every name (people, organisations, cities, countries, things, English months) in **Roman script**. Only pure Hindi words stay in Devanagari.
   - Example: `12 November को Nvidia के CEO ने resign किया।`
2. **SFX/GFX cues** must be visually distinct and smaller/lighter than the spoken text so the anchor instantly knows what to read. Put each cue on its own line, in small italic grey style, e.g. `<sub><i>[GFX: Share price chart $186 → $125]</i></sub>` and `<sub><i>[SFX: whoosh]</i></sub>`. Spoken text stays normal size.
3. Mark source clips as `<sub><i>[CLIP: who, what, ~duration]</i></sub>` followed by a one-line Hindi summary the anchor speaks, so Hindi viewers don't get lost during English clips.

## CB-TWS 1.0: script और teleprompter का format (chairperson approved, 18 Dec 2026, हर script पर)
Every script (long video, Daily News, Reel/Short) is written for the ear, in the CB-TWS 1.0 format. Being understood matters more than hitting 3, 5 or 10 minutes.
- Markers (never spoken): `/` short pause, `//` medium pause, `///` long pause after a strong line, **bold** = stress this word, `[BREATH]`, `[SLOW]`, `[FAST]`, `[LOW]`, `[RISE]`, `[CAMERA]`, `[SMILE]` (never in tragic stories), `[NEUTRAL]`.
- Pause lengths (0.5/1/2 s) are only signals. The anchor pauses in their own flow; the editor keeps natural flow: a pause stays where it is marked, but its length may be shortened.
- Everyday Hindi/Hinglish. One sentence per breath (about 8–18 words); split long ones with `/`. Paragraphs of 2–3 sentences.
- Bold only facts, figures, names, questions and punchlines. Never bold someone else's allegation word (e.g. "हत्या"), so it does not read as the channel's verdict.
- Use markers only where they improve delivery; no mechanical pause after every sentence.
- Never change facts, names, dates, numbers or meaning to make reading easier.
- Default structure: Hook → Introduction → Background → Main discussion → Impact on ordinary people → Critical questions → Conclusion → Audience connection (comment question). Adapt to the topic.
- Final check: sounds natural aloud, no stumbling, short sentences, sensible pauses and breaths, right words stressed, markers clearly separate from spoken words.
- Full spec in the repo: `daily-news-reels/styles/CB-TWS-1.0.md`.

## Master structure (single-topic episode)
1. **Cold open (0:00–0:20) — असंभव → हुआ.** "अगर X date को कोई कहता कि ___, तो लोग ___ कहते। लेकिन Y date को ठीक यही हुआ।" Shock within 15 seconds.
2. **नियम बनाम अपवाद.** State the normal rule of the world, then show how this story broke it.
3. **Irony beat.** Describe a serious thing in deliberately understated words for sarcastic effect (one or two times, not constantly).
4. **Light humour / fourth-wall moment.** One quick gag (talking to editor, a filmy reference) in the first 2 minutes.
5. **गिने हुए सवाल (4–6).** "नंबर एक… नंबर दो…" — this is the roadmap; every question must be answered later in the video.
6. **Timeline recap.** Date-by-date backstory. If an earlier episode exists, point to it.
7. **Numbers block.** Every claim gets a number + source.
8. **Twist.** "लेकिन असली खेल यहाँ से शुरू होता है…"
9. **"ध्यान से सुनिएगा" moment.** One sharp analytical distinction the audience would otherwise miss (e.g. "सबूत नहीं मिला" ≠ "clean chit मिली").
10. **Motive की परतें.** Peel reasons one by one (money, power, fear, policy, personal interest).
11. **Facts vs अंदाज़ा.** Repeat a line like "इस पर कोई बहस नहीं है" for established facts; clearly label speculation.
12. **आगे क्या — calendar.** Upcoming dates/hearings/deadlines so the story continues.
13. **India angle (mandatory, early + detailed).** Introduce the India impact in the first 3 minutes as a promise, and give a full segment later: markets, jobs, prices, common man, policy.
14. **Samadhan segment (our USP).** "समाधान क्या हो सकता है?" — 2–4 concrete, realistic suggestions or what the viewer should watch out for. Competitors skip this; we never do.
15. **दोनों पक्ष.** Strongest argument of each side before the final verdict.
16. **Close + CTA + teaser.** One-line takeaway, comment question for viewers, next-episode teaser. Never end abruptly.

## Weekly News Roundup adaptation
Apply a mini version per news item (60–150 sec each):
- Hook line (असंभव/चौंकाने वाला angle) → what happened (dates, numbers, source) → "ध्यान से सुनिएगा" point → आम आदमी/India पर असर → one-line samadhan or what to watch.
- Open the episode with a cold open teasing the 2–3 biggest stories, then the numbered list of what's coming.
- Between items, use short punchy transition lines, not "अब अगली खबर".
- End with the week's biggest takeaway + viewer question + CTA.

## Writing techniques
- **Source every claim:** "Reuters के मुताबिक", "RBI data बताता है". Aim for a named source at least every 1–2 minutes. No unsourced numbers.
- **Desi idioms for any story,** including foreign news: proverbs, popular slogans, filmy/cricket references, everyday Indian situations, so it feels relatable. Write original ones; don't lift other creators' punchlines.
- **Rhythm:** a long explanation followed by one short punchy line. Use rule-of-three lines ("वही आदमी, वही कुर्सी, वही अंदाज़").
- **Talk to the viewer:** "सोचिए…", "आप ख़ुद तय कीजिए", "याद रखिए".
- **Open loops every 3–4 minutes:** "सबसे दिलचस्प हिस्सा अभी बाकी है", "इसका जवाब थोड़ी देर में".
- **Satire:** follow `cockroachbiceps-satire-writer` for level, targets and red lines (chairperson, 21 Dec 2026: always give the fully sharp draft; the chairperson tones it down). Criticise actions and decisions, never make personal attacks. No jokes on death, accidents or victims.
- **Balance:** the same fact standard for all political sides; the order of satire targets is in `cockroachbiceps-satire-writer`.

## पूरी ख़बर और शब्द दोहराना नहीं (chairperson, 22 Dec 2026, हर script)
- **नए दर्शक की नज़र:** मानकर लिखो कि दर्शक ख़बर पहली बार सुन रहा है। Hook और हर ख़बर की पहली line से साफ़ हो: कहाँ, किसके साथ, क्या हुआ, नतीजा क्या। ख़बर छोटी चलेगी, अधूरी नहीं।
- अधूरा quote अकेला मत छोड़ो ("खड़े नहीं हो सकते" → किसके सामने?); मुश्किल शब्द का मतलब उसी line में।
- **Source बताने का एक ही phrase दोबारा नहीं** ("के मुताबिक़" बार-बार नहीं): "…का बयान सामने आया है", "…का कहना है", "ख़बर ये भी है कि…", "सूत्र बताते हैं"। शब्द बदले, मतलब नहीं: आरोप आरोप ही रहे।
- नेताओं के नाम बिना "जी"। जो video अगले दिन जाएगी उसमें "आज" नहीं, तारीख़।

## Quality checks before delivering
- A viewer who has never heard the story understands it from the first line of each item; no attribution phrase repeats.
- Every numbered question from the opening is answered.
- Numbers consistent throughout (no 400 billion vs 4 billion slips); units and dates checked against sources.
- India angle appears early AND has its own segment; Samadhan segment present.
- Roman-script rule and small/light SFX/GFX cue styling applied everywhere.
- Ending has takeaway + CTA + teaser.
- Estimated length fits the length the chairperson asked for (≈ 130–150 Hindi words per minute spoken).
- CB-TWS 1.0 markers applied and the CB-TWS final check passed.
- The chairperson's instructions for a specific episode (e.g. no both-sides section) override this guide.