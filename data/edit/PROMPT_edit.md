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
   dates, centuries, or numbers the sources do not state (keep 372.15, not 372; a century or decade the
   sources do not name counts as a new date; do not expand a range like 1904-08 into a new date).
   Check each link target against that entry's CROSSREF_CANDIDATES list.
2. Coverage: ask "what would a reader most expect to learn about this topic?" Add the most important facts the
   sources give that are missing (key people, works, events, defining features, current status). Make room by
   cutting minor details, trivia, and repetition. Stay inside the word target for the level (the TITLE line gives
   it): the book's length is fixed, so go at most 10% above the target's upper end (Level 4: 165 words, Level 5: 100,
   Level 3: 300, Level 1-2: 540) and never exceed the hard max. Prefer cutting a minor detail to running long.
3. Prose: clear, precise, concise, logical order (usually: what it is; key features; history; significance).
   No filler ("plays an important role", "is widely regarded", "notable"), no repeated facts, no headword repeated
   needlessly, consistent pronouns. Contested topics: neutral, with attributed positions.
If an entry is already excellent, keep it unchanged.
Paragraphs: Level 1-3 entries may have several paragraphs; in the packet they are separated by a
"[PARAGRAPH BREAK]" line. Keep a sensible paragraph structure and write breaks as \n\n inside the JSON string.
Level 4-5 entries are one paragraph.
Read the sources fully for every entry (do not skim or only grep them). Keep headword and sort_key unless they are wrong.

Write ONE file `data/edit/out/<packet name>.json` (e.g. p_003.json for p_003.txt): a JSON array with one
object per entry, in packet order: {"key", "headword", "sort_key", "entry"}. Write the file once, when it is
complete. Do not edit any other file, do not run project scripts, do not create scratch files outside
data/edit/out. If you use a helper script, name it data/edit/out/<packet name>_work.py and never run a script you did
not write yourself (other agents work in parallel). Reply only with the number of entries written.
