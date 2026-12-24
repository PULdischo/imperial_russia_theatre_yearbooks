# Verse line breaks — six glued verse quotations (2026-12-24)

Found during the doubled-spans sweep (`../doubled_spans_2026-12-24/README.md`, leads): six verse
quotations in the season reviews stood with their printed lines glued together, with no break or space
(«...гонцомъЯ посланъ...»). RG 2026-12-24: "and then fix these".

## Method

- `worksheet.md`: the six blocks, with the scan and printed page.
- `readings.csv`: each block read **blind** on the scan by a Claude helper, line by line.
- Every line checked by Claude on the zoomed crops (checked by Claude). The helper normalised one printed
  form, «вдостоль», to «вдосталь»; the print has «вдостоль» and it is kept as printed.
- `draft_fixes.py` → `proposed_field_edits.csv` (6 field edits on `text`, in
  `docs/eval/review_block_field_edits.csv`). Check: the new letters equal the stored letters plus only
  the slips listed below, each seen on the crop.
- `proposed_reason_rekeys.csv`: three «рыбка» rows in `review_work_unlinked_reasons.csv` re-keyed to the
  surfaces of the fixed text (line break read as a space).

## Blocks

| block | printed lines | stored slips corrected (on the crop) |
|---|---|---|
| review_1894-95_MSK_opera_p017__b002 | 10 (incl. a row of 13 dots marking a cut, which was missing) | «воеводъ» → «воеводѣ», «Ростовъ свижусь» → «Ростовѣ свижусь» |
| review_1894-95_SP_opera_p008__b002 | 8 | «Придеть» → «Придетъ», «Соединить» → «Соединитъ», «Осеній» → «Осенній» |
| review_1894-95_SP_opera_p011__b003 | 4 | — |
| review_1894-95_SP_opera_p011__b005 | 3 | «кровь» → «кровъ» |
| review_1901-02_MSK_ballet_p020__b002 | 11 | — |
| review_1903-04_MSK_ballet_p008__b001 | 36 (not 20, as first reported) | «простофилья» → «простофиля» ×3, «Помутилось» → «Помутилося», «Смилуясь» → «Смилуйся», «просить» → «проситъ», «свѣть» → «свѣтъ» |

Curation committed 19cecb1.

## APPLIED 2026-12-24 — production f3a45df2 → 030924b6

Test build from a clean worktree at 19cecb1 on a copy of production: 4 tables differ, exactly the 6 blocks
(raw.review_block, research.review_passage) and the 3 re-keyed «рыбка» mentions (entities/research.review_mention).
Promoted with hard stops (EXPECTED md5, no .wal, not open), backup `outputs/backups/review_verse_2026-12-24/`.
Production vs the tested copy: 79 tables, 0 differ; alignment 25,900 links, 0 shift blocks; no .wal.
