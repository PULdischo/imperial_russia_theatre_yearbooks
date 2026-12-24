# Blind reader brief: ballet productions list page («Списокъ пьесъ»)

You are transcribing ONE scanned page of a Russian Imperial Theatres yearbook (1890s-1910s) list of productions, from the
image ALONE. This is an independent audit: your reading will be compared with an existing transcription.

**Independence rule (strict):** read only the image file you are given. Do NOT open, grep, or query anything else in this
repository: no DuckDB files, no `outputs/` folders other than the image and your own output file, no `docs/`, no CSV/JSON
transcriptions, no git history. If a reading is unclear, do not look it up; record it as uncertain.

**Several pages:** if you are given more than one image, read each one separately and write one JSON file per image
(file name = image name without `.png`, plus `__<reader id>.json`, in the output folder you are given).

**Orthography:** transcribe verbatim, pre-1918 spelling exactly as printed (ъ, ѣ, і, ѳ, ѵ). Never modernize, never correct
a printer's slip. Damaged type (a broken letter whose identity is clear from its remains) = write the intended
letter and add an `uncertain` note: if the print has an odd spelling, wrong number or impossible date, transcribe it as printed and mention
it in `page_notes`. Keep printed punctuation (periods, commas, dashes «—», parentheses). Join words hyphenated across a
line end only when the hyphen is a line-break hyphen (write the word whole); keep real hyphens. Three asterisks in a
triangle = «⁂» (U+2042). A character you cannot see at all = «[?]».

**Punctuation and blurred type:** transcribe a period, comma or dash only where you can see ink. Never add one that the
grammar or the usual pattern expects but the print lacks, and never guess a blurred digit from what would be
"usual": if a character is not legible, give your best reading AND record it in `uncertain`.

**How to read:** the page image is large (~5000 px). Crop and zoom with Python (Pillow is available via
`uv run python`) — read each column in overlapping strips at full resolution; do not rely on a downscaled whole-page
view. Read every entry twice before writing it.

**What to transcribe:** every entry under a BALLET heading (e.g. «Балетъ», «Балеты», «Балетная труппа»), including a
ballet entry that continues from the previous page or onto the next. For each entry:

- `list_number`: the printed number, as printed (e.g. "12").
- `premiere`: true if a star «*» is printed before the number.
- `title`: the title as printed, without the trailing period. If an original-language title in brackets follows the
  Russian title (e.g. «(La Fille mal gardée)»), put it at the start of `description_text`, not in `title`.
- `description_text`: the genre/acts/authors line(s) after the title, verbatim.
- `performed_text`: the «Исполненъ/Исполнена/Исполнено: …» text verbatim, including every year, month and day and any
  parenthetical scope notes like «(2-е д.)».
- `total_text`: the «Всего — N разъ/раза.» text verbatim.
- `post_total_text`: anything printed after the total inside the entry (else null).
- `continues_from_previous_page` / `continues_on_next_page`: true if the entry is visibly cut at the top/bottom.
- `uncertain`: a list of {field, reading, alternatives, note} for every character you are not sure of.

Also record, outside the entries: `printed_page_number`; `headings` (every section heading on the page, in order,
ballet or not, with how many entries sit under each); `page_notes` (anything odd: smudges, cut-off edges, fold shadow,
dates that do not add up to the printed total, impossible dates).

**Output:** write a single JSON file to the path you are given:
{"image": ..., "reader": ..., "printed_page_number": ..., "headings": [{"heading": ..., "n_entries": ...}],
 "entries": [ {...as above...} ], "page_notes": "..."}
Then reply with one line: the number of ballet entries and the number of uncertain items.
