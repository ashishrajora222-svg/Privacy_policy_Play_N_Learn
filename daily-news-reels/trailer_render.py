"""Cockroach Biceps channel trailer (aam aadmi / environment / social cause), 1080x1920.
Usage: python3 trailer_render.py out.mp4 [--preview strip.png t1,t2,...]
Reuses drawing helpers from render_reel.py.
"""
import sys, os, math, subprocess
sys.argv_saved = list(sys.argv); sys.argv = ['x']
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'render_reel.py')).read().split('if __name__')[0])
sys.argv = sys.argv_saved
LIB = os.path.join(HERE, '..', '..', 'library') if False else None

DUR = 40.6
T = dict(hook=0.32, mehngai=4.03, hawa=6.36, talab=7.23, plastic=8.65, zindagi=9.98, hum=13.7,
         jeb=18.45, sehat=19.2, paryavaran=20.37, jaankari=21.9, samadhan=26.32, badlav=27.89,
         brand=31.18, judiye=34.7, end=39.62)

def load(p):
    return Image.open(p).convert('RGB')

IMG = {k: load(v) for k, v in {
    'megaphone': 'img/samaj_megaphone-awaaz_01.jpg',
    'kitchen': 'img/kitchen.jpg',
    'smog': 'img/env_smog-city_01.jpg',
    'pond': 'img/env_dry-pond_01.jpg',
    'plastic': 'img/plastic.jpg',
    'chaupal': 'img/samaj_chaupal-banyan_01.jpg',
    'tree': 'img/env_planting-tree_01.jpg',
}.items()}
bgbase = make_bg()
logo = Image.open(BR + 'logo.png').convert('RGBA')

_cache = {}
def cover(name, w, h):
    k = (name, w, h)
    if k not in _cache:
        im = IMG[name]; s = max(w / im.width, h / im.height)
        r = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
        x, y = (r.width - w) // 2, (r.height - h) // 2
        _cache[k] = r.crop((x, y, x + w, y + h)).convert('RGBA')
    return _cache[k]

def kenburns(img, name, lt, total, dark=90, zoom=0.08, alpha=1.0, gray=0.0):
    base = cover(name, int(W * 1.12), int(H * 1.12))
    z = 1.0 + zoom * clamp(lt / max(0.1, total))
    w, h = int(W * z), int(H * z)
    sx, sy = (base.width - W / z * 1.0), 0
    crop = base.resize((int(base.width * z / 1.12 * 1.0), int(base.height * z / 1.12)), Image.BILINEAR)
    x0, y0 = (crop.width - W) // 2, (crop.height - H) // 2
    fr = crop.crop((x0, y0, x0 + W, y0 + H))
    if gray > 0:
        g = fr.convert('L').convert('RGBA'); fr = Image.blend(fr, g, gray)
    if dark: fr = Image.alpha_composite(fr, Image.new('RGBA', (W, H), (0, 0, 0, dark)))
    if alpha < 0.99: fr.putalpha(int(255 * alpha))
    img.alpha_composite(fr)

def shade(img, top=True, bottom=True):
    g = Image.new('L', (1, H))
    for y in range(H):
        v = 0
        if bottom and y > H * 0.55: v = int(200 * (y - H * 0.55) / (H * 0.45))
        if top and y < H * 0.2: v = max(v, int(140 * (H * 0.2 - y) / (H * 0.2)))
        g.putpixel((0, y), v)
    m = g.resize((W, H)); blk = Image.new('RGBA', (W, H), (0, 0, 0, 255)); blk.putalpha(m)
    img.alpha_composite(blk)
SHADE = Image.new('RGBA', (W, H)); shade(SHADE)

