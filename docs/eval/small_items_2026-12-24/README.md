# Small scan-workable items from the status index (2026-12-24)

**Status: APPLIED 2026-12-24 (RG "Yes, promote"), production db3626bd -> c04caecc.** Trial (control v. trial on copies of
db3626bd, re-run with the text «51»): 12 tables differ, all expected. Production after the promote = the trial except 3
`entities.role` display-tie flips; alignment 0 shift; backup `outputs/backups/small_items_2026-12-24`. RG: "take care of these" (five items from the status index's
"Small, scan-workable" line), then "Yes, draft them". Every spot read on the full-resolution scans by Claude
(crops in `outputs/fiveitems_2026-12-24/`, gitignored); queries in `docs/query_log.md` (2026-12-24, "Five small
scan-workable items").

| Item | What the print has | Action |
|---|---|---|
| «Джентльменъ», 15 printings (1899-00 Александринскій 2, 1907-08 Малый 13) | «Джентльменъ» in all 15 (е) | raw right; research work folded into «Джентльмэнъ» (102) by a `work_title_aliases.csv` row |
| «Ou n'oublie pas», 1904-05 p032, 24 Feb 1905 | «Ou», a turned n | raw right; folded into «On n'oublie pas» (9) by an alias row; `genuine_print_typos.md` |
| «учебныхъ аведеній», 1908-09 p033 banner, 4 Feb 1909 | з dropped, blank where it belongs | raw right; the 3 events are already is_free; `genuine_print_typos.md` |
| Пахомова 1904-05 SP p003 no. 78, stored «въ 11 операхъ—5¹» | 5 + a poorly printed second digit (a short stroke at the top of the line); 38 + 51 = printed 89 | RG: "it's actually a poorly printed number. I can't tell if it's 1 or not, but the arithmetic tells us." Poorly printed type is stored as intended: text «51» and credit count 51 (`apply_pakhomova.py`); not a print typo |
| Большакова 2-я tenure missing «(» | the print has «(съ 1 іюня 1911 г.)» | NOT fixed: 1,025 dancer-list tenure notes (20 seasons) store «)» with no «(». Cosmetic (all 1,025 keep their service start date); RG 2026-12-24: "drop it from the open list. we can always revisit it later if it ends up mattering" |

The status index's "20" «Джентльменъ» was stale: 5 had been folded into «Джентльмэнъ» by earlier audits (they printed
«Джентльмэнъ»). All 15 that remain print «е»; neither pair is referred to by a review, production or
credit row, so the merges touch only research.work / research.performance.

Lead, not chased: `entities.role` display names with `display_tie = true` flip between rebuilds (1 row production v.
control, 3 rows control v. trial, no input change behind them): the tie-break between two printed forms of a part is not
deterministic. Belongs to the display-name audit RG has deferred.
