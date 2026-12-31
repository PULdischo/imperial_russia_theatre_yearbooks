"""Full re-read audit, Repertoire 1907-08: no-ruling edits (findings.md, "Repertoire 1907-08").

Two blind readers on all 50 pages; the 400 cells where they and the database disagree were checked on the scan by
four checkers (outputs/full_reread_audit_2026-12-24/repertoire/check/checked_0708.csv) and the letter-level, receipts
and low-confidence cells, plus every receipts digit a reader called damaged, zoomed again by Claude. The presence-row
sweep found no database cell the readers missed; it found one printed dash cell the database lacked (5 Jan Малый).
A further sweep compared each reader's full printed line (not only its title) with the stored title, to catch scope
prefixes («1-е д. оп. ...») lost on both sides; it found the 7 Dec Фриде bill.
Every edit follows a standing ruling: misprints kept verbatim (aliases join their works); broken or wrong sorts read as
the intended letter; genre and date stops restored where ink shows (a date stop is one printed cell shared by every
theatre on the row), stops after bare titles / scope lines held; scope lines in printed order with no separate genre,
also where the genre prints before the title («3-е д. оп. Аида»); bill lines are works, banners stay in the note;
printed dash cells are closed events; receipts as printed (print-typo rows keep the totals).
RG 2026-12-30: "Start that one" (1907-08). 12 Jan Михайловскій 1825 -> 1826: the last rouble digit has a closed lower
loop (checker and Claude); ledger 1907-08-13 had it as unclear 5/6. 17 Oct Александринскій 677 -> 697, broken middle
digit compared with a clean 9 two cells below (RG: "it looks like a broken 9 to me").
Standalone concert cells (Зилоти) are left as stored (note or work); not changed in this pass.

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1907-08.py [--raw-dir DIR] [--write]"""

import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-30 (two blind readers + scan zoom)"
P = "repertoire_1907-08_"

