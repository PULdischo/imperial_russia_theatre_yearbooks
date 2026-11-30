# Misread names that never became mentions, and the ъ/ь name spellings (2026-11-30; text corrections and variants APPLIED)

Item 2 of the review-layer accuracy plan. Nothing in production or the pipeline has changed; this folder holds the
search, the scan readings and the decisions they call for.

## How the candidates were found

`find_candidates.py`: unknown capitalised names within one or two letters of a name form the matcher knows. Two
sources:
- the matcher's own unknown names (after an honorific or initials, `review_mention_unknown.csv`);
- capitalised words inside a name list that did not become a mention. This second source was needed because the
  matcher's unknown list misses names after a bare-digit ordinal: «…Эрлеръ 2, Сирышинская», «…Ивановъ 2, Прѣсникова».

The result was 171 forms. The 25 at distance 0 are real people outside the rosters (a wife or daughter where only the
man is listed: «Ефремова», «Шульгина»), not misreads, and were set aside. `occurrences.py` lists the 565 occurrences of
the other 146 forms and tests whether a near-match person stood on that city's list that season with a compatible
gender: 226 occurrences, 83 forms. Those were triaged by hand into:
- ordinary words («танцы», «Вальсъ», «летать»);
- composers («Глинки», «Сѣрова»);
- historical or outside people (Андреянова, Санковская, Гранцова, Карпакова, Coralli, the photographer Шрадеръ, the
  dramatist Родиславскій);
- RG's parked «Горина», «Брантъ»;
- 64 suspected misread names.

## Scan reading

`build_worksheets.py` made 126 blind items: every occurrence of the 64 suspected forms (98) and two of each ъ/ь name
spelling (28). The word was masked in its context, so readers read the print rather than confirming the
transcription. Four readers (Claude subagents) cropped each spot from the original images; readers' answers are in
`readers/`, the key in `answer_key.csv`, and the comparison (`classify.py`) in `classified.csv`. 121 of 126 readings
were marked high confidence.

## Findings

**1. The ъ/ь spellings are transcription errors: 28 of 28 print ъ.** «Легатъ», «Галатъ», «Аслинъ», «Мендесъ», «Рошъ»,
«Гиллертъ», «Кякштъ», «Шолларъ», «Вельсъ», «Кустереръ», «Борегаръ», «Мордкинъ», «Литавкинъ» and others. Links are
unaffected (the matcher already folds a final ь into ъ); this is text fidelity. Scope: 192 occurrences of these forms in
the reflowed text (178 as whole words in the raw text, 14 split across a printed line; Легать 102, Галать 33, Аслинь 14,
Мендесь 10, Шолларь 10 …), of which 28 were read. (Corrected 2026-11-30: a first count of «234» was the total for
all the forms read as transcription errors, misread names included, not for the ъ/ь spellings alone.) Correcting them changes
the surface of at least 10 mentions that carry rulings in `review_mention_links.csv` («Легать 3-й», «Легать 2-й»,
«Литавкинь» …), which would have to be re-keyed in the same change.

**2. 55 suspected names are transcription errors, and the print has the roster spelling.** These are the names that never
became mentions; correcting the text makes them mentions:
- «Леватъ / Летатъ / Летать / Левать / Левате» ×10 → **Легатъ**, almost all in italic photo captions;
- «Іѳедорова / Іѳедоровъ / Оедорова» ×15 → **Ѳедорова / Ѳедоровъ**, the Ѳ read as «Іѳ» or «О»; also «Іѳомичевъ»,
  «Іокинымъ» (Ѳокинымъ), «Осоктистова» (Ѳеоктистова), «Аванасьева / Аоянасьева» (Аѳанасьева);
- «Сирышинская», «Сирышшинская», «Спрышмнская» → **Спрышинская**;
- «Сидова» → Сѣдова; «Тимовеева» ×3 → Тимоѳеева; «Валиничь» ×3 → Валининъ; «Стукалкинъ» → Стуколкинъ; «Бекефіи» →
  Бекефи; «Дріио» → Дриго; «Армсеймера» → Армсгеймера; «Лангамера» → Лангаммера; «Лёняни» → Леньяни; «Гращіенко» →
  Граціенко; «Туцицына» → Тупицына; «Барышштовъ» → Барышистовъ; «Поллинскій» → Полянскій; «Шарпантє» → Шарпантье;
  «Лстафьева», «Ас-1тафьева» → Астафьева; «Петина» (1900-01 SP) → Петипа.

