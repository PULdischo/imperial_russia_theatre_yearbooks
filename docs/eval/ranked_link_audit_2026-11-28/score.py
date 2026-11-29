"""Compare blind readers' answers with the matcher's choice; weight by stratum size.

    uv run python docs/eval/ranked_link_audit_2026-11-28/score.py --key <key.csv> --answers <a1.csv> ... [--verdicts verdicts.csv]

--verdicts (optional): item,final,notes -- the adjudicated outcome after checking every non-agreement by hand
(final = right | wrong | none | unsure). Without it, reader agreement is reported as is.
"""
import argparse, csv, math
from collections import Counter, defaultdict

POP = {"honorific-list+ranked": 8624, "bare+ranked": 2499, "bare-sentence-initial+ranked": 107}

ap = argparse.ArgumentParser()
ap.add_argument("--key", required=True); ap.add_argument("--answers", nargs="+", required=True)
ap.add_argument("--verdicts"); ap.add_argument("--out")
a = ap.parse_args()
key = {r["item"]: r for r in csv.DictReader(open(a.key))}
ans = {}
for f in a.answers:
    for r in csv.DictReader(open(f)):
        ans[r["item"].strip()] = r
missing = sorted(set(key) - set(ans))
if missing: print("MISSING answers:", missing)

def outcome(k, r):
    x = (r["answer"] or "").strip()
    if x.upper().startswith("NONE"): return "reader_none"
    if x.upper().startswith("UNSURE"):
        opts = x.split(":", 1)[1].split("/") if ":" in x else []
        return "reader_unsure_incl_matcher" if k["matcher_letter"] in opts else "reader_unsure"
    return "agree" if x == k["matcher_letter"] else "disagree"

rows = []
for item, k in sorted(key.items()):
    if item not in ans: continue
    r = ans[item]
    rows.append({**k, "reader_answer": r["answer"], "reader_conf": r["confidence"], "reader_reason": r["reason"],
                 "outcome": outcome(k, r)})

print("Reader vs matcher, by stratum:")
by = defaultdict(Counter)
for r in rows: by[r["method"]][r["outcome"]] += 1
for m, c in by.items(): print(f"  {m:32} n={sum(c.values()):3}  {dict(c)}")

if a.verdicts:
    ver = {r["item"]: r for r in csv.DictReader(open(a.verdicts))}
    for r in rows:
        r["final"] = ver[r["item"]]["final"] if r["item"] in ver else ("right" if r["outcome"] == "agree" else "UNADJUDICATED")
        r["final_notes"] = ver.get(r["item"], {}).get("notes", "")
    print("\nAdjudicated, by stratum (wrong = linked to the wrong person, incl. person not among candidates):")
    tot_w = tot_u = 0.0
    for m, n_pop in POP.items():
        sub = [r for r in rows if r["method"] == m]
        c = Counter(r["final"] for r in sub)
        n = len(sub); w = c["wrong"] + c["none"]; u = c["unsure"]
        p = w / n if n else 0
        se = math.sqrt(p * (1 - p) / n) if n else 0
        print(f"  {m:32} n={n:3} right={c['right']} wrong={c['wrong']} none={c['none']} unsure={u}"
              f" -> wrong {p:.1%} (±{1.96*se:.1%}); ≈{p*n_pop:,.0f} of {n_pop:,}")
        tot_w += p * n_pop; tot_u += (u / n if n else 0) * n_pop
    N = sum(POP.values())
    print(f"  ALL ranked links (weighted): ≈{tot_w:,.0f} wrong of {N:,} ({tot_w/N:.1%}); ≈{tot_u:,.0f} undecidable from the evidence")

if a.out:
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("->", a.out)
