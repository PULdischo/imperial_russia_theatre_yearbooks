"""Sheets for reading the Repertoire's own pages for the review dates that still disagree after triage.

For each item: the review's claim (scan page, passage) and, for the review date and the Repertoire's nearby date of the
work, the Repertoire page image that holds that city's row for the day. Readers transcribe what the Repertoire PRINTS
for those days; they are not shown the database's reading of the cell.
"""
import csv
import sys
from pathlib import Path

import duckdb

D = Path(__file__).parent
ROOT = D.parents[2]
t = {r["item"]: r for r in csv.DictReader(open(D / "triage.csv", encoding="utf-8"))}
a = {}
for f in ("readers/triage_answers_1.csv", "readers/triage_answers_2.csv"):
    for r in csv.DictReader(open(D / f, encoding="utf-8")):
        a[r["item"]] = r
now = {(r["block_id"], r["char_start"]): r for r in csv.DictReader(open(D / "dates.csv", encoding="utf-8"))}
con = duckdb.connect(str(ROOT / "outputs/full_run/imperial_theaters.duckdb"), read_only=True)


def page_for(city, d):
    """Repertoire image for a city's day: the page of that day's row, else of the nearest earlier row."""
    r = con.execute("""SELECT e.page_id FROM research.event e WHERE e.city = ? AND e.date_undate <= ?
            ORDER BY e.date_undate DESC LIMIT 1""", [city, d]).fetchone()
    if not r or not r[0]:
        return "?"
    season, num = r[0].removeprefix("repertoire_").rsplit("_p", 1)
    if num.startswith("air"):  # «pairNNN»: a spread split for extraction; the images are numbered otherwise
        return (f"one of pdf/RepertoireTables/ForUpload_{season}_Repertoire_*.jpg — find the page whose month "
                f"header covers this day")
    path = f"pdf/RepertoireTables/ForUpload_{season}_Repertoire_{int(num):03d}.jpg"
    if not (ROOT / path).exists():
        return (f"one of pdf/RepertoireTables/ForUpload_{season}_Repertoire_*.jpg — find the page whose month "
                f"header covers this day")
    return path + " probably (else a neighbouring image of the season: check the month header)"


items = []
for k, r in t.items():
    n = now[(r["block_id"], r["char_start"])]
    if n["verdict"].startswith(("historical", "match")):
        continue
    if a[k]["category"] not in ("DISAGREE", "REPERTOIRE_MISSING", "UNCLEAR"):
        continue
    days = [n["date"]] + ([a[k]["other_date"]] if a[k]["other_date"] else [])
    items.append((k, r, n, days))

sheets = [[], [], []]
for i, (k, r, n, days) in enumerate(items):
    ctx = r["context"]
    p = ctx.find("⟦")
    lines = [f"### {k} — {r['season']} {r['city']}",
             f"Review scan: outputs/reviews/images/{n['page_id']}.jpg (printed page {r['printed_folio']}). "
             f"The review passage (machine text, the marked date already verified on the scan):",
             f"> …{ctx[max(0, p - 250):p + 250]}…", ""]
    for d in days:
        lines.append(f"- Repertoire, {r['city']}, {d}: {page_for(r['city'], d)}")
    sheets[i % 3].append("\n".join(lines) + "\n")
for j, s in enumerate(sheets, 1):
    (D / f"repertoire_sheet_{j}.md").write_text(
        f"# Repertoire reading, sheet {j} ({len(s)} items)\n\n" + "\n---\n\n".join(s), encoding="utf-8")
print(len(items), "items")
