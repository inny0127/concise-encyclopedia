import re,runpy,sys
g=runpy.run_path('p_210_work.py')
for e in g['E']:
    print(len(re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',e['entry']).split()), len(re.findall(r'\[\[',e['entry'])), e['key'])
