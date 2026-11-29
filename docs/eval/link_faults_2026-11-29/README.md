# Four remaining link faults from the ranked-link audit (APPLIED to production 2026-11-29)

The faults the ranked-link audit (`docs/eval/ranked_link_audit_2026-11-28/README.md`) left open after the ordinal and
city fixes. All four changes are in `pipeline/match_review_mentions.py`. Tested on a copy, then **applied 2026-11-29
(RG: "Yes, apply them")**; see "Applied" at the end. Test chain: `outputs/rebuild_linkfaults_2026-11-29/` (`chain.sh`, `diff.py`, logs). Every changed link, with context:
`link_faults_diff.csv`.

**One constraint shaped every design:** `review_mention_links.csv` rulings are keyed by block, surface text and
occurrence order. Any change that alters a span (the honorific pass includes an ordinal in the name, the bare pass does
not) or the order in which mentions are emitted orphans rulings, or worse, silently applies one to the wrong mention.
Each fix below leaves spans and order exactly as they were and changes only the evidence the ranker sees. Two attempts
that did change spans were stopped by the matcher's own check (25 and 100 orphaned rulings) and backed out.

## 1. A «г-жи» list carried past «;» into the men

`«…Павлова 1-я; Легатъ 1-й, Легатъ 3-й, Кшесинскій 2-й, Осиповъ…»` (1899-00 SP p020, «La Courante», audit L100). Only
34 names in the whole layer are reached by crossing «;» (`measure_semicolon.py`, `semicolon_rows.csv`); the conflicts are
all in this one passage.

**Rule:** after «;» the honorific's evidence stops counting **once a name contradicts it** (a gendered surname form,
«-я», or «-й» on a surname that is not feminine in form; `contradicts_honorific()`). A semicolon alone is not enough:
dropping the honorific at every «;» undid two right links in a Moscow «гг. …; Тихомировъ 2-й, Царманъ» list (the men
continue) and linked the role «Симонъ» in a cast list. **Result:** «Кшесинскій 2-й» Матильда → **Іосифъ**; «Легатъ
1-й», «Легатъ 3-й» Евгенія → tie (rulings proposed below).

## 2. Pupils' lists with bare names

The matcher's honorifics are the abbreviations («в-ца», «восп-цы»). The reviews also spell the word out
(«воспитанницы» 160 times, «воспитанники» 64) and use the plural «в-ки» (17), so names in those lists reached the
bare pass with no pupil guard and no gender (audit L090 «воспитанницы … Токарева» → Анна, a company member; L147 «в-ки …
Монаховъ» → Александръ, in the company since 1902-03).

**Rule** (`pupil_list_intro()`): a bare name inside a list introduced by a pupil word (the usual «Императорскаго
Московскаго театральнаго училища» may stand between; only names, initials, ordinals, «,», «и» up to the name, never
«;» or a full stop) takes the word's evidence: pupil status and gender. If the name contradicts the gender
(«воспитанницы Обуховъ, Осиповъ», a slip in the print), only pupil status is kept. Names preceded by initials are not
list members («ученицы П. А. Гердта» = pupils *of* Gerdt).

**Also changed, the existing pupil guard:** someone on **this season's graduate list** is still a pupil, even if the
company list already carries the name. The guard had been dropping them (Барашъ, Сѣдова, Масловъ, and in the 1904-05
school performance «в-къ Лопуховъ», «в-ца Горшкова»).

## 3. A «г-жи» list that stops at a bare-digit ordinal

`«г-жи Ѳедорова 3, Грекова 1, Чумакова 1, …»`: the honorific pass ends the list at the bare digit; later names reached
the bare pass with no evidence. **Rule:** the same reading as 2. A bare name inside a list introduced by a **plural**
honorific («г-жи», «г-жъ», «гг.», «г-да», «в-цы», «в-ки» …) takes its evidence, unless it contradicts it. Singular
honorifics do not govern a list: «г-жа М. Петипа, Бекефи» is a pas de deux (a first version took «г-жа» across the
comma and unlinked Alfred Bekefi).

## 4. Bylines read as performers

From 1908-09 each review opens with its author in capitals: «В. СВѢТЛОВА.», «Э. А. СТАРКА (ЗИГФРИДА).», «В. Г.
КАРАТЫГИНА.», «Н. Н. ТАМАРИНА (ОКУЛОВА).», «А. ЛЕВИНСОНЪ.». **Rule:** a person mention in a block of exactly that shape
(`BYLINE_BLOCK`) is the author and stays unlinked. Two links change: «А. ЛЕВИНСОНЪ» (1912-13) and «А. ЛЕВИНСОНА»
(1913-14), both linked to the dancer Анна Левинсонъ 1-я; the critic is André Levinson (audit L131).

