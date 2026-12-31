"""Follow-up to apply_repertoire_1895-96.py: two act lines left in the note (findings.md, "Repertoire 1907-08", prefix sweep).

The prefix sweep built during the 1907-08 audit (outputs/full_reread_audit_2026-12-24/tools/prefix0708.py) found two
promoted 1895-96 cells where the printed act line stands on its own line above the title and was stored only in the note:
  Маріинскій 25 Jan 1896 (pair016 s6):  «1-е, 2-е, 3-е и 4-е д. оп.» / «Гугеноты.»
  Маріинскій 31 Jan 1896 (pair016 s47): «1-е, 2-е, 3-е и 4-е д. оп.» / «Вражья сила.»
Checked by Claude on the scan (crops repertoire/check/crops/1907-08_zoom/prefix_1895-96_pair016.jpg). The database had the
bare title with genre «оп.» and the act line in the note, i.e. a whole performance. Stored now as printed in one title,
genre None, note emptied -- the form already used for the nine other «1-е, 2-е, 3-е и 4-е д. ...» cells (1894-95..1896-97,
among them 6 Sep 1895 in this season), which the research layer files as excerpts of their operas. Final stop held
(deferred final-stop question), as in those cells. RG 2026-12-31: "okay, confirming that we treat these as excerpts of a
larger work".

uv run python docs/eval/full_reread_audit_2026-12-24/apply_scope_line_followup_1895-96_pair016.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-31 (prefix sweep follow-up, scan zoom; RG: excerpts)"
f = RAW / "repertoire_1895-96_pair016.raw.json"
t = f.read_text(encoding="utf-8"); d = json.loads(t)
fmt = next(((i, e, r) for i in (2, 4, 1, None) for e in (False, True) for r in ("", "\n")
            if json.dumps(d, indent=i, ensure_ascii=e) + r == t), None)
assert fmt, f"format not recognised: {f}"
ACT = "1-е, 2-е, 3-е и 4-е д. оп."
EDITS = [(6, "25 Четвергъ.", "2935 р. 20 к.", "Гугеноты"), (47, "31 Среда.", "2894 р. 82 к.", "Вражья сила")]
n = already = 0
for idx, date, rec, title in EDITS:
    s = d["sessions"][idx - 1]
    assert s["theater"] == "Маріинскій." and s["date_text"] == date and s["receipts_text"] == rec, s
    new = f"{ACT} {title}"
    if [(w["work_title"], w["genre"]) for w in s["works"]] == [(new, None)] and not s.get("annotation"):
        already += 1; continue
    assert [(w["work_title"], w["genre"]) for w in s["works"]] == [(title, "оп.")], s["works"]
    assert s.get("annotation") == ACT, s.get("annotation")
    w = s["works"][0]
    w["work_title"], w["genre"] = new, None
    w["_fix_note"] = f"{TAG}: act line printed above the title, stored only in the note; joined in printed order"
    s["annotation"] = None
    n += 1
print(n, "edited,", already, "already;", "WROTE" if "--write" in sys.argv and n else "DRY RUN", f)
if "--write" in sys.argv and n:
    f.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