def words_reveal(img, t, start, text, y, size=84, per=0.28, color=WHITE, font_path=FB):
    f = font(font_path, size)
    ws = text.split(); shown = int((t - start) / per) + 1
    if shown <= 0: return
    line = ' '.join(ws[:max(0, min(len(ws), shown))])
    draw_text(img, (W // 2, y), line, f, fill=color)

def frame(t):
    img = bgbase.copy()
    # 1 HOOK (0 - 4 s): flash montage of the 4 issues with stamped words, riser, then BASS DROP on the megaphone
    if t < T['mehngai']:
        CUT = 0.45; MONT = 4 * CUT; DROP = 2.3
        if t < MONT:
            k = int(t / CUT); lt = t - k * CUT
            name, word = [('kitchen', 'महंगाई'), ('smog', 'ज़हरीली हवा'), ('pond', 'सूखा'), ('plastic', 'Plastic')][k]
            z = 1.18 - 0.14 * ease_out(lt / CUT)
            base = cover(name, int(W * 1.2), int(H * 1.2))
            r = base.resize((int(W * z), int(H * z)), Image.BILINEAR)
            sx = int(18 * math.sin(lt * 90) * math.exp(-lt * 12)); sy = int(14 * math.cos(lt * 80) * math.exp(-lt * 12))
            img.alpha_composite(r, ((W - r.width) // 2 + sx, (H - r.height) // 2 + sy))
            img.alpha_composite(Image.new('RGBA', (W, H), (40, 0, 0, 90)))
            st = ease_back(prog(lt, 0.02, 0.18))
            box_text(img, W // 2 + sx, 1450 + sy, word, font(FB if word != 'Plastic' else LATB, max(12, int(110 * clamp(st, 0, 1.15)))), RED, WHITE, pad=(40, 6), radius=6)
            if lt < 0.07:
                img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(230 * (1 - lt / 0.07)))))
        else:
            lt = t - MONT
            # megaphone punch-in with shake after the drop
            shake = 26 * math.exp(-max(0, t - DROP) * 5) if t >= DROP else 4 * math.sin(t * 50)
            z = 1.35 - 0.30 * ease_out(prog(t, MONT, 0.6))
            base = cover('megaphone', int(W * 1.4), int(H * 1.4))
            r = base.resize((int(W * z), int(H * z)), Image.BILINEAR)
            sx, sy = int(shake * math.sin(t * 70)), int(shake * math.cos(t * 60))
            img.alpha_composite(r, ((W - r.width) // 2 + sx, (H - r.height) // 2 + sy))
            img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 80)))
            img.alpha_composite(SHADE)
            if DROP <= t < DROP + 0.08:
                img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, 220)))
            # glitch slices right after the drop
            if DROP + 0.05 <= t < DROP + 0.3 and int(t * 30) % 2 == 0:
                for gy in (380, 760, 1210):
                    sl = img.crop((0, gy, W, gy + 60)); img.alpha_composite(sl, (int(30 * math.sin(t * 99 + gy)), gy))
        # kinetic words on top of everything: "क्या" "आपकी" "आवाज़", then the slam
        words = [('क्या', 0.55), ('आपकी', 1.25), ('आवाज़', 1.85)]
        x = W // 2; y = 1150
        shown = [w for w, ts in words if t >= ts]
        if shown and t < T['mehngai']:
            line = ' '.join(shown); ts_last = [ts for w, ts in words if w == shown[-1]][0]
            s = 1.0 + 0.5 * (1 - ease_out(prog(t, ts_last, 0.15)))
            draw_text(img, (x, y), line, font(FB, int(112 * s)))
        if t >= 2.3:
            s = 1.0 + 1.0 * (1 - ease_out(prog(t, 2.3, 0.22)))
            box_text(img, W // 2, 1310, 'कोई सुन रहा है?', font(FB, int(112 * s)), YEL, DARK, pad=(44, 8), radius=10)
    # 2 ISSUES montage
    issues = [('mehngai', 'hawa', 'kitchen', 'महंगाई से परेशान रसोई'),
              ('hawa', 'talab', 'smog', 'ज़हरीली होती हवा'),
              ('talab', 'plastic', 'pond', 'सूखते तालाब'),
              ('plastic', 'zindagi', 'plastic', 'plastic से भरी नदियाँ')]
    for s, e, name, label in issues:
        if T[s] <= t < T[e] + 0.25:
            lt = t - T[s]
            a = clamp((t - T[s]) / 0.18)
            kenburns(img, name, lt, T[e] - T[s] + 0.25, dark=40, zoom=0.07, alpha=a, gray=0.25)
            img.alpha_composite(SHADE)
            q = ease_out(prog(lt, 0.05, 0.3))
            box_text(img, W // 2, 1420 + int(40 * (1 - q)), label, font(FB, 76), RED, WHITE, alpha=q, pad=(34, 8), radius=8)
            if lt < 0.06:
                img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(160 * (1 - lt / 0.06)))))
    # 3 "ye sirf khabrein nahi": 2x2 of the issues, then statement
    if T['zindagi'] <= t < T['hum']:
        lt = t - T['zindagi']
        names = ['kitchen', 'smog', 'pond', 'plastic']
        g = 10; w2, h2 = (W - 3 * g) // 2, 700
        for k, n in enumerate(names):
            p = ease_back(prog(lt, 0.06 * k, 0.4))
            if p <= 0.01: continue
            tile = cover(n, w2, h2).copy()
            tile = Image.alpha_composite(tile, Image.new('RGBA', tile.size, (0, 0, 0, 110)))
            sc = clamp(p, 0, 1.1); tw, th = int(w2 * sc), int(h2 * sc)
            r = tile.resize((max(1, tw), max(1, th)), Image.BILINEAR)
            cx = g + w2 // 2 + (k % 2) * (w2 + g); cy = 230 + h2 // 2 + (k // 2) * (h2 + g)
            img.alpha_composite(r, (cx - tw // 2, cy - th // 2))
        img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 60)))
        q = ease_out(prog(lt, 0.4, 0.5))
        box_text(img, W // 2, 760, 'ये सिर्फ़ खबरें नहीं', font(FB, 90), WHITE, DARK, alpha=q, pad=(36, 8), radius=10)
        r2 = ease_out(prog(lt, 2.0, 0.5))
        box_text(img, W // 2, 920, 'हमारी-आपकी ज़िंदगी है', font(FB, 90), YEL, DARK, alpha=r2, pad=(36, 8), radius=10)
    # 4 "CB par hum aam aadmi ke muddon ki baat": chaupal
    if T['hum'] <= t < T['jaankari']:
        lt = t - T['hum']
        kenburns(img, 'chaupal', lt, T['jaankari'] - T['hum'], dark=70, zoom=0.06)
        img.alpha_composite(SHADE)
        paste_scaled(img, logo, W // 2, 330, 0.55 * clamp(ease_back(prog(lt, 0, 0.5)), 0, 1.1))
        q = ease_out(prog(lt, 0.3, 0.5))
        draw_text(img, (W // 2, 620), 'आम आदमी के मुद्दे', font(FB, 96), alpha=q)
        # three pills: jeb, sehat, paryavaran
        pills = [('jeb', '•  आपकी जेब', (40, 150, 70)), ('sehat', '•  आपकी सेहत', (200, 30, 50)), ('paryavaran', '•  आपका पर्यावरण', (20, 130, 60))]
        for k, (key, txt, col) in enumerate(pills):
            p = ease_back(prog(t, T[key] - 0.1, 0.4))
            if p <= 0.01: continue
            f = font(FB, int(78 * clamp(p, 0, 1.1)))
            box_text(img, W // 2, 1120 + k * 170, txt, f, col, WHITE, pad=(40, 8), radius=40)
    # 5 "roz ki jaankari ... samadhan kya hai?"
    if T['jaankari'] <= t < T['badlav']:
        lt = t - T['jaankari']
        kenburns(img, 'megaphone', lt + 4, 10, dark=150, zoom=0.05, gray=0.5)
        img.alpha_composite(SHADE)
        items = ['रोज़ की ज़रूरी जानकारी', 'आपके काम की खबरें', 'हर समस्या पर एक सवाल']
        for k, it in enumerate(items):
            q = ease_out(prog(lt, 0.2 + 1.3 * k, 0.4))
            draw_text(img, (W // 2 - int(60 * (1 - q)), 560 + k * 140), '•  ' + it, font(FB, 68), alpha=q * (1 - 0.6 * prog(t, T['samadhan'], 0.3)))
        s = prog(t, T['samadhan'] - 0.1, 0.45)
        if s > 0:
            sc = 1.0 + 0.8 * (1 - ease_out(s))
            box_text(img, W // 2, 1120, 'समाधान क्या है?', font(FB, int(120 * sc)), YEL, DARK, alpha=clamp(s * 2), pad=(46, 10), radius=12)
    # 6 "badlav bahas se nahi, samvaad se": planting tree, light
    if T['badlav'] <= t < T['brand']:
        lt = t - T['badlav']
        kenburns(img, 'tree', lt, T['brand'] - T['badlav'], dark=50, zoom=0.08)
        img.alpha_composite(SHADE)
        q = ease_out(prog(lt, 0.2, 0.4))
        draw_text(img, (W // 2, 1180), 'बदलाव', font(FB, 110), alpha=q)
        r = ease_out(prog(lt, 1.1, 0.4))
        if r > 0.01:
            draw_text(img, (W // 2 - 170, 1340), 'बहस', font(FB, 90), fill=(230, 220, 220), alpha=r)
            d = ImageDraw.Draw(img); ww = int(240 * ease_out(prog(lt, 1.5, 0.3)))
            if ww > 2: d.line((W // 2 - 290, 1348, W // 2 - 290 + ww, 1348), fill=RED + (255,), width=12)
        u = ease_out(prog(lt, 2.0, 0.4))
        box_text(img, W // 2 + 160, 1340, 'संवाद', font(FB, 96), YEL, DARK, alpha=u, pad=(30, 6), radius=10)
    # 7 brand
    if T['brand'] <= t < T['judiye']:
        lt = t - T['brand']
        glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((W // 2 - 520, 380, W // 2 + 520, 1420), fill=(255, 210, 31, 60))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
        paste_scaled(img, logo, W // 2, 820, 1.1 * clamp(ease_back(prog(lt, 0, 0.6)), 0, 1.15))
        q = ease_out(prog(lt, 0.9, 0.5))
        draw_text(img, (W // 2, 1250), 'संवाद से समाधान तक', font(FB, 92), fill=YEL, alpha=q)
    # 8 CTA
    if t >= T['judiye']:
        lt = t - T['judiye']
        paste_scaled(img, logo, W // 2, 470, 0.7)
        q = ease_out(prog(lt, 0.1, 0.4))
        draw_text(img, (W // 2, 820), 'आप भी जुड़िए', font(FB, 100), alpha=q)
        p = ease_back(prog(lt, 0.5, 0.5))
        pulse = 1 + 0.04 * math.sin(lt * 6) if lt > 1 else 1
        if p > 0.01:
            sc = clamp(p, 0, 1.1) * pulse
            f = font(LATB, int(96 * sc))
            box_text(img, W // 2, 1040, 'SUBSCRIBE', f, RED, WHITE, pad=(60, 14), radius=16)
        # bell
        b = ease_back(prog(lt, 1.0, 0.4))
        if b > 0.01:
            ang = 18 * math.sin(lt * 14) * math.exp(-max(0, lt - 1.0) * 1.2)
            bell = Image.new('RGBA', (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(bell)
            d.pieslice((40, 30, 160, 170), 180, 360, fill=YEL + (255,)); d.rectangle((40, 100, 160, 140), fill=YEL + (255,))
            d.rectangle((25, 135, 175, 152), fill=YEL + (255,)); d.ellipse((85, 150, 115, 180), fill=YEL + (255,))
            bell = bell.rotate(ang, resample=Image.BICUBIC, center=(100, 40))
            paste_scaled(img, bell, W // 2, 1215, clamp(b, 0, 1.1))
        u = ease_out(prog(lt, 1.8, 0.5))
        draw_text(img, (W // 2, 1380), 'अपने इलाके का मुद्दा', font(FB, 66), alpha=u)
        draw_text(img, (W // 2, 1470), 'comment में बताइए', font(FB, 66), fill=YEL, alpha=u)
        v = ease_out(prog(lt, 2.4, 0.4))
        draw_text(img, (W // 2, 1610), '@cockroachbiceps', font(LATB, 54), alpha=v)
    # fade in/out
    if t < 0.25: img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * (1 - t / 0.25)))))
    if t > DUR - 0.6: img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * clamp((t - (DUR - 0.6)) / 0.6)))))
    return img.convert('RGB')

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == '--preview':
        ts = [float(x) for x in sys.argv[4].split(',')]
        ims = [frame(x).resize((270, 480)) for x in ts]
        s = Image.new('RGB', (270 * len(ims), 480))
        for i, im in enumerate(ims): s.paste(im, (i * 270, 0))
        s.save(sys.argv[3]); print('preview')
    else:
        n = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', sys.argv[1]], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print('done')
