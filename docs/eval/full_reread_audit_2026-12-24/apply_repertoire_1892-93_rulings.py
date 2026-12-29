"""Full re-read audit, Repertoire 1892-93: RG's rulings on the held items (findings.md, "Repertoire 1892-93").

1. RG 2026-12-29 "Complete weekday": two date rows whose weekday ends in the binding fold
   (evidence_rep_1892-93_fold_dates.png; «26 Ср…», «11 Вос…» visible) drop the month the model added and store the
   complete weekday: 26 Aug 1892 «26 Среда.» (o.s. Wednesday); 11 Apr 1893 «11 Воскрес.» (o.s. Sunday; the season's
   commonest Sunday form, 22 of 35 date rows).
2. RG 2026-12-29: 16 Mar 1893 Михайловскій «Les Amants légitimes» stays as stored (the e poorly printed); no edit here.

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1892-93_rulings.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
P = "repertoire_1892-93_"
TAG = "full re-read audit (two blind readers + scan zoom); RG 2026-12-29 ruling"

DATES = [
    ("pair002", [46, 47, 48, 49, 50], "26 Августа. Среда.", "26 Среда."),   # «26 Ср» visible, rest in the fold
    ("pair022", [11, 12, 13, 14, 15], "11 апрѣля.", "11 Воскрес."),          # «11 Вос» visible, rest in the fold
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
for pg, idx, old, new in DATES:
    if pg not in pages: pages[pg] = load(pg)
    S = pages[pg][1]["sessions"]
    assert [i for i, s in enumerate(S, 1) if s.get("date_text") == old] in (idx, []), (pg, old)
    for i in idx:
        s = S[i - 1]
        if s["date_text"] == new: already += 1; continue
        assert s["date_text"] == old, (pg, i, s["date_text"])
        s["date_text"] = new
        s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + \
            f"{TAG}: date «{old}» -> «{new}» (weekday end hidden in the fold; completed)"
        n += 1
    print(pg, idx, f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
