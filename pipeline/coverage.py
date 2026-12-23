"""The database's coverage, and the one rule that labels a recalled performance by it.

RG 2026-12-22 (#169): a historical mention is labelled by whether the performance it recalls lies inside the scope
assembled from the Yearbooks, not by its year alone:

- ``before coverage``  -- a performance before the 1890-91 season;
- ``covered season``   -- a performance at a theatre the Yearbooks cover (the Imperial theatres of St Petersburg and
                          Moscow) in a covered season, 1890-91 to 1912-13 (database-coverage principle, 2026-12-21);
- ``other theatre``    -- a performance elsewhere: abroad, a private stage, the provinces;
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


def recall_label(recalled_date: str, imperial_theatre: str) -> str:
    """Label one recalled performance. ``imperial_theatre`` 'no' wins over the date: a staging abroad or on a
    private stage is outside coverage whenever it happened."""
    d = (recalled_date or "").strip()
    imp = (imperial_theatre or "").strip().lower()
    if imp == "no":
        return "other theatre"
    if not d:
        return "undated"
    if d[:4] == FIRST_SEASON[:4] and len(d) < 7:
        raise ValueError(f"recalled date {d}: a bare {d} straddles the start of coverage; give the month")
    # pad a bare year or year-month to its first day for the comparison
    full = (d + "-01-01")[:10] if len(d) == 4 else (d + "-01")[:10] if len(d) == 7 else d[:10]
    if full < COVERAGE_START:
        return "before coverage"
    if full >= COVERAGE_END:
        raise ValueError(f"recalled date {d} is after coverage ({LAST_SEASON}); no label is defined for that yet")
    return "covered season"
