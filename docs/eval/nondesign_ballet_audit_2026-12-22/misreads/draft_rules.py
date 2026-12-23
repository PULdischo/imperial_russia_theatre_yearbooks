#!/usr/bin/env python3
"""Correction rules for the spots where the audit reading and the blind reading agree on a print that differs from the
stored text (plus M23, settled by Claude on the scan). Each rule is scoped to its page; where only some occurrences
of a stored string are wrong, the find is widened with context until it hits exactly those. Every rule is checked:
find occurs `expected` times on the page, the replace does not contain the find (re-runs are no-ops).
Writes proposed_corrections.csv in the review_text_corrections.csv format. Read-only on production."""
import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[3]
csv.field_size_limit(10 ** 9)

NO_CHANGE = {"M18.1", "M44.2", "M45.1", "M34.1"}  # print = stored (M34: «4)» is the block's enumerator)
HOLD = {"M23.1"}  # held for RG: as printed («Минъ⏎кусъ», no hyphen) the credit reader loses the «Минкусъ» credit and its ruling
OVERRIDE = {"M23.1": "Минъ"}  # blind reading confirmed by Claude: «Минъ» at the line end, no hyphen (print slip)

spots = [r for r in csv.DictReader(open(HERE / "spots.csv", encoding="utf-8")) if r["block_id"]]
ans = {}
for i in (1, 2, 3):
    for r in csv.DictReader(open(HERE / f"answers_{i}.csv", encoding="utf-8")):
        ans[r["spot"]] = r
blocks = defaultdict(list)
for b in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_block.csv", encoding="utf-8")):
    blocks[b["page_id"]].append(b)


def page_count(pid, s):
    return sum((b[f] or "").count(s) for b in blocks[pid] for f in ("text", "caption_text"))


rules = []
by_key = defaultdict(list)
for s in spots:
    if s["spot"] in NO_CHANGE or s["spot"] in HOLD:
        continue
    printed = OVERRIDE.get(s["spot"], ans[s["spot"]]["printed"].strip())
    stored = s["stored"]
    if stored.endswith(" ") and not printed.endswith(" "):
        printed += " "
    by_key[(s["page_id"], stored, printed)].append(s)

for (pid, stored, printed), ss in by_key.items():
    total = page_count(pid, stored)
    if total == len(ss):
        find, repl = stored, printed
    else:  # widen with right context until the find hits only this spot
        assert len(ss) == 1, (pid, stored)
        s = ss[0]
        b = next(b for b in blocks[pid] if b["block_id"] == s["block_id"])
        v, off = b[s["field"]], int(s["offset"])
        k = 1
        while page_count(pid, v[off:off + len(stored) + k]) > 1:
            k += 1
        find = v[off:off + len(stored) + k]
        repl = printed + v[off + len(stored):off + len(stored) + k]
    if stored == "Минъ-":
        find, repl = "Минъ-\nкусъ", "Минъ\nкусъ"
    n = page_count(pid, find)
    assert n == (1 if find != stored else len(ss)), (pid, find, n)
    assert find not in repl, (find, repl)
    spot_ids = ", ".join(x["spot"] for x in ss)
    crops = ", ".join(f"{x['spot']}.png" for x in ss)
    folio = ss[0]["folio"]
    ev = (f"Non-design credit audit 2026-12-22 (spot {spot_ids}): two independent scan readings agree on the print, "
          f"the audit's and a blind one (crops outputs/reviews/misreads_2026-12-23/crops/{crops}); printed page {folio}; "
          f"checked by Claude 2026-12-23. RG approval pending.")
    if stored == "Минъ-":
        ev = (f"Spot M23.1, printed page {folio}: the line ends «А. Минъ», justified, no hyphen; «кусъ» opens the next "
              f"line (a print slip, ъ for the hyphen; read by Claude on the scan 2026-12-23, crop M23.1.png, and by a blind "
              f"reader). Stored «Минъ-» added a hyphen the print does not have. RG approval pending.")
    rules.append(dict(find=find, replace=repl, scope_page_prefix=pid, expected=n, evidence=ev))

with open(HERE / "proposed_corrections.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["find", "replace", "scope_page_prefix", "expected", "evidence"])
    w.writeheader()
    w.writerows(rules)
print(len(rules), "rules,", sum(r["expected"] for r in rules), "replacements")
for r in rules:
    print(f"  {r['scope_page_prefix'][7:]}: {r['find']!r} -> {r['replace']!r} x{r['expected']}")
