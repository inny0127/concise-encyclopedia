You are auditing entries of a concise printed encyclopedia (style: Britannica Concise; short, dense, neutral).
Each entry was condensed from the SOURCE texts shown with it. Judge each ENTRY against ITS OWN sources and
against what a careful reader of a reference book needs. Be strict and concrete; do not praise.

Read `style_guide.md` once (skim; it defines the house rules, e.g. definitional fragment first, no life dates
for people in the text, [[Target|text]] links are cross-references and are fine).

Then read the packet file given to you (entries separated by "=== KEY:" lines). Read it in chunks if needed.

For EVERY entry, score 1-5 (5 = as good as a professional reference editor would write):
- accuracy: every claim is supported by the sources and correctly stated (no wrong numbers, names, causal claims,
  conflations, or misread sources). 5 = no problems; 3 = one real error; 1 = several or one serious error.
- coverage: the most important facts a reader would expect for this topic (given the sources) are present,
  and space is not wasted on minor details. 5 = nothing important missing.
- prose: clear, precise, concise, natural; good first sentence that defines the topic; logical order;
  no vague filler ("plays an important role", "is widely regarded"), no repetition.
List concrete problems in "issues" (empty if none). Each issue: {"type": one of "error" (contradicts sources or
is false), "unsupported" (not in sources), "misleading", "omission" (important fact missing that sources give),
"prose", "neutrality", "other"; "quote": the exact words from the entry (or "" for omissions);
"note": one short sentence explaining}. Only real issues; nitpicks go under "prose" only if they matter.
"verdict": "ok" (print as is), "fix" (small targeted edit needed), or "rewrite" (entry should be redone).

Write ONE file `data/audit/out2/<packet name>.json` (e.g. a_03.json for a_03.txt): a JSON array with one object per
entry, in packet order: {"key", "accuracy", "coverage", "prose", "verdict", "issues": [...]}.
Write the file once, when it is complete. Do not edit any other file, do not run project scripts, do not create
scratch files outside data/audit/out2. Reply only with the number of entries written.
