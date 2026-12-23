# The seven other «Гримальды» — 2026-12-23

Status: **APPLIED to production 2026-12-23** (RG "Yes, apply them"; production 5c471993 → ac5a92dc, backup `outputs/backups/review_grimaldi_2026-12-23`). Content identical to the tested copy (only the order inside "|"-joined lists differs). RG 2026-12-23: "check the seven Гримальды on the scans".

The misreads pass left seven «Гримальды» on pages the audit had not covered (`spots.csv`). A Claude helper read each on a
scan crop without seeing our text (`answers.csv`, all high confidence; crops
`outputs/reviews/misreads_2026-12-23/grimaldi_crops/G1-G7.png`), and Claude checked every crop: **all seven print
«Гримальди»**, final и, in the bold face and (G7, 1906-07) the regular face. None is a printed declension. Labelled
"checked by Claude": RG has not read these.

| spot | page (printed) | context |
|---|---|---|
| G1 | 1901-02 SP p006 (172) | «…Корнальба и Гримальди. Для начала…» |
| G2 | 1903-04 MSK p000 (179) | «для перваго выхода въ сезонѣ г-жи Гримальди, былъ данъ…» |
| G3 | 1903-04 MSK p000 (179) | «роль Царь-дѣвицы исполняла г-жа Гримальди.» |
| G4 | 1903-04 MSK p019 (198) | «Роль „Медоры“ исполняла г-жа Гримальди.» |
| G5 | 1903-04 MSK p019 (198) | «г-жъ Рославлевой, Гельцеръ и Гримальди.» |
| G6 | 1903-04 MSK p019 (198) | «Роль „Золотой рыбки“ исполняла г-жа Гримальди, роль…» |
| G7 | 1906-07 MSK p010 (242) | «…г-жа Джури (въ 1894 г.), г-жа Гримальди (1901 г.).» |

After this no «Гримальды» is left in the review text.

## Proposed (`proposed_corrections.csv`): 4 rules, 7 replacements

One rule per page, every occurrence on the page. Re-key: `review_mention_links.csv`, the 2026-11-03 old-cast-sweep row
`review_1906-07_MSK_ballet_p010__b001,Гримальды,0` → «Гримальди» (same ruling: unlinked).

## Test on a copy (`outputs/rebuild_misreads_2026-12-23/grimaldi/`)

Clean HEAD worktree (201ab59) + these rules and the re-key, on a copy of production 5c471993. Applier 4/4 ok; person_link
25,900, 0 SHIFT. Every table identical to production except the seven mention rows, whose surface changes from
«Гримальды» to «Гримальди»: G1-G6 stay linked to Гримальди, Генріетта (fe0e6870), G7 stays unlinked by its ruling. No
credit, assertion, dance or count changes.
