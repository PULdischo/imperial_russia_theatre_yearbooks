# Act/scene markers in the season-review dance lists — corpus count, 2026-12-24

RG 2026-12-24: "count the dropped act and scene markers". Follows item 4 of the 2026-11-28 text measurement
(`docs/eval/review_text_measurement_2026-11-28/README.md`), which saw markers dropped on one gold page (1902-03 SP p009)
and asked for a corpus count before deciding anything. Nothing in production was changed.

## Method

- `select_pages.py`: every ballet / «all» review page whose stored text has at least 3 numbered items: **143 pages**
  (of 818), 981 items. A text-only count cannot tell a dropped marker from one never printed (only 37 of the 143 pages carry
  any numbered act/scene marker in our text), so the count is made on the scans.
- Four Claude helpers each read about 36 pages on the scan (crops in `outputs/act_scene_markers_2026-12-24/crops/A..D/`),
  listed every printed act/scene/prologue marker that structures a dance list, cast list or set list, and looked for each
  in our stored text. Every page has at least one row (NONE = prints no marker). Combined: `scan_readings.csv` (235 rows).
- Check on the helpers: the gold page 1902-03 SP p009 was in helper A's list; A found its three missing markers
  independently.
- Claude checked every missing or altered marker on the scan (crops `.../crops/claude/`); the three on p009 are confirmed by
  the gold page. Checked by Claude; RG has not read these.

## Result

| | Markers |
|---|---|
| Printed on the 143 pages (75 pages print at least one) | 167 |
| In our text as printed | 157 |
| **Missing** | **8**, on 6 pages |
| **Altered** | **2**, on 1 page |
| Stored but not printed | 0 |

About 6% of printed markers are wrong. Two patterns:

1. **A list heading on its own line, before item 1 (or between items), dropped** (5): the block starts at the first dance.
   - 1893-94 MSK p010 (p. 374): «Въ 1-мъ дѣйствіи:» before «1) «Entrée»»
   - 1893-94 SP p016 (p. 246): «Въ 1-мъ дѣйствіи, въ 1-й картинѣ:» before «1) «Pas de séduction»» (the page's other 3 headings stored)
   - 1894-95 SP p003 (p. 197): «Въ 1-й картинѣ 1-го дѣйствія:» before «1) «Scène dansante»» (the second heading stored)
   - 1899-00 SP p004 (p. 90): «Въ первомъ дѣйствіи:», narrow column beside a picture
   - 1899-00 SP p035 (p. 113): «Во 2-мъ актѣ:» between items 5 and 6, narrow column beside a picture
   In three of the five the first heading of the list is the one lost; later headings on the same page survive.
2. **Markers run on after an item, lost** (3), all on 1902-03 SP p009 (p. 151): «—Дѣйствіе II, картина 2-я.» (page top,
   with «Театральнаго училища.» before it), «—Дѣйствіе III, картина 3-я.» (end of item 26), «—Картина 4-я.» (end of item 27).
   The same run-on form is stored correctly elsewhere (1901-02 MSK p025, three markers).

**Altered** (2), 1901-02 SP p028 (p. 194): «3-я картина. „Мельницы“» stored «5-я»; «Дѣйствіе 3-е. Картина 4-я.» stored
«Дѣйствіе 5-е». The flat-topped 3 of this face, read as 5; on the same line a true «5-я» shows the difference.

## Judgement calls (do not change the missing/altered count)

Counted: act/scene labels inside numbered set (decoration) lists (1890-91 SP p002 and p065, 1893-94 SP p019, 1895-96 SP
p017, 1904-05 MSK p010), all stored. Low-confidence "yes" rows: excerpt names inside an evening's programme («2-е дѣйствіе
балета „Фіаметта“») and prose lead-ins. Not counted: picture captions, «Апоѳеозъ», «Утро / День / Вечеръ», plot-summary
scene headings, phrases saying which acts were given. A few dense prose pages were read only in the bands with lists.

## Side finds (not markers; leads, not checked by Claude)

- Page-top continuation lines missing: 1899-00 SP p035 («Кякштъ, Легатъ 1-й, Горскій, Сергѣевъ, Фокинъ, Осиповъ.» ending
  item 4), 1895-96 MSK p010 (lines ending item 1, «Грачевская 2-я … воспитанница Левенсонъ.»), 1902-03 SP p009
  («Театральнаго училища.»). Missing lead-in: 1894-95 SP p007 «Въ танцахъ, расположенныхъ въ слѣдующемъ порядкѣ, участвовали:».
- Item numbers misread: 1901-02 SP p028 «3)» stored «5)» (same face), 1900-01 SP p039 «3)» stored «5)», 1899-00 SP p024 «6)»
  stored «б)».
