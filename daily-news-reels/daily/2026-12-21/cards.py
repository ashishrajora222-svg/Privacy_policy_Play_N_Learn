"""21 Dec Daily News: GFX cards for the 9:16 reel (1080x660 each, transparent corners)."""
import os
from PIL import Image, ImageDraw, ImageFont
OUT = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily21/cards/"
F = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/episode_chinakuri/fonts/"
KH, MU = F + "Khand.ttf", F + "Mukta.ttf"
INT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
YEL, WHITE, RED, INK, BLUE = (255, 210, 31), (255, 255, 255), (230, 30, 45), (12, 16, 30), (120, 170, 255)
W, H = 1020, 640
def fnt(p, n): return ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def base(eyebrow=None, title=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W, H), 28, fill=(12, 16, 30, 245), outline=(255, 255, 255, 50), width=2)
    d.rounded_rectangle((0, 0, 14, H), 7, fill=RED)
    y = 60
    if eyebrow: d.text((50, y), eyebrow, font=fnt(MU, 34), fill=(160, 168, 195), anchor="lm"); y += 70
    if title:
        f = fnt(KH, 80)
        while d.textlength(title, font=f) > W - 100: f = fnt(KH, f.size - 4)
        d.text((50, y + 10), title, font=f, fill=YEL, anchor="lm"); d.rectangle((52, y + 60, 230, y + 66), fill=RED); y += 110
    return im, d, y
def c(d, y, s, n, col, font=KH, x=W / 2, a="mm"):
    f = fnt(font, n)
    while d.textlength(s, font=f) > W - 90 and n > 30: n -= 4; f = fnt(font, n)
    d.text((x, y), s, font=f, fill=col, anchor=a, stroke_width=3, stroke_fill=(0, 0, 0))
cards = {}
def quote(key, eyebrow, who, l1, l2, note=None):
    im, d, y = base(eyebrow, None)
    c(d, 175, who, 58, (200, 200, 210), MU)
    c(d, 330, l1, 96, WHITE); c(d, 455, l2, 96, YEL)
    if note: c(d, 575, note, 40, (170, 175, 195), MU)
    cards[key] = im
quote("q_ncp", "Congress के साथी का जवाब", "NCP-SP", "गठबंधन सम्मान से चलता है,", "एकतरफ़ा फ़ैसलों से नहीं", "बयान, रिपोर्टों के मुताबिक़")
quote("q_rahul", "Saharanpur रैली · 17 Dec", "Rahul Gandhi, Sharad Pawar और DMK पर", "\"इन्होंने चोरी की,", "ये खड़े नहीं हो सकते\"", "रिपोर्टों के मुताबिक़")
LD = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/leaders/dl/"
def photo(name, w, h, top=0.0):
    im = Image.open(LD + name + ".orig").convert("RGB"); r = w / h
    if im.width / im.height > r: nw = int(im.height * r); x0 = (im.width - nw) // 2; im = im.crop((x0, 0, x0 + nw, im.height))
    else: nh = int(im.width / r); y0 = int((im.height - nh) * top); im = im.crop((0, y0, im.width, y0 + nh))
    im = im.resize((w, h), Image.LANCZOS).convert("RGBA"); m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), 22, fill=255); im.putalpha(m); return im
def tag(d, x, y, s, n=36):
    f = fnt(MU, n); tw = d.textlength(s, font=f); d.rounded_rectangle((x - tw / 2 - 16, y - n * 0.7, x + tw / 2 + 16, y + n * 0.7), 10, fill=RED); d.text((x, y), s, font=f, fill=WHITE, anchor="mm")
def rows(key, eyebrow, title, items, size=52):
    im, d, y = base(eyebrow, title); y += 40; step = (H - y - 40) / len(items)
    for i, (k, v, col) in enumerate(items):
        yy = y + step * i + step / 2; d.ellipse((50, yy - 14, 78, yy + 14), fill=RED)
        if k: d.text((100, yy), k, font=fnt(KH, size), fill=YEL, anchor="lm"); x2 = 100 + d.textlength(k + "  ", font=fnt(KH, size))
        else: x2 = 100
        f = fnt(MU, size - 10)
        while d.textlength(v, font=f) > W - x2 - 40: f = fnt(MU, f.size - 2)
        d.text((x2, yy), v, font=f, fill=col, anchor="lm")
    cards[key] = im
