# Doubled words in the review text — 2026-12-09

Status: **tested on a copy, not applied** (awaiting RG).

## What was found

`find_spots.py` searched every review block (body and caption) for a word of 4+ letters
written twice in a row, either across a line break or inline: 49 spots on 36 pages
(`spots.csv`, `worksheet.md`). A Claude reader read each spot on a scan crop
(`outputs/reviews/doubled_words/crops/`) without seeing the production text
(`answers.csv`, all high confidence). Labelled "checked by Claude": RG has not read these.

- **41 printed once.** 36 are one word hyphenated across a line end, which the extraction
  wrote whole on both lines: print «терзае-» / «мый», production «терзаемый\nтерзаемый».
  5 are a single word written twice inline (D001 «Скалозубъ», D012 «горожанинъ», D013
  «Кода», D033 «Coda», D041 «эту-же»).
- **8 printed twice on purpose**, left as they are: D014 «скорѣе, скорѣе», D015 «прости,
  прости», D026 «труппѣ, труппѣ», D029 «Эсмеральда. Эсмеральда», D035 «ничто, ничто»,
  D039 «М. Петипа, Петипа 2» (two dancers), D047 «La Rose. Rose de Bengale», and D023,
  where the first copy is printed «Франца» (genitive, after «вокругъ»), not «Францъ».

## Proposed corrections (`proposed_corrections.csv`, 44 rules; `draft_rules.py`)

- 41 rules restore the printed form: the hyphenated split where the print has one (as the
  review text keeps line-end hyphens everywhere else), one copy otherwise.
- D023 «вокругъ Францъ. Францъ» → «вокругъ Франца. Францъ».
- Two misreads in the context, noted by the reader and checked on the crops by Claude:
  D023 «зовано куста» → «зоваго куста»; D004 «помощи своей» → «помощѣ своей» (the print's
  «помощѣ», kept as printed). A third note (D047 «précieuses» vs «prècieuses») is not
  visible on the crop and is not proposed.

Every find occurs exactly once on its page; none occurs in its own replace.

## Test on a copy (`outputs/rebuild_doubled_words_2026-12-09/`)

- Applier: 44/44, no count mismatch; second pass 0.
- Rulings: one name ruling sat on a phantom copy — «Хомякова» occurrence 1 in
  `review_1903-04_MSK_ballet_p013__b002`, ruled to the same person as occurrence 0 (RG
  2026-11-07, G2). With the copy gone it is **dropped**, not moved (the automatic re-key
  would have moved it onto «Николаева 3-я»). No other ruling in the affected blocks is on a
  surface whose occurrences change; work rulings unchanged.
- Chain: person_link 24,949, 0 SHIFT.
- research.review_mention 27,803 → 27,793: exactly the 10 phantom name copies (Горская,
  Горячева, Георгіевская, Костровской, Хомякова, Бекефи, Грабовская, Мазилье, and two
  unlinked «Никитина»/«Ѳедорова» without their ordinals). Every real mention keeps its link.
- research.review_dance_performer 3,171 → 3,169: Горская and Горячева were each counted
  twice in the 1899-00 SP «Danse des Truands» cast; it now has 24 performers, the number
  printed in its tally.
- Statements (2,927), credits (2,454), dances (933): unchanged.

## Applied 2026-12-09 (RG: "Yes, apply them")

Production md5 checked unchanged before promotion; backup `outputs/backups/doubled_words_2026-12-09/` (DB, sqlite,
merged_full, mentions, both rulings files as they were). 44 rules appended to `docs/eval/review_text_corrections.csv`
(1,090 rules); production review text after the applier is byte-identical to the tested copy. DB + mention CSVs promoted
(md5 dd67a7cd); person_link 24,949, 0 SHIFT. Matcher reproduce check: identical apart from candidate order and one
mention, «Павловой» 1912-13 MSK p003 b006, whose unlink ruling a parallel session added at 17:03 (after this test ran);
that session's own rebuild (`outputs/rebuild_pavlova_unlink_2026-12-09/`) started from this promoted DB and the
corrected text, so it carries these fixes forward. Sqlite rebuilt (review_mention 27,793, review_dance_performer 3,169);
not republished (Andy).
