"""9:16 cover thumbnail: the Reel's collage frame + one BIG yellow number/word + a red arrow pointing at it.
Usage: python3 make_cover.py reel.mp4 out.jpg "+1,682" "Sensex उछला" [frame_time=5.0] [target_tile=2]
The hero sits over the collage; the arrow points from the hero to the tile of that story (1-10, 3/4/3 grid)."""
import sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
NOTO = "/usr/share/fonts/truetype/noto/"
FB, LB = NOTO + "NotoSansDevanagari-Bold.ttf", NOTO + "NotoSans-Bold.ttf"
YEL, RED, WHITE, DARK = (255, 210, 31), (220, 20, 30), (255, 255, 255), (15, 5, 5)
def F(p, s): return ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
def isdev(ch): return "ऀ" <= ch <= "ॿ"
def runs(t):
    out, cur, dev = [], "", None
    for ch in t:
        d = isdev(ch)
        if cur and not d and not ch.isalpha(): cur += ch; continue
        if dev is None or d == dev: cur += ch; dev = d if dev is None else dev
        else: out.append((cur, dev)); cur, dev = ch, d
    if cur: out.append((cur, dev))
    return out
def text_w(d, t, size): return sum(d.textlength(r, font=F(FB if dv else LB, size)) for r, dv in runs(t))
def draw_mixed(d, xy, t, size, fill, stroke=0, sfill=DARK):
    x, y = xy
    for r, dv in runs(t):
        f = F(FB if dv else LB, size); d.text((x, y), r, font=f, fill=fill, anchor="lm", stroke_width=stroke, stroke_fill=sfill); x += d.textlength(r, font=f)
def tile_center(k):  # 3/4/3 grid used by the renderer for 10 stories
    m, g, hgt = 22, 14, 278; rows = [3, 4, 3]; idx = k - 1
    for r, nr in enumerate(rows):
        if idx < nr:
            wr = (W - 2 * m - (nr - 1) * g) // nr
            return m + idx * (wr + g) + wr // 2, 190 + r * (hgt + g) + hgt // 2
        idx -= nr
    return W // 2, 600
def main():
    src, out, hero, label = sys.argv[1:5]
    t = float(sys.argv[5]) if len(sys.argv) > 5 else 5.0
    tgt = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    im = Image.frombytes("RGB", (W, H), raw[:W * H * 3]).convert("RGBA")
    d = ImageDraw.Draw(im)
    # hero block centred over the middle row of the collage, on a dark plate
    size = 230 if len(hero) <= 6 else 180
    hw = text_w(d, hero, size); lw = text_w(d, label, 70)
    pw = int(max(hw, lw) + 90); ph = size + 130
    px, py = (W - pw) // 2, 470
    plate = Image.new("RGBA", (pw + 60, ph + 60), (0, 0, 0, 0))
    ImageDraw.Draw(plate).rounded_rectangle((30, 30, pw + 30, ph + 30), 36, fill=(0, 0, 0, 215))
    im.alpha_composite(plate.filter(ImageFilter.GaussianBlur(6)), (px - 30, py - 30))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((px, py, px + pw, py + ph), 36, outline=YEL, width=8)
    draw_mixed(d, ((W - hw) / 2, py + 20 + size / 2), hero, size, YEL, stroke=6)
    d.rounded_rectangle(((W - lw) / 2 - 24, py + size + 30, (W + lw) / 2 + 24, py + size + 115), 18, fill=RED)
    draw_mixed(d, ((W - lw) / 2, py + size + 72), label, 70, WHITE)
    # red arrow from the plate edge to the story's tile
    tx, ty = tile_center(tgt)
    sx = px + pw - 40 if tx > W / 2 else px + 40
    sy = py + (ph if ty > py + ph / 2 else 0)
    ang = math.atan2(ty - sy, tx - sx); L = math.hypot(tx - sx, ty - sy) - 60
    ex, ey = sx + L * math.cos(ang), sy + L * math.sin(ang)
    for wdt, col in ((34, WHITE), (22, RED)):
        d.line([(sx, sy), (ex, ey)], fill=col, width=wdt)
        hs = 70 if col == RED else 86
        d.polygon([(ex + hs * 0.9 * math.cos(ang), ey + hs * 0.9 * math.sin(ang)),
                   (ex + hs * math.cos(ang + 2.5), ey + hs * math.sin(ang + 2.5)),
                   (ex + hs * math.cos(ang - 2.5), ey + hs * math.sin(ang - 2.5))], fill=col)
    im.convert("RGB").save(out, quality=92); print("cover", out)
main()
