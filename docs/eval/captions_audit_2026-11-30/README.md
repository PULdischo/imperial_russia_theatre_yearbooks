# Season Review figure captions: corpus-wide audit (started 2026-11-30)

Status index item: "captions never checked corpus-wide (897 figure blocks)", from
`docs/eval/review_text_measurement_2026-11-28/README.md` (captions 93.9% word accuracy on 131 gold words, against 98.3% for
the body). Background, and the failed machine re-extraction: `docs/eval/review_caption_quality.md`. Nothing in production
has changed.

## What there is (queries: `docs/query_log.md`, 2026-11-30)

- 897 captions (plate 622, photograph 274, ornament 1) on 744 pages, 76,943 characters, 1890-91 to 1907-08.
- 1,393 person mentions come from captions (1,315 linked) and 628 work mentions (570 linked). Captions name performer, role
  and ballet together, so a misread caption damages the mention layer directly.

## Step 1: mechanical triage (`triage.py` → `triage.csv`)

Each caption gets a score from cheap signals:

| signal | meaning | captions |
|---|---|---|
| `hon` | impossible honorific (`1-жа`, `в-жа`, `(1. Name`): always an error | 62 |
| `unl_p` | a person mention in the caption did not link | 64 |
| `unl_w` | a work mention did not link | 58 |
| `views_differ` | how many of the three independent views read it differently (0-3) | 629 differ in at least one |
| `glued` | labels run together with no space (layout only) | 22 |

113 captions (107 pages) carry `hon` or `unl_p`. Tiers: **A 528** (a hard flag, or score >= 3), **B 122**, **C 247** (no
flag at all).

**Tier C is not "verified".** The three views share their misreads (60 of 63 machine readings gave «Камаріо» where the
print says Камарго), so agreement between the views does not show that a caption is right. Only a scan reading can clear a
caption.

## Step 2: blind scan reading (RG 2026-11-30: "Read all 897")

The model that did the transcription cannot read the italic caption face at any crop size, but Claude readers working from
crops of the original page images could (24/24 on 2026-09-26, and 121/126 high-confidence readings in
`misread_names_2026-11-30`). The proposal is the same method, with each whole caption transcribed blind: the reader sees
only the crop, never the production text. A script then compares each reading with production word by word, and a second
reader settles any disagreement. Corrections go through `apply_review_text_corrections.py` after RG's approval, as before.

RG chose to read all 897 rather than a flagged sample plus a control, so the triage tiers only order the second reading.
One batch was piloted first to check the readers against gold.

### Set-up

- `build_batches.py` → `batches/batch_01..30.md`: all 744 caption pages, 25 per batch. Batch 01 is the pilot (8 gold pages
  + 12 flagged pages). A packet gives the scan, printed page and the extraction's figure count, never its text.
- `READER_INSTRUCTIONS.md`: one Claude reader per batch, crops at full resolution, enlarged; readings in
  `readings/batch_NN.jsonl`, crops in `outputs/reviews/caption_audit/crops/` (gitignored, evidence for RG).
- `compare.py` → `diffs.csv`, `pages.csv`, `gold_score.csv`. Word alignment after the 11-28 scoring normalisation; a
  word found in another place on the same page is classed `order`, not an error. Self-test: production text fed in as
  the "reading" gives 0 disagreements.

### Pilot (batch 01, 20 pages, 42 captions; 40 high confidence, 2 medium)

| on the 8 gold pages, 128 caption words (order-insensitive) | wrong | accuracy |
|---|---|---|
| reader | 0 | **100%** |
| production | 4 | 96.9% |

(The 11-28 measurement's 8/131 counted the photo labels of 1897-98 Moscow p009 out of order; with order ignored it is
the four «Эгмонтъ» words.)

On the 20 pages the reader disagrees with production on 34 words: 12 impossible honorifics (`(1-жа`, `(і.`), «Эмонтъ, тра.,
Клерженъ», «Р. Берліоза» for «Г. Берліоза», «н.» for «гг.», and 1902-03 Moscow p002, where production made 11 men
women («Шеншина, Никитина, Кузнецова …» for «Шеншинъ, Никитинъ, Кузнецовъ …», «Г-жа» for «Г-да»). Also: «Санхо-Пансо»
(the reader reads it as printed, production normalised it to «Санчо-Панса»), and 1907-08 Moscow p007, where production's
only "caption" is the engraver's signature of a vignette, read differently («Рис. М. Сескинъ» against the reader's «Грав:
И. Ческій.»). None of this is applied; every disagreement gets a second reading first.

### Full reading (batches 01-30)

