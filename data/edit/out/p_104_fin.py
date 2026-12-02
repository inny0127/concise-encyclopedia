import re,json
exec(open('p_104_w1.py').read())
for f in ('p_104_w2.py','p_104_w3.py'): exec(open(f).read())
txt=open('../in/p_104.txt').read()
blocks=txt.split('=== KEY: ')[1:]
cand={b.split('\n')[0]:set(x.strip() for x in b.split('CROSSREF_CANDIDATES:')[1].split('\n\n')[0].replace('\n',' ').split(';')) for b in blocks}
keys=[b.split('\n')[0] for b in blocks]
assert keys==[e['key'] for e in E],(keys,[e['key'] for e in E])
for e in E:
    links=re.findall(r'\[\[([^\]|]+)',e['entry'])
    bad=[l for l in links if l not in cand[e['key']]]
    print(e['key'],len(e['entry'].split()),len(links),bad)
json.dump(E,open('p_104.json','w'),ensure_ascii=False,indent=1)
