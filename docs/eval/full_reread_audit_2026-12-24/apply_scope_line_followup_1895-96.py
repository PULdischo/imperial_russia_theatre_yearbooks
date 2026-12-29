"""Follow-up to apply_repertoire_1895-96.py: one scope line split over two items (findings.md, "Repertoire 1896-97").

RG 2026-12-29 ("Yes, with 1896-97"): of the three scope lines in audited seasons with no excerpt link, the two Михайловскій
«Русалка» drama acts (1890-91, 1893-94) stay unlinked by RG's 2026-09-26 ruling; this third one, Александринскій
«26 Пятн.» Apr 1896 (pair024 s24), was split by the reader. Checked by Claude on the scan: the cell prints
«1-е, 2-е, 4-е и 5-е д, ком.» / «Послѣдняя жертва,» / «Я большая, сц.» / «1021 р. 51 к.» -- the first two lines are one
scope line (acts of Ostrovsky's comedy). Stored as printed in one title, genre None (scope-line convention), linked to
«Послѣдняя жертва», ком. in work_excerpt_links.csv. «Я большая, сц.» unchanged.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_scope_line_followup_1895-96.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (scope-line follow-up, scan zoom)"
f = RAW / "repertoire_1895-96_pair024.raw.json"
t = f.read_text(encoding="utf-8"); d = json.loads(t)
fmt = next(((i, e, r) for i in (2, 4, 1, None) for e in (False, True) for r in ("", "\n")
            if json.dumps(d, indent=i, ensure_ascii=e) + r == t), None)
assert fmt, f"format not recognised: {f}"
s = d["sessions"][23]
assert s["date_text"] == "26 Пятн." and s["theater"] == "Александринскій." and s["receipts_text"] == "1021 р. 51 к.", s
NEW = "1-е, 2-е, 4-е и 5-е д, ком. Послѣдняя жертва,"
W = s["works"]
if [w["work_title"] for w in W] == [NEW, "Я большая"]:
    print("already applied"); sys.exit(0)
assert [(w["work_title"], w["genre"]) for w in W] == [("1-е, 2-е, 4-е и 5-е д", "ком."), ("Послѣдняя жертва,", None), ("Я большая", "сц.")], W
W[0]["work_title"], W[0]["genre"] = NEW, None
W[0]["_fix_note"] = f"{TAG}: one printed scope line, split over two items by the reader; merged"
del W[1]
print("edited 1 session (pair024 s24)")
if "--write" in sys.argv:
    f.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
    print("written")
