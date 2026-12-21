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

## Round 2 (2026-11-30, RG: "keep working on the captions", "go ahead with the deferred pages too"): APPLIED

Everything in round 2 rests on blind readings of the scan that agree (two, or two of three), except where noted.

**Word fixes, 57 rules** (`draft_round2.py` → `proposed_corrections_2.csv`): confirmed errors round 1 could not draft.
- 13 layout-only (lines production glued together, «Ярославна(«Князь Игорь»…»): taken from the reader's transcription
  only when it equals production character for character once whitespace is ignored;
- 22 by hand: repeated spans removed («Гиллертъ—въ» ×4, «празднікъ.» ×6), lines in print order (Фальстаф labels,
  «Подводное царство»), garbled honorifics («(1-я жа», «(1-я—гж.»), printer's slips kept as printed («Восц-ца»,
  «Бардье», «Г жа», «L Enfant»);
- 22 from a **third blind reading** (`third_read/`) of the 27 spots where the first two disagreed or a reader marked a
  letter uncertain: settled where two of three readings agree, none low confidence (25 of 27). Printed slips kept:
  «микало», «cux», «amoureuxe», «Мадсгавая», «Силъвія», «Лвбединое», «предосторжность», «Матъ». Not drafted: «Сенъ-Жоржа»
  (S0033, a hairline hyphen the third reader does not see; production unchanged), «…никова.» (S0375, a deletion),
  S0378 «гг.»/«п.», S0323 (rescan).

**Structural, 12 rules + 29 field edits** (`draft_structural.py` → `proposed_corrections_3.csv`; the moves as field
edits): repeated words (4 pages); review text moved out of captions into the body block it continues (1890-91 MSK p004,
1890-91 SP p071, 1892-93 SP opera p018, 1896-97 SP p012, 1897-98 SP p015, where the Легатъ caption also moves out of the
body into its figure); caption lines moved back from the body or a heading («Менуэтъ», «Группа охотниковъ», «Sérénade»,
«Г. Яковлевъ—въ роли Роберта…», work lines on 1894-95 MSK opera p000, SP p003, 1896-97 SP p005); one dropped line added
(1895-96 SP p015); not-captions emptied (signatures «Рис. М. Сескинъ», «А. Лев.», «К. Сомовъ.»; plate lettering «Théâtre
de l’Hermitage»; the Нижинскій caption seen through the tissue guard p005; the facing leaf's caption on 1893-94 SP p008).

**Deferred pages** (`draft_deferred.py`, blind readers A and B in `deferred/`):
- 1892-93 MSK p009: readers A and B agree word for word on the whole body; b002 gets the two columns («… ляхъ Фенеллы,
  Медоры и Аспиччіи, а въ дивертисементѣ исполнила нѣсколько характерныхъ танцевъ.» had been lost) and the paragraph
  «Л. Н. Гейтенъ выступила…»; the caption becomes «Л. Н. Гейтенъ.».
- 1890-91 SP p027: the fold-out legend «Шествіе волшебныхъ сказокъ» becomes the plate's caption (two readings agree;
  item 10 «Красная шапочка и волкъ», missing from production, has no visible number and is given without one); the
  heading and 17 list items production made of it («Спящая борода», «Бѣляночка, которую несутъ напохулкѣ») are emptied;
  «Е. Пономаревъ» (the artist's signature) is dropped.
- 1893-94 SP p009: b001 keeps the Polish embassy caption; new blocks b002 (the running text, unchanged) and b003 (the
  Moscow embassy caption). The Polish credit's last letters are in the binding fold and are completed from the identical
  credit under the Moscow drawing (said in the evidence).
- 1899-00 SP p011: the plate lettering stored as a heading is emptied.

**Pipeline additions** (`apply_review_text_corrections.py`): `docs/eval/review_block_additions.csv` (new blocks after
the page's last block; nothing renumbered) and `docs/eval/review_block_field_edits.csv` (one field of one block, with the
exact current value; a different value stops the run). Both are no-ops on a second run. Moves are field edits because as
find/replace rules they are not idempotent (an insertion keeps its find string; a deletion would find the moved text in
its new block on a rerun) — the first test caught 22 replacements on a second run; now 0.

**Rulings re-keyed** with the text (`rekey_by_overlap.py`, `rekey_moved.py`): «Павлова 2-я», «Ильина 3-я», the work title
«Балъмаскарадъ въ Венеціи», «Егорова» (moved to p015 b007), the «Хлюстина» credit overrides ×3, the named-dance and
unlinked-work rows for «Менуэтъ», «Группа охотниковъ», «Sérénade», «Réception des ambassadeurs» and the «Фликъ…» quote.
One new work ruling proposed: «Силъвія» (1901-02 SP p012) → «Сильвія».

**Test on a copy** (`outputs/rebuild_captions_r2_2026-11-30/`): 69 rules, 69 field edits, 2 additions, all at their
counts; a second run changes nothing; review chain: alignment 24,949 / 0 shift blocks, no unmatched ruling. Against
production: blocks 4,729 → 4,731; person mentions 22,048 (linked 20,421 → 20,422; 37 mentions only moved block; the five
repeated «Гиллертъ» and two repeated «Трефилова» gone; new links Ѳокинъ → Фокинъ, Гейтенъ 1-я, Дриго, Ваганова, Пуни,
Рябцовъ, Шишковъ, Сенъ-Леонъ; «Гельцеръ» 1903-04 MSK p024 → Екатерина after «1-жа» → «г-жа»); work mentions 3,741 → 3,744
(linked 3,091 → 3,093); review statements 2,699 → 2,700 (four now with the corrected wording, plus Иванушка — Рябцевъ);
the dance «Jeux et danses» (1897-98 SP p015) gains its 12 performers, which had been stuck in a false caption; credits
2,424 → 2,426 (the same people, plus Сенъ-Леонъ, Пуни). One link lost: «Бардье» (kept as printed) no longer becomes a
mention of Ж. Барбье, who is not on the rosters, so a printed variant would not reach him; his credit still links.

**Captions after round 2 (copy):** 33 words differ from the blind reading across 744 pages (from 681 before round 1);
gold caption words 128/128.

**Still open:** S0375 «…никова.», S0378 «гг.»/«п.», S0033 hyphen; rescans 1902-03 MSK p018 and 1903-04 MSK p018; the
same repetition artefact in body lists («Киргизы—г-жа» ×3, «Бедуины»—г-жа ×3), not swept; «Самойловъ», «Востоковъ»
(1902-03 MSK p002) linked to women.

### Round 2 applied (2026-11-30, RG: "Yes, apply round 2")

Production DB and review text matched the state the copy was taken from. Backup `outputs/backups/caption_round2_2026-11-30/`
(DB, sqlite, mention CSVs, merged_full, and the committed versions of review_text_corrections.csv, the five rulings files
and apply_review_text_corrections.py). Installed: 69 rules appended to `docs/eval/review_text_corrections.csv` (959 rows;
the same rows as the tested file), `docs/eval/review_block_additions.csv` (2), `docs/eval/review_block_field_edits.csv`
(69), the re-keyed rulings and the «Силъвія» work ruling. `apply_review_text_corrections.py` on production: 69 rules at
their count, 2 blocks added, 69 field edits; result byte-identical to the tested copy. Tested DB and mention CSVs promoted
(checksums equal); alignment 24,949 / 0 shift blocks; the matcher re-run on production inputs reproduces the promoted
mentions (candidate lists sorted). `research_dataset.sqlite` rebuilt: 35 tables; review_passage 4,729 → 4,731,
review_mention 27,647 → 27,649, review_assertion 2,699 → 2,700, review_credit 2,424 → 2,426, review_dance_performer
3,150 → 3,162; nothing else changes size. Production captions after: gold caption words 128/128. Not republished (Andy).

### Round 3: two last spots (2026-11-30, RG: "Yes, fix both"), APPLIED

Checked by Claude on the crops after the three readings:
- **S0375, 1905-06 SP p012:** not a deletion. The double-page plate p011-p012 carries «Съ акварели Садовникова.» across
  the binding fold, and p012 prints the tail «…никова.» on a second line; production had glued it to line 1
  («Консерваторію).никова.»). Fixed with a line break only. (The later readers answered only for the end of line 1.)
- **S0033, 1891-92 MSK p003:** a faint, starved hyphen at hyphen height: «Сенъ-Жоржа» (readings 2 of 3). Effect: the name
  now becomes a linked mention of Сенъ-Жоржъ (person mentions 22,048 → 22,049, linked 20,422 → 20,423); the credit keeps
  the same person under the corrected spelling.
- **S0378, 1906-07 MSK p011:** closed without change. The letter before «Петипа» is a lowercase italic и with a full stop,
  much shorter than the capital П beside it: the print has «балетъ и. Петипа» (a printer's slip for М.), which production
  already has.

`proposed_corrections_4.csv` → `review_text_corrections.csv` (961 rows). Tested on a copy
(`outputs/rebuild_captions_r3_2026-11-30/`): no ruling or keyed row needed re-keying; the only changes are the two spots.
Applied: text byte-identical to the copy, DB and mentions promoted, alignment 24,949 / 0 shift blocks, matcher
reproduces the promoted mentions, sqlite rebuilt. Backup `outputs/backups/caption_round3_2026-11-30/`.

### «Самойловъ», «Востоковъ» unlinked (2026-11-30, RG: "Unlink them")

1902-03 MSK p002, the «Эсмеральда» «Г-да» list: the print has the masculine forms (blind readings). The matcher had
linked them to Самойлова, Глафира and Востокова, Лидія, the only persons of the names in the 1902-03 company (the only male
Самойловъ is on the rosters to 1893-94; no male Востоковъ exists); every other review mention of the names (about 60) is
feminine. Two rulings in `review_mention_links.csv` leave both unlinked. Tested on a copy: exactly these two mentions
change, nothing else; promoted (alignment 24,949 / 0 shift blocks, matcher reproduces), sqlite rebuilt (no table changes
size). Backup `outputs/backups/unlink_samoilov_vostokov_2026-11-30/`.

## Caption casting into review statements (2026-11-30, RG: "Yes, start on that", "Yes, apply them"): APPLIED

253 captions print who played what, but `build_review_assertions.py` turned 11 of them into statements. On ballet pages
(the builder reads ballet reviews only) the forms were: «Г. Гельцеръ—въ роли Марцелины («Тщетная предосторожность», …)»
127 captions, 0 statements; «Квазимодо (г. Бекефи)» 65, 0; «въ роляхъ X и Y» 12, 11. Causes: ROLE_PROSE rejects a role
half opening «въ роли» (meant for prose); a pair half may not end at «(», so a role followed by the bracketed work never
matched; and the bracket form had no reader at all.

Changes to `pipeline/build_review_assertions.py`:
- `performer—въ роли X` → role X (grammar `performer-v-roli`), wherever the other half is a performer;
- CAPTIONS ONLY: a pair may end before «(» or «« (`PAIR_CAPTION`); body cast lists keep `PAIR` exactly;
- CAPTIONS ONLY: `Role (г-жа Name)` (`CAPTION_ROLE_PAREN`, grammar `role-paren`); a bracket naming two or more people is
  skipped (which name goes with which role is not stated); in running text a bracketed name is the alternate cast, so the
  form is never read there;
- a new caption role that is «въ …» (a dance in quotes cut at «: «Г-жа Гельцеръ — въ «Pas classique hongrois»») is
  dropped; «въ роляхъ …» stays as before.

Test on a copy of production (`outputs/rebuild_caption_roles_2026-11-30/`; statements, credits and research rebuilt):
**206 new statements, 203 linked** (performer-v-roli 142, role-paren 58, other caption pairs 6); all 2,718 existing
statements unchanged, none gone; statements matched to a dated performance 555 → 558; dances 927 → 933 (bracket captions
naming a dance: «La gavotte pressée (г. Легатъ 1-й)» ×2, «Ballabile (г. Ширяевъ)», «Polonaise du 2 acte (г-жа Бакеркина)»,
«Восточный танецъ (г-жа Обухова)»; and «Danse» — Рыхлякова 1-я, whose full name «Danse «Sous le parasol»» is cut at the
quote, the title landing in the work field); dance performers 3,165 → 3,171; credits, mentions, solos unchanged.
Alignment 24,949 / 0 shift blocks. Hand check: all 23 non-main-form rows and a random 25 of the rest read against the
caption; the main forms were right in every sampled row.

Still not read (38 ballet captions): two people in one bracket (about 15), a bracket with no role («(г-жа Павлова 1-я)»),
dance names in brackets that go to the dances table, «Г-нъ Камарго (г. Аистовъ)» (a character whose name starts like an
honorific), «Испанка (г-жа Павлова 2)» (a bare-figure ordinal), quoted roles («въ роли «бѣлой кошечки»»). Opera (74 + 23
captions) and the 1890-91 «All» reviews (26 + 11) have the same forms; the builder does not read those genres.

### Applied (2026-12-01, RG: "Yes, apply them")

Production DB matched the state the copy was taken from. Backup `outputs/backups/caption_roles_2026-12-01/` (DB, sqlite,
mention CSVs, the committed build_review_assertions.py). The tested DB and `outputs/reviews/mentions/review_assertion.csv`
promoted (the other mention CSVs were identical); checksums equal; alignment 24,949 / 0 shift blocks; the builder re-run
on the backed-up DB reproduces the promoted statement file byte for byte. `research_dataset.sqlite` rebuilt: 35 tables;
review_assertion 2,718 → 2,924, review_dance 927 → 933, review_dance_performer 3,165 → 3,171; nothing else changes size.
Not republished (Andy).

### Small caption spots (2026-12-09, RG: "fix the small caption spots", "Yes, apply them"): APPLIED

`proposed_corrections_5.csv`, 9 rules: «Thermidcr» → «Thermidor» (1890-91 SP p080, worn type, both readers); repeated
fragments removed on 1893-94 SP p013 («3-е).Рисунокъ»), 1893-94 SP p021 («Сенъ-Леона).Съ»), 1897-98 MSK p012 («1-я.Г-жа»,
plus a line break before the title line); «(1-я—г-жа М. Петипа)» → «(г-жа М. Петипа)» (1900-01 SP p035); «• Дочь Фараона»»
→ ««Дочь Фараона»» (1905-06 MSK p007, a worn « printed as a dot); «О. I.» → «О. І. Преображенская» with a line break (1903-04
SP p008, Cyrillic І for the Latin I); «балетъ п. Петипа» → «балетъ и. Петипа» (1906-07 MSK p012: readings «гг.» / «п.»
disagreed, checked by Claude on the crop: an open-topped italic и, the same slip as the sister plate p011).
Tested on a copy (`outputs/rebuild_caption_spots_2026-12-09/`): no re-keying; the statement on 1900-01 SP p035 now has
the role «Кэтти» (was «1-я») for М. Петипа; new work mention «Дочь Фараона» (1905-06 MSK p007), linked; one duplicate
«Сенъ-Леона» mention gone; nothing else changes. Applied: text byte-identical to the copy, DB and mentions promoted
(checksums equal), alignment 24,949 / 0 shift blocks, matcher reproduces, sqlite rebuilt (no table changes size).
Backup `outputs/backups/caption_spots_2026-12-09/`. Not republished (Andy).

## The unread ballet captions (2026-12-10, RG: "pick up the … ballet captions", "Yes, apply them"): APPLIED

`pipeline/build_review_assertions.py`, captions only (body text untouched):
- a bare figure after a name is an ordinal (`Испанка (г-жа Павлова 2)`, `Эсмеральда—г-жа Ѳедорова 2`);
- when both halves look like names (a role word that is also a surname: `Принцъ Дезире—г. Мордкинъ`,
  `Г-нъ Камарго (г. Аистовъ)`), the bracket, else the half with the honorific, is the performer;
- `CAPTION_GROUP`: roles and a bracket of as many people, paired in printed order (`Аполлонъ и Флора (г. Фокинъ и
  г-жа Павлова 2-я)`, `Louis XV et M-me de Pompadour (…)`, the comma form `Рыбакъ и старуха, г. Домашевъ и …`);
  one name and several people = a dance (`La Sérénade (г-жа Павлова 2-я и г. Фокинъ)`); `X съ Y (…)` skipped;
- `CAPTION_PERF_PAREN`: name first, role in the bracket (`Г-жа Вилъ (свита Сильвіи)`, `Г-жа Трефилова (Ману)`, pupils
  included); two or more people joined by «и» = a dance (`… (La Scarpetta)`, `(Pas des rameurs)`);
- `CAPTION_V_ROLI`: «въ роли» with a quoted role or no dash (`въ роли «Любопытства»`, `Леньяни въ роли Раймонды`);
- `CAPTION_COLUMN_ROLES`: a plate printed in columns, names above bracketed roles (1894-95 SP p010 scène bouffe);
- the ballet a caption names governs its statements (`work_source = caption`), the first linked work mention outside
  the statement itself.

Test on a copy (`outputs/rebuild_caption_forms_2026-12-10/`; statements, credits, research rebuilt; mentions unchanged):
review_assertion 2,935 → 2,985 (+50, 47 linked; Георгіевская, Бакеркина, Эрлеръ unresolved ties); review_dance 937 → 947
(+10: La Sérénade, Polonaise, Ballabile, Le rendez-vous des amoureux, Pas de deux, La Scarpetta ×2, Pas des rameurs,
La pêcheur et la perle ×2); 8 existing caption statements gain or correct their ballet (e.g. «Раймонда» 1896-97 SP p014
is the role Раймондъ in «Синяя борода», was the ballet «Раймонда»; «Danse» Рыхлякова 1-я now «Дочь микадо»); 222
existing caption statements relabelled `work_source` block → caption with the same work. No statement or dance lost;
person_link 25,900 / 0 shift. Every new row read against its caption by Claude.

Still not read: brackets with no role (1900-01 SP p033, p036; 1902-03 SP p004, p005: nothing to state);
«Эсмеральда съ матерью (г-жи Другашева и Ѳедорова 2)» (order not printed); «Дочь Фараона—г-жа Карали, исполнявшая эту
роль впослѣдствіи» (the name is not matched to Каралли, Вѣра; and "played it later"); «Г. Миленскій» / «Г-жа Щепкина» in
«Кольцо любви» (феерія; no person matched); 1899-00 SP p039 «… М. Петипа Louis XV …» (no full stop in the text, so the
author's name runs into the roles). Role words linked as people in these captions: «Принцъ» (Принцъ, Борисъ), «Дезире»
(Дезире, Маргарита), «Вилли» (Виль, Елизавета); 30 mentions with these three surfaces corpus-wide, not checked.

Applied 2026-12-10: production matched the state the copy was taken from; backup `outputs/backups/caption_forms_2026-12-10/`
(DB, sqlite, mention CSVs, the builder at HEAD and as applied). Tested DB and `review_assertion.csv` promoted (the other
mention CSVs were identical; md5 22ddeb99); person_link 25,900 / 0 shift; the builder re-run on the backed-up DB reproduces
the promoted statement file byte for byte. Sqlite rebuilt (review_assertion 2,985, review_dance 947, review_dance_performer
3,202); not republished (Andy).

## Role words linked as people (2026-12-21, RG: "Yes, start there", "Yes, apply them"): APPLIED

63 bare-linked mentions of character names or titles unlinked by ruling: «Графъ»/«Графа» (29, were Граффъ),
«Принцъ»/«Принца» (19, were Принцъ Б. В.), «Дезире» (10), «Вилли» (4, were Виль), «Бриліантовъ» (1, were Брилліантова).
Nothing else changes. Details, evidence and the apply record: `docs/eval/role_words_as_people_2026-12-21/README.md`.
Backup `outputs/backups/unlink_role_words_2026-12-21/`. Not republished (Andy).

## Small caption batch (2026-12-21, RG: "start the small caption batch", "Yes, apply them"): APPLIED

Scan-read by Claude:
- 1899-00 SP p. 117 (p039) «Ученики Дюпрэ» plate: line 1 ends «бал. М. Петипа» with NO full stop, line 2 «Louis XV et
  M-me de Pompadour (г. Гердтъ и г-жа Петипа 1-я).» The stored caption had lost the line break; restored (block field
  edit, letters unchanged). The same plate on p. 99 (p015) had «Петипа.Louis»; line break restored there too.
  `build_review_assertions.py`: in a paired caption, an author's name (with initials) opening the first role is dropped
  from it (captions are reflowed onto one line, so the missing full stop ran the name into the role).
- 1905-06 SP p. 133: the print sets «Pierres prècieuses» (grave accent); restored (D047 note). Print slip, in
  docs/eval/genuine_print_typos.md.
- 1902-03 MSK p. 233 cast list: «мать Эсмеральды,— / г-жа Другашева»; the stored text repeated «г-жа Эсмеральды,—»
  across the line break, hiding the statement; removed. «Шантесфлери» → «Шантефлери» as printed.

Effect (tested on `outputs/rebuild_caption_smallbatch_2026-12-21/`, production = tested copy, text byte-identical):
review_assertion 2,985 → 2,988 (Louis XV — Гердтъ, M-me de Pompadour — Петипа 1-я, мать Эсмеральды — Другашева; the
last keeps only «мать Эсмеральды» as its role, the bracket cuts «Гудула, затворница»); review_mention 27,933 → 27,932
(the false role «Эсмеральды»); one credit phrase gains a space; dances unchanged; person_link 25,900 / 0 shift; matcher
and statement builder re-run on production reproduce the promoted files (candidate lists sorted). Backup
`outputs/backups/caption_smallbatch_2026-12-21/` (DB, sqlite, mentions, merged text, builder at HEAD and as applied).
Sqlite rebuilt; not republished (Andy).

«Эсмеральда съ матерью (г-жи Другашева и Ѳедорова 2)», 1902-03 MSK p014: RULED and APPLIED 2026-12-21 (RG: "Record
both, paired from the body cast"): new `docs/eval/review_caption_pairings.csv` (block, role, the caption's person mention,
ruling, evidence), read by the caption reader (grammar `caption-paired-from-cast`; a row that makes no statement stops
the build). +3565 Эсмеральда — Ѳедорова 2-я, Софія Васильевна (body pp. 237, 241); +3566 мать Эсмеральды (Гудула) —
Другашева, Марія Алексѣевна (cast p. 233); both work «Эсмеральда», undated. Nothing else changes; person_link 0 shift;
builder re-run on a copy of production reproduces the statement file; sqlite rebuilt (review_assertion 2,990). Backup
`outputs/backups/caption_pairing_2026-12-21/`. Not republished (Andy).

«Дочь Фараона—г-жа Карали, исполнявшая эту роль впослѣдствіи», 1905-06 MSK p. 211: RULED and APPLIED 2026-12-21 (RG:
"Link Карали to Каралли, no statement"). «Карали» added to `docs/eval/review_person_variants.csv` (→ Каралли); the caption's
«Дочь Фараона — г-жа Карали» excluded in `docs/eval/review_assertion_overrides.csv` (she played the role later: a pupil in
1905-06, in the company from 1 Aug 1906). The variant also links 1912-13 SP p. 141 «балерины Московскаго балета г-жи
Карали» (scan: one л). review_mention 27,932 → 27,934, both → Каралли, Вѣра Алексѣевна; statements, credits, solos
unchanged; person_link 0 shift; matcher and builder re-run on a copy of production reproduce the promoted files; sqlite
rebuilt. Backup `outputs/backups/karali_variant_2026-12-21/`. Not republished (Andy). This closes the small batch.

## Lost line breaks, and the thread closed (2026-12-21, RG: "let's finish out work on the captions", "Yes, apply them"): APPLIED

- 76 printed line breaks in 44 captions that the stored text had lost (one line ran into the next with no whitespace,
  e.g. «бал. Ц. Пуни.Эсмеральда (…)»): placed by aligning each stored caption, character by character with whitespace
  ignored, against the 2026-11-30 blind scan reading, which kept the printed lines; a break is inserted only where the
  reading starts a new line and the stored text has no whitespace. Block field edits, letters unchanged. Spaces the
  readers put beside dashes were left alone (printed spacing there is not certain).
- 1901-02 MSK p. 293: the print opens with a reversed guillemet (kept, a print slip) and closes normally:
  «»Конекъ-Горбунокъ»»; the stored closing «« was a misreading (scan and blind reading agree).
- Effect (tested on `outputs/rebuild_caption_linebreaks_2026-12-21/`, production = tested copy, text byte-identical): no
  table changes size; mentions, statements, dances, solos identical; 6 credit printed phrases no longer run into the next
  line (same people and works); person_link 25,900 / 0 shift; matcher and builder re-run on a copy of production
  reproduce the promoted files. Backup `outputs/backups/caption_linebreaks_2026-12-21/`. Sqlite rebuilt; not republished
  (Andy).
- «Г. Миленскій» / «Г-жа Щепкина» (1892-93 MSK p002, «Кольцо любви», феерія): Малый drama actors (body cast with
  Яблочкина 2-я, Рыжевъ, Ермолова-Кречетова); drama rosters are out of scope, so unlinked is correct. No change.
- «Бардье»: ruled kept as printed 2026-11-30; Ж. Барбье's credit still links. No change.

**Captions thread: CLOSED** except the two rescans (1902-03 MSK p018 «Эсмеральда» plate, 1903-04 MSK p018 / p. 197),
which wait on the books (`docs/yearbook_volume_requests.md`).

## PAUSED 2026-12-21 (RG: "pause caption work here … once we're done with processing all the season reviews, we'll return to finish up work on the captions")

Final check (checked by Claude, query in docs/query_log.md 2026-12-21): all 892 captions now in the review text were read
on the scans; every 1900-01 SP caption from p025 on matches its reading once the 12-10 renumbering (+2) is allowed for;
all 328 «production wrong» verdicts have their letters applied.

### Sections with review text but no captions (nothing to do)

1904-05 SP ballet (no figures); 1907-08 Moscow ballet (one figure, no caption); 1908-09 SP + Moscow ballet; 1910-11 SP
ballet, Moscow ballet, SP opera; 1912-13 SP + Moscow ballet; 1913-14 SP ballet. No review at all in the Yearbook for
1898-99 (truncated issue, no prose).

### Scanned reviews NOT yet processed (captions unchecked; files in pdf/Reviews_Season/)

| season | not in the review text yet |
|---|---|
| 1900-01 | Opera SP |
| 1901-02 | Drama SP, Opera Moscow, Opera SP |
| 1903-04 | Drama SP (p. 65 only), Opera Moscow, Opera SP |
| 1905-06 | Opera Moscow, Opera SP |
| 1908-09 | Opera Moscow, Opera SP, Music SP (autumn 1909) |
| 1909-10 | Ballet Moscow, Ballet SP (both extracted 2026-12-15, not promoted), Opera Moscow, Opera SP, Opera SP (autumn 1910), Music Moscow |
| 1911-12 | Ballet Moscow, Ballet SP (both extracted 2026-12-15, not promoted), Opera Moscow, Opera Moscow (premieres), Opera SP |
| 1912-13 | Opera Moscow, Opera Moscow (novelties), Opera SP |
| 1913-14 | Opera Moscow, Opera SP |

### To do when caption work resumes

1. Read every caption in the newly processed reviews blind on the scans, the same method as 2026-11-30 (READER_INSTRUCTIONS.md),
   and apply letter fixes, lost line breaks and caption readers as before.
2. **Punctuation pass** (never done; the audit corrected letters only): 44 punctuation-only disagreements with the blind
   readings on 38 pages, dash spacing excluded. Known real ones: an extra «)» after the title in 12 captions («(«Раймонда»),
   балетъ … )» where the print has «(«Раймонда», балетъ … )»); «Крозе;» (print «,»), «„Эсмеральда“.» (print «,»), «карт»
   (print «карт.»), «Звѣзды»* (an ink speck, no asterisk), «„Юдиѳь“» quote marks (readers saw «»).
3. Rescans: 1902-03 MSK p018 «Эсмеральда» plate; 1903-04 MSK p018 (p. 197).
