# Glued joins, round 2 (2026-12-24)

**Status: APPLIED 2026-12-24 (RG "Yes, promote"), production f6c3996d -> 14f4cbc3.** Test on a copy: 5 of 79 tables
differ (9 blocks, 9 passages, 1 dance row, 1 mention re-read as a pupils list, still unlinked); no link gained or lost;
production after the promote = the tested copy (0 of 79 differ), person_link alignment 0 shift.

Round 1 (`../README.md`, APPLIED 4a05518f) fixed lowercase words glued at a line join. RG asked what was still open
("what's still open in transcription slips/errors?"), then "Yes, read them" for the rest:

- 9 honorifics glued to a name (`г./г-жа/г-жи/гг.` + capital), regex in `find_round2.py`;
- 3 other glued joins left from round 1.

Twelve spots, H01–H12 (`spots.csv`, `worksheet.md`). A Claude helper read each one on the scan (`answers.csv`).
Claude checked H01, H04 and H07 on the crops. RG read two herself (`rg_readings.csv`): H01 "A space", H04 "Glued".

| Print has | Spots | Action |
|---|---|---|
| line break | H02, H03, H08, H10, H11, H12 | separator restored (the block's own line break, or a space where the block stores none) |
| space | H01 (RG), H05 | space restored |
| glued, as printed | H04 (RG), H06, H07, H09 | left as stored |

Two other slips on the same crops are fixed in the same edits:
- «Марсельи» stored, print «Марселльи» (H04's block, 1899-00 MSK p006 b004);
- «Гиллертъ; офи-» stored, print «Гиллертъ;офи-» with no space (H07's block, 1899-00 SP ballet p010 b003). The space was ours.

Not fixed (minor): H03 dash spacing; hair spaces at H08/H09.

## The edits

`draft_fixes.py` writes `proposed_new_field_edits.csv`: 9 rows, one per block. `--apply` appends them to
`docs/eval/review_block_field_edits.csv`.

Four blocks (1894-95 MSK ballet p006 b007, b008; 1899-00 SP ballet p035 b005, b006) already had a round-1 row. Their
round-2 rows are **chained**: old_value = the round-1 row's new_value. RG: "Change the applier". Since 2026-12-24,
`pipeline/apply_review_text_corrections.py` reads all rows for one block+field as a chain in file order. It applies
the rows after the last value the block already holds, so re-runs stay no-ops. A broken chain stops the run.
Checked on a scratch copy: first run 9 edits, second run nothing to do, exactly the 9 blocks changed.
