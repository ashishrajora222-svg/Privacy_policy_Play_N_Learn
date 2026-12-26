"""Gangajal long video, fine edit. Order: b (020106) then a (015757). Writes pieces.json and gated voice {a,b}.gate.wav"""
import json, numpy as np, soundfile as sf
D='/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/gj/raw/'
DROP={'b':[(0,21.6)],'a':[(40.4,41.2),(114.4,115.36),(469.9,470.6)]}   # handling noise, breaths between lines
CUT={'b':[],'a':[(341.78,344.82)]}   # chairperson 24 Dec: unsupported '50% youth unemployed' clause out, rest stays
MAXS=1.15
def load(f):
    C=sorted(json.load(open(D+f+'0.json'))+json.load(open(D+f+'1.json')),key=lambda c:c['start'])
    C=[c for c in C if not any(a<=c['start'] and c['end']<=b+.05 for a,b in DROP[f])]
    for a,b in CUT[f]:
        N=[]
        for c in C:
            if c['end']<=a or c['start']>=b: N.append(c); continue
            for s,e in ((c['start'],a),(b,c['end'])):
                if e-s>.2:
                    ws=[w for w in c['words'] if s-.05<=(w['s']+w['e'])/2<=e+.05]
                    N.append({**c,'start':s,'end':e,'words':ws,'text':''.join(w['w'] for w in ws)})
        C=N
    return C
syl=lambda s: sum(ch in "अआइईउऊएऐओऔािीुूेैोौृ" for ch in s)+.5*sum("क"<=ch<="ह" for ch in s)+.6*sum(ch.isascii() and ch.isalpha() for ch in s)+2.2*sum(ch.isdigit() for ch in s)
P=[]
for f in 'ba':
    x,sr=sf.read(D+f+'.48k.wav',dtype='float32'); h=480; n=len(x)//h
    db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
    y,_=sf.read(D+f+'.clean.wav',dtype='float32'); y=y if y.ndim==1 else y[:,0]
    C=load(f); g=np.full(n,10**(-16/20),np.float32)
    for c in C:
        i,j=int(c['start']*100),int(c['end']*100); v=db[i:j]>-36
        k=np.convolve(v,np.ones(17),'same')>0; g[i:j][k]=1        # hold 80 ms round speech
        P.append({'f':f,'_s':c['start'],'_e':c['end'],'_w':syl(''.join(w['w'] for w in c['words'])),'_v':v.mean()*(c['end']-c['start']),'t':c['text'][:60]})
    g=np.convolve(g,np.ones(5)/5,'same'); G=np.interp(np.arange(len(y)),np.arange(n)*h+h/2,g)
    sf.write(D+f+'.gate.wav',y*G,sr)
M=[]
for p in P:                                                          # merge across small natural gaps
    if M and M[-1]['f']==p['f'] and p['_s']-M[-1]['_e']<=.40:
        q=M[-1]; q['_e']=p['_e']; q['_w']+=p['_w']; q['_v']+=p['_v']; q['t']+=' '+p['t']
    else: M.append(dict(p))
for i,p in enumerate(M):
    pv=M[i-1] if i and M[i-1]['f']==p['f'] else None; nx=M[i+1] if i+1<len(M) and M[i+1]['f']==p['f'] else None
    gb=p['_s']-pv['_e'] if pv else 1; ga=nx['_s']-p['_e'] if nx else 1
    p['a']=round(max(0,p['_s']-min(.16,gb/2)),3)
    p['b']=round(p['_e']+min(.46 if ga>1.1 else .28,ga/2),3)
    for a,b in CUT[p['f']]:
        if abs(p['_e']-a)<.02: p['b']=a
        if abs(p['_s']-b)<.02: p['a']=b
    p['_r']=p['_w']/max(p['_v'],.3)
r=sorted(p['_r'] for p in M if p['_v']>1.2); T=r[int(.8*len(r))]
raw=[min(MAXS,max(1,T/p['_r'])) if p['_v']>1.0 else 1.08 for p in M]
for i,p in enumerate(M):
    nb=[raw[j] for j in (i-1,i+1) if 0<=j<len(M)]; p['speed']=round(.6*raw[i]+.4*sum(nb)/len(nb),3)
SLOW={'b':[(21,31)],'a':[(94,102.6),(471,479.5),(479.5,487)]}      # doha, sher and sign-off stay calm
for p in M:
    if any(a<=p['_s']<b for a,b in SLOW[p['f']]): p['speed']=min(p['speed'],1.04)
json.dump([{k:v for k,v in p.items() if k[0]!='_'} for p in M],open('pieces.json','w'),ensure_ascii=False,indent=0)
s=np.array([p['speed'] for p in M]); print(len(M),'pieces; raw',round(sum(p['b']-p['a'] for p in M),1),'out',round(sum((p['b']-p['a'])/p['speed'] for p in M),1),'speed min/med/max',s.min(),np.median(s),s.max())
