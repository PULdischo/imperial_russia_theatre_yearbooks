# Instructions for caption second readers

Two transcriptions of a figure caption in the *Ежегодникъ Императорскихъ театровъ* disagree at one spot. You settle what
the **print** says there. You are shown the caption around the spot with the disputed words masked as ⟦ ? ⟧; you are not
told either version, and must not look for them (do not open `outputs/full_run`, `outputs/reviews/*parsed*`,
`merged_full`, any `.csv` or `.duckdb`, the `readings/` folder, or anything under `docs/` except your worksheet and these
instructions).

## How to read an item

1. Open the scan named in the item. Find the caption (the caption number counts captions on the page in reading order:
   top to bottom, left to right). Making a small overview first helps:
   `uv run python -c "from PIL import Image; im=Image.open(P); im.thumbnail((1000,1000)); im.save(OUT)"`.
2. Crop the caption line holding the spot **at full resolution**, enlarge it 3x (`Image.LANCZOS`), and view it. Crop the
   word itself at 4-6x if any letter is in doubt. Sideways captions: rotate the crop.
3. Type exactly what is printed in the masked spot, between the given left and right context. The spot may hold one
   word, several, or **nothing** (the context runs on directly): then answer `∅`.

Save the crop you decided from as `outputs/reviews/caption_audit/second/<item>.png`, and keep scripts and scratch files in
`outputs/reviews/caption_audit/work/second_NN/` (NN = your worksheet number). Other readers run at the same time.

## How to transcribe

Diplomatically, as printed: pre-reform letters (ъ ѣ і ѳ ѵ) kept; never modernise or correct a spelling; honorifics are
printed letters (г., гг., г-жа, г-жи, г-нъ, в-ца, восп-ца); Latin-letter words as printed, with accents; punctuation
attached to the word as printed. Watch especially: final ъ against ь, і against и, ѣ against е, Ѳ against О, Ц against Щ,
г against 1 or і, н against п or и, д against л. Worn or broken type: type the letter the type was meant to be, and say
what it looks like in `note`. A genuine misprint (the wrong letter cleanly printed): type it as printed and say so.

## What to return

Write a CSV with a header line, one row per item, to the file named in your task
(`docs/eval/captions_audit_2026-11-30/second_read/answers_NN.csv`), using Python's `csv` module:

```
item,printed,confidence,note
S0001,∅,high,"the line runs straight on to «(«Приключенія»"
S0002,г-жа,high,
```

- `confidence`: high, medium or low.
- `note`: anything the next person needs, especially if the context shown does not match what you see (wrong caption,
  wrong page, text that is not a caption at all).

Answer every item. Return low confidence rather than skipping.