DATES = [
    ('p000', [1, 25], '30 Четв.', '30 Четвергъ.'),
    ('p000', [2, 26], '31 Пятн.', '31 Пятница.'),
    ('p000', [8, 32], '6 Четверг.', '6 Четвергъ.'),
    ('p000', [9, 33], '7 Пятн.', '7 Пятница.'),
    ('p000', [11, 35], '9 Воскр.', '9 Воскрес.'),
    ('p000', [12], '30 Четвергъ', '30 Четвергъ.'),
    ('p000', [13], '31 Пятница', '31 Пятница.'),
    ('p000', [14], '1 Суббота', '1 Суббота.'),
    ('p000', [19], '5 Среда', '5 Среда.'),
    ('p000', [20], '6 Четвергъ', '6 Четвергъ.'),
    ('p000', [21], '7 Пятница', '7 Пятница.'),
    ('p000', [22], '8 Суббота', '8 Суббота.'),
    ('p002', [4, 16], '13 Четв.', '13 Четвергъ.'),
    ('p002', [5, 17], '14 Пятн.', '14 Пятница.'),
    ('p002', [26], '12 Среда', '12 Среда.'),
    ('p002', [27], '13 Четвергъ', '13 Четвергъ.'),
    ('p002', [28], '14 Пятница', '14 Пятница.'),
    ('p002', [29], '15 Суббота', '15 Суббота.'),
    ('p002', [33], '19 Среда', '19 Среда.'),
    ('p004', [8, 20, 31], '27 Четв.', '27 Четвергъ.'),
    ('p004', [9, 21, 32], '28 Пятн.', '28 Пятница.'),
    ('p014', [6, 7, 17], '18 Воскр.', '18 Воскрес.'),
    ('p014', [11, 21], '22 Четвер.', '22 Четвергъ.'),
    ('p014', [12, 22], '23 Пятниц.', '23 Пятница.'),
    ('p017', [17], '29 Четвергь.', '29 Четвергъ.'),
    ('p018', [2, 3, 14, 15, 25, 26], '6 Четв.', '6 Четвергъ.'),
    ('p018', [4, 16, 27], '7 Пятн.', '7 Пятница.'),
    ('p018', [6, 7, 18, 29], '9 Воскр.', '9 Воскрес.'),
    ('p018', [11, 22, 33], '13 Четверг.', '13 Четвергъ.'),
    ('p024', [8, 20], '10 Четвер.', '10 Четвергъ.'),
    ('p024', [9, 21], '11 Пятн.', '11 Пятница.'),
    ('p024', [11, 12, 23], '13 Воскр.', '13 Воскрес.'),
    ('p026', [3, 15, 26], '17 Четв.', '17 Четвергъ.'),
    ('p026', [4, 16, 27], '18 Пятн.', '18 Пятница.'),
    ('p026', [11, 22, 33], '24 Четверг.', '24 Четвергъ.'),
    ('p028', [7, 18, 29], '31 Четв.', '31 Четвергъ.'),
    ('p028', [8, 19, 30], '1 Пятн.', '1 Пятница.'),
    ('p028', [10, 11, 21, 22, 32], '3 Воскр.', '3 Воскрес.'),
    ('p030', [3, 15], '7 Четв.', '7 Четвергъ.'),
    ('p030', [4, 16], '8 Пятн.', '8 Пятница.'),
    ('p030', [11, 23], '14 Четвер.', '14 Четвергъ.'),
    ('p030', [12, 24, 35], '15 Пятн.', '15 Пятница.'),
    ('p034', [1, 2, 13, 14, 24], '24 Воскр.', '24 Воскрес.'),
    ('p034', [6, 17, 28], '28 Четверг.', '28 Четвергъ.'),
    ('p036', [1, 13], '6 Четв.', '6 Четвергъ.'),
    ('p036', [2, 14], '7 Пятн.', '7 Пятница.'),
    ('p036', [9, 20], '13 Четверг.', '13 Четвергъ.'),
    ('p037', [1, 13, 25], '6 Четверг.', '6 Четвергъ.'),
    ('p037', [9, 21, 32], '13 Четверг.', '13 Четвергъ.'),
    ('p042', [3, 13, 23], '10 Четв.', '10 Четвергъ.'),
    ('p042', [4, 14, 24], '11 Пятн.', '11 Пятница.'),
    ('p042', [6, 16, 26], '13 Воскр.', '13 Воскрес.'),
    ('p042', [10, 20, 31, 32], '17 Четверг.', '17 Четвергъ.'),
]
WORKS = [
    ('p002', 22, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p002', 22, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p004', 14, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p004', 14, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 14, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p004', 14, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p004', 17, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p004', 17, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 17, 'Пчелка, драмат. миніатюра.', 'work_title', 'Пчелка, драмат. миніатюра.', 'Пчелка'),
    ('p004', 17, 'Пчелка', 'genre', 'драмат. миніатюра', 'драмат. миніатюра.'),
    ('p004', 19, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p004', 19, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 19, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p004', 19, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p004', 21, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p004', 21, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 21, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p004', 21, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p004', 22, 'Пчелка, драмат. миніатюра.', 'work_title', 'Пчелка, драмат. миніатюра.', 'Пчелка'),
    ('p004', 22, 'Пчелка', 'genre', 'драмат. миніатюра', 'драмат. миніатюра.'),
    ('p004', 22, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p004', 22, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p004', 24, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p004', 24, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 24, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p004', 24, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p004', 34, 'La griffe', 'genre', 'pièce', 'pièce.'),
    ('p005', 14, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 16, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 19, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 14, 'Пчелка', 'genre', 'драмат. миніатюра', 'драмат. миніатюра.'),
    ('p006', 14, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p006', 15, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p006', 16, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 16, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p006', 17, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p006', 21, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 21, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p006', 22, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p006', 24, 'La griffe', 'genre', 'pièce', 'pièce.'),
    ('p006', 26, 'La griffe', 'genre', 'pièce', 'pièce.'),
    ('p007', 12, 'Риголетто', 'genre', 'оп.', 'оп,'),
    ('p007', 14, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p007', 22, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 14, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 17, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 22, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 5, 'Торреадоръ', 'genre', 'оперетта', 'оперетта.'),
    ('p010', 13, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p010', 13, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 13, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p010', 13, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p010', 17, 'Съ новымъ годомъ, пьеса.', 'work_title', 'Съ новымъ годомъ, пьеса.', 'Съ новымъ годомъ'),
    ('p010', 17, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 24, 'Jeunesse, pièce.', 'work_title', 'Jeunesse, pièce.', 'Jeunesse'),
    ('p010', 24, 'Jeunesse', 'genre', 'pièce', 'pièce.'),
    ('p010', 26, 'Jeunesse, pièce.', 'work_title', 'Jeunesse, pièce.', 'Jeunesse'),
    ('p010', 26, 'Jeunesse', 'genre', 'pièce', 'pièce.'),
    ('p010', 28, 'La sacrifiée, pièce.', 'work_title', 'La sacrifiée, pièce.', 'La sacrifiée'),
    ('p010', 28, 'La sacrifiée', 'genre', 'pièce', 'pièce.'),
    ('p010', 29, 'La sacrifiée, pièce.', 'work_title', 'La sacrifiée, pièce.', 'La sacrifiée'),
    ('p010', 29, 'La sacrifiée', 'genre', 'pièce', 'pièce.'),
    ('p010', 30, 'Гейша, оперетта.', 'work_title', 'Гейша, оперетта.', 'Гейша'),
    ('p010', 30, 'Гейша', 'genre', 'оперетта', 'оперетта.'),
    ('p010', 31, 'La sacrifiée, pièce.', 'work_title', 'La sacrifiée, pièce.', 'La sacrifiée'),
    ('p010', 31, 'La sacrifiée', 'genre', 'pièce', 'pièce.'),
    ('p010', 33, 'La sacrifiée, pièce.', 'work_title', 'La sacrifiée, pièce.', 'La sacrifiée'),
    ('p010', 33, 'La sacrifiée', 'genre', 'pièce', 'pièce.'),
    ('p011', 23, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 14, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p012', 14, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 14, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p012', 14, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p012', 17, 'Пчелка', 'genre', 'драмат. миніатюра', 'драмат. миніатюра.'),
    ('p012', 19, 'Склепъ, пьеса.', 'work_title', 'Склепъ, пьеса.', 'Склепъ'),
    ('p012', 19, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 19, 'Въ штатскомъ, шутка.', 'work_title', 'Въ штатскомъ, шутка.', 'Въ штатскомъ'),
    ('p012', 19, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p012', 21, 'Пчелка', 'genre', 'драмат. миніатюра', 'драмат. миніатюра.'),
    ('p012', 32, 'On n’oublie pas', 'genre', 'pièce', 'pièce.'),
    ('p012', 33, 'On n’oublie pas', 'genre', 'pièce', 'pièce.'),
    ('p012', 35, 'On n’oublie pas', 'genre', 'pièce', 'pièce.'),
    ('p013', 24, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 13, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 13, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p014', 17, 'Пчелка', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p014', 25, "On n'oublie pas", 'genre', 'pièce', 'pièce.'),
    ('p014', 33, "On n'oublie pas", 'genre', 'pièce', 'pièce.'),
    ('p016', 17, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 19, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 25, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 3, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 8, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 5, 'Краса венгерца', 'genre', 'оперетта', 'оперетта.'),
    ('p018', 6, 'Кавказскій пленникъ', 'work_title', 'Кавказскій пленникъ', 'Кавказскій плѣнникъ'),
    ('p018', 6, 'Кавказскій плѣнникъ', 'genre', 'оп.', 'оп,'),
    ('p018', 13, 'Жанина', 'genre', 'ком.', 'ком'),
    ('p018', 17, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 19, 'Великая тайна', 'genre', 'этюд.', 'этюдъ.'),
    ('p018', 21, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 21, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p018', 22, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 15, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 21, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 1, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p020', 5, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p020', 15, 'Аленъкій цвѣточекъ', 'work_title', 'Аленъкій цвѣточекъ', 'Аленькій цвѣточекъ'),
    ('p021', 4, 'Русланъ и Людмила', 'genre', 'оп.', 'оп,'),
    ('p021', 14, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 17, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 2, 'Аленкій цвѣточекъ', 'work_title', 'Аленкій цвѣточекъ', 'Аленькій цвѣточекъ'),
    ('p022', 20, 'Склепъ', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 20, 'Въ штатскомъ', 'genre', 'шутка', 'шутка.'),
    ('p022', 29, "L'instinct", 'genre', 'pièce', 'pièce.'),
    ('p022', 30, "L'instinct", 'genre', 'pièce', 'pièce,'),
    ('p022', 31, "L'instinct", 'genre', 'pièce', 'pièce.'),
    ('p023', 20, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 23, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 7, 'Аленкій цвѣточекъ', 'work_title', 'Аленкій цвѣточекъ', 'Аленькій цвѣточекъ'),
    ('p024', 23, 'Раскольниковъ и Порфирій Петровичъ', 'genre', 'сцены', 'сцены.'),
    ('p024', 23, 'Перепалка', 'genre', 'сценка', 'сценка.'),
    ('p024', 24, 'Пчелка', 'genre', 'драмат. миніатюра', 'драмат. миніатюра.'),
    ('p024', 24, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 32, 'Король', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 35, 'Король', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 23, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 22, 'Великая тайна', 'genre', 'этюд.', 'этюдъ.'),
    ('p026', 23, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 24, 'Frèle et forte', 'genre', 'drame', 'drame.'),
    ('p026', 26, 'Frèle et forte', 'genre', 'drame', 'drame.'),
    ('p026', 32, 'Frèle et forte', 'genre', 'drame', 'drame.'),
    ('p026', 34, 'Король', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 3, 'Снѣгурочка', 'genre', 'оп.', 'оп,'),
    ('p027', 5, 'Званый вечеръ съ итальянцами', 'genre', 'оперетта', 'оперетта.'),
    ('p027', 12, 'Маттео Фальконе', 'genre', 'оп.', 'оп,'),
    ('p027', 15, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 20, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p028', 9, 'Веселая вдова', 'genre', 'оперетта', 'оперетта.'),
    ('p028', 10, 'Тангейзэръ', 'work_title', 'Тангейзэръ', 'Тангейзеръ'),
    ('p028', 22, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p028', 24, 'Raffles', 'genre', 'pièce', 'pièce.'),
    ('p028', 25, 'Raffles', 'genre', 'pièce', 'pièce.'),
    ('p028', 27, 'Raffles', 'genre', 'pièce', 'pièce.'),
    ('p028', 28, 'Frèle et forte', 'genre', 'drame', 'drame.'),
    ('p028', 29, 'Raffles', 'genre', 'pièce', 'pièce.'),
    ('p028', 31, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p028', 31, "L'éventail", 'genre', 'pièce', 'pièce.'),
    ('p028', 32, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p028', 32, "L'éventail", 'genre', 'pièce', 'pièce.'),
    ('p028', 33, 'Король', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 12, 'Жизнь за царя', 'genre', 'оп.', 'оп'),
    ('p029', 13, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 15, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 17, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 22, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 15, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p030', 19, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p030', 25, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p030', 25, "L'éventail", 'genre', 'pièce', 'pièce.'),
    ('p030', 26, 'Raffles', 'genre', 'pièce', 'pièce.'),
    ('p030', 27, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p030', 27, "L'éventail", 'genre', 'pièce', 'pièce.'),
    ('p030', 29, 'La jeunesse des mousquetaires', 'genre', 'drame', 'drame.'),
    ('p030', 30, 'La jeunesse des mousquetaires', 'genre', 'drame', 'drame.'),
    ('p030', 31, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p030', 31, "L'éventail", 'genre', 'pièce', 'pièce.'),
    ('p030', 32, 'La jeunesse des mousquetaires', 'genre', 'drame', 'drame.'),
    ('p030', 33, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p030', 33, "L'éventail", 'genre', 'pièce', 'pièce.'),
    ('p030', 34, 'La jeunesse des mousquetaires', 'genre', 'drame', 'drame.'),
    ('p031', 14, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p031', 17, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p031', 24, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 3, 'Спящая красавица', 'genre', 'бал. феерія', 'бал. феерія.'),
    ('p032', 16, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 25, 'Съ новымъ годомъ', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 26, "La nuit d'octobre", 'genre', 'provere.', 'proverbe.'),
    ('p032', 27, "La nuit d'octobre", 'genre', 'provere.', 'proverbe.'),
    ('p032', 28, 'La jeunesse des mousquetaires', 'genre', 'dram.', 'drame.'),
    ('p032', 29, "La nuit d'octobre", 'genre', 'provere.', 'proverbe.'),
    ('p032', 31, "La nuit d'octobre", 'genre', 'provere.', 'proverbe.'),
    ('p032', 32, "La nuit d'octobre", 'genre', 'provere.', 'proverbe.'),
    ('p033', 15, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 24, 'Доходное мѣсто', 'genre', 'ком.', 'ком,'),
    ('p034', 24, 'Samson, pièce.', 'work_title', 'Samson, pièce.', 'Samson'),
    ('p034', 24, 'Samson', 'genre', 'pièce', 'pièce.'),
    ('p036', 17, 'Elektra', 'genre', 'Tragödie', 'Tragödie.'),
    ('p036', 17, 'Auferstehung', 'genre', 'Comödie', 'Comödie.'),
    ('p036', 18, 'Elektra', 'genre', 'Tragödie', 'Tragödie.'),
    ('p036', 18, 'Auferstehung', 'genre', 'Comödie', 'Comödie.'),
    ('p036', 28, 'Валкірія', 'work_title', 'Валкірія', 'Валкирія'),
    ('p036', 30, 'Валкірія', 'work_title', 'Валкірія', 'Валкирія'),
    ('p036', 32, 'Валкірія', 'work_title', 'Валкірія', 'Валкирія'),
    ('p037', 16, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p038', 18, 'Бѣдность не порокъ', 'genre', 'ком.', 'ком'),
    ('p039', 19, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p039', 21, 'Праздникъ жизни', 'genre', 'пьеса', 'пьеса.'),
    ('p040', 15, 'Der Graf', 'genre', 'Comödie', 'Comödie.'),
    ('p040', 16, 'Der Graf', 'genre', 'Comödie', 'Comödie.'),
    ('p040', 17, 'Der Graf', 'genre', 'Comödie', 'Comödie.'),
    ('p040', 18, 'Faust', 'genre', 'Tragödie', 'Tragödie.'),
    ('p040', 30, 'Любимецъ публики', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 28, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p042', 29, 'Брандъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p042', 31, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p044', 11, 'Вишневый садъ', 'genre', 'пьеса', 'пьеса.'),
    ('p044', 12, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p044', 15, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p044', 16, 'Брандъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p044', 17, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p044', 22, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p044', 23, 'Брандъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p044', 24, 'Вишневый садъ', 'genre', 'пьеса', 'пьеса.'),
    ('p044', 25, 'Коломбина', 'genre', 'арлекинада', 'арлекинада.'),
    ('p044', 26, 'Любимецъ публики', 'genre', 'пьеса', 'пьеса.'),
    ('p044', 28, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p044', 28, 'Заратустра села Будникова', 'genre', 'ком.-шутка', 'ком.-шутка.'),
    ('p046', 6, 'Гейша', 'genre', 'оперетта', 'оперетта.'),
    ('p046', 12, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p046', 15, 'Брандъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p046', 19, 'Вишневый садъ', 'genre', 'пьеса', 'пьеса.'),
    ('p046', 23, 'Вишневый садъ', 'genre', 'пьеса', 'пьеса.'),
    ('p048', 24, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p048', 26, 'Брандъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p048', 28, 'Вишневый садъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 5, '1, 2, 3 и 4 д. Гугеноты', 'work_title', '1, 2, 3 и 4 д. Гугеноты', '1, 2, 3 и 4 д. оп. Гугеноты'),
    ('p004', 5, '1, 2, 3 и 4 д. оп. Гугеноты', 'genre', 'оп.', None),
    ('p012', 5, '1, 2, 3 и 4 дд. «Гугеноты».', 'work_title', '1, 2, 3 и 4 дд. «Гугеноты».', '1, 2, 3 и 4 дд. оп. «Гугеноты»'),
    ('p012', 5, '1, 2, 3 и 4 дд. оп. «Гугеноты»', 'genre', 'оп.', None),
    ('p016', 4, '1, 2, 3 и 4 дд. Гугеноты', 'work_title', '1, 2, 3 и 4 дд. Гугеноты', '1, 2, 3 и 4 дд. оп. Гугеноты'),
    ('p016', 4, '1, 2, 3 и 4 дд. оп. Гугеноты', 'genre', 'оп.', None),
    ('p020', 17, '1, 2, 3 и 4 дд. Гугеноты', 'work_title', '1, 2, 3 и 4 дд. Гугеноты', '1, 2, 3 и 4 дд. оп. Гугеноты'),
    ('p020', 17, '1, 2, 3 и 4 дд. оп. Гугеноты', 'genre', 'оп.', None),
    ('p020', 21, '2-е д. Травіата', 'work_title', '2-е д. Травіата', '2-е д. оп. Травіата'),
    ('p020', 21, '2-е д. оп. Травіата', 'genre', 'оп.', None),
    ('p022', 14, '1, 2, 3 и 4 дд. Гугеноты.', 'work_title', '1, 2, 3 и 4 дд. Гугеноты.', '1, 2, 3 и 4 дд. оп. Гугеноты'),
    ('p022', 14, '1, 2, 3 и 4 дд. оп. Гугеноты', 'genre', 'оп.', None),
    ('p024', 6, '1, 2, 3 и 4 д. Гугеноты', 'work_title', '1, 2, 3 и 4 д. Гугеноты', '1, 2, 3 и 4 д. оп. Гугеноты'),
    ('p024', 6, '1, 2, 3 и 4 д. оп. Гугеноты', 'genre', 'оп.', None),
    ('p028', 6, '1, 2, 3 и 4 дд. Гугеноты', 'work_title', '1, 2, 3 и 4 дд. Гугеноты', '1, 2, 3 и 4 дд. оп. Гугеноты'),
    ('p028', 6, '1, 2, 3 и 4 дд. оп. Гугеноты', 'genre', 'оп.', None),
    ('p041', 4, '4-е д. Гугеноты', 'work_title', '4-е д. Гугеноты', '4-е д. оп. Гугеноты'),
    ('p041', 4, '4-е д. оп. Гугеноты', 'genre', 'оп.', None),
    ('p044', 4, '3-е д. Аида', 'work_title', '3-е д. Аида', '3-е д. оп. Аида'),
    ('p044', 4, '3-е д. оп. Аида', 'genre', 'оп.', None),
    ('p018', 4, 'Царская невѣста', 'work_title', 'Царская невѣста', '1-е д. оп. Царская невѣста'),
    ('p018', 4, '1-е д. оп. Царская невѣста', 'genre', 'оп.', None),
    ('p018', 4, 'Евгеній Онѣгинъ', 'work_title', 'Евгеній Онѣгинъ', '1-я карт. 1-го д. оп. Евгеній Онѣгинъ'),
    ('p018', 4, '1-я карт. 1-го д. оп. Евгеній Онѣгинъ', 'genre', 'оп.', None),
    ('p018', 4, 'Ромео и Джульетта', 'work_title', 'Ромео и Джульетта', '3-е д. оп. Ромео и Джульетта'),
    ('p018', 4, '3-е д. оп. Ромео и Джульетта', 'genre', 'оп.', None),
    ('p018', 4, 'Орлеанская дѣва', 'work_title', 'Орлеанская дѣва', '1-е д. оп. Орлеанская дѣва'),
    ('p018', 4, '1-е д. оп. Орлеанская дѣва', 'genre', 'оп.', None),
    ('p002', 1, 'Сказание о невидимомъ градѣ Китежѣ и дѣвѣ Февроніи.', 'work_title', 'Сказание о невидимомъ градѣ Китежѣ и дѣвѣ Февроніи.', 'Сказаніе о невидимомъ градѣ Китежѣ и дѣвѣ Февроніи.'),
    ('p002', 1, 'Сказаніе о невидимомъ градѣ Китежѣ и дѣвѣ Февроніи.', 'genre', 'оп.', None),
    ('p006', 23, 'Раскольниковъ и Порфирій Петровичъ, двѣ сцены изъ ром. Преступленіе и наказаніе.', 'genre', 'Преступленіе и наказаніе', None),
    ('p030', 5, 'Ифигенія въ Авлидѣ', 'genre', 'др.', None),
    ('p042', 7, 'Комедія о настоящей бѣдѣ Московскому Государству, о царѣ Борисѣ и о Гришкѣ Отрепьевѣ, Александра Сергѣева Пушкина', 'genre', 'ком.', None),
    ('p046', 13, 'Жизнь человѣка', 'genre', 'представленіе', 'представленіе.'),
    ('p008', 23, 'Le commissaire est bon enfant', 'genre', 'com.', 'com. nouv.'),
    ('p008', 24, 'Le commissaire est bon enfant', 'genre', 'com.', 'com. nouv.'),
    ('p008', 26, 'Le commissaire est bon enfant', 'genre', 'com.', 'com. nouv.'),
    ('p008', 28, 'Le commissaire est bon enfant', 'genre', 'com.', 'com. nouv.'),
]
CELL = [
    ('p001', 12, 'receipts_text', '957 р. 50 к.', '957 р, 50 к.'),
    ('p011', 22, 'receipts_text', '933 р. -- к.', '933 р. – к.'),
    ('p014', 31, 'receipts_text', '1021 р. 52½ к.', '1021 р 52½ к.'),
    ('p017', 35, 'receipts_text', '2786 р. 93 к.', '2786 р. 93 к,'),
    ('p021', 6, 'receipts_text', '3048 р. 78 к.', '3048 р. 78 к'),
    ('p022', 29, 'receipts_text', '799 р. 92 к.', '799 р. 92½ к.'),
    ('p023', 11, 'receipts_text', '2154 р. 41 к.', '2154 р. 41 к'),
    ('p024', 33, 'receipts_text', '1825 р. — к.', '1826 р. — к.'),
    ('p025', 1, 'receipts_text', '2999 р. 23 к.', '2999 р 23 к.'),
    ('p028', 22, 'receipts_text', '1912 р. 95 к.', '1912 р. 95 к'),
    ('p031', 15, 'receipts_text', '1281 р. 85 к.', '1281 р, 85 к.'),
    ('p008', 17, 'receipts_text', '677 р. 06 к.', '697 р. 06 к.'),
    ('p008', 1, 'annotation', 'Спектакль въ пользу Литературнаго фонда. Литературно-Музыкальное отдѣленіе.', 'Спектакль въ пользу Литературнаго фонда.'),
    ('p018', 4, 'annotation', 'Прощальный бенефисъ солистки Его Величества Н. А. Фриде. 1-е д. оп. Царская невѣста. 1-я карт. 1-го д. оп. Евгеній Онѣгинъ. 3-е д. оп. Ромео и Джульетта. 1-е д. оп. Орлеанская дѣва.', 'Прощальный бенефисъ солистки Его Величества Н. А. Фриде.'),
    ('p024', 28, 'annotation', 'Въ пользу попечительства о дѣтяхъ офицеровъ 1-го Армейскаго корпуса. Баль-маскарадъ.', 'Въ пользу попечительства о дѣтяхъ офицеровъ 1-го Армейскаго корпуса.'),
    ('p024', 35, 'annotation', 'Спектакль въ пользу убѣжища для престарѣлыхъ артистовъ Императорскаго Русскаго Театральнаго Общества.', 'Спектакль въ пользу Убѣжища для престарѣлыхъ артистовъ Императорскаго Русскаго Театральнаго Общества.'),
    ('p028', 31, 'annotation', 'Au bénéfice de M-me Maggie Gauthier.', 'Au bénéfice de M-elle Maggie Gauthier.'),
    ('p042', 7, 'annotation', 'Спектакль въ пользу фонда Высочайше учрежденной Коммиссіи по постройкѣ памятника А. С. Пушкина въ С.-Петербургѣ (на устройство Пушкинского дома).', 'Спектакль въ пользу фонда Высочайше учрежденной Коммиссіи по постройкѣ памятника А. С. Пушкина въ С.-Петербургѣ (на устройство Пушкинскаго дома).'),
]
SPLIT = [
    ('p006', 24, 'Les coteaux du Médoc, com. nouv.', 'com.', 'Les coteaux du Médoc', 'com. nouv.'),
    ('p006', 26, 'Les coteaux du Médoc, com. nouv.', 'com.', 'Les coteaux du Médoc', 'com. nouv.'),
    ('p006', 28, 'Les Fresnay, com. nouv.', 'com.', 'Les Fresnay', 'com. nouv.'),
    ('p006', 29, 'Les Fresnay, com. nouv.', 'com.', 'Les Fresnay', 'com. nouv.'),
    ('p006', 31, 'Les Fresnay, com. nouv.', 'com.', 'Les Fresnay', 'com. nouv.'),
    ('p006', 33, 'Les Fresnay, com. nouv.', 'com.', 'Les Fresnay', 'com. nouv.'),
    ('p010', 24, 'La neige, pièce-nouv.', 'pièce', 'La neige', 'pièce-nouv.'),
    ('p010', 26, 'La neige, pièce-nouv.', 'pièce', 'La neige', 'pièce-nouv.'),
    ('p016', 26, 'Le coeur et le reste, com. vaud.', 'vaud.', 'Le coeur et le reste', 'com. vaud.'),
    ('p016', 27, 'Le coeur et le reste, com. vaud.', 'vaud.', 'Le coeur et le reste', 'com. vaud.'),
    ('p016', 29, 'Le coeur et le reste, com. vaud.', 'vaud.', 'Le coeur et le reste', 'com. vaud.'),
    ('p016', 31, 'Le coeur et le reste, com. vaud.', 'vaud.', 'Le coeur et le reste', 'com. vaud.'),
    ('p034', 32, 'Die Räuber, Schausp.', 'dr.', 'Die Räuber', 'Schausp.'),
    ('p034', 33, 'Die Rabensteinerin, Schausp.', 'dr.', 'Die Rabensteinerin', 'Schausp.'),
    ('p034', 34, 'Die Rabensteinerin, Schausp.', 'dr.', 'Die Rabensteinerin', 'Schausp.'),
]
APPEND = [
    ('p008', 1, ['Сваха', 'Осенняя скука'], {'work_title': 'Литературно-Музыкальное отдѣленіе', 'genre': None}),
    ('p024', 28, [], {'work_title': 'Балъ-маскарадъ', 'genre': None}),
]
DASH = [
    ('p025', 'Малый театръ.', '5 Суббота.', 'unspecified'),
]
SWAP = []
REMOVE = []
INSERT = []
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
