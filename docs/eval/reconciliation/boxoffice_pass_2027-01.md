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
