# Role words linked as people (2026-12-21)

Captions/review-text audit, follow-up. The review matcher links a bare
capitalised word when it matches a surname. Some of those words are
character names or titles in a ballet's plot or cast list, not people.

## Search (checked by Claude)

Bare-linked person mentions (`link_method` bare / bare-sentence-initial)
whose word also appears as a role in the spiski or in review statement
roles: 32 groups. Each read in context.

Kept as correct: «Готье» (Théophile Gautier, 21), «Гюго» (Victor Hugo, 4),
«Антоніо» (a dancer in a dated list), the rest incidental surnames.

Wrong, 63 mentions, none already ruled:

| word | n | linked now to | what it is |
|---|---|---|---|
| Графъ / Графа | 28 + 1 | Граффъ, Ѳедоръ Павловичъ | the Count in «Звѣзды» (1897-98 MSK), «Камарго», «Голубая Георгина», 1899-00 SP cast |
| Принцъ / Принца | 15 + 4 | Принцъ, Борисъ Владиміровичъ | the Prince in «Сандрильона» etc.; «Принца Шери / Шармана / Фортюне» in the 1902-03 «Спящая» cast |
| Дезире | 10 | Дезире, Маргарита Николаевна | принцъ Дезире («Спящая красавица», «Бѣлая Кошечка») |
| Вилли | 4 | Виль, Елизавета Ивановна | the elf Вилли in «Кольцо любви» (1892-93 MSK) |
| Бриліантовъ | 1 | Брилліантова, Варвара Николаевна | «роли фей: Бриліантовъ» (fairy of the Diamonds), 1904-05 SP |

`candidates.csv` lists all 63 with context; `proposed_mention_links.csv`
the unlink rows (blank person_id).

## Test on a copy (outputs/rebuild_role_words_2026-12-21/)

Full review chain + research build. Exit 0; person_link 0 shift;
production md5 unchanged. Exactly the 63 mentions go linked → unlinked;
no mentions added or removed; review_assertion, review_credit,
review_solo unchanged. review_dance_performer: 13 rows differ only in the
order of the same four IDs in performer_candidate_ids (not a change).

## Applied 2026-12-21 (RG: "Yes, apply them")

Production matched the state the copy was taken from (md5 69dd1794). Backup
`outputs/backups/unlink_role_words_2026-12-21/` (DB, sqlite, mention CSVs,
rulings file before). The 63 rows added to `docs/eval/review_mention_links.csv`
(decided_by "RG 2026-12-21"). Tested DB, `review_mention.csv` and
`review_assertion.csv` promoted (checksums equal; the statement file differs
from before only in the order of 4 candidate-ID lists); person_link 25,900 /
0 shift; the matcher re-run on production reproduces the promoted mentions
(candidate lists sorted). Sqlite rebuilt: 35 tables, none changes size; 0
links left on the 7 words. Not republished (Andy).
