"""«5-й» ordinals that print 3 (README "Readings"): one text rule per spot, F10 included once RG read it as 3 (rg_readings.csv: F09, F10, F21, F24-F26 read by RG).
Each find is the spot plus just enough of its own context to be unique on its page (text and caption_text),
must match exactly once now and must not survive its own replace. RG 2026-12-24: "Yes, draft them".
Writes proposed_text_corrections.csv here."""
import csv, re
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
B = list(csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8')))
S = {r['spot']: r for r in csv.DictReader(open(HERE / 'spots.csv', encoding='utf-8'))}
A = {}
for n in (1, 2):
    A.update({r['spot']: r for r in csv.DictReader(open(HERE / f'answers_{n}.csv', encoding='utf-8'))})
EV = ('«5-й» ordinals check {spot} (docs/eval/ordinal_five_2026-12-24/README.md): prints «{fig}», a flat-topped '
      'old-style 3; read blind on the scan by a Claude helper ({conf}), checked by Claude. RG 2026-12-24: "Yes, draft them", then "Yes, apply them".')
def page_count(scope, s):
    return sum((b[f] or '').count(s) for b in B if b['page_id'] == scope for f in ('text', 'caption_text'))
rows = []
RG = {r['spot']: r for r in csv.DictReader(open(HERE / 'rg_readings.csv', encoding='utf-8'))}   # RG's own readings win
for k in sorted(S):
    s, a = S[k], dict(A[k])
    if k in RG:
        a['confidence'] = (f"RG read «{RG[k]['rg_reading']}» on the crop; the helper read «{a['printed_figure']}», "
                           f"{a['confidence']} confidence")
        a['printed_figure'] = RG[k]['rg_reading']
    assert a['printed_figure'].startswith('3'), k
    blk = next(b for b in B if b['block_id'] == s['block_id'])
    t = blk[s['field']]
    pr = s['printed'].replace('⏎', '\n')
    ctx = s['context'].replace('⏎', '\n')
    i = ctx.index(pr); j = i + len(pr)
    five = i + pr.rindex('5')                     # the figure, in ctx
    l, r = i, j
    while True:
        find = ctx[l:r]
        if find in t and page_count(s['page_id'], find) == 1: break
        l = max(0, l - 1); r = min(len(ctx), r + 1)
        assert (l, r) != (0, len(ctx)) or page_count(s['page_id'], ctx) == 1, k
    rep = find[:five - l] + '3' + find[five - l + 1:]
    assert find not in rep
    rows.append([find, rep, s['page_id'], 1, EV.format(spot=k, fig=a['printed_figure'], conf=a['confidence'] if k in RG else a['confidence'] + ' confidence')])
# no two rules may overlap the same text
for x in rows:
    for y in rows:
        if x is not y and x[2] == y[2]: assert x[0] not in y[0] and x[0] not in y[1], (x[0], y[0])
with open(HERE / 'proposed_text_corrections.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['find', 'replace', 'scope_page_prefix', 'expected', 'evidence'])
    w.writerows(rows)
print(len(rows), 'rules')
for x in rows: print(x[2][7:], repr(x[0]), '->', repr(x[1]))
