"""Stage 5g (additive): validates raw.event_entry's date_undate
against the day-of-week printed alongside it in date_text, and corrects
the (surprisingly common) cases where it's wrong. See
docs/performance_normalization.md for the full investigation this
implements -- summary of what was actually found there, since the "why"
here depends on it:

- date_undate disagrees with its own printed weekday for 8.9% of rows
  (2,002/22,611), heavily concentrated in the 1891-92 through 1896-97
  seasons (13-45% mismatch there vs 0-4% elsewhere) -- a systematic
  extraction defect in those volumes, not scattered noise.
- Spot-checked directly against the source page image (repertoire_1890-91_
  p001): the PRINTED page is internally perfect: the defect is in
  extraction, not the original document. The specific failure mode is the
  day NUMBER drifting (under-counted) across a run of consecutive rows,
  while the weekday WORD stays reliably correct -- confirmed with a
  concrete example where a plausible-looking "shift the month back"
  fix would have silently replaced one wrong date with a different wrong
  one (1890-09-13 -> 1890-10-13, both land on a Saturday, but the real
  date was 1890-09-15).

That false-positive risk is why this only auto-corrects when >=2
consecutive mismatched rows agree on the same day-shift (a run) -- an
isolated single-row mismatch is exactly the case that produced a
confident wrong answer during the investigation, so it's never
auto-corrected here, only flagged.

Additive only: writes a new analysis.event_entry_date_check
table, does not touch raw.event_entry or the existing
analysis.event_entry (its completeness-reconciliation logic is a
separate, more complex piece of working code -- open question in the docs
about migrating it to corrected dates, not done here).

Usage:
    python pipeline/validate_performance_dates.py --db outputs/full_run/imperial_theaters.duckdb
"""
from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

import duckdb
from convertdate import julian

# Longest-prefix-first so e.g. "четверг" doesn't shadow-match before
# "четвергъ" gets a chance -- mirrors the same discipline as
# build_entities.py's ordinal-suffix regexes (don't guess from a partial
# match when a more specific one is available).
# The 2-3 letter forms (пн/вт/ср/чт/пт/сб/вс and сре/суб/чтв/птн) were added
# 2026-09-11 (docs/eval/known_issues.md #69's "event-date field audit"
# addendum) after 100% date_undate coverage made them visible for the first
# time as spurious 'intra_block_disagreement' rows -- some column-wise
# extractions abbreviate this short, confirmed against several pages'
# scans, not a truncation artifact. Each is unambiguous (no two weekdays
# share a first-two-letter prefix in this table), so adding them carries
# no collision risk with the existing longer stems.
_DOW_PREFIXES = {
    'понедѣльник': 0, 'понед': 0, 'пон': 0, 'пн': 0,
    'вторник': 1, 'вторн': 1, 'втор': 1, 'вт': 1,
    'середа': 2, 'сред': 2, 'срѣд': 2, 'сре': 2, 'ср': 2,
    'четвергъ': 3, 'четверг': 3, 'четв': 3, 'чтв': 3, 'чт': 3,
    'пятница': 4, 'пятниц': 4, 'пятн': 4, 'пят': 4, 'птн': 4, 'пт': 4, 'пя': 4,
    'суббота': 5, 'суббот': 5, 'субб': 5, 'суб': 5, 'сб': 5,
    'воскресенье': 6, 'воскресенiе': 6, 'воскрес': 6, 'воскр': 6, 'воск': 6, 'вскр': 6, 'вс': 6,
    'недѣля': 6, 'недѣл': 6, 'вокрес': 6,
}
_DOW_ORDERED = sorted(_DOW_PREFIXES.items(), key=lambda kv: -len(kv[0]))

