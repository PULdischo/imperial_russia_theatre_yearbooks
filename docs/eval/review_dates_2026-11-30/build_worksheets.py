"""Blind scan-reading worksheets for the review dates that do not match the Repertoire, plus a control sample of dates
that do. The day number is MASKED in the context, so the reader reads the print rather than confirming the text.

    .venv/bin/python docs/eval/review_dates_2026-11-30/build_worksheets.py --key-out <path outside the readers' reach>
"""
import argparse
import collections
import csv
import random
from pathlib import Path

D = Path(__file__).parent
ap = argparse.ArgumentParser()
ap.add_argument("--key-out", required=True)
ap.add_argument("--sheets", type=int, default=4)
ap.add_argument("--controls", type=int, default=25)
a = ap.parse_args()
rng = random.Random(20261130)

rows = list(csv.DictReader(open(D / "dates.csv", encoding="utf-8")))
CHECK = ("performances that day", "no performance", "no Repertoire row", "Repertoire not captured", "impossible")
items = [dict(r, kind="mismatch") for r in rows if r["verdict"].startswith(CHECK)]
matches = [r for r in rows if r["verdict"].startswith("match")]
items += [dict(r, kind="control") for r in rng.sample(matches, a.controls)]
rng.shuffle(items)

key, sheets = [], collections.defaultdict(list)
for i, it in enumerate(items, 1):
    code = f"D{i:03d}"
    ctx = it["context"]
    p = ctx.find(it["printed"], 0)
    # the context starts 120 characters before the date (less at the start of a block)
    start = min(120, int(it["char_start"]))
    if ctx[start:start + len(it["printed"])] == it["printed"]:
        p = start
    masked = ctx[:p] + "⟦ ? ⟧" + ctx[p + len(it["printed"]):]
    key.append({"item": code, "kind": it["kind"], "printed": it["printed"], "day": it["day"], "month": it["month"],
                "date": it["date"], "page_id": it["page_id"], "block_id": it["block_id"], "char_start": it["char_start"]})
    sheets[(i - 1) % a.sheets].append(
        f"### {code}\nScan: outputs/reviews/images/{it['page_id']}.jpg (printed page {it['printed_folio'] or '?'})\n"
        f"Season {it['season']}, {it['city']}.\n\n> …{masked}…\n")
for k, chunk in sheets.items():
    (D / f"worksheet_{k + 1}.md").write_text(
        f"# Date reading, worksheet {k + 1} ({len(chunk)} items)\n\n" + "\n---\n\n".join(chunk), encoding="utf-8")
with open(a.key_out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(key[0]))
    w.writeheader()
    w.writerows(key)
print(len(items), "items:", collections.Counter(i["kind"] for i in items), "| pages:", len({i["page_id"] for i in items}))
