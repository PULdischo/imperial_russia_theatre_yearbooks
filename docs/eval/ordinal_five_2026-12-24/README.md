# Review «5-й» ordinals (2026-12-24)

RG 2026-12-24: "search the other 5-й ordinals". The doubles sweep found five «Легатъ 5-й» that print 3-й
(`../doubled_spans_2026-12-24/`): in this typeface the old-style 3 is flat-topped, like the 5.

## Search

`find_fives.py`: every «Name 5[-й/-я…]» in the review text and captions (production f3a45df2), checked against the
rosters (raw.person_entry family names with an ordinal; same city, season ±1) for a fifth of that surname.
40 hits: 5 supported («Ивановъ 5-й», a real fifth); 35 unsupported → `spots.csv` F01–F35.

## Readings

`worksheet_1.md`, `worksheet_2.md`: the 35 spots masked (⟦?⟧, neighbouring ordinals hidden), read **blind** on the
scans by two Claude helpers against figures of known value on the same page (`answers_1.csv`, `answers_2.csv`);
spot checks by Claude on the crops (F01–F02, F09, F10, F21: checked by Claude).

| reading | spots |
|---|---|
| 3, high confidence (29) | F01–F08, F11–F20, F22, F23, F27–F35 |
| 3, medium (5) | F09 (faint hairline; the bowl's stroke hooks up to the bar's middle, as in 3), F21 (top line out of focus), F24–F26 (1903-04 MSK p.195, low-resolution scan, match «13)» not «15)») |
| 5, medium (1) | F10 «Смирнова 5-я», 1900-01 MSK p.268: light print, a faint upright from the bar's left end, as in «5. Сцена» |

Roster check (production): 1900-01 Moscow lists only Смирнова 1-я–3-я; 1903-04 Moscow only Иванова 1-я–3-я. So
F10, if it prints 5, is the print's own slip; the transcription keeps what is printed.

Notes: the review JPGs crop some right margins (F07 falls off review_1900-01_MSK_ballet_p007.jpg); the full-size
images in pdf/Reviews_Season/*.pdf were used there. Not drafted: RG decision pending.

## Draft — tested 2026-12-24 (RG "Yes, draft them"), NOT promoted

`draft_fixes.py` → `proposed_text_corrections.csv`: 34 rules (F10 left as stored), each the spot plus just
enough of its context to match once on its page; in `review_text_corrections.csv`, committed 5a8ec33.
Test from a clean worktree at 5a8ec33 on a copy of production fee4dad7: all 34 matched 1/1; 7 tables differ
(21 blocks/passages, 29 mentions, 1 statement, 4 dances, 5 dance performers); alignment 0 shift blocks.
11 mentions now link to a person (each the roster's 3-я that season): Ильина 3-я ×3 → Елена Ивановна (1901-02,
1904-05 SP); Николаева 3-я ×3 → Зинаида Николаевна, Ѳедорова 3-я ×3 → Ольга Васильевна (1903-04 MSK);
Петипа 3-я → Вѣра Маріусовна, Александрова 3-я → Александра Матвѣевна (1904-05 SP). The other 18 change
their surface only. Of the 11 links, F24–F26 (p.195) rest on medium-confidence readings.

**HELD 2026-12-24, then APPLIED (below)** (RG "Wait for my look"): the 34 rules were taken back out of the live curation (3bf1268) and stay
only in `proposed_text_corrections.csv` until RG has looked at F09, F10, F21 and F24–F26.

## RG's readings and APPLIED 2026-12-24 — production 4a05518f → 25e25196 (RG "Yes, apply them")

RG read the six doubtful spots on the crops herself (`rg_readings.csv`): F09, F10, F21, F24, F25, F26 all print 3. F10,
read 5 by the helper, is therefore corrected too (no Смирнова 5-я on any roster). 35 rules (`proposed_text_corrections.csv`)
in `review_text_corrections.csv` (c41c6b9; af14069 had only rewritten the draft file's line endings). A first test stopped
on two chained field edits on 1899-00 SP p035 b002 (folded, 5044e05). Re-test from a clean worktree at 5044e05 on a copy
of 4a05518f: 35/35 rules 1/1; 7 tables differ; 11 mentions newly linked (as in the first test), none lost. Promoted with
hard stops; backup `outputs/backups/review_ordinals_2026-12-24/`. Production vs the tested copy: 79 tables, 0 differ;
alignment 25,900 links, 0 shift blocks; no .wal.
