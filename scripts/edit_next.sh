#!/bin/sh
# Print the next N packets to launch (TODO, not launched in the last 40 min) and record them as launched.
cd "$(dirname "$0")/.." && python3 - "$1" <<'PY'
import json,os,sys,datetime as dt
n=int(sys.argv[1]); now=dt.datetime.now(dt.timezone.utc)
plan=json.load(open('data/edit/plan.json'))
recent={}
if os.path.exists('data/edit/launched.txt'):
    for l in open('data/edit/launched.txt'):
        p,t=l.split(); recent[p]=dt.datetime.fromisoformat(t.replace('Z','+00:00'))
def done(p):
    try: return set(plan[p])<=set(r['key'] for r in json.load(open(f'data/edit/out/{p}.json')))
    except Exception: return False
out=[p for p in plan if not done(p) and not (p in recent and (now-recent[p]).total_seconds()<2400)][:n]
with open('data/edit/launched.txt','a') as f:
    for p in out: f.write(f"{p} {now.strftime('%Y-%m-%dT%H:%M:%SZ')}\n")
print(' '.join(out))
PY
