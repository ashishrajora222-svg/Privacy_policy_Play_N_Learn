"""Cut-out for the clean flat green of the Rewind recording (check shirt). The alpha comes from how green a pixel is, not from the
colours next to it, so black and white stripes at the shirt's edge stay whole. fuse/small/nearface stay in episode_ai/matte.py."""
import numpy as np,cv2
GRN=np.array([22,166,79],np.float32); E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
def _nb(f,m,s):
    m=m.astype(np.float32); h,w=m.shape; q=(w//2,h//2); a=cv2.GaussianBlur(cv2.resize(f*m[...,None],q,interpolation=cv2.INTER_AREA),(0,0),s/2); b=cv2.GaussianBlur(cv2.resize(m,q,interpolation=cv2.INTER_AREA),(0,0),s/2)
    return cv2.resize(a/(b[...,None]+1e-5),(w,h)),cv2.resize(b,(w,h))
def cut(rgb):
    f=rgb.astype(np.float32); r,g,b=f[...,0],f[...,1],f[...,2]; mx=np.maximum(r,b)
    a=1-np.clip((g-mx)/87,0,1); flat=(np.abs(f-GRN).max(2)<24)
    n,l,st,_=cv2.connectedComponentsWithStats(flat.astype(np.uint8)); ok=st[:,4]>60; ok[0]=False; flat=ok[l]
    near=cv2.dilate(flat.astype(np.uint8),E(19))>0
    a=np.where(flat,0,np.where(near,a,1))                                   # nothing deep inside him is touched
    body=(a>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(body)
    if n<2: return rgb,np.zeros(r.shape,np.float32)
    keep=st[:,4]>1500; keep[0]=False; body=keep[l].astype(np.uint8); a=np.where(cv2.dilate(body,E(7))>0,a,0)
    di=cv2.distanceTransform(body,cv2.DIST_L2,5); F,wf=_nb(f,di>7,6)
    a=np.clip((a-.42)/.46,0,1).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),.7)
    # colour: take the green out of the edge
    q=np.clip((g-mx)/87,0,.9)[...,None]*near[...,None]; c=(f-q*GRN)/(1-q)
    e=np.clip((15-di)/6,0,1)*(wf>.02)
    yl=np.clip((np.minimum(c[...,0],c[...,1])-c[...,2]-(np.minimum(F[...,0],F[...,1])-F[...,2])-6)/16,0,1)*e        # yellow wall caught round the hair and ears
    dark=np.clip((95-F.mean(2))/25,0,1); lum=np.clip((c.mean(2)-F.mean(2)-12)/22,0,1)*dark*e*((F[...,0]-F[...,2])>1)*0
    k=np.maximum(yl,lum)[...,None]; c=c*(1-k)+F*k
    a=a*(1-.75*(yl*dark*np.clip((4.5-di)/2.5,0,1)))
    ex=np.clip(c[...,1]-np.maximum(c[...,0],c[...,2]),0,None)*np.clip((44-di)/14,0,1); c[...,1]-=ex
    # dark hair keeps a green-yellow cast from the wall and the screen: make it neutral near the edge
    m=c.max(2); q=np.clip((112-m)/34,0,1)*np.clip((60-di)/22,0,1)*np.clip((np.minimum(c[...,0],c[...,1])-c[...,2]+np.clip(c[...,1]-c[...,0],0,None)*2-1)/7,0,1); q=cv2.GaussianBlur(q.astype(np.float32),(0,0),1.2)[...,None]; l_=c.mean(2,keepdims=True)*np.array([1.03,.985,.97],np.float32); c=c*(1-.85*q)+l_*.85*q
    return c.clip(0,255).astype(np.uint8),a.astype(np.float32)
