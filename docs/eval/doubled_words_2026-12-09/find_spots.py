#!/usr/bin/env python3
"""Find words printed twice in a row in the review text, across a line break («Горская,\\nГорская») or within a line
(«Кода— Кода—»), capitalised or not, and write a blind worksheet for reading each spot on the scan.

Some doubles are genuine («скорѣе, скорѣе!», two people of one surname), so every spot is read; nothing is changed
here. The worksheet masks the whole doubled run, so the reader types what is printed there (once or twice) without
seeing the transcription. Follows docs/eval/repeated_spans_2026-11-30 (which handled phrases printed three times).
Writes spots.csv (the key) and worksheet.md. Read-only on production.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
csv.field_size_limit(10 ** 9)
W = r"[А-ЯЁѢІѲA-Zа-яёѣіѳ][а-яёѣіѳъьa-zé\-]{3,}"
B = r"(?<![\wѣіѳъ])"
E = r"(?![\wѣіѳъ])"
PATS = (("across", re.compile(B + "(" + W + r")([,.;]?)\s*\n\s*\1" + E)),
        ("inline", re.compile(B + "(" + W + r")([,.;—–]?)[ \t]+\1" + E)))
CTX = 8


def main() -> None:
    pages = {p["page_id"]: p for p in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_page.csv", encoding="utf-8"))}
    rows = []
    for b in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_block.csv", encoding="utf-8")):
        for fld in ("text", "caption_text"):
            v = b[fld] or ""
            for kind, pat in PATS:
                for m in pat.finditer(v):
                    left = " ".join(v[:m.start()].split()[-CTX:])
                    right = " ".join(v[m.end():].split()[:CTX])
                    rows.append(dict(page_id=b["page_id"], folio=pages.get(b["page_id"], {}).get("printed_folio", ""),
                                     block_id=b["block_id"], field=fld, kind=kind, word=m.group(1), run=m.group(0),
                                     left=left, right=right))
    rows.sort(key=lambda r: (r["page_id"], r["block_id"]))
    for i, r in enumerate(rows, 1):
        r["item"] = f"D{i:03d}"
    with open(HERE / "spots.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["item", "page_id", "folio", "block_id", "field", "kind", "word", "run", "left", "right"])
        w.writeheader()
        w.writerows(rows)
    L = [f"# Review text: blind reading of {len(rows)} spots", ""]
    for r in rows:
        where = "a caption" if r["field"] == "caption_text" else "the running text"
        L += [f"### {r['item']}", f"Scan: outputs/reviews/images/{r['page_id']}.jpg (printed page {r['folio'] or '?'}), {where}.",
              "", f"> …{r['left']} ⟦ ? ⟧ {r['right']}…", ""]
    (HERE / "worksheet.md").write_text("\n".join(L))
    print(len(rows), "spots on", len({r["page_id"] for r in rows}), "pages")


if __name__ == "__main__":
    main()
