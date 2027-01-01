# Box-office pass (started 2027-01-01)

RG 2026-12-30: after the full re-read audit (`docs/eval/full_reread_audit_2026-12-24/findings.md`), return to the revenue
gaps for all art forms. Method: `README.md` in this folder (coarse to fine; every gap ends in the ledger,
`outcome_ledger.csv`). Scan readings are finding aids, "checked by Claude"; RG reads the source.

## Starting point (production cd0faa89)

`compare_season_stats.py` on production (`outputs/boxoffice_pass_2027-01-01/`): 392 season × city × category lines
(venue lines included), 157 with a receipts gap. Ledger: 297 rows (135 yearbook_own, 63 corrected, 50
excluded_by_yearbook, 24 classification, 11 comparison_rule, 14 open). The full re-read audit changed the receipts of 34
events (`receipts_changed_by_audit.csv`, production v the first backup of 2026-12-24) and moved some lines; about 30
ledger rows carry a pre-audit "now" figure.

Order agreed with RG:
1. lines the audit moved away from the printed totals (done, below);
2. bring every ledger row's "now" figure up to date;
3. the open rows, one at a time;
4. lines with a gap and no ledger row (e.g. 1903-04 SP, noted in the audit findings);
5. the remaining gaps, season by season.

## Step 1: lines the audit moved away from the printed totals (promoted 2027-01-01)

`lines_moved_by_audit.csv` (pre-audit v production, line by line). Each cause:

- **Receipts the audit changed, re-checked on the crops (checked by Claude):**
  - Малый 6 Oct 1896, 1238 -> 1208: a broken 0 (round the whole left side, no middle prong of a 3). Holds. The ledger's
    October note had kept 1238 because 1208 "would widen the gap"; neither matches the printed total, so the ink decides.
    1896-97-10 now −1,160.00.
  - Маріинскій 12 Nov 1898, 3602 -> 3502: a flat-topped 5. Holds. 1898-99-01/02 now −340.05.
  - Михайловскій 12 Jan 1908, 1825 -> 1826: closed lower loop, a 6. Holds.
  - Александринскій 17 Oct 1907 (697) and 11 Oct 1908 (1552): RG's rulings of 2026-12-31, left alone. With 1552 the
    1908-09 Александринскій line is +1,082.57; the audit's two blind readers agreed with every other figure in the
    column, so 1908-09-08 is now yearbook_own (provisional), no longer open.
  - **Большой 26 Nov 1896 («О время!» + «Ѳедулъ съ дѣтьми»), 884 -> 894: reversed.** The middle digit is broken type
    (top bowl, thin stroke down the right, no lower bowl), read as a 9 by the audit. The printed Moscow «Смѣшанныхъ (опера
    и драма)» line (2 events, 3,527 р. 98 к.) less the only other such event, Большой 24 Nov «2643 р. 52 к.», gives
    884.46 exactly. RG 2027-01-01: "Store 884". `fix_boxoffice_pass_2027_01.py`; evidence
    `docs/eval/full_reread_audit_2026-12-24/evidence_boxoffice_1896-97_894.png`; ledger 1896-97-14.
- **Events that changed category (receipts unchanged):**
  - «1-е д. оп. Орлеанская дѣва» (Маріинскій 17 and 22 Feb 1894, 20 and 26 Dec 1896, 20 Feb 1897, 7 Dec 1907). Once the
    audit restored the printed act prefix, the excerpt matcher linked it to the only whole «Орлеанская дѣва» in the corpus,
    Schiller's tragedy, though the line prints «оп.». The bills counted as drama + opera: 1896-97 SP opera lost 3 events
    and 9,996.75 р., 1907-08 SP opera 789.50 р. Fixed with Tchaikovsky's opera as a curated parent
    (`curated_parent_works.csv`) and an excerpt link (`work_excerpt_links.csv`); ledger 1896-97-15, 1907-08-17. Every
    other act line whose printed scope names an art form was checked: none points to a parent of another art form.
  - «Каморро» (Маріинскій 8 Mar 1904, no receipts): genre printed «опера.»; `OPERA_GENRE_RE` accepted «опера» only
    without the stop, so the performance counted as drama. Rule fixed in `build_research_model.py`.
  - «Разгромъ» (Малый matinées 29 and 31 Dec 1898, 2 Jan 1899; 1,229.83 р.): no genre printed, left pending by RG, so
    the comparison counts it as unknown, not drama. Nothing to correct; ledger 1898-99-13 (comparison_rule).
- **Already ruled:** 1906-07 (RG 2026-12-30) and 1912-13 (RG 2027-01-01, «578 р. 90 к.»; 1912-13-02 now −8,621.39).

Ledger: 5 rows revised (1896-97-10, 1898-99-01, 1898-99-02, 1908-09-08, 1912-13-02), 4 added (1896-97-14, 1896-97-15,
1898-99-13, 1907-08-17).

