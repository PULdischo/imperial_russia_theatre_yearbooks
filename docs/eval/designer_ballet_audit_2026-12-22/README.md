# Design/craft credit audit, 2026-12-22 (#169)

RG: "Yes, all three". Every design or craft credit in `research.review_credit` (scenery, costume design and making,
machinery, props, footwear, wigs, headwear) whose ballet was guessed from the page, was missing, or whose person was
unresolved: 74 credits in 39 lists, production a49e33e2.

- `worksheet.csv`: the 74 credits as the database held them (credit ids are production a49e33e2's; they renumber on rebuild).
- `scan_readings.csv`: the zoomed-scan reading of each (ballet and its evidence, staging, printed name, misreads,
  person reading). Read by three Claude helpers; every change applied was re-checked on the scan by Claude. These are
  finding aids, checked by Claude, not RG's readings.

The fixes are curated rows in `review_credit_overrides.csv`, `review_mention_links.csv` and `review_text_corrections.csv`
(decided_by "Claude 2026-12-22 (design/craft audit …)"); RG approved promotion. Write-up: `known_issues.md` #169.
