# Entity/field schema (draft v1)

Informed by `structural_survey.md`. Two entity families, six tables. Designed so
that structural drift found in the survey (growing role hierarchies, changing
theater rosters, multi-period tenures) is *data*, not schema — we don't want a
model that needs a migration every time the printed source adds a role.

Transcription unit for the Spiski tables is **one row per printed appearance in
one volume** (a "person entry"), not a deduplicated master person record.
Linking the same person across years/volumes is a separate, later task (name +
patronymic + overlapping dates) — attempting it during transcription would mean
guessing at identity while we're still trying to get the printed page faithfully
captured.

Dates: store the printed string verbatim always (`*_date_text`), plus a parsed
[Undate](https://github.com/dh-tech/undate-python) value (`*_date_undate`) using
its partial/uncertain-precision model where the print is genuinely ambiguous.
No Gregorian conversion — the source is Old Style (Julian) throughout, and we
decided to keep it as printed.

Vocabulary (RG, 2026-10-22): an **event** is one theater on one date in one
session (morning, evening, or unspecified when the day had only one), a row of
`event_entry` / `research.event`; it can contain more than one **performance**,
one work on its bill (`event_entry_performance` / `research.performance`).
Receipts belong to the event. Not "evening" or "night": events include
matinees, and event counts include `no_performance` and `not_captured` rows
unless said otherwise. A date when a theater gave nothing is a **no-performance
event** (`event_status = no_performance`; a dash in the printed cell), not a
"dark" night or day; "closed" only where the yearbook gives a reason (Lent, mourning). "Session" means only the slot (`time_of_day`) and the
raw JSON's `"sessions"` key, which keeps its name (renaming it would mean
re-extracting); the dated ledger in `docs/eval/known_issues.md` still says
"session" for an event. (`season_stat_check`'s `repertoire_sessions`-style
columns were renamed `repertoire_events` etc. the same day.)