All 744 pages read: 1,008 printed captions (970 high confidence, 37 medium, 1 low). `compare.py` against production: 681
disagreeing words (letters 180, words 91, honorifics 78, ъ/ь-ѣ/е-і/и-ѳ 55, review text stored as a caption 162, misfiled
41, missing 48, extra 26). Pages with no printed caption at all where production stores one: 7 (design lettering on the
1899-00 Hermitage plates, engraver signatures in vignettes, a tissue guard).

## Step 3: blind second reading and the structural check

- `build_second_read.py` → `second_read/worksheet_01..07.md`: 382 items, each the first reading with the disputed span
  masked; neither version shown. `SECOND_READER_INSTRUCTIONS.md`; answers in `second_read/answers_NN.csv` (324 high, 53
  medium, 5 low); crops in `outputs/reviews/caption_audit/second/`.
- Structural pages (`structural.csv` → `structural_check.csv`, 16 pages read against the scan): review text stored as a
  caption confirmed on 5 pages (none of it in the body text, so a fix must MOVE it, not delete it; 1892-93 MSK p009 also
  has printed lines missing altogether); repeated words on 4; the caption's last line put into a body block (or dropped)
  on 6, which `compare.py` had wrongly guessed were misfiles (the line is a stock one that also stands on the facing
  page); one true misfile (the 1907-08 Нижинскій caption stored under the tissue guard p005, printed on p006).

## Step 4: resolution (`resolve.py`, then `resolve.py --fold`)

| verdict | items |
|---|---|
| both blind readings agree against production, no uncertainty marked | 328 |
| agreed, but a reader marked the letters uncertain → RG | 20 |
| the readings disagree, or low confidence → RG | 12 |
| both see nothing where production has words (deletion or reordering) → RG | 12 |
| second reading = production (first reader slipped) | 10 |

309 of the 328 are drafted as `proposed_corrections.csv` (305 rules; a span found in several places on a page is one
rule with its count); 19 could not be drafted automatically (insertions, spans not found, repeats) and are in
`rg_items.csv`. Deletions are never drafted: in the first draft, 12 "deletions" would have removed words that are printed
elsewhere in the same caption (1890-91 MSK p003 lost its whole «Подводное царство…» line on a test copy).

**Tested on a copy of `merged_full`** (`apply_review_text_corrections.py --corrections proposed_corrections.csv`): 305
rules ok, 0 count mismatches, 0 skipped; re-running `compare.py --blocks <copy>` leaves every structural, missing and
extra count unchanged and cuts letter/word/honorific/ъ-ь disagreements from 404 to 31 (the RG items). Gold caption words:
production 124/128 → 128/128.

**For RG:** `WORKSHEET_RG.md` (generated by `build_rg_worksheet.py --md`). Nothing is applied. After approval the rules
go into `docs/eval/review_text_corrections.csv` and the review chain is rebuilt as for the 2026-11-30 name corrections
(mentions, credits, assertions, dances, sqlite), on a copy first.

Readers were Claude subagents, as in `misread_names_2026-11-30`. The two readings are independent of each other and of
production's model (qwen3-vl-plus), but not of each other's model, so a letter both Claude readers systematically misread
would pass; the 128/128 on gold and the spot check are the guard against that.

## Applied (2026-11-30, RG: "Yes, apply them")

**The applied set is smaller than the one shown to RG (309 spots / 305 rules).** Two faults surfaced when the review chain
ran on the test copy, and the drafting was fixed before anything reached production:
1. the drafts rebuilt each span from the readings' words, which dropped printed dashes inside unspaced strings
   («Баянтъ-Анта—1-жа» → «Бянтъ-Анта г-жа») and changed quote marks («„Юдифь“» → «Юдиѳь»). Punctuation was never compared
   (`compare.py` strips it), so it was never verified. `resolve.py` now changes **letters only** (`letters_only`): every
   other character of production's span stays, and a rule whose non-letter characters would change is refused;
2. spans whose two sides have different word counts (spacing, glued labels) are no longer drafted.

Final set: **278 rules, 282 spots**, 0 non-letter changes; the 27 spans moved out by (2) are in `rg_items.csv` (§2).

**Rulings re-keyed** in the same change (`rekey_by_overlap.py`: each ruled span mapped through the correction onto the new
mention that overlaps it; the misread_names script maps start positions and person rulings only):
- 16 person rulings in `review_mention_links.csv`, a name now read with its ordinal or the right letter («Павлова» →
  «Павлова 2-я», «Федорова» → «Ѳедорова»);
