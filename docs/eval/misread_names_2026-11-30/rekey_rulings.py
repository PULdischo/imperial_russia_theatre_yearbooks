"""Re-key review_mention_links.csv rows after text corrections change a ruled mention's surface (Легать 3-й -> Легатъ 3-й).

Each ruling is located in the CURRENT matcher output (block, surface, occurrence -> char_start), its position is mapped
through the text correction (difflib on the reflowed block, old -> new), and the mention at that position in the NEW
matcher output (run on the corrected text with rulings off) gives the new surface and occurrence. Rows whose key does
not change are written unchanged; every changed key is listed.

    uv run python docs/eval/misread_names_2026-11-30/rekey_rulings.py --old-blocks A --new-blocks B \
        --old-mentions OLD.csv --new-mentions NEW_NO_RULINGS.csv --out links.csv
"""
import argparse, csv, difflib, sys, collections
sys.path.insert(0, "pipeline")
import match_review_mentions as M
csv.field_size_limit(10**9)
ap = argparse.ArgumentParser()
for x in ("--old-blocks", "--new-blocks", "--old-mentions", "--new-mentions", "--out"): ap.add_argument(x, required=True)
a = ap.parse_args()
def blocks(p):
    return {b["block_id"]: M.reflow(b["text"] or b["caption_text"] or "") for b in csv.DictReader(open(p, encoding="utf-8"))}
OB, NB = blocks(a.old_blocks), blocks(a.new_blocks)
def occ_index(rows):
    """(block, surface, occurrence) -> row, and row -> occurrence, in CSV (emission) order, person mentions only"""
    seen, idx = collections.Counter(), {}
    for r in rows:
        if r["mention_type"] != "person": continue
        k = (r["block_id"], r["surface"]); idx[(k[0], k[1], seen[k])] = r; seen[k] += 1
    return idx
old_rows = list(csv.DictReader(open(a.old_mentions, encoding="utf-8")))
new_rows = list(csv.DictReader(open(a.new_mentions, encoding="utf-8")))
OLD = occ_index(old_rows); NEW = occ_index(new_rows)
new_at = {(r["block_id"], int(r["char_start"])): r for r in new_rows if r["mention_type"] == "person"}
new_occ = {(r["block_id"], int(r["char_start"])): occ for (b, s, occ), r in NEW.items()}
def map_pos(bid, pos):
    o, n = OB.get(bid, ""), NB.get(bid, "")
    if o == n: return pos
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, o, n, autojunk=False).get_opcodes():
        if i1 <= pos < i2:
            return j1 + (pos - i1) if tag == "equal" else j1
    return pos + (len(n) - len(o))
links = list(csv.DictReader(open("docs/eval/review_mention_links.csv", encoding="utf-8")))
changed, lost = [], []
for l in links:
    r = OLD.get((l["block_id"], l["surface"], int(l["occurrence"])))
    if r is None: lost.append(l); continue
    p = map_pos(l["block_id"], int(r["char_start"]))
    nr = new_at.get((l["block_id"], p))
    if nr is None: lost.append(l); continue
    ns, no = nr["surface"], str(new_occ[(l["block_id"], p)])
    if (ns, no) != (l["surface"], l["occurrence"]):
        changed.append((l["block_id"], l["surface"], l["occurrence"], ns, no))
# Only the key prefix of each changed line is rewritten; every other byte of the file (quoting, the
# mixed line endings, a row with an extra field) stays exactly as it was.
raw = open("docs/eval/review_mention_links.csv", "rb").read().decode("utf-8")
lines = raw.splitlines(keepends=True)
# locate every line by its OLD key before rewriting any (a re-keyed row can take a key another row is leaving)
plan = []
for bid, s0, o0, s1, o1 in changed:
    pre, new = f"{bid},{s0},{o0},", f"{bid},{s1},{o1},"
    hit = [i for i, ln in enumerate(lines) if ln.startswith(pre)]
    assert len(hit) == 1, (pre, hit)
    plan.append((hit[0], pre, new))
for i, pre, new in plan:
    lines[i] = new + lines[i][len(pre):]
keys = collections.Counter(",".join(ln.split(",")[:3]) for ln in lines[1:] if ln.strip())
assert not [k for k, n in keys.items() if n > 1], "duplicate keys after re-keying"
open(a.out, "wb").write("".join(lines).encode("utf-8"))
print(len(links), "rulings;", len(changed), "re-keyed;", len(lost), "NOT FOUND")
for c in changed: print("  ", c)
for l in lost: print("  LOST", l["block_id"], l["surface"], l["occurrence"])
