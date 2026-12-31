"""Follow-up to apply_repertoire_1897-98.py: two German charity bills stored only in the note (findings.md, "Repertoire 1907-08").

The prefix sweep built during the 1907-08 audit (outputs/full_reread_audit_2026-12-24/tools/prefix0708.py) found two promoted
1897-98 cells whose bill lines were all in the note, so the events had no works:
  Маріинскій 15 Mar 1898 (pair022 s6): banner «Vorstellung zum Besten der Kaiserlichen Patriotischen Frauen-Gesellschaft.»,
    then «2-ter Akt aus der Op. Tannhäuser.» / «3-ter Akt aus der Oper Siegfried.» / «Concert-Abtheilung.»
  Маріинскій 22 Mar 1898 morning (pair022 s19): banner «Vorstellung zu wohlthätigen Zwecken.», then «2-ter Akt (1-es Bild)
    aus der Oper Fidelio.» / «Vorspiel und Charfreitagszau-|ber aus der Oper Parsifal.» / «Scenen aus der Op. Die lustigen
    Weiber von Windsor.» / «Concert-Abtheilung.»
Checked by Claude on the scan (crops repertoire/check/crops/1907-08_zoom/bill_1897-98_pair022.jpg; the 1897-98 checker
had A's reading). Banner stays in the note; each bill line becomes a work, genre None, printed stop kept as in the German
act lines already stored on this page («3-ter Akt aus der Oper Die Walküre.»), line-break hyphen joined
(«Charfreitagszauber»). «3·ter»: the hyphen is a short faint dash at mid-height (zoom 15_маріинск_works_3ter_zoom.jpg), a
broken sort read as the hyphen (RG 2026-12-24). The research layer files «… aus der Oper/Op. …» as opera excerpts and
«Concert-Abtheilung» joins CONCERT_SECTION_TITLES. No receipts printed in either cell. RG 2026-12-31: "Yes, apply 1897-98".

uv run python docs/eval/full_reread_audit_2026-12-24/apply_bill_lines_followup_1897-98_pair022.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-31 (prefix sweep follow-up, scan zoom; RG: apply 1897-98)"
f = RAW / "repertoire_1897-98_pair022.raw.json"
t = f.read_text(encoding="utf-8"); d = json.loads(t)
fmt = next(((i, e, r) for i in (2, 4, 1, None) for e in (False, True) for r in ("", "\n")
            if json.dumps(d, indent=i, ensure_ascii=e) + r == t), None)
assert fmt, f"format not recognised: {f}"
EDITS = [
    (6, "15 Воскресенье.", "Vorstellung zum Besten der Kaiserlichen Patriotischen Frauen-Gesellschaft.",
     ["2-ter Akt aus der Op. Tannhäuser.", "3-ter Akt aus der Oper Siegfried.", "Concert-Abtheilung."]),
    (19, "22 Воскресенье.", "Vorstellung zu wohlthätigen Zwecken.",
     ["2-ter Akt (1-es Bild) aus der Oper Fidelio.", "Vorspiel und Charfreitagszauber aus der Oper Parsifal.",
      "Scenen aus der Op. Die lustigen Weiber von Windsor.", "Concert-Abtheilung."]),
]
n = already = 0
for idx, date, banner, lines in EDITS:
    s = d["sessions"][idx - 1]
    assert s["theater"] == "Маріинскій." and s["date_text"] == date and s["receipts_text"] is None, s
    if [w["work_title"] for w in s["works"]] == lines and s["annotation"] == banner:
        already += 1; continue
    assert s["works"] == [], s["works"]
    assert s["annotation"] == banner + "\n" + "\n".join(lines), repr(s["annotation"])
    s["works"] = [{"work_title": l, "genre": None,
                   "_fix_note": f"{TAG}: bill line stored only in the note; moved to works as printed"} for l in lines]
    s["annotation"] = banner
    n += 1
print(n, "edited,", already, "already;", "WROTE" if "--write" in sys.argv and n else "DRY RUN", f)
if "--write" in sys.argv and n:
    f.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
