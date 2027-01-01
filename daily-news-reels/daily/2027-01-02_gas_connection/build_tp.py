"""python3 build_tp.py <script.md> <template teleprompter.html> <out.html> <title>: script text -> teleprompter page, with a check of every sentence"""
import json,re,sys
src,tpl,out,title=sys.argv[1:]; S=[]
for l in open(src).read().split('\n'):
    if l.startswith('# स्रोत'): break
    if l.startswith('## '): S.append([l[3:].strip(),[]])
    elif l.startswith(('#','>')) or not l.strip(): continue
    elif S: S[-1][1].append(l.strip())
t=open(tpl).read(); i=t.index('const S=['); j=t.index('\n',i)
t=t[:i]+'const S=['+', '.join(json.dumps(s,ensure_ascii=False) for s in S)+'];'+t[j:]
t=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',t); open(out,'w').write(t)
p=re.sub(r'\s+',' ',re.sub(r'\[[A-Z]+\]|/|\*','',' '.join(x for s in S for x in s[1]))); w=len(p.split()); print(title,'words',w,'minutes at 140-155:',round(w/155,1),round(w/140,1))
for s in re.split(r'(?<=[।?!])\s+',p):
    n=len(s.split())
    if n<5 or n>24: print('  check',n,s)
for a in('आज','जी ','मुताबिक़','यानी','हमें नहीं मिला'):
    if re.search(r'(?<!\S)'+a.strip()+r'(?!\S)',p): print('  word',a,len(re.findall(r'(?<!\S)'+a.strip()+r'(?!\S)',p)))
