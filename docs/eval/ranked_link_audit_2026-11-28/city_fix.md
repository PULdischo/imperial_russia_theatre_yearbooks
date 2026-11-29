# Fix: city as a contextual default after ranking (APPLIED to production 2026-11-28)

Follows the ranked-link audit (`README.md`, fault 2) and the ordinal fix (`ordinal_fix.md`, applied earlier the same
day). Tested on a copy, then **applied 2026-11-28 (RG: "Yes, apply it")**; see "Applied" at the end. Chain: `outputs/rebuild_city_2026-11-28/` (`chain.sh`, `diff.py`, logs).

**Principle (RG, 2026-11-28):** people tend to stay in their own city, but that is not a truism; the rules should
accommodate both the general pattern and individual exceptions. So city works here as a **default that yields**. It acts
only after the ranker has chosen, only when the record places the pick in the other city, and never against the print's
own evidence or a cue in the text. Individual exceptions the rules still miss are for `review_mention_links.csv`
rulings, which override everything.

## The changes

1. **Where a person's city comes from.** Every list is printed per city (RG: the school, graduate, production and
   administration lists too). The matcher used to read city only from `raw.source_pages`, which has it for
   BalletArtists and Musicians alone, so pupils, graduates, designers and administrators had no city. It now reads
   `research.person_appearance.city`, which derives it from the institution or heading (RG ruling 2026-11-03), with
   «both» counting for either city. Raw is the fallback if the research layer is not built.
2. **One city check on the ranker's pick** (`rank_candidates` wraps the unchanged `_rank_core`). It applies only when
   all of these hold:
   - the pick is shown to be **elsewhere**: on the other city's list this season, or, with no list this season, a city
     record that never includes the review's city;
   - the pick does **not** rest on the print's own evidence (initials, an ordinal, a music credit). That is how guests
     and designers from the other city are named («г. С. Легатъ», «художника А. Я. Головина»);
   - the text near the name (200 characters before, 40 after) carries **no cue to the contrary**: the other city
     («С.-Петербургскихъ» in a Moscow review, «Московскихъ» in a Petersburg one) or a guest appearance (гастроли,
     приглашенный, пріѣзжій). This city's own name is not counter-evidence: «окончившіе курсъ … Московскаго
     Театральнаго Училища» in a Moscow review confirms it.

   Then: one gender-compatible candidate on the review city's list this season takes the link. If there are several,
   the one in that season's company is preferred in a ballet review (the existing ballet-roster rule). Otherwise the
   link becomes a tie.
3. **Initials guard on the old city tie-break** in `_rank_core`: city no longer picks among tied candidates when the
   print gives initials that none of them has («Е. А. и А. А. Бѣловы»). A capitalised honorific read as an initial
   («Г. Тихомировъ», «Г. Н. Легата») is allowed for.

## Designs tried and dropped (each measured on the matcher output)

| Version | Changed | Why dropped |
|---|---|---|
| Flat score (+3 in the city this season, −3 never) | 920 (810 to ties) | 443 of the ties were already right: the +3 broke the exact ties the ballet-roster tie-break settles |
| Check, raw city only, no «elsewhere» rule | 68 | pupils counted as «not here»: «воспитанники … Осиповъ» ×3, «в-къ Дмитріевъ» ×2 sent to orchestra musicians, a pupil «Романовъ» to Рахмановъ 2-й |
| Check with research city, no dancer preference | 62 | Moscow school and production staff became rivals, and the good switches (Никитинъ, Степановъ, Ефимовъ, Петрова) turned into ties |
| … without the initials guard | 62 | «Е. А. и А. А. Бѣловы» linked to Андрей Степановичъ by the old tie-break |

## Result on the copy (final version)

**61 person links change: 37 moved, 19 back to a tie, 5 newly linked.** Every table in every schema was compared with
production; six review tables differ, all accounted for:

