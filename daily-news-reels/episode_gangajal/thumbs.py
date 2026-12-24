"""python3 thumbs.py -> 2 thumbnails 1280x720 + 5 reel covers 1080x1920 (Rahul Gandhi large, anchor small)"""
import os,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R='/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/'; Q='/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/gj/th/'; O=Q+'out/'; os.makedirs(O,exist_ok=True)
YEL,RED,WH,INK=(255,214,10),(222,22,36),(255,255,255),(14,14,20)
fnt=lambda n: ImageFont.truetype(R+'episode_chinakuri/fonts/Khand.ttf',n,layout_engine=ImageFont.Layout.RAQM)
def cut(name):
    if name=='calm': im=Image.open(Q+'r5.png').convert('RGBA')
    else:
        a=np.array(Image.open(Q+f'c_{name}.png').convert('RGBA')); h,w=a.shape[:2]; k=w/640
        if name=='f4': y,x=np.mgrid[0:h,0:w]/k; a[...,3][(y<372)&(x>306+np.clip(y-318,0,99)*1.62)&(y>314)]=0; lim=425
        else: lim=425
        a=a[:int(lim*k)]; im=Image.fromarray(a)
    im=im.crop(im.getchannel('A').getbbox()); c=ImageEnhance.Contrast(im.convert('RGB')).enhance(1.1); c=ImageEnhance.Color(c).enhance(1.12).filter(ImageFilter.UnsharpMask(3,70,2)); c.putalpha(im.getchannel('A')); return c
def bg(W,H,src,tint,cx,cy):
    im=Image.open(Q+src).convert('RGB').crop((0,0,int(Image.open(Q+src).width*.86),int(Image.open(Q+src).height*.86))); s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS); x=(im.width-W)//2; im=im.crop((x,0,x+W,H)).filter(ImageFilter.GaussianBlur(4))
    a=np.asarray(im,np.float32); g=a.mean(2,keepdims=True); a=(g*.6+a*.4)*np.array(tint)*.62; y,x=np.mgrid[0:H,0:W]; r=np.exp(-(((x-cx)/(W*.36 if W>H else W*.6))**2+((y-cy)/(H*.55 if W>H else H*.28))**2))[...,None]
    a=a*(1-.35*r)+r*np.array([205,40,30])*.75; return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
