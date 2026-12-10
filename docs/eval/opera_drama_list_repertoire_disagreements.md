# Confirmed disagreements: opera and drama production lists vs. Repertoire tables

Started 2026-11-12 (RG: "go ahead and do it"; checklist D5), on the model of
`docs/eval/ballet_list_repertoire_disagreements.md`. **Only confirmed cases**: the list entry was read on its scan by Claude
(the helper's transcription checked entry by entry), and the Repertoire cell was read twice (the full sweep and the blind
column reads, `docs/eval/scan_audit/1911-12_scan_reads.csv` / `outputs/repertoire_1911-12/column_reads/`), so the yearbook
really says two different things. No cause is assumed; where the yearbook points one way, it is recorded as *evidence*.
Dates are Old Style.

The opera and drama lists are a cross-check source, not loaded into the database (RG: opera lists archive only; 2026-11-12:
"use the production lists for opera and drama as needed for crosschecking things").

Sources: `pdf/Spiski_OperaProductions/ForUpload_1911-12_Spisok_OperaProductions{SP,Moscow}.pdf`,
`pdf/Spiski_DramaProductions/ForUpload_1911-12_Spisok_{Drama,FrenchDrama}Productions*.pdf` (printed pp. 59-68).
Transcription (finding aid, one row per entry with every date): `docs/eval/scan_audit/1911-12_opera_drama_lists.csv`.
Comparison: `docs/eval/scan_audit/compare_opera_drama_lists_1911-12.py`.

## 1911-12

158 entries (SP Русская драма 34, Русская опера 30, Французская драма 37; Moscow Русская драма 34, Русская опера 23). Each
entry's dates equal its printed «Всего», except Moscow opera #7 «Жизнь за Царя» (11 dates, «Всего—10»: the act 2 on
20 Jan is printed after the total's other dates; «Русланъ и Людмила» #19 counts its 20 Jan act). **138 entries agree with
the Repertoire date for date.** The German guest troupe and the Moscow Art Theatre visit have no list.

### A. Dates: a list date and a Repertoire date differ for the same work (the counts agree)

| # | City | Work (list entry) | List prints | Repertoire prints | Evidence |
|---|---|---|---|---|---|
| A1 | SP | Капитанская дочка, opera #12 (p. 61); Князь Игорь, opera #14 (p. 62) | Капитанская дочка «сентября 1»; Князь Игорь «августа 31» | Маріинскій 31 Aug: Капитанская дочка; 1 Sep: Князь Игорь (p. 2, both 4376 р. 90 к.) | The two operas' first dates are exchanged |
| A2 | SP | Самъ у себя подъ стражей, Russian drama #22 (p. 60) | сентября 15 | Михайловскій 16 Sep (p. 4, 523 р. 15 к.); 15 Sep: dash | |
| A3 | SP | Самъ у себя подъ стражей, #22 | ноября 27 | Александринскій 27 **Dec** morning (p. 26, 428 р. 35 к.); 27 Nov: Коварство и любовь / Женитьба Бѣлугина | Same day, next month |
| A4 | SP | Эмилія Галотти, Russian drama #34 (p. 61) | ноября 14 | Михайловскій 15 Nov (p. 16, 240 р. 65 к.); 14 Nov: Le barbier de Séville (morning), dash (evening) | |
| A5 | SP | Морякъ скиталецъ, opera #17 (p. 62) | декабря 6 | Маріинскій 16 Dec (p. 24, 4376 р. 90 к.); 6 Dec: Раймонда (morning), Жизнь за Царя (evening) | |
| A6 | Moscow | Гроза, Russian drama #11 (p. 66) | сентября 16, 23, 30 | Малый **16, 23, 30 Oct** morning, «Спектакль для учащейся молодежи» (pp. 11, 13, 15); 16, 23, 30 Sep: Горе отъ ума, Безприданница, Жуликъ | Same days, next month; the list prints no October date for Гроза |

### B. A list date with no performance of that work in the Repertoire

