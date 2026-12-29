"""Full re-read audit, Repertoire 1896-97: every item that needs no ruling (findings.md, "Repertoire 1896-97").

RG 2026-12-29: "Yes, start 1896-97". Method, standing rules and conventions as in apply_repertoire_1893-94.py and
apply_repertoire_1895-96.py: two blind readers per image, every disagreement checked on the scan (check/checked_9697.csv),
misprints kept as printed (RG 2026-12-24), weekday/date cells as printed (the month is printed only in the running head),
missing work lines and printed dash cells added at the END of the cell / page (ids unchanged). Pages pair002-pair024 plus
p012 (printed p. 26, 4-14 May 1897; the render's `pdf012_UNMAPPED.jpg`). Misprints confirmed on the scan by Claude:
«Ches l'Avocat», «Бабушкины грѣшкя», «Ночпое», «Осенній вечѳръ», «Конекъ-горбуиокъ», «прам. предст.», «Я имениниикъ»,
«Я имепинникъ», «Венеціанскій купепъ», «Везчестные». Receipts: 6 Oct Малый 1238 -> 1208 р., 26 Nov Большой 884 -> 894 р.
(broken digits, checked against the same digits on the page).

«е» printed with a faint bar («Рсне» 6 Sept, «Дандснъ» 4 Feb, «вессло» 11 Feb): stored as е (RG 2026-12-29 "intended
letter e; the crossbars are faint"); 4 + 11 Feb edited here, 6 Sept already «Рене».

NOT edited here:
- Held for RG's final-stop question: stops after bare titles and scope lines.
- Apostrophe glyphs (’ v '): cosmetic, left as stored (as in earlier seasons).
- Scope lines stay in the title («1-е, 2-е, 3-е и 4-е д. оп. Африканка», «1-е д. оп. Орлеанская дѣва», «2-е д. бал. Золушка»).
- Unlabelled split cells (2, 16, 17 Feb) keep morning/evening as stored (RG 2026-10-29, rule-separated cells).
- Low confidence, volume check: «Brèvets» 12 Dec accent; «оп[.]» 3 Feb; 23 Apr Малый «Гимнъ» mark; 7 Feb, 21 Nov date stops.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1896-97.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1896-97_"

DATES = [
    ('p012', [1, 11, 21, 31, 41], '4 Мая. Воскрес.', '4 Воскрес.'),
    ('pair002', [1, 2, 29, 30, 31], '16 Августа. Пятница.', '16 Пятница.'),
    ('pair002', [87, 88, 89, 90, 99], '10 Вторникъ.', '10 Вторн.'),
    ('pair004', [7, 42, 43, 44, 45], '19 Четверг.', '19 Четвергъ.'),
    ('pair004', [21, 98, 99, 100, 101], '3 Четверг.', '3 Четвергъ.'),
    ('pair008', [1, 2, 3, 4, 5], '25 Октября. Пятница.', '25 Пятница.'),
    ('pair008', [11, 12, 13, 14, 15, 16, 17], '27 Воскресенье.', '27 Воскрес.'),
    ('pair008', [38, 39, 40, 41, 42], '1 Ноября. Пятн.', '1 Пятн.'),
    ('pair008', [48, 49, 50, 51, 52, 53, 54], '3 Воскресенье.', '3 Воскрес.'),
    ('pair008', [55, 56, 57, 58, 59], '4 Ноября. Понед.', '4 Понед.'),
    ('pair008', [70, 71, 72, 73, 74], '7 Четверг.', '7 Четвергъ.'),
    ('pair010', [7], '21 Четверг.', '21 Четвергъ.'),  # ъ printed; stop at the fold kept as stored (volume check)
    ('pair010', [8, 29, 30, 63, 85], '22 Пятница.', '22 Пятница'),
    # pair010 21 Nov «21 Четвергъ.»: stop at the fold shadow, not excludable; stored stop kept (volume check)
    ('pair012', [80, 81, 82, 83, 84, 85, 86], '15 Воскресенье.', '15 Воскрес.'),
    ('pair014', [1, 11, 12, 13, 14, 15], '19 Декабря. Четвергъ.', '19 Четвергъ.'),
    ('pair014', [5, 29, 30, 31, 32, 33, 34], '26 Четверг.', '26 Четвергъ.'),
    ('pair014', [9, 58, 59, 60, 61, 62, 63, 64, 65], '30 Понедѣльник.', '30 Понедѣльн.'),
    ('pair016', [34, 35, 36, 64, 65], '21 Вторн.', '21 Вторникъ.'),
    ('pair020', [45, 46, 47, 48, 49, 50, 51, 52, 53], '23 Воскресенье.', '23 Воскрес.'),
    ('pair020', [54, 55, 56, 57, 58], '2 Воскресенье', '2 Воскрес.'),
    ('pair020', [89, 90, 91, 92, 93], '9 Воскресенье.', '9 Воскрес.'),
    ('pair022', [17, 18, 19, 20, 58], '18 Втори.', '18 Вторн.'),
    ('pair022', [25, 26, 27, 28, 53], '20 Четверг.', '20 Четвергъ.'),
    ('pair024', [45, 46, 47, 48, 61], '3 Апрѣля. Четв.', '3 Четв.'),
]

WORKS = [
    ('pair002', 7, 'По кровавымъ слѣдамъ', 'genre', 'фарс.', 'фарсъ.'),
    ('pair002', 69, 'У страха глаза велики', 'genre', 'вод.', 'вод'),
    ('pair002', 96, 'По кровавымъ слѣдамъ', 'genre', 'фарс.', 'фарсъ.'),
    ('pair004', 11, 'По кровавымъ слѣдамъ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair004', 14, 'Левъ Гурычъ Синичкинъ', 'genre', 'вод.', 'вод'),
    ('pair004', 36, "Chez l'Avocat", 'work_title', "Chez l'Avocat", "Ches l'Avocat"),
    ('pair004', 57, 'Хрустальный башмачекъ', 'genre', 'бал.', 'бал'),
    ('pair004', 76, 'Бабушкины грѣшки', 'work_title', 'Бабушкины грѣшки', 'Бабушкины грѣшкя'),
    ('pair006', 24, 'Парики', 'genre', 'оперетта', 'оперетта.'),
    ('pair006', 61, 'Пашенька', 'genre', 'пьеса.', 'пьеса,'),
    ('pair006', 74, 'Орестей', 'work_title', 'Орестей', 'Орестейя'),
    ('pair008', 15, 'Дочь фараона', 'work_title', 'Дочь фараона', 'Дочь Фараона'),
    ('pair008', 24, 'Осенній вечеръ въ деревнѣ', 'work_title', 'Осенній вечеръ въ деревнѣ', 'Осенній вечѳръ въ деревнѣ'),
    ('pair008', 34, 'Пашенька', 'genre', 'пьеса', 'пьеса.'),
    ('pair008', 48, 'Конекъ-горбунокъ', 'genre', 'бал.', 'бал'),
    ('pair008', 56, 'Пашенька', 'genre', 'пьеса', 'пьеса.'),
    ('pair008', 65, 'Конекъ-горбунокъ', 'work_title', 'Конекъ-горбунокъ', 'Конекъ-горбуиокъ'),
    ('pair008', 105, 'Тщетная предосторожность', 'genre', 'бал.', 'бал'),
    ('pair010', 1, 'Безъ собаки быть бы дракѣ', 'genre', 'ш.', 'ш'),
    ('pair010', 62, 'Димитрій Самозванецъ', 'genre', 'драм. предст.', 'прам. предст.'),
    ('pair010', 78, 'Шапки', 'work_title', 'Шапки', 'Шашки'),
    ('pair010', 79, 'Кременской скрипачъ', 'work_title', 'Кременской скрипачъ', 'Кремонскій скрипачъ'),
    ('pair010', 85, 'Кременской скрипачъ', 'work_title', 'Кременской скрипачъ', 'Кремонскій скрипачъ'),
    ('pair012', 49, 'Иренъ', 'work_title', 'Иренъ', 'Ирэнъ'),
    ('pair012', 91, 'Я именинникъ', 'genre', 'карт.', 'ком.'),
    ('pair012', 101, 'Я именинникъ', 'genre', 'карт.', 'ком.'),
    ('pair014', 7, 'Viveurs', 'genre', 'pièce', 'pièce.'),
    ('pair014', 8, 'Viveurs', 'genre', 'pièce', 'pièce.'),
    ('pair014', 9, 'Viveurs', 'genre', 'pièce', 'pièce.'),
    ('pair014', 10, 'Viveurs', 'genre', 'pièce', 'pièce.'),
    ('pair014', 13, 'Предложеніе', 'genre', 'вод.', 'ш.'),
    ('pair014', 17, 'Сюрпризъ', 'genre', 'др. этюдъ', 'др. этюдъ.'),
    ('pair014', 21, 'Hamlet', 'genre', 'Trauerspiel', 'Trauerspiel.'),
    ('pair014', 76, 'Viveurs', 'genre', 'pièce', 'pièce.'),
    ('pair014', 82, 'Viveurs', 'genre', 'pièce', 'pièce.'),
    ('pair016', 41, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('pair016', 45, 'Пашенька', 'genre', 'пьеса', 'пьеса.'),
    ('pair016', 51, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('pair016', 54, 'Цѣна жизни', 'genre', 'вод.', 'др.'),
    ('pair016', 54, 'Месть Амура', 'genre', 'лир. сказка', 'лир. сказка.'),
    ('pair016', 55, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('pair016', 62, 'Месть Амура', 'genre', 'лир. сказка', 'лир. сказка.'),
    ('pair016', 64, 'Месть Амура', 'genre', 'лир. сказка', 'лир. сказка.'),
    ('pair018', 4, 'Le Roman chez la Portière', 'genre', 'vaud', 'vaud.'),
    ('pair018', 16, 'Demi-Soeurs', 'genre', 'com.', 'com,'),
    ('pair018', 28, 'Le Cachemire X-B-T', 'genre', 'com.', 'com'),
    ('pair018', 36, 'Le Roman chez la Portière', 'genre', 'vaud', 'vaud.'),
    ('pair018', 45, 'Месть Амура', 'genre', 'лир. сказка', 'лир. сказка.'),
    ('pair020', 7, 'Не поймалъ—не воръ', 'work_title', 'Не поймалъ—не воръ', 'Не пойманъ—не воръ'),
    ('pair020', 28, 'Эскларманда', 'work_title', 'Эскларманда', 'Эсклармонда'),
    ('pair022', 24, 'Le deux Gosses', 'genre', 'pièce', 'pièce.'),
    ('pair022', 32, 'Les deux Gosses', 'genre', 'pièce', 'pièce.'),
    ('pair024', 20, 'Фромонъ младшій и Рислеръ старшій', 'genre', 'пьеса', 'пьеса.'),
    ('pair024', 28, 'Viveurs', 'genre', 'pièce', 'pièce.'),
    ('pair024', 57, 'Я имениникъ', 'work_title', 'Я имениникъ', 'Я имепинникъ'),
    ('pair024', 60, 'Признаки горя', 'work_title', 'Признаки горя', 'Призраки горя'),
    ('pair002', 86, 'Безчестные', 'work_title', 'Безчестные', 'Везчестные'),  # 9 Sept Мих.: «В» printed (misprint), checked by Claude
    ('pair002', 86, 'Хоть тресни, а женись!', 'work_title', 'Хоть тресни, а женись!', 'Хоть тресни, а женись'),  # 9 Sept Мих.: no «!» printed
    ('pair004', 59, 'Ночное', 'work_title', 'Ночное', 'Ночпое'),  # 23 Sept Алекс.: «п» printed (misprint), checked by Claude
    ('pair020', 2, 'Венеціанскій купецъ', 'work_title', 'Венеціанскій купецъ', 'Венеціанскій купепъ'),  # 18 Feb Алекс.: «п» printed, no descender (misprint), checked by Claude
    ('pair018', 7, 'Я именинникъ', 'work_title', 'Я именинникъ', 'Я имениниикъ'),  # 2 Feb Малый evening: misprint, checked by Claude (as on 2 Jan)
    ('pair024', 13, 'Фромонъ младшій и Рислеръ старшій', 'genre', 'пьеса', 'пьеса.'),  # 17 Apr Алекс.: stop after the genre printed
    # RG 2026-12-29 "intended letter e; the crossbars are faint": «е» with an unprinted bar stored as е (6 Sept «Рене» already so)
    ('pair018', 27, 'Жоржъ Дандснъ', 'work_title', 'Жоржъ Дандснъ', 'Жоржъ Данденъ'),  # 4 Feb Малый
    ('pair018', 75, 'Кому вессло живется', 'work_title', 'Кому вессло живется', 'Кому весело живется'),  # 11 Feb Малый
]

REMOVE = [
]

APPEND = [
    ('pair018', 8, ['Le Paradis'], {'work_title': 'De 1 h. à 3 h.', 'genre': 'com.'}),  # 2 Feb Мих. (printed 2nd)
]

INSERT = [
    ('pair012', 33, 0, ['Идеальная жена', 'Благодѣтельный брюзга'], {'work_title': 'Гимнъ', 'genre': None}),  # 6 Dec Мих. evening (printed 1st)
]

CELL = [
    ('pair002', 5, 'receipts_text', '625 р. 79 к.', '625 р. 79 к'),
    ('pair002', 87, 'receipts_text', '2485 р. 25 к.', '2485 р. 25 к'),
    ('pair004', 30, 'receipts_text', '3607 р. 30 к.', '3607 р. 30 к'),
    ('pair006', 30, 'receipts_text', '1238 р. 58 к.', '1208 р. 58 к.'),
    ('pair006', 66, 'receipts_text', '3557 р.', '3557 р. — к.'),
    ('pair006', 87, 'receipts_text', '902 р.', '902 р. — к.'),
    # pair008 s4 note dropped: «1-е, 2-е, 3-е и 4-е д. оп.» stays in the title with «Африканка» (scope-line convention)
    ('pair008', 61, 'receipts_text', '1243 р. 30 к.', '1243 р. 30 к'),
    ('pair008', 82, 'annotation', 'Bénéfice de M-lle Ratcliff', 'Bénéfice de M-lle Ratcliff.'),
    ('pair008', 86, 'receipts_text', '669 р. 72 к.', '669 р. 72 к'),
    ('pair008', 104, 'receipts_text', '920 р. 75 к.', '920 р. 75 к'),
    ('pair010', 36, 'receipts_text', '884 р. 46 к.', '894 р. 46 к.'),
    ('pair010', 65, 'annotation', 'Спектакль въ память Императрицы Екатерины II', 'Спектакль въ память Императрицы Екатерины II.'),
    ('pair012', 28, 'annotation', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair012', 30, 'annotation', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair012', 32, 'annotation', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair012', 34, 'annotation', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair012', 36, 'annotation', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair012', 54, 'receipts_text', '1247 р.', '1247 р. — к.'),
    ('pair012', 62, 'receipts_text', '729 р.', '729 р. — к.'),
    ('pair012', 72, 'receipts_text', '633 р.', '633 р. — к.'),
    ('pair012', 89, 'receipts_text', '842 р.', '842 р. — к.'),
    ('pair016', 54, 'annotation', None, 'Бенефисъ г-жи Савиной.'),
    ('pair018', 8, 'annotation', 'De 1 h. à 3 h., com.', None),
    ('pair018', 18, 'receipts_text', '3702 р. 30 к.', '3702 р. 30 к'),
    ('pair018', 33, 'receipts_text', '1470 р. 41 к.', '1470 р. 41 к'),
    ('pair020', 14, 'annotation', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній'),
    ('pair020', 16, 'annotation', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній.', 'Безплатные спектакли для воспитанниковъ учебныхъ заведеній'),
    # pair024 s78 «библіотеки - читальни»: spacing round the hyphen is justification, not decidable; kept
    ('pair004', 58, 'receipts_text', '3593 р. 30 к.', '3593 р, 30 к.'),  # 23 Sept Мар.: comma after р (tail), checked by Claude
    ('pair004', 83, 'receipts_text', '1134 р. 27 к.', '1134 р, 27 к.'),  # 29 Sept Алекс.: comma after р
    ('pair024', 37, 'annotation', 'Гимнъ.', 'Гимнъ'),  # 23 Apr Алекс.: no stop printed
]

DASH = [
    ('pair004', 'Малый.', '21 Суббота.', 'unspecified'),
    ('pair004', 'Малый.', '28 Суббота.', 'unspecified'),
    ('pair014', 'Большой.', '28 Суббота.', 'evening'),
    ('pair016', 'Александринскій.', '11 Суббота.', 'unspecified'),
    ('pair016', 'Малый.', '11 Суббота.', 'unspecified'),
    ('pair016', 'Александринскій.', '18 Суббота', 'unspecified'),
    ('pair016', 'Малый.', '18 Суббота', 'unspecified'),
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
