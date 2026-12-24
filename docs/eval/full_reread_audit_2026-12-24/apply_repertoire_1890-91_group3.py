"""Full re-read audit, Repertoire 1890-91, group 3: text from the next (Малый) cell stored as the Большой cell's annotation.

On 12, 13, 14 and 16 Dec 1890 (p. 14) each Большой cell prints only its own title; the stored annotation is a garbled
copy of the Малый cell beside it, whose works are already stored correctly. Both readers left the annotation empty;
Claude zoomed each row (evidence_rep_1890-91_group3_bleed.png; finding aid, not RG's reading). The annotation is
cleared; works, row order and event ids are unchanged. Each edit asserts the stored value first.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1890-91_group3.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-24 (two blind readers + scan zoom)"
EDITS = [  # event_id, stored annotation (bleed from the Малый cell)
    ("repertoire_1890-91_pair014__s006", "Дѣвичій перепол. Семь бѣдъ одинъ"),             # 12 Dec Большой «Сатанилла»
    ("repertoire_1890-91_pair014__s010", "Вольная воля Подъ гнетомъ утр Причудницъ"),     # 13 Dec Большой «Демонъ»
    ("repertoire_1890-91_pair014__s014", "Вольная воля Подъ гнетомъ утр Причудницъ"),     # 14 Dec Большой «Іоаннъ Лейденскій»
    ("repertoire_1890-91_pair014__s022", "Цѣпи, Утро съ еюрп"),                            # 16 Dec Большой «Русланъ и Людмила»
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
for eid, old in EDITS:
    pg, s = eid.split("__"); i = int(s[1:]) - 1
    if pg not in pages:
        pages[pg] = load(pg)
    S = pages[pg][1]["sessions"][i]
    assert S["theater"] == "Большой.", (eid, S["theater"])
    if S.get("annotation") is None and old in (S.get("_fix_note") or ""):
        already += 1; print("already", eid); continue
    assert S.get("annotation") == old, (eid, S.get("annotation"))
    S["annotation"] = None
    S["_fix_note"] = (S["_fix_note"] + "; " if S.get("_fix_note") else "") + f"{TAG}: annotation «{old}» cleared (copied from the Малый cell; not printed here)"
    n += 1
    print(eid, S["date_text"], S["theater"], f"annotation «{old}» -> null")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