# Search width for an individual block's own candidate drifts. +/-7 spans
# a full week either side, wide enough to catch the two-week-adjacent
# coincidental match seen in the real data (Sept 13 -> Oct 13 both
# Saturday) -- deliberately wide so the majority-vote step below can see
# it and exclude it, not narrow enough to hide it.
_SEARCH_RADIUS = 7
# A drift is only ever auto-applied when this many blocks in a run
# independently agree on it -- the whole point of this module, per the
# false-positive found during the investigation (a single matching block
# is not enough evidence, confirmed the hard way).
_MIN_RUN_AGREEMENT = 2

# Manual overrides for individual isolated mismatches this module's own
# run-based heuristic correctly declines to auto-correct (an isolated
# single-block mismatch is exactly the unsafe case the module's design
# guards against -- see the module docstring). These three were instead
# scan-verified by hand (RG's request, 2026-09-11, docs/eval/known_issues.md
# #69's "event-date field audit" addendum): the source book itself
# misprints the day NUMBER on one row while every surrounding row's
# weekday stays internally consistent -- confirmed directly against the
# page image, not inferred from the weekday-is-reliable heuristic alone.
# Textbook case for this project's verbatim rule: raw.event_entry.date_text
# keeps the book's own typo forever ("28 Понед.", not "29 Понед."); this
# override only ever touches the *derived* analysis/research date, never
# the verbatim source. Keyed by (page_id, printed date_text) rather than
# event_id, since event_id isn't stable across a corpus rebuild but the
# printed text is. Applies to every theater's block sharing that date_text
# on the page -- the misprint is one shared row label, not a per-theater
# difference.
_MANUAL_DATE_OVERRIDES: dict[tuple[str, str], tuple[str, str]] = {
    # Printed p. 101 (1904-05), the Moscow row between "4 Четв." and "6 Суббота." is printed "23 Пятница." -- only consistent as the 5th
    # (all 3 Moscow theaters; read blind on the scan, 2026-10-10). The 3 cells were also MISSING from the raw data and were added from the
    # scan the same day (known_issues.md #151 follow-up 8); date_text keeps the printed "23".
    ('repertoire_1904-05_p011', '23 Пятница'): (
        '1904-11-05', 'scan-verified: book misprints day as "23" (should be "5"); known_issues.md #151',
    ),
    # Book prints "28 Понед." directly after "28 Воскрес." with no "29" --
    # the run (27 Суббота -> 28 Воскрес -> [this row] -> 30 Вторникъ) is
    # only internally consistent if this row is the 29th.
    ('repertoire_1904-05_p014', '28 Понед'): (
        '1904-11-29', 'scan-verified: book misprints day as "28" (should be "29"); known_issues.md #69',
    ),
    # Book prints "23 Вторн." directly after "23 Понед." with no "24" --
    # 22 Воскрес -> 23 Понед -> [this row] is only consistent as the 24th.
    ('repertoire_1905-06_p027', '23 Вторн'): (
        '1906-01-24', 'scan-verified: book misprints day as "23" (should be "24"); known_issues.md #69',
    ),
    # Book prints "16 Среда." then "16 Четв." with no "15" in between --
    # 14 Вторн -> [this row] -> 16 Четв. is only consistent as the 15th.
    # Printed p. 112 (SP, running head «25 января … 3 февраля» 1906): every weekday word on the page is one day ahead of the
    # calendar («25 Четвергъ.» for Wednesday 25 Jan ... «3 Суббота.» for Friday 3 Feb), so the run-based check shifted all 33
    # SP events one day later. The day numbers are right: the running head, the Moscow page beside it (p. 113, same dates,
    # correct weekdays), and the SP ballet review («29 января состоялся прощальный бенефисъ артиста А. Ф. Бекеффи», folio
    # 134; the Repertoire prints it on «29 Понед.»). Scan-read 2026-10-28; RG: keep the printed numbers. Weekday words stay
    # verbatim in raw.
    **{('repertoire_1905-06_p028', dt): (iso, 'scan-verified: the page misprints every weekday word one day ahead; the day numbers are '
                                              'right (running head, Moscow p. 113, SP ballet review); RG 2026-10-28')
       for dt, iso in [('25 Четвергъ', '1906-01-25'),  # «Четвергъ» since the full re-read audit 2026-12-30 restored the printed ъ
                       ('26 Пятница', '1906-01-26'), ('27 Суббота', '1906-01-27'),
                       ('28 Воскрес', '1906-01-28'), ('29 Понед', '1906-01-29'), ('30 Вторн', '1906-01-30'),
                       ('31 Среда', '1906-01-31'), ('1 Четв', '1906-02-01'), ('2 Пятница', '1906-02-02'),
                       ('3 Суббота', '1906-02-03')]},
    ('repertoire_1905-06_p036', '16 Среда'): (
        '1906-03-15', 'scan-verified: book misprints day as "16" (should be "15"); known_issues.md #69',
    ),
    # Book prints "4 Четвергъ." then "4 Пятница." with no "5" -- 3 Среда ->
    # 4 Четвергъ -> [this row] -> 6 Суббота is only consistent as the 5th;
    # cell contents are not shifted (all 3 Moscow theaters).
    ('repertoire_1908-09_p022', '4 Пятница'): (
        '1908-12-05', 'scan-verified: book misprints day as "4" (should be "5"); known_issues.md #93',
    ),
    # Printed p. 56, last row: "9 Четвергъ." directly after "18 Среда." --
    # only consistent as the 19th (all 3 theaters). Zoomed: no trace of a
    # "1"; the long weekday word fills the cell (RG confirmed 2026-10-06).
    ('repertoire_1910-11_p055', '9 Четвергъ'): (
        '1911-05-19', 'scan-verified: book prints day as "9" (should be "19"), no trace of a "1"; RG 2026-10-06',
    ),
    # Printed p. 50 (1911-12, St Petersburg): "81 Среда." between "17 Вторн." and "19 Четвергъ." -- transposed
    # digits for the 18th (18 Apr 1912 was a Wednesday, old style). Zoomed 2026-11-11 (#163).
    ('repertoire_1911-12_p049', '81 Среда'): (
        '1912-04-18', 'scan-verified: book prints day as "81" (transposed "18"; between 17 Вторн. and 19 Четвергъ.)',
    ),
    # Printed p. 39 (1902-03, Moscow): "50 Среда." between "29 Вторникъ." and "1 Четвергъ." -- the 30th (30 Apr 1903 was a
    # Wednesday, old style), all three theatres. The 5 is intact (two blind readers + zoom by Claude, full re-read audit 2026-12-30).
    ('repertoire_1902-03_p037', '50 Среда'): (
        '1903-04-30', 'scan-verified: book prints day as "50" (should be "30"; between 29 Вторникъ and 1 Четвергъ)',
    ),
    # 2026-10-09 (RG: "apply it"): the last 18 'unresolved' events, all scan-verified (zoomed) as printed exactly so.
    # Printed p. 19 (1898-99), last row: "28 Среда." directly after "15 Вторн."; the page's own header range ends
    # "16 декабря" -- the 16th was a Wednesday; Moscow had 3 empty placeholders on 16 Dec (all 3 theaters).
    ('repertoire_1898-99_p017', '28 Среда'): (
        '1898-12-16', 'scan-verified: book prints day as "28" (should be "16"; page header ends 16 декабря, 16 Dec 1898 was a Wednesday)',
    ),
    # Printed p. 39 (1899-00), "9 Четвергъ" between "3 Среда." and "5 Пятница." -> the 4th (Moscow had placeholders on 4 May).
    # The "Четвергь." (Ь) variant was the extraction's: the shared date cell prints "9 Четвергъ." (checked at 3x 2026-10-30);
    # the 1899-00 title audit (fix_1899_00_titles.py) restored it, so one key covers every column.
    ('repertoire_1899-00_p037', '9 Четвергъ'): (
        '1900-05-04', 'scan-verified: book prints day as "9" (should be "4"; between 3 Среда and 5 Пятница)',
    ),
    # The three below have the right DATE and a wrong printed WEEKDAY (date_undate is already correct; recorded so the
    # validator no longer reports them unresolved).
    ('repertoire_1894-95_pair008', '25 Суббота'): (
        '1895-01-25', 'scan-verified: book prints weekday "Суббота" for 25 January 1895, a Wednesday (24 is Вторникъ; page header ends 25 января)',
    ),
    ('repertoire_1905-06_p023', '1 Вторникъ'): (
        '1906-01-01', 'scan-verified: book prints weekday "Вторникъ" for 1 January 1906, a Sunday (31 Суббота precedes, 2 Понед. follows)',
    ),
    # 2026-10-09: printed p. 29 (1899-00), the page header reads "4 февраля ... 15 февраля" and the last two rows
    # are labelled "25 Понед." and "26 Вторн." straight after "13 Воскрес." -- Monday/Tuesday = 14 and 15 Feb
    # (all 3 Moscow theaters). The weekday-drift heuristic had "corrected" them to 28/29 Feb (+3 days),
    # which is wrong: the page's own header range and the preceding Sunday fix the 14th and 15th.
    ('repertoire_1899-00_p027', '25 Понед'): (
        '1900-02-14', 'scan-verified: book prints day as "25" (should be "14"; page header ends 15 февраля, 13 Воскрес. precedes)',
    ),
    ('repertoire_1899-00_p027', '26 Вторн'): (
        '1900-02-15', 'scan-verified: book prints day as "26" (should be "15"; page header ends 15 февраля, 14 Понед. precedes)',
    ),
    # 2026-10-22: right date, misspelt weekday -- "4 Ворникъ." for Вторникъ (4 Nov 1903 was a Tuesday); listed in
    # docs/eval/genuine_print_typos.md. Recorded so it no longer reads as a weekday-less date.
    ('repertoire_1903-04_p010', '4 Ворникъ'): (
        '1903-11-04', 'print typo: weekday printed "Ворникъ" for Вторникъ; 4 November 1903 was a Tuesday (genuine_print_typos.md)',
    ),
    # 2026-12-30: right date, misprinted weekday -- "24 Помед." for Понед. (м for н; 24 Nov 1903 was a Monday), all
    # three Moscow cells; restored to the print by the full re-read audit and listed in genuine_print_typos.md.
    ('repertoire_1903-04_p013', '24 Помед'): (
        '1903-11-24', 'print typo: weekday printed "Помед." for Понед.; 24 November 1903 was a Monday (genuine_print_typos.md)',
    ),
    # 2026-12-30: right date, misprinted weekday -- "1 Четворгъ." for Четвергъ (о for е; 1 Sep 1905 was a Thursday), all
    # three Moscow theatres, printed p. 85 (full re-read audit; both blind readers + checker).
    ('repertoire_1905-06_p001', '1 Четворгъ'): (
        '1905-09-01', 'print typo: weekday printed "Четворгъ." for Четвергъ; 1 September 1905 was a Thursday (genuine_print_typos.md)',
    ),
    ('repertoire_1906-07_p041', '6 Понед'): (
        '1907-04-06', 'scan-verified: book prints weekday "Понед." for 6 April 1907, a Friday (5 Четвергъ precedes, 7 Суббота follows)',
    ),
}


