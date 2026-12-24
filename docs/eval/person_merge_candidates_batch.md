# Person merge candidates -- batch for the end (RG's decision, 2026-10-03)

RG: gather merge possibilities into ONE batch to be decided at the end, rather than merging as they turn up. Add candidates here (person prefixes, the evidence, the recommendation), do not apply them until RG says so.
Splits of wrongly merged homonyms are different: those fix a factual error and were applied when found (issue #132: Васильевъ, Кунъ 2-й).

| Candidate | person_ids (prefix) | Evidence | Recommendation |
|---|---|---|---|
| Зандинъ Михаилъ (ProductionTeam) | a9d821 (Ивановичъ, 1906-07/1907-08, Помощникъ декораторовъ, "съ 1 мая 1907") + 831b71 (Павловичъ, 1908-09/1909-10, Исп. об. главнаго Декоратора, "съ 1 мая 1887" [typo] / "съ 1 мая 1907") | same first name, same 1 May 1907 start date in 3 of 4 volumes, promotion path, no season overlap; only the patronymic differs in print (all four read at 4-5x, 2026-10-03) | merge |
| Лебедевъ Иванъ (ProductionTeam) | 1dd355 (Васильевичъ, 1907-08, "съ 3 іюня 1889") + ea76e8 (Афанасьевичъ, 1908-09 "съ 1 іюня 1899" [typo], 1909-10 "съ 3 іюня 1889") | identical start date 3 іюня 1889 and the same Маріинскій Бутафоръ post, no season overlap; patronymic differs in print | merge |
| Петипа, Маріусъ Ивановичъ (BalletArtists/TheaterSchoolStaff) | e04344 (1890-91..1907-08) + 0f4adf (1908-09..1909-10) | identical name and patronymic, consecutive seasons; found while linking ballet-list creators (issue #133, which links to e04344) | merge |
| Чекетти, Энрико / Генрихъ Цезаревичъ | 09350c (Энрико, TheaterSchoolStaff "Танцы", 1893-94..1900-01) + bfe3f9 (Генрихъ, BalletArtists, 1890-91..1902-03) | same patronymic; Генрихъ is the usual Russian rendering of Enrico; one man in two lists (company + school), so the seasons overlap; found during issue #133 (which links to 09350c) | merge (RG to confirm Генрихъ = Энрико) |

| Петипа Маріусъ Ивановичъ (TheaterSchoolStaff + ...) | two live person_ids with the same canonical name | surfaced when the 28 missing 1892-93 p001 rows were seeded (ambiguous, left unseeded); same name, same post (dancing teacher) | check and merge |
| Ширяевъ Александръ Викторовичъ | three live person_ids with the same canonical name | surfaced at the same step; a dancing teacher printed in two lists per season (Танцы / Репетиторъ танцевъ); likely one man | check and merge |
| Голяховскій Петръ (TheaterSchoolStaff 1904-05) | patronymic Власьевичъ (p001 no. 10) vs Васильевичъ (p002 no. 1) | print variant or two men; not merged | check |

Not candidates (checked, already one person): Бардюкъ/Бордюгъ Николай Кирилловичъ (d8f03d), Каменскій/Неменскій Исаакъ Осиповичъ (1efe21).

## Decisions (review session 2026-10-05, one candidate at a time; all seven decided and APPLIED 2026-10-05, see the end of this file)

| # | Candidate | RG's decision | Open note |
|---|---|---|---|
| 1 | Зандинъ Михаилъ (a9d821 + 831b71) | **MERGE** | RG: note for later investigation -- which patronymic is right (Ивановичъ 1906-08 vs Павловичъ 1908-10)? Decide the canonical patronymic when applying; both spellings stay verbatim in raw. |
| 2 | Лебедевъ Иванъ (PT 1907-08 Васильевичъ + ea76e8 Афанасьевичъ) | **MERGE the two ProductionTeam rows**, after splitting person 1dd355 into three men (done 2026-10-05, see below) | RG: note the patronymic issue for later (Васильевичъ vs Афанасьевичъ on identical post and start date 3 іюня 1889). |

**Split applied 2026-10-05 (factual fix, not a merge; backup outputs/full_run_pre_promote_backup_2026-10-05_split_lebedev):** person 1dd355 "Лебедевъ, Иванъ Константиновичъ" had absorbed, through a chain of confirmed `family_name_variant` merges flagged `unique_name_in_corpus` (the log still shows them), three different men: the Moscow flautist Иванъ Григорьевичъ (MSK Musicians 1890-91..1896-97, "съ 26 сентября 1885", left 1 апрѣля 1897; 10 entries incl. the "см. оперный оркестръ" ballet-orchestra lines) -> new person 7ca78604; the ProductionTeam Бутафоръ Иванъ Васильевичъ (1907-08, "съ 3 іюня 1889") -> new person 1134bfb0 (to be merged into ea76e8 with the batch); the Petersburg clarinetist Иванъ Константиновичъ (SP Musicians 1890-91..1900-01, "съ 1 сентября 1868", left 1 сентября 1900; 11 entries) stays on 1dd355. Live persons 3255 -> 3257, tombstones 2313 unchanged, orphans 0, shift blocks 0.
**Follow-up this exposed (not done):** the same chain-merge pattern (name-variant merges marked `unique_name_in_corpus` joining men with different printed patronymics, overlapping seasons or different cities) may have wrongly merged other homonyms. A patronymic-conflict count over live persons gives 245 hits, but most are spelling variants/glued fields; real-looking ones to check first: Исаенко Григорій Григорьевичъ (0825c5: Васильевичъ/Григорьевичъ), Петровъ Иванъ Степановичъ (527973: Степановичъ/Ивановичъ), Алексѣевъ Александръ (49b93c). A proper sweep needs patronymic normalisation (ѳ/ф, і/и, glued first-name+patronymic) first.
| 3+5 | Петипа Маріусъ Ивановичъ (e04344 + 0f4adf + 6310e8) | **MERGE all three** into e04344 | -- |
| 4 | Чекетти Энрико/Генрихъ Цезаревичъ (09350c + bfe3f9) | **MERGE**, display name **Энрико** | display override lives in build_research_model.py (RESEARCH_PERSON_DISPLAY_OVERRIDES); entities.person keeps the majority form Генрихъ |
| 6 | Ширяевъ Александръ (0c0f54 -> 6b54e5) | **MERGE**, record the print variant | the batch's "three persons" had already been reduced to two by the stage-1 merges; the 1890-91 school row genuinely prints Васильевичъ |
| 7 | Голяховскій Петръ (dd0ff7 -> 7fd62c) | **MERGE** | Васильевичъ printed 1901-06 (verified in the 1903-04 blind sample); 1890-93 volumes print the surname "Галяховскій" |

## Applied 2026-10-05

`docs/eval/person_merge_batch_apply_2026-10-05.py` (issue #125/#131 mechanism: tombstone + person_merge_log `confirmed_manual` + repoint + refresh canonical). Backup `outputs/full_run_pre_promote_backup_2026-10-05_merge_batch`. 7 persons absorbed (live 3257 -> 3250, tombstones 2313 -> 2320), survivors: 831b71 (Зандинъ), ea76e8 (Лебедевъ), e04344 (Петипа, keeps the Wikidata link and 142 production-credit links), 09350c (Чекетти), 6b54e5 (Ширяевъ, keeps its Wikidata link), 7fd62c (Голяховскій). Survived a full rebuild (merges persist as tombstones). Orphans 0, shift blocks 0, receipts identical.

## Open notes for later investigation (RG)

- **Зандинъ Михаилъ: Ивановичъ (1906-08) vs Павловичъ (1908-10)** and **Лебедевъ Иванъ: Васильевичъ (1907-08) vs Афанасьевичъ (1908-10)**: decide which patronymic is right. Until then the person's display patronymic is a tie of the printed forms and may flip between rebuilds (Зандинъ showed Павловичъ in the dry run, Ивановичъ after the rebuild; Лебедевъ shows Афанасьевичъ). Raw keeps both printings verbatim.
- **Chain-merge sweep**: person 1dd355 had absorbed three different men through `family_name_variant` merges flagged `unique_name_in_corpus` (see the 2026-10-05 query_log entries and issue #134's follow-up). Other homonyms may have been joined the same way; a sweep needs patronymic normalisation first. Real-looking suspects: Исаенко Григорій Григорьевичъ (0825c5: Васильевичъ/Григорьевичъ), Петровъ Иванъ Степановичъ (527973: Степановичъ/Ивановичъ), Алексѣевъ Александръ (49b93c).

## 2026-10-10 -- two ь/ъ pairs merged (issue #151, RG asked for them explicitly)

Оголейтъ/Оголейть Марія Германовна (9455596b -> 383eea63) and Галатъ/Галать Надежда (4f799a33 -> 35f5810e): scan-read, same name and the same service start; `docs/eval/title_check_2026-10-10/apply_person_merges.py`. Not part of the 2026-10-05 batch.

## Ordinal-shift queue: 42 pending `ordinal_shift` pairs (review session 2026-10-12; APPLIED 2026-10-12, see the end of this file)

Source: `entities.person_candidate`, `match_reason='ordinal_shift'`, `status='pending'` (commit 4ef0c01). Evidence and scan readings are in `docs/query_log.md` under 2026-10-12. 

| Pairs | RG's decision | Note |
|---|---|---|
| Иванова 4-я, Надежда (8bb688) with Надежда Михайловна (3a64bd) and with Надежда Сергѣевна (495eba) | **SPLIT 8bb688, then merge each half** (confirmed 2026-10-12) | 1901-02 entry is printed «Иванова 4-я, Надежда Михайловна (съ 1 сентября 1900 г.)» (scan, full zoom; raw dropped the patronymic) -> 3a64bd. 1907-08 entry (Сергѣевна, съ 1 августа 1907) -> 495eba; that row not re-read on the scan. |
| Graduate Ивановъ, Александръ (38a3db) with Александръ Николаевичъ (05efa7) and with Александръ Гавриловичъ (95b2cd) | **SPLIT 38a3db, then merge each half; Николаевичъ and Гавриловичъ are TWO MEN** (RG, 2026-10-12) | 1896 graduate -> 05efa7 (съ 1 мая 1896). 1906 graduate -> 95b2cd (съ 1 іюня 1906), who is absent from the 1906-07 and 1907-08 lists and takes the «4-й» slot in 1908-09, the year after Николаевичъ's last entry («26. Ивановъ 4-й, Александръ Николаевичъ (съ 1 мая 1896 г.)», 1907-08, scan). |
| The 30 plain graduate-to-company pairs (query_log 2026-10-12, section 1 of the review) | **MERGE all 30** (RG, 2026-10-12) | Эрлеръ Алексѣй merged with a note on his missing 1907-08 season: uncertain_person_identities.md #25. Барановичъ's same-volume double listing is explained (the 1909-10 volume lists the whole 1910 class in both). |
| Тихомировъ Василій (2 pairs: graduate 75d4f2 with 690831 and with 974a69) | **MERGE, all five records into one man** (RG, 2026-10-12), discrepancy noted | Also joins 58c4eb (Ивановичъ, 1893-94..1899-00) and 6d97a1 (Дмитріевичъ), which are outside the queue. Patronymic discrepancy written up in uncertain_person_identities.md #26. |

| Сергѣевъ Николай (graduate 5a9a14 with «1-й, Георгіевичъ» 53235d) | **MERGE with notes** (RG, 2026-10-12), all three records | Also joins 154c0f (Григорьевичъ), outside the queue. No second Сергѣевъ Николай in the corpus. uncertain_person_identities.md #27. |

| Павлова, Анна Матвѣевна (18b3fd) with «Павлова 2-я, Анна» (43c8c6, Moscow 1907-08) | **MERGE** (RG, 2026-10-12) | Moscow row reads «71. Павлова 2-я, Анна Матвѣевна (съ 1 іюня 1899 г.)», 1 ballet, 1 appearance (full zoom). Raw has «2-я» in first_name and no patronymic. |

| Graduate Ивановъ, Иванъ (7a10e6) with Ивановъ 5-й, Иванъ Николаевичъ (7dd0bc) | **MERGE** (RG, 2026-10-12) | Same start date 1 June 1899; in the artists' list from 1899-00. |

| «Ивановъ 1-й, Иванъ Григорьевичъ» 1908-09 (3aa7d7), queued against graduate 7a10e6 | **MERGE into Иванъ Николаевичъ (7dd0bc)** (RG, 2026-10-12) | The row's start date is his. The 1906-07 row with the 1886 date STAYS with Григорьевичъ (d5f838), as printed: uncertain_person_identities.md #28. |

| Чіарлоне 1-я, Виргинія (4e6cf9, Moscow 1890-96) with Чіарлоне, Виргинія Михайловна (974ba5, SP 1896-1905) | **MERGE** (RG, 2026-10-12) | Her 1895-96 Moscow row states the transfer: «Съ 1 іюня 1896 года переведена въ С.-Петербургскій оркестръ оперы и балета». Harp, съ 1 апрѣля 1886 г. throughout. |

All 42 queued pairs are now decided.

### Outside-queue records, scan-checked 2026-10-12 at RG's request -- **MERGE all seven** (RG, 2026-10-12: "these seem very clear"); applied 2026-10-12

| Record | Joins | What the scan prints | Extraction problem found |
|---|---|---|---|
| Бакинъ, Александръ Всеволодовичъ (0c2699, MSK 1908-09) | Бакинъ 3-й (021b0d) + graduate 97676f | «2. Бакинъ 2-й, Александръ Всеволодовичъ (съ 1895 г.). Оставилъ службу 10 ноября 1908 г.» (full zoom) | ordinals «1-й»/«2-й» dropped on both Бакинъ rows; the departure date is not in the data; the print gives the year only |
| Гончаровъ 2-й, Леонидъ Ивановичъ (ba3854, SP 1910-11) | Гончаровъ 2-й (2c7d73) + graduate b75eaf | «15. Гончаровъ 2-й, Леонидъ Ивановичъ (съ 1 іюня 1900 г.)» (full zoom). The print itself says 1900; the row below is Григорьевъ, съ 1 іюня 1900 г. | none; a print error, candidate for genuine_print_typos.md |
| Панова, Елизавета Евгеньевна (8fb4d1, MSK 1897-99) | Панова 4-я (088e87) + graduate 2a7cdf | 1896-97 «83. Панова 4-я, Елизавета Евгеньевна» (full zoom); 1897-98 «81. Панова 4-я, Елизавета Евгеньевна (съ 1 сентября 1896 г.)» (reduced size) | 1896-97 patronymic extracted as Евгеніевна; 1897-98 ordinal dropped |
| Федорова, Екатерина «Никитовна» (71546a, MSK 1904-05) | Ѳедорова 1-я, Екатерина Никифоровна (1d7a9b) + graduate f3629e | «94. Федорова 1-я, Екатерина Никифоровна (съ 1 сентября 1898 г.)» (full zoom; Ф, not Ѳ, in this volume) | patronymic misread as Никитовна, ordinal dropped; other rows of 1d7a9b carry Latin letters in the patronymic («Никifoровна») |
| Graduate Ильина, Елена (380540, 1893-94) | Ильина, Елена Ивановна (3a0568) | Graduates «3) Ильина, Елена», class assigned to the SP troupe съ 1-го іюня 1894; 1894-95 «40. Ильина 3-я, Елена Ивановна (съ 1 іюня 1894 г.)» (both reduced size) | 3a0568 carries no ordinal although the print has «3-я» |
| Graduate Иванова, Надежда (924313, Moscow 1899-00) | Иванова, Надежда Михайловна (3a64bd) | Graduates «5) Иванова, Надежда», Moscow school, spring 1900 (reduced size; the line stating the class's start date is not on this image). She is the only Иванова Надежда with a 1 Sept 1900 start. | no start date on the graduate row |
| Мартьяновъ, Александръ Александровичъ (222cec, SP 1893-94..1910-11, displayed as «Мартыновъ») | Мартьяновъ 2-й (e452c2) + graduate 94b516 | «Мартьяновъ» in every volume checked: 1893-94, 1894-95, 1903-04, 1908-09, 1909-10 at full zoom; 1898-99, 1900-01, 1902-03, 1904-05 (both rows), 1905-06, 1906-07, 1907-08 at reduced size (enough to rule out «Мартыновъ», not to tell ь from ъ) | surname extracted as Мартыновъ (7 rows), Мартъяновъ (5), Мартяновъ (1); the person's display name is the misread form |

Not chased (logged per the stay-on-goal rule): the raw-tier fixes in the last column; 1904-05 SP p008 prints «(Онъ же помощникъ режиссера балетной труппы съ 30 января 1904 г.)» on Мартьяновъ's artist row.

### Чіарлоне, Джанина / Джаннина (outside the queue; scan-checked 2026-10-12) -- **MERGE** (RG, 2026-10-12)

Two records: b7652f (Джанина: Moscow 1890-91..1894-95 and 1899-00..1905-06) and 671bc6 (Джаннина: Moscow 1895-96..1898-99). Harp, «съ 1 апрѣля 1886 г.» in every row, no season in both. Full-zoom readings: 1894-95 «104. Чіарлоне 2-я, Джанина»; 1895-96 «105. Чіарлоне 2-я, Джаннина»; 1896-97 «106. Чіарлоне, Джаннина»; 1897-98 «104. Чіарлоне, Джаннина»; 1898-99 «107. Чіарлоне, Джаннина»; 1899-00 «103. Чіарлоне, Джанина». The print itself alternates; the extraction is right. Recommendation: merge.

The same crop confirms Виргинія's transfer note on the scan (1895-96, no. 104): «Съ 1 іюня 1896 года переведена въ С.-Петербургскій оркестръ оперы и балета.»

## Applied 2026-10-12 (ordinal-shift review)

`docs/eval/person_merge_ordinal_shift_apply_2026-10-12.py` (dry run on a copy first, then `--write`). Backup `outputs/full_run/imperial_theaters.pre_ordinalshift_review_2026-10-12.duckdb`.

- 2 splits (one entry moved each: `balletartists_1907-08_MSK_p002__e015` 8bb688 -> 495eba; `graduates_1905-06_p000__e013` 38a3db -> 95b2cd), then 51 records absorbed into 41 survivors. Live persons 3116 -> 3065; research.person 3214 -> 3163.
- Queue: 42 pending `ordinal_shift` pairs -> 0 (40 `confirmed_manual`, 2 `rejected` as pairs: the other half of each split record). 5 `family_name_variant` pairs are still pending; they were not part of this review.
- Checks: 0 orphan links, 0 shift blocks, no survivor with two rows in one season + city + section; receipts total and event count identical to the backup; a full `build_entities.py` rebuild reproduces the same links (tested on the copy: 0 link differences; two display names flip on an ordinal tie, Эрлеръ Алексѣй and Панова Елизавета).
- Wikidata: no QID lost. Linked persons 177 -> 175 because three Тихомировъ records carried the same QID. Anna Pavlova's QID (Q151874) sat on the stray Moscow 1907-08 record and now reaches her main record through the merge.
- Rebuilt on production afterwards: `build_entities.py`, `build_research_model.py`, `match_review_mentions.py`, `build_reviews_duckdb.py`, `build_review_assertions.py`. NOT rebuilt: `research_dataset.sqlite` (build_datasette) and nothing published.
- **Side effect, not fixed:** review mentions resolved to one entity 20,723 -> 20,651 (86 lost, 14 gained, 9 followed a merge). Causes: a merged dancer now "covers" his or her graduating year, and carries ordinals from other seasons, so some bare surnames tie (Сергѣевъ 33, Николаева 11, Тихомировъ 7); 27 «Федорова» mentions in Moscow 1904-05 had been resolving to the mis-extracted ordinal-less record 71546a, which no longer exists. Two matcher changes were tried (ignore the Graduates year for season cover; treat a season listed without an ordinal as "no ordinal") and made resolution worse on production itself (20,468), so they were reverted.
- Raw tier, DONE 2026-10-12 (RG: fix these): `docs/eval/raw_fix_ordinal_shift_rows_2026-10-12.py`, 33 entries on 31 pages, every row read at full zoom; field edits only, so no entry id moved. Мартьяновъ's surname on 13 rows; Ѳедорова Екатерина's patronymic and ordinal on 11 rows (incl. the Latin-letter «Никifoровна»; her 1898-99 row is printed «2-я»); Панова 4-я on 3 rows; Бакинъ 1-й / 2-й and Александръ's «Оставилъ службу 10 ноября 1908 г.»; the three rows with the ordinal in first_name (Павлова 1-я and 2-я, Moscow 1907-08; Иванова 4-я, Moscow 1901-02); «Тихоміровъ 1-й» 1899-00. Rebuilt with `rebuild_after_raw_edit.sh`; backup `outputs/full_run_pre_promote_backup_2026-10-12_ordinalshift_rawfix/`. Diff against the backup: 33 person_entry rows and 1 service row differ, 0 link differences, receipts identical, 0 shift blocks.
- Wikidata, DONE: Сергѣевъ, Николай Григорьевичъ -> Q1762062 (`docs/eval/wikidata_decision_sergeev_2026-10-12.csv`, applied with `apply_wikidata_decisions.py`). Linked persons 175 -> 176.
- **Review-matcher follow-ups, DONE 2026-10-12 (RG: yes to both):**
  - `match_review_mentions.py` now uses the review's CITY, as a tie-break only: among candidates nothing else separates, the one standing in that city's lists that season (or, with an ordinal, the one bearer of it in that city). Two guards after a first try picked wrongly: in a ballet review the pick must be on the ballet roster (a bare «Степановъ» had gone to an orchestra player), and never across gender («Никитина» had gone to Никитинъ). Measured on production: 700 mentions gained, 0 lost, 0 repointed; resolved 20,598 -> 21,298.
  - The nine Мартыновъ-type review spellings, read at full zoom: eight are transcription misreads of «Мартьяновъ» (two broken across lines as «Мартья-/новъ») and are corrected through `docs/eval/review_text_corrections.csv`; one, `review_1901-02_SP_ballet_p039`, really prints «Мартыновъ» and is recorded as a print variant in `docs/eval/review_person_variants.csv`. All nine resolve to him again.
  - Final: 27,333 mentions, 21,307 resolved to one entity (78.0%); 17,093 person mentions join research.person (16,437 after the merges).
  - Seen, not done: the Petersburg lists of 1909-11 carry ordinal-less guest rows («Гельцеръ», «Балашова») that are separate person records from the Moscow dancers they evidently are; a bare «Павлова» in Petersburg still ties between Анна Матвѣевна and Варвара Павловна, which is a real ambiguity.

## The five pending `family_name_variant` pairs (looked at 2026-10-12)

None is an extraction error: each spelling is what the print has (scan readings in docs/query_log.md and the session summary).

| Pair | Status |
|---|---|
| Девильеръ / Давильеръ, Екатерина Львовна (1272e3 + c82bb1) | **MERGED** (RG, 2026-10-12), survivor 1272e3; note in uncertain_person_identities.md #29. Live persons 3065 -> 3064. Backup `outputs/full_run/imperial_theaters.pre_devilier_merge_2026-10-12.duckdb`. |
| Воронцовъ, Владиміръ (Moscow artist, съ 1 сентября 1891) / Боронцовъ, Владиміръ (SP graduate 1911) | **PARKED** (RG, 2026-10-12) until the 1911-12 scans arrive; the pair stays pending. Two different men either way: uncertain_person_identities.md #30. |
| Раманова, Марія (SP graduate 1903) / Бажанова, Марія (Moscow graduate 1911) | **REJECTED** (RG, 2026-10-12: "definitely different people"). Раманова herself **MERGED** into Романова, Марія Федоровна (0f0d0d -> 2b7b59, which keeps Wikidata Q4397230), `docs/eval/person_merge_romanova_2026-10-12.py`; no other candidate (the class of 14 matches the fourteen «съ 1 іюня 1903 г.» entries of 1903-04 one for one; no other Р-манова Марія in the corpus). Live persons 3062 -> 3061. Бажанова waits for the 1911-12 volume. Backup `outputs/full_run/imperial_theaters.pre_romanova_merge_2026-10-12.duckdb`. |
| Фонъ-Бооль / Фонъ Бооль, Николай Константиновичъ (2 pairs, 3 records: 420cb6, 054608, aa74c2) | **MERGED** (RG, 2026-10-12: "obviously keep both [dates], but it's the same person"), survivor 420cb6, `docs/eval/person_merge_fon_bool_2026-10-12.py`. Live persons 3064 -> 3062. Both printed leaving dates stay verbatim in raw: «1 декабря 1910 г.» (administration list) and «1 февраля 1910 г.» (1910-11 Moscow school list). Backup `outputs/full_run/imperial_theaters.pre_fonbool_merge_2026-10-12.duckdb`. |

Beside them, also pending with RG: DONE 2026-10-12: «Фонъ-Боолъ» corrected to «Фонъ-Бооль» on administration_1898-99_p003 and administration_1899-00_p003 (both full zoom; `docs/eval/raw_fix_fon_bool_2026-10-12.py`, backup `outputs/full_run_pre_promote_backup_2026-10-12_fonbool_rawfix/`; 2 entries differ, 0 links); the probable Вольшакова/Боронцовъ initial swap is in genuine_print_typos.md. The Moscow row «8. Воронцовъ, Владиміръ … 1891 г.» (balletartists_1910-11_MSK_p004) and «Боронцовъ, Владиміръ» were both re-read at full zoom at RG's request and stand as printed.

**Воронцовъ, Владиміръ Васильевичъ, MERGED 2026-10-12 (RG):** d8902c (1901-02, printed surname only) and 865c93 (1910-11 no. 8) -> 4b9294, `docs/eval/person_merge_vorontsov_2026-10-12.py`. Live persons 3061 -> 3059. Backup `outputs/full_run/imperial_theaters.pre_vorontsov_merge_2026-10-12.duckdb`. The parked Воронцовъ/Боронцовъ pair lapsed with 865c93, so entities.person_candidate now has NO pending pair; Боронцовъ and Бажанова wait for the 1911-12 volume (uncertain_person_identities.md #30).

## 2026-10-19 -- two candidates surfaced by the BalletArtists scan-read follow-ups (not scan-checked for identity yet; not merged)

| Candidate | person_ids (prefix) | Evidence so far | Recommendation |
|---|---|---|---|
| Смирновъ, Александръ Митрофановичъ (Moscow ballet) | 32d4e149 (1891-92..1907-08, «съ 1 сентября 1891 г.» every season; 1904-08 printed «Смирновъ 1-й») + 7cb6e597 (1908-09 MSK no. 50 only, «Смирновъ 1-й», «съ 1 сентября 1897 г.») | identical name, patronymic and ordinal, consecutive seasons; only the printed start year differs (1891 vs 1897) | zoom both start dates first; likely one man with a misprinted year |
| Леонтьева, Марія Михайловна (SP ballet) | d086582b (1906-07 graduate, 1907-08 SP no. 51 bare, «съ 1 іюня 1907 г.») + 6ecdb213 (1908-09..1910-11 SP, «Леонтьева 2-я» then «1-я», «съ 31 марта 1905 г.») | identical name and patronymic, consecutive seasons; start dates differ (graduation 1907 vs 31 March 1905); a sister Валентина Михайловна appears as 2-я from 1909-10 | zoom the dates; check whether 31 марта 1905 is an engagement before graduation |

## 2026-10-21 -- Пуни, Леонтина: three records (surfaced by the Пуни review-link check; not merged)

| Candidate | person_ids (prefix) | Evidence so far | Recommendation |
|---|---|---|---|
| Пуни, Леонтина (SP graduate 1902-03) / Пуни, Леонтина-Констанція (SP BalletArtists 1903-04..1907-08, 1909-10..1910-11) / Пуни, Леонтина-Кинтанція (SP 1908-09 only) | 08c70ed8 + 05aaa26a + 670cb4f3 | graduate of 1902-03 joins the company in 1903-04 under the same first name; «Кинтанція» is a single season's spelling between unbroken «Констанція» years. **Zoomed 2026-10-21: the print itself has «Кинтанція»** (a print slip, genuine_print_typos.md), and the entry prints «(съ 1 іюня 1903 г.)», the start date of every season 1903-04..1910-11 and the graduation date in Graduates 1902-03 («1 іюня 1903 г.») | **MERGED** (RG, 2026-10-21: "yes, merge all three"), survivor 05aaa26a, `docs/eval/person_merge_manual.py`. 9 entries, 1902-03..1910-11. research.person 2646 -> 2644. The 3 pupil review mentions (1899-1903) in review_mention_links.csv were repointed to 05aaa26a. Backup `outputs/full_run/imperial_theaters.pre_merge_05aaa26a_2026-10-21.duckdb`. |


## 2026-11-02 -- from the person field audit (A2 side session; not merged)

| Candidate | person_ids (prefix) | Evidence so far | Recommendation |
|---|---|---|---|
| Шидловская, Вѣра (Moscow ballet «Артистки») | 475ff223 (1907-08 no. 99 «Вѣра Ивановна») + 2308d316 (1908-09..1910-11 «Вѣра Николаевна») | print 1907-08 clearly «Ивановна» (checked by Claude, page width); same start «съ 1 августа 1907 г.» every year, never both in one season, no ordinal, same list | likely one person, print's patronymic slip; RG to rule at the end |

Other identity candidates from the same audit are listed in docs/eval/person_field_audit_2026-11-01/DECISIONS.md section C3.

## 2026-11-02 -- person field audit, batch 2 (docs/eval/person_field_audit_2026-11-01/; evidence from research.person / person_appearance; checked by Claude, not merged)

| # | Candidate | person_ids (prefix) | Evidence | Recommendation |
|---|---|---|---|---|
| 1 | Шиманъ (production-list composer) = Шиманъ, Михаилъ Викторовичъ? | 67307816 «Шиманъ, Г.» (production_list; Moscow ballet music 1890-91..1900-01, 7 credits) + 6dbf9fdb (Moscow orchestra violin, 1890-91..1900-01, съ 10 марта 1882) | identical span; Moscow; «Г.» printed before the surname is most likely господинъ, not an initial; the composer appears in no other source | likely same; RG |
| 2 | «П. П. Золотаренко» (production list, music, Moscow 1892-94) = Петръ or Павелъ Петровичъ? | 60a87b3b + 07ab6bd9 Петръ Петровичъ (Moscow musicians 1890-94, no instrument, съ 6 марта 1873; obituary † 17 Oct 1895) / 3f67a737 Павелъ 2-й (violin 1890-1909) | Петръ: no instrument listed (conductor/arranger?), active exactly while the credits run, dies 1895; Павелъ: rank-and-file violinist | Петръ more likely; RG |
| 3 | Арендсъ, Генрихъ = Арендсъ, Андрей Федоровичъ | 5de7d361 (Moscow orchestra 1890-91..1905-06, съ 25 сентября 1883) + bedb704a (1906-07..1907-08, same start; Wikidata Q4069020 Андрей Фёдорович Арендс, 1855-1924) | same start date, consecutive, never together; German Heinrich = Russian Андрей | same; RG |
| 4 | Петипа, Марія Маріусовна (1910-11 only) = Петипа 1-я, Марія Маріусовна | 56183143 + 611f258f (SP ballet 1890-91..1908-09) | same name and patronymic; 1910-11 entry prints no start date | same; RG |
| 5 | Гебгардъ, Іосифъ Карловичъ = Гебгардъ, Эдуардъ Карловичъ | 61e82c18 (SP orchestra 1890-91..1893-94, bassoon, 1 Sept 1885) + da97e9e8 (1894-95..1895-96, bassoon, 1 Sept 1885; obituary «Гебгардтъ (Joseph-Eduard Gebhardt), Эдуардъ Карловичъ» † 30 Apr 1896) | same instrument, start, consecutive; obituary gives Joseph-Eduard | same; RG |
| 6 | Каффи, Иванъ Іосифовичъ = Каффи, Дмитрій Іосифовичъ | 2c311877 (costumer 1890-91..1902-03, съ 1 сентября 1883) + 1adf0084 (1903-04..1904-05, same start, same duty «Мужскіе костюмы балетной и французской труппъ») | same start, duty, patronymic; consecutive; first name changes once | same; RG |
| 7a | Ромашковъ 1-й, Петръ Ѳедоровичъ = Ромашковъ 2-й, Павелъ Ѳедоровичъ | bdf426e9 (Moscow 1902-03..1905-06, drums, 1 Oct 1893) + 2081a1f5 (1893-94..1910-11, drums, 1 Oct 1893) | same instrument and start date, overlapping seasons -- check whether both are printed in one season | check scans; RG |
| 7b | Ромашковъ 2-й, Григорій (1910-11) = Ромашковъ 3-й, Григорій Ѳедоровичъ | da474082 (1910-11, viola, 1 Oct 1893) + 03d0366a (1893-94..1909-10, viola, 10 Oct 1893) | same name, instrument; start 1 vs 10 Oct 1893; ordinal renumbered after a brother left | same; RG |
| 8 | Мыльникова, Марія Александровна = Снѣжинская, Марія Александровна | 492da1a5 (Moscow ballet 1904-05..1907-08; graduate; съ 1 августа 1905; «Оставила службу 24 февраля 1907») + a3ab4e2e (1908-09..1910-11, съ 1 августа 1905, break ending 24 Feb 1907) | same first name, patronymic, start date; Снѣжинская's printed break ends on Мыльникова's leaving date -> likely a married name | same; RG |
| 9 | Шидловская, Вѣра Ивановна = Шидловская, Вѣра Николаевна | 475ff223 (1907-08) + 2308d316 (1908-09..1910-11) | see 2026-11-02 row above (A2 side session) | same; RG |
| 10 | Гельцеръ (SP 1909-10, 1910-11, bare surname, guest heading) = Гельцеръ, Екатерина Васильевна | faf53810 + 677ad398 + 50a66f3e (Moscow ballerina, also SP listings) | printed under «Танцовала на Петербургской сценѣ…» (guest); Екатерина is the Moscow ballerina who danced in SP | same; RG |
| 11 | Балашова (SP 1910-11, bare surname, guest heading) = Балашова, Александра Михайловна | 70082472 + 3c411109 (Moscow ballet 1904-05..1910-11) | guest heading; Moscow dancer of that name | same; RG |
| 12 | Кузнецовъ 2-й (Moscow 1910-11, bare) = ? | 964eb728; candidates 411443df Владиміръ Николаевичъ (Moscow ballet 1897-98..1910-11), 9c1b8df2 Николай (graduate 1909-10) | ambiguous: ordinal 2-й in 1910-11 Moscow | needs the 1910-11 page; RG |

**Batch 2 outcome (RG, 2026-11-02; applied the same day, docs/eval/person_field_audit_2026-11-01/merge_rulings.csv):** MERGED 2 Золотаренко (creator -> Петръ Петровичъ, production_creators.csv rg_identified), 3 Арендсъ (display «Андрей Федоровичъ», RG), 4 Петипа Марія (1910-11 guest row), 5 Гебгардъ (display «Эдуардъ Карловичъ», RG), 7a Ромашковъ Павелъ/Петръ (uncertain, #48), 7b Ромашковъ Григорій (1910-11 start slip in person_start_date_slips.csv), 8 Мыльникова = Снѣжинская (1905-06 surname field now «Мыльникова (Снѣжинская)»), 9 Шидловская, 10 Гельцеръ guest (uncertain, #49), 11 Балашова guest (uncertain, #50), 12 Кузнецовъ 2-й = Николай (uncertain, #51). ON HOLD: 1 Шиманъ (#52), 6 Каффи (#53). research.person 2,639 -> 2,627; live 2,540 -> 2,529; 0 link shifts, 0 orphans. Jubilee links re-run (Арендсъ relinked; Гебгардтъ obituary linked by decision).

## 2026-11-02 -- found during the print-conflicts pass (not merged)

| # | Candidate | person_ids (prefix) | Evidence | Recommendation |
|---|---|---|---|---|
| 13 | Левинсонъ 1-я, Анна Фердинандовна (1904-05) = Левинсонъ 1-я, Анна Ѳедоровна | f06a362c + 14c9b51e (SP ballet 1890-91..1907-08 except 1904-05) | 1904-05 prints «Фердинандовна» for both sisters; same ordinal, start «съ 1 іюня 1887 г.», fills the one-season gap; Василій is printed «Фердинандовичъ» in 1893-94, so Ферд-/Ѳед- may be the same name | same; RG |
| 14 | Левинсонъ 2-я, Ольга Фердинандовна (1904-05) = Левинсонъ 2-я, Ольга Ѳедоровна | f4862663 + 9ba202df (SP ballet 1890-91..1907-08 except 1904-05) | as no. 13; start «съ 1 іюня 1889 г.» | same; RG |
| 15 | Больмъ, Адольфъ-Эмиль = Больмъ, Адольфъ Эмиль (SP ballet; Adolph Bolm) | 3a1cd225 (1903-05, 1909-11) + 15833101 (1905-09) | same man; the records split only on the printed hyphen, and they alternate by season; start «съ 1 іюня 1903 г.» | same; RG (and pick the display form) |
| 16 | Афанасьевъ, Н. Н. = Афанасьевъ, Николай Николаевичъ (Administrators) | 5789b206 (1900-01, 1901-02, «колл. сов.», «съ 8 іюля 1901 г.») + 74d2fbeb (1902-08, «ст. сов.», «съ 8 іюля 1891 г.») | initials match; consecutive; same day and month, the year differs by 10 (1901/1891) -- one is a slip; promoted колл. сов. -> ст. сов. | likely same; RG |
| 17 | Мендесъ, Джульетта = Мендесъ, Джульетта Іосифовна (Moscow ballet) | 723f64f2 (1896-97..1907-08; patronymic first printed 1907-08) + ca42f234 (1908-09, 1909-10, «съ 10 октября 1896 г.») | same name; start 1 vs 10 Oct 1896; consecutive; daughter of Іосифъ Мендесъ (cf. record «Мендесъ, Іосифъ») | same; RG |

**Nos. 13-17 outcome (RG, 2026-11-02; applied the same day with docs/eval/person_merge_manual.py):** MERGED 13 Левинсонъ Анна and 14 Левинсонъ Ольга (1904-05 «Фердинандовна», scan p.18), 15 Больмъ (display «Адольфъ-Эмиль», RG), 16 Афанасьевъ (uncertain, start 1901/1891, uncertain_person_identities #55), 17 Мендесъ Джульетта (1900-01 «г-жа Мендесъ» Жуанитта review link restored by hand, review_mention_links.csv). research.person 2,625 -> 2,620; 0 link shifts; 0 orphans; review performer links 2,468.

## 2026-11-03 -- found while checking who else might have died on 1 Dec 1902 (not merged)

| # | Candidate | person_ids (prefix) | Evidence | Recommendation |
|---|---|---|---|---|
| 18 | Иванова 1-я, Александра Александровна (1902-03) = Иванова 1-я, Александра Адріановна | 354186a0 (Moscow ballet 1902-03 only) + 2b63eb2c (1900-01, 1903-04..1908-09) | same «1-я», same start «съ 1 сентября 1891 г.», the 1902-03 entry fills the one-season gap in 2b63eb2c's run; 1908-09 prints «Андріановна», leaving 15 Aug 1909. Patronymic «Александровна» in 1902-03 only (print or reading, not scan-checked) | merge into 2b63eb2c; scan-check 1902-03 MSK p.107 first |
| 19 | Джури, Адель = Джури, Аделина Антоновна | 10dbce09 (Moscow ballet 1893-94..1899-00) + 430919f3 (1900-01..1902-03) | Adelina Djuri, one Moscow ballerina: consecutive runs, same surname; the first name is printed short in 1893-1900 | merge; check the start dates printed in both runs first |
| 20 | Спрышинская, Целина Владиславовна = Спрышинская, Целія Владиславовна = Спрышинская, Цецилія Владиславовна | 0ad5b310 (1899-00..1910-11) + 3e676298 (1903-04..1907-08) + 76bd06a7 (1908-09) | Same surname and patronymic, Petersburg ballet; first-name spellings Целина / Целія / Цецилія overlap in years (found 2026-11-07 by the review-name scan check: one review mention proposed for «Целія», another for «Целина»). Not yet checked on the staff-list scans. | Probably one woman; check the lists, then merge |

## 1911-12 batch (prepared 2026-11-12, after the 1911-12 promotion, #163) -- NOT applied

Built from production after promotion. Evidence lines: `outputs/merge_batch_1911-12/groups.txt` (every new 1911-12 person
and any established person with the same family + first name + patronymic in the same list) and `evidence.txt` (the
build's own candidate queue, every entry of both sides). Checked by Claude from the database; the 1911-12 spellings were
zoomed by the list readers (fullread reports), the older ones come from earlier audits.

**Why so many.** A new season's entry joins an existing person automatically only when both are in the same list type
AND print the same start date. Lists that print no start date (TheaterSchoolStaff mostly, some ProductionTeam and
Musicians) never join, nor do entries whose start date is printed differently from year to year. The same gap already
left one-season splits from 1910-11 in production.

### Group A -- same family, first name and patronymic (or patronymic blank on one side), same list, consecutive seasons (29 new people)
Recommendation: merge, as one rule-based step. Where 1910-11 also left a one-season split, that record joins too.
Plain cases (start dates agree or are not printed): Байковъ А. А.*, Боборыкинъ П. Д. (+1910-11 split), Бруннеръ Л. Ѳ. (+1910-11
split), Брындинъ К. К. (1910-11 + 1911-12), Воздвиженскій В. П.*, Герасимова В. И.*, Казанскій Л. И. (+1910-11 split), Карпова Л. В.*,
Касаткинъ Ю. В.*, Клемецкая Е. В. (+ two older records), Крюгеръ Э. Э., Легатъ А. С.*, Литке К. К.*, Мендесъ Джульетта, Наумовъ П. Н.
(+1910-11 split), Печатниковъ Н. А., Пигулевскій В. Ѳ. (+1910-11 split), Плаксинъ А. Л. (print «Леонтьёвичъ»), Погожевъ В. П. (+1910-11
split), Сенкусъ, Соколовъ Н. Г. (1910-11 + 1911-12), Тецъ В. К.
(* = the start date printed in 1911-12 differs from earlier years by a day/month/year -- a print variant, the reason the
automatic merge skipped them; listed in groups.txt.)
Needing a look first: Чагинъ В. Н. (1911-12 prints «съ 30 ноября 1896», earlier «съ 1 октября 1901»); Шарыпинъ К. П. («съ 17 мая 1876»
vs «съ 1 сентября 1887»); Кассанъ А. Ф. (SP orchestra 1904-08, Moscow orchestra 1911-12 «съ 1 апрѣля 1910»: a move or a namesake);
Гавриловъ Александръ (1911-12 SP ballet, no patronymic; the old record is Moscow ballet, Митрофановичъ -- probably NOT the same);
Кузнецовъ 2-й Н. И. (Moscow ballet, «съ 1 августа 1910»; old record = the 1910 graduate Кузнецовъ Николай, plausible);
Смирновъ В. И. (1911-12 «съ 1 ноября 1911», old Смирновъ 2-й 1904-09: a return?); Шредеръ Карлъ Августовичъ (RG's 2026-10-05
Шредеръ/Шнейдеръ split -- keep with Шредеръ, the percussionist?).

### Group B -- the class of 1911 joining the company (graduate entry 1910-11 -> company entry 1911-12)
Recommendation: merge, as #133 / the 2026-10-12 graduate merges did. From the queue: Александрова Лидія (Павловна), Бажанова Марія,
Владиміровъ Петръ (graduate «Владиміровъ», company «Владимировъ»), Клементьева Марія, Невельская Софья / Невельская 2-я Софія
Карловна, Павловъ Евгеній, Покровская Анна, Свобода Вячеславъ, Цаплева Елизавета, Цаплинъ Павелъ, «Вольшакова» Лидія (graduate list)
/ Большакова 2-я Лидія Іосифовна (company; same «съ 1 іюня 1911»). Not in the queue but the same kind: Чичелева Елена (graduate) /
Чичилева 2-я Елена Васильевна; Гилевичъ Евгенія / Гитлевичъ Евгенія Львовна; Подлевская Янина / Годлевская Янина Михайловна;
Фокина Екатерина / Фокина 2-я Екатерина Владиміровна; Литовкинъ Сергѣй / Литавкинъ Сергѣй Сергѣевичъ. The surname variants here
(В/Б, Г/П, и/а, Гилевичъ/Гитлевичъ) need a zoom on the graduate list before merging.

### Group C -- one person, spelling variant across years (from the queue)
Бужановскій Стефанъ (1903-08) / Степанъ (1911-12), same «съ 1 ноября 1903», trumpet; Парманинъ / Порманинъ Тихонъ, «съ 1 сентября
1905»; Зозель Павелъ (1890-1911) / Цозель Павелъ (1911-12; readerD read «Цозель» with ь); Продановъ Михаилъ Мелетевичъ /
Мелентьевичъ; Арендсъ Генрихъ (1890-1906; NB his 1906-08 entries are printed «Андрей Ѳедоровичъ» and sit in this record) / Арендсъ
Генрихъ Евгеній (1911-12, «съ 25 сентября 1883»); Чичелева / Чичилева 1-я Елизавета Васильевна, «съ 1 сентября 1899»; Никольскій
Іоаннъ / Иванъ Васильевичъ (priest, «съ 10 декабря 1896»). Recommendation: merge after a zoom of the 1911-12 form.

### Group D -- genuinely uncertain, for RG
- Волчокъ Василій Васильевичъ (1911-12 SP «Капельмейстеры балета», «съ 15 января 1911») vs Волковъ Василій Васильевичъ (SP ballet
  artist 1890-95): different surname, 16 years apart -- recommend keep apart.
- Свѣтинская Марія Александровна (1890-99) vs Снѣжинская Марія Александровна (1911-12 ProductionTeam): RG rejected the merge of the
  older pair on 2026-10-05; the new 1911-12 record is a fresh pair -- RG to say whether the rejection stands.
- Мосолова 1-я Вѣра Ильинишна (1911-12, «съ 1 сентября 1893») vs Мосолова Вѣра Владиміровна (1892-1911): patronymic differs.
- Воронцовъ Владиміръ Петровичъ (1911-12 SP ballet, no start date) vs Воронцовъ Владиміръ Васильевичъ (1890-1912) and «Боронцовъ
  Владиміръ» (1910-11 graduate).
- Булгаковъ Александръ Дмитріевичъ (1911-12 Moscow, «съ 1 іюня 1889 г. по 1 іюня 1909 г. и съ 24 октября 1910 г.») vs Булгаковъ
  Алексѣй Дмитріевичъ (1890-1909). **MERGED 2026-11-25 (RG: "yes, merge them")**: survivor 062313eb (Алексѣй), e8f5f71b
  superseded. Basis: same start date «1 іюня 1889», the 1909-10 gap matches his leaving SP, no «Александръ Булгаковъ» on any
  list 1890-91–1910-11, and the 1914 VII jubilee (p. 143) names «Алексѣй Дмитріевичъ», Moscow régisseur, 25 years on
  1 June 1914. «Александръ» (p. 127, read on the scan by Claude) kept as printed and taken as a print slip. Applied with
  `person_merge_manual.py --write` (backup `outputs/full_run/imperial_theaters.pre_merge_062313eb_2026-11-25.duckdb`), then
  `rebuild_after_person_merge.sh`: research.person 2,713 -> 2,712, 0 shift blocks, 0 orphans, receipts unchanged. Revisable.
- Егорова: SUPERSEDED 2026-11-24 -- this note predates RG's 2026-11-02 resplit; 0eea687d is Любовь Александровна, not Марія
  Николаевна (a3dee646). See "Added 2026-11-24: Егорова, Любовь Александровна" below.

### Group E -- the rest (112 new 1911-12 people with no exact namesake)
Mostly genuine newcomers (start dates 1909-1912; the 1912 graduates). Not yet checked one by one for continuations under a
changed spelling; Moscow orchestra entries «съ 1909-1910» deserve a look against the 1910-11 Moscow orchestra list.

The 20 queue rows whose two sides were merged automatically later in the same build need nothing (stale candidates).

**Group A APPLIED 2026-11-12 (RG: "Yes, merge Group A").** `docs/eval/person_merge_group_a_1911-12_2026-11-12.py --write`
(backup `outputs/full_run/imperial_theaters.pre_merge_group_a_1911-12_2026-11-12.duckdb`), then build_entities,
build_research_model, alignment check (0 shift blocks), sqlite rebuilt. The 22 plain cases listed above: 29 records (the
1911-12 entries and the 1910-11 one-season records) joined the established record, which keeps its id. Live persons
2,662 -> 2,633; 35 staff appearances moved; nothing else changed (all tables compared both ways against the backup). No review
mention or curated file pointed at a merged-away id (the jubilee proposal row for Боборыкинъ already names the survivor).
The seven "needing a look first" names in Group A were NOT merged.

**Group B (names printed the same) APPLIED 2026-11-12 (RG: "Yes, merge them").** `docs/eval/person_merge_group_b_1911-12_2026-11-12.py
--write` (backup `outputs/full_run/imperial_theaters.pre_merge_group_b_1911-12_2026-11-12.duckdb`): Александрова Лидія, Бажанова
Марія, Владиміровъ Петръ, Клементьева Марія, Невельская Софья, Павловъ Евгеній, Покровская Анна, Свобода Вячеславъ, Фокина
Екатерина, Цаплева Елизавета, Цаплинъ Павелъ -- graduate record (1910-11) survives, 1911-12 company entry joins. Live persons
2,633 -> 2,622; 11 appearances moved, nothing else changed; 0 shift blocks; sqlite rebuilt. Display names stay the graduate form
without patronymic (one printing each; the majority vote breaks the tie toward the earlier entry) until 1912-13 adds a printing --
or a tie-break preferring the fuller name (RG to decide; would also touch other tied persons). NOT merged yet: the five with
surname variants (Вольшакова/Большакова 2-я, Подлевская/Годлевская, Гилевичъ/Гитлевичъ, Литовкинъ/Литавкинъ, Чичелева/Чичилева 2-я).

**Group B, spelling variants -- scan-checked by Claude 2026-11-12 (both lists zoomed), awaiting RG.** The 1910-11 graduate
lists (pp. 153 SP, 154 Moscow) and the 1911-12 company lists print the class of 1911 as follows; every SP graduate entered the
SP company «съ 1 іюня 1911 г.» (except Безкоровайная, ill), the Moscow ones «съ 1 августа 1911 г.»:
| graduate (1910-11, as printed) | company 1911-12 (as printed) | person ids (grad -> company) |
|---|---|---|
| Вольшакова, Лидія (В for Б, letter-spaced) | Большакова 2-я, Лидія Іосифовна (sister Большакова 1-я Галя Іосифовна in the same list) | 8f4bbc7c -> d9304a99 |
| Боронцовъ, Владиміръ (Б for В) | Воронцовъ, Владиміръ Петровичъ (no start date printed) | c4d7ab13 -> 782afaae |
| Гавриловъ, Александръ | Гавриловъ, Александръ (SP ballet, no patronymic, no start) -- NOT the Moscow Митрофановичъ | 7bf20009 -> 92808b96 |
| Ивановъ, Николай | Ивановъ 5-й, Николай Павловичъ (no start) | 31dfba8e -> b2db337a |
| Литовкинъ, Сергѣй | Литавкинъ, Сергѣй Сергѣевичъ («съ 1 іюня 1911») | 40bf44fb -> b042e317 |
| Гилевичъ, Евгенія | Гитлевичъ, Евгенія Львовна (p. 124 no. 18) | see groups.txt -> 1f5195c0 |
| Подлевская, Янина | Годлевская, Янина Михайловна (p. 124 no. 19) | see groups.txt -> e13cb221 |
| Чичелева, Елена | Чичилева 2-я, Елена Васильевна (p. 127 no. 80) | c3b834fc -> d5539533 |
Separate question: Петровъ, Леонидъ (Moscow graduate 1911) and Мяздриковъ, Леонидъ Дмитріевичъ «(по сценѣ Петровъ)» (Moscow
company p. 129 no. 36, «съ 1 августа 1911») -- the graduate list seems to print his stage name.
Not a match: Кирхгеймъ, Луція (SP graduate) vs Кирхгеймъ, Маргарита Фердинандовна (SP company since 1909) -- keep apart.
This also settles two Group A/D items: the new SP «Гавриловъ, Александръ» is this graduate (not Митрофановичъ), and the new
«Воронцовъ, Владиміръ Петровичъ» is the graduate «Боронцовъ» (not Владиміръ Васильевичъ).

**Group B spelling variants APPLIED 2026-11-12 (RG: "Yes, merge them"), 7 of 8.** RG then asked whether both scans were read
correctly: the graduate lists had been zoomed by Claude, but the SP company forms had only been read by the list reader and the
Moscow ones at reduced size. Rechecked on the company scans at higher resolution (pp. 88, 93, 94, 95, 124, 127): Большакова 2-я
Лидія Іосифовна «(съ 1 іюня 1911 г.)» (our raw drops the «(» -- to fix), Воронцовъ Владиміръ Петровичъ (no date), Гавриловъ
Александръ (no date; «Оставилъ службу 23 сентября 1911 г.»), Литавкинъ Сергѣй Сергѣевичъ «(съ 1 іюня 1911 г.)», Гитлевичъ Евгенія
Львовна, Годлевская Янина Михайловна, Чичилева 2-я Елена Васильевна -- all as transcribed. **Ивановъ withdrawn:** p. 94 prints
BOTH «23. Ивановскій, Николай Павловичъ (съ 1 іюня 1911 г.)» (3 ballets) and «28. Ивановъ 5-й, Николай Павловичъ.» (undated,
126 performances); the class printed 5 boys, the company gained 6 new SP men, so which of the two is the graduate «Ивановъ, Николай»
is open -> RG. The merge was redone from the pre-batch backup without it (script comment explains). Live persons 2,622 -> 2,615;
only those 7 people changed; 0 shift blocks; sqlite rebuilt. Display names show the graduate list's form, misprints included
(«Вольшакова», «Боронцовъ»), because one printing each ties and the earlier wins -- see the tie-break question.

**Display names -- DEFERRED (RG 2026-11-12):** "Let's do a full audit of display names only [once] every season and every list
is in the database." No tie-break change now. At that audit: the 86 live persons whose top printed spellings tie (the earlier
printing wins today), incl. the merged 1911 graduates shown in the graduate list's form, misprints included («Вольшакова, Лидія»
for Большакова 2-я, «Боронцовъ, Владиміръ» for Воронцовъ, «Александрова, Лидія» without «Павловна», ...).

## Reopened 2026-11-24: Кирхгеймъ, Луція / Кирхгеймъ, Маргарита Фердинандовна -- for RG, NOT applied

Added at RG's request (2026-11-24, review link drift, docs/eval/review_link_drift_2026-11-24/). The 2026-11-12 note above
("Not a match ... keep apart") rested on Маргарита's printed start «съ 24 іюля 1909 г.»; it was not an RG ruling. Read on the
scans by Claude:
- 1910-11 graduates (p. 153): «Окончили курсъ весною 1911 г.: … Кирхгеймъ, Луція», all placed «съ 1 іюня 1911 г.» in the SP troupe.
- 1911-12 SP roster (p. 89): «34. Кирхгеймъ, Маргарита Фердинандовна (съ 24 іюля 1909 г.)» -- the only Кирхгеймъ; Луція is not listed.
- No Кирхгеймъ in the 1909-10 or 1910-11 SP rosters (Карсавина is followed directly by Клемецкая), nor in the 1908-09 or
  1909-10 graduate lists.
- That page's start dates are unreliable: Клемецкая «съ 27 октября 1908 г.» though she joined 1 June 1910.
For one person: Луція graduates 1911 and vanishes; Маргарита appears 1911-12 and nowhere earlier. Against: different first
names, and the 1909 date as printed. Person ids: Луція 6e58793d -> Маргарита e3348f75. The four 1905-06 pupil mentions
«в-ца Кирхгеймъ» are linked to Луція meanwhile (RG 2026-11-24).

## Added 2026-11-24: Карлова, Софья Федоровна / Карлова, Софія Федоровна -- spelling variant, for RG, NOT applied

Added at RG's request (2026-11-24, review link drift). One woman: SP graduate 1909-10 («Карлова, Софія», «съ 1 іюня 1910 г.»),
then SP company no. 33 (1909-10, «Софья»), no. 31 (1910-11, «Софія») and no. 30 (1911-12, «Софія», «съ 19 декабря 1907 г.»).
The 1911-12 Group A merge needed identical first names, so Софья/Софія stayed apart. Person ids: 8a28db27 (Софья) and 3de81bba (Софія).
The four 1903-05 pupil mentions «Карлова» are linked to the Софья record meanwhile (RG 2026-11-24).

## Added 2026-11-24: Померанцевъ, Ю. Н. / Померанцевъ, Юрій Николаевичъ -- for RG, NOT applied

Added at RG's request (2026-11-24, review link drift). «Ю. Н. Померанцева» is credited with the music in the Moscow ballet
productions lists (1899-00 and 1901-02; person_source production_list, id 080a04a4) and in the 1901-02 Moscow review; Юрій
Николаевичъ is the 1911-12 Moscow «Капельмейстеры балета», «съ 1 апрѣля 1910 г.» (roster, id 140eb30b). Same initials, both Moscow
ballet musicians: almost certainly one man, a composer who later conducted the ballet. The two 1910-11 «дирижировалъ г.
Померанцевъ» review mentions are linked to Юрій Николаевичъ meanwhile (RG 2026-11-24).

## Added 2026-11-24: Егорова, Любовь Александровна (0eea687d) / Егорова, Любовь Александровна (28cd3752) -- for RG, NOT applied

Added at RG's request (2026-11-24, review link drift, item 7). One woman: SP ballet «Артистки», «съ 1 іюня 1898 г.»; 0eea687d holds
1897-98 (pupil) .. 1910-11 (incl. the seasons moved to her by the 2026-11-02 resplit, uncertain-identities #54); 28cd3752 is the
1911-12 entry, same name, same start, the only SP Егорова that season. Split only because 1911-12 was added after the resplit pinned
her display name. The two 1912-13 review mentions (p. 141, «г-жа Егорова (4 спектакля)», «съ г-жей Егоровой») are linked to
0eea687d meanwhile (RG 2026-11-24).

## Added 2026-11-24: Сергѣевъ 1-й, Николай Георгіевичъ (1911-12, 50b3fbe3) -> Сергѣевъ, Николай Григорьевичъ (154c0f60) -- for RG, NOT applied

Added at RG's request (2026-11-24, review link drift, item 34). The 1911-12 SP «Артисты» entry «Сергѣевъ 1-й, Николай Георгіевичъ
(съ 1 іюня 1894 г.)» is the same printing RG merged into Николай Григорьевичъ for 1909-11 on 2026-10-12 (uncertain identities #27;
«Георгіевичъ» a print slip, genuine_print_typos.md); it stayed apart only because 1911-12 came in later. The 1906-07 review mention
«режиссеромъ Н. С. Сергѣевымъ» is linked to 154c0f60 meanwhile.

## Added 2026-11-24: Ахмакова, Калерія Александровна / Ахмакова, Клавдія Александровна -- for RG, NOT applied

Added at RG's request (2026-11-24, jubilee/obituary hand-offs, FOR_MAIN_THREAD.md). SP ballet troupe: 1890-91 no. 12 prints
«Ахмакова, Калерія Александровна (съ 30 января 1878 г.)» (p. 58, read on the scan by Claude: as printed); 1891-92 to 1897-98
(nos. 11, 12, 11, 10, 10, 9, 9) print «Клавдія Александровна», always «съ 30 января 1878 г.», ending «† 16 августа 1897 г.».
Same surname, patronymic and start, unbroken seasons: almost certainly one woman. Raw stays as printed. Person ids: 95eaac1d
(Калерія) and 3d48af0c (Клавдія). Not Ахмакова, Анна Александровна (Moscow, f16fbe64).

## Added 2026-11-24: Гамлійзовскій, Кассіанъ (SP graduate 1908-09, bdae8b91) -> Галейзовскій, Кассіанъ Карловичъ (4f9e2bf4) -- for RG, NOT applied

Added at RG's request (2026-11-24, review link drift, item 6). The SP graduates list 1908-09 (p. 142) prints «Гамлійзовскій, Кассіанъ»,
«съ 1 іюня 1909 г.»; the Moscow «Артисты» list has «Галейзовскій» (1909-11) / «Голейзовскій» (1911-12), Кассіанъ Карловичъ, «съ 1
августа 1909 г.». One Кассіанъ in the class, the review prints «Голейзовскій» among the boys finishing in 1909; Kasyan Goleizovsky
transferred to the Bolshoi on 1 Aug 1909 (docs/eval/review_person_variants.csv). The 1908-09 review mention is linked to 4f9e2bf4.

## Added 2026-11-24: Дровинъ, Карлъ Фердинандовичъ / Дровинъ, Антонъ Фердинандовичъ -- for RG, NOT applied

Added at RG's request (2026-11-24, jubilee/obituary hand-offs, FOR_MAIN_THREAD.md). Read on the scans by Claude: SP «Оркестръ
Михайловскаго театра», «Вальдгорнъ», «съ 1 сентября 1884 г.» every year -- 1890-91 no. 17 «Карлъ Фердинандовичъ» (p. 80);
1891-92 no. 16 and 1892-93 no. 14 «Антонъ Фердинандовичъ» (1892-93 p. 73, «† 3 октября 1892 г.»). The 1892-93 obituary
(p. 506) names him «Дровинъ (Тробинъ), Антонъ-Карлъ», d. 3 Oct 1892. Same surname, patronymic, post and start, consecutive
seasons: one man with a double first name. Raw stays as printed. Person ids: 6becff4e (Карлъ) and 43b9d18f (Антонъ).

## Added 2026-12-10: Бруннеръ / Брунеръ, Леонтій Федоровичъ -- now three person records (1912-13 lists, #166), for RG, NOT applied

Already a plain case above (Бруннеръ Л. Ѳ.). With the 1912-13 lists in production the SP doctor is three records: 49e98754
(Administration «Врачебная часть», 1904-05..1911-12, printed Бруннеръ to 1907-08 and Брунеръ from 1908-09, + TSS 1907-08),
a0e9491a (TSS «Врачъ при Училищѣ» 1908-09..1911-12, Бруннеръ), and a new one for 1912-13 joining both lists
(administration_1912-13_p002__e006 «Брунеръ», theaterschoolstaff_1912-13_p000__e009 «Бруннеръ»). Same first name,
patronymic and posts every year. Its display name is a 1-1 tie between the two spellings, so it can come out either way on a
rebuild (the trial build said Бруннеръ, production says Брунеръ). person_candidate has the 1912-13 pair as pending.

## Added 2026-12-21: Ферстратенъ, Пьеръ-Іоганнъ -- two person records (Moscow orchestra), for RG, NOT applied

Moscow «Оркестръ оперы и балета», «съ 20 августа 1908 г.» every year. 7d407b96 «Ферстратенъ, Пьеръ-Іоганнъ» (1908-09 only,
first name «Пьеръ-Іоганнъ») and 1dbdec9e «Ферстратенъ, Пьеръ Іоганъ» (1911-12..1912-13; 1911-12 stored «Пьеръ» / patronymic
«Іоганъ», 1912-13 «Пьеръ, Іоганнъ» / none). RG 2026-12-21 (1912-13 uncertain reading 6): «Іоганнъ» is a second given name,
both names stay in the first name; so the 1911-12 row's patronymic «Іоганъ» is also a field-split question (raw keeps the
print's «Іоганъ» spelling either way). Same surname, post and start date: one man. Side find, not chased: no rows under this
surname in 1909-10 or 1910-11.

## Added 2026-12-21: Тарасовъ, Николай Григорьевичъ -- 1904-05..1907-08 and 1912-13 (Moscow school inspector), for RG, NOT applied

7799a37a (1904-05..1907-08) and 1e9b572f (1912-13 only, Moscow Theatre School Инспекторъ «ст. сов. (съ 2 сентября 1913 г.)»).
Not checked on the scans yet: compare posts, rank and dates before asking. Not a candidate: a7f1c261, the SP administration
clerk of the same name who died 20 Feb 1893 (1892-93 obituary). Found while ruling the 1912-13 «†» line (RG 2026-12-21: the
«† 14 іюля 1913 г.» under Тарасовъ is Черемухинъ's death).

## Added 2026-12-22: Смирягина, Надежда Николаевна -- 1892-93 split off (Moscow ballet) -- MERGED 2026-12-22 (RG)

abdc409c holds only balletartists_1892-93_MSK_p003__e019 (no. 95, «съ 15 іюля 1880 г.»); 9ac5e11b holds 1890-91..1899-00
without 1892-93 (nos. 92-108, «съ 13 іюля 1880 г.»). The 1892-93 surname was our misread «Смирнягина», fixed to the printed
«Смирягина» on 2026-12-22. The automatic candidate pairing them had been rejected for conflicting dates (15 vs 13 July);
with the names now identical that candidate row no longer appears. The gap in 9ac5e11b is exactly 1892-93. Not checked
on the scan for the 15/13 July reading yet: do that before asking.
**Outcome (RG 2026-12-22, "Merge and fix date"):** the scan prints «съ 13 іюля 1880 г.» in 1892-93 too (old-style 3, faint top;
checked by Claude, crops outputs/surname_check_2026-12-22/q_smiryagina_*.png), so «15» was our misread, in both
tenure_note_text and service_periods. With name and date corrected in raw, build_entities merged abdc409c into 9ac5e11b
by itself (merge log: same_name / confirmed_duplicate / shared_start_date), so the merge survives rebuilds. 9ac5e11b now
1890-91..1899-00, 10 appearances, tenure start 13 July 1880 consistent. Promoted (md5 78bd0211...).

## Added 2026-12-24: Арендсъ, Андрей Федоровичъ (bedb704a, 1890-91..1907-08) / Арендсъ, Андрей Ѳедоровичъ (e5a65fcc, 1912-13) -- for RG, NOT applied

Found in the non-design credit audit (#169). The same Moscow conductor/arranger, spelled with Ф and with Ѳ: bedb704a
holds 1890-91..1907-08 (Wikidata "Andrei Arends") and every review credit (1903-04..1912-13, instrumentation and music);
e5a65fcc holds only 1912-13. No gap or second man is suggested by the lists. Ѳ/Ф is a spelling variant, not a
different patronymic. Not yet checked on the 1912-13 scan.

## Added 2026-12-24: Кшесинская 2-я, Матильда Феликсовна (4168294b, 1890-91..1911-12) / Кшесинская, Матильда Феликсовна (555020d0, 1912-13) -- for RG, NOT applied

Found while linking the 1896 coronation «Жемчужина» passage (#169). Same name and patronymic; 4168294b holds 1890-91..1911-12,
the Wikidata link (Q239246) and every review link; 555020d0 holds only 1912-13, where the record carries no ordinal. No sign of a
second Матильда Феликсовна. Not yet checked on the 1912-13 scan.
