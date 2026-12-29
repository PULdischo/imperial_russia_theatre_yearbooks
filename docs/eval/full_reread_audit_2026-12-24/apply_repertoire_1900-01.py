"""Full re-read audit, Repertoire 1900-01: every item that needs no ruling (findings.md, "Repertoire 1900-01").

RG 2026-12-29: "Start 1900-01". Method, standing rules and conventions as in apply_repertoire_1899-00.py: two blind
readers per image (76 reads, pages p000-p037), every disagreement checked on the scan (check/checked_0001.csv, 446
rows), misprints kept as printed (RG 2026-12-24), date cells, receipts and notes as printed.

Dates: stops after the weekday restored where printed; «15 Пя тница» (15 Dec, p017: letter-spaced, no stop).
Works: stops after genres restored where printed (пьеса., pièce., drame., Lustspiel., сцены изъ драмы., ...); comma
slips kept («Прощальный ужинъ, ком,», «Изъ за мышенка, ком,», «Les deux orphelines, drame,», «Снѣгурочка, весенная
сказка,»); «ком -вод.» (14 Dec Новый).
Misprints the database had silently corrected, restored: «Тэнгейзеръ» (12 Nov Мар. morning), «Евгеній Онѣгиъ» (15 Nov
Мар.), «Спѣгурочка, весенняя сказка.» (13 Nov Новый), «Гугеноты, он.» (4 Feb Мар. morning), «com.-vand.» (7 Apr Мих.,
turned u), «Шутники, Eартина.» (30 Jan Малый, Latin capital E for к; RG 2026-12-29: "it looks like a capital
latin E. Clearly a misprint"), «Pieux Mensonges» (7 Apr Мих., capital as printed), «Я играю большую роль!» (17 Nov Мих.); note «Спектакль
Адольфа Зонненталя.» (no ь, 25 Oct Мих.). Misprints already in raw and confirmed: «Буреломъ, цьеса.», «Schausptel.»,
«Denice», «piecè.», «Trois femmes ponr un mari».
Receipts: «1647 р. 46 к.» (12 Sep Алекс.; the database had 1617 -- the second digit is a broken 4), «3028 р. 2і к.» (15
Jan Большой; «і» set for 1, see receipts_print_typos.csv), stops after «к» restored (p024) or dropped (p012, p013) as
printed, «р» without stop (p008, p010), «р,» (p016, p033), «к,» (p008), «к-» (p001), «р. - к.» (9 Jan Мар.), blank «р. к.»
(11 Nov Алекс.). Half-kopecks: printed as a built-up fraction throughout; every precomposed «½» set to «¹/₂».
Notes: bill lines the database had put in the note are works only -- 17 Oct + 28 Nov Алекс. «Не бывать-бы счастью...»,
9 Feb Алекс. «Я играю большую роль!», 11 Feb Мар. scope lines, 9 Feb Большой «1-е д. бал.», 28 Feb + 2 Mar Мар.
«Концертное отдѣленіе.», 6 Jan Малый «Концертное отдѣленіе. Балетный дивертиссементъ.» (all regular bill type, already in
works; RG 2026-12-29 1898-99 ruling); 4 Feb Мих. evening «Спектакль для учащейся молодежи.» belongs to the morning cell
only; «1-й.» stop in the 9 Nov Алекс. benefit note.
Structural: 28 «Снѣгурочка, весенняя сказка» cells stored as one title split into title + genre (SPLIT).
14 Oct Маріинскій printed dash cell appended.

NOT edited here:
- Held for RG's final-stop question: stops after bare titles and scope lines («Лѣтняя картинка.», «Трагедія о Гамлетѣ...», «2-е д. бал. Корсаръ.», «4 сцены изъ трагедіи Ромео и
  Джульетта,», concert lines).
- Read as the intended letter: «Честь» (30 Aug Мих., broken т), «Prête-moi ta femme» (8 Oct Мих., worn circumflex).
- Note-only cells kept as stored (1898-99 / 1899-00 precedent): invalids' concert, rehearsal and repeat (18, 19, 21 Mar
  Мар.); 7 Apr Большой «Вокально-инструментально-литературный вечеръ...» (banner type, no bill line).
- 20 Jan Мар. «Вѣнская оперетка.» stays in the note: the visiting-troupe rule reads it there (build_research_model.py).
- Scope prefixes stay in the work line, not the note (2-я карт. 2.го д., 1-е д., 3-й актъ изъ).
- Raised dot in «1087·р. 94 к.» (13 Nov Алекс.): speck. Apostrophe glyphs: cosmetic. Lone dashes: not notes.
- Unlabelled rule-split cells (6 Dec, 7 Feb, all three Moscow theatres): stored morning/evening kept (RG 2026-10-29).

uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1900-01.py [--raw-dir DIR] [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-29 (two blind readers + scan zoom)"
P = "repertoire_1900-01_"

DATES = [
    ('p012', [30], '15 Среда', '15 Среда.'),
    ('p012', [31], '16 Четвергъ', '16 Четвергъ.'),
    ('p012', [32], '17 Пятница', '17 Пятница.'),
    ('p012', [33], '18 Суббота', '18 Суббота.'),
    ('p012', [36], '22 Среда', '22 Среда.'),
    ('p012', [37], '23 Четвергъ', '23 Четвергъ.'),
    ('p012', [38], '24 Пятница', '24 Пятница.'),
    ('p013', [28], '15 Среда', '15 Среда.'),
    ('p013', [29], '16 Четвергъ', '16 Четвергъ.'),
    ('p013', [30], '17 Пятница', '17 Пятница.'),
    ('p013', [31], '18 Суббота', '18 Суббота.'),
    ('p013', [35], '22 Среда', '22 Среда.'),
    ('p013', [36], '23 Четвергъ', '23 Четвергъ.'),
    ('p013', [37], '24 Пятница', '24 Пятница.'),
    ('p016', [16, 29], '7 Четвергъ', '7 Четвергъ.'),
    ('p016', [17, 30], '8 Пятница', '8 Пятница.'),
    ('p016', [18, 31], '9 Суббота', '9 Суббота.'),
    ('p016', [24, 37], '14 Четвергъ', '14 Четвергъ.'),
    ('p016', [25, 38], '15 Пятница', '15 Пятница.'),
    ('p016', [26, 39], '16 Суббота', '16 Суббота.'),
    ('p017', [11], '15 Пятница', '15 Пя тница'),
    ('p017', [23, 36], '15 Пятница.', '15 Пя тница'),
    ('p019', [20, 33], '21 Четвергъ', '21 Четвергъ.'),
    ('p021', [18, 31], '4 Четвергъ', '4 Четвергъ.'),
    ('p021', [24, 38], '11 Четвергъ', '11 Четвергъ.'),
    ('p026', [34, 35], '7 Среда', '7 Среда.'),
    ('p026', [36], '8 Четвергъ', '8 Четвергъ.'),
    ('p026', [37], '9 Пятница', '9 Пятница.'),
    ('p026', [38], '10 Суббота', '10 Суббота.'),
    ('p030', [25], '13 Вторникъ', '13 Вторникъ.'),
    ('p030', [26], '14 Среда', '14 Среда.'),
    ('p030', [27], '15 Четвергъ', '15 Четвергъ.'),
    ('p030', [28], '16 Пятница', '16 Пятница.'),
    ('p030', [29], '17 Суббота', '17 Суббота.'),
    ('p030', [33], '21 Среда', '21 Среда.'),
    ('p030', [34], '22 Четвергъ', '22 Четвергъ.'),
    ('p030', [35], '23 Пятница', '23 Пятница.'),
    ('p031', [25], '13 Вторникъ', '13 Вторникъ.'),
    ('p031', [26], '14 Среда', '14 Среда.'),
    ('p031', [27], '15 Четвергъ', '15 Четвергъ.'),
    ('p031', [28], '16 Пятница', '16 Пятница.'),
    ('p031', [29], '17 Суббота', '17 Суббота.'),
    ('p031', [33], '21 Среда', '21 Среда.'),
    ('p031', [34], '22 Четвергъ', '22 Четвергъ.'),
    ('p031', [35], '23 Пятница', '23 Пятница.'),
]

WORKS = [
    ('p000', 28, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p000', 31, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p000', 34, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 15, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p001', 16, 'Прощальный ужинъ', 'genre', 'ком.', 'ком,'),
    ('p001', 17, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p002', 22, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p002', 34, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p003', 16, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p003', 30, 'Женя', 'genre', 'этюдъ', 'этюдъ.'),
    ('p004', 16, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 21, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 22, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 24, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 28, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 30, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 37, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p004', 38, 'La nouvelle idole', 'genre', 'pièce', 'pièce.'),
    ('p005', 17, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 15, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 16, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 17, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 21, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 28, 'La nouvelle idole', 'genre', 'pièce', 'pièce.'),
    ('p006', 30, 'La nouvelle idole', 'genre', 'pièce', 'pièce.'),
    ('p007', 20, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 6, 'Der Hüttenbesitzer', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p008', 13, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 22, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 24, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 30, 'Les deux orphelines', 'genre', 'drame', 'drame,'),
    ('p008', 34, 'Les deux orphelines', 'genre', 'drame', 'drame.'),
    ('p008', 36, 'Les deux orphelines', 'genre', 'drame', 'drame.'),
    ('p009', 16, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p009', 24, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p009', 27, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p009', 32, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p010', 11, 'Тангейзеръ', 'work_title', 'Тангейзеръ', 'Тэнгейзеръ'),
    ('p010', 17, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 19, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 26, 'Pot-bouille', 'genre', 'pièce', 'pièce.'),
    ('p010', 29, 'Pot-bouille', 'genre', 'pièce', 'pièce.'),
    ('p010', 31, 'Pot-bouille', 'genre', 'pièce', 'pièce.'),
    ('p011', 26, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 4, 'Евгеній Онѣгинъ', 'work_title', 'Евгеній Онѣгинъ', 'Евгеній Онѣгиъ'),
    ('p012', 16, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 33, 'Le Nabab', 'genre', 'pièce', 'pièce.'),
    ('p012', 34, 'Le Nabab', 'genre', 'pièce', 'pièce.'),
    ('p012', 35, 'Le Nabab', 'genre', 'pièce', 'pièce.'),
    ('p012', 36, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 37, 'Le Nabab', 'genre', 'pièce', 'pièce.'),
    ('p012', 38, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 23, 'Биронъ', 'genre', 'истор. пьеса', 'истор. пьеса.'),
    ('p014', 30, 'Буреломъ', 'genre', 'цьеса', 'цьеса.'),
    ('p014', 32, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p014', 35, 'La robe rouge', 'genre', 'pièce', 'pièce.'),
    ('p014', 36, 'La robe rouge', 'genre', 'pièce', 'pièce.'),
    ('p014', 38, 'La robe rouge', 'genre', 'pièce', 'pièce.'),
    ('p015', 26, 'Угасшая искра', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p015', 30, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p015', 35, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p016', 14, 'Биронъ', 'genre', 'историч. пьеса', 'историч. пьеса.'),
    ('p016', 15, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p016', 16, 'Трагедія о Гамлетѣ', 'genre', 'принцѣ Датскомъ', 'принцѣ Датскомъ.'),
    ('p016', 29, 'La robe rouge', 'genre', 'pièce', 'pièce.'),
    ('p017', 27, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p017', 28, 'Угасшая искра', 'genre', 'драм. поэма', 'драм. поэма.'),
    ('p017', 35, 'Соломенная шляпка', 'genre', 'ком.-вод.', 'ком -вод.'),
    ('p018', 20, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 26, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p018', 38, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 20, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 22, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 35, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p019', 40, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p020', 24, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 30, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p020', 44, 'Волшебная сказка', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 13, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 16, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 18, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 21, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 24, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 25, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p021', 29, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p021', 38, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p022', 7, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p022', 8, 'Порохъ', 'genre', 'шутка', 'шутка.'),
    ('p022', 14, 'La clairière', 'genre', 'pièce', 'pièce.'),
    ('p022', 18, 'La clairière', 'genre', 'pièce', 'pièce.'),
    ('p022', 20, 'La clairière', 'genre', 'pièce', 'pièce.'),
    ('p023', 15, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 19, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 27, 'Изъ за мышенка', 'genre', 'ком.', 'ком,'),
    ('p023', 28, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p023', 31, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p024', 35, 'Акростихъ', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 13, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 15, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 19, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 20, 'Шутники', 'genre', 'вартина', 'Eартина.'),
    ('p025', 23, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 1, 'Гугеноты', 'genre', 'оп.', 'он.'),
    ('p026', 16, 'Акростихъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 17, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 19, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p026', 20, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p026', 25, 'Красный цвѣтокъ', 'genre', 'драм. этюдъ', 'драм. этюдъ.'),
    ('p026', 29, 'Johannisfeuer', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p027', 20, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 35, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p027', 38, 'Снѣгурочка', 'genre', 'весенная сказка', 'весенная сказка,'),
    ('p028', 13, 'Tragödien der Seele', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p028', 13, 'Ohne Consens', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p028', 14, 'Johannisfeuer', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p028', 15, 'Johannisfeuer', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p028', 16, 'Rosenmontag', 'genre', 'Offiziers-Tragödie', 'Offiziers-Tragödie.'),
    ('p028', 17, 'Rosenmontag', 'genre', 'Offiziers-Tragödie', 'Offiziers-Tragödie.'),
    ('p028', 18, 'Johannisfeuer', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p028', 18, 'Ohne Consens', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p028', 19, 'Rosenmontag', 'genre', 'Offiziers-Tragödie', 'Offiziers-Tragödie.'),
    ('p028', 20, 'Rosenmontag', 'genre', 'Offiziers-Tragödie', 'Offiziers-Tragödie.'),
    ('p028', 21, 'Rosenmontag', 'genre', 'Offiziers-Tragödie', 'Offiziers-Tragödie.'),
    ('p028', 22, 'Die Liebesprobe', 'genre', 'Schwank', 'Schwank.'),
    ('p028', 22, 'Guten Morgen, Herr Fischer', 'genre', 'Posse', 'Posse.'),
    ('p028', 23, 'Die Zwillingschwester', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p028', 24, 'Die Zwillingschwester', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p028', 29, 'La jeunesse des Mousquetaires', 'genre', 'drame', 'drame.'),
    ('p028', 30, 'La jeunesse des Mousquetaires', 'genre', 'drame', 'drame.'),
    ('p028', 31, 'La jeunesse des Mousquetaires', 'genre', 'drame', 'drame.'),
    ('p028', 32, 'La jeunesse des Mousquetaires', 'genre', 'drame', 'drame.'),
    ('p028', 34, 'Les éléves de Dupré', 'genre', 'ballet', 'ballet.'),
    ('p028', 35, 'Anne de Kerviler', 'genre', 'drame', 'drame.'),
    ('p028', 35, 'Francine', 'genre', 'vaudeville', 'vaudeville.'),
    ('p028', 36, 'La Robe rouge', 'genre', 'pièce', 'pièce.'),
    ('p030', 1, 'Anne de Kerviler', 'genre', 'drame', 'drame.'),
    ('p030', 1, 'Francine', 'genre', 'vaudeville', 'vaudeville.'),
    ('p030', 2, 'La Jeunesse des Mousquetaires', 'genre', 'drame', 'drame.'),
    ('p030', 3, 'Anne de Kerviler', 'genre', 'drame', 'drame.'),
    ('p030', 3, 'Francine', 'genre', 'vaudeville', 'vaudeville.'),
    ('p030', 5, 'Denise', 'genre', 'pièce', 'pièce.'),
    ('p030', 6, 'Denise', 'genre', 'pièce', 'pièce.'),
    ('p030', 8, 'Denice', 'genre', 'pièce', 'pièce.'),
    ('p030', 10, 'Denise', 'genre', 'pièce', 'pièce.'),
    ('p030', 12, 'Monsieur Alphonse', 'genre', 'pièce', 'pièce.'),
    ('p030', 12, 'Le beau Dunois', 'genre', 'opéra, bouffe', 'opéra, bouffe.'),
    ('p030', 13, 'Endlich allein', 'genre', 'Schwank', 'Schwank.'),
    ('p030', 14, 'Die Zwillingsschwester', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 15, 'Endlich allein', 'genre', 'Schwank', 'Schwank.'),
    ('p030', 16, 'Die Zwillingsschwester', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 17, 'Abschied vom Regiment', 'genre', 'Schausptel', 'Schausptel.'),
    ('p030', 18, 'Mein Leopold', 'genre', 'Volksstück', 'Volksstück.'),
    ('p030', 19, 'Frau Königin', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 19, 'Die Hand', 'genre', 'Spiel ohne Wort', 'Spiel ohne Wort.'),
    ('p030', 20, 'Abschied vom Regiment', 'genre', 'Schauspiel', 'Schauspiel.'),
    ('p030', 21, 'Frau Königin', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 21, 'Die Hand', 'genre', 'Spiel ohne Wort', 'Spiel ohne Wort.'),
    ('p030', 22, 'Frau Königin', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p030', 22, 'Die Hand', 'genre', 'Spiel ohne Wort', 'Spiel ohne Wort.'),
    ('p032', 14, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p032', 21, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p032', 23, 'Monsieur Alphonse', 'genre', 'pièce', 'pièce.'),
    ('p032', 23, 'Le beau Dunois', 'genre', 'opéra-bouffe', 'opéra-bouffe.'),
    ('p032', 25, 'Monsieur Alphonse', 'genre', 'pièce', 'pièce.'),
    ('p032', 25, 'Le beau Dunois', 'genre', 'opéra-bouffe', 'opéra-bouffe.'),
    ('p032', 27, 'Pieux mensonges', 'work_title', 'Pieux mensonges', 'Pieux Mensonges'),
    ('p033', 15, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 18, 'Ингомаръ', 'genre', 'др. поэма', 'др. поэма.'),
    ('p033', 26, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p033', 31, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p034', 12, 'Исторія одного увлеченія', 'genre', 'пьеса', 'пьеса.'),
    ('p034', 13, 'Акростихъ', 'genre', 'пьеса', 'пьеса.'),
    ('p034', 15, 'Наканунѣ золотой свадьбы', 'genre', 'ком.-шутка', 'ком.-шутка.'),
    ('p034', 16, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p034', 23, 'Le député Leveau', 'genre', 'pièce', 'pièce.'),
    ('p034', 24, 'Le député Leveau', 'genre', 'piecè', 'piecè.'),
    ('p034', 26, 'Le député Leveau', 'genre', 'pièce', 'pièce.'),
    ('p034', 28, 'Le député Leveau', 'genre', 'pièce', 'pièce.'),
    ('p034', 29, 'Красный цвѣтокъ', 'genre', 'драм. этюдъ', 'драм. этюдъ.'),
    ('p034', 30, 'Jean-Marie', 'genre', 'drame', 'drame.'),
    ('p034', 31, 'Jean-Marie', 'genre', 'drame', 'drame.'),
    ('p034', 33, 'Jean-Marie', 'genre', 'drame', 'drame.'),
    ('p035', 17, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p035', 33, 'Волшебные звуки', 'genre', 'этюдъ', 'этюдъ.'),
    ('p036', 13, 'Закатъ', 'genre', 'пьеса', 'пьеса.'),
    ('p036', 14, 'Исторія одного увлеченія', 'genre', 'пьеса', 'пьеса.'),
    ('p036', 21, 'Акростихъ', 'genre', 'пьеса', 'пьеса.'),
    ('p036', 25, 'Гувернантка', 'genre', 'ком.-шутка', 'ком.-шутка.'),
    ('p037', 14, 'Буреломъ', 'genre', 'пьеса', 'пьеса.'),
    ('p037', 25, 'Снѣгурочка', 'genre', 'весенняя сказка', 'весенняя сказка.'),
    ('p012', 32, 'Я играю большую роль', 'work_title', 'Я играю большую роль', 'Я играю большую роль!'),
    ('p032', 27, 'Un prix Montyon', 'genre', 'com.-vaud.', 'com.-vand.'),
    ('p010', 13, 'Ненависть къ людямъ и раскаяніе', 'genre', 'сцены изъ драмы', 'сцены изъ драмы.'),
    ('p010', 13, 'Коварство и любовь', 'genre', 'сцены изъ драмы', 'сцены изъ драмы.'),
]

CELL = [
    ('p000', 23, 'receipts_text', '1617 р. 46 к.', '1647 р. 46 к.'),
    ('p001', 4, 'receipts_text', '1576 р. 47 к.', '1576 р. 47 к-'),
    ('p006', 22, 'annotation', 'Не бывать-бы счастью, да несчастье помогло, оперет.', None),
    ('p008', 6, 'annotation', 'Спектакль Адольфа Зонненталья.', 'Спектакль Адольфа Зонненталя.'),
    ('p008', 13, 'receipts_text', '1613 р. 26 к.', '1613 р 26 к.'),
    ('p008', 34, 'receipts_text', '1296 р. 02½ к.', '1296 р. 02¹/₂ к,'),
    ('p010', 19, 'receipts_text', '1501 р. 15 к.', '1501 р 15 к.'),
    ('p010', 20, 'annotation', 'Бенефисъ г-жи Александровой 1-й (за 50-ти-лѣтнюю службу).', 'Бенефисъ г-жи Александровой 1-й. (за 50-ти-лѣтнюю службу).'),
    ('p010', 22, 'receipts_text', None, 'р. к.'),
    ('p010', 25, 'receipts_text', '948 р. 80 к.', '948 р 80 к.'),
    ('p012', 30, 'receipts_text', '769 р. 88 к.', '769 р. 88 к'),
    ('p013', 23, 'receipts_text', '1270 р. 77 к.', '1270 р. 77 к'),
    ('p014', 18, 'annotation', 'Не бывать-бы счастью, да несчастье помогло, оперет.', None),
    ('p016', 31, 'receipts_text', '2078 р. 50 к.', '2078 р, 50 к.'),
    ('p020', 15, 'receipts_text', '2223 р. — к.', '2223 р. - к.'),
    ('p021', 19, 'annotation', 'Въ пользу недостаточныхъ учениковъ Драматическихъ Курсовъ Императорскаго Театральнаго Училища. Концертное отдѣленіе. Балетный дивертиссементъ.', 'Въ пользу недостаточныхъ учениковъ Драматическихъ Курсовъ Императорскаго Театральнаго Училища.'),
    ('p023', 4, 'receipts_text', '3028 р. 21 к.', '3028 р. 2і к.'),
    ('p024', 14, 'receipts_text', '1571 р. 75 к', '1571 р. 75 к.'),
    ('p024', 15, 'receipts_text', '1378 р. 34 к', '1378 р. 34 к.'),
    ('p024', 16, 'receipts_text', '1654 р. 20 к', '1654 р. 20 к.'),
    ('p024', 17, 'receipts_text', '1198 р. 99 к', '1198 р. 99 к.'),
    ('p024', 21, 'receipts_text', '875 р. 10 к', '875 р. 10 к.'),
    ('p024', 22, 'receipts_text', '4888 р. 95 к', '4888 р. 95 к.'),
    ('p024', 23, 'receipts_text', '1634 р. 57 к', '1634 р. 57 к.'),
    ('p024', 25, 'receipts_text', '1646 р. 49 к', '1646 р. 49 к.'),
    ('p026', 14, 'annotation', 'Бенефисъ Кордебалета. 4-я карт. бал. Камарго. 2-е д. бал. Фіамметта. 2-е д. бал. Щелкунчикъ.', 'Бенефисъ Кордебалета.'),
    ('p026', 24, 'annotation', 'Я играю большую роль! шут.', None),
    ('p026', 31, 'annotation', 'Спектакль для учащейся молодежи.', None),
    ('p027', 9, 'annotation', 'Бенефисъ Кордебалета. 1-е д. бал.', 'Бенефисъ Кордебалета.'),
    ('p028', 9, 'annotation', 'Концертъ въ память Дж. Верди.\nКонцертное отдѣленіе.', 'Концертъ въ память Дж. Верди.'),
    ('p028', 10, 'annotation', 'Концертъ въ память Дж. Верди.\nКонцертное отдѣленіе.', 'Концертъ въ память Дж. Верди.'),
    ('p030', 1, 'receipts_text', '1093 р. 82½ к.', '1093 р. 82¹/₂ к.'),
    ('p030', 3, 'receipts_text', '728 р. 07½ к.', '728 р. 07¹/₂ к.'),
    ('p030', 8, 'receipts_text', '894 р. 92½ к.', '894 р. 92¹/₂ к.'),
    ('p033', 13, 'receipts_text', '727 р. 97 к.', '727 р, 97 к.'),
    ('p004', 29, 'receipts_text', '429 р. 47½ к.', '429 р. 47¹/₂ к.'),
    ('p004', 34, 'receipts_text', '1042 р. 42½ к.', '1042 р. 42¹/₂ к.'),
    ('p004', 36, 'receipts_text', '770 р. 57½ к.', '770 р. 57¹/₂ к.'),
    ('p006', 28, 'receipts_text', '766 р. 97½ к.', '766 р. 97¹/₂ к.'),
    ('p006', 30, 'receipts_text', '518 р. 27½ к.', '518 р. 27¹/₂ к.'),
    ('p006', 35, 'receipts_text', '918 р. 97½ к.', '918 р. 97¹/₂ к.'),
    ('p006', 37, 'receipts_text', '604 р. 72½ к.', '604 р. 72¹/₂ к.'),
    ('p008', 26, 'receipts_text', '1438 р. 82½ к.', '1438 р. 82¹/₂ к.'),
    ('p008', 28, 'receipts_text', '1306 р. 97½ к.', '1306 р. 97¹/₂ к.'),
    ('p008', 36, 'receipts_text', '1155 р, 72½ к.', '1155 р, 72¹/₂ к.'),
    ('p010', 29, 'receipts_text', '1069 р. 02½ к.', '1069 р. 02¹/₂ к.'),
    ('p010', 31, 'receipts_text', '641 р. 85½ к.', '641 р. 85¹/₂ к.'),
    ('p012', 29, 'receipts_text', '1214 р. 02½ к.', '1214 р. 02¹/₂ к.'),
    ('p012', 31, 'receipts_text', '869 р. 52½ к.', '869 р. 52¹/₂ к.'),
    ('p012', 35, 'receipts_text', '1291 р. 72½ к.', '1291 р. 72¹/₂ к.'),
    ('p012', 37, 'receipts_text', '770 р. 22½ к.', '770 р. 22¹/₂ к.'),
    ('p014', 31, 'receipts_text', '1074 р. 62½ к.', '1074 р. 62¹/₂ к.'),
    ('p014', 33, 'receipts_text', '717 р. 22½ к.', '717 р. 22¹/₂ к.'),
    ('p014', 38, 'receipts_text', '1181 р. 22½ к.', '1181 р. 22¹/₂ к.'),
    ('p016', 29, 'receipts_text', '913 р. 72½ к.', '913 р. 72¹/₂ к.'),
    ('p016', 35, 'receipts_text', '958 р. 22½ к.', '958 р. 22¹/₂ к.'),
    ('p016', 37, 'receipts_text', '639 р. 22½ к.', '639 р. 22¹/₂ к.'),
    ('p018', 37, 'receipts_text', '935 р. 27½ к.', '935 р. 27¹/₂ к.'),
    ('p018', 39, 'receipts_text', '622 р. 57½ к.', '622 р. 57¹/₂ к.'),
    ('p018', 41, 'receipts_text', '948 р. 57½ к.', '948 р. 57¹/₂ к.'),
    ('p018', 43, 'receipts_text', '515 р. 72½ к.', '515 р. 72¹/₂ к.'),
    ('p020', 37, 'receipts_text', '949 р. 72½ к.', '949 р. 72¹/₂ к.'),
    ('p020', 39, 'receipts_text', '745 р. 72½ к.', '745 р. 72¹/₂ к.'),
    ('p020', 43, 'receipts_text', '1209 р. 22½ к.', '1209 р. 22¹/₂ к.'),
    ('p020', 45, 'receipts_text', '1015 р. 22½ к.', '1015 р. 22¹/₂ к.'),
    ('p022', 18, 'receipts_text', '1046 р. 72½ к.', '1046 р. 72¹/₂ к.'),
    ('p022', 20, 'receipts_text', '801 р. 72½ к.', '801 р. 72¹/₂ к.'),
    ('p024', 27, 'receipts_text', '1418 р. 97½ к.', '1418 р. 97¹/₂ к.'),
    ('p024', 29, 'receipts_text', '1229 р. 22½ к.', '1229 р. 22¹/₂ к.'),
    ('p024', 34, 'receipts_text', '1408 р. 97½ к.', '1408 р. 97¹/₂ к.'),
    ('p024', 36, 'receipts_text', '1325 р. 22½ к.', '1325 р. 22¹/₂ к.'),
    ('p026', 33, 'receipts_text', '1382 р. 57½ к.', '1382 р. 57¹/₂ к.'),
    ('p026', 36, 'receipts_text', '1299 р. 97½ к.', '1299 р. 97¹/₂ к.'),
    ('p028', 25, 'receipts_text', '939 р. 62½ к.', '939 р. 62¹/₂ к.'),
    ('p028', 27, 'receipts_text', '517 р. 22½ к.', '517 р. 22¹/₂ к.'),
    ('p028', 31, 'receipts_text', '996 р. 22½ к.', '996 р. 22¹/₂ к.'),
    ('p028', 32, 'receipts_text', '1594 р. 92½ к.', '1594 р. 92¹/₂ к.'),
    ('p036', 24, 'receipts_text', '981 р. 22½ к.', '981 р. 22¹/₂ к.'),
    ('p036', 26, 'receipts_text', '975 р. 07½ к.', '975 р. 07¹/₂ к.'),
    ('p036', 28, 'receipts_text', '467 р. 02½ к.', '467 р. 02¹/₂ к.'),
]

# «Снѣгурочка, весенняя сказка» stored as one title (genre blank): split into title and genre as printed, like the
# season's other 26 cells (the one-title form had become the canonical display form and dropped the genre)
SPLIT = [
    ('p001', 32, 'Снѣгурочка, весенняя сказка', '', 'Снѣгурочка', 'весенняя сказка.'),
    ('p001', 35, 'Снѣгурочка, весенняя сказка', '', 'Снѣгурочка', 'весенняя сказка'),
    ('p001', 36, 'Снѣгурочка, весенняя сказка', '', 'Снѣгурочка', 'весенняя сказка.'),
    ('p003', 27, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p003', 28, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p003', 31, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p003', 35, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p005', 26, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p005', 31, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p005', 34, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p005', 38, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p011', 16, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p011', 18, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p013', 25, 'Снѣгурочка, весенняя сказка', None, 'Спѣгурочка', 'весенняя сказка.'),
    ('p013', 37, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p018', 27, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p018', 31, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p018', 32, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p020', 26, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p020', 29, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p020', 32, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p022', 5, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p022', 9, 'Снѣгурочка, весенняя сказка', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p024', 14, 'Снѣгурочка, весенняя сказка.', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p024', 17, 'Снѣгурочка, весенняя сказка.', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p024', 19, 'Снѣгурочка, весенняя сказка.', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p024', 21, 'Снѣгурочка, весенняя сказка.', None, 'Снѣгурочка', 'весенняя сказка.'),
    ('p024', 25, 'Снѣгурочка, весенняя сказка.', None, 'Снѣгурочка', 'весенняя сказка.'),
]
DASH = [('p006', 'Маріинскій театръ.', '14 Суббота.', 'unspecified')]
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
