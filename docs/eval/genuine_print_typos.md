# Genuine print typos and typesetting quirks

A running collection of confirmed errors and oddities in the *original*
1890–1908 yearbook printing itself — not extraction or OCR errors. Every
entry here was scan-verified directly against the source page image
before being added; per this project's verbatim-preservation rule
(`CLAUDE.md`), none of these are "corrected" anywhere in the dataset —
they're transcribed exactly as printed, dropped letters, wrong words,
worn type and all.

Kept here purely because they're a nice trace of the actual human hands
that set this type by hand under deadline, well over a century ago —
and, per the "material constraints" section below, of the physical
production process itself (running out of page, a fold swallowing a
figure) rather than just individual keystrokes. Add to it as new ones
turn up — no format requirements, just: what's printed, what it "should"
say, where, and why it's confirmed genuine rather than an extraction
slip.

## Dropped or added letters

- **`repertoire_1903-04_p010`, "4 Ворникъ."** — should be "Вторникъ"
  (Tuesday); the compositor dropped the т. Printed identically across
  all three theater columns on the row, so it's not a one-column slip —
  the whole row shares one printed date label.
- **`repertoire_1899-00_p037`, "9 Четвергъ."** — appears out of sequence
  between "3 Среда" and "5 Пятница"; the scan confirms the page really
  does print it there, misnumbered, not a transcription reordering.
