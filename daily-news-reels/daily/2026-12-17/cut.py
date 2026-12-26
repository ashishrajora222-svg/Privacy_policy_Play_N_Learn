import json, numpy as np, soundfile as sf, subprocess as sp
BASE=[(13.6,99.3),(128.85,141.35),(155.3,166.95),
      (180.6,195.4),(199.45,214.3),(214.27,219.6),(220.1,224.55),
      (245.0,261.2),(264.65,268.75),(268.7,274.85),(278.05,280.1),
      (283.9,295.0),(297.3,314.25),(322.9,332.55),(333.75,336.9)]
a,sr=sf.read('raw16.wav'); hop=int(sr*0.02)
n=len(a)//hop; db=20*np.log10(np.sqrt((a[:n*hop].reshape(n,hop)**2).mean(1))+1e-9)
sp_=db>-30
pad=6  # 120ms
spd=np.convolve(sp_.astype(int),np.ones(2*pad+1,int),mode='same')>0
segs=[]
for A,B in BASE:
    i0,i1=int(A/0.02),int(B/0.02)
    cur=None
    for i in range(i0,i1):
        if spd[i] and cur is None: cur=i
        if (not spd[i]) and cur is not None:
            segs.append([cur*0.02,i*0.02]); cur=None
    if cur is not None: segs.append([cur*0.02,i1*0.02])
    segs.append('BREAK')
# merge: gaps inside a base segment kept at max 0.25s (we pad each piece ends by 0.06)
out=[];  
pieces=[s for s in segs]
cl=[]; grp=[]
for s in pieces:
    if s=='BREAK':
        if grp: cl.append(grp); grp=[]
    else: grp.append(s)
fin=[]
for g in cl:
    merged=[g[0][:]]
    for s in g[1:]:
        if s[0]-merged[-1][1] < 0.45: merged[-1][1]=s[1]
        else: merged.append(s[:])
    # extend each piece so gap between pieces becomes ~0.25 split
    for k,m in enumerate(merged):
        fin.append([round(m[0]-0.12,3),round(m[1]+0.16,3)])
tot=sum(b-a for a,b in fin)
print(len(fin),'pieces, cut dur %.1f -> 1.15x %.1f, +intro %.1f'%(tot,tot/1.15,tot/1.15+3.8))
json.dump(fin,open('pieces.json','w'))
