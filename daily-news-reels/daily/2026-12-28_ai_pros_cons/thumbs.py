"""python3 thumbs.py <robot image> <out dir> -> three 2560x1440 thumbnails. Bank names on the signs become a plain BANK."""
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
SRC,O=sys.argv[1],sys.argv[2]+'/'; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; os.makedirs(O,exist_ok=True)
K=2;W,H=1280*K,720*K;YEL,RED,WH,INK=(255,214,10),(222,22,36),(255,255,255),(14,14,20)
fnt=lambda n:ImageFont.truetype(R+'episode_chinakuri/fonts/Khand.ttf',int(n),layout_engine=ImageFont.Layout.RAQM)
def clean():
    a=cv2.imread(SRC) if not SRC.endswith('webp') else cv2.cvtColor(np.array(Image.open(SRC).convert('RGB')),cv2.COLOR_RGB2BGR)
    # inner logo area of each sign, clockwise from top-left
    for q,c in (([(84,82),(268,130),(266,222),(82,196)],(255,190,90)),([(350,142),(616,222),(614,302),(348,240)],(90,120,255)),([(1072,226),(1296,176),(1296,258),(1072,308)],(255,170,90)),([(1356,170),(1606,92),(1606,186),(1358,262)],(200,110,255))):
        q=np.float32(q); m=np.zeros(a.shape[:2],np.uint8); cv2.fillConvexPoly(m,np.int32(q),255)
        px=a[m>0]; dark=np.median(px[px.sum(1)<np.percentile(px.sum(1),45)],0); f=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.
        a=(a*(1-f)+dark*f).astype(np.uint8)
        w,h=int(np.linalg.norm(q[1]-q[0]))*4,int(np.linalg.norm(q[3]-q[0]))*4; t=Image.new('L',(w,h),0); ImageDraw.Draw(t).text((w/2,h/2),'BANK',font=fnt(min(h*.95,.88*w/fnt(100).getlength('BANK')*100)),fill=255,anchor='mm')
        t=cv2.warpPerspective(np.array(t),cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),q),(a.shape[1],a.shape[0]),flags=cv2.INTER_AREA)
        g=cv2.GaussianBlur(t,(0,0),7)[...,None]/255.; t=t[...,None]/255.; a=np.clip(a+np.array(c)*g*.6,0,255); a=(a*(1-t)+np.array((250,245,240))*t).astype(np.uint8)
    return Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
base=clean()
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
im=crop(0,0,1672); shade(im,np.clip((yy-.52)/.30,0,1)*.86); 
T(im,640,462,'AI',170,WH,mw=400,a='m',glow=(230,20,30))
T(im,34,652,'वरदान है',190,YEL,mw=560,glow=(120,80,0)); T(im,1246,646,'या विनाश?',182,WH,RED,mw=610,a='r'); logo(im,392,8,84); save(im,'Thumb_A')
# B: text on the left, robot on the right
im=crop(330,0,1342); im2=Image.new('RGBA',(W,H),(4,5,12,255)); im2.paste(im,(330*K//1,0)); im=im2; shade(im,np.clip((.63-xx)/.13,0,1)*1.0)
T(im,40,232,'AI',250,WH,mw=560,glow=(230,20,30)); T(im,36,430,'वरदान है',190,YEL,mw=600); T(im,36,640,'या विनाश?',190,WH,RED,mw=640); logo(im,1172,16,92); save(im,'Thumb_B')
# C: bank attack first, then the question
im=crop(0,0,1672); shade(im,np.maximum(np.clip((.34-yy)/.30,0,1)*.80,np.clip((yy-.60)/.24,0,1)*.90))
T(im,640,118,'बैंकों पर इतने हमले क्यों?',112,INK,YEL,mw=1010,a='m'); T(im,40,652,'AI वरदान',170,WH,mw=560,glow=(0,70,160)); T(im,1244,648,'या विनाश?',170,WH,RED,mw=600,a='r'); logo(im,1178,14,90); save(im,'Thumb_C')
