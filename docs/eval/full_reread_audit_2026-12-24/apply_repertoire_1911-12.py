"""Full re-read audit, Repertoire 1911-12: no-ruling edits (findings.md, "Repertoire 1911-12").

Two blind readers on all 54 table pages (p001-p054 = printed pp. 2-55; embedded scan images about 2,150-2,660 px wide,
extracted from the PDF; PDF page 0 is the section title page). The readers and the database disagree on 130 cells; every
one was checked on the scan by four checkers (outputs/full_reread_audit_2026-12-24/repertoire/check/checked_1112.csv)
and the receipts, raised points and low/medium-confidence cells zoomed again by Claude. The presence-row sweep and the
scope-prefix sweep found nothing (every database cell paired; act lines already whole in the titles).
Every edit follows a standing ruling: receipts, dates and genres as the ink shows them (raised points «·», a colon, a
hyphen, a comma); act (scope) lines stay in the title, as printed; misprints kept verbatim and joined by
work_title_aliases.csv («Герцогиня Паддуанскяя», RG 2026-11-12, had no alias row).
Kept as stored: apostrophe glyphs (cosmetic); «Грова» stored «Гроза» (RG 2026-11-12); spaced banner hyphens; title/genre
separators not representable («Das Familienkind. Schwank.», «Die fünf Frankfurter Lustsp.», «Lottchens Geburtstag
Lustsp.», «Провинціалка. ком.», «Обрэ; ком.», «Панъ сотникъ. оп.»); «1066 р. 20 к.» (20 Nov, only a faint stroke after
р), «1899 р 17 к.» (24 Jan, only a speck), «1262 р. 57 к.» (13 Feb, the point stands as high as ordinary «р.» stops).
"""

import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-31 (two blind readers + scan zoom)"
P = "repertoire_1911-12_"

DATES = []
WORKS = [
    ('p026', 8, 'Травіата', 'genre', 'оп.', 'оп·'),
    ('p046', 12, '5-ая сц. 1 ч. драматич. хроники. Дмитрій Самозванецъ и Василій Шуйскій.', 'work_title', '5-ая сц. 1 ч. драматич. хроники. Дмитрій Самозванецъ и Василій Шуйскій.', '5-ая сц. 1 ч. драматич· хроники. Дмитрій Самозванецъ и Василій Шуйскій.'),
    ('p049', 28, '3-е д. ком. Мѣсяцъ въ деревнѣ.', 'work_title', '3-е д. ком. Мѣсяцъ въ деревнѣ.', '3-е д· ком. Мѣсяцъ въ деревнѣ.'),
    ('p051', 4, '3-я карт. 1-го д. балета Лебединое озеро.', 'work_title', '3-я карт. 1-го д. балета Лебединое озеро.', '3-я карт· 1-го д. балета Лебединое озеро.'),
    ('p051', 20, 'Вишневый садъ', 'genre', 'пьеса.', 'пьеса·'),
]
CELL = [
    ('p003', 22, 'receipts_text', '1146 р. 01 к.', '1146 р: 01 к.'),
    ('p023', 21, 'receipts_text', '1831 р. 12 к.', '1831 р. 12 к-'),
    ('p027', 20, 'receipts_text', '1640 р. 30 к.', '1640 р. 30 к,'),
    ('p032', 22, 'receipts_text', '1571 р. 50 к.', '1571 р· 50 к.'),
    ('p036', 14, 'receipts_text', '1563 р. 85 к.', '1563 р· 85 к.'),
    ('p041', 15, 'receipts_text', '1838 р. 11 к.', '1838 р· 11 к.'),
    ('p041', 22, 'receipts_text', '1313 р. 68 к.', '1313 р. 68 к·'),
    ('p042', 15, 'receipts_text', '1407 р. 58 к.', '1407 р. 58 к·'),
    ('p042', 16, 'receipts_text', '1174 р. 82 к.', '1174 р· 82 к.'),
    ('p043', 2, 'receipts_text', '3592 р. 50 к.', '3592 р. 50 к·'),
    ('p051', 1, 'receipts_text', '4719 р. — к.', '4719 р. — к·'),
    ('p032', 5, 'date_text', '21 Суббота.', '21 Суббота·'),
    ('p032', 16, 'date_text', '21 Суббота.', '21 Суббота·'),
    ('p032', 27, 'date_text', '21 Суббота.', '21 Суббота·'),
    ('p054', 5, 'date_text', '5 Суббота.', '5 Суббота·'),
    ('p054', 15, 'date_text', '5 Суббота.', '5 Суббота·'),
    ('p054', 25, 'date_text', '5 Суббота.', '5 Суббота·'),
]
SPLIT = []
APPEND = []
DASH = []
SWAP = []
REMOVE = []
INSERT = []
THEATER = []
RG_NOTES = []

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
def note(s, what):
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + f"{TAG}: {what} (as printed)"

for pg, idx, old, new in DATES:
    S = sess(pg)
    assert [i for i, s in enumerate(S, 1) if s.get("date_text") == old] in (idx, []), (pg, old)
    for i in idx:
        s = S[i - 1]
        if s["date_text"] == new: already += 1; continue
        assert s["date_text"] == old, (pg, i, s["date_text"])
        s["date_text"] = new; note(s, f"date «{old}» -> «{new}»"); n += 1
    print(pg, idx, f"«{old}» -> «{new}»")

