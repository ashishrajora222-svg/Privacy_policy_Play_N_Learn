"""Upload kit (channel meaning): for every video and Reel, the best YouTube title + description + tags,
Facebook title + description + tags, Instagram caption + hashtags. Builds a phone-friendly page with Copy buttons
and a Markdown copy. Titles were picked by vidIQ title score (5 Dec 2026).
python3 uploadkit_uppsc.py out.html out.md"""
import sys, html

LINK = "[मेन वीडियो का YouTube link]"
CHAPTERS = """0:00 Intro
0:15 एक पन्ना, जिसने सब बदल दिया
1:23 नियम बनाम अपवाद
2:36 UP Roadways की बस से समझिए
3:34 Timeline: हफ़्ता जिसने UPPSC हिला दिया
4:53 सवाल 1: वजह क्या है?
5:24 5,640 और 938: आयोग का अपना आंकड़ा
6:05 Supreme Court: Saurav Yadav केस
6:24 SC छात्रों पर दोहरी चोट
7:38 सवाल 2: असर किस पर?
8:25 एक छात्र की (सांकेतिक) कहानी
9:41 4 Dec: High Court का ताज़ा आदेश
10:06 सवाल 3: क्या जजों में टकराव है?
11:29 Twist: 69,000 शिक्षक भर्ती
12:30 सवाल 4: आंदोलन कहाँ-कहाँ?
14:00 सवाल 5: आगे क्या?
14:45 आपके घर तक: ये मामला आपका क्यों है
15:14 समाधान क्या है?
16:08 दोनों पक्ष
16:52 निचोड़
17:17 आपकी राय: हाँ या ना?"""
SOURCES = """Bar and Bench (3 नतीजे रद्द): https://www.barandbench.com/news/litigation/allahabad-high-court-quashes-pcs-2024-final-result-pcs-2025-and-apo-2025-prelims-over-anomalies-in-reservation
LiveLaw (PCS-2024): https://www.livelaw.in/high-court/allahabad-high-court/allahabad-hc-quashes-uppsc-pcs-2024-result-revised-prelims-merit-list-fresh-mains-560624
LiveLaw (2020 memorandum): https://www.livelaw.in/high-court/allahabad-high-court/allahabad-high-court-strikes-down-office-memorandum-560182
LiveLaw (Supreme Court, Open cut-off): https://www.livelaw.in/supreme-court/reserved-category-candidates-scoring-above-open-cut-off-entitled-to-open-category-posts-supreme-court-516839
LiveLaw (CM Yogi का बयान): https://www.livelaw.in/news-updates/yogi-allahabad-hc-uppsc-exam-cancellation-recruitment-560844
LiveLaw (69,000 भर्ती): https://www.livelaw.in/amp/top-stories/supreme-court-stays-allahabad-hc-direction-to-up-govt-to-prepare-fresh-list-of-candidates-to-fill-69k-assistant-teachers-vacancies-269053
Deccan Herald (6 Dec, 8,79,234): https://www.deccanherald.com/india/uttar-pradesh/uppsc-protests-pcs-2026-prelims-to-be-conducted-as-scheduled-on-december-6-commission-reiterates-4238854
ThePrint (4 Dec आदेश): https://theprint.in/judiciary/hc-refuses-to-stay-6-dec-uppsc-pcs-prelims-says-results-will-depend-on-outcome-of-pending-appeals/3117593/"""
CREDITS = """धरने का वीडियो: Ravendra Kumar (X) · Outlook headline screenshot: Outlook · Lucknow bench चित्र: LiveLaw
Photo: Yogi Adityanath – GODL-India; Akhilesh Yadav – Prateek Dubey, CC BY 3.0; Supreme Court – Subhashish Panigrahi, CC BY-SA 4.0 (Wikimedia Commons)"""
NOTE = "यह वीडियो 5 December 2026 तक की अदालती और मीडिया रिपोर्टों पर आधारित है; आयोग की अपील अदालत में लंबित है. राजनीतिक दावे बोलने वालों के हैं, उनकी स्वतंत्र पुष्टि नहीं हुई. \"सांकेतिक\" लिखी तस्वीरें AI से बनी हैं."