**Promoted 2027-01-01** (RG: "Promote"): production cd0faa89 -> 8cd4e87c; curation commit 66e6fed. New production v
trial: 79 tables, 1 differs (entities.role display ties only); person_link 0 SHIFT; no .wal.
- events 33,446 and performances 33,489 (unchanged); receipts 3,698,294,597 -> 3,698,293,597 kopecks (−1,000, the 884);
- works 2,996 -> 2,997 (the curated opera parent «Орлеанская дѣва» [оп.], no performances of its own); 83 with no art
  form (unchanged); research.season_stat_gap 297 -> 301 rows.

## Step 2: ledger rows brought up to date (2027-01-01)

Every line whose gap or count changed between the first backup of 2026-12-24 (pre-audit) and production 8cd4e87c
(`outputs/boxoffice_pass_2027-01-01/step2/lines_changed.csv`), checked against its ledger rows. Rows written or revised
after the change (1901-02-04/06/07, 1906-07-06/11/12/14 and the step 1 rows) were already current. Updated:
- 1893-94-04 and -07 (Маріинскій opera): −130.00 -> −100.00 (16 Dec 1893, 2946.20).
- 1893-94-08 (Александринскій drama): −33.32 -> +7.68 (2 Nov 1893, 933.40; 25 Jan 1894, 1045.75).
- 1900-01-09 (Александринскій drama remainder): +46.87 -> +76.87. The audit stored 12 Sep «1647 р. 46 к.», where the
  October read had kept 1617; zoomed again by Claude, the third digit has the same broken shape as the 4 of «46» in the
  same cell, so 1647 holds and the remainder widens.
