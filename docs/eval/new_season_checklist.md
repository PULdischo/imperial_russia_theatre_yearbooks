# New-season checklist -- the same treatment for every season

RG, 2026-11-12: "i want to make sure each season gets the same treatment." This is the list of every check a Repertoire
season (and its lists) has received so far, compiled from `docs/eval/known_issues.md` (#93, #119, #135, #138-#162 and the
2026-10-10..11-10 sweeps), `docs/eval/reconciliation/README.md` and `docs/query_log.md`. Corpus-wide sweeps run after a
season was promoted have to be re-run for each later season -- they are listed here as season steps for that reason.
Status columns: done / partial / not done / n.a. Keep the table current when a season is onboarded.

## A. Extraction and transcription

| # | Step | Source of the precedent | 1910-11 | 1911-12 | 1912-13 |
|---|---|---|---|---|---|
| A1 | Scans checked for cut-off text and blur on arrival, re-shoot list to RG | RG 2026-11-11 | n.a. | late (found pp. 130/132/134 mid-read; re-shoot pending) | lists: done 2026-12-09 before extraction (46 pages, close edges zoomed, no re-shoots; p. 159 = SP drama courses, left out by the ballet-only rule) |
| A2 | Per-season crop + column calibration, every crop checked for clipping | #93, #119 | done | done (per-page keys) | |
| A3 | Four paid passes (headers, baseline, row-level, column-wise) + column repair | #119, #135 | done | done | |
| A4 | Printed page numbers and page headers wired into the parse | CLAUDE.md, #76, #83 | done | done | |
| A5 | Full scan-verified sweep, every cell (6 batches) | #79/#82/#93/#119/#135 | done | done | |
| A6 | Consistency pass across batches (printed periods in genres/titles) | #135 | done | done (62 titles) | |
| A7 | Blind audit: 6 random pages read before seeing the transcription | #135 post-sweep audit 1 | done | done 2026-11-12: 1,458 fields, 0 errors | done 2026-11-26: 1,422 fields, 0 errors |
| A8 | Quality flags to zero or explained; date check (weekday vs date, overrides) | #142, #138, #148 | done | done (1 flag = print typo) | |
| A9 | not_captured / page-break date sweep | #143, #162 | done | done (0) | |
| A10 | Genuine print typos logged | genuine_print_typos.md | done | done | |

## B. Corpus sweeps run after earlier promotions (re-run per season)

| # | Step | Precedent | 1911-12 | 1912-13 |
|---|---|---|---|---|
| B1 | Final ь/ъ in titles read on the scan | #151 | checked 2026-11-12: only real ь words (Грань, Израиль, Медвѣдь) | checked 2026-11-26: 17 ь words, all real |
| B2 | Genre repeated at the end of titles | 2026-10-12 | checked: 0 | checked: 0 |
| B3 | Benefit / season headings stored as works (Михайловскій) | 2026-10-12 | checked 2026-11-12: 0 work titles with бенефисъ / спектакль / въ пользу / юбилей / сезонъ / вечеръ / концертъ / bénéfice, all theaters | checked: 0 headings (Крещенскій вечеръ = play; 3 concerts = works, RG) |
| B4 | Half-kopeck receipts | #161 | checked: 0 | checked: 0 |
| B5 | Receipt print typos to research corrections | #109, #142 | done (16 rows) | done (7 rows applied) |
| B6 | Free-performance banners on the right sessions | 2026-10-13 | done in sweep (14 Nov, 6 Dec, 1 Feb) | done (18 free events, all morning/no receipts) |

## C. Research-layer curation (per season)

