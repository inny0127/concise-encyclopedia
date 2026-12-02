"""Editor pass over the whole English book (Sonnet editors; pilot in data/audit showed ok 41% -> 72%).

  prep     data/edit/in/p_NNN.txt + data/edit/plan.json + data/edit/orig.json (original entries, once)
  status   done / todo packets (todo = no valid output file)
  merge    apply data/edit/out/*.json (and pilot Level 4-5 edits from data/audit/edit_out) to data/condensed;
           headword/sort_key stay original (changes are logged); over-limit or broken entries are rejected
           (original kept) and listed in data/edit/rejected.txt; data/edit/changed.json lists keys whose text changed.
"""
import glob, json, os, re, sys, textwrap

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = lambda *p: os.path.join(ROOT, "data", *p)
LIMITS = {1: (350, 500, 600), 2: (350, 500, 600), 3: (200, 280, 330), 4: (100, 150, 180), 5: (50, 90, 110)}
PER = {1: 10, 2: 10, 3: 15, 4: 20, 5: 20}

def wrap(label, text):
    text = " ".join((text or "").split())
    return [f"{label}:"] + textwrap.wrap(text, 150) + [""] if text else []

def words(t):
    return len(re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", re.sub(r"\[\[([^|\]]*)\]\]", r"\1", t)).split())

def src(k):
    return json.load(open(D("condense_input", k + ".json"), encoding="utf-8"))

def condensed():
    out = {}
    for f in sorted(glob.glob(D("condensed", "*.json"))):
        g = os.path.basename(f)[:-5]
        for e in json.load(open(f, encoding="utf-8")):
            out[e["key"]] = (g, e)
    return out

def pilot():
    out = {}
    for f in glob.glob(D("audit", "edit_out", "*.json")):
        for e in json.load(open(f, encoding="utf-8")):
            out[e["key"]] = e
    return out

def load_out(p):
    f = D("edit", "out", p + ".json")
    try:
        rows = json.load(open(f, encoding="utf-8"))
        return {r["key"]: r for r in rows if isinstance(r, dict) and r.get("entry")}
    except Exception:
        return None

def prep():
    C = condensed()
    if not os.path.exists(D("edit", "orig.json")):
        json.dump({k: e for k, (g, e) in C.items()}, open(D("edit", "orig.json"), "w", encoding="utf-8"), ensure_ascii=False)
    P = pilot()
    lv = {k: src(k)["level"] for k in C}
    keys = [k for k in C if not (k in P and lv[k] >= 4)]
    order = {4: 0, 5: 1, 3: 2, 2: 3, 1: 4}
    keys.sort(key=lambda k: (order[lv[k]], k))
    plan, cur, n = {}, [], 0
    for k in keys:
        if cur and (lv[cur[0]] != lv[k] or len(cur) >= PER[lv[k]]):
            plan[f"p_{n:03d}"] = cur; n += 1; cur = []
        cur.append(k)
    plan[f"p_{n:03d}"] = cur
    for p, ks in plan.items():
        out = []
        for k in ks:
            s, e = src(k), C[k][1]
            lo, hi, mx = LIMITS[s["level"]]
            out += [f"=== KEY: {k}", f"TITLE: {s['title']} (Level {s['level']}: target {lo}-{hi} words, hard max {mx}; {s['category']})",
                    "CROSSREF_CANDIDATES: " + textwrap.fill(" ; ".join(s["crossref_candidates"]), 150), ""]
            for lab, fld in (("wikidata_description", "description"), ("wikipedia_lead", "wiki_lead"),
                             ("wikipedia_excerpt", "wiki_excerpt"), ("grokipedia_lead", "grok_lead")):
                out += wrap("SOURCE " + lab, s.get(fld))
            out += [f"CURRENT headword: {e['headword']}", "CURRENT ENTRY:"]
            paras = [x for x in e["entry"].split("\n\n") if x.strip()]
            for i, para in enumerate(paras):
                if i:
                    out.append("[PARAGRAPH BREAK]")
                out += textwrap.wrap(" ".join(para.split()), 150)
            out.append("")
        open(D("edit", "in", p + ".txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    json.dump(plan, open(D("edit", "plan.json"), "w"), indent=0)
    print(len(plan), "packets,", len(keys), "entries; pilot entries reused:", len(C) - len(keys))

def status():
    plan = json.load(open(D("edit", "plan.json")))
    todo = [p for p, ks in plan.items() if not ((o := load_out(p)) and set(ks) <= set(o))]
    print(f"done {len(plan) - len(todo)}/{len(plan)} packets; todo {len(todo)}")
    print("TODO:", " ".join(todo[:60]) + (" ..." if len(todo) > 60 else ""))

def merge():
    plan = json.load(open(D("edit", "plan.json")))
    orig = json.load(open(D("edit", "orig.json"), encoding="utf-8"))
    new = {}
    for p, ks in plan.items():
        o = load_out(p) or {}
        for k in ks:
            if k in o:
                new[k] = o[k]
    P = pilot()
    for k, e in P.items():
        if k in orig and src(k)["level"] >= 4 and k not in new:
            new[k] = e
    rejected, hw, changed = [], [], []
    by_group = {}
    C = condensed()
    for k, (g, e) in C.items():
        by_group.setdefault(g, []).append(k)
    for g, ks in by_group.items():
        f = D("condensed", g + ".json")
        rows = json.load(open(f, encoding="utf-8"))
        for r in rows:
            k = r["key"]
            if k not in new or k not in orig:
                continue
            t = new[k]["entry"].strip()
            t = re.sub(r"\s*\[PARAGRAPH BREAK\]\s*", "\n\n", t)
            lvl = src(k)["level"]
            if lvl >= 4:
                t = " ".join(t.split())
            if words(t) > LIMITS[lvl][2] or t.count("[[") != t.count("]]") or words(t) < 15:
                rejected.append(f"{k}\twords={words(t)}"); r["entry"] = orig[k]["entry"]; continue
            if new[k].get("headword") and new[k]["headword"] != orig[k]["headword"]:
                hw.append(f"{k}\t{orig[k]['headword']}\t->\t{new[k]['headword']}")
            r["entry"] = t
            if t != orig[k]["entry"]:
                changed.append(k)
        open(f, "w", encoding="utf-8").write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in rows) + "\n]\n")
    open(D("edit", "rejected.txt"), "w").write("\n".join(rejected) + "\n")
    open(D("edit", "headword_changes.txt"), "w").write("\n".join(hw) + "\n")
    json.dump(sorted(changed), open(D("edit", "changed.json"), "w"), indent=0)
    print(f"merged {len(new)}; changed {len(changed)}; rejected {len(rejected)}; headword changes logged {len(hw)}")

{"prep": prep, "status": status, "merge": merge}[sys.argv[1]]()
