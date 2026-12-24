"""Glued joins round 2 (RG 2026-12-24 "Yes, read them"): an honorific (г./гг./г-жа/г-жи) run straight into a name, plus
three joins round 1 could not see. Skips the two already read as printed glued (G25 «г-жиКрылова», G37 «г-жаЛень-»).
Reads production review_block.csv; writes spots.csv and worksheet.md here."""
import csv, re
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
SKIP = {('review_1896-97_MSK_ballet_p014__b006', 'г-жиКрылова'), ('review_1900-01_SP_ballet_p005__b005', 'г-жаЛень')}
EXTRA = [('review_1894-95_MSK_ballet_p006__b007', 'ивоспитанница', 1), ('review_1899-00_SP_ballet_p035__b005', 'conciliationPierrot', len('conciliation')),
         ('review_1899-00_SP_ballet_p035__b006', 'Кякштъ;г-жи', len('Кякштъ;'))]
rows = []
B = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
for bid, r in B.items():
    t = r['text'] or ''
    for m in re.finditer(r'(г-жи|г-жа|гг\.|г\.)([А-ЯѢІѲ][а-яѣіъ]+)', t):
        if (bid, m.group(0)[:len(m.group(1)) + 4]) in {(b, s[:len(s)]) for b, s in SKIP} or any(bid == b and t[m.start():].startswith(s) for b, s in SKIP): continue
        rows.append((bid, m.start(2)))
for bid, s, d in EXTRA:
    t = B[bid]['text']; assert t.count(s) == 1, s; rows.append((bid, t.index(s) + d))
out = []
for i, (bid, o) in enumerate(rows, 1):
    t = B[bid]['text']
    out.append({'spot': f'H{i:02d}', 'page_id': B[bid]['page_id'], 'block_id': bid, 'offset': o, 'left': t[max(0, o - 30):o], 'right': t[o:o + 25]})
with open(HERE / 'spots.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
L = ['# Glued joins round 2 — worksheet', '', 'For each spot say what the PRINT has at ⟦|⟧: `space`, `linebreak` (second word starts a new',
     'printed line), `none` (printed glued), or `other` (describe). ⏎ = a stored line break.', '']
for r in out:
    L += [f"### {r['spot']}", f"Scan: outputs/reviews/images/{r['page_id']}.jpg", '> ' + (r['left'] + '⟦|⟧' + r['right']).replace('\n', '⏎'), '']
(HERE / 'worksheet.md').write_text('\n'.join(L), encoding='utf-8')
print(len(out), 'spots'); [print(r['spot'], r['block_id'][7:], repr(r['left'][-12:] + '|' + r['right'][:12])) for r in out]
