# Stored-text misreads from the non-design credit audit — 2026-12-23

Status: **APPLIED 2026-12-23** (RG: "Yes, apply them"); production bbf966f4, backup `outputs/backups/review_misreads_2026-12-23/`. M23 applied separately the same day (below).

RG 2026-12-23: "Yes, zoom them" (the ~40 misreads logged in `../scan_readings.csv`, column `stored_text_error`).

## Method

- `find_spots.py`: each logged misread located in the production review text (`outputs/reviews/merged_full`); every
  occurrence of the stored string on that page became a spot, so no copy goes unread. 57 spots in 46 items, 32 pages.
  The audit's 10 non-text notes (wrong ballet attributions, «Комната Донъ-Кихота») stay in findings.md.
- `build_worksheets.py`: three blind worksheets, the stored string masked. Three Claude helpers read each spot on a crop
  of the scan without seeing the transcription or the audit's reading (`answers_{1,2,3}.csv`, all high confidence;
  crops `outputs/reviews/misreads_2026-12-23/crops/<spot>.png`). Labelled "checked by Claude": RG has not read these.

## Results

- **52 spots: the blind reading agrees with the audit's reading**, both differing from the stored text → corrected.
- **4 spots: the print matches what we store**, no change: M18.1 «Императорскаго» (the typo is only in the second
  printing on the page, M18.2), M44.2 «поставлены» (only M44.1 has the double н), M45.1 «Павильонъ» (only M45.2 has
  «Павильйонъ»), M34.1 (the «4)» the audit missed is stored as the block's list marker, not dropped).
- **1 spot held, M23.1** (1903-04 MSK p. 182): read by Claude on the scan: the line ends «А. Минъ», justified, no hyphen,
  and «кусъ» opens the next line, a print slip (ъ for the hyphen). We store «Минъ-⏎кусъ». As printed, the credit reader
  no longer joins the two halves, so the «Минкусъ» music credit (ruled historical in review_credit_overrides.csv) would
  be lost. **Question for RG.**

## Proposed corrections (`proposed_corrections.csv`, 41 rules, 52 replacements; `draft_rules.py`)

Each rule is scoped to its page; where only some copies on a page are wrong (M18.2, M44.1, M45.2), the find carries
enough following context to hit only that copy. Every find occurs exactly `expected` times; no replace contains its find.

Main groups: «Гримальды» → «Гримальди» ×8 (1903-04 MSK); «Федоровъ/Федорова» → «Ѳедоровъ/Ѳедорова» ×5 (1905-06 MSK
p023); «Сень-/Сентъ-» → «Сенъ-» ×4; «участиемъ» → «участіемъ» ×4; і → и ×5 («Сандрильона», «Росси», «праздникъ»); names
«Круазетъ», «Жвирблисъ», «Лащилинъ», «Коппини», «Монтасю», «Воронина 1-я», «Ѳ. Кони»; «Приключенія Флика и Флока»
(damaged П); «Паркъ Герцога» (the October work ruling called it «Садъ Герцога»; both readings say «Паркъ»); «Въ 3-мъ
актѣ» (flat-topped 3); «Горбунокъ», «Ершъ», «Ханъ/ханъ», «неповиновенье», «класть», «стараго», «буквальномъ», «этюдъ»,
«и друг.», «б)», «Bohemiennes»; the caption «(Лебединое озеро»» as printed; three print slips restored as printed:
«Импреаторскаго», «поставленны», «Павильйонъ».

## Re-keyed rulings (needed on apply)

- `review_work_mention_links.csv`: «Триключенія Флика и Флока» → «Приключенія …», «Сандрільона» → «Сандрильона»,
  «Царь Герцога» → «Паркъ Герцога» (same works).
- `review_credit_overrides.csv`: «Ахилломъ Копшини» → «Ахилломъ Коппини» (same person).

## Test on copies (`outputs/rebuild_misreads_2026-12-23/`)

Baseline and trial chains from the same snapshot (the other session's uncommitted #169 changes are in both, so the
diff is these fixes only). Applier 41/41 ok. person_link 25,900, 0 SHIFT both.

- review_mention 28,027 → 28,030, all on the touched pages, nothing elsewhere. New links: «Сенъ-Жоржа» → Сенъ-Жоржъ,
  «Сенъ-Леона» (1901-02 MSK p011) → Сенъ-Леонъ, «Жвирблисъ» → Жвирблисъ, Марія, «Гримальди» (1903-04 MSK p012) →
  Генріетта, «Коппини» → Коппини, Ахиллъ; new unlinked mention «Лащилинъ» (pupil). Existing links all kept.
- review_credit 2,512 both: 13 credits change surface only; every person and work kept.
- review_assertion 2,990 → 2,991: + «Флорида — г-жа Воронина 1-я» (1850 cast, unlinked); 5 change surface only.
- Other review tables unchanged.

## Print-slip entries for genuine_print_typos.md (to add on apply)

- 1901-02 MSK ballet p. 313 (`review_1901-02_MSK_ballet_p028`): «Импреаторскаго Театральнаго училища»; the same page
  prints «Императорскаго» correctly a few lines earlier.
- 1907-08 MSK ballet p. 155 (`review_1907-08_MSK_ballet_p002`): «Танцы поставленны А. А. Горскимъ», double н; the same page
  prints «поставлены» later.
- 1907-08 SP ballet p. 104 (`review_1907-08_SP_ballet_p014`): «Павильйонъ Армиды» (ь then й) in the second printing; the first
  on the page is «Павильонъ».
- 1894-95 SP ballet caption, p. 208 (`review_1894-95_SP_ballet_p014`): «(Лебединое озеро», балетъ Рейзингера).»: opens with a
  round bracket, closes with a guillemet, no opening «.
- 1903-04 MSK ballet p. 182: «А. Минъ|кусъ», ъ printed where the line-end hyphen belongs (pending RG's M23 ruling on
  how to store it).

## M23 applied 2026-12-23 (RG: "store as printed in the raw transcription")

Rule «Минъ-⏎кусъ» → «Минъ⏎кусъ» (1903-04 MSK p. 182). As printed, the credit reader gives «Минъ» (initial А., music,
«Золотая рыбка»), so the two curated rows keyed on «Минъкусъ» were re-keyed to «Минъ»: the credit override (now also
setting person Минкусъ, Л., 4bef69bf; the print goes on «кусъ» and the same block credits «г. Минкуса») and the
coverage-labels recall row (authorship). The «Минъкусъ» name mention is gone from review_mention; the block keeps its two
«Минкуса» mentions. Built from the working tree on top of the coverage-labels promotion (2d517de4), tested on a copy
(`outputs/rebuild_misreads_2026-12-23/m23/`), promoted: production 5c471993, identical to the copy in all 81 tables;
backup `outputs/backups/review_m23_2026-12-23/`.
