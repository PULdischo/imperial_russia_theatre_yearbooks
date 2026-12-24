"""Words glued without a space in the review text (RG 2026-12-24 "Yes, read them"). Every lower-case letter (with an
optional , or ;) run straight into a capitalised word, verse blocks left out (fixed separately). Reads production
review_block.csv; writes spots.csv and worksheet.md (the join marked ⟦|⟧) here."""
import csv, re
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
pat = re.compile(r'([а-яѣіъьй][,;]?)([А-ЯѢІѲ][а-яѣіъ])')
rows = []
for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8')):
    if r['block_type'] == 'verse': continue
    for fld in ('text',):
        t = r[fld] or ''
        for m in pat.finditer(t):
            j = m.start(2)
            rows.append({'spot': '', 'page_id': r['page_id'], 'block_id': r['block_id'], 'offset': j,
                         'left': t[max(0, j - 30):j], 'right': t[j:j + 25]})
for i, r in enumerate(rows, 1): r['spot'] = f'G{i:02d}'
with open(HERE / 'spots.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
folio = {}
for r in csv.DictReader(open('outputs/reviews/merged_full/review_page.csv', encoding='utf-8')) if Path('outputs/reviews/merged_full/review_page.csv').exists() else []:
    folio[r.get('page_id')] = r.get('printed_folio') or r.get('printed_page') or ''
L = ['# Glued joins — blind worksheet', '',
     'For each spot, find the passage on the scan and say what the PRINT has at ⟦|⟧, between the two words: a space,',
     'a line break (the second word starts a new printed line), nothing at all (printed glued), or something else',
     '(a letter, punctuation). Also note if the words either side differ from the print. ⏎ = a stored line break.', '']
for r in rows:
    L += [f"### {r['spot']}", f"Scan: outputs/reviews/images/{r['page_id']}.jpg (full-size: the matching page in pdf/Reviews_Season/*.pdf)",
          '> ' + (r['left'] + '⟦|⟧' + r['right']).replace('\n', '⏎'), '']
(HERE / 'worksheet.md').write_text('\n'.join(L), encoding='utf-8')
print(len(rows), 'spots')
