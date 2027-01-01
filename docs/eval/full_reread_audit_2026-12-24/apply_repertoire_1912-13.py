"""Full re-read audit, Repertoire 1912-13: no-ruling edits (findings.md, "Repertoire 1912-13").

Two blind readers on all 60 table pages (p001-p060 = printed pp. 2-61; hand-held photographs of the UMich loan copy,
about 2,400-2,600 px wide, extracted from the PDF; PDF page 0 is the section title page). Both readers paired with all
1,776 database cells (no presence rows). The readers and the database disagree on 217 cells; every one was checked on the
scan by five checkers (outputs/full_reread_audit_2026-12-24/repertoire/check/checked_1213.csv) and the doubtful cells and
every raised point zoomed again by Claude. The scope-prefix sweep found only the numbered bills below.
Every edit follows a standing ruling: genres, act lines and titles as the ink shows them (raised points «·», a comma for
a stop, guillemets); numbered bills (RG, 1909-10 ruling, "any later season"): titles without the numerals, the numbered bill
verbatim in the note, one item per line after the banner; «траги-ком.» with the line-end hyphen (RG 2026-11-12, p018);
wrong sorts kept as printed («сп.» for оп.: an unknown genre fold, so the cell stays on «Князь Игорь» by title; not added to
_GENRE_SYNONYM_GROUPS, where 1899-00's «Не отъ міра сего, сп.» (for сц.) would turn opera).
Kept as stored: apostrophe glyphs (cosmetic); title/genre separators not representable («Отъ ней всѣ качества. ком.» 24 Sep,
«Le million. pièce.» 30 Sep, «Une femme passa... com.» 6 Oct and «passa.... com.» 9 Oct, «Messieurs les Ronds-de-Cuir.
pièce.» 7 Feb); points only slightly above the baseline (a quarter of x-height: 29 Sep, 30 Sep, 11-12 Mar, 29-30 Mar) read
as stops; the 20 Feb banner not repeated on the dark Новый cell (RG 2026-11-26); concert cells stay works (RG 2026-11-26).
Михайловскій 11 Jan 1913 receipts «582 р. 90 к.» -> «578 р. 90 к.» (RG 2027-01-01): the print shows a clear «5», «7» and a faint
third digit; RG's 2026-11-26 ruling (third digit 8) was stored as 582 by mistake (evidence_rep_1912-13_11jan_receipts.png).
"""

import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-31 (two blind readers + scan zoom)"
P = "repertoire_1912-13_"

