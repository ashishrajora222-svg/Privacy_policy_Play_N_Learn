import json,re,sys,xml.etree.ElementTree as ET
raw,tpl,out=sys.argv[1:]
d=json.JSONDecoder().raw_decode(open(raw).read()[open(raw).read().index('{'):])[0]
r=ET.fromstring(d['data']['xml'])
def tx(p):
    s=''
    for t in p.iter('text'):
        b=t.find('bold'); v=''.join(t.itertext())
        s+=f'**{v}**' if b is not None else v
    return s.replace('****','').strip()
S=[]
for e in r:
    if e.tag!='paragraph': continue
    h=e.get('heading')
    if h=='1': continue
    if h=='2':
        n=tx(e)
        if n.startswith('स्रोत'): break
        S.append([n,[]]); continue
    if S: S[-1][1].append(tx(e))
print(len(S),[len(x[1]) for x in S])
w=re.sub(r'\[[A-Z]+\]|/|\*','',' '.join(p for s in S for p in s[1])).split()
print('words',len(w))
t=open(tpl).read()
i=t.index('const S=['); j=t.index('\n',i)
t=t[:i]+'const S=['+', '.join(json.dumps(s,ensure_ascii=False) for s in S)+'];'+t[j:]
t=re.sub(r'<title>.*?</title>','<title>2026: 12 महीने, 12 सुर्ख़ियाँ teleprompter</title>',t)
open(out,'w').write(t)
