# HathiTrust cross-check: plan

Started 2026-11-30. Tracker: `docs/hathi/crosscheck_tracker.csv` (one row per volume in the
Inventory's Summary sheet, 98 rows, 1890-91 to 1914-15). The Inventory workbook is not edited from
here; the tracker copies its "Held by", "Lender" and "Scanning status" as they stood on 2026-11-30.

## Two questions per volume

1. **Pages missing?** Does every page of the in-scope sections in the HathiTrust copy have a
   counterpart in our scans? (Done for 1904-05: `1904-05_page_map.md`, 50/50 roster pages,
   44/44 Repertoire pages.)
2. **Ballet missed?** Does the volume contain ballet material that we have not scanned? For a
   supplement never scanned, this decides whether to request it in hard copy. **RG decides each
   one** (`rg_decision`); there is no automatic threshold.

## Working rules (unchanged from 2026-10-09)

- HathiTrust is a **finding aid only**. Anything cited or extracted comes from RG's own scans.
  HathiTrust readings are recorded as leads with image number and printed page, marked
  "HathiTrust copy, checked by Claude" until RG reads them.
- Images are not re-hosted or published: they live in `hathi/` (gitignored) and nowhere else.
- A volume worth a loan goes on `docs/yearbook_volume_requests.md`; pages absent from the book
  we scanned go on `docs/other_copy_checks.md`.

## Same copy or different copy?

Several HathiTrust items are probably the **same physical book we scanned** (Princeton's own
copies are the `njp.` items; our UMich, UIllinois and OSU loans are probably the `mdp.`, `uiug.`
and `osu.` items). The column `same_copy_as_ours` flags this (inferred from the library, not
confirmed). It matters for question 1:

- Same book: HathiTrust shows pages **we failed to scan**, but cannot show leaves that are
  **missing from the book itself**.
- Different book: shows both. So for gap checks the tracker puts a different library's copy in
  `hathi_htid` wherever one exists, and lists the rest in `other_hathi_items`.

1906-07 and 1907-08 have **no HathiTrust copy**; our Yale scans of those cannot be cross-checked
this way.

## Priorities

| Code | Rows | Meaning |
|---|---|---|
| **A** | 24 | Answers an open decision: supplements never scanned that HathiTrust has as their own item; issues we don't hold (1911 I, 1914 I-IV, 1915); known gaps (1900-01 pp. 176-177, 1911 II pp. 97-98 and back cover). (1898-99 closed 2026-12-11: the issue printed no prose part; lead Морозовъ 1915, to confirm on RG's copy.) |
| **B** | 53 | Page-gap check of a scanned volume, or ballet triage of an issue we hold or have on loan (it can be scanned anyway, so HathiTrust only helps decide what to scan first). |
| **C** | 17 | Supplement with no separate HathiTrust item: look inside the main-volume item first (the 1904-05 supplement turned out to be bound into the Michigan volume). |
| **-** | 4 | Done (1904-05), or no HathiTrust copy (1906-07, 1907-08). |

Suggested order: A supplements first (they decide loans), then C (one download of a main volume
can settle several supplements), then B by season.

## Steps for each volume

1. **RG downloads** the item into `hathi/<htid>/` (page images, as for 1904-05; also the plain
   text if HathiTrust offers it, which helps searching). Fill `downloaded` with the date.
   One download can serve several rows (e.g. `njp.32101060036660` = 1894-95 suppl. 1-3).
2. **Confirm the item** (title page, volume and supplement number, binding). Set
   `hathi_ids_confirmed` = yes, or correct the row.
3. **Page map** (Claude): contact sheets, contents page, image-to-printed-page rule and the
   section boundaries. Saved as `docs/hathi/<season>_page_map.md` (or `<season>_suppl<n>_…`).
   Fill `page_map`.
4. **Page-gap check** (main volumes and scanned supplements): compare the in-scope sections page
   by page with our scans (Repertoire, rosters, productions lists, ballet reviews, obituaries we
   scanned). Fill `page_gap_check` and `gaps_found` (printed pages, image numbers). A gap goes to
   `other_copy_checks.md` (missing from the book) or onto the scanning list (we missed it).
5. **Ballet sweep** (Claude): read the contents page first, then every section whose title, author
   or subject could touch ballet, then a page-by-page skim of the rest for:
   балетъ / балетный / балетмейстеръ, танецъ / танцовщица / танцы, пляска, дивертиссементъ,
   хореографія, Театральное училище, names of balletmasters and leading dancers
   (Петипа, Ивановъ, Горскій, Легатъ, Чекетти, Фокинъ, Кшесинская, …), and plates of dancers or
   ballet designs. Search both spellings (ѣ/е, і/и) if using the OCR text. Fill `ballet_sweep`
   (done / partial) and `ballet_findings` (one line); details go to
   `docs/hathi/<season>_ballet_leads.csv` (image, printed page, section, what, names) → `leads_file`.
6. **RG decides** (`rg_decision`): *request* (→ `yearbook_volume_requests.md`), *no request*,
   *campus look* (Princeton-held), or *already have it*. Date in `decision_date`.

## Columns

`season, issue_year, type, volume, our_copy, our_scan_status` come from the Inventory.
`hathi_htid` (the item to use), `hathi_label`, `hathi_library`, `other_hathi_items`,
`same_copy_as_ours` come from HathiTrust catalog record 008912726
(https://catalog.hathitrust.org/Record/008912726), read through its Bib API on 2026-11-30 by
Claude; **none confirmed yet**. All items are listed as full view (public domain). The rest are to
fill in as the work goes.

## Open points

- The catalog record was read by an automated fetch only; the record page itself refused access.
  Worth checking once in a browser that there is no second record (e.g. for supplements).
- Which item holds the 1912 and 1913 issue-era Supplements is a guess (Michigan "no.5-7").
- Some ILL supplements were borrowed but have no scanning status (1896-97 7.1-7.3, 1900-01 11.1
  and 11.3): were they looked at and judged not needed, or never opened?
