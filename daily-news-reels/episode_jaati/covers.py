"""RAW=<dir> python3 covers.py <footage dir> <out dir> -> four 1080x1920 Shorts covers (needed parts inside y 150-1450)"""
import sys,os
_A=sys.argv[1:]; H0=os.path.dirname(os.path.abspath(__file__)); __file__=H0+'/full.py'; sys.argv=['full.py','none']
exec(open(__file__).read().rsplit("if __name__=='__main__'",1)[0])
f=shot(243.97); c,a=key(f); a=tidy(a); c=look(c); r=np.where((a>.5).sum(1)>40)[0][0]; cx=int(np.where((a[r+20:r+220]>.5).sum(0)>60)[0].mean())
import subprocess as sp
from PIL import ImageFilter,ImageEnhance
FT,O=_A[0]+'/',_A[1]+'/'; RT=H0+'/../'; W,H=1080,1920; YL,RD,WT,IK=(255,214,10),(222,22,36),(255,255,255),(14,14,20)
fo=lambda n:ImageFont.truetype(RT+'episode_chinakuri/fonts/Khand.ttf',int(n),layout_engine=ImageFont.Layout.RAQM)
def grab(f,t,vf):
    r=sp.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-vf',vf,'-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout; import io; return Image.open(io.BytesIO(r)).convert('RGB')
def T(im,s,y,n,col=WT,box=None,cx=540,mw=1000,st=9):
    d=ImageDraw.Draw(im); pad=56 if box else 0
    while fo(n).getlength(s)+pad>mw: n-=2
    f=fo(n); w=f.getlength(s)
    if box: d.rounded_rectangle((cx-w/2-28,y-n*.92,cx+w/2+28,y+n*.26),16,fill=box); d.text((cx-w/2,y),s,font=f,fill=col,anchor='ls')
    else: d.text((cx-w/2,y),s,font=f,fill=col,anchor='ls',stroke_width=st,stroke_fill=(0,0,0))
def base(p,y0,y1,br=1.15,edge=90,top=False):
    p=ImageEnhance.Color(ImageEnhance.Brightness(p).enhance(br)).enhance(1.12); h=y1-y0; s=max(W/p.width,h/p.height); p=p.resize((round(p.width*s),round(p.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2)); x=(p.width-W)//2; y=0 if top else (p.height-h)//2; p=p.crop((x,y,x+W,y+h))
    m=np.clip(np.minimum(np.arange(h),np.arange(h)[::-1])/edge,0,1)[:,None]*np.ones((1,W)); im=Image.new('RGBA',(W,H),(10,8,16,255)); im.paste(p,(0,y0),Image.fromarray((m*255).astype(np.uint8))); return im
def anchor(im,x,y,n=200):
    z=3; h=560; q=np.asarray(c,np.float32); al=(a if a.ndim==3 else a[...,None]); q=q*al+np.array([24,86,104])*(1-al); q=Image.fromarray(q.clip(0,255).astype(np.uint8)).crop((cx-h//2,r-55,cx+h//2,r-55+h)).resize((n*z,n*z),Image.LANCZOS); m=Image.new('L',(n*z,n*z),0); ImageDraw.Draw(m).ellipse((0,0,n*z-1,n*z-1),fill=255); o=Image.new('RGBA',(n*z,n*z),(0,0,0,0)); o.paste(q,(0,0),m); ImageDraw.Draw(o).ellipse((6,6,n*z-7,n*z-7),outline=YL,width=8*z); im.alpha_composite(o.resize((n,n),Image.LANCZOS),(x,y))
def cutout(im,x,bot,h,span=700,x0=0,x1=W):   # head and shoulders with a white outline: head centre x, bottom edge, height; span = source rows shown
    z=h/span; w=round((x1-x0)/z); al=(a if a.ndim==2 else a[...,0]).astype(np.float32); M=np.float32([[z,0,x-x0-cx*z],[0,z,-(r-14)*z]]); n=(x1-x0,h)
    q=cv2.warpAffine(np.asarray(c).astype(np.uint8),M,n,flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); m=cv2.warpAffine(al,M,n,flags=cv2.INTER_LINEAR); m=np.clip((m-.25)/.6,0,1)
    k,lb,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); m=m*(lb==1+st[1:,4].argmax()) if k>1 else m
    o=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),1.2); q=q.astype(np.float32); q=q*m[...,None]+255*(1-m[...,None])
    f=np.clip((h-np.arange(h))/46,0,1)[:,None]; sh=Image.fromarray((cv2.GaussianBlur(o,(0,0),12)*150*f).astype(np.uint8)); im.paste((0,0,0),(x0+6,bot-h+6),sh); im.paste(Image.fromarray(q.clip(0,255).astype(np.uint8)),(x0,bot-h),Image.fromarray((o*f*255).clip(0,255).astype(np.uint8)))