| # | City | Work (list entry) | List prints | Repertoire prints that day |
|---|---|---|---|---|
| B1 | SP | Воители въ Гельгеландѣ, Russian drama #1 (p. 59) | января 25, 27 [1912] | Михайловскій: dash both days; Александринскій: Кухня вѣдьмы (25), На всякаго мудреца довольно простоты (27) |
| B2 | SP | Трагедія о Гамлетѣ, принцѣ датскомъ, #28 (p. 60) | октября 31; ноября 9 | Михайловскій: dash both days; Александринскій: Прохожіе both days |
| B3 | SP | Самъ у себя подъ стражей, #22 (p. 60) | ноября 11 | Михайловскій: dash; Александринскій: Свадьба Кречинскаго |
| B4 | SP | Тартюфъ, #27 (p. 60) | ноября 25 | Михайловскій: dash; Александринскій: Прохожіе |
| B5 | SP | Побѣжденный Римъ, #17 (p. 60) | декабря 16 | Михайловскій: dash; Александринскій: Кухня вѣдьмы |
| B6 | SP | Эмилія Галотти, #34 (p. 61) | ноября 4 | Михайловскій: dash; Александринскій: Прохожіе |
| B7 | SP | Les bleus de l'amour, French #4 (p. 64); Les roses de Bellaggio, French #26 (p. 65) | ноября 15, 17 (with 12, 13) | Михайловскій 15 Nov: Эмилія Галотти; 17 Nov: dash. The double bill is printed 12 and 13 Nov only |
| B8 | Moscow | Псковитянка, opera #15 (p. 68) | декабря 22 | Большой: dash; Малый: Израиль + Школа мужей |

*Observation, not a conclusion:* B1-B6 and B7's 17 Nov all fall on days the Repertoire prints a dash for the Михайловскій.
The season totals (p. 56) print fewer SP Russian drama events than the Repertoire (ledger row 1911-12-10: Repertoire +11),
so they do not point to performances missing from the Repertoire.

### C. A Repertoire performance with no such date in the list

| # | City | Repertoire prints | List entry |
|---|---|---|---|
| C1 | SP | Александринскій 26 Mar 1912: Исторія одного увлеченія (p. 46) | #9 (p. 59): «апрѣля 9, 16. Всего—2» |
| C2 | SP | Михайловскій 16 Jan 1912: Завтракъ у предводителя + Тяжелые дни (p. 30) | #12 and #30 (p. 60): neither gives 16 Jan; the pair is otherwise printed together at the Александринскій on 5 Dec, 17 Feb and 11 Mar, all in both lists |
| C3 | SP | Михайловскій 31 Jan 1912: La petite chocolatière + Un jour de fête, 1314 р. 50 к. (p. 34) | French #30 and #15: «января 28, 29, 30. Всего—3» each |
| C4 | Moscow | Большой 9 Apr 1912: Евгеній Онѣгинъ, 1071 р. 65 к. (p. 49) | opera #6 (p. 68): no April date but 28 |
| C5 | Moscow | Большой 28 Sep 1911: Риголетто + 5-е д. бал. «Конекъ-горбунокъ» (p. 7) | opera #16 (p. 68): «сентября 30; декабря 3. Всего—2» |
| C6 | Moscow | Большой 26 Nov 1911, Островскій jubilee: 2-е д. of Послѣдняя жертва, Правда—хорошо, а счастье—лучше, Невольницы (p. 21) | None of the three plays has an entry in the Moscow list |
| C7 | SP | Маріинскій 1 May 1912, «Экстраординарный спектакль въ пользу Дѣтскаго Дома Трудолюбія бѣднымъ»: Маскотта (Красное Солнышко), оперетта (p. 54) | No entry in the SP opera list |

### D. Titles printed differently (same work)

