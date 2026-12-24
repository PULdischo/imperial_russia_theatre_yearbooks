# Uncertain person identities -- merges and non-merges to revisit with outside research

RG's standing list (started 2026-10-05). Every person-identity decision where the yearbooks alone do not settle whether two records are **one man or two** goes here, whichever way it was decided, so it can be picked up later for external research (directories, archives, biographies). Clear-cut decisions do not belong here; they are in `docs/eval/person_merge_candidates_batch.md` and `docs/eval/known_issues.md` (issue #134).

**How to use an entry.** *Status* says how the database currently treats the case: MERGED (one person), SPLIT (two persons), or OPEN (not decided). *Where to look* gives the person-id prefixes and entry ids to find the printed lines (`raw.person_entry`, scans in `outputs/roster_images_full/images/<page_id>.png`; a timeline script is `docs/eval/homonym_sweep_2026-10-05/timeline.py <id prefix>`). *Would resolve it* names the kind of outside source that could settle it. For Petersburg residents, the "Весь Петербургъ" directory lookup (1894-1917) is the reusable tool (see memory note on it).

To add an entry: copy the template at the bottom.

---

## 1. Зандинъ Михаилъ -- patronymic Ивановичъ or Павловичъ?

- **Status:** MERGED (RG, 2026-10-05) into one person (831b71...). Display patronymic is a 2-2 tie between the printings and can flip on a rebuild.
- **What is uncertain:** the same decorator is printed "Ивановичъ" in 1906-07 and 1907-08 (Помощники декораторовъ) and "Павловичъ" in 1908-09 and 1909-10 (Исп. об. главнаго Декоратора). All four lines were read at 4-5x.
- **For one man:** same first name; start date "съ 1 мая 1907" printed in 3 of 4 volumes (the fourth prints 1887, an apparent typo); a clear promotion path; no season overlap.
- **For two men / against:** only the patronymic differs, but it differs in a way a printer's slip would explain either way; no outside source checked.
- **Where to look:** `productionteam_1906-07_p000__e009`, `productionteam_1907-08_p000__e007`, `productionteam_1908-09_p000__e004`, `productionteam_1909-10_p000__e003`.
- **Would resolve it:** a theatre-artist biography/dictionary (Mikhail Zandin, decorator at the Mariinsky); Весь Петербургъ entries for 1907-1910.

## 2. Лебедевъ Иванъ (ProductionTeam, Бутафоръ) -- patronymic Васильевичъ or Афанасьевичъ?

- **Status:** MERGED (RG, 2026-10-05): the 1907-08 row (Васильевичъ) with the 1908-10 rows (Афанасьевичъ), person ea76e8...; display patronymic is a tie and can flip.
- **For one man:** identical start date "съ 3 іюня 1889" (the 1908-09 row prints "1 іюня 1899", an apparent typo), same Маріинскій театръ Бутафоръ post, no season overlap.
- **Against:** the patronymic differs; common name.
- **Where to look:** `productionteam_1907-08_p001__e021`, `productionteam_1908-09_p001__e002`, `productionteam_1909-10_p001__e002`.
- **Would resolve it:** Весь Петербургъ (prop-makers of the Mariinsky workshops); staff registers.
- **Note:** this person was previously glued to a Moscow flautist and a Petersburg clarinetist (also Лебедевъ Иванъ); that was split as a clear error (person 1dd355).

## 3. Николаевъ Иванъ Николаевичъ -- Moscow ballet artist or the machinist? (possibly two men)

