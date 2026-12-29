"""Full re-read audit, Repertoire 1895-96: every item that needs no ruling, plus RG's «Своенравная жена» ruling
(findings.md, "Repertoire 1895-96").

RG 2026-12-29: "Yes, start 1895-96"; on the four Маріинскій cells (20 + 24 Sept, 12 + 19 Nov 1895) where
«2-я и 3-я карт. бал.» is printed above «Своенравная жена.»: "yes, noting that the season's production lists verify it"
(1895-96 SP ballet productions list no. 13: «Своенравная жена» -- «2-я и 3-я карт. балета», performed exactly those four
dates). Each cell keeps «Коппелія» / «Лебединое озеро» and gets one item «2-я и 3-я карт. бал. Своенравная жена»
(excerpt link in work_excerpt_links.csv); the separate «Своенравная жена» line is merged into it (it was the last work
of each cell, so no other position moves).

Method, standing rules and conventions as in apply_repertoire_1893-94.py. Pages pair002-pair024 plus p026 (printed p. 26,
15-26 May 1896; the render's `pdf012_UNMAPPED.jpg`). Fold-hidden receipts keep the stored values (RG's Binding Fold Log
where there is one). One work is inserted before an existing one (30 Nov Мих., «Les Demi-Vierges» printed first).

NOT edited here:
- Held for RG's final-stop question: stops after bare titles and scope lines («Своенравная жена.», «Дивертиссементъ.»,
  «...Гугеноты.», «...Нахлѣбникъ.», «...Пиковая дама.», «Hymne.» etc.).
- Concert lines stay in the note («Концертъ въ пользу инвалидовъ.», 10-15 Mar), as stored corpus-wide.
- Anthem lines: 23 Apr Маріинскій «Гимнъ.» stays only in the note; Михайловскій note «Гимнъ.» (printed «Hymne.»).
- Volume-check list: see findings.md.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1895-96.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1895-96_"

DATES = [
    ('p026', [16, 17, 18, 19, 20], '19 Воскресенье.', '19 Воскрес.'),
    ('p026', [36, 37, 38, 39, 40], '23 Четвергъ.', '23Четвергъ.'),
    ('pair002', [46, 47, 48, 49, 50], '3 Воскр.', '3 Воскрес.'),
    ('pair002', [66, 67, 68, 69, 70], '8 Пятн.', '8 Пятница.'),
    ('pair002', [86, 87, 88, 89, 90], '15 Пятн.', '15 Пятница.'),
    ('pair002', [96, 97, 98, 99, 100], '17 Воскр.', '17 Воскрес.'),
    ('pair004', [4, 5, 6, 7, 8], '18 Сентября. Понед.', '18 Понед.'),
    ('pair004', [14, 15, 16, 88, 96], '2 Понедѣльникъ.', '2 Понедѣльн.'),
    ('pair004', [57, 58, 59, 60, 61], '28 Четвергъ.', '28 Четвергъ'),
    ('pair006', [65, 66, 67, 68, 73, 90, 106], '8 Октября. Воскресенье.', '8 Воскресенье.'),
    ('pair012', [38, 39, 40, 41, 42], '14 Четверг.', '14 Четв.'),
    ('pair012', [79, 80, 81, 82, 83, 84, 85], '26 Вторникъ.', '26 Вторн.'),
    ('pair014', [6, 13, 14, 15, 16, 17, 18, 19, 20], '30 Декабря. Суббота.', '30 Суббота.'),
    ('pair014', [7, 21, 22, 23, 24, 25, 26, 27, 28], '31 Декабря. Воскрес.', '31 Воскрес.'),
    ('pair014', [92, 93, 94, 95, 96, 97], '14 Воскресенье.', '14 Воскрес.'),
    ('pair016', [29, 30, 31, 32, 33, 34, 35, 36], '29 Понедѣльник.', '29 Понедѣльн.'),
    ('pair018', [43, 44, 73], '15 Четвергъ.', '15 Четвергъ'),
    ('pair020', [96, 97, 98, 99, 100], '28 Четвергъ.', '28Четвергъ.'),
    ('pair024', [39, 41, 42, 70], '30 Вторник.', '30 Вторникъ.'),
    ('pair024', [44, 74, 82, 90, 98], '6 Понедѣльникъ.', '6 Понедѣльн.'),
]

WORKS = [
    ('pair002', 30, 'Иренъ', 'work_title', 'Иренъ', 'Ирэнъ'),
    ('pair002', 65, 'Иренъ', 'work_title', 'Иренъ', 'Ирэнъ'),
    ('pair004', 31, 'Вонъ собаки грызутся—чужая не приставай!', 'work_title', 'Вонъ собаки грызутся—чужая не приставай!', 'Свои собаки грызутся—чужая не приставай!'),
    ('pair006', 20, 'Chatouilleur du Puy de Dôme', 'work_title', 'Chatouilleur du Puy de Dôme', 'Le Chatouilleur du Puy de Dôme'),
    ('pair006', 24, 'Жизнь', 'genre', 'пьеса', 'пьеса.'),
    ('pair006', 25, 'Онѣгинъ', 'work_title', 'Онѣгинъ', 'Евгеній Онѣгинъ'),
    ('pair006', 30, 'Chatouilleur du Puy de Dôme', 'work_title', 'Chatouilleur du Puy de Dôme', 'Le Chatouilleur du Puy de Dôme'),
    ('pair006', 33, 'Месть Амура', 'genre', 'лир.', 'лир. ск.'),
    ('pair006', 35, 'Chatouilleur du Puy de Dôme', 'work_title', 'Chatouilleur du Puy de Dôme', 'Le Chatouilleur du Puy de Dôme'),
    ('pair006', 38, 'Месть Амура', 'genre', 'лир.', 'лир. ск.'),
    ('pair006', 45, 'Chatouilleur du Puy de Dôme', 'work_title', 'Chatouilleur du Puy de Dôme', 'Le Chatouilleur du Puy de Dôme'),
    ('pair006', 48, 'Онѣгинъ', 'work_title', 'Онѣгинъ', 'Евгеній Онѣгинъ'),
    ('pair006', 67, 'Онѣгинъ', 'work_title', 'Онѣгинъ', 'Евгеній Онѣгинъ'),
    ('pair006', 75, 'Что такое любовь?', 'genre', 'оперетта', 'оперетта.'),
    ('pair006', 82, 'Что такое любовь?', 'genre', 'оперетта', 'оперетта.'),
    ('pair008', 8, 'Орестея', 'work_title', 'Орестея', 'Орестейя'),
    ('pair008', 12, 'Женихъ изъ долгового отдѣленія', 'work_title', 'Женихъ изъ долгового отдѣленія', 'Женихъ изъ долговаго отдѣленія'),
    ('pair008', 19, 'Сверхъ комплекта', 'genre', 'сц.', 'ком.'),
    ('pair008', 40, 'Медовый мѣсяцъ', 'genre', 'ком.', 'др.'),
    ('pair008', 44, 'Парижи', 'work_title', 'Парижи', 'Парики'),
    ('pair008', 44, 'Парики', 'genre', 'оперетта', 'оперетта.'),
    ('pair008', 50, 'Орестея', 'work_title', 'Орестея', 'Орестейя'),
    ('pair008', 61, 'Что такое любовь?', 'genre', 'оперетта', 'оперетта.'),
    ('pair010', 60, 'Парики', 'genre', 'оперетта', 'оперетта.'),
    ('pair010', 85, 'Пиковая дама', 'work_title', 'Пиковая дама', 'Пиковая, дама'),
    ('pair010', 102, 'Лебединая пѣснь', 'work_title', 'Лебединая пѣснь', 'Лебединая пѣсня'),
    ('pair012', 25, "Le Monde ou l'on s'ennuie", 'work_title', "Le Monde ou l'on s'ennuie", "Le Monde où l'on s'ennuie"),
    ('pair012', 30, "Le Monde ou l'on s'ennuie", 'work_title', "Le Monde ou l'on s'ennuie", "Le Monde où l'on s'ennuie"),
    ('pair012', 40, "Le Monde ou l'on s'ennuie", 'work_title', "Le Monde ou l'on s'ennuie", "Le Monde où l'on s'ennuie"),
    ('pair012', 50, 'Les Bourgeois de Pont-Arcy', 'genre', 'com.', 'com'),
    ('pair014', 1, "Monde où l'on s'amuse", 'work_title', "Monde où l'on s'amuse", "Le Monde où l'on s'amuse"),
    ('pair014', 4, "Monde où l'on s'amuse", 'work_title', "Monde où l'on s'amuse", "Le Monde où l'on s'amuse"),
    ('pair014', 6, "Monde où l'on s'amuse", 'work_title', "Monde où l'on s'amuse", "Le Monde où l'on s'amuse"),
    ('pair014', 8, "Monde où l'on s'amuse", 'work_title', "Monde où l'on s'amuse", "Le Monde où l'on s'amuse"),
    ('pair014', 23, 'Боярин Нечай-Ногаевъ', 'work_title', 'Боярин Нечай-Ногаевъ', 'Бояринъ Нечай-Ногаевъ'),
    ('pair014', 44, 'Звезда падучая', 'work_title', 'Звезда падучая', 'Звѣзда падучая'),
    ('pair014', 94, 'De 1 h. à 3 h.', 'work_title', 'De 1 h. à 3 h.', 'De 1-h. à 3-h.'),
    ('pair014', 112, 'Женихъ изъ долгового отдѣленія', 'work_title', 'Женихъ изъ долгового отдѣленія', 'Женихъ изъ долговаго отдѣленія'),
    ('pair016', 2, 'Рабыня', 'genre', 'пьеса', 'пьеса.'),
    ('pair016', 13, 'Далида', 'work_title', 'Далида', 'Далила'),
    ('pair016', 15, 'Мариана', 'work_title', 'Мариана', 'Маріана'),
    ('pair016', 35, 'Троеженецъ', 'genre', 'сц.', 'сц,'),
    ('pair016', 49, 'Рабыня', 'genre', 'пьеса', 'пьеса.'),
    ('pair016', 59, "Un Voyage d'Agrément", 'genre', 'com.', 'com,'),
    ('pair016', 64, 'Спящая красавица', 'genre', 'бал.', 'бал'),
    ('pair018', 7, "L'Hôtel du Libre-Echange", 'genre', 'pièce', 'pièce.'),
    ('pair018', 11, "L'Hôtel du Libre-Echange", 'genre', 'pièce', 'pièce.'),
    ('pair022', 1, 'Утка и станканъ воды', 'work_title', 'Утка и станканъ воды', 'Утка и стаканъ воды'),
    ('pair022', 5, 'Утка и станканъ воды', 'work_title', 'Утка и станканъ воды', 'Утка и стаканъ воды'),
    ('pair022', 20, 'Чужомъ пиру похмѣлье', 'work_title', 'Чужомъ пиру похмѣлье', 'Въ чужомъ пиру похмѣлье'),
    ('pair022', 45, 'Рабыня', 'genre', 'пьеса', 'пьеса.'),
    ('pair022', 95, 'Ревизоръ', 'genre', 'ком.', 'ком,'),
    ('pair024', 2, 'Акростихъ, пьеса.', 'work_title', 'Акростихъ, пьеса.', 'Акростихъ'),
    ('pair024', 2, 'Акростихъ', 'genre', 'пьеса', 'пьеса.'),
    ('pair024', 4, 'Въ глушь Сибири', 'work_title', 'Въ глушь Сибири', 'Въ глуши Сибири'),
    ('pair006', 11, 'Наканунѣ золотой свадьбы', 'genre', None, 'ш.'),  # 12 Oct Малый: genre printed
    ('pair006', 15, 'Утро съ сюрпризами', 'genre', None, 'сц,'),  # 13 Oct Малый: genre printed, comma
    ('pair006', 33, 'Дворянское гнѣздо', 'genre', None, 'др.'),  # 17 Oct Малый
    ('pair006', 33, 'Я играю большую роль!', 'genre', None, 'ш.'),  # 17 Oct Малый
    ('pair006', 38, 'Дворянское гнѣздо', 'genre', None, 'др.'),  # 18 Oct Малый
    ('pair006', 1, 'Бояринъ Нечай-Погаевъ', 'work_title', 'Бояринъ Нечай-Погаевъ', 'Бояринъ Нечай-Ногаевъ'),  # 10 Oct Алекс.: broken Н (no top bar), clear «Ногаевъ» on 17, 25, 27 Oct
    ('pair024', 30, 'Параша-Сибирячка, былъ.', 'work_title', 'Параша-Сибирячка, былъ.', 'Параша-Сибирячка'),  # 28 Apr Алекс.: genre was inside the title («Сц» or a speck: volume check)
    ('pair024', 30, 'Параша-Сибирячка', 'genre', 'былъ', 'быль.'),  # 28 Apr Алекс.: «быль.» printed
    ('p026', 39, '1-я карт. 2-го д. оп. Пиковая дама', 'genre', 'оп.', None),  # 23 May Большой: no genre after the title
    ('p026', 39, '1-я карт. 3-го д. оп. Лючія ди Ламермуръ', 'genre', 'оп.', None),  # 23 May Большой
    ('pair016', 26, '2-е д. оп. Гугеноты', 'genre', 'оп.', None),  # 28 Jan Большой: no genre after the title
    ('pair016', 61, '1-й карт. 2-го д. оп. Пиковая дама', 'work_title', '1-й карт. 2-го д. оп. Пиковая дама', '1-я карт. 2-го д. оп. Пиковая дама'),  # 1 Feb Большой
    ('pair016', 61, '1-я карт. 2-го д. оп. Пиковая дама', 'genre', 'оп.', None),  # 1 Feb Большой: no genre after the title
    ('pair022', 55, 'Если женщина рѣшила, то поставить на своемъ', 'work_title', 'Если женщина рѣшила, то поставить на своемъ', 'Если женщина рѣшила, то поставитъ на своемъ'),  # 31 Mar Малый
    ('pair014', 104, 'Екатерина Николаевна Жукова', 'work_title', 'Екатерина Николаевна Жукова', 'Екатерина Николаевна Жулева'),  # 16 Jan Алекс. (Жулева benefit)
    ('pair018', 36, 'Золото', 'genre', 'к.-м.', 'ком.'),  # 4 Feb Малый: «ком.» with a broken о
    ('pair024', 53, 'Тщетная предосторожность', 'genre', 'бал.', 'бал'),  # 24 Apr Большой: no stop printed
    ('pair004', 20, '2-я и 3-я карт. бал.', 'work_title', '2-я и 3-я карт. бал.', '2-я и 3-я карт. бал. Своенравная жена'),  # scope line + title, one item (RG 2026-12-29, verified by the 1895-96 SP ballet productions list no. 13)
    ('pair004', 20, '2-я и 3-я карт. бал. Своенравная жена', 'genre', 'бал.', None),
    ('pair004', 40, '2-я и 3-я карт. бал.', 'work_title', '2-я и 3-я карт. бал.', '2-я и 3-я карт. бал. Своенравная жена'),  # scope line + title, one item (RG 2026-12-29, verified by the 1895-96 SP ballet productions list no. 13)
    ('pair004', 40, '2-я и 3-я карт. бал. Своенравная жена', 'genre', 'бал.', None),
    ('pair008', 75, '2-я и 3-я карт. бал.', 'work_title', '2-я и 3-я карт. бал.', '2-я и 3-я карт. бал. Своенравная жена'),  # scope line + title, one item (RG 2026-12-29, verified by the 1895-96 SP ballet productions list no. 13)
    ('pair010', 6, '2-я и 3-я карт. бал.', 'work_title', '2-я и 3-я карт. бал.', '2-я и 3-я карт. бал. Своенравная жена'),  # scope line + title, one item (RG 2026-12-29, verified by the 1895-96 SP ballet productions list no. 13)
]

REMOVE = [
    ('pair004', 20, 'Своенравная жена'),
    ('pair004', 40, 'Своенравная жена'),
    ('pair008', 75, 'Своенравная жена'),
    ('pair010', 6, 'Своенравная жена'),
]

APPEND = [
    ('pair004', 83, ['Le Paradis'], {'work_title': 'De 1 h. à 3 h.', 'genre': 'com.'}),  # 6 Oct Мих. (printed 2nd)
    ('pair008', 14, ['Темная сила', 'Бѣда отъ нѣжнаго сердца'], {'work_title': 'Дивертиссементъ', 'genre': None}),  # 31 Oct Алекс. (printed 3rd)
]

INSERT = [
    ('pair010', 68, 0, ['Deux profonds Scélérats'], {'work_title': 'Les Demi-Vierges', 'genre': 'com.'}),  # 30 Nov Мих. (printed 1st)
]

CELL = [
    ('pair002', 81, 'receipts_text', '2920 р. 33 к.', '2920 р 33 к.'),
    ('pair006', 13, 'receipts_text', '1132 р. 62 к.', '1132 р. 62 к'),
    ('pair006', 36, 'receipts_text', '5014 р. 15 к.', '5014 р. 15 к,'),
    ('pair006', 85, 'receipts_text', '1105 р. — к.', '1105 р.'),
    ('pair008', 14, 'annotation', None, 'Бенефисъ г-жи Сабуровой.'),
    ('pair008', 15, 'annotation', 'Бенефисъ г-жи Сабуровой.', None),
    ('pair008', 35, 'annotation', None, 'Bénéfice de M-r Delorme.'),
    ('pair008', 36, 'annotation', 'Bénéfice de M-r Delorme.', None),
    ('pair008', 72, 'annotation', None, 'Bénéfice de M-elle Douau.'),
    ('pair008', 73, 'annotation', 'Bénéfice de M-elle Douau.', None),
    ('pair008', 87, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair008', 89, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair008', 91, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair008', 94, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair010', 52, 'receipts_text', '1458 р. 34 к.', '1458 р. 34 к'),
    ('pair010', 97, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair010', 99, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair010', 101, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair010', 103, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair010', 105, 'annotation', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные утренніе спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair012', 13, 'annotation', 'Bénéfice de M-r Strintz', 'Bénéfice de M-r Strintz.'),
    ('pair012', 28, 'receipts_text', '2924 р. — к.', '2924 р.'),
    ('pair012', 34, 'receipts_text', '1212 р. 48 к.', '1212 р. 48 к'),
    ('pair012', 50, 'annotation', 'Bénéfice de M-lle Munte', 'Bénéfice de M-lle Munte.'),
    ('pair012', 83, 'receipts_text', '1370 р. — к.', '1370 р.'),
    ('pair012', 92, 'receipts_text', '581 р. — к.', '581 р.'),
    ('pair014', 44, 'receipts_text', '1654 р. 39 к.', '1654 р. 39 к'),
    ('pair018', 33, 'receipts_text', '1615 р. 80 к.', '1615 р. 80 к'),
    ('pair018', 36, 'receipts_text', '1372 р. 68 к.', '1372 р. 68 к'),
    ('pair022', 90, 'receipts_text', '459 р. 35 к.', '459 р. 35 к,'),
    ('pair006', 23, 'session', 'evening', 'unspecified'),  # 15 Oct Большой: one undivided cell (labels only in the Малый column; RG 2026-10-12)
    ('pair006', 70, 'session', 'evening', 'unspecified'),  # 9 Oct Большой: one undivided cell
    ('pair006', 71, 'session', 'evening', 'unspecified'),  # 9 Oct Малый: one undivided cell
    ('pair018', 25, 'session', 'evening', 'unspecified'),  # 3 Feb Мих.: one cell across both sub-rows
    ('pair018', 26, 'session', 'evening', 'unspecified'),  # 4 Feb Мих.: one cell across both sub-rows
]

DASH = [
    ('pair018', 'Большой.', '11 Воскрес.'),
]

def load(pg):
    p = RAW / f"{P}{pg}.raw.json"; t = p.read_text(encoding="utf-8"); d = json.loads(t)
    for ind in (2, 4, 1, None):
        for ea in (False, True):
            for tr in ("", "\n"):
                if json.dumps(d, indent=ind, ensure_ascii=ea) + tr == t:
                    return p, d, (ind, ea, tr)
    if p.name == f"{P}p026.raw.json":  # hand-laid-out compact works lists: rewritten in the standard layout, data unchanged
        print("note: re-laying out", p.name); return p, d, (2, False, "\n")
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
