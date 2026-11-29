# Fix: read the ordinal printed after a review name (APPLIED to production 2026-11-28)

Follows the ranked-link audit (`README.md` here, fault 1). Tested on a copy first (below), then **applied 2026-11-28
(RG: "Yes, apply it")**; see "Applied" at the end.

## The change

1. `ordinal_after(text, b)` reads the ordinal printed right after a name in either form: `2-я` / `3-й` (already
   recognised by `ORDINAL`) or a **bare digit**, `Иванова 3,` (new `BARE_ORD`, which never matched before: one digit,
   followed by list punctuation or `и`, so `25 января` and `5 разъ` cannot match).
2. When ranking candidates, that ordinal is passed to `rank_candidates()` as `ord_hint` if the mention's own span has
   none. The span and surface are **not** changed, so every row of `review_mention_links.csv` (keyed by block, surface
   and occurrence) still matches, and mention ids stay the same.
3. Only when the hint supplies the ordinal, the surname's own gender is trusted (`Иванова 5,` is a woman). `-ова` is
   normally ignored because it is also the masculine genitive; next to an ordinal in a list it is a nominative. Without
   this guard the first test run moved «Иванова 5» (Moscow, 4 mentions) to Ивановъ 1-й, Иванъ (once printed «Ивановъ
   5-й» in SP) and «Соколова 2-я» to Соколовъ 2-й, Сергѣй.

**Tried and backed out:** letting a «г-жи» list run on past a bare digit (today it stops there, and later names fall to
the bare pass). It also lengthens later spans («Тихомировъ» → «Тихомировъ 2-й»), and 25 rows of
`review_mention_links.csv` stopped matching. The run refused to continue, as designed. Left for RG: it would mean
re-keying those 25 rulings.

## Tested how

- Baseline: the unchanged matcher, run against a copy of the production DB, reproduces
  `outputs/reviews/mentions/review_mention.csv` exactly (only candidate-list order differs, which affects no pick).
- Fixed run on the same copy, then `build_reviews_duckdb.py` and `build_review_assertions.py` on the copy, compared with
  production table by table.

## Result

**247 person links change; nothing else does.** Mention count (27,530), mention ids, spans, surfaces, work and theater
links, and all 2,691 review statements (performers, works, events) are identical to production. Linked person mentions
20,102 → 20,236. None of the 247 is overridden by a later ruling, so all would reach production.

| Change | Links |
|---|---|
| A tie is now resolved | 146 |
| Moved to a different person | 89 |
| A link falls back to a tie (unlinked) | 12 |

Every row, with context, before / after and the ranker's reason: `ordinal_fix_diff.csv`. Script: `diff_mentions.py`.

**The 89 moves** were read in full, grouped by before → after. Typical: Moscow «Никитинъ 1» / «Никитинъ 2» from
Никитинъ, Михаилъ Осиповичъ (no ordinal) to Никитинъ 1-й Владиміръ / 2-й Анатолій (22); Moscow «Симонова 2» from the SP
dancer Антонина Александровна to Moscow's Симонова 2-я, Антонина Петровна (10); Moscow «Иванова 1 / 2 / 3» from SP
Ираида Даниловна or an unnumbered Вѣра Николаевна to the numbered Moscow Ивановы (32); «Ефимовъ 1» (7). Several move
**from a man to a woman**: «Степановой 3-й» (Степановъ Владиміръ → Степанова 3-я), «Леоновой 2-й» (Леоновъ Сергѣй →
Леонова 2-я), «А. П. Павловой 2-й» in Moscow 1906-07 (Павловъ Александръ → Анна Павлова), «Левенсонъ 2-я» ×2
(Левинсонъ Василій → Ольга). No move goes to the wrong gender (checked by patronymic).

**The 12 that become ties** are mostly wrong links undone: «Домашева 2-я» ×3 had gone to Домашевъ Николай, «Леонтьева
2-я» to Леонтьевъ Леонидъ, «Никитинъ 2-й» (a pupil) to the adult Михаилъ. The cost: three Moscow 1896-97 pupil mentions
«Токарева 2-я», which the audit says are Фелисата, are now ties rather than wrong links to Анна.

**Mechanical check of the 235 new or moved links:** the newly linked person stands on a list in the review's city and
carried the printed ordinal **that season** in 177, in another season in 52 (the ranker falls back to all of a person's
ordinals when none is printed that season). Six are weaker: two «Петрова 2» in SP 1900-01 → Петрова 2-я, Вѣра Ивановна,
and «Ивановъ 5» Moscow 1904-05 → Ивановъ 5-й, Николай Павловичъ (city not on their records), «Пѣшковъ 2-й / 3-й» (records
with no staff-list appearance), «Кузнецова 2-я» Moscow 1896-97 → Кузнецова, Анна Сильвестровна (never printed 2-я).

**Against the audit:**
- `corpus_checks.py` flags resolved: ordinal 86 of 89; city 74 of 168. The other 94 city flags have no ordinal printed,
  so they need fault 2 (city weight), which is untouched.
- The audit's wrong links: L068 «Иванова 3» and L120 «Симонова 2» now right; L030 «Токарева 2-я» wrong → tie; L167
  «Иванова 1» (undecidable) → Иванова 1-я, Александра Адріановна; the other six (L011, L090, L100, L131, L147, L192)
  are the other faults and do not change.
- Rough effect: of the ≈400 wrong ranked links estimated, this removes something like 90-100 (the moves, plus the
  wrong links undone into ties) and adds 146 links that were ties.

## To apply (RG's go-ahead needed)

Take a backup, then `docs/eval/rebuild_after_person_merge.sh`'s last four steps on production (`match_review_mentions.py`
→ `build_reviews_duckdb.py` → `build_review_assertions.py` → `check_person_link_alignment.py`), compare the result with
this copy (expect exactly the 247), then rebuild the sqlite export. Other review tables built from the mentions
(dances, credits) were not re-run here and should be compared on the same pass.

## Applied (2026-11-28)

Chain `outputs/rebuild_ordinal_2026-11-28/chain.sh` on a fresh copy of production: `match_review_mentions.py` →
`build_reviews_duckdb.py` → `build_review_assertions.py` → `build_review_credits.py` → `build_research_model.py` →
`check_person_link_alignment.py` (0 shift blocks, 24,949 links). Every table in every schema compared with production
(`outputs/rebuild_ordinal_2026-11-28/diff.py`): 3 of 73 differ, all accounted for.

- `research.review_mention` 372 rows: the 247 person changes; 18 links keep their person but go from medium to low
  confidence (the print gives an ordinal that person does not carry, the matcher's existing `ordinal-absent` rule); 107
  differ only in the order of `candidate_ids`.
- `entities.review_mention` 404 rows: the same, plus the ranker's reason text.
- `research.review_dance_performer` 31 rows: 23 performer links follow the mention changes (e.g. «Ѳедорова 3» ×4 now
  Ѳедорова 3-я, Ольга; «Иванова 3» ×3 from Ираида to Надежда; one «Токарева» back to a tie); 8 method/candidate-count only.
- Review statements, credits, persons, events and everything else: identical.

Production checksum matched the one taken before the copy, then backed up to
`outputs/backups/review_ordinal_fix_2026-11-28/` (DB, `research_dataset.sqlite`, `outputs/reviews/mentions/*.csv`);
the tested copy and its mention CSVs promoted; `research_dataset.sqlite` rebuilt (35 tables; differs from the previous
local build in the same three tables plus one `person_appearance` row, Герберъ 1900-01, the morning's Musicians nesting
fix that the previous build predated). Person mentions linked: 20,102 → 20,236. Not republished (Andy).
