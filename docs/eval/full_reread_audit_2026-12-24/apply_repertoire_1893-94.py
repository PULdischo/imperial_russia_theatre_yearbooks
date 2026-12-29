"""Full re-read audit, Repertoire 1893-94: every item that needs no ruling (findings.md, "Repertoire 1893-94").

RG 2026-12-29: "first commit and push, then do the two-season batch" (1893-94 + 1894-95, same method as 1890-91 to
1892-93). Two blind readers read all 12 spreads (outputs/full_reread_audit_2026-12-24/repertoire/reads); every
difference from the stored text was zoomed on the scan by checker agents and the doubtful, one-reader, ballet and
fold cells again by Claude (crops in outputs/full_reread_audit_2026-12-24/repertoire/check; finding aids, not RG's
reading). Every value below changes to the printed form. Standing rules, not new ones: date_text as printed, month only
in the running head (RG "Yes, as printed", 1890-91 group 5); misprints kept verbatim in raw (RG 2026-12-24), aliases
keep their works («Горячсе», «Жепихъ», «Гопи», «Сипичкинъ»); values the scan hides at the binding fold keep RG's
Binding Fold Log reading (all 26 fold receipts on this season's pages match it); unlabelled single cells are the
unspecified session (RG 2026-10-12); closed sessions recorded verbatim as dash cells (RG 2026-12-29). Row order and
event ids are unchanged; added works and dash cells go at the END. Every edit asserts the stored value first.

NOT edited here:
- RG's call: «Сцена г. Горбунова.» as a work or a note (stored as a work on 15 Oct, 24 Jan, 3 Feb, 10 + 16 Feb).
- Held for RG's final-stop question (1890-91, "Not now"): stops after bare titles and scope lines («Гимнъ.»,
  «...Димитрій Донской.», «...Приказъ короля.», «...Русланъ и Людмила.», «Сцена г. Горбунова.» etc.).
- «Le Revenart» (21 Oct Мих.): one checker read r for n, possibly damaged type; kept «Revenant», volume check.
- Printed order: 17 Feb Большой prints «Антрактъ къ 4-му д. оп. Мазепа.» first; stored last (reordering moves
  performance positions; logged, not changed).
- Volume-check list (scan too faint or hidden): 2 Nov Мих. 1200 р. (digits in the fold; no Fold Log card); 1 Feb date
  speck after «1»; 10 Oct Малый «Сипичкинъ»/«Синичкинъ»; 29 Apr Алекс. «истукапъ»/«истуканъ»; 12 Nov Мих. «ком,»;
  2 Nov Мих. «Flipote, com,»; 8 Dec Мар. «оп,»; 6 Dec Мар. «оп» stop; 30 Jan Мих. «d`Horace»; 1 Dec Алекс.
  «908 р.95 к.» spacing; 13 Feb Алекс. evening second line (in the fold).
- Fold-hidden, kept: 27 Aug, 23 Sep, 13 Oct, 22 Nov, 13 Feb, 8 Mar, 29 Mar, 27 Apr receipts (RG's cards); dates
  «27 Пятни…», «23 Чет…», «13 Сред…», «22 По…», «13 Воскр…», «29 Втор…» (consistent with the visible letters).

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1893-94.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1893-94_"

DATES = [
    ('pair004', [51, 52, 53, 54, 55], '24 Пятн.', '24 Пятница.'),
    ('pair008', [21, 22, 23, 74, 81, 82], '24 Октября. Воскрес.', '24 Воскрес.'),
    ('pair008', [33, 34, 35, 78, 86], '28 Четвергь.', '28 Четвергъ.'),
    ('pair008', [66, 68, 69, 71, 99], '8 Понедѣльникъ.', '8 Понедѣльн.'),
    ('pair010', [25, 26, 27, 28, 80], '18 Четверг.', '18 Четвергъ.'),
    ('pair010', [55, 57, 58, 87], '25 Четверг.', '25 Четвергъ.'),
    ('pair012', [23, 24, 25, 44, 67], '3 Декабря. Пятница.', '3 Пятница.'),
    ('pair014', [16, 17, 18, 19, 20, 21, 22, 23], '28 Вторникъ.', '28 Вторн.'),  # checked rows [16, 17, 18, 19, 22, 23]; every session of the row
    ('pair014', [70, 71, 72, 73, 74, 75, 76], '4 Вторникъ.', '4 Вторникъ'),  # checked rows [70, 71, 72, 75, 76]; every session of the row
    ('pair016', [29, 30, 31, 32, 102], '20 Четверг.', '20 Четвергъ.'),
    ('pair016', [50, 51, 52, 53, 92], '25 Вторник.', '25 Вторникъ.'),  # checked rows [50, 52, 92]; every session of the row
    ('pair016', [65], '30 Воскр.', '30 Воскрес.'),
    ('pair018', [22, 74, 75, 76, 77, 97, 98, 99], '21 Понедѣльникъ.', '21 Понедѣльн.'),
    ('pair018', [24, 25, 40, 41, 82], '4 Февраля. Пятница.', '4 Пятница.'),
    ('pair020', [19, 20, 21, 22, 23, 24, 25, 26, 27], '25 Пятн.', '25 Пятница.'),
    ('pair020', [68, 69, 70, 71, 72], '10 Четвергъ.', '10 Четвергъ'),
    ('pair020', [73, 74, 75, 76, 77], '11 Пятница.', '11Пятница.'),
    ('pair020', [83, 84, 85, 86, 87], '13 Воскресенье.', '13 Воскрес.'),
    ('pair022', [20, 21, 22, 23, 24], '24 Четвергъ.', '24Четвергъ.'),
    ('pair022', [80, 81, 82, 83, 84], '5 Вторн.', '5 Вторникъ.'),
    ('pair022', [95, 96, 97, 98, 99], '8 Пятн.', '8 Пятница.'),
    ('pair024', [6, 7, 8, 9, 10], '19 Вторникъ.', '19 Вторникъ'),
    ('pair024', [41, 42, 43, 44, 45], '26 Вторникъ.', '26 Вторникъ'),
    ('pair016', [1, 2, 3, 4, 95], '1 Вторникъ.', '1 Вторн.'),  # 1 Feb: both readers «Вторн.» (speck after «1»: volume check)
    ('pair020', [58, 59, 60, 61, 62], '8 Вторн.', '8 Вторникъ.'),  # 8 Mar: «8 Вторни» visible, end in the fold; completed as RG ruled for 1892-93 («Complete weekday», 2026-12-29)
]

WORKS = [
    ('pair002', 35, 'Заварила кашу — расхлебывай', 'work_title', 'Заварила кашу — расхлебывай', 'Заварила кашу—расхлебывай'),
    ('pair004', 15, 'Собака садовника', 'genre', 'ком.', 'ком'),
    ('pair004', 30, 'Въ родномъ угу', 'work_title', 'Въ родномъ угу', 'Въ родномъ углу'),
    ('pair004', 76, 'Русланъ и Людмила', 'genre', 'оп.', 'оп,'),
    ('pair006', 11, 'Спорный вопросъ, др.', 'work_title', 'Спорный вопросъ, др.', 'Спорный вопросъ'),
    ('pair006', 11, 'Спорный вопросъ', 'genre', 'ком.', 'др.'),
    ('pair006', 39, 'По кровавымъ слѣдамъ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair006', 42, 'Кольцо любви', 'genre', 'феерія', 'феерія.'),
    ('pair006', 63, 'Спорный вопросъ, др.', 'work_title', 'Спорный вопросъ, др.', 'Спорный вопросъ'),
    ('pair006', 63, 'Спорный вопросъ', 'genre', 'ш.', 'др.'),
    ('pair006', 67, 'Горячія письма', 'work_title', 'Горячія письма', 'Горящія письма'),
    ('pair006', 71, 'Спорный вопросъ, др.', 'work_title', 'Спорный вопросъ, др.', 'Спорный вопросъ'),
    ('pair006', 71, 'Спорный вопросъ', 'genre', 'ш.', 'др.'),
    ('pair006', 75, 'Предраасудки', 'work_title', 'Предраасудки', 'Предразсудки'),
    ('pair006', 81, 'Горячее сердце', 'work_title', 'Горячее сердце', 'Горячсе сердце'),
    ('pair006', 85, 'Ворона въ павлиныхъ перьяхъ', 'work_title', 'Ворона въ павлиныхъ перьяхъ', 'Ворона въ павлиньихъ перьяхъ'),
    ('pair006', 93, 'Denise', 'genre', 'pièce', 'pièce.'),
    ('pair006', 94, 'Denise', 'genre', 'pièce', 'pièce.'),
    ('pair006', 96, 'Denise', 'genre', 'pièce', 'pièce.'),
    ('pair006', 99, 'Ворона въ павлиныхъ перьяхъ', 'work_title', 'Ворона въ павлиныхъ перьяхъ', 'Ворона въ павлиньихъ перьяхъ'),
    ('pair008', 5, 'Ночи безумныя!...', 'work_title', 'Ночи безумныя!...', 'Ночи безумныя!..'),
    ('pair008', 10, 'Заварила кашу—расхлебывай', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair008', 14, 'Вѣшеные деньги', 'work_title', 'Вѣшеные деньги', 'Бѣшеныя деньги'),
    ('pair008', 14, 'То мой маленькій капризъ', 'work_title', 'То мой маленькій капризъ', 'Это мой маленькій капризъ'),
    ('pair008', 45, "L'Été de la St. Martin", 'work_title', "L'Été de la St. Martin", "L'Eté de la St. Martin"),
    ('pair008', 48, "L'Été de la St. Martin", 'work_title', "L'Été de la St. Martin", "L'Eté de la St. Martin"),
    ('pair008', 51, 'Ночи безумныя!...', 'work_title', 'Ночи безумныя!...', 'Ночи безумныя!..'),
    ('pair008', 53, "L'Été de la St. Martin", 'work_title', "L'Été de la St. Martin", "L'Eté de la St. Martin"),
    ('pair008', 86, 'Гони любовь хоть въ дверь', 'genre', 'вод.', 'вод'),
    ('pair010', 3, 'Венециейскій истуканъ', 'work_title', 'Венециейскій истуканъ', 'Венецейскій истуканъ'),
    ('pair010', 38, 'Boubouroche', 'genre', 'pièce', 'pièce.'),
    ('pair010', 39, 'Брантмейстеръ, др. эпиз.', 'work_title', 'Брантмейстеръ, др. эпиз.', 'Брантмейстеръ'),
    ('pair010', 39, 'Брантмейстеръ', 'genre', 'др.', 'др. эпиз.'),
    ('pair010', 42, 'Boubouroche', 'genre', 'pièce', 'pièce.'),
    ('pair010', 50, 'Boubouroche', 'genre', 'pièce', 'pièce.'),
    ('pair010', 55, 'Не пойманъ — не воръ', 'work_title', 'Не пойманъ — не воръ', 'Не пойманъ—не воръ'),
    ('pair010', 58, 'Boubouroche', 'genre', 'pièce', 'pièce.'),
    ('pair010', 75, 'Вѣчность въ мгновеньи', 'genre', 'др. вт.', 'др. эт.'),
    ('pair010', 96, 'Ворона въ павлиньихъ перьяхъ', 'genre', 'вод.', 'вод'),
    ('pair012', 28, 'Les Corbeaux, pièce.', 'work_title', 'Les Corbeaux, pièce.', 'Les Corbeaux'),
    ('pair012', 28, 'Les Corbeaux', 'genre', 'pièce', 'pièce.'),
    ('pair012', 31, 'Les Corbeaux, pièce.', 'work_title', 'Les Corbeaux, pièce.', 'Les Corbeaux'),
    ('pair012', 31, 'Les Corbeaux', 'genre', 'pièce', 'pièce.'),
    ('pair012', 37, 'Les Corbeaux, pièce.', 'work_title', 'Les Corbeaux, pièce.', 'Les Corbeaux'),
    ('pair012', 37, 'Les Corbeaux', 'genre', 'pièce', 'pièce.'),
    ('pair012', 43, 'Les Corbeaux, pièce.', 'work_title', 'Les Corbeaux, pièce.', 'Les Corbeaux'),
    ('pair012', 43, 'Les Corbeaux', 'genre', 'pièce', 'pièce.'),
    ('pair012', 44, 'Завтракъ у предводителя', 'genre', 'ком.', 'ком'),
    ('pair012', 47, 'Не поймать — не воръ', 'work_title', 'Не поймать — не воръ', 'Не пойманъ—не воръ'),
    ('pair012', 52, 'Смерть Назухина', 'work_title', 'Смерть Назухина', 'Смерть Пазухина'),
    ('pair012', 52, 'Не поймать — не воръ', 'work_title', 'Не поймать — не воръ', 'Не пойманъ—не воръ'),
    ('pair012', 52, 'Безаботная', 'work_title', 'Безаботная', 'Беззаботная'),
    ('pair012', 64, 'Ворона въ павлиныхъ перьяхъ', 'work_title', 'Ворона въ павлиныхъ перьяхъ', 'Ворона въ павлиньихъ перьяхъ'),
    ('pair012', 66, 'Не поймать — не воръ', 'work_title', 'Не поймать — не воръ', 'Не пойманъ—не воръ'),
    ('pair012', 66, 'Безаботная', 'work_title', 'Безаботная', 'Беззаботная'),
    ('pair014', 15, 'Арія и Мессалина', 'work_title', 'Арія и Мессалина', 'Аррія и Мессалина'),
    ('pair014', 16, 'Джамиля', 'work_title', 'Джамиля', 'Джамилэ'),
    ('pair014', 16, 'Джамилэ', 'genre', 'оп.', 'оп'),
    ('pair014', 18, 'Смерть Паахина', 'work_title', 'Смерть Паахина', 'Смерть Пазухина'),
    ('pair014', 48, 'Арія и Мессалина', 'work_title', 'Арія и Мессалина', 'Аррія и Мессалина'),
    ('pair014', 61, 'Арія и Мессалина', 'work_title', 'Арія и Мессалина', 'Аррія и Мессалина'),
    ('pair014', 76, 'Въ родномъ угу', 'work_title', 'Въ родномъ угу', 'Въ родномъ углу'),
    ('pair014', 77, 'Джамиля', 'work_title', 'Джамиля', 'Джамилэ'),
    ('pair014', 102, 'Арія и Мессалина', 'work_title', 'Арія и Мессалина', 'Аррія и Мессалина'),
    ('pair016', 16, 'Вѣдовая дѣвушка', 'work_title', 'Вѣдовая дѣвушка', 'Бѣдовая дѣвушка'),
    ('pair016', 34, 'Орія и Мессалина', 'work_title', 'Орія и Мессалина', 'Аррія и Мессалина'),
    ('pair016', 103, 'Ворона въ павлиныхъ перьяхъ', 'work_title', 'Ворона въ павлиныхъ перьяхъ', 'Ворона въ павлиньихъ перьяхъ'),
    ('pair018', 12, 'Угасшая искра', 'genre', 'сц.', 'сц,'),
    ('pair018', 14, 'Fernande', 'genre', 'pièce', 'pièce.'),
    ('pair018', 18, 'Fernande', 'genre', 'pièce', 'pièce.'),
    ('pair018', 90, 'Чемъ ушибся, тѣмъ и лѣчись', 'work_title', 'Чемъ ушибся, тѣмъ и лѣчись', 'Чѣмъ ушибся, тѣмъ и лѣчись'),
    ('pair018', 98, 'Ворона въ павлиныхъ перьяхъ', 'work_title', 'Ворона въ павлиныхъ перьяхъ', 'Ворона въ павлиньихъ перьяхъ'),
    ('pair018', 101, 'Дальше въ лѣсъ—больше дровъ', 'genre', 'фарсъ', 'фарсъ.'),
    ('pair018', 104, 'Fernande', 'genre', 'pièce', 'pièce.'),
    ('pair018', 105, 'Fernande', 'genre', 'pièce', 'pièce.'),
    ('pair020', 17, 'Арія и Мессалина', 'work_title', 'Арія и Мессалина', 'Аррія и Мессалина'),
    ('pair022', 2, 'Auf Triburg und Rodeck', 'genre', 'Schausp.', 'Schausp'),
    ('pair022', 18, 'Giovanni di Leida', 'work_title', 'Giovanni di Leida', 'Giovanni di Leïda'),
    ('pair022', 32, 'Le Tattersall brûlé!', 'work_title', 'Le Tattersall brûlé!', 'Le Tattersall brûle!'),
    ('pair022', 37, 'Le Tattersall brûlé!', 'work_title', 'Le Tattersall brûlé!', 'Le Tattersall brûle!'),
    ('pair022', 43, 'Giovanni di Leida', 'work_title', 'Giovanni di Leida', 'Giovanni di Leïda'),
    ('pair022', 47, 'Le Tattersall brûlé!', 'work_title', 'Le Tattersall brûlé!', 'Le Tattersall brûle!'),
    ('pair022', 57, 'Le Tattersall brûlé!', 'work_title', 'Le Tattersall brûlé!', 'Le Tattersall brûle!'),
    ('pair022', 71, 'Der Herr Senator', 'genre', 'Lustsp.', 'Lustp.'),
    ('pair022', 91, 'Mauerblümchen', 'genre', 'Lustsp.', 'Lustp.'),
    ('pair024', 15, 'Иранъ', 'work_title', 'Иранъ', 'Ирэнъ'),
    ('pair024', 25, 'Женихъ на расхватъ', 'work_title', 'Женихъ на расхватъ', 'Жепихъ на расхватъ'),
    ('pair024', 28, 'La Mariceuse', 'work_title', 'La Mariceuse', 'La Marieuse'),
    ('pair024', 32, 'Гони любовь хоть въ дверь', 'work_title', 'Гони любовь хоть въ дверь', 'Гопи любовь хоть въ дверь'),
    ('pair024', 53, 'La Mariceuse', 'work_title', 'La Mariceuse', 'La Marieuse'),
    ('pair010', 49, 'Евгеній Онѣгинъ', 'work_title', 'Евгеній Онѣгинъ', '2-я и 3-я карт. оп. Евгеній Онѣгинъ'),  # 23 Nov Мар.: scope line (was in the note)
    ('pair010', 49, '2-я и 3-я карт. оп. Евгеній Онѣгинъ', 'genre', 'оп.', None),  # 23 Nov Мар.
    ('pair010', 57, 'Евгеній Онѣгинъ', 'work_title', 'Евгеній Онѣгинъ', '2-я и 3-я карт. оп. Евгеній Онѣгинъ'),  # 25 Nov Мар.: scope line (was in the note)
    ('pair010', 57, '2-я и 3-я карт. оп. Евгеній Онѣгинъ', 'genre', 'оп.', None),  # 25 Nov Мар.
    ('pair010', 19, 'Русланъ и Людмила', 'genre', None, 'оп.'),  # 16 Nov Мар.: genre printed
    ('pair008', 20, "L'Été de la St. Martin", 'work_title', "L'Été de la St. Martin", "L'Eté de la St. Martin"),  # 2 Nov Мих.: no accent on the capital
    ('pair024', 57, 'Женихъ изъ долгового отдѣленія', 'work_title', 'Женихъ изъ долгового отдѣленія', 'Женихъ изъ долговаго отдѣленія'),  # 29 Apr Алекс.
    ('pair006', 3, 'Гуръчъ Сипичкинъ', 'work_title', 'Гуръчъ Сипичкинъ', 'Левъ Гурычъ Сипичкинъ'),  # 10 Oct Малый: «Левъ» dropped, «Гурычъ» misread; «Сип» kept (volume check)
    ('pair018', 15, 'Дальше въ лѣсъ—больше дровъ', 'genre', 'фарсъ', 'фарсъ.'),  # 16 Feb Алекс. (checked by Claude)
    ('pair018', 36, 'Орлеанская дѣва', 'work_title', 'Орлеанская дѣва', '1-е д. оп. Орлеанская дѣва'),  # 17 Feb Мар. memorial bill: scope lines as printed
    ('pair018', 36, '1-е д. оп. Орлеанская дѣва', 'genre', 'оп.', None),  # 17 Feb
    ('pair018', 36, 'Опричникъ', 'work_title', 'Опричникъ', 'Аріозо изъ оп. Опричникъ'),  # 17 Feb
    ('pair018', 36, 'Аріозо изъ оп. Опричникъ', 'genre', 'оп.', None),  # 17 Feb
    ('pair018', 36, 'Пиковая дама', 'work_title', 'Пиковая дама', '2-я карт. 1-го д. оп. Пиковая дама'),  # 17 Feb
    ('pair018', 36, '2-я карт. 1-го д. оп. Пиковая дама', 'genre', 'оп.', None),  # 17 Feb
    ('pair018', 36, 'Лебединое озеро', 'work_title', 'Лебединое озеро', '2-е д. бал. Лебединое озеро'),  # 17 Feb: act 2 only
    ('pair018', 36, '2-е д. бал. Лебединое озеро', 'genre', 'бал.', None),  # 17 Feb
    ('pair018', 100, 'Орлеанская дѣва', 'work_title', 'Орлеанская дѣва', '1-е д. оп. Орлеанская дѣва'),  # 22 Feb Мар. memorial bill: scope lines as printed
    ('pair018', 100, '1-е д. оп. Орлеанская дѣва', 'genre', 'оп.', None),  # 22 Feb
    ('pair018', 100, 'Опричникъ', 'work_title', 'Опричникъ', 'Аріозо изъ оп. Опричникъ'),  # 22 Feb
    ('pair018', 100, 'Аріозо изъ оп. Опричникъ', 'genre', 'оп.', None),  # 22 Feb
    ('pair018', 100, 'Пиковая дама', 'work_title', 'Пиковая дама', '2-я карт. 1-го д. оп. Пиковая дама'),  # 22 Feb
    ('pair018', 100, '2-я карт. 1-го д. оп. Пиковая дама', 'genre', 'оп.', None),  # 22 Feb
    ('pair018', 100, 'Лебединое озеро', 'work_title', 'Лебединое озеро', '2-е д. бал. Лебединое озеро'),  # 22 Feb: act 2 only
    ('pair018', 100, '2-е д. бал. Лебединое озеро', 'genre', 'бал.', None),  # 22 Feb
]

APPEND = [
    ('pair010', 17, ['Гони любовь хоть въ дверь'], {'work_title': 'Венецейскій истуканъ', 'genre': 'карт.'}),  # 16 Nov Алекс. (printed 1st; was in the note)
    ('pair018', 36, ['1-е д. оп. Орлеанская дѣва', 'Аріозо изъ оп. Опричникъ', '2-я карт. 1-го д. оп. Пиковая дама', '2-е д. бал. Лебединое озеро'], {'work_title': 'Коронаціонная кантата', 'genre': None}),  # 17 Feb Мар. (printed last; was in the note)
    ('pair018', 100, ['1-е д. оп. Орлеанская дѣва', 'Аріозо изъ оп. Опричникъ', '2-я карт. 1-го д. оп. Пиковая дама', '2-е д. бал. Лебединое озеро'], {'work_title': 'Коронаціонная кантата', 'genre': None}),  # 22 Feb Мар. (printed last; was in the note)
]

CELL = [
    ('pair002', 62, 'receipts_text', '1192 р. — к.', '1192 р.'),
    ('pair002', 98, 'receipts_text', '631 р. — к.', '631 р.'),
    ('pair004', 18, 'receipts_text', '457 р. — к.', '457 р.'),
    ('pair004', 34, 'receipts_text', '3760 р. — к.', '3760 р.'),
    ('pair004', 35, 'receipts_text', '1132 р. 29 к.', '1132 р 29 к.'),
    ('pair006', 3, 'receipts_text', '1364 р. 77', '1364 р. 77 к.'),
    ('pair006', 8, 'receipts_text', '2943 р. 70 к.', '2943 р 70 к.'),
    ('pair006', 11, 'receipts_text', '1210 р. 11', '1210 р. 11 к.'),
    ('pair006', 37, 'receipts_text', '1667 р. 29 к.', '1667 р 29 к.'),
    ('pair006', 59, 'receipts_text', '1352 р. 25', '1352 р. 25 к.'),
    ('pair006', 63, 'receipts_text', '1282 р. 85', '1282 р. 85 к.'),
    ('pair006', 67, 'receipts_text', '1393 р. 5', '1393 р. 5 к.'),
    ('pair006', 71, 'receipts_text', '1290 р. 19', '1290 р. 19 к.'),
    ('pair006', 75, 'receipts_text', '674 р. 93', '674 р. 93 к.'),
    ('pair008', 16, 'receipts_text', '1012 р. 45 к.', '1012 р. 45 к'),
    ('pair008', 25, 'receipts_text', '2943 р. 70', '2943 р. 70 к.'),
    ('pair008', 28, 'receipts_text', '3562 р. 70', '3562 р. 70 к.'),
    ('pair008', 31, 'receipts_text', '2942 р. 20', '2942 р. 20 к.'),
    ('pair008', 34, 'receipts_text', '2942 р. 20', '2942 р. 20 к.'),
    ('pair008', 37, 'receipts_text', '3483 р. 70', '3483 р. 70 к.'),
    ('pair008', 47, 'receipts_text', '2897 р. 45 к.', '2897 р, 45 к.'),
    ('pair008', 57, 'receipts_text', '719 р. 75 к.', '719 р 75 к.'),
    ('pair008', 98, 'receipts_text', '1268 р. 90 к.', '1268 р 90 к.'),
    ('pair010', 4, 'annotation', 'Bénéfice de M-r Brouette', 'Bénéfice de M-r Brouette.'),
    ('pair010', 19, 'receipts_text', '2901 р', '2901 р.'),
    ('pair010', 31, 'receipts_text', '3605 р. 70', '3605 р. 70 к.'),
    ('pair010', 38, 'receipts_text', '2649 р. 50 к.', '2649 р  50 к.'),
    ('pair010', 39, 'receipts_text', '1658 р. 40 к.', '1658 р 40 к.'),
    ('pair010', 41, 'receipts_text', '1811 р. 60', '1811 р. 60 к.'),
    ('pair010', 42, 'receipts_text', '894 р. 50 к.', '894 р 50 к.'),
    ('pair010', 45, 'receipts_text', '2943 р. 70', '2943 р. 70 к.'),
    ('pair010', 57, 'receipts_text', '4065 р. 90 к', '4065 р. 90 к.'),
    ('pair010', 58, 'receipts_text', '894 р. 10 к.', '894 р 10 к.'),
    ('pair010', 83, 'receipts_text', '1347 р. 19 к.', '1347 р 19 к.'),
    ('pair010', 92, 'receipts_text', '1375 р. 40 к.', '1375 р, 40 к.'),
    ('pair012', 66, 'receipts_text', '1265 р. 10 к.', '1265 р 10 к.'),
    ('pair012', 76, 'receipts_text', '1342 р. 40 к.', '1342 р. 40 к'),
    ('pair012', 86, 'receipts_text', '2916 р. 20 к.', '2946 р. 20 к.'),
    ('pair014', 28, 'receipts_text', '790 р. — к.', '790 р.'),
    ('pair014', 45, 'receipts_text', '1203 р. — к.', '1203 р.'),
    ('pair014', 52, 'annotation', 'Bénéfice de M-lle Josset', 'Bénéfice de M-lle Josset.'),
    ('pair014', 58, 'receipts_text', '1255 р. — к.', '1255 р.'),
    ('pair014', 89, 'annotation', 'Bénéfice de M-lle Brindeau', 'Bénéfice de M-lle Brindeau.'),
    ('pair014', 100, 'receipts_text', '356 р. — к.', '356 р.'),
    ('pair016', 8, 'annotation', 'Bénéfice de M-me Dharville', 'Bénéfice de M-me Dharville.'),
    ('pair016', 9, 'receipts_text', '2347 р. 27 к.', '2347 р. 27. к.'),
    ('pair016', 40, 'annotation', 'Bénéfice de M-lle Thomassin', 'Bénéfice de M-lle Thomassin.'),
    ('pair016', 86, 'receipts_text', '1207 р. 4 к.', '1207 р, 4 к.'),
    ('pair016', 92, 'receipts_text', '1015 р. 75 к.', '1045 р. 75 к.'),
    ('pair018', 15, 'annotation', 'Бенефисъ г. Давыдова.', 'Бенефисъ г. Давыдова'),
    ('pair018', 20, 'receipts_text', '2430 р. 50 к.', '2430 р. 50 к'),
    ('pair018', 50, 'receipts_text', '2670 р. 85 к.', '2670 р. 85 к'),
    ('pair018', 67, 'annotation', None, 'Бенефисъ г-жи Ермоловой.'),
    ('pair018', 83, 'annotation', None, 'Bénéfice de M-r Marquet.'),
    ('pair020', 31, 'receipts_text', '1581 р. 54 к.', '1581р. 54 к.'),
    ('pair020', 33, 'annotation', 'Bénéfice de M-lle Bl. Dutrêne', 'Bénéfice de M-lle Bl. Dutrêne.'),
    ('pair020', 49, 'receipts_text', '2481 р. 30 к.', '2481 р. 30 к'),
    ('pair022', 32, 'annotation', None, 'Bénéfice de M-me Lardinois.'),
    ('pair022', 78, 'receipts_text', '3666 р. 70 к.', '3666 р. 70 к'),
    ('pair024', 60, 'receipts_text', '738 р. 5 к.', '738 р 5 к.'),
    ('pair010', 49, 'annotation', 'Въ пользу школъ Спб. Женскаго Патріотическаго Общества. 2-я и 3-я карт. оп. Евгеній Онѣгинъ.', 'Въ пользу школъ Спб. Женскаго Патріотическаго Общества.'),  # 23 Nov Мар.
    ('pair010', 57, 'annotation', '2-я и 3-я карт. оп. Евгеній Онѣгинъ.', None),  # 25 Nov Мар.: a work line, not a note
    ('pair010', 17, 'annotation', 'Венецейскій истуканъ, карт.', None),  # 16 Nov Алекс.: a work line, not a note
    ('pair010', 55, 'annotation', 'Антонъ-горемыка, сц. Не пойманъ—не воръ, посл.', None),  # 25 Nov Алекс.: work lines, not a note
    ('pair018', 25, 'annotation', '3-е и 4-е д. оп. Риголетто', None),  # 4 Feb Мар.: a work line (already in works)
    ('pair018', 36, 'annotation', 'Спектакль въ память П. И. Чайковскаго. Коронаціонная кантата.', 'Спектакль въ память П. И. Чайковскаго.'),  # 17 Feb Мар.
    ('pair018', 100, 'annotation', 'Спектакль въ память П. И. Чайковскаго. Коронаціонная кантата.', 'Спектакль въ память П. И. Чайковскаго.'),  # 22 Feb Мар.
    ('pair008', 92, 'receipts_text', '922 р. 40 к.', '933 р. 40 к.'),  # 2 Nov Алекс.: digit tops above the fold rule read 933 (both readers + checker)
    ('pair010', 70, 'session', 'evening', 'unspecified'),  # 29 Nov Мих.: one undivided cell, no утро/веч. label (RG 2026-10-12)
    ('pair016', 51, 'session', 'evening', 'unspecified'),  # 25 Jan Малый: one undivided cell, no label
    ('pair016', 53, 'session', 'evening', 'unspecified'),  # 25 Jan Мих.: one undivided cell, no label
]

DASH = [
    ('pair006', 'Александринскій.', '16 Суббота.'),
    ('pair010', 'Маріинскій.', '13 Субб.'),
    ('pair010', 'Большой.', '13 Субб.'),
    ('pair010', 'Александринскій.', '20 Субб.'),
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
