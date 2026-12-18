---
name: "cockroachbiceps-teleprompter"
description: "Use when the user wants a CockroachBiceps script on a teleprompter: builds a full-screen auto-scrolling teleprompter page from the anchor's spoken text, with CB-TWS 1.0 delivery markers and without SFX/GFX cues."
---

# CockroachBiceps Teleprompter

Turns any CockroachBiceps script (Weekly News Roundup, explainer, single-topic episode) into a teleprompter page the anchor reads from while shooting. The page is published as an artifact so it opens on any laptop, tablet or phone.

## 1. Pick the script
- Default: the latest script Doc for the episode the user is talking about (usually the newest draft made in this chat).
- If there are two or more candidate scripts (for example the original script, an anchor-only Doc and a new style draft) and the user has not said which one, ask one short question with the options, recommended option first.
- Never change the source Doc. The teleprompter is a separate artifact.

## 2. Extract the spoken text only
Read the Doc with the Claude Docs tools (read with kind "view"). Keep:
- Each `##` segment heading as a section label (shorten it: drop the timecode, e.g. "खबर 3 — Bisleri पर मुकदमा").
- Every normal paragraph the anchor speaks, word for word, in order.
- **Bold** emphasis (it shows in yellow on the prompter).

Drop:
- Title, byline, "कैसे पढ़ें" note.
- Every blockquote: SFX / GFX / CLIP cues, editor notes.
- Horizontal rules, sources, cue-sheet, YouTube package, reels.

Keep the channel's script rules as they are in the Doc: Roman script for English words and names, Devanagari for Hindi, and every CB-TWS 1.0 marker (`/ // ///`, **bold**, `[BREATH] [SLOW] [FAST] [LOW] [RISE] [CAMERA] [SMILE] [NEUTRAL]`) exactly where it is. If the script has no CB-TWS markers, tell the chairperson and offer to add them (the script-style skill) before building. Do not rewrite or "improve" any line. If a line looks wrong, mention it in chat instead of changing it.

## 3. Build the page
Write `teleprompter/index.html` in the working folder from the template below. Put the script into the `S` array as `["Section label", ["paragraph 1", "paragraph 2", …]]`, with `**…**` for bold. Escape `"` inside strings. Then syntax-check the script part with `node --check` before publishing.

Features the page must keep:
- CB-TWS display: `/` blue, `//` orange, `///` red; **bold** yellow and underlined; voice/camera markers as small coloured tags; a "निशान" button hides all markers for a clean read; a small legend at top-left (hidden while playing).
- Black screen, large white text (Mukta font, works for Devanagari and Roman), yellow emphasis.
- A yellow reading band at about 38% from the top: the line inside the band is the one to speak.
- Smooth auto-scroll; speed scales with font size.
- Controls: Space or click = play/pause; ↑/↓ = speed 1–15; ←/→ = previous/next segment; +/− = font size; M = mirror (for glass teleprompters); Home = top; dropdown to jump to any segment; Full screen button; ⟲ back to top.
- The control bar hides 2.5 s after the mouse stops while playing.
- Top progress bar plus "% · बाक़ी ≈ m:ss" estimate.
- Speed, font size and mirror remembered in localStorage (wrapped in try/catch).
- Phone layout: smaller default font (34px), bar wraps.

