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
