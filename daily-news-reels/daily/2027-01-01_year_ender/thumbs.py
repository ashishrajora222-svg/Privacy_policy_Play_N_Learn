"""python3 thumbs.py <work dir with cut-outs and frames> <anchor picture (jpg+png)> <out dir> -> three 2560x1440 thumbnails for Rewind 2026"""
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D,AN,O=sys.argv[1]+'/',sys.argv[2],sys.argv[3]+'/'; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; os.makedirs(O,exist_ok=True)
K=2;W,H=1280*K,720*K;YEL,RED,WH,INK=(255,214,10),(222,22,36),(255,255,255),(14,14,20)
fnt=lambda n:ImageFont.truetype(R+'episode_chinakuri/fonts/Khand.ttf',int(n),layout_engine=ImageFont.Layout.RAQM)
yy=(np.arange(H)/H)[:,None]*np.ones((1,W)); xx=(np.arange(W)/W)[None]*np.ones((H,1))
def bgim(p,br=1.,sat=1.,blur=0,x=0,y=0,w=None):
    im=Image.open(p).convert('RGB'); w=w or im.width; im=im.crop((x,y,x+w,y+int(w*9/16))).resize((W,H),Image.LANCZOS)
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur*K))
    return ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(br)).enhance(sat).convert('RGBA')
def shade(im,al,c=(4,5,12)):
    g=np.zeros((H,W,4),np.uint8); g[...,:3]=c; g[...,3]=np.clip(al,0,1)*255; im.alpha_composite(Image.fromarray(g))
def T(im,x,y,s,n,col,box=None,mw=9999,st=10,a='l',glow=None):
    x,y,n,mw=x*K,y*K,n*K,mw*K
    while fnt(n).getlength(s)+(52*K if box else 0)>mw: n-=2
    f=fnt(n); w=f.getlength(s)+(52*K if box else 0); x-= {'l':0,'m':w/2,'r':w}[a]
    if glow:
        g=Image.new('RGBA',im.size,glow+(0,)); ImageDraw.Draw(g).text((x,y),s,font=f,fill=glow+(255,),anchor='ls',stroke_width=22*K); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(20*K)))
    d=ImageDraw.Draw(im)
    if box: d.rounded_rectangle((x,y-n*.94,x+w,y+n*.2),14*K,fill=box); d.text((x+26*K,y),s,font=f,fill=col,anchor='ls')
    else: d.text((x,y),s,font=f,fill=col,anchor='ls',stroke_width=st*K,stroke_fill=(0,0,0))
def person(im,q,x,y,h,line=6,flip=False):       # cut-out (RGBA) placed with its centre at x, top at y, height h, thin white line and soft shadow
    z=h*K/q.height; q=q.resize((round(q.width*z),round(q.height*z)),Image.LANCZOS)
    if flip: q=q.transpose(Image.FLIP_LEFT_RIGHT)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); L.paste(q,(round(x*K-q.width/2),y*K)); a=np.asarray(L)[...,3]
    o=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(line*K*2+1,)*2)),(0,0),1.5); s=cv2.GaussianBlur(o,(0,0),16*K)
    for m,c,k in((s,(0,0,0),.85),(o,(255,255,255),1)): g=np.zeros((H,W,4),np.uint8); g[...,:3]=c; g[...,3]=(m*k).astype(np.uint8); im.alpha_composite(Image.fromarray(g))
    im.alpha_composite(L)
def page(big,sub,w,h,rot=0):       # tear-off calendar page
    P=Image.new('RGBA',((w+80)*K,(h+80)*K),(0,0,0,0)); d=ImageDraw.Draw(P); a,b=40*K,40*K; w,h=w*K,h*K
    d.rounded_rectangle((a+8*K,b+12*K,a+w+8*K,b+h+12*K),16*K,fill=(0,0,0,150)); P=P.filter(ImageFilter.GaussianBlur(8*K)); d=ImageDraw.Draw(P)
    d.rounded_rectangle((a,b,a+w,b+h),16*K,fill=(248,244,234)); d.rounded_rectangle((a,b,a+w,b+h*.27),16*K,fill=RED); d.rectangle((a,b+h*.18,a+w,b+h*.27),fill=RED)
    for u in(.25,.75): d.rounded_rectangle((a+w*u-7*K,b-18*K,a+w*u+7*K,b+22*K),7*K,fill=(60,60,66))
    n=w*.5
    while fnt(n).getlength(big)>w*.88: n-=2
    d.text((a+w/2,b+h*.225),sub,font=fnt(h*.2),fill=WH,anchor='ms'); d.text((a+w/2,b+h*.80),big,font=fnt(n),fill=INK,anchor='ms'); return P.rotate(rot,Image.BICUBIC,expand=True)
