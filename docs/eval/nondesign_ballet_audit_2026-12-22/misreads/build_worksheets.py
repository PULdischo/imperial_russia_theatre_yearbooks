#!/usr/bin/env python3
"""Blind worksheets for spots.csv: the stored string is masked as ⟦ ? ⟧, so a reader types what is printed there
without seeing the transcription or the audit's reading. Spots split by page into three worksheets."""
import csv
from pathlib import Path

HERE = Path(__file__).parent
rows = [r for r in csv.DictReader(open(HERE / "spots.csv", encoding="utf-8")) if r["block_id"]]
pages = sorted({r["page_id"] for r in rows})
groups = [pages[i::3] for i in range(3)]
for g, pg in enumerate(groups, 1):
    L = [f"# Blind reading, worksheet {g}", ""]
    for r in rows:
        if r["page_id"] not in pg:
            continue
        where = "a caption" if r["field"] == "caption_text" else "the running text"
        L += [f"### {r['spot']}",
              f"Scan: outputs/reviews/images/{r['page_id']}.jpg (printed page {r['folio']}), {where}. ⏎ = line break in our text.",
              "", f"> …{r['left']} ⟦ ? ⟧ {r['right']}…", ""]
    (HERE / f"worksheet_{g}.md").write_text("\n".join(L))
    print(g, len(pg), "pages", sum(r["page_id"] in pg for r in rows), "spots")
