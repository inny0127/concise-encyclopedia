"""Editor-pass pilot on the audited sample.

  prep      data/audit/edit_in/e_NN.txt   (sources, link candidates, current entry; same order as a_NN)
  reaudit   data/audit/in2/a_NN.txt       (same as a_NN but with the edited entry, for a blind re-audit)
  compare   scores before (out/) vs after (out2/) by stratum, plus validate-style length check
"""
import collections, glob, json, os, re, statistics as st, sys, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..")
D = lambda *p: os.path.join(ROOT, "data", *p)
sample = json.load(open(D("audit", "sample.json")))
stratum = {k: s for s, k in sample}
LIMITS = {1: (350, 500, 600), 2: (350, 500, 600), 3: (200, 280, 330), 4: (100, 150, 180), 5: (50, 90, 110)}

def wrap(label, text):
    text = " ".join((text or "").split())
    return [f"{label}:"] + textwrap.wrap(text, 150) + [""] if text else []

def condensed():
    out = {}
    for f in glob.glob(D("condensed", "*.json")):
        for e in json.load(open(f, encoding="utf-8")):
            out[e["key"]] = e
    return out

def src(k):
    return json.load(open(D("condense_input", k + ".json"), encoding="utf-8"))

def sources(s):
    return (wrap("SOURCE wikidata_description", s.get("description")) + wrap("SOURCE wikipedia_lead", s.get("wiki_lead"))
            + wrap("SOURCE wikipedia_excerpt", s.get("wiki_excerpt")) + wrap("SOURCE grokipedia_lead", s.get("grok_lead")))

def edited():
    out = {}
    for f in glob.glob(D("audit", "edit_out", "*.json")):
        for e in json.load(open(f, encoding="utf-8")):
            out[e["key"]] = e
    return out

def words(t):
    return len(re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", re.sub(r"\[\[([^|\]]*)\]\]", r"\1", t)).split())

cmd = sys.argv[1]
if cmd == "prep":
    os.makedirs(D("audit", "edit_in"), exist_ok=True)
    C = condensed()
    for i in range(0, len(sample), 20):
        out = []
        for _, k in sample[i:i + 20]:
            s, e = src(k), C[k]
            lo, hi, mx = LIMITS[s["level"]]
            out += [f"=== KEY: {k}", f"TITLE: {s['title']} (Level {s['level']}: target {lo}-{hi} words, hard max {mx}; {s['category']})",
                    "CROSSREF_CANDIDATES: " + textwrap.fill(" ; ".join(s["crossref_candidates"]), 150), ""]
            out += sources(s)
            out += [f"CURRENT headword: {e['headword']}", f"CURRENT sort_key: {e['sort_key']}"] + wrap("CURRENT ENTRY", e["entry"])
        open(D("audit", "edit_in", f"e_{i // 20:02d}.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
elif cmd == "reaudit":
    os.makedirs(D("audit", "in2"), exist_ok=True)
    E = edited()
    for i in range(0, len(sample), 20):
        out = []
        for _, k in sample[i:i + 20]:
            s, e = src(k), E[k]
            out += [f"=== KEY: {k}", f"TITLE: {s['title']} (Level {s['level']}, {s['category']})", ""] + sources(s)
            out += wrap(f"ENTRY (headword: {e['headword']})", e["entry"])
        open(D("audit", "in2", f"a_{i // 20:02d}.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
elif cmd == "compare":
    def load(d):
        return {r["key"]: r for f in glob.glob(D("audit", d, "a_*.json")) for r in json.load(open(f, encoding="utf-8"))}
    A, B, C, E = load("out"), load("out2"), condensed(), edited()
    keys = [k for k in A if k in B]
    by = collections.defaultdict(list)
    for k in keys:
        by[stratum[k]].append(k); by["ALL"].append(k)
    for s, ks in sorted(by.items()):
        row = [f"{s:9} n={len(ks)}"]
        for d in ("accuracy", "coverage", "prose"):
            row.append(f"{d} {st.mean(A[k][d] for k in ks):.2f}->{st.mean(B[k][d] for k in ks):.2f}")
        va, vb = collections.Counter(A[k]["verdict"] for k in ks), collections.Counter(B[k]["verdict"] for k in ks)
        row.append(f"ok {va['ok']}->{vb['ok']}")
        ia = sum(1 for k in ks for i in A[k]["issues"] if i["type"] in ("error", "unsupported", "misleading"))
        ib = sum(1 for k in ks for i in B[k]["issues"] if i["type"] in ("error", "unsupported", "misleading"))
        row.append(f"err/unsup/misl {ia}->{ib}")
        print("  ".join(row))
    over = [(k, words(E[k]["entry"])) for k in E if words(E[k]["entry"]) > LIMITS[src(k)["level"]][2]]
    print("over hard max:", over)
    wa = st.mean(words(C[k]["entry"]) for k in E); wb = st.mean(words(E[k]["entry"]) for k in E)
    print(f"mean words {wa:.0f} -> {wb:.0f}")