### Template
```html
<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Teleprompter – EPISODE TITLE</title>
<meta name="claude:search" content="A full-screen auto-scrolling teleprompter for a Hindi news explainer script. Large white text on black with a yellow reading band, play/pause, speed, font size, mirror mode and section jump controls. Also called a prompter or autocue.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;600;800&display=swap">
<style>
:root{color-scheme:dark;--bg:#0b0b0c;--ink:#f6f4ee;--dim:#8d8a82;--acc:#ffd84a;--bar:#18181b;--fs:56px;--w:900px}
*{box-sizing:border-box;min-width:0}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.5 Mukta,"Noto Sans Devanagari",system-ui,sans-serif;overflow:hidden}
#stage{position:fixed;inset:0;overflow-y:auto;scrollbar-width:none;cursor:pointer}
#stage::-webkit-scrollbar{display:none}
#text{max-width:var(--w);margin:0 auto;padding:45vh max(5vw,20px) 80vh;font-size:var(--fs);line-height:1.45;font-weight:600;transition:transform .2s}
body.mirror #text{transform:scaleX(-1)}
#text h2{font-size:.42em;font-weight:800;color:var(--acc);margin:1.6em 0 .6em;line-height:1.2}
#text h2:first-child{margin-top:0}
#text p{margin:0 0 .75em}
#text b{color:var(--acc);font-weight:800;text-decoration:underline;text-decoration-thickness:.06em;text-underline-offset:.18em}
#text .p{font-style:normal;font-weight:800;margin:0 .12em}
#text .p1{color:#7fb2ff}#text .p2{color:#ff9f43}#text .p3{color:#ff5a5a}
#text .cue{display:inline-block;vertical-align:.35em;font:800 .34em/1 system-ui,sans-serif;letter-spacing:.06em;padding:.3em .5em;border-radius:.4em;margin-right:.35em;color:#111;background:#bbb}
.c-CAMERA{background:#3ee0d0!important}.c-SLOW{background:#7fb2ff!important}.c-FAST{background:#ffb86b!important}.c-LOW{background:#c39bff!important}.c-RISE{background:#ff6b6b!important}.c-SMILE{background:#7ee081!important}.c-NEUTRAL{background:#cfcac0!important}.c-BREATH{background:#5ad1ff!important}
body.nocue #text .cue,body.nocue #text .p{display:none}
#legend{position:fixed;top:34px;left:14px;font:600 12px/1.7 system-ui,sans-serif;color:var(--dim);pointer-events:none;max-width:60vw}
#legend .cue{font-size:11px;vertical-align:0;padding:2px 6px}
#legend .p{font-style:normal;font-weight:800}
body.playing #legend{display:none}
@media(max-width:600px){#legend{display:none}}

#text .end{text-align:center;color:var(--dim);font-size:.5em}
#band{position:fixed;left:0;right:0;top:38%;height:calc(var(--fs) * 1.6);transform:translateY(-35%);pointer-events:none;background:linear-gradient(90deg,rgba(255,216,74,.13),rgba(255,216,74,.06) 50%,rgba(255,216,74,.13));border-top:1px solid rgba(255,216,74,.35);border-bottom:1px solid rgba(255,216,74,.35)}
#band::before,#band::after{content:"";position:absolute;top:50%;width:0;height:0;border:14px solid transparent;transform:translateY(-50%)}
#band::before{left:6px;border-left-color:var(--acc)}
#band::after{right:6px;border-right-color:var(--acc)}
.fade{position:fixed;left:0;right:0;height:18vh;pointer-events:none}
.fade.t{top:0;background:linear-gradient(var(--bg),transparent)}
.fade.b{bottom:0;background:linear-gradient(transparent,var(--bg))}
#bar{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;background:var(--bar);border:1px solid #2a2a2e;border-radius:14px;padding:10px;max-width:calc(100vw - 24px);transition:opacity .4s}
body.playing.idle #bar{opacity:0;pointer-events:none}
button,select{font:600 16px Mukta,system-ui,sans-serif;color:var(--ink);background:#26262b;border:1px solid #34343a;border-radius:10px;min-height:44px;padding:0 14px;cursor:pointer}
button:focus-visible,select:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
button.on{background:var(--acc);color:#111;border-color:var(--acc)}
#play{min-width:110px;background:var(--acc);color:#111;border-color:var(--acc)}
.grp{display:flex;align-items:center;gap:6px}
.lbl{font-size:14px;color:var(--dim);white-space:nowrap}
.val{min-width:44px;text-align:center;font-variant-numeric:tabular-nums}
select{max-width:260px}
#prog{position:fixed;top:0;left:0;height:3px;background:var(--acc);width:0}
#time{position:fixed;top:10px;right:14px;font-size:14px;color:var(--dim);font-variant-numeric:tabular-nums;pointer-events:none}
#help{position:fixed;top:10px;left:14px;font-size:13px;color:var(--dim);pointer-events:none}
body.playing #help{display:none}
@media(max-width:600px){:root{--fs:34px}#help{display:none}select{max-width:150px}button{padding:0 10px}}
@media(prefers-reduced-motion:reduce){#bar,#text{transition:none}}
</style>
</head>
<body>
<div id="prog"></div>
<div id="help">Space: चलाएँ/रोकें · ↑↓ speed · ←→ पिछली/अगली खबर · +/− font · M mirror</div>
<div id="time"></div>
<div id="legend"><span class="p p1" style="color:#7fb2ff">/</span> 0.5s · <span class="p p2" style="color:#ff9f43">//</span> 1s · <span class="p p3" style="color:#ff5a5a">///</span> 2s · <b style="color:var(--acc)">bold</b> = ज़ोर · निशान बोलने नहीं हैं</div>
<div id="stage"><div id="text"></div></div>
<div class="fade t"></div><div class="fade b"></div>
<div id="band"></div>
<div id="bar">
  <button id="play" type="button">▶ शुरू</button>
  <button id="top" type="button" title="शुरू से">⟲</button>
  <div class="grp"><span class="lbl">Speed</span><button id="sDown" type="button">−</button><span id="sVal" class="val">3</span><button id="sUp" type="button">+</button></div>
  <div class="grp"><span class="lbl">Font</span><button id="fDown" type="button">A−</button><button id="fUp" type="button">A+</button></div>
  <select id="jump" aria-label="Section पर जाएँ"></select>
  <button id="cue" type="button" class="on" title="निशान दिखाएँ/छुपाएँ">निशान</button>
  <button id="mir" type="button" title="Glass teleprompter के लिए">Mirror</button>
  <button id="fs" type="button">Full screen</button>
</div>
<script>
{
const S=[
["Section label",["[CAMERA] [SLOW] **पहली लाइन।** // दूसरी लाइन / तीसरी लाइन। ///"]]
];
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const fmt=t=>esc(t).replace(/\/\/\/|\/\/|\//g,m=>`<i class="p p${m.length}">${m}</i>`).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\[(CAMERA|SLOW|FAST|LOW|RISE|SMILE|NEUTRAL|BREATH)\]/g,(m,k)=>`<span class="cue c-${k}">${k}</span>`);
const text=document.getElementById('text'),stage=document.getElementById('stage');
text.innerHTML=S.map((s,i)=>`<h2 id="s${i}">${esc(s[0])}</h2>`+s[1].map(p=>`<p>${fmt(p)}</p>`).join('')).join('')+'<p class="end">— समाप्त —</p>';
const jump=document.getElementById('jump');
jump.innerHTML=S.map((s,i)=>`<option value="${i}">${esc(s[0])}</option>`).join('');
let st={speed:3,fs:innerWidth<600?34:56,mirror:false};
try{Object.assign(st,JSON.parse(localStorage.getItem('tp-set')||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem('tp-set',JSON.stringify(st))}catch(e){}};
const sVal=document.getElementById('sVal'),mir=document.getElementById('mir'),playB=document.getElementById('play');
const apply=()=>{document.documentElement.style.setProperty('--fs',st.fs+'px');sVal.textContent=st.speed;document.body.classList.toggle('mirror',st.mirror);mir.classList.toggle('on',st.mirror);save()};
apply();
let playing=false,last=0,acc=0;
const pxPerSec=()=>st.speed*st.fs*0.22;
function tick(t){if(!playing)return;if(last){acc+=pxPerSec()*(t-last)/1000;const w=Math.floor(acc);if(w){stage.scrollTop+=w;acc-=w}}last=t;if(stage.scrollTop+stage.clientHeight>=stage.scrollHeight-2){setPlay(false)}else requestAnimationFrame(tick)}
function setPlay(p){playing=p;last=0;acc=0;document.body.classList.toggle('playing',p);playB.textContent=p?'❚❚ रोकें':'▶ चलाएँ';if(p)requestAnimationFrame(tick);nudge()}
playB.onclick=e=>{e.stopPropagation();setPlay(!playing)};
stage.onclick=()=>setPlay(!playing);
document.getElementById('top').onclick=()=>{stage.scrollTop=0;setPlay(false)};
const sp=d=>{st.speed=Math.max(1,Math.min(15,st.speed+d));apply()};
const fz=d=>{const y=stage.scrollTop/stage.scrollHeight;st.fs=Math.max(24,Math.min(110,st.fs+d));apply();stage.scrollTop=y*stage.scrollHeight};
document.getElementById('sUp').onclick=()=>sp(1);document.getElementById('sDown').onclick=()=>sp(-1);
document.getElementById('fUp').onclick=()=>fz(6);document.getElementById('fDown').onclick=()=>fz(-6);
document.getElementById('cue').onclick=e=>{const b=e.currentTarget;b.classList.toggle('on');document.body.classList.toggle('nocue',!b.classList.contains('on'))};
mir.onclick=()=>{st.mirror=!st.mirror;apply()};
document.getElementById('fs').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch(e){}};
const go=i=>{i=Math.max(0,Math.min(S.length-1,i));const h=document.getElementById('s'+i);stage.scrollTop=h.offsetTop-stage.clientHeight*0.38;jump.value=i};
jump.onchange=()=>go(+jump.value);
const cur=()=>{const line=stage.scrollTop+stage.clientHeight*0.38;let c=0;S.forEach((s,i)=>{if(document.getElementById('s'+i).offsetTop<=line+5)c=i});return c};
addEventListener('keydown',e=>{if(e.target.tagName==='SELECT')return;const k=e.key;
  if(k===' '){e.preventDefault();setPlay(!playing)}
  else if(k==='ArrowUp'){e.preventDefault();sp(1)}
  else if(k==='ArrowDown'){e.preventDefault();sp(-1)}
  else if(k==='ArrowRight'){e.preventDefault();go(cur()+1)}
  else if(k==='ArrowLeft'){e.preventDefault();go(cur()-1)}
  else if(k==='+'||k==='='){fz(6)}else if(k==='-'){fz(-6)}
  else if(k==='m'||k==='M'){st.mirror=!st.mirror;apply()}
  else if(k==='Home'){stage.scrollTop=0}});
const prog=document.getElementById('prog'),time=document.getElementById('time');
const mmss=s=>{s=Math.max(0,Math.round(s));return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
stage.addEventListener('scroll',()=>{const max=stage.scrollHeight-stage.clientHeight;const f=max>0?stage.scrollTop/max:0;prog.style.width=(f*100)+'%';const left=(max-stage.scrollTop)/pxPerSec();time.textContent=`${Math.round(f*100)}% · बाक़ी ≈ ${mmss(left)}`;if(!playing)jump.value=cur()});
stage.dispatchEvent(new Event('scroll'));
let idleT;function nudge(){document.body.classList.remove('idle');clearTimeout(idleT);if(playing)idleT=setTimeout(()=>document.body.classList.add('idle'),2500)}
addEventListener('mousemove',nudge);addEventListener('touchstart',nudge,{passive:true});
}
</script>
</body>
</html>
```

## 4. Publish
- New teleprompter: publish `teleprompter/index.html` as an artifact (publish_files) with title "Teleprompter – <episode title>" and icon "script".
- Script changed later: rebuild the `S` array from the updated Doc and republish to the SAME artifact (slug + base_version), so the link stays the same.
- One teleprompter per episode.

## 5. Hand-off (in Hindi, short)
- Link to the teleprompter.
- Controls in one short list (Space, ↑↓, ←→, +/−, M, dropdown, Full screen).
- Remind: markers are not spoken, pause seconds are only signals; the "निशान" button hides them.
- Remind: the yellow band is the reading line; the page does not update by itself when the Doc changes; tell Claude to republish.
- Suggest one quick test run to set speed and font before shooting.