import json,re,sys
sys.path.insert(0,'.')
order=[l[8:].strip() for l in open('../in/p_192.txt') if l.startswith('=== KEY: ')]
cands={}
cur=None
txt=open('../in/p_192.txt').read().split('=== KEY: ')[1:]
for b in txt:
    k=b.split('\n')[0].strip()
    m=re.search(r'CROSSREF_CANDIDATES: (.*?)\n\n',b,re.S)
    cands[k]=set(x.strip() for x in m.group(1).replace('\n',' ').split(';'))
E={}
for n in range(1,9):
    ns={}
    exec(open(f'p_192_work{n}.py').read(),ns)
    for k,v in ns.items():
        if isinstance(v,dict) and k.startswith('E'): E.update(v)
out=[]
for k in order:
    h,s,e=E[k]
    links=re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',e)
    bad=[l for l in links if l not in cands[k]]
    w=len(e.split())
    print(k,w,len(links),bad)
    out.append({"key":k,"headword":h,"sort_key":s,"entry":e})
json.dump(out,open('p_192.json','w'),ensure_ascii=False,indent=1)
print(len(out))
