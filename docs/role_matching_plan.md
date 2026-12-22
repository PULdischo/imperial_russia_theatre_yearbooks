# Matching roles across the database — plan (DRAFT for RG, 2026-12-21; revised same day: lighter entities layering; double-checked same day, corrections marked "Corrected 2026-12-21")

Nothing here is built. This is a proposal to read, change or reject. Counts are from `outputs/full_run`, queried
2026-12-21 (`docs/query_log.md`, three entries that day: role variation, list titles vs works, and the precedent check).

## Why

A role ("part") is not a unit in the database. Each printing keeps its role as text, so the database cannot answer
"who danced Мирта, 1890–1913?" or "how often was Сванильда's friend danced?" without a person collecting spellings by
hand. Print slips in role names (RG 2026-12-21: «вснгерскій», «Нарр! Авасъ»; earlier «фся канарескъ») can only be
corrected in the research layer once roles exist there.

## Rules this plan keeps

- **Raw stays as printed.** No role text is changed in raw or analysis; corrections live only in the research layer
  (the «q» marker ruling; `genuine_print_typos.md`).
- **Connect without equating.** A role record groups printings; every printing keeps its own text, and every grouping is
  recorded in a file where it can be revised (identity decisions are revisable).
- **A role belongs to one work.** «принцъ» in «Лебединое озеро» and «принцъ» in «Спящая красавица» are different roles.
  Roles in excerpts follow the work's excerpt link; no role crosses works by name alone.
- **Never assume spelling consistency, never infer a norm.** A role's display name is its most common printing (as for
  works and people), not a modernised or "correct" form.
- **RG rules the doubtful cases one at a time, with the scan.** Automatic steps only fold what the corpus already folds
  for names and titles.

## Layering (revised 2026-12-21, RG: "revise the plan with the lighter version")

Roles follow the people/works pattern — working state in `entities` (pipeline-internal, not published), a simplified
table with the ids baked in in `research` — in a lighter form:

| Layer | People (today) | Works (today) | Roles (planned) |
|---|---|---|---|
| Working record | `entities.person` | `entities.work` | `entities.role` (role_id, work_id, display_name, first/last season) |
| Link from each printing | `entities.person_link` (keyed by position in the page's entries — the issue #131 trap) | `entities.work_link` (raw_performance_id) | `entities.role_link`, one row per **distinct printed form** (work_id, printed role, folded key → role_id), keyed on text, not on rows. Every tally row and review statement finds its role by joining on its own work and text in each build. Nothing role-related is stored against a row id |
| Doubtful cases | `entities.person_candidate` (pending / rejected) | title aliases ruled by RG | `entities.role_candidate` (pair, work, counts, seasons, status pending / accepted / rejected), so a pair ruled "different parts" is not proposed again on the next rebuild |
| Record of rulings | `entities.person_merge_log` + merge scripts | `work_title_aliases.csv` | `pipeline/entity_curation/role_aliases.csv` only — no separate merge-log table; each row carries the date, basis and RG's words |
| Published | `research.person` | `research.work` | `research.role`, plus `work_id` and `role_id` on `research.person_performance_tally` (and later the review tables) |

**Corrected 2026-12-21: no row ids.** The first revision keyed `role_link` on `tally_id`. That is the issue #131 trap
again: `tally_id` is the list entry's id plus the credit's order (`balletartists_1909-10_MSK_p008__e003__cr4`), and the
entry id is the entry's position on its page, so a raw edit that inserts or removes an entry renumbers every later tally
on the page. (`review_assertion.assertion_id` is kept stable on purpose, but keying on text makes that unnecessary too.)
Everything that has to survive a rebuild — the rulings in `role_aliases.csv`, the status of each proposal in
`entities.role_candidate`, and the role ids — is keyed on the work and the printed or folded role text.

**Stable ids.** `role_id` is derived from the work_id and the role group's folded key (a uuid5, as `work_id` is derived from
the canonical title key). If a merge, a work's own id change (`entities.work_id_crosswalk`) or a change of display form
would change a role id, the old id goes to an append-only `entities.role_id_crosswalk`, as works do, so a cited role id can
still be followed.

**Its own script.** Built by a new `pipeline/build_roles.py`, run after `build_entities.py` and before
`build_research_model.py` (which then copies the finished role ids into `research`). Kept out of `build_entities.py`, which
parallel sessions edit often. Additive and safe to re-run, like the other entity stages.

