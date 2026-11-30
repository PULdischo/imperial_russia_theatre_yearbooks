#!/usr/bin/env python3
"""Re-key person and work rulings whose mention changed under the caption corrections.

misread_names_2026-11-30/rekey_rulings.py maps a ruling by its mention's START only, and
only for person rulings. Caption corrections also change where a mention starts
(«(1-я жа Павлова 2-я» -> «(г-жа Павлова 2-я») and the surface of ruled WORK mentions
(«Земералда» -> «Эсмеральда»). Here each ruling's old span is mapped through the text
change (difflib on the reflowed block) and the new mention of the same type that
OVERLAPS it gives the new surface and occurrence. A ruling whose span maps onto no
mention, or onto two, is reported and left for a decision.

    uv run python <this> --old-blocks A --new-blocks B --old-mentions OLD.csv \
        --new-mentions NEW_NO_RULINGS.csv --out-dir DIR
Writes DIR/review_mention_links.csv and DIR/review_work_mention_links.csv (only the key
prefix of a changed row is rewritten) and prints every change.
"""
import argparse
import collections
import csv
import difflib
import sys

sys.path.insert(0, "pipeline")
import match_review_mentions as M  # noqa: E402

csv.field_size_limit(10 ** 9)
ap = argparse.ArgumentParser()
for x in ("--old-blocks", "--new-blocks", "--old-mentions", "--new-mentions", "--out-dir"):
    ap.add_argument(x, required=True)
a = ap.parse_args()


def blocks(p):
    return {b["block_id"]: M.reflow(b["text"] or b["caption_text"] or "")
            for b in csv.DictReader(open(p, encoding="utf-8"))}


OB, NB = blocks(a.old_blocks), blocks(a.new_blocks)


def index(rows, mtype):
    seen, by_key, occ_of = collections.Counter(), {}, {}
    for r in rows:
        if r["mention_type"] != mtype:
            continue
        k = (r["block_id"], r["surface"])
        by_key[(k[0], k[1], seen[k])] = r
        occ_of[id(r)] = seen[k]
        seen[k] += 1
    return by_key, occ_of


def map_pos(bid, pos):
    o, n = OB.get(bid, ""), NB.get(bid, "")
    if o == n:
        return pos
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, o, n, autojunk=False).get_opcodes():
        if i1 <= pos < i2:
            return j1 + (pos - i1) if tag == "equal" else j1
    return pos + (len(n) - len(o))


old_rows = list(csv.DictReader(open(a.old_mentions, encoding="utf-8")))
new_rows = list(csv.DictReader(open(a.new_mentions, encoding="utf-8")))
problems = 0
for mtype, path in (("person", "docs/eval/review_mention_links.csv"),
                    ("work", "docs/eval/review_work_mention_links.csv")):
    OLD, _ = index(old_rows, mtype)
    NEW, new_occ = index(new_rows, mtype)
    by_block = collections.defaultdict(list)
    for r in new_rows:
        if r["mention_type"] == mtype:
            by_block[r["block_id"]].append(r)
    links = list(csv.DictReader(open(path, encoding="utf-8")))
    changed = []
    for l in links:
        bid = l["block_id"]
        if OB.get(bid) == NB.get(bid):
            continue
        r = OLD.get((bid, l["surface"], int(l["occurrence"])))
        if r is None:
            print(f"  [{mtype}] not in old mentions either (already orphaned): {bid} {l['surface']} {l['occurrence']}")
            continue
        s, e = map_pos(bid, int(r["char_start"])), map_pos(bid, int(r["char_end"]) - 1) + 1
        hits = [n for n in by_block[bid] if int(n["char_start"]) < e and int(n["char_end"]) > s]
        if len(hits) != 1:
            problems += 1
            print(f"  [{mtype}] PROBLEM {bid} «{l['surface']}» {l['occurrence']}: {len(hits)} overlapping new mentions "
                  f"{[h['surface'] for h in hits]}")
            continue
        h = hits[0]
        ns, no = h["surface"], str(new_occ[id(h)])
        if (ns, no) != (l["surface"], l["occurrence"]):
            changed.append((bid, l["surface"], l["occurrence"], ns, no))
    raw = open(path, "rb").read().decode("utf-8")
    lines = raw.splitlines(keepends=True)
    plan = []
    for bid, s0, o0, s1, o1 in changed:
        pre, new = f"{bid},{s0},{o0},", f"{bid},{s1},{o1},"
        hit = [i for i, ln in enumerate(lines) if ln.startswith(pre)]
        assert len(hit) == 1, (pre, hit)
        plan.append((hit[0], pre, new))
        print(f"  [{mtype}] {bid}: «{s0}» {o0} -> «{s1}» {o1}")
    for i, pre, new in plan:
        lines[i] = new + lines[i][len(pre):]
    keys = collections.Counter(",".join(ln.split(",")[:3]) for ln in lines[1:] if ln.strip())
    dup = [k for k, n in keys.items() if n > 1]
    assert not dup, ("duplicate keys after re-keying", dup)
    out = f"{a.out_dir}/{path.rsplit('/', 1)[1]}"
    open(out, "wb").write("".join(lines).encode("utf-8"))
    print(f"{mtype}: {len(links)} rulings, {len(changed)} re-keyed -> {out}")
print("problems:", problems)
