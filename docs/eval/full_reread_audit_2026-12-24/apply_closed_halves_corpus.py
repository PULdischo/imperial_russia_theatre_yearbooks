"""Closed halves of split cells, the other Repertoire seasons (RG 2026-12-29: "All 22 now").

RG 2026-12-29: "yes, I want to record closed sessions verbatim. Store them as closed evenings." Applied to 1891-92 first
(apply_repertoire_1891-92_rulings.py). This script does the rest of the October half-dash list
(docs/eval/title_check_2026-10-10/align/halfdash_slots.csv; known_issues #151 follow-up 20), where one half of a split
cell holds a performance and the other half is a printed dash «—» that was never stored.

Of the list's 22 cells outside 1891-92, 21 need a session; the 22nd (1892-93 Малый 21 Nov 1892) already stores its dark
evening (added in follow-up 20). One more cell of the same kind turned up in the scan check: 1903-04 Большой 6 Dec 1903
(«Корсаръ» above, dash below; raw has only the morning). Every cell was looked at on the scan by Claude 2026-12-29
(outputs/full_reread_audit_2026-12-24/repertoire/images).

20 are closed evenings (performance above, dash below). 2 are closed MORNINGS (dash above, performance below):
1890-91 Михайловскій 27 Apr 1891 and 1898-99 Новый 29 Dec 1898 -- RG's ruling was given on evening cases; "record closed
sessions verbatim" is applied to the morning half the same way (flagged to RG).

Each new session copies date_text, month_text, year_text and theater from the stored half and is appended at the END of
its page's sessions, so no event id shifts. Asserts: the stored half is the cell's only session that day, is not dark,
and holds the other slot (morning or evening); a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_closed_halves_corpus.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit, closed halves (scan-checked by Claude 2026-12-29)"
E, M = "evening", "morning"
# page, 1-based position of the stored half, theater prefix, day, slot of the NEW closed session
CELLS = [
    ("1890-91_pair024", 22, "Александринскій", "27", E), ("1890-91_pair024", 21, "Маріинскій", "27", E),
    ("1890-91_pair024", 23, "Михайловскій", "27", M),
    ("1892-93_pair010", 5, "Большой", "14", E), ("1892-93_pair010", 20, "Большой", "21", E),
    ("1892-93_pair014", 119, "Большой", "2", E), ("1892-93_pair014", 8, "Малый", "2", E),
    ("1894-95_pair008", 73, "Большой", "7", E),
    ("1895-96_pair006", 48, "Малый", "21", E),
    ("1898-99_p013", 25, "Малый", "21", E), ("1898-99_p013", 26, "Новый", "21", E),
    ("1898-99_p018", 24, "Александринскій", "26", E),
    ("1898-99_p019", 38, "Новый", "29", M),
    ("1898-99_p021", 10, "Большой", "2", E), ("1898-99_p021", 11, "Малый", "2", E),
    ("1900-01_p019", 27, "Малый", "30", E), ("1900-01_p019", 42, "Новый", "30", E),
    ("1902-03_p019", 40, "Малый", "28", E),
    ("1903-04_p017", 1, "Малый", "6", E), ("1903-04_p017", 12, "Новый", "6", E),
    ("1903-04_p017", 24, "Большой", "6", E),  # not on the October list; found in the scan check
    ("1903-04_p025", 32, "Новый", "1", E),
]


def load(pg):
    p = RAW / f"repertoire_{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


pages, n, already = {}, 0, 0
for pg, pos, th, day, slot in CELLS:
    if pg not in pages: pages[pg] = load(pg)
    S = pages[pg][1]["sessions"]; s = S[pos - 1]
    assert s["theater"].startswith(th) and s["date_text"].split()[0] == day, (pg, pos, s["theater"], s["date_text"])
    other = M if slot == E else E
    same = [k for k, x in enumerate(S, 1) if x["date_text"] == s["date_text"] and x["theater"] == s["theater"]]
    done = [k for k in same if S[k - 1]["session"] == slot]
    if done:
        assert len(done) == 1 and S[done[0] - 1]["is_dark"] and not S[done[0] - 1]["works"] and done[0] > pos, (pg, pos, done)
        already += 1; continue
    assert same == [pos] and s["session"] == other and not s["is_dark"] and s["works"], (pg, pos, same, s["session"])
    half = "веч." if slot == E else "утро"
    new = {"date_text": s["date_text"], "month_text": s.get("month_text"), "year_text": s.get("year_text"),
           "session": slot, "theater": s["theater"], "is_dark": True, "receipts_text": None, "annotation": None,
           "works": [], "_source": f"{TAG}: printed dash in the {half} half of a split cell (appended at the end; ids unchanged)",
           "_fix_note": f"{TAG}; RG 2026-12-29: closed sessions recorded verbatim"}
    S.append(new); n += 1
    print(pg, s["date_text"], s["theater"], f"closed {slot} appended as position {len(S)} (stored half: {pos})")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
