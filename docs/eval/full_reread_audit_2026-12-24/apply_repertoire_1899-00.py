"""Full re-read audit, Repertoire 1899-00: every item that needs no ruling (findings.md, "Repertoire 1899-00").

RG 2026-12-29: "okay ready to pick back up with the repertoire table audit" (go-ahead for 1899-00). Method, standing
rules and conventions as in apply_repertoire_1898-99.py: two blind readers per image, every disagreement checked on the
scan (check/checked_9900.csv, 372 rows), misprints kept as printed (RG 2026-12-24), date cells as printed, receipts as
printed. Single-page format: pages p000-p037 (p001, p007, p025, p031 had no disagreement).

Dates: stops after the weekday restored where printed (97 cells); «21Вторникъ.» (no space, 21 Sep, p002-p003);
«28 Вторп.» (28 Dec, p019, п for н; checked by Claude). Works: stops after genres restored where printed (пьеса., pièce.,
Lustspiel., Schauspiel., ...); «M-r Choufleuri restera chez lui le.... operette.» four dots as printed (p026: title had
swallowed the genre, rebuilt). Comma slips kept as printed: «Карменъ, оп,» (30 Sep), «Марія Стюартъ, траг,»,
«Жизнь за Царя, оп,» (1 Nov), «фея куколъ, бал,» (28 Dec morning), «Привалъ кавалеріи, бал,» (20 Feb), «Семья
преступника, др,» (21 Apr); receipts «2104 р, 02 к.» (28 Feb Алекс.), «926 р. 50 к·», «2209 р. 70 к», «1155 р. - к.».
Half-kopecks: printed as a built-up fraction (raised 1, slash, lowered 2) throughout; the season's 12 precomposed «½»
set to «¹/₂», the form the other 17 cells already use (both parse; HALF_KOPECK_RE).
Misprints the database had silently corrected, restored: «Неудачиый день» (24 Oct Мих.), «Безъ випы виноватые» (19 Dec
Новый morning), «Сопъ въ лѣтнюю ночь» (29 Dec Новый morning), «Бронзовый копь» (19 Jan Новый), «Le flancé malgré lui»
(23 Apr Мих.); notes «Бенефнсъ Г-на Рябова.» (21 Nov Большой), «Bénéflce de M-r Delorme.» (27 Feb Мих.), «Bénéfice de
M-lle Barety.» (8 Jan Мих.). Notes: «Г-жи Режанъ» (3 Oct), «участіемъ» (8, 11 Feb), stop after «(за 35-лѣтнюю
службу)» (11 Feb Мар.), 19 Jan Мар. Савина benefit note keeps only the banner (scope lines are in the works).
Structural: 19 Feb Новый morning/evening bills and receipts were swapped (print: утро «Лѣсъ, ком.» 636 р. 69 к.;
веч. «Другъ Фритцъ | Изъ-за мышенка | На рѣкѣ» 1081 р. 98 к.); 12 Feb Александринскій printed dash cell appended.

NOT edited here:
- Held for RG's final-stop question: stops after bare titles and scope lines (19 Jan Мар. scope lines, 31 Oct / 21 Nov
  Новый «...карт. ...д. оп.» lines, concert lines 5 + 8 Mar Мар.).
- Stop printed as the title/genre separator («Le petit Lord. com.», «Б-а-ба.... ком.», «...своемъ! ком.»).
- Apostrophe glyphs (’ v '): cosmetic. Lone dashes in dash cells: not notes.
- 2 Feb Мар. receipts «2839 р. 70 к.»: third digit faint; RG read the crop as 3 (2026-12-29), stored value stands.
- 29 Dec Алекс. two bills divided by a rule, no утро/веч. label: stored morning/evening kept (1898-99 precedent).

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1899-00.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1899-00_"

DATES = [
    ('p002', [6, 18, 30], '21 Вторникъ.', '21Вторникъ.'),
    ('p003', [6, 18, 30], '21 Вторникъ.', '21Вторникъ.'),
    ('p006', [29], '13 Среда', '13 Среда.'),
    ('p006', [30], '14 Четвергъ', '14 Четвергъ.'),
    ('p006', [31], '15 Пятница', '15 Пятница.'),
    ('p006', [32], '16 Суббота', '16 Суббота.'),
    ('p006', [37], '21 Четвергъ', '21 Четвергъ.'),
    ('p008', [25], '22 Пятница', '22 Пятница.'),
    ('p008', [26], '23 Суббота', '23 Суббота.'),
    ('p008', [31], '27 Среда', '27 Среда.'),
    ('p008', [32], '28 Четвергъ', '28 Четвергъ.'),
    ('p008', [33], '29 Пятница', '29 Пятница.'),
    ('p008', [34], '30 Суббота', '30 Суббота.'),
    ('p017', [29], '7 Вторникъ', '7 Вторникъ.'),
    ('p017', [30], '8 Среда', '8 Среда.'),
    ('p017', [31], '9 Четвергъ', '9 Четвергъ.'),
    ('p017', [33], '11 Суббота', '11 Суббота.'),
    ('p017', [37], '14 Вторникъ', '14 Вторникъ.'),
    ('p017', [38], '15 Среда', '15 Среда.'),
    ('p019', [10, 23, 24, 37, 38], '28 Вторн.', '28 Вторп.'),
    ('p020', [30, 31], '30 Четвергъ', '30 Четвергъ.'),
    ('p020', [32, 33], '31 Пятница', '31 Пятница.'),
    ('p020', [34], '1 Суббота', '1 Суббота.'),
    ('p020', [38], '4 Вторникъ', '4 Вторникъ.'),
    ('p020', [39, 40], '6 Четвергъ', '6 Четвергъ.'),
    ('p020', [41], '7 Пятница', '7 Пятница.'),
    ('p020', [42], '8 Суббота', '8 Суббота.'),
    ('p021', [15, 16, 27, 28], '30 Четвергъ', '30 Четвергъ.'),
    ('p021', [17, 29, 30], '31 Пятница', '31 Пятница.'),
    ('p021', [18, 31], '1 Суббота', '1 Суббота.'),
    ('p021', [21, 35], '4 Вторникъ', '4 Вторникъ.'),
    ('p021', [22, 36], '6 Четвергъ', '6 Четвергъ.'),
    ('p021', [23, 37], '7 Пятница', '7 Пятница.'),
    ('p021', [24, 38], '8 Суббота', '8 Суббота.'),
    ('p022', [28], '13 Четвергъ', '13 Четвергъ.'),
    ('p022', [35], '20 Четвергъ', '20 Четвергъ.'),
    ('p024', [30], '26 Среда', '26 Среда.'),
    ('p024', [31], '27 Четвергъ', '27 Четвергъ.'),
    ('p024', [32], '28 Пятница', '28 Пятница.'),
    ('p024', [33], '29 Суббота', '29 Суббота.'),
    ('p024', [38], '2 Среда', '2 Среда.'),
    ('p024', [39], '3 Четвергъ', '3 Четвергъ.'),
    ('p032', [27], '16 Четвергъ', '16 Четвергъ.'),
    ('p032', [28], '17 Пятница', '17 Пятница.'),
    ('p032', [29], '18 Суббота', '18 Суббота.'),
    ('p032', [33], '22 Среда', '22 Среда.'),
    ('p032', [34], '23 Четвергъ', '23 Четвергъ.'),
    ('p032', [35], '24 Пятница', '24 Пятница.'),
    ('p032', [36], '25 Суббота', '25 Суббота.'),
    ('p033', [27], '16 Четвергъ', '16 Четвергъ.'),
    ('p033', [28], '17 Пятница', '17 Пятница.'),
    ('p033', [29], '18 Суббота', '18 Суббота.'),
    ('p033', [33], '22 Среда', '22 Среда.'),
    ('p033', [34], '23 Четвергъ', '23 Четвергъ.'),
    ('p033', [35], '24 Пятница', '24 Пятница.'),
    ('p033', [36], '25 Суббота', '25 Суббота.'),
    ('p036', [30], '26 Среда', '26 Среда.'),
    ('p036', [31], '27 Четвергъ', '27 Четвергъ.'),
    ('p036', [32], '28 Пятница', '28 Пятница.'),
    ('p036', [33], '29 Суббота', '29 Суббота.'),
    ('p036', [36], '2 Вторникъ', '2 Вторникъ.'),
    ('p036', [37], '3 Среда', '3 Среда.'),
    ('p036', [38], '4 Четвергъ', '4 Четвергъ.'),
    ('p036', [39], '5 Пятница', '5 Пятница.'),
    ('p037', [18, 31], '27 Четвергъ', '27 Четвергъ.'),
    ('p037', [19, 32], '28 Пятница', '28 Пятница.'),
    ('p037', [23, 36], '2 Вторникъ', '2 Вторникъ.'),
    ('p037', [24, 37], '3 Среда', '3 Среда.'),
    ('p037', [25, 38], '9 Четвергъ', '9 Четвергъ.'),
    ('p037', [26, 39], '5 Пятница', '5 Пятница.'),
]

WORKS = [
    ('p002', 23, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p002', 27, 'Pension de famille', 'genre', 'pièce', 'pièce.'),
    ('p002', 29, 'Pension de famille', 'genre', 'pièce', 'pièce.'),
    ('p002', 30, 'Pension de famille', 'genre', 'pièce', 'pièce.'),
    ('p002', 32, 'Pension de famille', 'genre', 'pièce', 'pièce.'),
    ('p003', 17, 'Двѣ судьбы', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 3, 'Карменъ', 'genre', 'оп.', 'оп,'),
    ('p004', 34, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p005', 14, 'Марія Стюартъ', 'genre', 'траг.', 'траг,'),
    ('p006', 19, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 29, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 37, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p008', 5, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p008', 8, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p008', 13, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p008', 14, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 16, 'Неудачный день', 'work_title', 'Неудачный день', 'Неудачиый день'),
    ('p008', 19, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 21, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 11, 'Жизнь за Царя', 'genre', 'оп.', 'оп,'),
    ('p010', 30, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 35, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 37, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 38, 'Fromont jeune et Risler aîné', 'genre', 'pièce', 'pièce.'),
    ('p011', 16, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 19, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 20, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 23, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 16, 'Fromont jeune et Risler aîné', 'genre', 'pièce', 'pièce.'),
    ('p012', 18, 'Fromont jeune et Risler aîné', 'genre', 'pièce', 'pièce.'),
    ('p012', 25, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p012', 27, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p012', 29, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 30, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 33, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p012', 34, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 9, 'Карнавалъ', 'genre', 'дивертисментъ', 'дивертисментъ.'),
    ('p013', 26, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 33, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 34, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 13, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 14, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p014', 18, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p014', 19, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 24, 'Agence dramatiqus', 'genre', 'scène', 'scène.'),
    ('p015', 14, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 18, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 21, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 20, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 25, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p016', 28, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 33, 'Вторая жена', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 16, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 19, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 23, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 39, 'Colinette', 'genre', 'pièce', 'pièce.'),
    ('p018', 41, 'Colinette', 'genre', 'pièce', 'pièce.'),
    ('p019', 6, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 15, 'Безъ вины виноватые', 'work_title', 'Безъ вины виноватые', 'Безъ випы виноватые'),
    ('p019', 25, 'Сонъ въ лѣтнюю ночь', 'work_title', 'Сонъ въ лѣтнюю ночь', 'Сопъ въ лѣтнюю ночь'),
    ('p019', 37, 'фея куколъ', 'genre', 'бал.', 'бал,'),
    ('p020', 19, 'Colinette', 'genre', 'pièce', 'pièce.'),
    ('p020', 20, 'Colinette', 'genre', 'pièce', 'pièce.'),
    ('p020', 23, 'Colinete', 'genre', 'pièce', 'pièce.'),
    ('p020', 30, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p020', 44, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 10, 'Торжество музъ', 'genre', 'прологъ', 'прологъ.'),
    ('p021', 20, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 26, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 26, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 33, 'Биронъ', 'genre', 'ист. пьеса', 'ист. пьеса.'),
    ('p023', 15, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 19, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 34, 'Бронзовый конь', 'work_title', 'Бронзовый конь', 'Бронзовый копь'),
    ('p024', 31, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 2, 'Биронъ', 'genre', 'истор. пьеса', 'истор. пьеса.'),
    ('p026', 6, 'Биронъ', 'genre', 'истор. пьеса', 'истор. пьеса.'),
    ('p026', 12, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 13, 'Биронъ', 'genre', 'истор. пьеса', 'истор. пьеса.'),
    ('p027', 14, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 17, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 20, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 39, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('p028', 11, 'Weh dem der lügt', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p028', 12, 'Weh dem der, lügt', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p028', 13, 'Weh dem der, Iügt', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p028', 14, 'Onkel Toni', 'genre', 'Comödie', 'Comödie.'),
    ('p028', 14, 'Hinter Schloss und Riegel', 'genre', 'Schwank', 'Schwank.'),
    ('p028', 15, 'Onkel Toni', 'genre', 'Comödie', 'Comödie.'),
    ('p028', 15, 'Hinter Schloss und Riegel', 'genre', 'Schwank', 'Schwank.'),
    ('p028', 36, 'La Mouche', 'genre', 'pièce', 'pièce.'),
    ('p028', 37, 'La Mouche', 'genre', 'pièce', 'pièce.'),
    ('p028', 38, 'De la lune au Japon', 'genre', 'pantomime', 'pantomime.'),
    ('p028', 39, 'La Mouche', 'genre', 'pièce', 'pièce.'),
    ('p028', 40, 'De la lune au Japon', 'genre', 'pantomime', 'pantomime.'),
    ('p028', 41, 'De la lune au Japon', 'genre', 'pantomime', 'pantomime.'),
    ('p028', 42, 'La Mouche', 'genre', 'pièce', 'pièce.'),
    ('p029', 10, 'Привалъ кавалеріи', 'genre', 'бал.', 'бал,'),
    ('p029', 20, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p030', 1, 'Onkel Toni', 'genre', 'Comödie', 'Comödie.'),
    ('p030', 1, 'Hinter Schloss und Riegel', 'genre', 'Schwauk', 'Schwauk.'),
    ('p030', 2, 'Der goldene Käfig', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 2, 'Fastnacht', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 3, 'Der goldene Käfig', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 3, 'Fastnacht', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 4, 'Der goldene Käfig', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 4, 'Fastnacht', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 5, 'Der goldene Käfig', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 5, 'Fastnacht', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 6, 'Heimath', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 7, 'Die Frau vom Meer', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 9, 'Falsche Heilige', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 10, 'Falsche Heilige', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 11, 'Falsche Helige', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 12, 'Hans', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 12, 'Die Schulreiterin', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 14, 'De la lune au Japon', 'genre', 'pantomime', 'pantomime.'),
    ('p030', 17, 'La Mouche', 'genre', 'pièce', 'pièce.'),
    ('p030', 19, 'De la lune au Japon', 'genre', 'pantomime', 'pantomime.'),
    ('p030', 24, 'Le Mouche', 'genre', 'pièce', 'pièce.'),
    ('p032', 1, 'Comtesse Guckerl', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 2, 'Hans', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p032', 2, 'Die sittliche Forderung', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 3, 'Im Weissen Rössl', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 4, 'Als ich wiederkam', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 4, 'Die sittliche Forderung', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 5, 'Als ich wiederkam', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 5, 'Die sittliche Forderung', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 6, 'Als ich wiederkam', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 6, 'Die sittliche Forderung', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 7, 'Jugend von Heute', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 8, 'Als ich wiederkam', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 8, 'Die sittliche Forderung', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 9, 'Jugend von Heute', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 10, 'Jugend von Heute', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 11, 'Die Journalisten', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 12, 'Untreu', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 12, 'Frühlingswende', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 13, 'Im Weissen Rössl', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 13, 'Als ich wiederkam', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p032', 20, 'La Mouche', 'genre', 'pièce', 'pièce.'),
    ('p034', 14, 'Comtesse Guckerl', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p034', 14, 'Frühlingswende', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p034', 15, 'Goldfische', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p034', 15, 'Frühlingswende', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p034', 16, 'Der Königslieutenant', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p035', 22, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p035', 25, 'Семья преступника', 'genre', 'др.', 'др,'),
    ('p036', 19, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p036', 23, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p036', 27, 'Le fiancé malgré lui', 'work_title', 'Le fiancé malgré lui', 'Le flancé malgré lui'),
    ('p037', 3, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p037', 12, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 21, 'M-r Choufleuri restera chez lui le...', 'work_title', 'M-r Choufleuri restera chez lui le...', 'M-r Choufleuri restera chez lui le....'),
    ('p020', 21, 'M-r Choufleuri restera chez lui le....', 'genre', 'operette', 'operette.'),
    ('p020', 22, 'M-r Choufleuri restera chez lui le...', 'work_title', 'M-r Choufleuri restera chez lui le...', 'M-r Choufleuri restera chez lui le....'),
    ('p020', 22, 'M-r Choufleuri restera chez lui le....', 'genre', 'operette', 'operette.'),
    ('p020', 24, 'M-r Choufleuri restera chez lui le...', 'work_title', 'M-r Choufleuri restera chez lui le...', 'M-r Choufleuri restera chez lui le....'),
    ('p020', 24, 'M-r Choufleuri restera chez lui le....', 'genre', 'operette', 'operette.'),
    ('p020', 25, 'M-r Choufleuri restera chez lui le...', 'work_title', 'M-r Choufleuri restera chez lui le...', 'M-r Choufleuri restera chez lui le....'),
    ('p020', 25, 'M-r Choufleuri restera chez lui le....', 'genre', 'operette', 'operette.'),
    ('p026', 18, 'M-r Choufleuri restera chez lui le... opérette', 'work_title', 'M-r Choufleuri restera chez lui le... opérette', 'M-r Choufleuri restera chez lui le....'),
    ('p026', 18, 'M-r Choufleuri restera chez lui le....', 'genre', None, 'opérette.'),
    ('p026', 25, 'M-r Choufleuri restera chez lui le... opérette', 'work_title', 'M-r Choufleuri restera chez lui le... opérette', 'M-r Choufleuri restera chez lui le....'),
    ('p026', 25, 'M-r Choufleuri restera chez lui le....', 'genre', None, 'opérette.'),
    ('p028', 38, "Le Carnaval d'un merle blanc", 'genre', 'folie', 'folie.'),
    ('p028', 40, "Le Carnaval d'un merle blanc", 'genre', 'folie', 'folie.'),
    ('p028', 41, "Le Carnaval d'un merle blanc", 'genre', 'folie', 'folie.'),
    ('p030', 14, "Le Carnaval d'un merle blanc", 'genre', 'folie', 'folie.'),
]

CELL = [
    ('p004', 31, 'annotation', 'Спектакль съ участіемъ г-жи Режанъ.', 'Спектакль съ участіемъ Г-жи Режанъ.'),
    ('p013', 9, 'annotation', 'Бенефисъ Г-на Рябова.', 'Бенефнсъ Г-на Рябова.'),
    ('p020', 27, 'annotation', 'Bénéfice de M-lle Baretty.', 'Bénéfice de M-lle Barety.'),
    ('p022', 10, 'annotation', 'Бенефисъ г-жи Савиной (за 25-лѣтнюю службу). Сцена 4-го д. ком. Ревизоръ. 4-е д. ком. Послѣдняя жертва. Сцены 3-го д. ком.', 'Бенефисъ г-жи Савиной (за 25-лѣтнюю службу).'),
    ('p026', 5, 'annotation', 'Съ участиемъ Томазо Сальвини.', 'Съ участіемъ Томазо Сальвини.'),
    ('p026', 8, 'annotation', 'Съ участиемъ Томазо Сальвини.', 'Съ участіемъ Томазо Сальвини.'),
    ('p026', 35, 'annotation', 'Прощальный бенефисъ Г. П. Кандратьева (за 35-лѣтнюю службу)', 'Прощальный бенефисъ Г. П. Кандратьева (за 35-лѣтнюю службу).'),
    ('p028', 38, 'annotation', 'Bénéfice de M-r Delorme.', 'Bénéflce de M-r Delorme.'),
    ('p006', 14, 'receipts_text', '926 р. 50 к.', '926 р. 50 к·'),
    ('p028', 12, 'receipts_text', '2104 р. 02 к.', '2104 р, 02 к.'),
    ('p032', 13, 'receipts_text', '2209 р. 70 к.', '2209 р. 70 к'),
    ('p037', 34, 'receipts_text', '1155 р. — к.', '1155 р. - к.'),
    ('p002', 30, 'receipts_text', '998 р. 27½ к.', '998 р. 27¹/₂ к.'),
    ('p004', 14, 'receipts_text', '1166 р. 37½ к.', '1166 р. 37¹/₂ к.'),
    ('p004', 21, 'receipts_text', '797 р. 45½ к.', '797 р. 45¹/₂ к.'),
    ('p006', 16, 'receipts_text', '930 р. 82½ к.', '930 р. 82¹/₂ к.'),
    ('p006', 23, 'receipts_text', '976 р. 12½ к.', '976 р. 12¹/₂ к.'),
    ('p010', 27, 'receipts_text', '1040 р. 32½ к.', '1040 р. 32¹/₂ к.'),
    ('p010', 34, 'receipts_text', '1874 р. 82½ к.', '1874 р. 82¹/₂ к.'),
    ('p014', 31, 'receipts_text', '1043 р. 72½ к.', '1043 р. 72¹/₂ к.'),
    ('p022', 14, 'receipts_text', '1115 р. 22½ к.', '1115 р. 22¹/₂ к.'),
    ('p022', 21, 'receipts_text', '1989 р. 22½ к.', '1989 р. 22¹/₂ к.'),
    ('p028', 40, 'receipts_text', '1952 р. 22½ к.', '1952 р. 22¹/₂ к.'),
    ('p036', 29, 'receipts_text', '818 р. 32½ к.', '818 р. 32¹/₂ к.'),
]

REMOVE = []
APPEND = []
INSERT = []
THEATER = []

DASH = [
    ('p026', 'Александринскій театръ.', '12 Суббота.', 'unspecified'),
]

# 19 Feb Новый: stored morning/evening bills + receipts swapped against the print (p029 s036/s037)
SWAP = [('p029', 36, 37, ['Другъ Фритцъ', 'Изъ-за мышенка', 'На рѣкѣ'], ['Лѣсъ'])]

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
