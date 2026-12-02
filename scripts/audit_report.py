"""Summarize data/audit/out/*.json by stratum (sample.json) -> stdout and data/audit/report.txt."""
import collections, glob, json, os, statistics as st

ROOT = os.path.join(os.path.dirname(__file__), "..", "data", "audit")
stratum = {k: s for s, k in json.load(open(os.path.join(ROOT, "sample.json")))}
lines = []
def p(*a): lines.append(" ".join(str(x) for x in a))

for prefix, dims in (("a_", ("accuracy", "coverage", "prose")), ("k_", ("fidelity", "terminology", "naturalness"))):
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "out", prefix + "*.json"))):
        rows += json.load(open(f, encoding="utf-8"))
    if not rows:
        continue
    p(f"== {'English' if prefix == 'a_' else 'Korean'}: {len(rows)} entries")
    by = collections.defaultdict(list)
    for r in rows:
        by[stratum.get(r["key"], "?")].append(r)
        by["ALL"].append(r)
    for s, rs in sorted(by.items()):
        v = collections.Counter(r["verdict"] for r in rs)
        it = collections.Counter(i["type"] for r in rs for i in r["issues"])
        means = "  ".join(f"{d} {st.mean(r[d] for r in rs):.2f}" for d in dims)
        p(f"{s:9} n={len(rs):3}  {means}  ok/fix/rewrite {v['ok']}/{v['fix']}/{v['rewrite']}  issues {dict(it)}")
    p("")
open(os.path.join(ROOT, "report.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))