| Table | What changes |
|---|---|
| `research.review_mention` / `entities.review_mention` (387 rows) | the 61; the rest candidate-list order only |
| `research.review_assertion` (8 rows) | 2 performers: Moscow 1904-05 «г. Кузнецовъ» (цыганъ) → Владиміръ Николаевичъ; 1913-14 SP «съ г-жей Егоровой» → Любовь Егорова; the rest order only |
| `research.review_dance_performer` (13 rows) | 10 performers follow the mentions |
| `research.review_solo` (2 rows) | Moscow 1903-04, 1905-06 piccolo «Григорьевъ»: no longer the SP dancer Сергѣй Леонидовичъ (tie) |
| `research.review_dance_composer` (3 rows) | order only; no composer changes |

Review credits: no person changes. Alignment: 24,949 links, 0 shift blocks.

**The 37 moves, all read:**

| Moves | Review | From | To |
|---|---|---|---|
| 13 | Moscow 1902-05 | Кузнецовъ, Михаилъ Алексѣевичъ (SP) | Кузнецовъ, Владиміръ Николаевичъ |
| 11 | Moscow 1896-98 | Никитинъ, Михаилъ Осиповичъ (SP) | Никитинъ 1-й, Владиміръ Дмитріевичъ |
| 1 | Moscow 1894-95 | the same | Никитинъ, Сергѣй Герасимовичъ |
| 3 | Moscow 1893-94 | Степановъ, Владиміръ Ивановичъ (SP) | Степановъ 1-й, Александръ Павловичъ |
| 2 | Moscow 1895-96 | Ефимовъ, Константинъ Пантелеевичъ (SP) | Ефимовъ 1-й, Иванъ Михайловичъ |
| 2 | Moscow 1906-07 | Смирнова, Елена Александровна (SP) | Смирнова 4-я, Марія Владиміровна |
| 2 | SP 1901-02, 1905-06 | Хомякова, Александра Петровна (Moscow) | Хомякова, Валентина Васильевна |
| 1 | Moscow 1893-94 | Петрова, Софія Викторовна (SP) | Петрова 1-я, Екатерина Ѳедоровна |
| 1 | Moscow 1901-02 | Полякова, Елена Дмитріевна (SP graduate) | Полякова, Анна Андреевна |
| 1 | SP 1893-94 («… Легатъ и Сергѣевъ (всѣ—съ 1-го іюня …)», entering the SP company) | Сергѣевъ, Павелъ Ефимовичъ (Moscow) | Сергѣевъ, Николай Григорьевичъ (SP graduate) |

**The 5 newly linked** (all through the old city tie-break, which applies more often now that school lists have a city):
- 1913-14 SP «съ г-жей Егоровой» ×3 → Егорова, Любовь Александровна. Right.
- 1897-98 SP «Danse lente — г-жи Гельцеръ» → Гельцеръ, Екатерина Васильевна, who is on the SP list in 1896-98. Right,
  and an example of the exceptions the rule must allow: a Moscow dancer who spent two seasons in Petersburg.
- **1896-97 SP «гг. Л. Ивановъ, Гельцеръ Леоновъ, Татариновъ» → Екатерина Гельцеръ. Doubtful:** it stands in a men's
  list («гг.»), but the list scan broke at «Л.» and there is no comma before «Леоновъ». **For RG to rule on the scan.**

**The 19 new ties** were all linked to a person from the other city where the review's city had several plausible
candidates: Смирнова ×6 (five Moscow 1905-06, one 1893-94), Ефимовъ ×3, Григорьевъ ×3 (Moscow piccolo players),
Иванова ×4 (two «Иванова 5-я», which no Moscow record carries), Николаева, Никитинъ, and one loss:
- **1892-93 Moscow «…С.-Петербургскаго Театральнаго Училища — г. Тихомировъ»** was linked to Василій Тихоміровъ, which
  is right (an SP graduate joining Moscow), but only by luck: the old data had no city for the graduate list, so the
  tie-break saw only his later Moscow seasons. With his 1892-93 SP graduate record visible, the tie-break no longer
  picks him. A ruling in `review_mention_links.csv` would restore it.

