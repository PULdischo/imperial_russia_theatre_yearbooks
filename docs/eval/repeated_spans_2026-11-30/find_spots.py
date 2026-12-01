#!/usr/bin/env python3
"""Find spans of 1-3 words that the extraction repeated three or more times in a row in the review
text («дочь—г-жа дочь—г-жа дочь—г-жа»), and write a blind worksheet for reading each spot on the scan.

The worksheet masks the whole repeated run as ⟦ ? ⟧ between production's words on either side, so the
reader types what is printed there without seeing the repetition. Writes spots.csv (the key) and
worksheet.md. Read-only on production.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
csv.field_size_limit(10 ** 9)
# on the raw text: a unit of 1-3 whitespace-separated tokens, then the same unit again at least twice
PAT = re.compile(r"((?:\S+\s+){1,3}?)(?:\1){2,}")
CTX = 8


def main() -> None:
    pages = {p["page_id"]: p for p in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_page.csv", encoding="utf-8"))}
    rows = []
    for b in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_block.csv", encoding="utf-8")):
        for fld in ("text", "caption_text"):
            v = b[fld] or ""
            # match on a whitespace-normalised copy but keep raw offsets via a token walk
            norm = re.sub(r"\s+", " ", v) + " "
            for m in PAT.finditer(norm):
                unit = m.group(1)
                if len(unit.strip()) < 3 or re.fullmatch(r"[\W\d]+", unit.strip()):
                    continue
                n = len(m.group(0)) // len(unit)
                left = " ".join(norm[:m.start()].split()[-CTX:])
                right = " ".join(norm[m.end():].split()[:CTX])
                rows.append(dict(page_id=b["page_id"], block_id=b["block_id"], field=fld, unit=unit.strip(),
                                 times=n, run=m.group(0).strip(), left=left, right=right,
                                 folio=pages.get(b["page_id"], {}).get("printed_folio", "")))
    for i, r in enumerate(rows, 1):
        r["item"] = f"R{i:03d}"
    with open(HERE / "spots.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["item", "page_id", "folio", "block_id", "field", "unit", "times", "run", "left", "right"])
        w.writeheader()
        w.writerows(rows)
    L = [f"# Review text: blind reading of {len(rows)} spots", ""]
    for r in rows:
        L += [f"### {r['item']}", f"Scan: outputs/reviews/images/{r['page_id']}.jpg (printed page {r['folio'] or '?'}), running text.",
              "", f"> …{r['left']} ⟦ ? ⟧ {r['right']}…", ""]
    (HERE / "worksheet.md").write_text("\n".join(L))
    print(len(rows), "spots on", len({r["page_id"] for r in rows}), "pages")


if __name__ == "__main__":
    main()
