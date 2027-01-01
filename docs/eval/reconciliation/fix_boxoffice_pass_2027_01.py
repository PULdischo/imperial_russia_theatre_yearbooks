"""Box-office pass (started 2027-01-01, after the full re-read audit): receipts cells changed on RG's ruling.

Each row: the cell, the value stored now, the value RG chose, and the evidence. Idempotent (a cell already at the new
value is counted as "already"). Ledger rows: docs/eval/reconciliation/outcome_ledger.csv.

- 1896-97 Большой 26 Nov 1896 («О время!» + «Ѳедулъ съ дѣтьми», repertoire_1896-97_pair010 s36): the middle digit is
  broken type (a top bowl and a thin stroke down the right, no lower bowl). The re-read audit (2026-12-29) read it as a
  broken 9 and stored 894; before that the database had 884. The season totals (Moscow «Смѣшанныхъ (опера и драма)»,
  2 events, 3,527 р. 98 к.) less the only other such event, Большой 24 Nov «2643 р. 52 к.», give 884.46 exactly.
  RG 2027-01-01: "Store 884". Evidence: docs/eval/full_reread_audit_2026-12-24/evidence_boxoffice_1896-97_894.png.

uv run python docs/eval/reconciliation/fix_boxoffice_pass_2027_01.py [--raw-dir DIR] [--write]
"""
import json, sys
from pathlib import Path
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else \
    Path(__file__).resolve().parents[3] / "outputs/full_run/raw"

FIXES = [  # (page_id, 1-based session index, date_text, theater prefix, titles, field, stored, new, note)
    ("repertoire_1896-97_pair010", 36, "26 Вторникъ.", "Большой", ["О время!", "Ѳедулъ съ дѣтьми"], "receipts_text",
     "894 р. 46 к.", "884 р. 46 к.",
     "box-office pass, RG 2027-01-01: receipts «894 р. 46 к.» -> «884 р. 46 к.»; middle digit broken (top bowl, no lower "
     "bowl), read 9 by the re-read audit; the printed «Смѣшанныхъ (опера и драма)» total (2 events, 3,527 р. 98 к.) "
     "less 24 Nov «2643 р. 52 к.» gives 884.46"),
]


def load(p):
    t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


pages, n, already = {}, 0, 0
for pid, i, date_text, th, titles, field, old, new, why in FIXES:
    p = RAW / f"{pid}.raw.json"
    if p not in pages: pages[p] = load(p)
    S = pages[p][0]["sessions"][i - 1]
    assert S["date_text"] == date_text and S["theater"].startswith(th), (pid, i, S["date_text"], S["theater"])
    assert [w["work_title"] for w in S["works"]] == titles, (pid, i, S["works"])
    if S.get(field) == new and why in (S.get("_fix_note") or ""): already += 1; print("already", pid, i); continue
    assert S.get(field) == old, (pid, i, field, S.get(field))
    S[field] = new
    S["_fix_note"] = (S["_fix_note"] + "; " if S.get("_fix_note") else "") + why
    n += 1; print(pid, i, date_text, S["theater"], field, f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, (d, fmt) in pages.items():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
