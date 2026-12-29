"""Full re-read audit, Repertoire 1891-92: RG's rulings on the open items (findings.md, "Repertoire 1891-92").

1. RG 2026-12-25: 19 Apr 1892 Михайловскій stores «Les Ou riers» with the gap, as printed (a blank where the v should be;
   the work is kept through work_title_aliases.csv).
2. RG 2026-12-25: the pupils' band printed once above the 13 Feb 1892 утро row goes on the five 13 Feb утро cells only
   (its reach is inferred: one free Масленица morning per theatre per season in the other seasons' bands). Text as
   printed, with its hyphen.
3. RG 2026-12-29: "I want to record closed sessions verbatim. Store them as closed evenings." The four printed dash
   halves of split cells (28 Dec 1891 Маріинскій, Большой, Малый; 4 Jan 1892 Большой; morning bill above, dash below)
   become closed evening sessions. They are appended at the END of their page's sessions, so no event id shifts.
   (This reverses Claude's own unasked note in known_issues #151 follow-up 20, "dash halves are not added".)
4. Not in raw: «Не все коту масляница» joins «масленица» through work_title_aliases.csv (same play; one canonical work).

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1891-92_rulings.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
P = "repertoire_1891-92_"
BAND = "Безплатные-утренніе спектакли для воспитанниковъ учебныхъ заведеній."
TAG = "full re-read audit (two blind readers + scan zoom)"

TITLES = [("pair022", 78, "Les Ouvriers", "Les Ou riers", "RG 2026-12-25")]
BANDS = [("pair018", i, "13 Четвергъ.", th) for i, th in
         [(18, "Маріинскій."), (20, "Александринскій."), (22, "Михайловскій."), (24, "Большой."), (26, "Малый.")]]
# page, date_text, theater, position of the morning session of that cell (must be its only session that day)
CLOSED = [("pair012", "28 Суббота.", "Маріинскій.", 92), ("pair012", "28 Суббота.", "Большой.", 98),
          ("pair012", "28 Суббота.", "Малый.", 105), ("pair014", "4 Суббота.", "Большой.", 39)]


def load(pg):
    p = RAW / f"{P}{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    raise SystemExit(f"format not recognised: {p}")


pages, n, already = {}, 0, 0
def sess(pg):
    if pg not in pages: pages[pg] = load(pg)
    return pages[pg][1]["sessions"]
def note(s, what, who):
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + f"{TAG}; {who}: {what}"

for pg, i, old, new, who in TITLES:
    s = sess(pg)[i - 1]; t = [w["work_title"] for w in s["works"]]
    if new in t: already += 1; continue
    assert t.count(old) == 1, (pg, i, t)
    s["works"][t.index(old)]["work_title"] = new; note(s, f"title «{old}» -> «{new}» (as printed)", who); n += 1
    print(pg, i, s["date_text"], s["theater"], f"«{old}» -> «{new}»")

for pg, i, dt, th in BANDS:
    s = sess(pg)[i - 1]
    assert (s["date_text"], s["theater"], s["session"]) == (dt, th, "morning"), (pg, i, s["date_text"], s["theater"])
    if s.get("annotation") == BAND: already += 1; continue
    assert s.get("annotation") is None, (pg, i, s.get("annotation"))
    s["annotation"] = BAND; note(s, "pupils' band (printed once above the 13 Feb утро row) on this утро cell", "RG 2026-12-25"); n += 1
    print(pg, i, dt, th, "band")

for pg, dt, th, mpos in CLOSED:
    S = sess(pg); same = [k for k, s in enumerate(S, 1) if s["date_text"] == dt and s["theater"] == th]
    ev = [k for k in same if S[k - 1]["session"] == "evening"]
    if ev:
        assert S[ev[0] - 1]["is_dark"] and ev[0] > mpos, (pg, dt, th); already += 1; continue
    assert same == [mpos] and S[mpos - 1]["session"] == "morning" and not S[mpos - 1]["is_dark"], (pg, dt, th, same)
    new = {"date_text": dt, "month_text": None, "year_text": None, "session": "evening", "theater": th, "is_dark": True,
           "receipts_text": None, "annotation": None, "works": [],
           "_source": f"{TAG}: printed dash in the веч. half of a split cell (appended at the end; ids unchanged)"}
    note(new, "closed sessions recorded verbatim", "RG 2026-12-29"); S.append(new); n += 1
    print(pg, dt, th, "closed evening appended as position", len(S))

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