Against the audit: L011 «Н. Медвѣдева» (Moscow, linked to an SP musician) does not change, since no Moscow candidate
exists; it needs a person record or a ruling. The other city flags left after the ordinal fix are mostly correct
cross-city links (designers, production staff, named guests), which this leaves alone by design.

Full list with context: `city_fix_diff.csv`.

## To apply (RG's go-ahead needed)

Check production is unchanged since the copy (checksum in `outputs/rebuild_city_2026-11-28/prod_md5_before.txt`), back
up, promote the tested copy and its mention CSVs, rebuild `research_dataset.sqlite`. Two rulings to consider at the same
time: Тихомировъ 1892-93 (restore Василій) and Гельцеръ 1896-97 (scan check).

## Applied (2026-11-28)

Production's checksum matched the one taken before the copy. Backed up to `outputs/backups/review_city_fix_2026-11-28/`
(DB, `research_dataset.sqlite`, `outputs/reviews/mentions/*.csv`); the tested copy and its mention CSVs promoted
(checksums match); alignment 24,949 links, 0 shift blocks. `research_dataset.sqlite` rebuilt: 35 tables, differing from
the previous export in exactly the five review tables above (assertion 8, dance_composer 3, dance_performer 13, mention
387, solo 2 rows). Not republished (Andy). Of the two rulings, **Тихомировъ 1892-93 was made later the same day** (RG: "yes, restore it to Vasily"):
a row in `docs/eval/review_mention_links.csv`, mention 732 → Василій Дмитріевичъ (`scan-verified`); chain
`outputs/rebuild_vasily_2026-11-28/`, one person link changed and nothing else (candidate order aside); backup
`outputs/backups/review_ruling_tikhomirov_2026-11-28/`; sqlite rebuilt. Гельцеръ 1896-97 still waits for a scan check.

## Follow-up: six new links inside ruled old-cast blocks, unlinked (2026-11-28)

The Гельцеръ 1896-97 scan check (printed page 234) showed the block is the quoted cast of the «Млада» première of
2 Dec 1879, already ruled «whole» in `docs/eval/review_historical_passages.csv` (RG 2026-11-03), and «Гельцеръ» there is
a man in the «гг.» list («Гельцеръ Леоновъ,», comma missing in the print), not Екатерина (born 1876). Its 17 other
performers had been unlinked by ruling rows; «Гельцеръ» had none because it was a tie then, and the city fix's
tie-break resolved it.

Checked all 60 ruled blocks against the morning's backup: **6 such new links**, 5 from the ordinal fix and 1 from this
one: Гельцеръ (1896-97 SP p004), Горшенковой (1892-93 SP p003), Кузнецова (1896-97 Moscow p006), Ѳедорова and Петрова
(1900-01 SP p037), Кшесинскій (1902-03 SP p018). **Unlinked** (RG: "Yes, unlink all six"): six rows in
`review_mention_links.csv`, each citing its block's ruling (three from 2026-11-03, three from the 2026-11-28 Group A).
Chain `outputs/rebuild_oldcast6_2026-11-28/`: exactly these 6 changed, no other table; backup
`outputs/backups/review_oldcast6_unlinks_2026-11-28/`; sqlite rebuilt.

**Why it happened and what is still open:** the matcher does not read `review_historical_passages.csv` (only
`build_review_assertions.py` does), so any matcher change can re-link a performer in a ruled block whose mention had no
ruling row. The earlier diffs compared links but not against these rulings. **Guard built 2026-11-28** (RG: "Yes, build it"),
`old_cast_guard()` in `match_review_mentions.py`: in a block ruled «whole» in `review_historical_passages.csv`, a
person link made by the matcher is dropped unless the person is a composer or on no company or graduate list
(designers, machinists, props), a creator cue precedes the name in the same sentence (соч., музыка, декораціи,
балетмейстеръ, поставленъ, режиссеръ …), or the printed initials match («М. М. Петипа»). Rulings apply afterwards and
win. Tests: (1) on current production data the guard flags 152 links, all already covered by ruling rows, and the
output is identical to production (0 links differ), so **nothing in production needs rebuilding**; (2) with the ruling
file emptied, the guard alone leaves all six of today's mentions unlinked.