for pg, i, title, field, old, new in WORKS:
    s = sess(pg)[i - 1]
    cur_title = new if field == "work_title" else title
    if len([w for w in s["works"] if w["work_title"] == cur_title and w.get(field) == new]) == 1:
        already += 1; print("already", pg, i, field, new); continue
    hits = [w for w in s["works"] if w["work_title"] == title and w.get(field) == old]
    assert len(hits) == 1, (pg, i, title, [(w["work_title"], w.get("genre")) for w in s["works"]])
    hits[0][field] = new
    what = "title" if field == "work_title" else f"genre of «{title}»"
    note(s, f"{what} «{old}» -> «{new}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], what, f"«{old}» -> «{new}»")

for pg, i, old, old_genre, new_title, new_genre in SPLIT:
    s = sess(pg)[i - 1]
    if [w for w in s["works"] if w["work_title"] == new_title and w.get("genre") == new_genre]:
        already += 1; print("already split", pg, i); continue
    hits = [w for w in s["works"] if w["work_title"] == old and w.get("genre") == old_genre]
    assert len(hits) == 1, (pg, i, old, [(w["work_title"], w.get("genre")) for w in s["works"]])
    hits[0]["work_title"], hits[0]["genre"] = new_title, new_genre
    note(s, f"«{old}» split into title «{new_title}» and genre «{new_genre}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], "split", new_title, "|", new_genre)

for pg, i, title in REMOVE:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if title not in titles: already += 1; print("already", pg, i, "remove", title); continue
    assert titles[-1] == title and titles.count(title) == 1, (pg, i, titles)
    s["works"].pop(); note(s, f"line «{title}» merged into the item above it"); n += 1
    print(pg, i, s["date_text"], s["theater"], "merged", title)

for pg, i, before, work in APPEND:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if titles == before + [work["work_title"]]: already += 1; print("already", pg, i, "append"); continue
    assert titles == before, (pg, i, titles)
    s["works"].append(dict(work))
    note(s, f"added missing work «{work['work_title']}{', ' + work['genre'] if work['genre'] else ''}» (appended)"); n += 1
    print(pg, i, s["date_text"], s["theater"], "added", work["work_title"])

for pg, i, at, after, work in INSERT:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if titles == after[:at] + [work["work_title"]] + after[at:]: already += 1; print("already", pg, i, "insert"); continue
    assert titles == after, (pg, i, titles)
    s["works"].insert(at, dict(work))
    note(s, f"added missing work «{work['work_title']}{', ' + work['genre'] if work['genre'] else ''}» (printed position {at + 1})"); n += 1
    print(pg, i, s["date_text"], s["theater"], "inserted", work["work_title"], "at", at + 1)

for pg, i, field, old, new in CELL:
    s = sess(pg)[i - 1]
    if s.get(field) == new: already += 1; print("already", pg, i, field); continue
    assert s.get(field) == old, (pg, i, field, s.get(field))
    s[field] = new; note(s, f"{field} «{old}» -> «{new}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], field, f"«{old}» -> «{new}»")

for pg, i, text in RG_NOTES:
    s = sess(pg)[i - 1]
    if text in (s.get("_fix_note") or ""): already += 1; print("already", pg, i, "RG note"); continue
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + text; n += 1
    print(pg, i, s["date_text"], s["theater"], "RG note:", text)

for pg, old, new in THEATER:
    for s in sess(pg):
        if s["theater"] == old: s["theater"] = new; note(s, f"theatre «{old}» -> «{new}»"); n += 1
    print(pg, "theatre", old, "->", new)

for pg, a, b, a_titles, b_titles in SWAP:
    S = sess(pg); x, y = S[a - 1], S[b - 1]
    if [w["work_title"] for w in x["works"]] == b_titles and [w["work_title"] for w in y["works"]] == a_titles:
        already += 1; print("already swapped", pg, a, b); continue
    assert [w["work_title"] for w in x["works"]] == a_titles and [w["work_title"] for w in y["works"]] == b_titles, (pg, a, b)
    assert x["session"] == "morning" and y["session"] == "evening" and x["date_text"] == y["date_text"]
    for k in ("works", "receipts_text"): x[k], y[k] = y[k], x[k]
    note(x, "bill and receipts swapped with the evening cell"); note(y, "bill and receipts swapped with the morning cell"); n += 2
    print(pg, a, b, x["date_text"], x["theater"], "morning/evening swapped")

for pg, th, dt, ses in DASH:
    S = sess(pg)
    row = [s for s in S if s["date_text"] == dt]
    have = [s for s in row if s["theater"] == th and s["session"] == ses]
    if have:
        assert len(have) == 1 and have[0]["is_dark"] and not have[0]["works"], (pg, th, dt)
        already += 1; print("already", pg, th, dt, ses); continue
    assert row and not [s for s in row if s["theater"] == th and s["session"] in (ses, "unspecified")], (pg, th, dt)
    S.append({"date_text": dt, "month_text": row[0]["month_text"], "year_text": row[0]["year_text"], "session": ses, "theater": th,
              "is_dark": True, "receipts_text": None, "annotation": None, "works": [],
              "_source": f"{TAG}: printed dash cell the stored page lacked (appended at the end; ids unchanged)",
              "_fix_note": f"{TAG}; RG 2026-12-29: closed sessions recorded verbatim"})
    n += 1; print(pg, dt, th, ses, "dash cell appended as position", len(S))

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
