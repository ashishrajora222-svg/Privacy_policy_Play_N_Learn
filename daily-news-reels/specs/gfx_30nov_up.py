from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, random
W,H=1080,1350
FD="/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"; FL="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
def bg(top,bot):
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
    g=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for x in range(0,W,60): gd.line([(x,0),(x,H)],fill=(140,170,220,22))
    for y in range(0,H,60): gd.line([(0,y),(W,y)],fill=(140,170,220,22))
    im=im.convert("RGBA"); im.alpha_composite(g); return im
def glow_text(im,xy,t,f,col,anchor="mm",blur=18):
    L=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(L).text(xy,t,font=f,fill=col+(255,),anchor=anchor)
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(im).text(xy,t,font=f,fill=col,anchor=anchor)
def arrow(d,x1,y1,x2,y2,col,w=22):
    d.line([(x1,y1),(x2,y2)],fill=col,width=w); a=math.atan2(y2-y1,x2-x1); s=60
    d.polygon([(x2+math.cos(a)*s*0.6,y2+math.sin(a)*s*0.6),(x2+math.cos(a+2.4)*s,y2+math.sin(a+2.4)*s),(x2+math.cos(a-2.4)*s,y2+math.sin(a-2.4)*s)],fill=col)

import re as _re
def runs(t):
    out=[];cur="";dev=None
    for ch in t:
        isd='\u0900'<=ch<='\u097F'
        if ch in " ,.?!:-%•+()0123456789" and cur: cur+=ch; continue
        if dev is None or isd==dev: cur+=ch; dev=isd if dev is None or isd else dev
        else: out.append((cur,dev)); cur=ch; dev=isd
    if cur: out.append((cur,dev))
    return out
def mtext(d,xy,t,size,fill,anchor="mm"):
    rs=[(r,F(FD if dv else FL,size)) for r,dv in runs(t)]
    w=sum(d.textlength(r,font=f) for r,f in rs); x,y=xy
    x = x-w/2 if anchor=="mm" else x
    for r,f in rs:
        d.text((x,y),r,font=f,fill=fill,anchor="lm"); x+=d.textlength(r,font=f)

YEL=(255,210,31); RED=(220,40,50); WHITE=(255,255,255); GRN=(60,210,120); BLUE=(70,140,240)
# 01 seats 80 -> 120
im=bg((60,8,14),(14,4,8)); d=ImageDraw.Draw(im)
mtext(d,(540,250),"UP की लोकसभा सीटें",82,WHITE)
glow_text(im,(215,640),"80",F(FL,260),(230,230,230))
glow_text(im,(815,640),"120",F(FL,260),YEL)
d=ImageDraw.Draw(im); arrow(d,395,640,545,640,RED,26)
d.rounded_rectangle((240,930,840,1050),30,fill=RED); d.text((540,990),"+50% प्रस्ताव",font=F(FD,72),fill=WHITE,anchor="mm")
mtext(d,(540,1180),"परिसीमन बिल - Special Session",48,(255,200,200))
im.convert("RGB").save("img/n01.jpg",quality=92)
# 02 Lok Sabha hemicycle
im=bg((10,30,24),(4,12,10)); d=ImageDraw.Draw(im); random.seed(2)
cx,cy=540,900
for r in range(6):
    R=220+r*62; n=14+r*5
    for k in range(n):
        a=math.pi+math.pi*k/(n-1); x=cx+R*math.cos(a); y=cy+R*math.sin(a)
        col=GRN if k<n*0.55 else (RED if k>n*0.7 else (200,200,200))
        d.ellipse((x-14,y-14,x+14,y+14),fill=col)
