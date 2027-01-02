# Full re-read audit: findings (running list)

Every item here was found by blind readers (scan only, never the database) and then looked at on the scan by Claude.
These are finding aids for RG, "checked by Claude", not confirmations. Fixes are applied only on RG's ruling.

## Pilot, 2026-12-24 (production_entry content md5 53efa6d9…; raw.event_entry ids md5 35ccdf9a…)

### Ballet lists 1891-92 (MSK p. 37, SP p. 31; 24 entries, two blind readers each)
No disagreement with the database in any entry's number, premiere star, title, description, dates or total.
Differences were conventions or reader slips only:
- Convention: the French title in brackets after a Russian title («(Le Diable amoureux)», «(La Fille mal gardée)») is
  stored at the start of `description_text`; both readers put it in the title. Not an error; brief updated.
- Damaged type: «феврэля» (MSK no. 2), «нэября» (no. 9) read literally by one reader; the database and the other reader
  have февраля/ноября. Broken sorts, not misprints.

### Repertoire 1902-03 p010 (p. 12, 4-14 Nov 1902, 39 cells, two blind readers)
Every date, session, receipts figure and title agrees with the database. Differences:
- **Database slip (checked by Claude on the scan):** 14 Nov вечеръ, Михайловскій: the print has «De 1 h.**,** à 3 h.,
  ccm.»; the database has «De 1 h. à 3 h.» (comma dropped). The 9, 10 and 12 Nov cells print no comma. Proposed fix:
  add the comma; awaiting RG.
- Print slip, stored correctly: 10 Nov утро «Le femmes savantes» (added to genuine_print_typos.md). «ccm.» 14 Nov and the
  damaged «coin.» 10 Nov are stored as ccm./com.; same pattern.
- Convention: the database drops a cell's final period («pièce», «эпизодъ», the «Спектакль для учащейся молодежи»
  note). Not an error.

### Cost calibration
One blind read of a list page or a Repertoire page: about 80-100k tokens, 1-1.5 minutes.

## Ballet lists, full run (two blind readers per season)

- **1894-95** (MSK p. 30, SP pp. 24-25; 22 entries): agrees with the database in every field. Only differences: spacing
  around «—» after «г.» in three date lines (line-wrap; minor). The print's own quirks («4 д и 8 карт.», «1894 г —»
  without periods) are stored as printed.