- **Status:** MERGED (split applied 2026-10-05, then reverted at RG's request because the evidence was thin): person 3f4bfd... holds both.
- **For one man:** the start dates are only a year apart ("съ 16 августа 1899" in the ProductionTeam list, "съ 1 августа 1900" in the ballet list); dual listings of one man in two lists are common; the ballet side is a single entry.
- **For two men:** same season (1909-10) and city (Moscow) but different kinds of job (assistant to the machinists-mechanics vs a ballet-company entry, no. 29); different start dates; very common name.
- **Where to look:** `productionteam_1908-09_p003__e006`, `productionteam_1909-10_p003__e006`, `balletartists_1909-10_MSK_p000__e009`. (A different, earlier ProductionTeam "Николаевъ Иванъ", младшій помощникъ at the Bolshoi since 15 апрѣля 1904, 1905-08, is a separate person e4abb5... and probably a third man.)
- **Would resolve it:** the ballet entry's roles (the stats line on the scan; a machinist would not dance), Moscow theatre staff lists 1909-1910; Весь Москва directory if available.

## 4. Логиновъ Сергѣй Андреевичъ -- one trumpeter or two? (possibly two men)

- **Status:** MERGED (RG, 2026-10-05): one person (4240d1...), Petersburg 1904-06 and Moscow 1905-10.
- **For one man:** he appears in no Petersburg list before 1904-05 (the trumpet roster there is steady at 9-11 players for 1890-1904); his Petersburg run (1904-05, 1905-06) ends exactly as the Moscow run (1905-06 to 1909-10) begins; the Moscow start date "съ 1 сентября 1904" equals his first Petersburg season.
- **For two men:** the Petersburg entries print "съ 1 сентября 1894" in both volumes (digits read at 8-12x on the scan, clear); in 1905-06 he is listed in both cities with different instrument lines (Труба / Вторая труба) and no transfer note.
- **Where to look:** `musicians_1904-05_SP_p002__e013`, `musicians_1905-06_SP_p002__e035`, `musicians_1905-06_MSK_p002__e029`, `musicians_1906-07_MSK_p002__e014`, and later Moscow years. The printed "1894" is recorded in `docs/eval/genuine_print_typos.md`.
- **Would resolve it:** a Moscow Bolshoi orchestra roster 1905; a record of a transfer from the Petersburg to the Moscow orchestra; Весь Петербургъ 1905.

## 5. Ѳедорова Марія Дмитріевна (ballet, Petersburg) -- printed leaving note in 1904-05, listed again 1905-08

- **Status:** MERGED, OPEN for research (RG, 2026-10-05: "keep merged, leave it OPEN"): one person (2475a6...), 1890-91 to 1907-08, 19 entries.
- **What is uncertain:** the 1904-05 volume prints, under no. 114, "Федорова 1-я, Марія Дмитріевна (съ **1 іюня** 1885 г.) ... Оставила службу **1 іюня 1905** г." (zoomed 2x on the scan: both clear). Yet "Ѳедорова, Марія Дмитріевна (съ **12 мая** 1885 г.)" is listed again in 1905-06 (no. 119), 1906-07 (no. 102) and 1907-08 (no. 125), with the same start date as 17 other volumes. The ordinal changes across volumes (3-я 1890-95, 1-я 1896-97 and later). The 1904-05 start date (1 іюня) and the 1903-04 one (2 мая) are variants of the usual 12 мая.
- **For one woman:** same name, patronymic, list and start date (12 мая 1885) in the later volumes; a return would be printed with a break, as for Цалисонъ on the same page ("по 1 января 1900 г. и съ 1 сентября 1902 г."); the same note "Оставила службу 1 іюня 1905 г." is printed under no. 125 Щедрина (start 12 мая 1885, absent after 1904-05), so the 1904-05 note may have been attached to the wrong woman.
- **For two women / against:** the note is printed clearly under no. 114; the 1904-05 line carries its own statistics (8 ballets, 18 times); nothing printed explains a return.
- **Where to look:** `balletartists_1904-05_SP_p005__e003` (no. 114) and `__e014` (no. 125 Щедрина); later lines of person 2475a6... (1905-06 p005 e008, 1906-07 p005 e006, 1907-08 p006 e001). The stored `service_periods` of the 1904-05 line keeps the printed "left service 1 июня 1905".
- **Would resolve it:** ballet personnel lists 1905-1908; the 1905 retirement list of the Petersburg ballet; biographical sources on Petersburg ballet dancers named Федорова.

## 6. Марквардтъ Августъ (Moscow Musicians) -- RESOLVED, kept for reference

- **Status:** MERGED (RG, 2026-10-05; not uncertain): one person (230477...), 30 entries, 1890-91 to 1905-06. The two records held complementary seasons of one orchestra line, plus the bandmaster line ("Капельмейстеръ военной музыки", since 15 августа 1884); the orchestra line itself prints "(онъ же и капельмейстеръ военной музыки)" (since 19 сентября 1882, left 1 іюля 1903 per 1902-03; 1904-05 repeats the leaving note).

## 7. Шнейдеръ Карлъ Ѳедоровичъ (Petersburg Musicians, trombone) -- the 1902-08 and 1908-10 lines: one man?

- **Status:** MERGED (RG, 2026-10-05, "merge, but add to the uncertain list"): one person (019ed1...), 8 entries, 1902-03 to 1909-10. (The earlier worry, a second "Шнейдеръ" overlapping in 1908-10, was in fact the percussionist Шредеръ's lines being attached to him -- see entry 12.)
- **What is uncertain:** the trombonist prints "Шнейдеръ, Карлъ Ѳедоровичъ (съ 1 сентября **1902**)" in the Mikhailovsky orchestra list 1902-03 to 1907-08 (1907-08 is the last year of the "Бывшій оркестръ Михайловскаго театра") and "(съ 1 сентября **1907**)" in the combined Petersburg orchestras list in 1908-09 and 1909-10, with no transfer note.
- **For one man:** same name, patronymic and instrument; one trombone line per season, no overlap; the new start date fits a transfer into the combined orchestra in 1907 (the percussionist's 1906 transfer from the same orchestra is printed as "Переведенъ изъ Михайловскаго театра съ 1 сентября 1906").
- **For two men / against:** the start date changes 1902 -> 1907 with no printed transfer; two trombonists named Карлъ Ѳедоровичъ Шнейдеръ would be an odd coincidence, but the second could be a new hire.
- **Where to look:** `musicians_1907-08_SP_p004__e035` (no. 19, last Mikhailovsky line), `musicians_1908-09_SP_p004__e008` (no. 118), `musicians_1909-10_SP_p004__e014` (no. 120).
- **Would resolve it:** a Mariinsky orchestra roster 1907-1910; Весь Петербургъ; the 1907 order merging the Mikhailovsky orchestra into the Mariinsky one.

---

## 8. Волконскій князь Григорій Дмитріевичъ -- one man in two unrelated posts, or two princes Волконскіе?

- **Status:** MERGED (RG, 2026-10-05, "fine for now, label as uncertain"): five live persons joined into 68fa76... (20 entries, 1890-91 to 1901-02).
- **What is uncertain:** the same name, rank and patronymic appears in two very different jobs: **Начальникъ искусственнаго освѣщенія** (head of artificial lighting; ProductionTeam, "съ 1 сентября 1887 г.", 1890-91 to 1897-98, "Оставилъ службу 1 сентября 1898 г.") and **teacher of Географія in the ballet department of the Petersburg school** (TheaterSchoolStaff, "Преподаватели / а) Балетное отдѣленіе", "съ 1 сентября 1888 г.", 1890-91 to 1901-02, "Оставилъ службу 1 сентября 1901 г.").
- **For one man:** identical name, patronymic and title (кн. / князь) in both lists every year; start dates one year apart; exactly one line per list per year; no conflict or overlap; the person was split into five records only by the old "князь/кн." name scramble.
- **For two men / against:** a lighting engineer teaching school geography is an unusual combination; the two posts end three years apart; no source says one prince held both.
- **Where to look:** ProductionTeam lines `productionteam_1890-91_p003__e010` ... `productionteam_1897-98_p002__e028`; school lines `theaterschoolstaff_1890-91_p004__e011` ... `theaterschoolstaff_1901-02_p003__e019` (list numbers 3-5).
- **Would resolve it:** a biography of the prince (Григорій Дмитріевичъ Волконскій, Imperial Theatres lighting department / Theater School); Весь Петербургъ 1894-1901 entries under Волконскій for his occupation and address.

## 9. Петровъ Иванъ Степановичъ (TheaterSchoolStaff) -- the tutor and the preparatory-class teacher: one man or two?

- **Status:** MERGED (RG, 2026-10-05, "merge and add to the uncertain list"): two live persons joined into 527973... (20 entries, 1890-91 to 1909-10).
- **What is uncertain:** a **Воспитатель** (tutor; "съ 1 сентября 1891 г."; rank кол. асс. 1898-1905, надв. сов. 1906-08; 18 entries, 1890-91 to 1907-08) and a teacher in **Учителя приготовительныхъ классовъ** ("съ 15 ноября 1907 г."; 1908-09 and 1909-10) share one name and patronymic.
- **For one man:** same school, name and patronymic; the tutor line ends exactly where the teacher line begins; he is never in both lists in one season.
- **For two men / against:** the start dates differ and no volume prints a transfer; the 1907-08 volume still lists him as tutor although the teacher post is dated 15 Nov 1907; Петровъ Иванъ is a very common name.
- **Where to look:** `theaterschoolstaff_1907-08_p000__e020` (last tutor line), `theaterschoolstaff_1908-09_p002__e003`, `theaterschoolstaff_1909-10_p002__e006`.
- **Would resolve it:** Весь Петербургъ 1908-1910 (a school tutor or teacher named Петровъ Иванъ Степановичъ); a school staff register.

## 10. Жукова Вѣра Васильевна -- the ballet artist "Жукова 1-я" and the later dance teacher: one woman or two?

- **Status:** SPLIT (RG, 2026-10-05, "teachers merged; dancer separate, labelled uncertain"): the dancer is person c03d21... (1 entry, 1890-91); the dance teacher is 3e22b9... (9 entries, 1901-02 to 1909-10, merged from two records).
- **What is uncertain:** "Жукова 1-я, Вѣра Васильевна" is a Petersburg ballet artist in the 1890-91 volume ("съ 22 іюля 1869 г.", "Оставила службу 1 марта 1891 года"). From 1901-02 a "Жукова, Вѣра Васильевна" teaches Танцы (from 1908-09 Классическіе танцы) in the Petersburg ballet department, "съ 1 сентября 1901 г.".
- **For one woman:** identical name and patronymic; a retired dancer becoming a dance teacher ten years later is a normal path.
- **For two women / against:** a ten-year gap; no volume prints a link between the two; the teacher's printed start date gives no earlier service; the "1-я" ordinal marks a surname shared by several dancers.
- **Where to look:** `balletartists_1890-91_SP_p001__e023`; `theaterschoolstaff_1901-02_p001__e028` and later lines of person 3e22b9...
- **Would resolve it:** a ballet-artists dictionary or the Mariinsky dancers' lists 1869-1891 for Жукова В. В.; Весь Петербургъ 1901-1910 (teacher at the Theater School).

## 11. Рыхлякова 1-я Варвара Трофимовна -- the ballet artist and the 1909-10 school-teacher line: one woman?

- **Status:** MERGED (RG, 2026-10-05, "merge, but add to the uncertain list"): the single TheaterSchoolStaff entry (1909-10, former record 5d6d24...) joined to the ballet artist 87c046... (21 entries, 1890-91 to 1909-10).
- **What is uncertain:** `theaterschoolstaff_1909-10_p001__e024` lists "Рыхлякова, Варвара Трофимовна" among the Petersburg school's ballet-department teachers ("съ 1 ноября 1907 г."), with no subject printed (scan-checked 2026-10-05, p. 146, no. 18: the line ends after the date; the 23 other teachers on that list all print a subject); the ballet artist Рыхлякова 1-я of the same name and patronymic is in the Petersburg troupe that season (start "съ 1 іюня 1890", printed "1 сентября 1890" in 1904-05 and 1908-10).
- **For one woman:** same name, patronymic, city and season; rare surname; dual dancer/teacher listings are common (Преображенская Ольга has both in 1900-01).
- **For two women / against:** no other volume lists her as a teacher; the teaching start (1907) is unrelated to her company start; the printed line gives no subject, so the post is not identified.
- **Where to look:** `theaterschoolstaff_1909-10_p001__e024` (scan-checked: no subject printed); `balletartists_1909-10_SP_p004__e008`.
- **Would resolve it:** Весь Петербургъ 1908-1910; a ballet-school staff list for 1907-08 and 1908-09 (the entry begins "1 ноября 1907", yet the 1907-08 and 1908-09 volumes list no such teacher).

## 12. Шредеръ Карлъ (percussion) 1907-10 -- the patronymic and start date change to the trombonist's

- **Status:** MOVED (RG, 2026-10-05, "most likely"): the three lines of 1907-08, 1908-09 and 1909-10 (`musicians_1907-08_SP_p003__e019`, `musicians_1908-09_SP_p004__e011`, `musicians_1909-10_SP_p004__e016`) were taken off the trombonist Шнейдеръ (019ed1...) and attached to the percussionist **Шредеръ Карлъ Августовичъ** (cd67fa...; 1903-04 to 1909-10, 7 entries).
- **What is uncertain:** the percussionist prints "Шредеръ, Карлъ **Августовичъ** (съ 1 декабря **1894**)" every season to 1906-07 (1906-07 adds "Переведенъ изъ Михайловскаго театра съ 1 сентября 1906"). From 1907-08 the same chair, in the same alphabetical position (between Штейнсъ and Шуманъ), prints "Шредеръ, Карлъ **Ѳедоровичъ** (съ 1 сентября **1902**)", exactly the patronymic and start date of the trombonist **Шнейдеръ, Карлъ Ѳедоровичъ** (Mikhailovsky orchestra, since 1 Sept 1902; Mariinsky list from 1908-09 with "съ 1 сентября 1907"). All eleven lines were blind-read on the scans and confirmed as stored (`docs/eval/schneider_check_2026-10-05/`).
- **For one percussionist:** continuous chair and list position; a trombone line and a percussion line print in the same list in 1908-10 (118 / 121 and 120 / 122), so the percussion lines cannot belong to the trombonist; the changed patronymic and date look like a yearbook slip that borrowed the trombonist's details when the Mikhailovsky orchestra was merged in 1907-08.
- **For a different man:** a new percussionist Шредеръ Ѳедоровичъ (hired 1902 per the print) taking the chair from 1907, with Августовичъ gone exactly then; the print is taken at face value.
- **Where to look:** the three entries above; `musicians_1906-07_SP_p003__e025` (last Августовичъ line); the trombonist's lines `musicians_1907-08_SP_p004__e035`, `musicians_1908-09_SP_p004__e008`, `musicians_1909-10_SP_p004__e014`.
- **Would resolve it:** a Mariinsky orchestra roster 1907-1910 (Весь Петербургъ; staff lists of the Directorate) naming the percussionist (Шредеръ К. А. or К. Ѳ.).

## 13. Цыбинъ Владіміръ Николаевичъ (Musicians, flute) -- Moscow 1897-1908, Petersburg 1907-10: one man?

- **Status:** MERGED (RG, 2026-10-05, "merge, and add to the uncertain list"): one person (58db32...), 10 entries, 1900-01 to 1909-10.
- **What is uncertain:** a flautist "Цыбинъ, Владіміръ Николаевичъ (съ 1 апрѣля 1897 г.)" is in the Moscow orchestra list 1900-01 to 1907-08; from 1908-09 a flautist of the same name and patronymic is in the Petersburg orchestras list with "(съ 1 сентября 1907 г.)". No transfer note is printed in either city.
- **For one man:** identical name, patronymic and instrument; rare surname; consecutive seasons; a move to the Petersburg orchestra would explain the new start date.
- **For two men / against:** the 1907-08 Moscow volume still lists him although the Petersburg start date is 1 Sept 1907; no printed transfer; the start date resets 1897 -> 1907 (the same pattern as entry 4, Логиновъ, in the opposite direction).
- **Where to look:** `musicians_1907-08_MSK_p003__e001` (last Moscow line), `musicians_1908-09_SP_p003__e035` (first Petersburg line), `musicians_1909-10_SP_p004__e006`.
- **Would resolve it:** the Moscow and Petersburg orchestra rosters for 1907; Весь Петербургъ 1908-1910 (a flautist Цыбинъ at the Mariinsky or the Mikhailovsky).

## 14. Завѣтновскій (Petersburg Musicians, second violin) -- who is the "Викторъ" of 1908-10?

- **Status:** OPEN, parked (RG, 2026-10-05; RG ruled out "three separate men"). Currently three live persons: 1c7f9e... (Викторъ, 1901-02 and 1902-03), 2658b3... (Николай, 1904-05 to 1907-08), 33ecbf... (Викторъ, 1908-09 and 1909-10). Nothing merged.
- **What is uncertain:** 1c7f9e is "Завѣтновскій, Викторъ Александровичъ, Вторая скрипка (съ 1 сентября 1901 г.)", left 1 сентября 1902. 2658b3 is "Николай Александровичъ (съ 15 октября 1904 г.)", first then second violin. 33ecbf (1908-09 no. 43, 1909-10 no. 44, both read on the scans) is "Викторъ Александровичъ (съ **15 октября 1904** г.). Вторая скрипка." -- Николай's start date and instrument with Виктор's first name.
- **Option A (merge into the Николай, 2658b3):** identical start date and instrument; list position continues 39, 43, 44; no Николай after 1907-08; the first name would be a print slip or change. **Option B (merge into the 1901-02 Викторъ, 1c7f9e):** the first name matches; but the 1904 start date, the absence in 1904-08 and Николай's identical date speak against a rehire. **Option C (three men):** ruled out by RG as an implausible coincidence of start dates.
- **Where to look:** `musicians_1908-09_SP_p002__e002` (no. 43), `musicians_1909-10_SP_p002__e008` (no. 44), `musicians_1907-08_SP_p001__e019` (Николай, no. 39), `musicians_1901-02_SP_p005__e022`, `musicians_1902-03_SP_p005__e032`.
- **Would resolve it:** Petersburg orchestra rosters 1904-1910 (Весь Петербургъ; the Directorate's staff lists) naming the violinists Завѣтновскій; the 1904 hiring order.

## 15. Новикова Екатерина (Moscow Graduates 1899-00) -- is she the dancer Екатерина Дмитріевна?

- **Status:** MERGED (RG, 2026-10-05, "probably, but mark uncertain"): the 1899-00 graduate line (former record 4c598c...) attached to the Moscow dancer **Новикова Екатерина Дмитріевна** (41f0d4...; 11 entries, 1899-00 to 1909-10).
- **What is uncertain:** `graduates_1899-00_p001__e008` (Moscow school, ballet pupils, no. 8) prints "Новикова, Екатерина" with no troupe note and no patronymic. The Moscow dancer Екатерина Дмитріевна is first listed in 1900-01 with "съ 1 сентября 1900 г." -- the date the 1899-00 class would join -- but no printed note links them.
- **For:** same first name and surname; Moscow school; the dancer's start date is the 1 Sept after the graduation; she appears the year after, and no other Новикова Екатерина joins in 1900.
- **Against:** no troupe note and no patronymic on the graduate line; Новикова Екатерина Александровна (d321f3) is in the same troupe, but she joined in 1892 and has her own graduate line (1891-92, attached with RG's yes).
- **Where to look:** `graduates_1899-00_p001__e008`; `balletartists_1900-01_MSK_p003__e021` (Екатерина Дмитріевна's first line).
- **Would resolve it:** the Moscow school's 1900 graduation list with the troupe engagements; a Moscow ballet personnel list for 1900-01.

## 16. Трубецкой, князь И. Ю. (ballet lists + reviews) -- is he Иван Юрьевич Трубецкой (1841-1915), and why does the Petipa Society say "Nikita"?

- **Status:** LINKED PROVISIONALLY, still open (RG, 2026-10-21: "link his wikidata for now noting our reservations"). `trubetskoy` now carries Q107119063 (`production_creator_wikidata.csv`, note marked PROVISIONAL). Earlier: RG, 2026-10-10, "not sure" on the creators review page.
- **New evidence, 2026-10-21:** Nadine Meisner, *Marius Petipa, The Emperor's Ballet Master* (2019), which RG treats as a trusted secondary source, names **Prince Ivan** Trubetskoy (1841-1915) as composer and librettist of *Pygmalion*. Her first name and dates match the Wikidata item, and her roles match the yearbooks' "сюжетъ и музыка" (all 8 Moscow lists, 1890-91..1897-98). The Petipa Society's "Nikita" is therefore probably the site's own error. Page reference not yet recorded.
- **Reservations that remain:** Q107119063 is still a genealogy record with no occupation or music link, so the match rests on name, title and dates, now backed by Meisner. Whether another Prince Ivan Yuryevich Trubetskoy was alive at the time has not been checked. Meisner's own source for the identification is not known.
- **What is uncertain:** whether the composer-librettist "князь И. Ю. Трубецкой" is the Wikidata person Ivan Yuryevich Trubetskoy, [Q107119063](https://www.wikidata.org/wiki/Q107119063) (born Paris 29 Dec 1841, died 9 June 1915). That item is a genealogy record with no occupation and no Wikipedia article.
- **For:** the yearbook prints "И. Ю." twelve times, for two works: Кипрская статуя (Moscow ballet lists 1890-91..1897-98; reviews 1890-91, 1891-92) and the opera Мелузина (Moscow, 10 Jan 1895, text by Ш. Нюитеръ; 1894-95 opera review). Name, patronymic and dates of the Wikidata person fit.
- **Against / conflict:** the Petipa Society page [Pygmalion, or The Statue of Cyprus](https://petipasociety.com/pygmalion-or-the-statue-of-cyprus/) (premiere 11 Dec 1883 O.S., Petersburg) credits music and libretto to "Prince **Nikita** Trubetskoi", with no patronymic, dates or sources. Nothing on Wikidata ties Q107119063 to music. IMSLP has no Trubetskoy composer category (checked 2026-10-10), and a web search found no source either way.
- **RG's suggestion (2026-10-10):** "Nikita" could be a nickname (or a name he published under), in which case the two sources would not conflict. Check whether any source gives "Nikita" as a familiar or pen name of Ivan Yuryevich.
- **Where to look:** `raw.production_entry` rows for Кипрская статуя; `review_1890-91_MSK_ballet_p000__b007`, `review_1891-92_MSK_ballet_p000__b005`, `review_1894-95_MSK_opera_p000__b003`, `review_1894-95_MSK_opera_p004__b006`.
- **Would resolve it:** a reference giving the composer of Пигмаліонъ / Кипрская статуя or of Мелузина with a full first name and patronymic or life dates (a music encyclopedia; the libretto or score title page of *Mélusine*); Nadine Meisner, *Marius Petipa, The Emperor's Ballet Master* (2019), which the Petipa Society cites, to see what she prints for the first name.

## 17. Стенбокъ-Ферморъ, графъ И. В. (ballet lists + reviews) -- is the librettist of Эвника the Duma member Иван Васильевич (1859-1916)?

- **Status:** OPEN (RG, 2026-10-10, "not sure": "we may be able to find corroborating information elsewhere"). The creator stays as printed (`stenbock_fermor`, no Wikidata link).
- **What is uncertain:** whether "графъ И. В. Стенбокъ-Ферморъ", co-author of the libretto of Евника / Эвника (SP 1908-09..1910-11), is Count Ivan Vasilyevich Stenbock-Fermor, [Q4441633](https://www.wikidata.org/wiki/Q4441633) (1859-1916).
- **For:** title, surname and both initials match. He was a Petersburg court figure in these years (chamberlain 1909, member of the Third Duma from 1907, later State Council; first chairman of the Imperial All-Russian Aero Club, 1908). The 1906-07 review prints the same libretto as by "⁂" ("Программа балета соч. ⁂, музыка А. В. Щербачева"), which fits a titled official not signing at first; the 1908-09 review names "гр. Стенбокъ-Ферморомъ и г. Щербачевымъ" (after Sienkiewicz's Quo vadis?).
- **Against:** his Russian Wikipedia article says nothing about ballet, theatre or writing; the match is on name and title alone. His son was also Иван (born 1887), but would be И. И., so the printed patronymic points to the father. The family tree has not been checked for another count with the initials И. В.
- **Where to look:** `raw.production_entry` rows for Евника / Эвника; `review_1906-07_SP_ballet_p007__b004`; `review_1908-09_SP_ballet_p004__b004`.
- **Would resolve it:** the printed libretto or programme of Эвника (1907 or 1909); a Fokine source (his memoirs or a biography) naming the librettist in full; press notices of the 1907 charity performance.

## 18. Моренго / Маренго (ballet lists + review) -- is the co-composer of Приключенія Флика и Флока Romualdo Marenco?

- **Status:** OPEN (RG, 2026-10-10, "not sure"). The creator stays as printed (`morengo`, no Wikidata link).
- **What is uncertain:** who "Моренго" is. The Moscow lists 1890-91..1893-94 print "музыка Гершеля, Моренго и Адама"; the 1890-91 Moscow review prints "музыка написана Гершелемъ и Маренго". No first name or initial anywhere. Both spellings scan-confirmed 2026-10-21: all four lists print italic «Моренго» (1890-91 p. 38, 1891-92 p. 37, 1892-93 p. 39, 1893-94 p. 39; the 1890-91 scan is soft but the «о» is closed), and the review prints «Маренго» (1890-91 MSK ballet review p. 239). The transcription is right in both places; the two sources genuinely differ.
- **For Romualdo Marenco** ([Q1052446](https://www.wikidata.org/wiki/Q1052446), Italian ballet composer, 1841-1907): the surname fits the review's spelling; the Moscow version was Mendes's own staging with three composers, so interpolated numbers by an Italian ballet composer would be ordinary practice.
- **Against:** no source links Marenco to this ballet. The original (Berlin 1858, Paul Taglioni) is Hertel's score, and an Italian libretto of 1871 (Duke University Libraries) credits Hertel alone. VIAF lists Marenco among names associated with Paul Taglioni's works, with no title or role.
- **Where to look:** `raw.production_entry` rows for Приключенія Флика и Флока; `review_1890-91_MSK_ballet_p002__b001`.
- **Would resolve it:** the 1891 Moscow libretto or poster; a study of Mendes's Moscow stagings; an Italian libretto of *Flik e Flok* that names added music.

## 19. Аржини (ballet lists) -- is the co-composer of Индія the same man as Даль-Аржине (Costantino Dall'Argine)?

- **Status:** OPEN, kept SEPARATE (RG, 2026-10-10: "we may be able to corroborate later"). `argini` stays his own creator with no Wikidata link; `dallargine` is accepted as Costantino Dall'Argine, [Q16552227](https://www.wikidata.org/wiki/Q16552227) (1842-1877).
- **What is uncertain:** the Moscow lists for Индія (1890-91, 1891-92; "соч. І. Мендеса, музыка гг. Аржини и Венанси") give no initial or first name. The reviews mention Индія often but never name its composers.
- **For one man:** the composer of Брама is printed four ways (Даль-Аржине, К. Даль'Арджинэ, К. Даль-Арджине, Константина Даль'Арджино), so the spelling is unstable and "Аржини" is one vowel from "Аржине"; both ballets were staged in Moscow by Mendes from the Italian repertoire; the co-composer Венанси looks Italian too.
- **Against:** no printing of Индія has "Даль-"; Dall'Argine died in 1877, so Индія would have to reuse older music or rework an older Italian ballet, which has not been identified; a web search for the Moscow Индія found nothing.
- **Where to look:** `raw.production_entry` rows for Индія and Брама; `review_1895-96_MSK_ballet_p002__b006`, `review_1896-97_MSK_ballet_p003__b006`.
- **Would resolve it:** the 1890 Moscow libretto or poster of Индія; a study of Mendes's Moscow repertoire; an Italian source for a ballet on this subject with music by Dall'Argine and Venanzi. See also #20 (Венанси).

## 20. Венанси (ballet lists) -- is the co-composer of Индія Angelo Venanzi?

- **Status:** OPEN (RG, 2026-10-10, "not sure"). `venanzi` stays as printed, with no Wikidata link. Decide together with #19 (Аржини).
- **What is uncertain:** everything but the surname. The Moscow lists for Индія (1890-91, 1891-92) print "музыка гг. Аржини и Венанси", with no initial. The name appears nowhere in the review text.
- **For Angelo Venanzi** ([Q102287046](https://www.wikidata.org/wiki/Q102287046)): the surname fits; the item calls him a composer and orchestra conductor and carries a Ricordi historical-archive person id, i.e. the Italian theatre-music milieu Mendes drew on.
- **Against:** the item has no dates, place or works, so it cannot even be shown that he was active before 1890; a web search for him as a ballet composer found nothing.
- **Where to look:** `raw.production_entry` rows for Индія (`balletproductions_1890-91_MSK_*`, `1891-92_MSK_*`).
- **Would resolve it:** the Ricordi archive record itself (dates, works); the 1890 Moscow libretto or poster of Индія; an Italian libretto of the ballet Mendes reworked.

## 21. Шиманъ / Щимана (Moscow ballet lists) -- the orchestra violinist Михаилъ Викторовичъ, or (in 1900-01) А. Ю. Симонъ?

- **Status:** OPEN; a PROPOSED roster link only (RG, 2026-10-10: "as long as we follow up on this later and don't assume it's correct"). `schiemann` stays its own creator; `production_creators.csv` records the roster person 6dbf9f as proposed, which the pipeline does not act on.
- **What is uncertain:** who the second composer of Хрустальный башмачекъ / Волшебный башмачекъ is. Lists: "музыка Мюльендорфера и Шимана" (1890-91); "музыка Г. Мюльендорфера и Г. Шимана" (1892-93..1896-97); "музыка Мюльдорфера, музыка 4-го д. Щимана" (1900-01; the Щ is scan-confirmed). The 1899-00, 1901-02 and 1902-03 lists name only Мюльдорферъ.
- **For the roster violinist** (Шиманъ, Михаилъ Викторовичъ, Moscow opera and ballet orchestra, from 10 марта 1882, "† 7 декабря 1900 г."): same surname and theatre; the credits run exactly over his years of service and stop after his death; the Г. before both names is the honorific (Мюльендорферъ is Wilhelm Carl Mühldorfer), so the earlier objection "different initial" does not hold; house musicians supplying ballet numbers is a pattern (Фридманъ, Э. Келеръ, М. Келеръ).
- **Against / alternative:** nothing in the yearbook says the violinist composed. For 1900-01 the season review prints "музыка Мюльдорфера и А. Симона"; Симонъ was head of the Moscow orchestras from 1 Sept 1898 and wrote ballet music there, so the list's "Щимана" may be a garbled Симона, or the reviewer may have substituted the better-known name.
- **Where to look:** `raw.production_entry` rows for the two titles; `review_1900-01_MSK_ballet_p001__b003`; `musicians_1900-01_MSK_p003` (no. 106). The roster also has a second, unmerged record "Шиманъ, Михаилъ" (941091, 1890-91, no patronymic printed).
- **Would resolve it:** the Moscow posters or librettos of 1890 and 1899-1900; a history of the Bolshoi ballet repertoire naming the composers of the added music; an obituary of М. В. Шиманъ (December 1900).

## 22. Золотаренко, П. П. (Moscow ballet lists + reviews) -- Петръ Петровичъ the ballet capellmeister, or Павелъ Петровичъ the violinist?

- **Status:** OPEN; a PROPOSED roster link to Петръ Петровичъ (07ab6b) only (RG, 2026-10-10; she answered "Not sure" on 2026-10-05). `zolotarenko_pp` stays its own creator; the pipeline does not act on a proposed link.
- **What is uncertain:** which of two Moscow musicians with the initials П. П. composed for the ballet. Lists (Кольцо любви, 1892-93, 1893-94): "музыка частью П. П. Золотаренко, частью заимствована". Reviews: 1892-93 the same, with the borrowed composers named (Мендельсонъ, Тома, Пуньо, Берліозъ, Делибъ); 1893-94 credits him with a «Польскій танецъ» and a «Лезгинка» in a divertissement. No first name is ever printed.
- **For Петръ Петровичъ** (Капельмейстеръ of the ballet orchestra, "Второй капельмейстеръ балета" in 1893-94; from 6 марта 1873; on the roster 1890-91..1893-94): compiling a ballet score and writing dances to order is a ballet capellmeister's work; his credits fall in his last two seasons and none appears after he leaves the roster.
- **For Павелъ Петровичъ** (violin, opera orchestra, later first violin; from 19 сентября 1882; on the roster to 1907-08): same initials and theatre; orchestra players did write ballet numbers. Against: fourteen more years of service with no further credit.
- **Where to look:** `raw.production_entry` rows for Кольцо любви; `review_1892-93_MSK_ballet_p002__b001`, `review_1893-94_MSK_ballet_p008__b002`; `musicians_189x_MSK` capellmeister entries.
- **Would resolve it:** the 1892 Moscow poster or libretto of Кольцо любви; any printed music by a Золотаренко with a first name; a Bolshoi orchestra history.

## 23. Острембингеръ (Moscow ballet lists + review) -- who wrote the 1893 Moscow score of Робертъ и Бертрамъ?

- **Status:** OPEN, no candidate (RG, 2026-10-10). `ostrembinger` stays as printed.
- **What is uncertain:** the Moscow lists for 1892-93 and 1893-94 credit "музыка Г. Острембингера"; the 1892-93 review prints "съ музыкой Острёмбингера" (staged by Mendes, 31 March 1893). From 1905-06 the same ballet is credited to Шмидтъ (accepted as Hermann Schmidt, [Q1612622](https://www.wikidata.org/wiki/Q1612622)), "частью г. Пуни".
- **Evidence found:** none for the name, in Wikidata or on the web, in Cyrillic or Latin. The Vienna State Opera archive gives the standard credits for *Robert und Bertrand*: Hoguet, adapted by Paul Taglioni, music by Hermann Schmidt. Not on our roster. The "Г." is probably the honorific (it stands before Оге too).
- **A guess, not evidence:** Mendes's staging may have used a different or added score by a (Viennese?) theatre musician, and Gorsky's 1906 revival went back to crediting the original composer.
- **Where to look:** `raw.production_entry` rows for Робертъ и Бертрамъ (1892-93, 1893-94) and Два вора (1907-08); `review_1892-93_MSK_ballet_p010__b003`; `review_1905-06_MSK_ballet_p019__b001`.
- **Would resolve it:** the 1893 Moscow poster or libretto; a history of the Bolshoi ballet repertoire; Viennese theatre directories of the 1870s-80s.

## 24. ⁂ (Шалости сверчка, Moscow 1897-98) -- who is the anonymous composer?

- **Status:** OPEN, unidentified (RG, 2026-10-05 and again 2026-10-10). `asterism_shalosti` stays as printed. A lead for outside research, not an identification.
- **What is printed:** the 1897-98 Moscow list has "Балетъ въ 2 д. и 3 карт., соч. К. Ѳ. Вальца, музыка ⁂" (premiere, 3 performances). The 1897-98 review also withholds the name: "съ музыкой * *" (13 February 1898, Джури's benefit; staged by Mendes; repeated at his farewell benefit on 15 February).
- **The pattern (a lead only):** an asterisk signature in these lists has twice turned out to be a titled or official amateur who did not sign at first: "Г⁂", the librettist of Волшебное зеркало = И. А. Всеволожскій (RG's identification), and the "⁂" librettist of Эвника in the 1906-07 review, named in 1908-09 as гр. Стенбокъ-Ферморъ. So this composer is probably a Moscow amateur of rank. Nothing identifies him.
- **Not the same person as** the Г⁂ of Волшебное зеркало (a librettist, Petersburg, 1902-03 onward); the two are kept apart by role.
- **Where to look:** `balletproductions_1897-98_MSK_*` (Шалости сверчка); `review_1897-98_MSK_ballet_p019__b011`, `p019__b012`. Scan-checked 2026-10-21: the review prints «К. Ѳ. Вальца» (p. 391), as the lists do; «К. О.» was a transcription misread of Ѳ (the same on pp. 373, 375, 376 and 390 of that review); corrected 2026-10-21 with the corpus-wide Ѳ/О sweep (known_issues.md, same date). The composer mark is three asterisks, two over one (transcribed as «* *», the third star dropped).
- **Would resolve it:** Moscow press notices of 13-15 February 1898; the Bolshoi poster or a printed libretto; К. Ѳ. Вальцъ's memoirs («65 лет в театре»), since he wrote the scenario.

## 25. Эрлеръ, Алексѣй Александровичъ (SP BalletArtists) -- why is he missing from the 1907-08 list?
- **Status:** MERGE decided (RG, 2026-10-12; graduate 5f9001 + «Эрлеръ 2-й» 5cf33f; applied 2026-10-12, see person_merge_candidates_batch.md). Noted at RG's request because of the gap, not because the identity is in doubt.
- **What is uncertain:** he graduates in 1907 (Graduates 1906-07, съ 1 іюня 1907 г.) but is not in the 1907-08 company list; he first appears in 1908-09.
- **For one man:** same surname, first name and start date; printed «Эрлеръ 2-й, Алексѣй Александровичъ (съ 1 іюня 1907 г.)» 1908-09..1910-11; Александръ Эрлеръ becomes «1-й» the year he arrives.
- **For two men / against:** nothing positive; only the unexplained missing season. His classmates (Христіансонъ, Бочаровъ, Гончаровъ Леонидъ) are all in the 1907-08 list.
- **Where to look:** graduates_1906-07_p000; balletartists_1907-08_SP_p010 (scan-checked 2026-10-12: only «87. Эрлеръ, Александръ Александровичъ (съ 1 іюня 1903 г.)» is printed, no ordinal); balletartists_1908-09_SP_p008.
- **Would resolve it:** his service record (RGIA f. 497) or a 1907 order admitting, deferring or seconding him.

## 26. Тихомировъ, Василій (Moscow BalletArtists + school staff) -- why does the artists' list print Ивановичъ for seven seasons?
- **Status:** MERGE decided (RG, 2026-10-12: "he's a merge, just note the discrepancy"; graduate 75d4f2 + 58c4eb Ивановичъ + 6d97a1 / 690831 / 974a69 Дмитріевичъ; applied 2026-10-12, see person_merge_candidates_batch.md).
- **What is uncertain:** the Moscow artists' list prints «Василій Ивановичъ» 1893-94..1899-00 and «Василій Дмитріевичъ» from 1900-01, while the school staff list prints Дмитріевичъ from 1897-98. RG finds it odd that he would not have had the error fixed for so many years.
- **For one man:** start date 1 сентября 1893 in every artists' entry under both patronymics, matching the 1892-93 graduate; one artists' entry per season, never both; five of the seven roles named under Ивановичъ in 1899-00 (принцъ Дезире, Маріо, Маттео, the Привалъ кавалеріи role, Бернаръ де Вантадуръ) are named under Дмитріевичъ in 1900-01; Францъ (Коппелія) runs 1896-97..1910-11 across both. «Тихоміровъ 2-й, Алексѣй Дмитріевичъ (съ 1 сентября 1899 г.)» joins in 1899-00 on the row below him, the year before the patronymic changes (that they are brothers is an inference).
- **For two men / against:** nothing positive. For three seasons (1897-98..1899-00) one volume prints Ивановичъ in the artists' list and Дмитріевичъ in the school list.
- **Where to look:** balletartists_1893-94_MSK_p007 no. 66 and balletartists_1899-00_MSK_p008 no. 65 (Ивановичъ; scan-checked 2026-10-12, the latter at full zoom: «65. Тихоміровъ 1-й, Василій Ивановичъ (съ 1 сентября 1893 г.)»); balletartists_1900-01_MSK_p008 no. 67 and the theaterschoolstaff rows (Дмитріевичъ; from the extraction, not re-read). Role names are as extracted.
- **Outside source (Russian Wikipedia, «Тихомиров, Василий Дмитриевич», read 2026-10-12; its own sources not checked):** born 1876; Moscow school 1885-91, then the Petersburg school, graduating 1893; Bolshoi debut 4 Sept 1893; taught at the Moscow school from 1896. The page says «Имя Василий Дмитриевич Тихомиров было придумано в качестве сценического», gives his birth name as Михайлов, says early records have him as Василий Никитин and Василий Потапов, and that his father was "probably" Дмитрий Михайлов. If so, the patronymic was not settled in his early years, which would bear on the Ивановичъ printing. It names no brother, so the Алексѣй Дмитріевичъ inference above has no outside support.
- **RG, 2026-10-12:** still one person; the varying patronymics suggest an interesting story worth following up.
- **Would resolve it:** his service record (RGIA f. 497) or any 1890s document giving his patronymic.

## 27. Сергѣевъ, Николай (SP BalletArtists + school staff) -- Григорьевичъ, and «1-й, Николай Георгіевичъ» in 1909-11
- **Status:** MERGE decided (RG, 2026-10-12: merge with notes, provided there is no obvious second candidate -- there is none; graduate 5a9a14 + 154c0f Григорьевичъ + 53235d Георгіевичъ; applied 2026-10-12, see person_merge_candidates_batch.md).
- **What is uncertain:** the artists' list of 1909-10 and 1910-11 prints «Сергѣевъ 1-й, Николай Георгіевичъ (съ 1 іюня 1894 г.)» while the same volumes print the Режиссеръ as Николай Григорьевичъ.
- **For one man:** same start date as the 1893-94 graduate under both patronymics; the «1-й» row appears only once Аркадій Васильевичъ Сергѣевъ (съ 1 іюня 1908 г.) is «2-й»; no other Сергѣевъ Николай, and no other Сергѣевъ with a 1 June 1894 start, anywhere in the corpus (all lists and cities, query_log 2026-10-12); the 1893-94 Graduates list has one Сергѣевъ, Николай.
- **For two men / against:** the patronymic; no artists' row for him 1905-06..1908-09.
- **Where to look:** balletartists_1909-10_SP_p009 no. 61 (full zoom 2026-10-12: «Георгіе-вичъ»); balletartists_1910-11_SP_p009 no. 59 and the Григорьевичъ rows (extraction only, bar 1908-09 p000 at reduced size).
- **RG, 2026-10-12:** Георгіевичъ "really does seem like a spelling error, the names are so similar". Both Wikipedia articles on Николай Григорьевич Сергеев (the régisseur of the Stepanov notations; graduated 1894, régisseur 1903/04) give Григорьевич only.
- **Would resolve it:** his service record (RGIA f. 497).

## 28. Ивановъ, Иванъ (SP ballet, Помощникъ режиссера) -- whose is the 1906-07 row «Ивановъ 1-й, Иванъ Григорьевичъ (съ 1 іюня 1886 г.)»?
- **Status:** LEFT AS PRINTED, with Иванъ Григорьевичъ (d5f838) (RG, 2026-10-12: come back to it only if it proves important). The 1908-09 row «1-й, Иванъ Григорьевичъ (съ 1 іюня 1899 г.)» (3aa7d7) and the 1899 graduate (7a10e6) MERGE into Иванъ Николаевичъ (7dd0bc); applied 2026-10-12.
- **What is uncertain:** Иванъ Николаевичъ (graduate 1899) is assistant régisseur from 24 Feb 1904 (his 1904-05 artists' row says «Онъ же помощникъ режиссера балетной труппы съ 24 февраля 1904 г.») and holds the post in 1904-05, 1905-06, 1907-08, 1909-10, 1910-11. In 1906-07 the post is printed with Григорьевичъ's patronymic and his 1886 date, and Николаевичъ has no row at all.
- **For a mis-set Николаевичъ:** 1906-07 is the one early volume that prints company start dates for the assistant régisseurs (Мартьяновъ gets 1 іюня 1893 instead of 30 января 1904), so a lookup of «Ивановъ 1-й» could have pulled the older man's details; 1908-09 then has the wrong patronymic with the right date, 1909-10 both right.
- **For a real Григорьевичъ:** nothing printed on the row is Николаевичъ's; Григорьевичъ has no leaving note after 1903-04; other Ивановъ men drop out for one season and return without a note (Александръ Николаевичъ and Николай Константиновичъ absent 1904-05, Константинъ Константиновичъ absent 1905-06), so Николаевичъ may simply have been away in 1906-07 with the senior man covering.
- **Where to look:** balletartists_1906-07_SP_p000 (full zoom 2026-10-12); balletartists_1908-09_SP_p000 (full zoom); balletartists_1904-05_SP_p007 no. 26; balletartists_1903-04_SP_p006 no. 23.
- **Would resolve it:** either man's service record (RGIA f. 497); «Весь Петербургъ» 1906-07.

## 29. Девильеръ / Давильеръ, Екатерина Львовна (Moscow BalletArtists) -- one woman, two spellings and two start years in print
- **Status:** MERGED (RG, 2026-10-12: "merge, just note the issues"; c82bb1 Давильеръ -> 1272e3 Девильеръ; applied 2026-10-12, docs/eval/person_merge_devilier_2026-10-12.py).
- **What is uncertain:** which surname spelling is hers, and her start year. 1908-09 prints «24. Давильеръ, Екатерина Львовна (съ 1 августа 1898 г.)»; 1909-10 prints «23. Девильеръ, Екатерина Львовна (съ 1 августа 1908 г.)»; 1910-11 is extracted the same as 1909-10.
- **For one woman:** the only «Екатерина Львовна» in the whole corpus; the same slot in the list each year (between Грекова 2-я and Денисова); no other similar surname except the administrator Вильеръ-де-Лиль-Адамъ; consecutive seasons.
- **On the date:** 1 августа 1908 is an intake date (ten Moscow ballet entries in 1908-09 carry it) and hers is the only 1 августа 1898 in any Moscow ballet list; she is not in the lists before 1908-09. 1898 is very probably a misprint.
- **Against / not checked:** there is no Graduates page for 1907-08 in the data, so her class cannot be checked.
- **Where to look:** balletartists_1908-09_MSK_p001 no. 24 and balletartists_1909-10_MSK_p002 no. 23 (both full zoom 2026-10-12); balletartists_1910-11_MSK_p001 no. 24 (extraction only); review_1910-11_MSK_ballet_p001, «г-жи Ѳедорова 2-я и Девильеръ» in «Баядерка».
- **Would resolve it:** the Moscow school's 1908 graduation list or her service record.

## 30. Боронцовъ, Владиміръ (SP Graduates 1910-11) -- PARKED until the 1911-12 volume is scanned
- **Status:** OPEN, parked (RG, 2026-10-12). The candidate pair that raised him has lapsed: its other side (the Moscow 1910-11 row) was merged into Воронцовъ, Владиміръ Васильевичъ the same day, and the queue is now empty. THIS ENTRY is the reminder; nothing in entities.person_candidate will raise him again.
- **What is uncertain:** whether his surname is Боронцовъ or a misprint for Воронцовъ. The same page prints «Вольшакова, Лидія», so the initials В and Б may have been exchanged (genuine_print_typos.md).
- **What is settled:** he is NOT the Moscow dancer Воронцовъ, Владиміръ Васильевичъ (Moscow graduate 1891, artist 1891-98 and 1901-08, acting assistant regisseur 1908-11). He graduates from the Petersburg school in spring 1911, assigned to the Petersburg troupe from 1 іюня 1911.
- **Where to look:** graduates_1910-11_p000 (printed p. 153; full zoom 2026-10-12). When 1911-12 is onboarded: the Petersburg BalletArtists list, men, for a Воронцовъ or Боронцовъ «съ 1 іюня 1911 г.», and the women for Большакова or Вольшакова, Лидія.
- **Same family, done 2026-10-12:** the Moscow rows 1901-02 (Артисты no. 14, printed «Воронцовъ,» and nothing more -- full zoom) and 1910-11 (Артисты no. 8, no patronymic) are merged into Воронцовъ, Владиміръ Васильевичъ (docs/eval/person_merge_vorontsov_2026-10-12.py). His break is in print: 1898-99 «Оставилъ службу 1 ноября 1898 г.», absent 1899-00 and 1900-01, and from 1904-05 «(съ 1 сентября 1891 г. по 1 ноября 1898 г. и съ 1 сентября 1901 г.)» (both read on the scan at reduced size). Not checked: the 1902-03 and 1903-04 notes, extracted as «съ 1 сентября 1901 г. по 1 ноября 1898 г.».

## 31. Сергѣева, Наталія (SP Graduates 1908-09) -- is she the Moscow dancer Наталія Никифоровна? No transfer note
- **Status:** MERGED as a likely transfer (RG, 2026-10-12: confident merging likely city transfers without a notice, uncertainty to be noted; eb5f25 -> b6b70d; docs/eval/person_merge_bek_sergeeva_2026-10-12.py).
- **What is uncertain:** the Petersburg class of 1909 is assigned, all 16 of it, «на службу въ С.-Петербургскую балетную труппу съ 1 іюня 1909 г.» (graduates_1908-09_p000, printed p. 142, read on the scan). She is in no Petersburg list afterwards; a «Сергѣева, Наталія Никифоровна (съ 1 августа 1909 г.)» is in the Moscow lists of 1909-10 and 1910-11. Nothing prints a transfer.
- **For one woman:** same surname and first name, the next season, a start two months after graduation; the same class's Голейзовскій is known to have gone to the Bolshoi on 1 August 1909; the only other Сергѣева Наталья in the corpus is Наталья Дмитріевна of Moscow, in service since 1885.
- **For two women / against:** different city, different day, no note; Сергѣева is a common surname and 1 August is an ordinary Moscow intake date (ten Moscow entries carry 1 августа 1908).
- **Contrast:** Бекъ, Константинъ (class of 1892), merged the same day, HAS a note: «кромѣ ученика Бека, который зачисленъ въ Московскую балетную труппу» (graduates_1891-92_p001, scan). Not uncertain.
- **Would resolve it:** her service record, or the 1909 order moving Petersburg graduates to Moscow.

## 32. Аѳанасьева, Вѣра (Moscow BalletArtists) -- «Михайловна» to 1905-06, «Леонидовна» from 1906-07
- **Status:** MERGED (RG, 2026-10-15; a472cb «Леонидовна» and ae997f the 1895 graduate -> 7dff57; `docs/eval/person_merge_manual.py`). RG: "the patronymic shift is definitely unusual, but if there are no other candidates for her first/last name, and the dates line up, it's gotta be her."
- **What is uncertain:** the whole patronymic changes, not its spelling: «Вѣра Михайловна» in eleven Moscow lists 1895-96..1905-06, «Вѣра Леонидовна» in 1906-07 and 1907-08 (the latter «Оставила службу 16 августа 1908 г.»). Nothing in print explains it.
- **For one woman:** every entry, in both forms, prints «съ 1 сентября 1895 г.», the posting date of the Moscow class of spring 1895 («1) Аѳанасьева, Вѣра.», Report 1894-95 p. 375); she stays at the head of the list (nos. 1-4) throughout; the «Леонидовна» run begins the season after the last «Михайловна»; no other Аѳанасьева/Афанасьева/Афонасьева woman in any list and no other «Вѣра Леонидовна» in the corpus; Moscow in every year, so no transfer note is expected.
- **For two women / against:** only the patronymic. The 1906-07 Moscow list does rewrite some patronymics: Мосолова, Зинаида (Алексѣевна -> Александровна, merged) and Мосолова, Вѣра (Владиміровна -> Ильинишна from 1906-07, same start; still two records, not yet reviewed).
- **Where to look:** balletartists_1905-06_MSK_p000 no. 3, balletartists_1906-07_MSK_p000 no. 4, balletartists_1907-08_MSK_p001 no. 4 (all read zoomed on the full-resolution PDF images, 2026-10-15); graduates_1894-95_p002; surname printed Аѳ-/Аф-/Афо- by year. Query log 2026-10-15.
- **Would resolve it:** her service record (формулярный списокъ), or a marriage/name record.

## 33. Иманъ, Юрій / Юлій Ивановичъ (SP ProductionTeam, бутафоръ, Маріинскій) -- «Юрій» to 1895-96, «Юлій» from 1896-97
- **Status:** MERGED (RG, 2026-10-15; 689025 «Юрій» -> 455bef «Юлій»; `docs/eval/person_merge_manual.py`). The display name follows the majority form, «Юлій» (11 of 17 seasons); which name is right is not known.
- **What is uncertain:** the first name changes, not its spelling: «Иманъ, Юрій Ивановичъ (съ 1 сентября 1882 г.)» 1890-91..1895-96, «Иманъ, Юлій Ивановичъ (съ 1 сентября 1882 г.)» 1896-97..1906-07 (the last «Оставилъ службу 1 сентября 1907 г.»). Nothing in print explains it.
- **For one man:** every row has the same start, 1 September 1882, and the same heading (С.-Петербургъ / Отдѣлъ бутафорскій / Бутафоры / Маріинскій театръ); he is the only бутафоръ printed for the Маріинскій each year; «Юлій» begins the season after the last «Юрій»; no other Иманъ in the corpus; the names differ by one letter (р/л).
- **For two men / against:** Юрій and Юлій are different names, not spellings of one. The other Юлій Ивановичи (Дюфоръ, school staff 1889-1898/99; Федергансъ, flautist from 1897) do not fit.
- **Where to look:** productionteam_1895-96_p001 (printed p. 108) and productionteam_1896-97_p001 (p. 105), both read zoomed on the full-resolution PDF images, 2026-10-15; 1890-91 p. 112 and 1906-07 p. 64 at page size. Query log 2026-10-15.
- **Would resolve it:** his service record, or the Directorate's staff registers.

## 34. Межакова / Лежакова, Марія Александровна (Moscow) -- «Межакова» to 1904-05, «Лежакова» from 1905-06; and the school's French teacher of 1890-92
- **Status:** MERGED in two steps. (a) The wardrobe run (RG, 2026-10-15; 9eadf7 «Лежакова» -> 77e27a «Межакова»): confident. (b) The school French teacher (RG, 2026-10-15; ec0f78 -> 77e27a): **TENTATIVE**. RG: "merge it, but note that this is tenuous. I would want to find a little more information (maybe from RGIA files?) to make an actual claim that she had such a career change." Do not cite (b) as a finding: no printed source connects the two posts. The display name follows the majority form, «Межакова, Марья Александровна».
- **What is uncertain:** (a) the surname changes by one letter: «Межакова, Марья Александровна (съ 1 сентября 1892 г.)» 1900-01..1904-05, «Лежакова, Марія Александровна (съ 1 сентября 1892 г.)» 1905-06..1907-08, under «МОСКВА / Отдѣлъ гардеробный / Главный гардеробъ / Смотрительницы отдѣловъ / Отдѣлъ головныхъ уборовъ, обуви и бѣлья». (b) Whether «13. Межакова, Марія Александровна (съ 1 сентября 1890 г.). Французскій языкъ.», ballet department of the Moscow Theatre School, 1890-91 and 1891-92, is the same woman, i.e. whether a French teacher became a wardrobe supervisor in 1892.
- **For (a):** same post and start every year; «Лежакова» begins the season after the last «Межакова»; no other woman of either surname in the corpus; no name beginning Л- on the 1905-06 page to copy from; she enters the post in 1900-01 directly under the previous holder Бойкова, Вѣра Эдуардовна («† 26 марта 1899 г.»). A one-letter change in a rare surname fits RG's reading of these lists as hand copies of the RGIA files (2026-10-15).
- **For (b):** same full name, rare surname, same city. She leaves the school after 1891-92 (no leaving note), and in 1892-93 a new French teacher appears, «3. Бѣлова, Екатерина Васильевна (съ 1 сентября 1892 г.)» -- the same day as the wardrobe start. Printed start dates are per post, not per person (53 of 62 people in two or more lists have a different start in each, e.g. Горскій ballet 1889 / school 1896), so 1890 vs 1892 is no conflict. The 1892-1900 gap is the list's coverage: the 1900-01 Moscow production list first prints several staff with older starts (Павловъ 1888, Домашевъ 1890, Апиханова 1890, Межакова 1892); in 1899-00 her department lists Бойкова only (p. 128). No other Межакова or near spelling anywhere; no Марія Александровна in a Moscow list 1892-1900 who could be her.
- **Against (b):** no printed note connects the posts; a change of career from teacher to wardrobe; eight unlisted years bridged only by inference. An earlier automatic pass REJECTED Лежакова / ec0f78 (person_merge_log a1506152), on the 1890-vs-1892 start difference alone.
- **Where to look:** productionteam_1904-05_p004 (p. 70) and productionteam_1905-06_p004 (p. 66), zoomed; 1900-01 p. 129, 1907-08 p. 63, 1899-00 p. 128, theaterschoolstaff_1890-91_p004 (p. 265), 1891-92 p. 265, 1892-93 p. 376 at page size (full-resolution PDF images, 2026-10-15). Query log 2026-10-15.
- **Would resolve it (RGIA f. 497):** her personnel дело / формулярный списокъ, which would list every post held from 1890; or the Moscow Office's or the Moscow Theatre School's staff orders of 1892 (her leaving the school, Бѣлова's appointment, a wardrobe appointment from 1 September 1892). If the record shows two different women, split ec0f78 back out (`person_resplit_*` pattern, with a split_manual log row).

## 35. Дюжикова, Римма / Раиса Павловна (SP BalletArtists, class of 1896) -- «Раиса» in the lists 1895-96..1898-99, «Римма» before and after
- **Status:** MERGED (RG, 2026-10-15; a4f311 graduate «Римма» and 52a7f8 «Раиса Павловна» -> 0ff007 «Римма Павловна»; `docs/eval/person_merge_manual.py`). The display name is computed by majority vote, so it reads «Дюжикова, Раиса Павловна» (4 of 7 rows) although «Римма» is the form on the graduation page and in her last two seasons; there is no per-person display-name override yet.
- **What is uncertain:** the first name changes, not its spelling: «2) Дюжикова, Римма.» (Report 1895-96 p. 459); «Дюжикова, Раиса Павловна (съ 1 мая 1896 г.)» in the Petersburg lists 1895-96..1898-99; «Дюжикова, Римма Павловна (съ 1 мая 1896 г.)» 1899-00 and 1900-01, the last «Оставила службу 1 сентября 1901 г.». Nothing in print explains it. Which name is right is not known, though «Раиса» sits inside a «Римма» run.
- **For one woman:** all three records start 1 May 1896, the posting date of the class of spring 1896 (all ten of whom are in the 1899-00 list); no other Дюжикова and no other Римма in the corpus; the other Раисы (Гурьева, school staff; Мацкевичъ, class of 1905) do not fit; Раиса and Римма begin alike and are the same length, RG's "similar names" type of copying slip (2026-10-15).
- **For two women / against:** Раиса and Римма are different names.
- **Where to look:** balletartists_1895-96_SP_p002 (p. 62), balletartists_1899-00_SP_p001 (p. 72), balletartists_1900-01_SP_p001, all read zoomed on the full-resolution PDF images, 2026-10-15; 1896-97 p. 58, 1897-98 p. 59, 1898-99 p. 76 and graduates_1895-96_p001 (p. 459) at page size. Query log 2026-10-15.
- **Would resolve it:** her service record or the Theatre School's register.

## 36. Мосолова, Вѣра (Moscow / SP BalletArtists, class of 1893) -- «Владиміровна» to 1905-06 and in 1907-08, «Ильинишна» 1906-07 and 1908-09..1910-11
- **Status:** MERGED (RG, 2026-10-15; 11d2b0 «Мосолова 1-я, Вѣра Ильинишна» -> 1773bf «Мосолова, Вѣра Владиміровна»; `docs/eval/person_merge_manual.py`). Display name by majority vote: «Мосолова, Вѣра Владиміровна».
- **What is uncertain:** the patronymic changes, not its spelling. «Мосолова, Вѣра Владиміровна» 1893-94..1905-06 (Moscow, then Petersburg, then Moscow); «Мосолова 1-я, Вѣра Ильинишна (съ 1 сентября 1893 г.)» 1906-07 no. 56; «Мосолова 1-я, Вѣра Владими-ровна» again 1907-08 no. 57; «Ильинишна» 1908-09 no. 51, 1909-10 no. 46, 1910-11 no. 48. Nothing in print explains it, and the later form holds for three volumes.
- **For one woman:** one career chain printed in full -- Moscow school graduate 1893 (graduates_1892-93_p003); Moscow troupe 1893-96, «Съ 1 сентября 1896 г. переведена въ С.-Петербургскую балетную труппу» (1895-96); Petersburg 1896-97..1901-02, «Съ 1 декабря 1901 г. командирована къ Московскимъ театрамъ» (SP 1901-02 no. 64); «1 декабря 1902 г. переведена къ Московскимъ театрамъ» (SP 1902-03); Moscow from then. Start year 1893 in every row (day 1 or 5 сентября, the «5» only in Moscow lists 1902-03..1905-06, not at the switch). The 1907-08 «Владиміровна» sits inside the «Ильинишна» run. Roles continue across the switch (подруга принцессы, Небъ-Тау[с]е/Небъ-Тауи, Флорина, Аврора, повелительница дріадъ, 1905-06..1908-09). Only one Вѣра Мосолова per season (the «1-я» separates her from Зинаида «2-я», start 1906). No other Вѣра Ильинишна in the corpus. Possible copy source: «Ильина, Вѣра Константиновна» in the same Moscow list every year (1906-07 no. 42). The same page changes Зинаида Мосолова's «Алексѣевна» (1905-06, read on the scan) to «Александровна» (1906-07), and the 1906-07 Moscow list rewrites other patronymics (#32 Аѳанасьева).
- **For two women / against:** Владиміровна and Ильинишна are different names; «Ильинишна» persists 1908-09..1910-11.
- **Where to look:** balletartists_1905-06_MSK_p003 no. 59, 1906-07_MSK_p003 no. 56, 1907-08_MSK_p003 no. 57, 1908-09_MSK_p002 no. 51, SP 1896-97_p003 no. 73, SP 1901-02_p002 no. 64, MSK 1901-02_p002 no. 62: all read zoomed on the full-resolution PDF images, 2026-10-15 (1906-07 is a low-resolution embed, 1999 px, read at 3x); 1909-10 no. 46 and 1910-11 no. 48 at page size. The 1907-08 row was mis-extracted (ordinal in first_name) and fixed 2026-10-15 (`docs/eval/raw_fix_mosolova_1907-08_2026-10-15.py`). Query log 2026-10-15.
- **Would resolve it:** her service record (RGIA f. 497) or the Moscow Theatre School register.

## 37. Поливановъ, Василій (Moscow BalletArtists) -- «Ивановичъ» in 1903-04 and 1905-06 only; and his start year, 1868 or 1886
- **Status:** MERGED (RG, 2026-10-15; 8cf4ec «Василій Ивановичъ» -> 1072bf «Василій Егоровичъ»; `docs/eval/person_merge_manual.py`). The start-year question is OPEN; nothing changed for it.
- **What is uncertain:** (1) the patronymic: «Егоровичъ» in 17 volumes 1890-91..1908-09, «Ивановичъ» in 1903-04 (no. 52) and 1905-06 (no. 52), with «Егоровичъ» again in 1904-05 between. (2) the start: «23 декабря 1868 г.» in every volume 1890-91..1906-07; 1907-08 prints only «съ 1 сентября 1889 г.»; 1908-09 prints «съ 23 декабря 1886 г. по 1 апрѣля 1889 г. и съ 1 сентября 1889 г.» -- 1886, a transposition of 1868 (or the reverse), plus a break April-September 1889 that no earlier volume shows. (The 2026-08-21 query-log note read the 1907-08 date as the whole conflict; the 1908-09 two-period entry was not looked at then.)
- **For one man:** the entry directly above his every year 1902-03..1906-07 is «Перешивкинъ, Михаилъ Ивановичъ», and in both «Ивановичъ» years the two are nos. 51-52, an easy same-page carry-over (RG's same-page slip type, 2026-10-15); the variant alternates Е-И-Е-И-Е rather than switching; same start «23 декабря 1868» in the «Ивановичъ» years; same character roles across the switch (Лоренцо in Донъ-Кихотъ, Вольфгангъ in Лебединое озеро, Каталабютъ in Спящая красавица, Толорагва in Баядерка, Мишо, Коппеноль / офицеръ городской стражи in Эсмеральда; 1902-03..1908-09); no other Поливановъ in any list (19 rows, all Moscow ballet) and no other Василій Ивановичъ in the Moscow ballet 1902-03..1906-07; no departure or return printed around 1903-06.
- **For two men / against:** Егоровичъ and Ивановичъ are different names, and two non-adjacent volumes repeat the same variant. For the start year: 1868 is printed 16 times but may be copied forward each year; 1908-09 is the only entry that gives a full service history, which favours 1886 + the 1889 break, but it could also carry the transposition.
- **Where to look:** balletartists_1903-04_MSK_p007 (1760 px embed, 2x), 1904-05_MSK_p007 (1.6x), 1905-06_MSK_p007 (1:1), 1906-07_MSK_p007 (3x), 1907-08_MSK_p007 (1:1), 1908-09_MSK_p006 no. 45 (2x), all zoomed on the full-resolution PDF images, 2026-10-15; 1902-03_MSK_p007 at page size. Query log 2026-10-15.
- **Would resolve it:** his service record (RGIA f. 497) -- it would give both the patronymic and whether service began in 1868 or 1886.

## 38. Адольфи, Іоганъ-Фридрихъ / Фердинандъ (Moscow Musicians, violins) -- both printed as leaving on 1 January 1897; which brother is the one Адольфи listed 1897-98..1905-06?
- **Status:** OPEN, left AS PRINTED (RG, 2026-10-19; 7f0dd5 Іоганъ-Фридрихъ, 489836 Фердинандъ; no merge, no reassignment). In `research.person_tenure_note` (RG, 2026-10-19) with reading "open (which brother remained is unresolved, #38)": Іоганъ-Фридрихъ 1890-91..1899-00; Фердинандъ 1890-91..1896-97 and 1900-01..1905-06. Both 1897 leaving notes are recorded as UNCONFIRMED: the person (or one of them) is still listed afterwards. Needs RGIA.
- **What is uncertain:** three brothers, all «съ 19 сентября 1882 г.»: 1890-91..1893-94 «Адольфи 1-й, Іоганъ-Фридрихъ», «2-й, Карлъ-Самуилъ», «3-й, Фердинандъ»; 1894-95..1896-97 two (Іоганъ-Фридрихъ 1-й, Фердинандъ 2-й). In 1896-97 BOTH entries print «Оставилъ службу 1 января 1897 г.». Afterwards a single Адольфи, no ordinal, «Первая скрипка», same 1882 start, no return or re-engagement note: «Іоганъ-Фридрихъ» 1897-98..1899-00, «Фердинандъ» 1900-01..1905-06 («Вильгельмовичъ» from 1901-02).
- **Readings:** (1) one brother left in 1897 and the note was set twice -- then the survivor is one man printed under the wrong first name for part of his run (3 seasons as Іоганъ-Фридрихъ, or 6 as Фердинандъ); (2) neither left on that date (or both returned), and the 1900 handover went unrecorded; (3) both left and one came back with his original start kept. The print cannot choose; the data follows the print.
- **Where to look:** musicians_1896-97_MSK_p000 (p. 100, zoomed), 1897-98 p. 101, 1899-00 p. 119, 1900-01 p. 120 (full-resolution PDF images, 2026-10-19). Query log 2026-10-19; docs/eval/person_audit_2026-10-19/M9_scan_checks.csv.
- **Would resolve it (RGIA f. 497):** either brother's personnel дело / формулярный списокъ, or the Moscow Office's orchestra papers for January 1897 and autumn 1900.

## 39. Printed leavings that the later lists contradict -- Потанинъ, Тарновскій, Ѳедорова 1-я, Ѳедорова 2-я Софія, Егорова 1-я
- **Status:** DECIDED for the research layer, CORROBORATION WANTED (RG, 2026-10-19). Each prints «Оставилъ/Оставила службу ...» (scan-confirmed, zoomed) on a date when the colleagues with the same date really disappear, yet is listed afterwards with the same start. The research layer reads their service as continuing to the last listing; Егорова 1-я as two periods (1890-91..1897-98; 1899-00..1900-01), "but it is possible she never left". Raw keeps every printed note. Table `research.person_tenure_note`, source `pipeline/research_corrections/person_tenure_discrepancies.csv` (one row each, with the full discrepancy).
- **Corroboration so far (season reviews):** Софія Ѳедорова is named five times in the 1910-11 Moscow ballet reviews (no review volume for 1909-10). Егорова 1-я is in two 1899-00 cast lists; a 1901-02 review lists «Егорова 1-я» though the company lists end in 1900-01 (her, or the other Егорова under a different ordinal); there is no review volume for 1898-99, her missing season. Nothing for Потанинъ, Тарновскій, Ѳедорова 1-я.
- **Odd details:** Софія's start is reprinted «съ 1 сентября 1900 г.» (1899 before) after the note; Тарновскій's case would be explained by playing «на поспектакльной платѣ» (as Геншъ, Рашкевичъ), but nothing of the kind is printed.
- **Where to look:** query log 2026-10-19 ("M9 groups 1 + 2 scan-read", "discuss group 2"); docs/eval/person_audit_2026-10-19/.
- **Would resolve it:** RGIA f. 497 personnel дела; staff orders for the departure dates (1 Nov 1890, 1 May 1898, 1 June 1905, 1 June 1908, 15 Aug 1909); for Егорова, any 1898-99 programme or review naming her.
- **Also in the table (RG, 2026-10-19):** M9 group 3 (Геншъ, Рашкевичъ per-performance; Дмитріева 1-я, Свѣтинская continuing; Броневскій-Боянусъ, Гущинъ, Степановъ, Ширяевъ open one-extra-listing; Потаповъ date conflict 1909/1910) and group 4 (Баклановъ continuing; Ѳедорова 2-я, Лидія two periods with a 1901/1902 leaving-date conflict, possibly never left). 19 rows in all.
- **Added 2026-10-19 (RG):** Адамовъ, Михаилъ (1906; earlier ruled an unconfirmed printed leaving) -- continuing service 1902-03..1910-11 (Moscow). The Адольфи brothers (#38) -- see that entry.

## 40. Каффи, Иванъ / Дмитрій Іосифовичъ (SP ProductionTeam, костюмеръ, men's costumes of the ballet and French troupes) -- «Иванъ» to 1902-03, «Дмитрій» from 1903-04
- **Status:** KEPT APART, OPEN (RG, 2026-10-19: "keep apart but note"; 2c3118 «Иванъ», 1adf00 «Дмитрій"). RG may revisit.
- **What is uncertain:** «Каффи, Иванъ Іосифовичъ (съ 1 сентября 1883 г.). Мужскіе костюмы балетной и французской труппъ» 1890-91..1902-03 (13 seasons); «Каффи, Дмитрій Іосифовичъ», same start, same post, 1903-04 and 1904-05, «Оставилъ службу 1 апрѣля 1905 г.» (his own; p. 67).
- **For one man:** same post, patronymic and start; «Дмитрій» begins the season after the last «Иванъ»; no other Каффи in the corpus; nothing printed says Иванъ left -- the 1902-03 «Оставилъ службу 1 августа 1903 г.» on his row was copied by the extraction from no. 2 Пипаръ and removed 2026-10-19 (`docs/eval/raw_fix_kaffi_misattributed_2026-10-19.py`). Fits RG's similar-name scribal-slip pattern (cf. #33 Иманъ Юрій/Юлій, merged).
- **For two men / against:** Иванъ and Дмитрій are different names; a brother or son taking over the post is possible, though a start date normally belongs to the person's own service.
- **Where to look:** productionteam_1902-03_p001 (p. 120) and productionteam_1903-04_p001 (p. 119), zoomed; 1904-05 p. 67. Query log 2026-10-19.
- **Would resolve it:** RGIA f. 497 personnel дело(а) for Каффи; the 1903 wardrobe staff papers.

## 41. Пуни, a pupil (SP Season Reviews 1903-04..1905-06) -- who is the «в-ца Пуни» after Леонтина Пуни joined the company?

- **Status:** OPEN (found 2026-10-21 during the Пуни link check). Her 7 review mentions are left UNLINKED (`docs/eval/review_mention_links.csv`).
- **What is printed:** Petersburg ballet reviews list «в-цы … Пуни» (pupils of the Theatre School) in 1903-04 (pp. 119, 121), 1904-05 (p. 121, «Народъ—в-цы Барановичъ 1-я, Пуни, Декомбъ») and 1905-06 (pp. 136, 137 ×3).
- **Why she is not Леонтина:** Леонтина Пуни is in the Graduates list of 1902-03 and on the Petersburg BalletArtists roster from 1903-04, where the same reviews call her «г-жа Пуни» in the artists' lists. A «в-ца» in 1903-06 is therefore a second girl, perhaps a younger sister (a granddaughter of Cesare, like Леонтина?).
- **Not in any list:** no other Пуни appears in raw.person_entry (Graduates, BalletArtists, TheaterSchoolStaff) in any season.
- **Would resolve it:** the Graduates list of the year she left the school (1906-07 or later; check the 1906-07..1910-11 lists for a Пуни under another first name); the school's pupil lists, if any survive (RGIA).

## 42. Богдановъ, А. А. (obituary 1907-08) and «А. Н. Богдановъ» (Moscow ballet list 1890-91) -- one ballet master or two?

- **Status:** LINKED as one man (RG, 2026-10-22). The jubilee/obituary catalogue entry `e7b357d69f` points to the production-list person e92ee694..., «Богдановъ, А. Н.» (`docs/jubilees_obituaries/jubilees_obituaries_person_links.csv`). There is no roster record.
- **What is uncertain:** the second initial. The obituary (1907-08, p. 294) prints «А. Богдановъ.» as its heading and «А. А. Богдановъ» and «А. А. былъ переведенъ въ Москву» in the text. The 1890-91 Moscow ballet list (p. 38, no. 8, «Хрустальный башмачекъ») prints «соч. К. В. и А. Н. Богданова». Both were zoomed on the full-resolution scans, checked by Claude.
- **For one man:** the obituary's Богдановъ was moved to Moscow on 12 Sept 1882 as acting chief ballet master, régisseur and dance teacher. A Moscow ballet credited to a Богдановъ in 1890-91 fits him. No other Богдановъ appears on any roster or production list.
- **For two men / against:** the initials differ in print (А. А. vs А. Н.), and this is the only production-list credit.
- **Where to look:** `docs/jubilees_obituaries/` entry `e7b357d69f` (`1907-08_Obituary_Bogdanov.pdf`); `balletproductions_1890-91_MSK_p000__e008` (`pdf/Spiski_BalletProductions/ForUpload_1890-91_Spisok_BalletProductionsMoscow.pdf`).
- **Would resolve it:** the playbill or libretto of «Хрустальный башмачекъ» (Moscow, Bolshoi); his RGIA personnel file; a ballet-history reference on the Moscow ballet masters of the 1880s.

## 43. Легатъ «Н. С.» (Season Review 1906-07 SP f. 152) -- Николай alone, or the brothers Николай and Сергѣй, as author of «Котъ въ сапогахъ»?

- **Status:** DEFERRED (RG, 2026-10-26: "i'm honestly not sure. let's leave this one for later."). review_credit row 2182 left as it is (role ballet_by, no person).
- **What is uncertain:** f. 152 prints «26-го декабря состоялось повтореніе балета Н. С. Легата «Котъ въ сапогахъ»». No Легатъ has the initials Н. С.: Николай Густавовичъ is Н. Г., Сергѣй Густавовичъ is С. Г.
- **For Николай alone:** the première notice two pages earlier (f. 150, 10 December 1906) prints «Постановка и танцы балетмейстера Н. Г. Легатъ»; the singular «Легата»; the 1906-07 roster credits Николай with «маркизъ Карабасъ» in the ballet.
- **For both brothers:** the brothers staged together elsewhere in the same years («поставленный братьями Н. и С. Легатами», «Фея куколъ»); «Н. С.» could be a run-together «Н. и С.».
- **Where to look:** review_1906-07_SP_ballet_p005 (f. 152), review_1906-07_SP_ballet_p003 (f. 150); Repertoire 1906-12-10 and 1906-12-26, Маріинскій; docs/eval/review_credit_ballet_by_worksheet_2026-10-26.csv row 2182. Checked by Claude (finding aid).
- **Would resolve it:** the playbill or programme of 10/26 December 1906; a contemporary press notice; the Legats' memoirs.

## 44. Тихоміровъ, Владиміръ Михайловичъ (SP BalletArtists, class of 1892) -- not listed in 1897-98, back «съ 1 сентября 1898 г.» as «2-й»
- **Status:** ONE MAN, TWO PERIODS -- PENDING further information (RG, 2026-10-30). One record (5fd9cb). `research.person_tenure_note`: 1892-93..1896-97; 1898-99..1907-08, "return after one season, no note printed".
- **What is uncertain:** whether the «Владиміръ Михайловичъ» listed from 1898-99 is the 1892 graduate returning, or a different man. «Тихомировъ 1-й, Владиміръ Михайловичъ (съ 1 іюня 1892 г.)» 1892-93..1896-97 (1895-96 «Тимомировъ», p. 68); absent 1897-98; «Тихоміровъ 2-й, Владиміръ Михайловичъ (съ 1 сентября 1898 г.)» 1898-99..1907-08, his brother Сергѣй (1892) now «1-й». No leaving or return note.
- **For one man:** same name and patronymic, brother of the same Сергѣй; the new start is the opening of 1898-99, as returns are dated elsewhere (Теличкина, Штейнсъ); Сергѣй takes «1-й» on the longer unbroken service; 1904-05 reprints 1 іюня 1892, as Штейнсъ's entries revert to his first hire; reviews name him before and after.
- **For two men / against:** nothing printed says he left or returned; no Владиміръ Тихомировъ among the graduates of 1898.
- **Where to look:** balletartists_1896-97_SP_p007 (p. 64), 1897-98_SP_p008, 1898-99_SP_p008 (p. 83), 1904-05_SP_p009 (p. 25); query log 2026-10-30.
- **Would resolve it:** his RGIA personnel дело (Ф. 497 Оп. 18, service-record extracts «Т», Д. 219, not yet ordered); 1897-98 programmes; an 1898 re-engagement order.

## 45. Шредеръ, Карлъ (SP Musicians, percussion) -- «Карлъ Августовичъ (съ 1 декабря 1894 г.)» to 1906-07, «Карлъ Ѳедоровичъ (съ 1 сентября 1902 г.)» from 1907-08
- **Status:** ONE MAN -- PENDING further information (RG, 2026-10-30). One record (cd67fa); nothing in the data changed.
- **What is uncertain:** whether the «Карлъ Ѳедоровичъ» of 1907-08..1910-11 is the same percussionist. Mikhailovsky Theatre orchestra 1894-95..1905-06, «Карлъ» (no patronymic) to 1902-03, «Карлъ Августовичъ» from 1903-04; start «1 декабря 1894» (1894-96, 1903-06) or «1 декабря 1884» (1896-97..1902-03). 1906-07, opera and ballet orchestra: «122. Шредеръ, Карлъ Августовичъ (съ 1 декабря 1894 г.). Ударные инструменты. Переведенъ изъ Михайловскаго театра съ 1 сентября 1906 г.». From 1907-08, same orchestra: «117. Шредеръ, Карлъ Ѳедоровичъ (съ 1 сентября 1902 г.). Ударные инструменты.»
- **For one man:** same name, surname and instrument; an unbroken run, the Августовичъ entries ending the year the Ѳедоровичъ ones begin; transferred into the very orchestra where Ѳедоровичъ appears; no other Карлъ Шредеръ in any list 1902-07. A copying slip from the file (another man's patronymic and date) is the likeliest reading (lists copied by hand from RGIA files).
- **For two men / against:** a different patronymic and a new start date that matches nothing earlier; of the Mikhailovsky players who moved over, he is the only one whose start date or patronymic changes (the others differ in spelling only).
- **Where to look:** musicians_1905-06_SP_p006, musicians_1906-07_SP_p003 (p. 32), musicians_1907-08_SP_p003 (p. 32, zoomed); no review mentions, no obituary; query log 2026-10-30.
- **Would resolve it:** his RGIA personnel дело (Ф. 497 Оп. 18, service-record extracts «Ш», not yet ordered); the staff lists on the request log (Д. 516/517/522).

## 46. Логиновъ, Сергѣй Андреевичъ (Musicians, trumpet) -- St Petersburg 1904-05..1905-06 «съ 1 сентября 1894 г.», Moscow 1905-06..1910-11 «съ 1 сентября 1904 г.»
- **Status:** ONE MAN, TRANSFERRED -- a reasonable assumption, PENDING further information (RG, 2026-10-30). One record (4240d1). `research.person_tenure_note`: two rows (SP 1904-05..1905-06, Moscow 1905-06..1910-11). Raw entries left as printed.
- **What is uncertain:** (1) the St Petersburg start date «1894»: he is in no St Petersburg list 1890-91..1903-04, so it is read as a one-digit slip for 1904, the year he first appears and the year Moscow prints; (2) the transfer: 1905-06 lists him in both cities («Труба» in SP, «Вторая труба» in Moscow) and neither prints a transfer note, so 1905-06 is read as the year he moved.
- **For this reading:** same full name and instrument; the SP entries stop the year after the Moscow ones start; Moscow's date (1 Sept 1904) matches his first SP listing; no other Логиновъ among the musicians (the only other Логин- is Логинова, Прасковья Игнатьевна, ProductionTeam 1908-11).
- **Against / not ruled out:** that he really served from 1894 somewhere outside these lists (another theatre's orchestra, or a list that omitted him); that the two cities' trumpeters are two men of the same name.
- **Where to look:** musicians_1903-04_SP_p002 (p. 84), musicians_1904-05_SP_p002 (p. 32), musicians_1905-06_SP_p002 (p. 29), musicians_1905-06_MSK_p002 (p. 58), all zoomed; no review mentions; query log 2026-10-30.
- **Would resolve it:** his RGIA personnel дело (service-record extracts «Л», not yet ordered); a 1905 transfer order; the 1904 St Petersburg orchestra papers.

## 47. Цыбинъ, Николай Михайловичъ / Владиміръ Николаевичъ (Moscow Musicians, flute; SP from 1907-08) -- the name changes in 1900-01 to that of the man printed above him
- **Status:** MERGED (RG, 2026-10-30; survivor 58db32, absorbed 25b54e). Which name is right is OPEN. Every entry left as printed.
- **What is uncertain:** his real first name and patronymic. «Цыбинъ, Николай Михайловичъ (съ 1 апрѣля 1897 г.). Флейта.» 1896-97 (no. 105, p. 102), 1897-98 (no. 102), 1898-99 (no. 105, p. 124), 1899-00 (no. 101, p. 122, zoomed); «Цыбинъ, Владиміръ Николаевичъ (съ 1 апрѣля 1897 г.). Флейта.» from 1900-01 (no. 100, p. 122, zoomed) to 1907-08 in Moscow, and in SP 1908-09..1910-11 (SP 1907-08 «Владимиръ», no patronymic).
- **For one man:** one Цыбинъ in every list, always a flautist, always «съ 1 апрѣля 1897 г.»; the rest of the Moscow flute section is unchanged between 1899-00 and 1900-01 (nobody left, nobody new); the new name is word for word that of «Ходаровскій, Владиміръ Николаевичъ (съ 1 октября 1898 г.). Вальдгорнъ», printed directly above him in 1898-99, 1899-00 and 1900-01 (nos. 104/100/99, zoomed). Read as a copying slip from the line above (lists copied by hand from RGIA files), repeated in every later list. RG 2026-10-30: "a really good example of how by-hand transcription can create these type of human-made errors".
- **Which name:** «Николай Михайловичъ» is the earlier form and matches no neighbour (1896-97 and 1897-98 predate Ходаровскій), so it may be the true one; «Владиміръ Николаевичъ» is printed eleven seasons and in both cities, so it may also be a deliberate correction that happens to match the neighbour. Not decided.
- **Move to SP (RG 2026-10-30, reasonable assumption pending further information):** Moscow 1896-97..1907-08, SP from 1907-08 «съ 1 сентября 1907 г.»; 1907-08 lists him in both cities, no transfer note in either (`research.person_tenure_note`, two rows).
- **Where to look:** musicians_1896-97_MSK_p002, 1898-99_MSK_p002, 1899-00_MSK_p003, 1900-01_MSK_p003; no review mentions; query log 2026-10-30.
- **Would resolve it:** his RGIA personnel дело (service-record extracts «Ц», not yet ordered); a Moscow orchestra pay list of 1897-1900; the 1907 SP engagement papers.

## 48. Ромашковъ, Павелъ / Петръ Ѳедоровичъ (Moscow orchestra, drums) -- one drummer whose first name the print varies?
- **Status:** MERGED (RG 2026-11-02, "Merge, note uncertainty"; survivor 2081a1f5, absorbed bdf426e9)
- **What is uncertain:** the print gives «Петръ» in 1902-03, 1903-04 and 1905-06 and «Павелъ» in every other season 1893-94..1910-11.
- **For one man:** one entry per season, never two; drums; «съ 1 октября 1893 г.» every season; list nos. 79-84 in sequence.
- **For two men / against:** three separate seasons print «Петръ»; the ordinal also flips (2-й / 1-й).
- **Where to look:** musicians_1902-03_MSK_p002__e024, musicians_1903-04_MSK_p002__e021, musicians_1905-06_MSK_p003__e013.
- **Would resolve it:** the Moscow orchestra personnel file (RGIA f. 497).

## 49. «Гельцеръ», Petersburg guest 1909-10 and 1910-11 -- Екатерина Васильевна?
- **Status:** MERGED (RG 2026-11-02, "merge but note uncertainty"; survivor 50a66f3e, absorbed faf53810, 677ad398)
- **What is uncertain:** the guest heading «Танцовала/и на Петербургской сценѣ Императорскаго театра» prints the surname only.
- **For:** Китри (1909-10) and Никія (1910-11) are ballerina roles; Екатерина Васильевна was the Moscow ballerina in those seasons; the other Гельцеры (Василій † 1908, Анатолій, painter) cannot be meant; the Русский балет encyclopedia (secondary) has her dancing in SP-era repertoire.
- **Against:** no first name in the guest entry.
- **Would resolve it:** the SP repertoire/review for the dates of those performances.

## 50. «Балашова», Petersburg guest 1910-11 -- Александра Михайловна?
- **Status:** MERGED (RG 2026-11-02, "Merge, note uncertainty"; survivor 3c411109, absorbed 70082472)
- **What is uncertain:** surname only, under the same guest heading.
- **For:** Лиза («Тщетная предосторожность») x2; the only Балашова in any list is Александра Михайловна, Moscow company 1905-11 (no. 5-6).
- **Would resolve it:** the SP repertoire/review entries for those two performances.

## 51. «Кузнецовъ 2-й», Moscow ballet 1910-11 -- Кузнецовъ, Николай (Moscow school, class of 1909-10)?
- **Status:** MERGED (RG 2026-11-02, "Merge, note uncertainty"; survivor 9c1b8df2, absorbed 964eb728)
- **What is uncertain:** the print (1910-11 p. 131 no. 30) gives «Кузнецовъ 2-й.» with no name or date.
- **For:** of the four boys graduating from the Moscow school in 1909-10 (Грековъ, Кузнецовъ Николай, Смольцовъ, Язвинскій), the other three join «съ 1 августа 1910 г.» by name; the senior Владиміръ Николаевичъ is printed «1-й» the same season.
- **Against:** identification by elimination only.
- **Would resolve it:** the 1911-12 volume, or the school's placement record.

## 52. Шиманъ (production-list composer) -- Шиманъ, Михаилъ Викторовичъ?
- **Status:** OPEN, ON HOLD (RG 2026-11-02, after first saying "Merge, note uncertainty"); creator 67307816 stays a creator_person with proposed roster match 6dbf9fdb (see also #21).
- **What is uncertain:** whether the composer of added music in «Хрустальный башмачекъ» (Moscow 1889 revival; lists 1890-97 «Г. Шимана») is the orchestra violinist (Moscow, from 1882, † 7 Dec 1900); and whether the 1900-01 «Волшебный башмачекъ» 4th-act credit «Щимана» is him or «А. Симонъ» (1900-01 review prints «Мюльдорфера и А. Симона»).
- **For:** surname, city, orchestra milieu; «Г.» is the honorific (also «Г. Оге», «Г. Мюльендорфера»); credits stop around his death. Русский балет encyclopedia (1997): 1889 revival «с добавлением музыки Шимана» (no first name).
- **Would resolve it:** the 1889 score or poster; RGIA.

## 53. Каффи, Иванъ / Дмитрій Іосифовичъ (SP costumer) -- one man or two?
- **Status:** OPEN, ON HOLD (RG 2026-11-02; first "Keep separate", then held on revisit). Records 2c311877 (Иванъ 1890-1903) and 1adf0084 (Дмитрій 1903-05) stay separate.
- **For one man:** same patronymic, start «съ 1 сентября 1883 г.», same workshop and duty (men's costumes, ballet and French troupes), no gap; the 1902-03 «Оставилъ службу 1 августа 1903 г.» on that page is printed under Пипаръ, not Каффи.
- **For two men:** the change to «Дмитрій» is printed two years running (1903-04 p.119, 1904-05) and a 1903-04 Moscow review gives «Д. Каффи»; a successor would not normally inherit the 1883 start date, but could have.
- **Would resolve it:** the wardrobe personnel files (RGIA f. 497).

## 54. Егорова, Марія Николаевна / Любовь Александровна (SP ballet) -- who is the 1899-00 and 1900-01 «Марія Николаевна 2-я»?
- **Status:** OPEN (RG 2026-11-02 moved only 1903-04..1909-10 to Любовь; these two seasons left as printed, on Марія's record).
- **Decided part:** Марія Николаевна (съ 7 іюня 1882) prints «Оставила службу 7 іюня 1902 г.» (1901-02). The 1903-04 and 1905-08 «Марія Николаевна» (Марія's start) and the 1908-10 «Марія Николаевна (съ 1 іюня 1898)» are Любовь: one Егорова a season, roles unbroken (Мирта, Клемансъ, нереиды, Голубая георгина, Цикалія, Гамзатти). Moved by docs/eval/person_resplit_egorova_2026-11-02.py + merge of d45195ed; display pinned «Егорова, Любовь Александровна».
- **For Любовь in 1899-01:** Любовь is not printed by name in 1899-00 or 1900-01 (list numbers continuous); the «Марія Николаевна 2-я» entries credit Монна—5, Маргарита—9 (1899-00) and Илька, Клемансъ, Флеръ-де-Фаринъ (1900-01) -- Любовь's parts in 1901-02 -- and the reviews give exactly those parts to the soloist «Егорова 2-я» (Монна, Маргарита 1899-00; Илька, Флеръ-де-Фаринъ 1900-01), while «Егорова 1-я» is only in corps lists.
- **For Марія:** the printed name and start date are hers; she is still listed (as 1-я) in 1901-02 with her leaving date. If the 2-я entry is Любовь, the corps «Егорова 1-я» of 1899-01 is Марія Николаевна, but the roster prints that seat as Марія Андреевна (съ 4 января 1878) -- see #39 (Егорова 1-я's 1898 leaving and 1899 return).
- **Would resolve it:** 1899-01 programmes, or the personnel дела of the three Егоровы (RGIA f. 497).

## 55. Афанасьевъ, Н. Н. / Николай Николаевичъ (Moscow Контора, Врачебная часть) -- one doctor; which start year?
- **Status:** MERGED, UNCERTAINTY NOTED (RG 2026-11-02, merge batch no. 16; 5789b206 -> 74d2fbeb).
- **For one man:** same surname and initials, same section (Врачи ассистенты 1900-01, Дежурные врачи 1901-08, no. 1 from 1902-03), consecutive, same day and month of start (8 іюля); no other Афанасьевъ in Administrators.
- **Uncertain:** the start is printed «съ 8 іюля 1901 г.» (1900-01, 1901-02) and «съ 8 іюля 1891 г.» (1902-03..1907-08); rank колл. сов. -> ст. сов. by 1902-03. One of the years is a slip; not decided.
- **Would resolve it:** the Moscow Контора personnel file, or a medical directory (Россійскій медицинскій списокъ) for Н. Н. Афанасьевъ.

## Related, decided (not uncertain), for reference

Муромская, Марія Николаевна + «Лидія Николаевна» (SP BalletArtists, 1907-08 only, no. 63, same date 1 іюня 1906; the only Муромская in any list): MERGED 2026-10-30 (RG); one-season first-name variant, possibly from Нестеровская 1-я, Лидія two lines below or Свирская, Лидія Николаевна. Трефилова, Вѣра Ивановна + «Вѣра Александровна» (SP BalletArtists, 1901-02 only, no. 109, same date and place, the one season without «Ивановна») and Сигуля, Александръ Макаровичъ + «Макарычъ» (Moscow BalletArtists, 1908-09 only, no. 48, same date): MERGED 2026-10-30 (RG), one-season patronymic variants, scan-read. Грибенъ, Августъ Ѳедоровичъ vs Ѳедоръ Ѳедоровичъ (SP percussionists; SPLIT 2026-10-15, the 1890-93 ballet-orchestra cross-references «Грибенъ (см. оперный оркестръ)» assigned to Ѳедоръ, the only Грибенъ in the opera orchestra then; scans 1890-91 pp. 75/78/80); Ивановъ Иванъ Ивановичъ (Moscow trombonist vs Maly Theatre assistant machinist: SPLIT, because the musician "left service" in 1898 while the machinist continues to 1901-02); Никитинъ Алексѣй Никитичъ, Морозовъ Сергѣй, Тарасовъ Николай Григорьевичъ, Лебедевъ 1dd355 (SPLIT); Петипа, Чекетти, Ширяевъ Александръ, Голяховскій Петръ (MERGED; print variants of the patronymic/surname noted in `genuine_print_typos.md`). The 94 unmerged duplicate pairs from the 2026-10-05 sweep are a separate pending batch: `docs/eval/homonym_sweep_2026-10-05/duplicate_person_pairs.md`.

## 56. Легатъ, Антонина Савельевна / Чумакова 2-я, Антонина Савеліевна (SP ballet) -- one woman under her maiden and married name?
- **Status:** OPEN (found by Claude 2026-11-04 while drawing the Legat-women slide; not linked; Легатъ 803d8943, Чумакова 2-я adc86981)
- **What is uncertain:** «Легатъ, Антонина Савельевна» first appears in 1909-10 (p. 92 no. 43) dated «(съ 25 апрѣля 1906 г.)», yet no Легатъ Антонина is listed 1906-07 to 1908-09.
- **For one woman:** same first name and patronymic; 1908-09 has «Чумакова 2-я, Антонина Савеліевна», and Чумакова disappears as Легатъ appears.
- **Against:** the 1908-09 Чумакова 2-я is dated «(съ 1 іюня 1908 г.)», not 25 April 1906.
- **Where to look:** balletartists_1908-09 Чумакова 2-я entry; balletartists_1909-10_SP_p002__e013, balletartists_1910-11_SP_p002__e016; 1906-07 and 1907-08 lists for an Антонина Савельевна under any surname (none found in raw).
- **Would resolve it:** a marriage record, or a later list or obituary giving her maiden name.

## Template

```
## N. <Family name, first name> (<list>) -- <the question in one line>
- **Status:** MERGED / SPLIT / OPEN (who decided, when; person-id prefixes)
- **What is uncertain:**
- **For one man:**
- **For two men / against:**
- **Where to look:** entry ids, page ids, scan notes
- **Would resolve it:** the kind of outside source
```

## «Горина» (Petersburg ballet reviews 1900-01, 1903-04) — separate from Дорина, pending (RG 2026-11-04)

The SP ballet reviews print «Горина» three times in corps lists (1900-01 f. 188 «…Костина, Го-|рина, Мишева…»; 1903-04 f. 112
«…Радина 2-я, Горина, Костина…»; f. 113 «…Игнатьева, Горина, Вино-…»). No «Горина» in any staff list. The nearest person is
Дорина, Антонина Тимоѳеевна (SP BalletArtists 1890-91 – 1904-05), whom the same 1903-04 review prints correctly on ff. 117-119,
never in a passage with «Горина». RG: "keep separate pending further information" — unlinked; neither merged with Дорина nor made a
person. Evidence sheet: docs/eval/scan_audit/R5_groupB_Gorina_Dorina_evidence.png (read by Claude). Aside noticed there: Дорина's
printed start reads «съ 1 іюня 1890 г.» in 1900-01 (p. 73) and «съ 1 іюня 1900 г.» in 1903-04 (p. 69) — for the person audit.

## «Брантъ» (Moscow ballet review 1905-06, f. 225) — cornet-à-pistons solo, unlinked (RG 2026-11-04)

«На карнетъ-а-пистонъ г. Брантъ.» Two Брандтъ in the 1905-06 Moscow orchestra (p. 57): Владиміръ Адольфовичъ, «Валторнъ» (from
1903), and Карлъ-Вильгельмъ, «Труба» (from 1890). The cornet is trumpet-family, which favours Карлъ-Вильгельмъ, but the list names
two «Корнетъ» players (Адамовъ, Михаилъ; Решке, Богумилъ), and listed instruments don't bound soloists (1901-02 cornet solo by
Табаковъ, listed as Вальдгорнъ in 1905-06). RG: "Keep unlinked". Evidence: docs/eval/scan_audit/R5_groupC_Brant_Brandt_evidence.png
(read by Claude). Would resolve it: a programme or press notice naming the soloist's first name.

## «бенефисъ М. Петипа», 15 Dec 1855 (Petersburg review 1900-01, p.187) — Marius or Марія Сергѣевна? Unlinked (RG 2026-11-07)

- «[Маркитантка] въ Петербургѣ … былъ данъ, на сценѣ Большого театра, въ первый разъ, 15 декабря 1855 года, въ бенефисъ М. Петипа.
  Поставленъ онъ былъ балетмейстеромъ Перро.» In 1855 two Petipas carried «М.»: Marius (then a dancer) and his wife Марія Сергѣевна
  Суровщикова-Петипа; other reviews print «М. С. Петипа» for her benefits (1859, 1860, 1865). No honorific here. Historical (pre-Yearbook);
  left unlinked, low priority (RG: Yearbook-period people first). Mention 12826, review_1900-01_SP_ballet_p033.

## «Чекетти» (RGIA Д. 159 p. 111, Feb. 1895 register of the 4th issue) — Генрихъ or Жозефина? Open (RG 2026-11-24)

«Чекетти /кв. № 126/», a subscriber to books 1 and 2 of the 4th issue, with no initial, first name or troupe. The Roster
prints two SP ballet artists of that name every season 1890-91–1899-00: Генрихъ Цезаревичъ (also «Вторые балетмейстеры»,
and from 1893-94 a school teacher as «Энрико») and Жозефина Валентиновна (query in docs/query_log.md, 2026-11-24). Close read
(checked by Claude): docs/rgia/close_reads/159_p111.md. RG: leave open, to look at later. Would resolve it: another
subscriber register or receipt-book stub (кв. № 126) giving an initial, or a deduction order naming the troupe member.

## «г-жей Павловой» as Китри, Moscow 14 Feb 1913 (1912-13 Moscow review, p. 110) — Анна Матвѣевна or Евгенія Ивановна? Unlinked (RG 2026-12-09)

«Февраля 14-го «Донъ-Кихотъ» съ участіемъ артистки Императорскихъ Театровъ г-жей Павловой, которая выступила въ роли Китри»
(scan-read by Claude). The matcher had linked Павловъ, Евгеній, a man; RG: "Unlink, two women". For Павлова 2-я, Анна Матвѣевна
(SP; Китри in the BalletArtists lists 1905-06..1909-10): the reviewer gives her employer, as for the 28 Apr SP guest «С. В.
Федоровой 2», and does so for no Moscow member in this review. For Павлова, Евгенія Ивановна (Moscow troupe 1901-02..1911-12; Китри 1906-07):
«съ участіемъ» is used for Moscow members too (Гельцеръ, 1906-07), the phrase says «Императорскихъ Театровъ» without
«Петербургскихъ», and the Repertoire (p. 39, 4010 р. 55 к.) prints no guest note. Mention: review_1912-13_MSK_ballet_p003__b006,
«Павловой» occurrence 0 (ruling in docs/eval/review_mention_links.csv; its candidate list still carries all 9 Павлов*). Would
resolve it: the 1912-13 BalletArtists lists (Supplement not scanned; who was still in service, Китри in Moscow), a Moscow press
notice of a Petersburg guest on 14 Feb 1913. Issue #165.

## «барономъ К. А. Клодтомъ» (Moscow ballet review 1901-02, f. 308) — Н. А. Клодтъ or another Клодтъ? RESOLVED: Н. А., a printer's slip (RG 2026-12-22, final)

«…декораціи 2-го дѣйствія 6-й картины и 4-го дѣйствія 9-й картины (островъ русалокъ и на днѣ моря-океана) написаны К. А.
Коровинымъ совмѣстно съ барономъ К. А. Клодтомъ» (scan-read by Claude; «Конекъ-Горбунокъ», Горскій's staging of 25 Nov 1901).
Every other Moscow review printing with initials gives «Н. А.» (1905-06 f. 216 x4, 1906-07 f. 234 x2; one «А. Н.» reversal,
linked); the same paragraph's first mention, «барономъ Клодтомъ», has no initials and is linked to «Клодтъ, Н. А.». «К. А.» may
repeat Коровинъ's initials from the same line, but on the page alone another Клодтъ cannot be excluded, so this printing stays
unlinked (RG: "Yes, as proposed"). Would resolve it: the Moscow productions' records (who painted the island and sea-bed scenes),
or another printing of this staging's credits. No credit row exists yet: the credit reader does not capture this sentence.

**Ruling, RG 2026-12-22 (same day):** "since there is no other candidate, i think this is a printer's slip, accidentally repeating
the other person's initials." Linked to «Клодтъ, Н. А.»; the printed «К. А.» stays verbatim in the text.

**Reopened, RG 2026-12-22 (later the same day):** the Wikidata run found «Клодт, Константин Александрович» (Q15068810,
1868-1928, painter and sculptor; Николай's brother, same father). Wikidata calls him sculptor/painter, not theatre decorator,
and nothing yet shows him working for the Moscow theatres, so the slip is still possible -- but another plausible person now
exists. RG: "Unlink it, mark uncertain." Would resolve it: evidence of К. А. Клодтъ painting for the Imperial Moscow stage
(the 1901 «Конекъ-Горбунокъ» sets), e.g. a biography or the Moscow office records.

**Uninitialled printings stay on Н. А., RG 2026-12-22:** all 12 «барона Клодта» / «Клодтомъ» credits without initials
(«Донъ-Кихотъ» 1900-01 MSK ×2, 1901-02 SP ×2, 1906-07 MSK ×2; «Конекъ-Горбунокъ» 1901-02 MSK; «Дочь Фараона» 1905-06 MSK ×3;
«Раймонда» 1908-09 MSK; «Спящая красавица» 1913-14 SP) are linked to «Клодтъ, Н. А.». RG: "Keep them on Н. А." Secondary
evidence (ru.wikipedia, checked by Claude): Н. А. was a theatre designer from 1901, and two of the 12 are named in his article:
«Конёк-Горбунок» 1901 at the Bolshoi with Коровинъ, and «Спящая красавица» 1914 with Коровинъ, Овчинниковъ and Петровъ.
К. А. is described there as a sculptor, and no stage work is recorded for him. That makes the «К. А.» slip more likely, but
this printing stays unlinked until RG rules on it again.

**Relinked, RG 2026-12-22 (final that day):** "Yes, relink to Н. А." «К. А.» is read as a printer's slip repeating
Коровинъ's initials from the same line. ru.wiki names this very production («Конёк-Горбунок», Bolshoi 1901, with Коровинъ)
as Н. А.'s, and К. А. is described as a sculptor with no stage work on record. Revisable if a primary source shows К. А.
painting for the Moscow stage.

**Correction, 2026-12-22 (Claude):** of the 12 credits on «Клодтъ, Н. А.», 7 print no initials, 4 print «Н. А.» (1905-06 MSK f. 216 ×2; 1906-07 MSK f. 234 ×2), and 1 prints «бар. А. Н. Клодта» (1905-06 MSK f. 216, scene 9, «Площадь города Пи-Рамессу»). That one is linked to Н. А. with the initials apparently reversed: to be scan-checked and put to RG. RG's "Keep them on Н. А." was given on the statement that all 12 had no initials.

**Ruled, RG 2026-12-22: "Yes, keep on Н. А."** The «бар. А. Н. Клодта» printing (1905-06 MSK f. 216, scene 9) is read as reversed initials, a typesetting slip: the same list names «бар. Н. А. Клодтъ» four times above it (zoomed scan by Claude: А. Н., letters clear). It stays linked to Клодтъ, Н. А.; no data change. Recount (query log): the 13 credits on Н. А. print no initials 6, «Н. А.» 5, «К. А.» 1 (1901-02 MSK, relinked), «А. Н.» 1; the Correction above miscounted. Lead: the list's first Клодтъ printing (block p007__b004 char 23, carried from the column before) has a mention link but no credit row.

## «г-жи Пироне» (1905-06) / «г. Пироне» (1906-07), Moscow ballet reviews — one footwear maker or two? HELD, no record yet (RG 2026-12-22)

1905-06 MSK f. 217 «Дочь Фараона»: «обувь—г-жи Пироне»; 1906-07 MSK f. 235 «Донъ-Кихотъ»: «обувь г. Пироне» (both zoomed on
the scans by Claude; both honorifics clear). Same craft, city and kind of credit line (Коровинъ's new costumes for Горскій's
revivals; the same Аниханова / Васильевъ / Аѳанасьевъ beside them both times). Could be one person with a typesetter's slip,
a couple or family running one workshop, or a shop credited loosely. RG first said "Two people", then, on the opera lead: "could it even be a husband and wife team? It's probably one
person, but we need more evidence." No record created until then. Third printing, scan-checked by Claude 2026-12-22: 1902-03 Moscow OPERA review f. 209 «Морякъ-Скиталецъ» (19 Nov 1902):
«Костюмы: женскіе—г-жи Анихановой, мужскіе—г. Неменскаго; обувь—г-жи М. Пироне.» So «г-жа» twice, once with an initial;
the 1906-07 «г.» is the odd one out. Would resolve
it: a Moscow directory («Вся Москва») listing for a Пироне shoemaker's workshop, or the theatre office's accounts.

**Web search, 2026-12-22 (Claude):** two searches («Пироне» with обувь / Большой театр / Москва 1900) found nothing on a
Moscow shoemaker or workshop of that name. The remaining route is the «Вся Москва» directories (image scans, alphabetical
resident and trade sections, about 1905-1907), not yet searched.


## «парики — г. Афанасьева» (Moscow ballet review 1905-06, f. 217) — П. И. Аѳанасьевъ, the SP wig maker, or a Moscow Афанасьевъ? Unlinked (RG 2026-12-22)

1905-06 MSK f. 217, «Дочь Фараона» (revival 27 Nov 1905): «обувь — г-жи Пироне, парики — г. Афанасье-ва», printed with «Ф»
(zoomed on the scan by Claude). «г.» marks a man, so the earlier link to the dancer Вѣра Афанасьева was wrong and is removed.
Credit added, unlinked.

For П. И. Аѳанасьевъ: he is the only wig maker of that name in any staff list, either city (SP, Russian drama troupe,
Михайловскій then Александринскій, «съ 1 мая 1890 г.», listed 1890-91..1905-06); the 1906-07 Moscow «Донъ-Кихотъ» review
prints «парики— г. Аѳанасьева» again; and SP wigs reached Moscow reviews before: «парики—г. Педдеръ» (1904-05 MSK), whose only
staff-list Педдеръ is Г. И., the SP ballet wig maker. RG: "it's probably the SP wigmaker's work, because it would be easy to
ship wigs to Moscow. But we can't prove it."

Against a link: on 27 Nov 1905 he was still in SP service (his 1905-06 entry: «Оставилъ службу 1 августа 1906 г.»); the Moscow
lists carry no wig department for 1901-02..1907-08, so a Moscow wig maker of that name cannot be excluded (Moscow wig makers
listed: 1900-01 Бьенвеню; 1908-09 Шанцевъ, Карнѣевъ, Каминская, Конторщиковъ, Логинова, Карнѣева, Сорокинъ).

Would resolve it: a Moscow wig-department list for 1901-08 (RGIA Fond 497 or the Moscow office), or an account for the 1905
revival naming the wig maker.

**1906-07, same ruling (RG 2026-12-22, "Unlink both, like 1905-06"):** 1906-07 MSK f. 235, «Донъ-Кихотъ» revival of 19 Nov 1906:
«обувь г. Пироне, парики— г. Аѳанасьева» (with «Ѳ»; scan-checked by Claude). The credit had been linked to П. И. Аѳанасьевъ and
the mention to the Moscow office doctor Н. Н. Афанасьевъ; both now unlinked. A little stronger for П. И. than 1905-06, since he
had left SP service on 1 Aug 1906, before this revival; the same Moscow wig-list gap still leaves a Moscow Афанасьевъ open.

## «г. Герберомъ» (Moscow ballet review 1894-95, f. 319, «Катарина») — А. Ю. Герберъ or another Герберъ? Unlinked (RG 2026-12-24)

«варіаціи г-жъ Калмыковой, Грачевской 1-й и Гельцеръ — поставлены г. Хлюстинымъ; музыка этихъ варіацій сочинена
г. Герберомъ» (scan-checked by Claude). New variations for the current dancers; no initial printed. The credit had been linked
to «Герберъ, Ю.» (Юлий Густавович Гербер, 1831–1883, composer of «Папоротникъ», printed «Ю. Гербера» in 1892-93), who was dead
by then; now unlinked (RG: "Leave unlinked. Whenever there is uncertainty, I'd like to follow up carefully, especially for
composers").

For А. Ю.: Александръ Юліевичъ Герберъ was Moscow «Репетиторъ балета» 1890-91..1899-00 (then acting 2nd ballet капельмейстеръ
to 1905-06), and the reviews credit «музыка А. Гербера» for dance numbers in 1896-97 and 1897-98.
Against certainty: the print gives no initial; another composer of the name is not excluded by the Yearbooks alone.

Would resolve it: a «Катарина» 1894 Moscow score or poster naming the variations' composer; Moscow office (RGIA Fond 497) payment
for the music.

## «П. П. Золотаренко» (Moscow ballet reviews 1892-93 f. 333, 1893-94 f. 372) — Петръ Петровичъ or Павелъ Петровичъ? Unlinked (RG 2026-12-24)

1892-93 «Кольцо любви»: «Музыка къ этой пьесѣ частью сочинена П. П. Золотаренко»; 1893-94 «Конекъ-горбунокъ»: «Польскій
танецъ» and «Лезгинка», «(музыка соч. П. П. Золотаренко)» (scan-checked by Claude). No ordinal or title in any review.

For Петръ Петровичъ (07ab6bd9): «Капельмейстеръ» of the Moscow ballet orchestra 1890-91..1892-93, «Второй капельмейстеръ
балета» 1893-94 (съ 6 марта 1873) — writing dances for his own theatre fits the post. First kept linked to him (RG "Yes, keep
Петръ"), then unlinked the same day under RG's principle for composers ("Whenever there is uncertainty, I'd like to follow
up carefully"; "Yes, unlink them").
Against certainty: Павелъ Петровичъ 2-й (3f67a737), Moscow violinist 1890-91..1912-13, has the same initials.

Would resolve it: a «Кольцо любви» (1892) or 1893 «Конекъ-горбунокъ» score/poster; Moscow office payment for the music;
a music dictionary entry for either brother.
The name mention in the same sentence (linked to А. Ю. by general rule G1 of 2026-11-07) is unlinked too (RG 2026-12-24, "Yes, unlink it").

## «муз. Лядова» (SP ballet reviews 1902-03 f. 158, 1904-05 f. 112, 1906-07 f. 148; Moscow 1903-04 f. 202) — А. К. Лядовъ? Unlinked (RG 2026-12-24)

«Бебе (муз. Лядова)» in «Фея куколъ» (three seasons) and «Танецъ маріонетокъ (муз. Лядова)» in a 1903-04 Moscow
divertissement; no initial in any (scan-checked by Claude). The four credits had been linked to «Лядовъ, К.» (Константинъ,
conductor, d. 1871), the productions lists' arranger of «Сатанилла» (1896-97 «инструментованной К. Лядовымъ», initial printed;
that credit stays linked). Now unlinked (RG "Yes, unlink the four").

For А. К. Лядовъ (Анатолій Константиновичъ, the son): composing short character pieces in these years. Against certainty: the
Yearbooks never name him with an initial here, and the database has no record for him (only a bare «Лядовъ», 1912-13 productions
list). Would resolve it: the «Фея куколъ» (1903) score or programme listing the interpolated numbers; the 1912-13 productions
list entry, read on the scan, for an initial.

## «муз. соч. Конюса» (Moscow ballet review 1903-04, f. 192, «Золотая рыбка» divertissement) — Г. Э. Конюсъ? Unlinked (RG 2026-12-24, was linked 2026-12-09)

«9) японскій танецъ (муз. соч. Конюса)—гг. Бекъ, Орловъ…» (no initial). RG ruled Г. Э. Конюсъ on 2026-12-09 ("Yes, record the
ruling"): composer of «Даита» (Moscow productions lists 1895-96..1897-98, «музыка Г. Э. Конюса»; on a Japanese tale; danced by
this company 1896-98); Юлій Эдуардовичъ appears only as a Moscow viola player 1906-07..1909-10. That the dance reuses «Даита» is
an inference. Unlinked 2026-12-24 (RG: "My sense is to unlink. BUT we will revisit each of these potential composers one by one
later. I want to be conservative here."). Would resolve it: the 1903 «Золотая рыбка» programme or score of the divertissement.

**Revisit (RG 2026-12-24):** the uncertain composers above (Герберъ 1894-95, Золотаренко, Лядовъ «Фея куколъ», Конюсъ) are to
be revisited one by one later, with outside sources; until then they stay unlinked.

## «г-жа Нелидова» as Низія in 1897 (SP ballet review 1900-01, f. 156, «Царь Кандавлъ») — Лидія Ричардовна? Unlinked (RG 2026-12-24)

«Въ 1897 г. ее исполняла г-жа Нелидова» (scan-checked by Claude), in a covered-season succession of Низіи (Бріанца 1891,
Горшенкова and Поллини 1893, linked). For Лидія Ричардовна: the only woman of the name in the database (rosters
1890-91..1897-98); the Repertoire has one «Царь Кандавлъ» in 1896-97, on 9 February 1897.
Against certainty: the BalletArtists lists give her no Низія credit, and no tallies at all for 1896-97 or 1897-98.

Would resolve it: the 1896-97 SP list read on the scan for a Низія credit; a poster for 9 February 1897.
