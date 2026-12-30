"""Full re-read audit, Repertoire 1902-03: every item that needs no ruling (findings.md, "Repertoire 1902-03").

RG 2026-12-30: "no, let's move on to the next season if we're ready". Method, standing rules and conventions as in
apply_repertoire_1901-02.py: two blind readers per image (76 reads, pages p000-p037), every disagreement checked on the
scan (check/checked_0203.csv, 434 rows), letter-level cells zoomed by Claude, misprints kept as printed (RG 2026-12-24).

Dates: stops after the weekday restored where printed; «6 Пятннца.» (6 Sep, н for и), «Субботта.» (7 Dec, 25 Jan,
26 Apr), «18Вторникъ.», «18 Вторн.», «4 Вторникъ,»; «50 Среда.» (30 Apr, all three
Moscow theatres: an intact 5; derived date 1903-04-30 by validate_performance_dates._MANUAL_DATE_OVERRIDES, as «81 Среда.»).
Works: stops after genres restored where printed; comma slips kept («La Saint-François, com,», «Комета, эпизодъ,»,
«Мертвыя души, сц,», «Виндзорскія проказницы, ком,», «Le postscriptum, com,», «Le trait du Parthe, com,», «Милая дама,
сц,», «Волшебные звуки, этюдъ,», «Сильные и слабые, пьеса,»); «ком·-вод.» (19 Dec Новый, raised dot); «Deutche-Sage.»
(21 Mar Алекс.); «Britannicus(3-ème acte,scènes 6, 7,8)» (26 Jan Мих., spacing as printed); «De 1 h., à 3 h.»;
«Il faut qu' une porte ...» (space as printed); «Воспитатель Флахсманъ» (6 Feb Алекс.; 27 Jan prints «Флаксманъ»).
Misprints the database had silently corrected, restored: «Вражья снла» (30 Sep Большой), «Лоэнгринъ» was stored
«Ловнгринъ» (2 Jan Мар.: over-inked э, read as intended), «Конскъ-Горбунокъ» (22 Dec Большой, no trace of a bar),
«Травіата, оц.» (Большой), «Севильскій цирюльиикъ» (Большой), «Велпкая тайна» (5 Feb Мих.), «Волки н овцы» (28 Dec Малый, level bar).
Rows the diff could not pair (p019 unlabelled split cells in B, p027 «ВЭЧ.» in B) compared by hand: the 13 and 15 Feb
evening date cells take the stop with their morning rows; «Снѣгурочка, весенняя сказка.» (29 Dec Новый).
Structural: «Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя» (30 Sep, 4 and 8 Oct Малый) is two printed
works, now two; 23 Nov Большой «Музыкально-Литературный вечеръ» (bill line, title face) moved from the note to works;
genre printed inside the title split off as in 1901-02 («Наканунѣ, возможный случай» x4, «Ломоносовъ, ...» x3,
«Снѣгурочка, весенняя сказка» x2); 21 Dec Александринскій printed dash cell added (appended; ids unchanged).
Receipts as printed: «357 р, 93 к.» (31 Dec Новый), «2982 р. 01 к,» (15 Feb Большой), «3597 р. 30 к,», «337 п. 27 к.» (п for р), «411 р, 53 к.», «446 р. 92 е.» (е for к, as 10 Jan),
«1297 р, 88 к,», «611 р, 75 к.», «2000 р. 60 к», «1 271 р. 65 к.», «2 311 р. 08 к.» (space as printed, as «19 22»);
every precomposed «½» / «¹⁄₂» set to «¹/₂».
Notes: bill lines copied into the note removed (9-26 Feb Александринскій, 30 Nov Мих.); «Barety», «Desçlauzas,»,
«Бенефисъ г-жи Дейши-Сіоницкой.» (was «бенефись»), «учащейся» (9 Feb Алекс.; was «учащіеся»), «учашейся» (23 Mar
Мих., ш as printed), stops as printed.

NOT edited here:
- Held for RG's final-stop question: stops after bare titles and scope lines («1-е д. и 2-я карт. бал. Жавотта.»,
  «Дивертиссементъ.», «Démocrite.», «Intermède.», «Britannicus(...).», ...).
- Read as intended: «318 р. I8 к.» (9 Feb Новый, wrong sort I), «Lı famille Bolero» (23 Mar Мих., broken a),
  «Santil-lane» (line-end hyphen). «218 р. 42 е.» (10 Jan Новый) stays as stored (ruled 2026-10-31).
- Scope prefixes stay in the work line; stops used as title/genre separators are not stored («Клоринда. бал.»,
  «Le marquis de Priola. com.», «Да здравствуетъ жизнь! др.»). Lone dashes: not notes. Apostrophe glyphs: cosmetic.
  Faint specks after «22 Вторникъ», «оп» (30 Oct), «32 к» (13 Nov), «1174 р» read as printed stops (database kept).
- Reversed Е in the evening label «ВЭЧ.» (13 and 15 Feb, p027): label only, cells already right.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1902-03.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-30 (two blind readers + scan zoom)"
P = "repertoire_1902-03_"

DATES = [
    ('p000', [7, 19, 31], '6 Пятница.', '6 Пятннца.'),
    ('p000', [30], '5 Четвергъ', '5 Четвергъ.'),
    ('p000', [36], '12 Четвергъ', '12 Четвергъ.'),
    ('p011', [26], '5 Вторникъ', '5 Вторникъ.'),
    ('p011', [27], '6 Среда', '6 Среда.'),
    ('p011', [28], '7 Четвергъ', '7 Четвергъ.'),
    ('p011', [29], '8 Пятница', '8 Пятница.'),
    ('p011', [30], '9 Суббота', '9 Суббота.'),
    ('p011', [35], '13 Среда', '13 Среда.'),
    ('p011', [36, 37], '14 Четвергъ', '14 Четвергъ.'),
    ('p014', [13, 26, 38], '7 Суббота.', '7 Субботта.'),
    ('p016', [30], '10 Вторникъ', '10 Вторникъ.'),
    ('p016', [31], '11 Среда', '11 Среда.'),
    ('p016', [32], '12 Четвергъ', '12 Четвергъ.'),
    ('p016', [33], '13 Пятница', '13 Пятница.'),
    ('p016', [34], '14 Суббота', '14 Суббота.'),
    ('p016', [39], '18 Среда', '18 Среда.'),
    ('p016', [40], '19 Четвергъ', '19 Четвергъ.'),
    ('p017', [28], '10 Вторникъ', '10 Вторникъ.'),
    ('p017', [29], '11 Среда', '11 Среда.'),
    ('p017', [30], '12 Четвергъ', '12 Четвергъ.'),
    ('p017', [31], '13 Пятница', '13 Пятница.'),
    ('p017', [32], '14 Суббота', '14 Суббота.'),
    ('p017', [37], '18 Среда', '18 Среда.'),
    ('p017', [38], '19 Четвергъ', '19 Четвергъ.'),
    ('p022', [1], '16 Четверг.', '16 Четвергъ.'),
    ('p022', [9], '23 Четверг.', '23 Четвергъ.'),
    ('p022', [14, 24], '16 Четвергъ', '16 Четвергъ.'),
    ('p022', [15, 25], '17 Пятница', '17 Пятница.'),
    ('p022', [16, 26], '18 Суббота', '18 Суббота.'),
    ('p022', [19, 29], '21 Вторникъ', '21 Вторникъ.'),
    ('p022', [20, 30], '22 Среда', '22 Среда.'),
    ('p022', [21, 31], '23 Четвергъ', '23 Четвергъ.'),
    ('p022', [22, 32], '24 Пятница', '24 Пятница.'),
    ('p022', [23, 33], '25 Суббота', '25 Суббота.'),
    ('p023', [1, 12, 25], '16 Четверг.', '16 Четвергъ.'),
    ('p023', [8, 20, 32], '23 Четверг.', '23 Четвергъ.'),
    ('p023', [10, 22, 34], '25 Суббота.', '25 Субботта.'),
    ('p025', [9, 21], '4 Вторникъ.', '4 Вторникъ,'),
    ('p025', [27], '28 Вторникъ', '28 Вторникъ.'),
    ('p025', [28], '29 Среда', '29 Среда.'),
    ('p025', [29], '30 Четвергъ', '30 Четвергъ.'),
    ('p025', [30], '31 Пятница', '31 Пятница.'),
    ('p025', [33], '4 Вторникъ', '4 Вторникъ,'),
    ('p025', [34], '5 Среда', '5 Среда.'),
    ('p025', [35], '6 Четвергъ', '6 Четвергъ.'),
    ('p025', [36], '7 Пятница', '7 Пятница.'),
    ('p025', [37], '8 Суббота', '8 Суббота.'),
    ('p026', [7, 8, 23], '13 Четверг.', '13 Четвергъ.'),
    ('p026', [36, 37], '13 Четвергъ', '13 Четвергъ.'),
    ('p027', [3, 19, 36], '11 Вторникъ', '11 Вторникъ.'),
    ('p027', [4, 5, 20, 21, 37, 38], '12 Среда', '12 Среда.'),
    ('p027', [6, 7, 22, 23, 39, 40], '13 Четвергъ', '13 Четвергъ.'),
    ('p027', [8, 9, 24, 25, 41, 42], '14 Пятница', '14 Пятница.'),
    ('p027', [10, 11, 26, 27, 43, 44], '15 Суббота', '15 Суббота.'),
    ('p027', [15, 31, 48], '25 Вторникъ', '25 Вторникъ.'),
    ('p027', [16, 32, 49], '26 Среда', '26 Среда.'),
    ('p028', [1, 13, 25], '27 Четверг.', '27 Четвергъ.'),
    ('p028', [7, 19, 31], '6 Четверг.', '6 Четвергъ.'),
    ('p028', [11, 23, 35], '18 Вторникъ.', '18Вторникъ.'),
    ('p029', [1], '27 Четверг.', '27 Четвергъ.'),
    ('p029', [7], '6 Четверг.', '6 Четвергъ.'),
    ('p029', [11], '18 Втори.', '18 Вторн.'),
    ('p029', [13, 25], '27 Четвергъ', '27 Четвергъ.'),
    ('p029', [14, 26], '28 Пятница', '28 Пятница.'),
    ('p029', [17, 29], '4 Вторникъ', '4 Вторникъ.'),
    ('p029', [18, 30], '5 Среда', '5 Среда.'),
    ('p029', [19, 31], '6 Четвергъ', '6 Четвергъ.'),
    ('p029', [20, 32], '7 Пятница', '7 Пятница.'),
    ('p029', [24, 36], '19 Среда', '19 Среда.'),
    ('p030', [24], '20 Четвергъ', '20 Четвергъ.'),
    ('p030', [25], '21 Пятница', '21 Пятница.'),
    ('p030', [26], '22 Суббота', '22 Суббота.'),
    ('p030', [28], '25 Вторникъ', '25 Вторникъ.'),
    ('p030', [29], '26 Среда', '26 Среда.'),
    ('p030', [30], '27 Четвергъ', '27 Четвергъ.'),
    ('p030', [31], '28 Пятница', '28 Пятница.'),
    ('p030', [33], '8 Вторникъ', '8 Вторникъ.'),
    ('p030', [34], '9 Среда', '9 Среда.'),
    ('p031', [1, 12, 23], '20 Четверг.', '20 Четвергъ.'),
    ('p033', [21], '10 Четверг.', '10 Четвергъ.'),
    ('p033', [28], '17 Четверг.', '17 Четвергъ.'),
    ('p035', [7, 16, 25], '26 Суббота.', '26 Субботта.'),
    ('p036', [11, 20], '30 Среда', '30 Среда.'),
    ('p036', [12, 21], '1 Четвергъ', '1 Четвергъ.'),
    ('p036', [13, 22], '3 Суббота', '3 Суббота.'),
    ('p036', [15, 24], '6 Вторникъ', '6 Вторникъ.'),
    ('p036', [16, 25], '9 Пятница', '9 Пятница.'),
    ('p036', [18, 27], '15 Четвергъ', '15 Четвергъ.'),
    ('p037', [1, 10, 19], '29 Вторникъ', '29 Вторникъ.'),
    ('p037', [3, 12, 21], '1 Четвергъ', '1 Четвергъ.'),
    ('p037', [4, 13, 22], '3 Суббота', '3 Суббота.'),
    ('p037', [6, 15, 24], '6 Вторникъ', '6 Вторникъ.'),
    ('p037', [7, 16, 25], '9 Пятница', '9 Пятница.'),
    ('p037', [9, 18, 27], '15 Четвергъ', '15 Четвергъ.'),
    ('p037', [2, 11, 20], '30 Среда', '50 Среда.'),
]
WORKS = [
    ('p000', 22, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p000', 24, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p002', 14, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p002', 18, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p002', 24, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p002', 31, 'La Saint-François', 'genre', 'com.', 'com,'),
    ('p004', 27, 'Pour le monde', 'genre', 'pièce', 'pièce.'),
    ('p004', 28, 'Pour le monde', 'genre', 'pièce', 'pièce.'),
    ('p004', 30, 'Pour le monde', 'genre', 'pièce', 'pièce.'),
    ('p004', 32, 'Pour le monde', 'genre', 'pièce', 'pièce.'),
    ('p005', 4, 'Вражья сила', 'work_title', 'Вражья сила', 'Вражья снла'),
    ('p006', 19, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p007', 24, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 28, 'Комета', 'genre', 'эпизодъ', 'эпизодъ,'),
    ('p009', 2, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p009', 10, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p009', 14, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 16, 'Сильные п слабыс', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 18, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 22, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 24, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p010', 32, 'La petite amie', 'genre', 'pièce', 'pièce.'),
    ('p010', 34, 'La petite amie', 'genre', 'pièce', 'pièce.'),
    ('p010', 36, 'La petite amie', 'genre', 'pièce', 'pièce.'),
    ('p010', 39, 'De 1 h. à 3 h.', 'work_title', 'De 1 h. à 3 h.', 'De 1 h., à 3 h.'),
    ('p010', 39, 'La petite amie', 'genre', 'pièce', 'pièce.'),
    ('p011', 14, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 16, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 21, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 31, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p011', 34, 'Мертвыя души', 'genre', 'сц.', 'сц,'),
    ('p013', 4, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p013', 6, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p013', 16, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 33, 'Севильскій цирюльникъ', 'work_title', 'Севильскій цирюльникъ', 'Севильскій цирюльиикъ'),
    ('p015', 15, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 22, 'Виндзорскія проказницы', 'genre', 'ком.', 'ком,'),
    ('p015', 28, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p016', 19, 'Le postscriptum', 'genre', 'com.', 'com,'),
    ('p017', 14, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 17, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 22, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 38, 'Соломенная шляпка', 'genre', 'ком.-вод.', 'ком·-вод.'),
    ('p017', 38, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('p018', 17, 'Ловнгринъ', 'work_title', 'Ловнгринъ', 'Лоэнгринъ'),
    ('p018', 39, 'Le trait du Parthe', 'genre', 'com.', 'com,'),
    ('p019', 3, 'Конекъ-Горбунокъ', 'work_title', 'Конекъ-Горбунокъ', 'Конскъ-Горбунокъ'),
    ('p019', 9, 'Травіата', 'genre', 'оп.', 'оц.'),
    ('p019', 29, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('p019', 32, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p019', 47, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 14, 'Милая дама', 'genre', 'сц.', 'сц,'),
    ('p022', 36, 'Britannicus (3-ème acte, scènes 6, 7, 8)', 'work_title', 'Britannicus (3-ème acte, scènes 6, 7, 8)', 'Britannicus(3-ème acte,scènes 6, 7,8)'),
    ('p023', 18, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ,'),
    ('p023', 30, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса,'),
    ('p023', 32, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 24, 'Воспитатель Флаксманъ', 'work_title', 'Воспитатель Флаксманъ', 'Воспитатель Флахсманъ'),
    ('p024', 35, 'Великая тайна', 'work_title', 'Великая тайна', 'Велпкая тайна'),
    ('p024', 38, "Il faut qu'une porte soit ouverte ou fermée", 'work_title', "Il faut qu'une porte soit ouverte ou fermée", "Il faut qu' une porte soit ouverte ou fermée"),
    ('p025', 15, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 21, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 25, 'Fédora', 'genre', 'pièce', 'pièce.'),
    ('p026', 26, 'Fédora', 'genre', 'pièce', 'pièce.'),
    ('p026', 27, 'Fédora', 'genre', 'pièce', 'pièce.'),
    ('p026', 32, 'Жаворонокъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 33, 'Жаворонокъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 36, 'Жаворонокъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 44, 'Kollegen', 'genre', 'Charakter-Komödie', 'Charakter-Komödie.'),
    ('p026', 44, 'Die goldene Ewa', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p026', 45, 'Der blinde Passagier', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p026', 46, 'Der blinde Passagier', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p027', 21, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 39, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p028', 25, 'Fédora', 'genre', 'pièce', 'pièce.'),
    ('p028', 29, "Il faut qu'une porte soit ouverte ou fermée", 'work_title', "Il faut qu'une porte soit ouverte ou fermée", "Il faut qu' une porte soit ouverte ou fermée"),
    ('p028', 30, "Il faut qu'une porte soit ouverte ou fermée", 'work_title', "Il faut qu'une porte soit ouverte ou fermée", "Il faut qu' une porte soit ouverte ou fermée"),
    ('p028', 31, "Il faut qu'une porte soit ouverte ou fermée", 'work_title', "Il faut qu'une porte soit ouverte ou fermée", "Il faut qu' une porte soit ouverte ou fermée"),
    ('p030', 1, 'Monna Vanna', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 1, 'Herbst', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 2, 'Der arme Heinrich', 'genre', 'Deutsche-Sage', 'Deutche-Sage.'),
    ('p030', 3, 'Der arme Heinrich', 'genre', 'Deutsche-Sage', 'Deutsche-Sage.'),
    ('p030', 4, 'Militärfromm', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 4, "Loso's Vater", 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 5, 'Fuhrmann Henschel', 'genre', 'Drama', 'Drama.'),
    ('p030', 6, 'Fuhrmann Henschel', 'genre', 'Drama', 'Drama.'),
    ('p030', 7, 'Renaissance', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 7, 'Militärfromm', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 8, 'Die Ehre', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 14, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p030', 14, 'La famille Bolero', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p030', 16, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p030', 16, 'La famille Bolero', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p030', 17, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p030', 17, 'La famille Bolero', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p030', 18, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p030', 18, 'La famille Bolero', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p030', 19, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p030', 19, 'La famille Bolero', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p030', 21, 'La dormeuse', 'genre', 'drame', 'drame.'),
    ('p030', 21, 'La souris', 'genre', 'saynète', 'saynète.'),
    ('p030', 23, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p030', 23, 'La famille Boléro', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p032', 19, 'Жаворонокъ', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 22, "Il faut qu'une porte soit ouverte ou fermée", 'work_title', "Il faut qu'une porte soit ouverte ou fermée", "Il faut qu' une porte soit ouverte ou fermée"),
    ('p032', 23, 'La dormeuse', 'genre', 'drame', 'drame.'),
    ('p032', 24, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p032', 24, 'La famille Bolero', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p032', 26, 'La dormeuse', 'genre', 'drame', 'drame.'),
    ('p032', 28, 'Au téléphone', 'genre', 'pièce', 'pièce.'),
    ('p032', 28, 'La famille Boléro', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p032', 30, 'La maison', 'genre', 'pièce', 'pièce.'),
    ('p033', 6, 'Закатъ', 'genre', 'очерки', 'очерки.'),
    ('p033', 8, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p034', 19, 'La maison', 'genre', 'pièce', 'pièce.'),
    ('p034', 21, 'La maison', 'genre', 'pièce', 'pièce.'),
    ('p034', 23, 'La maison', 'genre', 'pièce', 'pièce.'),
    ('p035', 12, 'Сильные и слабые', 'genre', 'пьеса', 'пьеса.'),
    ('p035', 18, 'Закатъ', 'genre', 'очерки', 'очерки.'),
    ('p036', 3, 'Марсъ, Ѳемида и Эскулапъ', 'genre', 'фарсъ', 'фарсъ.'),
    ('p036', 3, 'Драма у телефона', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p005', 16, 'Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя', 'work_title', 'Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя', 'Женская логика (Миссъ Гоббсъ)'),
    ('p005', 20, 'Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя', 'work_title', 'Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя', 'Женская логика (Миссъ Гоббсъ)'),
    ('p005', 24, 'Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя', 'work_title', 'Женская логика (Миссъ Гоббсъ), ком. Завтракъ у предводителя', 'Женская логика (Миссъ Гоббсъ)'),
    ('p019', 26, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p019', 40, 'Волки и овцы', 'work_title', 'Волки и овцы', 'Волки н овцы'),
]
CELL = [
    ('p006', 13, 'receipts_text', '3597 р. 30 к.', '3597 р. 30 к,'),
    ('p011', 28, 'receipts_text', '337 р. 27 к.', '337 п. 27 к.'),
    ('p013', 23, 'receipts_text', '411 р. 53 к.', '411 р, 53 к.'),
    ('p013', 30, 'receipts_text', '446 р. 92 к.', '446 р. 92 е.'),
    ('p023', 35, 'receipts_text', '1297 р. 88 к.', '1297 р, 88 к,'),
    ('p024', 27, 'receipts_text', '611 р. 75 к.', '611 р, 75 к.'),
    ('p027', 10, 'receipts_text', '2000 р. 60 к.', '2000 р. 60 к'),
    ('p034', 9, 'receipts_text', '1271 р. 65 к.', '1 271 р. 65 к.'),
    ('p036', 10, 'receipts_text', '2311 р. 08 к.', '2 311 р. 08 к.'),
    ('p002', 34, 'receipts_text', '1064 р. 52½ к.', '1064 р. 52¹/₂ к.'),
    ('p004', 30, 'receipts_text', '1156 р. 62½ к.', '1156 р. 62¹/₂ к.'),
    ('p004', 37, 'receipts_text', '1098 р. 62½ к.', '1098 р. 62¹/₂ к.'),
    ('p008', 29, 'receipts_text', '1281 р. 67½ к.', '1281 р. 67¹/₂ к.'),
    ('p008', 35, 'receipts_text', '1213 р. 42½ к.', '1213 р. 42¹/₂ к.'),
    ('p010', 28, 'receipts_text', '961 р. 12½ к.', '961 р. 12¹/₂ к.'),
    ('p010', 36, 'receipts_text', '980 р. 12½ к.', '980 р. 12¹/₂ к.'),
    ('p014', 33, 'receipts_text', '1761 р. 77½ к.', '1761 р. 77¹/₂ к.'),
    ('p016', 24, 'receipts_text', '1295 р. 42½ к.', '1295 р. 42¹/₂ к.'),
    ('p018', 37, 'receipts_text', '1376 р. 42½ к.', '1376 р. 42¹/₂ к.'),
    ('p018', 45, 'receipts_text', '1116 р. 42½ к.', '1116 р. 42¹/₂ к.'),
    ('p020', 30, 'receipts_text', '1724 р. 67½ к.', '1724 р. 67¹/₂ к.'),
    ('p020', 37, 'receipts_text', '1288 р. 17½ к.', '1288 р. 17¹/₂ к.'),
    ('p022', 29, 'receipts_text', '1159 р. 42½ к.', '1159 р. 42¹/₂ к.'),
    ('p024', 28, 'receipts_text', '1574 р. 92½ к.', '1574 р. 92¹/₂ к.'),
    ('p024', 34, 'receipts_text', '1557 р. 67½ к.', '1557 р. 67¹/₂ к.'),
    ('p026', 20, 'receipts_text', '1447 р. 92½ к.', '1447 р. 92¹/₂ к.'),
    ('p019', 31, 'receipts_text', '357 р. 93 к.', '357 р, 93 к.'),
    ('p027', 11, 'receipts_text', '2982 р. 01 к.', '2982 р. 01 к,'),
    ('p010', 33, 'annotation', 'Спектакль для учащейся молодежи', 'Спектакль для учащейся молодежи.'),
    ('p013', 8, 'annotation', 'Въ пользу убѣжища для престарѣлыхъ артистовъ и ихъ семействъ. Музыкально-Литературный вечеръ.', 'Въ пользу убѣжища для престарѣлыхъ артистовъ и ихъ семействъ.'),
    ('p014', 30, 'annotation', 'Bénéfice de M-me Desclauzas, Le Postscriptum, com. Le billet de logement, com.-vaud.', 'Bénéfice de M-me Desçlauzas,'),
    ('p017', 4, 'annotation', 'бенефись г-жи Дейши-Сіоницкой.', 'Бенефисъ г-жи Дейши-Сіоницкой.'),
    ('p022', 34, 'annotation', 'Спектакль для учащейся молодежи.', 'Спектакль для учащейся молодежи'),
    ('p026', 28, 'annotation', 'Bénéfice de M-elle Baretty.', 'Bénéfice de M-elle Barety.'),
    ('p026', 30, 'annotation', 'Спектакль для учащіеся молодежи. Плоды просвѣщенія, ком.', 'Спектакль для учащейся молодежи.'),
    ('p026', 31, 'annotation', 'Побѣда, сц.', None),
    ('p026', 32, 'annotation', 'Бенефисъ г-жи Потоцкой. Жаворонокъ, пьеса. Осенняя скука, др. сц.', 'Бенефисъ г-жи Потоцкой.'),
    ('p026', 33, 'annotation', 'Жаворонокъ, пьеса.', None),
    ('p026', 36, 'annotation', 'Жаворонокъ, пьеса.', None),
    ('p026', 38, 'annotation', 'Воспитатель Флаксманъ, ком. Красный цвѣтокъ, драм. эт.', None),
    ('p026', 39, 'annotation', 'Миссъ Гоббсъ, ком. Великая тайна, эт.', None),
    ('p026', 45, 'annotation', 'Der blinde Passagier, Lustspiel.', None),
    ('p026', 46, 'annotation', 'Der blinde Passagier, Lustspiel.', None),
    ('p030', 15, 'annotation', 'Спектакль для учащейся молодежи.', 'Спектакль для учашейся молодежи.'),
]
SPLIT = [
    ('p012', 24, 'Наканунѣ, возможный случай', None, 'Наканунѣ', 'возможный случай'),
    ('p014', 19, 'Наканунѣ, возможный случай', None, 'Наканунѣ', 'возможный случай'),
    ('p024', 22, 'Наканунѣ, возможный случай', None, 'Наканунѣ', 'возможный случай.'),
    ('p036', 1, 'Наканунѣ, возможный случай', '', 'Наканунѣ', 'возможный случай'),
    ('p022', 14, 'Ломоносовъ, ист.-был. сцены', None, 'Ломоносовъ', 'ист.-был. сцены.'),
    ('p022', 18, 'Ломоносовъ, истор.-быт. сцены', None, 'Ломоносовъ', 'истор.-быт. сцены'),
    ('p022', 20, 'Ломоносовъ, истор.-быт. сцены', None, 'Ломоносовъ', 'истор.-быт. сцены'),
    ('p025', 6, 'Снѣгурочка, весенняя сказка.', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p035', 22, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
]
APPEND = [
    ('p005', 16, ['Женская логика (Миссъ Гоббсъ)'], {'work_title': 'Завтракъ у предводителя', 'genre': 'ком.'}),
    ('p005', 20, ['Женская логика (Миссъ Гоббсъ)'], {'work_title': 'Завтракъ у предводителя', 'genre': 'ком.'}),
    ('p005', 24, ['Женская логика (Миссъ Гоббсъ)'], {'work_title': 'Завтракъ у предводителя', 'genre': 'ком.'}),
    ('p013', 8, [], {'work_title': 'Музыкально-Литературный вечеръ', 'genre': None}),
]
DASH = [
    ('p018', 'Александринскій театръ.', '21 Суббота.', 'unspecified'),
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
