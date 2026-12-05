from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, sys
W,H=1080,1920
FD="/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"; FL="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
RED=(206,17,38); DRED=(150,8,22); YEL=(255,214,0); WHITE=(255,255,255); BLACK=(20,20,20); SAF=(255,140,0); GRN=(19,136,8)
im=Image.new("RGB",(W,H),(246,246,248)); d=ImageDraw.Draw(im)
# soft radial glow
g=Image.new("L",(W,H),0); ImageDraw.Draw(g).ellipse((-200,300,W+200,1500),fill=255); g=g.filter(ImageFilter.GaussianBlur(200))
im.paste(Image.new("RGB",(W,H),(255,255,255)),(0,0),g)
d=ImageDraw.Draw(im)
# tricolor swooshes
def swoosh(y0,amp,thick,col,flip=False,phase=0):
    pts=[]
    for x in range(-20,W+21,10):
        y=y0+amp*math.sin((x/W)*math.pi*1.2+phase)
        pts.append((x,y))
    for i in range(len(pts)-1):
        d.line([pts[i],pts[i+1]],fill=col,width=thick)
swoosh(60,40,34,SAF,phase=0.2); swoosh(100,40,18,WHITE,phase=0.2); swoosh(125,40,30,GRN,phase=0.2)
swoosh(1840,-35,30,SAF,phase=1.0); swoosh(1875,-35,16,WHITE,phase=1.0); swoosh(1900,-35,30,GRN,phase=1.0)
# logo + channel name
lg=Image.open("reels/brand/logo.png").convert("RGBA").resize((190,190))
im.paste(lg,(W//2-95,170),lg)
d.text((W//2,395),"Cockroach Biceps",font=F(FL,58),fill=DRED,anchor="mm")
d.text((W//2,452),"संवाद से समाधान तक",font=F(FD,38),fill=(90,90,90),anchor="mm")
# headline banner (slanted red with shadow)
def slab(y,h,col,skew=40,x0=0,x1=W):
    return [(x0+skew,y),(x1,y),(x1-skew,y+h),(x0,y+h)]
d.polygon([(p[0]+10,p[1]+12) for p in slab(520,280,(0,0,0))],fill=(170,170,170))
d.polygon(slab(520,280,RED),fill=RED)
d.polygon(slab(520,16,DRED),fill=DRED)
d.text((W//2,610),"परिसीमन बिल",font=F(FD,120),fill=WHITE,anchor="mm",stroke_width=4,stroke_fill=DRED)
d.text((W//2,730),"लोकसभा से पास!",font=F(FD,112),fill=YEL,anchor="mm",stroke_width=5,stroke_fill=DRED)
# photo panel
py0,py1=840,1300
pan=Image.open("parlf.png").convert("RGB")
s=max(W/pan.width,(py1-py0)/pan.height); pan=pan.resize((int(pan.width*s)+1,int(pan.height*s)+1))
pan=pan.crop(((pan.width-W)//2,(pan.height-(py1-py0))//2,(pan.width-W)//2+W,(pan.height-(py1-py0))//2+(py1-py0)))
im.paste(pan,(0,py0)); d=ImageDraw.Draw(im)
d.rectangle((0,py0,W,py0+10),fill=YEL); d.rectangle((0,py1-10,W,py1),fill=YEL)
# Om Birla real file photo, left, circular with ring
por=Image.open(sys.argv[1]).convert("RGB"); sd=min(por.size); por=por.crop(((por.width-sd)//2,0,(por.width-sd)//2+sd,sd)).resize((360,360))
m=Image.new("L",(360,360),0); ImageDraw.Draw(m).ellipse((0,0,360,360),fill=255)
cx,cy=230,1070
d.ellipse((cx-196,cy-196,cx+196,cy+196),fill=WHITE); d.ellipse((cx-190,cy-190,cx+190,cy+190),fill=RED)
im.paste(por,(cx-180,cy-180),m); d=ImageDraw.Draw(im)
d.rounded_rectangle((cx-150,cy+150,cx+150,cy+205),14,fill=BLACK); d.text((cx,cy+177),"Om Birla",font=F(FL,36),fill=WHITE,anchor="mm")
d.text((cx,cy-210),"फ़ाइल फोटो",font=F(FD,26),fill=WHITE,anchor="mm",stroke_width=3,stroke_fill=BLACK)
# "पास" stamp, right
st=Image.new("RGBA",(470,230),(0,0,0,0)); sdr=ImageDraw.Draw(st)
sdr.rounded_rectangle((10,10,460,220),26,fill=(255,255,255,235),outline=RED,width=12)
sdr.text((175,115),"पास",font=F(FD,120),fill=RED,anchor="mm")
sdr.ellipse((300,50,430,180),fill=RED); sdr.line([(330,118),(357,148),(405,85)],fill=WHITE,width=18)
st=st.rotate(10,expand=True,resample=Image.BICUBIC)
im.paste(st,(560,960),st); d=ImageDraw.Draw(im)
# बड़ी खबर slab
d.polygon(slab(1350,130,BLACK,skew=50,x0=150,x1=930),fill=BLACK)
d.polygon(slab(1340,130,RED,skew=50,x0=170,x1=910),fill=RED)
for k in range(3):
    d.polygon([(90+k*28,1470),(110+k*28,1470),(150+k*28,1340),(130+k*28,1340)],fill=RED if k%2 else BLACK)
    d.polygon([(W-150-k*28+20,1470),(W-130-k*28+20,1470),(W-90-k*28+20,1340),(W-110-k*28+20,1340)],fill=RED if k%2 else BLACK)
d.text((W//2,1400),"बड़ी खबर",font=F(FD,100),fill=WHITE,anchor="mm")
# white info box
d.rounded_rectangle((60,1510,W-60,1770),26,fill=(200,200,200)); d.rounded_rectangle((52,1500,W-68,1760),26,fill=WHITE,outline=RED,width=8)
d.rectangle((W//2-160,1494,W//2+160,1508),fill=RED)
d.text((W//2-8,1585),"लोकसभा में परिसीमन बिल पास",font=F(FD,70),fill=BLACK,anchor="mm")
# second line with colored numbers
parts=[("समर्थन में ",BLACK,FD),("363",GRN,FL),(",  विरोध में ",BLACK,FD),("166",RED,FL)]
fs=[F(p[2],76 if p[2]==FL else 66) for p in parts]; tw=sum(d.textlength(p[0],font=f) for p,f in zip(parts,fs)); x=W//2-8-tw/2
for p,f in zip(parts,fs):
    d.text((x,1685),p[0],font=f,fill=p[1],anchor="lm"); x+=d.textlength(p[0],font=f)
im.save(sys.argv[2],quality=93)
