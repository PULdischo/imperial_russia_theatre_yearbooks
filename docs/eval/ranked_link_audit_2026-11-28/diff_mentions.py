"""Diff two match_review_mentions.py outputs (same spans) and list every person link that changes,
with context, before/after person, what production holds now, and a gender cross-check.

    uv run python docs/eval/ranked_link_audit_2026-11-28/diff_mentions.py BASE.csv FIX.csv DB.duckdb OUT.csv
"""
import csv, collections, sys
sys.path.insert(0, "pipeline")
import duckdb
from match_review_mentions import reflow, person_gender, canon_gender
csv.field_size_limit(10**9)
base, fix, db, out_p = sys.argv[1:5]
def load(p): return {(r["block_id"], r["char_start"], r["char_end"]): r for r in csv.DictReader(open(p, encoding="utf-8")) if r["mention_type"] == "person"}
A, B = load(base), load(fix)
c = duckdb.connect(db, read_only=True)
prod = {(r[0], str(r[1]), str(r[2])): (str(r[3]) if r[3] else "", r[4]) for r in c.execute(
    "select block_id, char_start, char_end, person_id, link_method from research.review_mention where mention_type='person'").fetchall()}
pers = {str(r[0]): (r[1], r[2]) for r in c.execute("select person_id, display_name, canonical_family_name from research.person").fetchall()}
text = {r[0]: reflow(r[1] or r[2] or "") for r in c.execute("select block_id, text, caption_text from research.review_passage").fetchall()}
def nm(pid): return pers.get(pid, ("", ""))[0]
def g(pid): d, f = pers.get(pid, ("", "")); return person_gender(d, f) or ""
out, cat = [], collections.Counter()
for k in A:
    a, b = A[k], B[k]
    if a["entity_id"] == b["entity_id"]: continue
    kind = "tie->linked" if not a["entity_id"] else ("linked->tie" if not b["entity_id"] else "moved")
    p = prod.get(k, ("?", "?"))
    t = text.get(k[0], ""); s, e = int(k[1]), int(k[2])
    sg = canon_gender(a["surface"].strip()) or ""
    flag = "GENDER?" if b["entity_id"] and sg and g(b["entity_id"]) and sg != g(b["entity_id"]) else ""
    cat[kind] += 1; cat["flag " + flag] += bool(flag)
    out.append({"kind": kind, "season": a["season"], "city": a["city"], "block_id": k[0], "char_start": k[1],
                "surface": a["surface"], "context": t[max(0, s - 80):s] + "⟦" + t[s:e] + "⟧" + t[e:e + 20],
                "before": nm(a["entity_id"]), "after": nm(b["entity_id"]), "check": flag,
                "production_now": nm(p[0]) if p[0] not in ("", "?") else p[0], "production_method": p[1],
                "production_overrides_matcher": p[0] != a["entity_id"], "method_after": b["link_method"],
                "reason_after": b["rank_reason"]})
print(dict(cat))
with open(out_p, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader()
    w.writerows(sorted(out, key=lambda r: (r["kind"], r["season"], r["block_id"], int(r["char_start"]))))
