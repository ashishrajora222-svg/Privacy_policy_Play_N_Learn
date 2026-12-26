import cv2,numpy as np
BGC=np.array([22,166,79],np.float32)
def key(f):
    """RGB frame on the app's flat green -> clean colour, alpha"""
    x=f.astype(np.float32); r,g,b=x[...,0],x[...,1],x[...,2]
    ex=g-np.maximum(r,b)                       # green excess, 87 on the flat green
    a=1-np.clip((ex-8)/30,0,1)
    s=f.shape[0]/1080
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))
    # the pale chair back the phone app left in: light, evenly greenish, in sizeable patches
    es=cv2.GaussianBlur(ex,(0,0),2.2*s); p=((es>10.5)&(es<60)&(cv2.GaussianBlur(np.minimum(r,b),(0,0),2*s)>95)).astype(np.uint8)
    p=cv2.morphologyEx(p,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); n,l,st,_=cv2.connectedComponentsWithStats(p)
    p=np.isin(l,[i for i in range(1,n) if st[i,4]>250*s*s]).astype(np.uint8); p=cv2.dilate(p,k,iterations=2)&(ex>5); a=a*(1-p)
    hard=(a>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(hard,connectivity=8)
    keep=np.isin(l,[i for i in range(1,n) if st[i,4]>900*s*s]); near=cv2.dilate(keep.astype(np.uint8),k,iterations=2)
    a=a*near
    a=cv2.erode(a.astype(np.float32),k,iterations=2 if s>.9 else 1)
    a=cv2.GaussianBlur(a,(0,0),1.1*s+.2); a=np.clip((a-.12)/.8,0,1)
    d=cv2.distanceTransform((a>.98).astype(np.uint8),cv2.DIST_L2,3); edge=np.clip(1-d/(16*s),0,1)   # band along the outline
    # despill everywhere, and pull yellow-green fringe to neutral in the band
    lim=np.where(edge>0,np.minimum(np.maximum(r,b),(r+b)/2+4),np.maximum(r,b)+2)
    g2=np.minimum(g,lim); yel=np.clip((np.minimum(r,g2)-b-26)/30,0,1)*np.clip(edge*1.6,0,1)*np.clip((g-r+22)/16,0,1)
    m=(b+8); r2=r*(1-yel)+np.minimum(r,m)*yel; g2=g2*(1-yel)+np.minimum(g2,m)*yel
    return np.dstack([r2,g2,b]).clip(0,255).astype(np.uint8),a
