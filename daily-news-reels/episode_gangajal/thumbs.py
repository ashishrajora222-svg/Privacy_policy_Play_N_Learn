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
        if name=='f4': y,x=np.mgrid[0:h,0:w]/k; a[...,3][(y<372)&(x>302+np.clip(y-318,0,99)*1.75)&(y>300)]=0; lim=425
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
        d.rounded_rectangle((x-28,y-n*.80,x+w+28,y+n*.26),16,fill=box); d.text((x,y),s,font=f,fill=col,anchor='ls')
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
def cover(n,src,tint,who,h,bot,head,sub,cx=540,side='L'):
    im=bg(W,H,src,tint,540,900); person(im,cut(who),h,cx,bot)
    G=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(G)
    for y in range(bot-330,H): gd.line((0,y,W,y),fill=(10,8,12,int(255*min(1,max(0,(y-bot+330)/300)))))
    im.alpha_composite(G)
    for a in head: T(im,540,*a,mid=True,mw=980)
    for a in sub: T(im,540,*a,mid=True,mw=980)
    anchor(im,150 if side=='L' else 760,1105,96); logo(im,36,150,100); save(im,n)
cover('03_Reel1_9x16','lota.png',(1.25,1.05,.8),'f5',835,1400,[(335,'सवाल पूछा, तो',120,WH),(487,'सड़क अपवित्र?',150,INK,YEL)],[(1350,'मज़दूरों के ख़ून का हिसाब',104,WH),(1514,'नहीं धुलेगा!',150,WH,RED)],560)
cover('04_Reel2_9x16','mine.png',(1,.95,.9),'f4',835,1400,[(335,'चेतावनी की चिट्ठी आई थी',108,WH),(487,'फिर भी 42 मौतें!',150,WH,RED)],[(1350,'Rahul Gandhi का आरोप:',92,WH),(1514,'“...हत्या की गई है”',138,INK,YEL)],560)
cover('05_Reel3_9x16','lota.png',(.8,1,1.2),'calm',835,1400,[(335,'विपक्ष छिड़के तो',112,WH),(487,'FIR!',170,WH,RED)],[(1350,'सत्ता के समर्थक छिड़कें तो',104,WH),(1514,'शुद्धिकरण!',150,INK,YEL)],560)
cover('06_Reel4_9x16','tank.png',(1.15,1,.8),'f5',835,1400,[(335,'1927: पानी पिया',124,INK,YEL),(490,'2026: सवाल पूछा',124,WH,RED)],[(1350,'सौ साल बाद भी',110,WH),(1514,'वही शुद्धिकरण!',150,YEL)],560)
cover('07_Reel5_9x16','statue.png',(1,1.05,1),'calm',835,1400,[(335,'सोच पुरानी,',150,WH),(490,'मुखौटा नया!',160,WH,RED)],[(1350,'मन का मैल',130,YEL),(1514,'न धो पाए',130,YEL)],560)
