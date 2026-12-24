"""Full re-read audit, Repertoire 1890-91, group 2: misprints the extraction silently corrected (findings.md, "Repertoire 1890-91").

The print has a misprint the extraction corrected; RG 2026-12-24: "Keep misprints in the raw layer". Both readers (or one, noted in findings.md) read the misprint, and Claude zoomed each one on the scan
(outputs/full_reread_audit_2026-12-24/repertoire/images; finding aid, not RG's reading). Only the work_title string
changes; genre, row order and event ids are unchanged. Every edit asserts the stored value first, so a re-run
reports "already" instead of editing twice.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1890-91_group2.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-24 (two blind readers + scan zoom)"

# event_id, stored title, printed title
EDITS = [
    ("repertoire_1890-91_pair016__s052", "Ревизоръ", "Ревиаоръ"),                    # 23 Jan 1891 Алекс.
    ("repertoire_1890-91_pair008__s028", "Картинка съ натуры", "Картинка съ патуры"),  # 17 Oct 1890 Мих.
    ("repertoire_1890-91_pair012__s037", "Эсмеральда", "Эсмсральда"),                # 28 Nov 1890 Мар.
    ("repertoire_1890-91_pair018__s040", "Макбетъ", "Макбстъ"),                      # 13 Feb 1891 Малый
]
# Matching only (pipeline/entity_curation/work_title_aliases.csv, added on approval): each misprint -> its work.


def load(pg):
    p = RAW / f"{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


pages, n, already = {}, 0, 0
for eid, old, new in EDITS:
    pg, s = eid.split("__"); i = int(s[1:]) - 1
    if pg not in pages:
        pages[pg] = load(pg)
    S = pages[pg][1]["sessions"][i]
    titles = [w["work_title"] for w in S["works"]]
    if titles.count(new) == 1 and old not in titles:
        already += 1; print("already", eid, new); continue
    hits = [w for w in S["works"] if w["work_title"] == old]
    assert len(hits) == 1, (eid, titles)
    hits[0]["work_title"] = new
    S["_fix_note"] = (S["_fix_note"] + "; " if S.get("_fix_note") else "") + f"{TAG}: title «{old}» -> «{new}» (print misprint restored, RG raw-layer ruling 2026-12-24)"
    n += 1
    print(eid, S["date_text"], S["theater"], f"«{old}» -> «{new}»")

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