- **1890-91** (MSK p. 38, SP pp. 31-32; 22 entries). The right columns of MSK p. 38 and SP p. 32 are out of focus.
  - SP no. 11 Фіаметта: both readers «ноября 16», database 18. **Database right:** RG read 18 in the original volume
    (2026-09-28, ballet_productions_review.md row 10; the September checker also read 16). Two readers can share a wrong
    guess on blurred type; RG's volume rulings override every scan reading.
  - Reader-only splits, database agrees with one reader: MSK no. 8 «января 30» (B 20; RG's volume ruling is 30), SP no. 12
    «6 разъ» (A «раза»), MSK no. 6 «музыка Гершеля» (B «Гертеля»; blurred column, B flagged it uncertain). The last
    is not among RG's volume rulings: the scan cannot settle Гершеля/Гертеля. **For RG's next look at the 1890-91 volume.**
- **1892-93** (MSK pp. 38-39, SP pp. 32-33; 31 entries): agrees in every field (one spacing difference).
- **1893-94** (MSK p. 39, SP pp. 32-33; 26 entries): one difference. SP no. 2 total: print «**Всго**—6 разъ.» (е dropped;
  checked by Claude at 2x on the scan), database «Всего—6 разъ.» The transcription silently corrected a print slip.
  **Proposed fix:** store «Всго—6 разъ.» as printed (total_count 6 unchanged); add to genuine_print_typos.md. Awaiting RG.
- **1895-96** (MSK pp. 40-41, SP pp. 33-34; 30 entries). MSK no. 6 runs across the page break; the database joins it
  (fragment «merged»), and the diff now joins the readers' two halves the same way: they agree. One difference:
  MSK no. 8 «въ 3 д. и 4 карт , соч.» — both readers wrote «карт.,», but the print has **no period** (checked by Claude
  at 3x: a blank space before the comma). **Database right.** Readers fill in expected punctuation: a shared habit.
  Otherwise only spacing around «—».
- **1896-97** (MSK pp. 39-40, SP p. 33; 29 entries): agrees. MSK no. 5: the database stores «1896 г.--октября» where the
  dash prints as two short strokes (both readers noted the broken dash and wrote «—»): a deliberate rendering, not an
  error. SP no. 2 «Бернаделли» (reader B «Бернадѣлли»): the known item on RG's physical-check list (ballet_productions_review.md row 15).
- **1897-98** (MSK pp. 39-40, SP pp. 32-33; 31 entries): agrees on every reading; the print's known oddities
  (Дочь микадо «декабря … 38», November days out of order; Пери «1897 г.—февраля 12»; «La Filie») are stored as printed.
  **Field-boundary inconsistency (cosmetic):** 2 of 28 French bracketed titles sit in `title` instead of at the start of
  `description_text`: 1897-98 MSK no. 11 «Тщетная предосторожность (La Filie mal gardée)» and 1904-05 SP «Парижскій рынокъ
  (Le Marché des innocents)». Both still link to the right work (research.production_work). Russian alternative titles
  in brackets («Катарина (Дочь разбойника)», 10 entries) consistently stay in the title. Fix optional; for RG.
- Mechanical check, all 694 list entries: no word mixes Latin and Cyrillic letters (title, description, dates, total).
- **1898-99** (MSK pp. 57-58, SP pp. 48-49; 28 entries): agrees on every reading. Two both-reader differences, both
  checked by Claude on the scan, **database right**: SP no. 17 «соч. Доберваля» (one л; both readers wrote «Добервалля»),
  and SP no. 9 «Л е б е д и н о е о з е р о», letter-spaced with no wider word gap (readers «Лебединоеозеро»; the
  database's «Лебединое озеро» is a fair rendering of a spacing quirk, noted for the typo list only). The print's own
  oddities («1899 г.—г.—января», «Всего 1 разъ» without dash, «П. И Чайковскаго») are stored as printed.
  **Pattern:** two readers can share a wrong reading (Фіаметта 16/18, «карт ,», «Доберваля»). Both-reader agreement is
  a lead, never a finding, until checked on the scan.
- **1899-00** (SP pp. 46-47; MSK p. 55 = the Google Books stand-in; 39 entries): agrees on every reading. Differences
  are conventions (where a bracketed Russian alternative title goes; the database's «--» for a broken dash) and one
  ambiguous mark: SP no. 24 «Всего—2 раза» ends in a mark that could be a comma or a tailed period (checked by Claude at
  4x; reader A comma, reader B and the database period). Left as stored, uncertain; cf. RG's 2026-09-28 ruling on a
  similar 1901-02 mark (kept the period).
- **1900-01** (MSK p. 54, SP pp. 46-47; 36 entries): agrees on every reading. Checked by Claude on the scan, **database
  right** in both: MSK no. 1 «музыка 4-го д. **Щ**имана» (Щ with its tail; both readers «Шимана») and «Балетъ въ 5 д.»
  (a worn д; reader A «5 л.»). Minor and inconsistent across the lists: the database writes some broken dashes «--» and
  others «—» (here 3 cells where both readers saw «--»). Cosmetic; RG may want one convention.
  **Running count (lists): of 5 both-reader disagreements on a reading, 4 were reader errors (Фіаметта 16, «карт.,», «Добервалля», «Шимана») and 1 a database slip («Всго»).**
- **1907-08** (MSK p. 136, SP pp. 131-132; 37 entries): agrees on every reading (bracketed alternative titles placed
  differently by the readers; reader B typed a Latin «I.» for «І.» Байеръ). «Г⁂» on MSK no. 2 stored as RG ruled.
- **1904-05** (SP p. 139 + MSK; diffed): two database slips and one uncertain cell, all checked by Claude on the scan.
  SP no. 14: print «**феграля**» (б for в), database «февраля»: a silent correction like «Всго». **Proposed fix:** store
  as printed; add to genuine_print_typos.md. SP no. 29: print «сюжетъ **г.** Асрейтера и Г. Гауль» (italic г., checked
  at 3x; could conceivably be a squeezed «гг.», never «и.»), database «и. Асрейтера», reader B «гг.». **Proposed fix:**
  «г.» (DB misread). SP no. 15: print «дѣйст?.» ends in a narrow, ambiguous glyph (database «дѣйств.», reader A «дѣйстт.»):
  left as stored, uncertain, for RG. Otherwise agrees.
- **1901-02** (MSK p. 54, SP pp. 46-47; 42 entries): agrees on every reading. Checked by Claude on the scan: SP no. 9 prints
  «Посгавленъ» and «2 д ,» (no period): the database stores both as printed (reader B normalised «Поставленъ»). MSK no. 12
  «?оября 7»: the first letter has a top bar like п and a faint middle bar like н (damaged type, 5x with contrast);
  database «ноября», reader A «поября». Left as stored, uncertain. The print slips «октябри», «Ввего—1 разъ» (SP no. 16)
  and «сентябри 9» (MSK no. 3) are already stored as printed.
- **1902-03** (MSK p. 51, SP pp. 44-45; 40 entries): three silent corrections in the database, all checked by Claude on
  the scan. SP no. 24 print «апрѣлн 13» (database «апрѣля»; reader A saw it). SP no. 29 print «октабря 6» (database
  «октября»; reader B saw it) and «**Ввего**—3 раза» (database «Всего»; both readers saw it). **Proposed fix:** store all
  three as printed; add to genuine_print_typos.md. The print's other slips («1903 г.—ноября 6», «1904 г.—апрѣля 27»,
  «Исполненъ;», «1903—г. апрѣля 27») are already stored as printed.
- **1903-04** (MSK p. 52, SP 3 pages; 38 entries): agrees on every reading; only spacing and one reader's rendering of «Г⁂».
  **Pattern (database):** the transcription kept most print slips as printed («Посгавленъ», «октябри», «сентябри», the
  out-of-season years) but silently corrected some month and «Всего» misprints: «Всго» 1893-94, «феграля» 1904-05,
  «апрѣлн», «октабря», «Ввего» 1902-03. Five so far, all in the dates/total line. **Running count (lists): of 10 both-reader
  disagreements with the database, 5 were reader errors and 5 database slips** (adding 1904-05 «г.» Асрейтера).
- **1911-12** (MSK p. 69, SP pp. 63-64; 36 entries): one database slip, one database-right, both checked by Claude on the
  scan. MSK no. 1 title: print «Аленькі**й** цвѣточекъ» (і + й, as in the 1907-08, 1908-09 and 1910-11 lists), database
  «Аленький» (both readers saw «Аленькій»). **Proposed fix:** store as printed. (raw.event_entry_performance also carries
  both spellings: the Repertoire phase will check which cells print «Аленький».) SP no. 14 «Исполне**ъ**: 1911 г.—ноября 29»
  (н dropped; this italic ъ looks like в): database right, both readers wrote «Исполневъ». The print slips «балатъ» (SP no.
  10) and «Фантастическіи» (MSK no. 6) are already stored as printed.
- **1908-09** (SP pp. 63-65, MSK pp. 70-71; 38 entries): one database slip, one database-right, checked by Claude on the
  scan. SP no. 16 «Пахита»: print «нѣкоторые **нумера** сочинены Минкусомъ», database «номера» (both readers saw «нумера»).
  **Proposed fix:** store as printed (an older form, not necessarily a slip). SP no. 23: print «**Веего**—3 раза»; database
  right, both readers normalised to «Всего». The print's «Адана» (MSK no. 4) is already stored as printed.
- **1909-10** (SP p. 65 + 1, MSK pp. 71-72; 36 entries): one database slip, checked by Claude at 3x. SP no. 9 «Корсаръ»:
  print «(сюжетъ **взятъ** изъ поэмы», database «взять». **Proposed fix:** «взятъ». SP no. 8 «Коненъ-горбунокъ» is a print
  slip the database already stores as printed (reader A normalised it). «балатъ» (SP no. 10) also stored as printed.
- **1910-11** (SP pp. 64-65, MSK p. 71; 37 entries): agrees on every reading; only one reader dropped words or misread
  dots. The print's «балатъ», «феваля», «26,» and the unmatched «Аксакова).» are already stored as printed.
- **1912-13** (SP pp. 69-70, MSK p. 75; 30 entries): two database slips, one database-right, one uncertain; checked by
  Claude on the scan. SP no. 3: print «Императорскихъ **Москвоскихъ** театровъ», database «Московскихъ». SP no. 11 «Лебединое
  озеро»: print «Фантастическій **балатъ**», database «балетъ» (the 1909-10, 1910-11 and 1911-12 lists' «балатъ» are stored as
  printed). **Proposed fix:** both as printed. MSK no. 9 «А· К. Глазунова»: the print has a raised dot; database right.
  MSK no. 5 total: «В?его—9 разъ»: at 6x the second letter looks like the looped «е» more than «с» (reader B «Веего»;
  reader A and database «Всего»). Uncertain, for RG. «Летатъ» (SP no. 17) and «20,» are already stored as printed.

### Ballet lists: summary (all 21 seasons, 694 entries, two blind readers each)

- **Database slips found (11), all checked by Claude on the scan; each awaits RG's ruling:** «Всго» 1893-94 SP 2;
  «феграля» and «г. Асрейтера» (database «и.») 1904-05 SP 14, 29; «апрѣлн», «октабря», «Ввего» 1902-03 SP 24, 29;
  «Аленькій» 1911-12 MSK 1; «нумера» 1908-09 SP 16; «взятъ» 1909-10 SP 9; «Москвоскихъ», «балатъ» 1912-13 SP 3, 11.
  Plus the 1902-03 Repertoire pilot comma (14 Nov). 7 are print slips the transcription silently corrected («Всго»,
  «феграля», «апрѣлн», «октабря», «Ввего», «Москвоскихъ», «балатъ»); 3 are correct printed forms it changed («Аленькій»,
  «нумера», «взятъ» — the short participle, print right); 1 is a plain misreading («и.» for «г.»).
- **Database right, both readers wrong (8):** Фіаметта «18» 1890-91; «карт ,» 1895-96; «Доберваля» 1898-99; «Щимана», «5 д.»
  1900-01 (one entry); «Исполнеъ» 1911-12; «Веего» 1908-09; «А·» 1912-13. Both readers agreeing is a lead, never a finding.
- **Uncertain, for RG's look at the volume:** «Гершеля/Гертеля» 1890-91 MSK 6; «раза,/раза.» 1899-00 SP 24; «?оября»
  1901-02 MSK 12; «дѣйст?.» 1904-05 SP 15; «В?его» 1912-13 MSK 5.
- **Cosmetic, for RG:** 2 French bracketed titles in `title` not `description_text`; «--» vs «—» for broken dashes.
- **No missing or extra entries** in any season once page-break fragments are joined; every printed total was checked by
  the readers against its dates.

### RG's ruling, 2026-12-24: "Keep misprints in the raw layer. We're treating that as the verbatim source."

Applied to the 7 printer's slips the list transcription had silently corrected («Всго», «апрѣлн», «октабря», «Ввего»,
«феграля», «Москвоскихъ», «балатъ»): scan-verified raw JSON edited by `apply_misprints_2026-12-24.py` (each edit must
match once; originals in `outputs/full_reread_audit_2026-12-24/backup_raw_verified_2026-12-24/`), re-parsed with
`parse_productions.py` (the 510 entries / 2,009 dates of the 16 re-parsed seasons are field-identical apart from these
edits), new combined CSV `outputs/ballet_productions_all_2026-12-24/` = the 2026-12-10 set with 6 entry rows and 3 date
rows changed. «октабря 6» and «феграля 25» no longer parse, as with «феваля» (1910-11): their intended dates are in
`LIST_DATE_PRINT_TYPOS` (build_research_model.py), the research-layer home for list-date typos. Trial build first.
Still to put to RG: the 3 correct printed forms the database changed («Аленькій», «нумера», «взятъ») and the misreading
«и.» for «г.» (1904-05 SP no. 29).
**Trial build** (`outputs/full_reread_audit_2026-12-24/trial_misprints/`, control = production 25e25196): load_productions
(new CSV), build_production_credits, link_production_creators, build_research_model. The credit reader took «Императорскихъ
Москвоскихъ» for a staging creator, so the misprinted phrase joined the STOP list beside «Императорскихъ Московскихъ
театровъ» (as «Фантастическіи» did). Trial vs control, all 79 tables: raw.production_entry 6 rows, production_entry_performance
3, research.production 2 (description_text), research.production_date 3 (month_printed; the two unparsed dates matched on
1902-10-06 and 1905-02-25 with a date_correction_note); nothing else differs. Not promoted.

**Lead found on the way (Repertoire phase):** in `pdf/RepertoireTables/ForUpload_1890-91_Repertoire.pdf`, PDF pages 3 and 4
are two photographs of the same spread (printed pp. 10-11, 1-20 Nov 1890); no page shows pp. 8-9 (12-31 Oct 1890), yet
`repertoire_1890-91_pair008` holds 103 events for those dates. To trace: which scan they were read from.
**PROMOTED 2026-12-24 (RG: "Yes, promote").** Backup `outputs/full_run_pre_promote_backup_2026-12-24_list_misprints/`
(md5 25e25196...); `trial_misprints/promote.sh` (hard stops on md5 and open handles); logs
`outputs/full_run/logs/*_list_misprints_2026-12-24.log`; no .wal. New production f6c3996d: identical to the trial in all 79
tables; vs the backup only raw.production_entry 6, production_entry_performance 3, research.production 2,
research.production_date 3 rows. research_dataset.sqlite not rebuilt (republishing is Andy's).

### Correction, 2026-12-24: 1904-05 SP no. 29 «и. Асрейтера» — database right, finding withdrawn

Re-checked by Claude at 8x with autocontrast, beside the italic «И./и» of «М. И. Петипа» (no. 30, same page): the mark is one
u-shaped italic «и» and a period (`evidence_1904-05_SP_no29_i_8x.png`, `evidence_1904-05_SP_no30_italic_i.png`). The
earlier «г.» was a misreading of a 3x crop (reader B's «гг.» likewise). This is RG's 2026-09-28 ruling («и.» printed, a
slip for the initial И.; build_production_credits.py and production_creator_forms.csv already carry it). Not put to RG.
**Revised count (lists): 10 database slips (7 silently corrected misprints, 3 changed printed forms), 9 cells where the
database was right and both readers wrong.** The lesson stands: a 3x crop of small italic type can mislead the checker too.

### RG's rulings, 2026-12-24: three correct printed forms restored ("Yes, as printed", one at a time)

1911-12 MSK no. 1 «Аленькій цвѣточекъ» (title); 1908-09 SP no. 16 «нѣкоторые нумера сочинены»; 1909-10 SP no. 9 «сюжетъ
взятъ изъ». Staged in the verified raw JSON by `apply_printed_forms_2026-12-24.py` (originals in the backup folder);
evidence crops `evidence_*.png`. Trial build and promote together.
**Trial build** (`trial_printed_forms/`, control = production 14f4cbc3, the other session's review promote built on
f6c3996d; the 7 misprints verified present in it first): combined CSV `outputs/ballet_productions_all_2026-12-24b/` (= the
2026-12-24 set with 3 entry rows changed; re-parse of 1908-11 and 1911-12 identical otherwise). Trial vs control, 79
tables: raw.production_entry 3, research.production 3 (list_title / description_text), analysis.production_entry_credit 2
and research.production_credit 2 (role_text carries the printed phrase: «нумера сочинены», «сюжетъ взятъ»; same person and
role). «Аленькій» keeps work 91ca9496. Nothing else differs. Not promoted.
**PROMOTED 2026-12-24 (RG: "Yes, promote").** Backup `outputs/full_run_pre_promote_backup_2026-12-24_list_printed_forms/`
(md5 14f4cbc3...); `trial_printed_forms/promote.sh`; logs `outputs/full_run/logs/*_list_printed_forms_2026-12-24.log`; no .wal.
New production db3626bd: identical to the trial in all 79 tables; vs the backup only the 4 tables above. Ballet-list
corrections from the audit are all applied; remaining list items are the 5 uncertain cells for RG's next look at the
volumes and the 2 cosmetic conventions.

## Repertoire 1890-91 (all 13 images, 1,276 reader cells per reader, two blind readers; DB 1,269 events)

**Scan provenance (issue #97 again).** The For Upload 1890-91 Repertoire PDF has no pp. 8-9 (12-31 Oct 1890): PDF
pages 3 and 4 are both photos of pp. 10-11. pp. 8-9 exist only as `ForUpload_1890-91_Repertoire_002a.jpg`.
`render_repertoire_pages.py` now swaps that JPEG in as `pair008`; the two reads of the duplicate are kept in
`repertoire/reads_excluded/`. Lead for RG: the PDF itself was not changed.

Diff: `outputs/full_reread_audit_2026-12-24/repertoire/diff_1890-91.csv` (season-wide keys; theater, month, day, session).
pp. 8-9 matched the DB except two cells (17 + 24 Oct, below). Every non-trivial disagreement was zoomed on the scan by
Claude (finding aids, not RG's reading).

**DB slips, print confirmed (both readers right unless said):**
1. Wrong or cut title text: 18 Jan Большой «Русскій цирюльникъ» -> print «Севильскій цирюльникъ»; 14 Dec Большой
   «Лейденскій» -> «Іоаннъ Лейденскій»; 22 + 24 Jan Малый «Жена, эт.» -> «Женя, эт.»; 17 Feb Алекс. «Первое декабря
   или именинникъ» -> «или я именинникъ»; 18 Feb Мих. «Вѣда» -> «Бѣда»; 24 Oct Малый «обольстатель» -> «обольститель»;
   12 + 17 Sep Мих. «Разлука также наука» -> «таже»; 21 Nov Мих. «Горячія» -> «Горящія»; 16 Jan Алекс. «ростеть» ->
   «ростетъ»; 21 Dec Малый «случившийся» (modern й) -> «случившійся».
2. Misprints the DB silently corrected (RG's raw-layer ruling says keep them): 23 Jan Алекс. «Ревиаоръ»; 17 Oct Мих.
   «Картинка съ патуры» (12 + 15 Oct print «натуры»); 28 Nov Мар. «Эсмсральда» (reader B only); 13 Feb Малый «Макбстъ»
   (reader B only).
3. Bleed from the next cell: 12, 13, 14, 16 Dec Большой carry the Малый cell's titles in `annotation`; the Большой
   cells print only their own title.
4. Missing «—» (no performance) cells, 7 events: 12, 13, 14 May Алекс.; 2 Feb Алекс. (DB has one unspecified event,
   print has утро and веч. dashes); 27 Apr Мар. веч., Алекс. веч., Мих. утро.
5. Date column (17 date rows x 5 theatres): the DB expands or shortens the weekday, or adds the margin month. Print:
   16 Aug «16 Четв.», 23 Aug «23 Четвергъ.», 20 Sep «20 Четвергъ», 1 Oct «1 Пон.», 8 Nov «8 Четвергъ.», 20 Dec «20 Четвер.»,
   28 Dec «28 Пятница.», 25 Jan «25 Пятница.», 7 Feb «7 Четвергъ.», 12 Feb «12 Вторн.», 14 Feb «14 Четвергъ», 17 Feb
   «17 Воскр.», 18 Feb «18 Понед.», 19 Feb «19 Вторн.», 14 Mar «14 Четвергъ.», 21 Mar «21 Четвергъ.».
6. Accents and punctuation inside titles: 6, 7, 9, 11 Oct Мих. «plaît» -> «plait» (11 Oct also «com» without stop);
   27 Dec Мих. «La Dédicace» -> «La Dedicace»; 21 Dec Мих. stress mark «Са́моруковы» (reader A only); 4 Nov Алекс.
   «вод.» -> «в.»; 2 Feb Мих. «Ma Cousine, com.» -> «com,»; 25 Feb Большой «оп.» -> «оп,»; 26 Feb Мих. «тамъ» -> «тамь»;
   20 Feb Малый «слѣдамъ» -> «слѣдамь»; 22 Feb Малый «др.» -> «др»; 23 Nov Мих. «Цѣпи, др.» -> «др» (reader A only);
   3 Dec Малый «ком.» -> «ком»; 22 Apr Мих. «Tempête» -> «Tempête.» (reader A only); anthem cells 26 Feb + 2 Mar print
   «Гимнъ.» with a stop, the DB has «Гимнъ».

**Database right, readers wrong (zoomed):** 4 Oct Малый «Симфонія, ксм.» (a real misprint); 16 Jan Мар. «Фауетъ»
(the letter reads as е at 4x); 28 Apr Алекс. + 29 Apr Малый full stops; 19 Sep Мар. «3-й актъ бал. Катарина.» (readers
split act from title).

**Convention, not slips (questions for RG only if she wants them):** 8 Sep Большой + Малый: second half of the split
cell has no label, the DB calls it evening (cf. "unlabelled two-session cells stay as printed"); acts of works kept in
the title by the DB («1-й актъ др. Псковитянка», «Актъ бал. Фіаметта», «4-й актъ оп. Жидовка»); 17-21 Mar concerts
in the DB annotation, not as works; «Сцена г. Вейнберга/Горбунова» as a work; banner placement on 14 Nov and 26 Feb;
straight vs curly apostrophes.

**Uncertain, for RG at the volume:** 7 May date «7 Вторникъ.» vs «Вторпикъ.» (reader A; damaged н or п at 3x).

**Not checked cell by cell:** about 37 date rows and 20 title cells where only a final
stop differs.

### Repertoire 1890-91, group 1 (wrong or cut titles): drafted, waiting for RG
`apply_repertoire_1890-91_group1.py`: 12 cells on 6 pages, dry run clean against `outputs/full_run/raw` (title string
only; `_fix_note` added). Evidence: `evidence_rep_1890-91_group1_titles.png` (one tile per cell) and, for tile 7,
`evidence_rep_1890-91_24Oct_obolstitel_8x.png`: at the sheet's zoom the vowel looks like «а», at 8x it is «и».
Every corrected form but «Старое старится молодое ростетъ» already occurs elsewhere in raw. Same wrong forms outside
1890-91, for those seasons' audits: «Горячія письма» 1893-10-06, «Случайно случившийся случай» 1891-12-26.
**RG 2026-12-24: "Yes, as printed".** Trial `outputs/full_reread_audit_2026-12-24/trial_rep9091_g1/run_trial.sh`: control
(production raw) and trial (raw + the 12 fixes), both full chains on copies of production db3626bd, pipeline/ clean at
HEAD. Control v trial (`compare_control_v_trial.txt`): only the 12 cells (raw.event_entry_performance, research.performance
12 each); 7 stray works fold into their printed forms with crosswalk rows (Русскій цирюльникъ, Лейденскій, Жена,
Первое декабря или именинникъ, Разлука также наука, Вѣда…, Севильскій обольстатель); «ростетъ» keeps work id 460f866b;
plus the known role display-tie flips (3 roles, nondeterministic). Production v control also differs by the
small-items session's committed but unpromoted alias folds (ccaa57a: «Джентльменъ», «Ou n'oublie pas»), so a
promotion must be ordered with that session. Not promoted.
**Re-run on production c04caecc (after the small-items promote).** Production v control: only entities.role display-tie
flips (2 roles). Control v trial: the same 12 cells and 7 work folds as before, plus role display-tie flips. Clean; waiting
for RG's "Yes, promote".
**PROMOTED 2026-12-24 (RG: "Yes, promote").** Backup `outputs/full_run_pre_promote_backup_2026-12-24_rep9091_g1/`
(DB c04caecc, parsed/, the 6 raw files); `trial_rep9091_g1/promote.sh` (hard stops on md5, lsof, dirty pipeline/);
logs `outputs/full_run/logs/*_rep9091_g1_2026-12-24.log`; no .wal. New production d0c9292f: identical to the trial in
all 79 tables except entities.role display names (tie flips; every other role column identical); production raw =
trial raw. Backup v new: the 8 tables listed for the trial. Peer session told.

### Repertoire 1890-91, group 2 (misprints the extraction corrected): drafted, waiting for RG
`apply_repertoire_1890-91_group2.py`: 4 cells, dry run clean on production raw (d0c9292f). Evidence
`evidence_rep_1890-91_group2_misprints.png`: 23 Jan Алекс. «Ревиаоръ»; 17 Oct Мих. «Картинка съ патуры»; 28 Nov Мар.
«Эсмсральда» (reader B only); 13 Feb Малый «Макбстъ» (reader B only). The «с» in the last two has no crossbar at all,
so it could be a damaged «е» rather than a wrong sort; as printed it reads «с». Each needs a matching-only row in
`work_title_aliases.csv` so the performance stays with its work.
**RG 2026-12-24: "Yes, as printed".** Aliases + print-typos entries committed (5c927de). Trial
`trial_rep9091_g2/run_trial.sh` on copies of production d0c9292f: production v control only role display ties; control v
trial only the 4 cells (raw.event_entry_performance, research.performance) and research.work.title_note on the 4 works
(«printed «…» on 1 performance(s), read as this work»); every performance keeps its work id. Not promoted.
**PROMOTED 2026-12-24 (RG: "Yes, promote").** Backup `outputs/full_run_pre_promote_backup_2026-12-24_rep9091_g2/`
(DB d0c9292f, parsed/, the 4 raw files); `trial_rep9091_g2/promote.sh`; logs `outputs/full_run/logs/*_rep9091_g2_2026-12-24.log`;
no .wal. New production 47828fe1: identical to the trial in all 79 tables except entities.role display names (tie flips);
production raw = trial raw; backup v new: only the 4 tables listed for the trial. Peer session told.

### Repertoire 1890-91, group 3 (Малый text in four Большой cells): drafted, waiting for RG
`apply_repertoire_1890-91_group3.py`: clears the annotation on 4 Большой cells (12, 13, 14, 16 Dec 1890, p. 14), dry
run clean on production 47828fe1. Evidence `evidence_rep_1890-91_group3_bleed.png`: each Большой cell prints only its
title; the stored annotation is a garbled copy of the Малый cell beside it, whose works are stored correctly.
**New uncertain cell, for RG at the volume:** 16 Dec Малый «Утро съ сюрпризами»: at 6x the first letter has a mark
like a crossbar, so it may print «еюрпризами» (`evidence_rep_1890-91_16Dec_syurprizami_6x.png`); both readers and
the DB read «с». Left as stored.
**RG 2026-12-24: "Yes, clear them".** Trial `trial_rep9091_g3/run_trial.sh` on copies of production 47828fe1:
production v control only role display ties; control v trial only the 4 events (raw.event_entry, analysis.event_entry,
research.event: annotation cleared) plus role display ties. Not promoted.
**PROMOTED 2026-12-24 (RG: "Yes, promote").** Backup `outputs/full_run_pre_promote_backup_2026-12-24_rep9091_g3/`
(DB 47828fe1, parsed/, the touched raw file); `trial_rep9091_g3/promote.sh`; logs `outputs/full_run/logs/*_rep9091_g3_2026-12-24.log`;
no .wal. New production bfcd5348: identical to the trial in all 79 tables except entities.role (5 display-name tie
flips; every other role column identical); production raw = trial raw; backup v new: only the 4 events'
raw.event_entry / analysis.event_entry / research.event rows, plus role ties. Peer session told.

### Repertoire 1890-91, group 4 (missing «—» cells): drafted, waiting for RG
Of the 7 events listed under slip 4, only 3 are slips; the other 4 follow rulings already made.
- **12, 13, 14 May 1891 Александринскій (p. 26, `repertoire_1890-91_p012`): a pipeline bug, not an extraction slip.**
  The raw already has all three cells as closed days (positions 15-17). `parse_and_validate.py`'s
  `_REPERTOIRE_FABRICATED_SESSIONS` drops positions 15-17 of p012. That entry was written for the *old* raw of this page
  (three fabricated "26 -" rows; known_issues, the addendum on the p012 phantom rows). Issue #70 rebuilt the page on
  2026-09-17 (14 -> 30 sessions), the fabricated rows disappeared, but the position-keyed drop stayed and now deletes
  three real cells. Evidence `evidence_rep_1890-91_group4_p012_alex.png`: the Александринскій row prints a dash in all
  six cells, 7-15 May. No other position-keyed repair table has a 1890-91 entry; the only other drop table
  (`_REPERTOIRE_DUPLICATE_SESSIONS`) does not fire on its two pages (both are column-wise-sourced, so position-keyed
  rules are skipped).
  Fix drafted as `group4_retire_p012_fabricated_drop.patch` (empties the table, with a comment; pipeline/ not touched
  yet). Dry run on production raw: p012 27 -> 30 events, the three Александринскій closed days restored, nothing else
  on the page changes.
  **Side effect: DB event ids on p012 shift.** The parser numbers events after the drop, so the DB's p012__s015..s027
  are raw positions 18-30; after the fix ids = raw positions again (s015-s017 = the restored days, the old s015..s027
  become s018..s030, including the Moscow Большой ballet events 7-15 May). Every table holding these ids is rebuilt from
  raw by the chain; no curation file, ledger or doc in the repo cites a p012 event id (grep). Artifacts built earlier
  from the DB (Dancer Tracker etc.) would carry the old ids until regenerated.
- **Not slips, no change (RG's earlier rulings, known_issues #151 follow-ups 20-21):** 2 Feb 1891 Александринскій
  (both halves print a dash; one closed-day session is the convention, and fu 21 names this very cell "No change");
  27 Apr 1891 Маріинскій evening, Александринскій evening, Михайловскій morning (half-dash cells: the performance half
  carries its slot, "the printed dash halves are NOT added as sessions").
**RG 2026-12-24: "Yes, restore them".** Parser fix committed (f4fc640; pushed by the peer session with 798e2dc).
Trial `trial_rep9091_g4/run_trial.sh` on copies of production cab55221 (after the peer's glued-joins promote), same raw,
control = parser before f4fc640 (copy in `trial_rep9091_g4/oldparser/`, tenure-CSV path pinned), trial = f4fc640:
production v control only role display ties; control v trial, with p012 ids s015+ mapped to s018+: raw.event_entry and
analysis.event_entry_date_check +3 rows (the three days, dates verified); analysis.event_entry and research.event: the
three `synthesized_gap` not-captured rows the pipeline had made for these days become the three printed closed days
(event count unchanged, 36,262); every other p012 row identical apart from its id; performance, work_link,
production_date, events_with_dancers unchanged after mapping; roles identical apart from display_name; person_link 0
shift. Not promoted. `promote.sh` ready (backs up first).
**PROMOTED 2026-12-24 (RG: "Yes, promote").** Backup `outputs/full_run_pre_promote_backup_2026-12-24_rep9091_g4/`
(DB cab55221, parsed/, quality_flags.csv; raw unchanged); `trial_rep9091_g4/promote.sh`; logs
`outputs/full_run/logs/*_rep9091_g4_2026-12-24.log`; no .wal; person_link 0 shift. New production fa1111f2: identical to
the trial in all 79 tables except entities.role (6 display-name tie flips; every other role column identical); backup v
new: the same 9 tables as control v trial. research.event 36,262; p012__s015-s017 = Александринскій 12-14 May,
no_performance. The peer session could not be told (its socket was gone and no other session was running).
Aside: `outputs/full_run/parsed/` holds three stale " 3" copies dated 2 Nov (sync duplicates; not read by the build),
left alone.

### Repertoire 1890-91, group 5 (date-column text): drafted, waiting for RG
`apply_repertoire_1890-91_group5.py`: 16 date rows (slip 5 said 17; the list has 16), 87 sessions on 9 pages; only
`date_text` changes, to the printed form, on every session of the row. Dry run on production fa1111f2: 87 edited, every
stored form found on exactly the listed positions. Each date cell zoomed on the scan by Claude
(`evidence_rep_1890-91_group5_dates.png`, rotated date strips); all 16 confirm the readers.
- Weekday expanded or shortened: 1 Oct «1 Пон.» (DB «1 Понед.»); 28 Dec «28 Пятница.» (DB «28 Пятн.»); 12 Feb
  «12 Вторн.» (DB «12 Вторникъ»); 17, 18, 19 Feb «17 Воскр.», «18 Понед.», «19 Вторн.» (DB full words); 20 Dec
  «20 Четвер.» (DB «20 Четвергъ.»; the stop is faint, at the fold); 7 Feb «7 Четвергъ.» (DB «7 Четвер.»).
- Final «ъ» dropped by the DB: 23 Aug, 8 Nov, 14 Mar, 21 Mar «Четвергъ.»; 20 Sep «20 Четвергъ» (no stop, cell full).
- Month taken from the running head above the table: 16 Aug «16 Четв.», 25 Jan «25 Пятница.», 14 Feb «14 Четвергъ»
  (no stop). Each page has a row in `all_page_headers.csv`, so the date still resolves; the trial checks date_undate.
- The weekday check matches by prefix (`validate_performance_dates._parse_dow`), so «Пон.», «Четв.», «Четвер.» parse.
**RG 2026-12-24: "Yes, as printed".** Trial `trial_rep9091_g5/run_trial.sh` on copies of production fa1111f2 (9 raw
files changed, 87 edited): production v control only role display ties; control v trial only the 87 sessions' date text
(raw.event_entry and analysis.event_entry `date_text`, research.event `date_verbatim`) plus role display ties.
date_undate, `date`, date_confidence, the date check and every other column identical, so no date moved; person_link 0
shift. Not promoted; `promote.sh` ready (backs up the DB, parsed/, quality flags and the 9 raw files first).
**PROMOTED 2026-12-24 (RG: "Yes, promote").** Backup `outputs/full_run_pre_promote_backup_2026-12-24_rep9091_g5/`
(DB fa1111f2, parsed/, quality_flags.csv, the 9 raw files); `trial_rep9091_g5/promote.sh`; logs
`outputs/full_run/logs/*_rep9091_g5_2026-12-24.log`; no .wal; person_link 0 shift. New production aa891509: identical to
the trial in all 79 tables except entities.role (7 display-name tie flips; every other role column identical);
production raw = trial raw; backup v new: only the 87 events' date text (raw/analysis event_entry, research.event),
plus role ties. No other session was running, so no peer was told.

### Repertoire 1890-91, group 6 (accents and punctuation inside titles): drafted, waiting for RG
`apply_repertoire_1890-91_group6.py`: 13 edits on 6 pages (one field of one work each); dry run clean on production
aa891509. Each cell zoomed on the scan by Claude (`evidence_rep_1890-91_group6.png`).
- **Titles as printed (5 works, 8 cells):** «Votre Fille s’il vous plait» (6, 7, 9, 11 Oct; the work is never printed
  with «plaît», so its title becomes «plait», no alias); «La Dedicace» (27 Dec; «Député» in the same cell keeps its
  accents); «Гдѣ тонко тамь и рвется» (26 Feb утро, ь at 8x); «По кровавымъ слѣдамь» (20 Feb). The last three keep
  their works through 3 alias rows drafted in `group6_aliases_pending.csv` (appended to work_title_aliases.csv only
  on RG's yes, as in group 2).
- **Genres as printed (6 cells):** «в.» (4 Nov Алекс. веч., Бѣда отъ нѣжнаго сердца), «com,» (2 Feb Мих., Ma Cousine),
  «оп,» (25 Feb Большой веч., Балъ-маскарадъ), «др» (22 Feb Малый, Рюи Блазъ), «ком» (3 Dec Малый, Виндзорскія
  проказницы), «com» (11 Oct, Votre Fille). Each form already occurs elsewhere in raw. Work identity keys on art form +
  script (`build_entities._identity_genre`), so «в.»/«вод.» and «com,»/«com.» stay one work.
- **Held, uncertain at 8x (for RG at the volume):** 21 Dec Мих. «Са́моруковы» (a mark over the а: stress mark or
  speck; reader A only); 23 Nov Мих. «Цѣпи, др» (a faint dot where the stop would be; reader A only).
- **Convention question, not drafted:** genre-less titles printed with a final stop: «Гимнъ.» (26 Feb + 2 Mar, 17
  cells; corpus-wide the DB has «Гимнъ» 150, «Гимнъ.» 14) and «Un Crâne sous une Tempête.» (22 Apr). Changing only the
  audited cells would make the corpus less consistent; for RG's ruling separately.
**RG 2026-12-24: "Yes, as printed".** Aliases + print-typos entries committed (39e564f). Trial `trial_rep9091_g6/run_trial.sh`
on copies of production aa891509 (6 raw files, 13 edited): production v control only role display ties; control v trial
only the 12 performances (raw.event_entry_performance, research.performance), the work «Votre Fille s’il vous plait»
(entities/research.work title) and title notes on the 3 aliased works (research.work); every performance keeps its
work id, research.work 3,098 both; roles identical apart from display_name; person_link 0 shift. Not promoted;
`promote.sh` ready (backs up the DB, parsed/, quality flags and the 6 raw files first).
**PROMOTED 2026-12-25 (RG "Yes, promote"):** production aa891509 -> c5209bc3. Backup
`outputs/full_run_pre_promote_backup_2026-12-24_rep9091_g6/`. No .wal; person_link 0 shift; the 6 production raw files
are byte-identical to trial_raw. New production v trial: only entities.role display ties (roles identical apart from
display_name). Backup v new production: entities.work 1, research.work 4, raw.event_entry_performance 12,
research.performance 12, entities.role 2 (display ties) — as the trial predicted.

## Repertoire 1891-92 (12 spread images, pp. 2-25; two blind readers each; read 2026-12-25)
`p003` (pp. 3, 30 Aug-10 Sep) has no PDF page of its own in the manifest (#73 hand transcription); it is the lower half
of the `pair002` image, so it was read with it. Diff `outputs/full_reread_audit_2026-12-24/repertoire/diff_1891-92.csv`:
276 rows (DB 1,238 cells; readers 1,242 each). Every both-reader difference below was zoomed on the scan by Claude
(checked by Claude, finding aids for RG). Production c5209bc3. No receipts are printed this season.

### Group 1 (titles misread; 5 of them split a work) — `evidence_rep_1891-92_group1_titles.png`
- **23 Oct Александринскій: third work missing.** Print «Ваалъ, ком. / Бѣда отъ нѣжнаго сердца, вод. /
  Фотографъ-любитель, ш.»; DB has only the first two (pair006 s055).
- **Splits a work** (the DB form is its own research.work):
  - «Шато-икемъ» 8 + 22 Oct Малый (DB «Шато-нѣмъ», work 80754a60; the printed form joins «Шато-Икемъ», 9b8f863e).
  - «Эсклармонда» 26 + 31 Jan, 6 + 9 Feb Маріинскій (DB «Эскларманда», work 61896c60 v «Эсклармонда» 3d8a2a96).
    DB has 5 more «Эскларманда» cells in 1892-93..1896-97: lead for those seasons' re-reads.
  - «Замшевые люди» 28 + 30 Oct, 4 Nov Михайловскій (DB «Замшевыя»; the 25 Oct + 12 Nov cells already «Замшевые»).
  - «Гамлетъ Сидоровичъ и Офелія Кузминишна» 29 Dec Александринскій (DB «Офеля Кузьминишна»; the з is broken, prints
    like а; the 5 other cells of this title are «Офелія Кузминишна»).
  - «Не все коту масляница» 30 Sep, 4 + 7 Oct Александринскій (DB «масленица»). Note: «масленица» (39 cells,
    1891-92..1909-10) and «масляница» (4) are two research.works; whether other seasons print «масленица» is unchecked.
- **Same work, letters only:** «Василиса Мелентьева» 16 Oct Александринскій (DB «Мѣлентьева»; the print has е with a dot
  above it, stress mark or speck, like group 6's held «Саморуковы»); «Уголокъ Москвы» 6 Dec (DB «Уголок»); «Евгеній
  Онѣгинъ» 17 Nov Большой (DB «Евгений»); «Случайно случившійся случай» 26 Dec Малый (DB «-ийся»); «Фотографъ-любитель»
  27 Apr (DB no hyphen; the hyphen prints as a broken dot); note «Bénéfice de M-lle Balletta.» 6 Apr (DB «Balietta»).

### Group 2 (genres and punctuation as printed)
- Genre missing in DB: «Виндзорскія проказницы, ком.» 9 Dec, «Семь бѣдъ—одинъ отвѣтъ, ком.» 13 Dec, «Заварила кашу—
  расхлебывай, фарсъ.» 17 Dec (all Малый).
- «фарсъ.» where DB has «фарс.»: 26 Sep, 13 Feb, 14 Feb Малый.
- «Въ такую ночь!...,» (three dots) 29 Jan Михайловскій and 4 Feb Александринскій; 23 + 31 Jan print «!..,» as stored.
- «Лѣтнія грезы, ком» 16 Feb (no stop); «Die Ehre, Schausp,» 20 Mar (comma).

### Group 3 (misprints silently corrected; keep as printed per RG's raw-layer rule)
- 27 Feb Михайловскій «On ne badine pas avee l'amour» (DB «avec»; the a of «badine» is broken too).
- 19 Apr Михайловскій «Les Ou riers» (a blank where the v should be; DB «Ouvriers»). How to store a dropped letter is
  RG's call («Les Ouriers», «Les Ou riers», or keep «Ouvriers» and note it).

### Group 4 (date-column text): 18 rows, 93 sessions, all confirmed on rotated strips
Month from the running head: 16 Aug «16 Пятн.», 17 Nov «17 Воскрес.», 30 Dec «30 Понед.», 7 Apr «7 Вторникъ.»,
15 Apr «15 Среда.» (1 session). Final «ъ»: 3 Oct, 14 Nov, 21 Nov, 28 Nov «Четвергъ.». Weekday form: 8 Sep «8 Воскрес.»
(DB «Воскресъ.»), 8 Mar «8 Воскрес.» (DB «Воскр.»), 22 Mar «22 Воскрес.» and 3 May «3 Воскрес.» (DB «Воскресенье»).
No final stop printed: 10 Sep, 10 Mar, 17 Mar, 24 Mar «Вторникъ»; 30 Jan «30 Четвергъ».

### Group 5 (sessions and a banner)
- 1 Oct Александринскій: one unlabelled cell; DB `morning` (pair004 s002). Should be unspecified.
- 13-16 Feb: «Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.» prints once, as a band above the
  13 Feb утро row, over the split 13-16 Feb block. DB has it on no cell (the 14 Nov band is stored on that day's утро
  cells). Scope (13 Feb only, or every утро 13-16 Feb) is a reading; RG's call.
- Not proposed (#151 fu20-21 convention, dash halves not added): 28 Dec Маріинскій/Большой/Малый and 4 Jan Большой
  evening dashes are absent, as the convention says; but the DB does hold the 28 Dec and 4 Jan Александринскій and
  4 Jan Малый evening dashes. Inconsistent, harmless; for RG only if she wants one rule applied everywhere.

### Cleared (reader-only or convention)
Unlabelled split cells (26-29 Dec, 30 Dec-4 Jan, 9-10 Feb) keep morning/evening as stored (RG 2026-10-29, rule-separated
cells). Reader A's missing French final stops (19 Sep-6 Oct, 10 cells) are reader slips (B and DB agree). Straight v
curly apostrophes mix in the DB (cosmetic). «Сцена г. Горбунова.» is a work on some days, a note on 2 Oct and 9 Jan
(inconsistent, cosmetic). Reader-only damaged-type readings («Бспышка», «Зпмняя», «отцевь», «Amoureusc», «com,» 25 Apr)
are broken sorts; DB keeps the intended letters, as in earlier seasons.
**RG 2026-12-25: "Do all Group 1-5 items that don't require my input and ask me about what does."** Applied
(`apply_repertoire_1891-92.py`, 125 edits on 13 pages: 93 date cells, 29 title/genre fields, the missing 23 Oct work,
the Balletta note, 1 Oct session -> unspecified; «avee» alias 0d1e223). Trial `trial_rep9192/run_trial.sh` on copies of
c5209bc3: production v control only role display ties; control v trial only these cells, plus three splits closed
(Шато-нѣмъ -> Шато-Икемъ, Замшевыя -> Замшевые люди, «Офеля Кузьминишна» -> «Офелія Кузминишна», all in
entities.work_id_crosswalk); research.work 3,098 -> 3,095. Эскларманда (5 cells in later seasons) and «масленица»
(other seasons) keep their works. Side effect: the «Въ такую ночь» work's canonical title becomes «Въ такую ночь...»
(the 1893-94 form now prints 4 times v «!..» 3, «!...» 2; same work id). Roles identical apart from display_name;
person_link 0 shift. **PROMOTED 2026-12-25:** c5209bc3 -> 016d26d1; backup
`outputs/full_run_pre_promote_backup_2026-12-25_rep9192/`; no .wal; new production = trial apart from role display ties;
production raw = trial raw. No other session was running.
**RG 2026-12-25 on 19 Apr: «Les Ou riers» (gap).** Not yet applied (next batch, with an alias).

**1891-92 rulings batch (RG 2026-12-25 / 12-29), TRIAL 2026-12-29** -- `apply_repertoire_1891-92_rulings.py` (a582603), 10 edits on 4 pages, trial `outputs/full_reread_audit_2026-12-24/trial_rep9192r` from production 016d26d1:
- 19 Apr Михайловскій «Les Ouvriers» -> «Les Ou riers» as printed (RG: "«Les Ou riers» (gap)"); alias keeps it in work 7638e534.
- 13 Feb 1892 утро, five theatres: annotation «Безплатные-утренніе спектакли для воспитанниковъ учебныхъ заведеній.» (RG: "13 Feb утро only"; 14-16 Feb left unannotated).
- Closed evenings recorded verbatim (RG 2026-12-29: "yes, I want to record closed sessions verbatim. Store them as closed evenings."): the dash in the evening half of a split cell becomes its own no_performance evening event, appended at the end of the page (no id shifts): 28 Dec 1891 Маріинскій, Большой, Малый (pair012 s113-115), 4 Jan 1892 Большой (pair014 s113). Evidence: evidence_rep_1891-92_28Dec_dash_halves.png. This REVERSES the "dash halves not added" note in known_issues #151 follow-up 20, which was Claude's own unasked convention, not RG's.
- Alias «Не все коту масляница» -> «масленица»: 7 cells (1891-92) join work 7df090c9.
- Trial result: only the intended rows change (+4 events, 5 annotations, 1 title, the масляница fold); role display ties aside; 0 person-link shift.
- **PROMOTED 2026-12-29** (RG "Yes, promote"): production 016d26d1 -> 349f2d39; backup `outputs/full_run_pre_promote_backup_2026-12-29_rep9192r`. No .wal; 0 SHIFT; production raw == trial raw; new production v trial: entities.role display ties only (other role columns identical); backup v new production: exactly the trial's changes. known_issues #151 follow-up 20 annotated with the reversal; its 25 `D_halfdash` cells in other seasons still to do.

**Closed halves, corpus-wide (RG 2026-12-29: "All 22 now"), TRIAL 2026-12-29** -- `apply_closed_halves_corpus.py`, trial `outputs/full_reread_audit_2026-12-24/trial_halves` from production 349f2d39.
- RG's ruling ("record closed sessions verbatim") applied to the rest of the October half-dash list (`docs/eval/title_check_2026-10-10/align/halfdash_slots.csv`, known_issues #151 fu20): 22 cells outside 1891-92. Every cell looked at on the scan by Claude.
- 21 of the 22 need a session; 1892-93 Малый 21 Nov 1892 already stores its dark evening (added in fu20). One more cell of the same kind found on the scan: 1903-04 Большой 6 Dec 1903 («Корсаръ» above, dash below; raw had only the morning). So 22 sessions on 13 pages, appended at the end (no id shifts; ids = raw positions checked on all 13 pages).
- 20 closed evenings, 2 closed MORNINGS (dash above, bill below): 1890-91 Михайловскій 27 Apr 1891; 1898-99 Новый 29 Dec 1898. RG's words cover recording closed sessions verbatim; the morning half is treated the same way -- shown to RG. Evidence: evidence_closed_halves_mornings_and_6Dec1903.png.
- Trial result: +22 events in raw/analysis/research (all no_performance, 0 works, no receipts, date verified), nothing else changed (role display ties aside); research.event 36,266 -> 36,288; 0 person-link shift.
- **PROMOTED 2026-12-29** (RG "Yes, promote all 22", which covers the 2 closed mornings and the 6 Dec 1903 Большой cell): production 349f2d39 -> 84a8b388; backup `outputs/full_run_pre_promote_backup_2026-12-29_halves` (DB + the 13 raw pages). No .wal; 0 SHIFT; production raw == trial raw; new production v trial: entities.role display ties only (other role columns identical); backup v new production: exactly the 22 events. research.event 36,288.
- Tangents noted, not chased: the rendered 1894-95 and 1895-96 PDFs each have one page the database does not map (`..._UNMAPPED.jpg`); for the re-read of those seasons.

## Repertoire 1892-93 (12 spread images, pp. 2-25; two blind readers each; read 2026-12-29)
RG 2026-12-29: "Yes, start 1892-93". Diff `outputs/full_reread_audit_2026-12-24/repertoire/diff_1892-93.csv`: 663 rows,
run on a copy of the reads with the readers' fold-hidden day numbers mapped («[2]7» -> 27 etc.; 50 presence rows -> 0).
Every both-reader difference and every reader split was zoomed on the scan by Claude (checked by Claude, finding aids
for RG). Production 84a8b388. Fold-hidden receipts: all 32 equal RG's Binding Fold Log readings.

### No-ruling items: `apply_repertoire_1892-93.py` (bf81af8), 468 edits on 12 pages
- **Dates (393 sessions, 66 rows):** the running-head month was written into date_text on 24 rows (16 Aug-1 Sep,
  24 Oct-12 Nov, 6 Feb, 2 Apr, 3 May: «16 Августа. Воскр.» -> «16 Воскр.»); the rest are the printed weekday form
  («Четвергъ.» for «Четверг.», «Воскрес.» for «Воскресенье», stops present/absent as printed).
- **Receipts (29):** digits 25 Sep Мих. 1425 (DB 1495), 4 Oct Большой 2322 (2332), 22 Oct Малый 36 к. (30), 26 Oct
  Малый 852 (853), 28 Nov Мих. 50 к. (59), 18 Dec Алекс. 44 к. (41), 4 Jan Малый 982 (582), 12 Jan Мар. 90 к. (50),
  28 Dec Мар. 2946 (2916; a broken 4), 17 Sep Мар. «70 к.» missing; «1660 р.», «1672 р.» (DB «— к.»); misprint
  «2334 р. 95 н.»; the rest stops as printed; 11 Apr Малый «783 р 9 к.» as on RG's fold-log card.
- **Titles that joined the right work (8 works folded, research.work 3,094 -> 3,086):** «Шато-икемъ» (DB «-инкемъ»,
  «-нисемъ», «-иксемъ»), «Эсклармонда» x4, «Ирэнъ» x7 (DB «Иренъ», «Иранъ»), «Сѣти Фенизы» x3 (DB «Фенины»),
  «Отъ преступленія къ преступленію» x2 (DB «въ»), «Послѣдній день Бельсаруссура» (DB «Вельсаруссура»), «Tête-à-tête»
  (DB «Тэте-а-тэте»), «Лоэнгринъ» (DB «Лозигринъ»), «Графъ де Ризооръ» (Sardou's Rysoor; DB «Ризоръ»), «Женихъ изъ
  долговаго отдѣленія».
- **Wrong work:** 21 Apr Малый second work is «Предложеніе, ш.» (DB «Шато-иксемъ, ком.»).
- **Missing works (appended at the end of the cell):** 3 Nov Малый «Перекати-поле, карт.» (printed first); 15 Jan Мих.
  «Женитьба, ком.» (printed first); 4 Apr Алекс. утро «Дивертис.» (was inside Трактирщица's genre «ком. Дивертис.»).
- **Misprints kept (aliases keep the works):** «Дочь фараопа.», «монстою», «raisonable» (visible above the fold;
  RG's fold-log card types «raisonnable»), «Benéfice de M-r Andrieu.», «95 н.».
- **Expansions undone:** «Уверт. и 3-е д. оп. Русланъ и Людмила» (DB «Увертюра»), «опер.» (DB «оперетта»),
  «репетиція» (DB modern «репетиция»), «прол.» (DB «пров.»), «Азъ и фертъ», «Не бывать бы счастью...», dashes without
  spaces («Заварила кашу—расхлебывай», «Свои люди—сочтемся», «Перемелется—мука будетъ»), «монетой» (4 Feb).
- **Genres/notes as printed:** «фарсъ.» x6, «феерія.» x3, «драм. легенда.» x2, «com -vaud.»; no stop on «ком» x3,
  «оп», «др», «бал», «сц», «вод»; note stops (Dumény., Bruck., Joumard., Josset., Lagrange.; Deshayes without);
  27 Jan Малый note «Бенефисъ г. Садовскаго» added (lower half in the fold; stop unseen).
- Aliases (6 rows, bf81af8) and one code line (807aedd: «Уверт.» is excerpt vocabulary, like «увертюра»; the only
  such cell in the corpus) keep every cell in its work and discipline.

### Trial (`outputs/full_reread_audit_2026-12-24/trial_rep9293`, third run; first two in first_run/, second_run/)
Second run: production v control role display ties only. Third run (with the receipts row below): the control chain
stopped at build_research_model because the row matched no production entry, so production v trial was compared
directly (production = control apart from role display ties); the 12 differing tables and their row counts match the
second run's control v trial exactly. Control v trial: only 1892-93 rows, plus the canonical genre of the
«Заварила кашу—расхлебывай» work («фарсъ.» now outnumbers «ф.»), which rewrites discipline_basis text on 21 cells in
other seasons (discipline unchanged). research.work 3,094 -> 3,086 (8 folds, 0 new); research.performance +3; events
unchanged (36,288); no discipline or company changes; season_stat_check 1892-93 receipts: SP 919,364.11 -> 919,325.15 р.,
Moscow 469,210.78 -> 469,599.84 р. Roles identical apart from display ties; person_link 0 SHIFT.
8 Sep 1892 Мар. «2334 р. 95 н.» (s091): the raw edit restores the printed «н.», which the parser would read as 2334 р.;
a receipts_print_typos row keeps 2334.95 in the research layer (trial: 233495, corrected_print_typo). The row waits in
`receipts_print_typos_1892-93_pending.csv` and is appended to `pipeline/research_corrections/receipts_print_typos.csv`
at promotion, because the build rejects a row that matches no entry.
- **PROMOTED 2026-12-29** (RG "Yes, promote"): production 84a8b388 -> 2e8f5bf0; backup
  `outputs/full_run_pre_promote_backup_2026-12-29_rep9293` (DB, parsed/, quality_flags, the 12 raw pages, receipts CSV).
  Receipts row appended to `receipts_print_typos.csv` (pending file retired). No .wal; 0 SHIFT; production raw == trial
  raw; new production v trial: entities.role display ties only (other role columns identical); backup v new production:
  the same 12 tables as production v trial. s091 233495 corrected_print_typo; research.work 3,086, event 36,288,
  performance 33,452.

### Not changed
- **RG's call:** 26 Aug and 11 Apr date_text (month added, weekday end in the fold: «26 Ср…», «11 Вос…»;
  `evidence_rep_1892-93_fold_dates.png`); 16 Mar Мих. «Les Amants l gitimes» (`evidence_rep_1892-93_16Mar_legitimes.png`).
  **Ruled 2026-12-29:** dates "Complete weekday": «26 Среда.» and «11 Воскрес.» (the season's commonest Sunday form;
  26 Aug 1892 o.s. = Wednesday, 11 Apr 1893 o.s. = Sunday), month removed (`apply_repertoire_1892-93_rulings.py`).
  «l gitimes»: "As «légitimes» with the e poorly printed" -- raw keeps «Les Amants légitimes»; no change.
  Trial `outputs/full_reread_audit_2026-12-24/trial_rep9293r` (from production 2e8f5bf0; production stands in for the
  control): only the 10 date rows change (raw/analysis/research), dates unchanged (1892-08-26, 1893-04-11), 11 Apr
  date_confidence no_weekday -> verified; role display ties aside; 0 SHIFT.
  **PROMOTED 2026-12-29** (RG "Yes, promote"): production 2e8f5bf0 -> b5028590; backup
  `outputs/full_run_pre_promote_backup_2026-12-29_rep9293r`. No .wal; 0 SHIFT; production raw == trial raw; new
  production v trial: entities.role display ties only (other role columns identical); backup v new production: the
  10 date rows (+ date_check 5, role display ties). 1892-93 has no open RG questions left.
- **Final-stop question (RG "Not now", 1890-91):** stops after bare titles and scope lines («Гимнъ.» x9, «Сцена г.
  Горбунова.», «...Зорайя.», «...Дочь фараона.», «...Бригадиръ.», «Симфоническій концертъ.», «...поэмѣ.»).
- **Volume-check list:** 6 Dec Малый «Синичкинъ» or «Сиппчкинъ»; 14 Dec Мих. 1221 or 1224 р. (same broken glyph as
  28 Dec's 2946); 3 Jan Алекс. «Ісаннъ» and 14 Dec Большой «Іоаннъ» (broken о?); 27 Oct date stop; 18 Mar Мих.
  «640 р. 37 к» stop; 31 Mar «ком» stop; 20 Sep «Паяда»; 30 Sep «Перекати поле» hyphen.
- **Fold-hidden, kept:** 20 Feb Мих. «La Soucoupe» and 11 Apr Малый «Чудовище» (letter tops consistent); 20 Feb Алекс.
  third work (RG's card: "missing third production"; nothing visible).
- Representation, not errors: readers normalising scope lines; «Гимнъ» stored as a work on some days and a note on
  others (as in 1891-92); straight v curly apostrophes; «Конекъ-горбунокъ. бал.» and «Робертъ и Бертрамъ бал.»
  (punctuation the title + genre fields cannot hold).

## Repertoire 1893-94 + 1894-95 (one batch; 12 + 9 spread images and 1894-95 p. 18; two blind readers each; read 2026-12-29)
RG 2026-12-29: "first commit and push, then do the two-season batch" (questions still go season by season). 1894-95
printed p. 18 (28 Apr-7 May 1895, raw page `repertoire_1894-95_p008`) is the render's `pdf008_UNMAPPED.jpg`, so no page
is missing. Diffs `outputs/full_reread_audit_2026-12-24/repertoire/diff_1893-94.csv` (506 rows) and `diff_1894-95.csv`
(303). New this batch: every diff row was scan-checked by checker agents (brief `repertoire_checker_brief.md`; per-row
verdict, confidence and crop in `outputs/.../repertoire/check/checked_9394_9495.csv`, 809 rows), and Claude re-zoomed
the one-reader, low-confidence, ballet and fold cells (checked by Claude; finding aids for RG). Production b5028590.

### No-ruling items: `apply_repertoire_1893-94.py` (326 edits, 12 pages) and `apply_repertoire_1894-95.py` (218, 9 pages)
- **Ballet / memorial bills:** 17 + 22 Feb 1894 Маріинскій, «Спектакль въ память П. И. Чайковскаго.», print five scope
  lines: «1-е д. оп. Орлеанская дѣва.», «Аріозо изъ оп. Опричникъ.», «2-я карт. 1-го д. оп. Пиковая дама.», «2-е д.
  бал. Лебединое озеро.», «Коронаціонная кантата.». Stored as four whole works («Лебединое озеро, бал.» etc.) with the
  cantata inside the note. Now act excerpts of their parents (Лебединое озеро act 2 only) + the cantata as a work.
  21 Sep 1894 Большой «3 е д. балета Коппелія.» (no hyphen; stored «3-е»). 30 Apr 1895 Большой «Копекъ-горбунокъ».
- **Dates (51 date rows):** running-head month written into date_text (24 Oct, 3 Dec 1893, 4 Feb 1894; 6 Jan,
  11-21 Apr 1895); weekday forms as printed («Четвергъ.» for «Четверг.»/«Четвергь.», «Понедѣльн.» for
  «Понедѣльникъ.», «Пятница.» for «Пятн.», «Воскрес.» for «Воскресенье/Воскресеніе», «11Пятница.», «24Четвергъ.»,
  «28Суббота.», stops as printed). 8 Mar 1894 «8 Вторни…» runs into the fold: «8 Вторникъ.», as RG ruled for 1892-93
  ("Complete weekday"; DB «8 Вторн.» contradicted the visible «и»).
- **Receipts:** digits 16 Dec 1893 Мар. 2946 (DB 2916), 25 Jan 1894 Алекс. 1045 (1015), 2 Nov 1893 Алекс. 933 (922;
  tops above the fold rule); «— к.» removed where only roubles are printed (17); «к.» restored (15; 4 Oct-22 Nov
  1893 Малый and Мар.); stops and commas as printed. Five print forms the parser misreads («2897 р, 45 к.», «1375 р, 40
  к.», «1207 р, 4 к.», «3598 р. 50 к,», «1581р. 54 к.») keep their value through rows in
  `receipts_print_typos_1893-95_pending.csv`, appended to `pipeline/research_corrections/receipts_print_typos.csv` at
  promotion (the build rejects a row that matches no entry).
- **Titles (23 misread works fold into the right ones):** «Кручина» (DB «Родина»), «Аррія и Мессалина» x6 (DB «Арія»,
  «Орія»), «Смерть Пазухина» x2 (DB «Назухина», «Паахина»), «Не пойманъ—не воръ» x4 (DB «поймать —»), «Беззаботная»,
  «Бѣдовая дѣвушка», «Бѣшеныя деньги» / «Это мой маленькій капризъ» (DB «Вѣшеные», «То»), «Въ родномъ углу» x2,
  «Горящія письма», «Предразсудки», «Ворона въ павлиньихъ перьяхъ» x6, «Венецейскій истуканъ» x2, «Левъ Гурычъ
  Сипичкинъ» (DB «Гуръчъ»), «Джамилэ» x2, «Ирэнъ» x4, «Шашки», «Бэби» x4 (DB «Бѣби»), «Стряпчій подъ столомъ»,
  «Маіорша», «На тотъ свѣтъ», «Въ чужомъ пиру похмѣлье», «Le Feu au Couvent», «La Marieuse» x2, «Le Tattersall brûle!»
  x4, «Giovanni di Leïda» x2, «L'Eté de la St. Martin» x4, «Чѣмъ ушибся», «Женихъ изъ долговаго отдѣленія», «Ссора ...
  съ Иваномъ», «Горячсе» etc. kept below.
- **Genres:** «Les Corbeaux, pièce., pièce» x4 -> «pièce.»; «Спорный вопросъ, др.» x3 (DB added «ш.»/«ком.»);
  «Брантмейстеръ, др. эпиз.»; «др. эт.» (DB «др. вт.»); «Lustp.» x2; «Русланъ и Людмила, оп.» (genre dropped); «Рай
  земной, ком.» (broken о; DB «к.-м.»); «Она жизнь поняла..., драм. эт» (DB «этюдъ» inside the title); stops on
  «pièce.», «фарсъ.», «феерія.», «сцены.», «прологъ.», «оперетта.», none on «ком», «оп», «вод», «com», «Schausp».
- **Notes:** work lines removed from notes (23 + 25 Nov 1893 «2-я и 3-я карт. оп. Евгеній Онѣгинъ.» now the work, was
  «Евгеній Онѣгинъ, оп.»; 16 Nov Алекс. «Венецейскій истуканъ, карт.» appended as a work; 25 Nov Алекс.; 4 Feb Мар.
  Риголетто line; 24 Jan 1895 Мар. «1-е, 2-е, 3-е и 4-е д. оперы» joined to «Гугеноты» as on 26 + 30 Jan); banners
  added (18 Feb Малый «Бенефисъ г-жи Ермоловой.», 5 Feb + 26 Mar Мих.); stops as printed; «Бенефисъ г. Ѳедорова.».
- **Cells:** dash cells appended (Алекс. 16 Oct, Мар. + Большой 13 Nov, Алекс. 20 Nov 1893; Малый 21 Jan 1895);
  unlabelled single cells stored as evening -> unspecified (Мих. 29 Nov 1893; Малый + Мих. 25 Jan 1894).
- **Misprints kept (curation keeps the works):** aliases «Горячсе сердце», «Жепихъ на расхватъ», «Гопи любовь хоть въ
  дверь», «Копекъ-горбунокъ», «Правда—хорошо, а счасгье лучше», «Левъ Гурычъ Сипичкинъ»; art-form override «Аида, бп.»
  (27 Apr 1895 Большой; opera); excerpt links «3 е д. балета Коппелія» and «Аріозо изъ оп. Опричникъ» (d7944e0, a7c0fd7).
- **Where the database was right:** ruled split cells with labels elsewhere in the row (1893-94 pp. 14-15, 44 rows);
  printed excerpt wording the readers normalised («5-я карт. балета Катарина.», «Прологъ балета Спящая красавица.»,
  «3-е д. бал. Пахита.», «4-е д. бал. Приказъ короля.», «1-е д. бал. Весталка.», «2-е д. бал. Коппелія.», «1-е и 2-е
  д. балета Коппелія.»); faint stops; «Суббота.» with a broken б; every fold-hidden receipt (26 + 10) equals RG's
  Binding Fold Log card.

### Trial and promotion
Trial `outputs/full_reread_audit_2026-12-24/trial_rep9395` (third run; runs 1-2 in trial_run1/2; production b5028590
stands in for the control). Run 1 found three curation gaps («Аида, бп.» classed Russian drama; «Аріозо» and «3 е д.»
without parents: a7c0fd7); run 2 found five print forms the parser misreads (pending receipts rows). Run 3 v production:
only 1893-95 rows; research.work 3,086 -> 3,066 (23 folds; new: the Аріозо and Пиковая дама excerpts, Коронаціонная
кантата); performance 33,452 -> 33,455; events 36,288 (5 not_captured -> no_performance); 0 performances outside
1893-95 changed; season_stat_check 1893-94 SP diff -163.77 -> -92.77 р.; roles: display ties only; 0 SHIFT.
- **PROMOTED 2026-12-29** (RG "Yes, promote"): production b5028590 -> a5809c97; backup
  `outputs/full_run_pre_promote_backup_2026-12-29_rep9395` (DB, parsed/, quality_flags, the 21 raw pages, receipts
  CSV). The 5 receipts rows appended to `receipts_print_typos.csv` (pending file retired). No .wal; 0 SHIFT; production
  raw == trial raw (the trial copy alone holds 28 file-sync « 2.json» duplicates, not read by the build); new production
  v trial: entities.role display ties only (other role columns identical); backup v new production: the same tables as
  production v trial. research.work 3,066, event 36,288, performance 33,455.

### Not changed
- **Final-stop question (RG "Not now", 1890-91):** stops after bare titles and scope lines (Гимнъ, the act lines above,
  «Сцена г. Горбунова.», «Апоѳеозъ.», «...Вражья сила.», «...Гугеноты.»).
- **«Сцена г. Горбунова.»:** printed as a bill line in title type (no banner) on 15 Oct, 24 Jan, 3 Feb, 10 + 16 Feb
  1894, 5 + 14 Oct 1894, 25 Jan 1895; stored as a work, as in earlier seasons. A checker asked work-or-note; the stored
  convention is consistent, so not raised as a new question.
- **Printed order:** 17 Feb 1894 Большой prints «Антрактъ къ 4-му д. оп. Мазепа.» first, stored last. Reordering
  moves performance positions and re-mints the ids of one-off excerpt works; logged, not changed.
- **Volume-check list:** 1893-94: 2 Nov Мих. «1200 р. 95 к.» (three digits in the fold, no Fold Log card; readers
  1200/1300); 1 Feb date speck after «1»; 10 Oct Малый «Сипичкинъ» or «Синичкинъ»; 29 Apr Алекс. «истукапъ» or
  «истуканъ»; 21 Oct Мих. «Le Revenart» or a damaged «Revenant»; 12 Nov Мих. «ком,»; 2 Nov Мих. «Flipote, com,»; 8 Dec
  Мар. «оп,»; 6 Dec Мар. «оп» stop; 30 Jan Мих. «d`Horace»; 1 Dec Алекс. «908 р.95 к.» spacing; 13 Feb Алекс. evening
  second bill line (in the fold). 1894-95: 7 Mar date stop; 6 Oct Мих. «767 р 37 к.» stop.
- **For RG separately:** 1894-95 pair006 carries 365 not_captured placeholder events (Oct 60, Nov 150, Dec 155) over
  the printed jump 19 Oct 1894 -> 1 Jan 1895, the theatres' closure after Alexander III's death (genuine, per
  known_issues). Placeholders present a deliberate closure as missing data.
- **Ruled 2026-12-29 (RG):** "not to add dates to the database that aren't printed, whether its for Lent or other
  unprinted spans." `build_duckdb.py` (37c5f98) now synthesises not_captured placeholders only for a theater missing on a
  date the page prints, not for every date between a page's first and last date. Trial (`trial_unprinted`, from
  production a5809c97, no raw change): 2,844 placeholder events removed corpus-wide (1894-95 500 -> 0, including the 365
  over the mourning closure; 1890-91..1894-95 all to 0); performed and no_performance counts, performances, works,
  people and person appearances unchanged; entities.role 2/2 display ties only; 0 SHIFT. 25 placeholders remain, all on
  printed date rows (a theater's cell missing from capture), 1895-96..1909-10: to check as the audit reaches each
  season (1896-97 Малый 21 + 28 Sept, Алекс. + Малый 11 + 18 Jan 1897; Новый 12-16 Mar 1907; 14 single dates).
  Evidence: `evidence_rep_1894-95_mourning_gap.png`. A separate list of unprinted spans is parked (future direction 9,
  `docs/research_questions.md`).

## Repertoire 1895-96

Two blind readers on all 13 images (12 spreads + `pdf012_UNMAPPED.jpg` = printed p. 26, stored as page p026); 370
disagreements with the database, every one checked on the scan (`repertoire/check/checked_9596.csv`, crops per page).
Two checkers loaded another page's overview from a shared scratch folder: pair004 was re-run, pair012 read the same spread
from the source PDF; one crop per page opened by Claude afterwards, all 13 show the text their row is about.

- **Ruled (RG 2026-12-29):** the four Маріинскій cells 20 + 24 Sept, 12 + 19 Nov 1895 print «2-я и 3-я карт. бал.» above
  «Своенравная жена.»: scenes of «Своенравная жена» (RG: "yes, noting that the season's production lists verify it"; SP
  ballet productions list no. 13, «2-я и 3-я карт. балета, соч. Мазилье, музыка Адама», those four dates). The database
  had stored the line as its own work, linked to the ballet above it (an extra «Коппелія» x2 and «Лебединое озеро» x2).
  Evidence: `evidence_rep_1895-96_svoenravnaya.png`.
- **No-ruling items** (`apply_repertoire_1895-96.py`, 234 edits on 13 pages): weekday forms as printed (20 rows); benefit
  lines stored one column to the right (31 Oct Алекс. «Бенефисъ г-жи Сабуровой.», 4 Nov Мих. «Bénéfice de M-r Delorme.»,
  11 Nov Мих. «Bénéfice de M-elle Douau.»); missing works «De 1 h. à 3 h., com.» (6 Oct Мих.), «Дивертиссементъ» (31 Oct
  Алекс.), «Les Demi-Vierges, com.» (30 Nov Мих., printed first); title misreads «Парики» (was «Парижи»), «Жулева»
  («Жукова»), «стаканъ» («станканъ»), «Лебединая пѣсня» («пѣснь»), «Свои собаки» («Вонъ»), «Въ чужомъ пиру» («Въ»
  dropped), «поставитъ», «Ирэнъ», «Орестейя», «долговаго», «Звѣзда», «Далила», «Маріана», «Le Chatouilleur», «Le Monde
  où l'on s'amuse / s'ennuie», «Евгеній Онѣгинъ», «Нечай-Ногаевъ» (broken Н); genres «Сверхъ комплекта, ком.»,
  «Медовый мѣсяцъ, др.», «Золото, ком.» (broken о), «быль.», genres the database had left off (Малый 12-18 Oct); print
  slips kept («Пиковая, дама», «ком,», «к,», «сц,», «com,»); session evening -> unspecified for five undivided cells (9 Oct
  Большой + Малый, 15 Oct Большой, 3 + 4 Feb Мих.); the printed Большой dash cell on 11 Feb restored.
- **Database right, readers normalised:** act/scene prefixes («2-е д. бал. Талисманъ.», «1-е д. ком. Нахлѣбникъ.»,
  «1-я и 2-я карт. 1-го д. и 2-я карт. 3-го д. оп. Пиковая дама.», «1-е, 2-е, 3-е и 4-е д. оп. Гугеноты» and others).
- **Unprinted dates confirmed by both readers:** 26, 28-30 Aug; 2, 7, 9, 13, 14 Sept; 20 Oct; 22-25 Dec; 5 Jan; 5-10 Feb;
  26 Feb; 1 Mar; 16-24 Mar; 1, 4, 18, 25 May -- matching the placeholders removed on 2026-12-29.
- **Not changed:** stops after bare titles and scope lines (RG's deferred final-stop question); concert lines stay in the
  note (corpus convention, 35+ cells); 23 Apr anthem lines (Маріинскій «Гимнъ.» only in the note; Михайловскій note
  «Гимнъ.» where «Hymne.» is printed); the 14 Nov free-matinee banner over the Большой dash; the 31 Jan banner's line-end
  hyphen (joined); apostrophe glyphs (’ v ').
- **Volume-check list (physical volume; no Fold Log reading):** receipts in the fold 26 Nov Мар. + Мих., 7 Jan Мар. +
  Алекс. + Малый, 26 Jan all five, 8 Apr Малый (479/478), 28 Apr Малый evening kopecks (14/15); date ends in the fold 17
  Oct, 16 Feb, 26 Jan, 16 Dec, and 26 May (page edge); 4 Jan Большой «Конекъ-горбунокъ, б?л.» (з/э, low); 28 Jan Большой
  «Бенефись» (ь or a damaged ъ); 28 Apr Алекс. «Сцбирячка» or a speck; 8 Nov Малый «980 .р.» speck; 23 May Большой stop
  after the first «оп»; 21 Sept Мих. «753 р. 50 к» stop.

**Promoted 2026-12-29 (e7385ceb -> 7375ed42).** Trial and production differ only in entities.role display ties; person_link 0 SHIFT. In the build: «Своенравная жена, бал.» is a curated parent (curated_parent_works.csv, work_id 9c3fa39e, was 57035c50 as a standalone title), the four scene lines are its excerpts (work_excerpt_links.csv), and the 1893-94/1894-95 «въ бал. Своенравная жена» role credits name it by work_id (list_title_works.csv, because build_roles' art-form filter reads the previous build's research.work). Productions-list matches now count once: Коппелія 7 of 7 (was 9 of 7), Лебединое озеро 5 of 5 (was 7 of 5). Two receipts stored as printed with «к,» (18 Oct 5014 р. 15 к, and 16 Apr 459 р. 35 к,, both Александринскій) got receipts_print_typos.csv rows, so no receipt total moved. Events 33,444 (unchanged), performances 33,455 -> 33,454.

## Repertoire 1896-97

Two blind readers on all 13 images (12 spreads + `pdf012_UNMAPPED.jpg` = printed p. 26, 4-14 May 1897); 338
disagreements with the database, every one checked on the scan (`repertoire/check/checked_9697.csv`, crops per page;
verdicts: both readers 236, database 71, one reader 20, none 11).

- **Ruled (RG 2026-12-29):** «е» printed with a faint bar reads as «с» in three cells («Рсне» 6 Sept Мих., «Дандснъ» 4
  Feb Малый, «вессло» 11 Feb Малый): "intended letter e; the crossbars are faint". Stored as е; «вессло» is not a
  misprint (it had been a typo candidate in known_issues). Evidence: `evidence_rep_1896-97_faint_e.png`.
- **No-ruling items** (`apply_repertoire_1896-97.py`, 236 edits on 13 pages): date cells as printed (month only in the
  running head: «4 Мая», «16 Августа», «25 Октября», «1 + 4 Ноября», «19 Декабря», «3 Апрѣля» dropped; weekday forms;
  «18 Втори.» -> «18 Вторн.»); misreads «Шашки» (was «Шапки»), «Кремонскій скрипачъ» x2, «Ирэнъ», «Орестейя»,
  «Эсклармонда», «Не пойманъ—не воръ», «Призраки горя», «Хоть тресни, а женись» (no «!»); genres «Я именинникъ» карт. ->
  ком. (16 + 18 Dec, as printed), «Предложеніе» ш., «Цѣна жизни» др., «Фромонъ» «пьеса.», many genre stops; receipts
  6 Oct Малый 1238 -> 1208 р. 58 к. and 26 Nov Большой 884 -> 894 р. 46 к. (broken digits, checked against the same
  digits on the page); «— к.» receipts and «р,» commas as printed; missing work «De 1 h. à 3 h., com.» (2 Feb Мих.) and the
  anthem line «Гимнъ» (6 Dec Мих. evening, printed first); 7 printed dash cells as closed events (Малый 21 + 28 Sept; Большой 28
  Dec evening; Алекс. + Малый 11 + 18 Jan).
- **Misprints kept (raw) with matching-only aliases:** «Везчестные», «Ches l'Avocat», «Ночпое», «Бабушкины грѣшкя»,
  «Осенній вечѳръ въ деревнѣ», «Конекъ-горбуиокъ», «Я имениниикъ» x2, «Я имепинникъ», «Венеціанскій купепъ»; also «прам.
  предст.» (banner). Listed in `docs/eval/genuine_print_typos.md`.
- **1895-96 follow-up (RG "Yes, with 1896-97"):** Алекс. 26 Apr 1896 «1-е, 2-е, 4-е и 5-е д, ком.» / «Послѣдняя жертва,»
  is one scope line (checked by Claude on the scan), merged by `apply_scope_line_followup_1895-96.py` and linked to
  «Послѣдняя жертва», ком. in work_excerpt_links.csv. The two other unlinked scope lines in audited seasons (Мих.
  «Русалка» drama acts 1890-91, 1893-94) stay unlinked by RG's 2026-09-26 ruling.
- **Unprinted dates confirmed by both readers:** 10 May; 20 Oct; 24 Feb-1 Mar 1897 (no events, per RG's ruling).
- **Not changed:** stops after bare titles and scope lines (RG's deferred final-stop question); unlabelled split cells
  2, 16, 17 Feb keep morning/evening as stored (RG 2026-10-29); apostrophe glyphs (7 proposals dropped); 8 Oct Мих.
  note (scope-line convention); 24 Apr hyphen spacing.
- **Volume-check list (physical volume):** «Brèvets» accent 12 Dec Мих.; «оп[.]» 3 Feb Мар.; 23 Apr Малый «Гимнъ» mark;
  7 Feb date end at the fold; 21 Nov date stop at the fold; 13 Oct receipts in the fold.

**Promoted 2026-12-29 (7375ed42 -> a205ccfa).** Trial (`trial_rep9697`, fourth run) and production differ only in
entities.role display names (4); person_link 0 SHIFT; no .wal. Trials 1-3 found 9 misprint titles split off as their own
works (aliases added) and two receipts printed «р,» whose kopecks the parse drops (pair004: 23 Sept Мар. «3593 р, 30 к.»,
29 Sept Алекс. «1134 р, 27 к.»; receipts_print_typos.csv rows) -- so «р,» is NOT safe, like «к,». Events 33,444 ->
33,445 (7 dash cells replace 6 placeholders on printed rows); performances 33,454 -> 33,455; research.work 3,058 ->
3,047; receipts −2,000 kop (the two broken-digit fixes only); person and person_appearance unchanged.

## Repertoire 1897-98

Two blind readers on all 13 images (12 spreads + `pdf012_UNMAPPED.jpg` = printed p. 26, 26 Apr-5 May 1898; the facing
p. 27 is the season totals). The readers and the database disagree on 411 cells; every one was checked on the scan
(`repertoire/check/checked_9798.csv`, crops per page). Verdicts: both readers 234, database 95, one reader 44, none 38.
Most of the "none" verdicts are cells hidden in the binding fold.

- **No-ruling items** (`apply_repertoire_1897-98.py`, 247 edits on 13 pages):
  - **Date cells as printed:** the month is dropped from date cells, since it is printed only in the running head.
    Weekday forms are as printed, including «10.Суббота» and «18 Четвергъ» with no stop.
  - **Titles:** «....Et Violence» ×4, «Кто любитъ миръ....», «Правда хорошо, а счастье лучше», «1 е д. оп.
    Невѣста-лунатикъ», «Дуэтъ 4-го д. оп. Гугеноты» (a database misread) and «Le Roman d’un jeune Homme, pauvre».
  - **Genres:** many genre stops; «Причудницы» ком.
  - **Receipts:** «— к.» and leading-zero kopecks as printed; «800 р. 51. к.»; «1290 р 35 к.».
  - **26 Nov 1897 Маріинскій** (the free performance for the георгіевскихъ кавалеровъ): the note keeps only the banner.
    The four repeated «Гимнъ.» notes are cleared, since the anthem is already the first item.
  - **Printed dash cells as closed events:** Маріинскій 22 Nov 1897 (this replaces the placeholder there) and
    Александринскій 11 Apr 1898, evening.
- **Misprints kept as printed, with matching added (commit 9fc3e54):**
  - «Спящак красавица» (alias): without it the ballet production lost a matched date in trial 1.
  - «Африканка, эп.» (art-form override).
  - «2-е д. ком. Безъ вины виповатые» (excerpt link).
  - These and five more are listed in `docs/eval/genuine_print_typos.md`. Evidence: `evidence_rep_1897-98_misprints.png`.
- **Binding Fold Log:** all 60 cards in `docs/eval/fold_log/readings_1897-98.csv` match the database. The only
  difference is cosmetic («04 к.» against «4 к.»). Fold-hidden values keep the stored readings.
- **Unprinted date confirmed by both readers:** 20 Oct 1897 (no event, per RG's ruling).
- **Not changed:**
  - stops after bare titles and scope lines (RG's deferred final-stop question);
  - concert lines (they stay in the note);
  - punctuation the title and genre fields cannot hold;
  - apostrophe glyphs (4 proposals dropped).
- **Volume-check list (physical volume):**
  - «Ермоловой 1·й», 28 Jan Малый;
  - «Евгеній» with a faint н, 18 Dec;
  - 10 Dec Малый receipts, 1366 or 1368 (the Fold Log reads 1366 р. 04 к.);
  - «3·ter» with a short hyphen, 15 Mar;
  - a speck after «Гретель», comma or semicolon, 24 Oct Маріинскій.

**Promoted 2026-12-29 (a205ccfa -> b6e17410).** The trial (`trial_rep9798`, second run) and production differ only in
entities.role display names (6). person_link has 0 SHIFT, and no .wal was left. Trial 1 had split off the three misprints
above. Compared with the previous production:
- events 33,445 -> 33,446 (2 dash cells replace 1 placeholder);
- receipts unchanged;
- performances, works, people and person appearances unchanged;
- production_work and season_stat_check unchanged.

## Repertoire 1898-99

Two blind readers on all 40 pages (p000-p039 = printed pp. 2-41; single-page format). The readers and the database
disagree on 802 cells; every one was checked on the scan (scan checks by Claude). Verdicts:
- date cells: both readers 446, none 5;
- works: both readers 144, reader A 33, reader B 24, database 37, none 19;
- notes: both readers 9, reader A 10, reader B 4, database 12, none 1;
- receipts: both readers 11, reader A 4, database 3;
- whole-cell structure: both readers 1, reader A 1, reader B 1, database 37.
Confidence: high 717, medium 83, low 2.

- **No-ruling items** (`apply_repertoire_1898-99.py`, 786 edits on 39 pages): date cells, titles and genres as printed
  (including titles that had swallowed their genre, e.g. «Двѣ судьбы, пьеса.», «Вій, др. сказка.»), 21 note cells,
  receipts as printed. On p005 the theatre headings print «Большой театр.» / «Малый театр.» / «Новый театр.»; the raw
  theatre field is stored as «…театръ» so the cells join their theatre (the diff tool now reads «театр.» as the same
  theatre).
- **Printed dash cell as a closed event:** Михайловскій, 2 May 1899 (p. 40). It replaces the gap placeholder there.
- **3 Apr 1899 Маріинскій, Пушкинскій вечеръ (RG 2026-12-29, "Yes, as proposed").** Only the first two lines of the cell
  are in banner type; the rest is in regular type. The note keeps «Въ пользу Литературнаго Фонда и Союза русскихъ
  писателей. Пушкинскій вечеръ.» and the bill lines become five works: «Пиръ во время чумы» (др. сц.), «Сцена изъ траг.
  Борисъ Годуновъ» (a scope line, genre word inside), «Цыгане, сц. изъ оп. Евгеній Онѣгинъ» (kept whole: the print does
  not settle whether it is one item or two), «Декламаціонное и музыкальное отдѣленіе» (added to CONCERT_SECTION_TITLES,
  RG "Yes, add it") and «Апоѳеозъ».
- **Pending RG (no printed genre, no art form):** «Разгромъ» (8 Малый performances; RG "Leave it pending"; the invented
  genre is removed), «Евгеній Онѣгинъ (Письмо Татьяны)» (6 May Алекс., by analogy) and «Цыгане, сц. изъ оп. Евгеній
  Онѣгинъ». Pending-RG works 7 -> 10.
- **Misprints kept as printed, with matching added (commit eb5af98):** 21 title aliases in `work_title_aliases.csv`
  (trial 1 had split every one off as a one-performance work; trial 2 confirmed all resolve) and 8 receipts rows in
  `receipts_print_typos.csv` («64 м.», «5о к.», six «р,» / «к,» cells). One genuine receipts correction: 12 Nov 1898
  Маріинскій 3602 -> 3502 р. (database misread). Listed in `docs/eval/genuine_print_typos.md`. Evidence:
  `evidence_rep_1898-99_misprints.png`.
- **Moscow dash weeks 16 Mar - 6 Apr 1899:** 66 no_performance cells, as printed.
- **«28 Среда.» printed for 16 Dec 1898 (Moscow, p. 19):** already corrected_manual in the derived date.
- **Unprinted dates (both cities; no events, per RG's ruling):** 5, 7, 12-14 Sep; 20 Oct; 20 Nov; 23-25 Dec 1898; 5 Jan;
  1-6 Mar; 10-18 Apr; 1 May 1899.
- **Not changed:**
  - «Женская чепуха» (14 Feb Малый): the print may read «Жевская»; left as stored and flagged;
  - 29 Nov Маріинскій morning receipts «2?65» (stored 2165), the «Севильскій» cell and the p. 41 receipts (low confidence);
  - stops after bare titles and scope lines (RG's deferred final-stop question);
  - split cells 27-30 Dec Малый/Новый and 31 Jan Алекс. («ЕВЧ.»): stored morning/evening kept;
  - «женщипа» on 25 Feb was rejected: the print has «женщина».
- **Volume-check list (physical volume):** «жепщина» (23 Nov Малый), «жепись» (7 Oct Мих.), «звукп» (23 Feb Новый),
  «Жевская» (14 Feb Малый), «2?65» (29 Nov Мар. morning), the mark after «просвѣщенія» (26 Feb Малый).
- **Tangent, logged only:** «Отъ преступленія къ преступленію» (13) and «Отъ преступленья …» (4) are separate works in
  production.

**Promoted 2026-12-29 (b6e17410 -> 3e76c295).** The first promotion run stopped at the raw-vs-trial guard: iCloud
duplicates (`… 3.json`) existed only in the trial raw folder, and the guard filtered only « 2.json». With the filter
widened to « [0-9].json» the two raw folders match exactly; the rebuild was resumed from that guard. Production and the
trial (`trial_rep9899`, fourth run) differ only in entities.role display names (2). person_link has 0 SHIFT, and no .wal
was left. Compared with the previous production:
- events 33,446 unchanged (the dash cell replaces a placeholder);
- receipts 3,697,939,469 -> 3,697,929,469 kopecks (only the 12 Nov Маріинскій fix);
- performances 33,455 -> 33,460;
- works 3,047 -> 3,036 (variant spellings folded).

## Repertoire 1899-00

Two blind readers on all 38 pages (p000-p037 = printed pp. 2-39; single-page format). The readers and the database
disagree on 372 cells; every one was checked on the scan (scan checks by Claude). Verdicts:
- date cells: both readers 92, reader B 8, database 8;
- works: both readers 134, reader A 19, reader B 14, database 13, none 8;
- notes: both readers 8, reader A 10, reader B 5, database 5;
- receipts: both readers 7, reader A 3, reader B 1, database 18;
- whole-cell structure: both readers 5, database 14.
Confidence: high 299, medium 69, low 4.

- **No-ruling items** (`apply_repertoire_1899-00.py`, 293 edits on 33 pages): stops after the weekday restored in 97
  date cells; stops after genres restored (пьеса., pièce., Lustspiel., Schauspiel., ист. пьеса., ...); «M-r Choufleuri
  restera chez lui le.... operette.» with four dots as printed (on p. 28 the title had swallowed its genre; rebuilt);
  comma slips kept as printed; 8 note cells. Half-kopecks are printed as a built-up fraction (raised 1, slash, lowered 2)
  throughout the season; the 12 cells stored with a precomposed «½» now read «¹/₂», the form the other 17 already had
  (both forms parse; the research layer keeps whole kopecks).
- **19 Feb 1900 Новый:** morning and evening were swapped in the database, receipts included. The print has утро «Лѣсъ,
  ком.» 636 р. 69 к. and веч. «Другъ Фритцъ | Изъ-за мышенка | На рѣкѣ» 1081 р. 98 к. Fixed (positions kept).
- **Printed dash cell as a closed event:** Александринскій, 12 Feb 1900 (p. 28). It replaces the gap placeholder there.
  The other dash cells (16, 23, 30 Oct; 11 Dec Moscow; 29 Apr Moscow) were already closed events.
- **19 Jan 1900 Маріинскій, Савина benefit:** the note had repeated the scope words of the bill lines; it now keeps only
  the banner «Бенефисъ г-жи Савиной (за 25-лѣтнюю службу).» (3 Apr 1899 precedent). The bill lines were already works.
- **Misprints kept as printed, with matching added:** 6 title aliases in `work_title_aliases.csv` («Неудачиый день»,
  «Безъ випы виноватые», «Сопъ въ лѣтнюю ночь», «Бронзовый копь», «Le flancé malgré lui», and the four-dot «Choufleuri»
  form), so trial 1 split nothing off; 2 receipts rows in `receipts_print_typos.csv` («926 р. 50 к·», «2104 р, 02 к.»,
  added after trial 2 showed the parse dropping their kopecks). Notes: «Бенефнсъ Г-на Рябова.», «Bénéflce de M-r
  Delorme.», «Bénéfice de M-lle Barety.». Date «28 Вторп.» (28 Dec, Moscow). Listed in `docs/eval/genuine_print_typos.md`.
  Evidence: `evidence_rep_1899-00_misprints.png`. `art_form_by_title.csv`: the «Карнавалъ» key now reads
  «дивертисментъ.» (the restored stop; trial 1 stopped on the old key).
- **Misprinted dates, already corrected_manual:** «25 Понед.» / «26 Вторн.» for 14/15 Feb 1900 and «9 Четвергъ.» for 4
  May 1900 (Moscow). The override keys ignore the final stop, so restoring it changed nothing.
- **Unprinted dates (both readers; no events, per RG's ruling):** 4, 7, 11, 13, 14 Sep; 20 Oct; 23-25 Dec 1899; 5 Jan;
  21-26 Feb; 1 Mar; 1-9 and 13-15 Apr 1900.
- **Not changed:**
  - stops after bare titles and scope lines (RG's deferred final-stop question), e.g. «Сцена 4-го д. ком. Ревизоръ.»
    (19 Jan Мар.), «1-я карт. 3-го д. оп. Лючія де Ламермуръ.» (31 Oct Новый), «...Забава Путятишна,» (21 Nov Новый);
  - a stop printed as the title/genre separator («Le petit Lord. com.», «Б-а-ба.... ком.», «...своемъ! ком.»);
  - apostrophe glyphs (’ v ', 24 proposals dropped);
  - concert lines «1-й / 2-й концертъ подъ управленіемъ Э. Колоннъ» (5, 8 Mar Мар.) stay works (already in
    CONCERT_SECTION_TITLES);
  - 29 Dec Алекс.: two bills divided by a rule with no утро/веч. label; stored morning/evening kept (1898-99 precedent);
  - 6 Dec Малый/Новый and 24/31 Oct Мих.: the database's cells are right (reader A misread the rules);
  - «2839 р. 70 к.» (2 Feb Мар.): third digit faint (checker leaned 5, low); RG read the crop as 3 (2026-12-29: "it
    looks like a 3"), so 2839 stands.
- **Volume-check list (physical volume):** 27 Feb Мих. «Bénéflce» (l or a broken i).
- **Process note:** one reader mistyped a `cd` and ran another reader's scratch script, which rewrote that reader's p023
  output file. The rewritten file was checked against a fresh run of the same script into a separate folder: identical,
  so nothing was lost and the reads stayed independent. Every checker got its own scratch folder; for later seasons each
  reader gets its own working folder too.

**Promoted 2026-12-29 (3e76c295 -> 0f2b7af6; RG "Promote").** Curation committed first (c5db31b). Backup
`outputs/full_run_pre_promote_backup_2026-12-29_rep9900`. Production raw == trial raw (`trial_rep9900`, third run);
person_link 0 SHIFT; no .wal. New production v trial: entities.role display-name ties only (4). Backup v new
production: the same tables as the trial comparison. Totals unchanged: 33,446 events, 33,460 performances, 3,036
works, 3,697,929,469 kopecks, 71 pending-RG works (the 12 Feb dash event replaces a gap placeholder; the two new
receipts rows keep the kopecks the restored «к·» / «р,» cells would otherwise lose).

## Repertoire 1900-01

Two blind readers on all 38 pages (p000-p037 = printed pp. 2-39; single-page format). The readers and the database
disagree on 446 cells; every one was checked on the scan (scan checks by Claude; p029 is all dashes, no
disagreement). Verdicts:
- date cells: both readers 56, database 1;
- works: both readers 172, reader A 29, reader B 14, database 17, none 8;
- notes: both readers 12, reader A 4, database 16, none 1;
- receipts: both readers 20, reader A 4, reader B 1, database 12;
- whole-cell structure: both readers 10, reader A 3, reader B 6, database 57, none 3.
Confidence: high 378, medium 62, low 6 (all six zoomed again by Claude).

- **No-ruling items** (`apply_repertoire_1900-01.py`, 359 edits on 37 pages): stops after the weekday restored (56
  date cells); «15 Пя тница» (15 Dec, letter-spaced, no stop); stops after genres restored (пьеса., pièce., drame.,
  Lustspiel., сцены изъ драмы., ...); comma slips kept («Прощальный ужинъ, ком,», «Изъ за мышенка, ком,», «Les deux
  orphelines, drame,», «Снѣгурочка, весенная сказка,»). Receipts as printed: stops after «к» restored (p024) or
  dropped (p012, p013), «р» without stop (p008, p010), «р,» (p016, p033), «к,», «к-», «р. - к.», a blank «р. к.»
  (11 Nov Алекс.). Half-kopecks are a built-up fraction throughout; every precomposed «½» now reads «¹/₂».
- **Receipts value corrected:** 12 Sep 1900 Алекс. «1647 р. 46 к.» (the database had 1617; the 4 is broken but clear).
  Receipts total +3,000 rubles, the only change to the season's money.
- **Bill lines stored twice** (as works and in the note) now only works: «Не бывать-бы счастью, да несчастье
  помогло, оперет.» (17 Oct, 28 Nov Алекс.), «Я играю большую роль! шут.» (9 Feb Алекс.), the 11 Feb Мар. scope lines,
  «1-е д. бал.» (9 Feb Большой), «Концертное отдѣленіе.» (28 Feb, 2 Mar Мар.), «Концертное отдѣленіе. Балетный
  дивертиссементъ.» (6 Jan Малый). All in regular bill type under the banner (1898-99 ruling). 4 Feb Мих. evening:
  «Спектакль для учащейся молодежи.» belongs to the morning cell only.
- **«Снѣгурочка, весенняя сказка»:** 28 cells stored it as one title with no genre, the other 26 as title + genre.
  Once the genre stops were restored, the one-title form became the canonical display form and the work lost its
  genre (trial 4), so the 28 were split into title + genre as printed.
- **Printed dash cell as a closed event:** Маріинскій, 14 Oct 1900 (p. 8). It replaces the gap placeholder.
- **Misprints kept as printed, with matching added:** «Тэнгейзеръ» (12 Nov Мар. morning), «Евгеній Онѣгиъ» (15 Nov
  Мар.), «Спѣгурочка, весенняя сказка.» (13 Nov Новый) -- 3 aliases in `work_title_aliases.csv`; «Гугеноты, он.» (4 Feb
  Мар. morning) and «Шутники, Eартина.» (30 Jan Малый; RG 2026-12-29: "it looks like a capital latin E. Clearly a
  misprint") -- genre slips added to `_GENRE_SYNONYM_GROUPS` in `build_entities.py` (like «цьеса»); «com.-vand.» (7
  Apr Мих., turned u; «vand» was already a vaud. spelling); «Pieux Mensonges» (capital as printed); «Я играю большую
  роль!» (17 Nov Мих.); note «Спектакль Адольфа Зонненталя.»; receipts «3028 р. 2і к.» (15 Jan Большой). Already in
  raw and confirmed: «Буреломъ, цьеса.», «Schausptel.», «Denice», «piecè.», «Trois femmes ponr un mari». Five receipts
  rows added to `receipts_print_typos.csv` («к-», «к,», «р,» twice, «2і») after trial 2 showed the parse dropping
  their kopecks; the existing «1155 р, 72½ к.» row re-keyed to «¹/₂». Listed in `docs/eval/genuine_print_typos.md`.
  Evidence: `evidence_rep_1900-01_misprints.png`.
- **Unprinted dates (both cities; no events, per RG's ruling):** 2, 7, 9, 13, 14 Sep; 20 Oct; 20 Nov; 23-25 Dec 1900;
  5 Jan; 12-18 Feb; 1 and 3-10 Mar; 24 Mar-1 Apr; 5 May 1901.
- **Not changed:**
  - stops after bare titles and scope lines (RG's deferred final-stop question): «Лѣтняя картинка.», «Трагедія о
    Гамлетѣ, принцѣ Датскомъ.», «2-е д. бал. Корсаръ.», «4 сцены изъ трагедіи Ромео и Джульетта,», «2-я карт. 2-го
    дѣйств. бал. Звѣзды.», the 3 Nov Алекс. «Живая картина. | Рефератъ. | Апоѳеозъ.»;
  - scope prefixes stay in the work line, not the note («2-я карт. 2.го д.», «1-е д.», «3-й актъ изъ»): the readers
    rewrote several as «title, бал.»; the database had the printed order;
  - read as the intended letter: «Честь» (30 Aug Мих., broken т, prints like «Чесгь»), «Prête-moi ta femme» (8 Oct
    Мих., worn circumflex, prints like «Prète»);
  - note-only cells (1898-99 / 1899-00 precedent): the invalids' concert, rehearsal and repeat (18, 19, 21 Mar Мар.);
    7 Apr Большой «Вокально-инструментально-литературный вечеръ въ пользу хора Императорской Московской Русской
    оперы.» (banner type, no bill line);
  - 20 Jan Мар. «Вѣнская оперетка.» is in bill type but stays in the note: the visiting-troupe rule reads it there;
  - unlabelled rule-split cells (6 Dec and 7 Feb, all three Moscow theatres): stored morning/evening kept (RG
    2026-10-29); reader A or B read some of them as one cell or keyed them twice;
  - raised dot in «1087·р. 94 к.» (13 Nov Алекс.): a speck; apostrophe glyphs (’ v '): cosmetic; lone dashes in dash
    cells: not notes.
- **Display-name audit list** (RG's deferred audit): «Die Zwillingsschwester» now displays as «Die Zwillingschwester»
  -- the restored «Lustspiel.» stops left the two printed spellings tied 2-2 and the tie went to the single-s form.
  Stop restorations also move canonical genres to the stopped form (e.g. «Буреломъ» пьеса.), as in earlier seasons.
- **Process:** every reader and checker had its own working folder; no cross-reads.

**Promoted 2026-12-29 (0f2b7af6 -> 3823550f; RG "Promote").** Curation and code committed first (4a33a77). Backup
`outputs/full_run_pre_promote_backup_2026-12-29_rep0001`. Production raw == trial raw (`trial_rep0001`, fifth run);
person_link 0 SHIFT; no .wal. New production v trial: one entities.role display-name tie. Backup v new production:
the same tables as the trial comparison. Totals: 33,446 events, 33,460 performances, 3,036 works unchanged;
3,697,932,469 kopecks (+300,000, the 1647 cell); 71 works with no art form, unchanged.

## Repertoire 1901-02

Two blind readers on all 38 pages (p000-p037 = printed pp. 2-39; single-page format). The readers and the database
disagree on 425 cells; every one was checked on the scan (14 checkers, one per page group, each in its own folder;
scan checks by Claude). Verdicts:
- date cells: both readers 81, database 6;
- works: both readers 170, reader A 21, reader B 38, database 23, none 6;
- notes: both readers 7, reader A 3, reader B 1, database 8;
- receipts: both readers 9, reader A 2, database 22;
- whole-cell structure: database 28 (unlabelled rule-split cells and dash cells as stored).
Confidence: high 335, medium 87, low 3. Every letter-level reading (20 cells) and the low-confidence rows were zoomed
again by Claude.

- **Ruled (RG 2026-12-30):** 20 Sep 1901 Малый «Закатъ, очерки.»: the third letter is a heavily inked к, not н ("It's
  к (Закатъ)"); stored form kept. Evidence `evidence_rep_1901-02_zanat.png`.
- **No-ruling items** (`apply_repertoire_1901-02.py`, 343 edits on 38 pages): stops after the weekday restored (81 date
  cells; «3 Суббо та.», 3 Nov, letter-spaced); stops after genres restored (about 200: пьеса., pièce., drame.,
  Lustspiel., очерки., ...); comma slips kept («Привалъ кавалеріи, бал,», «Grasse matinée, com,», «Virtus Antiqua,
  сказка,», «Іоаннъ Лейденскій, оп,», «Комета, эпизодъ,», «Alt Heidelberg, Lustspiel,», «La main, mimodrame,»); «ком
  -вод.», «com -bouffe.»; «Правда– хорошо, а счастье - лучше» (14 Dec Мих., dashes as printed, alias added).
- **Misprints the database had silently corrected, restored and matched** (aliases / genre synonyms): «Соломепная
  шляпка», «фант. сказва.», «Лаксйская», «Евгеній Онѣгинъ, оц.», «Ирпнинская община», «Отрѣзаниый ломоть», «Кармепъ»,
  «Ночкое», «Разговоръ двухъ ламъ», «Севильскій цирюльиикъ», «Евгепій Онѣгинъ»; «с» for «е» with no trace of a bar
  (1890-91 «Эсмсральда» precedent): «Бурсломъ», «Волшсбный башмачекъ», «Бой бабочскъ», «Балстный дивертиссементъ».
  Evidence `evidence_rep_1901-02_misprints.png`; list in `genuine_print_typos.md`.
- **Note that held the bill:** 20 Apr 1902 Большой benefit: the note carried the banner and all five bill lines; it now
  holds only «Бенефисъ вторыхъ режиссеровъ и суфлеровъ.» (the lines were already works).
- **Notes as printed:** «Bénéfice de M-r Brouette.», «Бенефисъ г-жи Левкѣевой» (no stop), «Бенефисъ оркестра.»
  (capital), «Bénéfice de M-r Valbel,», «secoursmutuel» (9 Mar Мих.), «Глинкѣ.», «Музыкально - Литературный вечеръ»
  (1 Dec Большой, spaced hyphen). The spaced hyphen cost the event its concert family in trial 3; CONCERT_EVENT_RE and
  CONCERT_TITLE_RE (`build_research_model.py`) now allow spaces round the hyphen.
- **«Снѣгурочка, весенняя сказка»:** the 4 cells stored as one title split into title + genre (1900-01 precedent).
- **Receipts as printed:** «3588 р. 50 р.», «2788 р. 01 к,», «1241р. 69 к.» (three `receipts_print_typos.csv` rows,
  so no total moves; trial 2 lost 1,242.20 р. without them); «3563 р. — к,», «2006 р. - к.», «1048 р 69 к.»; every
  precomposed «½» / «¹⁄₂» now «¹/₂» (two print-typo keys updated: 3 Mar «84¹/₂», 8 Nov «8 Четвергъ.»).
- **Not changed:**
  - open receipts gaps, held for RG to read in the volume (season_stat_gap 1901-02-04/-06/-07): «1?31 р. 35 к.» (30
    Dec Большой morning); «9?5 р. 81 к.» (24 Jan Малый, stored 955.81; both readers and the checker read 985, which
    makes the Малый line exact); «3?33 р. 50 к.» (14 Dec Мар., stored 3133.50; reader B flagged 3433) and «35?0 р. 5?
    к.» (24 Jan Мар., stored 59 к.; both readers 50) -- 3433.50 + 50 к. make the opera line exact;
  - read as intended: «Лакме» (27 Nov Большой; a speck above е, no «Лакмé» in the corpus), broken dashes «1770 р. -- к.»
    (29 Jan Мих.) and «1473 р. -- к.» (16 Feb Мих.);
  - stops after bare titles and scope lines (RG's deferred final-stop question): «2-е д. бал. Пахита.», «3-й актъ бал.
    Спящая красавица.», «1-е д. оперет. Птички пѣвчія.», «Апоѳеозъ.», «Intermède.», the 20 Apr Большой bill lines;
  - scope prefixes stay in the work line («2-е дѣйств. Пахита.», 12 Sep Новый; the readers rewrote several excerpt
    lines as «title, бал.»); 14 Nov free-performance banner stays on the Маріинскій morning (season_stat_gap -08);
    «Въ отвѣтѣ пьеса.» (23 Feb Малый) is bill type, already a work; «19¹ ₂ к.» (no slash inked); apostrophe glyphs
    cosmetic; lone dashes not notes; unlabelled rule-split cells keep morning/evening (RG 2026-10-29).
- **Display-name audit list:** entities.role display names flip on ties between runs («Одетта Одиллія» / «Одетта—
  Одиллія», «Каи-Ріу», «донъ Пепино», «графъ де Кастро», ...); canonical genres move to the stopped form (25 works).

**Promoted 2026-12-30 (3823550f -> a10e008f; RG "Promote").** Curation and code committed first (4c7ca25). Backup
`outputs/full_run_pre_promote_backup_2026-12-30_rep0102`. Production raw == trial raw (`trial_rep0102`, fifth run);
person_link 0 SHIFT; no .wal. New production v trial: only entities.role display-name ties. Backup v new production:
the same tables as the trial comparison. Totals: 33,446 events, 33,460 performances, 3,036 works unchanged;
3,697,932,469 kopecks unchanged (1901-02: 1,404 events, 187,544,385 kopecks); 71 works with no art form, unchanged.

**Receipts rulings (RG 2026-12-30, on the scans, one at a time):** the four broken digits held since the October
reconciliation (outcome_ledger.csv 1901-02-04/-06/-07) are read as the intended digit and stored in raw
(`apply_repertoire_1901-02_rulings.py`; each fix note keeps what printed): Большой 30 Dec morning «1?31» -> 1831 р. 35
к. ("Yes, 1831"; the line keeps −8.01 р., every other digit hundreds of rubles off); Малый 24 Jan «9?5» -> 985 р. 81 к.
("Yes, 985"); Маріинскій 14 Dec «3?33» -> 3433 р. 50 к. ("4 (3433)"); Маріинскій 24 Jan «35?0 р. 5? к.» -> 3590 р. 50 к.
("Yes, 3590.50"). The Малый line and the Маріинскій opera line are now exact; Moscow v printed −8.01 р. (was −1,869.36),
SP −82.44 р. (was −382.35; the stats page's own). **Promoted 2026-12-30 (a10e008f -> 2f0accf8; RG "Promote").** Rulings
+ ledger committed first (4f39617). Backup `outputs/full_run_pre_promote_backup_2026-12-30_rep0102r`; production raw ==
trial raw (`trial_rep0102r`); person_link 0 SHIFT; no .wal; new production v trial only entities.role display ties.
Totals: 33,446 events, 33,460 performances, 3,036 works, 71 with no art form unchanged; 3,698,148,595 kopecks
(+216,126); 1901-02: 1,404 events, 187,760,511 kopecks.

## Repertoire 1902-03

Two blind readers on all 38 pages (p000-p037 = printed pp. 2-39; single-page format). The readers and the database
disagree on 434 cells; every one was checked on the scan (one checker per page group; scan checks by Claude). Verdicts:
- date cells: both readers 167, reader A 6, database 12;
- works: both readers 68, reader A 4, reader B 35, database 39, none 12;
- notes: both readers 17, reader A 1, reader B 4, database 9;
- receipts: both readers 3, reader A 3, reader B 5, database 5;
- whole-cell structure: both readers 7, database 37.
Confidence: high 369, medium 56, low 9. Letter-level readings and the low-confidence rows were zoomed again by Claude.
No RG ruling was needed (RG 2026-12-30 "no, let's move on to the next season if we're ready").

- **No-ruling items** (`apply_repertoire_1902-03.py`, 365 edits on 35 pages: 96 date cells, 125 works, 44 cell fields,
  9 split cells, 4 appended works, 1 dash cell): stops after the weekday and after genres restored; «Пятннца»,
  «Субботта» ×3 kept as printed.
- **Misprints the database had silently corrected, restored and matched** (aliases): «Вражья снла», «Конскъ-Горбунокъ»
  (с for е, no bar), «Велпкая тайна», «Волки н овцы» (level bar, p. 21), «Воспитатель Флахсманъ».
- **«Лоэнгринъ»** was stored «Ловнгринъ»: the э is over-inked, read as intended.
- **Two works in one cell:** «Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя» (3 Малый events) stored as
  the two works printed. **23 Nov Большой:** «Музыкально-Литературный вечеръ» moved from the note into works (the
  event stays a concert). **21 Dec Александринскій:** the printed dash cell replaces the synthesized not_captured gap.
- **Receipts as printed**, each with a `receipts_print_typos.csv` row so no total moves: «3597 р. 30 к,», «337 п. 27
  к.», «411 р, 53 к.», «446 р. 92 е.», «357 р, 93 к.», «1297 р, 88 к,», «611 р, 75 к.», «2982 р. 01 к,», «1 271 р. 65
  к.», «2 311 р. 08 к.».
- **30 Apr 1903 «50 Среда.»:** the 5 is intact; kept as printed with a scan-verified `_MANUAL_DATE_OVERRIDES` entry to
  1903-04-30 (precedent «81 Среда.» 1911-12, «9 Четвергъ.» RG 2026-10-06).
- **Curation follow-ons:** with «Наканунѣ» now printed apart from its genre, the two WORK_TITLE_FROM_ALIAS entries
  («Наканунѣ, возможный случай», «Ломоносовъ, истор.-быт. сцены») were unused and removed; the art_form_by_title row
  follows (title, genre «возможный случай.»). Titles and art forms unchanged.
- **Outside 1902-03:** «Воспитатель Флаксманъ» and «Воспитатель Флахсманъ» (Александринскій, contiguous seasons) were
  two works; the alias merges them (27 performances moved, 1901-02 + 1902-03). Britannicus gained art_form drama.
- **Display-name audit list:** «Флахсманъ» wins a 28–28 tie; «Der arme Heinrich» shows the misprint «Deutche-Sage.» on
  a 1–1 tie; «Милая дама» shows «сц,»; entities.role ties flip between runs.
- **Reader-diff gap found:** `diff_repertoire_reads.py` writes only a "(cell) presence" row, and compares no field, when
  either reader fails to pair with the db cell (here: reader B keyed the reversed-Е «ВЭЧ.» label literally). Four real
  differences in 1902-03 were hidden this way and found by hand. `presence_row_sweep.py` now compares those rows
  against both readers (output `outputs/full_reread_audit_2026-12-24/repertoire/presence_row_sweep_2026-12-30.txt`).

## Presence-row sweep, Repertoire 1891-92 .. 1901-02 (2026-12-30)

The sweep listed 54 rows; most were readers keying the date differently («декаб. 1 Пятн.») or skipping a cell, with
the text otherwise equal to the database. 26 rows had a real difference; two scan checkers read them
(`repertoire/check/presence_checked_g1.json`, `_g2.json`, crops in `check/crops_presence/`) and Claude zoomed them
again. RG 2026-12-30: "okay let's take care of these". `apply_presence_rows_2026-12-30.py`, 22 edits on 11 pages, all
under standing rulings:
- **Database misreads:** «Тотъ свѣтъ» -> «На тотъ свѣтъ» (1895-96, 9 Oct Малый; «На» printed well inside the cell),
  «Джамиля» -> «Джамилэ» (1893-94, 31 Dec Мар.; э as on 25 and 6 Mar), «Накапунѣ» -> «Наканунѣ» (1898-99, 1 Nov
  Алекс.), «поставить» -> «поставитъ» (1898-99, 28 Dec Малый), «2789 р. — к.» -> «2789 р.» (1893-94, 2 Jan Большой).
  Each merged a stray one-off work into its real work.
- **Misprint restored:** «Конскъ-горбунокъ» (1893-94, 2 Jan Большой, Бенефисъ г. Хлюстина; с for е, no bar; both
  readers had silently corrected it); alias added.
- **Stops restored:** 10 genre stops, 2 receipts stops (1900-01, 28 Jan Алекс.), 2 date cells (1899-00, 29 Apr Большой
  and Новый, sharing the stopped date cell). **No stop after «р»:** «2168 р 33 к.» (1893-94), «1394 р  70 к.» (1901-02,
  wide space kept).
- **Not changed:** 1899-00 «2Э Суббота.» (a broken 9, read as 29); 1891-92 28 Feb «2-е д. бал. Фіаметта.» (scope-line
  stop, held for RG's final-stop question); 1895-96 26 Nov Алекс. second work and Малый kopecks (hidden at the fold;
  RG's physical-volume reading, Binding Fold Log 2026-10-27, stands); 1900-01 31 Dec «1652 р. 65 к.» (a faint stop
  printed; db right).

**Both promoted together 2026-12-30 (2f0accf8 -> d3bb1baa; RG "Promote both").** Curation, code and apply scripts
committed first (707df00). Backup `outputs/full_run_pre_promote_backup_2026-12-30_rep0203`. Production raw == trial raw
(`trial_rep0203p`); person_link 0 SHIFT; no .wal; new production v trial: 79 tables, 0 differ. Totals: 33,446 events
(includes no_performance / not_captured) and 3,698,148,595 kopecks unchanged; performances 33,460 -> 33,464; works
3,036 -> 3,031; works with no art form 71 -> 70. 1902-03: 1,392 events, 175,308,086 kopecks (unchanged).
Evidence: `evidence_rep_1902-03_misprints.png` (the «Волки н овцы» and «50 Среда.» zooms are in the checker crops
folder), `evidence_rep_presence_sweep_2026-12-30.png`.

## Repertoire 1903-04

Two blind readers on all 38 pages (p000-p037 = printed pp. 2-39; single-page format). The readers and the database
disagree on 418 cells; every one was checked on the scan (eleven checkers, `repertoire/check/checked_0304.csv`).
Verdicts:
- date cells: both readers 84, reader B 3, database 3, none 2;
- works: both readers 130, reader A 35, reader B 62, database 32, none 17;
- notes: both readers 7, reader A 2, reader B 1, database 5;
- receipts: both readers 25, reader A 4, reader B 3, database 1;
- whole-cell structure: both readers 2.
Confidence: high 351, medium 57, low 10. Letter-level readings and the low-confidence rows were zoomed again by Claude.
`presence_row_sweep.py` (now run every season, glob argument) found no hidden rows.

- **One RG ruling:** 10 Oct 1903 Большой (p. 7): the third letter of «Жизнь за Царя» prints like «а» («Жиань»; reader
  A). RG 2026-12-30: "It's з (Жизнь)". Database already right; no edit.
- **No-ruling items** (`apply_repertoire_1903-04.py`, 405 edits on 38 pages: 47 date cells, 260 works, 39 cell fields,
  12 split cells, 9 appended works, 2 dash cells; RG 2026-12-30 "then begin on the 1903-04 season"): genre and date
  stops restored; scope lines stored in printed order with no separate genre («2-е д. оп. Ромео и Джульетта»); «Измѣна»
  ×9 split into title + «драмат. легенда.»; «Новый скитъ, пьеса.» and «Каморро, опера.» split.
- **Database misreads merged into their works:** «Ламмэ» -> «Лакмэ», «Ловигринъ» / «Лозигринъ» -> «Лоэнгринъ»,
  «Камирская» -> «Каширская старина», «Кароагенѣ» -> «Троянцы въ Карѳагенѣ», «Валиирія» -> «Валкирія», «Елки» -> «У
  елки», «мут.» -> «шут.».
- **Misprints the database had silently corrected, restored** (aliases where the title would otherwise split):
  «Венеціансвій купецъ (Шейлокъ)», «Les projets da ma tante», «L' hôtel du libre èchange», «adiéux», «24 Помед.» ×3
  (Moscow 24 Nov; scan-verified `_MANUAL_DATE_OVERRIDES` entry, as «4 Ворникъ.»). Already stored as printed and kept:
  «Зимняя скавка», «Ваядерка», «Пригалъ кавалеріи».
- **4 Oct Маріинскій** (Спектакль ... памятника А. С. Пушкину): the seven programme items were in the note; now works
  in printed order, the note keeps the banner only. **20 Dec Большой** «Музыкально-Литературный вечеръ» and **10
  Jan Маріинскій** «Вечеръ романсовъ и мелодекламаціи» moved from the note into works.
- **Printed dash cells:** 13 Dec Новый and 17 Jan Маріинскій replace synthesized not_captured gaps.
- **Receipts:** two database misreads changed totals: Малый 9 Jan «1548 р. 82 к.» (was 32), Малый 8 Apr «510 р. 68 к.» (was 63),
  +55 kopecks. As printed, each with a `receipts_print_typos.csv` row so no total moves: «923 р. 40 в.», commas for
  stops «1433 р. 32 к,», «3569 р. 05 к,», «3598 р. 50 к,», «449 р. 80 к,».
- **«1 е, 2-е и 3-е д. бал. Тщетная предосторожность.»** (Большой 7 Dec, Бенефисъ г-жи Гримальди; no hyphen inked): the
  excerpt fallback in `build_entities.py` now strips a detached ordinal ending, so it stays a part of «Тщетная
  предосторожность» and the Moscow productions-list entry keeps its link.
- **No art form, left blank (unknown):** the four Pushkin scenes («Евгеній Онѣгинъ (изъ послѣднихъ главъ романа)»,
  «Сцены изъ Русалки», «Сцена у фонтана изъ Бориса Годунова», «Корчма на Литовской границѣ, сц. изъ Бориса Годунова»)
  and «Вечеръ романсовъ и мелодекламаціи»: no printed genre, drama or opera scenes undecidable from the cell.
- **Display-name audit list:** «Музыкально-Литературный вечеръ» now wins the display tie (CONCERT_SECTION_TITLES
  updated); entities.role display ties («донъ Пепино» / «донъ-Пепино», «графъ де Кастро», «флеръ де Фаринъ», «Алоиза-
  де-Гондолорье», «донъ Германдесъ») flip between identical builds -- the role tie-break is not deterministic.

**Promoted 2026-12-30 (d3bb1baa -> 5d6a9033; RG "Promote").** Curation, code and apply script committed 8a4379c first;
backup `outputs/full_run_pre_promote_backup_2026-12-30_rep0304`. Production raw == trial raw (`trial_rep0304`);
person_link 0 SHIFT; no .wal; new production v trial: 79 tables, 1 differs (entities.role, the four tied display names
above). Totals: 33,446 events (includes no_performance / not_captured) unchanged; 3,698,148,595 -> 3,698,148,650
kopecks; performances 33,464 -> 33,473; works 3,031 -> 3,026; works with no art form 70 -> 75. 1903-04: 1,411 events,
167,955,938 kopecks. Evidence: `evidence_rep_1903-04_zhizn.png`; checker crops in `repertoire/check/crops/1903-04_*`.

**For the box-office pass (after the full audit; RG 2026-12-30: return to revenue gaps for all art forms then).** After
promotion, Repertoire minus printed season totals for 1903-04 lines not in the reconciliation ledger (ballet exact;
opera rows 1903-04-01..17 in `outcome_ledger.csv`, row 08 still open): Михайловскій Russian drama +329.00 р. (54 = 54
events with receipts; not one misread digit, and the blind readers matched every stored figure in the column, so likely
the yearbook's own total or an event filed under another line); Новый Russian drama +18.00 р. (166 = 166);
Александринскій Russian drama −10.40 р. (185 with receipts v. 189 printed); Малый −1.48 р. (167 events v. 166 printed;
was −2.03 before this audit); Михайловскій French +0.98 р. (127 = 127); German troupe −3½ к. (25 = 25).

## Repertoire 1904-05

Two blind readers on all 44 pages (p000-p043 = printed pp. 90-133; single-page format; images from the largest embedded
PDF image, about 2,700 px wide). The readers and the database disagree on 389 cells; every one was checked on the scan
(eight checkers, `repertoire/check/checked_0405.csv`). Verdicts:
- date cells: both readers 125, database 3;
- works: both readers 146, reader A 11, reader B 13, database 22, none 13;
- notes: both readers 4, reader A 2, reader B 5, database 1;
- receipts: both readers 14, reader A 1, reader B 7, database 6;
- whole-cell structure: both readers 7, database 9 (the database is right on all nine; the two «28» date rows on p. 104,
  «28 Воскрес.» and «28 Понед.», confused the readers' keys; every printed cell is in the database).
Confidence: high 288, medium 84, low 17. Letter-level readings and the low-confidence rows were zoomed again by Claude.
`presence_row_sweep.py` found one row (Малый 23 Nov «Рабы, пьеса.»: genre stop), applied with the rest.

- **One RG ruling:** the two German-company «Prolog.» lines are two different works (RG 2026-12-30: "Keep them
  separate"). Александринскій 11 Mar 1904 (1903-04 p. 32, «Zum Besten des für die Krieger im fernen Osten, errichteten
  depots.», before «Wann wir altern» and «Liebes-Manöver») and Александринскій 8 Apr 1905 (p. 130, «Zum Vorfeier von
  Friedrich von Schillers hundertjährigem Todestage», before «Kabale und Liebe»). Neither names a parent, so neither is an
  excerpt (RG agreed: a prologue is an excerpt of the work it names; all seven named prologues already are). The 1905 one
  has its own research.work through `same_title_works.csv` (work_key «Schiller 1905»); raw keeps «Prolog.» in both.
- **No-ruling items** (`apply_repertoire_1904-05.py`, 313 edits on 41 pages: 50 date-cell groups, 151 works, 28 cell
  fields, 6 split cells, 1 inserted work, 2 dash cells): genre and date stops restored; date cells stored as printed
  («Воскрес.», «Понед.» where the database had expanded them; «Вторн.» where it had misread «Втори.»; «Четвергъ» where it
  had «Четвергь» / «Четверг.»); «Prolog.» inserted as the first bill line on 8 Apr 1905 (it had been read into the note).
- **Database misread merged into its work:** «Жаннина» ×4 -> «Жанина» (Александринскій 3 Dec and three more; stem count
  on the scan gives three letters between the а's).
- **Notes restored to the print:** «Безплятные спектакли для воспитанниковъ ...» ×3 (6 Dec morning, Маріинскій /
  Александринскій / Михайловскій; я for а), «Au benéfice de M-r Hittemans.» (Михайловскій 13 Nov), «... adieux aprés 10
  années de services» (Михайловскій 2 Apr), «Matinée a prix réduits, com.» (Михайловскій 13 Mar morning), «Бенефисъ
  вторыхъ артистовъ (Въ день 100-лѣтія ...)» (Александринскій 26 Apr; «день» was missing), and the note «Спектакли въ
  пользу Иверской Общины Краснаго Креста.» added to the Малый dash cell of 19 Apr morning.
- **Printed dash cells:** Маріинскій 30 Oct and 6 Nov replace synthesized not_captured gaps.
- **Split cells:** «Ночное, лѣтняя спена.» (Новый 19 Sep morning; ц printed as п) into title + genre; «Наканунѣ» and
  «Снѣгурочка» combined forms split with the genre stop added.
- **Receipts:** as printed, each with a `receipts_print_typos.csv` row so no total moves: colons «1849 р: 04 к.»
  (Александринскій 23 Sep), «714 р. 96 к:» (Малый 3 Oct), «286 р: 90 к.» (Новый 1 Oct morning; the three colons zoomed by
  Claude); commas «221 р. 54 к,», «763 р. 65 к,», «494 р. 23 к,», «1115 р. 95 к,», «599 р. 75 к,», «3048 р, 50 к.»,
  «1689 р, 90 к.»; «157 . 25 к.» (Михайловскій 24 Jan; no р inked). The first trial showed these 11 losing their kopecks.
- **Kept as the database has it (checked by Claude):** the Маріинскій 12 Sep scope line «1, 3 д. и 2-я карт. 4 д.
  балета.» belongs to «Волшебное зеркало» (4 acts; «Жемчужина» has 1), so it stays with that work; «Соломенная шляпка,
  вод.» (Новый 3 Jan; the д is broken, «вол.» undecidable); «Lustsp.» (a broken L, read «I.»); «Женитьба» (Новый 1 Jan; an
  е with no bar, not clearly с); «17 Пятница:» (Moscow, stored as printed).
- **Display-name audit list:** «Ненастье [ком,]», «Le Maître de Forges»; entities.role display ties («Каи-Ріу» /
  «Каі-Ріу», «Одетта—Одиллія» / «Одетта Одиллія», «донъ Германдесъ» / «донъ-Германдесъ», «фонъ-Ротбардтъ» / «фонъ
  Ротбардтъ», «донъ-Пепино») flip between identical builds.

**Promoted 2026-12-30 (5d6a9033 -> 6bd82e72; RG "Promote").** Curation and apply script committed 62cd586 first; backup
`outputs/full_run_pre_promote_backup_2026-12-30_rep0405`. The first promote run stopped at the raw-v-trial check on two
iCloud «usage_log N.csv» duplicates in the trial copy (the JSON was identical); it resumed from the parse step
(`trial_rep0405/promote_resume.sh`). Production raw == trial raw; person_link 0 SHIFT; no .wal; new production v trial:
79 tables, 1 differs (entities.role, two tied display names). Totals: 33,446 events (includes no_performance /
not_captured) and 3,698,148,650 kopecks unchanged; performances 33,473 -> 33,474; works 3,026 (−«Жаннина», +«Prolog»
1905); works with no art form 75 -> 76 (the new «Prolog»). 1904-05: 1,558 events, 156,715,493 kopecks. Evidence:
`evidence_rep_1904-05_prolog.png`; checker crops in `repertoire/check/crops/1904-05_*`.

**For the box-office pass (after the full audit).** 1904-05 Repertoire minus printed season totals (unchanged by this
audit): Moscow +1,120.80 р. (509 events with receipts v. 516 printed), Petersburg +17,826.27½ р. (539 v. 550); not broken
down by company yet.

## Repertoire 1905-06

Two blind readers on all 48 pages (p000-p047 = printed pp. 84-131; single-page format, even pages Petersburg, odd
pages Moscow; images about 5,500 px wide). The readers and the database disagree on 339 cells; every one was checked on
the scan (five checkers, `repertoire/check/checked_0506.csv`). Verdicts:
- date cells: both readers 41, reader A 3, database 6;
- works: both readers 140, reader A 9, reader B 7, database 25, none 25;
- notes: both readers 7, reader A 8, database 6;
- receipts: both readers 25, reader A 4, reader B 4, database 13;
- whole-cell structure: both readers 10, database 6 (the database is right on all six; the rows «23 Вторн.» (p. 111),
  «16 Среда.» (p. 120) and «1 Вторникъ» (p. 107), all misprinted dates with existing manual overrides, confused the
  readers' keys).
Confidence: high 262, medium 66, low 11. Letter-level readings and the low-confidence rows were zoomed again by Claude.
`presence_row_sweep.py` found one row (Новый 20 Nov «хроника.»: genre stop), applied with the rest.

- **Two RG rulings (2026-12-30):**
  - Маріинскій 24 Nov 1905 (p. 98) prints «3598 р. 5 к:». RG: "3,598.50": the house figure 3598 р. 50 к. is printed
    about 160 times 1894-95..1910-11 (26 other times this season); «5 к.» nowhere else. Raw as printed;
    `receipts_print_typos.csv` gives 359,850 kopecks (the database had 359,805).
  - Александринскій 4 Nov 1905 (p. 96) prints «Четыре дѣйствія комедіи / Послѣдняя жертва.» with no genre (the
    database had «Послѣдняя жертва», «ком.», i.e. the whole play). RG: "Yes, excerpt": stored in printed order as one
    scope line, an excerpt of «Послѣдняя жертва» (four of the five acts; like 1895-96, 1908-09 and 1909-10, already
    excerpts).
- **No-ruling items** (`apply_repertoire_1905-06.py`, 270 edits on 43 pages: 21 date-cell groups, 161 works, 33 cell
  fields, 31 split cells, 1 appended and 1 inserted work, 2 dash cells): genre and date stops restored; date cells stored
  as printed («30 Вторникъ.», «25 Четвергъ.», «19/23 Четвергъ.» where the database had «Четвергь», «Воскрес.» where it
  had «Воскр.»); 31 part-of-work lines in printed order with no separate genre (e.g. «1, 2, 3 и 4 д. оп. Гугеноты»,
  «2-е д. бал. Талисманъ», «Прологъ бал. Спящая красавица»).
- **Database misreads merged into their works:** «Анда» -> «Аида» (Маріинскій, p. 90; и and н alike in this face, read as
  Аида), «Вертепъ» -> «Вертеръ», «Каширская старшина» -> «Каширская старина», «Дарсвой пассажиръ» -> «Даровой пассажиръ»,
  «Иамѣна» -> «Измѣна», «Князь-Игорь» -> «Князь Игорь» (a stray high mark, not a hyphen).
- **Bill lines and notes:** «Музыкальное и литературное отдѣленія» (Александринскій 24 Sep 1905 benefit) moved from the
  note to the bill, in bill type after «Въ старые годы» (a concert section, `CONCERT_SECTION_TITLES`);
  «Il faut qu'une porte soit ouverte ou fermée, proverbe.» (Михайловскій, p. 118) moved from the note to the bill as its
  first line. Notes restored to the print: «Au bénéfice de M-r Hittemans,», «Бенефисъ Ф. И. Шаляпина,», «... дешевыхъ
  квартиръ ...» (the database had «дёшевыхъ»; a speck, not ё). Новый 20 Nov (p. 99) is a morning (session label printed).
- **Printed dash cells:** Новый 5 Nov and 1 Feb replace synthesized not_captured gaps.
- **Dates:** «1 Четворгъ.» (Moscow 1 Sep, p. 85) dated 1905-09-01 by a new manual override; the p. 112 override (every
  weekday one day ahead) now keys on the restored «25 Четвергъ».
- **Receipts:** as printed, each with a `receipts_print_typos.csv` row so no total moves: commas «1408 р. 51 к,»,
  «842 р, 89 к.», «2493 р, 24 к.», «887 р, 02 к.», «558 р. 55 к,», «1377 р, 56 к.», «3005 р, 68 к.», «2759 р. 38 к,»;
  colons «3325 р: 95 к.», «1146 р. 64 к:»; «266 г. 42 к.» (Александринскій 28 Apr, p. 128; г for р). The first trial
  showed these 11 losing their kopecks (or, for «266 г.», the total).
- **Curation the build needed:** excerpt links for «Прол. бал Спящая красавица» (no stop after бал) and «3-я карт. 1-го
  д,, 1 и 2 карт. оп. Донъ-Жуанъ» (doubled comma), which the excerpt pattern does not read; the existing «1-е и 2-е д,
  Тщетная» row repointed to its work's display title; «Фаустъ, оц.» kept in the opera (`work_artform_overrides.csv`);
  aliases «Благотворительна», «Правда хорощо …»; the ballet-parent key follows the restored «… дивертиссементъ». An alias
  for «Il faut qu' une …» was dropped: 1902-03 prints «qu' une» nine times, a house style, not a misprint, and it already
  matched.
- **Kept as the database has it (checked by Claude):** «23 Четв» (p. 123; a faint raised point is a stop), «3598 р.» rows
  elsewhere, «Злая сила, оп.» (Александринскій 12 Dec; already listed in genuine_print_typos.md).
- **Display-name audit list:** restoring stops splits the majority printing of «Il faut qu'une porte…» (display now
  «qu' une», com.) and «Un gendre en surveillance» (now «Un Gendre en Surveillance», com.); entities.role display ties
  («графъ де Кастро», «Алоиза де Гондолорье», «Одетта—Одиллія», «донъ-Германдесъ», «флеръ-де Фаринъ», «фонъ-Ротбардтъ»)
  flip between identical builds.

**Promoted 2026-12-30 (6bd82e72 -> e0189e5b; RG "Promote").** Curation and apply script committed 3315c27 first; backup
`outputs/full_run_pre_promote_backup_2026-12-30_rep0506`. Production raw == trial raw; person_link 0 SHIFT; no .wal; new
production v trial: 79 tables, 0 differ. Totals: 33,446 events (includes no_performance / not_captured) unchanged;
3,698,148,650 -> 3,698,148,695 kopecks (the 3,598.50 ruling); performances 33,474 -> 33,476; works 3,026 -> 3,021; works
with no art form 76 -> 77 (the new concert section). 1905-06: 1,612 events, 130,674,182 kopecks. Evidence:
`evidence_rep_1905-06_rulings.png`; checker crops in `repertoire/check/crops/1905-06_*`.

**For the box-office pass (after the full audit).** No printed season totals are loaded for 1905-06
(`research.season_stat_check` has no 1905-06 rows), so there is no printed-v-Repertoire gap to note for this season.

## Repertoire 1906-07

Two blind readers on all 50 pages (p000-p049 = printed pp. 84-133; single-page format, even pages Petersburg, odd
pages Moscow; images about 1,970 x 2,170 px, so readers and checkers zoomed every doubtful figure 4-8x). The readers
and the database disagree on 864 cells; every one was checked on the scan (eight checkers,
`repertoire/check/checked_0607.csv`). Verdicts:
- date cells: both readers 502 (all a printed stop after the weekday, missing in the database);
- works: both readers 164, reader A 63, reader B 17, database 28, none 24;
- notes: both readers 16, reader A 8, reader B 6, database 8;
- receipts: both readers 20, reader B 1, database 2;
- whole cells: both readers 5 (the Новый театръ dash cells, 12-16 Mar 1907, p. 121).
Confidence: high 806, medium 55, low 3. Letter-level readings, every receipts disagreement and the low-confidence rows
were zoomed again by Claude. `presence_row_sweep.py` found no database cell the readers missed.

- **RG rulings (2026-12-30), broken receipts digits, one at a time from the crops:**
  - Маріинскій 4 Dec 1906 «Лакмэ» (p. 100) «35?5 р. 30 к.»: "It's a 9 (3595)" (database 3555; ledger 1906-07-12).
  - Новый 9 Feb 1907 «Факелъ въ тайникѣ» (p. 115) «36? р. 96 к.»: "It looks like a weird 0. But i'm not really
    sure." then "Store 360" (database 363; ledger 1906-07-06). A tentative reading: check against a HathiTrust copy.
  - Александринскій 2 Mar 1907 evening «На распашку» (p. 118): "It's an 8 (1808)" (database 1803, left as "3 or 8"
    in the October reconciliation; ledger 1906-07-11).
  - Михайловскій 14 Mar 1907 (p. 120) «64? р. 70 к.»: "It's a 4 (644)": the stored value stands (readers and checker
    had read 641).
  - Михайловскій 22 Mar 1907 (p. 122) «540 р. 2? к.»: "a 5, but not sure" then "Store 25" (database 23; ledger
    1906-07-14). Tentative, like 9 Feb.
  - Still deferred to a HathiTrust copy (RG 2026-10-29, unchanged): Большой 28 Jan «2321 р. 5? к.», Михайловскій
    6 Feb «11?7 р. 08 к.», Михайловскій 4 Mar «128? р.».
- **RG ruling, one work:** «Перепелка» (5 printings) and «Перепалка» (3 here, all 4 of 1907-08), Александринскій,
  «сц.», every letter whole. The 1907-08 «Списокъ пьесъ» names the play «Перепалка. Сцена въ 1 д., соч. Густава Вида»
  (`docs/eval/reconciliation/1907-08_play_list.csv`); 1906-07 printed no play list (its ProductionStats scan is the
  totals page only). RG: "Yes, one work": «Перепелка» joins «Перепалка» by alias; printings verbatim.
- **No-ruling items** (`apply_repertoire_1906-07.py`, 766 edits on 46 pages: 164 date-cell groups (a date stop is one
  printed cell shared by every theatre on the row), 226 works, 33 cell fields, 5 dash cells): genre stops restored
  (пьеса., drame., pièce., Lustspiel., драмат. легенда., ...); «pièce nouv.» (28 Oct, p. 94) and «com-vaud.» (7 and
  8 Oct, p. 90) as printed; «Мефистофель, оп,» (15 Dec, p. 104) as printed.
- **Misprints kept verbatim, joined to their works by alias** (each zoomed: whole wrong sorts, not damage): «Le
  bonhamme Jadis» (7 Nov, p. 96), «Le cultivateur dé Chicago» (28 Feb, p. 118), «Ganzague» (7 Oct, p. 90), «Le revel»
  (8 Oct, p. 90), «Le chance du mari» (12 Oct, p. 92), «La nouveau jeu» (2 Jan, p. 106), «La prix de vertu» (11 Jan,
  p. 108), «Le commode de Victorine» (24 Feb, p. 116), «Съ повымъ годомъ» (4 Apr, p. 124), «Das aite Heim» (9 Apr,
  p. 124), «Авдокатъ Стенсгоръ» (Новый 3 Feb, p. 113); «Борьба за престолъ, дг.» (Малый 19 Feb, p. 117) via the
  genre group. The last nine (and «Перепелка») were one-printing works in production; works 3,021 -> 3,011.
- **Notes:** banner notes cut back to the banner (the database had copied the bill lines into them: 19 Nov Большой,
  25 Nov and 2 Dec Михайловскій, 26 Nov and 3 Dec Александринскій, 10 Apr «Das Blumenboot»); banners restored to the
  print: «Стопятидесятилѣтіе Императорскихъ С.-Петербургскихъ театровъ.» (30 Aug, missing), «Въ пользу школъ ...»
  (17 Feb; database «школы»), «Безплатные спетакли ...» (14 Nov, Moscow, three cells), «Безплатный спектанль ...»
  (26 Nov), «... Театралькомъ Училищѣ.» (24 Apr; «Театраль-|комъ»), stops after «Бенефисъ оркестра.» and the 21 Oct
  Большой note.
- **Printed dash cells:** Новый театръ 12-16 Mar 1907 (p. 121) replace five synthesized not_captured gaps.
- **Receipts:** as printed: «3067 к. 08 к.» (Большой 16 Nov, p. 99) and «3600 р. 30 к,» (Маріинскій 8 Jan, p. 108)
  with new `receipts_print_typos.csv` rows (the trial showed «к,» losing its kopecks); missing stops after «р»/«к»
  (ten cells) parse unchanged; Маріинскій 16 Dec (p. 104) prints no receipts at all (database «—»). Two existing
  typo rows (p. 105 «1041 и.», p. 119 «433 к.») follow the restored date stops.
- **Kept as the database has it (checked by Claude):** «Husarenlieber, Lustspiel.» (3 Apr; a misshapen i-dot, not
  «ì»); scope lines in printed order (readers rewrote them as «title, genre»); curly v straight apostrophes (cosmetic).
- **Held (deferred final-stop question):** 25 stops after bare titles and scope lines, e.g. «5-е д. тр. Димитрій
  Самозванецъ.», «3-е д. бал. Раймонда.», «Le bonheur, mesdames.».
- **Display-name audit list:** entities.role display ties («донъ-Германдесъ», «графъ де-Кастро», «донъ-Пепино»,
  «Алоиза де Гондолорье», «флеръ-де Фаринъ», «Коломба де Гальфонтенъ») flip between identical builds.

**Promoted 2026-12-30 (e0189e5b -> b443bb56; RG "Promote").** Curation and apply script committed 8078c21 first; backup
`outputs/full_run_pre_promote_backup_2026-12-30_rep0607`. Production raw == trial raw; person_link 0 SHIFT; no .wal; new
production v trial: 79 tables, 1 differs (entities.role, the six display ties above). Totals: 33,446 events (includes
no_performance / not_captured) unchanged; 3,698,148,695 -> 3,698,152,897 kopecks (the four receipts rulings: +4,000,
−300, +500, +2); performances 33,476 unchanged; works 3,021 -> 3,011 (the ten aliases); works with no art form 77
unchanged. 1906-07: 1,713 events, 182,131,651 kopecks. Evidence: `evidence_rep_1906-07_rulings.png`; checker crops in
`repertoire/check/crops/1906-07_*` (titles: `1906-07_titles/`).

**For the box-office pass (after the full audit).** `research.season_stat_check` 1906-07, Repertoire minus printed:
SP receipts +1,381.69 р. (was +1,336.67; 609 events v 575 printed), Moscow +7,869.31 р. (was +7,872.31; 619 v 610).
The ledger rows 1906-07-06/-11/-12/-14 carry the per-theatre gaps; their "now" figures move by the rulings above.
Still on the HathiTrust list: 28 Jan (Большой kopecks), 6 Feb and 4 Mar (Михайловскій); 9 Feb and 22 Mar are RG's
tentative readings, worth confirming there too.

## Repertoire 1907-08

Two blind readers on all 50 pages (p000-p049 = printed pp. 76-125; single-page format, even pages Petersburg, odd
pages Moscow; images about 5,800 px wide). The readers and the database disagree on 400 cells; every one was checked
on the scan by checker agents (`repertoire/check/checked_0708.csv`). Verdicts:
- date cells: both readers 125 (the weekday as printed, e.g. «27 Четвергъ.» where the database had «27 Четв.»);
- works: both readers 183, reader A 19, reader B 1, database 13, none 23;
- notes: both readers 7, reader A 1, reader B 1, database 9, none 5;
- receipts: both readers 9, reader B 2, database 1;
- whole cells: both readers 1 (the Малый dash cell of 5 Jan 1908, p. 101).
Confidence: high 347, medium 52, low 1. Claude zoomed again: letter-level readings, every receipts disagreement, the
low-confidence row and every receipts digit a reader called damaged, even where both readers agreed with the
database. `presence_row_sweep.py` found no database cell the readers missed.

- **Method gap found and closed: scope prefixes.** The reads keep each work's full printed `line` and a `title`.
  Readers often dropped a scope prefix («1-е д. оп.») from the title. The diff compares titles only, so a prefix lost
  on BOTH sides went unflagged. A new sweep (`outputs/full_reread_audit_2026-12-24/tools/prefix0708.py <season>`,
  reader line v stored title) found one such cell here: the 7 Dec Фриде farewell benefit (p. 94), whose bill lines
  («1-е д. оп. Царская невѣста.», «1-я карт. 1-го д. оп. Евгеній Онѣгинъ.», «3-е д. оп. Ромео и Джульетта.», …) the
  database had kept only in the note; they are now works. On 1898-99..1906-07 it found nothing missed (all hits were
  matcher artefacts). On the spread seasons it found two promoted cells, logged for RG and not changed:
  - 1895-96 pair016 s6/s47: «1-е, 2-е, 3-е и 4-е д. оп.» sits in the note and the title is bare;
  - 1897-98 pair022 s6/s19: the German bill lines are only in the note.
- **RG rulings (2026-12-30):**
  - Александринскій 17 Oct 1907 (p. 84) «6?7 р. 06 к.»: shown beside a clean 9 two cells below («636 р. 69 к.»), "it
    looks like a broken 9 to me": 697 (database 677; ledger 1907-08-10 now −40.03).
  - Charity masquerade balls: "Not a work"; "I want to be able to search them, but not as works". «Балъ-маскарадъ.» is
    printed with no genre or receipts under a charity heading:
    - Маріинскій 27 Oct 1907, p. 86;
    - Михайловскій 7 Jan 1908, p. 100;
    - Маріинскій 26 Jan 1908, p. 104;
    - Маріинскій 31 Jan 1909.

    These had folded into Verdi's opera. `same_title_works.csv` now keeps them apart, and `NOT_A_WORK_KEYS`
    (build_research_model.py) gives them item_kind «masquerade ball», no art form and entry_kind «programme item». They
    are not counted in event.n_works. The opera keeps 25 performances.
- **Read as printed without a ruling (checked by Claude):**
  - Михайловскій 12 Jan 1908 (p. 100), «1826 р. — к.»: the last digit has a closed lower loop, like the clean 6s on
    p. 104 (database 1825).
  - Every other damaged digit a reader flagged holds as stored: 543.05, 941.95, 568.65, 603.25, 3048, 729.35, 757,
    2257, 1399, 3518, 1905, 1552, 1885.25, 3976.50, 1644.75, 2380.
  - «.575» (Малый) is a real stop.
  - The mark before «465» (Александринскій) is a smudge, not a 1.
- **No-ruling items** (`apply_repertoire_1907-08.py`: 424 edits on 43 pages, made up of 53 date-cell groups, 263
  works, 18 cell fields, 15 splits, 2 bill lines and 1 dash cell):
  - Weekdays and stops as printed; genre stops restored.
  - Scope lines that print the genre before the title are kept in printed order with no separate genre («1, 2, 3 и 4
    дд. оп. Гугеноты», «4-е д. оп. Гугеноты», «3-е д. оп. Аида»). The database had moved «оп.» behind the title.
  - Descriptors folded into the title, with the genre repeated, now split as printed:
    - «Les Fresnay», «Les coteaux du Médoc», «Le commissaire est bon enfant»: com. nouv.;
    - «La neige»: pièce-nouv.;
    - «Le coeur et le reste»: com. vaud.;
    - «Die Räuber», «Die Rabensteinerin»: Schausp.
  - Titles corrected from the print («Валкирія», «Тангейзеръ», «Кавказскій плѣнникъ», «Сказаніе о невидимомъ градѣ
    Китежѣ…»). Each is already the majority spelling, so no alias was needed.
  - Genres the print does not show were removed: «Ифигенія въ Авлидѣ», «Комедія о настоящей бѣдѣ…», the «оп.» of
    Китежъ (p. 78), and the genre stored for «Раскольниковъ и Порфирій Петровичъ…». These four works are now "pending
    RG: no printed genre".
  - «Жизнь человѣка»: genre «представленіе.» as printed.
- **Bill lines and notes:**
  - «Литературно-Музыкальное отдѣленіе.» (Маріинскій, p. 84) became a bill line, and so did «Балъ-маскарадъ.» (7 Jan
    Михайловскій, p. 100; the database note had «Баль»).
  - Notes cut back to the banner on pp. 84, 94 and 100.
  - «Убѣжища» (p. 100), «M-elle» (p. 104) and «Пушкинскаго дома» (p. 118) now read as printed.
- **Printed dash cell:** Малый 5 Jan 1908 (p. 101).
- **Receipts:** stored as printed.
  - Where a comma made the parser drop the kopecks, new `receipts_print_typos.csv` rows keep them: «957 р, 50 к.»
    (Большой 9 Sep morning, p. 77), «2786 р. 93 к,» (Большой 4 Dec, p. 93), «1281 р, 85 к.» (Малый 7 Feb, p. 107).
  - «799 р. 92½ к.» (Михайловскій 26 Dec, p. 98): the ½ is cut off at this image's edge and was read on the facing
    page's image.
  - Missing stops parse unchanged.
  - A 1900-01 row in the typo file had an unquoted comma in its basis (12 fields). It is now quoted; no value changed.
- **Kept as the database has it:**
  - The standalone Зилоти concerts (banner in the note, works empty) were not changed in this pass.
  - Curly v straight apostrophes are cosmetic.
- **Genre misprints kept verbatim; art form unchanged** (checked in the trial):
  - «Коппелія, оп.» (Большой 11 Nov, p. 89), «Баядерка, оп.» (Большой 13 Jan, p. 101) and «Конекъ-Горбунокъ, оп.»
    (Большой 10 Feb, p. 107) stay ballet.
  - «Карменъ, бал.» (Большой 16 Sep, p. 79) stays opera.
- **Held:** final stops after bare titles and scope lines (the standing deferred question).
- **Follow-ups, ruled 2026-12-31 (in the code; they take effect at the next research rebuild):**
  - «Литературно-Музыкальное отдѣленіе» (Маріинскій 13 Oct 1907, p. 84): RG "Yes, concert section". It is added to
    CONCERT_SECTION_TITLES, like «Музыкальное и литературное отдѣленія» (1905).
  - «Раскольниковъ и Порфирій Петровичъ, двѣ сцены изъ ром. Преступленіе и наказаніе.» (12 and 15 Oct, pp. 82, 84, no
    genre): RG asked whether a production list could settle it. The 1907-08 «Списокъ пьесъ» (p. 128, Русская драма *34,
    scan checked by Claude) lists one production with 13 dates, which are exactly the Repertoire's 13 printings, 12 and
    15 Oct among them. RG: "Yes, one work". Two `work_title_aliases.csv` rows join the long title to «Раскольниковъ и
    Порфирій Петровичъ» (сц.).
  - «Ифигенія въ Авлидѣ» (Маріинскій 9 Feb 1908, p. 106): a charity performance for the Общество защиты дѣтей отъ
    жестокаго обращенія, with no genre and no receipts printed.
    - Searched in the Yearbook, without result:
      - every section of the «Списокъ пьесъ» (scan): the drama list runs «Жанина», «Жеманницы», «Коломбина»; the
        opera list runs «Золото Рейна», «Кавказскій плѣнникъ»;
      - the p. 126 season-total footnotes (benefits and free performances only);
      - the database: no other performance of the title; reviews and credits have nothing.
    - Gluck's opera or Euripides' tragedy is undecided. RG: "Leave open, log it". It is in OPEN_ART_FORMS with art form
      blank.
    - **Lead for later (secondary sources):** a St Petersburg newspaper or theatre weekly («Театръ и Искусство»,
      «Обозрѣніе театровъ») of early February 1908, for a playbill or notice of this charity performance (who performed,
      opera or play).
  - «Комедія о настоящей бѣдѣ Московскому Государству, о царѣ Борисѣ и о Гришкѣ Отрепьевѣ, Александра Сергѣева Пушкина.»
    (Маріинскій 14 Apr 1908, p. 118): a benefit for the Pushkin memorial fund («на устройство Пушкинскаго дома»).
    - No genre and no receipts are printed, and it is in no section of the «Списокъ пьесъ».
    - Not from the print (Claude): this is the title of the first version of Pushkin's «Борисъ Годуновъ».
    - RG: "Leave it open". It is in OPEN_ART_FORMS with art form blank, not connected to the «Борисъ Годуновъ» drama
      (Александринскій 26 Apr 1899, Михайловскій 21 Jan 1908) or the opera.
  - **The two older cells the prefix sweep found** (scan crops `repertoire/check/crops/1907-08_zoom/prefix_1895-96_pair016.jpg`,
    `bill_1897-98_pair022.jpg`):
    - 1895-96 pair016, Маріинскій 25 and 31 Jan 1896: the act line «1-е, 2-е, 3-е и 4-е д. оп.» was printed above
      «Гугеноты.» / «Вражья сила.» and stored only in the note, so the database counted whole operas. RG 2026-12-31:
      "okay, confirming that we treat these as excerpts of a larger work". Joined in printed order, genre None, note
      emptied (`apply_scope_line_followup_1895-96_pair016.py`). Now excerpts of «Гугеноты» / «Вражья сила», like the
      nine other «1-е, 2-е, 3-е и 4-е д. …» cells.
    - 1897-98 pair022, Маріинскій 15 Mar and 22 Mar 1898 morning: the German charity bills (banner plus act lines and
      «Concert-Abtheilung.») were all in the note, so both events had no works. RG 2026-12-31: "Yes, apply 1897-98". The
      banners stay in the note; the 7 bill lines are works (`apply_bill_lines_followup_1897-98_pair022.py`). «3·ter»:
      a broken hyphen read as «3-ter».
      - Your 2026-10-23 ruling (#141) labelled these two annotation-only events German opera through `event_labels.csv`.
        That label applies only to events with no works, so its two rows were removed; the works now carry the
        discipline.
      - «Concert-Abtheilung.» joins CONCERT_SECTION_TITLES. Two narrow rules (build_research_model.py) make it a concert
        item, and German opera when the rest of the bill is German opera.
      - Result: both events are German opera only, and the season's German opera count stays 31 (printed
        «Нѣмецкихъ оперныхъ» 31); German drama is unchanged at 35.
      - «3-ter Akt aus der Oper Siegfried.» is linked to the troupe's «Siegfried» (`work_excerpt_links.csv`, as for
        Walküre/Holländer).
      - Tannhäuser, Fidelio, Die lustigen Weiber (only Russian-titled parents) and Parsifal (no parent): RG 2026-12-31
        "Leave them unlinked". They are filed as German opera with no parent.
  - **Trial** (`outputs/full_reread_audit_2026-12-24/trial_followups_1231`, from production dc91d294), compared with
    production:
    - events 33,446 = (includes no_performance / not_captured); receipts 3,698,154,997 kopecks =;
    - performances 33,478 -> 33,485; works 3,004 -> 3,010; works with no art form 82 =;
    - person_link 0 SHIFT; no .wal; entities.role: 3 display ties.
  - **Promoted 2026-12-31 (dc91d294 -> 59a0c86c; RG "go ahead and promote").** Curation committed first (e4814dc). Backup:
    `outputs/full_run_pre_promote_backup_2026-12-31_followups`. Production raw == trial raw; person_link 0 SHIFT; no
    .wal. New production v trial: 79 tables, 1 differs (entities.role, display ties only). Totals: 33,446 events
    (includes no_performance / not_captured), 3,698,154,997 kopecks, 33,485 performances, 3,010 works (82 with no art
    form). Cross-language and cross-troupe work linking is parked until after the audit (RG; research_questions.md,
    Future directions 11).

**Promoted 2026-12-31 (b443bb56 -> dc91d294; RG "Promote").**
- The curation and apply script were committed first (09634e6). Backup:
  `outputs/full_run_pre_promote_backup_2026-12-31_rep0708`.
- Production raw == trial raw; person_link 0 SHIFT; no .wal.
- New production v trial: 79 tables, 2 differ: entities.role (four display ties) and entities.work_id_crosswalk
  (recorded_on date only).
- Totals:
  - 33,446 events (includes no_performance / not_captured), unchanged;
  - 3,698,152,897 -> 3,698,154,997 kopecks (+2,000 for 697, +100 for 1826);
  - performances 33,476 -> 33,478 (the two bill lines);
  - works 3,011 -> 3,004;
  - works with no art form 77 -> 82 (the four "pending RG" above, plus the masquerade-ball row);
  - 1907-08: 1,707 events, 177,680,923 kopecks.
- Evidence: `evidence_rep_1907-08_rulings.png`; crops in `repertoire/check/crops/1907-08_*` (digits in
  `1907-08_zoom/`).

**For the box-office pass (after the full audit).** `research.season_stat_check` 1907-08, Repertoire minus printed:
- SP receipts −4,715.50 р. (was −4,736.50); 624 events v 554 printed, 545 with receipts.
- Moscow +96.00 р. (unchanged); 434 v 396.
- Ledger 1907-08-10 (Александринскій) now −40.03.

## Repertoire 1908-09

Two blind readers on all 54 table pages (p001-p054 = printed pp. 2-55; odd pages Petersburg, even pages Moscow, whose
Новый театръ column is all dashes; the embedded scan images are about 2,300-2,500 px wide, so readers enlarged 2-3x).
The readers and the database disagree on 254 cells; every one was checked on the scan by four checker agents
(`repertoire/check/checked_0809.csv`). Verdicts:
- works: both readers 187, reader A 7, reader B 1, database 9, none 10;
- receipts: both readers 4, reader A 7, reader B 3;
- date cells: both readers 8, reader A 3;
- notes: both readers 1, reader A 2, reader B 1, database 5;
- whole cells: database 3, both readers 3 (the two «4» rows of p022, below).
Confidence: high 216, medium 38, low 0. Claude zoomed again every medium-confidence receipts cell, the two
genre-order cells and the one receipts digit no checker could read. `presence_row_sweep.py` found no database cell the
readers missed; the scope-prefix sweep (`prefix0809.py`) found 8 printed lines that start with a numeral, all stored.

- **RG ruling (2026-12-31), Александринскій 11 Oct 1908 (p. 10):** the database had «152 р. 34 к.», three digits.
  The print has four (as wide as 1545, 1045, 1835 and 1459 in the same column); the third is almost blank, with only a
  short stroke at the top left and a speck at the baseline. RG: "it's either a 5 or a 3", then "the top looks like a
  five. store it as a 5 with the note that it's unclear". Stored «1552 р. 34 к.», the doubt in the event's
  `_fix_note`. The season totals cannot decide it: SP Russian drama (printed 223 events, 281,966 р. 05 к.) misses by
  317.43 р. with 152, and overshoots by 1,042.57-1,102.57 р. with any four-digit reading (1,062.57 with 1532, 1,082.57 with 1552), so other differences exist
  in that company. (The issue #93 sweep had logged this cell in genuine_print_typos.md as "15?2"; the stored value was
  never changed.)
- **No-ruling items** (`apply_repertoire_1908-09.py`: 225 edits on 46 pages, made up of 11 date cells, 196 works, 16
  cell fields, 1 bill line and RG's note):
  - Date cells as printed: «17 Среда» (17 Sep, p. 4) and «14 Пятница» (14 Nov, p. 17) carry no stop; «8 Пятница·»
    (8 May, p. 55) a raised point.
  - Genre stops restored where printed, and raised points «·» kept (e.g. «Сполохи, пьеса·», «Вожди, эпизоды·»,
    «Ревизоръ, ком·»); «Жизнь за царя, оп,» (Большой 21 Oct, p. 13) has a comma.
  - Notes: «Въ 1-й разъ,» (Михайловскій 27 Sep, p. 6) and «…Александры Ѳеодоровны·» (Маріинскій 14 Apr, p. 50) as
    printed.
- **Bill line:** Большой 20 Dec 1908 (p. 25), the 75th anniversary of the anthem. «Концертное отдѣленіе изъ сочиненій
  А. Львова.» is printed in title type below the banner, so it is a bill line: moved from the note to the works,
  printed first, and added to `CONCERT_SECTION_TITLES` (a programme item, RG 2026-11-03). The banner stays in the note.
- **Receipts:** stored as printed. Ten new `receipts_print_typos.csv` rows keep the totals where the parser drops the
  kopecks:
  - raised points «3598 р· 50 к.» (Маріинскій 11 Sep), «3600 р· 30 к.» (Маріинскій 6 Oct), «516 р· 50 к.»
    (Большой 4 Feb morning), «1171 р. 68 к·» (Малый 25 Oct), «560 р. 35 к·» (Малый 11 Mar);
  - commas «3505 р. 25 к,» (Маріинскій 26 Oct evening), «3598 р, 50 к.» and «439 р. 90 к,» (Маріинскій and
    Александринскій 17 Feb);
  - a colon «1295 р. 15 к:» (Большой 7 Apr);
  - «1321р. 62 ½ к.» (Михайловскій 20 Feb), no space before «р.».
  - The short kopeck dash «–» (Михайловскій 29 Oct and 9 Jan) parses unchanged.
- **The database was right on the act lines.** «Послѣдняя жертва, 1, 2, 4 и 5 д(ѣйствія) изъ ком(едіи).» (Малый,
  pp. 7, 9, 13, 23, 25, 27), «2-е д.—Лебединое озеро.» (Большой 7 Dec) and «2-е д. бал. Корсаръ.» / «4-я карт. 3-го
  д. Аленькій цвѣточекъ.» (Маріинскій 16 Nov) are printed as stored; readers had dropped them or added a genre.
- **p022, two rows dated «4»:** «4 Четвергъ.» then «4 Пятница.» (for 5 December). Both rows' cells exist for every
  theatre; raw keeps «4 Пятница.» and the research date is already 5 Dec 1908 (known_issues #93).
- **Kept as the database has it:**
  - Not representable in title + genre: «Petit chagrin. com. n.» (Михайловскій 23 Sep) and «Ромео и Джульетта. оп.»
    (Маріинскій 14 Apr) print a stop for the comma; «La belle m-me Héber pièce.» (Михайловскій 3 Feb) has no comma.
  - Малый 20 Mar 1909 (Gogol centenary): printed «Женитьба, оп. (1-е дѣйствіе).». The stored «Женитьба (1-е
    дѣйствіе)», оп. stays: `work_excerpt_links.csv` keeps it apart from Gogol's comedy (RG 2026-11-03).
  - Новый театръ 4 Feb 1909: the free-performance banner runs across the row into a dash cell; a cell with no
    performance gets no banner.
  - Маріинскій 12 Apr «3387 р. 90 к.»: a faint, under-inked stop after «р» (Claude).
  - The two concerts printed wholly in banner type (Большой 8 Mar, Маріинскій 19 Mar) stay as notes with no works, as
    the standalone Зилоти concerts did in 1907-08.
  - Curly v straight apostrophes are cosmetic.
- **Genre misprints kept verbatim; discipline unchanged:** «Карменъ, др.» (Большой 23 Sep) and «Черевички, эп,»
  (Маріинскій 6 Feb) stay opera; «Сполохи, ком.» (3 Nov) stays Russian drama.
- **Held:** final stops after bare titles and scope lines (9 cells, e.g. «Un négociant de Besançon.»,
  «Дивертиссментъ.»).
- **Promoted 2026-12-31** (RG: "Promote"): production 59a0c86c -> c284b506; curation commit f41cdf6. New production v
  trial: 79 tables, 1 differs (entities.role display ties only); person_link 0 SHIFT.
  - events 33,446 (unchanged);
  - 3,698,154,997 -> 3,698,294,997 kopecks (+140,000 for 1552);
  - performances 33,485 -> 33,486 and works 3,010 -> 3,011 (the concert section);
  - works with no art form 82 -> 83 (the concert section, a programme item);
  - 1908-09: 1,668 events, 985 with receipts, 178,597,903 kopecks.
- Evidence: `evidence_rep_1908-09_rulings.png`; crops in `repertoire/check/crops/1908-09_*`.

**For the box-office pass (after the full audit).** `research.season_stat_check` 1908-09, Repertoire minus printed:
- SP +9,721.01 р. (was +8,321.01); 608 events v 553 printed, 546 with receipts; the Repertoire's SP charity events
  carry 8,638.50 р.
- Moscow +10,775.35 р. (unchanged); 445 v 439.

## Repertoire 1909-10

Two blind readers on all 56 table pages (p001-p056 = printed pp. 2-57; odd pages Petersburg, even pages Moscow, whose
Новый театръ column is all dashes; embedded scan images about 2,500-2,600 px wide, extracted from the PDF because
`outputs/full_run/images` has no 1909-10 renders). The readers and the database disagree on 401 cells; every one was
checked on the scan by four checker agents (`repertoire/check/checked_0910.csv`). Verdicts:
- works: both readers 274, reader A 10, reader B 6, database 5, none 20;
- receipts: both readers 13, reader A 1, none 1;
- date cells: both readers 46, none 3;
- notes: both readers 14, reader A 2, reader B 1, database 2, none 2;
- whole cells: both readers 1 (the missing dash cell, below).
Confidence: high 358, medium 42, low 1 (the 12 Oct fraction, below). Claude zoomed again the receipts and letter-level
cells, the medium-confidence ones and the raised points. `presence_row_sweep.py` found no database cell the readers
missed; the scope-prefix sweep (`prefix0910.py`) found one act line split between title and note (21 Apr, below) and
the five numbered bills.

- **RG ruling (2026-12-31), numbered programmes:** five benefit bills number their items «1)», «2)» … (Маріинскій
  18 Dec 1909 p. 24, 6 Feb p. 34 and 28 Feb p. 40; Большой 10 Feb p. 37; Александринскій 24 Feb, Савина's 35-year
  jubilee, p. 38). No title in the database had ever kept such numbers. RG: "drop the numbers but store them in the
  notes". Titles stay without the numbers; each event's note now ends with the numbered bill verbatim, one item per
  line after the banner, and `_fix_note` quotes the ruling. The act lines in these bills had been given genres that
  are not printed («2 д. оп. Снѣгурочка.», оп.): removed (scope lines carry no genre). The 1910-11 title «1)-е 1 д.
  бал. «Донъ-Кихотъ»» keeps a number and should follow this ruling when that season is audited.
- **Already ruled, kept:** «Шоиеніана» (Маріинскій 8 Apr, p. 48): both readers and a checker (medium) read п, but RG
  read the scan on 2026-09-30 and ruled и printed (`RESEARCH_TITLE_CORRECTIONS` gives «Шопеніана» in research).
  «3049 р. 78⅞ к.» (Большой 12 Oct, p. 11): Claude's zoom shows small marks between 78 and к that could be a piece
  fraction (the 15 Oct «3049 р. 78 к.» beside it has none); RG ruled the mark print damage on 2026-09-30, and
  `receipts_print_typos.csv` keeps 3049.78.
- **No-ruling items** (`apply_repertoire_1909-10.py`: 416 edits on 53 pages, made up of 49 date cells, 313 works
  edits, 33 cell fields, 12 title/genre splits, 3 inserted works, 1 dash cell and 5 ruling notes):
  - Date cells as printed: «18 Четвергъ.» and «23 Вторн.» (18 and 23 Feb, p. 38-39; stored «18 Четверг.», «23
    Вторник.»); stops restored on 22-30 Apr (pp. 52-53), 8 Apr and 13-15 May; no stop on «13 Суббота» (13 Feb, p. 37),
    «26 Пятница» (p. 41) and «7 Среда» (p. 9); «14 Пятница·» (14 May, p. 56) a raised point.
  - Genre stops restored where printed; raised points kept («ком·», «шутка·», «карт· изъ семейной хроники.»,
    «фант· бал.», «com·»); commas printed after the genre kept, as in 81 earlier cells: «Зимняя сказка, оп,» (Большой
    12 Sep), «Травіата, оп,» (Маріинскій 29 Sep), «Идеальный мужъ, пьеса,» (Малый 27 Oct), «Трагикъ по неволѣ, шутка,»
    (Александринскій 4 Jan), «Евгеній Онѣгинъ, оп,» (Маріинскій 24 Feb morning), «Le duel, pièce,» (Михайловскій
    23 Feb), «Свѣтлая личность, ком,» (Александринскій 28 Mar evening).
  - Titles as printed: «Валкирія» (Маріинскій 15 and 17 Mar; stored «Валкірія»), «Бѣдность не порокъ» (6 Feb; stored
    «Вѣдность»), «Юдиѳь» (20 Dec morning; stored «Юдифь»), «Дмитрій Самозванецъ и Василій Шуйскій» (Малый 4 Jan;
    «Дмитрій» had been dropped). Misprints kept and joined by `work_title_aliases.csv`: «Обывателм» (Александринскій
    8 Feb), «Дмитрій Самозванецъ и Василяй Шуйскій» (Малый 24 Sep), «Венеціанскій купецъ (Шейлокъ» with no closing
    parenthesis (Александринскій 26 Feb), «Venéz, je m'ennuie» (Михайловскій 24 Oct), «Le monde où Cón s'amuse»
    (Михайловскій 27 Feb; stored «Côn»).
  - Missing genres supplied where printed: «Zaza, pièce.» (Михайловскій 4 Nov), «La femme de César, com.»,
    «Le paradis, com.», «La veille du bonheur, com. nouv.» (Михайловскій 26-30 Dec).
  - Notes as printed: «Открытіе …» twice (Маріинскій 30 Aug, 2 Sep; stored with modern «и»), «…литературно-драматической
    …» (1 Oct, line-break hyphen joined), «Спекталь» (Александринскій 30 Oct), «Императорского» (Большой 12 Dec),
    «…Савиной.» (24 Feb), «opres» (Михайловскій 27 Feb), «Концертъ въ пользу инвалидовъ.» (19 Mar), «Ѳеодоровны» and
    «Артура Никиша» (Маріинскій 6 Apr; stored «Феодоровны», «Никша»).
- **Title and genre put back apart.** Where the stored title had swallowed the printed genre and the database had added a
  genre of its own, the cell is split into the printed title and genre: «Спящая красавица, бал.-феерія.» (Маріинскій
  2 Sep, stored with «бал.»), «Дмитрій Самозванецъ и Василій Шуйскій, драмат. хроника.» (Малый, 5 cells, stored with
  «др.»/«драм.»), «Привидѣнія, семейная драма.» / «семейная др.» (Малый 27 Nov, 2 Dec, stored with «ком.»), «Валкирія.
  оп.» (Маріинскій 9 Dec; the stop for the comma cannot be kept). Gen also split «Идеальный мужъ, пьеса.», «Золотой
  телецъ, шутка.», «Садко, опера-былина.», «Жены, пьеса.», «Предложеніе, шутка.», «Холопы, картины.» (stored with the
  genre twice). «Вожди, …» and «Холопы, … семейной хроники» keep the subtitle in the title, as `work_title_aliases.csv`
  already expects; only the added genre goes (one new alias for «Холопы, пять картинъ изъ семейной хроники.»).
  «Свадьба Кречинскаго, ориг. ком.» (Александринскій 8 Mar): «ориг.» had been put in the note.
- **Bills put right:**
  - Малый 10 and 14 Nov (p. 17): two works each had been stored as one («Привидѣнія, семейная драма. Литература», ком.;
    «… Предложеніе», шутка): split, the second work inserted after the first.
  - Александринскій 2 Feb 1910 morning (p. 34): «Женитьба, соверш. невѣроятное событіе.» is the first work of the bill;
    it had been stored as the note.
  - Маріинскій 21 Apr (p. 50): «2-я карт· 2-го д. бал. Конекъ-горбунокъ.» is one act line; the prefix had been put in
    the note and the ballet stored whole. Now an excerpt linked to the ballet (`work_excerpt_links.csv`), as is «1-е д.
    изъ семейной хроники Холопы.» (Савина's jubilee).
  - Михайловскій 11 and 12 May (p. 56): the second line of the cell is the author («гр. А. К. Толстого.»,
    «И. С. Тургенева.»). It had been folded into the genre («траг. гр. А. К. Толстого.»); now genre «траг.» / «ком.»
    and the author line in the note.
  - Малый 20 Apr (p. 51): the Иверская Община banner runs across Большой and Малый; the Малый cell had no note.
  - Большой 28 Nov (p. 21): a printed dash cell the page lacked (appended; ids unchanged).
- **Receipts:** stored as printed. Eight new `receipts_print_typos.csv` rows keep the totals where the parser drops the
  kopecks: raised points «3570 р· 30 к.» (Маріинскій 29 Sep) and «734 р· 30 к.» (Михайловскій 23 Feb, zoomed by
  Claude); commas «1191 р. 50 к,» (Михайловскій 24 Oct), «3605 р. 50 к,» (Маріинскій 7 Jan), «1074 р, 24 к.» (Малый
  7 Jan); «1092 р. 21 к .» (Александринскій 28 Nov); «1388 р- 90 к.» (Малый 31 Jan evening); «727 р. 70 р.» (Малый 16
  Feb). Missing stops (e.g. «3598 р. 50 к», «1557 р 80 к.») parse unchanged; «1630 р. 73 к.» (Александринскій 23 Feb)
  had lost its «к.». «1019 р. -- к.» (Михайловскій 22 Oct) keeps the stored dash.
- **Kept as the database has it:**
  - Not representable in title + genre: «Свѣтлая личность. ком.» (Александринскій 12 Jan, stop for comma, medium),
    «Предложеніе шутка.» (Малый 29 Nov, no comma), «Der Brandstifter Schauspiel.» (Михайловскій 10 and 14 Mar), «Hohe
    Politik. Lustspiel.» (16 Mar), «Wenn der junge Wein blüht. Lusispiel.» (29 Mar), «Das Fräulein in Schwarz Komödie.»
    (31 Mar, 1 Apr).
  - Большой 5 Dec: «Большой музыкально-литературный вечеръ.» stays in the note (a concert, RG's 1907-08 "Not a work").
  - Новый театръ 24 Feb morning: the free-performance banner runs across the row into a dash cell; no banner given.
  - «-Евгеній Онѣгинъ, оп.» (Большой 21 Sep): the stray hyphen is printed (database verdict, issue #119).
  - Александринскій 2 Feb morning «Утро дѣлового человѣка»: the second ѣ looks short at 5x (a checker's aside); not
    clear enough to call a misprint (Claude).
  - Curly v straight apostrophes are cosmetic.
- **Held:** final stops after bare titles and title + subtitle lines (15 cells, e.g. «Миранда (послѣдняя борьба).»,
  «Дивертиссементъ.», «Colombine, Bajazzade.»).
- **Curation:** the stops restored made «драмат. хроника.» the most frequent printing of «Дмитрій Самозванецъ и Василій
  Шуйскій», so the 7 excerpt links naming its display genre «др. хрон.» now name «драмат. хроника.» (the build
  stopped on them in the first trial).
- **Promoted 2026-12-31** (RG: "Promote"): production c284b506 -> 944094fb; curation commit 38b124c. New production v
  trial: 79 tables, 1 differs (entities.role display ties only); person_link 0 SHIFT.
  - events 33,446 and receipts 3,698,294,997 kopecks (both unchanged);
  - performances 33,486 -> 33,489 (the two split bills, «Женитьба»);
  - works 3,011 -> 3,002 (misprints and swallowed genres joined);
  - works with no art form 83 (unchanged);
  - 1909-10: 1,729 events, 1,020 with receipts, 198,486,150 kopecks.
- Evidence: `evidence_rep_1909-10_rulings.png`; crops in `repertoire/check/crops/1909-10_*`.

**For the box-office pass (after the full audit).** `research.season_stat_check` 1909-10, Repertoire minus printed:
- Moscow +31,748.39 р. (unchanged); the Repertoire's Moscow charity events now carry 31,794.37 р. (the Иверская banner
  added 20 Apr Малый), so without them Moscow is within 45.98 р. of the printed total. 458 events v 351 printed.
- SP +16,585.24 р. (unchanged); charity events 5,942.75 р.; 644 events v 626 printed, 569 v 566 with receipts.

## Repertoire 1910-11

Two blind readers on all 56 table pages (p001-p056 = printed pp. 2-57; embedded scan images about 2,450-2,580 px wide;
the PDF's first page, the section title, was not read). The readers and the database disagree on only 109 cells (401 in
1909-10): this season already had blind column reads and a reconciliation on 2026-10-27 (`receipts_print_typos.csv`,
ledger 1910-11). Every one was checked on the scan by checker agents (`repertoire/check/checked_1011.csv`). p056
(printed p. 57, an SP-headed page of dashes on the Moscow side) is left out of research (`RESEARCH_EXCLUDED_PAGES`), so
its 50 presence rows were not checked; p055 «9 Четвергъ.» is already ruled 19 May (2026-10-06). Verdicts:
- works: both readers 13, reader B 6, database 48, none 5;
- receipts: both readers 2, reader A 1, database 1;
- notes: reader A 2, reader B 3, database 26;
- whole cells: both readers 2 (17 Apr, below).
Confidence: high 84, medium 20, low 5. Claude zoomed again the receipts and letter-level cells, the medium- and
low-confidence ones. `presence_row_sweep.py` found one difference (17 Apr Большой, below); the scope-prefix sweep found
the two «Гугеноты» act lines and the numbered bills.

- **RG ruling (2026-12-31), 17 Apr 1911 Большой (p. 50, printed p. 51):** the cell is split by a rule and BOTH halves
  are labelled «УТРО.» (Русалка, оп. 463 р. 74 к. over Аленькій цвѣточекъ, балетъ-сказка. 1980 р. 63 к.; both readers,
  the checker and Claude agree). No other split cell in the corpus prints the same label twice; the same theatre's
  24 Apr prints «УТРО.» / «ВЕЧЕРЪ.». RG: "keep the raw text as утро but the research layer the second should be
  evening". Raw now stores the second cell as `morning` with a `_fix_note`; `RESEARCH_TIME_OF_DAY_OVERRIDES` in
  `build_research_model.py` (new) gives `evening` in research.event only, and the build fails if the key ever matches
  no event or more than one. `docs/schema.md` notes the exception. The title is now «Аленькій» as printed (stored
  «Аленький»), which closes that open item.
- **RG ruling (2026-12-31), numbered bills** (the 1909-10 ruling applied): Маріинскій 28 Nov (Бенефисъ кордебалета),
  Большой 30 Dec, Маріинскій 29 Jan (six items), Малый 12 Apr and Маріинскій 13 Feb (Кшесинская's 20-year jubilee):
  titles without the numbers, the numbered bill verbatim in the note, one item per line after the banner. On 13 Feb
  the first item is printed «1)-е 1 д. бал. «Донъ-Кихотъ»» (for «1) 1-е д.»). RG: "Drop just «1)»": the title is
  «-е 1 д. бал. «Донъ-Кихотъ»», still an excerpt of «Донъ-Кихотъ» (`work_excerpt_links.csv` row renamed; the build
  stopped on it in the trial). No title in the corpus begins with a number now. On 12 Apr the database had given the
  three act lines genres that are not printed (траг., др., ком.): removed.
- **No-ruling items** (`apply_repertoire_1910-11.py`: 31 edits on 14 pages, with the two rulings above):
  - Misprints restored as printed and joined by `work_title_aliases.csv`: «Трагедія о **Гамяетѣ**, принцѣ Датскомъ.»
    (Александринскій 29 Apr, p. 51; the checker read я at 8x, Claude agrees), «Amor—-omnia» (Малый 29 Oct, p. 14) and
    «Amor--omnia» (26 Dec, p. 26). Five misprints already stored, each a one-performance work, now joined: «Amor—omnia
    (**Люборь**—все)» (Малый 16 Oct), «Не свои сани не садись» (Александринскій 23 Oct, «въ» not printed), «Le **médicin**
    malgré lui» (Михайловскій 14 Nov morning), «**Le** nuit de mai» (Михайловскій 28 Oct), «Мнимый больной (Le
    **madame imiginaire**)».
  - Notes as printed: «**Спентакль** по уменьшеннымъ цѣнамъ» (Александринскій 17 Oct morning), «Въ день 50-ти-лѣтія
    **освожденія** крестьянъ.» (Малый 19 Feb; the Большой cell beside it has «освобожденія»).
  - Act lines: «1, 2, 3 и 4 д. оп. «Гугеноты».» (Большой 30 Sep, p. 8; Маріинскій 16 Apr, p. 49) had the prefix in
    the note and the opera stored whole; now one title, an excerpt, as the other five «Гугеноты» cells.
  - Stops and commas as printed: «Садко, опера-былина.», «Дмитрій Самозванецъ и Василій Шуйскій, драмат. хроника.»
    (Малый 23 Jan morning), «Le voleur, com,» (Михайловскій 19 Feb).
  - Receipts: «3977 р 50 к.» (Большой 22 Oct, no stop after р; low, zoomed by Claude) and «3977 р. 50 к.» (Большой
    4 Oct, a faint stop after к). Both parse unchanged.
- **Kept as the database has it:**
  - «1542 р, 59 к.» (Малый 11 Nov): readers and checker read a stop; Claude's zoom shows a narrow tailed mark, as the
    2026-10-27 check read it. `receipts_print_typos.csv` keeps 1542.59 either way.
  - Misprints the database already stores verbatim (checker: database): «Поле брани, **пьееа**.» (Александринскій
    20 Dec), «Анжело, **драмз**.» (Михайловскій 20 Dec), «Донъ-Кихотъ, **гороич**. ком.» (Большой 21 Dec), «La joie du
    Talion, **eom**.» (Михайловскій 7 Nov), «отрывки **иаъ** романа» (Михайловскій 26 Apr), the wrong-way guillemet
    «**»**Отрѣзанный ломоть»» (Александринскій 19 Feb), «Zur Feier des **Hunderthöhrichen** Geburtstages des
    **Lustspieltichters**.» (Михайловскій 28 Feb).
  - Михайловскій 28 Feb: «Roderich Benedict» stays in the note (the author line), as 1909-10's 11-12 May.
  - Not representable in title + genre: «Coeur de moineau,, com.» (Михайловскій 28 Nov, double comma).
  - Spaced hyphen «Акушерско - Гинекологиче-» (Маріинскій 11 Sep note): justification spacing.
  - Banners across Новый театръ dash cells (14 Nov, 6 Dec, 16 Feb): no banner given to the dash cell, as 1909-10.
  - Curly, straight and turned apostrophes («L‘aventurière», «L‘énigme») are cosmetic; the raised o of «C⁰» likewise.
- **Held:** final stops after bare titles (the deferred question): «Сказаніе о невидимомъ градѣ Китежѣ и дѣвѣ
  Февроніи» 3, 13, 19 and 28 Dec (stop) and 21 Dec (comma «Февроніи,»).
- **Promoted 2026-12-31** (RG: "Promote"): production 944094fb -> f2623fac; curation commit a1014e2. New production v
  trial: 79 tables, 1 differs (entities.role display ties only); person_link 0 SHIFT.
  - events 33,446, performances 33,489 and receipts 3,698,294,997 kopecks (all unchanged);
  - works 3,002 -> 2,997 (the five misprints joined); works with no art form 83 (unchanged);
  - 1910-11: 1,704 events, 1,042 with receipts, 206,470,544 kopecks (unchanged).
- Evidence: `evidence_rep_1910-11_rulings.png`; crops in `repertoire/check/crops/1910-11_*`, with
  `1910-11_17apr_vs_24apr_bolshoi.jpg` for the «УТРО.» ruling.

**For the box-office pass (after the full audit).** `research.season_stat_check` 1910-11, Repertoire minus printed
(unchanged by this pass):
- Moscow +13,948.31 р.; charity-text events 5,812.33 р.; 474 events v 471 printed, 463 v 471 with receipts.
- SP +19,416.40 р.; charity-text events 16,864.32 р.; 660 events v 655 printed, 579 v 587 with receipts.

## Repertoire 1911-12

Two blind readers on all 54 table pages (p001-p054 = printed pp. 2-55; embedded scan images about 2,150-2,660 px wide;
the PDF's first page, the section title, was not read). The readers and the database disagree on 130 cells. This season
had already had a scan sweep, a 6-page blind audit and blind column reads in November 2026, with RG's rulings of
2026-11-12. Every cell was checked on the scan by checker agents (`repertoire/check/checked_1112.csv`). Verdicts:
- receipts: both readers 7, reader A 6, reader B 1;
- works: database 52, reader B 16, reader A 2, none 13;
- notes: database 25, reader B 2;
- dates: both readers 3, reader A 3.
Confidence: high 95, medium 31, low 4. Claude zoomed again every receipts cell, every raised point and the medium- and
low-confidence cells. `presence_row_sweep.py` and the scope-prefix sweep found nothing (every database cell paired; act
lines already whole in the titles).

- **Rulings already on record (RG 2026-11-12), confirmed again:** «Снѣгурочкз», «Лоэнгрииъ», «Ровизоръ», «Вишневым
  садъ», the «Герцогиня» variants, «Le vogage», «Le bois saeré», «Убѣжденіе», «Псковитяака» stored as printed; «Грова»
  (Малый 16 Oct morning) stored «Гроза»; «81 Среда.» = 18 Apr; «кэм.» = a broken «ком.». One gap: «Герцогиня
  **Паддуанскяя**» (Малый 19 Apr, p. 51), ruled a misprint, had no `work_title_aliases.csv` row and was a work of its
  own. Row added; works 2,997 -> 2,996.
- **No-ruling items** (`apply_repertoire_1911-12.py`: 22 edits on 13 pages), all as the ink shows them:
  - Receipts marks the parser reads as the end of the figure, so each has a `receipts_print_typos.csv` row (10 rows;
    without them the trial lost 447 kopecks): «1146 р**:** 01 к.» (Александринскій 18 Sep, colon), «1831 р. 12 к**-**»
    (Александринскій 21 Dec, hyphen), «1640 р. 30 к**,**» (Михайловскій 31 Dec, comma), raised points «1571 р**·** 50
    к.» (Малый 26 Jan), «1563 р**·** 85 к.» (Малый 4 Feb evening), «1838 р**·** 11 к.» (Александринскій 8 Mar),
    «1313 р. 68 к**·**» (Александринскій 14 Mar), «1407 р. 58 к**·**» (Малый 8 Mar), «1174 р**·** 82 к.» (Малый 9 Mar),
    «3592 р. 50 к**·**» (Маріинскій 16 Mar). «4719 р. — к**·**» (Маріинскій 22 Apr) parses unchanged.
  - Raised points in dates: «21 Суббота**·**» (21 Jan, all three Moscow theatres, p. 33) and «5 Суббота**·**» (5 May,
    all three Moscow theatres, p. 55). Dates unchanged.
  - Raised points in genres and act lines: «Травіата, оп**·**» (Большой 28 Dec evening), «Вишневый садъ, пьеса**·**»
    (Михайловскій 22 Apr evening), «5-ая сц. 1 ч. драматич**·** хроники. Дмитрій Самозванецъ и Василій Шуйскій.»
    (Малый 27 Mar), «3-е д**·** ком. Мѣсяцъ въ деревнѣ.» (Михайловскій 17 Apr), «3-я карт**·** 1-го д. балета
    Лебединое озеро.» (Маріинскій 25 Apr). The excerpt matcher cannot parse «карт·», so the trial lost that act line's
    parent and moved its SP ballet-list link: `work_excerpt_links.csv` row added (and the «драматич·» row renamed; the
    build stopped on it), `research_performance_genre.csv` bill text updated.
- **Kept as the database has it:**
  - Receipts: «1066 р. 20 к.» (Большой 20 Nov morning: only a faint stroke after р, low), «1899 р 17 к.»
    (Александринскій 24 Jan: only a speck, as 1910-11's «3977 р 50 к.»), «1262 р. 57 к.» (Александринскій 13 Feb:
    the point stands as high as ordinary «р.» stops in the same column, `evidence_rep_1911-12_misprints.png`).
  - Title/genre separators not representable in title + genre: «Die fünf Frankfurter Lustsp.» (Михайловскій 10, 11,
    12 Mar), «Das Familienkind. Schwank.» (13, 14, 15 Mar), «Lottchens Geburtstag Lustsp.» and «Tanzpoeme,» (16 Mar),
    «Провинціалка. ком.» (Михайловскій 26 Mar), «Убѣжденія г-жи Обрэ; ком.» (Малый 5 Apr), «Панъ сотникъ. оп.»
    (Маріинскій 13 Apr).
  - Spaced banner hyphens («Литературно - Драматическое», Большой 26 Nov; Большой 28 Dec evening): justification
    spacing. Curly, straight and turned apostrophes are cosmetic.
- **Promoted 2026-12-31** (RG: "Promote"): production f2623fac -> e6dddde1; curation commit 20839ae. Three trial stops
  before the clean trial: the «драматич·» excerpt row, the `pipeline/` guard (now allows
  `research_performance_genre.csv`) and the lost kopecks and «карт·» parent above. New production v trial: 79 tables,
  1 differs (entities.role display ties only); person_link 0 SHIFT; no .wal.
  - events 33,446, performances 33,489 and receipts 3,698,294,997 kopecks (all unchanged);
  - works 2,997 -> 2,996 («Паддуанскяя» joined); works with no art form 83 (unchanged);
  - 1911-12: 1,673 events, 1,007 with receipts, 230,383,835 kopecks (unchanged); no research.event changed.
- Evidence: `evidence_rep_1911-12_misprints.png`; crops in `repertoire/check/crops/1911-12_*`.

**For the box-office pass (after the full audit).** `research.season_stat_check` 1911-12, Repertoire minus printed
(printed p. 56; unchanged by this pass):
- Moscow +918.24 р.; charity-text events 0.00 р.; 473 events v 466 printed, 458 v 466 with receipts.
- SP +23,730.46 р.; charity-text events 0.00 р.; 637 events v 618 printed, 549 v 552 with receipts.

## Repertoire 1912-13

Two blind readers on all 60 table pages (p001-p060 = printed pp. 2-61; hand-held photographs of the UMich loan copy,
about 2,400-2,600 px wide; the PDF's first page, the section title, was not read). Reader B filed 32 unsplit two-work
cells as a morning plus an empty "same cell" evening; these were merged back to one cell before the diff (originals in
`repertoire/reads_orig_1213/`). Both readers paired with all 1,776 database cells; `presence_row_sweep.py` found
nothing, and the scope-prefix sweep found only the numbered bills below. The season had already had a scan sweep, a blind
audit and blind column reads in November 2026 (#164), with RG's rulings of 2026-11-26. The readers and the database
disagree on 217 cells, every one checked on the scan by five checkers (`repertoire/check/checked_1213.csv`). Verdicts:
- works: database 175, both readers 10, reader A 1, none 12;
- dates: database 9; notes: database 4, both readers 1, reader A 2, reader B 1;
- receipts: database 1, reader B 1.
Confidence: high 188, medium 28, low 1. Claude zoomed again every raised point, the receipts cells and the medium- and
low-confidence cells.

- **Rulings already on record (RG 2026-11-26), confirmed again:** «1808 р. 35 к.» (Большой 17 Apr, a stop plus a
  speck); «Вторн.» (Moscow 6 Nov, 25 Dec); «Kammermusiк» (Cyrillic к); concert cells stay works, with «еснователя» as
  printed (Маріинскій 2 Apr); the 20 Feb banner («Безплатные спектакли…») not repeated on the dark Новый cell;
  «Перъ Гюитъ»; «хрон.» (Малый 22 Feb morning).
- **RG decision 2027-01-01:** Михайловскій 11 Jan 1913 receipts «582 р. 90 к.» -> **«578 р. 90 к.»** (printed p. 30).
  The print shows a clear «5» and «7» and a faint third digit (checker and reader B: 8; reader A: 3, 5 or 8). The
  November best reading was «572»; RG ruled the third digit 8 on 2026-11-26, but «582» was stored. Evidence:
  `evidence_rep_1912-13_11jan_receipts.png` (the cell, the checker's crop and same-column 5s, 7s and 8s). SP receipts
  -4.00 р.
- **No-ruling items** (`apply_repertoire_1912-13.py`: 35 edits on 15 pages), all as the ink shows them:
  - Numbered bills (RG's 1909-10 ruling, "any later season"): titles without the numerals, the bill verbatim in the
    note, one item per line after the banner: Александринскій 26 and 27 Aug, Большой 26 Aug, Малый 10 Mar morning
    (item III printed as one item, RG 2026-11-26), 31 Mar morning and 21 Apr morning.
  - Guillemets on the Большой 26, 27, 28 Aug titles «Торжественная увертюра 1812 года». and «Двѣнадцатый годъ».
  - Raised points: «Увертюра «Двѣнадцатый годъ», П. И. Чайковскаго·» (Александринскій 26 Aug; alias row renamed),
    «истор· хроника·» (Малый 5 Sep), «Шопеніана, сюита·» (Маріинскій 23 Sep evening), «Ames sauvages, pièce·»
    (Михайловскій 25 Sep), «10 картинъ изъ драм. хроники Двѣнадцатый годъ·» (Александринскій 24 Feb evening;
    excerpt row renamed), «Les préludes, симф· поэма.» (Маріинскій 31 Mar evening), «драмат· хроника.»
    (Александринскій 17 Apr morning), «1-я сц. 2-го д. изъ драмат· хроники» (Малый 21 Apr morning; excerpt row
    renamed), «Перъ Гюитъ, отрывки изъ драматич· поэмы.» (Михайловскій 26 Apr), «народн· драма.» (Александринскій
    29 Apr).
  - «Романъ тети Ани, пьеса,» (Александринскій 3 Nov: a comma, its tail dips below the baseline); «Обширная страна,
    траги-ком.» (Малый 2 Dec and 6 Jan, evening; the line-end hyphen as ruled for p018).
  - «Князь Игорь, **сп.**» (Маріинскій 10 Jan): a whole с, the same shape as the с of «Пснед.» on the page, so a
    wrong sort for «оп.». Kept as printed; `work_artform_overrides.csv` keeps the cell on the opera. Not added to the
    оп genre group, because 1899-00's «Не отъ міра сего, сп.» stands for сц. (trial 2 made that work an opera).
- **Kept as the database has it:**
  - Title/genre separators not representable in title + genre: «Отъ ней всѣ качества**.** ком.» (Александринскій
    24 Sep), «Le million**.** pièce.» (Михайловскій 30 Sep), «Une femme passa**...** com.» (Михайловскій 6 Oct) and
    «passa**....** com.» (9 Oct), «Messieurs les Ronds-de-Cuir**.** pièce.» (Михайловскій 7 Feb).
  - Points only a quarter of x-height above the baseline, read as stops: Александринскій 29 Sep, Малый 30 Sep,
    Михайловскій 11, 12, 29 and 30 Mar.
  - Curly apostrophes (cosmetic); the «1613 г. —избраніе» spacing in the Малый 31 Mar bill note.
- Reader notes, all already stored as printed: «1036 р: 14 к.» and «1133 р. 94 р.» (Александринскій 24 and 29 Oct); «р,» receipts on p022-p027;
  the p048 header «23 марта» over a first row of 22 Mar.
- **Promoted 2027-01-01** (RG: "Promote"): production e6dddde1 -> cd0faa89; curation commit 7fb99ba. Three trial stops
  before the clean trial: the «годъ·» excerpt row (renamed, with the «драмат·» row and alias row 129), the «сп»
  genre-group attempt (reverted), and «Князь Игорь» [сп.] becoming a drama work of its own (art-form override row).
  New production v trial: 79 tables, 1 differs (entities.role display ties only); person_link 0 SHIFT; no .wal.
  - events 33,446, performances 33,489, works 2,996, works with no art form 83 (all unchanged);
  - receipts 3,698,294,997 -> 3,698,294,597 kopecks (-400, 11 Jan);
  - 1912-13: 1,776 events, 1,053 with receipts, 244,426,943 -> 244,426,543 kopecks. research.event changes:
    annotations on the six bills and the 11 Jan receipts only.
- Evidence: `evidence_rep_1912-13_11jan_receipts.png`; crops in `repertoire/check/crops/1912-13_*`.

**For the box-office pass (after the full audit).** `research.season_stat_check` 1912-13, Repertoire minus printed
(printed p. 62):
- Moscow -6,273.40 р.; charity-text events 12,445.70 р.; 479 events v 476 printed, 464 v 476 with receipts.
- SP +3,093.63 р. (was +3,097.63 before the 11 Jan change); charity-text events 0.00 р.; 672 events v 667 printed, 589
  v 602 with receipts.

## Final-stop convention (RG 2027-01-02): PROMOTED

The question put off since 1890-91 ("Not now"): the print ends most bill lines with a stop. Where a genre follows the
title, the stop sits in the genre field and is kept as printed (the audit's genre rule). Where no genre follows (bare
titles, scope lines), it would sit at the end of `work_title`, and the database stored it only some of the time.
**RG 2027-01-02: "let's do option 2"**: bare titles and scope lines are stored **without** the line-ending stop,
everywhere. Then, for titles followed by a descriptive phrase standing for the genre (no genre field): **"Keep the
stop"**, since it is genre text in the title field and keeps its stop if it is ever split into the genre field.
- `apply_final_stop_convention_2027-01-02.py`: of 314 genre-less titles ending in «.» or «·», **263 stripped on 100
  pages** (most in 1910-11 38, 1911-12 62, 1912-13 60; 2 raised points), **51 kept**: stops that end an abbreviation
  («Chéri! vaud.», «... so ich dir! Schausp.», «Дивертис.», «C⁰.», «De 1 h. à 3 h.», «…изъ ком.», «…изъ траг.»,
  «…оперет.», «…лѣтняя сц.», «…невѣроят. соб.») and title + descriptive phrase («Вожди, пять эпизодовъ изъ жизни.»,
  «Наканунѣ, возможный случай.», «Золото Рейна, прологъ къ трилогіи.», «Tais-toi, mon coeur, pièce.», «Братья
  Карамазовы (первая часть).», «…сказаніе въ лицахъ.» and the others listed in the script). Every edited cell's
  `_fix_note` records the printed stop. Final commas and semicolons are not stops and were not touched.
- Judgement calls inside the keep list, for RG's eye: «Monsieur Lambert, marchand de tableaux.» (kept as a phrase; may be
  the whole play title), «Colombine, Basazzade.» (kept: a pantomime genre word), «Раскольниковъ и Порфирій Петровичъ, двѣ
  сцены изъ ром. Преступленіе и наказаніе.» (kept: the descriptive phrase ends in the novel's title). Stripped as
  titles, not phrases: «Трагедія о Гамлетѣ, принцѣ Датскомъ», «Увертюра «Двѣнадцатый годъ», П. И. Чайковскаго» (an
  author, not a genre), «Дивертиссементъ (Etudes)», «Корделія (Месть)», «Amor-omnia (Любовь—все)».
- Curation keys renamed to the stop-less titles by `update_curation_final_stop_2027-01-02.py` (key columns only; basis
  text as written): work_excerpt_links 30 rows, work_title_aliases 7 (2 stop-ended rows dropped because their stop-less
  twin already exists: «Конекъ-горбунокъ или Царь-дѣвица», «Трагедія о Гамлетѣ, принцѣ Датскомъ»),
  research_performance_genre 8, performance_work_overrides 1, art_form_by_performance 1; in build_research_model.py
  «Кантата», «Concert-Abtheilung», «Музыкально-литературный вечеръ съ живыми картинами», «Концертное отдѣленіе изъ
  сочиненій А. Львова».
- **Trial** (`outputs/full_reread_audit_2026-12-24/trial_finalstop/`, from production 476226b4): trial 1 stopped on
  CONCERT_SECTION_TITLES «Музыкально-Литературный вечеръ»: the stripped «Музыкально-литературный вечеръ.» joined the
  lower-case printing, making a 2-2 tie that the first printing now wins; the key follows (display-name audit list).
  Trial 2 clean. Trial v production, 79 tables, 5 differ: raw.event_entry_performance and research.performance 263
  rows (verbatim title only), entities.work 105 and research.work 105 canonical titles (the stop dropped; 1 display flip,
  above) + 5 title notes (alias notes quoting the printed form), entities.role 1 display tie. Events 33,446,
  performances 33,489, works 2,997, works with no art form 83, receipts 3,698,293,597 kopecks, productions 694: all
  unchanged; no work gained or lost, no excerpt parent or art form moved; person_link 0 SHIFT.
- **Promoted 2027-01-02** (RG: "okay go ahead and promote"): production 476226b4 -> 651effc8; curation commit cbc60f5.
  Backup `outputs/full_run_pre_promote_backup_2027-01-02_finalstop/` (DB, parsed/, quality_flags, every repertoire raw
  page); production raw == trial raw; no .wal; person_link 0 SHIFT. New production v trial: 79 tables, 1 differs
  (entities.role display ties only). The wider question (line-ending stops per cell rather than per field) is parked
  in the known_issues status index, section 4 (RG: "a separate question for later").
