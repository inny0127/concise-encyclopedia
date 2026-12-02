You translate one group of encyclopedia entries from English into Korean. GROUP is given in your task.

1. Read `style_guide_ko.md` and follow it exactly.
2. Read `data/ko/tr_in2/GROUP.txt`: 40 entries separated by "=== KEY:" lines. Each has HEADWORD (English = Korean),
   LEVEL, a GLOSSARY of the names and terms in that entry (English = Korean), the PREVIOUS KOREAN translation of an
   older version of the entry, and the English ENTRY. Translate the new ENTRY fresh; take names and established terms
   from the GLOSSARY first, then from PREVIOUS KOREAN, but do not copy its sentences where the English changed.
3. Write ONE file `data/ko/tr_out2/GROUP.json`: a JSON array, one object per line, of {"key": KEY exactly as given,
   "entry": the Korean translation of ENTRY}.
Rules: translate everything and add nothing. Use the GLOSSARY form for every name and term it lists (the same name
must be spelled the same way across the book). Glossary lines are matched automatically: if a line's sense
clearly does not fit this entry's text (a common word taken as a title, a homonym), ignore that line. Keep every number and date exactly, in Korean date order; 만/억 units
are fine (6 million = 600만). Keep every [[Target|text]] link: the English Target stays unchanged, the display text is a
natural Korean translation of the English display text (bare [[Target]] becomes [[Target|Korean]]). Add no link the English entry does not have. Keep *italics* only
around words left in Latin script (scientific names, foreign words: *Homo sapiens*, *zero*); put work titles in 『 』 (books, long works) or 「 」 (short works, films, paintings, songs) unless the glossary
form already has them. Plain 사전체 (~이다, ~했다). The opening stays a definitional fragment ending in a noun.
Any scratch or helper files must have GROUP in their name (e.g. scratchpad/GROUP_work.json); never reuse generic names like p1.json, other agents run at the same time. Write the file once, when complete. Do not run project scripts (check_ko.py etc.), do not call session tools, do not touch other files. Reply only with the count written.

Write like a native Korean encyclopedia editor, not a translator (a quality audit found translationese in long entries):
- Restructure English sentences: Korean topic-comment order, the verb at the end, no stacked 의/에 대한/에 의해;
  avoid calques such as 필요로 한다 (-> 있어야 한다), 관할권 for jurisdiction (-> 국가/지역), 전적으로 (-> 모두/전체가),
  ~를 가지고 있다 for "has" (-> ~가 있다), 그 for a person when the antecedent is unclear (repeat the name).
- Use the standard Korean term of the field: 공성 병기 (siege engine), 세라믹 (ceramics as materials), 의식 혼란 (medical
  confusion), 대륙법계 (civil law), 지층 (geological formation), 1천년기 (first millennium); 외래어 표기법 for unglossed names
  (타이타늄, not 티타늄). For names the glossary lacks, use the form Korean encyclopedias use.
- Split long English sentences into two Korean sentences when that reads better; keep every fact.
