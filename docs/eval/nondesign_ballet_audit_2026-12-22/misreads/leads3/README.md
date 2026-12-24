# Three text leads from the non-design audit — 2026-12-23

Status: **APPLIED to production 2026-12-24** (RG "Yes, apply them"; production ac5a92dc → c4bec8b9, identical to the tested copy; backup `outputs/backups/review_leads3_2026-12-24`). RG 2026-12-23: "zoom the three review readings".

The non-design credit audit (2026-12-22) left three readings unchecked (known_issues.md status index, "Unchecked text
leads"). Claude read all four spots on the scans (one lead covers two pages). Crops in
`outputs/reviews/misreads_2026-12-23/leads3/`. Checked by Claude; RG has not read these.

| Lead | Page | Stored | Printed | Note |
|---|---|---|---|---|
| L1 | 1904-05 Moscow p010, p. 202 | «Пипарь» | «Пипаръ» | ъ has its flag; the ь of «обувь» on the same line has none. Roster spelling. |
| L2 | same page | «5-го дѣйствія 5-я картина» | «3-го дѣйствія 5-я картина» | flat-topped 3; the print runs 1-го, 2-го, 3-го, 4-го дѣйствія |
| L3a | 1891-92 Moscow p003, p. 238 | «Дворецъ фараона въ Оивахъ» | «…въ Ѳивахъ» | Ѳ with its crossbar |
| L3b | 1891-92 Moscow p006, p. 241 | «Дворецъ фараона въ Оивахъ» | «…въ Ѳивахъ» | Ѳ with its crossbar |

`proposed_corrections.csv`: 4 rules, 4 replacements; each find occurs exactly once on its page. One ruling re-keyed:
`review_work_mention_links.csv` row for 1891-92 MSK p006 b002 («Дворецъ фараона въ Оивахъ» → «Ѳивахъ», same work).
No credit override or recall is keyed on «Пипарь».

**Test** (clean worktree at e6165d6, copy of production ac5a92dc, `outputs/rebuild_misreads_2026-12-23/leads3/`): applier
4/4, no mismatch; alignment 0 shift. With "|"-joined lists sorted, only these rows differ from production: raw.review_block
3, review_passage 3, review_mention 2 (the two surfaces; links unchanged), review_credit 4 (the same text in the context
column; every person link unchanged). No statement, dance or count changes.

`designer_person_worksheet_2026-12-22.csv` row 39 quotes the old «Оивахъ» as stored; it is a worksheet, not read by the
build, so it is left as written.
