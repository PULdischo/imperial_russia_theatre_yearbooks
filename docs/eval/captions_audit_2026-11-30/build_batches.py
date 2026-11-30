#!/usr/bin/env python3
"""Write blind reading packets for every page that carries a figure caption.

A packet gives the reader the scan, the page's place in the book and how many
captioned figures the extraction found. It never shows the transcription: the
reader reads the print, the comparison happens afterwards (compare.py).

Batch 01 is the pilot: the 7 gold pages that have captions (scored against the
hand-typed gold) plus 13 flagged pages. The rest go in page order, ~25 per batch.
"""
from __future__ import annotations
import json
from pathlib import Path
import duckdb
import pandas as pd

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
IMG = "outputs/reviews/images"
BATCH = 25

GOLD = [p.stem.split("_", 1)[1] for p in (ROOT / "docs/eval/gold_reviews").glob("*.txt")]

c = duckdb.connect(str(ROOT / "outputs/full_run/imperial_theaters.duckdb"), read_only=True)
pages = c.sql("""
    select p.page_id, p.season, p.city, p.genre, p.printed_folio,
           count(*) n_fig, string_agg(b.figure_subtype || case when b.caption_vertical then ' (sideways)' else '' end,
                                      ', ' order by b.block_index) kinds
    from raw.review_block b join raw.review_page p using (page_id)
    where b.block_type = 'figure' group by all order by p.page_id""").df()
tri = pd.read_csv(HERE / "triage.csv")
flag = set(tri[(tri.hon > 0) | (tri.unl_p > 0)].page_id)

missing = [p for p in pages.page_id if not (ROOT / IMG / f"{p}.jpg").exists()]
assert not missing, missing[:5]

gold_pages = [p for p in pages.page_id if p in GOLD]
pilot_extra = [p for p in pages.page_id if p in flag and p not in GOLD][::8][: 20 - len(gold_pages)]
pilot = gold_pages + pilot_extra
rest = [p for p in pages.page_id if p not in set(pilot)]
batches = [pilot] + [rest[i:i + BATCH] for i in range(0, len(rest), BATCH)]

bdir = HERE / "batches"
bdir.mkdir(exist_ok=True)
idx = pages.set_index("page_id")
manifest = []
for n, b in enumerate(batches, 1):
    lines = [f"# Caption reading, batch {n:02d} ({len(b)} pages)", ""]
    for pid in b:
        r = idx.loc[pid]
        city = {"SP": "St Petersburg", "MSK": "Moscow"}.get(r.city, r.city)
        lines += [f"### {pid}",
                  f"Scan: {IMG}/{pid}.jpg (printed page {r.printed_folio or '?'})",
                  f"Season {r.season}, {city}, {r.genre} review.",
                  f"The extraction found {r.n_fig} captioned figure(s): {r.kinds}. It may be wrong; report what is printed.",
                  ""]
        manifest.append(dict(batch=n, page_id=pid, gold=pid in GOLD))
    (bdir / f"batch_{n:02d}.md").write_text("\n".join(lines))
pd.DataFrame(manifest).to_csv(HERE / "batch_manifest.csv", index=False)
print(len(batches), "batches;", len(pages), "pages; pilot:", len(pilot), "pages,", len(gold_pages), "gold")
