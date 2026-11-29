# Season-review text accuracy, measured on production (2026-11-28)

Step 1 ("measure first") of the review/jubilee accuracy plan. Scores the text that is actually in
`outputs/full_run/imperial_theaters.duckdb` (`research.review_passage`, all 500 text corrections applied) against the
12 hand-typed gold pages in `docs/eval/gold_reviews/`. The 2026-09-26 figures (`multiview_merge_2026-09-26.md`) scored
the pipeline's output before corrections, body text only. Nothing in production was changed.

Re-run: `uv run python docs/eval/review_text_measurement_2026-11-28/measure_production_text.py --dump <file.csv>`.
Every word the script counts as wrong is in `word_errors.csv`; all of them were read by hand and classified below.

**Scoring normalisation (both sides alike):** line-end hyphenation removed (production breaks lines differently from
the print), dashes made separate tokens, ’/' unified, caption items glued together («Тарасенко.Восп-ца») separated.
Words are compared after stripping surrounding punctuation. Verse indentation is ignored, as in `eval_reviews.py`.

## Body text

| | words | wrong | correct |
|---|---|---|---|
| As scored | 2,448 | 74 | 96.98% |
| Less the 32 on 1896-97 SP p017 (see below) | 2,448 | 42 | **98.28%** |

This agrees with the 98.10% measured on 2026-09-26. **1896-97 SP p017 is not a misreading:** every word is in
production, but the block holding the dialogue («въ комнату Изоры. Рыцарь входитъ. «Что нужно вамъ отъ меня?» …») is
stored after the block it precedes in print. It is a reading-order fault, and the page is already one of the 180
flagged `reading_order_uncertain`.

The 42 real errors, read one by one:

| Kind | Words | Examples (gold → production) |
|---|---|---|
| Act/scene markers dropped | 15 | 1902-03 SP p009: «…Театральнаго училища.—Дѣйствіе II, картина 2-я.», «—Дѣйствіе III, картина 3-я.», «—Картина 4-я.» are missing where they end list items |
| **Person names misread** | **11** | Спрышинская → Сирышинская; Прѣсниковъ → Прѣсникова; Рошъ → Рощъ; Легатъ → Легать (×3); Сенъ-Леонъ → Сень-Леонъ; Аспергеръ → Аспергерь; Кустереръ → Кустерерь; Цалисонсъ → Цалисонъ |
| Printer's errors silently corrected | 5 | sattelites, Nèbuleuses, Merveileuses, Михайловп, Геатральнаго (breaks the diplomatic rule; no harm to facts) |
| Other words | 4 | королевна → королева; прерываетъ → прерывается; потѣшу → потѣщу; «Финалъ» → «8)» |
| ъ read as ь, ordinary words | 3 | говоритъ → говорить (×2); молчитъ → молчить |
| Modernised or hypercorrected spelling | 3 | участіемъ → участиемъ; отличительнаго → отличительного; миѳологіи → міѳологіи |
| Latin/Cyrillic letter | 1 | «a)» → «а)» |

**Names are misread about three times as often as ordinary words.** The gold body text holds about 440 surnames that
match a `research.person` record: 11 wrong (≈2.5%), against about 16 of the roughly 1,990 other words (≈0.8%). Most name
errors are ъ read as ь, the same face confusion as говорить/молчить.

**What the name errors did downstream** (`docs/query_log.md`, 2026-11-28, Q9):
- 7 of the 11 were still linked to the right person; the matcher's fuzzy step absorbs a ъ/ь slip (Рощъ → Рошъ, Анна;
  Аспергерь → Аспергеръ, Оскаръ; Кустерерь → Кустереръ).
- **2 dropped out of the mention layer entirely: Сирышинская and Прѣсникова have no mention row.** A misread that
  produces a plausible but wrong name, especially a changed gender ending, is lost without trace rather than linked
  wrongly.
- Not a text error: «г. Легатъ 3-й» (1899-00 SP p025, twice) is linked to Легатъ 2-й, Сергѣй. That is **right**:
  Sergei was printed «Легатъ 3-й» on the SP ballet list 1897-98–1903-04 (his display name carries his other ordinal).
  (Corrected 2026-11-28 by the ranked-link audit; first written up here as a possible error.)

Corpus-wide, 18 person-mention spellings ending in consonant + ь also occur with ъ (137 mentions; Легать 51, Галать 33,
Аслинь 14, Шолларь 10, Мендесь 8; Q11–Q12). That is a cheap, checkable list for the name-misread pass.

## Captions

| | words | wrong | correct |
|---|---|---|---|
| Captions, 7 gold pages | 131 | 8 | **93.89%** |

- 1899-00 Moscow All p020: «Эгмонтъ», траг. … Клерхенъ (г-жа …) reads «Эмонтъ», тра. … Клерженъ (1-жа …): 4 of 7 words wrong.
- 1897-98 Moscow Ballet p009: two of the photo labels («Восп-ца Павлова», «Восп-ца Егорова») appear once where the
  print has each twice, and the labels are stored glued together with no spaces.
- 1907-08 Moscow Ballet p007: production keeps the engraver's signature «Рис. М. Сескинъ», which the rules exclude
  (§4); harmless.

That is roughly three to four times the body error rate, but 131 words are too few for a precise figure. Captions are
897 figure blocks and 76,941 characters in production, about 5% of the body text (Q10). The 500 targeted corrections
already in `review_text_corrections.csv` include caption misreads of this kind (Камаріо → Камарго, 27 occurrences on 15 pages).

## Not measurable yet

- **Jubilee and obituary texts:** the full texts are one machine reading under `outputs/jubilees_obituaries/` (not in
  the database), with no gold page to score against. The catalogue's headings and dates were double-read and agree; the
  texts themselves have no measured accuracy.
- **Corpus-wide rates:** the 12 gold pages were chosen to be hard (§11), so these figures are worst-case-leaning and
  rest on small counts (11 name errors, 8 caption errors).

## What this means for the plan

1. The body text is about as good as the September figure said. It is not where most data errors come from.
2. Name misreads matter more than their share suggests. Most still link, but some vanish silently. A pass over mention
   surfaces that fail an exact roster match (starting with the ъ/ь list) would catch the linked ones. Names that never
   became mentions need a different check: words in the text close to a roster surname but with no mention row.
3. Captions are clearly weaker and have never been checked systematically. Captions name performers and roles, so they
   matter for the research layer.
4. Dropped structural markers (act/scene) were seen only on one page. Worth a corpus-wide count of list items in
   multi-act ballets that end without one, before deciding anything.
5. The ranked-link audit (step 2) remains the bigger unknown.
