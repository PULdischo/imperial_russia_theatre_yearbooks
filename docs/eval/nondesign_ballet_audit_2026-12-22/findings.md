# Findings, sorted (2026-12-22; credit ids = production e943de42)

Readings in `scan_readings.csv` (Claude helpers, every ballet change quoting the sentence that names the ballet; checked
by Claude against the stored text). Nothing applied yet.

## Fixes (clear from the print; Claude proposes, RG approves promotion)

- **Ballet confirmed, no change** (guessed from the page, and right): the remaining guessed_ballet credits.
- **Ballet wrong -> corrected** (32): 478 Брама; 643-644 Шалости сверчка; 801-802 Эсмеральда; 954 Щелкунчикъ;
  962 Конекъ-Горбунокъ; 1014 Дочь Фараона; 1054 Маркитантка; 1262, 1270 Донъ-Кихотъ; 1563 Фея куколъ; 1748 Корсаръ;
  1804-1805 Парижскій рынокъ; 1917-1918 Тщетная предосторожность; 1935-1936, 1939, 1941-1946 Робертъ и Бертрамъ;
  2059-2060 Сонъ въ лѣтнюю ночь (ballet); 2412 Принцъ-садовникъ (role ballet_by, not staging).
  Most wrong guesses came from a photo caption or an opera named in another number.
- **No ballet -> filled** (about 40): 647-648 Фантазія; 864 Донъ-Кихотъ; 1433-1438 Фея куколъ; 1472 Золотая рыбка;
  1512-1513 Привалъ кавалеріи; 1570 Наяда и рыбакъ; 1625 Конекъ-Горбунокъ; 1684 Корсаръ; 1723-1727 Жизель;
  1752 На перепутьѣ; 1755 Брама; 1947-1951 Робертъ и Бертрамъ; 1967-1968 Дочь Фараона; 2092-2093 Конекъ-Горбунокъ;
  2322 Золотая рыбка; 2333 Баядерка; 2352-2354 Робертъ и Бертрамъ.
- **Divertissement numbers on a wrong work -> blank, as the 2026-11-25 rule does** (12): 633-636 (12 Feb 1898
  divertissement, not Звѣзды); 1074-1075, 1181 (not the operas); 1098 («Фантазія» is a Glinka waltz); 1184-1185 (not
  Граціелла); 1810, 1812 (not Голубая георгина). Needs a small builder change: an override that blanks a work.
- **Not a credit -> drop** (10): 476 «Арджино» (second half of «Даль’Арджино», one composer, kept on 475); 553 «Артура»
  and 906 «Базиль», 1314 «Пьера Гренгуара» (characters); 1111 «Иванушка-Дурачокъ»; 1444 «Бѣлой» (role Бѣлая кошка);
  2388 «Францію»; 262 «Ваземъ» (named as ballerina of an earlier revival, not a stager); 963 Листъ as stager (the print
  names him only for the music); 2422 Ибсенъ as composer (drama, not ballet).
- **Historical (pre-1890 stagings, quoted)**: 75, 125, 211, 297, 1108-1110, 1113, 1469, 1569, 1570.
- **Link to an existing record** (spelling variants of known creators): 475 Даль-Аржине К.; 1553 Сенъ-Жоржъ;
  1563 Байеръ Іосифъ; 2151 Делибъ Лео; 1690-1691 Коппини Ахиллъ (stored «Копшини», print «Коппини»);
  880 «Арфейтора» -> Асрейтеръ; 1982 «Пьерро» -> Perrault (check which «Перро» record).
- **Stored-text misreads**: about 30, listed per credit in scan_readings.csv (stored_text_error); each to be zoomed by
  Claude before a correction row is written.

## Questions for RG, one at a time

1. Outside composers and authors with no person record (about 55 credits, about 40 names: Мендельсонъ, Глинка,
   Шубертъ, Гуно ... and about 10 that cannot be identified from a bare surname): create review-only persons, or keep
   the printed name only?
2. «Кольцо любви» (1892-93 Moscow): a волшебная сказка by В. А. Крыловъ with dances by Мендесъ, held as a ballet;
   its four «source» names are composers whose music was borrowed.
