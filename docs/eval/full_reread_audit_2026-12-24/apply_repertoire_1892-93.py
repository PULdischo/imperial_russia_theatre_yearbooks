"""Full re-read audit, Repertoire 1892-93: every item that needs no ruling (findings.md, "Repertoire 1892-93").

RG 2026-12-29: "Yes, start 1892-93" (same method as 1890-91 and 1891-92). Two blind readers read all 12 spreads
(outputs/full_reread_audit_2026-12-24/repertoire/reads); every disagreement with the stored text was zoomed on the scan
by Claude (outputs/full_reread_audit_2026-12-24/repertoire/images; a finding aid, not RG's reading). Every value below
changes to the printed form. Standing rules applied, not new ones: date_text as printed, month from the running head
(RG "Yes, as printed", 1890-91 group 5); misprints kept verbatim in raw (RG 2026-12-24), so «фараопа», «монстою»,
«raisonable», «Benéfice» stay as printed. Values the scan hides at the binding fold keep RG's Binding Fold Log reading.
Row order and event ids are unchanged (on every 1892-93 page event id = raw position, checked 2026-12-29); added works go
at the END of their own cell's works list, as in 1891-92. Every edit asserts the stored value first, so a re-run reports
"already" instead of editing twice.

NOT edited here:
- RG's input needed: 26 Aug and 11 Apr date_text (month added, weekday end hidden at the fold); 16 Mar Мих.
  «Les Amants l gitimes» (a missing é, like 1891-92's «Les Ou riers»).
- Held for RG's final-stop question (1890-91, "Not now"): stops after a bare title or a scope line
  («Гимнъ.», «Сцена г. Горбунова.», «...Дочь фараона.», «...Зорайя.», «Симфоническій концертъ.», «...поэмѣ.»).
- Volume-check list (scan too faint): 6 Dec Малый «Синичкинъ» or «Сиппчкинъ»; 14 Dec Мих. 1221 or 1224 р.;
  3 Jan Алекс. «Ісаннъ»/14 Dec Большой «Іоаннъ» (broken о?); 27 Oct date stop; 18 Mar Мих. «640 р. 37 к» stop;
  31 Mar Мих. «ком» stop; 27 Jan Малый note's final stop (lower half hidden at the fold).
- Not representable in title + genre: 31 Jan Большой «Конекъ-горбунокъ. бал.» (stop for comma) and 25 Apr Большой
  «Робертъ и Бертрамъ бал.» (no comma).

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1892-93.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1892-93_"

# date_text: page, 1-based positions (every session of the date row), stored, printed
DATES = [
    ("pair002", [1, 2, 3, 4, 5], "16 Августа. Воскр.", "16 Воскр."),          # month from the running head
    ("pair002", [21, 22, 23, 24, 25], "20 Четверг.", "20 Четвергъ."),
    ("pair002", [51, 52, 53, 54, 55], "27 Августа. Четвергъ.", "27 Четвергъ."),  # «Чет» at the fold, «вергъ.» visible
    ("pair002", [56, 57, 58, 59, 60], "30 Августа. Воскр.", "30 Воскр."),
    ("pair002", [61, 62, 63, 64, 65], "31 Августа. Понед.", "31 Понед."),
    ("pair002", [66, 67, 68, 69, 70], "1 Сентября. Вторн.", "1 Вторн."),
    ("pair008", [7, 8, 9, 37, 38], "24 Октября. Суббота.", "24 Суббота."),
    ("pair008", [10, 11, 12, 39, 40, 41], "25 Октября. Воскрес.", "25 Воскрес."),
    ("pair008", [13, 14, 15, 42, 43], "26 Октября. Понед.", "26 Понед."),
    ("pair008", [16, 17, 18, 44, 45], "27 Октября. Вторникъ", "27 Вторникъ"),   # no stop seen (speck; volume check)
    ("pair008", [19, 20, 21, 46, 47], "28 Октября. Среда.", "28 Среда."),
    ("pair008", [22, 23, 24, 48, 49], "29 Октября. Четвергъ.", "29 Четвергъ."),
    ("pair008", [28, 29, 30, 50, 51], "30 Октября. Пятница.", "30 Пятница."),
    ("pair008", [31, 32, 33, 52, 53], "31 Октября. Суббота.", "31 Суббота."),
    ("pair008", [1, 2, 3, 54, 55, 56], "1 Ноября. Воскр.", "1 Воскр."),
    ("pair008", [4, 5, 6, 57, 58], "2 Ноября. Понед.", "2 Понед."),
    ("pair008", [25, 26, 27, 59, 60], "3 Ноября. Вторникъ.", "3 Вторникъ."),
    ("pair008", [34, 35, 36, 61, 62], "4 Ноября. Среда.", "4 Среда."),
    ("pair008", [63, 64, 65, 66, 67], "5 Ноября. Четвергъ.", "5 Четвергъ."),
    ("pair008", [68, 69, 70, 71, 72], "6 Ноября. Пятница.", "6 Пятница."),
    ("pair008", [73, 74, 75, 76, 77], "7 Ноября. Суббота.", "7 Суббота."),
    ("pair008", [78, 79, 80, 81, 82, 83], "8 Ноября. Воскресенье.", "8 Воскрес."),
    ("pair008", [84, 85, 86, 87, 88], "9 Ноября. Понед.", "9 Понед."),
    ("pair008", [89, 90, 91, 92, 93], "10 Ноября. Вторникъ.", "10 Вторникъ."),
    ("pair008", [94, 95, 96, 97, 98], "11 Ноября. Среда.", "11 Среда."),
    ("pair008", [99, 100, 101, 102, 103], "12 Ноября. Четвергъ.", "12 Четвергъ."),
    ("pair010", [26, 27, 54], "24 Вторник.", "24 Вторникъ."),
    ("pair010", [30, 32, 56], "26 Четвер.", "26 Четвергъ."),
    ("pair012", [93, 94, 95, 96, 97], "22 Вторникъ.", "22 Вторникъ"),
    ("pair014", [1, 2, 75, 76, 86, 87, 101, 112, 113], "29 Вторн.", "29 Вторникъ."),
    ("pair014", [9, 10, 82, 95, 96, 106, 120, 121], "3 Воскресенье.", "3 Воскрес."),
    ("pair014", [32, 33, 34, 35, 36, 37], "10 Воскресенье.", "10 Воскрес."),
    ("pair016", [1, 2, 3, 4, 5], "17 Воскресенье", "17 Воскрес"),
    ("pair016", [16, 17, 18, 19, 20], "20 Среда", "20 Среда."),
    ("pair016", [21, 22, 23, 24, 25], "21 Четвергъ", "21 Четвергъ."),
    ("pair016", [26, 27, 28, 29, 30], "22 Пятница", "22 Пятн."),
    ("pair016", [31, 32, 33, 34, 35], "23 Суббота", "23 Суббота."),
    ("pair016", [36, 37, 38, 39, 40, 41], "24 Воскресенье", "24 Воскресенье."),
    ("pair016", [52, 53, 54, 55, 56], "27 Среда", "27 Среда."),
    ("pair016", [67, 68, 69, 70, 71], "30 Суббота", "30 Суббота."),
    ("pair016", [72, 73, 74, 75, 76, 77, 78, 79], "31 Воскресенье", "31 Воскрес."),
    ("pair016", [80, 81, 82, 83, 84, 85, 86], "1 Понед.", "1 Пон."),
    ("pair016", [87, 88, 89, 90, 91, 92, 93, 94, 95], "2 Вторникъ", "2 Вторникъ."),
    ("pair016", [96, 97, 98, 99, 100, 101, 102, 103], "3 Среда", "3 Среда."),
    ("pair016", [104, 105, 106, 107, 108, 109, 110, 111, 112, 113], "4 Четвергъ", "4 Четвергъ."),
    ("pair016", [114, 115, 116, 117, 118, 119, 120, 121, 122], "5 Пятница", "5 Пятница."),
    ("pair018", [10, 47, 48, 49, 50, 51, 52, 53, 54], "6 Февраля. Суббота.", "6 Суббота."),
    ("pair018", [5, 69, 70, 71, 94], "18 Четверг.", "18 Четвер."),
    ("pair018", [12, 13, 14, 15, 16], "24 Среда", "24 Среда."),
    ("pair018", [17, 18, 19, 20, 21], "25 Четвергъ", "25 Четвергъ."),
    ("pair018", [22, 23, 24, 25, 26], "26 Пятница", "26 Пятница."),
    ("pair018", [27, 28, 29, 30, 31], "27 Суббота", "27 Суббота."),
    ("pair018", [32, 33, 34, 35, 36], "28 Воскресенье", "28 Воскрес."),
    ("pair018", [42, 43, 44, 45, 46], "3 Среда", "3 Среда."),
    ("pair020", [1, 2, 3, 4, 5], "4 Четвергъ", "4 Четвергъ."),
    ("pair020", [6, 7, 8, 9, 10], "5 Пятница", "5 Пятница."),
    ("pair020", [11, 12, 13, 14, 15], "6 Суббота", "6 Суббота."),
    ("pair020", [16, 17, 18, 19, 20], "7 Воскресенье", "7 Воскрес."),
    ("pair020", [26, 27, 28, 29, 30], "9 Вторникъ", "9 Вторникъ."),
    ("pair020", [31, 32, 33, 34, 35], "10 Среда", "10 Среда."),
    ("pair020", [36, 37, 38, 39, 40], "11 Четвергъ", "11 Четвер."),
    ("pair020", [41, 42, 43, 44, 45], "12 Пятница", "12 Пятница."),
    ("pair022", [66, 67, 68, 69, 70], "2 апрѣля.", "2 Пятница."),                # month from the running head
    ("pair022", [56, 57, 58, 59, 60], "20 Вторникъ.", "20 Вторникъ"),
    ("pair024", [11, 12, 13, 14, 15], "24 Суббота.", "24 Суббот."),
    ("pair024", [51, 52, 53, 54, 55], "3 Мая Понедѣльникъ.", "3 Понедѣльн."),
]

# works: page, position, title of the work (as stored), field, stored value, printed value
WORKS = [
    ("pair002", 5, "Заварила кашу—расхлебывай", "genre", "фарсъ", "фарсъ."),                  # 16 Aug Малый
    ("pair002", 70, "Заварила кашу—расхлебывай", "genre", "фарсъ", "фарсъ."),                 # 1 Sep Малый
    ("pair004", 50, "Заварила кашу—расхлебывай", "genre", "фарсъ", "фарсъ."),                 # 22 Sep Малый
    ("pair004", 47, "Отъ преступленія въ преступленію", "work_title",
     "Отъ преступленія въ преступленію", "Отъ преступленія къ преступленію"),                  # 22 Sep Алекс.
    ("pair006", 69, "Отъ преступленія въ преступленію", "work_title",
     "Отъ преступленія въ преступленію", "Отъ преступленія къ преступленію"),                  # 16 Oct Алекс.
    ("pair004", 49, "Послѣдній день Вельсаруссура", "work_title",
     "Послѣдній день Вельсаруссура", "Послѣдній день Бельсаруссура"),                          # 22 Sep Большой
    ("pair006", 7, "Моцартъ и Сальери", "genre", "сц.", "сц"),                                 # 4 Oct Алекс. утро
    ("pair006", 98, "Тэте-а-тэте", "work_title", "Тэте-а-тэте", "Tête-à-tête"),                # 21 Oct Мих.
    ("pair008", 2, "1-я к. 3-го д. бал. Дочь фараона.", "work_title",
     "1-я к. 3-го д. бал. Дочь фараона.", "1-я к. 3-го д. бал. Дочь фараопа."),                # 1 Nov Мар.: misprint
    ("pair008", 22, "Лозигринъ", "work_title", "Лозигринъ", "Лоэнгринъ"),                      # 29 Oct Большой
    ("pair008", 45, "Заварила кашу-расхлебывай", "work_title",
     "Заварила кашу-расхлебывай", "Заварила кашу—расхлебывай"),                                # 27 Oct Малый: dash
    ("pair008", 56, "Заварила кашу-расхлебывай", "work_title",
     "Заварила кашу-расхлебывай", "Заварила кашу—расхлебывай"),                                # 1 Nov Малый: dash
    ("pair008", 60, "Продѣлки Скапена", "genre", "ком.", "ком"),                               # 3 Nov Малый
    ("pair010", 85, "Графъ де Ризоръ", "work_title", "Графъ де Ризоръ", "Графъ де Ризооръ"),   # 21 Nov Малый утро: misprint
    ("pair010", 102, "У Фонвизина", "genre", "пров.", "прол."),                                # 1 Dec Большой
    ("pair012", 49, "Азъ и Фертъ", "work_title", "Азъ и Фертъ", "Азъ и фертъ"),                # 13 Dec Алекс. веч.
    ("pair012", 56, "Іоаннъ Лейденскій", "genre", "оп.", "оп"),                                # 14 Dec Большой
    ("pair012", 57, "Марія Шотландская", "genre", "др.", "др"),                                # 14 Dec Малый
    ("pair012", 63, "Щелкунчикъ", "genre", "бал.", "бал"),                                     # 16 Dec Мар.
    ("pair014", 6, "Заварила кашу — расхлебывай", "work_title",
     "Заварила кашу — расхлебывай", "Заварила кашу—расхлебывай"),                              # 31 Dec Малый веч.
    ("pair014", 6, "Заварила кашу—расхлебывай", "genre", "фарсъ", "фарсъ."),
    ("pair014", 7, "Шато-инкемъ", "work_title", "Шато-инкемъ", "Шато-икемъ"),                  # 1 Jan Малый
    ("pair014", 13, "Шато-инкемъ", "work_title", "Шато-инкемъ", "Шато-икемъ"),                 # 4 Jan Малый веч.
    ("pair014", 23, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                # 8 Jan Мар.
    ("pair014", 38, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                # 11 Jan
    ("pair014", 48, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                # 13 Jan
    ("pair014", 53, "Эскларманда", "work_title", "Эскларманда", "Эсклармонда"),                # 14 Jan
    ("pair014", 40, "Не бывать бы счастью", "work_title",
     "Не бывать бы счастью", "Не бывать бы счастью..."),                                       # 11 Jan Мих.
    ("pair014", 124, "Не бывать бы счастью", "work_title",
     "Не бывать бы счастью", "Не бывать бы счастью..."),                                       # 6 Jan Алекс.
    ("pair024", 23, "Не бывать бы счастью..", "work_title",
     "Не бывать бы счастью..", "Не бывать бы счастью..."),                                     # 26 Apr Мих.
    ("pair014", 44, "Макаръ Алексѣевичъ Губкинъ", "genre", "оперетта", "опер."),               # 12 Jan Алекс.
    ("pair014", 51, "Кольцо любви", "genre", "феерія", "феерія."),                             # 13 Jan Большой
    ("pair016", 83, "Кольцо любви", "genre", "феерія", "феерія."),                             # 1 Feb Большой утро
    ("pair022", 64, "Кольцо любви", "genre", "феерія", "феерія."),                             # 21 Apr Большой
    ("pair016", 10, "Иренъ", "work_title", "Иренъ", "Ирэнъ"),                                  # 18 Jan Малый
    ("pair016", 25, "Иренъ", "work_title", "Иренъ", "Ирэнъ"),                                  # 21 Jan
    ("pair016", 79, "Иренъ", "work_title", "Иренъ", "Ирэнъ"),                                  # 31 Jan веч.
    ("pair016", 95, "Иренъ", "work_title", "Иренъ", "Ирэнъ"),                                  # 2 Feb веч.
    ("pair018", 62, "Иранъ", "work_title", "Иранъ", "Ирэнъ"),                                  # 7 Feb веч.
    ("pair024", 25, "Иренъ", "work_title", "Иренъ", "Ирэнъ"),                                  # 26 Apr
    ("pair024", 75, "Иренъ", "work_title", "Иренъ", "Ирэнъ"),                                  # 9 May
    ("pair016", 12, "Сѣти Фенины", "work_title", "Сѣти Фенины", "Сѣти Фенизы"),                # 19 Jan Алекс.
    ("pair016", 74, "Сѣти Фенины", "work_title", "Сѣти Фенины", "Сѣти Фенизы"),                # 31 Jan Алекс. веч.
    ("pair022", 68, "Сѣти Фенины", "work_title", "Сѣти Фенины", "Сѣти Фенизы"),                # 2 Apr Мих.
    ("pair016", 17, "Плата тою же монетою", "work_title",
     "Плата тою же монетою", "Плата тою же монстою"),                                          # 20 Jan Алекс.: misprint
    ("pair016", 107, "Плата тою же монетою", "work_title",
     "Плата тою же монетою", "Плата тою же монетой"),                                          # 4 Feb Алекс. веч.
    ("pair016", 41, "Свои люди — сочтемся", "work_title",
     "Свои люди — сочтемся", "Свои люди—сочтемся"),                                            # 24 Jan Малый
    ("pair016", 43, "Женихъ изъ долгового отдѣленія", "work_title",
     "Женихъ изъ долгового отдѣленія", "Женихъ изъ долговаго отдѣленія"),                      # 25 Jan Алекс.
    ("pair016", 51, "Заварила кашу — расхлебывай", "work_title",
     "Заварила кашу — расхлебывай", "Заварила кашу—расхлебывай"),                              # 26 Jan Малый (dash visible)
    ("pair016", 86, "Шато-нисемъ", "work_title", "Шато-нисемъ", "Шато-икемъ"),                 # 1 Feb Малый веч.
    ("pair018", 56, "Увертюра и 3-е д. оп. Русланъ и Людмила", "work_title",
     "Увертюра и 3-е д. оп. Русланъ и Людмила", "Уверт. и 3-е д. оп. Русланъ и Людмила"),      # 7 Feb Мар. веч.
    ("pair018", 81, "Гибель Фауста", "genre", "драм. легенда", "драм. легенда."),              # 15 Feb Мар.
    ("pair018", 84, "Гибель Фауста", "genre", "драм. легенда", "драм. легенда."),              # 17 Feb Мар.
    ("pair020", 55, "L'Anglais ou le Fou raisonnable", "work_title",
     "L'Anglais ou le Fou raisonnable", "L'Anglais ou le Fou raisonable"),                     # 13 Mar Мих.: misprint, visible
    ("pair022", 5, "Заварила кашу—расхлебывай", "genre", "фарсъ", "фарсъ."),                  # 9 Apr Малый
    ("pair022", 32, "Общество поощренія скуки", "genre", "ком.", "ком"),                       # 15 Apr Алекс.
    ("pair022", 53, "По бабушкиному завѣщанію", "genre", "ком.", "ком"),                       # 19 Apr Мих.
    ("pair022", 60, "Шато-иксемъ", "work_title", "Шато-иксемъ", "Шато-икемъ"),                 # 20 Apr Малый
    ("pair022", 65, "Шато-иксемъ", "work_title", "Шато-иксемъ", "Предложеніе"),                # 21 Apr Малый: wrong work
    ("pair022", 65, "Предложеніе", "genre", "ком.", "ш."),
    ("pair022", 77, "Трактирщица", "genre", "ком. Дивертис.", "ком."),                         # 4 Apr Алекс. утро: split
    ("pair022", 89, "Mam'zelle Nitouche", "genre", "com.-vaud.", "com -vaud."),                # 6 Apr Мих.
    ("pair022", 98, "Перемелется — мука будетъ", "work_title",
     "Перемелется — мука будетъ", "Перемелется—мука будетъ"),                                  # 8 Apr Алекс.
    ("pair024", 42, "Простушка и воспитанная", "genre", "вод.", "вод"),                        # 30 Apr Алекс.
]

# missing works, appended at the END of the cell's works list (printed position in the comment)
APPEND = [
    ("pair008", 60, ["Продѣлки Скапена"], {"work_title": "Перекати-поле", "genre": "карт."}),        # 3 Nov Малый (printed 1st)
    ("pair014", 60, ["Игроки", "Двѣ сцены изъ поэмы Мертвыя души"],
     {"work_title": "Женитьба", "genre": "ком."}),                                                     # 15 Jan Мих. (printed 1st)
    ("pair022", 77, ["Трактирщица", "По бабушкиному завѣщанію"],
     {"work_title": "Дивертис.", "genre": None}),                                                      # 4 Apr Алекс. (printed 2nd)
]

# cell-level fields: page, position, field, stored, printed
CELL = [
    ("pair002", 91, "receipts_text", "2334 р. 95 к.", "2334 р. 95 н."),        # 8 Sep Мар.: misprint
    ("pair004", 21, "receipts_text", "2948 р.", "2948 р. 70 к."),               # 17 Sep Мар.
    ("pair004", 37, "receipts_text", "1592 р. 34 к.", "1592 р 34 к."),          # 20 Sep Алекс.
    ("pair004", 54, "receipts_text", "533 р. 67 к.", "533 р 67 к."),            # 23 Sep Большой
    ("pair004", 63, "receipts_text", "1495 р. 50 к.", "1425 р. 50 к."),         # 25 Sep Мих.
    ("pair006", 10, "receipts_text", "2332 р. 8 к.", "2322 р. 8 к."),           # 4 Oct Большой
    ("pair006", 46, "receipts_text", "1185 р. 54 к.", "1185 р 54 к."),          # 11 Oct Большой
    ("pair006", 105, "receipts_text", "1287 р. 30 к.", "1287 р. 36 к."),        # 22 Oct Малый
    ("pair008", 12, "receipts_text", "705 р. 5 к.", "705 р. 5 к"),              # 25 Oct Мих.
    ("pair008", 43, "receipts_text", "853 р. 52 к.", "852 р. 52 к."),           # 26 Oct Малый
    ("pair008", 49, "receipts_text", "849 р. 91 к.", "849 р 91 к."),            # 29 Oct Малый
    ("pair010", 18, "receipts_text", "706 р. 95 к.", "706 р. 95 к"),            # 2 Dec Малый
    ("pair010", 39, "receipts_text", "1153 р. 31 к.", "1153 р. 31 к"),          # 30 Nov Малый
    ("pair010", 97, "receipts_text", "1856 р. 59 к.", "1856 р. 50 к."),         # 28 Nov Мих.
    ("pair012", 18, "receipts_text", "418 р. 22 к.", "418 р 22 к."),            # 7 Dec Алекс.
    ("pair012", 40, "receipts_text", "1535 р. 5 к.", "1535 р. 5 к"),            # 11 Dec Большой
    ("pair012", 64, "receipts_text", "1009 р. 29 к.", "1009 р 29 к."),          # 16 Dec Алекс.
    ("pair012", 68, "receipts_text", "2953 р. 20 к.", "2953 р. 20 к"),          # 17 Dec Мар.
    ("pair012", 74, "receipts_text", "980 р. 41 к.", "980 р. 44 к."),           # 18 Dec Алекс.
    ("pair014", 13, "receipts_text", "582 р. 85 к.", "982 р. 85 к."),           # 4 Jan Малый веч.
    ("pair014", 34, "receipts_text", "1660 р. — к.", "1660 р."),                # 10 Jan Алекс. веч.
    ("pair014", 43, "receipts_text", "4122 р. 50 к.", "4122 р. 90 к."),         # 12 Jan Мар.
    ("pair014", 60, "receipts_text", "1672 р. — к.", "1672 р."),                # 15 Jan Мих.
    ("pair014", 74, "receipts_text", "2916 р. 70 к.", "2946 р. 70 к."),         # 28 Dec Мар. веч. (broken 4)
    ("pair014", 84, "receipts_text", "1674 р. 10 к.", "1674 р. 10 к"),          # 27 Dec Алекс. веч.
    ("pair014", 88, "receipts_text", "683 р. 69 к.", "683 р 69 к."),            # 30 Dec Алекс. утро
    ("pair014", 103, "receipts_text", "1267 р. 92 к.", "1267 р 92 к."),         # 31 Dec Мих.
    ("pair016", 14, "receipts_text", "1198 р. 8 к.", "1198 р 8 к."),            # 19 Jan Большой
    ("pair022", 15, "receipts_text", "783 р. 9 к.", "783 р 9 к."),              # 11 Apr Малый: RG's Binding Fold Log card
    ("pair012", 29, "annotation", "Bénéfice de M-me Paul Deshayes.", "Bénéfice de M-me Paul Deshayes"),  # 9 Dec Мих.
    ("pair014", 29, "annotation", "Bénéfice de M-r Andrieu", "Benéfice de M-r Andrieu."),               # 9 Jan Мих.: misprint
    ("pair014", 64, "annotation", "Bénéfice de M-r Dumény", "Bénéfice de M-r Dumény."),                 # 16 Jan Мих.
    ("pair014", 105, "annotation", "Bénéfice de M-lle R. Bruck", "Bénéfice de M-lle R. Bruck."),        # 2 Jan Мих.
    ("pair016", 33, "annotation", "Bénéfice de M-r Joumard", "Bénéfice de M-r Joumard."),               # 23 Jan Мих.
    ("pair016", 69, "annotation", "Bénéfice de M-lle Josset", "Bénéfice de M-lle Josset."),             # 30 Jan Мих.
    ("pair020", 14, "annotation", "Bénéfice de M-r Lagrange", "Bénéfice de M-r Lagrange."),             # 6 Mar Мих.
    ("pair020", 74, "annotation", "Генеральная репетиция концерта въ пользу инвалидовъ.",
     "Генеральная репетиція концерта въ пользу инвалидовъ."),                                            # 17 Mar Мар.
    ("pair016", 56, "annotation", None, "Бенефисъ г. Садовскаго"),   # 27 Jan Малый: lower half at the fold; stop unseen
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

if "--write" in sys.argv and n:
    for p, d, fmt in pages.values():
        p.write_text(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2], encoding="utf-8")
print(n, "edited,", already, "already;", len(pages), "pages,", "WROTE" if "--write" in sys.argv else "DRY RUN", RAW)
