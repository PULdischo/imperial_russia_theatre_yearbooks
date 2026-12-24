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
  b002; 1901-02 MSK ballet p020 b002; 1903-04 MSK ballet p008 b001 («Сказка о рыбакѣ и рыбкѣ», 20 glued lines).
- **Missing spaces in name lists:** 1894-95 MSK ballet p006 b003, b005 («Ячменева 2-я,Крылова 1-я», «ивоспитанницыКрылова»).
- **«5-й»/«5-я» corpus-wide:** a figure 5 in a performer's ordinal where the rosters have no fifth of the name is likely a
  flat-topped 3; not searched beyond Легатъ.

Not corrected. RG has not read these.
