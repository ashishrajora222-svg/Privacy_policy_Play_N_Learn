"""Cut-out of the anchor from the phone app's flat green, v3.
cut(f)   -> colour, alpha of one recorded picture. Everything pale mint (the towel on the chair, which the app leaves in) counts as
            background; every edge pixel is measured between the body colour and the background colour next to it, so fingers and neck
            in front of the towel stay whole.
fuse(..) -> the same after comparing with the pictures before and after it: an edge that jumps for one picture is put right."""
import numpy as np,cv2
GRN=np.array([22,166,79],np.float32)
def _nb(f,m,s):         # mean colour of the pixels in m around every point (worked at half size)
    m=m.astype(np.float32); h,w=m.shape; q=(w//2,h//2); a=cv2.resize(f*m[...,None],q,interpolation=cv2.INTER_AREA); b=cv2.resize(m,q,interpolation=cv2.INTER_AREA)
    a=cv2.GaussianBlur(a,(0,0),s/2); b=cv2.GaussianBlur(b,(0,0),s/2); return cv2.resize(a/(b[...,None]+1e-5),(w,h)),cv2.resize(b,(w,h))
def comp(m,least,near=None):
    n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); ok=st[:,4]>=least; ok[0]=False
    if near is not None: t=np.zeros(n,bool); t[np.unique(l[near&(l>0)])]=True; ok&=t
    return ok[l]
E5=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)); E9=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))
def gaps(r,g,b,bg):
    """Wall or towel seen between raised fingers: greenish patches away from the face and the T-shirt."""
    on=~bg; q=np.where(on.sum(1)>40)[0]
    if not len(q): return np.zeros(r.shape,bool)
    x=np.where(on[q[0]:q[0]+60].sum(0)>20)[0]; hx=x.mean() if len(x) else r.shape[1]/3
    m=((g-np.maximum(r,b)>5)&(g>78)&on).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,ce=cv2.connectedComponentsWithStats(m)
    ok=(st[:,4]>=30)&(np.abs(ce[:,0]-hx)>150)&(st[:,4]<9000); ok[0]=False
    return cv2.dilate(ok[l].astype(np.uint8),np.ones((3,3),np.uint8))>0 if ok.any() else np.zeros(r.shape,bool)
def cut(rgb):
    f=rgb.astype(np.float32); r,g,b=f[...,0],f[...,1],f[...,2]
    flat=np.abs(f-GRN).max(2)<26; flat=comp(flat,140)
    mint=(g-r>12)&(b-r>-3)&(g-b>-8)&(g>48); mint=cv2.morphologyEx(mint.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
    mint=comp(mint,50,cv2.dilate(flat.astype(np.uint8),E9)>0)
    pale=(r<g+4)&(b>r-6)&(f.min(2)>112)&(cv2.dilate(mint.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))>0); mint|=pale
    ring=cv2.dilate(comp((b>g+14)&(b>r+30)&(b>90),25).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))>0; mint&=~ring          # the blue ring and its silver are his
    lime=(g-np.maximum(r,b)>12)&(g-b>32)&(g>70)&(cv2.dilate(flat.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(29,29)))>0); mint|=lime     # wall light caught between hair and background
    mint|=gaps(r,g,b,flat|mint)&~ring
    bg=flat|mint; bg=cv2.morphologyEx(bg.astype(np.uint8),cv2.MORPH_CLOSE,E5)>0; bg&=~((r>g+6)|(g-np.maximum(r,b)<4)&~mint)|flat|mint
    body=comp(~bg,4000); n,l,st,_=cv2.connectedComponentsWithStats(body.astype(np.uint8))
    if n<2: return rgb,np.zeros(r.shape,np.float32)
    body=l==1+np.argmax(st[1:,4]); bg=~body
    di=cv2.distanceTransform(body.astype(np.uint8),cv2.DIST_L2,5); do=cv2.distanceTransform(bg.astype(np.uint8),cv2.DIST_L2,5)
    fg=di>5; far=do>3; un=(~fg)&(~far)|(di<=5)&body
    F,wf=_nb(f,fg,7); B,_=_nb(f,far&(do<26),7); d=F-B; a=((f-B)*d).sum(2)/((d*d).sum(2)+60); a=np.where(fg,1,np.where(far,0,a))
    a=np.where(un&(wf<.004),body.astype(np.float32),a)              # a thin piece without its own inner colour: keep the plain outline
    a=np.clip((a-.20)/.66,0,1).astype(np.float32); a=np.where(do>2.5,0,a); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.8)
    dk=np.maximum(np.clip((95-g)/25,0,1),np.clip((82-np.maximum(r,b))/16,0,1)*np.clip((26-di)/8,0,1))*np.clip((46-di)/14,0,1); f=f.copy(); f[...,1]-=np.clip(g-np.maximum(r,b),0,None)*dk; g=f[...,1]     # green light on hair and shoulders
    k=np.clip((di-2)/3,0,1).astype(np.float32)[...,None]; ex=np.clip(g-np.maximum(r,b)-2,0,None)*(1-k[...,0]); e=f.copy(); e[...,1]-=ex
    c=np.where((wf>.004)[...,None],f*k+(e*.35+F*.65)*(1-k),e)
    return c.clip(0,255).astype(np.uint8),a
