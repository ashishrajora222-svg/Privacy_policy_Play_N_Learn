"""9:16 end card for Shorts cut from a long video: 'पसंद आया? पूरी video channel पर देखें' (chairperson rule, 19 Dec).
python3 endcard.py out.mp4 [seconds]  -> silent-free clip with a soft ding (1080x1920, 30 fps)"""
import sys, os, subprocess as sp
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
KH = HERE + "/../fonts/Khand.ttf"; MU = HERE + "/../fonts/Mukta.ttf"
B = HERE + "/../../brand/"
W, H = 1080, 1920; YEL, WHITE, RED = (255, 210, 31), (255, 255, 255), (220, 30, 40)
out = sys.argv[1]; dur = float(sys.argv[2]) if len(sys.argv) > 2 else 3.5
bg = Image.open(HERE + "/bg_plain.png").convert("RGB").resize((int(1920 * 1920 / 1080), 1920))
bg = bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)).convert("RGBA")
d = ImageDraw.Draw(bg)
f = lambda p, n: ImageFont.truetype(p, n, layout_engine=ImageFont.Layout.RAQM)
def c(y, s, n, col, font=KH, st=6): d.text((W / 2, y), s, font=f(font, n), fill=col, anchor="mm", stroke_width=st, stroke_fill=(0, 0, 0))
logo = Image.open(B + "logo.png").convert("RGBA").resize((300, 300), Image.LANCZOS); bg.alpha_composite(logo, (W // 2 - 150, 300))
c(760, "Video पसंद आया?", 110, WHITE)
c(900, "पूरी कहानी, सबूतों के साथ", 84, YEL)
c(1010, "हमारे channel पर देखें", 84, YEL)
d.rounded_rectangle((170, 1110, W - 170, 1240), 30, fill=RED)
c(1175, "CockroachBiceps", 80, WHITE, KH, 0)
c(1320, "Subscribe करें · संवाद से समाधान तक", 50, WHITE, MU, 3)
tmp = out + ".png"; bg.convert("RGB").save(tmp)
sp.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{dur}", "-i", tmp, "-i", B + "ding.wav",
        "-filter_complex", f"[0:v]fps=30,scale=1080:1920,zoompan=z='1+0.0006*on':d=1:s=1080x1920:fps=30,format=yuv420p[v];[1:a]volume=-14dB,adelay=150:all=1,apad,atrim=0:{dur},aformat=sample_rates=48000:channel_layouts=stereo[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", "30", "-c:a", "aac", "-b:a", "192k", out], check=True)
os.remove(tmp)
