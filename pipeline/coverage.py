"""The database's coverage, and the one rule that labels a recalled performance by it.

RG 2026-12-22 (#169): a historical mention is labelled by whether the performance it recalls lies inside the scope
assembled from the Yearbooks, not by its year alone:

- ``before coverage``  -- a performance before the 1890-91 season;
- ``covered season``   -- a performance at a theatre the Yearbooks cover (the Imperial theatres of St Petersburg and
                          Moscow) in a covered season, 1890-91 to 1912-13 (database-coverage principle, 2026-12-21);
- ``other theatre``    -- a performance elsewhere during the covered years: abroad, a private stage, the provinces
                          (a pre-1890 performance elsewhere is «before coverage», RG 2026-12-23);
- ``undated``          -- a recall whose date has not been found yet.

Authorship (who wrote, composed or arranged the work) is not a recall and gets no label.

Each source stores what was recalled -- ``recalled_date`` (yyyy, yyyy-mm or yyyy-mm-dd), ``recalled_theatre`` and
``imperial_theatre`` (yes / no / unknown) -- and this rule turns them into the label, the same way for review credits,
quoted old-cast passages and jubilees/obituaries.
"""

FIRST_SEASON = "1890-91"
LAST_SEASON = "1912-13"
# A season runs from the end of August to Lent/Easter; the Yearbook's 1890-91 opens 30 Aug 1890 (SP).
COVERAGE_START = "1890-08-01"
COVERAGE_END = "1913-08-01"

LABELS = ("before coverage", "covered season", "other theatre", "undated")


def _full(d: str, end: bool = False) -> str:
    """A date as yyyy-mm-dd for comparison: a bare year or year-month is padded to its first (or, for the end of a
    range, last) day."""
    if len(d) == 4:
        return d + ("-12-31" if end else "-01-01")
    if len(d) == 7:
        return d + ("-31" if end else "-01")
    return d[:10]


def recall_label(recalled_date: str, imperial_theatre: str) -> str:
    """Label one recalled performance.

    ``recalled_date`` is yyyy, yyyy-mm, yyyy-mm-dd, or a range ``<first>..<last>`` for a succession of casts.
    Before coverage wins over the place (RG 2026-12-23: a pre-1890 performance at Петергофъ or in Paris is «before
    coverage»; its theatre is still stored); ``imperial_theatre`` 'no' gives «other theatre» for a performance
    during the covered years. A range that straddles the start of coverage must be split by date first (RG
    2026-12-23, "Split it by date")."""
    d = (recalled_date or "").strip()
    imp = (imperial_theatre or "").strip().lower()
    if not d:
        return "other theatre" if imp == "no" else "undated"
    first, _, last = d.partition("..")
    last = last or first
    for x in (first, last):
        if x[:4] == FIRST_SEASON[:4] and len(x) < 7:
            raise ValueError(f"recalled date {d}: a bare {x[:4]} straddles the start of coverage; give the month")
    if _full(last, end=True) < COVERAGE_START:
        return "before coverage"
    if _full(first) < COVERAGE_START:
        raise ValueError(f"recalled date {d} straddles the start of coverage; split it by date")
    if _full(last, end=True) >= COVERAGE_END:
        raise ValueError(f"recalled date {d} is after coverage ({LAST_SEASON}); no label is defined for that yet")
    return "other theatre" if imp == "no" else "covered season"
