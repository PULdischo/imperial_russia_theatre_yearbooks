# Confirmed disagreements: ballet productions lists vs. Repertoire tables

Started 2026-09-29 at RG's request. **Only confirmed cases**: both the list entry and the Repertoire
cell were read on their own scans, and each transcription matches what its scan prints, so the
yearbook really does say two different things. Cases still under investigation or waiting for a physical
check are kept apart at the bottom and are NOT part of the list. No cause is assumed. Where the
yearbook itself points one way (e.g. the list's own entry for another ballet agrees with the Repertoire),
that is recorded as *evidence*, not as a verdict. Dates are Old Style; list dates take their year from the
list's season (see `docs/schema.md`).

Sources: list page = `balletproductions_<season>_<city>_pNNN` (printed page); Repertoire page =
`repertoire_<season>_…` (printed page). Found by `pipeline/compare_productions_repertoire.py`
(issue #101), then checked on both scans in issues #106 and #107.

## A. Dates: the list and the Repertoire disagree about when a ballet was given

| # | Season, city | Ballet (list entry) | List prints | Repertoire prints | Evidence in the yearbook | Checked |
|---|---|---|---|---|---|---|
| A1 | 1895-96 Moscow | Катарина (Дочь разбойника), #4 (p. 40) | января 17 [1896] | 17 Jan, Большой: Эсмеральда, бал. (pair014, p. 15) | Per our (scan-verified) list transcription, the list's own Эсмеральда entry gives января 14, 24, with no 17. Катарина's other list dates (13 Dec, 28 Jan) match the Repertoire | #106 item 8 |
| A2 | 1895-96 Moscow | Пробужденіе Флоры, #11 (p. 41) | мая 2, 22 [1896] | 2 May, Большой: Паяцы + Даита. 3 May (Пятница): Пряничный домикъ + Пробужденіе Флоры (pair024, p. 25) | The list's Даита entry gives мая 2, which agrees with the Repertoire's 2 May | #107 item 6 |
| A3 | 1897-98 SP | Волшебная флейта, #1 (pp. 32–33) | октября 5, 25 [1897] | 25 Oct, Маріинскій: dash (dark) (pair008, p. 8) | Neighbouring days: 24 Oct Гензель и Гретель, 26 Oct Спящая красавица. **Paired (#111):** the Repertoire prints Пахита + Волшебная флейта on **15** Oct (pair006), a date the list doesn't give; the list's 3 dates = Всего 3 | #106 item 10; #111 item 1 |
| A4 | 1897-98 SP | Дочь микадо, #2 (pp. 32–33) | ноября 9, **24**, 16, 19 | Дочь микадо on 9, **14**, 16, 19 Nov; 24 Nov Маріинскій: Фра-Дьяволо (pair010, p. 11) | The list's "24" breaks its own ascending order; its 9 dates pair 1:1 with the Repertoire's 9 | #106 item 11 |
| A5 | 1897-98 SP | Дочь микадо, #2 (pp. 32–33) | декабря 14, **38** | Дочь микадо on 14 and **28** Dec (pair014, pp. 14–15, after the #107 column repair) | "38" is not a possible day; it pairs with the Repertoire's 28 | #106/#107 |
| A6 | 1897-98 SP | Коппелія, #6 (pp. 32–33) | ноября 3 [1897] | 2 Nov, Маріинскій: Коппелія, бал. + 2-е д. бал. Млада. 3 Nov: Опричникъ (pair008, p. 8) | The list's own Млада entry prints "ноября 2 (2-е д.)", which agrees with the Repertoire's 2 Nov double bill | #107 item 13 |
| A7 | 1898-99 SP | Очарованный лѣсъ, #11 (p. 49) | сентября 21, 27 [1898] | 21 Sep, Маріинскій: Фераморсъ. Очарованный лѣсъ on 27 Sep only (p002, p. 4) | **Paired (#111):** the Repertoire prints Капризы бабочки, Волшебная флейта, Очарованный лѣсъ on **2** Sep 1898 (p000, 1731 р. 85 к.), a date the list doesn't give; the list's own Капризы бабочки entry gives "сентября 2, 23" | #106 item 13; #111 item 9 |
| A8 | 1900-01 SP | Маркитантка, #9 (p. 46) | февраля 4, 11 [1901] | 11 Feb Маріинскій: morning Садко; evening Бенефисъ Кордебалета (4-я карт. бал. Камарго, 2-е д. бал. Фіамметта, 2-е д. бал. Щелкунчикъ). Маркитантка on 4 Feb only (p026, p. 28) | The list's own Камарго, Фіаметта and Щелкунчикъ entries all give 11 Feb, without Маркитантка | #106 item 16 |
| A9 | 1901-02 Moscow | Лебединое озеро, #9 (p. 54) | сентября 16, 21 [1901] | 21 Sep, Большой: Русланъ и Людмила, оп. Лебединое озеро on 16 Sep only (p003, p. 5) | **Paired (#112):** the Repertoire prints Лебединое озеро, бал. at the Большой on **21 Oct** 1901 (p009, p. 11, 2421 р. 58 к.), a date the list doesn't give; the list's 8 dates = its "Всего—8" and include no October date | #106 item 17; #112 |
| A10 | 1901-02 SP | Волшебная флейта, #3 (p. 46) | декабря 19, 28 [1901] | 19 Dec, Маріинскій: Сильвія, бал. only. Волшебная флейта on 28 Dec morning (p018, p. 20) | The list's own Сильвія entry also gives 19 Dec, so the list implies a double bill that the Repertoire doesn't print | #106 item 18 |
| A11 | 1903-04 SP | Волшебная флейта, #4 (p. 45) | ноября 30 [1903] | 30 Nov, Маріинскій: morning Фаустъ; evening Фея куколъ + 2-е д. бал. Фіаметта (p014, p. 16) | none | #106 item 21 |
| A12 | 1904-05 SP | На перепутьи, #17 (p. 139) | декабря 12, 17 [1904] | На перепутьи on 12 Dec evening only (Ширяевъ benefit); 17 Dec Маріинскій: Валкирія only (p018, p. 108) | **Paired (#111):** the Repertoire prints Пробужденіе флоры / На перепутьи / Фея куколъ at the **27** Dec утро (p020, 1883 р. 19 к.); the list's Пробужденіе флоры and Фея куколъ entries both give 27 Dec | #106 item 23; #111 item 3 |
| A13 | 1908-09 Moscow | Спящая красавица, #10 (p. 71) | октября 18 [1908] | 8 Oct, Большой: Спящая красавица, бал., 1040 р. 89 к. (p010, p. 11). 18 Oct, Большой: dash; Малый: Казенная квартира (p012, p. 13) | The list prints no октября 8; its 7 dates = Всего—7 | #135 lead 1 |
| A14 | 1910-11 SP | Спящая красавица, #19 (p. 65) | февраля 17, 19 [1911] | 17 Feb утро, Маріинскій: Спящая красавица, бал.-феерія. (p037, p. 38). 19 Feb, Маріинскій: emancipation-jubilee bill, Кантата + Жизнь за царя; no ballet in any SP column | Context only: the Moscow Repertoire and the Moscow list both print Спящая красавица at the Большой on 19 Feb | #135 lead 4 |
| A15 | 1910-11 SP | Шопеніана, #25 (p. 65) | марта 7, 9 [1911] | 7 Mar, Маріинскій: Эвника + Карнавалъ + Шопеніана, сюита. 9 Mar: Эвника + Карнавалъ only, 4653 р. 50 к. (p041, p. 42) | none | #135 lead 5 |
| A16 | 1910-11 SP | Конекъ-горбунокъ или Царь-дѣвица, #11 (p. 64) | февраля 18 [1911] | 18 Feb, Маріинскій: Сказаніе о невидимомъ градѣ Китежѣ, 3463 р. 50 к.; no ballet in any SP column (p037, p. 38) | The list's 20 Feb "(2-я картина II-го дѣйствія)" matches the Repertoire's 20 Feb excerpt. Context only: the Moscow Большой prints the ballet on 17 Feb утро | #135 lead 6 |

## B. Works: the list names a ballet that the Repertoire cell doesn't name

| # | Season, city | Ballet (list entry) | List prints | Repertoire prints | Checked |
|---|---|---|---|---|---|
| B1 | 1904-05 SP | Дочь Фараона, #7 (p. 138) | февраля 13 [1905] | 13 Feb, Маріинскій evening: only the heading "Бенефисъ кордебалетныхъ артистовъ и артистокъ." and 8750 р. 70 к., with no work titles (p030, p. 120) | #106 item 24. **Third source, 2026-10-11:** the 1904-05 SP ballet review (`review_1904-05_SP_ballet_p012__b004`) says that on 13 February, at the benefit of the corps de ballet, „Дочь Фараона“ was given for the 207th time (Кшесинская as Аспичія), and lists the dancers. List and review agree; the Repertoire cell simply omits the programme. The production stays unmatched in `research.production` until RG decides whether the research layer may supply a work from another source |

## C. Titles: both sources name the same performance but spell the title differently

Each Repertoire spelling was confirmed on its scan in issue #105 (transcription matches the print), and the
list spelling was confirmed in the list verification (issue #101).

| # | Season, city, date | List prints | Repertoire prints (page) |
|---|---|---|---|
| C1 | 1899-00 Moscow, 5, 8 and 19 Dec 1899 | Волшебныя грёзы (#2, p. 55) | Волшебные грезы, 3 cells (p017 p. 19; p019 p. 21). The same Repertoire page also prints "Волшебныя грезы" on 28 Dec |
| C2 | 1899-00 Moscow, 23 Apr 1900 | Привалъ кавалеріи (#8, p. 55) | Привалъ кавалерія (p037, p. 39) |
| C3 | 1899-00 SP, 9 Feb 1900 | Маркобомба (#17, p. 46) | Маркабомба (p026, p. 28) |
| C4 | 1900-01 SP, 11 Feb 1901 | Фіаметта (#20, p. 47) | 2-е д. бал. Фіамметта (p026, p. 28) |
| C5 | 1902-03 SP, 4 Dec 1902 | Фіаметта (#27, p. 45) | 2-е д. бал. Фіамметта (p014, p. 16) |
| C6 | 1903-04 SP, 25 Jan 1904 | Фіаметта (#26, p. 46) | 2-е д. бал. Фіаметто (p024, p. 26) |
| C7 | 1904-05 SP, 1 Dec 1904 | Граціелла (#6, p. 138) | Граціела (p016, p. 106) |
| C8 | 1908-09 SP, 8 Apr 1909 | Ѳетида и Пелей (#26, p. 65; Миѳологическій балетъ) | Ѳемида и Пелей, бал. (p047, p. 48; zoom-checked 2026-10-06, issue #135) |

## D. Performances the Repertoire prints but the list leaves out (list internally consistent: its printed dates = its "Всего")

| # | Season, city | Ballet (list entry) | Repertoire prints | List prints | Evidence in the yearbook | Checked |
|---|---|---|---|---|---|---|
| D1 | 1897-98 Moscow | Фея куколъ, #13 (p. 40) | 14 Jan 1898, Большой: Жизель + Фея куколъ, 517 р. 30 к. (pair016) | 10 dates, none in January; Всего—10 | none | #111 item 2 |
| D2 | 1898-99 Moscow | Привалъ кавалеріи, #9 (p. 58) | 25 Apr 1899, Большой: Фея куколъ / 2-е д. бал. Конекъ-Горбунокъ / Привалъ кавалеріи, 959 р. 15 к. | 9 dates, no 25 Apr; Всего—9 | The list's own Фея куколъ entry does give "апрѣля 25", and the two share a bill on most other Фея куколъ dates | #111 item 10 |
| D3 | 1900-01 SP | Фіаметта, #20 (p. 47) | 30 Dec 1900, Маріинскій evening: Русское Театральное Общество benefit incl. "2-е д. бал. Фіаметта.", no receipts | "1901 г.—февраля 11. Всего—1 разъ." | Charity/benefit bill | #111 item 14 |
| D4 | 1902-03 Moscow | Конекъ-горбунокъ, #5 (p. 51) | 8 Apr 1903, Большой: Иверская Община charity bill incl. "7-я и 11-я карт. бал. Конекъ-горбунокъ", no receipts (p031) | 12 dates to "апрѣля 13" + post-total "1-е дѣйствіе исполнено … апрѣля 27"; no 8 Apr | Charity bill | #111 item 5 |
| D5 | 1903-04 Moscow | Золотая рыбка, #4 (p. 52) | 30 Mar 1904, Большой: Иверская charity bill incl. "Золотая рыбка, бал.", no receipts (p031) | 8 dates, no 30 Mar; Всего—8 | Charity bill | #111 item 6 |
| D6 | 1903-04 SP | 2-е д. Лебединое озеро, #14 (p. 45) | 21 Feb 1904, Маріинскій: Red Cross benefit incl. "2-е д. бал. Лебединое озеро.", no receipts | "ноября 16 … января 18; февраля 4 (2-я картина 1-го дѣйствія). Всего—3 раза" | Charity bill | #111 item 15 |
| D7 | 1903-04 SP | Волшебная флейта, #4 (p. 45) | 3 Apr 1904, Маріинскій: Гребловская школа charity bill, item "2) Волшебная флейта, бал.", no receipts (p032) | "сентября 28; ноября 30. 1904 г.—февраля 7. Всего 3 раза" | Charity bill | #111 item 8 |
| D8 | 1903-04 SP | Фея куколъ, #25 (p. 46) | 10 Apr 1904, Маріинскій: sailors' families charity bill, item "5) Фея куколъ, бал.", no receipts (p032) | "1903 г.—ноября 30. Всего—1 разъ" | Charity bill | #111 item 7 |
| D9 | 1909-10 SP | Раймонда, #13 (p. 66) | 6 Feb 1910, Маріинскій: flood-relief gala «въ пользу пестрадавшихъ отъ наводненія во Франціи» (sic), item "5) 3-е д. бал. Раймонда.", no receipts (p033, p. 34) | "1909 г.—сентября 12. 1910 г.—января 27. Всего—2 раза" | Charity bill | #135 lead 3 |
| D10 | 1909-10 SP | Конекъ-горбунокъ, #8 (p. 65); Талисманъ, #16 (p. 66); Раймонда, #13 (p. 66) | 28 Feb 1910 вечеръ, Маріинскій: "1) 2-я карт. 2 д. бал. Конекъ-горбунокъ. 2) 2 д. бал. Талисманъ. 3) 3-е д. балета Раймонда.", 3523 р. 50 к. (p039, p. 40) | No февраля 28 under any of the three (Конекъ: окт. 4; фев. 27; апр. 2, 21 "(2 карт. 2 д.)", Всего—4; Талисманъ: Всего—5; Раймонда: Всего—2) | A receipted bill, unlike D3–D9 | #135 lead 3 |

**Observed pattern (not a conclusion):** D3–D8 are all charity or benefit bills with no receipts printed, and in each the list omits the date. A checker noticed the same for Сынъ Мандарина on the 8 Apr 1903 Иверская bill (not a ballet; not yet checked).

## E. Ballets the Repertoire prints that have no entry at all in that season's list

Each list's whole "Балетъ" section (every entry, title, excerpt note and post-total note) was read on its scan; the ballet appears nowhere in it. Each Repertoire cell was read on its own scan (#112).

| # | Season, city | Repertoire prints | List | Checked |
|---|---|---|---|---|
| E1 | 1902-03 SP | 14 Dec 1902, Маріинскій: "Спектакль по случаю 100-лѣтняго юбилея Пажескаго Его Императорскаго Величества корпуса. 1-е д. оп. Жизнь за Царя. 1-е д. бал. Дочь Микадо, бал.", no receipts (p016, p. 18) | pp. 44–45, entries 1–30: no Дочь Микадо, and no декабря 14 under any entry | #112 item 1 |
| E2 | 1903-04 SP | 24 Apr 1904, Маріинскій: "Спектакль въ пользу раненыхъ и больныхъ воиновъ дѣйствующей арміи." Мнимыя дріады, бал.-карт. / Голубая Георгина, бал. / Дивертиссементъ, no receipts (p036, p. 38) | pp. 44–46, entries 1–28: no Голубая Георгина, and no апрѣля 24 under any entry | #112 item 2 |
| E3 | 1903-04 SP | Same bill as E2: Мнимыя дріады, бал.-карт. | Same list: no Мнимыя дріады under any title, excerpt or note | #112 item 3 |
| E4 | 1904-05 SP | 29 Mar 1905, Маріинскій: "Спектакль въ пользу Отдѣла защиты дѣтей отъ жестокаго обращенія." Эсмеральда, бал., no receipts (p038, p. 128) | pp. 138–139, entries 1–30: no Эсмеральда, and no марта 29 | #112 item 4 |
| E5 | 1904-05 SP | 23 Apr 1905, Маріинскій: "Спектакль въ пользу Общества попеченія о Гребловской школѣ имени Н. В. Гоголя." „Письмо Татьяны", сц. изъ оп. Евгеній Онѣгинъ / Балетоманъ / Сонъ въ лѣтнюю ночь, бал. / Дивертиссементъ / Свадьба, сц., no receipts (p042, p. 132) | Same list: no Сонъ въ лѣтнюю ночь (nor Балетоманъ), and no апрѣля 23 | #112 item 5 |

**Observed pattern (not a conclusion):** all five are on jubilee or charity bills with no receipts printed, the same shape as D3–D8. Side note: the 1904-05 SP list does have Голубая георгина (#5, p. 138: февраля 20, 27 1905, no * premiere marker).

## F. Ballet divertissements: printed in the Repertoire, outside what the lists record (tracked)

**RG, 2026-09-29:** these are outside what the ballet lists record, so they are not disagreements, but they are
important to track. Each Repertoire cell prints "Балетный дивертиссементъ" (no genre; the research layer assigns
"бал.", #114). Each list was read in full on its own scan: no list mentions a divertissement anywhere, and none gives
these dates under any entry or post-total note (#114, 2nd addendum).

| # | Season, city | Repertoire prints | List | Checked |
|---|---|---|---|---|
| F1 | 1901-02 Moscow | 17 Oct 1901, Новый: Соломенная шляпка, ком.-вод. / Балетный дивертиссементъ, 557 р. 88 к. (p007, p. 9) | p. 54, entries 1–15: no divertissement, no октября 17 | #114 |
| F2 | 1901-02 Moscow | 9 Jan 1902, Новый: Соломенная шляпка, ком.-вод. / Балетный дивертиссементъ, 417 р. 89 к. (p021, p. 23) | Same list: no января 9 | #114 |
| F3 | 1901-02 Moscow | 16 Jan 1902, Новый: Воспитатель Флаксманъ, ком. / Балетный дивертиссементъ, 430 р. 68 к. (p023, p. 25) | Same list: no января 16 | #113 |
| F4 | 1901-02 Moscow | 20 Apr 1902, Большой: "Бенефисъ вторыхъ режиссеровъ и суфлеровъ." 3-е и 4-е д. оп. Гугеноты / Сцена 5-го д. траг. Макбетъ / 3-е д. ком. Горе отъ ума / Концертное отдѣленіе / Балетный дивертиссементъ, 3286 р. 36 к. (p035, p. 37). (the first word's е lacks its crossbar in the print: broken type, not a misprint; #114) | Same list: no апрѣля 20 | #114 |
| F5 | 1902-03 Moscow | 25 Jan 1903, Малый: "Въ пользу недостаточныхъ учащихся Драматическихъ Курсовъ при Императорскомъ Московскомъ Театральномъ Училищѣ." Женская логика, ком. / Балетный дивертиссементъ, no receipts (p023, p. 25) | p. 51, entries 1–10: no divertissement, no января 25 (section complete, see note below) | #114 |
| F6 | 1902-03 Moscow | 12 Apr 1903, Большой: "Въ пользу убѣжища для престарѣлыхъ артистовъ." Ревизоръ, ком. / Балетный дивертиссементъ, no receipts (p033, p. 35) | Same list: no апрѣля 12 | #114 |
| F7 | 1903-04 SP | 22 Feb 1904, Маріинскій: benefit of the Спб. Общество попеченія о душевно-больныхъ, part of the takings to the committee for strengthening the navy. 1) чтеніе, пляска 2) 2-е д. оп. Карменъ 3) 1-я карт. 4-го д. оп. Аида 4) Балетный дивертиссементъ 5) сцена изъ 4-го д. оп. Гугеноты, no receipts (p028, p. 30) | pp. 44–46, entries 1–28: no divertissement, no февраля 22 | #114 |
| F8 | 1903-04 SP | 17 Apr 1904, Маріинскій: Red Cross benefit for crippled soldiers and their families. 2-е и 3-е д. ком. Волки и овцы / Паяцы, оп. Леонковалло / Балетный дивертиссементъ / Птички-пѣвчія, оперетта, no receipts (p034, p. 36) | Same list: no апрѣля 17 | #113 |

**1902-03 Moscow completeness (RG's point, 2026-09-29):** the section ends mid-page on p. 51 with no closing
ornament, and our scan has only that page. But the Repertoire shows nothing missing. Every ballet-genre Moscow
performance that season is one of the list's 10 works or an excerpt of one; the only exception is the divertissement
(F5, F6). The season's genre-less Moscow rows hold no other ballet. The list is also alphabetical and ends at
"Эсмеральда". So no p. 52 check is needed. RG also confirms she scanned every page that
included ballet, so the ballet-list PDFs are complete by design. **Observed (not a
conclusion):** 5 of the 8 (F4–F8) are on benefit or charity bills; F1–F3 are ordinary Новый evenings pairing a
comedy with the divertissement. **Not in this table:** 3 more ballet divertissements fall in
seasons with no ballet list in our set (1905-06 ×2, 1908-09 ×1).

**A divertissement the lists do include (added 2026-09-30):** the 1892-93 Moscow list opens with #1 (p. 38)
"Балъ-маскарадъ въ Венеціи. Большой дивертиссементъ, составленъ Н. Ѳ. Манохинымъ. Исполненъ: 1893 г.—февраля 5.
Всего—1 разъ." The Repertoire prints it on that date at the Большой (1892-93 pair016, p. 17), closing the Гейтенъ 1-я
benefit bill: "Балъ-маскарадъ въ Венеціи, див." So the lists can include a divertissement when it is a named,
specially composed work. The F rows are unnamed ("Балетный дивертиссементъ"), and the three lists they fall in don't
mention one. Whether that difference is what decides inclusion is not assumed.

## Not (yet) on the list: waiting for a physical check or not a disagreement

- **Waiting for RG's physical check:** 1897-98 SP Пахита "мая 5 (3-е д.)": **work settled and promoted; act digit
  to check in person** (RG has the volume at the library). The Repertoire now reads "[?]-е д. бал. Пахита" in the
  5 May 1898 Маріинскій benefit cell (p012, p. 26), read without the list (issue #115;
  `docs/eval/img/1897-98_p012_pakhita_fold_cell.png`). The list's date now matches as an excerpt; whether the
  printed act is 3 (as the list says) or 2 is the open question. 1892-93 SP
  "Паяда и рыбакъ" (pair004, p. 4, 240 dpi; list "Наяда"); 1903-04 Moscow "Ваядерка" (p025, p. 27, low-res;
  list "Баядерка"); 1903-04 Moscow "Пригалъ кавалеріи" (p013, p. 15, possibly a broken sort; list "Привалъ").
- **Not a disagreement:** 1900-01 SP "Ученики Дюпрэ" = Repertoire "Les élèves de Dupré" (same work, Russian
  vs French title). The four list dates with a printed year that differs from the season (Пери, Дочь Микадо
  1899-00, Коппелія 1902-03, Тщетная 1902-03) all match the Repertoire once the date is taken from the
  season, so they aren't disagreements.
- **Checked, not a disagreement (#113):** the 2 "Балетный дивертиссементъ" leads (16 Jan 1902 Новый, 1901-02
  p023; 17 Apr 1904 Маріинскій, 1903-04 p034). Both scans print "Балетный дивертиссементъ." with no genre; the
  "бал." was a transcription addition, now removed. Neither list has an entry or a date for them.
- **Repertoire-side leads (as of #114):** 40 in `outputs/ballet_productions_pilot/compare/repertoire_not_in_lists.csv`:
  the 8 divertissements (section F), the 12 comedy-ballet (ком.-бал.) performances (Батюшкина дочка ×7, Мѣщанинъ во
  дворянствѣ ×5; RG's separate research need, drama performances with ballet or dancers), and the rest in A, D or E.

## Addendum 2026-10-09 (issue #146): the 1907-08 lists, plus one 1909-10 row
The 1907-08 lists were loaded in #145, which added 7 Repertoire ballet events with no matching list date; the whole-corpus comparison also shows one 1909-10 Moscow row not yet in this file. **Every Repertoire cell below was read on its own scan** (page images extracted from `pdf/RepertoireTables/ForUpload_<season>_Repertoire.pdf`); the list side is the blind-verified transcription of #145 (each list's printed dates = its Всего). Numbering continues sections D and E; "p." is the printed page.

### D (continued): the list has an entry for the ballet, but not for this date
| # | Season, city | Ballet (list entry) | Repertoire prints | List prints | Evidence in the yearbook |
|---|---|---|---|---|---|
| D11 | 1907-08 SP | Лебединое озеро, #12 (p. 131) | 19 Jan 1908, Маріинскій: "Благотворительный спектакль на усиленіе средствъ комитета имени генералъ-адъютанта М. Д. Скобелева для выдачи пенсій и пособій увѣчнымъ воинамъ." Сельская честь, оп. / Живыя картины / Лебединое озеро, бал., no receipts (p026, p. 102) | октября 3; ноября 25; 1908 г.—января 23; марта 9, 30. Всего—5 | Charity bill |
| D12 | 1907-08 Moscow | Лебединое озеро, #10 (p. 136) | 10 Nov 1907, Большой: "Въ пользу потерпѣвшихъ отъ пожара Солодовниковскаго театра." 1-е д. оп. Гугеноты / 2-я карт. 4-го д. оп. Борисъ Годуновъ / 3-е д. оп. Садко / **3-е д. бал. Лебединое озеро**, no receipts (p013, p. 89) | 6 dates (2 Sep, 23 Sep, 21 Oct, 14 Nov, 27 Dec, 17 Feb), no part-performance note; Всего—6 | Charity bill; an act |
| D13 | 1907-08 Moscow | Дочь фараона, #4 (p. 136) | 15 Apr 1908, Большой: "Спектакль въ пользу Иверской Общины сестеръ милосердія Краснаго Креста." Дочь фараона, бал., no receipts (p043, p. 119) | сентября 9; октября 14; декабря 26. Всего—3 | Charity bill (the same Iverskaya Community as D4, D5) |
| D14 | 1909-10 Moscow | Конекъ-горбунокъ или Царь-дѣвица, #6 (p. 71) | 10 Feb 1910, Большой: "Въ пользу пострадавшихъ отъ наводненія во Франціи." 1) 3 и 4 д. оперы Садко 2) 5-я сцена 1-й части драмат. хроники: Дмитрій Самозванецъ и Василій Шуйскій 3) **5-е д. балета Конекъ-горбунокъ.**, **9973 р. 15 к.** (p036, p. 37) | 8 dates (14 Oct, 6 Dec, 13 Dec, 28 Dec, 14 Feb, 27 Feb, 4 Apr, 21 Apr); Всего—8 | Same flood-relief cause as D9 and D10 (SP, Feb 1910). **A receipted bill**, like D10 |

### E (continued): ballets the Repertoire prints that have no entry at all in that season's list
| # | Season, city | Repertoire prints | List | Checked |
|---|---|---|---|---|
| E6 | 1907-08 SP | 8 Mar 1908, Маріинскій: "Въ пользу школъ Императорскаго Женскаго Патріотическаго Общества." На бойкомъ мѣстѣ, ком. / Египетскія ночи, бал., no receipts (p036, p. 112) | pp. 131-132, entries 1-23: no Египетскія ночи, no марта 8 | #146 |
| E7 | 1907-08 SP | 16 Feb 1908, Маріинскій: "Спектакль въ пользу общежитія бывшихъ смолянокъ и общества вспомоществованія бывшимъ воспитанницамъ вѣдомства учрежденія Императрицы Маріи." Стёпикъ и Манюрочка, ком. / **Евника, бал.** / Жавотта, бал. / Дивертиссементъ, no receipts (p032, p. 108) | Same list: no Евника | #146 |
| E8 | 1907-08 SP | Same bill: **Жавотта, бал.** | Same list: no Жавотта | #146 |

### F (continued)
- **F9:** the same 16 Feb 1908 bill prints «Дивертиссементъ» (no genre, the last item). The 1907-08 SP list has no divertissement and no февраля 16.

### Observations (not conclusions)
- Of the 7 new 1907-08 rows, **5 are on charity bills with no receipts** (D11-D13, E6-E8), the same shape as D3-D9 and E1-E5. The 1909-10 row D14, like D10, is a **receipted** flood-relief bill, so "no receipts" does not by itself decide whether a list omits a date. All three February-1910 flood-relief galas (SP 6 Feb D9, SP 28 Feb D10, Moscow 10 Feb D14) are missing from the lists.
- The two ballets the lists do not record at all in 1907-08 (Египетскія ночи, Евника/Жавотта) are given only on these charity bills.
- 1907-08's other Repertoire ballet comparison is clean: 108 of 118 list dates exact, 5 excerpts, 4 spelling variants (Аленькій / Аленкій / Аленъкій, Фея куколъ / куколь), and the Don Quixote prologue (see #145). No list date falls on a day the Repertoire prints something else.

### Karmen (not a new disagreement; adds the list's evidence to RG's #135 ruling)
`Карменъ, бал.` is printed at the Moscow Большой on the **morning of 16 Sep 1907** (736 р. 51 к.; read on the scan at full resolution, p003, p. 79; the evening is Конекъ-Горбунокъ, бал.) and on 28 Jan 1907. RG's #135 decision stands (stay as printed). New evidence from the 1907-08 list: the Moscow list gives Жизель on 30 Sep, 24 Oct and 6 Jan only (Всего—3) and has no entry or date for a ballet on 16 Sep, while the Moscow ballet review (folio 154) gives four Жизель dates, **16 Sep, 30 Sep, 24 Oct, 6 Jan**. So on 16 Sep the Repertoire's genre «бал.» agrees with the review that a ballet was given, the title conflicts (Карменъ vs Жизель), and the list records neither. Not resolvable from the yearbook alone.

## Addendum 2026-10-11: Фіаметта, Petersburg 1910-11 (both scans read)

### G. Excerpts: the list and the Repertoire name different acts of the same ballet on the same date
| # | Season, city | Ballet (list entry) | List prints | Repertoire prints | Evidence in the yearbook |
|---|---|---|---|---|---|
| G1 | 1910-11 SP | Фіаметта, #23 (p. 65) | "Фіаметта. **2-е дѣйствіе** балета, соч. Сенъ-Леона, музыка Л. Минкуса. Исполненъ: 1911 г.—феваля 13. Всего—1 разъ." | 13 Feb 1911, Маріинскій, evening: "Юбилейный спектакль за 20-ти-лѣтнюю службу М. Ф. Кшесинской. 1)-е 1 д. бал. «Донъ-Кихотъ», 2) 3-е д. бал. «Пахита», 3) **3-е д.** бал. «Фіаметта»." 3592 р. 50 к. (p035, p. 36) | Same date, same ballet, one performance on each side; only the act number differs. Both printings are clear at 3-6x. **Third source, 2026-10-11:** the 1910-11 SP ballet review (`review_1910-11_SP_ballet_p006__b003`) describes the jubilee bill as "1-е дѣйствіе «Донъ-Кихота», 3-й актъ «Пахиты» и 2-е дѣйствіе «Фіаметты»". It agrees with the list: act 2. The Repertoire's "3-е д." stands alone (likely a slip after the "3-е д." of Пахита printed just before it). Raw stays verbatim. |

- Not a disagreement about the date: the list's month is printed "феваля" (no р), a print typo; the day and year agree with the Repertoire.
- The Repertoire cell itself has a printer's transposition, "1)-е 1 д." for "1) 1-е д.".

## Addendum 2026-11-12: Petersburg 1911-12 (both scans read; issue #163, ledger row 1911-12-13)

The SP list (`balletproductions_1911-12_SP_p000`/`p001`, printed pp. 63-64) gives 71 dates; 59 match the Repertoire. The
other 12 are below, in section A's format. Both sources were read on their scans by Claude, and RG looked at the scans with
Claude on 2026-11-12 (sheets `docs/eval/scan_audit/1911-12_ledger_ballet_{A_stats,B_lists}.png`). Each list entry's dates
equal its printed «Всего». The Moscow list (p. 69): 58 of 58 dates match.

| # | Season, city | Ballet (list entry) | List prints | Repertoire prints (Маріинскій; SP columns) | Evidence in the yearbook |
|---|---|---|---|---|---|
| A17 | 1911-12 SP | Пробужденіе Флоры, #12 (p. 63) | декабря 2, 5 [1911] | 2 Dec: Борисъ Годуновъ (p019, p. 20); 5 Dec: Евгеній Онѣгинъ (p021, p. 22). The Repertoire prints Пробужденіе Флоры + Жизель on **2 Oct** evening and **5 Oct** (p007, p. 8) | The list's own Жизель entry (#5) prints «октября 2, 5», the same two bills; the list gives Флора no October date |
| A18 | 1911-12 SP | Привалъ кавалеріи, #11 (p. 63); Щелкунчикъ, #20 (p. 64) | декабря 26 [1911] | Золото Рейна, оп., 3592 р. 50 к. (p025, p. 26); no ballet in any SP column | p. 26 zoomed: no УТРО row in the Маріинскій column |
| A19 | 1911-12 SP | Спящая красавица, #15 (p. 63) | декабря 27 [1911] | Дубровскій, оп., 4251 р. 40 к. (p025, p. 26); no ballet in any SP column | as A18 |
| A20 | 1911-12 SP | Лебединое озеро, #10 (p. 63) | декабря 28 [1911] | Жизнь за Царя, оп., 2622 р. 78 к. (p025, p. 26); no ballet in any SP column | The receipts are at the level of the season's matinées, but no УТРО label is printed |
| A21 | 1911-12 SP | Привалъ кавалеріи, #11 (p. 63); Щелкунчикъ, #20 (p. 64) | декабря 29 [1911] | Лакмэ, оп., 4361 р. 90 к. (p025, p. 26); no ballet in any SP column | as A18 |
| A22 | 1911-12 SP | Талисманъ, #16 (p. 63) | января 1 [1912] | Маріинскій: dash (dark) (p027, p. 28); no ballet in any SP column | none |
| A23 | 1911-12 SP | Карнавалъ, #8 (p. 63); Шопеніана, #19 (p. 64); Эвника, #21 (p. 64) | февраля 19 [1912] | Валкирія, музык. др., 2661 р. 78 к. (p037, p. 38); no ballet in any SP column | Matinée-level receipts, no УТРО label. The three ballets are given together on 7 and 11 Mar in both sources |

- **Season totals (p. 56)** print SP ballet 42, equal to the Repertoire's 42 ballet events, not to the list's dated
  performances.
- **Open (RG 2026-11-12):** "perhaps the season reviews can clarify. Let's look at this when they come in." The 1911-12 SP
  ballet Season Review is not yet scanned.

## Addendum 2026-12-10: 1912-13, both cities (issue #166, trial integration build)

The 1912-13 lists (`balletproductions_1912-13_SP_p000`/`p001`, printed pp. 69-70; `_MSK_p000`, p. 75) were read in full on
their scans by two readers (#166). `compare_productions_repertoire.py` on the trial build
(`outputs/integration_1912-13_lists`): SP 74 of 75 list dates match the Repertoire, Moscow 49 of 53. Three of the four
Moscow leads are Études dates the Repertoire prints as «Дивертиссементъ.» (21 Oct) or «Дивертиссементъ (Etudes).» (25 Nov,
28 Apr), the same bills, so not disagreements (the matcher does not fold the two titles). The leads left are below.
Checked by Claude on the scans 2026-12-10; RG has not yet read them.

| # | Season, city | Ballet (list entry) | List prints | Repertoire prints | Evidence in the yearbook |
|---|---|---|---|---|---|
| A24 | 1912-13 Moscow | Études, #3 (p. 75) | 1913 г. января 13 | 13 Jan, Большой: УТРО Демонъ, оп., 1058 р. 79 к.; ВЕЧЕРЪ «Жизель или Виллисы, бал.», 2183 р. 95 к., and nothing else in the cell (p030, p. 31, zoomed) | The list's Жизель entry (#4) prints the same four dates as Études; on the other three the Repertoire prints Жизель + the divertissement |
| A25 | 1912-13 SP | Щелкунчикъ, #19 (p. 70) | 1912 г. — октября 28, 31; ноября 4, 27. Всего—4 раза | 27 Nov, Маріинскій: Искатели жемчуга (p019, p. 20); 27 Dec УТРО: Фея куколъ + Щелкунчикъ (p025, p. 26) | The list's Фея куколъ entry (#17) prints «ноября 4; декабря 6, 27»: the same two bills, with «декабря» before 27. The Щелкунчикъ line likely drops it (zoomed: «ноября 4, 27.») |

### E (continued)

| # | Season, city | Repertoire prints | List | Checked |
|---|---|---|---|---|
| E-1912-13-1 | 1912-13 Moscow | Спящая красавица, 7 events at the Большой: 9 Sep (p004), 26 Sep (p008), 4 Nov (p016), 5 and 6 Dec (p022), 29 Dec (p028), 6 Jan 1913 evening (p030, zoomed) | The Moscow list has 10 entries, 1-10 in alphabetical order, ending with #10 Саламбо and an ornament (reader A, #166); no Спящая красавица anywhere on p. 75. The printed season totals (p. 62) give Moscow ballet 56, equal to the Repertoire's 56 ballet events with these 7 included. The BalletArtists list names Спящая красавица 46 times in «Въ томъ числѣ» | Claude 2026-12-10 (list: two readers; Repertoire cells: D3 blind reads) |

### F (continued)

- 15 Apr 1913, Александринскій, SP: «Обрывъ» + «Балетный дивертиссементъ.» (p051, p. 52), the IRTO orphanage matinée
  (season_stat_gap 1912-13-01). Not in the SP list.

### Observations (not conclusions)

- 28 Dec 1912, Большой: «5-я карт. бал. «Корсаръ».» after «Искатели жемчуга» (charity, p028, p. 29). The Корсаръ entry
  (#7) gives no 28 Dec date. An excerpt, so the same kind as earlier seasons' excerpt dates; recorded only.
