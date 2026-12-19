"""19 Dec Daily News: GFX cards for the 9:16 reel (1080x660 each, transparent corners)."""
import os
from PIL import Image, ImageDraw, ImageFont
OUT = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily19/cards/"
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
im, d, y = base("नया traffic challan नियम · Delhi", "Court जाने से पहले")
c(d, y + 140, "50%", 230, YEL, INT); c(d, y + 330, "challan की रक़म जमा करो!", 78, WHITE); cards["50pct"] = im
im, d, y = base("वकीलों की आपत्ति", "सुनवाई किसके पास?")
c(d, y + 120, "पहले: Court", 90, BLUE); c(d, y + 235, "▼", 70, WHITE, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"); c(d, y + 350, "अब: SDM / अफ़सर", 90, (255, 120, 120)); cards["court_sdm"] = im
im, d, y = base("दिल्ली · वकीलों का आंदोलन", "कब क्या हुआ")
for i, (dt, t, col) in enumerate([("10 Dec", "Karkardooma में धरना शुरू", WHITE), ("18 Dec रात", "CM Rekha Gupta से मुलाक़ात", WHITE),
                                  ("18 Dec", "सरकार ने नियम फ़िलहाल रोका", YEL), ("19 Dec", "फिर सड़क पर, DCP घायल", (255, 120, 120))]):
    yy = y + 40 + i * 105
    d.ellipse((50, yy - 16, 82, yy + 16), fill=RED); d.text((105, yy), dt, font=fnt(KH, 52), fill=YEL, anchor="lm")
    d.text((370, yy), t, font=fnt(MU, 42), fill=col, anchor="lm")
cards["timeline"] = im
im, d, y = base("असली सवाल", None)
c(d, 230, "नियम रोका गया है", 96, WHITE); c(d, 360, "या हटाया गया है?", 110, YEL); c(d, 520, "लिखित आदेश अभी साफ़ नहीं", 54, (200, 200, 210), MU); cards["roka_hataya"] = im
im, d, y = base("Rouse Avenue Court · 19 Dec", "Sonia Gandhi पर FIR का आदेश")
c(d, y + 50, "शिकायत:", 46, (200, 200, 210), MU)
c(d, y + 140, "Voter list में नाम: 1980", 72, WHITE); c(d, y + 240, "नागरिकता मिली: 1983", 72, YEL)
c(d, y + 340, "Police रिपोर्ट: 22 Dec तक", 50, WHITE, MU); cards["sonia"] = im
im, d, y = base("ध्यान रहे", None)
c(d, 250, "FIR ≠ दोषी", 140, YEL, KH); c(d, 430, "Sonia Gandhi: \"राजनीति से प्रेरित\"", 62, WHITE, MU); cards["fir_not_guilty"] = im
im, d, y = base("UP 2027 · INDIA गठबंधन", "दोस्ती पक्की, सीटें कच्ची?")
c(d, y + 120, "17 Dec की deadline ख़त्म", 70, WHITE); c(d, y + 250, "Congress: सभी 403 सीटों पर आवेदन", 64, YEL); c(d, y + 360, "(18–24 Dec)", 48, (200, 200, 210), MU); cards["deadline"] = im
im, d, y = base("सीटों का हिसाब (रिपोर्टों के मुताबिक़)", "SP बनाम Congress")
d.text((270, y + 150), "26", font=fnt(INT, 190), fill=BLUE, anchor="mm"); d.text((270, y + 300), "SP का offer", font=fnt(MU, 46), fill=WHITE, anchor="mm")
d.text((W / 2, y + 150), "vs", font=fnt(MU, 60), fill=WHITE, anchor="mm")
d.text((W - 270, y + 150), "121", font=fnt(INT, 190), fill=(255, 120, 120), anchor="mm"); d.text((W - 270, y + 300), "Congress की list", font=fnt(MU, 46), fill=WHITE, anchor="mm")
cards["26vs121"] = im
im, d, y = base("Akhilesh Yadav", None)
c(d, 250, "\"गठबंधन मज़बूत है\"", 100, YEL); c(d, 420, "मंच पर हाथ मिले, मेज़ के नीचे खींचतान", 54, WHITE, MU); cards["akhilesh"] = im
im, d, y = base("आपकी राय", None)
c(d, 230, "Challan पर आधा पैसा", 84, WHITE); c(d, 340, "पहले जमा करवाना?", 84, WHITE); c(d, 480, "सही या ग़लत?", 110, YEL); cards["poll"] = im
for k, v in cards.items(): v.save(OUT + k + ".png")
print(len(cards))
