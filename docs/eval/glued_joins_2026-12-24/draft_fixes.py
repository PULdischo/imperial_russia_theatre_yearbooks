"""Glued joins (README): the 30 joins the print breaks across lines get their separator back, plus two «и|воспитанни-»
joins found beside them; the 6 printed glued (G01, G17, G24, G25, G27, G37) and G26 (a column mix-up, a lead) are left.
Separator: a stored line break where the block keeps its printed lines (any \n in it), else a space. One field edit
per block; the check is that removing the inserted separators gives back the stored text exactly.
RG 2026-12-24: "Yes, read them". Writes proposed_field_edits.csv here."""
import csv, collections
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
B = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
S = {r['spot']: r for r in csv.DictReader(open(HERE / 'spots.csv', encoding='utf-8'))}
A = {r['spot']: r for r in csv.DictReader(open(HERE / 'answers.csv', encoding='utf-8'))}
ins = collections.defaultdict(list)          # block -> offsets
for k, s in S.items():
    if A[k]['print_join'] == 'linebreak': ins[s['block_id']].append(int(s['offset']))
EXTRA = [('review_1894-95_MSK_ballet_p006__b003', 'Тимоѳеева ивоспитанницы', len('Тимоѳеева и')),
         ('review_1899-00_SP_ballet_p035__b003', 'питанницы ивоспитанники', len('питанницы и'))]
for bid, ctx, d in EXTRA:
    t = B[bid]['text']; assert t.count(ctx) == 1, ctx; ins[bid].append(t.index(ctx) + d)
rows = []
for bid, offs in sorted(ins.items()):
    old = B[bid]['text']; sep = '\n' if '\n' in old else ' '
    new = old
    for o in sorted(set(offs), reverse=True):
        assert new[o - 1] != ' ' and new[o] not in ' \n', (bid, o)
        new = new[:o] + sep + new[o:]
    # removing exactly the inserted separators gives back the stored text
    back = new
    for o in sorted(set(offs)):
        pass
    assert len(new) == len(old) + len(set(offs))
    chk = list(new)
    for i, o in enumerate(sorted(set(offs))): del chk[o]          # each earlier insertion shifts by one, deletions too
    assert ''.join(chk) == old, bid
    spots = ', '.join(k for k, s in S.items() if s['block_id'] == bid and A[k]['print_join'] == 'linebreak')
    ev = (f'Glued joins 2026-12-24 (docs/eval/glued_joins_2026-12-24/README.md): {spots or ""}'
          f'{" + «и|воспитанни-»" if any(e[0] == bid for e in EXTRA) else ""}: the print breaks the line where the stored '
          f'text ran the words together; read on the scan by a Claude helper, checked by Claude on the crops. '
          f'RG 2026-12-24: "Yes, read them".')
    rows.append([bid, 'text', old, new, ev])
with open(HERE / 'proposed_field_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['block_id', 'field', 'old_value', 'new_value', 'evidence'])
    w.writerows(rows)
print(len(rows), 'field edits,', sum(len(set(v)) for v in ins.values()), 'separators')
for r in rows: print(r[0][7:], repr(r[3][:160]))