d.rounded_rectangle((330,940,750,1040),24,fill=(30,60,50)); d.text((540,990),"LOK SABHA",font=F(FL,60),fill=WHITE,anchor="mm")
glow_text(im,(540,1180),"मकसद नहीं, नीयत पर सवाल",F(FD,64),YEL)
im.convert("RGB").save("img/n02.jpg",quality=92)
# 03 33% women + SC-ST
im=bg((70,10,60),(20,4,20)); d=ImageDraw.Draw(im)
glow_text(im,(540,430),"33%",F(FL,300),YEL)
d=ImageDraw.Draw(im); d.text((540,660),"महिला आरक्षण",font=F(FD,96),fill=WHITE,anchor="mm")
for i in range(9):
    x=150+i*98; col=YEL if i<3 else (200,180,210)
    d.ellipse((x-24,800,x+24,848),fill=col); d.polygon([(x-38,940),(x+38,940),(x,850)],fill=col)
d.rounded_rectangle((140,1050,940,1170),30,fill=RED); mtext(d,(540,1110),"SC-ST महिलाओं का अलग कोटा?",52,WHITE)
im.convert("RGB").save("img/n03.jpg",quality=92)
# 04 voter list
im=bg((12,22,50),(5,8,20)); d=ImageDraw.Draw(im)
d.rounded_rectangle((180,200,900,1000),30,fill=(245,245,240))
d.rectangle((180,200,900,300),fill=BLUE); d.rounded_rectangle((180,200,900,260),30,fill=BLUE)
d.text((540,250),"VOTER LIST",font=F(FL,60),fill=WHITE,anchor="mm")
for i in range(9):
    y=360+i*70; d.rectangle((240,y,300,y+44),fill=(200,200,205)); d.rectangle((330,y+8,820,y+36),fill=(215,215,220))
    if i in (2,5,7): d.line([(220,y+22),(860,y+22)],fill=RED,width=10)
glow_text(im,(540,1120),"55,584 फर्ज़ी वोटर?",F(FD,90),YEL)
d=ImageDraw.Draw(im); mtext(d,(540,1250),"Akhilesh का आरोप | EC: सामान्य प्रक्रिया",44,(210,220,255))
im.convert("RGB").save("img/n04.jpg",quality=92)
# 06 India -> Russia missing
im=bg((40,30,10),(10,8,4)); d=ImageDraw.Draw(im)
d.rounded_rectangle((90,320,470,520),30,fill=(255,153,51)); d.text((280,420),"AGRA",font=F(FL,90),fill=WHITE,anchor="mm")
d.rounded_rectangle((610,320,990,520),30,fill=(30,80,180)); d.text((800,420),"RUSSIA",font=F(FL,80),fill=WHITE,anchor="mm")
for k in range(9): d.ellipse((480+k*14,412,488+k*14,428),fill=YEL)
glow_text(im,(540,720),"?",F(FL,320),RED)
d=ImageDraw.Draw(im); d.rounded_rectangle((260,960,820,1080),30,fill=RED); d.text((540,1020),"संपर्क टूटा",font=F(FD,80),fill=WHITE,anchor="mm")
mtext(d,(540,1200),"परिवार की PM से गुहार",60,YEL)
im.convert("RGB").save("img/n06.jpg",quality=92)
# 08 Yamuna search
im=bg((10,30,50),(4,10,20)); d=ImageDraw.Draw(im)
for k in range(8):
    y=700+k*60; pts=[(x,y+18*math.sin(x/60+k)) for x in range(0,W+20,20)]
    d.line(pts,fill=(60,140,200),width=6)
d.polygon([(330,650),(750,650),(690,720),(390,720)],fill=(240,110,40)); d.rectangle((520,560,540,650),fill=(230,230,230))
d.ellipse((440,180,640,380),outline=YEL,width=18); d.line([(610,350),(720,460)],fill=YEL,width=26)
glow_text(im,(540,1200),"6 दिन से तलाश जारी",F(FD,80),YEL)
im.convert("RGB").save("img/n08.jpg",quality=92)
# 09 blur face in corridor photo
ph=Image.open("/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/library/11-Generic/edu_medical-college-corridor_01_photo_realface.jpg").convert("RGB")
box=(690,270,800,390); reg=ph.crop(box).filter(ImageFilter.GaussianBlur(22)); ph.paste(reg,box); ph.save("img/n09.jpg",quality=92)