| # | Step | Precedent | 1911-12 | 1912-13 |
|---|---|---|---|---|
| C1 | Performances with no discipline: classify (title rules, art_form_by_title, overrides) | "Titles with no art form", #158 | done 2026-11-12: 20 -> 8; left blank as in earlier seasons (galas items, concert sections, cantata, apotheosis, 2 divertissements by rule) || done 2026-11-26: 51 -> 12 (concerts, 1812 overture, «Апоѳеозъ», 26 Nov drama-bill «Дивертиссементъ») |
| C2 | Plain «Дивертиссементъ» -> ballet genre | 2026-10-12 ruling | done 2026-11-12: 4 ballet, 2 left blank by the rule || done 2026-11-26: 3 Большой on «Жизель» bills бал.; 26 Nov Александринскій left blank by the rule |
| C3 | Act/scene excerpts linked to their parent work | 2026-10-13 excerpt links | done 2026-11-12: 5 curated links + curated parent «Призракъ»; the rest automatic || done 2026-11-26: 13 curated links (1812 / Romanov programmes) + «4-е д. Эрнани» (1905-06); p044 item III split in research (RG); 27 Aug overture was a false auto-link |
| C4 | Performed events with no work: decided (annotation-only) | #141 | done 2026-11-12: 5, scan-read, none on the opera/drama/ballet lists' dates; stay annotation-only; Literary Fund evening flagged charity (RG) || done 2026-11-26: 1 (17 Nov «Убѣжище» evening), already charity; stays annotation-only |
| C5 | Visiting troupe runs labelled | VISITING_RUNS | done (MXT, RG) || done (MXT from 15 Apr 1913, at promotion) |
| C6 | Dancers in operas/dramas (`includes_dance`) for new works | 2026-10-12 | done 2026-11-12: nothing to mark. Both 1911-12 BalletArtists lists name only ballets in «Въ томъ числѣ» (364 entries; operas/dramas appear only as category totals, e.g. «въ 1 оперѣ—4»); no «ком.-бал.» and no title naming a dance. The four works with dancer evidence from other seasons (Демонъ, Жизнь за Царя, Князь Игорь, Фаустъ) stay unmarked here by the season-and-city rule. Re-check when the 1911-12 Season Reviews arrive (D6) || done 2026-12-10 (#166, trial build): nothing to mark; the 169 «Въ томъ числѣ» entries name only ballets |
| C7 | New work titles: art-form overrides, title aliases, work merges by majority | #156, work-identity folding | done 2026-11-12: 104 new works checked; 13 folded (1 raw fix, 10 typo aliases, 2 variant aliases, Снѣгурочка subtitle) with RG cell by cell; checked against the opera/drama production lists; «Tanzpoeme.» / «Variete.» left as stored, added to the dancers leads (RG) || done 2026-11-26: 108 new works checked; 25 folded (11 print slips, Миньона, Ѳеодоръ, Нетлѣнное, Профессоръ, Tais-toi, 4 Карамазовы, 1812 overtures, Избраніе Малый, Золото Рейна prologue); Александринскій «Избраніе» held for the drama list |
| C8 | Jubilee / benefit / obituary annotations catalogued | docs/jubilees_obituaries | done 2026-11-12 for what is scanned: 13 rows (6 roster «†» marks read on the scans, 7 Repertoire annotations), person links, loaded into production; Никулина's jubilee a print conflict (section 15 Dec / Repertoire 12 Dec). The 1912 VII jubilee and obituary sections are not scanned yet: catalogue them when they arrive (README "1911-12") || jubilees session |

## D. Reconciliation (per season)

| # | Step | Precedent | 1911-12 | 1912-13 |
|---|---|---|---|---|
| D1 | Season totals transcribed | #147 | done | |
| D2 | compare_season_stats, every gap to a ledger outcome (`outcome_ledger.csv`) | reconciliation README | done 2026-11-12: 13 rows (1911-12-01..13); fixed on the way: Wagner's Ring «музык. драма» -> opera (RG), «Judith, eine Tragödie.» -> German, Гамлетъ «датскомъ» alias || done 2026-11-26: 9 rows (1912-13-01..09); 1 excluded (6 charity/concert evenings), 1 corrected (receipt slips), 7 yearbook_own provisional |
| D3 | Blind column reads, every theater (receipts + titles) | scan_audit README (1896-97..1910-11) | done 2026-11-12: 1,673 sessions, every receipt as stored, 3 title cells re-read (all as stored or ambiguous) | done 2026-11-26: 1,776 sessions (269 dates x 6 theaters + morning/evening pairs), all agree; 1,053 printed receipts as stored (Мих. 11 Jan «582» = RG 2026-11-26); 3 title cells re-read: 2 as stored (broken L; Θ/Ѳ typing), 1 for RG (4 Apr «Kammermusiк», wrong-fount к) |
| D4 | Ballet lists vs Repertoire, every lead read in both sources | #135, #146 | done 2026-11-12: SP 12 as A17-A23 in ballet_list_repertoire_disagreements.md (open for the Season Review); Moscow 58/58 | done 2026-12-10 (#166, trial build): SP 74/75, Moscow 49/53; A24, A25, E-1912-13-1 (Moscow list omits Спящая красавица), F row; RG not yet read |
| D5 | Opera productions lists vs Repertoire | 1910-11 ledger 14-15 | done 2026-11-12 (RG: "go ahead and do it"), opera AND drama lists: 138 of 158 entries agree date for date; the rest in docs/eval/opera_drama_list_repertoire_disagreements.md (A1-A6, B1-B8, C1-C7, D); nothing changed in the DB | done 2026-12-10 (RG: "Full, Claude readers"), opera AND drama lists, Claude readers blind + every entry zoomed: 133 of 151 entries agree date for date; the rest in docs/eval/opera_drama_list_repertoire_disagreements.md (A1-A7, B1-B4, C1-C5, D). Changed: «Избраніе на царство…» SP + Moscow = one work (RG, promoted); ledger 1912-13-02 evidence note (RG). Review check of A2-A4, A6 (Moscow + SP opera reviews, read on the scans): see that file. The lists are a cross-check only (RG) |
| D6 | Season Reviews vs Repertoire (dates, casts) | #141 notes, review checks | n.a. until the 1911-12 reviews are scanned | Moscow done 2026-12-09 (#165, promoted same day): all 53 dated items match a Repertoire event (same day, same ballet); 3 Repertoire ballet events not in the review (21 Oct, 18 Nov, 26 Dec) + the 28 Dec charity 5th act; 29 Dec «утренній» in the review vs the вечеръ row in the Repertoire (scan-read, print disagreement); the review's tally (58) matches neither its own list (53) nor the Repertoire (56). Casts: no 1912-13 ballet lists to check against (Supplement not scanned); prose casts not read into assertions. SP review (already loaded): not re-checked here |

## E. Lists and people

| # | Step | Precedent | 1911-12 | 1912-13 |
|---|---|---|---|---|
| E1 | Full scan-read of every list entry, neighbouring-list leaks removed | #135 follow-up 3 | done (cut-off columns pending re-shoot) | done 2026-12-09 (#166): 5 readers, 951 entries, 33 leak entries removed, quality flags 11 -> 0 |
| E2 | Ballet productions lists verified + creators linked | #133 | done | verified 2026-12-09 (#166): 30 entries, 128 dates, 0 mismatches; creators linked 2026-12-10 in the trial build: 18 creators + 29 forms, parser triggers for the 1913 wording |
| E3 | Staff-list folios | 2026-11-03 | done | done 2026-12-10: 46 rows from RG's page map |
| E4 | Person merges for the new season | merge batches | partly (A, B applied; C, D, E open) | 54 pending candidates after promotion (2026-12-10); for the batch |
| E5 | Wikidata for new persons / creators | #133, link_wikidata | **not done** | |
| E6 | Display names | RG 2026-11-12 | deferred to one audit when all seasons are in | |