def pcard(key, ph, eyebrow, name, l1, l2, note=None, top=0.1):
    im, d, y = base(eyebrow, None); P = photo(ph, 330, 420, top); im.alpha_composite(P, (40, 140)); tag(d, 205, 560, name, 34)
    def cc(yy, s, n, col, font=KH):
        f = fnt(font, n)
        while d.textlength(s, font=f) > W - 440 and n > 30: n -= 4; f = fnt(font, n)
        d.text((W - 300, yy), s, font=f, fill=col, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    cc(280, l1, 92, WHITE); cc(400, l2, 92, YEL)
    if note: cc(520, note, 38, (190, 195, 210), MU)
    cards[key] = im
def duo(key, a, an, b, bn, eyebrow, line, sub):
    im, d, y = base(eyebrow, None)
    im.alpha_composite(photo(a, 300, 330, 0.1), (110, 120)); im.alpha_composite(photo(b, 300, 330, 0.1), (W - 410, 120))
    tag(d, 260, 470, an, 32); tag(d, W - 260, 470, bn, 32); d.text((W / 2, 285), "vs", font=fnt(KH, 90), fill=WHITE, anchor="mm")
    c(d, 545, line, 66, YEL); c(d, 605, sub, 34, (190, 195, 210), MU); cards[key] = im

quote("q_owaisi", "Saharanpur रैली · 17 Dec", "Rahul Gandhi, Owaisi और Chandrashekhar Azad पर", "\"Modi सरकार के सामने", "टिक नहीं पाए\"", "रिपोर्टों के मुताबिक़")
im, d, y = base("वजह क्या है?", "परिसीमन वाले बिल")
c(d, y + 120, "Pawar, DMK, Owaisi, Azad की पार्टियाँ", 58, WHITE, MU); c(d, y + 250, "संसद में बिलों के", 80, WHITE); c(d, y + 360, "पक्ष में वोट", 120, YEL); cards["delim"] = im
rows("reactions", "Rahul के बयान पर जवाब", "किसने क्या कहा", [("NCP-SP:", "कड़ी आपत्ति", WHITE), ("SP सांसद Virendra Singh:", "निजी टिप्पणी न हो", WHITE), ("BJP:", "Congress के साथी दूर हो रहे", (255, 140, 140))], 50)
duo("sp_silent", "rahul_now", "Rahul Gandhi", "akhilesh", "Akhilesh Yadav (SP)", "Saharanpur रैली में", "SP पर एक शब्द नहीं!", "जबकि UP में सीटों का बँटवारा अब तक अटका")
quote("q_aradhana", "UP Congress अध्यक्ष", "Aradhana Misra", "\"गठबंधन क़ायम है,", "बात चल रही है\"")
im, d, y = base("संसद · Winter Session", "21 – 30 December")
d.text((W / 2, y + 110), "7", font=fnt(INT, 200), fill=YEL, anchor="mm"); c(d, y + 255, "सिर्फ़ 7 बैठकें", 76, WHITE); c(d, y + 340, "2004 के बाद सबसे छोटा (रिपोर्टों के मुताबिक़)", 40, (190, 195, 210), MU); cards["session"] = im
rows("issues", "पहला दिन · 21 Dec · विपक्ष के मुद्दे", "Placards पर क्या था", [(None, "आदिवासी अधिकार", WHITE), (None, "Voter list की SIR", WHITE), (None, "महँगाई", WHITE), (None, "Chinakuri खदान हादसा", YEL)], 60)
im, d, y = base("सरकार का आरोप", None)
c(d, 250, "विपक्ष आदिवासी मुद्दे पर", 88, WHITE); c(d, 380, "राजनीति कर रहा है", 104, YEL); cards["govt"] = im
im, d, y = base("हिसाब", None)
c(d, 250, "7 − 1 = 6", 170, YEL, INT); c(d, 420, "बैठकें बचीं", 80, WHITE); c(d, 540, "बहस कब होगी?", 70, (255, 140, 140)); cards["six"] = im
pcard("kamal", "yogi", "UP · Yogi सरकार", "CM Yogi Adityanath", "CM KAMAL योजना", "3 करोड़ महिलाएँ", "आर्थिक मदद + बिना ब्याज loan का वादा", 0.05)
rows("kamal_status", "CM KAMAL योजना · अब तक", "दावा और दिक़्क़त", [("सरकार:", "1 करोड़+ registration", WHITE), ("लेकिन:", "portal बार-बार ठप", (255, 140, 140)), ("और:", "एक नक़ली website भी", (255, 140, 140))], 56)
pcard("karz", "akhilesh", "Samajwadi Party का आरोप", "Akhilesh Yadav", "\"कर्ज़ का जाल\"", "मदद नहीं, साहूकार का काम", "महिलाओं के लिए योजना पर", 0.05)
duo("kamal_q", "yogi2", "Yogi Adityanath", "akhilesh", "Akhilesh Yadav", "चुनाव से पहले UP का सवाल", "कमल खिलेगा या कर्ज़ बनेगा?", "CM KAMAL योजना")
im, d, y = base("आपकी राय", None)
c(d, 210, "अपने ही साथियों पर", 80, WHITE); c(d, 310, "सबके सामने हमला:", 80, WHITE); c(d, 450, "हिम्मत या ग़लती?", 112, YEL); c(d, 570, "Comment में लिखिए", 42, (190, 195, 210), MU); cards["poll"] = im
os.makedirs(OUT, exist_ok=True)
for k, v in cards.items(): v.save(OUT + k + ".png")
print(len(cards))