| City | List | Repertoire |
|---|---|---|
| Moscow | «Безчестіе (Der Helfer)», Феликсъ Филиппи (#3, p. 66) | «Безчестье» (all 11) |
| Moscow | «Герцогиня Падуанская» (#8, p. 66) | «Паддуанская» on every printing (and the typos «Гарцогиня», «Герцогина», «Паддуанскяя») |
| SP | «Морякъ скиталецъ» (#17, p. 62) | «Морякъ-скиталецъ» on 8 printings, «Морякъ скиталецъ» on 13 Nov |
| SP | «L'éperon» (French #10) | «L'épéron» / «L'épèron» |
| SP | «Le gout du vice» (#13), «L'oncle Rémy» (#24) | «Le goût du vice», «L'oncle Remy» |

Nothing here changes the database. Open for RG: whether any of A-C should be followed up (the 1911-12 Season Reviews,
when scanned, may date some of them).

## 1912-13 (2026-12-10, RG: "Full, Claude readers")

Sources: `pdf/Spiski_OperaProductions/ForUpload_1912-13_Spisok_OperaProductions{SP,Moscow}.pdf`,
`pdf/Spiski_DramaProductions/ForUpload_1912-13_Spisok_{Drama,FrenchDrama}Productions*.pdf` (printed pp. 65-74; p. 69 is the
ballet list). Scan check: all pages in frame, sharp, nothing to re-shoot. Transcription: four Claude readers, blind
(`docs/eval/scan_audit/1912-13_opera_drama_lists.csv`; `dates_iso` carries the season year, `dates_iso_printed` the print's
own, `year_note` where they differ). Comparison: `docs/eval/scan_audit/compare_opera_drama_lists.py` (the 1911-12 script made
season-generic). Every list entry below was zoomed on its scan by Claude. The Repertoire side is the D3 blind column read
(`docs/eval/scan_audit/1912-13_scan_reads.csv`) plus the stored value.

151 entries: SP Русская драма 36, Русская опера 32, Французская драма 31; Moscow Русская драма 30, Русская опера 22.
**133 agree with the Repertoire date for date** (130 by title, 3 by date only: «Избраніе…», «Келья…», «M-r Lambert», D).
List-internal: French #3 «Le bourgeois gentilhomme» prints one date (14 Nov 1912) but «Всего—4 раза» (the Repertoire has one
performance); SP opera #21 and Moscow opera #1, #2 print no «Всего»; SP opera #19 «Риголетто» prints «1913 г.» before its
Nov-Dec 1912 dates, and SP opera #2, #14, #30 omit «1913 г.» before their spring dates (the Repertoire matches the season year).

### A. A list date and a Repertoire date differ for the same work

| # | City | Work (list entry) | List prints | Repertoire prints | Evidence |
|---|---|---|---|---|---|
| A1 | Moscow | Обширная страна, drama #22 (p. 73) | ноября 1, 11 | Малый 2 Nov (p. 17, 624 р. 18 к.); 1 Nov: Таланты и поклонники | Next day |
| A2 | Moscow | Русланъ и Людмила, opera #15 (p. 74) | октября 3, 10, 29 | Большой 11 Oct (p. 11, 4062 р. 80 к.); 10 Oct: Франческа да Римини + Скупой рыцарь | Next day |
| A3 | Moscow | Садко, opera #16 (p. 74) | января … 20 [1913] | Большой 22 Jan (p. 33, 4063 р. 80 к.); 20 Jan: Снѣгурочка (morning), Коппелія (evening) | |
| A4 | Moscow | Вертеръ, opera #2 (p. 73; no «Всего») | сентября 22; ноября 18; декабря 13 | Большой 19 Feb 1913 (p. 39, 2060 р. 50 к.); 13 Dec: Евгеній Онѣгинъ | See C1 |
| A5 | SP | Женитьба Бѣлугина, drama #6 (p. 65) | декабря 16, 24 | Александринскій 29 Dec morning (p. 28, 564 р. 27 к.); 24 Dec: all three theaters dash | |
| A6 | SP | Ромео и Джульетта, opera #20 (p. 68) | 1913 г. — февраля 16, 21 | Маріинскій 16 Dec 1912 morning (p. 24, 2662 р. 28 к.) and 21 Dec (p. 26, 5162 р. 90 к.); 16 Feb: dash; 21 Feb: Конекъ-Горбунокъ, Жизнь за Царя | Same days, December printed as February |
| A7 | Moscow | Исторія одного брака, drama #14 (p. 72) | марта 9, 12, 26 | Малый 12 Mar prints «Исторія одного увлеченія, пьеса.» (p. 47, 1575 р. 35 к.) | The Moscow list has no «Исторія одного увлеченія» (it is SP drama #11, one date, 4 Sep 1912); the two sources name different plays that night |

### B. A list date with no performance of that work in the Repertoire

| # | City | Work (list entry) | List prints | Repertoire prints that day |
|---|---|---|---|---|
| B1 | Moscow | На полпути, drama #21 (p. 73) | сентября 8 | Малый: dash; Большой: Ромео и Джульетта |
| B2 | SP | Крещенскій вечеръ, drama #15 (p. 66) | декабря … 31 | Михайловскій: dash; Александринскій: Огни Ивановой ночи |
| B3 | SP | La femme X..., French #10 (p. 70) | декабря 22 | Михайловскій: dash |
| B4 | SP | Sa fille, French #28 (p. 71) | октября 22 | Михайловскій: dash |

*Observation, as in 1911-12:* B2-B4 fall on days the Repertoire prints a dash for the Михайловскій.

### C. A Repertoire performance with no such date in the list

| # | City | Repertoire prints | List |
|---|---|---|---|
| C1 | Moscow | Большой, 16-23 Feb 1913: Миньонъ 16 Feb (3162 р. 30 к.), Русалка 17 Feb morning (1255 р. 13 к.), Вертеръ 19 Feb (A4), Жизнь за Царя 20 Feb morning (free, students), 21 Feb evening (Romanov jubilee, 4015 р. 30 к.), 22 Feb morning (2494 р. 95 к.), Пиковая дама 23 Feb (3367 р. 10 к.) | Of the Большой's eight opera bills that week the opera list prints only Карменъ 18 Feb. The drama list covers the Малый's same week fully |
| C2 | Moscow | Большой 26, 27, 28 Aug 1912, Borodino centenary («Торжественная увертюра 1812 года» / «Двѣнадцатый годъ», историч. хроника / Апоѳеозъ; 27-28 free) | Drama #8 «Двѣнадцатый годъ» (17 dates) has none of the three |
| C3 | SP | Маріинскій 2 Feb 1913, «Эрнани, др.», benefit of needy drama-course students, no receipts (p. 36) | Drama #36 «Эрнани»: no 2 Feb |
| C4 | SP | Александринскій 15 Apr 1913, charity, «Обрывъ, сцены изъ романа.» + «Балетный дивертиссементъ.», no receipts (p. 52) | No «Обрывъ» entry |
| C5 | SP | Маріинскій 15 Apr 1913, charity, «М-мъ Беттерфляй», no receipts (p. 52) | Opera #16: no 15 Apr |

*Observation for ledger row 1912-13-02 (SP Russian drama: Repertoire 289 events v. printed 287):* C3 and C4 are the only SP
Russian-drama events the list leaves out, and they are two. Both print no receipts, so they don't touch the receipts gap.
Evidence only; the stats page names no venues.

### D. Titles printed differently, and identities the lists settle (same dates in both sources)

| City | List | Repertoire |
|---|---|---|
| SP / Moscow | «Избраніе на царство царя Михаила Ѳеодоровича Романова. Сказаніе въ лицахъ», SP #10 «въ 3 д., соч. А. Н. Чаева», Moscow #11 «въ 3 карт., соч. Н. А. Чаева»; 7 dates each | Александринскій «Избраніе на царство…» (7) and Малый «1613 годъ—избраніе…» (7): two works in research. **RG 2026-12-10: "Yes, one work"** -> alias row in `work_title_aliases.csv` (label: the SP form); PROMOTED to production 2026-12-10 (RG: "Yes, promote the merge"; one work 674428ff, 7 SP + 7 Moscow performances; backup outputs/backups/izbranie_merge_2026-12-10; sqlite not republished) |
| Moscow | «Келья въ Чудовомъ монастырѣ (1603 г.)», #16 | «Келья въ Чудовомъ монастырѣ изъ траг. «Борисъ Годуновъ».» (7 = 7) |
| SP | «M-r Lambert, marchand de tableaux», French #20 | «Monsieur Lambert, marchand de tableaux» (4 = 4) |

## 1901-02 (2026-12-10, RG: "Full, Claude readers")

Sources: `pdf/Spiski_{Opera,Drama}Productions/ForUpload_1901-02_Spisok_*.pdf` (printed pp. 41-54; pp. 46-47 and 54 also carry
the ballet lists). Scan check clean. Transcription: four Claude readers, blind (`docs/eval/scan_audit/1901-02_opera_drama_lists.csv`).
Repertoire side: `docs/eval/scan_audit/1901-02_scan_reads.csv`. Every list entry below zoomed on its scan by Claude.

267 entries: SP Русская драма 88, Русская опера 24, Французская драма 49; Moscow Русская драма 73, Русская опера 33.
**246 agree date for date** (240 by title; 4 where the two sources spell the title differently, D; and 2 whose act
performances the list prints in a line after «Всего»: Moscow drama #13 «3-е дѣйствіе [Горе отъ ума] исполнено въ 1902 г.
апрѣля 20» and opera #7 «3-е и 4 дѣйствія [Гугеноты] исполнены 1902 г.—апрѣля 20», both the Большой benefit of 20 Apr).
List-internal: Moscow drama #31 «Король Ричардъ III» prints 5 dates but «Всего—1 разъ» (the Repertoire has 5); misprinted or
missing years: French #6 «1901 г.—февраля 3, 5, 7, 9» (= 1902, as the Repertoire), SP drama #40 «Красный цвѣтокъ» no «1902 г.»
before «февраля 22», Moscow drama #39 «Ноктюрнъ» «1902 г.—сентября 29» (= 1901).

### A. Dates differ for the same work

| # | City | Work (list entry) | List prints | Repertoire prints | Evidence |
|---|---|---|---|---|---|
| A1 | Moscow | Каширская старина, drama #28 (p. 50) | 1902 г.—января 18, 22 | Новый 22 Feb evening (p. 31, 1182 р. 08 к.); 22 Jan Новый: Огни Ивановой ночи | Same day, next month |
| A2 | Moscow | Ревизоръ, drama #55 (p. 51) | февраля 3, 20 21 (утро) 21 (вечеръ) 26 | Малый 26 Apr (p. 39, 322 р. 36 к.) | The Repertoire prints no days 25 Feb-3 Mar 1902 (first week of Lent): 26 Feb had no performance anywhere. Same day, April |
| A3 | Moscow | Орлеанская дѣва, drama #44 (p. 51) | «Прологъ исполненъ 27 февраля 1902 г.» (after «Всего») | Малый 27 Apr, charity (Торговая школа имени Щепкина), «Прологъ изъ траг. Орлеанская дѣва.» (p. 39) | 27 Feb also falls in the first week of Lent. Same day, April |
| A4 | Moscow | Соломенная шляпка, drama #65 (p. 52) | декабря 7 | Новый 5 Dec (p. 19, 207 р. 93 к., with «Волшебные звуки»); 7 Dec Новый: Огни Ивановой ночи | |
| A5 | Moscow | Пиковая дама, opera #19 (p. 53) | декабря 10 | Большой 11 Dec (p. 19, 2613 р. 70 к.); 10 Dec Большой: Русланъ и Людмила | Next day. The Repertoire also has a 16 Jan 1902 Пиковая дама (p. 25, 1563 р. 66 к.) the list lacks (5 dates v. 6) |
| A6 | SP | Воробушки, drama #13 (p. 41) | 1902 г,—февраля 13, 17, 21 | Александринскій 22 Feb evening, free for students (p. 30), with Красный цвѣтокъ; 21 Feb Александринскій: Комета, Ревизоръ | Next day |
| A7 | SP | Игроки, drama #31 (p. 42) | 1902 г.—апрѣля 6 | Александринскій 26 Apr, Шевченко's farewell benefit (p. 38) | 6 Apr falls in Holy Week (the Repertoire prints no days 6-14 Apr). Same digit, 6 v. 26 |

### B. A list date with no performance of that work

| # | City | Work | List prints | Repertoire prints that day |
|---|---|---|---|---|
| B1 | SP | Деньщикъ подвелъ, drama #20 (p. 42) | декабря 14 | Александринскій: Комета only (1925 р. 26 к.) |

### C. Repertoire performances with no such date in the list

| # | City | Repertoire prints | Kind |
|---|---|---|---|
| C1 | SP | Александринскій 13 Oct «Золото»; 22 Dec «Идіотъ» + «Гувернантка»; 29 Dec evening «Чародѣйка»; 19 Jan «Бой бабочекъ»; 26 Jan «Нищіе духомъ» (no entry); 9 Feb «Тетенька» + «Паціентка» (no entry) + «Деньщикъ подвелъ»; 27 Apr «Забава» (no entry) | All charity, no receipts |
| C2 | SP | Маріинскій 15 Dec and 12 Jan: acts of the operettas «Птички пѣвчія», «Прекрасная Елена», «Орфей въ аду» (charity, RTO); 2 Feb and 9 Feb «Принцесса Греза»; 12 Mar «Урвази—утренняя звѣзда» + «Le cœur de la marquise»; 13 Mar «Евгеній Онѣгинъ»; 20 Apr «Театральный разъѣздъ» + «Женитьба» | Charity / RTO, no receipts. No list entry for the operettas, «Принцесса Греза», «Урвази», «Театральный разъѣздъ» |
| C3 | SP | Михайловскій 9 Mar: «L'énigme» + «La main, mimodrame» + «Intermède» (no entry), benefit of the Association de secours mutuel, no receipts | French #15 and #24 lack 9 Mar |
| C4 | Moscow | Большой 2 Feb morning, Pushkin-monument charity: scenes from «Борисъ Годуновъ», «Русалка», «Русланъ и Людмила», «Каменный гость» (no entry) | The ledger's 133rd Moscow opera event (1901-02-05) |
| C5 | Moscow | Малый 10 Jan: «Отрѣзанный ломоть» + «Благотворительница» (826 р. 65 к.) | Drama #1 lacks 10 Jan; the only paying event here |

*Observation for ledger row 1901-02-09 (SP Russian drama: 192 events v. printed 193, "one charity event without receipts
seems counted"):* of the eight candidate charity bills, the list prints exactly one: **8 Dec 1901, «Лишенный правъ»** (#43,
p. 43, «декабря 8, 11, 13», zoomed), the benefit of needy drama-course students. The other seven are all in C1. Evidence, not a
conclusion; the 1912-13 list, by contrast, leaves out the same beneficiaries' bill (2 Feb 1913, C3).

### D. Titles printed differently, same dates

| City | List | Repertoire |
|---|---|---|
| Moscow | «Псковитянка», opera #21: «съ прологомъ: «Боярыня Вѣра Шелога»», 12 dates | The prologue printed as its own item, «Боярыня Вѣра Шелога», on all 12 bills (a separate work in research today) |
| SP | «Гензель и Гретель», opera #4 | «Гензель и Грстель» (15 Oct; the blind read confirms the print) |
| SP | «Le bougeoir», French #8 | «Le bougeoire» on 20 and 24 Jan (printed), «Le bougeoir» elsewhere |
| SP | «Les jurons de Cadillac», French #22 | Stored «Les jurons de CadiIlac» (25 Oct); the blind read gives «Cadillac», so the capital I looks like a transcription slip in raw, not the print |
| Moscow | «Утро дѣлового человѣка», drama #71 | «Утро дѣловаго человѣка» on 21 and 24 Feb, «дѣлового» on 27 Apr |

### Dance and music mentions in the 1901-02 and 1912-13 lists (for the dancers leads)

No opera entry in any of the ten lists names dances, a balletmaster or dancers. Mentions: 1901-02 French #24 «La main.
Mimodrame en 1 acte de Henry Barény» (Михайловскій, 3 dates + 9 Mar); music for plays: «Снѣгурочка», «Весенняя сказка … музыка
П. И. Чайковскаго» (SP #73, Moscow #63), «Сонъ въ лѣтнюю ночь … музыка Мендельсона-Бартольди» (SP #75, Moscow #66), «Разрывъ-трава
… музыка А. Н. Шефера» (Moscow #54); SP opera #3 «Волшебный стрѣлокъ» «речитативы Берліоза». In the Repertoire only: 1912-13 C4
(«Балетный дивертиссементъ» after «Обрывъ», Александринскій charity 15 Apr 1913).

Nothing here changes the database.

## Season-review check of the date mismatches (2026-12-10, RG: "Yes, read the 8")

The lists are a cross-check only (RG). Of the 33 A/B items in 1901-02, 1911-12 and 1912-13 (all opera or drama), 8 fall where a scanned
review exists. The reviews (not yet transcribed; text layer unusable) were read page by page by three Claude readers, and every cited
passage was then zoomed on the scan by Claude. Crops in `docs/eval/scan_audit/1901-02_drama_review_*.png`.

| Item | Review (printed page) | What it prints | Bearing |
|---|---|---|---|
| 1901-02 A6 «Воробушки» (list 13, 17, 21 Feb; Repertoire 13, 17, 22 Feb) | SP drama p. 89 | «13-го февраля … въ бенефисъ г. Варламова была возобновлена комедія … „Воробушки“»; no other date. 21 Feb is «Ревизоръ» for the Gogol anniversary (pp. 94-95) | Agrees with the Repertoire on 13 Feb; says nothing of 21/22 Feb, but its 21 Feb is another play |
| 1901-02 A7 «Игроки» (list 6 Apr; Repertoire 26 Apr) | SP drama p. 97 | «26-го апрѣля … прощальный бенефисъ г. Шевченко», «Игроки» second on the bill, with cast; nothing for 6 Apr (the review jumps from 24 Feb to 17 Apr) | Supports the Repertoire |
| 1901-02 B1 «Деньщикъ подвелъ» (list 14 Dec; Repertoire that day: «Комета» only) | SP drama p. 84, p. 71 | «9-го февраля тамъ же [Александринскій] … „Денщикъ подвелъ“, комедія въ 1 дѣйствіи И. С. Турбина» (charity, ночлежный домъ); 14 Dec is «Комета»'s first performance, no «Денщикъ» | Supports the Repertoire, which has the play on 9 Feb (charity bill, no receipts) and 17 Feb; the list's 14 Dec is unsupported |
| 1901-02 A5 «Пиковая дама» (list 10 Dec; Repertoire 11 Dec) | Moscow opera pp. 265-284 | not mentioned (all 20 pages read) | None |
| 1912-13 A2 «Русланъ и Людмила», A3 «Садко», A4 «Вертеръ» (Moscow) | Moscow opera p. 103 | no dates; counts at the Большой: «Садко» 11, «Русланъ» 8, «Вертеръ» 3 | Counts equal the Repertoire's (11, 8, 3); dates unsettled |
| 1912-13 A6 «Ромео и Джульетта» (list «февраля 16, 21»; Repertoire 16, 21 Dec 1912) | SP opera p. 129 | «12 октября дана въ 97-й разъ и шла всего 5 разъ» | The Repertoire has exactly 5 (12 Oct, 30 Nov, 16 Dec morning, 21 Dec, 16 Apr), so the review's count includes the December dates: supports reading the list's «февраля» as December |

Incidental: the SP drama review p. 71 prints «Поставленная въ 1-й разъ 14-го декабря 1902 года … „Комета“» in the 1901-02 season
(the Repertoire has «Комета» 14 Dec 1901); added to genuine_print_typos.md. Nothing changed in the database.