def check_manual_overrides_match(present: set) -> int:
    """Fail loudly when a scan-verified override no longer matches anything.

    _MANUAL_DATE_OVERRIDES is applied by exact lookup on (page_id, printed date_text
    without its trailing period), so an override whose key stops matching -- a page
    re-extracted with a different date_text, a page renamed or dropped -- would simply
    stop applying, with no error, and the printed wrong date would come back into the
    analysis and research layers. (Contrast pipeline/research_corrections/
    receipts_print_typos.csv, whose build fails if a row doesn't match exactly one entry.)

    `present` = the set of (page_id, date_text.rstrip('.')) that exist in the run.
    A key is STALE, and raises SystemExit, when its page is in the run (or its season
    is, so a renamed/dropped page is caught) but the key is not. A key whose whole
    season is absent is only counted: the pipeline is routinely run on scratch subsets.
    Returns the number of keys that matched."""
    pages = {p for p, _ in present}
    seasons = {p.split('_')[1] for p in pages if p.count('_') >= 2}
    matched, stale, absent = 0, [], 0
    for key in _MANUAL_DATE_OVERRIDES:
        page_id, date_text = key
        if key in present:
            matched += 1
        elif page_id in pages or page_id.split('_')[1] in seasons:
            stale.append(key)
        else:
            absent += 1
    if stale:
        raise SystemExit(
            "_MANUAL_DATE_OVERRIDES: %d override(s) no longer match any event, so they would silently "
            "stop applying: %s. Re-check the page's printed date_text (docs/eval/known_issues.md #69, #138) "
            "and fix the key, or remove the override if the page no longer needs it."
            % (len(stale), "; ".join("(%s, %r)" % k for k in stale)))
    print(f"manual date overrides: {matched} matched, {absent} on pages outside this run")
    return matched