_D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def small(c,a):
    s=c*a[...,None]+128*(1-a[...,None]); h,w=a.shape; return cv2.cvtColor(cv2.resize(s,(w//2,h//2),interpolation=cv2.INTER_AREA).astype(np.uint8),cv2.COLOR_RGB2GRAY)
def fuse(me,others):    # me, others: (colour, alpha, small)
    c,a,g=me; h,w=a.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); A=[a]; Cc=c*(a[...,None]*1e-3); Cw=a*1e-3; ok_=np.zeros((h,w),np.float32)
    for o in others:
        fl=_D.calc(g,o[2],None); fl=cv2.GaussianBlur(fl,(0,0),2); U=cv2.resize(fl,(w,h))*2; mx,my=X+U[...,0],Y+U[...,1]
        aw=cv2.remap(o[1],mx,my,cv2.INTER_LINEAR); cw=cv2.remap(o[0],mx,my,cv2.INTER_LINEAR).astype(np.float32); mv=np.hypot(U[...,0],U[...,1])
        q=np.clip((22-cv2.GaussianBlur(mv,(0,0),6))/10,0,1); A.append(aw*q+a*(1-q)); ok_+=q; Cc+=cw*(aw*q)[...,None]; Cw+=aw*q
    if len(A)<3: return c,a
    m=np.median(np.stack(A),0) if len(A)%2 else np.sort(np.stack(A),0)[len(A)//2-1:len(A)//2+1].mean(0); mean=np.mean(np.stack(A),0); m=np.clip(.6*m+.4*mean,np.minimum(a,m),np.maximum(a,m)).astype(np.float32); cf=c.astype(np.float32); skin=(cf[...,0]>cf[...,1]+6)&(cf[...,0]>cf[...,2]+8); m=np.where(((a>.99)&(m>.8))|skin,np.maximum(a,m),m).astype(np.float32)   # skin is never thinned
    n=np.clip((m-a-.04)/.25,0,1)[...,None]; return (c*(1-n)+Cc/(Cw[...,None]+1e-6)*n).clip(0,255).astype(np.uint8),m

def nearface(c,a):      # c RGB, a 0..255: green towel left between a raised hand and the face (skips the head itself and the T-shirt)
    q=np.where((a>100).sum(1)>40)[0]
    if not len(q): return c,a
    d=c.astype(np.int16); r,g,b=d[...,0],d[...,1],d[...,2]; on=a>100; y=q[0]; xs=np.where(on[y:y+60].sum(0)>20)[0]
    if not len(xs): return c,a
    x=g-np.maximum(r,b); s=((x>8)&(g>52)&on).astype(np.uint8); s[:y+150]=0; s[y+370:]=0; s=cv2.morphologyEx(s,cv2.MORPH_OPEN,E5)
    n,l,st,ce=cv2.connectedComponentsWithStats(s); ok=(st[:,4]>=60)&(np.abs(ce[:,0]-xs.mean())>60); ok[0]=False
    if not ok.any(): return c,a
    E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)); s=ok[l].astype(np.uint8)
    m=((cv2.dilate(s,E(31))>0)&(x>2)&(g>38)&(r<g)).astype(np.uint8)|s; m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,E(7)),E5)
    f=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6); z=cv2.dilate(m,E(21))>0; c=c.copy(); c[...,1]=np.where(z,np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])),c[...,1])
    return c,(a*(1-np.clip(f*1.15,0,1))).astype(np.uint8)
