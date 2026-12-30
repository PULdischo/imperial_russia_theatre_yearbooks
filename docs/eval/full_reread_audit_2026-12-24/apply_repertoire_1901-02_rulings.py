"""Full re-read audit, Repertoire 1901-02: RG's rulings on the four broken receipt digits (findings.md, "Repertoire 1901-02").

These were open since the 2026-10-29 reconciliation as "RG to read in the volume" (outcome_ledger.csv 1901-02-04, -06,
-07). RG ruled on the scans 2026-12-30, one at a time. A broken sort is read as the intended digit (standing rule), so the
raw cell takes the digit; the fix note keeps what printed.

1. Большой 30 Dec 1901 morning «Князь Игорь»: «1?31 р. 35 к.» -> «1831 р. 35 к.» (RG: "Yes, 1831"). Only a small curve of
   the second digit printed; 8 leaves the Большой opera line at -8.01 р., every other digit hundreds of rubles off.
2. Малый 24 Jan 1902 «Волки и овцы»: «955 р. 81 к.» -> «985 р. 81 к.» (RG: "Yes, 985"). Broken 8; the Малый line exact.
3. Маріинскій 14 Dec 1901 «Царская невѣста»: «3133 р. 50 к.» -> «3433 р. 50 к.» (RG: "4 (3433)"). Broken 4.
4. Маріинскій 24 Jan 1902 «Евгеній Онѣгинъ»: «3590 р. 59 к.» -> «3590 р. 50 к.» (RG: "Yes, 3590.50"). Broken 0.
   With 3 and 4 the Маріинскій opera line is exact (138 / 456,431.29).

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1901-02_rulings.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
P = "repertoire_1901-02_"
TAG = "full re-read audit 2026-12-30 (two blind readers + scan zoom)"
# page, position, date_text, theater, old, new, what printed, ruling
CELL = [
    ("p021", 1, "30 Воскрес.", "Большой театръ.", "1?31 р. 35 к.", "1831 р. 35 к.", "«1?31 р. 35 к.», second digit broken", 'RG 2026-12-30 "Yes, 1831"'),
    ("p025", 13, "24 Четвергъ.", "Малый театръ.", "955 р. 81 к.", "985 р. 81 к.", "«9?5 р. 81 к.», middle digit a broken 8", 'RG 2026-12-30 "Yes, 985"'),
    ("p016", 12, "14 Пятница.", "Маріинскій театръ.", "3133 р. 50 к.", "3433 р. 50 к.", "«3?33 р. 50 к.», second digit a broken 4", 'RG 2026-12-30 "4 (3433)"'),
    ("p024", 2, "24 Четвергъ.", "Маріинскій театръ.", "3590 р. 59 к.", "3590 р. 50 к.", "«35?0 р. 5? к.», last kopeck digit a broken 0", 'RG 2026-12-30 "Yes, 3590.50"'),
]

def load(pg):
    p = RAW / f"{P}{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")

pages, n, already = {}, 0, 0
for pg, i, dt, th, old, new, printed, rule in CELL:
    if pg not in pages: pages[pg] = load(pg)
    s = pages[pg][1]["sessions"][i - 1]
    assert s["date_text"] == dt and s["theater"] == th, (pg, i, s["date_text"], s["theater"])
    if s["receipts_text"] == new: already += 1; print("already", pg, i); continue
    assert s["receipts_text"] == old, (pg, i, s["receipts_text"])
    s["receipts_text"] = new
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + \
        f"{TAG}: receipts «{old}» -> «{new}»; print {printed}, read as the intended digit ({rule})"
    n += 1; print(pg, i, dt, th, f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