def _parse_dow_word(word: str) -> int | None:
    # A stray internal space ("Пя тница", "Суббо та" -- confirmed OCR
    # noise on several pages, docs/eval/known_issues.md #69) breaks a
    # plain startswith() match even though every letter of the real word
    # is present in order -- stripping ALL whitespace (not just the ends)
    # is safe here since no genuine weekday word legitimately contains one.
    t = re.sub(r'\s+', '', word.lower()).rstrip('.').replace('ъ', '').replace('ь', '')
    for prefix, wd in _DOW_ORDERED:
        if t.startswith(prefix.replace('ъ', '').replace('ь', '')):
            return wd
    return None


# A month name printed between the day number and the weekday ("17 Ноября.
# Воскрес.", mostly on the first day of a month or at the top of a page in the
# two-page-spread seasons). Without skipping it, the weekday read as None and
# the whole date block was labelled 'intra_block_disagreement' although every
# text in it agreed (2026-10-22: 341 of the 363 such events; docs/query_log.md).
_MONTH_WORD_RE = re.compile(
    r'^(?:январ|феврал|март|апр[ѣе]л|ма[яй]|[іи]юн|[іи]юл|август|сентябр|октябр|ноябр|декабр)'
    r'[а-яѣ]*\.?\s*',
    re.IGNORECASE,
)


