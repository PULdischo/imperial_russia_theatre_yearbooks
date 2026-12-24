# Doubled spans in the review text (RG 2026-12-24 "Search the doubles")

The 2026-11-30 sweep (`docs/eval/repeated_spans_2026-11-30/`) took only runs of three or more copies; doubles were left
because a word printed twice can be genuine. Two doubles turned up as side finds of the act/scene marker count
(«проч.7) проч.7)», «академикомъ … академикомъ»), so this sweep searches all of them.

## Search (`find_doubles.py` → `candidates.csv`)

A span of 1-15 words stored twice in a row (words compared without case or punctuation, at least 4 letters), in every
block of production's `outputs/reviews/merged_full/review_block.csv` (production 2c16db13): **72 candidates on 60 pages**
(56 of one word, 15 of two, 1 of three); none in captions.

## Sorting (`build_worksheets.py` → `triage.csv`)

- **21 genuine by form, not read:** a role then its title («въ роли Ромео / («Ромео и Джульетта»…» ×10), numbered
  names in a row («Смирнова 1-я, Смирнова 2-я» ×10), a word split across lines («Сте-|пановъ, Пановъ»).
- **10 in four verse quotations** (1894-95 MSK opera p009 b003, b007; SP opera p010 b003, p015 b002): read whole.
- **41 read blind:** three Claude helpers, the stored stretch masked (`worksheet_1..3.md` → `answers_1..3.csv`; 40 high
  confidence, 1 medium).

## Result (`readings.csv`; every slip checked by Claude on the crops)

**28 genuine: printed twice** («скорѣе, скорѣе», «труппѣ, труппѣ», «Эсмеральда. Эсмеральда», «А. Ф. Бекефи.⏎А. Ф.
Бекефи», «и проч., и проч.» …).

**13 slips, printed once.** Mostly a word hyphenated at a line end that our text joined and then repeated:

| # | Page | Print | Stored |
|---|---|---|---|
| D005 | 1892-93 SP opera p006 | «отвер-⏎гла!»—восклицаетъ» | «отвергла!»—восклицаетъ⏎отвергла!»—восклицаетъ» |
| D011 | 1893-94 SP ballet p014 | «сосѣдка—воспитан-⏎ница» | «сосѣдка—воспитанница⏎сосѣдка—воспитанница» |
| D017 | 1893-94 SP opera p034 | «„Подвязки» —⏎лицо» | ««Подвязки»— «Подвязки»—» |
| D019 | 1894-95 SP ballet p000 | «сезона 1894 — 1895 гг.» | «1894—1895» three times |
| D025 | 1894-95 SP opera p006 | «писаря»» (top of p. 172) | «писаря» писаря»» |
| D049 | 1901-02 MSK ballet p000 | «Глок-⏎кера!» | «Глоккера!⏎Глоккера!» |
| D050 | 1901-02 MSK ballet p000 | «пера“.—„Да» | twice |
| D052 | 1901-02 SP ballet p027 | «кинжала-⏎ми—г-жа» | «кинжалами—г-жа⏎кинжалами—г-жа» |
| D055 | 1902-03 MSK opera p015 | «(Сквозникъ-⏎Дмухановскій)» | twice |
| D056 | 1902-03 MSK opera p015 | «(пост. г. Гор-⏎скимъ)» | twice |
| D057 | 1902-03 MSK opera p015 | «(пост. г. Гор-⏎скимъ)—г-жа» | twice |
| D063 | 1903-04 SP ballet p002 | «Ураковой (фея)» | twice |
| D064 | 1903-04 SP ballet p002 | «Виль (бабочка),» | twice |

D019 is a triple the 2026-11-30 sweep missed (its tokens differ only in the dash).

**Four verse quotations**, all 1894-95 opera: each printed line's first word is glued to the end of the line before and
repeated at the start of its own line («Всегда безъ подозрѣнійБудемъ⏎подозрѣнійБудемъ мы дружно жить,Мы⏎…»). The print
has four or eight plain lines (readings in `readings.csv`). SP p010 also has «мукою» for printed «мукой».

## Side finds (read on the scan, checked by Claude)

**CORRECTED 2026-12-24 (RG "then fix these"):** `draft_side_fixes.py` → 9 text rules + the «Глоккера…нѣтъ» unlinked-reason
row re-keyed; promoted from a clean worktree, production 2c16db13 → 0cc2622d (= tested copy; backup
`outputs/backups/review_doubles_side_2026-12-24`; alignment 0 shift). Effect: the five «Легатъ 3-й» now link to Легатъ,
Сергѣй Густавовичъ; cast statements +3 (сильфъ, Тритонъ — Легатъ 3-й; Ледъ — Вилль), three re-read with the right
performer.

- **«Легатъ 5-й» ×5, 1900-01 SP** (p021 b002, b005; p030 b006; p031 b006, b007): every one prints **«Легатъ 3-й»**
  (flat-topped old-style 3, compared with the page's own 3 and 5 in sequence; crops `doubles_crops/legat/`). Production
  holds them as «Легатъ 5-й», no such dancer, so they are unlinked or wrongly ranked; the same misreading was corrected
  in 1899-00 SP p016 and 1900-01 SP p002 (`review_text_corrections.csv`).
- ъ read as ь: «нѣть» → «нѣтъ», «говорить» → «говоритъ» (1901-02 MSK p000), «Пожарь, пожарь» → «Пожаръ, пожаръ»
  (1902-03 SP opera p006), «Ледь» → «Ледъ» (1906-07 SP p006).

## Leads, not chased

- **Verse with its line breaks lost** (glued, nothing doubled): 1894-95 SP opera p008 b002, p011 b003; MSK opera p017
  b002; 1901-02 MSK ballet p020 b002; 1903-04 MSK ballet p008 b001 («Сказка о рыбакѣ и рыбкѣ», 36 printed lines on the scan). **CORRECTED 2026-12-24**, production 030924b6 (`../verse_line_breaks_2026-12-24/README.md`).
- **Missing spaces in name lists:** 1894-95 MSK ballet p006 b003, b005 («Ячменева 2-я,Крылова 1-я», «ивоспитанницыКрылова»).
- **«5-й»/«5-я» corpus-wide:** a figure 5 in a performer's ordinal where the rosters have no fifth of the name is likely a
  flat-topped 3; not searched beyond Легатъ.

Not corrected. RG has not read these.

## Corrections of the doubles (RG 2026-12-24 "Yes, draft them", then "Yes, apply them") — APPLIED 2026-12-24

Re-tested on a copy of f5c9a14f (after the six-slips promotion, 94e5cff) with the same eight table differences, then
promoted from a clean worktree at dec27c8: production f5c9a14f → b4fb0fdf, identical to the tested copy; backup
`outputs/backups/review_doubles_2026-12-24`; alignment 0 shift.

`draft_fixes.py` writes three files; each rule matches once on its page and does not survive its own replace.

- **12 text rules** (`proposed_text_corrections.csv`) for the 13 slips (D063 and D064 are one rule): each double collapses
  to the printed form. Where the print breaks the word at a line end, the hyphen and line break are restored as printed
  («кинжала-⏎ми», «Гор-⏎скимъ», «Глок-⏎кера!», «воспитан-⏎ница», «отвер-⏎гла!», «(Сквозникъ-⏎Дмухановскій)»), as
  elsewhere in the stored text; «Ураковой (фея)», «Виль (бабочка)» get the printed space.
- **4 verse field edits** (`proposed_field_edits.csv`): the printed lines replace the glued ones; the script checks that
  the new text carries exactly the stored letters once the repeated line-start words are dropped.
- **2 unlinked-reason rows** (`proposed_reason_edits.csv`): «Да пера» removed (a quote made by the D050 repetition); the
  «На вершину Глоккера!…» quote re-keyed to its surface without the repeated «Глоккера!».

**Test** (scratch worktree at d98aa09 + the draft, copy of production 0cc2622d, `outputs/rebuild_misreads_2026-12-23/doubles/`):
12 replacements + 4 field edits, no mismatch; alignment 0 shift. Against production, ids and offsets left out:
raw.review_block and review_passage 13 rows (the texts); review_mention −3 (the repeated «Ураковой», «Виль», the
«Да пера» quote) and the «Глоккера» quote re-keyed; review_assertion 1 re-read: «сосѣдка — воспитанница Фонарева»
(was «воспитанница сосѣдка»); **review_dance +1: «Танецъ съ кинжалами» — Преображенская, Бекефи** (1901-02 SP f. 193,
hidden by the double). The «Горскимъ», «Глоккера» and «Дмухановскій» words still read whole (hyphen joins). Nothing else changes.