ITEMS = [
 dict(key="main", name="मेन वीडियो · UPPSC खोजी रिपोर्ट (16:9, 17:36)", when="सुझाव: 7 Dec सुबह 8–9 बजे",
  score="vidIQ title score 71/100 (4 विकल्प बराबर; एकलव्य वाला title 54)",
  yt_title="UPPSC ने 5,640 मेधावी छात्रों को Open से बाहर क्यों रखा? | 3 नतीजे रद्द की पूरी पड़ताल",
  yt_desc=f"""7 दिन में Allahabad High Court ने UPPSC की 3 भर्तियों के नतीजे रद्द कर दिए: APO-2025 Prelims, PCS-2025 Prelims और PCS-2024 Final Result. वजह पेपर लीक नहीं, आरक्षण की गिनती का तरीका है. आयोग के अपने आंकड़े के मुताबिक PCS-2024 में 5,640 (Prelims) और 938 (Mains) आरक्षित वर्ग के ऐसे उम्मीदवार थे, जिनके नंबर आख़िरी चुने गए General उम्मीदवार के बराबर या ज़्यादा थे, फिर भी उन्हें Open list में नहीं गिना गया.

इस खोजी रिपोर्ट में: 2020 का memorandum, Supreme Court का Saurav Yadav फ़ैसला, SC छात्रों पर दोहरा असर, जजों में टकराव का सच, 69,000 शिक्षक भर्ती वाला pattern, Prayagraj का आंदोलन, आगे क्या, और समाधान.

⏱️ Chapters
{CHAPTERS}

{NOTE}

📚 स्रोत
{SOURCES}

🎥 Credits
{CREDITS}

Cockroach Biceps · संवाद से समाधान तक | Editor: Ashish Rajora
#UPPSC #UPPCS #AllahabadHighCourt""",
  yt_tags="uppsc, uppcs, uppsc result cancelled, uppcs 2024 result cancelled, pcs 2025 prelims cancelled, apo 2025 result, allahabad high court uppsc, uppsc reservation, open category reservation, merit vs reservation, saurav yadav case, uppsc latest news, uppsc news today, pcs 2026 prelims, uppsc protest prayagraj, 69000 shikshak bharti, up news, hindi explainer, cockroach biceps",
  yt_pin="क्या UPPSC और UP सरकार को इन छात्रों के प्रति जवाबदेही लेनी चाहिए? हाँ या ना, comment में बताइए 👇 (सभी स्रोत description में)",
  fb_title="UPPSC के 3 नतीजे रद्द: 5,640 मेधावी छात्र Open से बाहर क्यों? | पूरी पड़ताल",
  fb_desc=f"""7 दिन, 3 भर्तियाँ, 3 नतीजे रद्द. और 5,640 मेधावी छात्र, जिनके नंबर General के आख़िरी चुने गए उम्मीदवार के बराबर या ज़्यादा थे, फिर भी Open list से बाहर. ये आंकड़ा UPPSC का अपना है.

ये पेपर लीक का मामला नहीं, गिनती का है. 17 मिनट की इस खोजी रिपोर्ट में: 2020 का memorandum, Supreme Court का फ़ैसला, SC छात्रों पर दोहरा असर, जजों में टकराव का सच, Prayagraj का आंदोलन और समाधान.

आप क्या सोचते हैं: क्या UPPSC और UP सरकार को इन छात्रों के प्रति जवाबदेही लेनी चाहिए? हाँ या ना, comment में बताइए 👇

{NOTE}
Cockroach Biceps · संवाद से समाधान तक""",
  fb_tags="#UPPSC #UPPCS #PCS2024 #AllahabadHighCourt #Reservation #OpenCategory #UPNews #CockroachBiceps",
  ig_caption="""UPPSC: 7 दिन, 3 नतीजे रद्द 😳
5,640 मेधावी छात्र, नंबर General से ज़्यादा, फिर भी Open list से बाहर. ये आंकड़ा आयोग का अपना है.
पेपर लीक नहीं, गिनती का खेल. पूरी 17 मिनट की पड़ताल YouTube पर (link bio में) 👆
क्या UPPSC और UP सरकार को जवाबदेही लेनी चाहिए? हाँ या ना 👇""",
  ig_tags="#uppsc #uppcs #pcs2024 #uppscresult #allahabadhighcourt #reservation #opencategory #upnews #prayagraj #governmentjobs #hindinews #cockroachbiceps",
 ),
 dict(key="r_eklavya", name="Reel · एकलव्य (9:16, 0:44)", when="मेन वीडियो के 1–2 घंटे बाद",
  score="vidIQ title score 88/100 (पुराना विकल्प 79)",
  yt_title="UPPSC: क्या फिर एकलव्य से अंगूठा माँगा गया? #Shorts",
  yt_desc=f"""UPPSC के 3 नतीजे रद्द: गलती आयोग की, कीमत SC, ST, OBC छात्रों और उनके परिवारों की. 5,640 मेधावी छात्र Open list से बाहर क्यों रहे?

पूरी खोजी रिपोर्ट (17 मिनट): {LINK}
5 Dec 2026 तक की रिपोर्टों पर आधारित; आयोग की अपील अदालत में लंबित है.

#UPPSC #UPPCS #Shorts""",
  yt_tags="uppsc, uppcs, eklavya, dronacharya, uppsc result cancelled, reservation, open category, sc st obc students, allahabad high court, uppsc shorts, cockroach biceps",
  yt_pin=f"गलती आयोग की, कीमत छात्र क्यों चुकाएँ? हाँ या ना 👇 पूरी पड़ताल: {LINK}",
  fb_title="क्या फिर द्रोणाचार्य ने माँग लिया एकलव्य का अंगूठा? | UPPSC",
  fb_desc=f"""UPPSC के 3 नतीजे रद्द. गलती आयोग की, कीमत SC, ST, OBC छात्रों और उनके परिवारों की.
आपकी राय: हाँ या ना? comment में बताइए 👇
पूरी पड़ताल: {LINK}""",
  fb_tags="#UPPSC #UPPCS #Reservation #Eklavya #CockroachBiceps",
  ig_caption="""क्या फिर द्रोणाचार्य ने माँग लिया एकलव्य का अंगूठा? 🤔
UPPSC: गलती आयोग की, कीमत छात्रों की.
हाँ या ना, comment में बताइए 👇 | पूरी पड़ताल YouTube पर (link bio में)""",
  ig_tags="#uppsc #uppcs #eklavya #reservation #sc #obc #upnews #hindinews #reelsindia #cockroachbiceps",
 ),
 dict(key="r_5640", name="Reel · 5,640 (9:16, 0:48)", when="उसी दिन शाम",
  score="vidIQ title score 79/100 (विकल्प \"मेरिट पास, गिनती फ़ेल\" 72)",
  yt_title="UPPSC: 5,640 मेधावी छात्र, फिर भी Open से बाहर! #Shorts",
  yt_desc=f"""आयोग ने ख़ुद अदालत को बताया: PCS-2024 में Prelims के 5,640 और Mains के 938 आरक्षित वर्ग के उम्मीदवारों के नंबर आख़िरी चुने गए General उम्मीदवार के बराबर या ज़्यादा थे, फिर भी उन्हें Open list में नहीं गिना गया.

पूरी खोजी रिपोर्ट: {LINK}
स्रोत: Bar and Bench, LiveLaw (5 Dec 2026 तक)

#UPPSC #UPPCS #Shorts""",
  yt_tags="uppsc, uppcs 2024, 5640, uppsc result cancelled, open category, merit, reservation, allahabad high court, uppsc shorts, cockroach biceps",
  yt_pin=f"आपके हिसाब से ये आरक्षण बनाम मेरिट है, या मेरिट से भेदभाव? 👇 पूरी पड़ताल: {LINK}",
  fb_title="UPPSC: 5,640 मेधावी छात्र, फिर भी Open से बाहर!",
  fb_desc=f"""नंबर General से ज़्यादा, फिर भी Open list से बाहर. ये आंकड़ा UPPSC का अपना है (PCS-2024).
ये आरक्षण बनाम मेरिट नहीं, मेरिट से भेदभाव का मामला है.
पूरी पड़ताल: {LINK}""",
  fb_tags="#UPPSC #UPPCS #PCS2024 #Reservation #CockroachBiceps",
  ig_caption="""5,640 मेधावी छात्र 😳 नंबर General से ज़्यादा, फिर भी Open list से बाहर.
ये आंकड़ा UPPSC का अपना है.
आरक्षण बनाम मेरिट, या मेरिट से भेदभाव? comment में बताइए 👇 | पूरी पड़ताल YouTube पर (link bio में)""",
  ig_tags="#uppsc #uppcs #pcs2024 #reservation #merit #opencategory #upnews #hindinews #reelsindia #cockroachbiceps",
 ),
 dict(key="r_bus", name="Reel · UP Roadways की बस (9:16, 0:59)", when="अगले दिन",
  score="vidIQ title score 81/100 (पुराना विकल्प 79)",
  yt_title="आरक्षण को बस से समझिए: UPPSC ने गलती कहाँ की? #Shorts",
  yt_desc=f"""50 सीटों वाली बस, 10 सीटें महिलाओं के लिए आरक्षित. आगे की सीटें खाली, फिर भी conductor कहे "मैडम, आपकी सीट पीछे है". UPPSC के आरक्षण विवाद को एक मिसाल से समझिए: आरक्षण कम से कम की गारंटी है, ज़्यादा से ज़्यादा की हद नहीं.

पूरी खोजी रिपोर्ट: {LINK}

#UPPSC #Reservation #Shorts""",
  yt_tags="uppsc, uppcs, reservation explained, open category explained, merit, up roadways, uppsc result cancelled, uppsc shorts, cockroach biceps",
  yt_pin=f"आपने आरक्षण को ऐसे पहले कभी समझा था? 👇 पूरी पड़ताल: {LINK}",
  fb_title="आरक्षण को बस से समझिए: UPPSC ने गलती कहाँ की?",
  fb_desc=f"""आगे की सीटें खाली, फिर भी "मैडम, आपकी सीट पीछे है" 🚌
आरक्षण कम से कम की गारंटी है, ज़्यादा से ज़्यादा की हद नहीं. UPPSC विवाद एक मिसाल में.
पूरी पड़ताल: {LINK}""",
  fb_tags="#UPPSC #Reservation #OpenCategory #UPRoadways #CockroachBiceps",
  ig_caption="""आरक्षण को बस से समझिए 🚌
आगे की सीटें खाली, फिर भी "मैडम, आपकी सीट पीछे है".
आरक्षण कम से कम की गारंटी है, ज़्यादा से ज़्यादा की हद नहीं. Share करें उनके साथ जिन्हें ये समझाना है 👇
पूरी पड़ताल YouTube पर (link bio में)""",
  ig_tags="#uppsc #reservation #reservationexplained #opencategory #uproadways #upnews #hindinews #reelsindia #explained #cockroachbiceps",
 ),
]