def _parse_dow(date_text: str) -> int | None:
    m = re.match(r'^\d+\s*(.*)$', date_text.strip())
    if not m:
        return None
    return _parse_dow_word(_MONTH_WORD_RE.sub('', m.group(1), count=1))


def _true_weekday(y: int, m: int, d: int) -> int:
    """Mon=0..Sun=6, verified against the well-documented October
    Revolution date (25 Oct 1917 Julian = 7 Nov 1917 Gregorian, a
    Wednesday) before trusting this library at all."""
    return julian.jwday(julian.to_jd(y, m, d))


def _shift_date(y: int, m: int, d: int, k: int) -> tuple[int, int, int]:
    """Shift a Julian-calendar date by k days via Julian Day Number
    arithmetic -- never constructs an intermediate calendar date directly
    (Python's datetime would reject e.g. a Julian-valid Feb 29 1900, which
    Gregorian doesn't have), and always returns a valid calendar date by
    construction, unlike incrementing a day field by hand."""
    return julian.from_jd(julian.to_jd(y, m, d) + k)


def validate_and_correct(con: duckdb.DuckDBPyConnection) -> dict:
    rows = con.execute("""
        SELECT event_id, page_id, date_text, date_undate
        FROM raw.event_entry
        ORDER BY page_id, event_id
    """).fetchall()

    # Group into date-blocks: the 5(-6) theaters sharing one printed date
    # label. First-seen order preserved per page, matching the printed
    # row order (event_id increments in printed order within a page).
    blocks: dict[tuple, list] = defaultdict(list)
    block_order: dict[str, list] = defaultdict(list)
    for event_id, page_id, date_text, date_undate in rows:
        if date_undate is None:
            continue
        key = (page_id, date_undate)
        if key not in blocks:
            block_order[page_id].append(key)
        blocks[key].append((event_id, date_text))

    results: dict[str, tuple] = {}

    for page_id, keys in block_order.items():
        block_infos = []
        for key in keys:
            _, date_undate = key
            members = blocks[key]
            distinct_texts = {dt for _, dt in members if dt is not None}
            # A row whose printed day number is a scan-verified misprint
            # (_MANUAL_DATE_OVERRIDES, applied after this loop) shares its
            # date_undate with the correctly printed day it duplicates, so
            # its weekday made that real block look like a disagreement.
            # Leave it out of the comparison when the block has other texts;
            # the override still sets its own date below.
            own_texts = {dt for dt in distinct_texts
                         if (key[0], dt.rstrip('.')) not in _MANUAL_DATE_OVERRIDES}
            if own_texts:
                distinct_texts = own_texts
            # A block's date_text often comes from 3+ theater columns
            # sharing one printed date label, and different columns'
            # extractions routinely disagree on purely cosmetic details --
            # trailing-period presence, abbreviation length ("Втори" vs
            # "Вторн" vs "Вторникъ"), ъ/ь confusion (confirmed across many
            # pages, docs/eval/known_issues.md #69's event-date field
            # audit) -- never a genuinely different date. Comparing on the
            # PARSED weekday (via `_parse_dow`, which already normalizes
            # all of that -- see `_parse_dow_word`'s own prefix-matching
            # and ъ/ь-stripping) rather than the raw strings keeps that
            # from registering as 'intra_block_disagreement'; two texts
            # that genuinely parse to different weekdays still don't
            # agree and are still caught below.
            parsed_weekdays = {_parse_dow(t) for t in distinct_texts}
            y, m, d = map(int, date_undate.split('-'))
            info = {'key': key, 'y': y, 'm': m, 'd': d, 'members': members}
            if distinct_texts and parsed_weekdays == {None}:
                # No text in the block carries a readable weekday (e.g.
                # "2 апрѣля." with the month in the weekday's place).
                info['status'] = 'no_weekday'
                info['texts'] = distinct_texts
                block_infos.append(info)
                continue
            if len(parsed_weekdays) != 1 or None in parsed_weekdays:
                info['status'] = 'intra_block_disagreement' if distinct_texts else 'unparseable'
                info['texts'] = distinct_texts
                block_infos.append(info)
                continue
            info['date_text'] = next(iter(distinct_texts))
            wd = _parse_dow(info['date_text'])
            if wd is None:
                info['status'] = 'unparseable'
                block_infos.append(info)
                continue
            try:
                true_wd = _true_weekday(y, m, d)
            except ValueError:
                # date_undate itself isn't a real calendar date (e.g.
                # 1902-11-31 -- November only has 30 days) -- a distinct,
                # smaller problem from a weekday mismatch, flagged
                # separately rather than crashing or silently mis-scoring.
                info['weekday'] = wd
                info['status'] = 'invalid_date'
                block_infos.append(info)
                continue
            info['weekday'] = wd
            info['status'] = 'verified' if true_wd == wd else 'mismatch'
            block_infos.append(info)

        # Find maximal runs of consecutive 'mismatch' blocks and resolve
        # each run as a unit -- not block by block -- since the whole
        # point of this design is that isolated single-block resolution
        # is unsafe (confirmed against a real example, see module
        # docstring).
        i, n = 0, len(block_infos)
        while i < n:
            if block_infos[i]['status'] != 'mismatch':
                i += 1
                continue
            j = i
            while j < n and block_infos[j]['status'] == 'mismatch':
                j += 1
            run = block_infos[i:j]

            for bi in run:
                cands = set()
                for k in range(-_SEARCH_RADIUS, _SEARCH_RADIUS + 1):
                    if k == 0:
                        continue
                    ny, nm, nd = _shift_date(bi['y'], bi['m'], bi['d'], k)
                    if _true_weekday(ny, nm, nd) == bi['weekday']:
                        cands.add(k)
                bi['candidates'] = cands

            vote = Counter(k for bi in run for k in bi['candidates'])
            best_k, best_count = (vote.most_common(1)[0] if vote else (None, 0))

            for bi in run:
                if best_count >= _MIN_RUN_AGREEMENT and best_k in bi['candidates']:
                    ny, nm, nd = _shift_date(bi['y'], bi['m'], bi['d'], best_k)
                    bi['status'] = 'corrected'
                    bi['corrected'] = (ny, nm, nd)
                    bi['drift'] = best_k
                else:
                    bi['status'] = 'unresolved'
            i = j

        for bi in block_infos:
            for event_id, _ in bi['members']:
                if bi['status'] == 'corrected':
                    ny, nm, nd = bi['corrected']
                    results[event_id] = (
                        'corrected', f'{ny:04d}-{nm:02d}-{nd:02d}', bi['drift'], None,
                    )
                elif bi['status'] in ('intra_block_disagreement', 'no_weekday'):
                    results[event_id] = (
                        bi['status'], None, None, ' | '.join(sorted(bi['texts'])),
                    )
                else:
                    results[event_id] = (bi['status'], None, None, None)

    # Sessions with no date_undate at all weren't in `blocks` above.
    all_ids = con.execute("SELECT event_id, date_undate FROM raw.event_entry").fetchall()
    for event_id, date_undate in all_ids:
        if event_id not in results:
            results[event_id] = ('no_date', None, None, None)

    # Scan-verified manual overrides, applied last and unconditionally by
    # (page_id, printed date_text) -- deliberately NOT folded into the
    # block logic above. These three isolated printed typos land in
    # 'intra_block_disagreement' (their date_undate collides with a
    # sibling row's, since date_undate is computed from the day NUMBER
    # alone -- see flatten_repertoire_page) or 'no_date' (most rows in
    # these particular seasons have no date_undate at all, a separate,
    # much larger gap flagged in known_issues.md #69), never a clean
    # single-weekday 'mismatch' block the run-based heuristic could see.
    # Matching directly against each event's own raw date_text sidesteps
    # all of that. Trailing-period presence on date_text varies by which
    # theater's column an entry came from even for the same printed date,
    # so match on the period-stripped form.
    check_manual_overrides_match({(page_id, (date_text or '').rstrip('.')) for _e, page_id, date_text, _d in rows})
    for event_id, page_id, date_text, _date_undate in rows:
        override = _MANUAL_DATE_OVERRIDES.get((page_id, (date_text or '').rstrip('.')))
        if override is None:
            continue
        corrected_str, note = override
        results[event_id] = ('corrected_manual', corrected_str, None, note)

    con.execute("""
        CREATE OR REPLACE TABLE analysis.event_entry_date_check (
            event_id VARCHAR PRIMARY KEY,
            date_confidence VARCHAR,
            corrected_date_undate VARCHAR,
            drift_days INTEGER,
            note VARCHAR
        )
    """)
    con.executemany(
        "INSERT INTO analysis.event_entry_date_check VALUES (?, ?, ?, ?, ?)",
        [(sid, *vals) for sid, vals in results.items()],
    )
    return Counter(v[0] for v in results.values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True, type=Path)
    args = ap.parse_args()

    con = duckdb.connect(str(args.db))
    con.execute("CREATE SCHEMA IF NOT EXISTS analysis")
    counts = validate_and_correct(con)

    total = sum(counts.values())
    print(f"analysis.event_entry_date_check: {total} rows")
    for status, n in counts.most_common():
        print(f"  {status}: {n} ({n/total:.1%})")
    con.close()


if __name__ == "__main__":
    main()
