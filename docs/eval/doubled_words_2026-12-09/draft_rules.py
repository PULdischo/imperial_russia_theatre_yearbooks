"""Draft text corrections from the blind reading (answers.csv).

times == 1: the production run (the word written whole on both lines, or
twice inline) becomes the printed form (usually the hyphenated split).
times == 2: left as it is, except D023 where the first copy is printed
«Франца» (checked on the crop). Three context misreads the reader noted,
checked on the crops by Claude, are added as separate rows.
Every find must occur exactly `expected` times on its page and must not
occur inside its own replace.
"""
import csv, sys
from pathlib import Path

D = Path(__file__).parent
BLOCKS = Path("outputs/reviews/merged_full/review_block.csv")
csv.field_size_limit(sys.maxsize)

page_text = {}
for r in csv.DictReader(BLOCKS.open(encoding="utf-8")):
    page_text.setdefault(r["page_id"], []).extend([r["text"] or "", r.get("caption_text") or ""])

spots = {r["item"]: r for r in csv.DictReader((D / "spots.csv").open(encoding="utf-8"))}
answers = list(csv.DictReader((D / "answers.csv").open(encoding="utf-8")))

rows = []
def add(page, find, repl, ev):
    n = sum(t.count(find) for t in page_text[page])
    assert n >= 1, (page, find)
    assert find not in repl, (find, repl)
    rows.append(dict(find=find, replace=repl, scope_page_prefix=page, expected=n, evidence=ev))

for a in answers:
    s = spots[a["item"]]
    if a["times"] == "1":
        add(s["page_id"], s["run"], a["printed"],
            f"{a['item']} doubled-word sweep 2026-12-09 ({s['block_id']}): blind reading, printed once — {a['note']}")

add("review_1901-02_MSK_ballet_p001", "вокругъ Францъ. Францъ", "вокругъ Франца. Францъ",
    "D023 doubled-word sweep 2026-12-09: blind reading and crop check by Claude — the first copy is printed «Франца» (genitive after вокругъ), the second «Францъ» begins the next sentence; both kept.")
add("review_1901-02_MSK_ballet_p001", "зовано куста", "зоваго куста",
    "D023 context, doubled-word sweep 2026-12-09: crop reads «зоваго куста» (line start, adjective genitive); production had «зовано». Noted by the blind reader, checked on the crop by Claude.")
add("review_1891-92_MSK_ballet_p003", "помощи своей", "помощѣ своей",
    "D004 context, doubled-word sweep 2026-12-09: print has «при помощѣ своей» (printer's ѣ, kept as printed); production had «помощи». Noted by the blind reader, checked on the crop by Claude.")

with (D / "proposed_corrections.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["find", "replace", "scope_page_prefix", "expected", "evidence"])
    w.writeheader(); w.writerows(rows)
print(len(rows), "rules;", [ (r['scope_page_prefix'][7:], r['expected']) for r in rows if r['expected'] != 1])
