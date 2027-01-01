"""19 Dec Daily News 9:16 cover: lawyers march + anchor + two headlines. python3 cover.py [anchor_frame.png]"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
sys.path.insert(0, "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/episode_chinakuri/final")
from keyer import key
D = "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/daily19/"
F = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/episode_chinakuri/fonts/"; KH = F + "Khand.ttf"; MU = F + "Mukta.ttf"
LOGO = "/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand/logo.png"
W, H = 1080, 1920; YEL, WHITE, RED = (255, 210, 31), (255, 255, 255), (220, 30, 40)
anc = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/thumb/anchor.png"
m = Image.open(D + "ft/march.png").convert("RGB")
s = H / m.height; m = m.resize((int(m.width * s), H)); x0 = (m.width - W) // 2 - 80
bg = ImageEnhance.Brightness(m.crop((x0, 0, x0 + W, H))).enhance(0.55).convert("RGBA")
L = Image.new("RGBA", (W, H)); ld = ImageDraw.Draw(L)
for y in range(H): ld.line([(0, y), (W, y)], fill=(0, 0, 0, int(200 * (abs(y - 1000) / 1000) ** 0.8)))
bg.alpha_composite(L)
f = np.asarray(Image.open(anc).convert("RGB")); rgb, a = key(f)
A = Image.fromarray(np.dstack([rgb, a]), "RGBA")
if A.height > A.width: A = A.crop((40, 640, 1040, 1920)); A = A.resize((1060, int(1280 * 1060 / 1000)), Image.LANCZOS)
else: A = A.crop((700, 0, 1620, 1080)); A = A.resize((int(920 * 1.05), int(1080 * 1.05)), Image.LANCZOS)
bg.alpha_composite(A, ((W - A.width) // 2 + 10, H - A.height))
d = ImageDraw.Draw(bg)
def t(y, s, n, col, font=KH, st=8):
    fo = ImageFont.truetype(font, n, layout_engine=ImageFont.Layout.RAQM)
    while d.textlength(s, font=fo) > W - 80: n -= 4; fo = ImageFont.truetype(font, n, layout_engine=ImageFont.Layout.RAQM)
    d.text((W / 2, y), s, font=fo, fill=col, anchor="mm", stroke_width=st, stroke_fill=(0, 0, 0))
t(200, "Challan ग़लत?", 150, WHITE); t(360, "पहले आधा पैसा भरो!", 130, YEL)
t(470, "दिल्ली में सड़क पर उतरे वकील", 62, WHITE, MU, 5)
d.rounded_rectangle((50, 560, W - 50, 690), 22, fill=RED)
t(625, "Sonia Gandhi पर FIR का आदेश", 84, WHITE, KH, 3)
bg.alpha_composite(Image.open(LOGO).convert("RGBA").resize((120, 120), Image.LANCZOS), (W - 150, 720))
bg.convert("RGB").save(D + "DailyNews_19Dec2026_cover.jpg", quality=92)