FIELDS = [("YouTube", [("Title", "yt_title"), ("Description", "yt_desc"), ("Tags", "yt_tags"), ("Pinned comment", "yt_pin")]),
          ("Facebook", [("Title", "fb_title"), ("Description", "fb_desc"), ("Tags (hashtags)", "fb_tags")]),
          ("Instagram", [("Caption", "ig_caption"), ("Hashtags", "ig_tags")])]

def page():
    css = """:root{--bg:#f7f2f0;--card:#fff;--fg:#1d1414;--muted:#6d5a57;--line:#e8dcd8;--accent:#c8141e;--hi:#ffd21f;--code:#faf6f4;--yt:#e00;--fb:#1877f2;--ig:#c13584;--font:"Mukta","Noto Sans Devanagari",system-ui,sans-serif}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#150c0c;--card:#211515;--fg:#f5ecea;--muted:#b9a4a0;--line:#3b2828;--accent:#ff4a52;--code:#1a1010;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#150c0c;--card:#211515;--fg:#f5ecea;--muted:#b9a4a0;--line:#3b2828;--accent:#ff4a52;--code:#1a1010;color-scheme:dark}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--font);font-size:16px;line-height:1.5}
.wrap{max-width:760px;margin:0 auto;padding:16px max(16px,env(safe-area-inset-left,0px)) 48px;display:flex;flex-direction:column;gap:16px}
h1{font-size:1.5rem;font-weight:800;margin:0}.sub{color:var(--muted);margin:0}
.nav{display:flex;flex-wrap:wrap;gap:8px}.nav a{background:var(--hi);color:#1d1414;font-weight:700;padding:4px 12px;border-radius:999px;text-decoration:none}
.item{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:12px;min-width:0}
h2{font-size:1.2rem;margin:0;font-weight:800}.meta{color:var(--muted);font-size:.9rem;margin:0}
.plat{border-top:3px solid var(--c);padding-top:8px;display:flex;flex-direction:column;gap:10px}
.plat h3{margin:0;font-size:1rem;color:var(--c);font-weight:800}
.field{display:flex;flex-direction:column;gap:6px;min-width:0}.fhead{display:flex;justify-content:space-between;align-items:center;gap:8px}
.flab{font-size:.8rem;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);font-weight:700}
.copy{font:700 .95rem var(--font);background:var(--accent);color:#fff;border:0;border-radius:8px;padding:6px 16px;cursor:pointer;min-height:36px}.copy.done{background:#1d8a3a}
.copy:focus-visible,a:focus-visible{outline:2px solid var(--hi);outline-offset:2px}
pre{margin:0;background:var(--code);border:1px solid var(--line);border-radius:8px;padding:10px;white-space:pre-wrap;word-break:break-word;font:inherit;font-size:.95rem;max-height:320px;overflow:auto}
.cnt{color:var(--muted);font-size:.8rem}"""
    col = {"YouTube": "var(--yt)", "Facebook": "var(--fb)", "Instagram": "var(--ig)"}
    out = [f'<title>Upload Kit · UPPSC खोजी रिपोर्ट</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;600;800&display=swap"><style>{css}</style><div class="wrap">',
           '<h1>Upload Kit · UPPSC खोजी रिपोर्ट</h1>',
           f'<p class="sub">हर वीडियो और Reel के लिए YouTube, Facebook और Instagram का best title, description और tags. Titles vidIQ score से चुने गए (5 Dec 2026). <b>{html.escape(LINK)}</b> वाली जगह मेन वीडियो upload होने के बाद भरें.</p>',
           '<div class="nav">' + "".join(f'<a href="#{it["key"]}">{html.escape(it["name"].split(" (")[0])}</a>' for it in ITEMS) + "</div>"]
    n = 0
    for it in ITEMS:
        out.append(f'<section class="item" id="{it["key"]}"><h2>{html.escape(it["name"])}</h2><p class="meta">Upload: {html.escape(it["when"])} · {html.escape(it["score"])}</p>')
        for plat, fs in FIELDS:
            out.append(f'<div class="plat" style="--c:{col[plat]}"><h3>{plat}</h3>')
            for lab, k in fs:
                n += 1; v = it[k]
                out.append(f'<div class="field"><div class="fhead"><span class="flab">{lab} <span class="cnt">({len(v)})</span></span><button type="button" class="copy" data-t="v{n}">Copy</button></div><pre id="v{n}">{html.escape(v)}</pre></div>')
            out.append("</div>")
        out.append("</section>")
    out.append("""</div><script>document.addEventListener('click',async e=>{const b=e.target.closest('button.copy');if(!b)return;const el=document.getElementById(b.dataset.t);
try{await navigator.clipboard.writeText(el.textContent);b.textContent='Copied ✓';b.classList.add('done')}catch(_){const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected'}
setTimeout(()=>{b.textContent='Copy';b.classList.remove('done')},2000)});</script>""")
    return "\n".join(out)

def markdown():
    out = ["# Upload Kit · UPPSC खोजी रिपोर्ट", "", "हर वीडियो और Reel के लिए YouTube, Facebook और Instagram का best title, description और tags. Titles vidIQ score से चुने गए (5 Dec 2026).", ""]
    for it in ITEMS:
        out += [f"## {it['name']}", f"Upload: {it['when']} · {it['score']}", ""]
        for plat, fs in FIELDS:
            out.append(f"### {plat}")
            for lab, k in fs:
                out += [f"**{lab}:**", "```", it[k], "```", ""]
    return "\n".join(out)

if __name__ == "__main__":
    open(sys.argv[1], "w", encoding="utf-8").write(page())
    open(sys.argv[2], "w", encoding="utf-8").write(markdown())
    for it in ITEMS:
        print(it["key"], "yt_title", len(it["yt_title"]), "yt_desc", len(it["yt_desc"]), "yt_tags", len(it["yt_tags"]), "fb_title", len(it["fb_title"]), "ig", len(it["ig_caption"]) + len(it["ig_tags"]))