3. 1935 Равецкій: «Робертъ и Бертрамъ», first Moscow staging by г. Кшесинскій, no year printed: historical?
4. Person identities (each with its own evidence): П. П. Золотаренко (194, 196); «г. Герберъ» / «А. Гербера» (309, 634,
   648); «г. Домашевъ» (181, 497, 633, 636); «г. Ширяевъ» (1447); «Конюса» (1475); «Лядова» -> К. or А. К. (485, 1436,
   1532); «Глазунова» without initial (1531); «Симонова» (1125); «г. Готшалкъ» (1435); «Н. С. Легата» (2223),
   «балетмейстеромъ Легатъ» (2452), «Легатомъ» (2513); «Свѣтловъ» В. В. / В. Я. (2068, 2412); «А. Н. Михайлова»
   (2213); «Перро» link on 549 (Perrault vs Perrot); «де-Лазари» (1095); two Арендсъ records (Ѳ/Ф).

## Logged, not chased

- «Дочь Фараона» Libyan dance and Pas d'action printed twice (1905-06 Moscow ff. 219, 220): possible double count.
- 1906-07 Moscow f. 233 «Сенъ-Леона и Минкуса» vs f. 234 «Сенъ-Леона и Пуни» for «Конекъ Горбунокъ».
- Possible genuine print typos: «Импреаторскаго» (1901-02 MSK p028), «Эго представленіе» (1897-98 SP), «Н. С. Легата».

## Q1 ruled (RG 2026-12-22): "Identifiable ones only"

Proposed grouping (Claude), each group put to RG in turn:

- **A. Certain** (print + the work exclude anyone else): Мендельсонъ (90, 1890, 1896, 2054); Глинка (1098, 1181 «Жизнь за
  Царя», 2058 «М. Глинки»); Шубертъ (1097 «Франца», 1948 «Ф.»); Гуно (1944); Массенэ (1483); Берліозъ (93); Вьетанъ (1480);
  Понкіелли (644, 1075); Цибулька (779 «А. Цибульки», 1074, 1917 «Цыбульки», 1947); Бюргмюллеръ (631, composer of «Пери»);
  Сѣровъ (1472); Полонскій (773 «Я. П.»); Овидій (456); Торквато Тассо (1198); Андерсенъ (2389 «Г. Х.»); Ламартинъ (2507).
- **B. Probable** (the work points to one person, the print gives a surname only): Тома (91), Пуньо (92), Гиро (1477, 2154,
  2310), Блейхманъ / «Блехмана» (1479, 1898, 1907), Фильдъ (1941, Nocturne), Гольтерманъ (1949, Cantilena), Эйленбергъ
  (1951), Бильзе (1804), Блонъ (1810, Blumengeflüster), Мюльдорферъ (891), Матернъ (643 «Э.»), Гаузеръ (1939), Маренго (8).
- **C. Printed name only** (cannot be narrowed): Штраусъ (1812), Лакомбъ (1918), Венявскій (1094), Контскій (770),
  Равецкій (771, 1935), Гольдштейнъ (1093), Бускето (1478), Шенбургъ (1484), Морлей (1942), Филиповскій (1945),
  Лангей (1950), Верони-Вестъ (1185), Роберъ (484), Асарьевъ (2511).
- **Historical, unlinked by the standing rule**: Титюсъ (75), Фредерикъ (125, 297), Дидье (211), Глушковскій (1108).

## Ruled: old-staging painters stay unlinked (RG 2026-12-22, "Keep them unlinked")

The explorer session proposed linking the 7 pre-1890 credits of Шеньянъ, Шангинъ, Кукановъ (1893-94 f. 368; 1901-02
ff. 300, 306; 1905-06 f. 228) to their existing review-only records. RG kept them unlinked: the print gives a bare surname
25 years before the in-range credits, and nothing excludes a father or other relative in the same workshop. No data
change. The explorer may show them beside the person as "earlier staging, same surname, not linked".

## Ruled: group B stays printed-only (RG 2026-12-22, "Yes, printed only")

The 13 probable names keep their printed form with no person; their identification depends on sources outside the
Yearbooks. Leads recorded in `docs/research_questions.md`, Future directions (review-only composers). No data change.
Group C likewise stays printed-only.

## Ruled: historical mentions are labelled by coverage (RG 2026-12-22)

"Historical" covered two different things: a recall of a staging before the database begins (1890-91), and a later
retelling of a staging the database itself covers (1905-06 MSK f. 213 recalling the 1891-92 «Дочь Фараона»). RG asked
for labels that say whether the recalled performance is inside the scope assembled from the Yearbooks, not just its
year, and chose:

- **«before coverage»** — a recalled performance before the 1890-91 season;
- **«covered season»** — a recalled performance at a theatre the Yearbooks cover, in a season the database covers
  (1890-91 to 1912-13); where the Repertoire has the event, its event id is stored with it;
