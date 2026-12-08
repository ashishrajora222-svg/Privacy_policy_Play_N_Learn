"""Delimitation (UP) Reels, 9:16, cut from Final v3 (Sunday Show). Title on top, the episode picture in the middle,
big word-group captions below (Reels need captions), Shorts safe zone y 210-1390, end card.
python3 make_reels.py 1|2|3"""
import os, sys, json, difflib, subprocess as sp, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad"
sys.path.insert(0, S + "/raw_delim")
from align import norm
FINAL = S + "/final/Delimitation_UP_final_v3.mp4"; VOICE = S + "/raw_delim/rough_edit_v4.mp4"
W, H, FPS, END = 1080, 1920, 30, 3.0
YEL, RED, WHITE, INK = (255, 214, 10), (225, 20, 35), (255, 255, 255), (8, 10, 18)
KH = S + "/fonts/Khand.ttf"; INTER = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
LOGO = Image.open("/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/logo.png").convert("RGBA").resize((96, 96), Image.LANCZOS)
SCRIPT = json.load(open(S + "/raw_delim/script_sents.json"))
PJ = json.load(open(S + "/final/patch3.json")); IT = PJ["IF"] / 30; TA = PJ["TA"]
ST = {int(k): v for k, v in json.load(open(S + "/raw_delim/sent_times_v4.json"))["sent"].items()}

def to_v4(t):                                   # final-v3 time -> rough_edit_v4 time
    if t < IT: return t
    t -= 4.8
    return t - 1.5 if t >= TA + 1.5 else min(t, TA)

R = {
    "1": dict(a=0.0, b=46.10, sents=[0, 1, 2, 3, 4, 5], text={4: "1 December को Lok Sabha और 3 December को Rajya Sabha ने वो संविधान संशोधन पास किया, जिसके बाद UP की लोकसभा सीटें 80 से करीब 120।"}, tag="DELIMITATION · UP",
              title=[("अपना Voter ID निकालिए!", YEL), ("2029 तक बदल सकती है आपकी सीट", WHITE)],
              hi=["Voter", "ID", "2029", "लकीर", "80", "120", "403", "605", "घर"]),
    "2": dict(a=440.35, b=497.95, sents=[(63, 64), 65, 66, 67, 68, 69, 70, 71], extra="और Election Commission किसकी है?", extra_t=[51.85, 52.65, 53.0, 53.35, 53.75],
              tag="DELIMITATION · Assam का सबक", title=[("लकीर कौन खींचेगा?", YEL), ("Assam से एक सबक", WHITE)],
              hi=["Assam", "Election", "Commission", "126", "14", "19", "16", "8", "9", "Supreme", "Court", "gerrymandering", "कौन?", "किसकी"]),
    "3": dict(a=338.2, b=408.2, sents=[52, 53, 54, 55, 56, 57, 58, 59], tag="DELIMITATION · UP",
              title=[("\"UP बाँटना\" वाला बयान", YEL), ("दो दावे, एक तथ्य", WHITE)],
              hi=["Modi", "Akhilesh", "Article", "170", "500", "650", "605", "तथ्य", "आरोप", "X"]),
}

