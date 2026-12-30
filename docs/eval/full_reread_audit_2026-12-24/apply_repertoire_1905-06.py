"""Full re-read audit, Repertoire 1905-06: no-ruling edits (findings.md, "Repertoire 1905-06").

Two blind readers on all 48 pages; the 339 cells where they and the database disagree (plus one presence-row sweep row)
were checked on the scan by five checkers (outputs/full_reread_audit_2026-12-24/repertoire/check/checked_0506.csv) and
the letter-level and low-confidence cells zoomed again by Claude. Every edit follows a standing ruling: misprints kept
verbatim (aliases join their works); broken or wrong sorts read as the intended letter; a raised point is a stop set
high; genre and date stops restored where ink shows, stops after bare titles / scope lines held; bill lines are works,
banners stay in the note; printed dash cells are closed events; receipts as printed (print-typo rows keep the totals).
RG 2026-12-30: "Start 1905-06"; part-of-work lines in printed order with no separate genre (scope-line rule).

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1905-06.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-30 (two blind readers + scan zoom)"
P = "repertoire_1905-06_"

DATES = [
    ('p000', [1, 13, 24], '30 Вторник.', '30 Вторникъ.'),
    ('p001', [3, 14, 25], '1 Четвергъ.', '1 Четворгъ.'),
    ('p013', [1, 12, 23], '4 Пятница.', '4 Пятница'),
    ('p027', [5, 15, 26], '19 Четвергь.', '19 Четвергъ.'),
    ('p028', [1, 12, 22], '25 Четверг.', '25 Четвергъ.'),
    ('p033', [29], '15 Среда', '15 Среда.'),
    ('p033', [30], '16 Четвергъ', '16 Четвергъ.'),
    ('p033', [31], '17 Пятница', '17 Пятница.'),
    ('p033', [32], '18 Суббота', '18 Суббота.'),
    ('p033', [36], '22 Среда', '22 Среда.'),
    ('p038', [7, 18], '23 Четвергь.', '23 Четвергъ.'),
    ('p042', [12, 23, 34], '18 Вторн.', '18 Вторн:'),
    ('p046', [9, 20, 31], '8 Понед.', '8 Понед:'),
    ('p046', [10, 21, 32], '9 Вторникъ.', '9 Вторн.'),
    ('p047', [1], '30 Воскр.', '30 Воскрес.'),
    ('p047', [4, 15, 26], '3 Среда.', '3 Среда'),
    ('p047', [5], '4 Четверг.', '4 Четвергъ.'),
    ('p047', [6], '5 Пятн.', '5 Пятница'),
    ('p047', [8], '7 Воскр.', '7 Воскрес.'),
    ('p047', [10], '9 Вторн.', '9 Вторникъ.'),
    ('p047', [17, 28], '5 Пятница.', '5 Пятница'),
]
WORKS = [
    ('p001', 15, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 19, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p001', 24, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p001', 30, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p001', 35, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p002', 13, 'Самсонъ и Далила', 'genre', 'оп.', 'оп'),
    ('p002', 15, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p003', 9, 'Спящая красавица', 'genre', 'бал.-феерия', 'бал.-феерія.'),
    ('p003', 14, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p003', 17, 'Медвѣдь', 'genre', 'шутка', 'шутка.'),
    ('p003', 20, 'Измѣна', 'genre', 'драмат. легенда', 'драмат. легенда.'),
    ('p003', 21, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p003', 32, 'Дарсвой пассажиръ', 'work_title', 'Дарсвой пассажиръ', 'Даровой пассажиръ'),
    ('p004', 1, 'Евгеній Онѣгинъ', 'genre', 'оп.', 'оп'),
    ('p004', 34, 'La lutte pour la vie', 'genre', 'pièce', 'pièce.'),
    ('p005', 12, 'Юбилей, шутка.', 'work_title', 'Юбилей, шутка.', 'Юбилей'),
    ('p005', 12, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p005', 16, 'Красная мантія, пьеса.', 'work_title', 'Красная мантія, пьеса.', 'Красная мантія'),
    ('p005', 16, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 18, 'Юбилей, шутка.', 'work_title', 'Юбилей, шутка.', 'Юбилей'),
    ('p005', 18, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p005', 20, 'Юбилей, шутка.', 'work_title', 'Юбилей, шутка.', 'Юбилей'),
    ('p005', 20, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p005', 24, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p005', 33, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p005', 34, 'Каширская старшина', 'work_title', 'Каширская старшина', 'Каширская старина'),
    ('p006', 9, 'Анда', 'work_title', 'Анда', 'Аида'),
    ('p006', 21, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p007', 13, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p007', 14, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p007', 15, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p007', 17, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p007', 21, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p007', 25, 'Благотворительница', 'work_title', 'Благотворительница', 'Благотворительна'),
    ('p007', 34, 'Изъ за мышенка', 'work_title', 'Изъ за мышенка', 'Изъ-за мышенка'),
    ('p008', 1, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 14, 'Francillon', 'genre', 'pièce', 'pièce.'),
    ('p008', 17, 'Francillon', 'genre', 'pièce', 'pièce.'),
    ('p008', 20, 'Francillon', 'genre', 'pièce', 'pièce.'),
    ('p009', 12, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p010', 15, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 19, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 20, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 15, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p011', 20, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 22, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p012', 5, 'Фаустъ', 'genre', 'драмат. поэма', 'драмат. поэма.'),
    ('p012', 7, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 20, "L'instinct", 'genre', 'pièce', 'pièce.'),
    ('p012', 21, "L'instinct", 'genre', 'pièce', 'pièce.'),
    ('p013', 16, 'Юбилей', 'genre', 'шутка', 'шутка.'),
    ('p013', 29, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p014', 13, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 24, "L'instinct", 'genre', 'pièce', 'pièce.'),
    ('p014', 26, 'Le seul bandit du village', 'genre', 'vaud. nouv.', 'vaud nouv.'),
    ('p014', 26, "L'instinct", 'genre', 'pièce', 'pièce.'),
    ('p015', 13, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p015', 15, 'Измѣна', 'genre', 'драм. легенда', 'драм. легенда.'),
    ('p015', 33, 'Сказка Маріулы', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 34, 'Сказка Маріулы', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 16, 'Крылья связаны', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 21, 'Неводъ', 'genre', 'ком.', 'ком,'),
    ('p016', 34, 'Le premier mari de France', 'genre', 'com.', 'com'),
    ('p017', 20, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p017', 26, 'Сказка Маріулы', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 28, 'Сказка Маріулы', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 30, 'Сказка Маріулы', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 27, "Vers l'amour", 'genre', 'pièce', 'pièce.'),
    ('p018', 28, "Vers l'amour", 'genre', 'pièce', 'pièce.'),
    ('p018', 30, "Vers l'amour", 'genre', 'pièce', 'pièce.'),
    ('p018', 32, "Vers l'amour", 'genre', 'pièce', 'pièce.'),
    ('p018', 34, "Il faut, qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p018', 34, 'Florette et Patapon', 'genre', 'pièce', 'pièce.'),
    ('p020', 10, 'Щелкунчикъ', 'genre', 'бал.-феерія', 'бал.-феерія.'),
    ('p020', 13, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p020', 13, 'Florette et Patapon', 'genre', 'pièce', 'pièce.'),
    ('p020', 15, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p020', 16, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p020', 16, 'Florette et Patapon', 'genre', 'pièce', 'pièce.'),
    ('p022', 15, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 18, 'Фаустъ', 'genre', 'др. поэма', 'др. поэма.'),
    ('p022', 22, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 23, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 23, 'Женская чепуха', 'genre', 'шутка', 'шутка.'),
    ('p022', 30, "Il faut qu'une porte soit ouverte ou fermée", 'work_title', "Il faut qu'une porte soit ouverte ou fermée", "Il faut qu' une porte soit ouverte ou fermée"),
    ('p022', 30, "Il faut qu' une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p022', 30, 'Florette et Patapon', 'genre', 'pièce', 'pièce.'),
    ('p023', 14, 'Неводъ', 'genre', 'ком.', 'ком,'),
    ('p023', 21, 'Иамѣна', 'work_title', 'Иамѣна', 'Измѣна'),
    ('p023', 24, 'Сказка Маріулы', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 33, 'Чужое добро въ прокъ не идетъ', 'genre', 'др.', 'др'),
    ('p024', 2, 'Концертный и балетный дивертиссемент', 'work_title', 'Концертный и балетный дивертиссемент', 'Концертный и балетный дивертиссементъ'),
    ('p024', 9, 'Фаустъ', 'genre', 'оп.', 'оц.'),
    ('p024', 16, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 18, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 18, 'Женская чепуха', 'genre', 'шутка', 'шутка.'),
    ('p024', 20, "Vers l'amour", 'genre', 'pièce', 'pièce.'),
    ('p024', 22, 'Un gendre en surveillance', 'genre', 'vaud.', 'vaud,'),
    ('p024', 27, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p024', 27, 'Florette et Patapon', 'genre', 'pièce', 'pièce.'),
    ('p025', 6, 'Скупой рыцарь', 'genre', 'оп.', 'оп:'),
    ('p025', 14, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 15, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 17, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 20, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p025', 25, 'Медвѣдь', 'genre', 'шутка', 'шутка.'),
    ('p025', 28, 'Для счастья', 'genre', 'драма', 'драма.'),
    ('p026', 16, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 20, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p026', 21, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 21, 'Женская чепуха', 'genre', 'шутка', 'шутка.'),
    ('p026', 23, 'Deux profonds scélérats', 'genre', 'vaud.', 'vaud,'),
    ('p026', 26, "Vers l'amour", 'genre', 'pièce', 'pièce.'),
    ('p027', 9, 'Князь-Игорь', 'work_title', 'Князь-Игорь', 'Князь Игорь'),
    ('p027', 13, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 15, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 18, 'Красная мантія', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 26, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p028', 14, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p028', 17, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p028', 20, 'Зима', 'genre', 'пьеса', 'пьеса.'),
    ('p028', 25, 'La rafale', 'genre', 'pièce', 'pièce.'),
    ('p028', 26, 'La rafale', 'genre', 'pièce', 'pièce.'),
    ('p028', 28, 'La rafale', 'genre', 'pièce', 'pièce.'),
    ('p028', 30, 'La rafale', 'genre', 'pièce', 'pièce.'),
    ('p029', 14, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 18, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 13, 'Le duel', 'genre', 'pièce', 'pièce.'),
    ('p030', 14, 'Le duel', 'genre', 'pièce', 'pièce.'),
    ('p030', 15, 'La rafale', 'genre', 'pièce', 'pièce.'),
    ('p030', 16, 'Le duel', 'genre', 'pièce', 'pièce.'),
    ('p030', 17, "Il faut qu'une porte soit ouverte ou fermée", 'genre', 'proverbe', 'proverbe.'),
    ('p030', 17, 'Florette et Patapon', 'genre', 'pièce', 'pièce.'),
    ('p030', 26, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p031', 19, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p031', 23, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 11, 'Корневильскіе колокола', 'genre', 'оперетка', 'оперетка.'),
    ('p032', 14, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 35, "L'instinct", 'genre', 'pièce', 'pièce.'),
    ('p034', 4, 'Прекрасная Елена', 'genre', 'оперетка', 'оперетка.'),
    ('p034', 24, 'Le duel', 'genre', 'pièce', 'pièce.'),
    ('p034', 25, 'Le dédale', 'genre', 'pièce', 'pièce.'),
    ('p034', 26, 'Le dédale', 'genre', 'pièce', 'pièce.'),
    ('p034', 28, 'Le dédale', 'genre', 'pièce', 'pièce.'),
    ('p034', 30, 'Le dédale', 'genre', 'pièce', 'pièce.'),
    ('p034', 31, 'La rafale', 'genre', 'pièce', 'pièce.'),
    ('p038', 15, 'La rafale', 'genre', 'pièce', 'pièce.'),
    ('p038', 18, "Vers l'amour", 'genre', 'pièce', 'pièce.'),
    ('p041', 8, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p041', 11, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 2, 'Идіотъ', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 4, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 9, 'Фимка', 'genre', 'пьеса', 'пьеса.'),
    ('p043', 15, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p043', 17, 'Правда хорошо, а счастье лучше', 'work_title', 'Правда хорошо, а счастье лучше', 'Правда хорощо, а счастье лучше'),
    ('p043', 21, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p043', 27, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p045', 7, 'Молодежь', 'genre', 'пьеса', 'пьеса.'),
    ('p047', 23, 'Вертепъ', 'work_title', 'Вертепъ', 'Вертеръ'),
    ('p015', 28, 'Въ сельцѣ Отрадномъ', 'genre', 'хроника', 'хроника.'),
    ('p012', 21, 'Le seul bandit du village', 'genre', 'vaud.', 'vaud. nouv'),
]
CELL = [
    ('p000', 8, 'receipts_text', '3600 р. 30 к.', '3600 р. 30 к'),
    ('p002', 16, 'receipts_text', '1408 р. 51 к.', '1408 р. 51 к,'),
    ('p002', 20, 'receipts_text', '842 р. 89 к.', '842 р, 89 к.'),
    ('p003', 9, 'receipts_text', '2493 р. 24 к.', '2493 р, 24 к.'),
    ('p005', 16, 'receipts_text', '887 р. 02 к.', '887 р, 02 к.'),
    ('p006', 16, 'receipts_text', '860 р. 26 к.', '860 р 26 к.'),
    ('p006', 33, 'receipts_text', '558 р. 55 к.', '558 р. 55 к,'),
    ('p010', 21, 'receipts_text', '742 р. 23 к.', '742 р. 23 к'),
    ('p014', 11, 'receipts_text', '3598 р. 5 к.', '3598 р. 5 к:'),
    ('p026', 14, 'receipts_text', '1341 р. 14 к', '1341 р. 14 к.'),
    ('p026', 15, 'receipts_text', '1367 р. 38 к', '1367 р. 38 к.'),
    ('p026', 16, 'receipts_text', '1304 р. 87 к', '1304 р. 87 к.'),
    ('p026', 17, 'receipts_text', '627 р. 70 к', '627 р. 70 к.'),
    ('p026', 18, 'receipts_text', '1496 р. 75 к', '1496 р. 75 к.'),
    ('p026', 20, 'receipts_text', '1473 р. 18 к', '1473 р. 18 к.'),
    ('p026', 21, 'receipts_text', '1555 р. 96 к', '1555 р. 96 к.'),
    ('p026', 22, 'receipts_text', '1164 р. 56 к', '1164 р. 56 к.'),
    ('p027', 3, 'receipts_text', '1377 р. 56 к.', '1377 р, 56 к.'),
    ('p027', 29, 'receipts_text', '403 р. 01 к.', '403 р 01 к.'),
    ('p029', 11, 'receipts_text', '3005 р. 68 к.', '3005 р, 68 к.'),
    ('p029', 29, 'receipts_text', '583 р. 29 к.', '583 р. 29 к'),
    ('p030', 3, 'receipts_text', '3325 р. 95 к.', '3325 р: 95 к.'),
    ('p030', 25, 'receipts_text', '1068 р. 46 к.', '1068 р 46 к.'),
    ('p030', 29, 'receipts_text', '557 р. 17 к.', '557 р 17 к.'),
    ('p031', 6, 'receipts_text', '2759 р. 38 к.', '2759 р. 38 к,'),
    ('p031', 20, 'receipts_text', '1146 р. 64 к.', '1146 р. 64 к:'),
    ('p044', 21, 'receipts_text', '266 р. 42 к.', '266 г. 42 к.'),
    ('p004', 16, 'annotation', 'Спектакль въ пользу дѣтскаго пріюта Императорскаго Театральнаго Общества. Музыкальное и литературное отдѣленія.', 'Спектакль въ пользу дѣтскаго пріюта Императорскаго Театральнаго Общества.'),
    ('p018', 34, 'annotation', 'Au bénéfice de M-r Hittemans.', 'Au bénéfice de M-r Hittemans,'),
    ('p022', 5, 'annotation', 'Бенефисъ Ф. И. Шаляпина.', 'Бенефисъ Ф. И. Шаляпина,'),
    ('p034', 4, 'annotation', 'Спектакль Общества по устройству дёшевыхъ квартиръ въ Галерной гавани.', 'Спектакль Общества по устройству дешевыхъ квартиръ въ Галерной гавани.'),
    ('p034', 27, 'annotation', "Il faut qu'une porte soit ouverte ou fermée, proverbe.", None),
    ('p015', 28, 'session', 'unspecified', 'morning'),
]
SPLIT = [
    # RG 2026-12-30 "Yes, excerpt": p. 96 prints «Четыре дѣйствія комедіи / Послѣдняя жертва.» (no «ком.»); scope line in printed order, excerpt link in work_excerpt_links.csv
    ('p012', 1, 'Послѣдняя жертва', 'ком.', 'Четыре дѣйствія комедіи Послѣдняя жертва', None),
    ('p003', 11, '1, 2, 3 и 4 д. Гугеноты', 'оп.', '1, 2, 3 и 4 д. оп. Гугеноты', None),
    ('p004', 10, '1, 2, 3 и 4 д. Гугеноты', 'оп.', '1, 2, 3 и 4 д. оп. Гугеноты', None),
    ('p004', 2, '1, 2, 3 и 4 д. Гугеноты', 'оп.', '1, 2, 3 и 4 д. оп. Гугеноты', 'оп.'),
    ('p005', 23, 'Фантазеръ, трагич. ком.', 'ком.', 'Фантазеръ', 'трагич. ком.'),
    ('p020', 2, '2-е д. Талисманъ', 'бал.', '2-е д. бал. Талисманъ', None),
    ('p021', 10, 'Прол. Спящая красавица', 'бал.', 'Прол. бал Спящая красавица', None),
    ('p021', 10, '3 д. Конекъ-горбунокъ', 'бал.', '3 д. бал. Конекъ-горбунокъ', None),
    ('p021', 10, '3 д. Эсмеральда', 'бал.', '3 д. бал. Эсмеральда', None),
    ('p022', 7, '2-е д. Талисманъ', 'бал.', '2-е д. бал. Талисманъ', None),
    ('p023', 1, '1-е д. Лебединое озеро', 'бал.', '1-е д. бал. Лебединое озеро', None),
    ('p023', 1, '2, 3, 4, 6 и 7 карт. „Волшебное зеркало“', 'бал.', '2, 3, 4, 6 и 7 карт. бал. „Волшебное зеркало“', None),
    ('p023', 3, '5 д. Конекъ-Горбунокъ', 'бал.', '5 д. бал. Конекъ-Горбунокъ', None),
    ('p023', 5, 'Прологъ Спящая красавица', 'бал.', 'Прологъ бал. Спящая красавица', None),
    ('p023', 5, '3 д. Конекъ-Горбунокъ', 'бал.', '3 д. бал. Конекъ-Горбунокъ', None),
    ('p023', 5, '3 д. Эсмеральда', 'бал.', '3 д. бал. Эсмеральда', None),
    ('p023', 7, '4 д. Волшебное зеркало', 'бал.', '4 д. бал. Волшебное зеркало', None),
    ('p024', 2, '1-е д., 1-я карт. 2-го д. и 1-я карт. 4-го д. Аида', 'оп.', '1-е д., 1-я карт. 2-го д. и 1-я карт. 4-го д. оп. Аида', None),
    ('p025', 4, '1, 2, 3 и 4 д. Гугеноты', 'оп.', '1, 2, 3 и 4 д. оп. „Гугеноты“', None),
    ('p025', 7, '1, 2, 3 и 4 д. Гугеноты', 'оп.', '1, 2, 3 и 4 д. оп. „Гугеноты“', None),
    ('p026', 5, '3-я карт. 1-го д., 1 и 2 карт. Донъ-Жуанъ', 'оп.', '3-я карт. 1-го д,, 1 и 2 карт. оп. Донъ-Жуанъ', None),
    ('p026', 12, '3-я карт. 1-го д., 1 и 2 карт. 2-го д. Донъ-Жуанъ', 'оп.', '3-я карт. 1-го д., 1 и 2 карт. 2-го д. оп. Донъ-Жуанъ', None),
    ('p029', 15, '4-е д. Эрнани', 'др.', '4-е д. драмы „Эрнани“', None),
    ('p029', 15, '2-я карт. 4-го д. Царь Борисъ', 'тр.', '2-я карт. 4-го д. тр. „Царь Борисъ“', None),
    ('p032', 2, '3 и 5 карт. Баядерка', 'бал.', '3 и 5 карт. бал. Баядерка', None),
    ('p038', 29, '4-й актъ др. Рюи-Блазъ', 'др.', '4-й актъ др. Рюи-Блазъ', None),
    ('p040', 7, '1 д. Донъ-Кихотъ', 'бал.', '1 д. бал. Донъ-Кихотъ', None),
    ('p040', 8, '4-е д. Отелло', 'оп.', '4-е д. оп. Отелло', None),
    ('p042', 20, '1-е и 2-е д, Тщетная предосторожность', 'бал.', '1-е и 2-е д, бал. Тщетная предосторожность', None),
    ('p044', 7, '1, 2, 3 и 4 д. оп. Гугеноты', None, '1, 2, 3 и 4 д. оп. „Гугеноты“', None),
    ('p047', 12, '3 д. Эсмеральда', 'бал.', '3 д. бал. Эсмеральда', None),
]
APPEND = [
    ('p004', 16, ['Въ старые годы'], {'work_title': 'Музыкальное и литературное отдѣленія', 'genre': None}),
]
DASH = [
    ('p013', 'Новый театръ.', '5 Суббота.', 'unspecified'),
    ('p029', 'Новый театръ.', '1 Среда.', 'unspecified'),
]
SWAP = []
REMOVE = []
INSERT = [
    ('p034', 27, 0, ['Florette et Patapon'], {'work_title': "Il faut qu'une porte soit ouverte ou fermée", 'genre': 'proverbe.'}),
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
