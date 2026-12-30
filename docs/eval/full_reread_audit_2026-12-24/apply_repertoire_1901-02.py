"""Full re-read audit, Repertoire 1901-02: every item that needs no ruling (findings.md, "Repertoire 1901-02").

RG 2026-12-30: "okay, let's pick up on 1901-02." Method, standing rules and conventions as in apply_repertoire_1900-01.py:
two blind readers per image (76 reads, pages p000-p037), every disagreement checked on the scan
(check/checked_0102.csv, 425 rows), misprints kept as printed (RG 2026-12-24), date cells, receipts and notes as printed.

Dates: stops after the weekday restored where printed; «3 Суббо та.» (3 Nov, p010: letter-spaced, with stop).
Works: stops after genres restored where printed; comma slips kept («Привалъ кавалеріи, бал,», «Grasse matinée, com,»,
«Virtus Antiqua, сказка,», «Іоаннъ Лейденскій, оп,», «Комета, эпизодъ,», «Alt Heidelberg, Lustspiel,», «La main,
mimodrame,», «Севильскій цирюльиикъ, ком,»); «ком -вод.» (Синичкинъ), «com -bouffe.» (L'inconnue); «Правда– хорошо, а
счастье - лучше» (14 Dec Мих., dashes as printed).
Misprints the database had silently corrected, restored (wrong sorts; «с» for «е» with no trace of a bar, as
«Эсмсральда»/«Макбстъ» 1890-91, RG "Yes, as printed"): «Бурсломъ» (25 Sep Малый), «Соломепная шляпка» (1 Oct Новый),
«фант. сказва.» (14 Nov Новый), «Лаксйская» (9 Dec Алекс. morning), «Евгеній Онѣгинъ, оц.» (5 Dec Большой),
«Ирпнинская община» (5 Dec Малый), «Отрѣзаниый ломоть» (11 Dec Малый), «Волшсбный башмачекъ» (30 Dec Большой evening),
«Кармепъ» (3 Feb Мар. morning), «Бой бабочскъ» (27 Jan Алекс.), «Ночкое» (28 Jan Новый), «Разговоръ двухъ ламъ» (24 Feb
Малый), «Севильскій цирюльиикъ» (22 Feb Новый morning), «Балстный дивертиссементъ» (20 Apr Большой), «Евгепій Онѣгинъ»
(28 Apr Новый).
Structural: 4 «Снѣгурочка, весенняя сказка» cells stored as one title split into title + genre (SPLIT).
Receipts: «2788 р. 01 к,», «3563 р. — к,», «3588 р. 50 р.» (14 Nov Мар. evening, р. for к.), «2006 р. - к.» (hyphen),
«1048 р 69 к.», «1241р. 69 к.»; every precomposed «½» / «¹⁄₂» set to «¹/₂» (built-up fraction in the print).
Notes: 20 Apr Большой benefit note held the bill lines too -- now only the banner «Бенефисъ вторыхъ режиссеровъ и
суфлеровъ.» (the lines are already works); stops/commas/capitals as printed (Brouette., Левкѣевой, Бенефисъ оркестра.,
Valbel,, Глинкѣ.); «secoursmutuel» (9 Mar Мих.); «Музыкально - Литературный» (1 Dec Большой, spaced hyphen).

NOT edited here:
- «Закатъ» (20 Sep Малый): third letter is a heavily inked к, not н (RG 2026-12-30: "It's к (Закатъ)"); stored form kept.
- Open gaps for RG to read in the volume (season_stat_gap 1901-02-04/-06/-07): «1?31 р. 35 к.» (30 Dec Большой
  morning), «9?5 р. 81 к.» (24 Jan Малый, stored 955; readers 985), «3?33 р. 50 к.» (14 Dec Мар., stored 3133),
  «35?0 р. 5? к.» (24 Jan Мар., stored 59 к.; readers 50).
- Held for RG's final-stop question: stops after bare titles and scope lines («2-е д. бал. Пахита.», «3-й актъ бал.
  Спящая красавица.», «1-е д. оперет. Птички пѣвчія.», «Апоѳеозъ.», «Intermède.», the 20 Apr Большой lines, ...).
- Read as intended: broken dashes «1770 р. -- к.» (29 Jan Мих.), «1473 р. -- к.» (16 Feb Мих.); «Лакме» (27 Nov
  Большой: a speck above е, no «Лакмé» anywhere in the corpus); «985» not applied (see above).
- Scope prefixes stay in the work line («2-е дѣйств. Пахита.», 12 Sep Новый). 14 Nov free-performance banner stays on
  the Маріинскій morning cell (season_stat_gap 1901-02-08). Lone dashes: not notes. Apostrophe glyphs: cosmetic.
- «19¹ ₂ к.» (27 Mar Мих.): no slash inked; kept.

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1901-02.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-30 (two blind readers + scan zoom)"
P = "repertoire_1901-02_"

DATES = [
    ('p010', [3, 16], '3 Суббота.', '3 Суббо та.'),
    ('p010', [27], '1 Четвергъ', '1 Четвергъ.'),
    ('p010', [28], '2 Пятница', '2 Пятница.'),
    ('p010', [29], '3 Суббота', '3 Суббо та.'),
    ('p010', [33], '7 Среда', '7 Среда.'),
    ('p010', [34], '8 Четвергъ', '8 Четвергъ.'),
    ('p010', [35], '9 Пятница', '9 Пятница.'),
    ('p010', [36], '10 Суббота', '10 Суббота.'),
    ('p011', [24], '1 Четвергъ', '1 Четвергъ.'),
    ('p011', [25], '2 Пятница', '2 Пятница.'),
    ('p011', [26], '3 Суббота', '3 Суббота.'),
    ('p011', [31], '7 Среда', '7 Среда.'),
    ('p011', [32], '8 Четвергъ', '8 Четвергъ.'),
    ('p011', [33], '9 Пятница', '9 Пятница.'),
    ('p011', [34], '10 Суббота', '10 Суббота.'),
    ('p019', [34], '21 Пятница', '21 Пятница.'),
    ('p019', [35], '22 Суббота', '22 Суббота.'),
    ('p019', [36], '26 Среда', '26 Среда.'),
    ('p021', [33], '1 Вторникъ', '1 Вторникъ.'),
    ('p021', [34, 35], '2 Среда', '2 Среда.'),
    ('p021', [36], '3 Четвергъ', '3 Четвергъ.'),
    ('p021', [37], '4 Пятница', '4 Пятница.'),
    ('p021', [42], '9 Среда', '9 Среда.'),
    ('p021', [43], '10 Четвергъ', '10 Четвергъ.'),
    ('p021', [44], '11 Пятница', '11 Пятница.'),
    ('p027', [28], '7 Четвергъ', '7 Четвергъ.'),
    ('p027', [36], '14 Четвергъ', '14 Четвергъ.'),
    ('p028', [39, 40], '21 Четвергъ', '21 Четвергъ.'),
    ('p028', [41, 42], '22 Пятница', '22 Пятница.'),
    ('p030', [24], '5 Вторникъ', '5 Вторникъ.'),
    ('p030', [25], '6 Среда', '6 Среда.'),
    ('p030', [26], '7 Четвергъ', '7 Четвергъ.'),
    ('p030', [27], '8 Пятница', '8 Пятница.'),
    ('p030', [28], '9 Суббота', '9 Суббота.'),
    ('p030', [31], '12 Вторникъ', '12 Вторникъ.'),
    ('p030', [32], '13 Среда', '13 Среда.'),
    ('p030', [33], '14 Четвергъ', '14 Четвергъ.'),
    ('p030', [34], '15 Пятница', '15 Пятница.'),
    ('p031', [1, 12, 23], '5 Вторникъ', '5 Вторникъ.'),
    ('p031', [2, 13, 24], '6 Среда', '6 Среда.'),
    ('p031', [3, 14, 25], '7 Четвергъ', '7 Четвергъ.'),
    ('p031', [4, 15, 26], '8 Пятница', '8 Пятница.'),
    ('p031', [5, 16, 27], '9 Суббота', '9 Суббота.'),
    ('p031', [8, 19, 30], '12 Вторникъ', '12 Вторникъ.'),
    ('p031', [9, 20, 31], '13 Среда', '13 Среда.'),
    ('p031', [10, 21, 32], '14 Четвергъ', '14 Четвергъ.'),
    ('p031', [11, 22, 33], '15 Пятница', '15 Пятница.'),
    ('p033', [13, 24], '26 Вторникъ', '26 Вторникъ.'),
    ('p033', [15, 26], '28 Четвергъ', '28 Четвергъ.'),
    ('p033', [22, 33], '4 Четвергъ', '4 Четвергъ.'),
    ('p037', [23], '25 Четвергъ', '25 Четвергъ.'),
    ('p037', [24], '26 Пятница', '26 Пятница.'),
    ('p037', [25], '27 Суббота', '27 Суббота.'),
    ('p037', [29], '1 Среда', '1 Среда.'),
    ('p037', [30], '2 Четвергъ', '2 Четвергъ.'),
    ('p037', [31], '3 Пятница', '3 Пятница.'),
]
WORKS = [
    ('p000', 35, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 14, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 16, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 17, 'Закатъ', 'genre', 'очерки', 'очерки.'),
    ('p001', 19, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 19, 'Предложеніе', 'genre', 'шутка', 'шутка.'),
    ('p001', 22, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 33, 'Разрывъ-трава', 'genre', 'сказка', 'сказка.'),
    ('p002', 15, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p002', 28, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p002', 35, 'Красный цвѣтокъ', 'genre', 'др. этюдъ', 'др. этюдъ.'),
    ('p003', 15, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p003', 22, 'Буреломъ', 'work_title', 'Буреломъ', 'Бурсломъ'),
    ('p003', 22, 'Бурсломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p003', 26, 'Разрывъ-трава', 'genre', 'фантаст. сказка', 'фантаст. сказка.'),
    ('p003', 30, 'Разрывъ-трава', 'genre', 'сказка', 'сказка.'),
    ('p003', 34, 'Разрывъ-трава', 'genre', 'сказка', 'сказка.'),
    ('p003', 36, 'Разрывъ-трава', 'genre', 'сказка', 'сказка.'),
    ('p004', 11, 'Привалъ кавалеріи', 'genre', 'бал.', 'бал,'),
    ('p004', 15, 'Замѣстительницы', 'genre', 'пьеса', 'пьеса.'),
    ('p003', 17, 'Закатъ', 'genre', 'очерки', 'очерки.'),
    ('p004', 23, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 28, 'Исторія одного увлеченія', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 32, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 33, 'Frêle et forte', 'genre', 'drame', 'drame.'),
    ('p004', 34, 'Frêle et forte', 'genre', 'drame', 'drame.'),
    ('p005', 18, 'Двѣ судьбы', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 22, 'Двѣ судьбы', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 25, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p005', 27, 'Соломенная шляпка', 'work_title', 'Соломенная шляпка', 'Соломепная шляпка'),
    ('p005', 28, 'Разрывъ-трава', 'genre', 'сказка', 'сказка.'),
    ('p005', 31, 'Разрывъ-трава', 'genre', 'сказка', 'сказка.'),
    ('p005', 35, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p006', 14, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 16, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 21, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 25, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 27, 'Frêle et forte', 'genre', 'drame', 'drame.'),
    ('p006', 29, 'Frêle et forte', 'genre', 'drame', 'drame.'),
    ('p006', 31, 'Marthe', 'genre', 'pièce', 'pièce.'),
    ('p006', 32, 'Marthe', 'genre', 'pièce', 'pièce.'),
    ('p006', 33, 'Сообщники', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 34, 'Marthe', 'genre', 'pièce', 'pièce.'),
    ('p006', 35, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 36, 'Marthe', 'genre', 'pièce', 'pièce.'),
    ('p007', 2, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p007', 4, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p007', 8, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p007', 21, 'Закатъ', 'genre', 'очерки', 'очерки.'),
    ('p007', 27, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p008', 19, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 23, 'Акростихъ', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 24, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 33, 'Le partage', 'genre', 'pièce', 'pièce.'),
    ('p008', 34, 'Le partage', 'genre', 'pièce', 'pièce.'),
    ('p008', 36, 'Le partage', 'genre', 'pièce', 'pièce.'),
    ('p008', 37, 'Исторія одного увлеченія', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 37, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p009', 2, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p009', 5, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p009', 29, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p009', 33, 'Въ глуши', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 34, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p010', 26, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 27, 'Le partage', 'genre', 'pièce', 'pièce.'),
    ('p010', 28, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 28, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p011', 6, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p011', 24, 'Въ глуши', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 29, 'Въ глуши', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 30, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p011', 32, 'Въ глуши', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 16, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 2, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p013', 12, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p013', 22, 'Двѣ судьбы', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 28, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказва.'),
    ('p013', 34, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p013', 35, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('p014', 16, 'Закатъ', 'genre', 'очерки', 'очерки.'),
    ('p015', 11, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p015', 25, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p015', 28, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p016', 14, 'Исторія одного увлеченія', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 14, 'Великая тайна', 'genre', 'этюдъ', 'этюдъ.'),
    ('p016', 18, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 19, 'Лакейская', 'work_title', 'Лакейская', 'Лаксйская'),
    ('p016', 22, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 24, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 25, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p016', 29, 'Grasse matinée', 'genre', 'com.', 'com,'),
    ('p016', 30, 'Красный цвѣтокъ', 'genre', 'др этюдъ', 'др этюдъ.'),
    ('p016', 31, 'Roger la Honte', 'genre', 'drame', 'drame.'),
    ('p016', 32, 'Roger la Honte', 'genre', 'drame', 'drame.'),
    ('p016', 33, 'Красный цвѣтокъ', 'genre', 'др. этюдъ', 'др. этюдъ.'),
    ('p016', 34, 'Roger la Honte', 'genre', 'drame', 'drame.'),
    ('p016', 36, 'Roger la Honte', 'genre', 'drame', 'drame.'),
    ('p016', 37, 'Правда—хорошо, а счастье—лучше', 'work_title', 'Правда—хорошо, а счастье—лучше', 'Правда– хорошо, а счастье - лучше'),
    ('p017', 1, 'Евгеній Онѣгинъ', 'genre', 'оп.', 'оц.'),
    ('p017', 11, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p017', 13, 'Ирининская община', 'work_title', 'Ирининская община', 'Ирпнинская община'),
    ('p017', 20, 'Отрѣзанный ломоть', 'work_title', 'Отрѣзанный ломоть', 'Отрѣзаниый ломоть'),
    ('p017', 27, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p017', 36, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p018', 19, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p018', 21, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p018', 23, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p018', 28, 'Virtus Antiqua', 'genre', 'сказка.', 'сказка,'),
    ('p018', 31, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p019', 6, 'Іоаннъ Лейденскій', 'genre', 'оп.', 'оп,'),
    ('p019', 21, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p019', 23, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p019', 37, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 17, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p020', 18, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 18, 'Virtus antiqua', 'genre', 'сказка', 'сказка.'),
    ('p020', 19, 'Virtus antiqua', 'genre', 'сказка', 'сказка.'),
    ('p020', 20, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p020', 21, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 26, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 27, 'Грѣхъ да бѣда на кого не живетъ', 'genre', 'драма', 'драма.'),
    ('p020', 28, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p020', 30, 'Crime et châtiment', 'genre', 'scène', 'scène.'),
    ('p020', 32, 'Crime et châtiment', 'genre', 'scène', 'scène.'),
    ('p020', 34, 'Crime et châtiment', 'genre', 'scène', 'scène.'),
    ('p020', 36, 'Le fils surnaturel', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p020', 38, 'Le fils surnaturel', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p020', 39, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p020', 40, 'Le fils surnaturel', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p021', 2, 'Волшебный башмачекъ', 'work_title', 'Волшебный башмачекъ', 'Волшсбный башмачекъ'),
    ('p021', 12, 'Боярыня Вѣра Шелога', 'genre', 'прологъ', 'прологъ.'),
    ('p021', 18, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 21, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 25, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 29, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p021', 31, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p021', 33, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p021', 40, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p022', 2, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p022', 5, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 10, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p022', 11, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 27, 'Le fils surnaturel', 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p022', 31, 'Комета', 'genre', 'эпизодъ', 'эпизодъ,'),
    ('p023', 17, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 12, 'Карменъ', 'work_title', 'Карменъ', 'Кармепъ'),
    ('p024', 14, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 16, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p024', 30, 'Бой бабочекъ', 'work_title', 'Бой бабочекъ', 'Бой бабочскъ'),
    ('p024', 33, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p025', 25, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p025', 27, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p025', 29, 'Ночное', 'work_title', 'Ночное', 'Ночкое'),
    ('p025', 34, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p026', 15, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p026', 21, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 22, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p026', 23, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p026', 24, 'Левъ Гурычъ Синичкинъ', 'genre', 'ком-вод.', 'ком -вод.'),
    ('p026', 25, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p026', 26, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p026', 27, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 33, 'La Tosca', 'genre', 'drame', 'drame.'),
    ('p026', 35, 'La Tosca', 'genre', 'drame', 'drame.'),
    ('p026', 37, 'La Tosca', 'genre', 'drame', 'drame.'),
    ('p027', 24, 'Въ отвѣтѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 28, 'Разрывъ-трава', 'genre', 'фантаст. сказка', 'фантаст. сказка.'),
    ('p028', 16, 'Летучая мышь', 'genre', 'оперетта', 'оперетта.'),
    ('p028', 17, "L'inconnue", 'genre', 'com.-bouffe', 'com -bouffe.'),
    ('p028', 18, "L'inconnue", 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p028', 20, "L'inconnue", 'genre', 'com.-bouffe', 'com.-bouffe.'),
    ('p028', 22, 'La Tosca', 'genre', 'drame', 'drame.'),
    ('p028', 33, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p028', 35, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p028', 37, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p028', 39, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p028', 41, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p028', 44, 'Фаустъ', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p028', 46, 'Акростихъ', 'genre', 'пьеса', 'пьеса.'),
    ('p028', 47, 'Die Burgruine', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p029', 29, 'Разговоръ двухъ дамъ', 'work_title', 'Разговоръ двухъ дамъ', 'Разговоръ двухъ ламъ'),
    ('p029', 32, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p029', 40, 'Севильскій цирюльникъ', 'work_title', 'Севильскій цирюльникъ', 'Севильскій цирюльиикъ'),
    ('p029', 40, 'Севильскій цирюльиикъ', 'genre', 'ком.', 'ком,'),
    ('p029', 42, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p029', 44, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p030', 16, "L'énigme", 'genre', 'pièce', 'pièce.'),
    ('p030', 16, 'La main', 'genre', 'mimodrame', 'mimodrame.'),
    ('p032', 12, 'Die Fee Caprice', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 12, 'Literatur', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 13, 'Die Fee Caprice', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 13, 'Literatur', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 14, 'Das grosse Licht', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p032', 15, 'Das grosse Licht', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p032', 16, 'Das grosse Licht', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p032', 17, 'Alt Heidelberg', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 18, 'Alt Heidelberg', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 19, 'Alt Heidelberg', 'genre', 'Lustspiel', 'Lustspiel,'),
    ('p032', 20, 'Es lebe das Leben', 'genre', 'Drama', 'Drama.'),
    ('p032', 21, 'Es lebe das Leben', 'genre', 'Drama', 'Drama.'),
    ('p032', 22, 'Es lebe das Leben', 'genre', 'Drama', 'Drama.'),
    ('p032', 24, "L'énigme", 'genre', 'pièce nouvelle', 'pièce nouvelle.'),
    ('p032', 24, 'La main', 'genre', 'mimodrame', 'mimodrame.'),
    ('p032', 26, "L'énigme", 'genre', 'pièce nouvelle', 'pièce nouvelle.'),
    ('p032', 26, 'La main', 'genre', 'mimodrame', 'mimodrame,'),
    ('p032', 27, "L'énigme", 'genre', 'pièce nouvelle', 'pièce nouvelle.'),
    ('p032', 27, 'La main', 'genre', 'mimodrame', 'mimodrame.'),
    ('p032', 28, 'Marcel', 'genre', 'drame', 'drame.'),
    ('p032', 29, 'Marcel', 'genre', 'drame', 'drame.'),
    ('p032', 31, 'Marcel', 'genre', 'drame', 'drame.'),
    ('p032', 33, 'Marcel', 'genre', 'drame', 'drame.'),
    ('p034', 12, 'Lebenshunger', 'genre', 'Drama', 'Drama.'),
    ('p034', 16, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p034', 19, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p034', 24, 'La dame aux camélias', 'genre', 'drame', 'drame.'),
    ('p034', 25, 'La dame aux camélias', 'genre', 'drame', 'drame.'),
    ('p034', 26, "L'énigme", 'genre', 'pièce', 'pièce.'),
    ('p034', 27, 'La dame aux camélias', 'genre', 'drame', 'drame.'),
    ('p034', 33, 'La dame aux camélias', 'genre', 'drame', 'drame.'),
    ('p035', 7, 'Балетный дивертиссементъ', 'work_title', 'Балетный дивертиссементъ', 'Балстный дивертиссементъ'),
    ('p035', 26, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p035', 28, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p035', 31, 'Разрывъ-трава', 'genre', 'фант. сказка', 'фант. сказка.'),
    ('p036', 15, 'Комета', 'genre', 'эпизодъ', 'эпизодъ.'),
    ('p036', 19, 'Лишенный правъ', 'genre', 'пьеса', 'пьеса.'),
    ('p037', 4, 'Евгеній Онѣгинъ', 'work_title', 'Евгеній Онѣгинъ', 'Евгепій Онѣгинъ'),
]
CELL = [
    ('p011', 1, 'receipts_text', '2788 р. 01 к.', '2788 р. 01 к,'),
    ('p012', 4, 'receipts_text', '3588 р. 50 к.', '3588 р. 50 р.'),
    ('p018', 14, 'receipts_text', '3563 р. — к.', '3563 р. — к,'),
    ('p024', 17, 'receipts_text', '2006 р. — к.', '2006 р. - к.'),
    ('p024', 31, 'receipts_text', '1048 р. 69 к.', '1048 р 69 к.'),
    ('p037', 27, 'receipts_text', '1241 р. 69 к.', '1241р. 69 к.'),
    ('p004', 29, 'receipts_text', '1196 р. 77½ к.', '1196 р. 77¹/₂ к.'),
    ('p004', 31, 'receipts_text', '672 р. 22½ к.', '672 р. 22¹/₂ к.'),
    ('p006', 27, 'receipts_text', '784 р. 97½ к.', '784 р. 97¹/₂ к.'),
    ('p006', 29, 'receipts_text', '477 р. 12½ к.', '477 р. 12¹/₂ к.'),
    ('p006', 34, 'receipts_text', '666 р. 12½ к.', '666 р. 12¹/₂ к.'),
    ('p006', 36, 'receipts_text', '509 р. 22½ к.', '509 р. 22¹/₂ к.'),
    ('p014', 32, 'receipts_text', '649 р. 37½ к.', '649 р. 37¹/₂ к.'),
    ('p016', 29, 'receipts_text', '1364 р. 87½ к.', '1364 р. 87¹/₂ к.'),
    ('p016', 36, 'receipts_text', '533 р. 37½ к.', '533 р. 37¹/₂ к.'),
    ('p018', 38, 'receipts_text', '1493 р. 62½ к.', '1493 р. 62¹/₂ к.'),
    ('p018', 42, 'receipts_text', '1248 р. 72½ к.', '1248 р. 72¹/₂ к.'),
    ('p022', 32, 'receipts_text', '1015 р. 22½ к.', '1015 р. 22¹/₂ к.'),
    ('p024', 15, 'receipts_text', '1209 р. 97½ к.', '1209 р. 97¹/₂ к.'),
    ('p024', 22, 'receipts_text', '1067 р. 22½ к.', '1067 р. 22¹/₂ к.'),
    ('p028', 23, 'receipts_text', '1097 р. 27½ к.', '1097 р. 27¹/₂ к.'),
    ('p032', 21, 'receipts_text', '2528 р. 84¹⁄₂ к.', '2528 р. 84¹/₂ к.'),
    ('p036', 23, 'receipts_text', '697 р. 52½ к.', '697 р. 52¹/₂ к.'),
    ('p036', 27, 'receipts_text', '763 р. 62½ к.', '763 р. 62¹/₂ к.'),
    ('p010', 36, 'annotation', 'Bénéfice de M-r Brouette', 'Bénéfice de M-r Brouette.'),
    ('p015', 8, 'annotation', 'Музыкально-Литературный вечеръ въ пользу Убѣжища для престарѣлыхъ артистовъ.', 'Музыкально - Литературный вечеръ въ пользу Убѣжища для престарѣлыхъ артистовъ.'),
    ('p018', 28, 'annotation', 'Бенефисъ г-жи Левкѣевой.', 'Бенефисъ г-жи Левкѣевой'),
    ('p025', 7, 'annotation', 'бенефисъ оркестра.', 'Бенефисъ оркестра.'),
    ('p028', 28, 'annotation', 'Bénéfice de M-r Valbel.', 'Bénéfice de M-r Valbel,'),
    ('p030', 16, 'annotation', "Représentation au bénéfice de l'Association de secours mutuel des artistes dramatiques russes et français.", "Représentation au bénéfice de l'Association de secoursmutuel des artistes dramatiques russes et français."),
    ('p030', 29, 'annotation', 'Концертъ въ пользу фонда на сооруженіе въ С.-Петербургѣ памятника М. И. Глинкѣ', 'Концертъ въ пользу фонда на сооруженіе въ С.-Петербургѣ памятника М. И. Глинкѣ.'),
    ('p035', 7, 'annotation', 'Бенефисъ вторыхъ режиссеровъ и суфлеровъ.\n3-е и 4-е д. оп. Гугеноты.\nСцена 5-го д. траг. Макбетъ.\n3-е д. ком. Горе отъ ума.\nКонцертное отдѣленіе.\nБалетный дивертиссементъ.', 'Бенефисъ вторыхъ режиссеровъ и суфлеровъ.'),
]
SPLIT = [
    ('p001', 25, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p009', 23, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p015', 23, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p015', 30, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
]
DASH = []
SWAP = []
REMOVE = []
APPEND = []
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
