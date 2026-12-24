# Full re-read audit of the Repertoire tables and ballet productions lists (started 2026-12-24)

RG 2026-12-24: "an audit of all the repertoire table and ballet production spiski in the database. Be diligent not to
miss anything or make assumptions that something is correct." Depth chosen by RG: full re-read, ballet lists first, then
every Repertoire page; **two blind readers per page** (RG "Two readers").

## Method
1. Render every page of every source PDF at native scan resolution (`render_list_pages.py`; Repertoire renderer to come),
   so a page the database does not know is still read.
2. Two independent blind readers per page (Claude subagents), image only, never the database or any transcription
   (`list_reader_brief.md`, `repertoire_reader_brief.md`). Reads: `outputs/full_reread_audit_2026-12-24/<kind>/reads/`.
3. `coverage.py` checks that every rendered image has both reads (file-based, not batch counts).
4. `diff_list_reads.py` / `diff_repertoire_reads.py` compare both reads with `raw.*`, field by field.
5. Every disagreement with the database is looked at on the scan by Claude; reader-only splits where the database agrees
   with one reader are cleared by Claude. What remains goes to RG one at a time with the scan evidence (`findings.md`).
6. Fixes only on RG's ruling, applied field-level onto the live raw data (parallel sessions promote too).

## Conventions the diff tolerates (not errors)
- The database drops a cell's/title's final period.
- A bracketed original-language title after a Russian list title is stored at the start of `description_text`.

## Status
See `findings.md` for results; coverage via `coverage.py`.