- 9 work rulings in `review_work_mention_links.csv`, the misread title itself («Земералда», «Земпапада», «Земералъба» →
  «Эсмеральда»; «Сидьвідъ» → «Сильвія»; «Рулетъ» → «Ручей»; «Шелкунчикъ», «Сандрільона», «Испытаніе Далиссы», «Животная»);
- «La Monaso» → «La Monaco» (1896-97 SP p026) in `review_dance_named.csv` and `review_work_unlinked_reasons.csv`;
- **one person ruling removed**: 1899-00 SP p024, «Васильева» → Васильева, Анна Гордѣевна (G2 gender rule, 2026-11-07). The
  print reads «Василекъ (г-жа Гордова)», the cornflower role in «Времена года»; the mention no longer exists.
Checked: no other row of `review_assertion_overrides`, `review_credit_flags`, `review_credit_overrides`,
`review_dance_named`, `review_work_unlinked_reasons` or `review_historical_passages` keys on changed wording.

**Matcher change** (`pipeline/match_review_mentions.py`): «г-да» removed from `MASC_HON`. All five «г-да» in the reviews
(1902-03 Moscow «Эсмеральда» captions, two of them created by these corrections from «2-да» / «Г-жа») head mixed lists, so a
masculine reading sent «Ермолова» to Алексѣй Ермоловъ and unlinked Соколова and Домашева. A «г-да» list now takes each
name's gender from its form; it remains a list honorific.

**Test on a copy** (`outputs/rebuild_captions_2026-11-30/`, `chain.sh`), then compared with production: 231 caption blocks
changed, no body text; alignment 24,949 / 0 shift blocks; every mention change on a corrected or «г-да» block
(`mention_diff.csv`):
- person mentions 22,019 → 22,048, linked 20,390 → 20,421 (Дриго ×7 from «Дрио», Сенъ-Сансъ, Пуни, Нюитеръ, Крозе, Шишковъ,
  Бекефи, Іогансонъ, Тривчикъ, Остроградскій, Легатъ 1-й / 3-й, the 1902-03 men Домашевъ, Рябцовъ, Ширяевъ, Шеншинъ);
- 12 link changes: 6 unlinked → linked (Леонова 1-я, Николаева 3-я, Чекетти, Кузнецовъ, two Легатъ); 3 wrong → right
  (Хомякова: Василій Хомяковъ → Александра Петровна; Шеншинъ; «Иванова» → К. М. Ивановъ, the designer); 3 linked →
  unlinked (Макаровъ, formerly Елена Макарова; Гельцеръ ×2, 1902-03 MSK p002/p003, where the page does not say which);
- review statements 2,698 → 2,699: wording corrected on 4, 3 new (Аврора — Іогансонъ; Фараонъ — Сидоровъ; Принцъ Дезире —
  Мордкинъ); 2 gone, both built on the misread «65 роли» / «68 роли» (1901-02 SP p005, Трефилова, С. Легатъ): with «въ роли»
  restored the builder does not read «Имя—въ роли X», so those two are now not stated anywhere (a builder limit, not text);
- credits 2,420 → 2,424 (linked 2,240 → 2,246), the same people under corrected spellings plus Петипа, Пуни, Нюитеръ,
  Сенъ-Леона, Шишковъ; dances and dance performers unchanged.

**Promoted.** Production DB and review text matched the state the copy was taken from. Backup
`outputs/backups/caption_corrections_2026-11-30/` (DB, sqlite, mention CSVs, merged_full, the six docs/pipeline files as
committed). The 278 rules appended to `docs/eval/review_text_corrections.csv` (890 rows); `apply_review_text_corrections.py`
on production: 278 rules at their count, 282 replacements, result byte-identical to the tested copy; tested DB and mention
CSVs promoted (checksums equal); alignment 24,949 / 0 shift blocks. The matcher re-run on the production inputs reproduces
the promoted mentions (identical once each `candidate_ids` list is sorted: the matcher writes that list from a set, so its
order varies run to run). `research_dataset.sqlite` rebuilt: 35 tables, only review_mention (27,618 → 27,647),
review_credit (2,420 → 2,424) and review_assertion (2,698 → 2,699) change in size. Not republished (Andy).

**Production captions after:** gold caption words 128/128 (were 124/128); letter/word/honorific/ъ-ь disagreements with the
blind reading 404 → 84, which are the open items in `WORKSHEET_RG.md` §2.

Existing link faults seen here and not caused by this change: 1902-03 MSK p002 «Самойловъ» → Глафира Самойлова and
«Востоковъ» → Лидія Востокова (masculine forms linked to women).
