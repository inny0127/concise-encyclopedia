# Quality pass runbook (autonomous; the owner asked for no questions and automatic resume)

Main session only runs scripts, launches agents, reviews summaries. Never edit entries in the main session.
Commit + push data/edit, data/condensed, data/ko, scripts to claude/amazing-allen-jc8lb3 after each step.
On usage-limit failures: stop; the hourly scheduled task resumes. Replies: one short Korean line.

## Phase A: English editor pass  (`python3 scripts/edit_pass.py status`)
- Rolling queue, max 20 agents running. Sonnet, background:
  "Working directory: /home/user/concise-encyclopedia. Read data/edit/PROMPT_edit.md and follow it exactly.
   Your packet: data/edit/in/p_NNN.txt -> write data/edit/out/p_NNN.json."
- Append "p_NNN <UTC time>" to data/edit/launched.txt for every launch. Only launch TODO packets that are not
  running: a packet launched in the last 40 minutes without an output file counts as running.
- Only launch packets that are in TODO and not already running. (data/edit/in is gitignored: `edit_pass.py prep`
  regenerates it in a fresh clone, but only BEFORE merge, since prep reads data/condensed.)
- Content-filter refusal: retry once; then split by hand is not supported, so leave the packet (originals stay).

## Phase B: merge + checks (when status says todo 0)
1. `edit_pass.py merge`; review data/edit/rejected.txt (originals kept) and headword_changes.txt (ignored).
2. `scripts/americanize.py`; `scripts/validate.py`; `scripts/fact_check.py` (background, slow).
3. Real flags -> Sonnet fix agents (one per condensed file group, like earlier waves). Fix validator false positives.

## Phase C: Korean re-translation of data/edit/changed.json  (see RUNBOOK section added below)
## Phase D: rebuild English (build_book.py, 3 volumes + --light) and Korean (build_book_ko.py --volumes 3 + --light),
   send light PDFs to the user, update CLAUDE.md, disable the scheduled task.

## Phase C detail: Korean re-translation (after phase B is complete and committed)
1. `python3 scripts/ko_pipeline.py tr2-prep` -> data/ko/tr_in2/u_NNN.txt (40 changed entries each).
2. Rolling queue, max 20, Sonnet, background:
   "Working directory: /home/user/concise-encyclopedia. Read data/ko/PROMPT_tr2.md and follow it exactly with GROUP = u_NNN."
   Progress: `ko_pipeline.py tr2-status`. Content-filter refusal: retry once, then leave it (old Korean stays).
3. `ko_pipeline.py tr2-merge` (writes into data/ko/tr_out), `python3 scripts/ko_fix_links.py`, `ko_pipeline.py assemble`,
   `python3 scripts/check_ko.py data/ko/translated`; real flags -> Sonnet fix agents (data/ko/PROMPT_fix.md style,
   split by tr_out file), then assemble again.