- **«other theatre»** — a recalled performance elsewhere: abroad, a private stage, the provinces ("Yes, use «other
  theatre»").
- A recall with no date found yet stays **undated** until read on the scan.

**Authorship is not a historical mention** ("leave authorship unlabelled"): a credit for who wrote, composed or
arranged the work (`соч. Сень-Жоржа и Петипа`, `музыка арранжирована изъ сочиненій Шопена…`, `Балетъ Коралли и
Теофиля Готье`) gets no label, consistent with the rule that librettos and scores were reused. Career and life facts
in jubilees and obituaries are likewise not recalls of a performance.

Approach agreed in discussion (option 2): each place stores the date or season recalled and the theatre, with its
basis; one shared rule in the research layer turns them into the label, the same for review credits, quoted old-cast
passages (`review_historical_passages.csv`) and jubilees/obituaries. A single cross-source table (option 3) can be
built from these columns later if wanted. Not yet implemented.

## Ruled: a passage that runs into coverage is split by date (RG 2026-12-23, "Split it by date")

Some quoted old-cast passages list a succession of casts across years that straddle the start of coverage: the 1902-03
SP «Спящая красавица» list («При первомъ и послѣдующихъ представленіяхъ…»: the first-named cast is the 3 Jan 1890
premiere, the bracketed names later casts, some dated «(1892 г.)», «(съ 17-го января 1893 года)»). Each statement
takes the date of the cast it belongs to: the premiere cast is «before coverage» and stays unlinked; later casts inside
coverage are «covered season», linked and flagged like a later retelling; an undated bracket stays undated.

## Ruled: before coverage wins over the place (RG 2026-12-23, "Before coverage")

A pre-1890 performance at a place the Yearbooks do not cover (the 1886 «Жертвы Амуру» on Ольгинъ островъ, Петергофъ;
«Маркитантка» in Paris, 1851) is «before coverage»; its city and theatre are still stored. «Other theatre» is for a
performance elsewhere during the covered years (a private stage, the provinces, abroad).

## Ruled: the «Спящая красавица» bracketed casts (RG 2026-12-23, "Add all 12", "Yes, date and link", "Yes, set the work")

The reader made no statement from the 12 bracketed later casts in the 1902-03 SP list; they are added by hand in
`docs/eval/review_assertion_additions.csv`. The dancers' lists were checked for each part, first in the database and
then on the scans (checked by Claude 2026-12-23): 11 of the 12 dancers are credited with that very part in a covered
season, mostly 1890-91 (1890-91 pp. 60, 63, 65, 66; 1892-93 pp. 57-58: Дель-Эра «Аврора—8», joined 1 Nov 1892,
left 6 Feb 1893; Кшесинская 2-я «Аврора—7»). Those 11 are dated by the list's season (or the printed date), labelled
«covered season» and linked. О. Преображенская as Бѣлая кошка is in none of her scanned lists (1890-91 p. 62, 1891-92
p. 53, 1892-93 p. 59), so that statement stays undated and unlinked.

The list's three blocks (p018 b002, p019 b001, p019 b002) take «Спящая красавица» as their work (`set_work` in
`review_assertion_overrides.csv`); the reader had read «Король» (from «Король Флорестанъ XIV») or nothing as the
work. With it, Кшесинская's «съ 17-го января 1893 года» statement reaches that day's Repertoire event
(repertoire_1892-93_pair016__s001).

## Ruled: «П. П. Золотаренко» = Петръ Петровичъ (RG 2026-12-24, "Yes, keep Петръ")

The reviews print only «П. П. Золотаренко» (1892-93 MSK f. 333 «Кольцо любви»; 1893-94 MSK f. 372 «Польскій танецъ»,
«Лезгинка»; read on the scans by Claude). Two men fit the initials: Петръ Петровичъ, капельмейстеръ of the Moscow
ballet orchestra 1890-91..1893-94, and Павелъ Петровичъ 2-й, violinist. The four credits (88, 89, 194, 196) stay
linked to Петръ, on the basis of his post; no ordinal or title in the reviews. No data change.

**Superseded the same day (RG 2026-12-24, "Yes, unlink them"):** after ruling the Герберъ credit ("Leave unlinked. Whenever there is
uncertainty, I'd like to follow up carefully, especially for composers"), RG unlinked the four Золотаренко credits and the two
linked mentions; both cases are in uncertain_person_identities.md.