DATES = []
OV = 'Увертюра «Двѣнадцатый годъ», П. И. Чайковскаго.'
TO = 'Торжественная увертюра 1812 года.'
WORKS = [
    ('p001', 2, OV, 'work_title', OV, 'Увертюра «Двѣнадцатый годъ», П. И. Чайковскаго·'),
    ('p002', 1, TO, 'work_title', TO, '«Торжественная увертюра 1812 года».'),
    ('p002', 1, 'Двѣнадцатый годъ', 'work_title', 'Двѣнадцатый годъ', '«Двѣнадцатый годъ»'),
    ('p002', 4, TO, 'work_title', TO, '«Торжественная увертюра 1812 года».'),
    ('p002', 4, 'Двѣнадцатый годъ', 'work_title', 'Двѣнадцатый годъ', '«Двѣнадцатый годъ»'),
    ('p002', 7, TO, 'work_title', TO, '«Торжественная увертюра 1812 года».'),
    ('p002', 7, 'Двѣнадцатый годъ', 'work_title', 'Двѣнадцатый годъ', '«Двѣнадцатый годъ»'),
    ('p004', 8, 'Двѣнадцатый годъ', 'genre', 'истор. хроника.', 'истор· хроника·'),
    ('p007', 2, 'Шопеніана', 'genre', 'сюита.', 'сюита·'),
    ('p007', 10, 'Ames sauvages', 'genre', 'pièce.', 'pièce·'),
    ('p015', 14, 'Романъ тети Ани', 'genre', 'пьеса.', 'пьеса,'),
    ('p022', 15, 'Обширная страна', 'genre', 'трагиком.', 'траги-ком.'),
    ('p030', 14, 'Обширная страна', 'genre', 'трагиком.', 'траги-ком.'),
    ('p029', 7, 'Князь Игорь', 'genre', 'оп.', 'сп.'),
    ('p041', 12, '10 картинъ изъ драм. хроники Двѣнадцатый годъ.', 'work_title', '10 картинъ изъ драм. хроники Двѣнадцатый годъ.', '10 картинъ изъ драм. хроники Двѣнадцатый годъ·'),
    ('p049', 2, 'Les préludes', 'genre', 'симф. поэма.', 'симф· поэма.'),
    ('p053', 7, 'Козьма Захарьичъ Мининъ Сухорукъ', 'genre', 'драмат. хроника.', 'драмат· хроника.'),
    ('p054', 12, '1-я сц. 2-го д. изъ драмат. хроники «Козьма Захарьичъ Мининъ-Сухорукъ».', 'work_title', '1-я сц. 2-го д. изъ драмат. хроники «Козьма Захарьичъ Мининъ-Сухорукъ».', '1-я сц. 2-го д. изъ драмат· хроники «Козьма Захарьичъ Мининъ-Сухорукъ».'),
    ('p055', 25, 'Перъ Гюитъ', 'genre', 'отрывки изъ драматич. поэмы.', 'отрывки изъ драматич· поэмы.'),
    ('p055', 17, 'Не такъ живи, какъ хочется', 'genre', 'народн. драма.', 'народн· драма.'),
]
B1 = 'Юбилейный спектакль въ память столѣтія Отечественной войны.'
B2 = 'Безплатный спектакль для воспитанниковъ и воспитанницъ столичныхъ учебныхъ заведеній.'
B3 = 'По случаю столѣтняго юбилея Отечественной войны.'
CELL = [
    ('p001', 2, 'annotation', B1, B1 + '\nI. Увертюра «Двѣнадцатый годъ», П. И. Чайковскаго·\nII. 10 картинъ изъ драматической хроники «Двѣнадцатый годъ», А. И. Бахметьева.'),
    ('p001', 5, 'annotation', B2, B2 + '\nI. Увертюра «Двѣнадцатый годъ».\nII. 10 картинъ изъ драматической хроники «Двѣнадцатый годъ».'),
    ('p002', 1, 'annotation', B3, B3 + '\nI. «Торжественная увертюра 1812 года».\nII. «Двѣнадцатый годъ», историч. хроника.\nIII. Апоѳеозъ.'),
    ('p044', 14, 'annotation', None, 'I. Келья въ Чудовомъ монастырѣ, по траг. А. С. Пушкина: «Борисъ Годуновъ».\nII. Грановитая палата изъ драмат. хроники А. Н. Островскаго «Дмитрій Самозванецъ и Василій Шуйскій».\nIII. 1-я сцена 2-го д. изъ драмат. хроники А. Н. Островскаго. «Козьма Захарьичъ Мининъ Сухорукъ», 1613 годъ. Избраніе на царство Царя Михаила Ѳеодоровича Романова, сказаніе въ лицахъ.'),
    ('p050', 9, 'annotation', None, 'I. Келья въ Чудовомъ монастырѣ изъ траг. А. С. Пушкина «Борисъ Годуновъ».\nII. Грановитая палата изъ драмат. хроники А. Н. Островскаго «Дмитрій Самозванецъ и Василій Шуйскій».\nIII. 1-ая сцена 2-го д. изъ драмат. хроники А. Н. Островскаго «Козьма Захарьичъ Мининъ Сухорукъ».\nIV. 1613 г. —избраніе на царство Царя Михаила Ѳеодоровича Романова, сказаніе въ лицахъ.'),
    ('p029', 29, 'receipts_text', '582 р. 90 к.', '578 р. 90 к.'),
    ('p054', 12, 'annotation', None, '1) Келья въ Чудовомъ монастырѣ изъ траг. «Борисъ Годуновъ».\n2) Грановитая палата изъ драмат. хроники «Дмитрій Самозванецъ и Василій Шуйскій\n3) 1-я сц. 2-го д. изъ драмат· хроники «Козьма Захарьичъ Мининъ-Сухорукъ».\n4) 1613 годъ—«Избраніе на царство царя Михаила Ѳеодоровича Романова», сказаніе въ лицахъ.'),
]
SPLIT = []
APPEND = []
DASH = []
SWAP = []
REMOVE = []
INSERT = []
THEATER = []
NB = 'RG (1909-10 ruling, applied to later seasons): printed items numbered I., II. ... / 1), 2) ...; titles stored without the numbers, the numbered bill kept verbatim in the note ("drop the numbers but store them in the notes")'
RG_NOTES = [('p001', 2, NB), ('p001', 5, NB), ('p002', 1, NB), ('p044', 14, NB + '; item III printed as one item (RG 2026-11-26)'), ('p050', 9, NB), ('p054', 12, NB),
            ('p029', 7, 'genre printed «сп.»: a whole с of the same shape as the с of «Пснед.» on this page, a wrong sort not a broken о (zoomed by Claude 2026-12-31); stays on «Князь Игорь» by title'),
            ('p029', 29, 'receipts printed «57?» with a faint third digit, RG 2026-11-26 ruled it 8 (stored 582 by mistake); «578 р. 90 к.» RG 2027-01-01')]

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
