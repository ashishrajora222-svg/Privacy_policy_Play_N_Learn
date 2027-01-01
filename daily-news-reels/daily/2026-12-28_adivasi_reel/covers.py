"""RAW=<dir> python3 covers.py <clips dir> <out dir> -> two 1080x1920 covers for the reel (needed parts inside y 150-1450)"""
import sys,os
A3=sys.argv[1:]; H1=os.path.dirname(os.path.abspath(__file__)); sys.argv=['reel.py','none']; __file__=H1+'/reel.py'; exec(open(__file__).read().rsplit("m=A9[0]",1)[0])
f=shot(src(SEG[53],round(SEG[53]['d']*F*.45))); c,a=key(f); a=tidy(a); c=look(c); r=np.where((a>.5).sum(1)>40)[0][0]; cx=int(np.where((a[r+20:r+220]>.5).sum(0)>60)[0].mean())
_c=open(H1+'/../../episode_jaati/covers.py').read(); H0=H1+'/../../episode_jaati'; _A=A3; exec(_c[_c.index('import subprocess as sp'):_c.index('# cover 1')])
def face(im,q,x0,y0,w,h,l=60,rr=0):
    q=ImageEnhance.Color(ImageEnhance.Brightness(q).enhance(1.14)).enhance(1.1).resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2)); X=np.arange(w); m=np.ones((h,w))
    if l: m*=np.clip(X/l,0,1)
    if rr: m*=np.clip(X[::-1]/rr,0,1)
    m*=np.clip(np.minimum(np.arange(h),np.arange(h)[::-1])/36,0,1)[:,None]; im.paste(q,(x0,y0),Image.fromarray((m*255).astype(np.uint8)))
# 1: the two leaders above, anchor below between them
RGf,RJf,ADf=FT+'rij.mp4',FT+'rij.mp4',FT+'adi.mp4'
im=Image.new('RGBA',(W,H),(20,10,20,255)); face(im,grab(RGf,29.2,'crop=400:430:340:242'),0,470,560,602,0,60); face(im,grab(RJf,199.0,'crop=500:538:540:193'),520,470,560,602,60,0)
T(im,'आदिवासी',312,158,IK,YL,cx=560,mw=640); T(im,'या वनवासी?',474,112,WT,RD,cx=560,mw=640)
cutout(im,540,1160,420,760,120,960)
T(im,'नाम पर 13 घंटे बहस,',1264,112); T(im,'ज़मीन पर कब?',1420,144,WT,RD); fin(im,'A')
# 2: the family in front of their house, anchor on the left
im=base(grab(ADf,15.2,'crop=936:1100:72:330'),480,1180,1.12,60); 
T(im,'नाम पर 13 घंटे बहस!',410,104,IK,YL,cx=590,mw=860); cutout(im,226,1180,440,760,0,640); T(im,'ज़मीन के 10 लाख दावे',1278,104); T(im,'अब भी लटके हैं!',1424,124,WT,RD); fin(im,'B',1100)
