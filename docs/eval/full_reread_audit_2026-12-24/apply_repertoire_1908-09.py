"""Full re-read audit, Repertoire 1908-09: no-ruling edits (findings.md, "Repertoire 1908-09").

Two blind readers on all 54 pages (embedded scan images, ~2,300-2,500 px wide); the 254 cells where they and the
database disagree were checked on the scan by four checkers
(outputs/full_reread_audit_2026-12-24/repertoire/check/checked_0809.csv) and the receipts, letter-level and
medium-confidence cells zoomed again by Claude. The presence-row sweep found no database cell the readers missed;
the scope-prefix sweep found no printed act line lost on both sides.
Every edit follows a standing ruling: misprints kept verbatim; genre and date stops as the ink shows them (a date
stop is one printed cell shared by every theatre on the row; raised points «·» kept); stops after bare titles /
scope lines held; bill lines are works, banners stay in the note; receipts as printed (print-typo rows keep the
totals); apostrophe glyphs cosmetic.
RG 2026-12-31: 11 Oct 1908 Александринскій, stored «152 р. 34 к.»; the print has four digits with the third
almost blank ("it's either a 5 or a 3"; then "the top looks like a five. store it as a 5 with the note that it's
unclear") -> «1552 р. 34 к.», with the doubt in the event's note.
Not representable in title + genre, left as stored: 23 Sep Михайловскій «Petit chagrin. com. n.» (stop for comma),
3 Feb Михайловскій «La belle m-me Héber pièce.» (no comma), 14 Apr Маріинскій «Ромео и Джульетта. оп.» (stop for
comma). 4 Feb Новый театръ dash cell: the free-performance banner runs across the row into it; a cell with no
performance is left without the banner. 12 Apr Маріинскій «3387 р. 90 к.»: a faint under-inked stop after «р»
(Claude), stored value kept.
20 Dec 1908 Большой (75th anniversary of the anthem): «Концертное отдѣленіе изъ сочиненій А. Львова.» is printed in
title type below the banner, so it is a bill line (moved from the note to the works, printed first).
20 Mar 1909 Малый (Gogol centenary): printed «Женитьба, оп. (1-е дѣйствіе).»; the stored «Женитьба (1-е дѣйствіе)», оп.
is kept on purpose (work_excerpt_links.csv keeps it unlinked from Gogol's comedy; RG 2026-11-03).

Every edit asserts the stored value first, so a re-run reports "already".
uv run python docs/eval/full_reread_audit_2026-12-24/apply_repertoire_1908-09.py [--raw-dir DIR] [--write]"""

import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
RAW = Path(sys.argv[sys.argv.index("--raw-dir") + 1]) if "--raw-dir" in sys.argv else ROOT / "outputs/full_run/raw"
TAG = "full re-read audit 2026-12-31 (two blind readers + scan zoom)"
P = "repertoire_1908-09_"

