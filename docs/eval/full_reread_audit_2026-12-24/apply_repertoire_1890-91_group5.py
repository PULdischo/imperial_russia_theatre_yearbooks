"""Full re-read audit, Repertoire 1890-91, group 5: date-column text (findings.md, "Repertoire 1890-91", slip 5).

The stored date_text expands or shortens the printed weekday, drops or adds a «ъ» or a final stop, or carries the month
from the running head above the table («16 Августа. Четв.»). Two blind readers agreed against the stored form in
each row below, and Claude zoomed each date cell on the scan (outputs/full_reread_audit_2026-12-24/repertoire/images;
finding aid, not RG's reading; evidence_rep_1890-91_group5_dates.png). Only date_text changes, on every session of
that date row (one per theater, two where the row is split утро/веч.); the day number is unchanged in every row, and
the weekday check (validate_performance_dates._parse_dow) matches by prefix, so the short forms still parse. Every
edit asserts the stored value first, so a re-run reports "already" instead of editing twice.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1890-91_group5.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-24 (two blind readers + scan zoom)"

# page, 1-based session positions, stored date_text, printed date_text
EDITS = [
    ("repertoire_1890-91_p000", [1, 10, 19, 28, 37], "16 Августа. Четв.", "16 Четв."),               # p. 3; month from the running head
    ("repertoire_1890-91_p000", [7, 16, 25, 34, 43], "23 Четверг.", "23 Четвергъ."),
    ("repertoire_1890-91_pair004", [61, 95, 96, 97, 98], "20 Четверг", "20 Четвергъ"),              # no stop: cell full
    ("repertoire_1890-91_pair006", [47, 48, 49, 50, 51], "1 Понед.", "1 Пон."),
    ("repertoire_1890-91_pair010", [55, 56, 57, 68, 95], "8 Четверг.", "8 Четвергъ."),
    ("repertoire_1890-91_pair014", [28, 44, 53, 61, 75], "20 Четвергъ.", "20 Четвер."),             # stop faint at the fold
    ("repertoire_1890-91_p015", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "28 Пятн.", "28 Пятница."),
    ("repertoire_1890-91_pair018", [3, 44, 59, 81, 96], "25 Января. Пятница.", "25 Пятница."),       # month from the running head
    ("repertoire_1890-91_pair018", [9, 55, 70, 92, 107], "7 Четвер.", "7 Четвергъ."),
    ("repertoire_1890-91_pair018", [31, 32, 33, 34, 35], "12 Вторникъ", "12 Вторн."),
    ("repertoire_1890-91_pair020", [1, 57, 58, 59, 60], "14 Февраля. Четвергъ.", "14 Четвергъ"),    # month from the running head; no stop
    ("repertoire_1890-91_pair020", [42, 69, 70, 71, 72, 73, 74], "17 Воскресенье.", "17 Воскр."),
    ("repertoire_1890-91_pair020", [43, 75, 76, 77, 78], "18 Понедѣльникъ.", "18 Понед."),
    ("repertoire_1890-91_pair020", [44, 79, 80, 81, 82], "19 Вторникъ.", "19 Вторн."),
    ("repertoire_1890-91_pair022", [17, 18, 19, 20, 61], "14 Четверг.", "14 Четвергъ."),
    ("repertoire_1890-91_pair022", [45, 46, 47, 48, 70], "21 Четверг.", "21 Четвергъ."),
]


def load(pg):
    p = RAW / f"{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


pages, n, already = {}, 0, 0
for pg, idx, old, new in EDITS:
    if pg not in pages:
        pages[pg] = load(pg)
    S = pages[pg][1]["sessions"]
    # the stored form must sit on exactly these positions of the page, nowhere else
    assert [i for i, s in enumerate(S, 1) if s.get("date_text") in (old, new)] == idx, (pg, old)
    for i in idx:
        s = S[i - 1]
        if s["date_text"] == new:
            already += 1; continue
        assert s["date_text"] == old, (pg, i, s["date_text"])
        s["date_text"] = new
        s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + f"{TAG}: date «{old}» -> «{new}» (as printed)"
        n += 1
    print(pg, idx, f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