## Also tightened: the old-cast guard (built 2026-11-28)

The new list reading linked two more names inside the ruled 1879 «Млада» cast, and the guard let them through:
«Леоновъ», and «въ бенефисъ балерины г-жи Евгеніи Соколовой» (to Елизавета, the wrong Соколова besides). Two fixes:
the exemption for non-performers is now «known only from the production lists» (it was «on no company or graduate
list»), and «постановка» («production») is no longer a creator cue («поставленъ», «staged by», still is). Both are
now unlinked by the guard. No other change falls inside a ruled old-cast block, except six current pupils in 1904-05 SP
p015, a block ruled **part** (only its quoted 1859 cast is historical).

## Result on the copy

**192 person links change: 126 ties resolved, 38 moved, 28 back to a tie.** By the rule that made them: pupils' lists
116, plural-honorific lists 47, honorific lists (semicolon rule and the graduate-this-season guard) 26, author lines 2.

| Table | Person changes | Other differences |
|---|---|---|
| `research.review_mention` | 192 | 1,267 method labels only («bare» → «bare+list» / «bare+pupil-list»); 164 shorter candidate lists (pupil guard), same person; candidate order |
| `research.review_assertion` | 14 | pupils in casts, e.g. 1904-05 SP school performance «в-къ Лопуховъ» → Ѳедоръ Лопуховъ, «в-ца Горшкова», «в-ца Соболева 1-я» Лидія → Надежда; 1896-97 Moscow «воспитанница Егорова» → Ольга Андреевна |
| `research.review_dance_performer` | 36 | follow the mentions |
| `research.review_solo`, `review_dance_composer` | 0 | candidate order only |

Alignment: 24,949 links, 0 shift blocks. Every other table identical.

**Read by hand** (all moves and ties, grouped by before → after; the newly resolved ties spot-checked by group). The
moves are overwhelmingly a company member or the wrong gender replaced by the pupil who graduated later («в-ки …
Романовъ 2» Рахмановъ 2-й → Романовъ, Георгій; «Прохоровъ» Прохорова, Александра → Прохоровъ, Александръ, grad.
1909-10; «воспитанницы: … Лопухова 2» 1908-09 → Лидія Лопухова; «Голубина» Голубинъ, Николай → Марія, grad. 1898-99).
The ties are mostly company members removed from pupils' lists, or two women of the name in the city that season
(«Хомякова» Moscow 1902-03: Александра and Анастасія).

**Judgement calls left as ties:**
- «воспитанникъ Медалинскій» (1897-98 SP): on the company list that season, graduated 1896-97; the review still calls
  him a pupil.
- «Легатъ 1-й», «Легатъ 3-й» (1899-00 SP «La Courante», men after a women's list): Николай 1-й and Сергѣй (printed
  Легатъ 3-й 1897-1904; audit L100). Proposed as rulings.

## To apply (RG's go-ahead needed)

As before: production checksum against `outputs/rebuild_linkfaults_2026-11-29/prod_md5_before.txt`, back up, promote the
tested copy and its mention CSVs, rebuild `research_dataset.sqlite`.

## Applied (2026-11-29)

Production's checksum matched the one taken before the copy. Backed up to
`outputs/backups/review_linkfaults_2026-11-29/` (DB, `research_dataset.sqlite`, `outputs/reviews/mentions/*.csv`);
the tested copy and its mention CSVs promoted (checksums match); alignment 24,949 links, 0 shift blocks.
`research_dataset.sqlite` rebuilt: 35 tables, differing from the previous export in exactly the tables above
(review_assertion 23, review_dance_performer 118, review_mention 1,733, review_solo 2 rows). Person-linked mentions
20,217 → 20,315. Not republished (Andy).

**Легатъ rulings made later the same day** (RG: "Yes, make them"): two rows in `review_mention_links.csv`, «Легатъ 1-й»
→ Николай Густавовичъ (mention 10878) and «Легатъ 3-й» → Сергѣй Густавовичъ (mention 10879), both from the 1899-00 SP
BalletArtists list (1-й Николай, 2-й Иванъ, 3-й Сергѣй; Евгенія printed «Легатъ»). Chain
`outputs/rebuild_legat_2026-11-29/`: exactly these two links changed, the rest candidate order; backup
`outputs/backups/review_ruling_legat_2026-11-29/`; sqlite rebuilt.