def F(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def runs(s):
    out = []
    for ch in s:
        if "ऀ" <= ch <= "ॿ": lat = False
        elif (ch.isascii() and ch.isalnum()) or ch in "→": lat = True
        else: lat = out[-1][1] if out else False
        if out and out[-1][1] == lat: out[-1][0] += ch
        else: out.append([ch, lat])
    return out
def fnt(n, lat): return F(INTER, int(n * 0.74)) if lat else F(KH, n)
_d = ImageDraw.Draw(Image.new("L", (1, 1)))
def tw(s, n): return sum(_d.textlength(t, font=fnt(n, l)) for t, l in runs(s))
def mtext(d, xy, s, n, fill, anchor="m", stroke=0):
    x = xy[0] - (tw(s, n) / 2 if anchor == "m" else 0)
    for t, l in runs(s):
        f = fnt(n, l); d.text((x, xy[1]), t, font=f, fill=fill, anchor="lm", stroke_width=stroke, stroke_fill=INK); x += d.textlength(t, font=f)

# ---------- caption timing: align the script words to whisper word times of the clean voice ----------
def whisper_words(a4, b4, ks=()):
    """whisper word times, transcribed sentence by sentence (each window cut at known sentence bounds, text as prompt)."""
    cf = S + f"/reels_delim/ww_{a4:.2f}_{b4:.2f}.json"
    if os.path.exists(cf): return json.load(open(cf))
    from faster_whisper import WhisperModel
    raw = sp.run(["ffmpeg", "-v", "error", "-ss", f"{a4:.3f}", "-t", f"{b4 - a4:.3f}", "-i", VOICE, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    y = np.frombuffer(raw, np.float32)
    m = WhisperModel("small", device="cpu", compute_type="int8"); out = []
    for n, k in enumerate(ks):
        kk = k if isinstance(k, tuple) else (k,)
        s0 = max(0.0, ST[kk[0]][0] - a4 - 0.25); s1 = min(b4 - a4, (ST[kk[-1]][1] - a4) + 0.25)
        if n == len(ks) - 1: s1 = b4 - a4
        seg = y[int(s0 * 16000):int(s1 * 16000)]
        if len(seg) < 3200: continue
        segs, _ = m.transcribe(np.concatenate([np.zeros(4000, np.float32), seg, np.zeros(4000, np.float32)]), language="hi",
                               word_timestamps=True, initial_prompt=" ".join(SCRIPT[x]["t"].replace("**", "") for x in kk))
        for s_ in segs:
            for w in s_.words: out.append((s0 + w.start - 0.25, s0 + w.end - 0.25, w.word.strip()))
    json.dump(out, open(cf, "w"), ensure_ascii=False); return out

NUMW = {"80": "अस्सी", "120": "एक सौ बीस", "403": "चार सौ तीन", "605": "छह सौ पाँच", "2029": "दो हज़ार उनतीस", "2023": "दो हज़ार तेईस",
        "126": "एक सौ छब्बीस", "14": "चौदह", "19": "उन्नीस", "16": "सोलह", "8": "आठ", "9": "नौ", "500": "पाँच सौ", "650": "छह सौ पचास",
        "170": "एक सौ सत्तर", "15": "पंद्रह", "3": "तीन", "1": "एक"}
def spelled(w):
    import re
    return re.sub(r"\d+", lambda m: " " + NUMW.get(m.group(0), m.group(0)) + " ", w)

def caption_groups(cfg):
    """per sentence: char-level alignment of the script (numbers spelled out) to whisper words heard inside that
    sentence's known window (sent_times_v4); unmatched words are interpolated inside the window."""
    a4, b4 = to_v4(cfg["a"]), to_v4(cfg["b"])
    ww = whisper_words(a4, b4, cfg["sents"])
    sw, tw_ = [], []
    ks = cfg["sents"]
    for n, k in enumerate(ks):
        kk = k if isinstance(k, tuple) else (k,)
        s0, s1 = max(0.0, ST[kk[0]][0] - a4), min(ST[kk[-1]][1] - a4, b4 - a4)
        words = " ".join(cfg.get("text", {}).get(x, SCRIPT[x]["t"]).replace("**", "") for x in kk).split()
        if n == len(ks) - 1 and cfg.get("extra"): words = words + cfg["extra"].split()
        sc, smap = "", []
        for i, w in enumerate(words):
            nn = norm(spelled(w)); sc += nn; smap += [i] * len(nn)
        cand = [w for w in ww if s0 - 0.6 <= w[0] <= s1 + 0.3]
        wc, tmap = "", []
        for st_, en_, w in cand:
            nn = norm(w); wc += nn; tmap += [st_ + (en_ - st_) * q / max(1, len(nn)) for q in range(len(nn))]
        t_of = [None] * len(words)
        for blk in difflib.SequenceMatcher(None, sc, wc, autojunk=False).get_matching_blocks():
            if blk.size < 2: continue
            for q in range(blk.size):
                wi = smap[blk.a + q]
                if t_of[wi] is None: t_of[wi] = tmap[blk.b + q]
        known = [(-1, s0)] + [(i, t) for i, t in enumerate(t_of) if t is not None] + [(len(words), s1 - 0.3)]
        # drop matches that go backwards
        mono = [known[0]]
        for kk in known[1:]:
            if kk[1] >= mono[-1][1]: mono.append(kk)
        for i in range(len(words)):
            if any(m[0] == i for m in mono): t = [m[1] for m in mono if m[0] == i][0]
            else:
                p = max([m for m in mono if m[0] < i], key=lambda m: m[0])
                q = min([m for m in mono if m[0] > i] or [(len(words), max(p[1] + 0.1, s1 - 0.3))], key=lambda m: m[0])
                t = p[1] + (q[1] - p[1]) * (i - p[0]) / (q[0] - p[0])
            sw.append(words[i]); tw_.append(t)
    if cfg.get("extra_t"):                                          # measured by ear/whisper on the clean voice
        n = len(cfg["extra_t"]); tw_[-n:] = cfg["extra_t"]
        for i in range(len(tw_) - n - 1, -1, -1): tw_[i] = min(tw_[i], tw_[i + 1] - 0.08)
    for i in range(1, len(tw_)): tw_[i] = max(tw_[i], tw_[i - 1] + 0.08)
    groups, cur = [], []
    for i, w in enumerate(sw):
        cur.append(i)
        if len(cur) >= 3 or w.endswith((",", "।", "?", ":", "!", ".")) or (len(cur) >= 2 and len("".join(sw[j] for j in cur)) > 16):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    out = [[tw_[g[0]], None, [sw[j] for j in g]] for g in groups]
    for k in range(len(out)):
        nxt = out[k + 1][0] if k + 1 < len(out) else b4 - a4
        out[k][1] = min(nxt, out[k][0] + 3.6)
    return out

def base(cfg):
    g = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array([14, 22, 44]) * (1 - g) + np.array([40, 12, 24]) * g).repeat(W, 1)
    img = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    m = Image.open(S + "/final/bg.png").convert("RGB").crop((0, 760, 1920, 1080)).resize((1080, 180))
    band = Image.new("RGBA", (1080, 180)); band.paste(m); img.alpha_composite(band, (0, H - 180))   # heritage strip, outside safe zone
    d = ImageDraw.Draw(img)
    n = 36; w = tw(cfg["tag"], n) + 40
    d.rounded_rectangle((W / 2 - w / 2, 222, W / 2 + w / 2, 272), 10, fill=RED); mtext(d, (W / 2, 247), cfg["tag"], n, WHITE)
    y = 330
    for s, col in cfg["title"]:
        n = 84
        while tw(s, n) > 960: n -= 2
        mtext(d, (W / 2, y), s, n, col, stroke=6); y += 96
    img.alpha_composite(LOGO, (W - 130, 205))
    return img

def render(k):
    cfg = R[k]; caps = caption_groups(cfg); dur = cfg["b"] - cfg["a"]; total = dur + END
    hi = set(cfg["hi"]); BG = base(cfg); VY = 500
    rd = sp.Popen(["ffmpeg", "-v", "error", "-ss", f"{cfg['a']:.3f}", "-t", f"{dur:.3f}", "-i", FINAL, "-vf", f"fps={FPS},scale=1080:608",
                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    out = S + f"/reels_delim/Reel{k}_parisiman.mp4"
    enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                    "-ss", f"{cfg['a']:.3f}", "-t", f"{dur:.3f}", "-i", FINAL,
                    "-filter_complex", f"[1:a]afade=t=in:d=0.1,afade=t=out:st={dur - 0.35:.2f}:d=0.35,apad=whole_dur={total:.2f}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], stdin=sp.PIPE)
    last = None; sz = 1080 * 608 * 3; CN = 112
    for f in range(int(total * FPS)):
        t = f / FPS; img = BG.copy()
        if t < dur:
            b = rd.stdout.read(sz)
            if len(b) == sz: last = Image.fromarray(np.frombuffer(b, np.uint8).reshape(608, 1080, 3)).convert("RGBA")
        if last is not None:
            fr = last if t < dur else Image.blend(last, Image.new("RGBA", last.size, (0, 0, 0, 255)), 0.65)
            img.alpha_composite(fr, (0, VY))
        d = ImageDraw.Draw(img)
        d.rectangle((0, VY - 6, W, VY - 1), fill=RED); d.rectangle((0, VY + 608, W * min(1, t / dur), VY + 615), fill=YEL)
        if t < dur:
            for a, b_, ws in caps:
                if a <= t < b_:
                    # pop-in scale on first 0.12 s
                    lines, cur = [], []
                    for w in ws:
                        if cur and tw(" ".join(cur + [w]), CN) > 960: lines.append(cur); cur = []
                        cur.append(w)
                    lines.append(cur)
                    y0 = 1225 - (len(lines) - 1) * 58
                    for li, ln in enumerate(lines[:2]):
                        x = W / 2 - tw(" ".join(ln), CN) / 2
                        for wi, w in enumerate(ln):
                            key = w.strip("?,।!:.\"…")
                            col = YEL if (key in hi or any(ch.isdigit() for ch in key)) else WHITE
                            mtext(d, (x, y0 + li * 116), w, CN, col, anchor="l", stroke=8)
                            x += tw(w + " ", CN)
                    break
        else:
            q = min(1, (t - dur) / 0.35)
            d.rounded_rectangle((90, 1140, 990, 1370), 26, fill=(12, 12, 18, int(240 * q)), outline=RED, width=5)
            mtext(d, (W / 2, 1210), "पूरी video देखें", 76, YEL, stroke=4)
            mtext(d, (W / 2, 1305), "Cockroach Biceps · YouTube", 52, WHITE)
        enc.stdin.write(img.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); rd.kill()
    json.dump(caps, open(S + f"/reels_delim/caps{k}.json", "w"), ensure_ascii=False, indent=0)
    print(k, "done", round(total, 1), out)

if __name__ == "__main__":
    render(sys.argv[1])