- **`repertoire_1890-91_pair008` (p. 9, 24 Октября 1890, Малый):
  "Севильскій обольстатель, др."** — should be "обольститель"; а set
  for и. Confirmed at full resolution on RG's 2026-09-28 photograph of
  the previously-missing pp. 8-9 (issue #97) — the letter is clearly an
  а, not a worn и. The same play is printed correctly as "Севильскій
  обольститель" on two later 1890-91 pages (`pair010`, `pair014`), so it
  is one slip on this page, not the volume's spelling of the title.
- **`repertoire_1892-93_pair004` (20 Sept 1892, Маріинскій): «Паяда и рыбакъ, бал.»** — should be «Наяда»; П set for Н.
  Read on the scan by Claude (2026-10-28, 1892-93 reconciliation, while checking the SP ballet review, which prints
  «Наяда и рыбакъ» for the same night). Stored verbatim.

## Wrong word / misheard-by-the-typesetter substitutions

- **`review_1901-02_SP_ballet_p027` (folio 193): "Пребраженская"** for
  "Преображенская" — the compositor dropped the о. What makes this one
  worth having is that **the same page prints the name both ways**:
  "О. Преображенская" correctly at full width near the top, then
  "О. Пребражен-ская" four lines down in the narrow column running beside
  the photograph. Same page, same dancer, same setting session.

  Caught in the pilot triage (2026-09-25): of three extraction passes, two
  transcribed the column instance as printed and one silently normalised it
  to the standard spelling. Scan-verified at 4x; RG confirmed. Kept verbatim
  in both places, per the verbatim rule.

  This is the same phenomenon as the surname variants in the Season Reviews
  gold set — Карлсонъ/Карльсонъ, Пршебылецкая/Пржебылецкая,
  Цалисонсъ/Цалисонъ, all within a page or two of each other — which is
  why the standing rule is never to assume spelling consistency and to
  verify every instance on its own.

- **German operetta program, `repertoire_1904-05` range: "Husarenlieber"**
  for "Husarenliebe" — an extra letter, print-original.
- **"Das aite Heim"** for "Das alte Heim" — a worn/broken "l" glyph in
  the actual printing block, confirmed by zoom; reads as "aite" on the
  page itself.
- **`repertoire_1900-01_p030`: "Denice"** for "Denise" — a genuine period
  spelling variant in the print, not a misread.
- **`repertoire_1900-01_p025`, "30 Вторникъ." Малый: "Шутники, вартина."**
  for "картина" (tableau) — а В/К swap, found 2026-09-28 while checking
  the genre-candidate review queue (known_issues.md issue #99). Zoomed
  directly on the cell: reads cleanly "вартина," no smudging or damage,
  matching the raw extraction exactly — a genuine period typesetting
  slip, not an OCR/extraction misread.

## Receipts-figure typos (rubles marker "р." misprinted)

A recurring class: the compositor printed the *kopecks* marker's letter
("к.", or a lookalike) where the *rubles* marker "р." belongs, sometimes
twice in the same figure. All confirmed by direct scan comparison —
these are why `quality_checks.py`'s `receipts_parse_failed` flag will
never go to zero, by design:

- `repertoire_1901-02_p026`: "1495 д. 25 к."
- `repertoire_1901-02_p011`: "263 д. 64 к."
- `repertoire_1902-03_p019`: "876 к. 18 к."
- `repertoire_1904-05_p009`: "736 к. 49 к." (kopeck marker re-read on the scan 2026-09-29; earlier transcribed "н.", but the print has к.)
- `repertoire_1905-06_p017`, `_p018`, `_p043`: same pattern
- `repertoire_1906-07_p021`: "1041 и. 53 к."
- `repertoire_1906-07_p023`: "701 г. 06 к."
- `repertoire_1906-07_p035`: "433 к. 45 к."
- `repertoire_1907-08_p000`: "1055 к. 04 к."
- `repertoire_1907-08_p024`: "1107 к. 62 к."
- `repertoire_1909-10_p050`, 21 Среда., Малый театръ: "1425 к. 60 к."
  (zoom-confirmed 2026-09-30 against `repertoire_1909-10_p050.png`,
  same corpus-wide pattern — rubles marker printed as "к." instead of
  "р."; `receipts_text` kept verbatim)
- `repertoire_1901-02` range: "7166 р. 87 г." (kopecks marker garbled
  this time, rubles marker fine)
- **Named 2026-09-29 (scan-checked, issue #109):** `1905-06_p017` 4 Воскрес. Новый утро "323 к. 37 к.";
  `1905-06_p018` 8 Четвергъ Александринскій "1667 г. 46 к." (г., not к.); `1905-06_p043` 16 Воскрес. Новый утро "79 к. 02 к.".
  Kopecks marker misprinted: "292 р. 04 р.", "297 р. 87 р.", "478 р. 86 р.", "912 р. 02 г." (1901-02);
  "1483 р. 49 р.", "1939 р. 33 г.", "270 р. 25 г.", "1413 р. 58 р.", "703 р. 99 р." (1902-03); "856 р. 11 р." (1903-04);
  "720 р. 97 р.", "586 р. 82 л." (1905-06); "190 р. 98 р." (1906-07); "1497 р. 75 р." (1907-08).
  Punctuation: "276 р, 98 к.", "1062 р. 71 к;", "800 р, 06 к." (1899-00); "1155 р, 72½ к.", "994 р- 75 к." (1900-01);
  "1958 р, 57 к." (1901-02); "1421 р, 46 к.", "1556 р- 42 к." (1902-03); "557 р: 75 к:", "1132 р, 91 к." (1904-05);
  "552 р, 74 к.", "403 р, 01 к." (1905-06). Other: "19 22 р. 34 к." (space printed, 1902-03 p018);
  "13.472 р. 22 к." (thousands separator, 1906-07 p027); ".575 р. 40 к." (1907-08 p017, meaning unclear);
  "1553 р," (1895-96 pair008, no kopecks printed).
- **`repertoire_1892-93_pair012`, 8 Вторн., Михайловскій: "1225 q. 27
  к."** — a different case from the rest of this list. The others above
  are the compositor reaching for the *kopecks* marker glyph on the
  rubles side; this one is a Latin "q", which doesn't visually resemble
  "р." at all in this typeface. Confirmed directly against the scan
  (RG, 2026-09-25) that the glyph genuinely is a "q" — read as the
  rubles marker from context (its position in the figure, matching
  every other session's "<rubles> р. <kopecks> к." shape corpus-wide),
  not from any visual similarity. `receipts_text` stays exactly as
  printed, and (RG's call) so does the rest of this section's
  treatment: left unparsed at the raw/analysis layer, same as every
  other entry here (`receipts_rubles`/`receipts_kopecks` empty, joins
  `receipts_parse_failed`) rather than special-cased into
  `_RUBLES_MARKER_RE`. A corrected numeric value for cases like this
  belongs in the `research` layer (derived via SQL only, never baked
  into raw-tier parsing) — not yet built; when it is, this is the case
  that motivated it.

## Misprinted day numbers (weekday word right, digit wrong)

The compositor's eye clearly tracked the weekday correctly but slipped on
the day number — confirmed because the printed sequence becomes
internally consistent again the moment you assume the digit is off by
one:

- **`repertoire_1904-05_p014`**: "28 Понед." printed directly after
  "28 Воскрес." with no "29" anywhere — should be "29 Понед."
- **`repertoire_1905-06_p027`**: "23 Вторн." printed directly after
  "23 Понед." with no "24" — should be "24 Вторн."
- **`repertoire_1905-06_p036`**: "16 Среда." printed before "16 Четв."
  with no "15" — should be "15 Среда."
- **`repertoire_1907-08_p036`**: header prints "9" where the table
  itself (cross-checked against the neighboring page) actually starts
  at day 6.
- **`repertoire_1904-05_p011`**: "23 Пятница." printed directly after
  "4 Четв." with no "5" anywhere — should be "5 Пятница."
- **`repertoire_1898-99_p017`**: "28 Среда." printed directly after
  "15 Вторн.", skipping days 16–27 entirely, as an isolated inserted
  row — the whole gap and its weekday label are exactly as printed.
- **`repertoire_1905-06_p027`/`p028`, a two-page cascade**: `p027`'s
  "23 Вторн." (see above) is really day 24; the compositor's day-count
  then stayed one behind truth for the rest of that page AND rolled
  onto the next page — `p028`'s whole 25 Янв.–3 Февр. run (10 rows,
  all 3 theaters) prints weekday words that are internally consistent
  with each other but one day ahead of the true Julian calendar
  throughout. Confirmed by computing true weekdays directly (Jan 24
  1906 = Tue, matching `p027`'s fix; Jan 25 = Wed, but `p028` prints
  "25 Четвергъ." = Thu) — not a fresh defect, the same dropped day
  rippling forward. `validate_performance_dates.py` catches this whole
  class automatically (a run of ≥2 consecutive pages/rows agreeing on
  one consistent day-shift) and corrects the derived calendar date
  without touching the verbatim `date_text`.
  **REVISED 2026-10-28 (RG: keep the printed numbers):** the day NUMBERS on `p028` are right and its WEEKDAY WORDS are the
  misprint. `p027` is the Moscow page (p. 111) and `p028` the SP page (p. 112), so there is no cascade from one to the other;
  `p028`'s running head is «25 января … 3 февраля»; the Moscow page beside it (`p029`, p. 113) prints the same dates with
  correct weekdays; the SP ballet review has Бекефи's farewell benefit «29 января», which `p028` prints on «29 Понед.»; and the
  next SP page opens on 4 Feb. `p028`'s weekday words are one day ahead on all 10 rows. Fixed by 10 manual overrides in
  `validate_performance_dates.py` (31 SP events back to their printed dates). Found by the page-break date sweep
  (`docs/eval/scan_audit/pagebreak_date_reads_2026-10-28.csv`).
- **1897-98 SP ballet productions list (pp. 32–33), #2 «Дочь микадо»:** «ноября 9, 24, 16, 19» and «декабря 14, 38». The Repertoire has the ballet on 14 Nov (morning) and 28 Dec (evening), and on no 24 Nov; «24» for 14 (which also restores the order) and «38» for 28. Raw keeps both as printed; the research layer reads them as 14 Nov and 28 Dec (`LIST_DATE_PRINT_TYPOS`, RG 2026-10-15).

## Wrong weekday word entirely (date_undate correct, printed word isn't)

- **`repertoire_1891-92_pair004`**: "1 Вторн./2 Среда/3 Четверг." across
  all 5 theater columns — should read "1 Воскр./2 Понед./3 Вторникъ".
  The calendar date was already right; only the printed weekday word is
  wrong, in the original.
- **`repertoire_1894-95_pair008`**: "25 Суббота." — scan confirms the
  print, but 25 Jan 1895 was actually a Среда (Wednesday). Left as
  printed.
- **`repertoire_1893-94_pair004`**: "13 Среда." — re-zoomed to rule out
  a misread "15"; the digit is genuinely 13 in print, but 13 Sept 1893
  was a Monday, not Wednesday.
- **`repertoire_1892-93_pair024`**: "2 Вторн." — legible despite sitting
  right on the binding fold. The surrounding sequence (30 Пятн.=Fri,
  3 Понедѣльн.=Mon, 4 Вторникъ.=Tue…) is only internally consistent if
  May 2, 1893 was a Sunday, not a Tuesday — the compositor mislabeled
  it.
- **`repertoire_1905-06_p023`**: "1 Вторникъ" for New Year's Day — the
  surrounding sequence (28 Среда→29 Четвергъ→30 Пятница→31 Суббота)
  makes Jan 1 a Sunday, not the printed Tuesday.
- **`repertoire_1906-07_p041`**: "6 Понед." printed right after
  "5 Четвергъ." — should be "6 Пятница." per the sequence.
- **`repertoire_1901-02_p002`**: "16 Вокрес." for "Воскресенье" (Sunday)
  — a dropped с, confirmed genuinely printed that way.

## Material constraints of the printing process itself

Not typos — cases where the physical limits of the page or the press
run visibly shaped what got printed, independent of any single
character being wrong. The compositor's hand shows up here too, just
at the level of layout and page-planning rather than spelling.

- **`repertoire_1905-06_p005` (Новый театръ, "1 Суббота.") and
  `repertoire_1905-06_p008` (Маріинскій театръ, "23 Воскрес.")**: both
  rows print a lone "УТРО." (morning) label with no "ВЕЧЕРЪ." (evening)
  counterpart, and both happen to be the very last row on their page.
  Confirmed this isn't a missing-scan problem (clean blank margin below
  each row, with the folio number fully legible) — the row's own
  printed column-divider lines simply run down past the morning entry
  and stop, with no closing border and no second sub-cell ever drawn,
  unlike a real morning/evening split elsewhere on the same page (a
  taller box with a horizontal divider). The compositor ran out of
  vertical space on the physical page mid-row; whatever evening
  performance may have occurred was never typeset at all. No amount of
  re-scanning recovers this — the original bound volume itself doesn't
  contain it. First flagged 2026-09-24, reasoning corrected 2026-09-25
  after being asked to double-check the "blank margin" detail directly.
- `repertoire_1896-97_pair010`, 26 Nov 1896 Большой («О время! / Ѳедулъ съ дѣтьми»): receipts print «8?4 р. 46 к.», the middle digit inked only in its upper loop. The 1896-97 Moscow statistics line «опера и драма 2 — 3,527 р. 98 к.» needs 884 (2,643.52 + 884.46). Stored as 884 (2026-10-15, viewed at 900 dpi).

## A whole misprinted date-range header

- **`repertoire_1902-03_p008`**: the page's own printed date-range
  header literally reads "22 ноября. 1902 г. 3 октября." — November
  before October. The table's internal "Ноябрь" divider row proves the
  true order is Oct 22 – Nov 3. Header text kept exactly as printed;
  only the derived calendar field uses the corrected order.

## People: a patronymic misprinted the same way across multiple editions

- **Орchestra roster entry, 1903-04 & 1907-08 editions**: patronymic
  printed "Вавиловичъ" where nine other editions of the same person's
  entry print "Васильевичъ" — confirmed genuinely printed that way (not
  a misread) on both source PDFs directly, page and item number checked.
- **Симонова Марія Петровна / Сапожникова Анна Іосифовна / Анкудинова
  Ольга Евгеніевна**: each has one edition printing a birth/service year
  a decade off from every other edition of the same person's entry — a
  recurring one-edition defect across multiple, unrelated print runs,
  not a single bad batch.
- **Рахмановъ Сергѣй Павловичъ**: two separate editions (1905-06 and
  1907-08) both print his *brother* Викторъ's service-start year ("1903")
  onto his own line — the same error, independently repeated in two
  different print runs years apart.

## 1909-10 volume (Repertoire, added 2026-09-30, issue #119)

Found during the new season's full scan-verification sweep (6 parallel
agents, 56 pages). Only confirmed-genuine items are listed here; the
sweep's raw JSON fixes for actual extraction errors are documented in
known_issues.md issue #119, not here.

- **Receipts, rubles marker misprinted**: `p016` Большой 8 Воскрес.
  evening "2466 **о.** 88 к." (coordinating-session re-check † against
  `repertoire_1909-10_p016.png` -- confirmed, same corpus-wide class as
  the `p050` entry already in the Receipts-figure typos section above).
- **Receipts, missing/stray period**: `p032` "3049 р 78 к." (no period
  after "р"); `p034` "1388 р- 90 к." (hyphen for period); `p037`
  "734 р· 30 к." (mid-dot for period).
- **Receipts, wrong unit letter**: `p036` "727 р. 70 **р.**" (kopecks
  marker printed as рубли); `p037` and `p039` both print "2841 р. 60
  **р.**" for the same Михайловскій benefit-receipts line -- same slip
  twice, possibly this compositor's habit.
- **Genuine period-typo in running text**: `p019` "**моледежи**" for
  "молодежи" (Спектакль для учащейся молодежи) -- extraction had
  silently "corrected" this to the expected spelling; restored verbatim.
- **Genuine letter substitution**: `p007` "Тихая пристань, **цьеса**."
  for "пьеса" (ц/п confusion, confirmed at zoom).
- **Genuine letter substitution, title**: `p047`, 8 Четвергъ, Маріинскій:
  "**Шоиеніана**" for "Шопеніана" (и/п confusion; RG read the scan
  letterform directly). Fokine's ballet *Chopiniana*, Mariinsky,
  premiered 1907 -- no ballet named "Шоиеніана" exists. Kept verbatim in
  raw; corrected to "Шопеніана" in the research layer only via
  `build_research_model.RESEARCH_TITLE_CORRECTIONS` (RG, 2026-09-30).
- **Printing ghost / genuine leading hyphen**: `p006` "**-**Евгеній
  Онѣгинъ, оп." -- a stray leading hyphen genuinely printed before the
  title, not an extraction artifact.
- **Genre abbreviation, no closing period**: `p040` "Спящая красавица,
  **бал**" (scan shows no period where one is used everywhere else for
  this genre).
- **Name/spelling variance across consecutive days, not an error**:
  `p023` "**La** paradis" vs "**Le** paradis" (French article gender
  slip, printed differently on two consecutive dates for what appears
  to be the same production).
- **Genuine capitalization typo**: `p027` "**Eamily**-hôtel" (capital E
  for F, confirmed at zoom, appears twice).

## 1908-09 volume (Repertoire, added 2026-09-26, issue #93)

- **Wrong word in a title, `repertoire_1908-09_p047` (p. 48), 8 Среда [April 1909], Маріинскій: "**Ѳемида** и Пелей, бал."** for "Ѳетида и Пелей" (added 2026-10-26). Ѳемида is Themis; the bride of Peleus is Ѳетида (Thetis). The same season's productions list prints "Ѳетида и Пелей. Миѳологическій балетъ въ 1 д., соч. М. Петипа, музыка Л. Делиба и Л. Минкуса", and the 1908-09 Season Review prints «Ѳетида и Пелей» twice. Scan-read by Claude on the full-resolution image; RG ruled it a print slip. Kept verbatim in raw and in `research.performance.verbatim_title`; the work is shown as "Ѳетида и Пелей" in the research layer only, via `build_research_model.RESEARCH_TITLE_CORRECTIONS` (as with Шоиеніана).

Found during the new season's full scan-verification sweep. Items marked
† were re-checked directly against the scan by the coordinating session,
not only by the sweep agent; the rest were zoom-verified by the agent.

- **`p022`, date column** †: "4 Четвергъ." followed by "4 Пятница." --
  Friday 5 December 1908 printed as "4". Contents not shifted.
- **Receipts, rubles marker for kopecks**: "3049 р. 78 р." (`p004`
  Большой 8 Сентября), "366 р. 54 р." and "777 р. 33 р." (`p024` Малый).
- **Receipts, comma after р.**: "2650 р, 28 к." (`p023`), "2286 р, 28 к."
  (`p025`), "2686 р, 15 к." (`p045`) -- all Маріинскій; also "3493 р. 40
  к," (`p007`).
- **Receipts, stray period after kopecks**: "937 р. 06. к." (`p013`) †,
  "1439 р. 37. к." (`p009`), "571 р. 45. к." (`p023`).
- **Receipts, missing unit**: "3977 р. 50" (`p010` Большой, no "к.").
- **Uninked digit** (physical check needed): `p009` Александринскій
  11 Сентября, "15?2 р. 34 к." -- third digit didn't print.
- **French titles (Михайловскій)**: "La course du flambean", "L'ami de la
  maisou", "La chrysaeide", "Le demi-moude", "La famme de César" / "La
  femme dé César", "Vingt. jours à l'ombre".
- **French genres at the column rule without final period** †: "vaud"
  (`p013`), "vaud. nouv" (`p017`); also "vaud nouv." (`p005`), "com,
  nouv." (`p029`).
- **Russian**: "Донъ Кихотъ Ломанчскій" (`p024`); "Черевички, эп,"
  (`p035`, "эп," where "оп." expected); "Карменъ, др." (`p006`);
  "Женитьба, оп." (`p044`); "Сполохи, ком." (`p013`, elsewhere "пьеса");
  "Дивертиссментъ" (dropped е, several pages); banner "...учебныхъ
  аведеній." (`p033`, з missing).
- **Printing ghost**: rotated session label "ВВЧЕРЪ." for "ВЕЧЕРЪ."
  (`p001`, 7 Сентября; label text isn't stored as data).
- **Lone УТРО. cell** †: `p027` Маріинскій 3 Января 1909 -- labelled "УТРО."
  (Пиковая дама, 2201 р. 28 к.) but no ВЕЧЕРЪ sub-cell was ever drawn.
- **Duplicated figures, possibly typesetter repeats**: `p047`
  Александринскій 12 Апрѣля morning and evening both "1491 р. 07 к.";
  `p052` Малый 26 and 28 Апрѣля both "1467 р. 02 к.".

---

*Started 2026-09-24. Harvested from `docs/eval/known_issues.md`'s
scan-verification history plus that day's single-page-season full sweep;
add new finds here as they turn up.*

## Season production-stats pages: arithmetic that doesn't add up (added 2026-09-30)

Found while transcribing the season totals pages ("Всего въ теченіе сезона … было
спектаклей") into `docs/season_stats/`. Both were checked at high magnification;
every other subtotal on these pages adds up.

- **1896-97 (p. 27), Petersburg "Балетныхъ":** the lines print 50 (Маріинскій)
  and 3 (Михайловскій), but the subtotal prints **52**, not 53. The receipts
  subtotal (118,760 р. 24 к) does equal its two lines. Which figure is off (50, 3
  or 52) is still open; the Repertoire itself can arbitrate.
- **1906-07 (page number unreadable), Petersburg "Русскихъ драматическихъ":** the
  receipts lines print 247,576 р. 17 к. + 10,353 р. 15 к. + 7,262 р. 50 к. =
  265,191 р. 82 к., but the subtotal prints **265,272 р. 82 к.**, exactly 81 р.
  more. The counts (197 + 25 + 1 = 223) add up.
- **1900-01 (p. 40), Moscow "Русскихъ оперныхъ":** the lines print 337,935 р. 17 к.
  + 33,944 р. 03 к. = 371,879 р. 20 к., but the subtotal prints **371,878 р. 20 к.**,
  exactly 1 р. less. All three figures were checked magnified.

### Other slips on the same pages (kept verbatim in `docs/season_stats/`)

- 1893-94 (p. 26), Moscow drama at the Большой: "24,517 р. 92 **л.**", with "л." for "к.".
- 1897-98 (p. 27): "Спектаклей труппы **Берлинскго** Лессингъ-театра" (а dropped).
  In footnote 2, "**соорженія** памятника" (у dropped); in footnote 11, "**вп** пользу" for "въ".
- 1904-05 (p. 134), SP drama subtotal: the "р." has lost its descender and looks like "ь".
  That is damaged type, not a wrong letter, and is transcribed as "р".

## Genre abbreviation misprinted (added 2026-09-30)

- **`repertoire_1908-09_p035` (6 Feb 1909, Маріинскій, вечеръ): "Черевички, эп,"**. The genre should be "оп." (Tchaikovsky's
  opera), but "э" is set for "о" and a comma for the full stop. Checked at 600 dpi; the transcription matches the print.
  Found through the season-stats comparison, where the misprinted genre made the opera count as drama.

## BalletArtists credit totals that don't sum (Roster, added 2026-10-01, issue #123)

Found scan-verifying the `credit_sum_mismatch` flags on the newly-onboarded 1908-10 Roster batch. In each case both the
per-category counts and the printed "Всего" total were checked directly against the scan at full resolution and are
unambiguous -- the components genuinely don't sum to the stated total in the original print, not a transcription error.

- **`balletartists_1908-09_SP_p006`, Матятинъ А.А.**: "Времена года (сатиръ—3). Всего—въ 1 балетѣ—2 раза." Both digits
  (3 and 2) are crisp; 3≠2.
- **`balletartists_1909-10_MSK_p006`, Козловъ 2-й А.М.**: "Въ 13 балетахъ—43; въ 5 операхъ—34. Всего—83 раза." 43+34=77≠83.
- **`balletartists_1909-10_MSK_p007`, Никитинъ 1-й В.Д.**: "Въ 10 балетахъ—37; въ 5 операхъ—40. Всего—67 раза." 37+40=77≠67.

## Stray dagger (†) with no date (Musicians, added 2026-10-02, issue #130)

- **`musicians_1906-07_SP_p006`, Новоселовъ А.И. (Старшій библіотекарь Центральной Музыкальной Библіотеки)**: the entry "(съ 1 августа 1882 г.)." is
  followed on its own line by a lone **"†"** with no date. He is still listed alive in 1907-08, where the note reads "† 5 мая 1908 г." -- so the
  1906-07 dagger is not a death notice for that season. RG's reading: the 1906-07 volume may have been in production after his death (1908), which would
  explain a dagger being set in it. The scan does not settle it either way. Transcribed verbatim: "†" stays in `tenure_note_text`, but the row carries no
  `end_type` (previously "died" with no date, now empty), so it no longer contradicts the 1907-08 record.

## Musicians notes audit, 2026-10-02 (issue #130, batch 7) -- probable genuine print oddities

All read at zoom by an audit agent; those marked * I also saw on the scan myself. Stored verbatim unless noted.
- `musicians_1895-96_MSK_p003` Колосовъ: tenure "(съ 1 **декабри** 1894 г.)" (я -> и). Stored as "декабря" (normalized) -- left.
- `musicians_1898-99_SP_p004` Ѳедоровъ Петръ and `musicians_1904-05_SP_p005` Подгорбунскій: "Оставилъ службу **:** сентября/февраля" -- the day digit is a colon-like damaged glyph.
- `musicians_1909-10_MSK_p002` Петрушевъ: "18 **сентябрб** 1903 г." (б for я); stored normalized to "сентября".
- `musicians_1898-99_SP_p006` (printed foot of the right column), the heading over Новоселовъ: "Старшій библіотекарь Центральной Музыкальной **Ббліотеки**." (the и dropped; the line above has "библіотекарь" in full). Stored as printed; scan read 2026-10-12.
- `musicians_1906-07_SP_p003` Степановъ*: "съ 31 марта **1802** г." (presumably 1892); his 1905-06 entry is blotted but reads "31 ма?та 1892".
- `musicians_1906-07_SP_p004` Алексѣевъ: "Вторая **скричка**"; `musicians_1909-10_SP_p000` Лачиновъ: "Первая **срипка**"; `musicians_1909-10_SP_p003` Помазанскій: "**Аленсандровичъ**".
- `musicians_1903-04_MSK_p001` Зайцевъ: "Оставилъ службу 1 сентября **1905** г." in the 1903-04 volume (print anomaly).
- `musicians_1899-00_SP_p005` Федоровъ: leave date "1 іюня 1889" precedes his start "1 сентября 1889".
- `musicians_1903-04_MSK_p001` Зюсъ: death year printed "190з" (з-shaped 3), stored 1903. `musicians_1903-04_SP_p000` Гордонъ: print reads "Горлонъ"? (d/l ambiguity, unverified).
- `musicians_1907-08_SP_p003` Хейкель: stray comma "Хейк,елъ". `musicians_1904-05_SP_p005`: a stray lone "(" under Лачиновъ. `musicians_1905-06_MSK_p005` Орловъ*: the "і" of "іюня" is printed undotted (worn type); transcribed as "іюня".
- `musicians_1902-03_SP_p006` Напихъ: list number "18." for 28 (already known); `musicians_1906-07_MSK_p004` Стрекаловъ: printed number "7." duplicates Славинскій's; `musicians_1899-00_MSK_p002` Павловъ: contract span printed "по 30 декабря 1880 и (съ 19 сентября 1882 г.)" (no "г.", doubled paren).

## Musicians name/instrument audit, 2026-10-02 (issue #130 batch 9) -- print oddities confirmed by two independent zoom readings

Each was read at zoom by the first-pass agent AND by a blind second reader; stored VERBATIM in the raw JSON (RG's rule), so the research layer is where any
correction belongs. Entry ids are `<page_id>__eNNN`.
- **Людольфи / Лудольфи** (final и, not ъ), printed in every season where this double-bass player appears: 1898-99 SP p002 e025, 1899-00 SP p002 e012,
  1900-01 SP p002 e026, 1901-02 SP p002 e019, 1904-05 SP p002 e015, 1906-07 SP p002 e005, 1907-08 SP p002 e005, 1908-09 SP p002 e023, 1909-10 SP p002 e029.
  Nine consecutive-ish volumes: probably the printer's own form of the name rather than a one-off slip.
- `musicians_1907-08_SP_p000` e019 **Бѳльмъ** (barred ѳ where о is meant; same man is Больмъ elsewhere). `musicians_1901-02_SP_p000` e003 **Крушевекій**.
- Patronymics: `musicians_1904-05_SP_p002` e006 **Фелоровичъ** (л for д; a second л-shaped case, `musicians_1904-05_SP_p004` e039, was too worn to call and is left as
  stored Федоровичъ); `musicians_1909-10_SP_p003` e012 **Аленсандровичъ** (к missing); `musicians_1898-99_MSK_p001` e023 **Васильеничъ** (н for в).
- First names: `musicians_1897-98_MSK_p001` e016 **Фрацъ** (Францъ). Surnames: `musicians_1899-00_SP_p005` e031 **Беттенштелтъ**; `musicians_1894-95_MSK_p002` e003
  **Порубинозскій** (з for в, 9x zoom); `musicians_1904-05_MSK_p000` e029 **Валеніўсъ** (у with a breve).
- Instruments: **Вольдгорнъ** (1904-05 MSK p001 e010), **Флейга** (1904-05 SP p005 e001), **Флейтэ** (1905-06 MSK p004 e032), **Вторая скричка** (1906-07 SP p004 e001),
  **Кснтрабасъ** (1891-92 MSK p002 e004), **Первая срипка** (1909-10 SP p000 e008). Also `musicians_1897-98_MSK_p002` e050 **Тромбомъ** (stored as printed).
- Printed forms that were *not* stored (cosmetic): list numbers without the period after them (12 rows), "Хейк,ель" (1907-08 SP p003 e009), "Пекарскій I," with a Roman
  numeral (1906-07 MSK p002 e030; stored "Пекарскій 1"), "Карлъ·Вильгельмъ" with a middle dot (1892-93 MSK p000 e015), "Фридрихъ -Эрнестъ"/"Карлъ - Вильямъ" hyphen spacing,
  the misprinted list number "34." for 54 (1895-96 MSK p001 e032). Damaged-glyph cases resolved by corroboration (not typos): see known_issues #130 batch 9.
- `musicians_1901-02_SP_p000` e014 Ауэръ: first name printed **Лоопольдъ** (Леопольдъ everywhere else); stored as printed (seen on the scan, 2026-10-02).
- `musicians_1898-99_SP_p006` section heading "Старшій библіотекарь Центральной Музыкальной **Бблiотеки**." (first и dropped; seen at 4x zoom 2026-10-02); `musicians_1905-06_MSK_p001` heading "**И. сб.** 2-го капельмейстера балета" (сб. for об.). Both stored as printed.

## ProductionTeam audit, 2026-10-02 (issue #132) -- print oddities stored as printed
- `productionteam_1905-06_p001` e018 Павловъ: patronymic **Павлсвичъ** (с for о); `productionteam_1891-92_p002` e003 Яруцкій: leaving note **"Остваилъ службу 1 сентября 1892 г."**
- Surname variants consistently printed: **Семирадзкій / Семирадзскій** (1899-00 p001, 1907-08 p001, 1909-10 p000), **Науіокайтисъ** (1903-1908), **Фонъ-Фитингофъ-Шеель** (1904-05, 1909-10).
- Tenure text: `productionteam_1903-04_p001` e022 "къ къ С.-**Нетербургскимъ**" (stored normalised); `productionteam_1904-05_p002` e006 "г.,.)"; `productionteam_1908-09_p002` e006 doubled "(съ (съ"; `productionteam_1909-10_p001` e007 "(**сь** 25 октября"; `productionteam_1909-10_p002` e001 "Мужскіе па-" (cut at the column end, continuation not printed).
- Headings printed with slips: "Мѣстные **гадеробы**." (1890-91 p002), "Гардеробм**ё**йстеры" (1893-94 p003), "**Костюмерта**" (1895-96 p003), "**Руская** драматическая труппа." (1895-96 p001), "Маріинскій **тэатръ**" (1896-97 p001), "Отдѣлъ **бугафорскій**" (1897-98 p003), "Парикмахеръ"-initial decoration (1909-10 p004 "Л/П").
- `productionteam_1892-93_p000` list title: "СПИСОКЪ личнаго состава служащихъ по монтировочной **части,**" -- ends in what looks like a comma rather than the period of the other 19 seasons (checked on the scan 2026-10-02, medium confidence); stored with the period.

- `productionteam_1903-04_p001` e019 **Каменскій** Исаакъ Осиповичъ (the costumer printed Неменскій in 1890-1903 and 1904-06; same start date 30 іюня 1881); read at 4x zoom 2026-10-03, stored as printed.
- List numbering skips printed by the source (nothing missing): `productionteam_1896-97_p000` Помощники декораторовъ 6 -> 8; `productionteam_1900-01_p000` Помощники декораторовъ 12 -> 14.
- Start-date printer slips (stored as printed, 2026-10-03 audit): `productionteam_1908-09_p002` e002 Ефимовъ "съ 1 сентября **1899**" (1889 in 18 other volumes); `productionteam_1908-09_p001` e002 Лебедевъ "съ 1 іюня **1899**" (3 іюня 1889 in 1907-08 and 1909-10); `productionteam_1908-09_p000` e004 Зандинъ "съ 1 мая **1887**" (1 мая 1907 in the other three volumes);
  `productionteam_1905-06_p003`..`1907-08_p003` e003/e003/e003 Гуняшевъ "съ 3 октября **1861**" (the date printed for Вальцъ just above him; his own is 1 октября 1897); `productionteam_1890-91_p003` e013 **Кунъ 2-й, Альбертъ Францевичъ** (the assistant is Карловичъ in 1891-93).
- `productionteam_1908-09_p001` e006 **Бардюкъ** vs `productionteam_1909-10_p001` e006 **Бордюгъ** (same man, Николай Кирилловичъ); `productionteam_1898-99_p002` e002 stray period "(съ 19**.** мая 1869 г.)".
- `productionteam_1909-10_p001` e007 Гартвигъ: "(**сь** 25 октября 1897 г.)" -- soft sign, now stored verbatim "сь" in tenure_note_text (blind sample 2026-10-03); `productionteam_1905-06_p004` / `productionteam_1906-07_p004`: printed vacancy note "Художникъ-консультантъ. За смертью В. И. Сизова мѣсто свободно." (no person, no row).

## TheaterSchoolStaff audit, 2026-10-03 (issue #134) -- print typos stored verbatim
- 1892-93 p000 e006 Потѣхинъ printed **Потѣхннъ**; 1900-01 p003 e017 "(съ 1 сентября 1900 **т.**)"; 1904-05 p002 e016 "(съ 1 октября 1896 **1.**)" (г read as 1.); 1905-06 p001 e005 "(съ 16 августа 1902 **.**)" (the г omitted); 1905-06 p002 e017 first name **Махаилъ**; 1908-09 p004 e005 **ВладимІръ** (capital І mid-word); 1909-10 p004 e016 **Геогрій**.
- Seen and left as stored: Потѣхинъ/Погожевъ lines are different men; 1895-96 p001 e032 Степановъ's subject printed "зацисываніе" (reader: probably a damaged п of записываніе; stored as read, UNCERTAIN).

## Print variants seen during the 2026-10-05 merge-batch review (stored verbatim)
- 1890-91 p002 e020 (TheaterSchoolStaff, p. 263) prints "31. Ширяевъ, Александръ **Васильевичъ**" (every other season and the ballet lists print Викторовичъ); same man (subject Танцы, start 15 сентября 1891), merged.
- Голяховскій Петръ: patronymic printed **Васильевичъ** in 1901-02..1905-06 (p002 lists) and **Власьевичъ** elsewhere; the 1890-91..1893-94 volumes print the surname as **Галяховскій**. Same teacher (start 7 сентября 1888), merged.
- Зандинъ Михаилъ prints Ивановичъ (1906-08) / Павловичъ (1908-10); Лебедевъ Иванъ (Бутафоръ) Васильевичъ (1907-08) / Афанасьевичъ (1908-10) -- open, see person_merge_candidates_batch.md.

## Seen during the 2026-10-05 homonym sweep (stored verbatim)
- 1909-10 SP/MSK ballet list (balletartists_1909-10_MSK_p006, No. 24 Козловъ 2-й Алексѣй): the leaving note prints "**Остлвилъ** службу 16 августа 1910 г." (л and в transposed for "Оставилъ").
- balletartists_1902-03_SP_p002 No. 45: Кякштъ Лидія printed "Юрьевна" (1903-04 and later years: Георгіевна).
- balletartists_1904-05_SP_p003 No. 80: Петипа 2-я Надежда printed "Васильевна" (all other years: Маріусовна).
- productionteam_1900-01_p003 No. 3: Краюшкинъ Николай printed "† 20 ноября 1898 г." although the 1899-00 volume lists him as living (so the print is internally inconsistent; stored as printed).
- balletartists_1904-05_SP_p005 No. 114: printed "Федорова **1-я**, Марія Дмитріевна (съ 1 іюня 1885 г.)" with "Оставила службу 1 іюня 1905"; the same name is listed again 1905-08 with start 12 мая 1885 (open, see the sweep README).
- musicians_1904-05_SP_p002 No. 72 and musicians_1905-06_SP_p002 No. 69: Логиновъ Сергѣй Андреевичъ printed "съ 1 сентября **1894** г." (digits read at 8-12x); probably a typo for 1904 (RG chose to treat him as one man hired 1904; the Moscow lists print 1904; he appears in no Petersburg list before 1904-05). Not certain -- noted as "possibly two men".
- theaterschoolstaff_1909-10_p004 e016 (list no. 11): first name printed **"Геогрій"** for Георгій (confirmed at 8x by a blind reader); stored as printed.
- Print variants confirmed by blind read during the 2026-10-05 name-outlier check (stored as printed, not errors): Банковскій (1891-92, 1892-93; other years Бонковскій), Капыловъ (1893-94, 1894-95; other years Копыловъ), Михаиловичъ/Михаиловна (1907-08 and some earlier years, other years Михайловичъ), Владимиръ without і (1907-08), Оттоновна (1890-91), Іосифовичъ (1891-92 Морозовъ, other years Осиповичъ), Всеволожскій (1908-09 p003 and others, other years Всеволожской), Корнхо (1905-06), Фонъ-Бооль (1906-08).
- theaterschoolstaff_1892-93_p000 e006 (list no. 5): **Потѣхннъ** re-confirmed by two blind readers and a high-zoom read (two plain н, no и diagonal) -- a genuine print typo for Потѣхинъ, stored as printed.
- balletartists_1908-09_SP_p003 No. 74 (printed p. 91): Преображенская Ольга Іосифовна printed "съ 1 іюня **1899** г." (zoomed at 4x on the scan, clear; the other 19 BalletArtists volumes print 1 іюня 1889). One-digit slip, stored as printed; her 1908-09 record was merged with the rest on 2026-10-05.
- theaterschoolstaff_1909-10_p001 e024 (printed p. 146, list no. 18): "Рыхлякова, Варвара Трофимовна (съ 1 ноября 1907 г.)." prints NO subject (every other teacher on the list has one); subject_taught stays null, as printed (scan-checked at 2x, 2026-10-05).
- balletartists_1890-91_SP_p003 No. 64 (printed p. 61): "**Легать** 2-я, Вѣра Густавовна" prints a soft sign (ь) where nos. 63 and 65 directly above and below print Легатъ (ъ); zoomed at 2x by me and read as ь by two blind readers. Stored verbatim as "Легать 2-я". The other 41 Легатъ rows once stored as "Легать" were extraction misreads (all print ъ); corrected 2026-10-05 (docs/eval/legat_check_2026-10-05/).
- Шредеръ Карлъ (percussion, Petersburg orchestra): the start date prints "съ 1 декабря **1894**" in 1894-95, 1895-96 and 1903-04 but "съ 1 декабря **1884**" in 1896-97 through 1902-03 (musicians_1896-97_SP_p004 no. 41 ... 1902-03_SP_p006 no. 47; blind-read at 3-8x, and I viewed 1898-99, 1899-00 and 1900-01 myself: 1884, with декабря present). Which year is the slip is unknown (1894 is the date in the volumes before and after); stored as printed. One man, merged 2026-10-05.

## Seen during the 2026-10-05 work consolidation (Repertoire; stored verbatim)
- repertoire_1905-06_p018, Александринскій, 12 Dec 1905: "Злая сила, **оп.**". The play is printed "др." on 8 and 15 Dec; the Александринскій staged no opera (scan-confirmed). Work identity treats it as the play (work_artform_overrides.csv).
- repertoire_1904-05_p021, Малый, 28 Dec 1904: "**Женихъ**, соверш. невѣр. событіе." for Gogol's "Женитьба" (the subtitle is "совершенно невѣроятное событіе"; the Новый prints "Женитьба, соверш. невѣр. событіе" on 31 Dec). Scan-confirmed. Matched as Женитьба (work_title_aliases.csv).
- Also scan-confirmed as genuinely printed, earlier the same day: Сельская честь "бал." (Маріинскій 26 Feb 1906), Карменъ "др." (Большой 23 Sep 1908) and "бал." ×2 (Большой matinees 28 Jan and 16 Sep 1907).

## Seen during the 2026-10-06 ballet production lists, 1908-11 (issue #133; stored verbatim)
- balletproductions_1908-09_MSK_p000 No. 4, Жизель или Виллисы (printed p. 70): "музыка **Адана**" for Адама (н crossbar clear at 4x; a blind reader agrees). Stored as printed; the creator form "Адана" maps to Adolphe Adam (production_creator_forms.csv).

## 1900-01 Season Review, Ballet SP — folio 174 printed twice

`review_1900-01_SP_ballet_p021` and `_p023` both print **174** at the foot.
RG read both directly off the scans, 2026-10-06.

Not a duplicate scan: the two pages differ in content, pixel dimensions
(2832x3177 vs 2744x3173) and image hash. p021 carries a «Камарго» cast list,
p023 a narrative passage.

The volume is otherwise a clean run — folios 153 to 194 in order across 40
pages, with unpaginated plates at p016, p025 (a two-page spread) and p033.

Position evidence puts p023 somewhere in 176-178, not 174: p022 ends
mid-word on a cast list ("Темза — г-жа Фо-") while p023 opens mid-narrative
("уговорить ее поступить на сцену"), so they are not consecutive leaves; and
p024 prints 179.

Left verbatim in the raw layer per the standing rule on genuine print typos
([[genuine-typo-q-marker-2026-09-25]]): the correction, if wanted, belongs
in a research-layer fix, not in parsing.

**Separate finding on the same pages: leaves are missing from the PDF.**
The content discontinuity between p022 (folio 175) and p023 means the leaves
carrying roughly 176-178 were never scanned. That is a scanning gap, not an
extraction error — worth knowing if that passage matters.


### Provenance of the physical copies is NOT recorded anywhere

RG asked (2026-10-06) whether the 1900-01 volume was a Princeton copy or an
ILL loan. The repository cannot answer it. The only provenance note is
"1911 Vols V-VII (Yale ILL)" in known_issues.md, covering the issue-era
volumes.

The library stamps `copy_artifacts` captured are all ORIGINAL Russian marks,
not modern holdings: «БИБЛІОТЕКА О. С. У. въ Кіевѣ» dated 1912
(1900-01_MSK_opera_p015), and a Kadushin lithography imprint
(1899-00_SP_ballet_p011). They describe the book's pre-revolutionary life,
not whose copy was scanned.

Worth recording per volume going forward: it decides whether a questionable
page can simply be re-checked, or needs another loan.

### Provenance marks on the physical copies — and a FABRICATED copy_artifacts entry

RG asked (2026-10-06) about the original Russian marks on the scanned copies.
Both of the review corpus's only two stamp notes were checked against the
scans. One is wrong, and wrong in an instructive way.

**`1900-01_MSK_opera_p015` — recorded as:**
`red circular library stamp at bottom right: «БИБЛІОТЕКА О. С. У. въ Кіевѣ»
with date «1912»`

**That is entirely fabricated.** The stamp is Czech, not Russian, and
carries no date. Zoomed, it reads clearly:

> rim: `Min. šk. a nár. osv. v Praze`  ·  centre: `Knihovna`

= **Ministerstvo školství a národní osvěty v Praze — Knihovna**, the library
of the Czechoslovak Ministry of Education and National Enlightenment. The
model saw a circular red stamp with Latin letters and invented a plausible
Russian library, a plausible city and a plausible year.

So the volume (1900-01 Main, vol. 11 — an ILL loan from **UIllinois**, per
the inventory's "Held by"/"Lender" columns) passed through a Czechoslovak
government library at some point. Interwar Prague is the obvious context —
Czechoslovakia's "Russian Action" support for Russian émigrés, and the
Russian Foreign Historical Archive — but that is a lead to verify, not a
conclusion from the stamp alone.

**`1899-00_SP_ballet_p011` — recorded as:**
`library stamp faintly visible at bottom-right: 'Лит И.Кадушина С.Б.П.'`

Text is right, label is wrong. `Лит. И. Кадушина С.П.Б.` is the
LITHOGRAPHER'S IMPRINT printed on the plate — "Lithography of I. Kadushin,
St Petersburg" — not a library stamp or any provenance mark at all.

**The lesson: `copy_artifacts` is unreliable as evidence.** Two of two
entries examined were wrong — one wholly invented, one misclassified. It is
a free-text field the model fills with no verification, so anything in it
needs the scan before it is used for provenance research. The marks
themselves are real and worth studying; the transcriptions are not.

## Graduates audit, 2026-10-06 (issue #136) -- seen on the scans (stored as noted)
- `graduates_1909-10_p000` ballet list, boys no. 5: "Усачевъ, **Алексѣ.**" -- the first name is printed without its final "й" (two blind readers, zoomed); stored verbatim as "Алексѣ".
- `graduates_1904-05_p000` and `graduates_1905-06_p000` (St Petersburg lists): the type for "д" is worn, printing a foot-less glyph that reads like "л" (Належда, Алексанлръ x3, and "Лидія" no. 3 of 1905-06); two blind readers agree the glyph is the same worn д as elsewhere on the page. Stored with the intended д (no change).
- `graduates_1897-98_p002` (Moscow): the male-enrolment paragraph prints "въ I-мъ **кассѣ**" for "классѣ"; `graduates_1897-98_p001`: "всего **39** человѣкъ" printed against 14 + 15 new admissions (= 29). Not person data; recorded for the stats-page comparison.
- `graduates_1900-01_p000` ballet list, girls no. 1: the surname prints "Алексне" (a misprint for an Алексѣ- surname); stored as read by the blind reader (not changed in this pass).
- `graduates_1898-99_p000` boys no. 1: "Барышистовъ" (read once; probably a misprint of a Барышниковъ-type surname) -- stored as is.

## Administrators audit, 2026-10-07 (issue #137) -- seen on the scans (stored as noted)
- `administration_1904-05_p003`, "Дежурные врачи" no. 4: **Алольфовичъ** (patronymic of Борхманъ, Александръ) -- printed so; stored verbatim.
- `musicians_1897-98_MSK_p002` no. 117 (Moscow orchestra, harp): Эйхенвальдъ 2-я, "Надежла" Александровна -- second д foot-less; stored "Надежда" (RG 2026-11-02, worn д; crop docs/eval/scan_audit/1897-98_musicians_MSK_no117_eichenwald_nadezhla.png).
- Worn type, stored with the intended letter: "Ромоцановскій" / "Рожлественскій" (a worn д read as л by the blind readers; same worn-д phenomenon as the Graduates pages).
- Фонъ-Боолъ / Бооль: the surname prints differently by volume; each volume's own spelling is stored.
- `administration_1908-09_p002` (printed p. 135, "Чиновники XII кл." no. 3): Сухорученко, **Константииъ** Васильевичъ -- the н of Константинъ is printed as и. Scan-confirmed at 1200 dpi (two plain и before the ъ, no dot); stored verbatim as "Константииъ". The same person prints "Константинъ" in 1909-10 and 1910-11.
- Headings and notes: "завѣлывающимъ", "неимѣщій", "Ховяйственное отдѣленіе" (a heading, 1909-10), "902 г." and "1903 т." (service dates), Алексне Наталія (1900-01), Барышистовъ (1898-99): printed so, stored as read.

## Repertoire date labels, scan-confirmed 2026-10-09 (issue #138) -- printed exactly as stored; corrected only in the research layer
- `repertoire_1898-99_p017` (printed p. 19), last row, all 3 Moscow theaters: "**28** Среда." for 16 December 1898 (the page header ends "16 декабря"; the 16th was a Wednesday).
- `repertoire_1899-00_p037` (printed p. 39): "**9** Четвергъ" (Малый column "Четвергь.") for 4 May 1900, between "3 Среда." and "5 Пятница."; the 9 is unmistakable at 600 dpi.
- `repertoire_1894-95_pair008` (printed p. 9): "25 **Суббота**." for 25 January 1895, a Wednesday (24 is Вторникъ; both the Moscow and the St Petersburg block print it).
- `repertoire_1905-06_p023` (printed p. 107): "1 **Вторникъ**" for 1 January 1906, a Sunday (31 Суббота precedes, 2 Понед. follows).
- `repertoire_1906-07_p041` (printed p. 125): "6 **Понед.**" for 6 April 1907, a Friday (5 Четвергъ precedes, 7 Суббота follows).

## Repertoire, scan-confirmed 2026-10-09 -- a title omitted from the print
- `repertoire_1905-06_p015` (printed p. 99), Moscow, Малый театръ, "24 Четвергъ" (24 Nov 1905): the cell prints only ", ком." and the receipts "1218 р. 36 к." -- the play's title is missing in the print (zoomed at 500 dpi; nothing before the comma, only faint show-through from the back of the page). The raw layer keeps the row (genre "ком.", no title); the research layer leaves it out of `research.performance` because it has no title, so the event shows as performed with no performance. Identifying the play would need another source (a Moscow Малый театръ listing for that day).

## Repertoire receipts markers, scan-confirmed 2026-10-09 (issue #142) -- a letter printed where the rubles marker "р." belongs
- `repertoire_1909-10_p016` (printed p. 17), Большой театръ, evening of 8 Nov 1909 (Лебединое озеро): "2466 **о.** 88 к." (intended 2466 р. 88 к.).
- `repertoire_1909-10_p050` (printed p. 51), Малый театръ, 21 Apr 1910 (Очагъ / Путаница): "1425 **к.** 60 к." (intended 1425 р. 60 к.).
- `repertoire_1910-11_p023` (printed p. 24), Михайловскій театръ, 19 Dec 1910 (Arsène Lupin): "901 **с.** 80 к." (intended 901 р. 80 к.).
All three added to `pipeline/research_corrections/receipts_print_typos.csv`; raw stays verbatim.

## Administrators 1910-11 audit, 2026-10-09 (issue #144)
- `administration_1910-11_p003` (printed p. 147), Коровинъ, Константинъ Алексѣевичъ: the rank prints "академикъ живописи, **над.** сов." (zoomed at full resolution; the usual abbreviation is «надв.»); stored verbatim.
- `administration_1910-11_p001` (printed p. 145), Принцъ, Борисъ Владиміровичъ: the blind reader noted "**неимѣщій** чина" (without ю, unlike the other «неимѣющій» on the page); stored as printed (not zoomed by me).

## Ballet productions lists 1907-08, scan-confirmed 2026-10-09 (issue #145) -- printed exactly as stored
- `balletproductions_1907-08_MSK_p000` (printed p. 136), no. 5 Донъ-Кихотъ Ламанчскій: no punctuation between "декабря 30" and "1908 г." in the performance dates (both blind checkers and the extraction read it the same way); stored as printed.
- `balletproductions_1907-08_SP_p001` (printed p. 132), no. 20 Тщетная предосторожность: the part-performance note reads "2-я картина 1-го дѣйствія балета исполнена 1907 г.--ноября 18." with **no colon** after «исполнена» (every other such note has one); stored as printed.
- `balletproductions_1907-08_SP_p000` (printed p. 131), no. 9: the title prints «Конекъ-горбунокъ **и** Царь-дѣвица» (every other year prints «или»; zoomed on the scan, the "и" is unmistakable). Stored verbatim; the research layer matches it to Конекъ-горбунокъ through `BALLET_LIST_TITLE_ALIASES`, because `norm()` splits only on «или».

## Season production stats, 2026-10-09 (issue #147) -- INFERRED, not scan-confirmed as an error
This is not in the confirmed list above. The scan only confirms what the page prints; that it is a slip is an inference from the receipts, and nothing further is assumed (no correction is made; the transcription keeps the printed figure).
- `docs/season_stats/` 1909-10 (printed p. 58), Москва, «Русскихъ драматическихъ»: the page prints **134** (266,240 р. 80 к.). The figure and the receipts are read as printed (scan zoomed; the Moscow opera 168 and ballet 49 on the same page read normally).
- Why it is flagged: the Repertoire has 235 performed sessions at the Малый that season, with receipts totalling 267,530 р., within 0.5% of the printed receipts. 266,240 р. over 134 performances is about 1,990 р. each; over 234 it is about 1,140 р. For comparison, the other 17 seasons' printed Moscow drama receipts per performance run from 525 to 1,206 р.
- Open: whether the 134 is a misprint (for 234 or otherwise) or the page counts something narrower than the Repertoire is not established from the yearbook alone.

## BalletArtists credit summaries, scan-confirmed 2026-10-10 (issue #150) -- printer's slips, stored as printed
Each was zoomed on the scan by me after two blind readers had read it; the type is crisp (not worn), the letters legible.
- `balletartists_1890-91_MSK_p003` (printed p. 101), no. 63 Матвѣева: «Въ **балетахь**—35. Всего—35 разъ.» (final **ь** where the same line prints ъ in «Въ» and «разъ»).
- `balletartists_1892-93_MSK_p002` (printed p. 91), no. 61 Матвѣева: «Приключе**в**і(я) Флика и Флока» (в for н).
- `balletartists_1900-01_SP_p004` (printed p. 76), no. 113 Степанова 3-я: «въ 8 **опехахъ**—48» (for операхъ).
- `balletartists_1904-05_SP_p001` (printed p. 17), no. 17 Ваганова: «Спящая **красавмца** (**фся** канарескъ—5)» (for красавица and фея; the same page prints «Жемчужина (бѣлая жемчужина»).
- `balletartists_1904-05_SP_p001`, no. 20 Вертинская: «Въ 11 **балегахъ**—32» (г for т, with a gap in the word).
Read the same way by two blind readers but NOT zoomed by me, stored as read: «Крощка» (щ for ш; `balletartists_1900-01_MSK_p001` no. Востокова), «переидъ» (`balletartists_1897-98_MSK_p004`, Шарпантье).
Not applied, unresolved (a reader and the arbiter could not settle the letter): «жемчужина»/«жемчужнна» (`balletartists_1895-96_MSK_p003`, no. 95 Рославлева) and «Лунаа»/«Луиза» (`balletartists_1897-98_MSK_p004`).

- INFERRED, not a confirmed misprint (added 2026-10-10): `balletartists_1897-98_MSK_p005` (printed p. 97), no. 16 Воронцовъ prints «Въ 14 балетахъ — 48; въ **13 балетахъ** — 60; въ 1 драмѣ--1. Всего — 109 разъ.» (zoomed): «балетахъ» twice; the sum 48 + 60 + 1 = 109 holds either way, and a second ballet count is odd next to «драмѣ», so «операхъ» is the likely intent. Stored as printed.

- `balletartists_1900-01_SP_p003` (printed p. 75), no. 69 Мосолова, scan-confirmed 2026-10-10 (zoomed; crisp): «Раймонда (Генрі**с**тта — 1)» (с for е in Генріетта). Stored as printed.
- `balletartists_1904-05_MSK_p006` (printed p. 58), no. 30 Карцевъ, scan-confirmed 2026-10-10 (zoomed; crisp): «Спящая красавица (Опринцъ Фортюнэ—5)» (italic О before принцъ; the name ends in э) and «Всего—12 раза» against 41 + 61 = 102 in the same sentence. Stored as printed.
- Damaged type, nothing asserted (scan-read 2026-10-10): `balletartists_1904-05_SP_p003` no. 78 «въ 11 операхъ—5’» and `balletartists_1907-08_SP_p006` no. 8 «Въ 7 балетахъ — 2▒»; see issue #150.
- INFERRED/unreadable, not a confirmed misprint (2026-10-10, issue #150 follow-up 5): `balletartists_1904-05_SP_p006` no. 20 Гиллертъ prints «Пахи:а» (damaged т) and a role «м?ръ» whose second glyph is э-shaped; stored as «Пахита» and «мэръ». Damaged type is not a printer's slip; the intended letter is kept.

## Jubilees and obituaries, scan-confirmed 2026-10-10 -- printer's slips, stored as printed
Each was flagged by a reader and then zoomed on the scan by me; the type is crisp in all three. These pages are not in the database; they are cited by scan file and printed page (`docs/jubilees_obituaries/jubilees_obituaries_all_entries.csv`).
- `1895-96_Obituaries.pdf` p. 21 (printed p. 504), Станкевичъ, Владиміръ Александровичъ: «скончался въ **сезенѣ** 1895—1896 гг., въ городѣ Симбирскѣ» (е for о in сезонѣ).
- `1895-96_Obituaries.pdf` p. 15 (printed p. 498), Константиновъ, Николай Ивановичъ: «съ 1-го **сенября** 1891 года состоялъ на службѣ Дирекціи» (т dropped from сентября).
- `1908-09_Jubilees.pdf` p. 28 (1909 Vol VI–VII, printed p. 169), О. О. Преображенская, list of her 33 ballets: ««Вол-/шебная **фрейта**» (Лиза)» (р for л in флейта; the word is broken across the line after «Вол-»).

## Repertoire, scan-confirmed 2026-10-10 (issue #151 follow-up 3) -- read blind on the scan, printed exactly as stored or as noted
- `repertoire_1906-07_p016` (printed p. 100), 26 Воскр. evening, Александринскій: the heading prints «Безплатный **спектанль** для георгіевскихъ кавалеровъ» (нь for кл; zoomed 3x by the reader, unmistakable); the work line under it is «Правда хорошо, а счастье лучше, ком.». Stored in the annotation as printed.
- `repertoire_1893-94_pair014__s060` (Большой, 2 Воскр. evening, benefit of г. Хлюстинъ): the ballet is printed «**Конскъ**-горбунокъ» (с for е; the 26 Dec printing and every other one read «Конекъ-горбунокъ»); the raw title keeps the normalised «Конекъ-горбунокъ» the model gave, so this slip is not in the data (logged here, one reader).

## Repertoire, scan-confirmed 2026-10-10 (issue #151 follow-up 7)
- `repertoire_1904-05_p011` (printed p. 101), the Moscow row for Friday 5 Nov 1904 is printed «**23** Пятница.» between «4 Четв.» and «6 Суббота.» (all three Moscow theaters; read blind, 3 cells). A slip for 5. (The row is also missing from the data, see known_issues #151 follow-up 7.)

## Seen during the 2026-10-10 creators walkthrough (stored verbatim)
- Маржецкій, Павелъ Александровичъ (SP BalletArtists): the start date prints "съ 1 іюня **1889** г." in 1890-91, 1891-92, 1892-93, 1893-94 and 1904-05, and "съ 1 іюня **1888** г." in the other fourteen volumes 1894-95..1908-09. Blind-read at 4x on all 19 pages (every digit clear), and I viewed 1893-94, 1903-04 and 1904-05 myself: the old-style 9 drops below the line, the 8 does not. Which year is right is unknown; stored as printed. One man throughout.

## Seen during the 2026-10-10 BalletArtists section audit (issue #152; stored verbatim)
- **1907-08 SP, men's list: the printed numbering jumps from 77 to 83.** Printed p. 24 ends with "77. Фокинъ" at the foot of the right column; p. 25 begins with "83. Христіансонъ" at the very top (checked on the uncropped original scan, 2026-10-11: nothing is printed above it, and the page numbers 24 and 25 are consecutive). No dancer is missing: 1906-07 runs Фокинъ, Фремонъ, Чекрыгинъ; 1908-09 runs Фремонъ, Храписъ (joined 1908), Христіансонъ (joined 1 June 1907), Чекрыгинъ; and the list has 83 men against 82 the year before and 80 the year after. Numbers 78-82 were never used.
- Other numbering quirks recorded by the blind readers of the ballet company lists (read at overview size unless noted; stored as printed): 1900-01 SP women jump from 127 to 158 (enlarged crop); no 65 among the 1900-01 SP women and no 46 among the men; 65 printed twice among the 1900-01 MSK men, and no 66; 77 twice in 1893-94 SP women; two consecutive "15." among the 1906-07 SP men; in 1908-09 SP an entry numbered "60." where 70 belongs, and one woman printed twice (31 and 38).
- Ѳ / Ф in the ballet company lists: 1903-04 SP and both 1905-06 lists place the Ѳ-surnames at the very end of the alphabet; both 1904-05 lists print the same surnames with Ф, in the Ф position (reader's observation, not zoomed name by name).

## Seen while checking the ballet production lists, 2026-10-11 (stored verbatim)
- balletproductions_1910-11_SP_p001 No. 23, Фіаметта (printed p. 65): "Исполненъ: 1911 г.—**феваля** 13." (no р; zoomed at 3x and 6x). Raw keeps it, so the list date does not parse there; the research layer supplies 13 February 1911 (`LIST_DATE_PRINT_TYPOS` in build_research_model.py).
- repertoire_1910-11_p035, Маріинскій, 13 Feb 1911 evening (Кшесинская's 20-year jubilee): "**1)-е 1 д.** бал. «Донъ-Кихотъ»" for "1) 1-е д." (zoomed at 4x); the next two items are set normally ("2) 3-е д.", "3) 3-е д.").

## Season reviews, scan-confirmed 2026-10-11 (names printed wrong, stored verbatim)
- `review_1903-04_SP_ballet_p002`, the 5 Oct 1903 «Гаарлемскій тюльпанъ» cast: "grand pas des tulipes de Harlem танцовали: г-жа Трефилова, Виль, Макарова 1-я, Федорова 2-я, **Лопухина**, Эльпе и др." Zoomed to 8x — Л-о-п-у-х-и-н-а, the `и` and `н` unmistakable against `о` and `в`. A slip for **Лопухова**: Евгенія Лопухова is in the 1903-04 SP BalletArtists roster, that exact season; the same season's reviews print Лопухова five more times (p009, p012, p013, p016, p017); Лопухина occurs **once in the whole corpus**; and no Лопухина appears in any ballet list — the only Лопухинъ is Николай Николаевичъ, an Administrator, a different family. Raw keeps the typo; the mention is routed to the right woman through `docs/eval/review_person_variants.csv`.
- `review_1901-02_SP_ballet_p027`, the «Донъ Кихотъ» divertissement cast: "гг. **Кусковъ**, Васильевъ, Аслинъ, Петровъ…" — and the SAME page, lower down, prints "гг. Бекефи, Н. Легатъ, **Кусовъ**, Васильевъ, Аслинъ, Петровъ…". A slip for Кусовъ, who has 67 review mentions across 13 seasons and three men of that name in the rosters, against one Кусковъ ever.
- **`Романовъ` / `Рахмановъ`, Викторъ Павловичъ — one man, printed both ways.** `balletartists_1908-09_SP_p007` (printed p. 95) entry 62 reads "РОМАНОВЪ, Викторъ Павловичъ (съ 1 іюня 1903 г.)"; the 1903-04 to 1906-07 SP ballet rosters print the same man, same patronymic and the same start date, as **Рахмановъ**. The shared 1 June 1903 start date is what ties them, and entity resolution had already merged them. Which spelling is the slip is unknown; both are kept verbatim. Found 2026-10-12 while checking why `Романовъ` was resolving to Рахмановъ in the reviews — it was correct.
- **Folio 174 is printed TWICE in 1900-01 SP Ballet, and a page is missing between them.** `review_1900-01_SP_ballet_p021` and `p023` both print **174** at the foot. Verified by comparing the final digit against known 6s elsewhere in the same volume (`186` on p030, `156` on p003): the 6 is a closed loop with a tall ascending curve, while p023's digit has the open triangular counter, crossbar and descending stem of a 4 — identical to p021's. Both pages are in the same PDF at consecutive positions 21 and 23, and they carry different content. The volume's folio run is otherwise strictly monotonic — 153-175, then this 174, then 179-194, with unnumbered plate leaves accounting for the gaps at 169, 176-178, 180-181. **Separately, a page is missing from the scan between them:** p022 (175) ends mid-word on `Гвадалквириръ — г-жа Борхардтъ; Темза — г-жа Фо-` and no page in the PDF continues it, while p023 opens on a new narrative. Both transcriptions are correct; the `duplicate_folio` flag is a true positive about the printing, and the gap is a scanning matter for the physical volume. *Refined 2026-10-12:* p023 runs cleanly into folio 179, so it is folio **178**, and the scan is missing **two** pages (176-177), not three. The 180-181 gap is not two unnumbered leaves but a single double-page spread scan, `review_1900-01_SP_ballet_p027` — see docs/eval/review_scan_gaps.md.

## Roster lists, scan-confirmed 2026-10-12 during the ordinal-shift person review (stored verbatim)
- **`Сергѣевъ 1-й, Николай Георгіевичъ` for Григорьевичъ.** `balletartists_1909-10_SP_p009` entry 61 reads "Сергѣевъ 1-й, Николай **Георгіе-вичъ** (съ 1 іюня 1894 г.)" (full zoom). The same volume's Режиссеръ entry, and every other year, has Григорьевичъ. RG: a spelling error, the names are so similar. The 1910-11 row is extracted the same way but not yet read on the scan.
- **`Гончаровъ 2-й, Леонидъ Ивановичъ (съ 1 іюня 1900 г.)` for 1907.** `balletartists_1910-11_SP_p006` entry 15 (full zoom). He graduated in 1907 and the three earlier volumes print 1907; the row directly below is Григорьевъ, "съ 1 іюня 1900 г.".
- **`Ивановъ 1-й, Иванъ Григорьевичъ (съ 1 іюня 1899 г.)` for Николаевичъ.** `balletartists_1908-09_SP_p000`, Помощники режиссера no. 1 (full zoom). The date and the post are Иванъ Николаевичъ's; Иванъ Григорьевичъ started in 1886. Whether the 1906-07 row («1-й, Иванъ Григорьевичъ (съ 1 іюня 1886 г.)», same post) is the same confusion is undecided.
- **`Мартыновъ` for Мартьяновъ, once.** `review_1901-02_SP_ballet_p039` (printed p. 205), the men in «Корсаръ» on 5 May 1902: "…Пономаревъ, Масловъ, **Мартыновъ**, Балашевъ, Улановъ…" (full zoom, the ы clear). Eight other review mentions of him checked the same day print Мартьяновъ, and no Мартыновъ is in any ballet list.
- **`Давильеръ, Екатерина Львовна (съ 1 августа 1898 г.)`** for Девильеръ and, very probably, for 1908. `balletartists_1908-09_MSK_p001` entry 24 (full zoom). The next volume prints "23. Девильеръ, Екатерина Львовна (съ 1 августа 1908 г.)" (full zoom); 1 августа 1908 is that year's intake date and no one else in a Moscow ballet list has 1 августа 1898. Which surname vowel is the error is not established (uncertain_person_identities.md #29).
- **Фонъ-Бооль's leaving date is printed two ways in one volume (1910-11).** `theaterschoolstaff_1910-11_p003`: "Фонъ Бооль, Николай Константиновичъ (Управляющій Московской Конторой Императорскихъ театровъ), ст. сов. Оставилъ службу **1 февраля 1910 г.**", followed by his successor Обуховъ "съ 1 декабря 1910 г." (reduced size). The administration list of the same season gives 1 декабря 1910 г. (extraction, not re-read). RG: keep both. Which is right is not established; the successor's date favours December.
- **`Вольшакова, Лидія` and `Боронцовъ, Владиміръ` -- probably the initials В and Б exchanged.** `graduates_1910-11_p000` (printed p. 153), the Petersburg ballet class of spring 1911: the women's list has "**В**ольшакова, Лидія" and the men's "**Б**оронцовъ, Владиміръ" (both full zoom; the Б is unmistakable beside the В of "Владиміровъ" on the line above). PROBABLE, not confirmed: neither surname occurs anywhere else in the corpus, both graduates fall after our last company list, and Большакова / Воронцовъ are the ordinary surnames (a Большакова, Галя is in the Petersburg troupe). Stored verbatim.
- **`Раманова, Марія` for Романова.** `graduates_1902-03_p000` (printed p. 134), the Petersburg ballet class of spring 1903, women no. 5: "**Раманова**, Марія" (read at about 6x; the second letter is an а, identical to the а's later in the word and unlike its о; «Рахмановъ» two lines below gives the same а for comparison). She is Романова, Марія Федоровна, in the Petersburg list from 1903-04 "съ 1 іюня 1903 г." (`balletartists_1903-04_SP_p003` no. 80, reduced size): the class of 14 matches that list's fourteen 1 June 1903 entries one for one.
- **`Петипа 2-я, Надежда Васильевна` for Маріусовна.** `balletartists_1904-05_SP_p003` entry 80 (full zoom); every other volume prints Маріусовна.
- **`Исаева, Татьяна Михайловна` is printed twice in one list.** `balletartists_1908-09_SP_p001` (printed p. 89): no. 31, in its alphabetical place, and no. 38, between Константинова and Коржавина, both "(съ 1 іюня 1894 г.)" (full zoom). Whose place no. 38 took is not known.
- **`Бурина 1 я`** without the hyphen. `balletartists_1909-10_MSK_p001` entry 9 (full zoom).
- **`Кякштъ, Лидія Юрьевна`** for Георгіевна. `balletartists_1902-03_SP_p002` entry 45 (reduced size). A variant more than an error: Юрій and Георгій are one name.
- **The Petersburg classes of 1897 and 1898 leave school "съ 1-го мая" in the Graduates list and stand in the company list "съ 1 іюня".** From the extraction (17 and 8 graduates; Фокинъ, Егорова, Обуховъ among them); not read on the scans, so this may be the print or a misreading of the Graduates pages.
- **`Трекова 2-я, Елена Александровна`** for Грекова. `balletartists_1902-03_MSK_p001` (printed p. 106) entry 26, directly under "25. Грекова 1-я" (full zoom: the first letter has the left arm of a Т). The 1901-02 list has "26. Грекова 2-я" and 1903-04 on "Грекова 2-я, Елена Александровна".
- **The Moscow ballet list of 1901-02 prints 25 people as a bare surname** (e.g. "12. Валининъ,", "10. Бурина 2-я.", "75. Павлова."): the class of 1901 and others who joined or returned in September 1901. Not an error so much as an unfinished list; the names are supplied from 1902-03. Also "12. Валининъ" for Волининъ.
- **`Адамовъ, Михаилъ Ерофѣевичъ`** for Прокофьевичъ. `musicians_1910-11_MSK_p000` (printed p. 134) no. 1, "(съ 1 сентября 1898 г.). Труба." (reduced size, clear). Every earlier volume has Прокофьевичъ in the same slot.
- **A leaving note printed under the wrong man?** `musicians_1905-06_MSK_p001` no. 2 prints "Адамовъ, Михаилъ Прокофьевичъ ... Корнетъ. Оставилъ службу 1 августа 1906 г." -- yet the next four Moscow volumes list him unchanged, with no rehire note (all read on the scans). The 1907-08 list prints that same note and date under the oboist Гуревичъ, Евсей Лейбовичъ, whose own 1905-06 row has none. PROBABLE, not proven.
- **`3588 р. 50 р.`** for «50 к.». `repertoire_1901-02_p012` (printed p. 14), Маріинскій, 14 Nov 1901 evening («Іоланта» + «Гензель и Гретель»): the kopeck figure is followed by a second «р.» (PDF page at high zoom, 2026-10-12; clear). The raw file holds the normalised «3588 р. 50 к.», not the print.
- **`октября 11, 25`** for сентября, in a season summary. `review_1905-06_MSK_ballet_p024` (printed f. 233), entry 1) «Волшебное зеркало»: «Исполненъ 1905 г. октября 11, 25; декабря 4; 1906 г. февраля 8—всего 4 раза.» (scan, 2026-10-12, clear). The same review's opening page (f. 209) prints «11-го сентября, исполнено было „Волшебное Зеркало“», and the Repertoire has the ballet on 11 and 25 Sep 1905 (pp. 87, 89); on 11 Oct the Большой gave «Травіата» and on 25 Oct it was closed. The same entry also drops a line: «… муз. соч. А. Н. Корещенко. Императорскихъ Московскихъ театровъ А. А. Горскимъ.» (the words «Сцены и танцы … балетмейстеромъ» are missing in print).
- **`февраля 13-го`** among the 1907-08 dates of «Волшебное зеркало»? `review_1907-08_MSK_ballet_p005` (printed f. 158): «Января 9-го, 20-го, февраля 13-го, 20-го и марта 5-го было представлено: «Волшебное зеркало»» (scan, 2026-10-12, clear) -- five dates. The Repertoire (p. 107, scan) prints «13 Среда. Золотая рыбка, бал. 814 р. 76 к.»; the Moscow ballet list gives «Волшебное зеркало» four times (января 9, 20; февраля 20; марта 5) and «Золотая рыбка» on февраля 3, 13, 21. The same review dates «Золотая рыбка» to 19 Sep, 28 Dec, 3 and 21 Feb, leaving out 7 Nov and 13 Feb. Two printed sources against the review: PROBABLE review error, not proven.
- **`Конекъ-Горбунокъ, оп.`** for бал. `repertoire_1907-08_p031` (printed p. 107), Большой, 10 Feb 1908 evening, 3019 р. 74 к. (PDF page, 2026-10-12, clear). Stored as printed.
- **`1)-е 1 д. бал. «Донъ-Кихотъ»`** for «1) 1-е д.». `repertoire_1910-11_p035` (printed p. 36), Маріинскій, 13 Feb 1911 evening, the Кшесинская jubilee bill: the first of three numbered items has the ordinal ending attached to the item number, while the next two read «2) 3-е д. бал. «Пахита»» and «3) 3-е д. бал. «Фіаметта»» (PDF page, 2026-10-13; clear). Stored verbatim.
- **`Баядерка, оп.`** for бал. `repertoire_1907-08_p025` (printed p. 101), Большой, 13 Jan 1908 evening, 2769 р. 71 к. (PDF page, 2026-10-13, clear). Stored as printed; the research layer has it as a ballet. The same volume prints «Конекъ-Горбунокъ, оп.» four weeks later.
- **`Зачѣмъ пойдешь, то и найдешь`** for «За чѣмъ», one word. `repertoire_1896-97_pair024`, Александринскій, 17 Apr 1897 (benefit of г. Давыдовъ): «2-я и 3-я карт. пьесы Зачѣмъ пойдешь, то и найдешь.» (PDF page at high zoom, 2026-10-13, clear). A spelling variant more than an error; listed for the record.

## Ballet productions lists (1890-91 – 1904-05): printing slips (added 2026-10-15, RG confirmed)

Each read twice on the scan (checking agent and a close zoom, 2026-09-28) and kept verbatim in `raw.production_entry`; from `docs/eval/ballet_productions_review.md` section 3.

- 1896-97 Moscow p001 #10 Сатанилла: "(Le diable amour**ea**ux)"
- 1897-98 Moscow p001 #11 Тщетная предосторожность: "(La Fil**i**e mal gardée)"
- 1900-01 SP p001 #22 Щелкунчикъ: "**в**аимствованъ" (заимствованъ)
- 1901-02 Moscow p000 #3 Донъ-Кихотъ: "сентябр**и** 9"
- 1901-02 SP p000 #9 Жизель: "По**сг**авленъ" (Поставленъ)
- 1901-02 SP p001 #16 Наяда и рыбакъ: "октябр**и** 10" and "**Вв**его—1 разъ"
- 1898-99 Moscow p001 #8 Наяда и рыбакъ: "1899 г.—г.—января 3" (doubled "г.—")
- 1893-94 Moscow p000 #11 Эсмеральда: "ноября 7 14 декабря 30" (comma and semicolon missing)
- Missing periods / dashes: 1893-94 Moscow #10 "1893 г —"; 1894-95 Moscow #5 "въ 4 д и 8"; 1895-96 Moscow p001 #8 "4 карт ,"; 1898-99 SP p001 #17 "Всего 1 разъ"; 1899-00 SP #21 "1900 г. апрѣля"; 1901-02 SP #9 "2 д, соч."
- Пахита, 1903-04 SP #17 and 1904-05 SP #20: the same damaged "а" in "Дельдевеза" in both years (entry wording identical; the type was probably reused)
- 1904-05 SP p001 #29 Фея куколъ: "сюжетъ **и.** Асрейтера", lowercase "и." for the initial "И." (Josef Hassreiter; RG confirmed)
- 1897-98 SP p. 32 #5 Конекъ-горбунокъ: the hyphen in the title printed as a short raised dot (faint/misprinted hyphen, RG confirmed)
- 1899-00 SP p000 #3 Волшебная флейта: "актѣ.," and "Всего—1 разъ,"; 1899-00 SP p001 Эсмеральда "Всего--7 разъ."

## BalletArtists ordinals printed oddly (added 2026-10-15, issue #154; stored verbatim)

- 1905-06 Moscow p. 51 no. 65: «Никитина **2 я**», no hyphen (every other ordinal on the page has one); stored «Никитина 2 я».
- 1909-10 Moscow p. 126 no. 76: «Шелепина**,** 1-я Вѣра Ивановна», comma before the ordinal (no. 77 prints «Шелепина 2-я,
  Александра Ивановна»); stored with the ordinal on the surname, «Шелепина 1-я», like every other entry.


## BalletArtists surnames misprinted (added 2026-10-18, issue #154 follow-up; stored as printed, RG)

- 1901-02 SP p. 79 no. 30: «К**щ**есинскій 2-й, Іосифъ Феликсовичъ», щ for ш, directly below no. 29 «Кшесинскій 1-й, Феликсъ
  Ивановичъ»; zoomed. Stored «Кщесинскій 2-й» (raw had «Кшесинскій», which is not what the page prints).
- 1890-91 SP p003 no. 64: «Легат**ь** 2-я, Вѣра Густавовна», soft sign where nos. 63 and 65 print «Легатъ»; zoomed, stored as printed.
- 1895-96 SP p008 no. 67: «Ти**м**омировъ 1-й, Владиміръ», for Тихомировъ (no. 68 prints «Тихомировъ 2-й»); zoomed, stored as printed.
- 1902-03 MSK p001 no. 26: «**Т**рекова 2-я, Елена Александровна», directly under no. 25 «Грекова 1-я»; zoomed, stored as printed.
- 1901-02 SP p000 no. 2: «Алекса**д**рова 2-я, Антонина Николаевна», н missing; zoomed, stored as printed (RG 2026-10-18; raw had «Александрова»).

## BalletArtists ordinals printed oddly, continued (added 2026-10-19, scan-read follow-ups; stored as printed, RG)

- No hyphen: 1892-93 MSK no. 58 «Смирновъ 2 й»; 1902-03 SP no. 30 «Ильина 1 я»; 1903-04 MSK no. 103 «Ячменева 2 я»;
  1904-05 SP no. 8 «Бакеркина 2 я»; 1906-07 SP no. 24 «Ивановъ 2 й» (gap very narrow); 1903-04 SP no. 90 «Ѳедоровъ 1 й». All zoomed.
- Comma before the ordinal (stored without the comma, like «Шелепина 1-я»): 1903-04 SP no. 20 «Голубева, 2-я, Антонина» (damaged Г);
  1905-06 MSK no. 31 «Козловъ, 2-й Алексѣй»; 1908-09 SP no. 71 «Федоровъ,1-й Владиміръ». All zoomed.

## M9 scan checks, 2026-10-19 -- print slips stored as printed

- 1902-03 SP BalletArtists p003 no. 60 «Мол**о**лова, Вѣра Владиміровна (съ 1 сентября 1893 г.)» for **Мосолова**: the entry is
  Мосолова, Вѣра Владиміровна (linked to her record 1773bf); zoomed. Stored as printed (raw had the misread «Молодова»).
- 1896-97 Administrators p001 «Съ 17 мая 1897 г. назначенъ помо**ш**-никомъ управляющаго Московскою Конторою» (Старженецкій-Лаппа):
  ш for щ; zoomed. Stored as printed.
- 1903-04 ProductionTeam p001 (p. 119) «1. **Каменскій**, Исаакъ Осиповичъ (съ 30 іюня 1881 г.) ... Переведенъ изъ Московскихъ къ
  Петербургскимъ театрамъ съ 20 іюля 1903 г.» for **Неменскій** (every other season); zoomed. Stored as printed; the row is linked to his record.
- 1910-11 Moscow Musicians p002 (p. 136): «**44.** Решке, Богумилъ Вильгельмовичъ (съ 17 сентября 1903 г.). Труба.» between nos. 73 and 75,
  for 74; zoomed. Stored as printed.

## Пуни scan check, 2026-10-21 -- print slip stored as printed

- 1908-09 SP BalletArtists p003 (page index 3) no. 75 «Пуни, Леонтина-**Кин**танція (съ 1 іюня 1903 г.)» for **Констанція**
  (every other season, 1903-04..1910-11, with the same start date); zoomed next to 1907-08 and 1909-10. Stored as printed.

## Repertoire, wrong work printed (RG ruling 2026-10-22, issue #157)

- **`repertoire_1907-08_p003` (printed p. 79), Большой matinee 16 Sep 1907: «Карменъ, бал.»** -- the Season Review (Moscow ballet, folio 154) gives «Жизель» that day, one of its four dates. RG ruled it a misprint. Stored as printed; the research layer shows Жизель.
  **Revised 2026-10-28 (RG):** the yearbook's «Списокъ пьесъ» lists the opera «Карменъ» that day, and the season totals agree; RG: "Carmen the opera was performed, and бал. was the slip." The slip is the genre «бал.», not the title; the research layer shows «Карменъ» [оп.] (#157).

## Season reviews, scan-confirmed 2026-10-26 -- probable slip in a title (stored as printed)

- **1903-04 SP Season Review, f. 115 (Кшесинская's farewell benefit, her list of parts): „Волшебное озеро“** -- read by Claude on the full-resolution scan; RG ruled it a slip for «Волшебное зеркало», **not «Лебединое озеро» (Swan Lake)**: the same list already names „Лебединое озеро“ separately, two titles earlier, so this phrase is not a repeat of it. «Волшебное зеркало» is otherwise missing from her list, though the BalletArtists spiski credit her «Волшебное зеркало: принцесса» in 1902-03 and 1903-04 (Маріинскій 9 Feb and 28 Dec 1903); no work «Волшебное озеро» exists. Probably the compositor blended the two titles. Stored as printed; the review mention is linked to Волшебное зеркало via `docs/eval/review_work_mention_links.csv` with this reasoning.

## Season Review year printed one too high (added 2026-10-26, #159)

- **`review_1901-02_SP_ballet_p023` (folio 189): «2-го января 1903 года, на сценѣ Маріинскаго театра, былъ данъ въ первый разъ въ сезонѣ (202-е представленіе) балетъ Сенъ-Жоржа и М. Петипа „Дочь Фараона“»** — should be 1902. Scan-read by Claude: the print clearly has «1903», and an earlier reader has pencilled a «2» over the «3» in this copy. The Repertoire has «Дочь Фараона» at the Маріинскій on 2 January 1902 and not on 2 January 1903 (the 1902-03 review has the 203rd performance on 19 January 1903). Stored as printed; the review readers ignore a printed year AFTER the season, so the cast and credits keep the season date 1902-01-02.

## 1890-91 season review: dates that disagree with the Repertoire (added 2026-10-27)

Read on the review scans and checked against the Repertoire table, which matches its own scan in every case:

- **p. 120:** opening «Жизнь за Царя» «шла 30-го сентября»; the next paragraph says «На слѣдующій день, 31-го августа».
  Should be 30 августа.
- **p. 133:** ballet season opened «3 сентября» with «Талисманъ»; Repertoire and ballet list: 2 Sept.
- **p. 180:** «Dora» revived «12 октября»; Repertoire: 13 Oct (a Saturday, the French first-night day the same page names).
  Same page: «Ménages parisiens» new «21 октября»; first printed 20 Oct.
- **p. 183:** «11-го февраля» twice (Никулина's guest night; first Russian «Ромео и Джульетта»); both 11 January.
- **p. 202:** «Гибель Фауста» «два раза (7 и 9 марта)»; Repertoire: 7 and 9 April.
- **Moscow ballet p. 237:** Бессонэ's debut «27 декабря»; Repertoire and ballet list: 26 Dec.

## 1892-93 SP ballet season review (added 2026-10-28)

- **`review_1892-93_SP_ballet_p019`:** Дель-Эра hired «съ 1 ноября 1893 г.»; she debuted 8 Nov 1892 and left 6 Feb 1893
  (Repertoire and the same review), so 1892. Read on the review image by Claude during the 1892-93 reconciliation.

## 1907-08 reconciliation (added 2026-10-28)

Read on the full-resolution scans by Claude during the blind column reads and the «Списокъ пьесъ» transcription; stored as printed.

- **Repertoire p. 89 (`repertoire_1907-08_p013`), Малый 4 Nov 1907: «Каринѳское чудо, тр.»** for «Коринѳское» (the play list and
  every other date print «Коринѳское»).
- **Repertoire p. 104, Alex 27 Jan 1908 «1399 р. 74 к.» and p. 84, Alex 17 Oct 1907 «6?7 р. 06 к.»:** broken sorts; 17 Oct cannot be read
  (stored 677).
- **«Списокъ пьесъ» 1907-08 (ProductionStats pp. 127-136):** Moscow opera «Сказаніе о невидимомъ градѣ Китежѣ…» «февраля 5, 18, 18, 21»
  with «Всего—5 разъ» (the Repertoire has 15, 18, 21 Feb and 16, 18 Apr, five in all; 5 Feb is «Вертеръ»; 15 Feb is the Салина farewell benefit); «Фра-Діаволо» «1908 г.—сентября 4…» for
  1907; French no. 31 «On n'oublie pas» and no. 35 «La rivale» «1908 г.—ноября» for 1907, no. 39 «Les Transatlantiques» «1907 г.—января» for
  1908; Moscow drama «Дѣльцы» dated 18 Jan 1908 (the Repertoire has «Ревизоръ» only) while «Молодежь» lacks 13 Jan; SP drama «Склепъ»
  «декабря 12, 18» for 12 and 28 Dec (18 Dec is «Доходы миссисъ Уорренъ» + «Великая тайна»; 28 Dec evening «Склепъ» + «Въ штатскомъ», which the list dates 28 Dec). RG agreed all of these are the list's slips, 2026-10-29.
- **Season totals p. 126, Moscow «Русскихъ драматическихъ … 181»:** the Repertoire and the play list have 213 Малый events, and the line's
  own receipts (190,634 р. 82 к.) cover all 213. RG 2026-10-28: too large to be a print slip; the count disagrees with the page itself,
  cause unknown (ledger 1907-08-04).

## 1895-96 Moscow ballet list and review: «Пробужденіе Флоры» dates (added 2026-10-28)

- **Ballet productions list (`balletproductions_1895-96_MSK_p001`):** «Исполненъ: 1896 г.—мая 2, 22.» The Repertoire (read blind on
  the scan) and the Moscow ballet review both have 3 May; 2 May is «Паяцы» + «Даита». The list's «2» is a slip for 3.
- **Moscow ballet review (`review_1895-96_MSK_ballet_p013`):** «Пробужденіе Флоры» «(3-го и 23-го мая)». The Repertoire scan (p. 26)
  and the list both have 22 May; 23 May is «Пиковая дама» and «Лючія» excerpts + «Прелестная жемчужина». The review's «23» is a slip
  for 22. Checked by Claude, 1895-96 reconciliation (ledger 1895-96-09, -10).
- **1907-08 ballet season reviews** (read on the review images and the Repertoire scans; the play list agrees with the Repertoire):
  SP f. 100 «Донъ Кихотъ» «въ утреннемъ спектаклѣ» 14 Nov 1907 (the evening). Moscow f. 153 «27-го сентября … «Лебединое озеро»» for
  23 Sep and «9-го марта … «Дочь фараона»» (Спящая красавица given); f. 155-156 the corps-de-ballet benefit («Баядерка», «Нуръ и
  Анитра») dated «1908 г. января 13-го» for 2 Dec 1907; f. 158 «ноября 7-го» «Спящая красавица» and «февраля 13-го» «Волшебное зеркало»
  (Золотая рыбка given both days); f. 160 «6-го декабря 1908 г.» for 1907.

## 1898-99 reconciliation (added 2026-10-28)

- **Repertoire p. 17 (`repertoire_1898-99_p015`), Большой 27 Nov 1898 «Карменъ»: «2923 р. 64 м.»** — a wrong sort («м»/«н») for «к.».
  Read on the scan during the blind column read; stored as 2923 р. 64 к.
- **Repertoire p. 21 (`repertoire_1898-99_p019`), Новый: «Вій, др. сказка»** — printed with і throughout the season; the extraction
  had «Вѣй» on 17, 28 and 30 Dec (corrected; not a print typo, recorded here because the spelling was checked on every page).

## 1904-05 reconciliation (added 2026-10-29)

- **SP ballet productions list, p. 139, «На перепутьи»:** «Исполненъ: 1904 г. — декабря 12, 17. 1905 г. — января 23; февраля 24.
  Всего — 4 раза.» 17 Dec at the Маріинскій is «Валкірія»; the ballet was given at the 27 Dec matinée (with «Пробужденіе Флоры», whose
  own entry has «декабря 27»). The list's own count of 4 and the SP review («23-го января дали въ 3-й разъ») agree with 27. RG
  2026-10-29: the list's slip, 17 for 27 (ledger 1904-05-17).
- **Repertoire 1904-05, title audit (2026-10-29; `docs/eval/scan_audit/1904-05_title_reads.csv`), all read by Claude at zoom:**
  Большой matinée 30 Dec 1904 (p. 111) **«Конскъ-Горбуновъ, бал.»** for «Конекъ-Горбунокъ»; Большой 25 Feb 1905, Гельцеръ
  benefit (p. 123) **«11-я карт. бал. Коневъ-Горбунокъ,»**; Новый matinée 1 Jan 1905 (p. 111) **«Женитьба, соверш, невѣр.
  событіе»** with a comma after «соверш»; Михайловскій 24 Feb 1905 (p. 122) **«Ou n'oublie pas, pièce nouv.»** for «On».
  All stored as printed; the research layer matches them to the intended works (`work_title_aliases.csv`,
  `work_excerpt_links.csv`). Worn type read as the letter present, not a typo: 7 Oct 1904 «Le nuage, c··m.», 7 Dec «Bellag·io».

## 1903-04 reconciliation (added 2026-10-29)
- **Repertoire, Большой, read by Claude at 3x on `ForUpload_1903-04_Repertoire.pdf`:** 14 Nov 1903 free matinée (p. 15)
  **«Пригалъ кавалеріи, бал.»** for «Привалъ» (the letter is a plain г, not a damaged в); 25 Jan 1904, Рославлева benefit
  (p. 27) **«Ваядерка, бал.»** for «Баядерка» (its В differs from the Б of «Бенефисъ» just above). Both stored as printed;
  the research layer aliases them to the intended works (`work_title_aliases.csv`, RG 2026-10-29). Not a typo: SP 4 Sep 1905
  «Ваядерка» was a misread of a printed «Баядерка», fixed in raw.
- **SP ballet productions list (p. 45) and the SP ballet review** both put «Волшебная флейта» on 30 Nov 1903; the Repertoire
  cell that night prints only «Фея куколъ, бал. / 2-е д. бал. Фіаметта.» Probably the Repertoire's omission (ledger 1903-04-14).
- **Stats page p. 40:** Moscow «Русскихъ оперныхъ въ Большомъ театрѣ» «341,255 р. 05 к.» is 11,700 р. more than the 135
  events' printed receipts (kopecks agree); «въ Новомъ театрѣ» «41,889 р. 32 к.» is exactly one cell (26 Oct «Галька»,
  825 р. 81 к.) short. RG read both 2026-10-29, as transcribed: the stats page's own (ledger 1903-04-10, -12).
- **1903-04 ballet season reviews: statements that disagree with the Repertoire and the ballet list** (read on the review images
  by Claude; the list and the Repertoire agree with each other every time; RG 2026-10-29: "they can be considered review slips";
  stored as printed; details `docs/eval/reconciliation/1903-04_review_{sp,msk}_ballet.csv`, ledger 1903-04-15, -16):
  - **SP, f. 121:** «Балетныхъ спектаклей … было 35 (одинъ изъ нихъ смѣшанный)»; the stats and the list have 49, the Repertoire 54
    with the charity bills, and the review's own per-ballet counts add to 50.
  - **SP:** «25-го ноября» «Дочь Фараона» for 23 Nov (25 Nov was «Валкирія»); «Волшебное зеркало» «три раза» (2: 28 Dec, 14 Apr);
    the season closed «для закрытія балетнаго сезона» on 2 May, but the last ballet was 6 May («Конекъ-Горбунокъ»).
  - **Moscow, f. 203:** «34 балетныхъ спектакля, изъ нихъ 1 смѣшанный»: the stats print 34 + 1 mixed.
  - **Moscow, f. 179:** 21 Sep «Лебединое озеро» for Рославлева's first appearance (21 Sep was «Донъ-Кихотъ»; first «Лебединое»
    5 Oct); 25 Sep «Донъ-Кихотъ» with Гельцеръ (25 Sep was «Евгеній Онѣгинъ»; «Донъ-Кихотъ» 21 Sep).
  - **Moscow, f. 199:** 14 Jan «Конекъ-Горбунокъ» for 11 Jan; 17 Jan «Донъ-Кихотъ» (dark; given 18 Jan).
  - **Moscow, 7 Dec, Гримальди benefit:** the review gives Acts 1-2 of «Золотая рыбка», the Repertoire and the list Acts 2-3.

## 1906-07 reconciliation (added 2026-10-30)

- **SP ballet review, f. 147: «Соляра—г. Гердъ»** (3 Sep 1906, «Баядерка»). Read by Claude at 500 dpi: the print has «Гердъ»,
  where the same page twice prints «Гердтъ» (those two were transcription slips, corrected in
  `docs/eval/review_text_corrections.csv`). Stored as printed.
- **1906-07 ballet season reviews: statements that disagree with the Repertoire** (read on the review images by Claude; the
  Repertoire agrees with the blind column read every time; RG has not yet ruled them review slips; details
  `docs/eval/reconciliation/1906-07_review_{sp,msk}_ballet.csv`, ledger 1906-07-17, -18):
  - **SP:** «Баядерка» «5-го ноября» for 15 Nov; «Корсаръ» 24 Jan «120-е представленіе» for the 20th; «Спящая красавица»
    30 Dec «въ 3-й разъ» for the 111th; «Коппелія» «47» on both 24 Sep and 22 Mar; «Ручей» 19 Nov «въ 11-й разъ … въ 10-й
    разъ по возобновленіи».
  - **Moscow, f. 232:** «8 го сентября дана была 1-я картина балета … «Конекъ Горбунокъ»» + «Два вора»: the Repertoire has
    them on 3 Sep evening, as the «6-я карт.».
  - **Moscow, f. 240:** «28-го февраля представленъ былъ во второй разъ … «Арлекинада»» for 28 Jan.
  - **Moscow, f. 245:** «въ нихъ поставлено 11 балетовъ», where the review itself names 12.
- **Repertoire title misprints, stored as printed since the 2026-10-30 title audit** (both read twice on the scan; the
  extraction had silently corrected them; aliased in `work_title_aliases.csv` so they count as the work): «Пиковая дамя»
  (Маріинскій 26 Dec 1906 evening, p. 106) for «Пиковая дама»; «4-е д. бал. Велшебное зеркало» (Большой 29 Apr 1907
  morning, p. 129) for «Волшебное». Also printed so and now stored so: «Le coeur d'Angélique com.» with no comma (23 Jan),
  «Paraître, piéce» (6 Dec), «Vous n'avez rien à declarer» (24 Jan), «Василиса Мелентьева. др.» (16 Oct).
- **Repertoire cells noted by the 2026-10-29 blind column read** (verbatim, each in the read's note column of
  `docs/eval/scan_audit/1906-07_scan_reads.csv`; not each re-read by the main session): «Пиковая дамя» (Маріинскій 26 Dec),
  «Велшебное зеркало» (Большой 29 Apr), «Авдокатъ Стенсгоръ» (Новый 3 Feb), «Безплатные спетакли» (Moscow banner 14 Nov),
  «Безплатный спектанль» (Alex 26 Nov), «Das aite Heim» (Alex 9 Apr), «Gomödie» (Alex 17 Mar), «6 Понед.» for Friday 6 Apr
  1907 (Moscow date column), receipts «701 г. 06 к.», «190 р. 98 р.», «433 к. 45 к.», «1041 и. 53 к.», «3067 к. 08 к.».

## 1901-02 reconciliation and title audit (added 2026-10-30)

All read on the full-resolution Repertoire scans (ForUpload_1901-02_Repertoire.pdf) or the list scan, checked by Claude; stored as
printed (`docs/eval/scan_audit/1901-02_title_reads.csv`).

- **`repertoire_1901-02_p024`, Михайловскій 24 Jan 1902: «M'amonr, com.»** for «M'amour» (n for u). Stored as printed; the alias in
  `work_title_aliases.csv` folds it into «M'amour» for matching (RG 2026-10-30).
- **`repertoire_1901-02_p018`, Михайловскій 28 Dec 1901: «Pour étre aimée, com.»**, acute for circumflex («être»).
- **`repertoire_1901-02_p025`, Новый 30 Jan 1902: «Дивертиссемемтъ»** (м for н) after «Коппелія». Stored as printed; aliased to
  «Дивертиссементъ» for matching (RG 2026-10-30).
- **`repertoire_1901-02_p008`, Михайловскій 25 Oct 1901: «Les jurons de CadiIlac»**, a capital I for the first l; the cell of 21 Oct
  prints «Cadillac».
- **`repertoire_1901-02_p006`, Маріинскій 15 Oct 1901: «Іоланта, оп. / Гензель и Грстель, оп.»** (р for е).
- **`repertoire_1901-02_p026`, Маріинскій 13 Feb 1902: «Раймонда, оп.»**, the ballet labelled opera (sole item, 2557 р. 95 к.);
  counted as ballet through `work_artform_overrides.csv`.
- **`repertoire_1901-02_p010`, 4 Nov 1901: «4 Воскрес-»**, the weekday cut with a hyphen (11 Nov prints «Воскрес.»).
- **Moscow ballet list, p. 54: «Лебединое озеро … 1901 г.—сентября 16, 21»**, «октября» dropped before 21; the Repertoire has the
  ballet on 21 Oct and opera on 21 Sep (RG 2026-10-30; `LIST_DATE_PRINT_TYPOS`).
- **The 1901-02 ballet reviews:** SP «2-го января 1903 года» for 1902 (a reader's pencil corrects the 3 on the copy); SP Сѣдова's
  first Медора «18-го февраля» (23 Feb); SP 24 Feb «Очарованный Лѣсъ» for «Оживленный садъ»; SP «во второй разъ» for third
  performances (4 and 11 Nov). Ledger 1901-02-17.

Read as broken type, not misprints (RG 2026-10-30): Малый 18 Jan «Иринипская» (RG reads «рининс»), 20 Apr Большой «Балстный»
(faint е), 9 Feb Маріинскій «Грсза» (faint е).
- 1895-96 SP BalletArtists p008 (p. 68) no. 67 «**Тимомировъ** 1-й, Владиміръ Михайловичъ (съ 1 іюня 1892 г.)» for Тихомировъ (no. 68 below
  prints «Тихомировъ 2-й, Сергѣй»); zoomed 2026-10-30. Stored as printed; the row is linked to his record.

## 1899-00 reconciliation and title audit (added 2026-10-30)

All read on the full-resolution Repertoire scans (ForUpload_1899-00_Repertoire.pdf) by the blind column read, a second blind read
and Claude; stored as printed (`docs/eval/scan_audit/1899-00_title_reads.csv`), each title aliased for matching in
`work_title_aliases.csv` (RG 2026-10-30: "Yes, apply").

- **`repertoire_1899-00_p002`, Михайловскій 22 Sep 1899: «Хоть тресни, а женнсь, ком.»** (н for и), after «Забава. др.» (a full
  stop for the comma).
- **`repertoire_1899-00_p005`, Малый 7 Oct 1899: «Джентльмэиъ, ком.»** (и for н; 28 Sep on the same page prints «Джентльмэнъ»).
- **`repertoire_1899-00_p014`, Александринскій 4 Dec 1899 (Galipaux): «Agence dramatiqus, scène.»** (s for e).
- **`repertoire_1899-00_p020`, Михайловскій 3 Jan 1900: «Colinete, pièce.»** (one t; «Colinette» on its other dates).
- **`repertoire_1899-00_p021`, Малый 9 Jan 1900: «Не отъ міра сего, сп.»**, the genre misprinted (п for ц); 16 Jan prints «сц.».
- **`repertoire_1899-00_p023`, Малый 18 Jan 1900: «Наванунѣ золотой свадьбы, шут.»** (в for к).
- **`repertoire_1899-00_p024`, Маріинскій 23 Jan 1900 morning: «Книзь Игорь, оп.»** (и for я).
- **`repertoire_1899-00_p028`, Александринскій 29 Feb 1900 (German troupe): «Weh dem der, Iügt, Lustspiel.»** (capital I for l).
- **`repertoire_1899-00_p036`, Александринскій 25 Apr 1900: «Татьяна Рѣпипа, ком.»** (п for н).
- **`repertoire_1899-00_p007`, Большой 10 Oct 1899: «Тщетная предосторожность, бал»**, no full stop after the genre.
- **Printed day numbers:** Moscow p. 29 «25 Понед.», «26 Вторн.» for 14, 15 Feb 1900 and p. 39 «9 Четвергъ.» for 4 May (already
  in `_MANUAL_DATE_OVERRIDES`; the p. 39 «Четвергь» variant there was the extraction's, removed).
- **The 1899-00 season reviews** (read on the images): SP p035 «Легатъ 5-й» read by RG as a 3 (corrected); SP p013 «Ивановъ 5-й»
  is a genuine 5 (the roster has Ивановъ 5-й, Иванъ Николаевичъ).

## 1900-01 reconciliation and title audit (added 2026-10-30)

All read on the full-resolution Repertoire scans (ForUpload_1900-01_Repertoire.pdf) by the blind column read, a second blind read
and, where doubtful, Claude; stored as printed (`docs/eval/scan_audit/1900-01_title_reads.csv`); titles aliased for matching in
`work_title_aliases.csv` (RG 2026-10-30: "Yes, apply them").

- **`repertoire_1900-01_p017`, Большой 6 Dec 1900 (free student matinée): «Жизнь аз Царя, оп.»** (letters swapped).
- **`repertoire_1900-01_p014`, Александринскій 30 Nov 1900 (Аполлонскій benefit): «Трагедія о Гамлстѣ, принцѣ Датскомъ.»** (с for е).
- **`repertoire_1900-01_p014`, Михайловскій 26 Nov 1900 morning: «Le Misantrope, com.»** (no h).
- **`repertoire_1900-01_p010`, Михайловскій 12 Nov 1900: «Trois femmes ponr un mari, com.»** (n for u).
- **`repertoire_1900-01_p028`, Михайловскій 2 Mar 1901 (Barety benefit): «Rosalie com.»** (no comma) and **«Les éléves de Dupré, ballet.»**
  (acute for grave).
- **`repertoire_1900-01_p028`, Александринскій 11, 12 Mar 1901 (German troupe): «Die Zwillingschwester, Lustspiel.»** (one s; p. 32
  prints «Zwillingsschwester»).
- **Genres:** «Снѣгурочка, весенная сказка,» (Новый 10 Feb 1901, p027; trailing comma); «Буреломъ, цьеса.» (Михайловскій 27 Nov 1900,
  p014); «Abschied vom Regiment, Schausptel.» (Александринскій 17 Mar 1901, p030); «Le député Leveau, piecè.» (Михайловскій 15 Apr 1901,
  p034).
- **`repertoire_1900-01_p035`, Большой 22 Apr 1901: «2-я карт. 2.го д. бал. Звѣзды.»** (a full stop for the hyphen; linked to
  «Звѣзды» in `work_excerpt_links.csv`).
- **«вартина» (Малый 30 Jan 1901, above) re-confirmed:** two blind readers took it for «картина»/«еартина»; at full resolution the letter
  has a straight stem and two bowls, a в.
- **The SP ballet list, p. 46: «Маркитантка … февраля 4, 11. Всего—2 раза»**: 11 Feb 1901 was the corps de ballet benefit (no
  «Маркитантка»; Repertoire p. 28 and the review agree). A slip in the list's dates.
- **The 1900-01 season reviews:** SP ballet «58 балетныхъ спектаклей» (its own per-title sum; 54 events); Moscow ballet «13-го декабря»
  for the 6 Dec «Донъ-Кихотъ» revival (its own p. 263 gives 6 Dec); Moscow opera 15 Dec for 17 Dec (Майна, «Трубадуръ») and 10 Apr for
  13 Apr (orchestra's «Борисъ Годуновъ»). Read on the scans by the review checkers.

## Person audit M8: probable start-date slip (added 2026-10-30)

- **Логиновъ, Сергѣй Андреевичъ, SP Musicians 1904-05 (no. 72, p. 32) and 1905-06 (no. 69, p. 29): «(съ 1 сентября 1894 г.). Труба.»**
  PROBABLE slip for 1904, not certain (RG 2026-10-30: "a reasonable assumption"): he is in no SP list before 1904-05, and the Moscow
  lists 1905-06..1910-11 print «съ 1 сентября 1904 г.». Zoomed 2026-10-30. Stored as printed; reading in `research.person_tenure_note`
  and `uncertain_person_identities.md` #46.
- **Цыбинъ, Moscow Musicians 1900-01 (no. 100, p. 122) onward: «Владиміръ Николаевичъ» for «Николай Михайловичъ» (1896-97..1899-00).**
  PROBABLE copying slip from the line above: «Ходаровскій, Владиміръ Николаевичъ», horn, printed directly above him 1898-99..1900-01;
  repeated in every later list, Moscow and SP. Which name is right is open. Zoomed 2026-10-30; merged; `uncertain_person_identities.md` #47.
  RG 2026-10-30: slips like this come from how human cognition works when copying long lists by hand.

## BalletArtists tally, probable slip (added 2026-10-30, corpus-wide tally check)

- **Рябцовъ, Владиміръ Александровичъ, Moscow BalletArtists 1901-02 (no. 56, p. 118): «Въ 9 балетахъ — 29; въ 20 операхъ — 9;
  въ дивертиссементахъ—9. Всего—47 разъ.»** The tally adds up (29+9+9=47), but nine performances cannot span twenty operas.
  PROBABLE slip for «2 операхъ», NOT confirmed (RG 2026-10-30): the «20» is crisp on the full-resolution scan (zoomed by Claude).
  Stored as printed. The stored opera count had been an extraction misread («—3»), fixed the same day
  (`docs/eval/raw_fix_ryabtsov_tally_2026-10-30.py`).

## 1908-09 BalletArtists tally sentences (added 2026-10-30; stored as printed)

Found while all 16 pages' italic «Всего» lines were read on the scans (four reader agents; the two marked † re-read by Claude).
The rest are the readers' readings, NOT yet re-read by Claude.

- **SP p008 no. 73 Фокинъ: «въ 7 балетахь—17 разъ»**, soft sign ь, distinct from the ъ of «разъ» (zoomed by the reader). Stored «балетахь».
- **MSK p004 no. 3 Барановъ: «въ 1 оперѣ—1 разъ»**, though his only role is in «Жизель» (крестьянинъ—1).
- **Totals that disagree with the roles listed** (counts read as printed): MSK p002 no. 47 Мендесъ «въ 15 балетахъ—16 разъ», three
  ballets listed (11 times); MSK p006 Чудиновъ 1-й «въ 11 балетахъ», six listed; SP p006 no. 36 Лопуховъ «въ 2 балетахъ—2 раза»,
  one listed; SP p007 no. 48 «въ 7 операхъ—22 раза», ballet roles only.
- **Bare tally without «въ»:** SP p005 no. 11 Бочаровъ 2-й «Всего—1 балетѣ—6 разъ»; MSK p002 no. 42 Ларіонова «Всего—1 балетѣ—2 раза».
- **Names and headings:** SP p002 «Ніясинская» (for Нижинская); MSK p006 no. 46 Рябцевъ «съ 1 сентяяря 1898 г.» †;
  MSK p004 no. 10 Гавриловъ «Алексанпръ»; SP p003 Пороховникова numbered «60.» where 70 belongs; MSK p004 no. 19 Ивановъ 2-й
  «съ свитѣ хана»; MSK p005 Никольскій, a stray dot before «Всего».

## BalletArtists totals the extraction had silently corrected (added 2026-10-30; now stored as printed)

- **1907-08 SP p003 no. 68 Николаидисъ: «Въ 6 балетахъ — 18; въ 3 операхъ — 6. Всего—18 разъ.»** (18+6=24). Read by Claude and a blind reader.
- **1895-96 MSK p004 Артисты no. 7 Брыкинъ: «… въ 1 драмѣ—1. Всего—56 разъ.»** (34+31+1=66). Clear «56» at zoom (Claude).
Both are in `credit_totals_scan_verified.csv`. Other slips the 2026-10-30 readers noted, NOT re-read by Claude:
1902-03 MSK p005 Бакинъ 3-й (parts 75, total 76) and Брыкинъ 2-й (72 / 73); 1903-04 SP Трефилова (roles 23, tally 25);
1907-08 SP Трефилова «6ѣлая кошечка» (figure 6 for б); 1893-94 SP no. 97 surname printed «Петерсъ» (stored «Петеръ»).
- **Recurring start-date slips, found by `research.person_tenure` (2026-10-30, scan-read):** Трефилова, Вѣра Ивановна, SP BalletArtists,
  «съ 1 іюня 1895 г.» in 11 seasons (1895-96..1907-08 except 1904-05) for 1894 (Graduates 1893-94: class of spring 1894, «съ 1-го іюня
  1894 года»); Сигуля, Александръ, Moscow BalletArtists, «съ 1 сентября 1891 г.» in 1900-01, 1901-02, 1903-04, 1905-06, 1906-07 for 1899
  (Graduates 1898-99); Романова, Ольга Кондратьевна, Moscow 1908-09 «и съ 1 марта 1899 г.» for 1889. Patronymic variants printed one
  season only: «Трефилова, Вѣра Александровна» (1901-02), «Сигуля, Александръ Макарычъ» (1908-09). Stored as printed.

## BalletArtists tally lines, scan-confirmed 2026-10-30 (Claude; stored as printed)

- **«въ» misprinted** (all zoomed): 1893-94 SP no. 45 Пащенко 1-й «съ 6 операхъ»; 1899-00 MSK no. 24 Грачевская 2-я «дъ 1
  дивертиссементѣ»; 1909-10 SP no. 17 Гончаровъ 1-й «Съ 6 балетахъ»; 1910-11 MSK no. 33 Иванова 1-я «Вь 6 балетахъ»; 1910-11 SP
  no. 55 Прохоровъ «Вд балетахъ».
- **1910-11 MSK no. 54 Никитина 1-я: «Въ 1  балетахъ—34; въ 4 операхъ—26. Всего— разъ.»** A gap after the 1 (a dropped digit?)
  and no total at all; 34+26=60.
- **1910-11 SP no. 18 Гончарова: «Всего—4 | 66 разъ.»** A stray «4» at the line end before the total on the next line (39+27=66).
- **Муромская, SP BalletArtists 1907-08 (no. 63, p003): «Лидія Николаевна» for «Марія Николаевна»** (every other season). Zoomed
  2026-10-30; merged. Possible copying sources: «Нестеровская 1-я, Лидія» two lines below; «Свирская, Лидія Николаевна» in the same list.
- **Нижинская, SP BalletArtists 1908-09 (no. 63, p002, p. 91): «Ніясинская, Бронислава Фоминична»** (every other season «Нижинская»).
  Zoomed 2026-10-30. The extraction had stored «Нижинская»; raw restored to the print (RG), still linked to her record.

## 1902-03 reconciliation (added 2026-10-31)

- **Михайловскій 7 Oct 1902, «Да здравствуетъ жизнь»: «105 р. 25 к.»**, an empty slot one digit wide before «р.» (p. 6 of the
  Repertoire, `repertoire_1902-03_p004`; crops `scan_audit/1902-03_rg_mikh_7oct.png`, `…_wide.png`). The units digit did not
  print (RG 2026-10-31: definitely a dropped digit). It is inferred as **3** from the stats page: the Михайловскій line is
  948.00 р. above the Repertoire, with counts and kopecks agreeing, and 105X − 105 = 945 + X. Stored as printed (105.25). Revisable
  if RG's look at the volume or the HathiTrust scan shows the digit (reconciliation ledger 1902-03-08).
- **1902-03 title audit (2026-10-31; `scan_audit/1902-03_title_reads.csv`, two readers, the second blind; stored as printed, RG "Yes, apply
  all 34"):** Малый 24 Oct «Женская логика (Мнссъ Гоббсъ)»; Малый 25 Oct «Сильные п слабыс»; Новый 2 Jan matinée «Бѣдность пе порокъ»;
  Большой 11 Apr «Морякъ Скпталецъ»; Большой 27 Apr «1-е д. бал. Конекъ-Горбунокч»; Новый 23 Oct «Дивертиссемемтъ» (as in 1901-02);
  Новый 23 Oct «Клоринда. бал.» (stop for comma); Александринскій 31 Dec «Воспитателъ Флаксманъ» (ъ for ь); Михайловскій 14 Nov
  «De 1 h., à 3 h., ccm.»; 29 Dec «Don Juan d'Antriche»; 19 Jan «Les deux écolés»; 26 Jan matinée «Le depit amoureux» and «Les
  précieuses riducules». The Moscow columns print «Воспитатель Флахсманъ» throughout, the SP columns «Флаксманъ».

## BalletArtists tally totals, copied-tally sweep digit reads (added 2026-10-31; Claude, stored as printed)

The extraction had "corrected" each of these to the sum of the parts; restored to the print (`raw_fix_sweep_digit_reads_2026-10-31.py`):
- 1898-99 MSK no. 52 Куршинская: «Всего—80 разъ» (58+27+1=86).
- 1900-01 SP no. 40 Масловъ: «Всего—98 разъ» (61+30+5=96).
- 1905-06 MSK no. 20 Домашевъ: «Всего — 22 раза» (19+4=23).
- 1907-08 MSK no. 15 Голубинъ 1-й: «Всего—15 разъ» (14+8=22).
- 1901-02 SP no. 82 Ѳедоровъ 2-й: «Всего— разъ», no number printed (60+11=71), like 1910-11 MSK Никитина 1-я.
Surnames printed differently from the store (logged, not changed): 1900-01 SP no. 58 «Плессюкъ» (stored Плесскій); 1904-05 SP no. 39
«Лазуко» (stored Лазукко).

## BalletArtists tallies transcribed 2026-10-31 (two blind readers + Claude; stored as printed)

- 1891-92 MSK no. 35 Манохинъ: «Дочь фараопа» (п for н). 1905-06 SP no. 22 Григорьевъ: «герцогь» (ь for ъ).
- Missing dashes: 1895-96 SP no. 64 Татариновъ «Въ 10 балетахъ 37»; 1905-06 SP no. 23 Дмитріевъ «Всего 48 разъ».
- Role spelled two ways on one page: 1905-06 SP «Топорагва» (no. 15) and «Толорагва» (no. 32), Баядерка.
- 1891-92 MSK no. 58 Татариновъ: a comma, not a semicolon, after «Донъ-Кихотъ (Санхо-Панса—2)».

## BalletArtists name leads, scan-confirmed 2026-11-01 (Claude; stored as printed)

- 1895-96 SP no. 67 «Тимомировъ 1-й, Владиміръ Михайловичъ» (every other season Тихомировъ).
- 1901-02 SP no. 30 «Кщесинскій 2-й, Іосифъ Феликсовичъ» (щ; no. 29 above it prints «Кшесинскій 1-й»).
- Probable compilers' slip, not confirmed: Moscow Артисты no. 1 Бакинъ 1-й and Гетцманъ print identical tallies in two seasons --
  1897-98 «Въ 16 балетахъ—69; въ 22 операхъ—112; въ 1 драмѣ—1. Всего—182 раза» (pp. 96, 97); 1899-00 «Въ 13 балетахъ—81; въ 22
  операхъ—101; въ 2 драмахъ—3; въ 1 дивертиссементѣ—1. Всего—186 разъ» (pp. 115, 116). Stored as printed for both.

## «Петина» for «Петипа» in the season reviews (added 2026-11-01; checked by Claude on the scans; stored as printed)

- **1903-04 SP ballet review, folio 109** («Привалъ кавалеріи», Danse des husards): «г-жа М. Петина, Бекефи». The fourth letter
  has a mid crossbar (н); four lines above, «Маріи—г-жа М. Петипа» has a clear п. Crops
  `scan_audit/1903-04_rg_review_sp_ballet_f109_petina.png`, `…_petipa_above.png`.
- **1904-05 Moscow ballet review, folio 195** (28 Nov «Донъ-Кихотъ»): «…въ 7-ми картинахъ М. И. Петина, музыка Минкуса». Mid
  crossbar (н); lower on the page «театровъ М. И. Петипа» has п. Crops `scan_audit/1904-05_rg_review_msk_ballet_f195_petina.png`,
  `…_petipa_below.png`.
(The 1902-03 folio 161 «Петина» ×2 and 1902-03 SP opera folio 137 were transcription slips, the print has «Петипа»: corrected.
1904-05 Moscow folio 202 «М. И. Петина» was also a transcription slip: the print reads «Петипа», crop
`scan_audit/1904-05_rg_review_msk_ballet_f202_petipa.png`; corrected 2026-11-01, RG.)

## Three surname/patronymic slips in the 1908-09 ballet lists (added 2026-11-03; checked by Claude on the scans; stored as printed)

Each is the same person as in the other volumes (same number position, start date and service history) and is linked to that
person; raw keeps the print.
- **Moscow p.118 no. 41:** «Куришенская, Александра Вильгельмовна (съ 1 сентября 1897 г.)» -- every other volume 1900-01..1909-10
  prints «Куршинская, Александра Васильевна», same start. Crop `scan_audit/1908-09_balletartists_MSK_p118_no41_kurishenskaya.png`.
- **Moscow p.121 no. 42:** «Поповъ, Александръ Викторовичъ (съ 1 октября 1895 г. по 6 ноября 1898 г. и съ 1 сентября 1901 г.)» --
  «Пановъ» in 1901-02..1909-10 with the same broken service. Crop `scan_audit/1908-09_balletartists_MSK_p121_no42_popov.png`.
- **Petersburg p.95 no. 62:** «Романовъ, Викторъ Павловичъ (съ 1 іюня 1903 г.)» -- «Рахмановъ 2-й, Викторъ Павловичъ» 1903-04..1906-07,
  same start (Рахмановъ 1-й, Сергѣй Павловичъ, left 1 Feb 1908). Crop `scan_audit/1908-09_balletartists_SP_p95_no62_romanov.png`.

## «М. М. Петипа» for the ballet master (added 2026-11-03; checked by Claude on the scan; stored as printed)

- **1900-01 SP ballet review, p.154** («Синяя борода»): «постановка принадлежитъ балетмейстеру М. М. Петипа». The ballet master is Маріусъ
  Ивановичъ (М. И.); Марія Маріусовна was a dancer. Text kept as printed; the review mention is linked to Маріусъ
  (docs/eval/review_mention_links.csv). Crop `scan_audit/1900-01_review_SP_ballet_p154_MM_Petipa_stager.png`.

## «сентябри» for «сентября» in a productions list (added 2026-11-04; checked by a Claude helper on the scan, zoomed)

- **1901-02 Moscow ballet productions list, p.54 no. 3** («Донъ-Кихотъ Ламанчскій»): «Исполненъ: 1901 г. — сентябри 9; октября 7;
  ноября 4, 14. Всего—4 раза.» Month genitive misprinted. Crop `scan_audit/1901-02_balletproductions_MSK_p54_no3_sentyabri.png`.

## «Ломанчскій» for «Ламанчскій» in the Repertoire (added 2026-11-04; blind read by a Claude helper on the scan)

- **1908-09 Moscow Repertoire, p.25, 21 Dec 1908 evening, Большой:** «Донъ Кихотъ Ломанчскій, бал.» -- the print has «о». Stored as
  printed; the title is folded into «Донъ-Кихотъ» in the research layer. Crop in the 2026-11-04 title check (query_log.md).

## «Сцепа» for «Сцена» in the Repertoire (added 2026-11-04; scan read by Claude; raw restored to the print)

- **1892-93 SP Repertoire, p.18 (repertoire_1892-93_pair018), 7 Feb 1893 morning, Маріинскій:** «Сцепа изъ бал. Корсаръ.» -- п set for н,
  like «Паяда» for «Наяда». Compared on the same page with the н of «Маріинскій», «Кандавлъ», «Русланъ», «Демонъ» (mid bar) and the п of
  «оп.», «Коппелія» (top bar). The extraction had silently stored «Сцена»; raw now keeps «Сцепа» (docs/eval/title_fixes_2026-11-04/).
  Matching: alias in work_title_aliases.csv (same excerpt work id) + hand link to «Корсаръ» in work_excerpt_links.csv. Crop
  `scan_audit/1892-93_repertoire_SP_p18_1893-02-07_scepa.png`.
- **1904-05 Moscow Repertoire, p.101:** «23 Пятница.» printed where 5 Nov 1904 belongs (already handled: research.event.date 1904-11-05,
  `corrected_manual`, known_issues.md #151; raw keeps «23»). Re-seen 2026-11-04 during the ballet-slide title check; no change needed.

## «Велшебное» for «Волшебное» in the Repertoire (added 2026-11-06; blind read by a Claude helper on the scan)

- **1906-07 Moscow Repertoire, p.129, 29 Apr 1907 morning, Большой:** «4-е д. бал. Велшебное зеркало.» -- е for о (its crossbar and open
  side match the е of «-ное», not the round о beside it). Raw already keeps the print; the excerpt is linked to «Волшебное зеркало».
  Crop `scan_audit/1906-07_repertoire_MSK_p129_1907-04-29_velshebnoe.png`.

## «Basazzade» and «Glassetten-märchen» in German titles (added 2026-11-06; scan read by Claude; raw keeps the print; RG ruled both slips)

- **1904-05 SP Repertoire, p.124 (repertoire_1904-05_p034), Александринскій 10-13 Mar 1905 (German guests):** «Colombine, Basazzade.»
  four times -- s for j; the genre is the German «Bajazzade» (a clown-play, from «Bajazzo»), as the 1909-10 Михайловскій printings
  (17-19 Mar 1910, p.44) set it. RG 2026-11-06: a print slip; research.work «Colombine» takes genre «Bajazzade».
- **1905-06 SP Repertoire, p.118 (repertoire_1905-06_p034), Александринскій 2-3 Mar 1906 (German guests):** «Und Pippa tanzt! ein
  Glassetten-märchen.» twice, for Hauptmann's «Ein Glashüttenmärchen». The extraction had also dropped one s («Glasettenmärchen»); raw
  now keeps the print's double s (docs/eval/raw_fix_pippa_glassetten_2026-11-06.py). RG 2026-11-06: a print slip; research.work «Und
  Pippa tanzt!» takes genre «ein Glashüttenmärchen».

## «Петипа 1» for «Петипа 2» in a Season Review cast, probable (added 2026-11-07; scan read by Claude; NOT confirmed)

- **1905-06 SP Season Review, p.128 (review_1905-06_SP_ballet_p002), «Испытаніе Дамиса», «20-го сентября»:** «графини Люсинды—г-жа
  Петипа 1». The staff lists credit «Петипа 2-я, Надежда» with «графиня Люсинда» once in 1904-05 and once in 1905-06, and Марія
  (1-я) never; her only «Испытаніе Дамиса» role is Изабелла (1899-00). RG 2026-11-07: link to Надежда as a probable print slip.
  The review's date is also off: the Repertoire gives the ballet on 28 Sept 1905 and 3 Apr 1906, not 20 Sept.

## «Королева—г. М. Петипа»: a man's honorific on a woman's role, NOT confirmed as a slip (added 2026-11-07; scan read by Claude)

- **1902-03 SP Season Review, p.155 (review_1902-03_SP_ballet_p013), «Волшебное зеркало»:** «Король—г. П. Гердтъ; Королева—г. М.
  Петипа;» -- the print has «г.». RG 2026-11-07: men not uncommonly played character women's roles, so «г.» is not to be called an
  error. Linked to Петипа 1-я, Марія on other evidence: the 1902-03 staff list credits only her with «Волшебное зеркало — королева»
  (×1), and no male Petipa danced in 1902-03. Possibly the «г.» carries over from «Король—г.» just before; left open.

## «г. И. Петипа» for the ballet master (added 2026-11-07; scan read by Claude)

- **1905-06 SP Season Review, p.134 (review_1905-06_SP_ballet_p008), «Тщетная предосторожность», 15 Jan 1906:** «Поставленъ
  балетмейстеромъ г. И. Петипа, солистомъ Его Величества, и Л. Ивановымъ». The 1904-05 review of the same ballet prints «г. М. Петипа»
  in the same sentence; no Petipa with «И.» is on any staff list. «И» for «М» (or his patronymic initial set alone). Linked to Marius
  (RG 2026-11-07).

## Repertoire 1911-12, scan sweep 2026-11-11 (issue #163; read by Claude helpers on the scans, zoomed; raw keeps the print)

Dates and headers:
- `repertoire_1911-12_p040` (printed p. 41), page header «24 февраля. 1912 г. 4 февраля.» -- the end month should be марта (the table runs to 4 March; p. 40 prints «4 марта.»). Handled in `parse_and_validate._PAGE_HEADER_MONTH_SWAP_FIX`.
- `repertoire_1911-12_p049` (printed p. 50), date column «81 Среда.» between «17 Вторн.» and «19 Четвергъ.» -- transposed 18 (zoomed by Claude too). `_MANUAL_DATE_OVERRIDES` -> 18 Apr 1912.

Titles and words:
- «ВВЧЕРЪ.» for «ВЕЧЕРЪ.», session label (p020, Большой, 27 Nov 1911; blind audit 2026-11-12).
- «Псковитяака, оп.» for Псковитянка (Большой 15 Dec 1911, p. 25): a printed а for н; RG confirmed 2026-11-12, stored as printed, aliased for matching.
- «ВВЕЧЕРЪ.» (doubled В), Маріинскій session labels 25 Sep, 2 Oct and 11 Dec 1911; «Раймонда, 6ал.» (б printed like the digit 6), Маріинскій 14 Dec 1911 (blind column reads 2026-11-12).
- «Снѣгурочкз» (p003, 12 Sep 1911; RG 2026-11-12 on the zoom: "definitely a typo" -- stored as printed, aliased to «Снѣгурочка»); «Грова, др.» for Гроза (p010 Малый, 16 Oct; RG 2026-11-12: "a misprinted з" -- raw stores the intended «Гроза», docs/eval/reconciliation/fix_1911_12_groza.py); «Спектакль дли учащейся молодежи.» (p010 Большой, 16 Oct); «Лоэнгрииъ, оп.» (p016 Большой, 14 Nov; RG 2026-11-12 on the zoom: "confirming «Лоэнгрииъ» is a typo" -- stored as printed, aliased to «Лоэнгринъ»).
- «Ровизоръ, ориг. ком.» (p051 Александринскій, 24 Apr 1912; RG 2026-11-12 on the zoom: typo -- stored as printed, aliased to «Ревизоръ»); «Вишневым садъ» (p051 Михайловскій, 23 Apr evening; RG 2026-11-12 on the zoom: "definitely a typo" -- stored as printed, aliased to «Вишневый садъ»).
- «Герцогиня Паддуанская» with a double д throughout (p038, p040, p042, p046, p048, p052); «Гарцогиня» (p040, 24 Feb; RG 2026-11-12 on the zoom: typo -- stored as printed, aliased), «Герцогина» (p042, 6 Mar; RG 2026-11-12: typo, aliased), «Герцогиня Паддуанскяя» (p050, 19 Apr; «Паддуанскяя» printed, the «о» of Герцогиня broken -- RG 2026-11-12).
- «Убѣжденіе г-жи Обрэ, ком.» (p042 Малый, 5 Mar 1912) for «Убѣжденія» (8, 12 Mar): RG 2026-11-12 on the zoom: typo -- stored as printed, aliased.
- French/German at the Михайловскій: «Le vogage de Monsieur Perrichon» (p027, p029; all five January printings; RG 2026-11-12: typo, aliased to «Le voyage…»); «Le jeu de la morale et du hasard» (p031; probably for l'amour); «Le bois saeré» (p005; RG 2026-11-12: typo, aliased to «Le bois sacré»); «L'épéron» / «L'épèron» (p007 / p009); «Liebesdrame» (p043).

Receipts (research-layer values staged in `outputs/repertoire_1911-12/receipts_print_typos_1911-12_pending.csv`, to go into `pipeline/research_corrections/receipts_print_typos.csv` when 1911-12 is promoted):
- «816 г. 50 к.» (p005 Михайловскій, 27 Sep 1911): г. for the rubles marker.
- «2667 р. 78 р.» (p005 Маріинскій, 25 Sep morning): р. for the kopecks marker.
- «1690 р. — в.» (p031 Михайловскій, 17 Jan 1912): в. for к.
- About a dozen commas printed for periods after р or к («242 р, 25 к.», «2558 р. 65 к,» ...), and «1748 р. -- к.» (p035).

## «Рановины» for «Раковины» in the 1896 coronation programme (added 2026-11-23; checked by Claude on the scan, zoomed)

Not a Yearbook: RGIA Ф. 497 оп. 18 д. 1420, the printed programme for the Большой театр gala of 17 May 1896 («Жемчужина»). PDF p. 28, «Танцовать будутъ», no. 3 «Combat des coraux et des métaux»: the bold group heading prints «Рановины» (н for к) before the list «г-жи Скорсюкъ, Востокова …». Same group is «Раковины» in the apotheosis list (pp. 29-31). Kept as printed in docs/rgia/dela/1420.jsonl.

## Wrong years in dates, three volumes (added 2026-11-24; checked by Claude on the scans, each against the Repertoire)

- 1901-02 SP ballet review (p. 189): «2-го января 1903 года, на сценѣ Маріинскаго театра, былъ данъ въ первый разъ въ сезонѣ … „Дочь Фараона“» -- the Repertoire has «Дочь Фараона» at the Маріинскій on 2 January 1902.
- 1910-11 SP opera review (p. 120): «Капитанская дочка» Кюи «впервые поставленная на Маріинской сценѣ 14 февраля 1910 г. въ прощальный бенефисъ … О. О. Палечека» -- the Repertoire has the benefit on 14 February 1911.
- 1909-10 season statistics (p. 58): «11 января 1909 г.—50-ти лѣтіе музык. дѣятельности Ц. А. Кюи» (Repertoire: 11 January 1910, Маріинскій) and, on the same page, Moscow «10 января 1909 г.—бенефисъ кордебалета» (Repertoire: 10 January 1910, Большой). The compositor set the previous year in January dates twice on one page.

- **1914 VII (1913-14 Obituaries), p. 157, Григорьевъ А. А.:** «родившагося 1882 г.» for 1822 (the same sentence marks 50 years since his death in 1864). Read on the scan by Claude, 2026-11-25; kept as printed in `docs/jubilees_obituaries/`.

- **1911-12 Moscow BalletArtists roster, p. 127, no. 5:** «Булгаковъ, Александръ Дмитріевичъ» for Алексѣй Дмитріевичъ. Read on the scan by Claude, 2026-11-25. This is an inference, not a reading: the same start date «съ 1 іюня 1889 г.» as Алексѣй's SP record, no Александръ Булгаковъ on any list before, and the 1914 VII jubilee (p. 143) names Алексѣй Дмитріевичъ as the Moscow régisseur. RG merged the two records on 2026-11-25. Kept as printed in raw.

## Repertoire 1912-13, scan sweep 2026-11-25 (issue #164; read by Claude helpers on the scans, zoomed; raw keeps the print; NOT yet seen by RG)

- Titles and notes: «Спектакль лля учащейся молодежи.» (p017 Маріинскій, 18 Nov 1912); «Заложники живни» (p019, 27 Nov); «Севильскій, цирульникъ, оп.» (p011, 14 Oct) and «Севильскій цирюльликъ» (p029); «Пробужденный Римъ» (p034 Малый, 24 Jan 1913); «Конекъ.Горбунокъ» (p039); «300-лѣтнягго» (p040 Малый, 22 Feb, the Romanov tercentenary programme); «Литература, хом.» (p024); «Хованщина,, оп.» and «Исторія одного, брака» (p026); «русихъ оперныхъ» (p055 Маріинскій, 30 Apr); «Перъ Гюитъ» (p055 Михайловскій, 26 Apr); «Дивертиссеметъ (Etudes).» (p056 Большой, 28 Apr); «еснователя» (p049 Маріинскій); «Золото Рейна, ком.» (p042 Большой) -- the opera printed with the comedy genre; «Дочь фараона, оп.» (p038 Большой, 17 Feb) -- the ballet printed with the opera genre.
- Date column: «7 Пснед.» (p029); «УТГО.» for УТРО (p008).
- French/German at the Михайловскій: «Ganeffonntaine» (p021, 1 Dec); «Le femme X....» (p025, 23 Dec; «La femme» on 26-27 Dec); «Le bourgois gentilhomme» (p017); «Les Ingrâts» (p017, p019); «Tais-toi mon, coeur» (p031); «Der Mtttwoch», «Der Mittwoeh», «Sehauspiel.» (p047); «Lustsjiul», «Lustschiel.», «Lustspied.» (p049).
- Receipts: «1133 р. 94 р.» (p015-p020 batch, р. for к.); «1036 р: 14 к.» (colon); commas for periods («3595 р, 05 к.», «4379 р, 40 к.», «1571 р, 45 к.», «1727 р, 65 к.»); a missing period after р. or к. on about a dozen others.
- Wrong fount: «Kammermusiк, Lustspied.» (p049 Михайловскій, 4 Apr 1913): the last letter of Kammermusik is a Cyrillic-shaped x-height к (3 Apr prints a Latin k). Found by the D3 blind column reads 2026-11-26; RG 2026-11-26: "store cyrillic к in raw, use latin in research" -- raw keeps к (`docs/eval/reconciliation/fix_1912_13_kammermusik.py`), aliased to «Kammermusik».

## Review dates that disagree with the Repertoire, seasons the reconciliation did not cover (added 2026-11-30)

Found by the sweep of every review date (`docs/eval/review_dates_2026-11-30/`): each review date read blind on the review
scan (printed as transcribed) and the Repertoire read on its own page. Stored as printed (RG: "Yes, test and apply").

- **1893-94 SP ballet review, f. 230:** «Балетный сезонъ открылся 3-го сентября … «Щелкунчикъ»»; the Repertoire prints
  «Щелкунчикъ» + «Волшебная флейта» on 5 Sep (Sunday); 3 Sep is «Фаустъ», 4 Sep has no row.
- **1894-95 Moscow ballet review, f. 315:** «6-го февраля, въ бенефисъ г-жи Калмыковой, состоялось возобновленіе балета
  «Катарина»»; the Repertoire prints the benefit on 5 Feb (Sunday evening, Большой); 6 Feb is «Орлеанская дѣва».
- **1894-95 Moscow opera review, f. 313:** «1-го апрѣля въ оперѣ «Фаустъ» выступилъ г. Максаковъ»; 1 Apr 1895 fell in Holy
  Week (the Repertoire runs from 24 Mar to 3 Apr with no performance); «Фаустъ» at the Большой is printed on 6 Apr.
- **1910-11 SP opera review, f. 132:** «Зигфридъ» «24 марта данъ въ 25 разъ»; every SP theatre is dark on 24 Mar 1911;
  «Зигфридъ» is printed at the Маріинскій on 23 and 25 Mar.

## 1912-13 lists, full scan-read 2026-12-09 (issue #166; read by Claude helpers on the scans, zoomed; raw keeps the print; NOT yet seen by RG)

- Ballet productions list SP #17: «Н. Летатъ» for Легатъ, printed beside «С. Легатъ» (zoomed by Claude); SP #11
  «Фантастическій балатъ».
- BalletArtists MSK: «бадетахъ», «балетакъ», «ва 13», «Царь-дѣпицы», «операхь», «Жизезь», «чпслѣ», «Ккошка», «Бъ»,
  «давертиссементѣ», «Дмитріевисъ», «Всего—61. разъ», «Вь 9», «операжъ», «Конехъ-горбунокъ», «Въ тотъ числѣ», «Доиъ-Кихотъ».
- BalletArtists SP: «(съ съ», «(съ (съ», «Бикторовна», «бабочкм», «Всесо», «дивертиссментѣ», «(сь»; Федорова 3-я with Ф
  beside Ѳедорова 1-я/2-я.
- Musicians: «Васильевмчъ», «Аьтоновичъ», «Миханлъ», «сентяббя» (SP).
- ProductionTeam / Administration: «служоу» (Козловскій), «Педдерь», «(сь», «Завѣды ающій» (heading).
- TheaterSchoolStaff: «(съ (съ» (Кусовъ), «Музыка—сярипка» (Домбре), «сентябра» (Крейнъ); Тарасовъ appointed after his
  printed death date.

## Repertoire 1901-02 (found 2026-12-10 through the French drama production list, which prints «Cadillac»)

- «Les jurons de CadiIlac, com.» (p. 10, Михайловскій, 25 Oct 1901): a capital I for the first l; 21 and 23 Oct on the same page print «Cadillac». Zoomed by Claude 2026-12-10 (docs/eval/scan_audit/1901-02_cadillac_25oct_p10.png); RG 2026-12-10: stored as printed, aliased to «Les jurons de Cadillac» for matching.
- Season Review 1901-02, SP Russian drama, p. 71: «Поставленная въ 1-й разъ 14-го декабря 1902 года въ Александринскомъ театрѣ „Комета“» -- 1902 for 1901 (the review covers 1901-02; the Repertoire, p. 18, has «Комета» 14 Dec 1901). Zoomed by Claude 2026-12-10 (docs/eval/scan_audit/1901-02_drama_review_p71_kometa_1902.png). Review not yet transcribed; nothing stored.

## Season Reviews, ballet 1909-10 and 1911-12 (found 2026-12-15 in the scan check of the new extraction; checked by Claude on the scans)

- 1909-10 SP ballet (Свѣтловъ), p. 131: «danse espagnole» (Щелкунчикъ»), a closing guillemet with no opening one.
- 1911-12 Moscow ballet (Ликіардопуло), p. 153: «Волшебное зеркало»»., the closing guillemet doubled.
- 1911-12 Moscow ballet, p. 159: «Подводя общіе итоги сезону» (dative for genitive).
- 1911-12 Moscow ballet, p. 160: receipts «149.973 р. 70 к.» for 1911-12 «противъ … 195.294 р. 11 к. въ 1909—10 г.г.», then «возросли за два года почти на 50%». Almost certainly «195» for «105» (checked against the database 2026-12-21, docs/query_log.md): the review's net figures (without the advance-sale surcharge) are 95.6% (1911-12) and 95.4% (1910-11) of the printed season totals, which equal the Repertoire to the kopeck (1909-10 110,363 р. 31 к.); 105.294 р. 11 к. would be 95.4% for 1909-10 and makes the «почти на 50%» rise +42%. Stored as printed.

## Season Review 1913-14, SP ballet (found 2026-12-15 in the scan sample of the season tie-break; checked by Claude on the scan)

- p. 2 of the review (`review_1913-14_SP_ballet_p002`): «(3 спектакля]» closes a round bracket with a square one. Our
  transcription normalises it to «)».

## Season Review 1905-06, SP ballet (found 2026-12-21 in the small caption batch; checked by Claude on the scan, zoomed)

- p. 133 (`review_1905-06_SP_ballet_p007`), «Талисманъ» divertissement, item 6): «Pierres prècieuses» with a grave
  accent for précieuses. Our transcription had normalised it to «précieuses»; restored as printed 2026-12-21.

## 1912-13 lists, the 11 uncertain readings ruled by RG 2026-12-21 (zoomed by Claude; rulings in docs/eval/scan_audit/1912-13_lists_uncertain_readings_rulings.md)

- BalletArtists, five tally lines print «Веего» for «Всего»: SP Люкомъ, Литавкинъ, Храписъ; Moscow Николаева 1-я,
  Сидорова. Stored as printed (they had been read as «Всего»).
- BalletArtists Moscow, Фроманъ: «Петрояичъ», a turned «в» (it reads as «я» upside down). RG: store «Петровичъ».
- BalletArtists Moscow, Чудиновъ 1-й: «вснгерскій» for «венгерскій». Stored as printed.
- BalletArtists Moscow, Жуковъ: «Нарр! Авасъ» (Саламбо), an exclamation mark for the «і» of «Наррі». Stored as printed (had
  been read as «Наррі»).
- TheaterSchoolStaff, Moscow teacher Михайловскій (p004, no. 17): «Михайловекій», «е» for «с». RG: stored as printed, a typo;
  he stays one person.
- TheaterSchoolStaff, Moscow inspector Тарасовъ: the «† 14 іюля 1913 г.» line belongs to Черемухинъ, the old inspector
  (same date under his own teacher entry); it was left standing when Тарасовъ («съ 2 сентября 1913 г.») replaced him. Raw
  keeps the print; research gives Тарасовъ no end and no death (service_period_date_corrections.csv).
- Ballet productions list SP #4: «М: Петипа», a colon for the stop. RG: store «М. Петипа».
- BalletArtists SP 1911-12, p. 130, Тихоміровъ 1-й: the «п» of «принцъ Зигфридъ» is set upside down (RG spotted it; Claude
  turned the glyph 180° to confirm). Stored «принцъ».

## Dancers' lists, ballet titles: zoom check 2026-12-22 (role matching stage 1; three zoom readers + Claude's recheck; RG ruled the unclear ones; raw keeps the print)

Every misprinted ballet title in the dancers' role lists, 1890-91 to 1912-13, zoomed on the full-resolution scans. Kept as printed
and linked to its work only in `pipeline/entity_curation/list_title_works.csv`. Sheet with each reader's note:
`docs/eval/role_matching/misprint_zoom_check_2026-12-22.csv`. Worn or un-inked letters were stored as the intended letter
instead (RG's rule) and are not listed here: «флсйта» ×2, «Донъ-Кихогъ» ×2, «гсоргина», «Пахига», «Робертъ п Бертрамъ», «Клорипда».

**Wrong sorts (56): a whole, cleanly printed different letter** (dancer, season, city, list page id):

- «Конекъ-горбунокъ»: «Конскъ-горбунокъ» (Свѣтинскій 1-й, 1895-96 Moscow 006); «Конскъ-горбунокъ» (Шарпантье, 1899-00 Moscow 005); «Конехъ-горбунокъ» (Тихоміровъ 2-й, 1912-13 Moscow 008); «Конекъ-гербунокъ» (Огневъ, 1910-11 SP 008); «Конскъ горбунокъ» (Пановъ, 1905-06 Moscow 007); «Конекъ-Горбуновъ» (Чудиновъ, 1904-05 Moscow 008); «Ковекъ-горбунокъ» (Гельцеръ, 1905-06 Moscow 005); «Конекъ-горбуонкъ» (Кузнецовъ, 1907-08 Moscow 006); «Конекъ-горбупокъ» (Сампелевъ, 1896-97 Moscow 006); «Копекъ-Горбунокъ» (Гельцеръ, 1902-03 Moscow 006); «Конекъ-горбуяокъ» (Леонова 1-я, 1905-06 SP 002).
- «Спящая красавица»: «Спящаи красавица» (Бармина, 1899-00 Moscow 001); «Спящая краеавица» (Чекрыгинъ 2-й, 1911-12 SP 010); «Спящаа красавица» (Махотина, 1910-11 SP 003); «Спящая красаваца» (Алексне, 1905-06 SP 000); «Спящая крзсавица» (Чудиновъ, 1905-06 Moscow 008); «Спящая ксасавица» (Гердтъ, 1890-91 SP 007); «Спащая красавица» (Кшесинскій 1-й, 1897-98 SP 006); «Спящая красавмца» (Ваганова, 1904-05 SP 001).
- «Донъ-Кихотъ»: «Конъ-Кихотъ» (Бычковъ, 1908-09 Moscow 004); «Донъ-Кихотъ Ламапчскій» (Гельцеръ, 1900-01 Moscow 001); «Довъ-Кихотъ Ламанчскій» (Грачевская 1-я, 1903-04 Moscow 001); «Данъ-Кихотъ» (Другашева, 1908-09 Moscow 002); «Денъ-Кихотъ Ламанчскій» (Стуколкинъ, 1910-11 SP 009); «Допъ-Кихотъ» (Жуляевъ, 1891-92 Moscow 004); «Донъ-Кихотъ Ломанчскій» (Романова, 1900-01 Moscow 004).
- «Зорайя»: «Зарайя» (Солянникова, 1890-91 SP 005); «Зарайя» (Солянникова, 1891-92 SP 004); «Зарайя» (Бекефи, 1891-92 SP 004); «Зарайя» (Бѣловъ, 1891-92 SP 005).
- «Дочь фараона»: «Дочь фараопа» (Манохинъ, 1891-92 Moscow 005); «Дочь фараопа» (Кусовъ, 1899-00 SP 007); «Дочь фараоаа» (Тихомировъ 1-й, 1908-09 Moscow 006).
- «Царь Кандавлъ»: «Царь Кандавалъ» (Киселевъ, 1908-09 SP 005); «Царь Капдавлъ» (Рыхлякова 1-я, 1893-94 SP 004); «Цань-Кандавлъ» (Гердтъ, 1908-09 SP 005).
- «Испытаніе Дамиса»: «Испытанія Дамиса» (Киселевъ, 1906-07 SP 007); «Испытаніе Дямиса» (Пороховникова, 1908-09 SP 003).
- «Аленькій цвѣточекъ»: «Аленькій цвѣточскъ» (Пономаревъ 1-й, 1907-08 SP 009); «Аленькій цвѣточехъ» (Баклановъ, 1908-09 SP 004).
- «Лебединое озеро»: «Лебединос озеро» (Черниковъ, 1905-06 SP 009); «Дебединое озеро» (Никитинъ 1-й, 1909-10 Moscow 007).
- «Щелкунчикъ»: «Щелкупчикъ» (Кшесинская 2-я, 1892-93 SP 002).
- «Синяя борода»: «Синяя борола» (Сѣдова, 1910-11 SP 004).
- «Приключенія Флика и Флока»: «Приключевія Флика и Флока» (Матвѣева, 1892-93 Moscow 002).
- «Фея куколъ»: «фен куколъ» (Чурбановъ, 1898-99 Moscow 008).
- «Капризы бабочки»: «Капризы бабочкм» (Смирнова, 1912-13 SP 003).
- «Прелестная жемчужина»: «Прелестная жемчужнна» (Рославлева, 1895-96 Moscow 003).
- «Шалость Амура»: «Шалости Амура» (Андерсонъ, 1890-91 SP 000).
- «Эвника»: «Эвнина» (Романовъ, 1910-11 SP 009).
- «Гарлемскій тюльпанъ»: «Гарлемскій тюльпапъ» (Стуколкинъ, 1891-92 SP 006).
- «Граціелла»: «Граціелло» (Гиллертъ, 1903-04 SP 006).
- «Коппелія»: «Коппелін» (Пукирева 2-я, 1892-93 Moscow 003).
- «Очарованный лѣсъ»: «Очаровакный лѣсъ» (Бекефи, 1897-98 SP 005).
- «Жизель»: «Жизезь» (Каралли, 1912-13 Moscow 002).
- «Тщетная предосторожность»: «Тщетнак предосторожность» (Булгаковъ, 1896-97 SP 005).
- Notes (readers' observations, not rulings): «Зарайя» is printed the same way four times across 1890-91 and 1891-92, so it may
  be a house spelling rather than a one-off slip; «Испытанія Дамиса» and «Шалости Амура» could be deliberate forms; «жемчужнна»
  (Рославлева) is on a low-resolution scan where и and н are barely distinguishable. RG 2026-12-22: keep it as printed.

**Dropped letters, no gap:** «Копелія» (Константиновъ, 1891-92 SP 005); «Испы-/ніе Дамиса», «та» dropped at the line break
(Васильевъ, 1906-07 SP 006).

**A blank where a letter did not print:** «Эсме-/раль а (Амелота-7)» (Молчанова, 1905-06 Moscow 002). RG 2026-12-22: keep the
blank.

**Spacing or stop only:** «Донъ - Кихотъ Ламанчскій» (Ваганова, Іосафовъ, 1911-12 SP); «Донъ.Кихотъ Ламанчскій» (Бекъ, 1903-04
Moscow 005).

## Dancers' lists, role names: zoom check 2026-12-22 (role matching stage 3; two zoom readers + Claude's recheck; raw keeps the print)

**A dash set but not printed, before the count** (RG 2026-12-22: "keep raw text as is with the blank, but know that it's a
typo missing the dash"). A dash-width blank with nothing inked; raw stores the blank as a space, and the credit carries the count:
- «Катарина (Катарина 1)» (Горшенкова 1-я, 1890-91 SP 001).
- «Щелкунчикъ (родственница президента 1)» (Бурмистрова, 1904-05 SP 000).
- Not this case: «Пахита (Пахита / 3)» (Павлова 2-я, 1904-05 SP 003), where the count starts a new line and there is no gap to read.

**Masculine ending for a woman's part:** «Эсмеральда (цыганъ—2)» (Новиковъ, Илья, 1907-08 SP 008) for the part printed
«цыганка» for him in 1906-07, 1908-09 and 1909-10, beside Эрлеръ 1-я «цыганка—2» that season. RG 2026-12-22: a print slip;
role matching counts it as «цыганка» (role_aliases.csv), raw keeps «цыганъ».

**«Марта» for «Мирта»:** «Жизель (Мар-/та — 1)» (Рыхлякова 1-я, 1906-07 SP 004), the only «Марта» printed in Жизель; she is
«Мирта» in 1904-05, and that season's «Мирта» count (Егорова 1 + hers) matches «Берта» (2). RG 2026-12-22: same part as
«Мирта»; raw keeps «Марта».

**«Луиза» for «Луна»:** «Конекъ-Горбунокъ (Царь-дѣвица—4, Луиза—3)» (Балашова, 1908-09 Moscow 001), the only «Луиза» in the
ballet. Of 7 performances that season she had «Царь-дѣвица» 4 and Гельцеръ the other 3; her 3 fit the «Луна» part
(Грекова 1-я 2). RG 2026-12-22: same part as «Луна», on the counts; raw keeps «Луиза».

**«графъ» for «градъ»:** «Времена года (графъ—2)» (Кякштъ, 1907-08 SP 002), the only «графъ» in the ballet; he is «градъ—2» in
1906-07 and nobody else has «градъ» in 1907-08. One letter, and it makes another real word. RG 2026-12-22: same part as «градъ»;
raw keeps «графъ».

**One-off printings of a part the same dancer has in other seasons** (RG 2026-12-22: "Yes, all 9 same"; SP; printed so on the scan, two zoom readers; raw keeps the print):
- «Граціелла (Франциска …)» (Макарова 1-я, 1905-06) for «Франческа», which Макарова 1-я has 1903-04, 1904-05.
- «Капризы бабочки (Феликсъ …)» (Легатъ 1-й, 1904-05) for «Фениксъ», which Легатъ 1-й has 1891-92..1901-02 (7 seasons).
- «Карнавалъ (Флористанъ …)» (Васильевъ, 1911-12) for «Флорестанъ», which Васильевъ has 1910-11.
- «Конекъ-горбунокъ (Шадура …)» (Киселевъ, 1906-07) for «Шаджа», which Киселевъ has 1908-09..1910-11.
- «Тщетная предосторожность (Миша …)» (Гердтъ, 1911-12) for «Мишо», which Гердтъ has 1907-08..1910-11.
- «Фіаметта (Мартинъ …)» (Стуколкинъ, 1907-08) for «Мартини», which Стуколкинъ has 1890-91, 1891-92, 1906-07, 1910-11.
- «Царь Кандавлъ (Никія …)» (Сѣдова, 1909-10) for «Низія», which Сѣдова has 1902-03.
- «Талисманъ (Валіо …)» (Андріановъ, 1911-12) for «Ваію», which Андріановъ has 1910-11.
- «Ручей (Дафне …)» (Офицерова, 1904-05) for «Дадже», which Офицерова has 1903-04..1910-11 (6 seasons).

## Season Reviews, ballet (found 2026-12-23 in the non-design credit audit misreads; each read twice on the scan, by the audit and blind, checked by Claude)

Details and crops: `docs/eval/nondesign_ballet_audit_2026-12-22/misreads/README.md`. Our transcription now stores each as printed.

- 1901-02 Moscow, p. 313 (`review_1901-02_MSK_ballet_p028`): «8 воспитанницъ и 8 экст. учен. Импреаторскаго Театральнаго
  училища»; a few lines earlier the same page prints «Императорскаго» correctly.
- 1907-08 Moscow, p. 155 (`review_1907-08_MSK_ballet_p002`): «Танцы поставленны А. А. Горскимъ», double н; later on the
  same page «Танцы поставлены».
- 1907-08 SP, p. 104 (`review_1907-08_SP_ballet_p014`): «Павильйонъ Армиды» (ь then й) in the second printing on the page;
  the first is «Павильонъ».
- 1894-95 SP caption, p. 208 (`review_1894-95_SP_ballet_p014`): «Г-жа Леньяни—въ роли Одетты (Лебединое озеро», балетъ
  Рейзингера).»: opens with a round bracket, closes with a guillemet, no opening «.
- 1903-04 Moscow, p. 182 (`review_1903-04_MSK_ballet_p003`): «музыку для котораго написалъ А. Минъ» at a justified line end,
  «кусъ» on the next line: ъ set where the hyphen belongs. Stored as printed since 2026-12-23 (RG: "store as printed in
  the raw transcription"); the credit reader now sees «Минъ», linked to Минкусъ by a curated override.

## Season Reviews, ballet (found 2026-12-24 while checking the act/scene marker side finds; checked by Claude on a crop)

- 1900-01 SP, p. 192 (`review_1900-01_SP_ballet_p039`): in the evening's programme «4) … — grande polka; 4) г-жа Петипа и
  г. Іогансонъ, … — Pas de six»: «4)» printed twice, where the second should be 5). Stored as printed.
- 1906-07 SP, p. 152 (`review_1906-07_SP_ballet_p005`): «повтореніе балета Н. С. Легата «Котъ въ сапогахъ»»: the patronymic
  initial С for Г; two pages earlier the premiere notice prints «Постановка и танцы балетмейстера Н. Г. Легатъ», and Сергѣй
  Легатъ had died before this new ballet. Read on the scan by Claude 2026-12-24; stored as printed, the credit linked to
  Николай Густавовичъ (RG "Yes, link Николай").
- `repertoire_1902-03_p010` (p. 12), Михайловскій, 10 Nov 1902 утро: «**Le** femmes savantes, com.» for «Les»; the same
  column prints «Les femmes savantes, com.» on 14 Nov. Read on the scan by Claude 2026-12-24 (full-repertoire re-read
  pilot, both blind readers saw «Le»); stored as printed.
- 1897-98 SP, p. 251 (`review_1897-98_SP_ballet_p015`): «Эго представленіе было дано въ бенефисъ г-жи Леньяни» («Раймонда»),
  г for т in «Это». Read on the scan by Claude 2026-12-24 (#169 leftovers); stored as printed.
- `balletproductions_1893-94_SP_p000` (p. 32), no. 2 «Волшебная флейта»: «**Всго**—6 разъ.» for «Всего» (е dropped). Read on
  the scan by Claude 2026-12-24 (full re-read audit; both blind readers saw «Всго»). Restored as printed and promoted
  2026-12-24 (RG: "Keep misprints in the raw layer").

## Season Reviews, opera verse (found 2026-12-24 in the verse line-break fix; checked by Claude on the scan)

- 1894-95 Moscow opera (`review_1894-95_MSK_opera_p017`, verse block b002): «Ужъ вдостоль нагляжусь тогда» for the usual
  «вдосталь». Read on the scan by Claude 2026-12-24 (the blind helper silently normalised it to «вдосталь»); stored as
  printed. RG 2026-12-24: "Add it".

## Ballet productions lists (found 2026-12-24 in the full re-read audit; checked by Claude on the scan)

Each had been silently corrected in the raw transcription; restored as printed and promoted 2026-12-24 (RG: "Keep
misprints in the raw layer"; `docs/eval/full_reread_audit_2026-12-24/findings.md`).

- `balletproductions_1904-05_SP` (p. 139), no. 14: «**феграля**» for «февраля».
- `balletproductions_1902-03_SP_p001` (p. 45), no. 24 «Спящая красавица»: «1903 г.—**апрѣлн** 13».
- `balletproductions_1902-03_SP_p001` (p. 45), no. 29 «Щелкунчикъ»: «**октабря** 6» and «**Ввего**—3 раза».
- `balletproductions_1912-13_SP_p000` (p. 69), no. 3 «Донъ-Кихотъ»: «Императорскихъ **Москвоскихъ** театровъ».
- `balletproductions_1912-13_SP_p000` (p. 69), no. 11 «Лебединое озеро»: «Фантастическій **балатъ**» (the same slip is
  stored as printed in the 1909-10, 1910-11 and 1911-12 lists).

## Repertoire (found 2026-12-24 while clearing the status index's small items; checked by Claude on the full-res scans)

- `repertoire_1904-05_p032` (p. 122), Михайловскій, 24 Feb 1905 утро: «**Ou** n'oublie pas, pièce nouv.» for «On»: a turned n,
  the same shape as the u of «nouv.» in that line; the play is printed «On n'oublie pas» nine times. Stored as printed; the
  research layer matches it to «On n'oublie pas» (work_title_aliases.csv).
- `repertoire_1908-09_p033` (p. 34), banner over 4 Feb 1909 (all three SP theatres): «Безплатные спектакли для воспитанниковъ
  учебныхъ **аведеній**.»: the з is missing, with a blank where it belongs (a dropped sort). Stored as printed.

## Repertoire 1890-91, full re-read audit (added 2026-12-24)

Read by two blind readers and zoomed on the scan by Claude (`docs/eval/full_reread_audit_2026-12-24/`); the
extraction had silently corrected each one. Restored as printed in raw (RG 2026-12-24: "Yes, as printed"), matched to
the work by `work_title_aliases.csv`.

- **Александринскій 23 Jan 1891 (p. 17):** «Ревиаоръ» for «Ревизоръ» (а for з).
- **Михайловскій 17 Oct 1890 (p. 8):** «Картинка съ патуры» for «натуры» (п for н); 12 and 15 Oct print «натуры».
- **Маріинскій 28 Nov 1890 (p. 12):** «Эсмсральда» for «Эсмеральда»; the «с» may be an «е» that lost its crossbar.
- **Малый 13 Feb 1891 (p. 19):** «Макбстъ» for «Макбетъ»; same caveat.
- Also in print, already stored as printed: **Малый 4 Oct 1890 (p. 7):** «Симфонія, ксм.» (genre «ксм.» for «ком.»).

Group 6 (accents and punctuation; same method; RG 2026-12-24: "Yes, as printed"):

- **Михайловскій 6, 7, 9, 11 Oct 1890 (p. 7):** «Votre Fille s’il vous plait» for «plaît» (no circumflex in all four
  cells, the only printings of the work); 11 Oct also «com» with no stop.
- **Михайловскій 27 Dec 1890 (p. 15):** «La Dedicace» for «La Dédicace» («Député» in the same cell keeps its accents).
- **Михайловскій 26 Feb 1891 morning (p. 21):** «Гдѣ тонко тамь и рвется» (ь for ъ).
- **Малый 20 Feb 1891 (p. 20):** «По кровавымъ слѣдамь» (ь for ъ).
- Comma for the genre's stop: **Михайловскій 2 Feb 1891 (p. 18)** «Ma Cousine, com,»; **Большой 25 Feb 1891 (p. 21)**
  «Балъ-маскарадъ, оп,». Genre with no stop: **Малый 22 Feb 1891** «Рюи Блазъ, др»; **Малый 3 Dec 1890 (p. 13)**
  «Виндзорскія проказницы, ком». Short genre: **Александринскій 4 Nov 1890 (p. 10)** «Бѣда отъ нѣжнаго сердца, в.».

Repertoire 1891-92 (full re-read audit 2026-12-25, two blind readers + scan zoom by Claude; applied under RG's
2026-12-25 "Do all Group 1-5 items that don't require my input"):

- **Михайловскій 27 Feb 1892 (p. 19):** «On ne badine pas avee l'amour» for «avec» (the a of «badine» is a broken sort).
- **Михайловскій 19 Apr 1892 (p. 23):** «Les Ou riers» — a blank where the v should be (dropped sort). Stored as printed, with the gap
  (RG 2026-12-25); the alias keeps it in the «Les Ouvriers» work (promoted 2026-12-29).
- Punctuation: **Александринскій 20 Mar 1892 (p. 21)** «Die Ehre, Schausp,»; **Александринскій 16 Feb 1892 (p. 18)**
  «Лѣтнія грезы, ком» (no stop); **Михайловскій 14 Nov 1891 (p. 9)** session label «ВКЧЕРЪ.» for «ВЕЧЕРЪ.» (labels are
  not stored verbatim).

Repertoire 1892-93 (full re-read audit 2026-12-29, two blind readers + scan zoom by Claude; stored as printed under
RG's 2026-12-24 raw-layer rule; trial only, promotion pending RG):

- **Маріинскій 1 Nov 1892 (pp. 8-9):** «1-я к. 3-го д. бал. Дочь фараопа.» (п for н; the same slip as 1891-92 MSK
  BalletArtists no. 35). Alias keeps the work.
- **Александринскій 20 Jan 1893 (pp. 16-17):** «Плата тою же монстою» (с for е); 4 Feb prints «монетой». Aliases keep
  both in «Плата тою же монетою».
- **Михайловскій 13 Mar 1893 (pp. 20-21):** «L'Anglais ou le Fou raisonable» (one n; 16 + 18 Mar print «raisonnable»).
- **Михайловскій 9 Jan 1893:** note «Benéfice de M-r Andrieu.» (no accent on the first e).
- **Маріинскій 8 Sep 1892:** receipts «2334 р. 95 н.» (н for к).
- **Михайловскій 16 Mar 1893:** «Les Amants l gitimes» (é missing, a faint speck). RG 2026-12-29: store as «légitimes»,
  with the e poorly printed, not a gap (unlike «Les Ou riers»); raw unchanged.
- Punctuation the title + genre fields cannot hold: **Большой 31 Jan 1893 утро** «Конекъ-горбунокъ. бал.» (stop for the
  comma); **Большой 25 Apr 1893** «Робертъ и Бертрамъ бал.» (no comma). Stored with the comma.

Repertoire 1893-94, 1894-95, 1895-96 (full re-read audit 2026-12-29, two blind readers + a checker on every disagreement +
scan zoom by Claude; stored as printed under RG's 2026-12-24 raw-layer rule; promoted 2026-12-29):

- **Малый 22 Apr 1894 (1893-94 pp. 24-25):** «Жепихъ на расхватъ» (п for н: crossbar at the top, mid-bar н elsewhere on
  the line). Alias keeps «Женихъ на расхватъ».
- **Александринскій 24 Apr 1894 (1893-94 pp. 24-25):** «Гопи любовь хоть въ дверь» (п for н). Alias keeps «Гони».
- **Малый 10 Oct 1893 (1893-94 pp. 6-7):** «Левъ Гурычъ Сипичкинъ» (third letter reads п, flat top). UNCERTAIN: on the
  volume-check list (п, or a broken н?). Alias keeps «Синичкинъ».
- **Михайловскій 4 Oct 1893 (1893-94 pp. 6-7):** «Горячсе сердце» (с for е, no bar). UNCERTAIN since RG's 1896-97 ruling
  that an е with a faint bar is stored as е: this one may be the same, not a misprint. Alias keeps «Горячее сердце».
- **Александринскій 26 Sep 1894 (1894-95 pp. 4-5):** «Правда—хорошо, а счасгье лучше» (г for т). Alias keeps the work.
- **Большой 30 Apr 1895 (1894-95 p. 18):** «Копекъ-горбунокъ» (п for н, no bar). Alias keeps the ballet.
- **Большой 27 Apr 1895 (1894-95 pp. 16-17):** «Аида, бп.» (б for о in «оп.»), sole item; art-form override keeps it an
  opera (like «Коппелія, оп.» 1907).
- **Большой 21 Sep 1894 (1894-95 pp. 4-5):** «3 е д. балета Коппелія.» (no hyphen in «3-е»); excerpt link keeps the ballet.
- **Большой 3 Dec 1895 (1895-96 p. 11):** «Пиковая, дама, оп.» (a stray comma inside the title).
- Commas for stops after a genre: Малый 13 Oct 1895 «Утро съ сюрпризами, сц,» (p. 6); Малый 29 Jan 1896 «Троеженецъ,
  сц,» and Михайловскій 1 Feb 1896 «Un Voyage d'Agrément, com,» (p. 17); Александринскій 17 Apr 1896 «Ревизоръ, ком,»
  (p. 23).
- Receipts the parser misreads (each kept as printed, value restored in `receipts_print_typos.csv`): comma after р --
  Маріинскій 31 Oct 1893 «2897 р, 45 к.» (p. 8), Малый 30 Nov 1893 «1375 р, 40 к.» (p. 11), Малый 30 Jan 1894 «1207 р,
  4 к.» (p. 17); comma after к -- Маріинскій 7 Oct 1894 «3598 р. 50 к,» (p. 6), Александринскій 18 Oct 1895 «5014 р.
  15 к,» (p. 7), Александринскій 16 Apr 1896 «459 р. 35 к,» (p. 23); no space -- Александринскій 26 Feb 1894 «1581р.
  54 к.» (p. 20).

Repertoire 1896-97 (full re-read audit 2026-12-29, two blind readers + scan zoom by Claude; stored as printed under
RG's 2026-12-24 raw-layer rule, each folded into its work by a matching-only alias; promoted 2026-12-29):

- **Михайловскій 9 Sep 1896 (p. 3):** «Везчестные» (В for Б; «Безчестные» elsewhere).
- **Михайловскій 17 Sep 1896 (p. 4):** «Ches l'Avocat» (s for z).
- **Александринскій 23 Sep 1896 (p. 4):** «Ночпое» (п for н).
- **Михайловскій 27 Sep 1896 (p. 5):** «Бабушкины грѣшкя» (я for и).
- **Александринскій 29 Oct 1896 (p. 8):** «Осенній вечѳръ въ деревнѣ» (ѳ for е).
- **Маріинскій 6 Nov 1896 (p. 9):** «Конекъ-горбуиокъ» (и for н).
- **Малый 2 Jan + 2 Feb 1897 (pp. 15, 18):** «Я имениниикъ» (и for н); **21 Apr 1897 (p. 24):** «Я имепинникъ» (п for н).
- **Александринскій 18 Feb 1897 (p. 20):** «Венеціанскій купепъ» (п for ц, no descender).
- Not typos: «Рсне» (6 Sep), «Дандснъ» (4 Feb), «вессло» (11 Feb) are a faintly printed е (RG 2026-12-29: "intended letter
  e; the crossbars are faint"); stored as е.

Repertoire 1897-98 (full re-read audit 2026-12-29, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; promoted 2026-12-29):

- **Маріинскій 26 Dec 1897, morning (p. 14):** «Спящак красавица» (к for я). Alias keeps «Спящая красавица» (and the
  ballet production's matched dates).
- **Маріинскій 24 Apr 1898 (p. 25):** «Африканка, эп.» (э for о in «оп.»); art-form override keeps it an opera.
- **Александринскій 5 Feb 1898 (p. 18):** «2-е д. ком. Безъ вины виповатые» (п for н); excerpt link keeps «Безъ вины
  виноватые».
- **Михайловскій 9 Dec 1897 (p. 12):** «Petite Folles» (for «Petites Folles»), as stored before the audit.
- **Михайловскій 9 Feb 1898 (p. 19):** «Le Barbier de Sévilie» (for «Séville»), as stored before the audit.
- **Александринскій 18 Nov 1897 (p. 10):** «Воробышекъ, ом.» (genre «ом.», likely «ком.» with the к dropped).
- **Михайловскій 7 Apr 1898 (p. 23):** «Le Roman d’un jeune Homme, pauvre» (a stray comma inside the title).
- **Маріинскій 17 Nov 1897 (p. 10):** «1 е д. оп. Невѣста-лунатикъ» (no hyphen in «1-е»).
- Not a typo: «Дуэтъ 4-го д. оп. Гугеноты» (Маріинскій, p. 18) is printed correctly; the database had misread it.

Repertoire 1898-99 (full re-read audit 2026-12-29, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; promoted 2026-12-29; evidence
`docs/eval/full_reread_audit_2026-12-24/evidence_rep_1898-99_misprints.png`). Titles each carry an alias in
`work_title_aliases.csv`, so they still join their work:

- **п for н:** «Руслапъ и Людмила» (Мар. 11 Sep 1898, p. 2), «Волшебпая сказка» (Малый 2 Oct, p. 7), «Опричпикъ» (Мар.
  4 Nov, p. 12), «Соломонія и Елепа» (Алекс. 9 Nov, p. 12), «Тайпа женщины» (Малый 8 Dec, p. 19), «Тайна женщипы» (Малый
  1 + 12 Jan 1899, pp. 23, 25), «Идеальпая жепа» (Новый 18 Jan, p. 25), «Если женщипа рѣшила...» (Малый 5 Feb, p. 29),
  «Таланты и поклопники» (Новый 9 Feb, p. 29), «Кармепъ» (Большой 18 Feb, p. 31), «Василиса Мелептьева» (Новый 26 Feb,
  p. 31), «Донъ-Жуапъ» (Мар. 26 Mar, p. 34).
- **и for н:** «Коиекъ-Горбунокъ» (Большой 28 Dec 1898 evening, p. 21), «Самсоиъ и Далила» (Мар. 19 Feb 1899, p. 30).
- **Other letters:** «Хѳть тресни, а женись!» (Мих. 7 Oct 1898, p. 6), «Гдѣ мой зять? Дайте мкѣ зятя!» (Малый 22 Nov
  1898 + 20 Jan 1899, pp. 15, 25), «Дочь фзраона» (Мар. 29 Dec 1898 morning, p. 20), «Волкл и овцы» (Малый 24 Feb 1899,
  p. 31), «Накапунѣ золотой свадьбы» (Алекс. 1 Nov 1898 evening + 15 Dec, pp. 10, 18; stored so before the audit).
- **Latin titles and genres:** «Le Bèsique chinois» (Мих. 16 Jan 1899, p. 24; grave accent), «Les vielles gens» (Мих. 9
  Feb, p. 28), «De 1 h, à 3 h.» (Мих. 16 Feb, p. 28), «Jephta's Tochter, Lustpiel.» and «Auf der Sonnenseite, Lustpiel.»
  (Алекс. 15 Mar, p. 32; «Jephta's» again 16-19 Mar, p. 34), «Das füufte Rad» (Алекс. 29 Mar, p. 36; u for n).
- **Genres:** «Шашки шуг.» (Новый 18 Jan 1899, p. 25), «Гастролерша, шуг.» (Алекс. 23 Feb, p. 30), «Безприданница, др ,»
  (Алекс. 25 Feb evening, p. 30), «ком -шут.» (Алекс. 29 Sep 1898, p. 6).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «2923 р. 64 м.» (Большой 27 Nov 1898, p. 17), «1997 р. 5о
  к.» (Мих. 28 Feb 1899, p. 32; letter о for 0), and «р,» / «к,» slips on six cells.
- **Dates and labels:** «28 Среда.» for 16 Dec (Moscow, p. 19; already corrected in the derived date), «ЕВЧ.» for «веч.»
  (Алекс. 31 Jan 1899, split cell).
- Uncertain, left as stored: «Женская чепуха» (Малый 14 Feb 1899, p. 29; в or a damaged н).

Repertoire 1899-00 (full re-read audit 2026-12-29, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; evidence
`docs/eval/full_reread_audit_2026-12-24/evidence_rep_1899-00_misprints.png`). Titles each carry an alias in
`work_title_aliases.csv`, so they still join their work:

- **п for н:** «Безъ випы виноватые» (Новый 19 Dec 1899 morning, p. 21), «Сопъ въ лѣтнюю ночь» (Новый 29 Dec morning,
  p. 21), «Бронзовый копь» (Новый 19 Jan 1900, p. 25); date «28 Вторп.» (Moscow 28 Dec 1899, p. 21, all three columns).
- **и for н:** «Неудачиый день» (Мих. 24 Oct 1899, p. 10); note «Бенефнсъ Г-на Рябова.» (Большой 21 Nov 1899, p. 15;
  н for и, sans-serif).
- **Latin:** «Le flancé malgré lui» (Мих. 23 Apr 1900, p. 38; l for i); note «Bénéflce de M-r Delorme.» (Мих. 27 Feb
  1900, p. 30; l for i); note «Bénéfice de M-lle Barety.» (Мих. 8 Jan 1900, p. 22; one t).
- **Already stored as printed before the audit (aliases exist):** «Книзь Игорь» (Мар. 23 Jan 1900 morning, p. 26), «Les
  vieillcs gens» (Мих. 30 Jan, p. 26), «Colinete» (Мих. 3 Jan, p. 22).
- **Commas for stops:** «Карменъ, оп,» (Мар. 30 Sep 1899, p. 6), «Марія Стюартъ, траг,» (Малый 29 Sep, p. 7), «Жизнь за
  Царя, оп,» (Большой 1 Nov, p. 11), «фея куколъ, бал,» (Большой 28 Dec morning, p. 21; lower-case ф too), «Привалъ
  кавалеріи, бал,» (Большой 20 Feb 1900 evening, p. 31), «Семья преступника, др,» (Малый 21 Apr, p. 37).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «2104 р, 02 к.» (Алекс. 28 Feb 1900, p. 30), «926 р. 50
  к·» (Мих. 10 Oct 1899, p. 8; raised stop). Stored as printed, no correction needed: «2209 р. 70 к» (Алекс. 28 Mar, no
  stop), «1155 р. - к.» (Новый 30 Apr, hyphen-length mark).
- **Dates:** «25 Понед.» / «26 Вторн.» for 14/15 Feb 1900 (Moscow, p. 29) and «9 Четвергъ.» for 4 May 1900 (Moscow,
  p. 39): already corrected_manual in the derived date. «21Вторникъ.» (21 Sep 1899, pp. 4-5, no space).
- **Session label:** «ВВЧ.» for «ВЕЧ.» (Новый 30 Jan 1900, p. 27; labels are not stored).

Repertoire 1900-01 (full re-read audit 2026-12-29, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; evidence
`docs/eval/full_reread_audit_2026-12-24/evidence_rep_1900-01_misprints.png`). Titles carry an alias in
`work_title_aliases.csv`; genre slips are in `_GENRE_SYNONYM_GROUPS` (`build_entities.py`), so all still join their work:

- **Titles:** «Тэнгейзеръ» (Мар. 12 Nov 1900 morning, p. 12; э for а), «Евгеній Онѣгиъ» (Мар. 15 Nov, p. 14; н
  dropped), «Спѣгурочка, весенняя сказка.» (Новый 13 Nov, p. 15; п for н), «Pieux Mensonges» (Мих. 7 Apr 1901, p. 34;
  capital M; lower-case on 8 Apr).
- **Genres:** «Гугеноты, он.» (Мар. 4 Feb 1901 morning, p. 28; н for п), «Шутники, Eартина.» (Малый 30 Jan 1901, p. 27;
  Latin capital E for к -- RG 2026-12-29: "it looks like a capital latin E. Clearly a misprint"), «Un prix Montyon,
  com.-vand.» (Мих. 7 Apr 1901, p. 34; turned u). Already stored as printed: «Буреломъ, цьеса.» (Алекс. 27 Nov 1900, p.
  16), «Abschied vom Regiment, Schausptel.» (Мих. 17 Mar 1901, p. 32), «Le député Leveau, piecè.» (Мих. 15 Apr, p. 36).
- **Already stored as printed (titles):** «Denice» (Мих. 20 Mar 1901, p. 32), «Trois femmes ponr un mari» (Мих. 12 Nov
  1900 evening, p. 12).
- **Note:** «Спектакль Адольфа Зонненталя.» (Мих. 25 Oct 1900, p. 10; no ь).
- **Commas for stops:** «Прощальный ужинъ, ком,» (Малый 3 Sep 1900, p. 3), «Les deux orphelines, drame,» (Мих. 28 Oct,
  p. 10), «Изъ за мышенка, ком,» (Новый 15 Jan 1901, p. 25), «Снѣгурочка, весенная сказка,» (Новый 10 Feb, p. 29; also
  «весенная»).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «3028 р. 2і к.» (Большой 15 Jan 1901, p. 25; і for 1),
  «1576 р. 47 к-» (Большой 3 Sep 1900, p. 3), «1296 р. 02¹/₂ к,» (Мих. 31 Oct, p. 10), «2078 р, 50 к.» (Мих. 9 Dec, p.
  18), «727 р, 97 к.» (Малый 4 Apr 1901, p. 35). Stored as printed, no correction needed: «1613 р 26 к.» (Алекс. 23
  Oct), «1501 р 15 к.» (Алекс. 8 Nov), «948 р 80 к.» (Мих. 3 Nov), «769 р. 88 к» (Мих. 15 Nov), «1270 р. 77 к» (Малый 23
  Nov), «2223 р. - к.» (Мар.
  9 Jan 1901).
- **Date:** «15 Пя тница» (Moscow 15 Dec 1900, p. 19; letter-spaced, no stop).

Repertoire 1901-02 (full re-read audit 2026-12-30, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; evidence
`docs/eval/full_reread_audit_2026-12-24/evidence_rep_1901-02_misprints.png`). Titles carry an alias in
`work_title_aliases.csv`; genre slips are in `_GENRE_SYNONYM_GROUPS` (`build_entities.py`), so all still join their work:

- **Titles, wrong sort:** «Соломепная шляпка» (Новый 1 Oct 1901, p. 7; п for н), «Ирпнинская община» (Малый 5 Dec, p.
  19; п for и), «Отрѣзаниый ломоть» (Малый 11 Dec, p. 19; и for н), «Кармепъ» (Мар. 3 Feb 1902 morning, p. 26; п for
  н), «Ночкое» (Новый 28 Jan, p. 27; к for н), «Разговоръ двухъ ламъ» (Малый 24 Feb evening, p. 31; л for д),
  «Севильскій цирюльиикъ, ком,» (Новый 22 Feb morning, p. 31; и for н, comma for stop), «Евгепій Онѣгинъ» (Новый 28 Apr,
  p. 39; п for н).
- **Titles, «с» for «е» with no trace of a bar** (as «Эсмсральда»/«Макбстъ» 1890-91): «Бурсломъ» (Малый 25 Sep 1901,
  p. 5), «Лаксйская» (Алекс. 9 Dec morning, p. 18), «Волшсбный башмачекъ» (Большой 30 Dec evening, p. 23), «Бой
  бабочскъ» (Алекс. 27 Jan 1902 evening, p. 26), «Балстный дивертиссементъ» (Большой 20 Apr, p. 37, benefit).
- **Genres:** «Евгеній Онѣгинъ, оц.» (Большой 5 Dec 1901, p. 19; ц for п), «Разрывъ-трава, фант. сказва.» (Новый 14
  Nov, p. 15; в for к).
- **Commas for stops:** «Привалъ кавалеріи, бал,» (Мар. 7 Oct 1901, p. 6), «Grasse matinée, com,» (Мих. 6 Dec, p. 18),
  «Virtus Antiqua, сказка,» (p. 20), «Іоаннъ Лейденскій, оп,» (p. 21), «Комета, эпизодъ,» (Мих. 16 Jan 1902, p. 24),
  «Alt Heidelberg, Lustspiel,» and «La main, mimodrame,» (p. 34).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «3588 р. 50 р.» (Мар. 14 Nov 1901 evening, p. 14; р. for
  к.), «2788 р. 01 к,» (Большой 1 Nov, p. 13), «1241р. 69 к.» (Большой 29 Apr 1902, p. 39; no space). Stored as printed,
  no correction needed: «3563 р. — к,» (p. 20), «2006 р. - к.» (Алекс. 26 Jan 1902, p. 26; hyphen-length mark), «1048
  р 69 к.» (p. 26), «19¹ ₂ к.» (Мих. 27 Mar 1902, p. 34; no slash inked).
- **Date:** «3 Суббо та.» (SP 3 Nov 1901, p. 12; letter-spaced).
- **Not misprints** (read as intended): «Закатъ» (Малый 20 Sep 1901, p. 5; heavy к, RG 2026-12-30), «Лакме» (Большой 27
  Nov; speck above е), broken dashes «1770 р. -- к.» and «1473 р. -- к.».

Repertoire 1902-03 (full re-read audit 2026-12-30, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule). Titles carry an alias in `work_title_aliases.csv`:

- **Titles:** «Вражья снла» (н for и), «Конскъ-Горбунокъ» (Большой 22 Dec 1902, p. 21; с for е, no bar), «Велпкая
  тайна» (п for и), «Волки н овцы» (Малый 28 Dec morning, p. 21; level bar, н for и), «Воспитатель Флахсманъ»
  (Александринскій; х for к, also printed in 1901-02 -- a variant spelling rather than a slip, tied 28–28 with
  «Флаксманъ»).
- **Dates:** «Пятннца», «Субботта» ×3, «ВЭЧ.» (reversed Е in the evening label, 13 and 15 Feb), «50 Среда.» (30 Apr
  1903, p. 39; the 5 is intact; date set by a manual override).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «337 п. 27 к.» (Новый 7 Nov; п for р), «446 р. 92 е.»
  (Новый 22 Nov; е for к), commas for stops «3597 р. 30 к,», «411 р, 53 к.», «357 р, 93 к.», «1297 р, 88 к,», «611 р,
  75 к.», «2982 р. 01 к,»; thousands spaced «1 271 р. 65 к.», «2 311 р. 08 к.».
- **Other:** «Deutche-Sage.» (genre of «Der arme Heinrich»), «учашейся» (ш for щ), «I8» (Latin I for 1).
- **Not a misprint:** «Лоэнгринъ» (э over-inked; the database had «Ловнгринъ»).

Presence-row sweep 1891-92..1901-02 (2026-12-30): «Конскъ-горбунокъ» (Большой 2 Jan 1894 evening, Бенефисъ г.
Хлюстина; с for е, no bar; both readers had silently corrected it); «2Э Суббота.» (1899-00, 29 Apr, Moscow; a broken 9
printing like a reversed Э, read as 29).

Repertoire 1903-04 (full re-read audit 2026-12-30, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule):

- **Titles:** «Венеціансвій купецъ (Шейлокъ)» (Алекс. 19 Oct morning, p. 8; в for к), «Зимняя скавка» (Алекс. 26 Oct
  morning, p. 10; в for з), «Пригалъ кавалеріи» (Большой 14 Nov morning, p. 15; г for в), «Ваядерка» (Большой 25 Jan,
  p. 27; В for Б), «Les projets da ma tante» (Мих. 28 Dec evening, p. 20), «L' hôtel du libre èchange» and «adiéux»
  (Мих. 17 Feb, p. 28; wrong accents).
- **Dates:** «24 Помед.» (Moscow 24 Nov, p. 15, all three theaters; м for н), «2 Вт орникъ» (SP 2 Dec, p. 16;
  letter-spaced), «25 Среда..» (Moscow 25 Feb, p. 31; doubled stop).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «923 р. 40 в.» (Мих. 25 Nov, p. 16; в for к), commas for
  stops «1433 р. 32 к,» (Малый 29 Sep, p. 5), «3569 р. 05 к,» (Мар. 10 Oct, p. 6), «3598 р. 50 к,» (Мар. 22 Oct, p. 8),
  «449 р. 80 к,» (Мих. 12 Mar, p. 32).
- **Scope line:** «1 е, 2-е и 3-е д. бал. Тщетная предосторожность.» (Большой 7 Dec, p. 19; no hyphen after 1).
- **Not a misprint:** «Жизнь за Царя» (Большой 10 Oct, p. 7): the з prints like «а» («Жиань»); RG 2026-12-30 "It's з".

Repertoire 1904-05 (full re-read audit 2026-12-30, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; printed page = p + 90):

- **Titles and genres:** «Ночное, лѣтняя спена.» (Новый 19 Sep morning, p. 93; п for ц), «Пробужденіе флоры» ×5
  (Маріинскій, pp. 98, 102, 110, 122; lowercase ф, joins «Пробужденіе Флоры»), «Конскъ-Горбуновъ» (Большой 30 Dec morning,
  p. 111; с for е, в for к), «11-я карт. бал. Коневъ-Горбунокъ» (Большой 25 Feb, p. 123; в for к), «La queule du loup.»
  (Михайловскій 8 Jan, p. 112; q for g), «Ou n'oublie pas» (Михайловскій 24 Feb, p. 122; u for n).
- **Notes:** «Безплятные спектакли ...» ×3 (6 Dec morning, p. 106; я for а), «Au benéfice de M-r Hittemans.» (Михайловскій
  13 Nov, p. 102), «adieux aprés 10 années» (Михайловскій 2 Apr, p. 128).
- **Dates:** «15 Среда..» (SP 15 Sep, p. 92; doubled stop), «6 Понед,» (Moscow 6 Dec, p. 107; comma), «17 Пятница:»
  (Moscow, p. 109; colon), «28 Понед.» (Petersburg, p. 104; printed after «28 Воскрес.», for 29).
- **Session labels** (not stored; the cell is stored as evening): «ВВЧЕРЪ.» (Маріинскій 6 Dec, p. 106), «ВЕЧБРЪ»
  (Новый 28 Dec, p. 111).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): colons «1849 р: 04 к.» (Александринскій 23 Sep, p. 94),
  «714 р. 96 к:» (Малый 3 Oct, p. 95), «286 р: 90 к.» (Новый 1 Oct morning, p. 95); commas «221 р. 54 к,» (p. 103),
  «763 р. 65 к,» (p. 106), «494 р. 23 к,» (p. 107), «1115 р. 95 к,» (p. 113), «3048 р, 50 к.» (p. 118), «599 р. 75 к,»
  and «1689 р, 90 к.» (p. 120); «157 . 25 к.» (Михайловскій 24 Jan, p. 116; no р inked).
- **Not misprints:** «Жанина» (Александринскій, 4 events; the database had «Жаннина»); «Вторн.» (the database had
  misread «Втори.» in 27 date cells).

Repertoire 1905-06 (full re-read audit 2026-12-30, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; printed page = p + 84):

- **Titles and genres:** «Благотворительна, сц.» (Новый 3 Oct, p. 91; ница dropped), «Правда хорощо, а счастье лучше»
  (Малый 13 Apr, p. 127; щ for ш), «Фаустъ, оц.» (Маріинскій 13 Jan, p. 108; ц for п), «Прол. бал Спящая красавица»
  (Большой 27 Dec, p. 105; no stop after бал), «3-я карт. 1-го д,, 1 и 2 карт. оп. Донъ-Жуанъ» (Маріинскій 18 Jan, p. 110;
  doubled comma), «1-е и 2-е д, бал. Тщетная предосторожность» (Маріинскій 15 Apr, p. 126; comma for stop), «Geschenster,
  Drama.» (Александринскій 15-16 Mar, p. 120; for Gespenster), «La sublime Ernest» (Михайловскій 22 Nov, p. 98; 19 and
  24 Nov print «Le»), «La premier mari de France» (Михайловскій 8 Dec, p. 102), «Франческа да Рамини» (Маріинскій 3 Jan,
  p. 106).
- **Undecidable, read as the intended letter:** «Анда» / «Аида» (Маріинскій, p. 90; и and н alike in this face).
- **Dates:** «1 Четворгъ.» (Moscow 1 Sep, p. 85, all three theatres; о for е), «18 Вторн:» (p. 126) and «8 Понед:»
  (p. 130; colons).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «3598 р. 5 к:» (Маріинскій 24 Nov, p. 98; a 0 dropped,
  RG 2026-12-30 "3,598.50"), «266 г. 42 к.» (Александринскій 28 Apr, p. 128; г for р); commas «1408 р. 51 к,» (p. 86),
  «842 р, 89 к.» (p. 86), «2493 р, 24 к.» (p. 87), «887 р, 02 к.» (p. 89), «558 р. 55 к,» (p. 90), «1377 р, 56 к.»
  (p. 111), «3005 р, 68 к.» (p. 113), «2759 р. 38 к,» (p. 115); colons «3325 р: 95 к.» (p. 114), «1146 р. 64 к:» (p. 115).
- **Not a misprint:** «Il faut qu' une porte …» (Михайловскій 4 Jan, p. 106): 1902-03 prints the same space nine times.

Repertoire 1906-07 (full re-read audit 2026-12-30, two blind readers + a checker on every disagreement + scan zoom by
Claude; stored as printed under RG's 2026-12-24 raw-layer rule; printed page = p + 84). Already listed above from the
2026-10-29/30 reads and confirmed again: «Пиковая дамя», «Велшебное зеркало», «Авдокатъ Стенсгоръ», «Das aite Heim»,
«Gomödie», «Безплатные спетакли», «Безплатный спектанль», «6 Понед.», «701 г.», «190 р. 98 р.», «433 к.», «1041 и.»,
«3067 к. 08 к.». New in this audit (each zoomed: whole wrong sorts, not damage):

- **Titles and genres** (aliased in `work_title_aliases.csv` so they count as their work): «Le bonhamme Jadis»
  (Михайловскій 7 Nov, p. 96; a for o), «Le cultivateur dé Chicago» (Михайловскій 28 Feb morning, p. 118; acute over e),
  «Ganzague» (Михайловскій 7 Oct, p. 90; a for o), «Le revel» (Михайловскій 8 Oct, p. 90; i left out), «Le chance du
  mari» (Михайловскій 12 Oct, p. 92), «La nouveau jeu» (Михайловскій 2 Jan, p. 106), «La prix de vertu» (Михайловскій
  11 Jan, p. 108), «Le commode de Victorine» (Михайловскій 24 Feb, p. 116), «Съ повымъ годомъ» (Михайловскій 4 Apr,
  p. 124; п for н), «Перепелка» (Александринскій 2 Nov, 2 Dec, 20 and 26 Feb, 26 Apr, pp. 94-128; the play is
  «Перепалка», Г. Видъ, per the 1907-08 «Списокъ пьесъ»; RG 2026-12-30 "Yes, one work"); «Борьба за престолъ, дг.»
  (Малый 19 Feb, p. 117; г for р, in the др genre group); «Мефистофель, оп,» (Маріинскій 15 Dec, p. 104); «com-vaud.»
  (Михайловскій 7 and 8 Oct, p. 90; no stop before the hyphen).
- **Notes:** «… при Императорскомъ Спб. Театралькомъ Училищѣ.» (Александринскій 24 Apr, p. 128; «Театраль-|комъ», к
  for н); «Въ пользу школъ …» (Маріинскій 17 Feb, p. 116) is as printed, not a misprint (the database had «школы»).
- **Receipts** (`receipts_print_typos.csv` keeps the kopecks): «3600 р. 30 к,» (Маріинскій 8 Jan, p. 108; comma).
  Stored as printed and parsed as printed (no row needed): «3530 р. 50 к», «645 р. 60 к», «2032 р. 53 к», «3506 р.
  60 к», «996 р. 43 к», «1612 р. 32 к», «242 р. 78 к» (no stop after к); «1069 р 08 к.», «2301 р 75 к.», «177 р 38 к.»
  (no stop after р).
- **Session labels (not stored):** «УТСО.» for УТРО (Александринскій 4 Feb, p. 112), «ВЕЕЕРЪ.» for ВЕЧЕРЪ (Маріинскій
  19 Nov, p. 98); month label «Сентябь .» (p. 85).

Repertoire 1907-08 (full re-read audit 2026-12-30). Method: two blind readers, a checker on every disagreement and a
scan zoom by Claude. Stored as printed under RG's 2026-12-24 raw-layer rule. Printed page = p + 76.

Already listed above and confirmed again: «1055 к. 04 к.», «1107 к. 62 к.», «1497 р. 75 р.», «.575 р. 40 к.».

New in this audit:

- **Genres:**
  - «Коппелія, оп.» (Большой 11 Nov, p. 89), «Баядерка, оп.» (Большой 13 Jan, p. 101) and «Конекъ-Горбунокъ, оп.»
    (Большой 10 Feb, p. 107): ballets labelled opera.
  - «Карменъ, бал.» (Большой 16 Sep, p. 79): the opera labelled ballet.
  - Art form is unchanged in each case.
- **Notes:** «Бъ пользу» for «Въ пользу» (Большой 19 Jan, p. 103).
- **Comma for the stop after the genre:**
  - «Риголетто, оп,» (Большой 12 Oct, p. 83);
  - «Кавказскій плѣнникъ, оп,» (Маріинскій 9 Dec morning, p. 94);
  - «Снѣгурочка, оп,» (Большой 17 Jan, p. 103);
  - «Маттео Фальконе, оп,» (Большой 25 Jan, p. 103);
  - «Доходное мѣсто, ком,» (Малый 22 Feb evening, p. 109);
  - «L'instinct, pièce,» (Михайловскій 27 Dec, p. 98).
- **Receipts:**
  - `receipts_print_typos.csv` keeps the kopecks of «957 р, 50 к.», «1281 р, 85 к.» and «2786 р. 93 к,».
  - Stored and parsed as printed:
    - no stop after р: «1021 р 52½ к.» (p. 90), «2999 р 23 к.» (p. 101);
    - no stop after к: «3048 р. 78 к» (p. 97), «2154 р. 41 к» (p. 99), «1912 р. 95 к» (p. 104).
- **Spellings within one season:**
  - «Зилотти» (6 Oct, p. 82) and «Зилоти» (from 20 Oct);
  - «Уорренъ» (18 Dec, p. 96) and «Уоррэнъ»;
  - «Le feu sous la gendre» (p. 96) and «… cendre» (pp. 98, 100);
  - «Le gendre de M. Poirer» (14 Nov, p. 90) and «M-r Poirier» (20 Feb, p. 108);
  - «Madame l'ordonnancé» (Михайловскій 11 Dec, p. 94) and «l'ordonnance».

## Repertoire 1908-09, full re-read audit (added 2026-12-31)

Read by two blind readers, checked on the scan by checker agents and zoomed by Claude
(`docs/eval/full_reread_audit_2026-12-24/findings.md`, "Repertoire 1908-09"). Stored as printed; the issue #93 section
above already lists the season's title misprints («flambean», «maisou», «Карменъ, др.», «аведеній» and others).
- **Александринскій 11 Oct 1908 (p. 10) «15?2 р. 34 к.»** (the issue #93 entry says "11 Сентября"; the cell is 11
  October): the third digit is almost blank. RG 2026-12-31: stored as 1552, noted as unclear (a 5 or a 3).
- **Stop for the comma between title and genre:** «Petit chagrin. com. n.» (Михайловскій 23 Sep, p. 6), «Ромео и
  Джульетта. оп.» (Маріинскій 14 Apr, p. 50). **No comma:** «La belle m-me Héber pièce.» (Михайловскій 3 Feb, p. 34).
- **Genre before the act:** «Женитьба, оп. (1-е дѣйствіе).» (Малый 20 Mar 1909, p. 45).
- **Receipts marks:** raised points «р·» (Маріинскій 11 Sep, 6 Oct; Большой 4 Feb) and «к·» (Малый 25 Oct, 11 Mar);
  commas «к,» (Маріинскій 26 Oct; Александринскій 17 Feb) and «р,» (Маріинскій 17 Feb); a colon «к:» (Большой 7 Apr);
  «1321р. 62 ½ к.» with no space before «р.» (Михайловскій 20 Feb).
- **Raised point after a date:** «8 Пятница·» (8 May 1909, p. 55), beside baseline stops in the rows above.

## Repertoire 1909-10, full re-read audit (added 2026-12-31)

Read by two blind readers, checked on the scan by checker agents and zoomed by Claude
(`docs/eval/full_reread_audit_2026-12-24/findings.md`, "Repertoire 1909-10"). Stored as printed; the issue #119 section
above already lists «Шоиеніана», «цьеса», «моледежи», the «2466 о.» / «727 р. 70 р.» receipts and others.
- **Titles:** «Обывателм» (Александринскій 8 Feb 1910, p. 36), «Дмитрій Самозванецъ и **Василяй** Шуйскій» (Малый
  24 Sep 1909, p. 7), «Венеціанскій купецъ (Шейлокъ» with no closing parenthesis (Александринскій 26 Feb, p. 40),
  «**Venéz**, je m'ennuie» (Михайловскій 24 Oct, p. 12), «Le monde où **Cón** s'amuse» for «l'on» (Михайловскій 27 Feb,
  p. 40), «Трагикъ по **новолѣ**» (Александринскій 28 Oct, p. 12), «Русланъ и **Людмилы**» (Маріинскій 6 Feb, p. 34).
- **Notes and banners:** «**Спекталь** для учащейся молодежи.» (Александринскій 30 Oct, p. 14); «Императорск**ого**»
  among «-аго» endings (Большой 12 Dec, p. 23); «въ пользу **пестрадавшихъ** отъ наводненія во Франціи» (Маріинскій
  6 Feb, p. 34; both readers); «Au bénéfice de m-r Andrieu **opres** 35 ans de service.» (Михайловскій 27 Feb, p. 40).
- **Comma after the genre** for the stop: «Зимняя сказка, оп,» (Большой 12 Sep), «Травіата, оп,» (Маріинскій 29 Sep),
  «Идеальный мужъ, пьеса,» (Малый 27 Oct), «Трагикъ по неволѣ, шутка,» (Александринскій 4 Jan), «Евгеній Онѣгинъ,
  оп,» (Маріинскій 24 Feb morning), «Le duel, pièce,» (Михайловскій 23 Feb), «Свѣтлая личность, ком,»
  (Александринскій 28 Mar evening).
- **Stop for the comma, or no comma, between title and genre:** «Свѣтлая личность. ком.» (Александринскій 12 Jan),
  «Валкирія. оп.» (Маріинскій 9 Dec), «Hohe Politik. Lustspiel.», «Wenn der junge Wein blüht. Lusispiel.» (also
  «Lusispiel» for Lustspiel); no comma: «Предложеніе шутка.» (Малый 29 Nov), «Der Brandstifter Schauspiel.», «Das
  Fräulein in Schwarz Komödie.» (Михайловскій, March-April).
- **Receipts marks:** raised points «р·» (Маріинскій 29 Sep; Михайловскій 23 Feb); commas «к,» (Михайловскій 24 Oct;
  Маріинскій 7 Jan) and «р,» (Малый 7 Jan); «1092 р. 21 к .» with a space (Александринскій 28 Nov); a hyphen «р-»
  (Малый 31 Jan evening); «р.» for «к.» «727 р. 70 р.» (Малый 16 Feb).
- **Date cells:** «14 Пятница·» (14 May 1910, p. 56), a raised point.

## Repertoire 1910-11, full re-read audit (added 2026-12-31)

Read by two blind readers, checked on the scan by checker agents and zoomed by Claude
(`docs/eval/full_reread_audit_2026-12-24/findings.md`, "Repertoire 1910-11"). Stored as printed; the sections above
already list «901 с. 80 к.» (19 Dec) and «1)-е 1 д.» (13 Feb).
- **Session label:** Большой 17 Apr 1911 (p. 50, printed p. 51): a split cell with «УТРО.» on BOTH halves (Русалка;
  Аленькій цвѣточекъ). RG: raw as printed, evening in research.
- **Titles:** «Трагедія о **Гамяетѣ**, принцѣ Датскомъ.» (Александринскій 29 Apr), «Amor—omnia (**Люборь**—все)»
  (Малый 16 Oct), «Amor**—-**omnia» (29 Oct) and «Amor**--**omnia» (26 Dec), «Не свои сани не садись» with «въ»
  dropped (Александринскій 23 Oct), «Le **médicin** malgré lui», «**Le** nuit de mai» (Михайловскій, Oct-Nov), «Мнимый больной
  (Le **madame imiginaire**)» (Малый), «отрывки **иаъ** романа» (Михайловскій 26 Apr).
- **Genres:** «**пьееа**.» (Александринскій 20 Dec), «**драмз**.» (Михайловскій 20 Dec), «**гороич**. ком.» (Большой
  21 Dec), «**eom**.» (Михайловскій 7 Nov); «Coeur de moineau**,,** com.» with a double comma (Михайловскій 28 Nov);
  a comma for the stop «Le voleur, com,» (Михайловскій 19 Feb).
- **Notes and bills:** «**Спентакль** по уменьшеннымъ цѣнамъ» (Александринскій 17 Oct); «**освожденія** крестьянъ»
  (Малый 19 Feb, «освобожденія» beside it); the wrong-way guillemet «**»**Отрѣзанный ломоть»» (Александринскій 19 Feb);
  «Zur Feier des **Hunderthöhrichen** Geburtstages des **Lustspieltichters**.» (Михайловскій 28 Feb).
- **Receipts marks:** «3977 р 50 к.» with no stop after р (Большой 22 Oct); «1542 р, 59 к.» with a comma (Малый
  11 Nov); «1874 р, 29 к.» (Александринскій 19 Feb, a checker's aside, not zoomed by Claude).

## Repertoire 1911-12, full re-read audit (added 2026-12-31)

Read by two blind readers, checked on the scan by checker agents and zoomed by Claude
(`docs/eval/full_reread_audit_2026-12-24/findings.md`, "Repertoire 1911-12"). Stored as printed. The scan sweep section
above (2026-11-11) already lists the season's title misprints, «81 Среда.» and the p040 header; «Герцогиня
**Паддуанскяя**» (Малый 19 Apr) is now joined by an alias.
- **Receipts marks:** a colon «1146 р**:** 01 к.» (Александринскій 18 Sep); a hyphen «1831 р. 12 к**-**»
  (Александринскій 21 Dec); a comma «1640 р. 30 к**,**» (Михайловскій 31 Dec); raised points for stops, after р
  («1571 р·», Малый 26 Jan; «1563 р·», Малый 4 Feb; «1838 р·», Александринскій 8 Mar; «1174 р·», Малый 9 Mar) and
  after к («1313 … к·», Александринскій 14 Mar; «1407 … к·», Малый 8 Mar; «3592 … к·», Маріинскій 16 Mar; «4719 р. —
  к·», Маріинскій 22 Apr). Probably raised or wrong-fount stops rather than misprints proper.
- **Raised points elsewhere:** dates «21 Суббота·» (21 Jan) and «5 Суббота·» (5 May), each across the three Moscow
  theatres; «Травіата, оп·» (Большой 28 Dec); «Вишневый садъ, пьеса·» (Михайловскій 22 Apr); act lines «драматич·
  хроники» (Малый 27 Mar), «3-е д· ком.» (Михайловскій 17 Apr), «3-я карт· 1-го д.» (Маріинскій 25 Apr).
- **Title/genre separators:** a stop for the comma in «Das Familienkind**.** Schwank.» (Михайловскій 13-15 Mar),
  «Провинціалка**.** ком.» (Михайловскій 26 Mar) and «Панъ сотникъ**.** оп.» (Маріинскій 13 Apr); a semicolon
  «Убѣжденія г-жи Обрэ**;** ком.» (Малый 5 Apr); no comma at all in «Die fünf Frankfurter Lustsp.» (Михайловскій
  10-12 Mar) and «Lottchens Geburtstag Lustsp.» (16 Mar, with «Tanzpoeme,» ending in a comma). Not representable in
  title + genre, so the database keeps the comma form.

## Repertoire 1912-13, full re-read audit (added 2027-01-01)

Read by two blind readers, checked on the scan by checker agents and zoomed by Claude
(`docs/eval/full_reread_audit_2026-12-24/findings.md`, "Repertoire 1912-13"). Stored as printed. The scan sweep section
above (2026-11-25) already lists the season's title and note misprints.
- **Wrong sort:** «Князь Игорь, **сп.**» for оп. (Маріинскій 10 Jan 1913, p. 30): a whole с, the same shape as the с
  of «Пснед.» on the page. Kept on the opera by `work_artform_overrides.csv`.
- **Raised points for stops:** «Чайковскаго·» (Александринскій 26 Aug bill); «истор· хроника·» (Малый 5 Sep);
  «сюита·» (Маріинскій 23 Sep); «pièce·» (Михайловскій 25 Sep); «Двѣнадцатый годъ·» (Александринскій 24 Feb);
  «симф· поэма.» (Маріинскій 31 Mar); «драмат· хроника.» (Александринскій 17 Apr); «драмат· хроники» (Малый 21 Apr
  bill); «драматич· поэмы.» (Михайловскій 26 Apr); «народн· драма.» (Александринскій 29 Apr). Probably raised or
  wrong-fount stops rather than misprints proper.
- **A comma for the final stop:** «Романъ тети Ани, пьеса**,**» (Александринскій 3 Nov).
- **Title/genre separators:** a stop for the comma in «Отъ ней всѣ качества**.** ком.» (Александринскій 24 Sep), «Le
  million**.** pièce.» (Михайловскій 30 Sep) and «Messieurs les Ronds-de-Cuir**.** pièce.» (Михайловскій 7 Feb); an
  ellipsis with no comma in «Une femme passa... com.» (Михайловскій 6 Oct), with four dots on 9 Oct. Not representable
  in title + genre, so the database keeps the comma form.

## Box-office pass (added 2027-01-01)

- **Damaged digit, Repertoire 1896-97:** Большой 26 Nov 1896 «8?4 р. 46 к.» («О время!» + «Ѳедулъ съ дѣтьми»): the
  middle digit is broken type, a top bowl and a thin stroke down the right with no lower bowl. The printed season total
  («Смѣшанныхъ (опера и драма)», 3,527 р. 98 к.) gives 884.46; stored «884 р. 46 к.» (RG 2027-01-01).
  `docs/eval/reconciliation/boxoffice_pass_2027-01.md`.

## Box-office pass step 5 (added 2027-01-01)

- 1903-04 Repertoire p. 26, Маріинскій 31 Jan 1904: «Корневильскіе коловола, комич. оп.» (в for к; checked by Claude at 4x). Raw had stored «колокола»; restored to the print 2027-01-01 (RG "Restore it", promoted 04adf233 -> 476226b4), alias in work_title_aliases.csv, same work.