## Where things stand

| Source | Rows with a role | Work known? |
|---|---|---|
| Dancers' lists (`research.person_performance_tally`, `tally_kind='role'`) | 12,277 (12,266 with a role name) | No work_id. With today's title rules and `work_title_aliases.csv` (corrected 2026-12-21; the first count left the aliases out), the printed title matches exactly one work for 10,644 rows, several works for 1,067, none for 566 |
| Review cast statements (`research.review_assertion`) | 2,990 | work_id on 2,186 |
| Review mentions (`research.review_mention.role_name`) | not counted yet | work_id where linked |

Spelling variation in the lists: 2,718 distinct role strings; 2,413 after the orthography fold the review matcher already
uses (`key_of`: ъ dropped, ѣ→е, і→и, ѳ→ф, final ь→ъ, lower case); 2,304 when punctuation and word order are also ignored
(«король венгерскій, Андрей II» = «Андрей II, король венгерскій»). Within the same work, 995 pairs of roles still differ by a
letter or two: real variants («подруга Сванильды» 191 / «Сваннильды» 16 / «Сванльды» 2) mixed with genuinely different
parts.

## Stages

Each stage ends with a short report and RG's go-ahead before the next. Stages 1–2 change nothing in production.

### 1. Link each list title to its work (no rulings expected for most)
Reuse the work-title rules (`build_entities._match_key`, `work_title_aliases.csv`). The 236 titles that match nothing are
mostly variant or misread spellings («Копекъ-горбунокъ», «Шелкунчикъ», «Донъ фараона»): propose aliases in batches, each
checked against the scan where the spelling is unusual; RG rules the doubtful ones.
**Corrected 2026-12-21:** the 17 titles that match several works (1,067 rows) cannot be settled by "ballet lists name
ballets" — the dancers' lists also name operas and dramas with dances. Most are a ballet and an opera of one name:
«Донъ-Кихотъ» in four spellings (≈700 rows), «Волшебная флейта» (131), «Млада» (54), «Фаустъ» (34: ballet, drama, opera),
«Цыганка» (15); «Времена года» (88) and «Карнавалъ» (36) each match two ballets (and «Карнавалъ» a concert). Settle each by
season and city: which of the same-named works the Repertoire shows that season in that city, and whether the role belongs
to it (the opera «Фаустъ»'s Walpurgis-night dances vs the ballet). Where both were given, RG rules.
**Check first:** «Балдерка» (45 rows), «Валдерка» (10), «Байдерка» (11) for «Баядерка» — printed slips or transcription
slips? A scan check before any alias, because a transcription slip is fixed in raw, not aliased.

**Done 2026-12-22 (RG's rulings one by one):** every list title now has a work. Rows matching one work by the title
rules: 11,172. Titles matching several works (1,070 rows outside the ruling below) take the only same-named work the
Repertoire gives in that season and city; the roles fit in every case (opera «Фаустъ» = Walpurgis-night parts, «Млада» opera
1892-93 vs ballet 1896-99). The rest are ruled in `pipeline/entity_curation/list_title_works.csv` (77 printed titles, 153 rows when ruled; 69 titles, 143 rows after the zoom-check fixes below;
lists only, so Repertoire matching is untouched; printed titles stay verbatim): 64 plain misprints, 6 «оп.» titles → the
opera, «Папоротникъ» → «Папоротникъ или Ночь на Ивана Купала», «Наль и Анитра» → «Нуръ и Анитра», «Волшебное озеро» →
«Волшебное зеркало», «Житель» → «Жизель», «Па перепутьп» → «На перепутьи», «ком. Батюшкина дочка—въ бал. Своенравная жена»
→ the ballet «Своенравная жена» (the comedy is the umbrella work, the ballet inside it), and 1908-09 SP «Времена года» →
Petipa/Glazunov (work_id given, since Fokine's fantasy shares the title). Worksheet:
`docs/eval/role_matching/title_to_work_2026-12-22.csv`. Also repaired the same day: 5 entries doubled by the 12-21 apply and
11 parse leftovers (a899551). «Балдерка»/«Валдерка»/«Байдерка»: settled by the 12-21 read (mostly our slips, fixed in raw).
Zoom check of the 64 misprints done 2026-12-22 (`docs/eval/role_matching/misprint_zoom_check_2026-12-22.csv`, RG
ruling one by one): 1 misread of ours (Бекефи 1902-03 «Баядерка») and 8 worn/un-inked titles stored as the intended
letter in raw (promoted); 57 wrong sorts and the rest kept as printed. The wrong sorts were added to
`genuine_print_typos.md` on 2026-12-22 (c3b468b). `build_roles.py` (stage 2) reads this file and the
season/city rule.

### 2. Fold automatically and propose groups (Claude, no production change)
Built as `pipeline/build_roles.py` run on a copy of production, filling `entities.role`, `entities.role_link` and
`entities.role_candidate`.
**Corrected 2026-12-21:** only the orthography fold and punctuation are applied automatically. Word order goes to the
proposals, because reordered words can be a different part («королева-мать» is not «мать королевы»).
Within each work: group role printings whose folded key (orthography + punctuation) is identical — these are
the same text and need no ruling. Then list near-spellings (the 995 pairs) as proposed merges, each with counts, seasons and
cities, sorted largest first. Output a worksheet in `docs/eval/role_matching/`.

**Done 2026-12-22 on a copy of production (nothing promoted):** `pipeline/build_roles.py` reads the list credits from
analysis/raw (not research), so it can run before `build_research_model.py`. 12,374 role credits, every one with a
single work; 2,307 printed forms in 99 works fold to 2,212 roles (the fold joins 95 forms; nothing beyond ѣ/е, і/и,
final ъ, hyphens, stops and spacing). 1,521 proposed pairs in 70 ballets: near spelling 688 (the re-measured "995"),
with/without a descriptor 525, case or punctuation only 253, numbered or not 39, word order 12 + 4. Worksheet
`docs/eval/role_matching/role_proposals_2026-12-22.csv`, largest first, with a `pattern` column (453 pairs are a single
printing beside a form printed 5+ times; 221 have both forms printed for 3+ dancers). Many single printings look like
transcription slips of ours («Сванпльды», «нзъ»): stage 3 checks these on the scan first, since a slip is fixed in raw,
not ruled as a role variant. Run log and copy: `outputs/roles_stage2_2026-12-22/`.

### 3. RG rules the proposed groups
One at a time where the evidence is mixed; in batches where it is plain (a single-letter variant of a name used every
season). Typical calls: spelling variant vs different part («Аврора, королевна» / «Аврора, королева»); a role printed with
and without its descriptor («Мирта» / «Мирта, повелительница виллисъ»); print slips («вснгерскій»). Rulings go into a new
curation file, `pipeline/entity_curation/role_aliases.csv` (work, printed role → role group, basis, RG's words, date). The
build fails if a row stops matching. Proposals and their status live in `entities.role_candidate`; a pair RG rules
"different parts" is marked rejected there and in `role_aliases.csv`, and is not proposed again.

**Step 2 started 2026-12-22.** Proposals refreshed on a copy of production 0c0035d4 (after a5047ef and 8ab2362):
1,466 pairs (was 1,521; 57 dropped, 51 of them near-spellings that were our slips now fixed in raw; 2 new). Worksheet
`docs/eval/role_matching/role_proposals_refresh_2026-12-22.csv`. `role_aliases.csv` holds one row per ruled pair
(work_id + the two folded keys, ruling same/different, basis, RG's words, date); `build_roles.py` takes each pair's
status from it and stops on a row that matches no pair or a "different" pair joined by a chain of "same" rulings
(both guards tested). Order proposed to RG, easiest bulk groups first, one decision per turn: A capital letters only →
B punctuation/spacing → C ё/ѳ and ъ/ь (singletons scan-checked first) → numbered or not → word order → near spelling
(singletons scan-checked first) → with/without descriptor (work by work, never bulk).
- A (188 pairs, capital letters only): RG 2026-12-22 "Yes, same part". Trial rebuild: only these 188 statuses changed.
- B (31 pairs, punctuation or spacing only): RG 2026-12-22 "Yes, same part". Singletons «подруга (Сванильды» (Лукашевичъ
  1906-07 SP, stray bracket in print) and «принцъ-хохликъ» (Кремневъ 1907-08 SP) checked by Claude on the scan: printed
  as stored. Trial rebuild on production c9e11973: only these 31 statuses changed (219 accepted, 1,247 pending).
- C (33 pairs: ё/е 24, ъ/ь 6 + «О-Генъ-Ми»/«О-Ген-ми» 1, ѳ/ф 2): RG 2026-12-22 "Yes, same part". Every single printing
  checked by Claude on the scan, all printed as stored («слуга негрь», «кава-лерь», «Алгвазиль», «чубдарь» 1892-93 and
  «чубдаръ» 1895-96, «Куш-каръ» heavily inked, «Флёръ» ×2, «Кристёль», «Полиѳемъ», «Карфагена»; crops in
  outputs/roles_stage3_2026-12-22/scanC). Trial on c9e11973: only these 33 changed; all 252 case/punctuation pairs ruled.
- Numbered or not, king's numbers (2 pairs): «Рамзесъ»/«Рамзесъ II» («Дочь фараона») and «Флорестанъ»/«Флорестанъ XIV»
  («Спящая красавица»): RG 2026-12-22 "Yes, same part" (one king of that name per ballet; the same dancers are printed
  both ways in different seasons). «Флорестанъ» in «Карнавалъ» is another work and never paired. Trial on production
  db10e524 (moved since c9e11973; no role data changed): only these 2 changed.
- Numbered or not, ordinals (37 pairs: «1-й…10-й корсаръ», «1-я…6-я подруга Сванильды», «1-й…5-й цыганъ», баядерки,
  прислужницы, царедворцы, «1-й офицеръ»): RG 2026-12-22 "Hmmm, i'm not sure about these" / "Yes, hold them and move on".
  Recorded as ruling `held` (new in build_roles.py: status "held", neither merged nor split). Options put to her: same
  part; each number its own part; or numbered slots as their own roles linked to the group part (a `group_role_id`, stage
  4). Revisit after the descriptor pairs, which raise the same question. Evidence: Moscow numbered «корсаръ» only
  1896-97..1901-02 (plain 1892-93..1896-97; Ширяевъ, Хомяковъ cross over), «подруга Сванильды» only Moscow 1901-02;
  dancers mostly keep their number (Хомяковъ «5-й» four seasons) but some move (Никитинъ 1-й «2-й»→«1-й»).
- Word order (12 + 4 with spelling): RG 2026-12-22 "Yes, same part" («Фея куколъ» MSK «X-кукла» 1907-08 vs «кукла-X»
  1911-12; «нубійскій царь»; «король вснгерскій, Андрей II»; the Коппелія automaton forms, printed for the same dancers).
  Trial on db10e524: only these 16 changed (270 same, 37 held, 1,159 pending).
- Near spelling (638): 342 of the 343 single printings were already read in the 2026-12-22 zoom check, so no new scan
  pass. Split into batches in `docs/eval/role_matching/near_spelling_batches_2026-12-22.csv` (with the dancers printed
  both ways): 86 held_sibling (two numbers of one group part, «1-й корсаръ»/«2-й корсаръ», and «4 Корсаръ»/«корсаръ»:
  recorded `held` as a consequence of RG's hold on the numbered pairs); A_same 456 + same_number 2 (plain spelling
  variants of one name); B_different 39 (different words or the other sex: «Нева»/«негръ», «Берта»/«Мирта»,
  «людоѣдъ»/«людоѣдка»); C_ask 55 (one by one). Trial on e5f9632a: only the 86 changed (270 same, 123 held).
- Near spelling A + same_number (458): RG 2026-12-22 "Yes, same part". Trial on production 25b38c68: only these 458
  changed (728 same, 123 held, 615 pending).
- Near spelling B (39): RG 2026-12-22 "Yes, different parts". Trial on 25b38c68: only these 39 changed, no chain
  contradiction (728 same, 39 different, 123 held, 576 pending).
- C, «Карабасъ» (3 pairs with «Карабоссъ», «Карабосъ», «Карабюсъ»): held (RG 2026-12-22 "hold for now"). Plain
  «Карабасъ» (4 printings 1905-07, all read on the scan) names the fairy for Гельцеръ and Чекрыгинъ 2-й, the marquis for
  Балашовъ, unknown for Домашевъ; a printed form can belong to only one role, so a split needs a per-printing override
  (work + form + season + city + surname). Trial on fe5706b1: only these 3 changed.
- C, 5 one-off printings beside the usual form: held (RG 2026-12-22 "hold them for now", after asking whether they
  were misreads). «владѣлица селенія» (Гердтъ 1904-05, Жавотта), «невольникъ» (Карсавина 1908-09, Ручей), «Раймонда»
  (Больмъ 1910-11, Синяя борода) and «воинъ» (Бекъ 1906-07 Moscow, Спящая красавица; 2 pairs, with «волкъ»/«Волкъ») are
  all printed so on the scan (two readers + Claude's zoom); slip or real one-time casting is open. Trial on e943de42: only
  these 5 changed.
- C, Эсмеральда «цыганъ» / «цыганка»: same part (RG 2026-12-22 "the one-off is a print slip"). The one «цыганъ» is Новиковъ
  1907-08 SP, the man who is printed «цыганка» in 1906-07, 1908-09 and 1909-10, at the same count as his partner each
  season (Эрлеръ 1-я «цыганка—2» in 1907-08). Added to genuine_print_typos.md.
- C, Жизель «Батильда» / «Матильда»: same part (RG 2026-12-22). Moscow «Матильда» to 1898-99, «Батильда» from 1900-01; SP
  «Матильда» throughout; never both in one city and season.
- C, Жизель «Марта» (Рыхлякова 1-я 1906-07 SP, the only one): same as «Мирта», so different from «Берта» (RG 2026-12-22
  "Yes, same as Мирта"). Print slip: she is «Мирта» in 1904-05, and the 1906-07 «Мирта» count needs her 1 to match
  «Берта»'s 2. Added to genuine_print_typos.md.
- C, Жизель «крестьянка» / «крестьяночка»: different parts (RG 2026-12-22). «крестьяночка» is two men in 1907-08 Moscow
  (Бониславскій, Гулинъ 2-й), «крестьянинъ» the seasons either side; a travesty part or their usual part is open, and
  «крестьяночка» / «крестьянинъ» is not a proposed pair (too far apart to propose).
- C, Конекъ-горбунокъ «Луиза» / «Луна», «луна» (2 pairs): same part (RG 2026-12-22, "based on the count reasoning").
  Балашова 1908-09 Moscow, the only «Луиза»: of 7 performances she had «Царь-дѣвица» 4, Гельцеръ the other 3, and her
  «Луиза—3» fills those. Added to genuine_print_typos.md.
- C, Времена года «графъ» / «градъ», «Градъ» (2 pairs): same part (RG 2026-12-22). Кякштъ 1907-08 SP, «градъ» the season
  before, no other «градъ» that season. Added to genuine_print_typos.md.
- C, 9 one-off printings by a dancer who has the usual form in other seasons: same part (RG 2026-12-22 "Yes, all 9 same").
  «Франциска»/«Франческа», «Феликсъ»/«Фениксъ», «Флористанъ»/«Флорестанъ», «Шадура»/«Шаджа», «Миша»/«Мишо»,
  «Мартинъ»/«Мартини», «Никія»/«Низія», «Валіо»/«Ваію», «Дафне»/«Дадже». Added to genuine_print_typos.md.
- C, 4 parts the same dancer has in two wordings (6 pairs): same part (RG 2026-12-22 "Yes, all 4 same"). Талисманъ
  «старшій»/«старый чубдаръ» (Булгаковъ), Хрустальный башмачекъ «повелительница жучковъ»/«жуковъ» (Калмыкова 2-я),
  Спящая красавица «Фея Сафира»/«Сафировъ» (Тистрова), Золотая рыбка «старикъ-рыбакъ»/«старый рыбакъ» (Домашевъ).
  Wording, not slips: not added to genuine_print_typos.md.
- C, 6 names spelt or worded differently over the years (10 pairs): same part (RG 2026-12-22 "we don't have any reason to
  think they aren't the same parts"). Лебединое озеро «Оттилія»/«Одилія» (crops of the 3 «Оттилія» shown), Донъ-Кихотъ
  «Жуанна»/«Жуанита»/«Жуаннита», Арлекинада «Пьеръ»/«Пьеро»/«Пьерро», Ручей «Наила»/«Наина», Спящая красавица
  «бѣлая кошка»/«кошечка» (3 pairs) and «королева»/«королевна Аврора». Not slips: not added to genuine_print_typos.md.
- C, 3 more same-part pairs (RG 2026-12-22 "Yes, all 3 same"): Два вора «Бебэ»/«Бобе» (Поливановъ), Павильонъ Армиды
  «слуга маркиза»/«маркизы» (the same four men), Фея куколъ «Плумпетермиръ»/«Плумпетемеръ» (Бычковъ beside Сидоровъ).
- C, 2 pairs = different parts (RG 2026-12-22): Ненюфаръ «Францъ» (Гердтъ) / «Фрицъ» (Степанова 2-я), both 6 in 1890-91;
  Приключенія Флика и Флока «Селикъ» / «Фликъ», side by side in the same seasons.
- C, Аленькій цвѣточекъ «слуга вѣрная» / «слуга вѣрный»: different parts (RG 2026-12-22). Другашева, printed «вѣрная» both
  seasons, at 7 on top of three men's places at 7 each in 1910-11.
- C, Брама «Брама» / «браминъ»: held (RG 2026-12-22, after checking the Season Reviews). The 1904-05 SP review casts
  С. Легатъ as Брама and Н. Легатъ as «Медъ, невольникъ»; the spiski print both «браминъ—1». Needs the same per-printing
  override as «Карабасъ». Side note, not chased: Ширяевъ «Камъ» in the 1904-05 spiski, «Кали, трактирщикъ» in the review.
- C, Путешествующая танцовщица «Масео» / «Матео»: same part, the bandit chief (RG 2026-12-22, on the Season Reviews' cast
  lines for 1904-05 and 1906-07). «Массо» (Гердтъ 1906-07, 1) asked separately.
- C, «Массо» (Гердтъ 1906-07, 2 pairs): same part as «Масео»/«Матео», **uncertain** (RG 2026-12-22 "same part, but make a
  note of the uncertainty"). Printed «(Массо—1, Собрино—2)»; rests on the counts only (chief Легатъ 2 + this 1 = 3
  performances; «Собрино» Гердтъ 2 + Обуховъ 1); the review calls him only «бандита». The basis column says UNCERTAIN.

**PAUSED 2026-12-22 (RG "let's pause the one-by-one cases for now").** 942 rulings in `role_aliases.csv` (766 same,
44 different, 132 held); 1,466 proposals. Production unchanged by this stage (rulings only change candidate status;
nothing promoted). Resume list, in order:
1. 3 near-spelling pairs still pending:
   - Дочь фараона «Вильганъ» / «Вильсонъ»: evidence ready, put to RG, not ruled. Гердтъ 1907-08 prints «Вильганъ — 7»
     (crop `outputs/role_scan_check_2026-12-22/crops/289_ctx.png`). He is «лордъ Вильсонъ» in his 1906-07 entry and in
     the 1900-07 reviews. 1907-08 had 2 performances: Легатъ «Вильсонъ—1», «фараонъ» Гердтъ 1 + Солянниковъ 1. So it is
     a slip for «Вильсонъ», and «7» is a count slip too.
   - Робертъ и Бертрамъ / Два вора «Карлъ» (Кувакинъ 1892-94) / «Шарль» (Блохинъ 1905-08). The 1905-06 Moscow review
     lists «Рекруты: Шарль и Аристадъ — Блохинъ и Бекль».
   - Приказъ короля «Маркино» (Гердтъ 1891-93) / «маркизъ» (Павлова 1-я 1906-07, in Ученики Дюпре, matched to the same
     work). No review evidence found.
2. The 521 with_or_without_descriptor pairs. Planned with RG 2026-12-22 ("let's plan on doing that later"): sort them into
   rule groups, work out the evidence per pair first, then RG rules each group with an exceptions list. The groups are
   about 200 name ± title/epithet (likely same), about 40 where the extra words make someone else («подруга X», «слуга X»,
   «жена X»; likely different), about 90 where one printing names two parts (one decision, likely hold for a two-part
   link), about 50 plain word with one longer form (same where the evidence agrees), and up to 145 plain word fitting
   several longer parts (small questions per ballet). The first sort is `desc_sort.py` (scratchpad, rough). Evidence
   per pair: same dancer printing both forms, season counts, and the Season Reviews' cast lines
   (research.review_assertion) as evidence: 299 of them have a dancer with a review cast line in the same work, season
   and city (query log 2026-12-22).
3. The held pairs (132): numbered group parts (the three options already put to RG), «Карабасъ» and «Брама»/«браминъ».
   The last two need a per-printing override (work + form + season + city + surname), because a printed form can
   belong to only one role.
Follow-ups noted, not done:
- Ширяевъ «Камъ» (spiski 1904-05) vs «Кали» (review).
- «подруга (Сванильды» stray bracket (Лукашевичъ 1906-07 SP) for genuine_print_typos.md.
- Display-name ties, left to the display-name audit.

### 4. Build `research.role` and link the lists
`build_roles.py` applies `role_aliases.csv` to `entities.role`/`role_link`; `build_research_model.py` then writes
`research.role` (role_id, work_id, display_name = most common printing, printings, first/last season) and adds `work_id` and
`role_id` to `person_performance_tally`; its printed `label` and `role_name` stay as they are. Trial build on a copy, diff
against production, RG's OK to promote. `docs/schema.md` and `docs/pipeline.md` get the new tables and the run order.

**Built 2026-12-22 (RG "Build stage 4 now"); PROMOTED 2026-12-22 (RG "Promote it"), production md5 1751e220.** 942 rulings applied (766 same, 44
different, 132 held): 2,189 folded roles become 1,644 parts in 99 works; 12,374 of 12,377 role tally rows carry
`work_id` and `role_id` (the 3 without are «дивертиссементъ» items naming no part). Against a control rebuild of
production, only the new tables and the two tally columns differ; every other column and table is identical, person
links 0 shifts, sqlite export checked. `entities.role_credit` carries each credit's printed role and the research
build stops if raw has moved since `build_roles.py` ran. Trial: `outputs/roles_stage4_2026-12-22/`.
Found on the way, not chased: Ширяевъ 1899-00 SP prints «Времена года (сатиръ—1). Капризы бабочки (паукъ—3)» with a
stop where a semicolon would be, so the parse ran the two works together (role «сатиръ—1). Капризы бабочки (паукъ»):
scan-check, then fix in raw.

**Descriptor pairs measured 2026-12-22 (RG "then measure the descriptor pairs"; nothing ruled).** The 521 pending
with/without-descriptor pairs, sorted by a rough classifier
(`docs/eval/role_matching/measure_descriptor_pairs_2026-12-22.py`, worksheet
`descriptor_pairs_measure_2026-12-22.csv`) and tested against draft evidence: FOR = one dancer prints one form in one
season and the other in another, with no entry printing both; AGAINST = one entry prints both forms.

| group | pairs | FOR | AGAINST | neither |
|---|---|---|---|---|
| A name or word ± title/epithet, fits one longer part | 340 | 232 | 0 | 108 |
| B relational word + the name («подруга Флеръ-де-Лисъ», «жена Лоренцо») | 10 | 2 | 1 | 7 |
| C two parts or a disguise in one printing («Китри—Дульцинея», «маркизъ въ образѣ царя Гидрао») | 46 | 24 | 1 | 21 |
| D short form fits several different longer parts («рыцарь» / «венгерскій рыцарь», «рыцарь Жанъ де Бріенъ») | 125 | 63 | 0 | 62 |

The classifier is rough (spot-checked: a few appositions and full names land in the wrong group), so the defaults
RG approves would be applied with the worksheet as the exceptions list.

### 5. Link the reviews (separate go-ahead)
Reviews inflect roles («въ роли Одетты», «Мирту»), so matching needs a stem rule on top of the aliases, limited to the
work the statement is about; a review role that names no work stays unlinked. Measure on the gold review pages first.
`entities.role_link` gains the review's printed forms (work, inflected role → role_id), keyed on text like the list forms
(corrected 2026-12-21: not on `assertion_id`); `review_assertion` and `review_mention` gain `role_id` in research. This also gives the review matcher a recorded role list instead of its private fold.

## What RG decides along the way

1. ~~Whether roles should be an entity~~ — RG 2026-12-21: yes, "so that we can track roles across years as different dancers perform them"; a role sits under its work (agreed). Still open: when to start, and whether reviews (stage 5) are in scope.
2. Stage 1: aliases for list titles that are doubtful.
3. Stage 3: the role groups that are not plain spelling folds.
4. Display names where two printings tie (as for people: leave to the display-name audit, or decide per role).
5. Promotion of each build.

## Cost and risk

No paid model calls: everything is SQL, Python and scan reading. The risk is false merges of different parts with similar
names; the guard is the per-work rule, the near-spelling list being a proposal only, and every merge being a revisable row.
`entities` gains three tables (not published); `research` gains one table and two columns; nothing existing is renamed or
removed. One more step in the rebuild order (`build_roles.py`), to be added to CLAUDE.md's pipeline list when built.

## Not in this plan

Matching characters across different works (e.g. the same fairy-tale figure in two ballets), roles in opera/drama casts,
and the old casts quoted in reviews (unlinked by RG's rule).
