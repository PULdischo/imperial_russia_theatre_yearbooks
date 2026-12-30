"""Full re-read audit: differences hidden by the reader-diff's presence-row gap, seasons 1891-92 .. 1901-02.

diff_repertoire_reads.py writes only a "(cell) presence" row, and compares no field, when either blind reader fails to
pair with the database cell (e.g. a reader keyed the date differently or merged a morning/evening pair).
presence_row_sweep.py (2026-12-30) compared those rows against both readers; 26 rows with a real difference went to two
scan checkers (outputs/full_reread_audit_2026-12-24/repertoire/check/presence_checked_g1.json, _g2.json) and were zoomed
again by Claude. RG 2026-12-30: "okay let's take care of these". Every edit below follows a standing ruling; none needed
a new one:
- misprints stay verbatim (RG 2026-12-24): «Конскъ-горбунокъ» (с for е, no bar) gets an alias;
- genre and receipts stops are restored where ink shows; stops after bare titles / scope lines stay held, so the
  1891-92 «2-е д. бал. Фіаметта.» stop is NOT applied;
- printed spaces in figures are kept («1394 р  70 к.»);
- a broken / wrong sort is read as the intended digit: 1899-00 p037 «2Э Суббота.» stays «29», only the stop is added.
Not changed: 1895-96 pair010 26 Nov Александринскій 2nd work and Малый kopecks, both hidden at the fold on the scan,
already read by RG in the physical volume (Binding Fold Log 2026-10-27); 1900-01 p020 31 Dec «1652 р. 65 к.» (a weak
stop is printed, db right).

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_presence_rows_2026-12-30.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-30, presence-row sweep (two blind readers + scan checker + zoom by Claude)"
# season_page, position, date_text, field (receipts_text | date_text | (work_index, key)), old, new, what printed
E = [
    ("1893-94_pair014", 30, "29 Среда.", (0, "genre"), "феерія", "феерія.", "stop printed"),
    ("1893-94_pair014", 41, "31 Пятница.", "receipts_text", "2168 р. 33 к.", "2168 р 33 к.", "no stop after р"),
    ("1893-94_pair014", 42, "31 Пятница.", (1, "work_title"), "Джамиля", "Джамилэ", "э, as on 25 and 6 Mar"),
    ("1893-94_pair014", 60, "2 Воскрес.", "receipts_text", "2789 р. — к.", "2789 р.", "no dash, no к."),
    ("1893-94_pair014", 60, "2 Воскрес.", (0, "work_title"), "Конекъ-горбунокъ", "Конскъ-горбунокъ", "с for е, no bar (misprint kept)"),
    ("1895-96_pair006", 71, "9 Понед.", (1, "work_title"), "Тотъ свѣтъ", "На тотъ свѣтъ", "«На» printed, well inside the cell"),
    ("1897-98_pair010", 1, "1 Понед.", (1, "genre"), "фарсъ", "фарсъ.", "stop printed"),
    ("1898-99_p008", 37, "1 Воскрес.", (1, "work_title"), "Накапунѣ золотой свадьбы", "Наканунѣ золотой свадьбы", "н, bar at mid-height"),
    ("1898-99_p019", 30, "28 Понед.", (0, "genre"), "пьеса", "пьеса.", "stop printed"),
    ("1898-99_p019", 31, "28 Понед.", (1, "work_title"), "Если женщина рѣшила, такъ поставить на своемъ!", "Если женщина рѣшила, такъ поставитъ на своемъ!", "«поста-|витъ», ъ"),
    ("1898-99_p019", 33, "28 Понед.", (0, "genre"), "др. сказка", "др. сказка.", "stop printed"),
    ("1898-99_p019", 42, "30 Среда.", (0, "genre"), "др. сказка", "др. сказка.", "stop printed"),
    ("1899-00_p037", 20, "29 Суббота", "date_text", "29 Суббота", "29 Суббота.", "one shared date cell «2Э Суббота.», stop printed; broken 9 read as 9"),
    ("1899-00_p037", 33, "29 Суббота", "date_text", "29 Суббота", "29 Суббота.", "one shared date cell «2Э Суббота.», stop printed; broken 9 read as 9"),
    ("1900-01_p008", 32, "29 Воскрес.", (0, "genre"), "drame", "drame.", "stop printed"),
    ("1900-01_p024", 19, "28 Воскрес.", "receipts_text", "887 р. 52 к", "887 р. 52 к.", "stop printed"),
    ("1900-01_p024", 20, "28 Воскрес.", (0, "genre"), "пьеса", "пьеса.", "stop printed"),
    ("1900-01_p024", 20, "28 Воскрес.", "receipts_text", "1647 р. 15 к", "1647 р. 15 к.", "stop printed"),
    ("1900-01_p027", 31, "7 Среда.", (0, "genre"), "весенняя сказка", "весенняя сказка.", "stop printed"),
    ("1901-02_p019", 27, "29 Суббота.", (0, "genre"), "фантаст. сказка", "фантаст. сказка.", "stop printed"),
    ("1901-02_p019", 39, "28 Пятница", "receipts_text", "1394 р. 70 к.", "1394 р  70 к.", "no stop after р (8x, contrast), wide space"),
    ("1901-02_p020", 16, "30 Воскрес.", (0, "genre"), "эпизодъ", "эпизодъ.", "stop printed"),
]

def load(sp):
    p = RAW / f"repertoire_{sp}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")

pages, n, already = {}, 0, 0
for sp, i, dt, fld, old, new, printed in E:
    if sp not in pages: pages[sp] = load(sp)
    s = pages[sp][1]["sessions"][i - 1]
    assert s["date_text"] in (dt, new if fld == "date_text" else dt), (sp, i, s["date_text"])
    obj, key = (s, fld) if isinstance(fld, str) else (s["works"][fld[0]], fld[1])
    if obj.get(key) == new: already += 1; print("already", sp, i, key); continue
    assert obj.get(key) == old, (sp, i, key, obj.get(key))
    obj[key] = new
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + f"{TAG}: {key} «{old}» -> «{new}» ({printed})"
    n += 1; print(sp, i, dt, key, f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
