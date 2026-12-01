"""Triage sheets for the review dates confirmed as printed that still do not match the Repertoire.

For each date: a wider context, the Repertoire bill that day in the city (every theatre), and the Repertoire dates
within 21 days on which the works named nearby were played. Writes triage.csv and triage_<n>.md.
"""
import collections
import csv
import sys
from datetime import date
from pathlib import Path

import duckdb

D = Path(__file__).parent
ROOT = D.parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))
from match_review_mentions import reflow  # noqa: E402

CHECK = ("performances that day", "no performance", "no Repertoire row", "Repertoire not captured", "impossible")
rows = [r for r in csv.DictReader(open(D / "dates.csv", encoding="utf-8")) if r["verdict"].startswith(CHECK)]
con = duckdb.connect(str(ROOT / "outputs/full_run/imperial_theaters.duckdb"), read_only=True)
text = {b: reflow(t or "") for b, t in con.execute(
    "SELECT block_id, coalesce(text, caption_text) FROM raw.review_block").fetchall()}
title = dict(con.execute("SELECT CAST(work_id AS VARCHAR), canonical_title FROM research.work").fetchall())
bill = collections.defaultdict(list)
for city, d, th, status, works in con.execute("""
        SELECT e.city, e.date, t.canonical_name, e.event_status,
               string_agg(coalesce(w.canonical_title, p.verbatim_title), ' + ' ORDER BY p.performance_order)
        FROM research.event e LEFT JOIN research.theater t USING (theater_id)
        LEFT JOIN research.performance p USING (event_id) LEFT JOIN research.work w USING (work_id)
        GROUP BY e.event_id, e.city, e.date, t.canonical_name, e.event_status, e.time_of_day
        ORDER BY 3""").fetchall():
    bill[(city, d)].append(f"{th}: {works or status}" if status == "performed" else f"{th}: [{status}]")
by_title = collections.defaultdict(set)
for city, d, t in con.execute("""SELECT e.city, e.date, w.canonical_title FROM research.event e
        JOIN research.performance p USING (event_id) JOIN research.work w USING (work_id)
        WHERE e.event_status = 'performed'""").fetchall():
    by_title[(city, t)].add(d)


def jd(s):
    y, m, d = map(int, s.split("-"))
    return date(y, m, min(d, 28)).toordinal() + max(0, d - 28)


out = []
for i, r in enumerate(rows, 1):
    t = text[r["block_id"]]
    s, e = int(r["char_start"]), int(r["char_end"])
    near = []
    for w in [x for x in r["works_nearby"].split(" | ") if x][:3]:
        ds = sorted(d for d in by_title.get((r["city"], w), ()) if abs(jd(d) - jd(r["date"])) <= 21)
        near.append(f"{w}: {', '.join(ds) or '(none within 21 days)'}")
    out.append({
        "item": f"T{i:03d}", "block_id": r["block_id"], "char_start": r["char_start"], "season": r["season"],
        "city": r["city"], "genre": r["genre"], "printed_folio": r["printed_folio"], "printed": r["printed"],
        "date": r["date"], "verdict": r["verdict"], "quoted_nearby": r["quoted_nearby"],
        "bill_that_day": " || ".join(bill.get((r["city"], r["date"]), [])) or "(no Repertoire row)",
        "works_nearby_played_within_21_days": " || ".join(near),
        "context": t[max(0, s - 400):s] + "⟦" + t[s:e] + "⟧" + t[e:e + 300],
    })
with open(D / "triage.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
half = (len(out) + 1) // 2
for n, chunk in enumerate((out[:half], out[half:]), 1):
    md = [f"# Review dates to triage, sheet {n} ({len(chunk)} items)\n"]
    for r in chunk:
        md.append(f"### {r['item']} — {r['season']} {r['city']} {r['genre']}, f. {r['printed_folio']} — "
                  f"date read as {r['date']}\n\n> …{r['context']}…\n\n"
                  f"- Repertoire bill that day ({r['city']}): {r['bill_that_day']}\n"
                  f"- Works named nearby, Repertoire dates within 21 days: {r['works_nearby_played_within_21_days'] or '—'}\n"
                  f"- Titles quoted in the block: {r['quoted_nearby'] or '—'}\n")
    (D / f"triage_{n}.md").write_text("\n".join(md), encoding="utf-8")
print(len(out), "items")