For 40 forms every occurrence in the text was read. A few are split across a printed line in the raw text («Ава-/
насьева», «Осокти-/стова»), so a correction must include the line break. Two need care: «Іѳедорова» has one read
occurrence not found as an exact word, and «Петина» has three occurrences of which one is a transcription error and
two are printed (finding 4).

**3. One transcription error whose print matches no roster name:** «Прѣсникова» (1902-03 SP p009) is printed
**«Прѣсниковъ»**, a man in «гг. … Ивановъ 2, Прѣсниковъ и Киселевъ». The rosters have Прѣсняковъ (Евгеній 2-й,
Валентинъ). Whether the print is a misprint of Прѣсняковъ is a judgement.

**4. 42 occurrences are printed exactly as transcribed**, oddities in the print itself:

| Printed | Read | Roster form nearby | Kind |
|---|---|---|---|
| Шеламытова / Шеламытовъ | 5 (1893-94, 1901-02, 1905-06 Moscow) | Шаломытова / Шаломытовъ | consistent printed spelling |
| Андерсенъ | 3 (1904-05 SP, 1906-07 Moscow) | Андерсонъ | consistent printed spelling |
| Петина | 2 (1903-04 SP, 1904-05 Moscow; a clear н) | Петипа | printer's slip |
| Тихомимировъ | 1 (1905-06 Moscow; «Тихоми-/мировъ» across a line) | Тихоміровъ | printer's slip |
| Пороховника, Порохникова | 2 (SP) | Пороховникова | printer's slips |
| Чичелова | 1 | Чичелева | slip or variant |
| Пршебылецкая | 1 | Пржебылецкая | variant |
| Кочетковская | 1 | Кочетовская | slip or variant |
| Друганова, Драгушева | 2 | Другашева | slips |
| Курминская, Кувшинская | 2 | Куршинская | slips |
| Шсбергъ | 1 | Шебергъ | slip |
| Можицкая | 1 | Поржицкая | uncertain |
| Букина 2 | 2 | Бурина 2-я | uncertain |
| Молаховъ | 2 | Монаховъ | uncertain |
| Никитана, Пукарева, Рявцевъ, Ваильевъ, Оедорова | 1 each | Никитина, Пукирева, Рябцовъ, Васильевъ, Ѳедорова | slips (Ваильевъ: third letter not inked; Оедорова: Ѳ printed without its bar) |
| Калининъ | 5 (SP and Moscow, 1895-1906) | (Волининъ) | probably a different person |
| Миленскій, Цѣлибѣева, Барковой, Салинъ, Розановичъ | 1-2 each | (Ленскій, Елисѣева, Байкова, Силинъ, Розановъ) | probably different people, or unknown |

A printed variant goes into `review_person_variants.csv` (printed form → roster surname, scan-confirmed, like
«Голейзовскій»), and the ranker then chooses among that surname's people. The text stays as printed. Diplomatic
transcription keeps the printer's slips.

## Round 2: every remaining ъ/ь occurrence read (RG 2026-11-30: "Read the rest first")

`build_softsign_worksheets.py` listed the 164 occurrences not read in round 1 (all genres, names split across a printed
line included), blind as before; five readers, `readers_softsign/`, key `answer_key_softsign.csv`. 161 of 164 readings
were high confidence.

**Result: 163 of 164 print ъ.** With round 1 that makes **191 of 192 occurrences printed with ъ**: Легатъ 102,
Галатъ 33, Аслинъ 14, Мендесъ 10, Шолларъ 9, Вельсъ 4, Гиллертъ 3, and the rest. They are transcription errors.

**One genuine ь:** «Шолларь.» in «13) Variations: в-къ Нижинскій, в-цы Лукашевичъ, Клечковская, Шолларь. Groupe finale.»
(1905-06 SP p014, printed page 138). Checked by Claude at full resolution: the last letter has no flag, unlike the
hard signs in «ментъ, въ» on the next line; the same page prints «Шолларъ» twice (12) Adagio, 4) Pas de Diane). Crop:
`scan_crops/1905-06_SP_ballet_p014_Shollar_soft_sign.png`. A printer's ь; under the diplomatic rule it stays.

