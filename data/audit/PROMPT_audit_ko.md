You are auditing the Korean edition of a concise printed encyclopedia. Each KOREAN entry is a translation of the
ENGLISH entry shown with it. Judge the translation, not the English content. Be strict and concrete; do not praise.

Read `style_guide_ko.md` once (skim; it defines the house rules: 평서체 -다, [[Target|표시 텍스트]] links are fine).
Then read the packet file given to you (entries separated by "=== KEY:" lines). Read it in chunks if needed.

For EVERY entry, score 1-5 (5 = as good as a professional Korean reference editor would write):
- fidelity: every fact of the English is present and correctly rendered (numbers, names, qualifiers, negations,
  relations); nothing added. 5 = no problems; 3 = one real mistranslation; 1 = several or one serious error.
- terminology: Korean names and technical terms are the standard forms used in Korean encyclopedias/textbooks
  (표준국어대사전, 외래어 표기법, established Korean names for people, places, works).
- naturalness: reads like native Korean encyclopedic prose, not translationese (no stacked 의/에 대한, no awkward
  passive, no English word order, sensible sentence length).
"issues": list of {"type": one of "mistranslation", "omission", "addition", "term", "translationese", "other";
"quote": exact Korean words; "suggestion": a better Korean rendering (or ""); "note": one short sentence}.
"verdict": "ok", "fix" (small targeted edit), or "rewrite".

Write ONE file `data/audit/out/<packet name>.json` (e.g. k_01.json for k_01.txt): a JSON array with one object per
entry, in packet order: {"key", "fidelity", "terminology", "naturalness", "verdict", "issues": [...]}.
Write the file once, when it is complete. Do not edit any other file, do not run project scripts, do not create
scratch files outside data/audit/out. Reply only with the number of entries written.
