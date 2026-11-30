#!/usr/bin/env python3
"""Build blind second-reading worksheets for every word-level disagreement.

Each disagreement between the first reading and production becomes one item: the
first reader's caption with the disputed span masked (⟦ ? ⟧), the scan and the
caption number. The second reader is told neither version, so the answer settles
which one (if either) matches the print:

  second = first reading  -> production misread (or the reading is confirmed)
  second = production     -> the first reader was wrong; production stands
  neither                 -> goes to RG with the crop

Adjacent differing words are merged into one span. Reorderings, case-only
differences and engraver signatures are left out. Structural cases (review text
stored as a caption, captions filed under the wrong page) are listed in
structural.csv for a page-level check instead.

Writes second_read/worksheet_NN.md, second_read/answer_key.csv, structural.csv.
"""
from __future__ import annotations
import difflib
import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import compare as C  # noqa: E402

PER_SHEET = 60
CTX = 7


def spans(prod: str, read: str):
    pt, rt = C.toks(prod), C.toks(read)
    pn, rn = [C.norm_tok(t) for t in pt], [C.norm_tok(t) for t in rt]
    ops = [o for o in difflib.SequenceMatcher(None, pn, rn, autojunk=False).get_opcodes()]
    merged = []
    for o in ops:
        if o[0] == "equal":
            merged.append(list(o))
        elif merged and merged[-1][0] != "equal":
            m = merged[-1]
            m[0], m[2], m[4] = "replace", o[2], o[4]
        else:
            merged.append(list(o))
    for tag, i1, i2, j1, j2 in merged:
        if tag == "equal":
            continue
        p, r = " ".join(pt[i1:i2]), " ".join(rt[j1:j2])
        if C.norm_tok(p).lower() == C.norm_tok(r).lower():
            continue  # case or punctuation only
        left, right = " ".join(rt[max(0, j1 - CTX):j1]), " ".join(rt[j2:j2 + CTX])
        yield p, r, left, right


def main() -> None:
    reads = C.load_readings(HERE / "readings")
    diffs = pd.read_csv(HERE / "diffs.csv").fillna("")
    structural_pages = set(diffs[diffs.cls.isin(["running_text", "misfiled"])].page_id)
    diffs[diffs.cls.isin(["running_text", "misfiled"])].to_csv(HERE / "structural.csv", index=False)
    con = C.duckdb.connect(str(C.ROOT / "outputs/full_run/imperial_theaters.duckdb"), read_only=True)
    prod = con.sql("""select b.page_id, b.block_id, b.block_index, b.caption_text, p.printed_folio
                      from raw.review_block b join raw.review_page p using (page_id)
                      where b.block_type='figure' order by b.page_id, b.block_index""").df()
    items = []
    for pid, g in prod.groupby("page_id"):
        if pid not in reads:
            continue
        rc = [x for x in reads[pid]["captions"] if (x.get("text") or "").strip()]
        ptexts, rtexts = list(g.caption_text.fillna("")), [x["text"] for x in rc]
        if len(ptexts) != len(rtexts) or len(ptexts) == 1:
            units = [("\n".join(ptexts), "\n".join(rtexts), list(range(1, len(rc) + 1)))]
        else:
            units = [(ptexts[i] if i is not None else "", rtexts[j] if j is not None else "",
                      [rc[j]["k"]] if j is not None else [])
                     for i, j in C.match(ptexts, rtexts)]
        order_words = set(diffs[(diffs.page_id == pid) & (diffs.cls == "order")].production.map(C.norm_tok))
        for ptxt, rtxt, ks in units:
            for p, r, left, right in spans(ptxt, rtxt):
                # a span that is purely words found elsewhere on the page is a reordering
                if all(C.norm_tok(w) in order_words for w in (p + " " + r).split() if C.norm_tok(w)):
                    continue
                if pid in structural_pages and (not C.norm_tok(r) or not C.norm_tok(p)) \
                        and len((p or r).split()) >= 3:
                    continue  # whole runs present on one side only: page-level check
                items.append(dict(page_id=pid, folio=g.printed_folio.iloc[0], captions=",".join(map(str, ks)),
                                  production=p, first_reading=r, left=left, right=right))
    df = pd.DataFrame(items)
    df.insert(0, "item", [f"S{i:04d}" for i in range(1, len(df) + 1)])
    out = HERE / "second_read"
    out.mkdir(exist_ok=True)
    df.to_csv(out / "answer_key.csv", index=False)
    for n, start in enumerate(range(0, len(df), PER_SHEET), 1):
        chunk = df.iloc[start:start + PER_SHEET]
        lines = [f"# Caption second reading, worksheet {n:02d} ({len(chunk)} items)", ""]
        for r in chunk.itertuples():
            gap = "⟦ ? ⟧" if r.first_reading or r.production else "⟦ ? ⟧"
            lines += [f"### {r.item}",
                      f"Scan: outputs/reviews/images/{r.page_id}.jpg (printed page {r.folio or '?'}), "
                      f"caption(s) {r.captions or '?'} on the page.",
                      "", f"> …{r.left} {gap} {r.right}…".replace("\n", " "), ""]
        (out / f"worksheet_{n:02d}.md").write_text("\n".join(lines))
    print(len(df), "items in", -(-len(df) // PER_SHEET), "worksheets;",
          len(structural_pages), "pages for the structural check")


if __name__ == "__main__":
    main()