- Duplicated fragments: 1890-91 SP p002 b011 («7-якарт.)—академикомъ» twice), 1901-02 SP p038 b001 («проч.6) проч.6)»,
  «проч.7) проч.7)»).
- 1901-02 SP p025: print «Площадь Барцелоны», stored «Варцелонъ».
- 1890-91 SP p027: list blocks b002-b018 empty; the text survives only in the caption.

## Corrections (RG 2026-12-24 "Yes, draft them", then "Yes, apply them") — APPLIED 2026-12-24

Promoted: production 5d649084 → 90097f28, identical to the tested copy; backup `outputs/backups/review_markers_2026-12-24`.

`draft_fixes.py` writes both files from the current stored blocks.

- **Six dropped headings** (`proposed_field_edits.csv`, 18 block field edits): the list item after each heading becomes a
  paragraph that starts with the heading and writes the item's number in the text, e.g. «Въ 1-мъ дѣйствіи: 1) «Entrée»—г-жа
  Джури;». This is how most surviving headings are stored (1893-94 SP p016 b009-b011). Printed line breaks are kept: a
  heading on its own printed line is followed by a line break. Each edit is checked against the block's current value. The
  applier cannot insert a block in the middle of a page, so the own-block form of 1894-95 SP p003 b006 is not used.
  - 1902-03 SP p009 b001 also gets «Театральнаго училища.», the two words the marker runs on from (the end of p008's
    «…восп-ки Императорскаго» sentence, printed at the top of p. 151; the gold page has them).
- **Four find/replace rules** (`proposed_text_corrections.csv`): «—Дѣйствіе III, картина 3-я.» after item 26 and «—Картина
  4-я.» after item 27 (1902-03 SP p009); «3-я картина. „Мельницы“» and «Дѣйствіе 3-е. Картина 4-я» (1901-02 SP p028).
  Each find occurs once on its page.

**Test** (clean worktree at d51d753, copy of production 5d649084, `outputs/rebuild_misreads_2026-12-23/markers/`): applier
4 replacements + 18 field edits, no mismatch; alignment 0 shift. Against production, with "|" lists sorted: raw.review_block
10 rows and review_passage 10 (the ten texts), review_mention 23 (character offsets only, in the edited blocks; every
surface, link and method unchanged). No change to review_dance, review_credit, review_assertion or any other table.

**Bug found after promotion, fixed 2026-12-24.** The two p009 find/replace rules were not idempotent: each find
(«…всѣ участвующіе.», «…Прѣсниковъ и Киселевъ.») survives inside its own replace, so every later run of the applier added
the marker again. A promotion by another session re-ran it and doubled both markers in production. My check in
`draft_fixes.py` was wrong. Fix: the two rules were replaced by block field edits (b015, b016 in
`review_block_field_edits.csv`), the doubled text in `merged_full/review_block.csv` was collapsed once, and the chain was
re-run from the working tree. Production 181d5c69 → d799a38f; backup `outputs/backups/review_undouble_2026-12-24`. Test
copy vs production before: raw.review_block 2 rows and review_passage 2 rows (the two texts), nothing else. All 1,181 text
rules were checked: no other find survives in its replace. `draft_side_fixes.py` now asserts this for every rule it writes.

Not included: the side finds above (item numbers «3)» stored «5)» on the same p028 and others), which are separate leads.

## Side finds read on the scan (RG 2026-12-24 "zoom the side finds")

Each read by Claude on a crop (`outputs/act_scene_markers_2026-12-24/crops/claude/side_*.png` and `*_ov.jpg`). Checked by
Claude; RG has not read these. Not corrected.