def fin(im,n,ai=None):
    im.alpha_composite(Image.open(RT+'brand/logo_v2_1024.png').convert('RGBA').resize((104,104),Image.LANCZOS),(40,150))
    if ai: d=ImageDraw.Draw(im); g=fo(30); t='सांकेतिक तस्वीर · AI'; w=g.getlength(t); d.rounded_rectangle((W-w-46,ai,W-18,ai+44),8,fill=(0,0,0,200)); d.text((W-w-32,ai+32),t,font=g,fill=WT,anchor='ls')
    im.convert('RGB').save(O+f'Cover_Short{n}.jpg',quality=95)
# cover 1: anchor cut-out on the left, Karwariya on the right
im=base(Image.new('RGB',(1080,620),(62,22,74)),500,1120,1.0,40); q=ImageEnhance.Color(ImageEnhance.Brightness(grab(FT+'s1226.mp4',41.4,'crop=436:434:616:14')).enhance(1.28)).enhance(1.12).resize((623,620),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2)); m=np.clip(np.arange(623)/120,0,1)[None,:]*np.clip(np.minimum(np.arange(620),np.arange(620)[::-1])/40,0,1)[:,None]; im.paste(q,(457,500),Image.fromarray((m*255).astype(np.uint8)))
cutout(im,262,1120,560,760,0,800); T(im,'BJP के पूर्व विधायक बोले:',340,84); T(im,'2047 तक आरक्षण ख़त्म हो!',456,104,IK,YL); T(im,'Udaybhan Karwariya',1084,52,WT,(20,20,28),cx=846,mw=440); T(im,'तो फिर इस देश से',1222,100); T(im,'जाति किस दिन हटेगी?',1362,128,WT,RD); fin(im,1)
if os.environ.get('ONLY1'): sys.exit()
im=base(grab(FT+'../ai/asansol.mp4',74,'crop=1586:940:0:0'),500,1140,1.2)
T(im,'दलित दूल्हे की बारात',350,112); T(im,'police के पहरे में!',480,116,IK,YL); cutout(im,246,1140,440,760,0,700); T(im,'शादी के दिन बैंड-बाजा नहीं,',1212,92); T(im,'थाने के चक्कर!',1360,140,WT,RD); fin(im,2,560)
im=base(grab(FT+'ai6.mp4',9,'crop=1670:940:0:0'),530,1130,1.05)
T(im,'सुबह: जाति हटाने का अध्यादेश',340,92,IK,YL); T(im,'दोपहर: पार्टियों में मातम!',480,112,WT,RD); cutout(im,200,1130,430,760,0,700); T(im,'अब ticket किस आधार पर बाँटें?',1212,88); T(im,'काम देखना पड़ेगा!',1350,132,IK,YL); fin(im,3,590)
A_=Image.open(FT+'amb.jpg').convert('RGB'); im=base(A_.crop((900,0,1229,300)).filter(ImageFilter.GaussianBlur(60)),510,1100,1.0,30); q=A_.crop((0,30,1229,1330)); q=q.resize((round(q.width*590/q.height),590),Image.LANCZOS); m=np.clip(np.minimum(np.arange(q.width),np.arange(q.width)[::-1])/50,0,1)[None,:]*np.clip(np.minimum(np.arange(590),np.arange(590)[::-1])/30,0,1)[:,None]; im.paste(q,(780-q.width//2,510),Image.fromarray((m*255).astype(np.uint8))); T(im,'“आरक्षण सिर्फ़ 10 साल के लिए था”',340,88); T(im,'आधी हक़ीक़त, आधा फ़साना!',466,108,IK,YL); cutout(im,250,1100,540,760,0,800); d=ImageDraw.Draw(im)
for x,k in((30,(18,70,92)),(550,(110,14,24))): d.rounded_rectangle((x,1110,x+500,1440),24,fill=k,outline=WT,width=4)
T(im,'लोकसभा, विधानसभा',1192,62,cx=280,mw=460,st=6); T(im,'की आरक्षित सीटें',1262,62,cx=280,mw=460,st=6); T(im,'25 January 2030 तक',1388,64,IK,YL,cx=280,mw=460); T(im,'नौकरी और पढ़ाई',1192,62,cx=800,mw=460,st=6); T(im,'का आरक्षण',1262,62,cx=800,mw=460,st=6); T(im,'कोई आख़िरी तारीख़ नहीं',1388,64,IK,YL,cx=800,mw=460); fin(im,4)