## Corrections built and tested on a copy (RG 2026-11-30: "Yes, build and test")

**Rules** (`build_corrections.py` → `proposed_corrections.csv`, 192 rows for `docs/eval/review_text_corrections.csv`):
- Each rule is scoped to one **page**. Its find string is the raw text, keeping a «-\n» where a name is split across a
  printed line.
- Its expected count is the number of raw occurrences on that page. A rule is written only when that equals the number
  of occurrences READ there as an error, so nothing unread is changed (`build_corrections.py` checks each group: readings
  = expected, all at distinct places).
- 190 rules cover 245 occurrences: the 189 ъ/ь outside p014 and 56 misread names, «Прѣсниковъ» included.
- Two contextual rules cover 1905-06 SP p014: «в-ця Шолларь и» and «—в-ца Шолларь;» → ъ. The genuine «Клечковская,
  Шолларь.» is not touched.

**Applied to a copy** of `outputs/reviews/merged_full` (`outputs/rebuild_names_2026-11-30/merged_full`) together with
the 418 existing corrections. All 418 existing rules report "already applied", all 192 new ones apply at their expected
count, and 247 replacements are made.

**Rulings re-keyed** (`rekey_rulings.py`): each ruling located in the current matcher output, its position mapped through
the correction, and the mention there in the new output (matcher run with rulings off) gives the new key. **11 re-keyed,
none lost:** nine «Легать 2-й / 3-й» → «Легатъ …», one «Легать» → «Легатъ», «Литавкинь» → «Литавкинъ», and one existing
«Легатъ 2-й» whose occurrence becomes 1 because a corrected name now precedes it in its block. Only the key of those 11
lines changes (`rulings_rekey.diff`; proposed file `review_mention_links_rekeyed.csv`). The live rulings file is unchanged
until the corrections are applied.

**Full review chain on a copy** (`outputs/rebuild_names_2026-11-30/chain.sh`, corrected text, re-keyed rulings): all 2,861
rulings found their mention; alignment 24,949 links, 0 shift blocks. Comparison through the correction
(`diff_after_corrections.py` → `corrections_diff.csv`):
- **187 existing mentions have their spelling corrected; not one changes its link.** No mention is lost.
- **55 new mentions** (the names that never became mentions): **45 linked, 10 ties.** The ties are a bare «Легатъ» with
  8 candidates, «Ѳедорова» with 25 or 17, «Тимоѳеева» with 3, «Петипа» with 6.
- The 45 new links, read: the 1899-00 / 1900-01 SP caption casts («г. Легатъ 1-й», «г. Стуколкинъ», «г. Бекефи», «г-жа
  Сѣдова»), «г. С. Легатъ» ×4 → Сергѣй, «Спрышинская» ×3, «Валининъ» ×3 → Волининъ, «Ѳедорова / Ѳедоровъ» by season
  ordinal ×13, «Аѳанасьева» ×2, «Астафьева» ×2, «Шарпантье», «Тупицына», «Полянскій», «Граціенко», «Ѳеоктистова»,
  «Барышистовъ», «Ѳомичевъ», «Ѳокинымъ» → Фокинъ, «Леньяни», «Дриго», «Армсгеймера», «Лангаммера».
- Downstream: person mentions 21,931 → 21,986 (linked 20,317 → 20,362); review statements 2,691 → 2,695 (+4, all with a
  performer; no existing statement changes); dance-performer rows +7; review credits and every non-review table unchanged.

**Seen on the way, not in this change:** more caption misreads the search did not reach: «Ієдоровъ 2-й» (1893-94 SP),
«1-жа Сѣдова» for «г-жа», «65 роли» / «68 рол» for «въ роли» (1901-02 SP captions).

## Applied (2026-11-30, RG: "Yes, apply them")

Production's database checksum and review text matched the state the copy was taken from; the corrections and rulings
files matched HEAD. Backed up to `outputs/backups/review_name_corrections_2026-11-30/` (DB, `research_dataset.sqlite`,
`outputs/reviews/mentions/*.csv`, `outputs/reviews/merged_full/*.csv`, both docs files). Then:
1. the 192 rules appended to `docs/eval/review_text_corrections.csv` (610 rows);
2. the 11 re-keyed rulings installed in `docs/eval/review_mention_links.csv`;
3. `apply_review_text_corrections.py` run on `outputs/reviews/merged_full/review_block.csv`: 247 replacements, all 192 new
   rules at their expected count; the result is byte-identical to the tested copy's text;