DATES = [
    ('p003', [10, 20, 30], '17 Среда.', '17 Среда'),
    ('p016', [10, 11, 21, 22, 31], '14 Пятница.', '14 Пятница'),
    ('p054', [7, 17, 27], '8 Пятница.', '8 Пятница·'),
]
WORKS = [
    ('p002', 3, 'Садко', 'genre', 'опера-былина', 'опера-былина.'),
    ('p005', 17, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p005', 19, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p005', 21, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p005', 31, 'Qui perd—gagne', 'genre', 'pièce', 'pièce.'),
    ('p006', 12, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 14, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 18, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p006', 20, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p007', 14, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p007', 18, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p007', 22, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p007', 23, 'Qui perd—gagne', 'genre', 'pièce', 'pièce.'),
    ('p007', 25, 'Qui perd—gagne', 'genre', 'pièce', 'pièce.'),
    ('p007', 27, 'Qui perd—gagne', 'genre', 'pièce', 'pièce.'),
    ('p007', 29, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p007', 30, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p007', 32, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p008', 15, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p008', 16, 'Послѣдняя жертва, 1, 2, 4 и 5 дѣйствія изъ ком.', 'work_title', 'Послѣдняя жертва, 1, 2, 4 и 5 дѣйствія изъ ком.', 'Послѣдняя жертва, 1, 2, 4 и 5 дѣйствія изъ ком·'),
    ('p009', 14, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p009', 17, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p009', 21, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p009', 23, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p009', 25, 'Samson', 'genre', 'pièce', 'pièce.'),
    ('p009', 26, 'Samson', 'genre', 'pièce', 'pièce.'),
    ('p009', 28, 'Samson', 'genre', 'pièce', 'pièce.'),
    ('p009', 29, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p009', 30, 'Samson', 'genre', 'pièce', 'pièce.'),
    ('p010', 15, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p010', 19, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 12, 'Сполохи (Жизнь достанетъ)', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 18, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 19, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p011', 20, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p011', 27, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p012', 5, 'Жизнь за царя', 'genre', 'оп.', 'оп,'),
    ('p012', 14, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p012', 21, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 12, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 13, 'Плоды просвѣщенія', 'genre', 'ком.', 'ком·'),
    ('p013', 14, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 15, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p013', 16, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 21, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 22, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p013', 25, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p013', 30, 'Un divorce', 'genre', 'pièce', 'pièce.'),
    ('p013', 31, 'Un divorce', 'genre', 'pièce', 'pièce.'),
    ('p013', 31, "L'anglais tel qu'on le parle", 'genre', 'vaud', 'vaud.'),
    ('p013', 32, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p014', 20, 'Мать', 'genre', 'народн. пьеса', 'народн. пьеса.'),
    ('p014', 22, 'Мать', 'genre', 'нар. пьеса', 'нар. пьеса.'),
    ('p015', 13, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 15, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p015', 16, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 17, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 19, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p015', 21, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p015', 22, 'Un divorce', 'genre', 'pièce', 'pièce.'),
    ('p015', 25, 'Un divorce', 'genre', 'pièce', 'pièce.'),
    ('p016', 15, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 12, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 19, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p017', 23, 'Les deux hommes', 'genre', 'pièce', 'pièce.'),
    ('p017', 24, 'Les deux hommes', 'genre', 'pièce', 'pièce.'),
    ('p017', 26, 'Les deux hommes', 'genre', 'pièce', 'pièce.'),
    ('p017', 29, 'Les deux hommes', 'genre', 'pièce', 'pièce.'),
    ('p017', 30, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p017', 31, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p018', 12, 'Мать', 'genre', 'нар. пьеса', 'нар. пьеса.'),
    ('p018', 19, 'Мать', 'genre', 'нар. пьеса', 'нар. пьеса.'),
    ('p018', 22, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 12, 'Сполохи', 'genre', 'пьеса', 'пьеса·'),
    ('p019', 15, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p019', 16, 'Вожди', 'genre', 'эпизоды', 'эпизоды·'),
    ('p019', 17, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p019', 19, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p019', 20, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p019', 22, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p019', 24, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p019', 25, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p019', 26, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p019', 28, 'La course du flambeau', 'genre', 'pièce', 'pièce.'),
    ('p019', 29, 'La course du flambeau', 'genre', 'pièce', 'pièce.'),
    ('p019', 31, 'La course du flambeau', 'genre', 'pièce', 'pièce.'),
    ('p019', 32, 'Les deux hommes', 'genre', 'pièce', 'pièce.'),
    ('p021', 12, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 13, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p021', 17, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 18, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p021', 19, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p021', 20, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p021', 22, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p021', 23, 'La course du flambean', 'genre', 'pièce', 'pièce.'),
    ('p021', 25, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p021', 30, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p022', 14, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 14, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 15, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p023', 16, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 18, 'Вожди', 'genre', 'эпизоды', 'эпизоды.'),
    ('p023', 22, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p023', 26, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p023', 28, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p023', 29, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p023', 30, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p023', 31, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p024', 13, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p024', 21, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 19, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 21, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p025', 32, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p025', 35, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p027', 16, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 18, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 20, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 21, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p027', 23, 'Le maître de forges', 'genre', 'pièce', 'pièce.'),
    ('p027', 25, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p027', 30, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p028', 12, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p028', 18, 'Сестры изъ Бишофсберга', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 16, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p029', 17, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p029', 27, 'Les deux statues', 'genre', 'pièce', 'pièce.'),
    ('p031', 15, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p031', 17, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p031', 18, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p031', 22, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p031', 31, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p032', 19, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p032', 22, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 12, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 17, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 18, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p033', 25, 'La belle m-me Héber', 'genre', 'pièce', 'pièce.'),
    ('p033', 27, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p034', 13, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p034', 15, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p034', 19, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p035', 13, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p035', 24, 'La femme nue', 'genre', 'pièce', 'pièce.'),
    ('p036', 14, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p037', 5, 'Шопеніана', 'genre', 'сюита', 'сюита.'),
    ('p037', 14, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p038', 15, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p038', 18, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p038', 21, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p039', 2, 'Шопеніана', 'genre', 'сюита', 'сюита.'),
    ('p039', 13, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p041', 6, 'Шопеніана', 'genre', 'сюита', 'сюита.'),
    ('p041', 8, 'Шопеніана', 'genre', 'сюита', 'сюита.'),
    ('p041', 10, 'Шопеніана', 'genre', 'сюита', 'сюита.'),
    ('p041', 13, 'На перепутьѣ', 'genre', 'пьеса', 'пьеса.'),
    ('p041', 14, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p041', 15, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p041', 16, 'Старый Гейдельбергъ', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 14, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p042', 22, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p043', 25, 'Der Dummkopf', 'genre', 'Lustspiel', 'Lustspiel.'),
    ('p045', 6, 'Шопеніана', 'genre', 'сюита', 'сюита.'),
    ('p045', 14, 'Старый Гейдельбергъ', 'genre', 'ком.', 'ком·'),
    ('p045', 15, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p045', 17, 'Золотой телецъ', 'genre', 'шутка', 'шутка.'),
    ('p045', 23, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p045', 25, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p045', 26, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p045', 28, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p045', 31, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p045', 33, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p047', 4, 'Времена года', 'genre', 'хореограф. фантазія', 'хореограф. фантазія.'),
    ('p047', 12, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p047', 21, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p047', 23, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p047', 26, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p047', 29, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p048', 12, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p049', 7, 'Птички пѣвчія', 'genre', 'оперетта', 'оперетта.'),
    ('p049', 13, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p049', 21, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p049', 25, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p049', 28, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p049', 29, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p050', 14, 'Сполохи', 'genre', 'пьеса', 'пьеса.'),
    ('p051', 19, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p051', 20, 'Три сестры', 'genre', 'др.', 'др·'),
    ('p051', 21, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p051', 22, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p051', 23, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p051', 25, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p051', 26, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p051', 28, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p052', 13, 'Ревизоръ', 'genre', 'ком.', 'ком·'),
    ('p053', 21, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
    ('p053', 22, 'Синяя птица', 'genre', 'сказка', 'сказка.'),
]
CELL = [
    ('p003', 4, 'receipts_text', '3598 р. 50 к.', '3598 р· 50 к.'),
    ('p007', 11, 'receipts_text', '3600 р. 30 к.', '3600 р· 30 к.'),
    ('p011', 11, 'receipts_text', '3505 р. 25 к.', '3505 р. 25 к,'),
    ('p012', 20, 'receipts_text', '1171 р. 68 к.', '1171 р. 68 к·'),
    ('p013', 25, 'receipts_text', '964 р. — к.', '964 р. – к.'),
    ('p029', 21, 'receipts_text', '935 р. — к.', '935 р. – к.'),
    ('p034', 10, 'receipts_text', '516 р. 50 к.', '516 р· 50 к.'),
    ('p037', 3, 'receipts_text', '3598 р. 50 к.', '3598 р, 50 к.'),
    ('p037', 13, 'receipts_text', '439 р. 90 к.', '439 р. 90 к,'),
    ('p037', 27, 'receipts_text', '1321 р. 62½ к.', '1321р. 62 ½ к.'),
    ('p042', 17, 'receipts_text', '560 р. 35 к.', '560 р. 35 к·'),
    ('p048', 4, 'receipts_text', '1295 р. 15 к.', '1295 р. 15 к:'),
    ('p009', 15, 'receipts_text', '152 р. 34 к.', '1552 р. 34 к.'),
    ('p005', 31, 'annotation', 'Въ 1-й разъ.', 'Въ 1-й разъ,'),
    ('p024', 9, 'annotation', 'Спектакль по случаю 75-лѣтія русскаго народнаго гимна. Концертное отдѣленіе изъ сочиненій А. Львова.', 'Спектакль по случаю 75-лѣтія русскаго народнаго гимна.'),
    ('p049', 1, 'annotation', 'Въ пользу благотворительныхъ учрежденій, состоящихъ подъ покровительствомъ Государыни Императрицы Александры Ѳеодоровны.', 'Въ пользу благотворительныхъ учрежденій, состоящихъ подъ покровительствомъ Государыни Императрицы Александры Ѳеодоровны·'),
]
SPLIT = [
]
APPEND = [
]
DASH = [
]
SWAP = []
REMOVE = []
INSERT = [
    ('p024', 9, 0, ['Жизнь за Царя'], {'work_title': 'Концертное отдѣленіе изъ сочиненій А. Львова.', 'genre': None}),
]
THEATER = []
RG_NOTES = [
    ('p009', 15, 'RG 2026-12-31: third rouble digit almost blank in the print and unclear (a 5 or a 3); stored as 5, 1552 р. ("the top looks like a five. store it as a 5 with the note that it\'s unclear")'),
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

for pg, i, text in RG_NOTES:
    s = sess(pg)[i - 1]
    if text in (s.get("_fix_note") or ""): already += 1; print("already", pg, i, "RG note"); continue
    s["_fix_note"] = (s["_fix_note"] + "; " if s.get("_fix_note") else "") + text; n += 1
    print(pg, i, s["date_text"], s["theater"], "RG note:", text)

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
