"""Full re-read audit, Repertoire 1897-98: every item that needs no ruling (findings.md, "Repertoire 1897-98").

RG 2026-12-29: "then start 1897-98". Method, standing rules and conventions as in apply_repertoire_1896-97.py: two blind
readers per image, every disagreement checked on the scan (check/checked_9798.csv), misprints kept as printed (RG
2026-12-24), date cells as printed (the month only in the running head), receipts as printed («— к.», «07 к.»), printed
dash cells added at the END of the page (ids unchanged). Pages pair002-pair024 plus p012 (printed p. 26, 26 Apr-5 May
1898; the render's `pdf012_UNMAPPED.jpg`). Misprints confirmed on the scan by Claude: «Спящак красавица» (26 Dec Мар.
morning), «Африканка, эп.» (24 Apr Мар.), «2-е д. ком. Безъ вины виповатые» (5 Feb Алекс.); database misread fixed:
«Дуэтъ 4-го д. оп. Гугеноты» (1 Feb Мар.; DB «Дуэть»).

Fold rows (21 Nov, 18 Jan, 6 Feb, 21 Mar, 15 Apr, 5 May; 2 Mar in part): every stored value equals RG's Binding Fold
Log reading (docs/eval/fold_log/readings_1897-98.csv); weekdays cut by the fold stay complete (RG, 1892-93).

NOT edited here:
- Held for RG's final-stop question: stops after bare titles and scope lines («2-е д. оп. Севильскій цирюльникъ.»,
  «2-е д. оп. Риголетто.», «1-е д. оп. Невѣста-лунатикъ.», «2-е д. бал. Фіаметта.», «1-е д. бал. Дочь микадо.»,
  «...Синяя борода.», «Дуэтъ ... Гугеноты.», «...Безъ вины виповатые.», «1-е д. изъ ком. Нахлѣбникъ.» etc.).
- Concert lines stay in the note (German company 15 + 22 Mar Мар.; «Концертъ въ пользу инвалидовъ», 19 Mar Большой,
  6 + 7 Apr Мар.; «Музыкально-литературный вечеръ.», 8 + 22 Mar Большой), as stored corpus-wide.
- Punctuation the title + genre fields cannot hold: «Простушка и воспитанная вод.» (16 Nov), «Воробышекъ ом.» (18 Nov),
  «Jm weissen Rössl Lustsp.» (27 Mar), «Die Meistersinger von Nürnberg. Oper.» (11 Mar): stored with the comma.
- Apostrophe glyphs (’ v '): cosmetic, left as stored.
- Volume check: 28 Jan Малый «Бенефисъ г-жи Ермоловой 1·й.» (short hyphen or a dot).

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1897-98.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1897-98_"

DATES = [
    ('p012', [1, 2, 3, 4, 5], '26 апрѣля. Воскресенье.', '26 Воскресенье.'),
    ('p012', [6, 7, 8, 9, 10], '27 Понедѣльник.', '27 Понедѣльн.'),
    ('p012', [31, 32, 33, 34, 35], '4 Понедѣльник.', '4 Понедѣльн.'),
    ('pair002', [4, 5, 6], '17 Августа. Воскрес.', '17 Воскрес.'),
    ('pair002', [13, 14, 15], '2 Вторник', '2 Вторникъ.'),
    ('pair002', [19, 20, 21], '21 Четверг.', '21 Четвергъ.'),
    ('pair002', [40, 41], '17 Воскр.', '17 Воскрес.'),
    ('pair002', [60, 61], '31 Воскресенье.', '31 Воскрес.'),
    ('pair004', [5, 6, 7, 8, 9], '11 Четверг.', '11 Четвергъ.'),
    ('pair004', [30, 31, 32, 33, 34], '18 Четверг.', '18 Четвергъ'),
    ('pair004', [59, 60, 61, 62, 63], '23 Вторник.', '23 Вторникъ.'),
    ('pair004', [70, 72, 73], '25 Четверг.', '25 Четвергъ.'),
    ('pair006', [68, 69, 70, 71, 72], '9 Четверг.', '9 Четвергъ.'),
    ('pair008', [3, 7, 8, 9, 10, 11, 12], '2 Воскресенье', '2 Воскресенье.'),
    ('pair008', [60, 61, 62, 63, 64], '4 Вторник.', '4 Вторникъ.'),
    ('pair010', [4, 5, 55, 64, 82], '13 Четверг.', '13 Четвергъ.'),
    ('pair010', [22, 23, 60, 71, 90], '20 Четверг.', '20 Четвергъ.'),
    ('pair010', [41, 42, 43, 78, 97], '27 Четверг.', '27 Четвергъ.'),
    ('pair014', [4, 25, 26, 27, 55, 88, 97, 98, 116], '29 Понедѣльник.', '29 Понедѣльн.'),
    ('pair014', [14, 15, 49, 69, 84], '22 Понедѣльник.', '22 Понедѣльн.'),
    ('pair016', [1, 2, 3, 4, 5], '10 Суббота.', '10.Суббота'),
    ('pair016', [28, 29, 30, 31, 32], '15 Четверг.', '15 Четвергъ.'),
    ('pair018', [21, 22, 23, 24, 25], '2 Понедѣльникъ.', '2 Понедѣльн.'),
    ('pair022', [7, 8, 42, 60, 82], '16 Понедѣльникъ.', '16 Понед.'),
    ('pair022', [22, 23, 49, 67], '23 Понедѣльникъ.', '23 Понед.'),
    ('pair024', [10, 11, 12, 36, 52], '13 Понедѣльник.', '13 Понедѣльн.'),
    ('pair024', [13, 14, 15, 37, 53], '14 Вторник.', '14 Вторникъ.'),
    ('pair024', [19, 20, 21, 39, 55], '16 Четверг.', '16 Четвергъ.'),
    ('pair024', [28, 29, 30, 31, 32, 49], '9 Четверг.', '9 Четвергъ.'),
    ('pair024', [42, 58, 65, 72, 79], '19 Воскресенье.', '19 Воскрес.'),
    ('pair024', [43, 59, 66, 73, 80], '20 Понедѣльник.', '20 Понед.'),
    ('pair024', [44, 60, 67, 74, 81], '21 Вторник.', '21 Вторникъ.'),
    ('pair024', [46, 62, 69, 76, 83], '23 Четверг.', '23 Четвергъ.'),
]

WORKS = [
    ('pair002', 6, 'По кровавымъ слѣдамъ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair002', 12, 'Осенній вечеръ въ деревнѣ', 'genre', 'вод', 'вод.'),
    ('pair002', 15, 'Парики', 'genre', 'оперетта', 'оперетта.'),
    ('pair002', 27, 'Осенній вечеръ въ деревнѣ', 'genre', 'вод', 'вод.'),
    ('pair004', 2, 'Случайно случившійся случай', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair004', 66, 'Случайно случившійся случай', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair004', 71, 'По кровавымъ слѣдамъ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair006', 77, 'Семейство Волгиныхъ', 'genre', 'пьеса', 'пьеса.'),
    ('pair006', 94, 'Семейство Волгиныхъ', 'genre', 'пьеса', 'пьеса.'),
    ('pair006', 94, 'Случайно случившійся случай', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair008', 10, 'Случайно случившійся случай', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair008', 24, 'Sapho', 'genre', 'pièce', 'pièce.'),
    ('pair008', 52, 'Парики', 'genre', 'оперетта', 'оперетта.'),
    ('pair008', 67, 'Семейство Волгиныхъ', 'genre', 'пьеса', 'пьеса.'),
    ('pair008', 67, 'По кровавымъ слѣдамъ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair008', 71, 'Случайно случившійся случай', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair010', 14, 'Семейство Волгиныхъ', 'genre', 'пьеса', 'пьеса.'),
    ('pair010', 41, 'Случайно случившійся случай', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair010', 57, '1-е д. оп. Невѣста-лунатикъ', 'work_title', '1-е д. оп. Невѣста-лунатикъ', '1 е д. оп. Невѣста-лунатикъ'),
    ('pair014', 9, 'Le Maître de Forges', 'genre', 'pièce', 'pièce.'),
    ('pair014', 11, 'Et Violence', 'work_title', 'Et Violence', '....Et Violence'),
    ('pair014', 15, 'Et Violence', 'work_title', 'Et Violence', '....Et Violence'),
    ('pair014', 18, 'Et Violence', 'work_title', 'Et Violence', '....Et Violence'),
    ('pair014', 24, 'Et Violence', 'work_title', 'Et Violence', '....Et Violence'),
    ('pair014', 50, 'Спящая красавица', 'work_title', 'Спящая красавица', 'Спящак красавица'),
    ('pair016', 28, 'Маріанна Ведель', 'genre', 'пьеса', 'пьеса.'),
    ('pair016', 50, 'Маріанна Ведель', 'genre', 'пьеса', 'пьеса.'),
    ('pair016', 52, 'Причудницы', 'genre', 'ком.', 'ком'),
    ('pair016', 62, 'Кто любитъ миръ.....', 'work_title', 'Кто любитъ миръ.....', 'Кто любитъ миръ....'),
    ('pair016', 65, 'Сообщники', 'genre', 'пьеса', 'пьеса.'),
    ('pair016', 66, 'Разрушенный домъ', 'genre', 'др. очеркъ', 'др. очеркъ.'),
    ('pair018', 22, 'Маріанна Ведель', 'genre', 'пьеса', 'пьеса.'),
    ('pair018', 33, 'Сообщники', 'genre', 'пьеса', 'пьеса.'),
    ('pair018', 45, 'Правда—хорошо, а счастье лучше', 'work_title', 'Правда—хорошо, а счастье лучше', 'Правда хорошо, а счастье лучше'),
    ('pair018', 59, 'Разрушенный домъ', 'genre', 'др. очеркъ', 'др. очеркъ.'),
    ('pair018', 80, 'Парики', 'genre', 'оперетта', 'оперетта.'),
    ('pair018', 82, 'Маріанна Ведель', 'genre', 'пьеса', 'пьеса.'),
    ('pair020', 7, 'Маріанна Ведель', 'genre', 'пьеса', 'пьеса.'),
    ('pair020', 29, 'Der Raub der Sabinerinnen', 'genre', 'Schwank', 'Schwank.'),
    ('pair020', 36, 'Der Raub der Sabinerinnen', 'genre', 'Schwank', 'Schwank.'),
    ('pair024', 3, 'Сообщники', 'genre', 'пьеса', 'пьеса.'),
    ('pair024', 70, 'Африканка', 'genre', 'оп.', 'эп.'),
    ('pair018', 16, 'Дуэть 4-го д. оп. Гугеноты', 'work_title', 'Дуэть 4-го д. оп. Гугеноты', 'Дуэтъ 4-го д. оп. Гугеноты'),  # 1 Feb Мар. morning: «ъ» printed (DB misread ь)
    ('pair018', 37, '2-е д. ком. Безъ вины виноватые', 'work_title', '2-е д. ком. Безъ вины виноватые', '2-е д. ком. Безъ вины виповатые'),  # 5 Feb Алекс.: «п» printed (misprint), checked by Claude
    ('pair022', 36, 'Le Roman d’un jeune Homme pauvre', 'work_title', 'Le Roman d’un jeune Homme pauvre', 'Le Roman d’un jeune Homme, pauvre'),  # 7 Apr Мих.: stray comma printed after «Homme»
]

REMOVE = [
]

APPEND = [
]

INSERT = [
]

CELL = [
    ('pair002', 64, 'receipts_text', '3166 р.', '3166 р. — к.'),
    ('pair002', 65, 'receipts_text', '258 р.', '258 р. — к.'),
    ('pair002', 74, 'receipts_text', '2644 р. 7 к.', '2644 р. 07 к.'),
    ('pair002', 88, 'receipts_text', '487 р.', '487 р. — к.'),
    ('pair002', 90, 'receipts_text', '761 р.', '761 р. — к.'),
    ('pair006', 39, 'receipts_text', '800 р. 51 к.', '800 р. 51. к.'),
    ('pair010', 64, 'receipts_text', '2069 р. 7 к.', '2069 р. 07 к.'),
    ('pair010', 67, 'receipts_text', '2444 р.', '2444 р. — к.'),
    ('pair010', 70, 'receipts_text', '491 р.', '491 р. — к.'),
    ('pair010', 78, 'receipts_text', '1931 р. 7 к.', '1931 р. 07 к.'),
    ('pair010', 82, 'receipts_text', '2168 р. 5 к.', '2168 р. 05 к.'),
    ('pair012', 4, 'receipts_text', '3467 р.', '3467 р. — к.'),
    ('pair012', 10, 'receipts_text', '1381 р. 6 к.', '1381 р. 06 к.'),
    ('pair012', 17, 'receipts_text', '1100 р.', '1100 р. — к.'),
    ('pair012', 32, 'receipts_text', '2311 р.', '2311 р. — к.'),
    ('pair012', 33, 'receipts_text', '2657 р. 4 к.', '2657 р. 04 к.'),
    ('pair012', 50, 'receipts_text', '1366 р. 4 к.', '1366 р. 04 к.'),
    ('pair012', 59, 'receipts_text', '2605 р. 6 к.', '2605 р. 06 к.'),
    ('pair012', 85, 'receipts_text', '1057 р.', '1057 р. — к.'),
    ('pair012', 97, 'receipts_text', '1378 р. 8 к.', '1378 р. 08 к.'),
    ('pair014', 50, 'receipts_text', '2362 р. 7 к.', '2362 р. 07 к.'),
    ('pair014', 59, 'receipts_text', '3046 р.', '3046 р. — к.'),
    ('pair014', 61, 'receipts_text', '2843 р. 7 к.', '2843 р. 07 к.'),
    ('pair014', 88, 'receipts_text', '723 р.', '723 р. — к.'),
    ('pair014', 95, 'receipts_text', '522 р.', '522 р. — к.'),
    ('pair014', 111, 'receipts_text', '1656 р. 2 к.', '1656 р. 02 к.'),
    ('pair016', 35, 'annotation', 'Бенефисъ г. Музіля.', 'Бенефисъ г. Музиля.'),
    ('pair018', 13, 'annotation', 'Bénéfice de M. Lortheur', 'Bénéfice de M. Lortheur.'),
    ('pair018', 48, 'annotation', 'Bénéfice de M. Valbel', 'Bénéfice de M. Valbel.'),
    ('pair020', 22, 'receipts_text', '1290 р. 35 к.', '1290 р 35 к.'),
    ('pair020', 57, 'receipts_text', '2659 р.', '2659 р. — к.'),
    ('pair020', 58, 'receipts_text', '1193 р. 7 к.', '1193 р. 07 к.'),
    ('pair020', 96, 'receipts_text', '663 р.', '663 р. — к.'),
    ('pair022', 4, 'annotation', 'Vorstellung zum Besten des Pensionfonds der gegenseitigen Unterstützungs-kasse der Literaten und Gelehrten.', 'Vorstellung zum Besten des Pensionfonds der gegenseitigen Unter-|stützungskasse der Literaten und Gelehrten.'),
    ('pair022', 46, 'receipts_text', '1204 р.', '1204 р. — к.'),
    ('pair022', 80, 'receipts_text', '1496 р.', '1496 р. — к.'),
    ('pair024', 50, 'receipts_text', '1034 р. 6 к.', '1034 р. 06 к.'),
    ('pair024', 77, 'receipts_text', '292 р.', '292 р. — к.'),
    ('pair010', 38, 'annotation', 'Безплатный спектакль для гг. георгіевскихъ кавалеровъ. Гимнъ.', 'Безплатный спектакль для гг. георгіевскихъ кавалеровъ.'),  # 26 Nov Алекс.: «Гимнъ.» is printed as the first bill line (stored as a work), not in the banner
    ('pair010', 39, 'annotation', 'Гимнъ.', None),  # 26 Nov Малый: «Гимнъ.» printed as the first bill line (stored as a work), not a note
    ('pair010', 40, 'annotation', 'Гимнъ.', None),  # 26 Nov Мар.: as Малый
    ('pair010', 77, 'annotation', 'Гимнъ.', None),  # 26 Nov Мих.: as Малый
    ('pair010', 96, 'annotation', 'Гимнъ.', None),  # 26 Nov Большой: as Малый
]

DASH = [
    ('pair010', 'Маріинскій.', '22 Суббота.', 'unspecified'),
    ('pair024', 'Александринскій.', '11 Суббота.', 'evening'),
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

for pg, th, dt, ses in DASH:
    S = sess(pg)
    row = [s for s in S if s["date_text"] == dt]
    have = [s for s in row if s["theater"] == th and s["session"] == ses]
    if have:
        assert len(have) == 1 and have[0]["is_dark"] and not have[0]["works"], (pg, th, dt)
        already += 1; print("already", pg, th, dt, ses); continue
    assert row and not [s for s in row if s["theater"] == th and s["session"] in (ses, "unspecified")], (pg, th, dt)
    S.append({"date_text": dt, "month_text": None, "year_text": None, "session": ses, "theater": th,
              "is_dark": True, "receipts_text": None, "annotation": None, "works": [],
              "_source": f"{TAG}: printed dash cell the stored page lacked (appended at the end; ids unchanged)",
              "_fix_note": f"{TAG}; RG 2026-12-29: closed sessions recorded verbatim"})
    n += 1; print(pg, dt, th, ses, "dash cell appended as position", len(S))

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
