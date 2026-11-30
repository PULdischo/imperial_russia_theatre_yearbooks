# Instructions for caption readers

You are transcribing the **captions of illustrations** (plates, photographs) in the season reviews of the *Ежегодникъ
Императорскихъ театровъ* (1890s-1900s), from the original page scans. Your readings will be compared word by word
with an existing machine transcription that is known to misread this small italic face. Your job is to read **the
print**, accurately. You will not be shown the existing transcription, and must not look for it (do not open
`outputs/full_run`, `outputs/reviews/*parsed*`, `merged_full`, any `.csv`/`.duckdb`, or anything under `docs/` except
your batch file and these instructions).

## How to read a page

The scans are about 2800 x 3200 px. Viewing a whole page shrinks it and makes the caption face illegible, so:

1. Make a small overview to find the illustrations and their captions, e.g.
   `uv run python -c "from PIL import Image; im=Image.open(P); im.thumbnail((1000,1000)); im.save(OUT)"`, and view it.
2. For each caption, crop it **at full resolution** from the original scan (add a margin of ~40 px), enlarge it 2x
   (`Image.LANCZOS`), save it and view the crop. Long captions: crop line by line or in halves, so that each crop is no
   wider than ~1600 px before enlarging. Sideways captions: crop, then rotate to horizontal (`im.rotate(90 or -90,
   expand=True)`).
3. If a letter is still in doubt, crop just that word at 3-4x.

Save crops to `outputs/reviews/caption_audit/crops/<page_id>__c<k>.png` (k = caption number on the page, from 1). They
are kept as evidence. Make the directory if needed.

## What counts as a caption

Every piece of text that belongs to an illustration rather than to the running text: a title under a plate, the labels
under each photograph in a group ("Г-жа Павлова."), a line naming the scene, the work and its authors, and the
designer credit. Number the captions on a page in reading order: top to bottom, and left to right within a row. A
group of photo labels in one row may be one caption or several; give each label that sits under its own photograph its
own item.

The engraver's or photographer's signature inside the picture («Рис. М. Сескинъ», a studio name) is **not** caption
text. Report it separately in `signature` if you see it; do not put it in `text`.

## How to transcribe

Diplomatically, exactly as printed:

- Keep pre-reform letters: ъ ѣ і ѳ ѵ. Never modernise, never "correct" a spelling. If the print has an odd or wrong
  spelling, transcribe it as printed and say so in `note`. This source spells the same name several ways.
- Honorifics are printed letters: г. (one man), гг., г-жа, г-жи, г-нъ, в-ца, восп-ца, восп. They are never digits, but
  read what is there.
- Keep « » quotes, dashes (—), parentheses, abbreviations (бал., оп., муз., карт., д.) and ordinals (2-я, 1-й) as set.
  Watch for a final ъ against ь, і against и, ѣ against е, Ѳ against О or Іѳ, Ц against Щ: these are exactly the
  letters the machine confused.
- Keep line breaks as `\n`. A word hyphenated across a line is typed as printed (`Ава-\nнасьева`).
- French, Italian and Latin words in the caption are typed in Latin letters as printed, with accents.
- An unreadable letter or word: `[?]` for a letter, `[gap]` for more. Your best uncertain reading: `[?Петипа]`.

## What to return

Append one JSON object per page, one per line, to the output file named in your task
(`docs/eval/captions_audit_2026-11-30/readings/batch_NN.jsonl`):

```json
{"page_id": "review_1900-01_SP_ballet_p018", "captions": [
  {"k": 1, "where": "under the plate, centred", "text": "«Камарго», бал. Сенъ-Жоржа и М. Петипа.\nМарія Камарго (г-жа Леньяни).",
   "signature": "", "confidence": "high", "uncertain": [], "note": ""}
], "page_note": ""}
```

- `confidence`: high (you would stake the reading on it), medium, or low, for the caption as a whole.
- `uncertain`: the words you were not sure of, each as printed in `text`.
- `page_note`: anything the next person should know, such as "no caption on this page; the figure is a headpiece".

Work through every page in your batch. Do not skip a page because it looks hard; return low confidence instead.

## Notes added after the pilot (batch 01)

- **Labels under a group photograph**, set in staggered rows: number the upper row left to right, then the next row. The
  order is only for reference; the comparison does not depend on it.
- **Crops:** save the crop you actually read from. If you read a caption in pieces, save each piece
  (`<page_id>__c<k>a.png`, `…b.png`) rather than one re-made crop.
- **A figure with no caption** (a headpiece, tailpiece or vignette): no caption item; put any engraver's signature in
  `page_note`, quoted exactly («Грав: И. Ческій.»).
- Some later volumes (1902-03 onward) use a different italic face with „ “ quotes: transcribe the quotes as printed.
- **Several readers run at once.** Keep your scripts and scratch images in your own folder,
  `outputs/reviews/caption_audit/work/batch_NN/`, never in a shared scratchpad, and use file names that include the page
  id. Small bold credit lines under a plate («Рисунокъ художника …») are caption text: include them as the last line.
