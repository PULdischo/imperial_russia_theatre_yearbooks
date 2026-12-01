# Item 4: every date in the season reviews checked against the Repertoire (2026-11-30)

RG asked for item 4 of the review-layer plan with the widest scope ("Every date in reviews"): every day-month date printed
in the review text, compared with the Repertoire, and every mismatch read on the scan. **Nothing in production was changed.**

## Method

1. **Extract** (`extract_dates.py` → `dates.csv`, read-only on production): every day-month date in `raw.review_block`
   (text reflowed as the matcher does), single dates and run lists in both orders («15-го и 22-го сентября»,
   «1905 г. октября 11, 25; декабря 4», «Октября 10-го, … 29-го 1907 г., и февраля 10-го и 23-го 1908 г.»). The year
   comes from a printed year in the run (before or after it), else the season rule of `build_review_assertions.py`.
2. **Compare** with `research.event` (city and **corrected** date, `date`; see finding 3) and the works the review names
   near the date: linked work mentions, or titles quoted in the block, folded for spelling and declension.
3. **Read on the scans, blind** (`build_worksheets.py`, `worksheet_*.md`, `readers/dates_answers_*.csv`): every date
   that did not match, plus 25 that did as a control, with the day masked. Disagreements re-read by Claude.
4. **Triage** (`build_triage.py`, `triage_*.md`, `readers/triage_answers_*.csv`): what each confirmed date refers to.
5. **Read the Repertoire's own pages** for the dates where review and table disagree (`build_repertoire_sheets.py`,
   `repertoire_sheet_*.md`, `readers/repertoire_answers_*.csv`).
6. `results.csv`: the final verdict for each of the 162 dates that went past step 2.

## Result

**1,955 dates.**

| | Dates |
|---|---|
| Match: a work named nearby was on that day's bill | 742 |
| Match: a title quoted nearby was on that day's bill | 335 |
| Personnel or document dates (tenure «съ 1 октября 1892 г.», reports, June–July) | 350 |
| Historical (a printed year outside the season) | 293 |
| 1913-14 SP (no Repertoire to compare) | 90 |
| Went to the scans and triage | 145 (162 before the extractor fixes below) |

**The transcription of review dates is right.** 200 dates read blind on the scans (the 175 mismatches then open, plus 25
controls): 197 agree with the text. The 3 disagreements, each re-read by Claude: two readers read a neighbouring line
(1902-03 Moscow f. 218 «18-го января» is printed 18; 1905-06 Moscow f. 234 «Спящая красавица … ноября 18-го» is printed
18: the «6-го» seen was «Золотая рыбка», two entries up, which Claude's first crop also caught and which was nearly
proposed as a correction), and one was the extractor pairing a day with the wrong month. **No misread date found; no text
correction proposed.** (The 3/5 face of the 1904-06 Moscow ballet reviews: every flat-topped 3 read as 3.)

**What the 162 turned out to be** (`results.csv`):

| Verdict | Dates |
|---|---|
| Agrees on reading (title named differently, cut-off passage, misnumbered Repertoire row) | 70 |
| Review wrong: the Repertoire has the performance on another day | 31 |
| Settled by the extractor fixes (a year printed before the date, mixed-order lists) | 16 |
| Outside the Repertoire (concerts, private stages, other cities) | 13 |
| Another season, no year printed | 13 |
| Extraction faults (a count read as a day, etc.) | 6 |
| Not a performance | 4 |
| Review against the table, no evident error on either side | 9 |

**Almost all the disagreements were already known.** The October reconciliation (`docs/eval/reconciliation/*_review_*.csv`,
`genuine_print_typos.md`) had found and RG had ruled 27 of the 31 "review wrong" and all 9 "review against the table"
(most ruled review slips there). Both checks reach the same dates independently.

## Findings

1. **Four review date slips not yet recorded** (seasons the reconciliation did not cover); stored as printed:
   - 1893-94 SP ballet, f. 230: the season opened «3-го сентября» with «Щелкунчикъ»; the Repertoire prints it on 5 Sep
     (3 Sep: «Фаустъ»).
   - 1894-95 Moscow ballet, f. 315: Калмыкова's benefit, «Катарина» revived, «6-го февраля»; Repertoire 5 Feb.
   - 1894-95 Moscow opera, f. 313: Максаковъ's «Фаустъ» «1-го апрѣля», in Holy Week (no performances); Repertoire 6 Apr.
   - 1910-11 SP opera, f. 132: «Зигфридъ» «24 марта данъ въ 25 разъ»; all theatres dark on 24 Mar; «Зигфридъ» 23 and 25 Mar.
2. **One review credit carries the season date for an 1860 one.** `research.review_credit` 1733 (1904-05 SP, «Голубая
   Георгина», Петипа as author) is dated 1905-04-12; the passage reads «въ 1860 году 12-го апрѣля». `dates_in()` in
   `build_review_assertions.py` attaches a year only when it FOLLOWS the date; a year before it («Въ 1818 году, 20-го
   сентября», «въ 1887 г.—26 января») is missed. In the current data this misdates one row.
3. **Two event dates, two consumers.** `research.event.date` is the scan-verified date; `date_undate` is the day as
   printed (33 events on 11 days, e.g. 1899-00 Moscow «25 Понед.» / «26 Вторн.» for 14 and 15 Feb 1900).
   `build_review_assertions.py` (cast statement → event) and two fallback passes in `build_research_model.py` (lines ~786,
   ~980, list dates → research day) join on `date_undate`. No review row falls on those days today, and 2 list dates do
   (handled by the primary match), so nothing is wrong now; the next review or list date on such a day would miss.
4. Not checked here: the 350 tenure/document dates (they could be checked against the staff lists), the 293 historical
   dates, and the 90 in 1913-14.

## Applied 2026-11-30 (RG: "Yes, test and apply")

- Finding 1: four entries added to `genuine_print_typos.md` (stored as printed).
- Finding 2: `dates_in()` in `pipeline/build_review_assertions.py` also takes a year printed just before the date
  (`YEAR_BEFORE`: «въ 1860 году 12-го апрѣля», «Въ 1818 году, 20-го сентября», «въ 1887 г.—26 января»), under the same
  rule as a year after it (only a year before the season counts).
- Finding 3: the cast-statement → event join in `build_review_assertions.py` and the two fallback day joins in
  `build_research_model.py` use `research.event.date`.
- **Test** (`outputs/rebuild_review_dates_2026-11-30/`, `chain.sh`, `chain_A.sh`, `diff.py`): two copies of production
  built from the same inputs, A with the committed code, B with the fix (assertions → credits → research model →
  alignment). A = production in all 73 tables (so no input drift); B differs from A in exactly one row:
  `research.review_credit` 1733 («Голубая Георгина», Петипа, author) 1905-04-12 → **1860-04-12, `historical?`**, same
  person. The mention CSVs differ in the same row only. Alignment 24,949 links, 0 shift blocks.
- **Promoted:** production checksum matched the one taken before the test; backup `outputs/backups/review_dates_2026-11-30/`
  (DB, `research_dataset.sqlite`, review_assertion/credit/solo CSVs); B and its CSVs promoted; alignment on production
  24,949 / 0. `research_dataset.sqlite` rebuilt: 35 tables, differs from the previous export in that one review_credit
  row. Not republished (Andy).
