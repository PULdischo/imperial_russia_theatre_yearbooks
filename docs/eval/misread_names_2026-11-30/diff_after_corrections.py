"""Old vs corrected review layer: person mentions matched through the text correction (position mapped by difflib).
    uv run python docs/eval/misread_names_2026-11-30/diff_after_corrections.py OLD_BLOCKS NEW_BLOCKS OLD_MENTIONS NEW_MENTIONS DB OUT
"""
import csv, difflib, sys, collections
sys.path.insert(0, "pipeline")
import duckdb
import match_review_mentions as M
csv.field_size_limit(10**9)
ob, nb, om, nm, db, out_p = sys.argv[1:7]
def blocks(p): return {b["block_id"]: M.reflow(b["text"] or b["caption_text"] or "") for b in csv.DictReader(open(p, encoding="utf-8"))}
OB, NB = blocks(ob), blocks(nb)
def pm(p): return {(r["block_id"], int(r["char_start"])): r for r in csv.DictReader(open(p, encoding="utf-8")) if r["mention_type"] == "person"}
O, N = pm(om), pm(nm)
ops = {}
def map_pos(bid, pos):
    o, n = OB.get(bid, ""), NB.get(bid, "")
    if o == n: return pos
    if bid not in ops: ops[bid] = difflib.SequenceMatcher(None, o, n, autojunk=False).get_opcodes()
    for tag, i1, i2, j1, j2 in ops[bid]:
        if i1 <= pos < i2: return j1 + (pos - i1) if tag == "equal" else j1
    return pos + len(n) - len(o)
con = duckdb.connect(db, read_only=True)
name = {str(r[0]): r[1] for r in con.execute("select person_id, display_name from research.person").fetchall()}
matched, rows, cat = set(), [], collections.Counter()
for (bid, s), r in O.items():
    k = (bid, map_pos(bid, s)); n = N.get(k)
    if n is None: cat["mention gone"] += 1; rows.append(("gone", bid, r["surface"], "", name.get(r["entity_id"], ""), "")); continue
    matched.add(k)
    if n["surface"] != r["surface"]: cat["surface corrected"] += 1
    if n["entity_id"] != r["entity_id"]:
        kind = "tie->linked" if not r["entity_id"] else ("linked->tie" if not n["entity_id"] else "moved")
        cat[kind] += 1; rows.append((kind, bid, r["surface"], n["surface"], name.get(r["entity_id"], ""), name.get(n["entity_id"], "")))
for k, n in N.items():
    if k in matched: continue
    kind = "new mention, linked" if n["entity_id"] else "new mention, tie/unlinked"
    cat[kind] += 1; t = NB[k[0]]
    rows.append((kind, k[0], "", n["surface"], "", name.get(n["entity_id"], "") or f"({n['candidates_n']} candidates)"))
print(dict(cat))
with open(out_p, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["kind", "block_id", "surface_before", "surface_after", "person_before", "person_after"]); w.writerows(sorted(rows))