| # | Page | Printed | Stored | Kind |
|---|---|---|---|---|
| S1 | 1899-00 SP p035, p. 113 | page top «Кякштъ, Легатъ 1-й, Горскій, Сергѣевъ, Фокинъ, Осиповъ.» ending item 4 (which ends «гг.» on p. 112) | missing (b001 starts at «5) La batte») | lost line |
| S2 | 1899-00 SP p031, p. 112 | «3) La sérénade» (flat-topped 3, before «4) Le rendez-vous») | enumerator «5)» (b004) | 3 read as 5; found while checking S1 |
| S3 | 1895-96 MSK p010, p. 360 | page top «Грачевская 2-я, Центерова, Егорова, Васильева, Панова 2-я, Морозова, Тимоѳеева, Гейтенъ и воспитанница Левенсонъ.» ending item 1 | missing (b002 starts at «2) Pas des mousmés»; the p009 picture caption names the same dancers, the body line is not stored) | lost lines |
| S4 | 1894-95 SP p007, p. 201 | first line «Въ танцахъ, расположенныхъ въ слѣдующемъ порядкѣ, участвовали:» | missing (b001 starts at «1) «Danse de Diane»») | lost line |
| S5 | 1901-02 SP p028, p. 194 | «3) Гигантскій паукъ» | enumerator «5)» (b006) | 3 read as 5 |
| S6 | 1900-01 SP p039, p. 192 | «3) 1-е дѣйствіе „Наяда и…“» | enumerator «5)» (b007) | 3 read as 5 |
| S7 | 1899-00 SP p024, p. 105 | «6) Странствующая труппа» | enumerator «б)» (b001) | 6 read as б |
| S8 | 1890-91 SP p002, p. 121 | «(4-е дѣйств., 7-якарт.)—академикомъ М. И. Бочаровымъ» once | «7-якарт.)—академикомъ» twice (b011) | doubled words |
| S9 | 1901-02 SP p038, p. 204 | «и проч. 6) Entrée…», «и проч. 7) Grand pas…» once each | «проч.6) проч.6)», «проч.7) проч.7)» (b001) | doubled words |
| S10 | 1901-02 SP p025, p. 191 | «„Площадь Бар-\|целоны“» | «„Площадь Варцелонъ“» (b005) | misread name |
| S11 | 1890-91 SP p027 (plate spread) | the «Шествіе волшебныхъ сказокъ» list, printed inside the picture frame | all 18 items in the figure caption (b019); b001-b018 are empty shells | no text lost |

Print slip, stored correctly: 1900-01 SP p. 192 numbers «Pas de six» «4)», a second «4)» after «4) … grande polka»
(logged in `genuine_print_typos.md`).

## Side-find corrections (RG 2026-12-24 "Yes, draft them", then "Yes, apply them") — APPLIED 2026-12-24

Promoted from a clean worktree at 5c245b3: production 3231f974 → 833f4aa3; backup `outputs/backups/review_side_finds_2026-12-24`.
Production against the backup, ids and offsets left out: the same rows as the test below (7 blocks changed + 2 new,
+6 mentions, the S10 re-key, 1 credit's surfaces, the p038 dance text, 2 page passage counts); alignment 0 shift.

`draft_side_fixes.py` writes four files; every row is checked against the current stored value, and every text rule is
checked not to survive its own replace.

- **S1, S4 — lost page-top text** (`proposed_side_block_additions.csv`): a paragraph block 0 at the top of 1899-00 SP p035
  (f. 113, «Кякштъ, Легатъ / 1-й, Горскій, / Сергѣевъ, Фо- / кинъ, Осиповъ.») and 1894-95 SP p007 (f. 201, «Въ танцахъ,
  расположенныхъ въ слѣдующемъ порядкѣ, участвовали:»).
- **S3 dropped**: the #168 session restored the same four lines of 1895-96 MSK f. 360 as p010 b000 (530153e).
- **S2, S5, S6, S7 — item numbers** (`proposed_side_field_edits.csv`): «5)» → «3)» ×3 (flat-topped 3), «б)» → «6)».
- **S8, S9 — doubled fragments; S10 — misread name** (`proposed_side_text_corrections.csv`, 4 rules). S10 «Площадь
  Варцелонъ» → «Площадь Барцелоны» (printed «Бар-|целоны», re-checked on the crop by Claude; the 2026-10-26 worklist
  quoted «Барцелонъ», a reader's normalisation).
- **S10 follow-on** (`proposed_side_work_link_rekeys.csv`): the RG-ruled link of that scene to «Донъ-Кихотъ» (2026-10-26) is
  keyed on the misread surface; without a re-key the matcher stops. Only the surface changes.

**Test** (working tree, copy of production a42cefd3, `outputs/rebuild_misreads_2026-12-23/side/`): applier 4 replacements
(10 written in all, counting the live rules' re-check) + 2 blocks + 4 field edits, no mismatch; alignment 0 shift. Against
production, ids and offsets left out and "|" lists sorted: raw.review_block 7 changed + 2 new; review_passage +2;
review_page n_passages +1 on the two pages; research.review_mention +6 person mentions in S1 (Кякштъ, Горскій, Фокинъ,
Осиповъ linked; Легатъ and Сергѣевъ left unlinked as ties, «1-й» sits on the next line), the S10 work mention re-keyed
(same work); review_credit: the Головинъ scenery credit keeps its person and work, only its surfaces change;
review_dance: p038 item 6 text loses «проч.7) проч.7)». No other row changes.

**Not gained:** the six S1 dancers do not join item 4 «Le rendez-vous des amoureux» in the cast tables. The run-on step
(#168) reads from f. 112 into pp032-033, Сомовъ's Hermitage programme plate, which is stored as a heading and a
paragraph, so it is not skipped as a plate page. Logged as a lead, not chased.