**Decided 2026-10-22, BUILT the same day — discipline and company (RG).** `art_form` became
`discipline`: the kind of performing art, defined by its personnel (RG: Russian and French
drama "don't feature the same actors (unlike opera singers)"). Values: `ballet`, `opera`,
`Russian drama`, `French drama` for the Directorate's troupes ("opera", not "Russian opera":
"they didn't call it 'Russian opera'"); visiting troupes take a discipline by the same rule
instead of the catch-all `visiting troupe`: `German drama`, `Italian drama`, `French drama`
(Réjane, Bernhardt), `Russian drama` (Moscow Art Theatre), `Japanese drama`, `Italian opera`
(Moscow 1893-94, 1896-97; Угетти 1899-1902), `German opera` (SP 1897-98), `opera` (Любимовъ's
Russian-language troupe), `German operetta` (the Vienna operetta troupe, SP 1900-02, and
the German-language «Die Fledermaus», Михайловскій 1909-10), `Siamese dance` (the Siamese
court troupe, RG; 28 and 29 Oct 1900, where the Repertoire prints only the annotation, so it
appears in `research.event.disciplines` / `companies` and on no performance). A new `company` column =
city + discipline for the Directorate's seven companies ("St. Petersburg ballet", "Moscow Russian
drama", "St. Petersburg French drama" …), RG: troupe and company "are both defined by city + the type of art", the
exceptions being visiting troupes, which get their own name (from the annotation) or a
placeholder ("visiting German drama troupe, St. Petersburg", "visiting Italian opera troupe,
Moscow" …) for the unnamed German-language and Italian opera seasons. "Art form" is
left free for what a work is. `item_kind` / `item_kind_basis` / `research.event.item_kinds` became
`genre_family` / `genre_family_basis` / `genre_families` (RG: "a much better description"),
values unchanged; the three genre levels are printed genre (`verbatim_genre`) → normalised
genre (deferred) → genre family.
---

## Shared: `source_pages.csv`

One row per digitized page. Every other table's `page_id` joins here.

| column | type | notes |
|---|---|---|
| `page_id` | string (PK) | synthetic, e.g. `RepertoireTables_1898-99_p019` |
| `entity_type` | enum | `Repertoire`, `Administrators`, `BalletArtists`, `Musicians`, `ProductionTeam`, `TheaterSchoolStaff`, `Graduates`, `ProductionStats` |
| `season` | string | academic year as printed in the filename, e.g. `1898-99` |
| `city` | enum, nullable | `SP` \| `Moscow` — only meaningful for BalletArtists/Musicians, which are split at the file level |
| `source_file` | string | original PDF filename |
| `source_page_index` | int | 0-based page index within the PDF |
| `printed_page_number` | string, nullable | the page number printed on the physical page (verbatim — some are stylized like `— 115 —`) |

---

## Spiski family (Administrators, BalletArtists, Musicians, ProductionTeam,
## TheaterSchoolStaff, Graduates once sourced)

### `person_entry.csv`

One row per person per printed appearance.

| column | type | notes |
|---|---|---|
| `entry_id` | string (PK) | |
| `page_id` | FK → source_pages | |
| `entity_type` | enum | same set as above, restricted to the Spiski types |
| `institution` | string | top-level heading, verbatim, e.g. `Императорское С.-Петербургское Театральное Училище` |
| `heading_path` | string, nullable | every heading between the institution and this person's own entry, verbatim, top-to-bottom, joined with ` / ` (e.g. `Хозяйственное отдѣленіе / Полицiймейстеры / Маріинскій театръ`). Nesting depth is not fixed across types or years (survey found up to 4 levels). **Originally split into separate `department`/`position` columns; collapsed after the first extraction smoke test showed the boundary between "standing department heading" and "this person's specific role" is a visual/typographic judgment call (indentation, bold weight) that a model can't reliably reproduce from text alone.** If a clean single "role" value is needed for analysis, derive it downstream (e.g. last segment of `heading_path`) in the analysis layer rather than forcing the split at capture time. |
| `list_number` | string, nullable | the printed enumeration (`1.`, `52.`) — many entries are unnumbered (e.g. named officers before a numbered artist list) |
| `family_name` | string | verbatim, including printed ordinal suffixes (`Алексѣева 1-я`) |
| `first_name` | string, nullable | verbatim — some foreign-staff entries print family name only |
| `patronymic` | string, nullable | verbatim |
| `rank_or_title` | string, nullable | Despite the one name, corpus-wide content shows this holds two genuinely different kinds of fact, and their mix varies sharply by `entity_type`. **RANK** — institutionally conferred status: a Table-of-Ranks civil/court grade (`ст. сов.`, `колл. сов.`, `надв. сов.`, `тит. сов.`, `неимѣющій чина`...) or a court honorific (`Солистъ Двора Его Императорскаго Величества`, `Заслуженный артистъ Императорскихъ театровъ`) — dominant in Administrators (1483 non-blank) and much of TheaterSchoolStaff (543). **TITLE** — how the Yearbook labels the entry: an occupational role (`Капельмейстеръ`, `Концертмейстеръ`, `Репетиторъ балета`, a dual-role note like `(онъ же и библіотекарь Музыкальной библіотеки)`), a subject taught functioning as a teacher's title for TheaterSchoolStaff (`Танцы`, `Музыка`, `Французскій языкъ`, `Исторія`), or a workshop specialty functioning as a costumer/wigmaker's title for ProductionTeam (`Мужскіе парики`, `Женскіе костюмы балетной и французской труппъ`) — dominant in Musicians (52) and BalletArtists (60). Two further shapes land in this field but are **neither** rank nor title: BalletArtists' `1-я`/`2-я`/`3-я`/`4-я` values, confirmed by query (not assumed) to be a name-disambiguation device rather than a seniority marker — every instance checked pairs a distinct patronymic with each ordinal within a shared surname on the same page (e.g. Иванова: Елена Павловна=1-я, Марія Ѳедоровна=2-я, Александра Ивановна=3-я, Наталья Евдокимовна=4-я) — the same convention already printed directly into `family_name` elsewhere in the corpus (see `family_name`'s own note above, `Алексѣева 1-я`); a stray instance of that convention, not a new kind of fact — relocated onto `family_name_clean` rather than tagged-and-dropped. And dual-role/cross-reference notes (`(онъ же и режиссеръ)`, `(см. СПБ. балетъ)`) — administrative notes that happen to land here, conceptually closer to `tenure_note_text` — relocated onto `tenure_note_text_clean` (scan-verified first: print order is note-then-date, e.g. `Вальцъ, Карлъ Ѳедоровичъ (онъ же и декораторъ) (съ 3 октября 1861 г.)`), the same contamination pattern already fixed for `instrument` (known_issues.md #66). **This split is implemented, not just characterized** — `analysis.person_entry.rank_clean`/`title_clean` (pure SQL derivation, `raw.person_entry.rank_or_title` itself stays untouched/verbatim), `rank_or_title_excluded_reason` (audit-only, tags the 48 rows that are neither rank nor title after the two relocations above), and `research.person_appearance.rank`/`title` in place of the old `rank_or_title` column. **ProductionTeam addendum (2026-10-03, issue #132)**: the raw extraction put a workshop specialty ("Мужскіе парики", "Женскіе костюмы оперной и русской драматической труппъ") in `rank_or_title` on 43 rows but left it inside `tenure_note_text` on 204; `analysis.person_entry.title_clean` now carries it for every ProductionTeam row (trailing period dropped) and `tenure_note_text_clean` no longer repeats it. Raw is untouched; no other entity type is affected. Full write-up, including the classification's validation (0 mismatches against a Python reference across all 2208 non-blank values) and a DuckDB RE2-vs-Cyrillic gotcha hit along the way, in known_issues.md #67. |
| `service_class` | string, nullable | Table-of-Ranks class where printed (`VII кл.`) — survey found this starts appearing by 1907, absent in 1890-91 |
| `instrument` | string, nullable | Musicians only. A structured extraction sitting alongside `tenure_note_text`, not derived from it downstream — the opposite design call from `heading_path`'s department/position split above, and deliberately so. `heading_path` stayed one verbatim field because the department/position boundary is a visual/typographic judgment call (indentation, bold weight) a model can't reliably reproduce from text alone. An instrument name isn't that: it's a closed vocabulary (~40 known instrument names, see `_KNOWN_INSTRUMENTS` in `pipeline/parse_and_validate.py`) appearing as a literal, recognizable token in the sentence — the same kind of well-defined pattern that already justifies asking the model for structured `service_periods` (→ `person_entry_service`) alongside the verbatim tenure note, not a reason to avoid a dedicated column. `tenure_note_text` and `instrument` are also not simply the same fact in two places: cross-reference-stub rows routinely carry an instrument with no date in the same row (the date lives on a different "home" page), so `instrument` is independently useful information the verbatim field doesn't always carry in a fixed position. In practice `tenure_note_text` is genuinely messy free text (missing parens, missing dates, cross-reference-prefixed, dual-role parentheticals, compound dates, service/death notes appended) — every edge shape found and fixed in the #54-#65 issue arc was tractable specifically because the extraction lives in Python (a real lexicon, a boundary-safety check, page/index-keyed hand-fixes checked against scans), not as SQL regex reconstructing it from the raw sentence. |
| `subject_taught` | string, nullable | TheaterSchoolStaff only |
| `tenure_note_text` | string, nullable | the full parenthetical/trailing tenure note, verbatim, uncleaned — the source of truth `person_entry_service` rows are parsed from |
| `credit_summary_text` | string, nullable | the full performance-tally text for BalletArtists (e.g. `Въ 11 балетахъ—33; въ 8 операхъ—43. Всего—76 разъ`), verbatim — source of truth for `person_entry_credit` rows |

### `person_entry_service.csv`

Child of `person_entry`. Exists because tenure notes can describe **more than
one period** for the same person (survey found e.g. "съ 14 іюня 1879 г. по 1
іюля 1899 г. и съ 1 декабря ... г." — left and rejoined) — a single start/end
pair on the parent row can't represent that faithfully.

| column | type | notes |
|---|---|---|
| `period_id` | string (PK) | |
| `entry_id` | FK → person_entry | |
| `period_order` | int | 1-based, order as printed |
| `start_date_text` | string, nullable | verbatim, e.g. `съ 1 мая 1882 г.` |
| `start_date_undate` | string, nullable | Undate-serialized |
| `end_date_text` | string, nullable | verbatim; null = still active as of this volume |
| `end_date_undate` | string, nullable | Undate-serialized |
| `end_type` | enum, nullable | `died` (†) \| `left service` (`Оставилъ службу`) \| `other` \| null (still active) |

### `person_entry_credit.csv`

Child of `person_entry`. BalletArtists performance tallies — both the
category totals and the optional named-role breakdown ("Въ томъ числѣ:
Спящая красавица (красавица)—5") are unbounded in count, so both go here
rather than as wide columns.

| column | type | notes |
|---|---|---|
| `credit_id` | string (PK) | |
| `entry_id` | FK → person_entry | |
| `credit_type` | enum | `category_totals` \| `named_work` |
| `label` | string | for `category_totals`: `балетахъ`/`операхъ`/`драмѣ`/`Всего`; for `named_work`: the work title |
| `role_name` | string, nullable | only for `named_work` — the character name in parens |
| `category_production_count` | number, nullable | only for `category_totals` rows other than `Всего`: the count of distinct productions in that category (the "10" in "Въ 10 балетахъ—45"), parsed from `credit_summary_text`. Null when the sentence doesn't print this figure (checked against the real corpus: present for 5,711/7,255 credit_summary_text values, 79%) |
| `category_credit_count` | number | the count after the dash (the "45" in "Въ 10 балетахъ—45"); usually an integer, but the printed ledger occasionally uses a fractional value (e.g. `.5`) for a role split between two artists — kept as printed, not rounded |

---

## Repertoire family

Long/tidy by design — per the survey, the theater roster itself changed twice
in this 18-year run (5 combined columns → 3+2/3 separate blocks, with a third
Moscow venue added), so theater cannot be a fixed column set.

### `event_entry.csv`

One row per (date, session, theater) box-office record — this is the grain
receipts are actually printed at, even when multiple works share the bill.

| column | type | notes |
|---|---|---|
| `event_id` | string (PK) | |
| `page_id` | FK → source_pages | |
| `season` | string | |
| `city` | enum | `SP` \| `Moscow` |
| `date_text` | string | verbatim day+weekday, e.g. `31 Четвергъ` |
| `month_text` | string | verbatim month header this row falls under |
| `year_text` | string | verbatim year(s) as printed at the top of the block, e.g. `1898 г.` or `1898—1899 гг.` |
| `date_undate` | string | Undate-serialized calendar date (Julian, as printed) |
| `time_of_day` | enum | `unspecified` (single performance) \| `morning` (`УТРО`) \| `evening` (`ВЕЧЕРЪ`) |
| `theater` | string | verbatim theater name — value, not column: `Маріинскій`, `Александринскій`, `Михайловскій`, `Большой`, `Малый`, `Новый`, or others as they appear |
| `event_status` | enum | `performed` \| `no_performance` — see below |
| `bill` | string, nullable | work titles and genres verbatim, e.g. `Коппелія, бал. Танцы и группы изъ балета Талисманъ` |
| `receipts_text` | string, nullable | verbatim, e.g. `3462 р. 15 к.` |
| `receipts_rubles` | int, nullable | parsed |
| `receipts_kopecks` | int, nullable | parsed |
| `annotation` | string, nullable | benefit-performance / anniversary / charity notes printed in the cell, verbatim. A genre-less occasion line printed as a heading at the top of a cell («Бенефисъ г. X.», «Спектакль въ пользу ...», «Концертъ въ пользу инвалидовъ.») belongs here and not in `works` (issue #151, follow-up 3: 83 such lines had been stored as work no. 1 in the 1890-98 spread seasons and were moved); a session with such a note and no work is an annotation-only special (issue #141). Genre-less lines set like work lines («Концертное отдѣленіе», «Дивертиссементъ», «Гимнъ», «Сцена г. ...») stay works |
| `printed_page_number` | string, nullable | the page number actually printed on the physical page this event appeared on — for citation. Lives here, not just on `source_pages`, because a two-page-spread `page_id` (1890-91–1897-98) can combine content from more than one physical printed page; the session's own `date_undate` picks out which one. Backfilled from a scan-verified reference table (`pipeline/parse_and_validate.py --printed-page-numbers`), never derived from `page_id`/render-index — that inference has produced real bugs before (see `docs/eval/known_issues.md`'s printed_page_number build-out). |

**`event_status` and the completeness problem it doesn't solve on its own.**
`no_performance` (formerly named `is_dark` — renamed because "dark cell" is
theater jargon, not intuitive to a researcher) means the model read an
explicit printed dash: the theater really was closed that date, and that's
a fact about the source, not a gap in our data. But a *third*, more common
situation isn't representable by any value of this column at all: the
model's recall on this table is non-deterministically incomplete (see
`docs/eval/known_issues.md` #1) and simply omits some (date, theater)
cells from its output entirely. A missing row and a row that was never
expected look identical from inside this table — you cannot tell "the
theater was open every day this month" from "we don't know what happened
on the 14th" by querying `raw.event_entry` alone.

That third state — **`not_captured`** — is deliberately *not* added as a
third literal value here, because it isn't something transcribed from the
page; it's an inference from "here's the date/theater grid this page
should cover, here's what we actually got, here's the gap." It belongs in
`analysis.event_entry` instead, built by `build_duckdb.py`: for
each Repertoire page, the expected theater roster (era- and city-aware —
see below) is crossed with the dates the page prints (every date with at least one
stored row), left-joined
against what was actually captured, and any missing combination is
inserted as a synthesized row with `event_status = 'not_captured'` and
no work/receipts data. This makes completeness directly queryable (e.g.
"what fraction of expected cells are `not_captured`, by season") instead
of invisible.

`research.event` carries these placeholders forward (`date_confidence =
'synthesized_gap'`) with one exception (`build_research_model.py`, RG
2026-09-26, known_issues.md #93): a placeholder is left out when a real
event on the same page and theater resolves to the same *research-layer*
date. That happens when a printed day is misprinted (the analysis layer
places the gap on the true day, while the real row's date is only
corrected later by `validate_performance_dates.py`'s overrides), or when
a page's header can't be parsed and `RESEARCH_PAGE_MONTH_OVERRIDES`
supplies its month. `analysis.event_entry` keeps every placeholder
unchanged.

Two assumptions this reconciliation rests on, both worth stating rather
than leaving implicit: (1) the expected dates are the
dates the page prints, not every calendar day between its first and last
date: RG 2026-12-29, "not to add dates to the database that aren't printed,
whether its for Lent or other unprinted spans". The table skips closures
(Lent weeks; 20 Oct-31 Dec 1894, the mourning closure after Alexander III's
death) and those days get no events at all. Before 2026-12-29 the grid ran
from the page's min to max date and filled such spans with placeholders.
A printed row that lost every cell in extraction is therefore not caught
here (the full re-read audit reads every row against the scan); (2) the "expected" theater roster
per page is inferred from which cities actually appear among that page's
*captured* events (for post-1898-99 single-city-block pages) or assumed
to be both cities (for pre-1898-99 combined pages, keyed on season) — see
`docs/structural_survey.md` for the era boundary and the Новый театръ
introduction date this depends on. If a page loses *every* event for an
entire city block to a recall failure, this method can't detect that gap
(there's no surviving evidence of which city was expected), which is a
known limit, not a silent error.

### `event_entry_performance.csv`

Child of `event_entry` — a bill can list more than one performance under a
single receipts figure (e.g. two one-act comedies).

| column | type | notes |
|---|---|---|
| `performance_id` | string (PK) | |
| `event_id` | FK → event_entry | |
| `performance_order` | int | 1-based, order printed in the cell |
| `performance_title` | string | verbatim. `[?]` marks a character the scan can't show (e.g. a digit hidden in the binding fold: "[?]-е д. бал. Пахита"); brackets never occur in printed titles (RG, 2026-09-29, issue #115). **Line-ending stop:** a title with no genre after it (a bare title «Гимнъ», a scope line «3-е д. бал. Раймонда») is stored without the stop that ends the printed line; the printed stop is recorded in the cell's `_fix_note` in raw JSON (RG 2027-01-02). Kept: stops that end an abbreviation («Chéri! vaud.») and stops after a descriptive phrase standing for the genre («Вожди, пять эпизодовъ изъ жизни.»). The `genre` column keeps its printed punctuation («пьеса.», «пьеса,», «сюита·») |
| `genre` | string, nullable | verbatim abbreviation (`оп.`, `бал.`, `ком.`, `др.`, `сц.`, `вод.`, `траг.`, `пьеса`, `карт.`, etc.) |

---

## Research-layer event and performance columns added 2026-10-12

Built by `build_research_model.py` (`build_art_forms`, `EVENT_FLAG_RES`); nothing here changes
`raw` or `analysis`. Rulings and open points: `docs/eval/known_issues.md`, entries of 2026-10-12.

**`research.event`**

| Column | Meaning |
|---|---|
| `time_of_day` | `morning` / `evening` / `unspecified`, as in `event_entry.time_of_day`. The yearbook labels a session only when a theater had two on one day, so `unspecified` is the single session of its day, not "unknown". One exception to "as in": a printed label that is a misprint is corrected here only (`RESEARCH_TIME_OF_DAY_OVERRIDES` in `build_research_model.py`), while raw keeps the print: Большой 17 Apr 1911, a split cell with «УТРО.» on both halves, whose second half is `evening` here (RG, 2026-12-31) |
| `receipts_verbatim` | the receipts as printed (`receipts_text`), beside the parsed `receipts_total_kopecks` |
| `annotation` | the printed heading or note of the cell (`event_entry.annotation`), verbatim |
| `is_benefit`, `is_charity`, `is_free`, `is_student_performance`, `is_reduced_price` | wording classes of the annotation (benefit / «въ пользу», «благотворительный» / «безплатный» / «для учащейся молодежи» / «по уменьшеннымъ цѣнамъ», with their French and German forms). They record what the annotation says and are not a judgement about prices. `is_benefit` is also set by a «Bénéfice de …» line stored as a performance title. A cell whose banner was not transcribed has all five false. One exception to "what the annotation says": `is_free` is also set from `pipeline/research_corrections/free_period_notes.csv`, for a note printed once that covers a run of days (Moscow, May 1896: «Всѣ послѣдующіе спектакли до конца сезона — безплатные.») |
| `has_anthem` | the bill includes the anthem |
| `n_works` | performances on the bill, not counting the anthem and heading lines stored as titles |
| `disciplines` | the distinct disciplines on the bill (see `research.performance.discipline`), in the fixed order of `DISCIPLINES` in `build_research_model.py`, joined by `; ` (`ballet; opera`). NULL when no performance on the bill has one. Was `art_forms` until 2026-10-22 |
| `companies` | the distinct companies on the bill (see `research.performance.company`), joined by `; ` (`Moscow ballet; Moscow opera`). NULL when no performance on the bill has one |
| `genre_families` | the distinct genre families on the bill (see `research.performance.genre_family`), in a fixed order, joined by `; ` (`ballet; opera; play; concert`). An event the Repertoire prints as a concert heading with no titled work reads `concert`. NULL when nothing on the bill has a kind |

**`research.performance`**

| Column | Meaning |
|---|---|
| `genre_family`, `genre_family_basis` | WHAT the item was, whoever gave it (RG, 2026-10-13; named `item_kind` until 2026-10-22): `ballet`, `opera`, `operetta`, `play`, `comedy-ballet`, `pantomime`, `divertissement`, `concert`, `recitation / reading`, `lecture`, `tableau / apotheosis`, `cinema`, `anthem`, or NULL (a handful of titles that cannot be placed). Derived from the printed label and title. `play` covers every spoken-drama label; the sub-type (comedy, drama, vaudeville, fairy tale …) is in `verbatim_genre` and is not normalised. A normalised genre between the two (comedy, drama, tragedy, vaudeville, шутка … across languages and spellings) was considered and deferred (RG, 2026-10-22): it would pay off mainly for drama; for ballet and opera nearly every performance prints «бал.» / «оп.», and the rarer labels («феерія», «фант. бал.», «опера-былина») each belong to one or two works. An operetta is `operetta` whichever company gave it; a divertissement is `divertissement` whether or not it is known to have been danced (`discipline` says `ballet` where it is). Concert and cinema are genre families only and have no `discipline` |
| `discipline` | the kind of performing art of the troupe that gave it, defined by its personnel (RG, 2026-10-22; named `art_form` until then): `ballet`, `opera`, `Russian drama`, `French drama` for the Directorate's troupes; for a visiting troupe the same rule gives `German drama`, `Italian drama`, `French drama`, `Russian drama`, `Japanese drama`, `Italian opera`, `German opera`, `German operetta` or `opera` (see the note at the top of this file). Decided by company, not by printed genre label (RG, 2026-10-12): a troupe is visiting when the yearbook prints no productions list for it, which covers the German-language performances of the whole period, the Italian and German opera seasons, and guests named in an annotation. Operettas go with the company that performs them (opera at the Маріинскій and Большой, Russian drama elsewhere). Comedy-ballets («ком.-бал.») are Russian drama. A work whose record has no genre takes, per performance, the genre printed on that performance, or else the genre printed for the same work in the same season (RG: "as long as they are in the same season"); the basis says so. NULL = deliberately unassigned: the anthem, a title with no genre printed that season, a divertissement outside ballet, a cantata |
| `company` | the troupe that gave it: city + discipline for the Directorate's seven companies (`St. Petersburg ballet`, `Moscow opera` …); a visiting troupe's own name from the event annotation (`Moscow Art Theatre`, `Vienna operetta troupe` …), or a placeholder when none is printed (`visiting German drama troupe, St. Petersburg`). NULL with `discipline` |
| `discipline_basis` | the rule that decided, in words (was `art_form_basis`). Read it before relying on an edge case; `docs/eval/art_form_review_2026-10-12.csv` lists the unassigned and doubtful ones |
| `includes_dance`, `includes_dance_basis` | a performance that is not a ballet but belongs to a work known to contain dancers (RG, 2026-10-12): the comedy-ballets, and the operas listed in `pipeline/entity_curation/works_with_dancers.csv` from named roles in the ballet rosters and from the season reviews. A performance is marked only in a season and city for which there is evidence (RG: "we can assume that all the performances of a production in one season were similar, but not beyond that"). The basis starts `direct:` when the source names that very performance or the printed genre is «ком.-бал.», and `season:` when dancers are attested in the work in that season and city. Excerpts are not marked from their parent work (an excerpt need not include the danced act); an excerpt is marked only when `works_with_dancers.csv` names it by its printed title with a blank genre, because the source places the dancing in an act it contains (RG, 2026-10-29: «Юдифь» acts 3-4, 11 Jan 1905). **The value is yes or blank, never no** (RG): blank means "not known", because the rosters credit dancers with 10 to 25 operas a season but name only a handful of them |
| `performance_source`, `performance_source_note` | `repertoire` for every performance the Repertoire prints. `supplied: …` for a performance the Repertoire cell does not name but another part of the same yearbook does (`pipeline/research_corrections/supplied_performances.csv`; RG, 2026-10-12), either on a cell that names no work or, with `adds_to_bill`, as an item missing from a printed bill when two other sources agree (first case 30 Nov 1903, «Волшебная флейта»; RG, 2026-10-29). A supplied row has no `verbatim_title`, no `performance_order`, and is not counted in `work.appearance_count`; the note gives the evidence. `repertoire; work from …` for a performance the Repertoire does print but whose work the research layer takes from another part of the yearbook (`performance_work_overrides.csv`; first case 25 Jan 1904, «бал. Пахита» shown as its 3rd act per the ballet list): `verbatim_title` keeps the Repertoire's wording, `work_id` is the corrected work. Filter on `performance_source = 'repertoire'` for what the tables alone print |
| `is_ceremonial` | the anthem («Гимнъ», «Hymne»): "not a work, per se, but a ceremonial item" (RG). Still linked to its `work_id` |

A guest who performs in Russian or French looks like the house troupe unless the annotation names
the troupe; guest soloists appearing with a house troupe («Спектакль съ участіемъ …») are
classed with that troupe.

## Open questions to revisit once Graduates/ProductionStats are sourced

- Confirm Graduates fits the Spiski shape as-is (likely: institution = the
  theater school, position = graduating class/specialty, plus a graduation
  date instead of a tenure start).
- ProductionStats: settled (2026-10-09, below). It is a season aggregate (a count and
  receipts per category and theater), not an event table, so it has its own tables.

---

## Productions lists (BalletProductions) — `production_entry`, `production_entry_performance`

The per-season list of productions (списокъ пьесъ), "Балетъ" section,
one list per season × city (known_issues.md #101). Verbatim tier: the
printed description is NOT split into genre / acts / roles here — that
belongs to the research layer. CSVs: `outputs/<run>/parsed_verified/`, loaded into
`raw.*` by `pipeline/load_productions.py`. The creator names are split
out of `description_text` into `analysis.production_entry_credit`
(below).

### `production_entry` — one row per printed entry

| column | type | notes |
|---|---|---|
| `production_entry_id` | string, PK | `{page_id}__e{NNN}` (a page-break entry keeps its first fragment's ID) |
| `page_id`, `season`, `city` | string | city from the filename (`SP`/`Moscow`) — never printed on the page |
| `section_heading` | string, nullable | "Балетъ", or null on a continuation page |
| `printed_page_number` | string, nullable | "32-33" for a two-page spread; null if not printed |
| `entry_order` | int | order on the page |
| `list_number` | string | printed number, without `*` |
| `is_premiere` | bool | `*` printed before the number |
| `title` | string | bold / letter-spaced words only |
| `description_text` | string | everything between title and "Исполненъ", verbatim: genre, acts/scenes, authorship, a regular-type parenthetical title. Three asterisks printed as a triangle (an asterism: a withheld name) are recorded as the single character **⁂** (U+2042), e.g. "Петипа и Г⁂" — search for ⁂, not "***". Who is behind a pseudonym is research-layer information, never written into this field |
| `performed_text` | string | "Исполненъ: …" verbatim, up to (not including) "Всего" |
| `total_text` / `total_count` | string / int | "Всего—N разъ." and N (integer taken from the printed text) |
| `post_total_text` | string, nullable | text printed after Всего (extra part-performances not counted in the total) |
| `n_dates` | int | counted dates (excludes `outside_total`), comparable to `total_count` |
| `fragment` | string, nullable | `merged` if the entry spanned a page break |

### `production_entry_performance` — one row per printed date

| column | type | notes |
|---|---|---|
| `production_performance_id` | string, PK | `{production_entry_id}__d{NNN}` |
| `production_entry_id` | FK | |
| `date_order` | int | printed order (not always chronological in the print) |
| `year_text`, `month_text`, `day_text` | string | verbatim, year/month carried forward as the print implies |
| `note` | string, nullable | the per-date parenthetical, e.g. "2-я и 3-я карт." |
| `outside_total` | bool | a part-performance printed after Всего |
| `date` | ISO date, nullable | derived from the list's **season** (Aug–Dec = the season's first year, Jan–Jul = its second), not from the printed year (RG, 2026-09-28): the list belongs to its season by provenance. NULL if the printed day is impossible ("38 декабря") |
| `year_printed_matches_season` | bool, nullable | false when the printed year differs from the one the season implies (4 rows, e.g. "1897 г.—февраля 12" in the 1897-98 list); the printed year stays verbatim in `year_text` |

### `analysis.production_entry_credit` — one row per (name, role) mention in `description_text`

Built by `pipeline/build_production_credits.py` (issue #133): rule-based
parsing of the verbatim description, plus an explicit override list.
No new facts. Names stay exactly as printed (case endings, orthography,
the print's own slips). Converting them to the nominative and linking
them to persons belongs in the entities layer.

| column | type | notes |
|---|---|---|
| `credit_id` | string, PK | `{production_entry_id}__c{NN}` |
| `production_entry_id` | FK → `raw.production_entry` | |
| `credit_order` | int | printed order within the description; a name with two roles ("соч. и музыка") gives two consecutive rows |
| `name_printed` | string | verbatim, e.g. "М. И. Петипа", "Сенъ-Жоржа", "Л. И. Ивановымъ", "Тальони (отца)", "Г⁂", "⁂", "К. В." |
| `honorific_printed` | string, nullable | барона / князя / г-на / г. / гг. / лорда, as printed before the name. **Lower-case г. (гг.) is the honorific (господинъ); capital Г. is an initial** and stays in `name_printed` (RG, 2026-10-05), even where it doesn't match the person's known first name (Г. Минкуса, Г. Гертеля, Г. Сенъ-Жоржа, Г. Оге…, all as printed) |
| `qualifier_printed` | string, nullable | words scoping the credit, e.g. "4-го д.", "«Оживленнаго сада»", "нѣкоторые нумера", "частью", "«Конекъ-Горбунокъ»" |
| `role_text` | string, nullable | the printed role words, verbatim ("соч.", "музыка", "поставленъ балетмейстеромъ", "сюжетъ заимствованъ изъ сказки"…); null when the name follows the genre with no role word ("Балетъ Нюитера и С. Леона") |
| `role_category` | string | coarse label derived from `role_text`: `author` (соч., or no role word). "Соч." covers the ballet's authorship as a whole, scenario and choreography. These were often done by one person or shared between two (RG, 2026-10-03), so it is deliberately not split into librettist vs choreographer, `libretto` (либретто / программа / сюжетъ + a person / составлен(ъ/а)), `music`, `instrumentation`, `staging` (постановка / поставленъ / танцы…), `source` (the author of the tale/poem/novel the ballet is based on) |
| `is_pseudonym` | bool | name contains ⁂ |
| `is_collective` | bool | "и др.", "и друг.", "разныхъ авторовъ" — not a person |
| `note` | string, nullable | parser notes on an individual reading |

The same printed surname can be different people, and `role_category`
keeps them apart: "сказки **Перро**" (`source`, Charles Perrault) vs
"соч. Ж. **Перро**" (`author`, Jules Perrot).

### `research.production_date` — one row per printed list date (added 2026-11-03)

Every date the ballet productions lists print (`raw.production_entry_performance`, 2,374 rows), carried into research
(RG, 2026-11-03, research-layer review), with the Repertoire event and performance it names.

| column | meaning |
|---|---|
| `production_date_id` | = `raw.production_entry_performance.production_performance_id` |
| `production_id` | -> `research.production` (the list entry) |
| `date_order` | position of the date in the entry |
| `date` | the date as parsed; for a confirmed misprint (`LIST_DATE_PRINT_TYPOS`), the intended date |
| `day_printed`, `month_printed`, `year_printed` | as printed |
| `note` | the list's note on the date, verbatim («3-е дѣйствіе», «утро», «прологъ» ...) |
| `outside_total`, `year_printed_matches_season` | flags from raw |
| `date_correction_note` | why `date` differs from the print (misprints only) |
| `event_id`, `performance_id` | the Repertoire event / performance it names, only when the match is unique |
| `n_matched_events`, `match_note` | `matched`; `matches N performances of one event` (event set, performance not); `matches N events that day` (neither set; e.g. «2 раза: утромъ и вечеромъ»); `no Repertoire performance that day names this ballet` |

Matching (`_list_date_matches`, shared with `ballet_list_matches`): same city and date, title equal after `norm()`, a
curated alias, or the work is an excerpt of it. A date left empty is then tried against research's own titles on that
day (a corrected misprint such as «Шоиеніана», or a performance supplied from the list itself). Where a day has a
morning and an evening event, the list's «утро» / «вечеръ» note picks one.

---

## Season production stats — `season_stat_*` (raw) and `research.season_stat_*`

The yearbook's printed totals page for each season ("Всего въ теченіе сезона … было
спектаклей": counts, and from 1893-94 receipts and footnotes, per category and
theater). 19 pages, 1891-92 to 1910-11, none for 1890-91 (the page type starts in
1891-92) and none found for 1905-06. Hand-transcribed and checked on the scans
(`docs/season_stats/`, edited in `_build.py`), loaded by `pipeline/load_season_stats.py`.
These are season aggregates with no event key, so they sit beside the event tables and
do not join into them.

**Raw tier (verbatim):** `raw.season_stat_page` (season, printed page, heading, format),
`raw.season_stat_line` (one row per printed line with a number: `line_kind` is `venue`,
`part`, `subtotal` or `category`; `category_verbatim` as printed, `category` with the
ditto resolved; `count`; `receipts_verbatim` and `receipts_kopecks`; `footnote_refs`),
`raw.season_stat_footnote`, `raw.season_stat_dated_note` (jubilees and benefits listed by
date, from 1909-10). A number the print gets wrong stays as printed, with a `note`.

**Research tier:**

| table | one row per | notes |
|---|---|---|
| `research.season_stat_line` | printed line | the raw lines with `city` as `SP`/`Moscow`; PK (season, city, line_no) |
| `research.season_stat_footnote` | printed footnote | verbatim |
| `research.season_stat_check` | (season, city) | printed figures beside the same figures computed from `research.event` (below) |

`season_stat_check` columns: `printed_count` (every printed line with a number except the
ruled subtotals, which repeat their venue/part lines); `printed_count_with_receipts`;
`printed_receipts_kopecks` (sum of lines that print receipts; **NULL** in 1891-92 and
1892-93, whose pages print no receipts); `repertoire_events` (performed events, a
morning and an evening row counted separately); `repertoire_days` (distinct theater and
date); `repertoire_events_with_receipts`; `repertoire_receipts_kopecks` (sum of
`research.event.receipts_total_kopecks`); `repertoire_charity_text_events` and
`..._receipts_kopecks` (events whose annotation says «въ пользу»: from 1898-99 the page's own
footnote says its receipts EXCLUDE charity performances, so this is shown beside the
receipts, not subtracted, because which events the yearbook treated as charity is not
assumed); and the differences (Repertoire minus printed) `events_minus_printed`,
`days_minus_printed`, `receipts_minus_printed_kopecks`.

**How to read it.** This is a checksum on the Repertoire, not a correction of it, and a
difference is not an error in either source until a row is checked on the scans. Plain
events (`repertoire_events`) are the closest match to the printed counts (they beat both "days" and "only
receipted events" over the 34 seasons with a count-and-receipts page); the printed
count is usually within a few of them in the 1890s and drifts higher in the Repertoire
from 1901-02. 1907-08 and 1908-09 print category totals only, with no per-theater lines.
The genre- and theater-level comparison (families, ballet counted three ways) stays in
`pipeline/compare_season_stats.py`, because it needs judgment-based classification.

`research.season_stat_footnote.city` (added 2026-11-03, RG): SP or Moscow, from the lines that carry the footnote's
mark (a page numbers its footnotes in one run for both cities), or `page` for the heading's own note; the build stops if
a footnote is carried by both cities or by nothing.

`repertoire_receipts_kopecks` (and the charity-worded receipts and the receipts difference) are NULL, not 0, when no
performed event of that season and city prints receipts: the 1891-92 Repertoire prints none (RG, 2026-11-03).

### `research.season_stat_page` (added 2026-11-03)

A copy of `raw.season_stat_page`: one row per totals page (`source_file`, `printed_page`, `heading_verbatim`,
`heading_footnote`, `format`, `note`). RG, 2026-11-03, research-layer review: "Yes, add them". The 1909-10 dated notes
printed after each city's totals stay in `raw.season_stat_dated_note` only: every one repeats a Repertoire event heading
(`research.event.annotation`), so a research copy was added and then rolled back the same day (RG: "roll it back").

### `research.season_stat_gap`, `research.season_stat_gap_event` — the reconciliation ledger (added 2026-11-03)

`docs/eval/reconciliation/outcome_ledger.csv` loaded as it stands (RG, 2026-11-03, research-layer review: "Yes, load
it"): one row per difference the season reconciliations explained between the stats page, the Repertoire, the ballet
lists and the reviews (method: `docs/eval/reconciliation/README.md`). The CSV stays the source; a rebuild picks up new
rows, and the build stops if a line does not have the header's 14 fields.

| column | meaning |
|---|---|
| `gap_id` | the ledger's id, `<season>-NN` |
| `season`, `city`, `category`, `theater` | as written in the ledger (city may be «SP; Moscow»; category is the ledger's own word) |
| `events_gap_text`, `events_gap` | the event difference as written («±2», «+1 / −1» ...) and, when it is a plain integer, as a number |
| `receipts_gap_before_rub`, `receipts_gap_now_rub` | the receipts difference before and after the season's fixes, in rubles |
| `outcome` | `yearbook_own` (the yearbook disagrees with itself), `corrected`, `excluded_by_yearbook`, `classification`, `comparison_rule`, `open` |
| `event_ids_text`, `evidence`, `note`, `checked_by`, `checked_date` | verbatim |
| `n_events_linked` | how many of the gap's events are in `season_stat_gap_event` |

`season_stat_gap_event` (gap_id, event_id): the tokens of `event_ids_text` that are `research.event` ids. A ledger row
that names its events in words or by page («19 Mar 1897 Большой», «… (whole column)») has none; its text keeps them.

## Events with dancers — `research.events_with_dancers`, `research.events_with_dancers_performance` (added 2026-10-29)

A quick way to see the Repertoire events known to have had dancers in them (RG, 2026-10-29: "a way for me to view repertoire with dancers quickly and easily"). Both are **views** over `research.event` / `research.performance`, rebuilt at the end of `build_research_model.py`, so they always follow the main data: a new row in `pipeline/entity_curation/works_with_dancers.csv` brings its events in on the next build. `build_datasette.py` copies them into the sqlite export as plain tables (a snapshot as of that export).

**Rule.** An event is in when any item on its bill is a ballet (`discipline = 'ballet'`) or is known to include dancers (`includes_dance`). RG's rulings, 2026-10-29: the **whole event** is kept, every item on the bill, so receipts stay matched to what was performed; **confirmed only** (a drama bill ending in a divertissement, pantomime or tableau is not in unless dancers are known); **no opera-only events** (an opera is in only with a ballet on the bill or known dancers); **visiting troupes out** unless dancers are known. Concerts that played ballet music but had no dancers are not in. Events with no performances (`no_performance`, `not_captured`) are never in.

`events_with_dancers`: one row per event — `event_id`, `season`, `city`, `date`, `date_verbatim`, `time_of_day`, `theater` (canonical name), `bill` (every item in printed order, `title [printed genre]`, joined by ` + `), `dancer_reason` (`ballet on the bill`, `dancers known in a non-ballet item`, or both), `dancers_basis` (the `includes_dance_basis` of the items that have it), `disciplines`, `genre_families`, `n_works`, `receipts_total_kopecks` (sum on this view, never on the performance view), `annotation`, `is_benefit`, `is_charity`, `printed_page_number`, `theater_id`.

`events_with_dancers_performance`: every `research.performance` row of those events, same columns — including the drama or opera items that share a bill with a ballet, so filter on `discipline` / `includes_dance` to see only the danced items.

Counts at creation: 2,194 events (2,063 with a ballet, 129 with known dancers in a non-ballet item and no ballet, 2 both); 3,053 performances.

## Season review evidence — `research.review_assertion`

One row per **assertion a season review makes**: this performer danced this role,
in this work, on this date. Built by `pipeline/build_review_assertions.py` from
`entities.review_mention`; 3,157 rows over 19 seasons (2,830 with a performer,
2,033 with a work, 718 dated; `link_method` already-linked 2,654, unresolved 327,
spiski-credit-role-season 86, spiski-credit-work 53, spiski-credit-role 37).

Two changes on 2026-10-22 (#159):

- **Instrument solos moved out.** 13 solos (`на арфѣ`—`г-жа Эрдели`) had been
  filed as roles. They now live in `research.review_solo` (below).
- **`г.` performers read.** Until then the pair pattern stopped at the period
  of `г.`, so no assertion had a `г. Фамилія` performer: most men were missing.
  The fix added 1,230 assertions (1,086 rows now carry `г.`/`гг.`), dropped 12
  misreadings, and completed 116 performer surfaces (`Гердтъ` -> `г. Гердтъ`).

**`assertion_id` is stable across rebuilds.** A row that is already in the
table (same block, role, grammar and performer surname) keeps its id. New rows
are numbered after the highest id used so far, so ids 1-1952 are the rows of
before 2026-10-22, with gaps where a row left, and 1953 onward came later.
Worklists cite these ids (`docs/eval/review_assertion_wrong_person_suspects_2026-10-22.csv`).
The per-column counts in the table below are from before these changes.

**Published.** RG, 2026-10-12: include it in the Datasette/HF dataset. It is in
`build_datasette.py`'s `TABLES`, so it exports to `research_dataset.sqlite` with
real foreign keys and Datasette renders the links.

| column | notes |
|---|---|
| `assertion_id` | PK |
| `page_id`, `block_id` | citation back into the **raw** layer, which is NOT published — plain columns, deliberately not FKs |
| `season`, `city`, `printed_folio`, `date_undate` | where and when; `date_undate` is the review's own date, Julian as printed. A date printed with a year before the season keeps that year (`15-го сентября 1844` -> 1844-09-15: a first staging or first cast quoted in a later review; 2026-10-26) |
| `role_surface`, `performer_surface`, `work_surface` | verbatim as printed, pre-reform orthography, inflected as the sentence has them |
| `performer_person_id` → `research.person` | **nullable**: 302 of 1,952 are unresolved |
| `performer_candidates_n`, `performer_candidate_ids` | the ambiguity itself, kept rather than hidden; ids are `|`-delimited, so this is not an FK |
| `work_id` → `research.work` | **nullable**: 737 unresolved |
| `link_method` | how the performer was resolved — `already-linked` 1,531, `unresolved` 302, `spiski-credit-role-season` 67, `spiski-credit-work` 30, `spiski-credit-role` 22 |
| `grammar` | the construction the mention was read out of (e.g. `role-performer`) |
| `work_source` | where the work came from (e.g. `block`) |
| `recall_scope`, `recalled_date`, `recalled_city`, `recalled_theatre`, `recalled_event_id` → `research.event` | set when the statement belongs to an **earlier cast the review recalls** (added 2026-12-23, RG): a block listed in `docs/eval/review_historical_passages.csv` (scope `whole`: every row; scope `part`: rows dated before the review's season), or a row given its own date there by `recall_date` in `docs/eval/review_assertion_overrides.csv` (a succession of casts is split by date, RG "Split it by date"). `recalled_date` is a day, month, year or range `a..b`; `date_undate` is filled only from a full day. `recall_scope` comes from `pipeline/coverage.py`, the same rule as `review_credit`: `before coverage` (before the 1890-91 season, wherever it was staged), `covered season` (1890-91 to 1912-13 at an Imperial theatre: such rows are linked, and flagged by this column), `other theatre`, `undated`. NULL = the review's own season. The same five columns are on `review_dance` and `review_solo` |

**Bracketed later casts (added 2026-12-23, RG "Add all 12").** The 1902-03 SP «Спящая красавица» list prints later casts in brackets after the 1890 premiere cast («Бріанца (г-жа Дель Эра (1892 г.) г-жа Кшесинская 2-я (съ 17-го января 1893 года)»). The reader makes no statement from a bracket; the 12 are added from `docs/eval/review_assertion_additions.csv` (`grammar` = `bracketed later cast`), dated and linked where the dancers' lists credit that dancer with that part (RG "Yes, date and link": 11, dated by the list's season, or by the printed date where there is one, all `covered season`); Преображенская as Бѣлая кошка, in none of her scanned lists, stays `undated` and unlinked. The list's three blocks take «Спящая красавица» as their work through a `set_work` row in `review_assertion_overrides.csv` (RG "Yes, set the work"; the reader had taken «Король» for the work), so a dated statement can reach its Repertoire event. The same file adds the 14 premiere-cast parts the reader also missed (`grammar` = `premiere cast, hand-added`, RG 2026-12-24 "Yes, add all 14"): dated 3 January 1890, `before coverage`, unlinked under the old-cast rule; a blank `grammar` means `bracketed later cast`.

**The nulls are the point, not a defect.** An unresolved mention is still evidence
that the review names someone in a role; dropping those rows would silently narrow
the record. Verified before declaring the FKs: **zero dangling references** to
`person` or `work`.

**Craft credits are not cast (2026-10-26).** A dash pair whose name side carries a craft word (`Аксессуары — работы художника-скульптора П. П. Каменскаго`, `женскіе — костюмершей Офицеровой`) is skipped here (`CRAFT_SIDE`); those statements live in `research.review_credit`. 20 rows left on 2026-10-26 (3,159 -> 3,139).

**Do not join this to `research.performance` as if it were the same fact.** A
review asserts a casting; the Repertoire records a performance. They agree often
and disagree sometimes, and the disagreement is research material.

## Instrument solos named in the reviews — `research.review_solo` (added 2026-10-22)

One row per **player of an instrument solo** a ballet review names: `Исполняли
соло: на скрипкѣ — г. Крейнъ; на віолончели — г. Аспергеръ; на арфѣ — г. Омъ`.
RG, 2026-10-22: "keep the instrument solos as their own kind of statement."
Built by `pipeline/build_review_assertions.py` (the `SOLO` reader) in the same
run as `review_assertion`. 96 rows, 1893-94 to 1906-07 (SP 53 in 6 seasons,
Moscow 43 in 7); violin 24, harp 20, cello 16, flute 9 (+1 piccolo), clarinet 6,
cornet 8, oboe 3, celesta 4, horn 2, viola 1, mandolin 1, piano 1. Published like
`review_assertion` (`build_datasette.py` `TABLES`). Pairs the cast reader
happens to read as roles (`Соло на челесто`, `; віолончели—`, `cornet-à-piston`)
are kept out of `review_assertion`, and every one of them is also read here.

| column | notes |
|---|---|
| `solo_id` | PK |
| `page_id`, `block_id`, `season`, `city`, `printed_folio`, `date_undate` | as in `review_assertion` |
| `instrument_surface` | verbatim, with `на` where printed (`на флейтахъ (piccolo)`; `кларнетѣ` where a list leaves `на` out) |
| `performer_surface` | the name as matched (`Крейнъ`), or the printed text where no name was matched (`г. Омъ`) |
| `printed_text` | the whole clause, e.g. `на корнетѣ-à-пистонѣ — гг. Гордонъ и Беме`; two players there give two rows |
| `performer_person_id` → `research.person` | **nullable**: 65 of 96 resolved (24 people), from the review-name matcher only; the spiski give musicians no solo credits to resolve against |
| `performer_candidates_n`, `performer_candidate_ids`, `link_method` | as in `review_assertion` (`already-linked` / `unresolved`) |
| `work_surface`, `work_id` → `research.work`, `work_source` | the governing work, by the same rule as `review_assertion`, so the same caution applies: some resolve to a scene title such as «Апоѳеозъ» (#159) |

Only the dash form is read. A solo told in prose («соло на скрипкѣ исполнялъ …»)
is not captured. Checked by Claude against the review text, 2026-10-22; RG has
not read these rows.

## Start of service as printed — `research.person_appearance.printed_start_*` (added 2026-10-30)

RG 2026-10-30: "We need a tenure start date in the research layer." Each appearance carries the start date its own entry prints,
**as printed, slips included** (e.g. the neighbour-copied dates in `docs/eval/person_audit_2026-10-19/neighbour_date_scan_results.csv`).
The chosen start date for a whole run of seasons is `research.person_tenure` (below).

| column | meaning |
|---|---|
| `printed_start_date` | DATE: the earliest start among the entry's printed service periods (`raw.person_entry_service.start_date_undate`); null when none is printed or it does not parse (3 rows: a split «"съ 1 іюня / 1908 г."» and two «съ 0 ...» day-zero readings, 1910-11) |
| `printed_start_text` | that period's `start_date_text`, verbatim |
| `printed_service_periods` | how many service periods the entry prints (>1 for a broken service «съ ... по ... и съ ...»: 301 rows) |

Coverage 2026-10-30: 23,151 of 23,980 appearances.

## Chosen start of service per run — `research.person_tenure` (added 2026-10-30)

One row per **run**: one person in one list (`entity_type`) in one city, across every season they appear. RG 2026-10-30.
The start date is chosen from `research.person_appearance.printed_start_date`, in this order:

1. **RG's rulings** (`pipeline/research_corrections/person_tenure_start_rulings.csv`). A blank ruled date leaves the run
   unresolved on purpose (Логиновъ SP: RG not confident enough to adopt 1904 for the printed «1894»).
2. **Confirmed print slips left out** (`pipeline/research_corrections/person_start_date_slips.csv`: the yearbook printed the
   neighbouring entry's date; scan-read, `docs/eval/person_audit_2026-10-19/neighbour_date_scan_results.csv`).
3. **The year first, then the day** within that year, each by the same rule: the value printed in more **stretches** wins (a
   stretch = an unbroken sequence of seasons printing the same value; compilers often copied the previous year's list, so a
   stretch is closer to one act of evidence than each season is); equal stretches -> more seasons wins; equal on both -> unresolved.
   A season with several entries in the run (two posts) counts its earliest date.

The build fails if a slip or ruling names a run or date that is not printed.

| column | meaning |
|---|---|
| `person_id`, `list`, `city` | the run |
| `first_season`, `last_season`, `seasons_dated` | seasons listed; seasons counted (slips left out) |
| `tenure_start_date`, `tenure_start_year` | the chosen start; null when unresolved or none printed |
| `start_precision` | `day`; `year (day varies)` when the year is settled but the printed day differs (the date given is the day-level choice, or the earliest that year) |
| `basis` | `consistent`; `consistent year, day varies`; `stretches decide`; `stretches tie; seasons decide` (the date changed once: a correction and a carried-forward slip look alike -- lower confidence); `stretches overturn majority (review)` (the stretch winner is not the date printed in most seasons); `unresolved`; `ruled by RG`; `unresolved (RG)`; `no date printed` |
| `earliest_printed`, `latest_printed` | the range of every printed start in the run, slips included |
| `printed_dates` | every printed date with its seasons, `date: season, season; date: ...` |
| `slips_left_out` | the slip dates and seasons not counted |
| `broken_service_printed`, `later_period_start` | an entry prints more than one service period («съ ... по ... и съ ...»); the latest period's start |
| `several_entries_in_a_season` | the person has two entries in one season of the run (two posts, e.g. ballet and drama courses) |
| `ruling` | RG's reading, when a ruling applies |
| `date_changes` | the seasons in which the counted date changes from the previous listing; `*` marks an inferred refresh season of that list |
| `change_in_refresh_year` | a change falls in an inferred refresh season (`pipeline/research_corrections/list_refresh_seasons.csv`): the newer date may be a correction from the files. A flag only (RG 2026-10-30); the refresh seasons are a hypothesis from the data, `docs/research_questions.md` #7 |

Counts 2026-10-30 (3,056 runs, 2,545 people): consistent 2,578; consistent year, day varies 125; stretches tie, seasons decide 154;
stretches decide 39; stretches overturn majority (review) 5; unresolved 11; ruled 1; unresolved (RG) 1; no date printed 142.
Exported to Datasette (`build_datasette.py`) since 2026-10-30; dates as `YYYY-MM-DD` text, booleans as 0/1.

## Printed leavings contradicted by later lists — `research.person_tenure_note` (added 2026-10-19)

One row per person whose printed «Оставилъ/Оставила службу ...» is contradicted by the later lists (RG, 2026-10-19, M9 scan
checks, `docs/eval/person_audit_2026-10-19/`). The research layer reads their service as continuing to the last listing
(`research.person.last_attested_season` already does) and keeps the printed statement here. Raw keeps the note and its parsed
end date untouched. Source: `pipeline/research_corrections/person_tenure_discrepancies.csv`; the build fails unless the person
exists, prints that leaving date in that list, and is listed in every season `service_periods` names.

| column | meaning |
|---|---|
| `person_id` | FK to `research.person` |
| `list`, `city` | the list (entity_type) and city the leaving is printed in |
| `printed_leaving`, `printed_leaving_date`, `printed_in_seasons` | the note as printed, its date, the volume(s) printing it ; blank when the break has no printed leaving (Тихоміровъ, absent one season) |
| `research_reading` | `continuing service`, or `two periods (possibly continuous)` (Егорова 1-я) |
| `service_periods` | the research reading in seasons; `;` separates periods |
| `discrepancy` | what the print says vs what the lists show, with the same-date colleagues who really left |
| `corroboration_found`, `corroboration_wanted` | evidence from the season reviews so far; what would settle it (reviews, RGIA дела) |
| `decided` | who decided and when |

Exported to Datasette (`build_datasette.py`) since 2026-10-30.

## Service periods, ends and partial dates — `research.service_period` (added 2026-11-02)

One row per printed service period of every `research.person_appearance` (person field audit,
`docs/eval/person_field_audit_2026-11-01/`, RG's rulings A1-A8 in its `DECISIONS.md`). Built in the research layer
only; `raw.person_entry_service` stays as printed.

| column | meaning |
|---|---|
| `appearance_id`, `person_id`, `season`, `list`, `city`, `period_order` | the listing and which printed period («съ X по Y и съ Z» prints several) |
| `start_text` / `end_text` | the date as printed (raw) |
| `start_date` / `end_date` | the date, only when the print gives the day |
| `start_year`, `start_month`, `end_year`, `end_month` | as far as the print goes |
| `start_precision` / `end_precision` | `day`, `month` («въ декабрѣ 1905 г.»), `season` («† зимою 1904 г.», year kept), `year` («† 1902 г.»; «съ 1888—1898 г.» takes the first) — ruling A3 |
| `end_type` | `left service`, `died`, `other` (moved to another post, troupe or theatre; a hired post becoming staff service), or blank: a break inside a tenure is typed only where some volume prints the reason with that date (A1); arrivals in the listed post and temporary assignments are never ends (A2) |
| `date_correction` | set when the research date differs from the printed one: a date printed in both calendars («1/14 марта 1903 г.») uses the first, Old Style, half (A4); a date the print got wrong is corrected from `pipeline/research_corrections/service_period_date_corrections.csv`, with its evidence (A6) |

Misspelled month words in the print («вктября», «севтября», «декября», «юня») are read as the month they plainly mean.

## Temporary assignments — `research.person_assignment` (added 2026-11-02)

A secondment or attachment printed in an entry («Прикомандированъ къ режиссерскому управленію», «командирована къ
московскимъ театрамъ», «Откомандирована въ С.-Петербургъ съ 1 сентября 1908 г. по 1 мая 1909 г.»). RG's ruling A2b:
it never ends or splits the tenure, so it is kept here beside the unbroken service. Columns: the listing
(`appearance_id`, `person_id`, `season`, `list`, `city`), `kind` (`attached` = прикомандированъ, `seconded` =
(от)командированъ), `destination` as printed, `start_text`/`start_date`/`start_precision`, `end_text`/`end_date`/
`end_precision`, `printed_line` verbatim. Built from the printed text each time the research layer is built.

A costumer's or wig maker's printed area of work («Женскіе костюмы балетной труппы», «Парики для всѣхъ труппъ») is in
`research.person_appearance.title` for ProductionTeam (issue #132; ruling A7, 2026-11-02, also fills the 2 rows raw had
in `subject_taught`). `subject_taught` is now only for the Theatre School staff.

## Printed performance tallies — `research.person_performance_tally` (added 2026-11-03)

RG 2026-11-03 (research-layer review, `docs/research_layer_review_2026-11-03.md`): the tally line printed under a dancer's
entry («Въ 7 балетахъ—9. Всего—9 разъ. Въ томъ числѣ: Лебединое озеро (Одетта—1); ...») is carried into the research
layer, one row per printed item. Until then it stopped at `analysis.person_entry_credit`. The verbatim line itself is
`research.person_appearance.credit_summary_text` (added the same day).

| column | meaning |
|---|---|
| `tally_id` | `analysis.person_entry_credit.credit_id` |
| `appearance_id`, `person_id`, `season`, `list`, `city` | the listing the line is printed in |
| `tally_order` | position of the item in the printed line |
| `tally_kind` | `category` («Въ 7 балетахъ—9»: one art form), `total` («Всего—9 разъ»), `role` (a named work and part, «Лебединое озеро (Одетта—1)») |
| `label` | as printed: the category word (`балетахъ`, `операхъ`, `дивертиссементѣ` and its many spellings) or the work title. Not normalised; the work is in `work_id` |
| `role_name` | the part, as printed (`role` rows only) |
| `production_count` | `category` rows: the number of productions («Въ **7** балетахъ»), when printed |
| `times_text`, `times` | the count, as `category_credit_count_clean` has it (the analysis repair of the «N балетахъ—X» swap), and as a number; half credits (0.5) exist. Null on 11 items where no count was parsed |
| `count_shared_with` | a part printed with a blank count before a second part of the same work takes that part's count; this names the part, so a sum skips the row |
| `work_id` | `role` rows: the work the printed title stands for (role matching stage 1, added 2026-12-22). 12,374 of 12,377 role rows; the 3 without are «дивертиссементъ» items that name no part |
| `role_id` | `role` rows: the part, `research.role` (stage 4, added 2026-12-22). Same coverage as `work_id` |

A two-city entry («Кромѣ того, въ С.-Петербургѣ: ...», 10 entries) repeats its categories; `city` is the listing's
city, not the block's. Exported to Datasette (`build_datasette.py`).

## Parts — `research.role` (added 2026-12-22, role matching stage 4)

RG 2026-12-22 ("Build stage 4 now"; plan: `docs/role_matching_plan.md`). One row per part of a work as the dancers' lists
print it, so a part can be followed across seasons as different dancers take it: `person_performance_tally.role_id`.
Built by `pipeline/build_roles.py` (into `entities.role`, `role_link`, `role_credit`, `role_candidate`), which must run
before `build_research_model.py`:
- **The work** is stage 1's: the printed title's work, with RG's rulings for misprinted and shared titles in
  `pipeline/entity_curation/list_title_works.csv`.
- **Printings join automatically** only when they differ in ѣ/е, і/и, final ъ, hyphens, stops or spacing.
- **Other printings join only by RG's 'same' rulings** in `pipeline/entity_curation/role_aliases.csv` (spelling
  variants, case, print slips such as «Марта» for «Мирта»).
- **A pair RG has not ruled, ruled 'different' or 'held' stays two parts.** The cautious default: two parts that should
  be one show as two shorter runs; nothing is joined that may be two parts. role_id stays the same when later rulings
  add smaller printings to a part (it is the id of the most-credited printing's group).

| column | meaning |
|---|---|
| `role_id` | the part |
| `work_id` | its work, `research.work` |
| `display_name` | the most common printing; `display_tie` TRUE where two printings tie (alphabetical first) |
| `printed_forms`, `printings` | how many different printings, and each with its count of tally rows («Матильда (21); Батильда (10)») |
| `credits`, `dancers` | tally rows and distinct dancers |
| `first_season`, `last_season`, `cities` | where the lists print it |
| `joined_by_ruling` | TRUE where RG's rulings joined printings the automatic fold kept apart |
| `ruling_uncertain` | TRUE where one of those rulings is marked uncertain (one part: «Масео» / «Матео» / «Массо») |

1,644 parts in 99 works (12,374 tally rows). Reviews are not linked yet (stage 5). Exported to Datasette.

## `research.person_appearance.city` for the staff lists (filled 2026-11-03)

RG 2026-11-03: BalletArtists and Musicians pages carry their city (`SP`/`Moscow`). For Administrators, Graduates, ProductionTeam and
TheaterSchoolStaff the research layer takes it from the printed institution or heading («С.-Петербургская Контора …», «МОСКВА»,
«Императорское Московское Театральное Училище»). Staff printed under «Дирекція Императорскихъ театровъ» with no city (the Director
and the officials attached to him or to the Directorate; 132 rows, 25 people) served both cities: `city = 'both'`. raw keeps the page's
city (NULL for these lists). Consequence: `research.person_tenure` runs are per person × list × city for these lists too, so a move
between cities (Коровинъ SP 1901 -> Moscow 1903; Горскій's school posts) or a concurrent post in both shows as separate runs.

## The name as printed — `research.person_appearance.printed_family_name`, `printed_first_name`, `printed_patronymic` (added 2026-11-04)

RG 2026-11-04 ("Yes, add it"): `research.person` keeps one canonical name per person; these three columns give the name as THIS
season's list prints it, so a reader can see the yearbook's own form without going back to raw or the scan. They differ from the
canonical name on 4,057 of 23,980 appearances: 2,873 only in the ordinal (the ordinal moves as sisters and brothers join and leave:
«Кшесинская» / «Кшесинская 2-я»), 647 in the surname's spelling («Борхардъ» for Борхардтъ, «Матягина» for Матятина), 537 only in the
first name («Генрихъ» for Энрико Чекетти). Taken from `analysis.person_entry.*_clean`, which is raw verbatim except 5 scan-checked transcription
slips (`Мендесь` → `Мендесъ`, `Джулъетта` → `Джульетта`). Empty parts are NULL.

## Where each staff-list entry is printed — `research.person_appearance.source_file`, `scan_page`, `printed_folio` (added 2026-11-03)

RG 2026-11-03: every person appearance carries the scan PDF (`source_file`), the page within it (`scan_page`, 1-based) and the
printed page number (`printed_folio`), so an entry can be cited as volume + page. Source: `docs/folios/staff_list_folios.csv`
(966 pages, 167 PDFs; `basis` per page). Read by Qwen (qwen3-vl-plus, the page head and foot only; `docs/folios/read_folios_qwen.py`;
26 of 26 folios Claude had read agreed), then checked: within each PDF the folios must strictly increase. 16 pages where Qwen took a
printer's signature mark («6», «8», «9*») were read on the scan by Claude; 6 last pages print no number and take it from the sequence.
Printed pages are skipped only in the Theatre School reports (Graduates), which were scanned selectively. The build stops if a
staff-list page has no row. The printed list numbers are not carried (RG: not needed once volume and folio are there).

## Role tallies that exceed the ballet count — `research.person_appearance.role_tally_exceeds_ballets` (added 2026-12-22)

RG 2026-12-22 ("Flag in research"). TRUE on a dancer's entry whose «Въ томъ числѣ» role list cannot fit inside the
same entry's printed ballet count: the roles need more performances than «въ N балетахъ—X» gives, or more ballets are
listed than N. Counting is generous: per work only the largest role count (two parts of one ballet are often danced in
the same performance), opera works («оп. ...») left out, counts as repaired in `analysis.person_entry_credit`. Both
sides are stored as printed and were read twice, so this is the Yearbook's own inconsistency and nothing is corrected.
FALSE where the entry has a role list and a ballet count that fit; NULL where it lacks either. 46 TRUE (1909-10 has 11; 48 before the 2026-12-22 role repair removed two false ones);
list with the numbers: `docs/eval/role_matching/role_tally_vs_ballet_count_2026-12-22.csv`. Example read on the scan:
Гончаровъ 1-й, 1909-10 SP no. 17, «Съ 6 балетахъ—15», 8 ballets listed with roles adding to 28. Anyone summing
`person_performance_tally` role counts for a flagged entry will get more than the printed ballet performances.

## Deaths — `research.person_death` (added 2026-11-03)

RG 2026-11-03 (person field audit C4, "Yes, add them"): every printed death of a research person, one row per source, so that a
death the Yearbook prints only in its obituaries is not lost (e.g. Бочкина † 11 Feb 1896, Юмашевъ † 5 Oct 1908: no «†» on the roster).
Sources that disagree are both kept (Соловьевъ: roster 4 Oct, obituary 9 Oct 1890).

| column | meaning |
|---|---|
| `person_id` | the person (catalogue links follow merges) |
| `source` | `roster` (the «†» line, `research.service_period` end_type `died`; first printing of each date only), `obituary` (the Yearbook's obituary section) or `death notice` (Season Reviews), both from the jubilee/obituary catalogue `docs/jubilees_obituaries/` |
| `season`, `printed_page` | the volume, and the page (catalogue rows) |
| `source_ref` | `appearance_id` (roster) or the catalogue `entry_id` |
| `printed_text` | roster: the printed date; catalogue rows: the death as the catalogue transcribes it, or its whole dates field when no date is printed (3 rows) |
| `death_date`, `death_year`, `death_precision` | parsed; «night of 5/6 Jan» takes the first date |

## Set designs — `research.set_design` (added 2026-11-03)

RG 2026-11-03 (research-layer review, item C): new sets credited to a named decorator, one row per set. Source so far: the
1892-93 staff list, which prints under each decorator «перечень новыхъ декорацій, написанныхъ имъ къ сезону 1892—1893 гг.»
(SP p.100, Moscow p.103; 61 sets, 11 decorators). Transcribed from the scans into `docs/season_sets/1892-93_new_sets.csv`; the
verbatim line is `person_appearance.credit_summary_text`. The build checks each set name against that line and each
decorator's rows against his printed «Всего—N декорацій». The 1891-92 and 1893-94 lists print no such lists.

| column | meaning |
|---|---|
| `set_id` | `<entry_id>__setNN` |
| `source` | where the row comes from (`staff list 1892-93`); room for other sources, e.g. the Season Reviews' `scenery` credits in `research.review_credit` |
| `appearance_id`, `person_id`, `season`, `city`, `theater_printed`, `printed_page` | the decorator's listing; theater as printed (Moscow only) |
| `work_printed`, `genre_printed` | as printed («Щелкунчикъ», «бал.»); not linked to `research.work` |
| `sets_for_work_printed` | the printed count for that work («Млада, оп.—**5**») |
| `act_scene_printed`, `set_name_printed` | as printed («2-я к. 1-го д.», «Лѣсъ зимой»); one set may serve several scenes («2-я к. 1-го д., 1-я к. 2-го д. и 4-е д.») |
| `painted_jointly_with` | «вмѣстѣ съ …»: the other painter, as printed (the set appears under both men) |

## `research.work.entry_kind`, `art_form`, `art_form_basis` (added 2026-11-03)

Two questions, two columns (RG, 2026-11-03).

`entry_kind`: is this row a work at all? `work`; `programme item` (a divertissement, concert section or evening, tableau / apotheosis, reading, lecture, cinema, or one of the one-off items in `ONE_OFF_ITEMS`: a section of a bill, not a work for counting); `ceremonial` (the anthem «Гимнъ», RG 2026-10-12). NULL = unknown: the two unidentified items «Слава»! and «Балетоманъ». Count works with `WHERE entry_kind = 'work'`.

`art_form`: the art form of the abstract work, for works only (FRBR/LRM: what belongs to the work goes on the work, what belongs to one night -- company, language, dancers -- stays on `research.performance`). One of `ballet`, `opera`, `operetta`, `drama` (any spoken play, any language), `concert`. NULL on a work = unknown (the three excerpts whose parent is never printed); on a programme item or the anthem it does not apply, and `entry_kind` says so. Blank means "not known", as with `includes_dance`. No new inference: it comes from the rule that already decides work identity (`build_entities._work_art_form` on the work's genre, with `pipeline/entity_curation/work_artform_overrides.csv`), the ballet productions lists, and the anthem rule. `canonical_genre` stays the printed genre.

`art_form_basis` says which rule decided it: `printed genre «…» (work-identity rule)`, `research genre rule «…» (…)`, `work_artform_overrides.csv (…)`, `ballet productions list: …`, `anthem: …`, `parent work «…» […]`, `printed genre «…»: pantomime is drama` (pantomime / mimodrame / Spiel ohne Wort, all acted by drama troupes; RG 2026-11-03), `printed genre «…»: comedy-ballet is drama` (staged by the Russian drama troupe; the dancing is on `performance.includes_dance`; RG 2026-11-03), `printed genre «…»: a titled divertissement is ballet` (диверт. / дивертисментъ, danced by the ballet company; RG 2026-11-03), `kind given by the Season Reviews: …` (a review-only work: ballet -> ballet, opera -> opera, music -> concert, from `entities.review_work.work_kind`; RG 2026-11-03), `not printed: …` (an excerpt whose parent work the yearbook never prints: blank, with the likely parent named as a lead from outside the yearbook, not linked; RG 2026-11-03); where the art form is printed but the work's identity is not, the value stands and the basis adds the lead (`; probably …`), e.g. «Женитьба (1-е дѣйствіе)» [оп.]: opera, probably Mussorgsky's, not linked, `no genre printed; art form of the troupe that performed it (…)` (a titled work printed nowhere with a genre, all of whose performances were given by troupes of one art form; RG 2026-11-03: "Follow the troupe". Not applied to programme items or to works with no troupe recorded. The discipline check agrees with these by construction), `a named musical work printed as a programme item` (concert: «Реквіемъ», «Кантата.», «Цыганскія пѣсни» …), `programme item: a concert section or evening, not a work` (NULL: «Концертное отдѣленіе», «Симфоническій концертъ», the numbered Колоннъ and Зилоти concerts …; the two lists are `CONCERT_WORK_TITLES` / `CONCERT_SECTION_TITLES` in build_research_model.py; RG 2026-11-03), `programme item: an apotheosis or tableau vivant, not a work` (NULL: «Апоѳеозъ», «Живая картина», «Живыя картины»; RG 2026-11-03 — «ceremonial» stays the anthem only), `programme item: <kind>, not a work` (NULL: readings incl. «Сцена г. Горбунова» / «Сцена г. Вейнберга», lectures, cinema — every performance of that kind; RG 2026-11-03), `programme item: a divertissement, …, not a work` (NULL: a plain «Дивертиссементъ» and its spellings, on any bill — including the ballet-bill «Дивертиссементъ» [бал.] / «Балетный дивертиссементъ» rows the 2026-10-12 rule splits off, whose performances keep discipline ballet — which describe a group of short selections from various works, RG 2026-11-03; dancing in one, when a source shows it, is marked on that performance through `works_with_dancers.csv` → `includes_dance`), `unidentified: no genre and no troupe printed …` («Слава»!, «Балетоманъ»; RG 2026-11-03), or `pending RG: …` (no printed genre; none left as of 2026-11-03). One-off programme items and the two unidentified ones are listed in `ONE_OFF_ITEMS` (build_research_model.py). A titled divertissement may be a scene from a parent ballet or opera that the print does not name; the basis says so.

An excerpt (`excerpt_of_work_id` set) takes its parent's art form (RG, 2026-11-03): the value is decided once, on the parent, and copied onto the excerpt so that filtering on `art_form` never misses excerpts. The build stops if an excerpt's art form ever differs from its parent's; that means the excerpt link is wrong (as «Женитьба (1-е дѣйствіе)», Mussorgsky's opera, once linked to Gogol's comedy).

The build checks every `research.performance.discipline` against its work's `art_form` and prints the disagreements without changing anything (Italian/German opera count as opera; Russian/French/German/Italian/Japanese drama as drama; an operetta agrees with a drama or opera troupe, since the Directorate had no operetta company). These are candidate misattributions or works that need splitting.

## `research.work.title_note` (added 2026-10-26)

Why a work's title in the research layer differs from what the Repertoire printed. RG: "I want researchers to understand any decisions I made." Filled from `build_research_model.RESEARCH_TITLE_CORRECTIONS` (confirmed print slips corrected in the research layer only; raw and `research.performance.verbatim_title` keep the printed form):

- on the corrected work itself: `printed «X», shown as «Y»: <reason>` (e.g. «Ѳемида и Пелей» -> «Ѳетида и Пелей»);
- when the misprinted row was merged into an existing work: `printed «X» (merged here): <reason>` on the surviving work (e.g. «Шоиеніана» on Шопеніана).

NULL for every other work. Published in `research_dataset.sqlite` (`work.title_note`). Spelling merges recorded as aliases (`pipeline/entity_curation/work_title_aliases.csv`) are not yet surfaced here; see known_issues.md #159.

## Works known only from the Season Reviews — `research.work.work_source`, `source_note`, `entities.review_work` (added 2026-10-26)

`research.work.work_source`: `repertoire` for every work the Repertoire prints; `review` for a ballet, opera or concert work that only the Season Reviews name (RG, 2026-10-26) — Фокинъ's «Papillons», «Исламей», «Les préludes», «Шехерезада» (after the Repertoire's last season), Perrot's ballet «Фаустъ», Milon's «Свадьба Гамаша», «Приключенія Пелея», «Трильби», «Роксана», Tchaikovsky's «Коронаціонная кантата», Schumann's «Карнавалъ» (the piano cycle), Rossini's «Моисей» … Review works have `appearance_count` 0 and no performances, so filter `work_source = 'repertoire'` when counting the repertoire. `source_note`: where the review names the work (season, city, folio, quoted words). A review work that no review credit, dance, solo or cast statement points at starts its `source_note` with `mention only (…)` (RG, 2026-11-03: "Keep, mark as mentions"); the mark is read from the review tables already in the database, so after review links change, rebuild the research layer once the review scripts have run. `genre_source` is `review` and `genre_note` gives the kind (ballet / opera / music).

Literary and artistic sources a review names («Quo vadis?», Andersen's «Свинопасъ», Léopold Robert's paintings) are NOT works here (RG: "leave the literary and artistic sources alone").

Built by `pipeline/build_review_works.py` from the approved list `docs/eval/review_work_approved.csv` into `entities.review_work`; `build_research_model.py` adds them to `research.work`. Run order: `build_review_works.py` before `build_research_model.py`. Their review mentions link only through explicit rows in `docs/eval/review_work_mention_links.csv` (the matcher never matches them by title: a ballet «Фаустъ» must not capture Gounod's opera). A review-only work that is not a ballet never becomes the governing work of a cast statement (`build_review_assertions.py`).

## Creator and craft credits named in the reviews — `research.review_credit` (added 2026-10-26)

One row per **person credited in one role** by a ballet Season Review: `соч. Ж. Перро`, `музыка Ц. Пуни`, `поставленъ балетмейстеромъ … А. А. Горскимъ`, `Сюжетъ заимствованъ изъ сказки Э. Гофмана`, `Праздникъ огня, декорація А. Кваппа`, `Машины—К. Ѳ. Вальца`, `женскіе— Е. Офицеровой`, `обувь г-жи Левштедтъ`, `парики—г. Педдеръ`. RG, 2026-10-26: one table for music, authorship, libretto, source, staging and design, at the level of the scene where the print names one; "I want to give craftspeople and artisans the same attention as creators like set designers, choreographers, and costume designers." Built by `pipeline/build_review_credits.py` (rules, no model) from `raw.review_block` and `entities.review_mention`; run after `build_review_assertions.py`. Exported by `build_datasette.py` like `review_assertion`.

| column | notes |
|---|---|
| `credit_id` | PK, renumbered on every build (not yet stable like `assertion_id`) |
| `page_id`, `block_id`, `block_type`, `char_start` | citation into the raw layer: the name's offset in the reflowed block text; `block_type` `figure` = a plate caption |
| `season`, `city`, `printed_folio`, `date_undate` | as in `review_assertion`; the date is the nearest one printed before the credit in the block |
| `work_surface`, `work_id` → `research.work`, `work_source` | the governing work and how it was found: `cue` (inside the cue, `балета «Шехерезада» Бакста`), `after-names`, `clause`, `clause-after`, `block`, `caption-after` (a caption names its work after the credit), `page`, `page-earlier`, `previous-page`, `several works` (a credit for "the new ballets": no work) |
| `part_surface` | the scene or dance number printed with the credit: `«Облака» (2-я картина 1-го дѣйствія)`, `Праздникъ огня`, `panaderos` |
| `role_category` | `author` (соч., сочиненіе), `music`, `instrumentation`, `libretto` (либретто, программа), `source` (literary source), `staging`, `staging-revival` (вновь поставленъ, возобновленъ), `choreography` (танцы поставлены), `ballet_by` (the print's `балетъ X` / `бал. X`, kept as printed for every such credit — RG 2026-10-26: "a ballet was 'by' many people, and sometimes the same production could be described as 'by' different people in different contexts … Tchaikovsky's Swan Lake, or Petipa's Swan Lake"; the productions lists, not this table, tell what X did); design and crafts: `scenery`, `costume_design` (по рисункамъ), `costumes` (unspecified), `costume_making` (костюмерша, `женскіе — …`, `изготовлены мастерами`), `machinery`, `props` (аксессуарныя, бутафорскія вещи), `headwear`, `wigs`, `footwear`, `lighting` |
| `role_text`, `printed_phrase` | the cue as printed and the whole credit phrase, verbatim |
| `name_surface`, `initials` | the name as printed (`Шнейггеффера`, `Гершелемъ`, `СеньЛеона`), initials as bare letters |
| `person_id` → `research.person` | **nullable**: a name with no person row (Массенэ, Шангинъ, Анисфельдъ, Левштедтъ) is kept as printed |
| `person_candidates_n`, `person_candidate_ids` | the ambiguity kept, as in `review_assertion` |
| `link_method` | `list-credit` (the productions lists credit that surname on this work), `list-credit-spelling` (same, a near-spelling: `Нюйтера`, `Дрио`), `list-credit-other-work` (the lists credit the candidate in this role elsewhere), `department` / `department-other-city` (the one candidate on the staff of the craft's department, `research.person_appearance.heading_path`; other-city = Petersburg painters on a Moscow production), `first-name` (`Маріусомъ Петипа`), `mention-link` (the review matcher's own link), `initials`, `unresolved`, `printed-only`, `anonymous` |
| `mention_id` | the `entities.review_mention` row the name came from, if any |
| `is_anonymous` | `⁂`, `***`, `Г* *` |
| `context_flag` | `historical?` (the sentence names a year before the season: an 1855 cast, an 1835 first staging), `foreign?` (abroad, Дягилевъ) — hints for whoever builds the production worksheets, never filters; cleared once the credit is read on the scan |
| `recall_scope` | set when the credit belongs to an **earlier staging** the review recalls, read on the scan (RG 2026-12-22): `before coverage` (before the 1890-91 season), `covered season` (an Imperial theatre, 1890-91 to 1912-13), `other theatre` (abroad, a private stage, the provinces), `undated` (date not yet found). One rule for every source, `pipeline/coverage.py`. Authorship (who wrote or composed the work) is never a recall. Such credits carry no `date_undate` and do not count toward a person's attested seasons |
| `recalled_date`, `recalled_city`, `recalled_theatre`, `recalled_event_id` → `research.event` | what the credit recalls, as printed (yyyy, or yyyy-mm-dd); the event id when the Repertoire has the recalled performance. Curated in `docs/eval/review_credit_recalls.csv` |
| `curator_note` | RG's note on a curated credit (added 2026-10-26), e.g. the 1900-01 Moscow «Донъ-Кихотъ» captions «бал. М. Петипа и Л. Иванова» where the body text, lists and Repertoire give Горскій |

Inside a passage that already has a design credit, a painter's title alone is a cue (`Колонный залъ дворца—художника Г. И. Голова`, `исполненныя гг. Головымъ`; added 2026-10-26, +31 rows). Curated corrections: `docs/eval/review_credit_flags.csv` (context flags) and `docs/eval/review_credit_overrides.csv` (drop a row that is not a credit, or set person / work / role / flag / note), keyed by block, name as printed and occurrence; both from RG's decisions on the scan-read «балетъ X» worksheet (`docs/eval/review_credit_ballet_by_worksheet_2026-10-26.csv` / `.xlsx`). Not read as credits: the plate's own `Рисунокъ художника X` (the Yearbook's illustrator), conductors, cast lists (`въ женскихъ костюмахъ — г-жи …`, `Костюмъ г. Іогансона въ этой роли`). Only `genre = 'Ballet'` review pages are read; the combined `All` pages (1890-91 SP, 1899-00 Moscow) are not yet.

Measured 2026-10-26 (checked by Claude, RG has not read these): on 198 hand-read credits from 62 passages (known_issues.md #159), 194 found, all 194 with the right person, 192 with the right work (the other 2 correctly have none). Precision on random rows from unread passages: 82% and 85% on the first two draws (each followed by fixes), 59/60 on the last.

## Dance numbers in the ballet reviews — `research.review_dance`, `research.review_dance_performer` (added 2026-10-26)

One row per dance number **each time a review prints it** (RG, 2026-10-26: "occurrences only for now"; which occurrences are the same number across seasons is decided later, with the production worksheets). Built by `build_review_assertions.py`:

- `source = 'cast list'`: a cast-list pair whose "part" is a dance (Pas de deux, Variation, Adagio, Mazurka, Valse, «Танецъ …», «пляска», national dances, Entrée, Solo, Ballabile, «Сцена съ танцами» …; vocabulary `DANCE_ROLE`, exclusions `DANCE_NOT`). These left `research.review_assertion` (3,139 -> 2,658; the remaining assertion_ids unchanged). Every dancer on the name side of the dash is kept, in printed order -- the cast statements had kept only the first. Names after a composer cue («(музыка соч. А. Гербера)») are skipped; a name inside brackets is `is_alternate`. «X или Y» keeps both (alternates, not flagged).
- `source = 'named'`: a dance named without a cast list -- the `dance_number` mentions («Grand pas de crotalès») and the quoted dance names in `docs/eval/review_dance_named.csv` (from the 2026-10-26 worklist), whose `parent_work_id` gives the ballet (`work_source = 'named-dance list'`); otherwise the ballet comes from the nearest-title rule shared with review_assertion (`block`, `page-earlier-block`, …).

`review_dance`: dance_id, page/block, season, city, printed_folio, date_undate, `dance_surface` (as printed), `printed_text` (the number with its dancers), source, work_surface / work_id / work_source, n_performers. `review_dance_performer`: dance_id, position, performer_surface, performer_person_id (nullable), candidates, is_alternate. dance_id is positional (stable only between unchanged rebuilds). Counts at creation: 873 occurrences (481 cast list, 392 named), 555 with a ballet; 2,808 dancers, 2,380 linked.

`review_dance_performer.link_method` (added 2026-10-26, RG; second pass the same day): how the dancer was linked. `mention` = the review mention matcher's own link. Dancers it left tied between several people with the same surname are settled by `resolve_dancer_ties` in `build_review_assertions.py` (candidates from the matcher's own lexicon), in order: `tie: gender/number/initial` -- only one candidate fits the gender (the surname's ending, else the list's honorific), the number printed on or right after the name («Егорова 2-я», or «Егорова 2», whose number the name reader leaves outside the surface; the person must be printed with that number that season, in any list -- a number nobody carried that season leaves the dancer unlinked), and a printed first initial («М. Петипа»); `tie: other one already in this list` -- only one candidate is not already named elsewhere in the same list; `tie: company that season` -- only one of them stands in that city's BalletArtists list that season; `tie: credited in this ballet` -- only one of them (within the company, if any are) is credited in the dance's own ballet that season in the company lists. NULL = still unlinked; the candidates stay listed. Counts after the second pass: 2,529 mention, 175 gender/number/initial, 176 company, 4 credited; 98 unlinked (mostly a bare surname with two or more of that name in the company, and pupils).

### Why a work mention is unlinked — `entities.review_mention.unlinked_reason` (added 2026-10-26)

Internal (entities layer, not exported). RG, 2026-10-26: record why each unlinked work mention is unlinked, so the open count shows only what still needs a decision. Set by `build_reviews_duckdb.py`: from `docs/eval/review_work_unlinked_reasons.csv` (block_id + surface + occurrence, hand-sorted from the 2026-10-26 worklist, with evidence; a row that no longer matches an unlinked work mention stops the build), plus two rules -- `unquoted word (role name or ordinary word)` for the bare-not-ballet refusals (Король, Зигфридъ, Коломбина, Апоѳеозъ …), `divertissement (awaiting RG)` for «Дивертиссементъ». Other values: `dance number` (in research.review_dance instead), `quoted words, not a title` (libretto speech, press phrases, the Yearbook citing itself), `literary or artistic source` (left alone by RG's ruling), `work named, not yet linked`, `misread caption (scan-checked)`. NULL on linked mentions and on any unlinked one not yet sorted. At creation: 637 unlinked work mentions, all sorted (258 / 185 / 177 / 11 / 4 / 1 / 1).

### Composers of numbers — `research.review_dance_composer` (added 2026-10-26)

One row per composer or arranger the review prints for a dance number (RG: composers of numbers). `role` music / arrangement (оркестровано, аранжировано, инструм.); `name_surface` as printed (oblique case: «Понкіелли», «Рубинштейна»); `person_id` only when the person is known as a composer or musician (a music/instrumentation credit in the productions lists, or a Musicians entry) -- otherwise NULL, the printed name kept; `printed_phrase`. Read from the number's own window: a bracket after its name («Танецъ Мерседесъ (муз. г. Симона)—…», which also brought 44 numbers that the cast reader had dropped whole into review_dance), a bracket after its dancers, or the same sentence. The phrase stops at «, соч.» (choreography), an arranger cue, «для», a bracket, dash or «;». A whole ballet's composer is not a number's (one known exception: 1908-09 Moscow «Голубую птицу и принцессу Флорину» <- Чайковскій).

`entities.review_assertion_id_watermark`: the highest `review_assertion.assertion_id` ever issued (3,185 at creation); new statements are numbered above it, so retired ids (the 481 dance rows, Головъ's craft rows 3184-3185) are never reused.

## `research.event.date_correction_note` (added 2026-11-03)

Why `date` differs from the printed `date_undate`, or why the date is doubted: the note from
`analysis.event_entry_date_check` («scan-verified: book prints day as "9" (should be "4"; …)», «the page misprints every
weekday word one day ahead …»), or, for a page whose month and year come from `RESEARCH_PAGE_MONTH_OVERRIDES`, that reason.
Set on every `corrected_manual` and `no_weekday` event (86), NULL otherwise. RG, 2026-11-03, research-layer review.

## The review text — `research.review_page`, `research.review_passage` (added 2026-11-04)

`review_page`: one row per review page (`page_id`, `season`, `city`, `genre` Ballet / Opera / All, `printed_folio`,
`reading_order_uncertain`, `n_passages`). `review_passage`: one row per passage (`block_id`, `page_id`, `block_index`,
`block_type` paragraph / enumerated_list / figure / heading / cast_list / verse / footnote …, `text`, `caption_text` for
figures). Built by `build_reviews_duckdb.py` from `raw.review_page` and `raw.review_block`; the text is the transcription
after `docs/eval/review_text_corrections.csv`. Join any `review_*` row on `block_id` to read the passage it came from, and on
`page_id` for the folio. RG, 2026-11-04, research-layer review ("Yes, add the text").

## `research.review_assertion.event_id`, `event_match_note` (added 2026-11-04)

The Repertoire event a cast statement describes. Set only when the statement has a date and a work, and exactly one
performed `research.event` in that city on that date has that work (or an excerpt of it) on its bill; otherwise NULL.
`event_match_note` says which case applies («linked: the only performed event …», «not linked: the statement carries no
date», «… has no work», «… events that day, none with this work», «… no performed Repertoire event in this city that day»,
«… N events that day with this work»). RG, 2026-11-04, research-layer review ("Yes, link them").

## The names in the review prose — `research.review_mention` (added 2026-11-04)

One row per person, work, theater, role or dance name the matcher found in a review passage (`entities.review_mention`
without its scoring notes): `block_id` -> `review_passage`, `page_id`, `season`, `city`, `mention_type`, `char_start` /
`char_end` (offsets in the passage text after line-break reflow), `surface` as printed, `person_id` / `work_id` /
`theater_id` / `institution` / `role_name` by type, `candidates_n` and `candidate_ids` (the possible people or works when
the name is ambiguous), `link_method`, `link_confidence`, `unlinked_reason`. Built by `build_reviews_duckdb.py`. Matching
folds pre-reform letters and generates declined forms for lookup only; names it cannot place are in
`outputs/reviews/mentions/review_mention_unknown.csv`. RG, 2026-11-04, research-layer review ("Yes, add them").

## Provenance: `research.source_page`, `event.page_id`, `production.work_basis` (added 2026-11-04)

`source_page` (2,810): one row per scanned page any research row comes from — `page_id`, `source_kind` (Repertoire, the six
staff lists, BalletProductions, SeasonReview, SeasonStats), `season`, `city`, `source_file`, `scan_page` (1-based, as
`person_appearance.scan_page`; NULL for the 1890-91 – 1897-98 two-page spreads and the season totals pages),
`printed_page` (the page or folio, or the pages on it, comma-separated), `note`. `event.page_id` joins events to it; other
tables join on the part of their id before `__` (README, "Tracing a value to its source"). `production.work_basis`: how the
entry's work was chosen (the list title is the work's title; the work most of its dates match; or a supplied performance).
`work.title_note` now also records each printed variant a work absorbed through `pipeline/entity_curation/work_title_aliases.csv`
(«printed «Паяда и рыбакъ» on 1 performance(s), read as this work (…basis…)»). RG, 2026-11-04, provenance pass.
