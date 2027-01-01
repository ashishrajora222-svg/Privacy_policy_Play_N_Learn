"""Turns the chosen takes into phrases (start, end, speed, pause after).  RAW=<dir with X.48k.wav, X_0.json>
KEEP rows: (file, from, to, pause at the end[, 'P' = punch, natural speed]). Speech and pauses inside come from the sound itself;
speed 1.03-1.12 follows the anchor's own pace: slow parts a little quicker, quick parts almost untouched."""
import json,os,re,numpy as np,soundfile as sf
def syl(w): return len(re.findall(r'[\u0905-\u0914\u0915-\u0939\u0958-\u095f]',w))-w.count('\u094d')*1.0+len(re.findall(r'[aeiouAEIOU]+',w))+2*len(re.findall(r'\d',w))
def spans(x,th=-38,gap=.17):
    h=480; n=len(x)//h; db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9); r=[]
    for i in np.where(db>th)[0]:
        if r and i-r[-1][1]<=gap*100: r[-1][1]=i
        else: r.append([i,i])
    return [(a*.01,b*.01+.01) for a,b in r if b-a>=12 and db[a:b+1].max()>-22]
def build(KEEP,OFF,raw,lo=1.03,hi=1.12,mid=.34):
    X={};J={};ph=[]
    for z,a,b,p,*fl in KEEP:
        if z not in X: X[z]=sf.read(f'{raw}/{z}.48k.wav',dtype='float32')[0]; J[z]=[w for g in json.load(open(f'{raw}/{z}_0.json')) for w in g['w']]
        q=[]
        for s,e in spans(X[z][int(a*48000):int(b*48000)]):
            if q and s-q[-1][1]<.30: q[-1][1]=e
            else: q.append([s,e])
        for i,(s,e) in enumerate(q):
            s+=a; e+=a; n=sum(syl(w[2])*max(0,min(e,w[1])-max(s,w[0]))/max(.05,w[1]-w[0]) for w in J[z]); r=n/(e-s)
            ph.append([z,s,e,r,'P' in fl,(p if i==len(q)-1 else mid),fl])
    m=np.median([p[3] for p in ph if p[2]-p[1]>1])
    out=[]
    for z,s,e,r,P,g,fl in ph:
        v=1.0 if P else round(float(np.clip(1.08-(r/m-1)*.16,lo,hi)),2)
        x='X' in fl; out.append((round(OFF[z]+s-(.01 if not x else 0),3),round(OFF[z]+e+(.03 if not x else 0),3),v,g)+((2,) if x else (1,) if 'T' in fl else ()))
    return out
