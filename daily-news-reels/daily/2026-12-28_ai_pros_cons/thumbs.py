"""python3 thumbs.py <robot image> <out dir> -> three 2560x1440 thumbnails. Bank names stay as in the image (chairperson, 28 Dec)."""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
SRC,O=sys.argv[1],sys.argv[2]+'/'; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; os.makedirs(O,exist_ok=True)
K=2;W,H=1280*K,720*K;YEL,RED,WH,INK=(255,214,10),(222,22,36),(255,255,255),(14,14,20)
fnt=lambda n:ImageFont.truetype(R+'episode_chinakuri/fonts/Khand.ttf',int(n),layout_engine=ImageFont.Layout.RAQM)
base=Image.open(SRC).convert('RGB')
def crop(x,y,w):
    im=base.crop((x,y,x+w,y+int(w*9/16))).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2)); return ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.08)).enhance(1.06).convert('RGBA')
def shade(im,al,c=(4,5,12)):
    g=np.zeros((H,W,4),np.uint8); g[...,:3]=c; g[...,3]=np.clip(al,0,1)*255; im.alpha_composite(Image.fromarray(g))
def T(im,x,y,s,n,col,box=None,mw=9999,st=10,a='l',glow=None):
    x,y,n,mw=x*K,y*K,n*K,mw*K
    while fnt(n).getlength(s)+(52*K if box else 0)>mw: n-=2
    f=fnt(n); w=f.getlength(s)+(52*K if box else 0); x-= {'l':0,'m':w/2,'r':w}[a]
    if glow:
        g=Image.new('RGBA',im.size,glow+(0,)); ImageDraw.Draw(g).text((x,y),s,font=f,fill=glow+(255,),anchor='ls',stroke_width=22*K); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(20*K)))
    d=ImageDraw.Draw(im)
    if box: d.rounded_rectangle((x,y-n*.94,x+w,y+n*.16),14*K,fill=box); d.text((x+26*K,y),s,font=f,fill=col,anchor='ls')
    else: d.text((x,y),s,font=f,fill=col,anchor='ls',stroke_width=st*K,stroke_fill=(0,0,0))
def logo(im,x,y,n): im.alpha_composite(Image.open(R+'brand/logo_v2_1024.png').convert('RGBA').resize((n*K,n*K),Image.LANCZOS),(x*K,y*K))
def save(im,n):
    q=95; im=im.convert('RGB')
    while True:
        im.save(O+n+'.jpg',quality=q,subsampling=0)
        if os.path.getsize(O+n+'.jpg')<1.95e6: break
        q-=2
    print(n,q,os.path.getsize(O+n+'.jpg'))
yy=(np.arange(H)/H)[:,None]*np.ones((1,W)); xx=(np.arange(W)/W)[None]*np.ones((H,1))
# A: robot in the middle, the question across the bottom
im=crop(0,0,1672); shade(im,np.clip((yy-.60)/.24,0,1)*.88)
T(im,30,676,'AI वरदान है',160,YEL,mw=600,glow=(120,80,0)); T(im,1250,664,'या विनाश?',160,WH,RED,mw=560,a='r'); logo(im,436,2,74); save(im,'Thumb_A')
# B: text on the left, robot on the right
im=crop(0,0,1672); im2=Image.new('RGBA',(W,H),(4,5,12,255)); im2.paste(im,(228*K,0)); im=im2; shade(im,np.maximum(np.clip((.60-xx)/.10,0,1),np.clip((.595-xx)/.035,0,1)*np.clip((.56-yy)/.24,0,1)))
T(im,40,232,'AI',250,WH,mw=560,glow=(230,20,30)); T(im,36,430,'वरदान है',190,YEL,mw=600); T(im,36,640,'या विनाश?',190,WH,RED,mw=640); logo(im,616,10,92); save(im,'Thumb_B')
# C: bank attack line, then the question
im=crop(0,0,1672); shade(im,np.clip((yy-.56)/.22,0,1)*.93)
T(im,640,526,'बैंकों पर इतने हमले क्यों?',90,INK,YEL,mw=900,a='m'); T(im,60,684,'AI वरदान',146,WH,mw=560,glow=(0,70,160)); T(im,1215,680,'या विनाश?',134,WH,RED,mw=600,a='r'); logo(im,436,2,74); save(im,'Thumb_C')