def put(im,P,x,y): im.alpha_composite(P,(round(x*K-P.width/2),round(y*K-P.height/2)))
def logo(im,x,y,n): im.alpha_composite(Image.open(R+'brand/logo_v2_1024.png').convert('RGBA').resize((n*K,n*K),Image.LANCZOS),(x*K,y*K))
def ai(im,x=1266,y=26): T(im,x,y,'सांकेतिक तस्वीर · AI',18,(225,225,230),st=2,a='r')
def save(im,n):
    q=95; im=im.convert('RGB')
    while True:
        im.save(O+n+'.jpg',quality=q,subsampling=0)
        if os.path.getsize(O+n+'.jpg')<1.95e6: break
        q-=2
    print(n,q,os.path.getsize(O+n+'.jpg'))
mo,ra=Image.open(D+'modi_c.png'),Image.open(D+'rahul_c.png'); ra=ra.crop((0,0,ra.width,int(ra.height*.86))); mo=mo.crop((0,0,mo.width,int(mo.height*.86)))
c=cv2.imread(AN+'.jpg')[...,::-1]; al=cv2.imread(AN+'.png',0); an=Image.fromarray(np.dstack([c,al])); an=an.crop(an.getbbox() if False else (0,)+(np.where((al>127).sum(1)>30)[0][0],)+(al.shape[1],al.shape[0]))
# A: two leaders, the calendar between them
im=bgim(D+'f_01_calendar_3.6.png',.62,.9,2); shade(im,np.clip((yy-.70)/.2,0,1)*.9); shade(im,np.clip((.30-yy)/.2,0,1)*.75)
person(im,mo,236,150,600); person(im,ra,1050,150,600); put(im,page('2026','REWIND',300,290,-3),640,400)
T(im,640,136,'पूरे साल का हिसाब',136,YEL,mw=1010,a='m',glow=(120,20,0)); T(im,640,694,'जवाब कौन देगा?',120,WH,RED,mw=760,a='m'); logo(im,16,12,88); save(im,'Thumb_A')
# B: anchor with the flying pages
im=bgim(D+'f_01_calendar_3.6.png',.80,1.05); shade(im,np.clip((xx-.36)/.16,0,1)*.80); shade(im,np.clip((yy-.8)/.2,0,1)*.6)
person(im,an,300,70,650); T(im,900,300,'2026',330,YEL,mw=660,a='m',glow=(150,40,0)); T(im,900,452,'REWIND',150,WH,RED,mw=640,a='m'); T(im,905,640,'सवाल ज़िंदा हैं!',150,WH,mw=670,a='m',glow=(0,0,0)); logo(im,16,12,88); save(im,'Thumb_B')
# C: the student and the number
im=bgim(D+'f_09_student_2.png',1.18,1.1,0,0,0,None); shade(im,np.clip((xx-.44)/.16,0,1)*.88); shade(im,np.clip((yy-.72)/.24,0,1)*.7)
T(im,920,196,'22 लाख बच्चे',170,WH,mw=640,a='m',glow=(0,40,120)); T(im,920,372,'paper बिका',170,YEL,mw=600,a='m',glow=(120,60,0)); T(im,920,556,'आरोपी अफ़सर: 0',190,WH,RED,mw=620,a='m'); T(im,920,676,'2026 REWIND',96,INK,YEL,mw=520,a='m'); logo(im,16,12,88); ai(im); save(im,'Thumb_C')
