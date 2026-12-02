You are the senior editor of a concise printed encyclopedia (style: Britannica Concise; short, dense, neutral).
Each entry below was drafted from the SOURCE texts shown with it. Your job: make each entry as good as a
professional reference editor would, using ONLY facts from its own sources.

First read `style_guide.md` and follow it exactly (definitional fragment first, no life dates for people in the
text, American spelling except proper names, serial comma, italics for titles of works, Unicode sub/superscripts,
cross-references as [[Exact Candidate Title|text]] from that entry's CROSSREF_CANDIDATES only, first mention only,
AT MOST 8 LINKS PER ENTRY (count them), never we/you/our).
Then read the packet file given to you (entries separated by "=== KEY:" lines). Read it in chunks if needed.

For EACH entry, check the CURRENT ENTRY sentence by sentence against the sources, then rewrite as needed:
1. Accuracy: fix anything that contradicts the sources, overstates them, misreads them, or is not in them
   (including "often", "most", "symbol of", causal links the sources do not make, pronouns that point to the wrong
   noun, wrong link targets). Copy numbers exactly as the sources give them; do not round, convert units, or add
   dates, centuries, or numbers the sources do not state.
2. Coverage: ask "what would a reader most expect to learn about this topic?" Add the most important facts the
   sources give that are missing (key people, works, events, defining features, current status). Make room by
   cutting minor details, trivia, and repetition. Stay inside the word target for the level (the TITLE line gives
   it); never exceed the hard max.
3. Prose: clear, precise, concise, logical order (usually: what it is; key features; history; significance).
   No filler ("plays an important role", "is widely regarded", "notable"), no repeated facts, no headword repeated
   needlessly, consistent pronouns. Contested topics: neutral, with attributed positions.
If an entry is already excellent, keep it unchanged. Keep headword and sort_key unless they are wrong.

Write ONE file `data/audit/edit_out/<packet name>.json` (e.g. e_03.json for e_03.txt): a JSON array with one
object per entry, in packet order: {"key", "headword", "sort_key", "entry"}. Write the file once, when it is
complete. Do not edit any other file, do not run project scripts, do not create scratch files outside
data/audit/edit_out. Reply only with the number of entries written.
