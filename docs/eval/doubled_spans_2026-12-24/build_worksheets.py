"""Sort candidates.csv and write blind worksheets for the ones a structure does not explain.
GENUINE_BY_FORM: a role then its title («въ роли Ромео / («Ромео и…»), numbered names in a row («Смирнова 1-я, Смирнова
2-я»), a word split across lines («Сте-|пановъ, Пановъ»). Not read on the scan.
VERSE: opera pages whose quoted verse repeats each line's last word at the next line's start; read whole.
The rest: the doubled stretch is masked as ⟦ ? ⟧ and the reader types what is printed there."""
import csv, re
from pathlib import Path
HERE = Path(__file__).parent
rows = list(csv.DictReader(open(HERE / 'candidates.csv', encoding='utf-8')))
blocks = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
folio = {}
for r in csv.DictReader(open('outputs/reviews/merged_full/review_page.csv', encoding='utf-8')):
    folio[r['page_id']] = r.get('printed_folio') or r.get('folio') or ''
FORM = {'D001','D004','D008','D013','D014','D015','D016','D037','D039','D040',
        'D009','D010','D018','D032','D042','D043','D060','D062','D066','D071','D070'}
VERSE_PAGES = {'review_1894-95_MSK_opera_p009','review_1894-95_SP_opera_p010','review_1894-95_SP_opera_p015'}
sel = []
for r in rows:
    r['group'] = 'genuine_by_form' if r['cand_id'] in FORM else ('verse' if r['page_id'] in VERSE_PAGES else 'read')
    sel.append(r)
with open(HERE / 'triage.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['cand_id','group','page_id','block_id','n_words','doubled']); w.writeheader()
    for r in sel: w.writerow({k: r[k] for k in w.fieldnames})
read = [r for r in sel if r['group'] == 'read']
pages = sorted({r['page_id'] for r in read})
groups = [pages[i::3] for i in range(3)]
for g, pg in enumerate(groups, 1):
    L = [f'# Blind reading, doubled spans, worksheet {g}', '',
         'For each spot open the scan, find the passage from the text before and after, and type EXACTLY what is printed in',
         'place of ⟦ ? ⟧ (pre-1918 spelling as printed; keep printed line breaks as ⏎; if a word is printed twice, type it twice).',
         'Our text around the gap may itself be imperfect. ⏎ = line break in our text.', '']
    for r in read:
        if r['page_id'] not in pg: continue
        t = blocks[r['block_id']]['text']; s = t.index(r['doubled'])
        left = t[max(0, s - 70):s].replace('\n', '⏎'); right = t[s + len(r['doubled']):s + len(r['doubled']) + 50].replace('\n', '⏎')
        L += [f"### {r['cand_id']}", f"Scan: outputs/reviews/images/{r['page_id']}.jpg (printed page {folio.get(r['page_id'],'?')}).",
              '', f'> …{left} ⟦ ? ⟧ {right}…', '']
    if g == 1:
        L += ['## Verse quotations (read whole)', '']
        for pgid in sorted(VERSE_PAGES):
            bids = sorted({r['block_id'] for r in sel if r['page_id'] == pgid and r['group'] == 'verse'})
            for b in bids:
                first = blocks[b]['text'][:22].replace('\n', '⏎')
                L += [f'### VERSE {b}', f'Scan: outputs/reviews/images/{pgid}.jpg (printed page {folio.get(pgid,"?")}).',
                      f'The passage begins roughly «{first}…». Transcribe the whole quoted verse exactly as printed, one printed line per line.', '']
    (HERE / f'worksheet_{g}.md').write_text('\n'.join(L), encoding='utf-8')
    print(g, len(pg), 'pages', sum(r['page_id'] in pg for r in read), 'spots')
print({k: sum(r['group'] == k for r in sel) for k in ('genuine_by_form','verse','read')})