def person(im,c,h,cx,bot):
    c=c.resize((int(c.width*h/c.height),h),Image.LANCZOS); a=np.array(c.getchannel('A')); p=14; a2=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT); o=cv2.GaussianBlur(cv2.dilate(a2,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),(0,0),1.2)
    L=Image.new('RGBA',(o.shape[1],o.shape[0]),WH+(0,)); L.putalpha(Image.fromarray(o)); x,y=int(cx-c.width/2),int(bot-h); sh=Image.new('RGBA',L.size,(0,0,0,0)); sh.putalpha(Image.fromarray((o*.7).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(sh,(max(0,x-p+10),max(0,y-p+10))) if x>=0 else None
    T=Image.new('RGBA',im.size,(0,0,0,0)); T.paste(L,(x-p,y-p),L); im.alpha_composite(T); T=Image.new('RGBA',im.size,(0,0,0,0)); T.paste(c,(x,y),c); im.alpha_composite(T)
def anchor(im,cx,cy,r):
    a=np.array(Image.open(Q+'anch.png').convert('RGB')); sys.path.insert(0,R+'episode_gangajal'); g=a.astype(int); al=np.clip((34-(g[...,1]-np.maximum(g[...,0],g[...,2])))/22,0,1); a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+2); al=cv2.GaussianBlur(cv2.erode(al.astype(np.float32),np.ones((3,3))),(0,0),.8)
    top=np.where((al>.5).sum(1)>24)[0][0]; hx=int(np.where((al[top+20:top+150]>.5).sum(0)>40)[0].mean()); s=340; box=(hx-s//2,top-28,hx+s//2,top-28+s)
    f=Image.fromarray(np.dstack([a,(al*255).astype(np.uint8)])).crop(box).resize((2*r,2*r),Image.LANCZOS); b=Image.new('RGBA',(2*r,2*r),(24,92,116,255)); b.alpha_composite(f); m=Image.new('L',(8*r,8*r),0); ImageDraw.Draw(m).ellipse((0,0,8*r-1,8*r-1),fill=255); b.putalpha(m.resize((2*r,2*r),Image.LANCZOS))
    d=ImageDraw.Draw(im); d.ellipse((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=YEL); im.alpha_composite(b,(cx-r,cy-r))
def T(im,x,y,s,n,col,box=None,mw=9999,mid=False,st=8):
    d=ImageDraw.Draw(im)
    while fnt(n).getlength(s)+(56 if box else 0)>mw: n-=2
    f=fnt(n); w=f.getlength(s); x=x-w/2 if mid else x+(28 if box else 0); b=f.getbbox(s,anchor='ls')
    if box:
        d.rounded_rectangle((x-28,y-n*(.80 if im.width>im.height else .97),x+w+28,y+n*.26),16,fill=box); d.text((x,y),s,font=f,fill=col,anchor='ls')
    else: d.text((x,y),s,font=f,fill=col,anchor='ls',stroke_width=st,stroke_fill=(0,0,0))
def logo(im,x,y,n): im.alpha_composite(Image.open(R+'brand/logo_v2_1024.png').convert('RGBA').resize((n,n),Image.LANCZOS),(x,y))
def shade(im,box,horiz=False):
    pass
def save(im,n): im.convert('RGB').save(O+n+'.jpg',quality=93)
# ---- 16:9
W,H=1280,720
im=bg(W,H,'mine.png',(1,.95,.9),950,330); person(im,cut('f5'),640,960,H); 
T(im,44,86,'Rahul Gandhi का आरोप',62,INK,YEL); T(im,40,258,'हादसा नहीं,',178,WH,st=11); T(im,40,462,'हत्या है!',196,WH,RED); T(im,232,668,'42 मौतें!',120,YEL,st=10); anchor(im,124,616,82); logo(im,1172,18,90); save(im,'01_Video_16x9_A')
im=bg(W,H,'lota.png',(1.25,1.05,.8),330,330); person(im,cut('calm'),690,300,H)
T(im,600,150,'सड़क तो धो ली,',138,WH,mw=640,st=10); T(im,600,345,'मन का मैल',196,YEL,mw=640,st=12); T(im,600,520,'न धो पाए!',150,WH,RED,mw=450); T(im,600,660,'गंगाजल की राजनीति',70,WH,mw=430,st=8); anchor(im,1170,550,82); logo(im,18,18,90); save(im,'02_Video_16x9_B')
# ---- 9:16
W,H=1080,1920
import math
def ph(src,box,w,h):   # crop (fractions) -> cover-fit w x h, AI corner mark kept out by the crop
    im=Image.open(Q+src).convert('RGB'); a,b,c,d=box; im=im.crop((int(a*im.width),int(b*im.height),int(c*im.width),int(d*im.height))); k=max(w/im.width,h/im.height); im=im.resize((math.ceil(im.width*k),math.ceil(im.height*k)),Image.LANCZOS); x,y=(im.width-w)//2,(im.height-h)//2; return im.crop((x,y,x+w,y+h)).convert('RGBA')
def base(top=560,bot=1200,mid=None):
    im=Image.new('RGBA',(W,H),(12,10,16,255))
    if mid: im.alpha_composite(mid,(0,top-90))
    return im
def fade(im,y0,y1,up):
    G=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(G)
    for y in range(H):
        a=min(1,max(0,(y1-y)/(y1-y0))) if up else min(1,max(0,(y-y0)/(y1-y0))); g.line((0,y,W,y),fill=(12,10,16,int(255*a)))
    im.alpha_composite(G)
def tag(im,x,y,t='सांकेतिक तस्वीर · AI'):
    d=ImageDraw.Draw(im); f=fnt(30); w=f.getlength(t); d.rounded_rectangle((x-w-24,y,x,y+42),8,fill=(0,0,0,190)); d.text((x-w-12,y+31),t,font=f,fill=WH,anchor='ls')
def card(im,c,x,y,r,bw=12):
    k=Image.new('RGBA',(c.width+2*bw,c.height+2*bw),WH+(255,)); k.alpha_composite(c,(bw,bw)); k=k.rotate(r,expand=True,resample=Image.BICUBIC); im.alpha_composite(k,(x,y))
def lines(im,L):
    for q in L: T(im,540,*q,mid=True,mw=1000)
def bjp(im,cx,cy,w,h):   # party flag drawn as a graphic: saffron + green with a lotus
    f=Image.new('RGBA',(w*2,h*2),(255,130,20,255)); d=ImageDraw.Draw(f); d.rectangle((0,0,w*2//3,h*2),fill=(18,130,50)); x,y=w*2*.66,h*2*.60; r=h*.62
    for an in(-78,78,-52,52,-26,26,0):
        p=Image.new('RGBA',f.size,(0,0,0,0)); q=ImageDraw.Draw(p); P=[(x+math.sin(u)*r*.23*(1),y-r*.5+math.cos(u)*r*.5*(1 if math.cos(u)>0 else 1.15)) for u in [j*math.pi/40 for j in range(80)]]; q.polygon(P,fill=WH+(255,)); q.line(P+P[:1],fill=INK,width=7); f.alpha_composite(p.rotate(-an,center=(x,y),resample=Image.BICUBIC))
    d.line((x,y,x,y+r*.55),fill=INK,width=9); d.arc((x-r*.7,y-r*.1,x+r*.7,y+r*.5),20,160,fill=INK,width=9); f=f.resize((w,h),Image.LANCZOS); a=np.array(f); o=np.zeros((h+40,w,4),np.uint8)
    for j in range(w):
        dy=int(20+16*math.sin(j/w*2*math.pi)); o[dy:dy+h,j]=a[:,j]; o[dy:dy+h,j,:3]=np.clip(o[dy:dy+h,j,:3]*(1+.16*math.cos(j/w*2*math.pi)),0,255)
    im.alpha_composite(Image.fromarray(o),(int(cx-w/2),int(cy-h/2))); ImageDraw.Draw(im).rounded_rectangle((cx-w/2-12,cy-h/2-10,cx-w/2,cy+h/2+190),6,fill=(120,80,40))
def done(im,n,ax=140,ay=1080): anchor(im,ax,ay,90); logo(im,36,66,100); save(im,n)
# 1: the road being washed, and the man who asked
im=base(mid=ph('pour.png',(.02,0,.86,.9),W,860)); fade(im,470,640,True); fade(im,1040,1240,False); person(im,cut('f5'),560,790,1235); fade(im,1120,1240,False); tag(im,1056,600)
lines(im,[(285,'Rahul Gandhi सवाल पूछने आए,',92,WH),(390,'BJP समर्थकों ने सड़क',92,WH),(540,'गंगाजल से धो दी!',124,INK,YEL),(1320,'सड़क तो धुल जाएगी,',112,WH),(1445,'मज़दूरों के ख़ून का हिसाब',104,YEL),(1600,'नहीं धुलेगा!',140,WH,RED)]); done(im,'03_Reel1_9x16')
# 2: letter + miners + Rahul Gandhi
im=base(mid=ph('mine.png',(.05,0,.86,.86),W,860)); fade(im,470,600,True); fade(im,1080,1240,False); card(im,ph('letter.png',(.19,.36,.76,.93),430,330),24,610,5); person(im,cut('f5'),600,760,1235); fade(im,1130,1240,False); tag(im,1056,590)
lines(im,[(285,'11 December: ख़तरे की चिट्ठी',94,INK,YEL),(400,'13 December: खदान में धमाका',88,WH),(540,'42 मज़दूरों की मौत!',122,WH,RED),(1320,'Rahul Gandhi का आरोप:',88,WH),(1440,'“...इन लोगों की हत्या की गई है”',98,INK,YEL),(1572,'चिट्ठी के बाद खदान क्यों नहीं रुकी?',92,WH)]); done(im,'04_Reel2_9x16')
# 3: one Gangajal, two results
im=base(mid=ph('pour.png',(.12,0,.86,.95),W,860)); fade(im,520,640,True); fade(im,1080,1240,False); tag(im,1056,620)
lines(im,[(315,'गंगाजल एक ही है,',124,WH),(500,'असर अलग-अलग!',150,INK,YEL)]); d=ImageDraw.Draw(im)
for x0,c,ls in [(28,(18,74,96),[(1250,'विपक्ष',104,YEL,None),(1360,'गंगाजल छिड़के',88,WH,None),(1530,'तो FIR!',136,INK,YEL)]),(552,(120,16,28),[(1250,'सत्ता के समर्थक',90,YEL,None),(1360,'गंगाजल छिड़कें',88,WH,None),(1530,'तो शुद्धिकरण!',104,INK,YEL)])]:
    d.rounded_rectangle((x0,1130,x0+500,1600),26,fill=c,outline=WH,width=5)
    for y,t,z,col,bx in ls: T(im,x0+250,y,t,z,col,bx,mw=462,mid=True,st=6)
done(im,'05_Reel3_9x16',140,1010)
# 4: Ambedkar 1927 | Rahul Gandhi 2026
im=base(); L=ph('amb.jpg',(0,0,1,1),534,780); g=np.asarray(L.convert('L'),np.float32)[...,None]/255; L=Image.fromarray(np.clip(np.concatenate([g*255,g*226,g*178],2),0,255).astype(np.uint8)).convert('RGBA'); im.alpha_composite(L,(0,440))
P=bg(W,H,'pour.png',(1.1,.95,.8),540,800); person(P,cut('f5'),620,545,1220); P=P.crop((250,440,250+534,1220)); im.alpha_composite(P,(546,440)); ImageDraw.Draw(im).rectangle((534,440,546,1220),fill=YEL); fade(im,400,520,True); fade(im,1120,1220,False)
T(im,540,310,'पानी पिया, तो तालाब अपवित्र!',104,WH,mid=True,mw=1000); T(im,540,430,'सवाल पूछा, तो सड़क अपवित्र!',104,YEL,mid=True,mw=1000); d=ImageDraw.Draw(im)
for x0,c,ls in [(20,(92,62,30),[(1250,'1927, Mahad',84,INK,YEL),(1345,'Dr. Ambedkar और',74,WH,None),(1425,'दलितों ने पानी पिया',74,WH,None),(1560,'तालाब का “शुद्धिकरण”',84,WH,RED)]),(550,(120,16,28),[(1250,'2026, Asansol',84,INK,YEL),(1345,'Rahul Gandhi ने',74,WH,None),(1425,'सवाल पूछा',74,WH,None),(1560,'सड़क का “शुद्धिकरण”',84,INK,YEL)])]:
    d.rounded_rectangle((x0,1150,x0+510,1620),26,fill=c,outline=WH,width=5)
    for y,t,z,col,bx in ls: T(im,x0+255,y,t,z,col,bx,mw=478,mid=True,st=5)
done(im,'06_Reel4_9x16',540,1050)
# 5: RSS and BJP, not Rahul Gandhi
im=base(mid=ph('rss.jpg',(0,.175,1,.645),W,900)); fade(im,470,590,True); fade(im,1120,1250,False); bjp(im,865,745,300,200); T(im,210,760,'RSS',110,INK,YEL,mid=True); T(im,865,960,'BJP',110,INK,YEL,mid=True); tag(im,1056,600)
lines(im,[(285,'1978: दलित रक्षा मंत्री Jagjivan Ram ने',84,WH),(395,'मूर्ति का अनावरण किया,',96,WH),(530,'मूर्ति गंगाजल से धोई गई!',104,INK,YEL),(1320,'2026: Rahul Gandhi जहाँ से गुज़रे,',88,WH),(1430,'वो सड़क गंगाजल से धोई गई!',96,YEL),(1590,'सोच पुरानी, मुखौटा नया!',116,WH,RED)]); done(im,'07_Reel5_9x16',140,1110)
