#!/usr/bin/env python3
"""Draft the four deferred structural pages as block field edits and block additions.

These need more than find/replace (apply_review_text_corrections.py, BLOCK ADDITIONS and
BLOCK FIELD EDITS). Every new text is a blind reading of the scan, agreed by two readers:

  1890-91 SP all p027     the fold-out legend «Шествіе волшебныхъ сказокъ» is the plate's caption.
                          Production stored it as a heading + 17 list items with misreads («Спящая
                          борода», «Бѣляночка, которую несутъ напохулкѣ»), lost item 10, and kept
                          only the artist's signature as the caption. Readings: batch 03 reader and
                          deferred reader A (they differ only on item 4 «принцъ»/«цринцъ», where the
                          stored list item also reads «принцъ», and on item 10's number, which
                          neither can see: the item is given without a number).
  1899-00 SP ballet p011  plate lettering «THÉÂTRE de L'HERMITAGE.» stored as a heading: emptied, as
                          the same lettering on p022 (round 2, structural).
  1892-93 MSK ballet p009 the body: readers A and B (blind, independent) agree word for word. b002
                          lost the right-hand column («ляхъ Фенеллы … танцевъ.»), repeated a
                          fragment and swallowed the caption («Бальмаска Л. Н. Гейтенъ. радъ»);
                          the paragraph «Л. Н. Гейтенъ выступила…» was stored as the caption.
                          b002 := the two columns + that paragraph (reader B's text); caption :=
                          «Л. Н. Гейтенъ.».
  1893-94 SP ballet p009  one figure block held the running text. b001 keeps the Polish embassy
                          caption; the running text (unchanged) and the Moscow embassy caption become
                          new blocks b002, b003. Readings: batch 09 reader, second reader S0074.

Also writes the insertion halves of the structural moves (draft_structural.insert_edits) as field edits.
Run after draft_round2.py and draft_structural.py. Writes proposed_block_field_edits.csv and
proposed_block_additions.csv (not applied).
"""
from __future__ import annotations
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import compare as C  # noqa: E402

BLOCKS = C.ROOT / "outputs/reviews/merged_full/review_block.csv"
COLS = ["block_id", "page_id", "block_index", "block_type", "enumerator", "figure_subtype", "caption_vertical",
        "footnote_marker", "manuscript", "column", "text", "caption_text"]


def main() -> None:
    csv.field_size_limit(10 ** 9)
    bl = {b["block_id"]: b for b in csv.DictReader(open(BLOCKS, encoding="utf-8"))}
    reads = C.load_readings(HERE / "readings")
    B = json.load(open(HERE / "deferred/reader_B.json"))
    edits, adds = [], []

    def edit(bid, field, new, why):
        old = bl[bid][field] or ""
        if old != new:
            edits.append(dict(block_id=bid, field=field, old_value=old, new_value=new,
                              evidence=f"Captions audit 2026-11-30, deferred structural: {why}"))

    # 1890-91 SP p027
    p = "review_1890-91_SP_all_p027"
    legend = reads[p]["captions"][0]["text"].replace("[?10.] ", "")
    why = ("the fold-out legend is the plate's caption (two blind readings agree; item 10's number is lost in "
           "the gutter, the item is given without it); production stored it as a heading and list items with "
           "misreads and lost item 10; «Е. Пономаревъ» is the artist's signature in the drawing, not caption text")
    edit(f"{p}__b001", "text", "", why)
    for i in range(2, 19):
        edit(f"{p}__b{i:03d}", "text", "", why)
        edit(f"{p}__b{i:03d}", "enumerator", "", why)
    edit(f"{p}__b019", "caption_text", legend, why)

    # 1899-00 SP p011
    edit("review_1899-00_SP_ballet_p011__b001", "text", "",
         "«THÉÂTRE de L'HERMITAGE.» is lettering drawn inside the colour title plate (readers: no caption, "
         "no running text on the leaf), not a heading")

    # 1892-93 MSK p009
    p = "review_1892-93_MSK_ballet_p009"
    paras = B["p009_paragraphs"]
    why = ("two independent blind readings of the page body (deferred/reader_A.json, reader_B.json) agree word for "
           "word; production's b002 lost the right-hand column, repeated a fragment and held the caption, and the "
           "paragraph «Л. Н. Гейтенъ выступила…» was stored as the caption")
    edit(f"{p}__b002", "text", paras[1] + "\n" + paras[2], why)
    edit(f"{p}__b003", "caption_text", B["p009_caption"], why)

    # 1893-94 SP p009
    p = "review_1893-94_SP_ballet_p009"
    b1 = bl[f"{p}__b001"]
    polish = "Польское посольство.\nРисунокъ художника Ѳ. С. Козачинскаго."
    moscow = "Московское посольство.\nРисунокъ художника Ѳ. С. Козачинскаго."
    why = ("the leaf carries two drawings with their captions and running text between them; production put the "
           "running text into the one figure caption. Captions: batch 09 reader and second reader S0074; the end of "
           "the Polish credit line is in the binding fold (both readers see «Козачинс…»; completed from the "
           "identical credit under the Moscow drawing). The running text is moved unchanged")
    edit(f"{p}__b001", "caption_text", polish, why)
    adds.append({**{c: "" for c in COLS}, "block_id": f"{p}__b002", "page_id": p, "block_index": "2",
                 "block_type": "paragraph", "caption_vertical": "False", "manuscript": "False",
                 "text": b1["caption_text"], "evidence": why})
    adds.append({**{c: "" for c in COLS}, "block_id": f"{p}__b003", "page_id": p, "block_index": "3",
                 "block_type": "figure", "figure_subtype": "plate", "caption_vertical": "True",
                 "manuscript": "False", "caption_text": moscow, "evidence": why})

    import draft_structural
    edits = draft_structural.insert_edits() + edits
    with open(HERE / "proposed_block_field_edits.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["block_id", "field", "old_value", "new_value", "evidence"])
        w.writeheader()
        w.writerows(edits)
    with open(HERE / "proposed_block_additions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS + ["evidence"])
        w.writeheader()
        w.writerows(adds)
    print(len(edits), "field edits,", len(adds), "block additions")


if __name__ == "__main__":
    main()
