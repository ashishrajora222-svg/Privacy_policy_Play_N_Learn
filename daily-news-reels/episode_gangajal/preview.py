"""30 s preview: python3 preview.py audio | video <w> <n> | still <t> <out>"""
import json, sys, math, subprocess as sp, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/'; S='/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/'
D=S+'gj/raw/'; W,H,F=1920,1080,30
P=json.load(open(R+'episode_gangajal/pieces.json'))[:7]; t=0
for p in P: p['o']=t; p['d']=round((p['b']-p['a'])/p['speed']*F)/F; t+=p['d']
TOT=t
def T(s):
    for p in P:
        if s<=p['b']: return p['o']+max(0,s-p['a'])/p['speed']
    return TOT
YEL,RED,WH=(255,210,31),(230,30,45),(255,255,255)
def fnt(n,b='Khand'): return ImageFont.truetype(R+f'episode_chinakuri/fonts/{b}.ttf',n,layout_engine=ImageFont.Layout.RAQM)
LOGO=Image.open(R+'brand/logo.png').convert('RGBA').resize((92,92),Image.LANCZOS)
ease=lambda x: 1-(1-min(1,max(0,x)))**3
def make_bg():
    y,x=np.mgrid[0:H,0:W].astype(np.float32); k=(y/H)[...,None]
    im=np.array([10,20,38])*(1-k)+np.array([14,58,72])*k
    im=im+np.exp(-(((x-W*.62)/700)**2+((y-430)/420)**2))[...,None]*np.array([26,44,52])
    im*=(1-.45*(((x-W/2)/W)**2+((y-H/2)/H)**2))[...,None]
    hz=700; q=np.clip((y-hz)/(H-hz),0,1)
    rip=np.sin(y*(.55-.35*q)+3*np.sin(x/(150+260*q)+y/40))*np.sin(x/(90+200*q)+y/17)
    im+=(np.clip(rip-.35,0,1)*q*46)[...,None]*np.array([.55,.95,1.])
    return Image.fromarray(np.clip(im,0,255).astype(np.uint8)).convert('RGBA')
BG=make_bg()
def key(f):
    f=f.astype(np.int16); r,g,b=f[...,0],f[...,1],f[...,2]
    a=np.clip((34-(g-np.maximum(r,b)))/22,0,1).astype(np.float32)
    a*=1-np.clip(np.minimum(g-r-9,(g-b)*1.6-5)/12,0,1)*(g>95)          # leftover pale-green app matte near neck
    n,l,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8))
    if n>1: a*=cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((5,5)))
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.8)
    g2=np.minimum(g,np.maximum(r,b)+2)
    return np.dstack([r,g2,b]).clip(0,255).astype(np.uint8),a
def anchor(im,f,z,dx):
    c,a=key(f); w,h=int(W*z),int(H*z)
    c=cv2.resize(c,(w,h),interpolation=cv2.INTER_CUBIC); c=cv2.addWeighted(c,1.35,cv2.GaussianBlur(c,(0,0),2),-.35,0)
    a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
    A=Image.fromarray(np.dstack([c,(a*255).astype(np.uint8)]),'RGBA')
    X=int(W*.53+dx-w*.53); y0=int((h-H)*.35)
    im.alpha_composite(A.crop((max(0,-X),y0,min(w,W-X),y0+H)),(max(0,X),0))
def txt(im,x,y,s,n,col,a,font='Khand',pill=None):
    if a<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); f=fnt(n,font); bb=d.textbbox((x,y),s,font=f,anchor='ls')
    if pill: d.rounded_rectangle((bb[0]-24,bb[1]-16,bb[2]+24,bb[3]+16),14,fill=pill)
    else: d.text((x+3,y+4),s,font=f,fill=(0,0,0,170),anchor='ls')
    d.text((x,y),s,font=f,fill=col,anchor='ls')
    if a<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(L,(0,int((1-a)*22)))
