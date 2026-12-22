# Non-design credit audit, 2026-12-22 (#169)

RG: "Yes, start it". Every non-design credit in `research.review_credit` (music, staging, author, source, libretto,
choreography, «балетъ X», instrumentation) whose ballet was guessed from the page (`work_source` page / page-earlier /
previous-page), was missing (`work_id` null), or whose person was unresolved (not anonymous, not flagged `historical`;
the 8 machine-guessed «historical?» are included): 220 credits in 128 blocks on 106 pages, production e943de42.

- `worksheet.csv`: the 220 credits as the database held them (credit ids are production e943de42's; they renumber on
  rebuild). Built by `build_worksheet.py` (run from the repo root, read-only).
- `scan_readings.csv`: the zoomed-scan reading of each (to come). Read by Claude helpers; finding aids, checked by Claude,
  not RG's readings.

Same method as `../designer_ballet_audit_2026-12-22/`. Fixes become curated rows in `review_credit_overrides.csv`,
`review_mention_links.csv` and `review_text_corrections.csv`; RG rules the questions one at a time.
