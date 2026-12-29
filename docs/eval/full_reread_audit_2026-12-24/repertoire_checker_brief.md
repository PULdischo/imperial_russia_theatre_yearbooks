# Scan-check brief: differences between two blind reads and the database (Repertoire)

You check, on the scan, a list of cells where two blind readers (A, B) and the database (db) disagree. You are the
finding aid; the researcher decides. Work from the image only for what is printed; the CSV gives the three readings.

**Input:** one spread image (two printed pages, one above the other; date column and headers sideways) and a CSV of rows:
`page, key, event_id, field, cls, db, A, B`. `key` = theatre/month/day/session. `field` is one of date_text, works
(«title, genre | title, genre» in printed order), receipts_text, note (cell note/banner), (cell) (whether the cell
exists as its own session at all).

**For every row:** find the cell on the image (date column + theatre column), crop it at full resolution and zoom
(Pillow via `uv run python`, 2-4x), and decide what is PRINTED, character by character for the disputed part.
- Orthography verbatim (ъ, ѣ, і, ѳ, ѵ; accents in French). Never modernize, never correct a misprint.
- A stop, comma or hyphen counts only if you see ink. Broken type: say what the remains show.
- Hidden at the binding fold / under a stitch hole / torn: say `hidden` for the part you cannot see. Do not guess it.
- (cell) rows: say whether the print has a separate cell (a rule between two bills, or an утро/веч. label for that
  row anywhere in the row or the date column) or one undivided cell.
- n/p look-alikes in this typeface: compare with the same letter elsewhere on the page before calling a misprint.

**Output:** one JSON file at the path you are given: a list of objects, one per CSV row, in CSV order:
`{"key", "field", "printed": "<exact printed text of the disputed field, [hidden] for invisible parts>",
  "verdict": "db" | "A" | "B" | "A+B" | "none", "confidence": "high" | "medium" | "low", "note": "...",
  "crop": "<path of the zoomed crop you looked at>"}`
`verdict` names who has exactly the printed text (A+B when both readers have it and db does not; none when nobody does).
Save every crop you base a call on (JPEG) under the crops folder you are given, named `<day>_<theatre>_<field>.jpg`.
Do not open the database, raw JSON, other CSVs, or git. Reply with: rows checked; counts by verdict; the low-confidence
rows in one line each.
