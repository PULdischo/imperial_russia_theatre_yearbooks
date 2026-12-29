"""Full re-read audit, Repertoire 1894-95: every item that needs no ruling (findings.md, "Repertoire 1894-95").

RG 2026-12-29: "first commit and push, then do the two-season batch" (1893-94 + 1894-95). Method, standing rules and
conventions as in apply_repertoire_1893-94.py. Pages pair002-pair016 plus p008 (printed p. 18, 28 Apr-7 May 1895; the
render's `pdf008_UNMAPPED.jpg`). Fold-hidden receipts (23 Mar, 18 Apr, 4 Mar, 7 May) all keep RG's Binding Fold Log
readings.

NOT edited here:
- RG's call: «Сцена г. Горбунова.» as a work or a note (5 + 14 Oct, 25 Jan).
- Held for RG's final-stop question: stops after bare titles and scope lines («...Вражья сила.», «...Африканка.»,
  «...Гугеноты.», «...Пахита.», «...Кипрская статуя.», «...Калькабрино.», «Апоѳеозъ.» etc.).
- Volume-check list: 7 Mar date stop (speck); 26 Aug and 4 Mar date ends (in the fold); 6 Oct Мих. «767 р 37 к.» stop.
- Separate question for RG (not an error in a cell): pair006's 365 not_captured placeholder events across the printed
  jump 19 Oct 1894 -> 1 Jan 1895 (theatres closed after Alexander III's death).

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1894-95.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1894-95_"

DATES = [
    ('pair002', [55, 56, 57, 58, 97], '5 Понедѣльник.', '5 Понедѣльн.'),
    ('pair002', [59, 60, 61, 62, 98], '6 Вторник.', '6 Вторникъ.'),
    ('pair002', [63, 64, 65, 66, 99], '8 Четверг.', '8 Четвергъ.'),
    ('pair004', [51, 52, 53, 54, 55], '24 Суббота.', '24 Суббота'),
    ('pair004', [66, 67, 68, 69, 70], '27 Вторн.', '27 Вторникъ.'),
    ('pair006', [47, 48, 49, 50, 51], '13 Четвергъ.', '13 Четв.'),
    ('pair006', [57, 58, 59, 60, 61], '15 Суббота.', '15 Суббота'),
    ('pair006', [88, 89, 90, 91, 92, 93, 94], '2 Понедѣльникъ.', '2 Понедѣльн'),
    ('pair008', [58, 59, 60, 93, 94], '23 Понедѣльник.', '23 Понедѣльн.'),
    ('pair008', [67, 68, 69, 70, 71], '6 Января. Пятн.', '6 Пятн.'),
    ('pair010', [11, 12, 13, 14, 15], '28 Суббота.', '28Суббота.'),
    ('pair010', [51, 52, 53, 54, 55, 56, 57, 58], '5 Воскресенье.', '5 Воскрес.'),
    ('pair012', [36, 37, 38, 39, 40], '2 Четвергъ.', '2 Четв.'),
    ('pair012', [51, 52, 53, 54, 55], '5 Воскресенье.', '5 Воскрес.'),
    ('pair012', [86, 87, 88, 89, 90], '12 Воскресеніе.', '12 Воскрес.'),
    ('pair012', [91, 92, 93, 94, 95], '13 Понедѣльн.', '13 Понедѣльн'),
    ('pair016', [1, 2, 3, 4, 41], '11 Апрѣля. Вторникъ.', '11 Вторникъ.'),
    ('pair016', [5, 6, 7, 8, 42], '12 Апрѣля. Среда.', '12 Среда.'),
    ('pair016', [9, 10, 11, 12, 43], '13 Апрѣля. Четвергъ.', '13 Четвергъ.'),
    ('pair016', [13, 14, 15, 16, 44], '14 Апрѣля. Пятница.', '14 Пятница.'),
    ('pair016', [17, 18, 19, 20, 45], '15 Апрѣля. Суббота.', '15 Суббота.'),
    ('pair016', [21, 22, 23, 24, 46], '16 Апрѣля. Воскресен.', '16 Воскресен.'),
    ('pair016', [25, 26, 27, 28, 47], '17 Апрѣля. Понедѣльн.', '17 Понедѣльн.'),
    ('pair016', [33, 34, 35, 36, 49], '19 Апрѣля. Среда.', '19 Среда.'),
    ('pair016', [37, 38, 39, 40, 50], '21 Апрѣля. Пятница.', '21 Пятница.'),
    ('pair004', [46, 47, 48, 49, 50], '23 Пятн.', '23 Пятница.'),  # 23 Sep: printed in full, stop (checked by Claude)
]

WORKS = [
    ('pair002', 76, 'Иранъ', 'work_title', 'Иранъ', 'Ирэнъ'),
    ('pair002', 80, 'Шашни', 'work_title', 'Шашни', 'Шашки'),
    ('pair004', 40, 'Бѣби', 'work_title', 'Бѣби', 'Бэби'),
    ('pair004', 50, 'Бѣби', 'work_title', 'Бѣби', 'Бэби'),
    ('pair004', 60, 'Венеціанскій истуканъ', 'work_title', 'Венеціанскій истуканъ', 'Венецейскій истуканъ'),
    ('pair004', 62, 'Правда—хорошо, а счастье лучше', 'work_title', 'Правда—хорошо, а счастье лучше', 'Правда—хорошо, а счасгье лучше'),
    ('pair004', 70, 'Бѣби', 'work_title', 'Бѣби', 'Бэби'),
    ('pair004', 88, 'Le Feu au Convent', 'work_title', 'Le Feu au Convent', 'Le Feu au Couvent'),
    ('pair004', 95, 'Бѣби', 'work_title', 'Бѣби', 'Бэби'),
    ('pair004', 98, 'Le Feu au Convent', 'work_title', 'Le Feu au Convent', 'Le Feu au Couvent'),
    ('pair006', 29, 'Риголетто', 'genre', 'оп.', 'оп'),
    ('pair006', 41, 'Волки и овцы', 'genre', 'ком.', 'ком'),
    ('pair006', 49, 'Le Gendre de M-r Poirier', 'genre', 'com.', 'com'),
    ('pair006', 88, 'Майская ночь', 'genre', 'оп.', 'оп'),
    ('pair006', 89, 'Лакейская', 'genre', 'сцены', 'сцены.'),
    ('pair006', 89, 'Кавардакъ въ музыкальномъ магазинѣ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair006', 96, 'Гони любовь хоть въ дверь...', 'genre', 'вод.', 'вод'),
    ('pair006', 103, 'Милліонъ терзаній', 'genre', 'прологъ', 'прологъ.'),
    ('pair006', 105, 'Кавардакъ въ музыкальномъ магазинѣ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair008', 1, 'Ссора Ивана Ивановича съ Іваномъ Никифоровичемъ', 'work_title', 'Ссора Ивана Ивановича съ Іваномъ Никифоровичемъ', 'Ссора Ивана Ивановича съ Иваномъ Никифоровичемъ'),
    ('pair008', 8, 'Родина', 'work_title', 'Родина', 'Кручина'),
    ('pair008', 20, 'Гони любовь хоть въ дверь', 'work_title', 'Гони любовь хоть въ дверь', 'Гони любовь хоть въ дверь..'),
    ('pair008', 26, 'Чужомъ пиру похмѣлье', 'work_title', 'Чужомъ пиру похмѣлье', 'Въ чужомъ пиру похмѣлье'),
    ('pair008', 37, 'Ссора Ивана Ивановича съ Іваномъ Никифоровичемъ', 'work_title', 'Ссора Ивана Ивановича съ Іваномъ Никифоровичемъ', 'Ссора Ивана Ивановича съ Иваномъ Никифоровичемъ'),
    ('pair008', 77, 'Рай земной', 'genre', 'ком.', 'ком'),
    ('pair010', 37, 'Ma Femme est Docteur!', 'genre', 'com.', 'com'),
    ('pair010', 45, 'Общество поощренія скуки', 'genre', 'ком.', 'ком'),
    ('pair010', 66, 'Она жизнь поняла..', 'work_title', 'Она жизнь поняла..', 'Она жизнь поняла...'),
    ('pair010', 74, 'Стрянчій подъ столомъ', 'work_title', 'Стрянчій подъ столомъ', 'Стряпчій подъ столомъ'),
    ('pair010', 93, 'Иренъ', 'work_title', 'Иренъ', 'Ирэнъ'),
    ('pair010', 117, "L'Hôtel du Libre-Echange", 'genre', 'pièce.', 'pièce'),
    ('pair016', 15, 'Тотъ свѣтъ', 'work_title', 'Тотъ свѣтъ', 'На тотъ свѣтъ'),
    ('pair016', 20, 'Les braves Gens', 'genre', 'pièce', 'pièce.'),
    ('pair016', 24, 'Les braves Gens', 'genre', 'pièce', 'pièce.'),
    ('pair016', 25, 'Майорша', 'work_title', 'Майорша', 'Маіорша'),
    ('pair016', 25, 'Русскія пѣсни въ лицахъ', 'genre', 'оперетта', 'оперетта.'),
    ('pair016', 28, 'Les braves Gens', 'genre', 'pièce', 'pièce.'),
    ('pair016', 32, 'Les braves Gens', 'genre', 'pièce', 'pièce.'),
    ('pair016', 53, 'Pension de Famille', 'genre', 'pièce', 'pièce.'),
    ('pair016', 63, "L'Hôtel du Libre-Echange", 'genre', 'pièce', 'pièce.'),
    ('pair016', 68, 'Pension de Famille', 'genre', 'pièce', 'pièce.'),
    ('pair016', 78, 'Pension de Famille', 'genre', 'pièce', 'pièce.'),
    ('p008', 25, 'Она жизнь поняла..., драм. этюдъ', 'work_title', 'Она жизнь поняла..., драм. этюдъ', 'Она жизнь поняла...'),  # 3 May Малый: genre was inside the title
    ('p008', 25, 'Она жизнь поняла...', 'genre', None, 'драм. эт'),  # 3 May Малый: «эт» unexpanded, no stop
    ('p008', 14, 'Конекъ-горбунокъ', 'work_title', 'Конекъ-горбунокъ', 'Копекъ-горбунокъ'),  # 30 Apr Большой: misprint п for н, kept (checked by Claude); alias keeps the work
    ('pair002', 4, '1-е, 2-е, 3-е и 4-е д. оперы Вражья сила.', 'genre', 'оп.', None),  # 1 Sep Мих.: no genre printed (as 6 Sep)
    ('pair004', 39, '3-е д. балета Коппелія', 'work_title', '3-е д. балета Коппелія', '3 е д. балета Коппелія'),  # 21 Sep Большой: no hyphen printed (checked by Claude); work_excerpt_links.csv keeps the excerpt link
    ('pair004', 80, 'Рай земной', 'genre', 'к.-м.', 'ком.'),  # 29 Sep Малый: «ком.» with a broken о
    ('pair004', 80, 'Иринъ', 'work_title', 'Иринъ', 'Ирэнъ'),  # 29 Sep Малый
    ('pair008', 95, 'Гугеноты', 'work_title', 'Гугеноты', '1-е, 2-е, 3-е и 4-е д. оперы Гугеноты'),  # 24 Jan Мар.: scope line (was split into the note), as 26 + 30 Jan
    ('pair008', 95, '1-е, 2-е, 3-е и 4-е д. оперы Гугеноты', 'genre', 'оп.', None),  # 24 Jan Мар.
    ('pair016', 79, 'Аида', 'genre', 'оп.', 'бп.'),  # 27 Apr Большой: misprint б for о, kept (checked by Claude)
]

APPEND = [
]

CELL = [
    ('pair004', 2, 'receipts_text', '1648 р. 95 к.', '1648 р. 95 к'),
    ('pair004', 5, 'receipts_text', '698 р. 3 к.', '698 р 3 к.'),
    ('pair004', 35, 'receipts_text', '870 р. 34 к.', '870 р. 34 к'),
    ('pair006', 2, 'receipts_text', '1313 р. — к.', '1313 р.'),
    ('pair006', 16, 'receipts_text', '3598 р. 50 к.', '3598 р. 50 к,'),
    ('pair006', 27, 'receipts_text', '154 р. 5 к.', '154 р. 5 к'),
    ('pair006', 29, 'receipts_text', '1773 р. — к.', '1773 р.'),
    ('pair006', 37, 'receipts_text', '2728 р. — к.', '2728 р.'),
    ('pair006', 38, 'receipts_text', '995 р. — к.', '995 р.'),
    ('pair006', 44, 'receipts_text', '415 р. — к.', '415 р.'),
    ('pair006', 85, 'receipts_text', '1158 р. — к.', '1158 р.'),
    ('pair006', 85, 'annotation', 'Bénéfice de M-r Murray', 'Bénéfice de M-r Murray.'),
    ('pair006', 89, 'receipts_text', '3748 р. — к.', '3748 р.'),
    ('pair006', 103, 'annotation', 'Спектакль въ память А. С. Грибоѣдова', 'Спектакль въ память А. С. Грибоѣдова.'),
    ('pair006', 109, 'annotation', 'Спектакль въ память А. С. Грибоѣдова', 'Спектакль въ память А. С. Грибоѣдова.'),
    ('pair008', 1, 'annotation', 'Бенефисъ г. Федорова.', 'Бенефисъ г. Ѳедорова.'),
    ('pair008', 80, 'receipts_text', '1383 р. 52 к.', '1383 р. 52 к'),
    ('pair010', 35, 'annotation', 'Спектакль въ память И. А. Крылова', 'Спектакль въ память И. А. Крылова.'),
    ('pair010', 38, 'annotation', 'Спектакль въ память И. А. Крылова', 'Спектакль въ память И. А. Крылова.'),
    ('pair012', 2, 'receipts_text', '2468 р. — к.', '2468 р.'),
    ('pair012', 3, 'annotation', 'Bénéfice de M-lle Josset', 'Bénéfice de M-lle Josset.'),
    ('pair012', 33, 'annotation', 'Bénéfice de M-lle Thomassin', 'Bénéfice de M-lle Thomassin.'),
    ('pair012', 48, 'annotation', 'Bénéfice de M-r Reney', 'Bénéfice de M-r Reney.'),
    ('pair012', 83, 'annotation', 'Bénéfice de M-lle Blanche Dufrêne', 'Bénéfice de M-lle Blanche Dufrêne.'),
    ('pair012', 88, 'receipts_text', '712 р. — к.', '712 р.'),
    ('pair012', 92, 'receipts_text', '2070 р. 92 к.', '2070 р. 92 к'),
    ('pair014', 18, 'receipts_text', '1544 р. 50 к.', '1544 р. 50 к'),
    ('pair014', 69, 'receipts_text', '2633 р. 8 к.', '2633 р 8 к.'),
    ('pair016', 26, 'receipts_text', '879 р. 47 к.', '879 р. 47 к'),
    ('pair008', 95, 'annotation', '1-е, 2-е, 3-е и 4-е д. оперы.', None),  # 24 Jan Мар.: scope line moved into the work, as 26 + 30 Jan
]

DASH = [
    ('pair008', 'Малый.', '21 Суббота.'),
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

for pg, i, before, work in APPEND:
    s = sess(pg)[i - 1]; titles = [w["work_title"] for w in s["works"]]
    if titles == before + [work["work_title"]]: already += 1; print("already", pg, i, "append"); continue
    assert titles == before, (pg, i, titles)
    s["works"].append(dict(work))
    note(s, f"added missing work «{work['work_title']}{', ' + work['genre'] if work['genre'] else ''}» (appended)"); n += 1
    print(pg, i, s["date_text"], s["theater"], "added", work["work_title"])

for pg, i, field, old, new in CELL:
    s = sess(pg)[i - 1]
    if s.get(field) == new: already += 1; print("already", pg, i, field); continue
    assert s.get(field) == old, (pg, i, field, s.get(field))
    s[field] = new; note(s, f"{field} «{old}» -> «{new}»"); n += 1
    print(pg, i, s["date_text"], s["theater"], field, f"«{old}» -> «{new}»")

for pg, th, dt in DASH:
    S = sess(pg)
    row = [s for s in S if s["date_text"] == dt]
    have = [s for s in row if s["theater"] == th]
    if have:
        assert len(have) == 1 and have[0]["is_dark"] and not have[0]["works"], (pg, th, dt)
        already += 1; print("already", pg, th, dt); continue
    assert row and all(s["session"] == "unspecified" for s in row), (pg, dt)
    S.append({"date_text": dt, "month_text": None, "year_text": None, "session": "unspecified", "theater": th,
              "is_dark": True, "receipts_text": None, "annotation": None, "works": [],
              "_source": f"{TAG}: printed dash cell the stored page lacked (appended at the end; ids unchanged)",
              "_fix_note": f"{TAG}; RG 2026-12-29: closed sessions recorded verbatim"})
    n += 1; print(pg, dt, th, "dash cell appended as position", len(S))

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
