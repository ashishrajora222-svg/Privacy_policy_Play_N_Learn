import json
D='/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/chk_raw/'
SPEED=1.08
DROP={'a':[(0,11.5),(100.95,103.45),(296.0,302.3),(311.9,314.35)],
      'b':[(128.2,129.9),(240.3,245.7),(404.3,999)],
      'c':[(0,16.5)]}
def segs(f):
    out=[]
    for c in json.load(open(D+f+'.json')):
        parts=[(c['start'],c['end'])]
        for a,b in DROP[f]:
            np_=[]
            for s,e in parts:
                if e<=a or s>=b: np_.append((s,e))
                else:
                    if s<a: np_.append((s,a))
                    if e>b: np_.append((b,e))
            parts=np_
        out+=[(f,s,e) for s,e in parts if e-s>0.25]
    return out
A=segs('a'); B=segs('b'); C=segs('c')
# greeting moved after cold-open refrain (a ends 93.18)
greet=('a',7.40,9.70)
i=[k for k,x in enumerate(A) if abs(x[2]-93.18)<0.6][0]
SEQ=A[:i+1]+[greet]+A[i+1:]+B+C
# merge + pad
P=[]
for k,(f,s,e) in enumerate(SEQ):
    if P and P[-1]['f']==f and 0<=s-P[-1]['_e']<=0.65:
        P[-1]['_e']=e; continue
    P.append({'f':f,'_s':s,'_e':e})
for k,p in enumerate(P):
    prv=P[k-1] if k else None; nxt=P[k+1] if k+1<len(P) else None
    pre=0.22; post=0.26
    if prv and prv['f']==p['f'] and prv['_e']<=p['_s']: pre=min(pre,(p['_s']-prv['_e'])/2)
    if nxt and nxt['f']==p['f'] and nxt['_s']>=p['_e']: post=min(post,(nxt['_s']-p['_e'])/2)
    p['a']=round(max(0,p['_s']-pre),3); p['b']=round(p['_e']+post,3); p['speed']=SPEED
out=[{k:v for k,v in p.items() if not k.startswith('_')} for p in P]
json.dump(out,open(D+'pieces.json','w'),indent=0)
print(len(out),'pieces, out dur',round(sum((p['b']-p['a'])/p['speed'] for p in out),1))
