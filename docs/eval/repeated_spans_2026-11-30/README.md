# Repeated spans in the review text (2026-11-30, RG: "Yes, sweep them", "Yes, apply it"): APPLIED

The extraction sometimes repeated a short phrase, almost always at a role–performer junction: the print has «Лиза, ея
дочь—г-жа Гантенбергъ», production «дочь—г-жа дочь—г-жа дочь—г-жа Гантенбергъ». The statement builder cannot read a
tripled pair, so that role statement was missing. Found by the captions audit (all such spans had been in captions too;
those were fixed there).

## Finding (`find_spots.py` → `spots.csv`)

A span of 1-3 words repeated at least three times in a row: **62 spots on 22 pages**, all in body text (58 paragraphs, 3
list items, 1 cast list), mostly 1892-93 to 1895-96 and 1899-1903; worst page 1894-95 MSK opera p031 («Гугеноты», 13
roles). Doubles («Цунига— Цунига—») are not searched for: a word printed twice can be genuine.

## Reading (`worksheet.md` → `answers.csv`)

One blind reader read each spot on the scan with the run masked (59 high confidence, 3 medium, 0 low); every spot is
printed once. The reader also quoted the print where the shown context differed: the neighbouring spots, plus five
doubles («Цунига—», «Моралесъ—», «Г-жа Журдень—», «иней—», printed once) and letter misreads, three of which Claude
checked on the crops: «1-я» (an old-style figure one, read «г-я»), «Карльхенъ—мальч.», «Грунертъ». «Аксэна» (R015) is
not drafted (the crop cuts the line).

## Rules (`draft_rules.py` → `proposed_corrections.csv`, 68)

Each run collapses to production's own first copy, character for character; the two «солдатъ—г.» runs on 1894-95 MSK
opera p031 (two soldier roles) are one rule with expected 2. Plus the 4 doubles and 3 misreads above. No find string is
inside its replacement; a second run changes nothing.

Keyed rows whose surface only existed because of the repetition are removed (6): «Бедуины» occurrences 1 and 2 in
`review_dance_named.csv` and `review_work_unlinked_reasons.csv` (their own evidence says "duplicate OCR repetition"),
and «Поэтому-то невѣста» ×2 in `review_work_unlinked_reasons.csv` (the print has «мать и невѣста“.—„Поэтому-то я и иду
на охоту…»; the quote was made by the repetition). No ruling needed re-keying.

## Test on a copy (`outputs/rebuild_repeated_spans_2026-11-30/`)

69 replacements, all at their counts; review chain: alignment 24,949 / 0 shift blocks, no unmatched ruling.

- **Review statements 2,700 → 2,718 (+19, one replaced):** «Лиза, ея дочь» — Гантенбергъ; the «Времена года» roles
  (1900-01 SP p029: зима — Леньяни, эоль — Рыхлякова 1-я, ледъ — Егорова 2-я, снѣгъ — Павлова 2-я, метель — Обухова,
  урокъ передъ зеркаломъ — Леньяни, Нереида — Леньяни); «Тщетная предосторожность» (1901-02 SP p036: Пьеръ — Стуколкинъ,
  его жена — Уракова, старая крестьянка — Яковлева; «рожъ» becomes «Бриске, полевой сторожъ» — Лукьяновъ); Тереза —
  Трефилова; повелительница нереидъ — Сѣдова; Сванильда — Трефилова; Эсмеральда — М. Кшесинская; Китри — Павлова 2-я;
  Киргизы — Голубева 1-я; Самоѣды — Семенова 2-я. All linked.
- **Dances 928 → 927:** the tripled «Бедуины» had made three identical dances (now one); new «русская пляска» —
  Леньяни, Лукьяновъ (1900-01 SP p029); «японскій танецъ» (1903-04 MSK p013) gets its dancers Бекъ and Орловъ instead of
  the composer Конюсъ.
- **Mentions:** person 22,049 → 22,047, work 3,744 → 3,740: only the repeated copies go (Конюса ×2, Бекъ, «Бедуины» ×2,
  «Поэтому-то невѣста» ×2). Credits unchanged.

**For RG:** the three copies of «(муз. соч. Конюса)» on 1903-04 MSK p013 were linked to two people (Конюсъ, Г. Э. once;
Конюсъ, Юлій Эдуардовичъ twice). The one that remains keeps the first copy's link, Г. Э. Конюсъ. Which brother is meant
is not settled by the page.

## Applied (2026-11-30, RG: "Yes, apply it")

Production DB and review text matched the state the copy was taken from. Backup `outputs/backups/repeated_spans_2026-11-30/`
(DB, sqlite, mention CSVs, merged_full, and the committed versions of review_text_corrections.csv, review_dance_named.csv,
review_work_unlinked_reasons.csv). The 68 rules appended to `docs/eval/review_text_corrections.csv` (1,029 rows; the same
rows as the tested file); 69 replacements on production, result byte-identical to the tested copy; the 6 keyed rows
removed; tested DB and mention CSVs promoted (checksums equal); alignment 24,949 / 0 shift blocks; the matcher re-run on
production inputs reproduces the promoted mentions. `research_dataset.sqlite` rebuilt: 35 tables; review_assertion
2,700 → 2,718, review_dance 928 → 927, review_dance_composer 68 → 69 (Конюсъ now the «японскій танецъ»'s composer, not
its performer), review_dance_performer 3,162 → 3,165, review_mention 27,650 → 27,628; nothing else changes size. Not
republished (Andy).

## «Конюса» ruled (2026-12-09, RG: "Yes, record the ruling")

1903-04 MSK p013 (printed p. 192), «9) японскій танецъ (муз. соч. Конюса)»: a ruling in `review_mention_links.csv` fixes the
mention to Конюсъ, Г. Э. (Georgi Conus), composer of the Moscow ballet «Даита» (productions lists 1895-96 to 1897-98; its
subject «заимствованное изъ японской сказки», 1895-96 review); Юлій Эдуардовичъ appears in the Yearbooks only as a viola
player, 1906-07 to 1910-11. That the dance reuses «Даита» is an inference: the page prints only the surname. The link was
already Г. Э. (ranked); the ruling makes it scan-verified so a rebuild cannot move it. Tested on a copy: only that
mention's link_method changes. Promoted (alignment 24,949 / 0 shift blocks, matcher reproduces), sqlite rebuilt. Backup
`outputs/backups/konyus_ruling_2026-12-09/`.
