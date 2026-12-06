from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, json, sys
W,H=1080,1920
FD="/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"; FL="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
RED=(206,17,38); DRED=(150,8,22); YEL=(255,214,0); KES=(255,128,0); DKES=(225,100,0); WHITE=(255,255,255); BLACK=(20,20,20); SAF=(255,140,0); GRN=(19,136,8)
cfg=json.load(open(sys.argv[1]))
def isdev(ch): return 'ऀ'<=ch<='ॿ'
def runs(t):
    out=[];cur="";dv=None
    for ch in t:
        if ch in " ,.?!:-%•+()0123456789₹/'" and cur: cur+=ch; continue
        d=isdev(ch)
        if dv is None or d==dv: cur+=ch; dv=d
        else: out.append((cur,dv)); cur=ch; dv=d
    if cur: out.append((cur,dv))
    return out
def mtext(d,xy,t,size,fill,anchor="mm",stroke=0,sf=None):
    rs=[(r,F(FD if dv else FL,int(size*(1 if dv else 0.92)))) for r,dv in runs(t)]
    w=sum(d.textlength(r,font=f) for r,f in rs); x,y=xy
    x = x-w/2 if anchor=="mm" else x
    for r,f in rs:
        d.text((x,y),r,font=f,fill=fill,anchor="lm",stroke_width=stroke,stroke_fill=sf); x+=d.textlength(r,font=f)
    return w
im=Image.new("RGB",(W,H),(245,245,247)); d=ImageDraw.Draw(im)
def swoosh(y0,amp,thick,col,phase=0):
    pts=[(x,y0+amp*math.sin((x/W)*math.pi*1.2+phase)) for x in range(-20,W+21,10)]
    for i in range(len(pts)-1): d.line([pts[i],pts[i+1]],fill=col,width=thick)
swoosh(30,30,26,SAF,0.2); swoosh(62,30,12,WHITE,0.2); swoosh(82,30,24,GRN,0.2)
swoosh(1875,-25,22,SAF,1.0); swoosh(1900,-25,10,WHITE,1.0); swoosh(1918,-25,22,GRN,1.0)
# header: logo + title banner
lg=Image.open("reels/brand/logo.png").convert("RGBA").resize((150,150)); im.paste(lg,(40,135),lg)
d.polygon([(220,150),(W-30,150),(W-60,270),(200,270)],fill=BLACK); d.polygon([(220,150),(W-30,150),(W-34,162),(218,162)],fill=KES); d.polygon([(204,258),(W-57,258),(W-60,270),(200,270)],fill=GRN)
tw=mtext(d,(640,212),cfg["title"],80,KES)
d.rounded_rectangle((300,282,W-110,338),12,fill=GRN); mtext(d,(W//2+95,309),cfg["subtitle"],40,WHITE)
# grid of 5 tiles: 2 big on top, 3 below
def cover(p,w,h,fy=0.4):
    i=Image.open(p).convert("RGB"); s=max(w/i.width,h/i.height); i=i.resize((int(i.width*s)+1,int(i.height*s)+1))
    x=(i.width-w)//2; y=int((i.height-h)*fy); return i.crop((x,y,x+w,y+h))
m=24; g=14; top=360
w1=(W-2*m-g)//2; h1=470; w2=(W-2*m-2*g)//3; h2=420
rects=[(m,top,w1,h1),(m+w1+g,top,w1,h1)]+[(m+i*(w2+g),top+h1+g,w2,h2) for i in range(3)]
for k,(t,(x,y,w,h)) in enumerate(zip(cfg["tiles"],rects)):
    d.rectangle((x-4,y-4,x+w+4,y+h+4),fill=WHITE)
    im.paste(cover(t["img"],w,h,t.get("fy",0.4)),(x,y)); d=ImageDraw.Draw(im)
    # number badge
    d.ellipse((x+12,y+12,x+82,y+82),fill=KES,outline=WHITE,width=4); d.text((x+47,y+47),str(k+1),font=F(FL,40),fill=BLACK,anchor="mm")
    # big stat chip
    if t.get("stat"):
        fs=74 if w>400 else 56
        sw=d.textlength(t["stat"],font=F(FL,fs))+40
        d.rounded_rectangle((x+w-sw-12,y+16,x+w-12,y+16+fs+22),14,fill=tuple(t.get("statbg",KES)))
        mtext(d,(x+w-sw/2-12,y+16+(fs+22)/2),t["stat"],fs,tuple(t.get("statfg",BLACK)))
    # label strip
    lh=86 if w>400 else 76
    d.rectangle((x,y+h-lh,x+w,y+h),fill=(0,0,0)); d.rectangle((x,y+h-lh,x+10,y+h),fill=KES); d.rectangle((x,y+h-lh,x+w,y+h-lh+5),fill=GRN)
    mtext(d,(x+w/2+5,y+h-lh/2),t["label"],48 if w>400 else 36,WHITE)
# बड़ी खबर slab + box
yb=top+h1+g+h2+40
def slab(y,h,x0,x1,skew=40): return [(x0+skew,y),(x1,y),(x1-skew,y+h),(x0,y+h)]
d.polygon(slab(yb+8,110,190,910),fill=GRN); d.polygon(slab(yb,110,170,890),fill=BLACK)
for k in range(3):
    d.polygon([(110+k*26,yb+110),(128+k*26,yb+110),(165+k*26,yb),(147+k*26,yb)],fill=GRN if k%2 else KES)
    d.polygon([(W-150-k*26+20,yb+110),(W-132-k*26+20,yb+110),(W-95-k*26+20,yb),(W-113-k*26+20,yb)],fill=GRN if k%2 else KES)
mtext(d,(W//2-10,yb+55),cfg["slab"],78,KES)
y2=yb+140
d.rounded_rectangle((52,y2+8,W-44,y2+330),24,fill=(195,195,195)); d.rounded_rectangle((44,y2,W-52,y2+322),24,fill=WHITE,outline=GRN,width=7); d.rectangle((W//2-160,y2-6,W//2+160,y2+8),fill=KES)
def fitsize(t,sz):
    while sz>30:
        rs=[(r,F(FD if dv else FL,int(sz*(1 if dv else 0.92)))) for r,dv in runs(t)]
        if sum(d.textlength(r,font=f) for r,f in rs)<=W-150: return sz
        sz-=2
    return sz
for i,line in enumerate(cfg["lines"]):
    mtext(d,(W//2-4,y2+62+i*98),line,fitsize(line,54 if i else 58),BLACK if i else DKES)
im.save(sys.argv[2],quality=93)