t1,t2,t3,t4=P[2]['o'],P[4]['o'],P[5]['o'],P[6]['o']
def frame(t,f):
    im=BG.copy(); i=max(k for k,p in enumerate(P) if t>=p['o']-1e-6)
    side=t<t1 or t3<=t<t4
    anchor(im,f,(1.0 if side else 1.12 if i in(3,6) else 1.04)+.012*(t-P[i]['o'])/3,-430 if side else 0)
    A=lambda s,d=.35: ease((t-T(s))/d)
    if t<t1:
        d=ImageDraw.Draw(im); X=1150
        if A(21.77)>0: d.rectangle((X-34,190,X-26,190+int(440*A(21.77,.8))),fill=YEL)
        for s,y,c,l in [(21.77,260,WH,'नहाये धोये क्या हुआ,'),(24.42,360,YEL,'जो मन मैल न जाए।'),(27.03,480,WH,'मीन सदा जल में रहे,'),(28.91,580,YEL,'धोये बास न जाए॥')]: txt(im,X,y,l,84,c,A(s-.05))
        txt(im,X,680,'संत कबीर',46,(190,220,230),A(29.6),'Mukta')
    elif t<t2:
        txt(im,110,400,'मन का मैल',92,WH,A(32.1),pill=RED+(255,)) if t<P[3]['o'] else txt(im,110,400,'Kabir का दोहा',84,(12,16,26),A(36.7),pill=YEL+(255,))
    elif t<t3:
        txt(im,1330,400,'फिर सच हो गई',88,(12,16,26),A(42.5),pill=YEL+(255,))
    elif t<t4:
        X=1150; txt(im,X,250,'23 December 2026',76,(12,16,26),A(44.75),pill=YEL+(255,))
        txt(im,X,380,'Asansol, West Bengal',70,WH,A(46.7)); txt(im,X,475,'Niyamatpur की सड़क',70,WH,A(49.45))
        txt(im,X,630,'BJP समर्थकों का गंगाजल',72,WH,A(52.5),pill=RED+(255,))
    else:
        txt(im,110,400,'न गंदगी',92,WH,A(56.1),pill=RED+(255,)); txt(im,1500,400,'न पूजा',92,WH,A(57.6),pill=RED+(255,))
    im.alpha_composite(LOGO,(W-128,H-128)); return im.convert('RGB')
def dec(ss): return sp.Popen(['ffmpeg','-v','error','-ss',f'{ss:.4f}','-i',D+'b.mp4','-vf','transpose=2','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1<<24)
def srct(t): 
    p=[p for p in P if t>=p['o']-1e-6][-1]; return p['a']+(t-p['o'])*p['speed']
def main():
    m=sys.argv[1]; N=round(TOT*F)
    if m=='still':
        for t in map(float,sys.argv[2:]):
            q=dec(srct(t)); f=np.frombuffer(q.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3); q.kill(); frame(t,f).save(D+f'pv_{t:g}.jpg',quality=90)
    elif m=='video':
        w,n=int(sys.argv[2]),int(sys.argv[3]); per=math.ceil(N/n); f0,f1=w*per,min(N,(w+1)*per)
        s0=srct(f0/F); q=dec(s0); k=-1; f=None
        e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',D+f'pv{w}.mp4'],stdin=sp.PIPE)
        for i in range(f0,f1):
            want=int(round((srct(i/F)-s0)*F))
            while k<want: f=np.frombuffer(q.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3); k+=1
            e.stdin.write(frame(i/F,f).tobytes())
        e.stdin.close(); e.wait(); q.kill()
    else:
        inp=[];fc=[]
        for i,p in enumerate(P):
            inp+=['-ss',str(p['a']),'-t',f"{p['b']-p['a']:.3f}",'-i',D+p['f']+'.gate.wav']
            fc.append(f"[{i}:a]atempo={p['speed']},apad,atrim=0:{p['d']:.4f},afade=t=in:d=0.012,afade=t=out:st={p['d']-.02:.4f}:d=0.02[p{i}]")
        n=len(P); fc.append(''.join(f'[p{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,loudnorm=I=-16:TP=-2:LRA=8,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc]')
        inp+=['-i',S+'music/eastern_thought.mp3']; fc+=[f'[{n}:a]atrim=0:{TOT},aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=1,afade=t=out:st={TOT-1.5}:d=1.5,volume=-19dB[m]','[m][sc]sidechaincompress=threshold=0.015:ratio=6:attack=30:release=500[md]']
        ev=[('ding',0,-24),('whoosh',t1-.1,-27),('pop',T(32.1),-22),('whoosh',t3-.1,-27),('pop',T(44.75),-22),('impact',T(52.5),-22),('pop',T(56.1),-22),('pop',T(57.6),-22)]
        for j,(s,at,g) in enumerate(ev):
            inp+=['-i',R+('episode_chinakuri/final/pop.wav' if s=='pop' else f'brand/{s}.wav')]
            fc.append(f'[{n+1+j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={int(max(0,at)*1000)}:all=1[x{j}]')
        fc.append('[v][md]'+''.join(f'[x{j}]' for j in range(len(ev)))+f'amix=inputs={2+len(ev)}:normalize=0:duration=first,atrim=0:{TOT},alimiter=limit=0.84:level=disabled[o]')
        sp.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',D+'pv.wav'],check=True)
        print('total',round(TOT,2),[round(p['o'],1) for p in P])
main()
