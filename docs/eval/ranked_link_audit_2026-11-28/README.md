# Ranked-link audit: how often is a ranked review-name link wrong? (2026-11-28)

Step 2 of the review/jubilee accuracy plan. 11,230 of the 21,931 person mentions in `research.review_mention` are linked
by a `+ranked` method: several people share the surname and `rank_candidates()` in `pipeline/match_review_mentions.py`
picked the top scorer (ordinal, gender, initials, season, city, ballet-roster tie-break). This measures how often that
pick is wrong. Nothing in production was changed.

## Method

1. **Stratified random sample** (`build_sample.py`, seed 20261128): 120 of 8,624 `honorific-list+ranked`, 60 of 2,499
   `bare+ranked`, 20 of 107 `bare-sentence-initial+ranked`.
2. **Blind worksheets** (`worksheets_1..4.md`): for each mention, the review text around it (line breaks joined), season,
   city, and **every** candidate with their staff-list record (lists, cities, seasons, printed names with ordinals),
   in shuffled order and without the matcher's choice. The key is `answer_key.csv`.
3. **Four blind readers** (Claude subagents, 50 items each) picked the person meant, or NONE / UNSURE, with a reason
   (`readers/answers_*.csv`). They were told to use only the worksheet and, if needed, the scan.
4. **Every non-agreement adjudicated by hand** (Claude, from the worksheet evidence; `verdicts.csv`). Agreements were
   counted right.
5. `score.py` weights each stratum by its population.
6. `corpus_checks.py` runs the two faults found in step 4 over all 11,230 links (`corpus_flags.csv`).

## Result

| Stratum | Sample | Wrong | Rate (95% interval) | Estimated in production |
|---|---|---|---|---|
| `honorific-list+ranked` | 120 | 1 | 0.8% (0.1–4.6%) | ≈70 of 8,624 |
| `bare+ranked` | 60 | 8 (+1 undecidable) | 13.3% (6.9–24.2%) | ≈330 of 2,499 |
| `bare-sentence-initial+ranked` | 20 | 0 | 0% (0–16%: too few to say) | — of 107 |
| **All ranked links** | 200 | 9 | **≈3.6%** (weighted by stratum) | **≈400 of 11,230** |

Intervals are Wilson 95%. The bare-surname interval alone spans roughly 170 to 600 wrong links.

**This is a floor, not a ceiling.** The readers reasoned from the same evidence as the matcher (roster seasons, ordinals,
gender) and agreed with it on 189 of 200. A mistake both would make (say, a namesake who fits every roster test but is
not the person in the scene) is counted as right. The honorific-list rate in particular rests on a single error.

**The bare-surname links are the problem.** A bare surname (no «г.» / «г-жа» in front) is wrong about one time in eight.

## What went wrong: the nine (detail in `verdicts.csv`)

| Item | Print | Linked to | Should be | Cause |
|---|---|---|---|---|
| L068 | Moscow 1904-05 «Иванова 3» | Ираида Даниловна (SP) | Надежда Михайловна, Moscow Иванова 3-я | ordinal after the name ignored; city ignored |
| L120 | Moscow 1900-01 «Симонова 2» | Антонина Александровна (SP) | Антонина Петровна, Moscow Симонова 2-я | same |
| L030 | Moscow 1896-97 pupils, «Токарева 2-я» | Анна (graduating, later 1-я) | Фелисата, the younger pupil | ordinal after the name ignored |
| L090 | Moscow 1897-98 «воспитанницы … Токарева» | Анна (in the company; named earlier in the same list) | Фелисата | pupil status not applied to a bare name |
| L147 | SP 1903-04 «в-ки … Монаховъ» | Александръ (in the company since 1902-03) | another pupil; not in the database | same |
| L100 | SP 1899-00 «…Павлова 1-я; Легатъ 1-й, Легатъ 3-й» | Евгенія Легатъ | Сергѣй (printed Легатъ 3-й 1897-1904) | the «г-жи» list carried past the semicolon into the men |
| L011 | Moscow 1905-06 «Н. Медвѣдева» | Медвѣдевъ Михаилъ, SP musician (male) | not among candidates | wrong city and gender accepted |
| L131 | SP 1912-13 signature «А. ЛЕВИНСОНЪ» | Анна Левинсонъ 1-я, dancer (left 1907-08) | André Levinson, the critic; not in the database | byline read as a performer |
| L192 | «Эсмеральда», бал. Ю. Перро | Перро record with Charles Perrault's Wikidata | Jules Perrot | wrong homonym record |

Also: L093 (pupil Люкомъ 1903-04) is right, but Елена Люкомъ has two person records (graduate 1908-09; artist 1909-12),
so it is a merge candidate. L167 (Moscow 1901-02 «Иванова 1») is undecidable: it is linked to a one-season record
«Иванова», and which Иванова was 1-я that season is unclear among overlapping records.

## Two faults that can be fixed in the matcher, and how many links each touches

1. **The ordinal printed after a bare name is not read.** `rank_candidates()` takes the ordinal from the mention's
   surface, but for bare mentions the surface stops at the surname («Иванова»), so «3» / «2-я» never counts.
   Because the ordinal is what separates same-surname dancers, and city is consulted only alongside it, the pick can
   land on a dancer in the other city.
2. **City counts for too little.** A Moscow review is linked to a St Petersburg dancer even when a Moscow dancer with
   the surname exists.

`corpus_checks.py` flags, over all 11,230 ranked links:
- **A (city):** the linked person never appears on a list in the review's city, while another candidate does. 168 links:
  bare 96, honorific-list 70, sentence-initial 2.
- **B (ordinal):** an ordinal is printed right after the name, the linked person did not carry it that season, and
  another candidate did. 89 links: bare 69, honorific-list 18, sentence-initial 2.
- **185 distinct mentions** (some fail both). On the sample the checks caught 3 of the 9 wrong links and flagged no
  link the audit found right.

Not checkable mechanically yet: the semicolon-carried «г-жи» (L100), pupils linked to company members under a bare name
(L090, L147: the existing pupil guard runs only when the honorific itself is «воспитанница»), bylines read as
performers (L131), and homonym records for creators (L192, which belongs with the creator sweep already in the status
index).

## What this suggests (RG to decide)

- Fix fault 1 in the matcher (read an ordinal printed after a bare surname), re-run on a copy, and diff. The diff, not
  this sample, then shows how many links change. City as a stronger signal (fault 2) after that.
- The 185 flagged links are a ready worklist; the 89 ordinal flags are close to mechanical.
- Extend the pupil guard to names inside a pupils' list («воспитанницы …», «в-ки …»), not only to a name directly after
  the honorific.
- Treat the honorific-list links (77% of ranked links) as broadly sound at this sample size.
- The 1,639 mentions still tied are a separate population and were not sampled here.
