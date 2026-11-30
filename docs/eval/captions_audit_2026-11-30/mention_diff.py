#!/usr/bin/env python3
"""Mention-level diff between production and the rebuilt copy, positions mapped through
the caption corrections. Writes mention_diff.csv: link changes on surviving mentions, new
mentions, and mentions that no longer exist.

    uv run python <this> OLD_DB NEW_DB OLD_BLOCKS NEW_BLOCKS
"""
import csv, difflib, sys
from pathlib import Path
import duckdb
sys.path.insert(0, "pipeline")
import match_review_mentions as M
csv.field_size_limit(10 ** 9)
odb, ndb, ob, nb = sys.argv[1:5]
def bl(p): return {b["block_id"]: M.reflow(b["text"] or b["caption_text"] or "") for b in csv.DictReader(open(p, encoding="utf-8"))}
O, N = bl(ob), bl(nb)
def ment(db):
    c = duckdb.connect(db, read_only=True)
    return c.execute("""select m.block_id, m.mention_type, m.char_start, m.char_end, m.surface,
                        coalesce(cast(m.person_id as varchar), cast(m.work_id as varchar), '') as ent,
                        coalesce(p.display_name, w.canonical_title, '') as nm
                        from research.review_mention m left join research.person p using (person_id)
                        left join research.work w using (work_id)
                        where m.mention_type in ('person','work')""").fetchall()
def map_pos(b, pos):
    o, n = O.get(b, ""), N.get(b, "")
    if o == n: return pos
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, o, n, autojunk=False).get_opcodes():
        if i1 <= pos < i2: return j1 + (pos - i1) if tag == "equal" else j1
    return pos + (len(n) - len(o))
old, new = ment(odb), ment(ndb)
newi = {}
for r in new: newi.setdefault((r[0], r[1]), []).append(r)
used, rows = set(), []
for b, t, s, e, surf, ent, name in old:
    ms, me = map_pos(b, s), map_pos(b, e - 1) + 1
    hits = [r for r in newi.get((b, t), []) if r[2] < me and r[3] > ms and r not in used]
    if not hits:
        rows.append(dict(change="gone", block_id=b, type=t, old_surface=surf, new_surface="", old=name or ent, new=""))
        continue
    h = hits[0]; used.add(h)
    if h[5] != ent:
        rows.append(dict(change="link changed", block_id=b, type=t, old_surface=surf, new_surface=h[4],
                         old=name or ent or "(unlinked)", new=h[6] or h[5] or "(unlinked)"))
for r in new:
    if r not in used:
        rows.append(dict(change="new", block_id=r[0], type=r[1], old_surface="", new_surface=r[4], old="",
                         new=r[6] or r[5] or "(unlinked)"))
out = Path(__file__).with_name("mention_diff.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
import collections
print(collections.Counter((r["change"], r["type"]) for r in rows))