4. the tested DB and mention CSVs promoted (checksums match); alignment 24,949 links, 0 shift blocks. As an extra
   check, the matcher re-run on the production text with the production rulings reproduces the promoted mentions exactly.

`research_dataset.sqlite` rebuilt (35 tables). Against the previous export, row-level differences appear in the review
tables only. Most are the positional mention_id renumbering (review_mention, and review_credit, which carries
mention_id) and the 187 corrected passages. Real content changes: person mentions 21,931 → 21,986 (linked 20,317 →
20,362); review statements +4; **one newly recognised dance**, «3) Танецъ Мерседесь (муз. г. Симона)—г-жа Ѳедорова 2-я»
(1906-07 Moscow), with its composer, and five existing dances gaining a performer («Valse», «Ensemble», «Pas des
masques», «Восточная пляска женъ хана», «grand Ballabile"). The test comparison above had counted dance performers but
not dances. Not republished (Andy).

## Printed variants: tested on a copy, then APPLIED (RG 2026-11-30: "Yes, add and test", "Yes, apply them")

**22 rows for `docs/eval/review_person_variants.csv`** (each "SCAN-CONFIRMED 2026-11-30"): the printer's slips for an
identifiable company member (Букина → Бурина, Петина → Петипа, Порохникова / Пороховника → Пороховникова, Курминская /
Кувшинская → Куршинская, Друганова / Драгушева → Другашева, Тихомимировъ → Тихоміровъ, Можицкая → Поржицкая, Шсбергъ →
Шебергъ, Оедорова → Ѳедорова, Пукарева → Пукирева, Никитана → Никитина, Чичелова → Чичелева, Кочетковская → Кочетовская,
Рявцевъ → Рябцовъ, Ваильевъ → Васильевъ) and the consistent printed spellings (Шеламытовъ / Шеламытова → Шаломытовъ /
Шаломытова, Андерсенъ → Андерсонъ, Пршебылецкая → Пржебылецкая). A variant makes every person of that roster family a
candidate wherever the spelling appears, and the ranker chooses. The text stays as printed. Not added: Калининъ,
Миленскій, Цѣлибѣева, Барковой, Салинъ, Розановичъ, Молаховъ (probably other people).

**One ruling** for `review_mention_links.csv`: the «Андерсенъ» variant also generated «Андерсена», which caught
«составлено по сказкѣ «Свинопасъ» Г. Х. Андерсена» (1907-08 SP p003), Hans Christian Andersen. It is left unlinked.

**Full review chain on a copy** (`outputs/rebuild_variants_2026-11-30/`): alignment 24,949 / 0 shift blocks; 2,862 rulings
applied. **No existing mention or link changes. 31 new mentions: 26 linked, 5 left unlinked** (`variants_diff.csv`):
- **All 26 links read and right:** both Бурина sisters by ordinal; «М. И. Петина» → Маріусъ Петипа (1904-05 Moscow);
  «г-жа Андерсенъ въ 1895 г.» (1904-05 SP) → **Андерсонъ, Марія Карловна**, the SP dancer, and the two Moscow 1906-07
  ones → Елизавета Юльевна; Шаломытовъ, Евгеній ×2; Шаломытова, Антонина ×2; Пороховникова ×2; Куршинская ×2;
  Другашева ×2; Тихоміровъ 2-й, Алексѣй; Поржицкая; Шебергъ, Ольга; Ѳедорова 3-я, Ольга; Никитина 1-я, Анна; Чичелева;
  Кочетовская 2-я, Екатерина; Рябцовъ; Васильевъ, Ѳедоръ; Пржебылецкая.
- **5 unlinked:**
  - «Г. Х. Андерсена» (the ruling);
  - «киргизскій воинъ—г. Шеламытовъ» (1893-94 Moscow), inside a block ruled a whole old cast (the old-cast guard);
  - «г-жа М. Петина» (1903-04 SP), a tie between Petipa women with initial М.;
  - «Пукарева» (1902-03 Moscow), a tie among three Пукиревы;
  - «Оёдоровъ 2-й» (1897-98 SP), another Ѳ misread caught by the «Оедорова» variant; a tie, and a transcription error for
    a later text pass.
- Downstream: person mentions 21,986 → 22,017 (linked 20,362 → 20,388); review statements +3 (+2 with a performer, no
  existing statement changes); dance-performer rows +2; dances, credits and every non-review table unchanged.

**Applied 2026-11-30:** production checksum and review text matched the test; backup
`outputs/backups/review_name_variants_2026-11-30/`; the tested DB and mention CSVs promoted (alignment 24,949 / 0 shift
blocks); the matcher re-run on the production inputs reproduces the promoted mentions exactly. `research_dataset.sqlite`
rebuilt: person mentions 22,017 (linked 20,388), review statements 2,698, dance-performer rows 3,150; the dance «Русскій»
(1901-02 Moscow) counts 11 performers instead of 9. The other differing rows are the positional mention_id renumbering
(review_mention, review_credit). Not republished (Andy).

## Leftovers, 2026-11-30 (RG: "can we take care of these?")

- **«Ієдоровъ 2-й» (1893-94 SP p011) and «Оёдоровъ 2-й» (1897-98 SP p026):** body text, read by Claude at full resolution
  (`scan_crops/1893-94_SP_ballet_p011_Fedorov_2.png`, `…1897-98_SP_ballet_p026_Fedorov_2.png`). Both print **«Ѳедоровъ
  2-й»**. Two page-scoped rules (`proposed_corrections_2.csv`, now in `review_text_corrections.csv`, 612 rows). Tested on a
  copy (`outputs/rebuild_fedorov_2026-11-30/`), then applied: one new mention and one former tie, both → Ѳедоровъ 2-й,
  Леонидъ Ивановичъ; nothing else changed. Linked review person mentions 20,390. Backup
  `outputs/backups/review_fedorov_2026-11-30/`.
- **«1-жа» (58, for «г-жа») and «65 роли» / «68 роли» (for «въ роли»):** all in **captions**, and left to the captions
  audit (`docs/eval/captions_audit_2026-11-30/`), which is reading all 897 captions blind and corrects them through its own
  rules. Changing caption text under it would invalidate its comparisons. **Done 2026-11-30** by the captions audit: every «1-жа» / «65 роли» spot was
  read twice blind and corrected where both readings agree (`docs/eval/captions_audit_2026-11-30/README.md`, "Applied");
  the few left are in its `WORKSHEET_RG.md` §2.

## Decisions for RG

1. **DONE 2026-11-30.** Text corrections for findings 2 and 3: the 55 read misreads, each a scoped find-and-replace with an expected
   count in `review_text_corrections.csv`, plus «Прѣсникова» → «Прѣсниковъ». Then test on a copy and diff.
2. **DONE 2026-11-30.** The ъ/ь spellings: all 192 now read. Correct the 191 printed with ъ (scoped find-and-replace rules that leave
   the one genuine «Шолларь» on 1905-06 SP p014 alone), and re-key the 10+ rulings on those surfaces in the same change.
3. **TESTED 2026-11-30, see above.** Printed variants (finding 4): which to add as scan-confirmed variants (the consistent spellings and clear slips
   in the top rows are the obvious candidates); which to leave unknown (Калининъ and the last row).
4. **DONE 2026-11-30 (RG: "it's a variant for the surname Прѣсняковъ"; "add it as a variant and apply").** «Прѣсниковъ»
   → variant of Прѣсняковъ in `review_person_variants.csv`. It matches only the one word (1902-03 SP p009). The mention is
   a tie between the brothers Валентинъ (1-й) and Евгеній (2-й), both in the SP company in 1902-03; neither's roster tally
   names a role in that ballet (query log, 2026-11-30). Tested on a copy (one new mention, nothing else changed), backed up
   (`outputs/backups/review_variant_presnyakov_2026-11-30/`), promoted, sqlite rebuilt. A ruling can settle the brother if
   a cast turns up.

A note for whichever is applied: new mentions renumber the positional `mention_id`s after them. No pipeline input keys on
mention_id (rulings and reasons use block, surface and occurrence); only the ids quoted in older worksheets go stale.