- 1907-08-10 (Александринскій drama): −40.03 -> −20.03 (RG's 697).
- 1907-08-13 (Михайловскій French): +799.78 -> +800.78 (12 Jan 1908, 1826).
- Notes only: 1898-99-07 (the 3 Apr 1899 Pushkin evening now counts as drama in the comparison, as «Смѣшанныхъ» on the
  stats page) and 1903-04-08 (the 4 Oct 1903 Pushkin-monument benefit now has works and counts as opera: 142 v 139).

Count-only changes with no ledger effect: the 1902-03 and 1903-04 Moscow «Музыкально-Литературный вечеръ» (no works ->
concert), the 1907-08 and 1908-09 «Балъ-маскарадъ» (opera -> no art form under the not-a-work rule, 1907-08 audit), «Ифигенія въ Авлидѣ»
and the 14 Apr 1908 Pushkin «Комедія о настоящей бѣдѣ…» (drama -> no art form), all without receipts. The 1892-93 and
1905-06 receipts changes have no printed totals to compare. Lines with a gap and no ledger row (e.g. 1903-04 Moscow
Малый −1.48) are step 4.

Ledger only: it lands in `research.season_stat_gap` with the next production rebuild.

## Step 3: open rows (started 2027-01-01)

13 rows were open. Twelve wait on sources RG has already named or on unscanned lists: 1893-94-09 (her volume / the
Binding Fold Log), 1897-98-09 (her reading of the printed total; RGIA), 1906-07-08 and -14 (HathiTrust), 1909-10-13 and
1908-09-10 (RGIA, newspapers), 1911-12-13 (kept open by RG 2026-12-21), 1903-04-08 (the unscanned 1903-04 SP opera
list), and the non-ballet count gaps with no single event to name (1896-97-08, 1901-02-09, 1902-03-09 and -10). Left open.

- **1898-99-05 (SP French, 147 events v printed 141, receipts +0.45): yearbook_own.** RG had held it for a comparison
  with 1899-00, which shows no shared pattern: there the 6 extra French events are guest stars at the Александринскій with
  no receipts, and the Михайловскій count is exact. In 1898-99 all 147 events are at the Михайловскій, one per date, all
  with receipts summing to the printed total; the printed «141» is clean type (p. 42; checked by Claude). No French play
  list is scanned for the season. RG 2027-01-01: "Yes, record it". Evidence `docs/eval/scan_audit/1898-99_rg_french_141.png`.

## Step 4: lines with no ledger row (2027-01-01)

Every printed line whose gap had no ledger row, from `family_totals.csv` on production 8cd4e87c. The 1908-09 opera lines
are covered by the charity rows 1908-09-01 and -04; everything else was 1903-04, where the earlier reconciliation ledgered
opera and ballet only. Eight rows added (1903-04-18 to -25):

- **18, SP Михайловскій Russian drama, 55 v 54, +329.00: excluded_by_yearbook, provisional.** 7 Apr 1904, in the French
  season, the column prints «На всякаго мудреца довольно простоты, ком.» «329 р. — к.» with no annotation (Repertoire
  p. 34; checked by Claude). Without it the line is exact on count and to the kopeck. The yearbook gives no reason. RG
  2027-01-01: "yes". Evidence `docs/eval/scan_audit/1903-04_mikh_0407_329.png`.
- **19, SP Александринскій Russian drama, 195 v 189: excluded_by_yearbook.** Six charity events with no receipts
  (27 Dec 1903; 30 Mar, 10, 17, 24 Apr, 1 May 1904). **20: the remaining −10.40 is the yearbook's own**, provisional.
- **21, Moscow Малый Russian drama, 167 v 166: excluded_by_yearbook.** 30 Mar 1904 Иверская Община charity, no receipts,
  like the same day's Большой ballet and Новый opera. **22: the remaining −1.48 is the yearbook's own**, provisional.
- **23, Moscow Новый Russian drama, 166 = 166, +18.00; 24, SP French, 127 = 127, +0.98: yearbook_own**, provisional (no
  unique single-cell candidate; non-ballet, small).
- **25, SP German, 25 = 25, −0.04: comparison_rule.** Four cells print ½ к., stored as whole kopecks (#161).

With these rows the 1903-04 drama subtotals follow: SP +318.60 = +329.00 − 10.40; Moscow +16.52 = −1.48 + 18.00.
Ledger now 309 rows. Not yet rebuilt into research.season_stat_gap (steps 2-4 need a trial build and RG's "Promote").

## Step 5: the remaining gaps, season by season (2027-01-01)

Every season × city × category line with a gap on production 8cd4e87c (`family_totals.csv`; 187 printed lines and the
families with no printed line) was set against its ledger rows: the row's "now" figures and event counts should add up to
the line's gap. Where they did not, the events behind the line were listed from the comparison tool's own classification
(`outputs/boxoffice_pass_2027-01-01/step5/events.py`) and matched to the rows' named events. Scripts and worksheets:
`outputs/boxoffice_pass_2027-01-01/step5/`.

Fully explained already: 1891-92 to 1899-00, 1901-02, 1902-03, 1904-05, 1906-07 to 1910-11, 1912-13. Found and recorded:

- **1900-01-19 (classification).** The title audit restored the printed «Балетный дивертиссементъ» on Малый 6 Jan 1901
  (drama-course charity, 1,570.88), so the comparison tool filed the event as mixed and the Малый drama line read −1 /
  −1,721.25. The stats count it under drama (no Moscow mixed line): 174 = 174 and −150.37, as row 16 says.
- **1903-04-26 and -27 (excluded_by_yearbook).** Nine Маріинскій and three Большой charity events without receipts that
  no row named (the season prints no footnotes).
- **1903-04-08 closed (excluded_by_yearbook).** The open SP opera count: the third event outside the printed 139 is 31 Jan
  1904 «Корневильскіе колокола, комич. оп.» (Русское Театральное Общество, no receipts), not among the row's candidates.
  142 − Каморро − 4 Oct − 31 Jan = 139, receipts exact. RG 2027-01-01: "Yes, close it". Evidence
  `docs/eval/scan_audit/1903-04_mar_0131_rto.png`. The cell prints «коловола»; raw stores «колокола» (noted in
  `genuine_print_typos.md`; restoring the misprint in raw is left for later).
- **1911-12-14 (excluded_by_yearbook).** Большой 28 Sep and 28 Dec 1911 charity opera + ballet-act bills, no receipts, in
  no printed line (row 06 already names them as the ballet review's «частичные»).

Ledger now 313 rows: 141 yearbook_own, 66 corrected, 57 excluded_by_yearbook, 25 classification, 13 comparison_rule, 11
open (each waiting on a source RG named: 1893-94-09, 1896-97-08, 1897-98-09, 1901-02-09, 1902-03-09, -10, 1906-07-08,
-14, 1908-09-10, 1909-10-13, 1911-12-13). Every printed line's gap is now accounted for by ledger rows. Steps 2-5 change
only the ledger: they reach research.season_stat_gap with the next trial build and RG's "Promote".

## Steps 2-5 promoted (2027-01-01)

Ledger-only, so the trial reran `build_research_model.py` alone on a copy of production 8cd4e87c
(`outputs/boxoffice_pass_2027-01-01/run_trial_ledger.sh`): 2 of 79 tables differ, `research.season_stat_gap` (301 -> 313;
9 rows updated: 1893-94-04, -07, -08, 1898-99-05, -07, 1900-01-09, 1903-04-08, 1907-08-10, -13; 12 added) and
`research.season_stat_gap_event` (602 -> 628). RG 2027-01-01: "Promote". `promote_ledger.sh` (backup
`outputs/full_run_pre_promote_backup_2027-01-01_boxoffice_ledger/`): production 8cd4e87c -> 04adf233; new production v
trial 0 tables differ. research.event unchanged (33,446 events, 3,698,293,597 kop). The sqlite is not republished (Andy).

## «Корневильскіе коловола» restored (2027-01-01)

RG 2027-01-01: "Restore it". `fix_boxoffice_pass_2027_01.py` sets the title of Маріинскій 31 Jan 1904 (repertoire_1903-04_p024
s21) to the print, «Корневильскіе коловола»; `work_title_aliases.csv` matches it to «Корневильскіе колокола»; the operetta
ruling in `work_artform_overrides.csv` now has a row under each spelling (work identity looks it up after the alias, the
research-layer labels under the printed title; the first trial, with the printed spelling only, split a new work). Curation
4742338. Trial from raw: 4 of 79 tables differ (the title in raw and research, the work's title_note, role display ties).
RG "Promote": production 04adf233 -> 476226b4 (backup `outputs/full_run_pre_promote_backup_2027-01-01_boxoffice_title/`);
trial v new production: only role display ties. Same work (603104f0…, 2 appearances), opera / operetta.
