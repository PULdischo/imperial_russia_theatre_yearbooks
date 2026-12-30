"""Full re-read audit, Repertoire 1904-05: no-ruling edits (findings.md, "Repertoire 1904-05").

Two blind readers on all 44 pages; the 389 cells where they and the database disagree (plus one presence-row sweep row)
were checked on the scan by eight checkers (outputs/full_reread_audit_2026-12-24/repertoire/check/checked_0405.csv) and
the letter-level and low-confidence cells zoomed again by Claude. Every edit follows a standing ruling: misprints kept
verbatim (aliases join their works); broken or wrong sorts read as the intended letter; a raised point is a stop set
high; genre and date stops restored where ink shows, stops after bare titles / scope lines held; bill lines are works,
banners stay in the note; printed dash cells are closed events; receipts as printed (print-typo rows keep the totals).
RG 2026-12-30: "yes add the note, then start 1904-05".

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1904-05.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-30 (two blind readers + scan zoom)"
P = "repertoire_1904-05_"

DATES = [
    ('p001', [9, 21, 34], '7 Втори.', '7 Вторн.'),
    ('p002', [5, 17, 29], '15 Среда.', '15 Среда..'),
    ('p002', [28], '14 Вторникъ', '14 Вторникъ.'),
    ('p002', [30], '16 Четвергъ', '16 Четвергъ.'),
    ('p002', [35], '21 Вторникъ', '21 Вторникъ.'),
    ('p003', [6, 18, 31], '16 Четвергь.', '16 Четвергъ.'),
    ('p004', [1, 14, 26], '23 Четверг.', '23 Четвергъ.'),
    ('p004', [8, 21, 33], '30 Четверг.', '30 Четвергъ.'),
    ('p005', [1, 13, 25], '23 Четвергъ', '23 Четвергъ.'),
    ('p005', [3, 15, 27], '25 Суббота', '25 Суббота.'),
    ('p005', [4, 16, 28, 29], '26 Воскресенье', '26 Воскрес.'),
    ('p005', [5, 17, 30], '27 Понедѣльникъ', '27 Понед.'),
    ('p005', [6, 18, 31], '28 Вторникъ', '28 Вторникъ.'),
    ('p005', [7, 19, 32], '29 Среда', '29 Среда.'),
    ('p005', [8, 20, 33], '30 Четвергъ', '30 Четвергъ.'),
    ('p005', [9, 21, 34, 35], '1 Пятница', '1 Пятница.'),
    ('p005', [10, 22, 36], '2 Суббота', '2 Суббота.'),
    ('p005', [11, 23, 37, 38], '3 Воскресенье', '3 Воскрес.'),
    ('p005', [12, 24, 39], '4 Понедѣльникъ', '4 Понед.'),
    ('p006', [1, 13, 25], '5 Вторник.', '5 Вторникъ.'),
    ('p006', [3, 15], '7 Четвергь.', '7 Четвергъ.'),
    ('p006', [10, 22], '14 Четвергь.', '14 Четвергъ.'),
    ('p008', [6, 19, 31], '21 Четвергь.', '21 Четвергъ.'),
    ('p008', [14, 26, 38], '28 Четвергь.', '28 Четвергъ.'),
    ('p013', [11, 23, 35], '18 Четвергь.', '18 Четвергъ.'),
    ('p017', [6, 7, 18, 19, 31, 32], '6 Понед.', '6 Понед,'),
    ('p019', [3, 14, 26], '14 Втори.', '14 Вторн.'),
    ('p019', [10, 21, 34], '21 Втори.', '21 Вторн.'),
    ('p021', [38], '28 Втори.', '28 Вторн.'),
    ('p026', [16, 27], '25 Вторникъ', '25 Вторникъ.'),
    ('p026', [17, 28], '26 Среда', '26 Среда.'),
    ('p026', [18, 29], '27 Четвергъ', '27 Четвергъ.'),
    ('p026', [19, 30], '28 Пятница', '28 Пятница.'),
    ('p026', [20, 31], '29 Суббота', '29 Суббота.'),
    ('p026', [24, 34], '1 Вторникъ', '1 Вторникъ.'),
    ('p027', [3, 13, 24], '25 Втори.', '25 Вторн.'),
    ('p027', [10, 20, 32], '1 Втори.', '1 Вторн.'),
    ('p028', [24], '3 Четвергъ', '3 Четвергъ.'),
    ('p028', [25], '4 Пятница', '4 Пятница.'),
    ('p028', [26], '5 Суббота', '5 Суббота.'),
    ('p028', [29], '8 Вторникъ', '8 Вторникъ.'),
    ('p028', [31], '10 Четвергъ', '10 Четвергъ.'),
    ('p028', [32], '11 Пятница', '11 Пятница.'),
    ('p028', [33], '12 Суббота', '12 Суббота.'),
    ('p030', [6, 18, 29], '17 Четверг.', '17 Четвергъ.'),
    ('p031', [3, 13, 24], '15 Втори.', '15 Вторн.'),
    ('p031', [10, 20, 33, 34], '22 Втори.', '22 Вторн.'),
    ('p034', [1, 12, 24], '4 Пятница.', '4 Пятница'),
    ('p039', [4], '29 Втори.', '29 Вторн.'),
    ('p043', [5, 15, 26], '26 Втори.', '26 Вторн.'),
]
WORKS = [
    ('p000', 17, 'Высшая школа', 'genre', 'пьеса', 'пьеса.'),
    ('p000', 24, 'Высшая школа', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 14, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p001', 15, 'Шашки', 'genre', 'шутка', 'шутка.'),
    ('p001', 24, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p002', 12, 'Высшая школа', 'genre', 'пьеса', 'пьеса.'),
    ('p003', 18, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p003', 22, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p003', 23, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 21, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p005', 17, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 18, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 20, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 24, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 1, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p006', 3, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p007', 13, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p007', 14, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p007', 15, 'Шашки', 'genre', 'шутка', 'шутка.'),
    ('p007', 16, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p007', 20, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p007', 22, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 37, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p009', 14, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 17, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 22, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 32, 'Благотворительница', 'genre', 'сцена', 'сцена.'),
    ('p010', 7, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p010', 11, 'Фаустъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p011', 11, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 15, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 20, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 6, 'Аида', 'genre', 'опера', 'опера.'),
    ('p012', 10, 'Пробужденіе Флоры', 'work_title', 'Пробужденіе Флоры', 'Пробужденіе флоры'),
    ('p013', 22, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 15, 'Фаустъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p014', 26, "L'enquête", 'genre', 'pièce', 'pièce.'),
    ('p014', 27, "L'enquête", 'genre', 'pièce', 'pièce.'),
    ('p015', 17, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 22, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 16, 'Жаннина', 'work_title', 'Жаннина', 'Жанина'),
    ('p016', 19, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p016', 21, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p016', 24, 'Высшая школа', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 14, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p017', 14, 'Женитьба', 'genre', 'соверш. невѣр. событіе', 'соверш. невѣр. событіе.'),
    ('p017', 15, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 18, 'Въ старомъ Гейдельбергѣ', 'genre', 'ком.', 'ком'),
    ('p017', 19, 'Женитьба', 'genre', 'соверш. нев. событіе', 'соверш. нев. событіе.'),
    ('p017', 21, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 21, 'Юбилей', 'genre', 'шутка', 'шутка,'),
    ('p017', 23, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 16, 'Жаннина', 'work_title', 'Жаннина', 'Жанина'),
    ('p018', 17, 'Жаннина', 'work_title', 'Жаннина', 'Жанина'),
    ('p018', 19, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 20, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 24, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 25, 'Жаннина', 'work_title', 'Жаннина', 'Жанина'),
    ('p018', 30, 'Король и поэтъ', 'genre', 'истор. карт.', 'истор карт.'),
    ('p018', 33, 'Le friquet', 'genre', 'pièce', 'pièce.'),
    ('p018', 34, 'Le friquet', 'genre', 'pièce', 'pièce.'),
    ('p018', 36, 'Le friquet', 'genre', 'pièce', 'pièce.'),
    ('p019', 14, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 16, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 20, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 21, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 16, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 10, 'Евгеній Онѣгинъ', 'genre', 'оп.', 'оп,'),
    ('p021', 19, 'Снѣгурочка', 'genre', 'весенн. сказка', 'весенн. сказка.'),
    ('p021', 41, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 15, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 18, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 26, 'Le dindon', 'genre', 'pièce', 'pièce.'),
    ('p022', 27, 'Frère Jacques', 'genre', 'com.', 'com,'),
    ('p022', 30, 'Le dindon', 'genre', 'pièce', 'pièce.'),
    ('p023', 15, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 16, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 21, 'Снѣгурочка', 'genre', 'весенн. сказка', 'весенн. сказка.'),
    ('p023', 27, 'Снѣгурочка', 'genre', 'весен. сказка', 'весен. сказка.'),
    ('p024', 20, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 27, 'Le dindon', 'genre', 'pièce', 'pièce.'),
    ('p024', 29, 'Le dindon', 'genre', 'pièce', 'pièce.'),
    ('p025', 24, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p025', 29, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 30, 'Шашки', 'genre', 'шутка', 'шутка.'),
    ('p026', 19, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 23, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 25, 'Maman Colibri', 'genre', 'pièce', 'pièce.'),
    ('p026', 27, 'Maman Colibri', 'genre', 'pièce', 'pièce.'),
    ('p026', 29, 'Maman Colibri', 'genre', 'pièce', 'pièce.'),
    ('p027', 9, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p027', 11, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 13, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 14, 'Медвѣдь', 'genre', 'шутка', 'шутка,'),
    ('p027', 16, 'Ольгинъ день', 'genre', 'ком.', 'ком,'),
    ('p027', 19, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 31, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p027', 31, 'Разводъ', 'genre', 'ком.-шутка', 'ком.-шутка.'),
    ('p028', 11, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p028', 32, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 1, 'Разводъ', 'genre', 'ком. шутка', 'ком. шутка.'),
    ('p029', 2, 'Поросль', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 10, 'Поросль', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 11, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p029', 13, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p029', 25, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p029', 33, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p030', 15, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 16, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 17, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 19, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 23, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 24, 'Ненастье', 'genre', 'ком.', 'ком,'),
    ('p030', 27, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p030', 29, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p030', 31, "L'enquête", 'genre', 'pièce', 'pièce.'),
    ('p030', 32, "L'enquête", 'genre', 'pièce', 'pièce.'),
    ('p030', 34, "L'enquête", 'genre', 'pièce', 'pièce.'),
    ('p030', 34, 'La chanson de Fortunio', 'genre', 'opera-comique', 'opera-comique.'),
    ('p032', 1, 'Недоросль', 'genre', 'ком.', 'ком'),
    ('p032', 4, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 6, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 8, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 17, 'La chanson de Fortunio', 'genre', 'opéra-comique', 'opéra-comique.'),
    ('p033', 20, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p033', 22, 'Поросль', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 23, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 32, 'Медвѣдь', 'genre', 'шутка', 'шутка.'),
    ('p033', 36, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p034', 19, 'Le dindon', 'genre', 'pièce', 'pièce.'),
    ('p038', 5, 'Der Arzt seiner Ehre', 'genre', 'Comödie', 'Comödie.'),
    ('p038', 6, 'Der Arzt seiner Ehre', 'genre', 'Comödie', 'Comödie.'),
    ('p038', 7, 'Der Arzt seiner Ehre', 'genre', 'Comödie', 'Comödie.'),
    ('p038', 23, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p040', 12, 'Es lebe das Leben', 'genre', 'Drama', 'Drama.'),
    ('p040', 13, 'Kettenglieder', 'genre', 'ein fröhliches Spiel', 'ein fröhliches Spiel.'),
    ('p040', 14, 'Kettenglieder', 'genre', 'ein fröhliches Spiel', 'ein fröhliches Spiel.'),
    ('p040', 20, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p040', 20, 'Наканунѣ', 'genre', 'возможный случай', 'возможный случай.'),
    ('p040', 23, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p041', 21, 'Поросль', 'genre', 'пьеса', 'пьеса.'),
    ('p041', 31, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p042', 1, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 2, 'Медвѣдь', 'genre', 'шутка', 'шутка.'),
    ('p042', 3, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 6, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 8, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p043', 21, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p043', 26, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p043', 28, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p015', 15, 'Рабы', 'genre', 'пьеса', 'пьеса.'),
]
CELL = [
    ('p004', 14, 'receipts_text', '1849 р. 04 к.', '1849 р: 04 к.'),
    ('p005', 23, 'receipts_text', '714 р. 96 к.', '714 р. 96 к:'),
    ('p005', 24, 'receipts_text', '1236 р. 01 к.', '1236 р. 01 к'),
    ('p005', 34, 'receipts_text', '286 р. 90 к.', '286 р: 90 к.'),
    ('p007', 13, 'receipts_text', '601 р. 06 к.', '601 р. 06 к'),
    ('p010', 23, 'receipts_text', '496 р. 65 к.', '496 р. 65 к'),
    ('p013', 22, 'receipts_text', '509 р. 60 к.', '509 р. 60 к'),
    ('p013', 36, 'receipts_text', '221 р. 54 к.', '221 р. 54 к,'),
    ('p016', 18, 'receipts_text', '763 р. 65 к.', '763 р. 65 к,'),
    ('p017', 30, 'receipts_text', '494 р. 23 к.', '494 р. 23 к,'),
    ('p021', 40, 'receipts_text', '1400 р. 81 к.', '1400 р 81 к.'),
    ('p023', 12, 'receipts_text', '1115 р. 95 к.', '1115 р. 95 к,'),
    ('p026', 26, 'receipts_text', '157 р. 25 к.', '157 . 25 к.'),
    ('p027', 19, 'receipts_text', '906 р. 32 к.', '906 р. 32 к'),
    ('p028', 12, 'receipts_text', '3048 р. 50 к.', '3048 р, 50 к.'),
    ('p030', 21, 'receipts_text', '599 р. 75 к.', '599 р. 75 к,'),
    ('p030', 23, 'receipts_text', '1689 р. 90 к.', '1689 р, 90 к.'),
    ('p042', 11, 'receipts_text', '1207 р. 15 к.', '1207 р 15 к.'),
    ('p042', 16, 'receipts_text', '2625 р. 95 к.', '2625 р 95 к.'),
    ('p012', 29, 'annotation', 'Au bénéfice de M-r Hittemans.', 'Au benéfice de M-r Hittemans.'),
    ('p016', 7, 'annotation', 'Безплатные спектакли для воспитанниковъ столичныхъ учебныхъ заведеній.', 'Безплятные спектакли для воспитанниковъ столичныхъ учебныхъ заведеній.'),
    ('p016', 20, 'annotation', 'Безплатные спектакли для воспитанниковъ столичныхъ учебныхъ заведеній.', 'Безплятные спектакли для воспитанниковъ столичныхъ учебныхъ заведеній.'),
    ('p016', 32, 'annotation', 'Безплатные спектакли для воспитанниковъ столичныхъ учебныхъ заведеній.', 'Безплятные спектакли для воспитанниковъ столичныхъ учебныхъ заведеній.'),
    ('p034', 21, 'annotation', 'Matinée a prix réduits', 'Matinée a prix réduits, com.'),
    ('p038', 29, 'annotation', 'Au bénéfice de M-lle Besnier pour ses adieux après 10 années de services', 'Au bénéfice de M-lle Besnier pour ses adieux aprés 10 années de services'),
    ('p040', 15, 'annotation', 'Zum Vorfeier von Friedrich von Schillers hundertjährigem Todestage Prolog.', 'Zum Vorfeier von Friedrich von Schillers hundertjährigem Todestage'),
    ('p041', 19, 'annotation', None, 'Спектакли въ пользу Иверской Общины Краснаго Креста.'),
    ('p042', 5, 'annotation', 'Бенефисъ вторыхъ артистовъ (Въ 100-лѣтія со дня кончины Фр. Шиллера).', 'Бенефисъ вторыхъ артистовъ (Въ день 100-лѣтія со дня кончины Фр. Шиллера).'),
]
SPLIT = [
    ('p008', 23, 'Наканунѣ, возможный случай', None, 'Наканунѣ', 'возможный случай.'),
    ('p008', 28, 'Наканунѣ, возможный случай', None, 'Наканунѣ', 'возможный случай.'),
    ('p009', 25, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p011', 28, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p012', 20, 'Наканунѣ, возможный случай', None, 'Наканунѣ', 'возможный случай.'),
    ('p003', 34, 'Ночное, лѣтняя сцена', None, 'Ночное', 'лѣтняя спена.'),
]
APPEND = []
DASH = [
    ('p010', 'Маріинскій театръ.', '30 Суббота.', 'unspecified'),
    ('p010', 'Маріинскій театръ.', '6 Суббота.', 'unspecified'),
]
SWAP = []
REMOVE = []
INSERT = [
    ('p040', 15, 0, ['Kabale und Liebe'], {'work_title': 'Prolog', 'genre': None}),
]
THEATER = []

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
