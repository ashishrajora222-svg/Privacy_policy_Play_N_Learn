"""python3 thumbs.py <footage dir> <out dir> -> two 1280x720 thumbnails"""
import sys,os,numpy as np,subprocess as sp
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
FT,O=sys.argv[1]+'/',sys.argv[2]+'/'; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; os.makedirs(O,exist_ok=True)
YEL,RED,WH,INK=(255,214,10),(222,22,36),(255,255,255),(14,14,20); K=2; W,H=1280*K,720*K
fnt=lambda n:ImageFont.truetype(R+'episode_chinakuri/fonts/Khand.ttf',int(n),layout_engine=ImageFont.Layout.RAQM)
def grab(f,t,vf):
    sp.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f,'-frames:v','1','-vf',vf,O+'t.png'],check=True); im=Image.open(O+'t.png').convert('RGB').copy(); os.remove(O+'t.png'); return im
def T(im,x,y,s,n,col,box=None,mw=9999,st=9):
    d=ImageDraw.Draw(im); x,y,n,mw=x*K,y*K,n*K,mw*K
    while fnt(n).getlength(s)+(56*K if box else 0)>mw: n-=2
    f=fnt(n); w=f.getlength(s)
    if box: d.rounded_rectangle((x,y-n*.80,x+w+56*K,y+n*.26),16*K,fill=box); d.text((x+28*K,y),s,font=f,fill=col,anchor='ls')
    else: d.text((x,y),s,font=f,fill=col,anchor='ls',stroke_width=st*K,stroke_fill=(0,0,0))
def logo(im,x,y,n): im.alpha_composite(Image.open(R+'brand/logo_v2_1024.png').convert('RGBA').resize((n*K,n*K),Image.LANCZOS),(x*K,y*K))
def save(im,n): im=im.convert('RGB').resize((1280,720),Image.LANCZOS); im.save(O+n+'.jpg',quality=95)
r=np.linspace(0,1,W)[None,:,None]*np.ones((H,1,1)); im=Image.fromarray((np.array([70,14,60])*(1-r)+np.array([24,8,40])*r).astype(np.uint8)).convert('RGBA')
p=grab(FT+'s1226.mp4',float(sys.argv[3]) if len(sys.argv)>3 else 41.4,'crop=480:590:590:20'); q=ImageEnhance.Brightness(p).enhance(1.28); q=ImageEnhance.Contrast(q).enhance(1.12); q=ImageEnhance.Color(q).enhance(1.18)
h=H/q.height; q=q.resize((int(q.width*h),H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,80,2)); m=Image.new('L',q.size,0); w=q.width; ImageDraw.Draw(m).polygon([(0,0),(w-1,0),(w-70*K,H),(0,H)],fill=255); im.paste(q,(0,0),m); ImageDraw.Draw(im).line([(w,0),(w-70*K,H)],fill=YEL,width=10*K)
T(im,612,104,'BJP के पूर्व विधायक बोले:',60,INK,YEL,mw=550)
T(im,604,262,'2047 तक',160,YEL,mw=660,st=10); T(im,604,398,'आरक्षण ख़त्म हो!',128,WH,mw=650,st=10)
T(im,580,524,'और जाति?',112,WH,mw=690,st=9); T(im,566,674,'किस दिन हटेगी?',140,WH,RED,mw=690); logo(im,1180,14,86); save(im,'Thumbnail_A')
im=grab(FT+'../ai/asansol.mp4',74,'crop=1670:940:0:0').resize((W,H),Image.LANCZOS); im=ImageEnhance.Brightness(im).enhance(1.18); im=ImageEnhance.Color(im).enhance(1.15).convert('RGBA')
G=np.zeros((H,W,4),np.uint8); yy=np.arange(H)/H; al=np.maximum(np.clip((.36-yy)/.36,0,1)*.80,np.clip((yy-.60)/.25,0,1)*.88); G[...,3]=(al*255)[:,None]; im.alpha_composite(Image.fromarray(G))
T(im,36,128,'दलित दूल्हे',124,WH,mw=640,st=9); T(im,36,250,'की बारात',124,WH,mw=640,st=9); T(im,36,548,'police के पहरे में!',104,INK,YEL,mw=900); T(im,36,686,'जाति किस दिन हटेगी?',116,WH,RED,mw=1000); logo(im,1176,16,88)
d=ImageDraw.Draw(im); f=fnt(26*K); t='सांकेतिक तस्वीर · AI'; w=f.getlength(t); d.rounded_rectangle((W-w-34*K,H-44*K,W-14*K,H-8*K),6*K,fill=(0,0,0,190)); d.text((W-w-24*K,H-18*K),t,font=f,fill=WH,anchor='ls'); save(im,'Thumbnail_B')
