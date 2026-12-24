# Blind reader brief: Repertoire table page («Репертуаръ»)

You are transcribing ONE scanned page of a Russian Imperial Theatres yearbook repertoire table (1890s-1910s) from the
image ALONE. This is an independent audit: your reading will be compared with an existing transcription.

**Independence rule (strict):** read only the image file you are given. Do NOT open, grep, or query anything else in this
repository: no DuckDB files, no `outputs/` folders other than the image and your own output file, no `docs/`, no CSV/JSON
transcriptions, no git history. If a reading is unclear, do not look it up; record it as uncertain.

**Orthography:** verbatim, pre-1918 spelling exactly as printed (ъ, ѣ, і, ѳ, ѵ); French/German/Italian titles exactly as
printed, accents included. Never modernize or correct the print. Damaged type (a broken letter whose identity is clear
from its remains) = write the intended letter and add an `uncertain` note; a character you cannot see at all = «[?]».
Join words hyphenated at a line end only when the hyphen is a line-break hyphen.

**Punctuation and blurred type:** transcribe a period, comma or dash only where you can see ink. Never add one that the
grammar or the usual pattern expects but the print lacks, and never guess a blurred digit from what would be
"usual": if a character is not legible, give your best reading AND record it in `uncertain`.

**How to read:** the page is ~5600 px. Crop and zoom with Python (Pillow, via `uv run python`): read each theatre column
in overlapping vertical strips at full resolution, and each receipts figure digit by digit. Never rely on a downscaled
whole-page view for text. Read every cell twice.

**Orientation and spreads:** if the text is sideways, rotate the image first. Some images are a two-page spread
(two printed pages, each with its own page number and month header): read both pages; give every cell its `month`.
If an image holds no repertoire table at all (blank, title page), say so in `page_notes` and write `cells: []`.

**Layout:** a date column (day number + weekday, e.g. «4 Понед.»), then one column per theatre (headed e.g.
«Маріинскій театръ»). Some days are split into two sessions, labelled «утро»/«вечеръ» (often printed sideways in a narrow
sub-column); some rows carry a banner across several columns (e.g. free performances for pupils, benefit or charity
notes). A cell holds one or more work lines («Коппелія, бал.»), sometimes an act/scene scope («2-е д. оп. Аида»), a
note, and the receipts at the cell foot («3597 р. 30 к.»). A dash or empty cell = no performance printed.

**What to write:** one record per (theatre column × date × session), including cells with only a dash or nothing:

- `theater`: the column heading as printed.
- `date_text`: the date-column text for that row as printed (e.g. «10 Воскрес.»).
- `month`: the month (and year) that row belongs to, from the page header or a month label in the date column, as
  printed (e.g. «ноября 1902»).
- `printed_page`: the printed page number of the page the cell sits on (matters on spreads).
- `session`: «утро» / «вечеръ» as printed for that sub-row, else null.
- `works`: list, in printed order, of {`line`: the work line verbatim as printed, `title`, `genre`: the genre
  abbreviation as printed (e.g. «оп.», «бал.», «ком.», «др.»), or null}.
- `cell_note`: any other text in the cell (author names, «(въ пользу …)», scope notes), verbatim, else null.
- `banner`: banner text that covers this cell, verbatim, else null.
- `receipts_text`: the receipts exactly as printed (e.g. «961 р. 12½ к.»), else null.
- `empty_or_dash`: true if the cell prints only a dash or nothing.
- `uncertain`: list of {field, reading, alternatives, note}.

Also: `page_header` (month/year header text as printed, both sides), `printed_page_number`, `column_headings` (in order),
`page_notes` (fold shadow, cut-off edges, smudges, anything odd: a weekday that doesn't follow, a missing date).

**Output:** a single JSON file at the path you are given:
{"image": ..., "reader": ..., "page_header": ..., "printed_page_number": ..., "column_headings": [...],
 "cells": [ {...} ], "page_notes": "..."}
Then reply with one line: number of cells, number of uncertain items.
