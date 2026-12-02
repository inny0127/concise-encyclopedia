"""Build quality-audit packets: a stratified random sample of finished entries with their sources.

English: 100 Sonnet (Level 1-3), 100 Haiku Level 4, 100 Haiku Level 5 -> data/audit/in/a_NN.txt (20 per file).
Korean: 100 of those entries, Korean text vs. English entry -> data/audit/in/k_NN.txt (50 per file).
"""
import glob, json, os, random, textwrap

random.seed(20261202)
ROOT = os.path.join(os.path.dirname(__file__), "..")
D = lambda *p: os.path.join(ROOT, "data", *p)

def wrap(label, text):
    text = " ".join((text or "").split())
    return [f"{label}:"] + textwrap.wrap(text, 150) + [""] if text else []

entries = {}
for f in glob.glob(D("condensed", "*.json")):
    g = os.path.basename(f)[:-5]
    for e in json.load(open(f, encoding="utf-8")):
        entries[e["key"]] = (g, e)
ko = {}
for f in glob.glob(D("ko", "translated", "*.json")):
    for e in json.load(open(f, encoding="utf-8")):
        ko[e["key"]] = e

strata = {"sonnet": [], "haiku_L4": [], "haiku_L5": []}
for k, (g, e) in entries.items():
    p = D("condense_input", k + ".json")
    if not os.path.exists(p) or k not in ko:
        continue
    lvl = json.load(open(p, encoding="utf-8"))["level"]
    if g.startswith("sonnet"):
        strata["sonnet"].append(k)
    elif lvl == 4:
        strata["haiku_L4"].append(k)
    elif lvl == 5:
        strata["haiku_L5"].append(k)

sample = []
for s, ks in strata.items():
    for k in random.sample(sorted(ks), 100):
        sample.append((s, k))
random.shuffle(sample)
json.dump(sample, open(D("audit", "sample.json"), "w"), indent=0)

for i in range(0, len(sample), 20):
    out = []
    for s, k in sample[i:i + 20]:
        src = json.load(open(D("condense_input", k + ".json"), encoding="utf-8"))
        g, e = entries[k]
        out += [f"=== KEY: {k}", f"TITLE: {src['title']} (Level {src['level']}, {src['category']})", ""]
        out += wrap("SOURCE wikidata_description", src.get("description"))
        out += wrap("SOURCE wikipedia_lead", src.get("wiki_lead"))
        out += wrap("SOURCE wikipedia_excerpt", src.get("wiki_excerpt"))
        out += wrap("SOURCE grokipedia_lead", src.get("grok_lead"))
        out += wrap(f"ENTRY (headword: {e['headword']})", e["entry"])
    open(D("audit", "in", f"a_{i // 20:02d}.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")

kos = [k for _, k in sample][:100]
for i in range(0, 100, 50):
    out = []
    for k in kos[i:i + 50]:
        g, e = entries[k]
        out += [f"=== KEY: {k}", ""] + wrap(f"ENGLISH (headword: {e['headword']})", e["entry"])
        out += wrap(f"KOREAN (headword: {ko[k]['ko_headword']})", ko[k]["entry"])
    open(D("audit", "in", f"k_{i // 50:02d}.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print({s: len(v) for s, v in strata.items()}, "sampled", len(sample))
