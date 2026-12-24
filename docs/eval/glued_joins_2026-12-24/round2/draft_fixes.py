"""Glued joins round 2 (README): separators where the print has them (H02, H03, H08, H10-H12 line breaks; H01 and H05
spaces, H01 by RG's reading), plus two stored slips read on the crop: «Марсельи» → «Марселльи» (H04's block) and the
space we added in «Гиллертъ; офи-» (print «Гиллертъ;офи-», H07). H04, H06, H07, H09 are printed glued (H04 by RG's
reading) and stay. Every edit is a new row appended to the live file. Blocks that already have a round-1 text edit get
a chained row whose old_value is that row's new_value (the applier takes chains since 2026-12-24, RG "Change the
applier"). RG 2026-12-24: "Yes, read them".
Writes proposed_new_field_edits.csv here; --apply also appends it to the live file (bytes, line endings kept)."""
import csv, io, sys, collections
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
LIVE = Path('docs/eval/review_block_field_edits.csv')
B = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
S = {r['spot']: r for r in csv.DictReader(open(HERE / 'spots.csv', encoding='utf-8'))}
A = {r['spot']: r for r in csv.DictReader(open(HERE / 'answers.csv', encoding='utf-8'))}
RG = {r['spot']: r for r in csv.DictReader(open(HERE / 'rg_readings.csv', encoding='utf-8'))}
join = {k: (RG[k]['rg_reading'] if k in RG else A[k]['print_join']) for k in S}
ins = collections.defaultdict(list)
for k, s in S.items():
    if join[k] in ('linebreak', 'space'): ins[s['block_id']].append((int(s['offset']), join[k], k))
SLIPS = {'review_1899-00_MSK_all_p006__b004': [('Марсельи', 'Марселльи')],
         'review_1899-00_SP_ballet_p010__b003': [('Гиллертъ; офи', 'Гиллертъ;офи')]}
EV = ('Glued joins round 2, 2026-12-24 (docs/eval/glued_joins_2026-12-24/round2/README.md): {what}; read on the scan by a '
      'Claude helper, checked by Claude on the crops{rg}. RG 2026-12-24: "Yes, read them".')
def fix(bid):
    old = B[bid]['text']; new = old; what = []; rg = ''
    for o, kind, k in sorted(ins.get(bid, []), reverse=True):
        sep = ' ' if kind == 'space' else ('\n' if '\n' in old else ' ')
        assert new[o - 1] not in ' \n' and new[o] not in ' \n', (bid, k)
        new = new[:o] + sep + new[o:]; what.append(f'{k} {kind}')
        if k in RG: rg = f'; {k} read by RG on the crop'
    for a, b in SLIPS.get(bid, []):
        assert new.count(a) == 1, (bid, a); new = new.replace(a, b); what.append(f'«{a}» → «{b}» as printed')
    return old, new, ', '.join(sorted(what)), rg
live_rows = list(csv.DictReader(open(LIVE, encoding='utf-8')))
blocks = sorted(set(ins) | set(SLIPS))
new_rows = []
for bid in blocks:
    old, new, what, rg = fix(bid)
    have = [r for r in live_rows if r['block_id'] == bid and r['field'] == 'text']
    assert len(have) <= 1
    if have:
        assert have[0]['new_value'] == old, bid          # the round-1 row is what production holds
        what += '; chained after the round-1 row for this block'
    new_rows.append([bid, 'text', old, new, EV.format(what=what, rg=rg)])
with open(HERE / 'proposed_new_field_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['block_id', 'field', 'old_value', 'new_value', 'evidence']); w.writerows(new_rows)
print(len(new_rows), 'new rows')
for r in new_rows: print('NEW ', r[0][7:], r[4][90:200])
if '--apply' in sys.argv:
    s = LIVE.read_bytes().decode('utf-8')
    assert s.endswith('\r\n')
    s += (HERE / 'proposed_new_field_edits.csv').read_bytes().decode('utf-8').split('\r\n', 1)[1]
    LIVE.write_bytes(s.encode('utf-8'))
    rows = list(csv.DictReader(open(LIVE, encoding='utf-8')))
    print('applied; rows', len(rows))
