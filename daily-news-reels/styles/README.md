# Video Style Library (वीडियो फ़ॉर्मेट लाइब्रेरी)

Chairperson जब भी पूछें "हमारे पास कौन-कौन से style हैं?", तो यही सूची दिखानी है।
Video बनाते समय chairperson सिर्फ़ style का नाम बोलेंगे (जैसे "Sunday Show में बनाओ"), और उस style की spec file पूरी follow करनी है।

## नामकरण का नियम (naming convention)
- **बोलने वाला नाम:** छोटा और याद रहने वाला, जैसे "Sunday Show"। यही नाम chairperson बोलेंगे।
- **Style ID:** `CB-STY-<दो अंकों का नंबर>`, क्रम से (01, 02, …)। एक बार दिया गया ID कभी बदलेगा या दोबारा इस्तेमाल नहीं होगा।
- **फ़ाइल:** `styles/CB-STY-<नंबर>_<नाम-छोटे-अक्षरों-में-hyphen>.md`, जैसे `CB-STY-01_sunday-show.md`
- **Version:** style में बदलाव हो तो spec के ऊपर `v1.1`, `v2` लिखें और "बदलाव" में तारीख़ के साथ जोड़ें। पुराना version हटाना नहीं है।
- **Format type tag:** हर style के साथ एक tag रहेगा: `LONG-16x9` (लंबी YouTube video), `SHORT-9x16` (Reel/Short), `PODCAST`, `REEL-SATIRE` वगैरह।
- **नया style कब बने:** जब chairperson किसी नए format को मंज़ूरी दें और नाम दें। Draft style पर `status: trial` लिखें; मंज़ूरी मिलने पर `status: approved`।
- Style का नाम सिर्फ़ हमारी अंदरूनी पहचान है। Screen पर, title में या thumbnail में कभी नहीं लिखना है।

## Styles

| ID | नाम | Type | Status | पहला episode | Spec |
|---|---|---|---|---|---|
| CB-STY-01 | **Sunday Show** | LONG-16x9 | approved (8 Dec 2026) | परिसीमन (UP), Final v3 | [CB-STY-01_sunday-show.md](CB-STY-01_sunday-show.md) |
| CB-STY-02 | **देशभक्त.1** (खोजी explainer) | LONG-16x9 | draft, chairperson review (18 Dec 2026) | Chinakuri mine blast (script) | [CB-STY-02_deshbhakt1.md](CB-STY-02_deshbhakt1.md) |

**सभी styles पर लागू:** हर script और teleprompter [CB-TWS 1.0](CB-TWS-1.0.md) format में (approved 18 Dec 2026)।
