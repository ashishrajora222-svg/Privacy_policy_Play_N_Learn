"""Build a phone-friendly upload-kit page (HTML) from a daily scripts .md file.
Usage: python3 make_kit_page.py scripts.md out.html "Page title"
Reads each '# REEL n · Segment' block and pulls: YouTube title, description, tags, Instagram caption, Facebook caption,
pinned comment, upload slot (from the top table) and sources. Every field gets a Copy button.
"""
import sys, re, html, json

md = open(sys.argv[1], encoding="utf-8").read()
out = sys.argv[2]; page_title = sys.argv[3] if len(sys.argv) > 3 else "Upload Kit"

slots = {}
for line in md.splitlines():  # top table: | n | Reel | ... | Upload slot |  (slot = last cell)
    cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
    if len(cells) >= 3 and cells[0].isdigit():
        slots[cells[0]] = (cells[1], cells[-1])

blocks = re.split(r"^# REEL ", md, flags=re.M)[1:]
reels = []
for b in blocks:
    head = b.splitlines()[0]
    num = head.split("·")[0].strip()
    name = head.split("·", 1)[1].strip() if "·" in head else head
    def inline(label):
        m = re.search(r"\*\*" + label + r":\*\*\s*`([^`]+)`", b)
        return m.group(1).strip() if m else ""
    def block(label):
        m = re.search(r"\*\*" + label + r":\*\*\s*\n```\n(.*?)\n```", b, re.S)
        return m.group(1).strip() if m else ""
    hook = re.search(r"\*\*\[HOOK\]\*\*\n(.+?)\n", b)
    srcs = re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", b.split("**Sources:**")[-1]) if "**Sources:**" in b else []
    reels.append(dict(num=num, name=name, slot=slots.get(num, ("", ""))[1],
                      hook=hook.group(1).strip() if hook else "",
                      fields=[("YouTube title", inline("YouTube title")),
                              ("YouTube description", block("Description") or block("YouTube description")),
                              ("Tags", inline("Tags")),
                              ("Instagram caption", block("Instagram caption")),
                              ("Facebook caption", block("Facebook caption")),
                              ("Pinned comment", inline("Pinned comment"))],
                      sources=srcs))

def esc(s): return html.escape(s, quote=True)

cards = []
for r in reels:
    fields = []
    for i, (lab, val) in enumerate(r["fields"]):
        if not val: continue
        fid = f"f{r['num']}_{i}"
        fields.append(f'''<div class="field"><div class="fhead"><span class="flab">{esc(lab)}</span>
<button type="button" class="copy" data-target="{fid}">Copy</button></div>
<pre id="{fid}" class="val">{esc(val)}</pre></div>''')
    src = "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in r["sources"])
    cards.append(f'''<section class="reel" id="reel-{r['num']}">
<div class="rhead"><span class="rnum">Reel {esc(r['num'])}</span><h2>{esc(r['name'])}</h2>
{f'<span class="slot">Upload: {esc(r["slot"])}</span>' if r["slot"] else ''}</div>
{f'<p class="hook">{esc(r["hook"])}</p>' if r["hook"] else ''}
{''.join(fields)}
{f'<details><summary>Sources ({len(r["sources"])})</summary><ul>{src}</ul></details>' if src else ''}
</section>''')

nav = "".join(f'<a href="#reel-{r["num"]}">Reel {r["num"]}</a>' for r in reels)
page = f'''<title>{esc(page_title)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;600;800&display=swap">
<style>
/* Layout: one column of reel cards; each field has a Copy button. Newsroom red + yellow, like the Reels. */
:root{{--bg:#f7f2f0;--card:#fff;--fg:#1d1414;--muted:#6d5a57;--line:#e8dcd8;--accent:#c8141e;--hi:#ffd21f;--code:#faf6f4;
--font:"Mukta","Noto Sans Devanagari",system-ui,sans-serif}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--bg:#150c0c;--card:#211515;--fg:#f5ecea;--muted:#b9a4a0;--line:#3b2828;--accent:#ff4a52;--hi:#ffd21f;--code:#1a1010;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#150c0c;--card:#211515;--fg:#f5ecea;--muted:#b9a4a0;--line:#3b2828;--accent:#ff4a52;--hi:#ffd21f;--code:#1a1010;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font-family:var(--font);font-size:16px;line-height:1.5}}
.wrap{{max-width:760px;margin:0 auto;padding-block:16px 48px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:flex;flex-direction:column;gap:16px}}
h1{{font-size:1.5rem;font-weight:800;margin:0;text-wrap:balance}}
.nav{{display:flex;flex-wrap:wrap;gap:8px}}
.nav a{{background:var(--hi);color:#1d1414;font-weight:700;padding:4px 12px;border-radius:999px;text-decoration:none}}
.reel{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:12px;min-width:0}}
.rhead{{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px}}
.rnum{{background:var(--accent);color:#fff;font-weight:800;padding:2px 10px;border-radius:6px;font-size:.85rem}}
h2{{font-size:1.2rem;margin:0;font-weight:800}}
.slot{{color:var(--muted);font-size:.9rem}}
.hook{{margin:0;font-weight:600;border-left:4px solid var(--hi);padding-left:10px}}
.field{{display:flex;flex-direction:column;gap:6px;min-width:0}}
.fhead{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
.flab{{font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:700}}
.copy{{font:700 .95rem var(--font);background:var(--accent);color:#fff;border:0;border-radius:8px;padding:6px 16px;cursor:pointer;min-height:36px}}
.copy.done{{background:#1d8a3a}}
.copy:focus-visible,a:focus-visible{{outline:2px solid var(--hi);outline-offset:2px}}
pre.val{{margin:0;background:var(--code);border:1px solid var(--line);border-radius:8px;padding:10px;white-space:pre-wrap;word-break:break-word;font:inherit;font-size:.95rem;max-height:340px;overflow:auto}}
details summary{{cursor:pointer;color:var(--muted)}}
details a{{color:var(--accent);word-break:break-word}}
</style>
<div class="wrap">
<h1>{esc(page_title)}</h1>
<div class="nav">{nav}</div>
{''.join(cards)}
</div>
<script>
document.addEventListener('click',async e=>{{
  const b=e.target.closest('button.copy'); if(!b) return;
  const el=document.getElementById(b.dataset.target); const text=el.textContent;
  try{{ await navigator.clipboard.writeText(text); b.textContent='Copied ✓'; b.classList.add('done'); }}
  catch(err){{ const r=document.createRange(); r.selectNodeContents(el); const s=getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent='Selected, ab copy karein'; }}
  setTimeout(()=>{{b.textContent='Copy'; b.classList.remove('done');}},2000);
}});
</script>
'''
open(out, "w", encoding="utf-8").write(page)
print("reels:", len(reels), "fields:", sum(1 for r in reels for _, v in r["fields"] if v))
