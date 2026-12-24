"""Glued joins round 3 (README): 18 separators the print has, read on the scans by a Claude helper and checked by Claude
on the crops. Line breaks are restored as the block's own line break where it keeps its printed lines, else a space;
spaces as a space. J04 «Роливъэтомъ» (RG: "Set solid") and J15 «съума» are printed solid and stay; J14 «предлагаетъ»
stays (RG: "Broken «е»"). One field edit per block. RG 2026-12-24: "search for the missed glued joins".
Writes proposed_field_edits.csv here; --apply appends it to docs/eval/review_block_field_edits.csv (bytes, CRLF kept)."""
import csv, sys
from pathlib import Path
csv.field_size_limit(10**9)
HERE = Path(__file__).parent
LIVE = Path('docs/eval/review_block_field_edits.csv')
B = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
# (spot, stored glued string, left part, kind)
J = [('J01', 'Въдеревнѣ', 'Въ', 'space'), ('J02', 'сънея', 'съ', 'space'), ('J03', 'дитъна', 'дитъ', 'space'),
     ('J05', 'Вътанцахъ', 'Въ', 'space'), ('J06', 'ипроч', 'и', 'space'),
     ('J07', 'Редриковъсидитъ', 'Редриковъ', 'linebreak'), ('J08', 'своегосына', 'своего', 'linebreak'),
     ('J09', 'предательствомъокаяннымъ', 'предательствомъ', 'linebreak'), ('J10', 'объявляетъгрозящую', 'объявляетъ', 'linebreak'),
     ('J11', 'асамъ', 'а', 'linebreak'), ('J12', 'Въэто', 'Въ', 'linebreak'), ('J13', 'иблагодаритъ', 'и', 'linebreak'),
     ('J14', 'онапредлагаетъ', 'она', 'linebreak'),
     ('K01', 'Ростовѣ;въ', 'Ростовѣ;', 'linebreak'), ('K02', 'Николай,которые', 'Николай,', 'linebreak'),
     ('K03', 'своемуотцу', 'своему', 'linebreak'), ('K04', 'марша,возвѣщающаго', 'марша,', 'linebreak'),
     ('K05', 'laReine', 'la', 'linebreak'), ('K06', 'спускаетсясъ', 'спускается', 'linebreak')]
EV = ('Glued joins round 3, 2026-12-24 (docs/eval/glued_joins_2026-12-24/round3/README.md): {what}; read on the scan by a '
      'Claude helper, checked by Claude on the crops. RG 2026-12-24: "search for the missed glued joins".')
blocks = {}
for spot, s, left, kind in J:
    hits = [b for b, r in B.items() if s in (r['text'] or '')]
    assert len(hits) == 1, (spot, hits)
    blocks.setdefault(hits[0], []).append((spot, s, left, kind))
live = list(csv.DictReader(open(LIVE, encoding='utf-8')))
rows = []
for bid, js in sorted(blocks.items()):
    assert not [r for r in live if r['block_id'] == bid and r['field'] == 'text'], bid
    old = B[bid]['text']; new = old; what = []
    for spot, s, left, kind in js:
        assert new.count(s) == 1, (bid, s)
        sep = ' ' if kind == 'space' else ('\n' if '\n' in old else ' ')
        new = new.replace(s, left + sep + s[len(left):]); what.append(f'{spot} {kind}')
    assert new.replace('\n', '').replace(' ', '') == old.replace('\n', '').replace(' ', '')
    rows.append([bid, 'text', old, new, EV.format(what=', '.join(what))])
with open(HERE / 'proposed_field_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['block_id', 'field', 'old_value', 'new_value', 'evidence']); w.writerows(rows)
print(len(rows), 'blocks,', sum(len(v) for v in blocks.values()), 'separators')
for r in rows: print(' ', r[0][7:], r[4][90:160])
if '--apply' in sys.argv:
    s = LIVE.read_bytes().decode('utf-8'); assert s.endswith('\r\n')
    s += (HERE / 'proposed_field_edits.csv').read_bytes().decode('utf-8').split('\r\n', 1)[1]
    LIVE.write_bytes(s.encode('utf-8'))
    print('applied; rows', len(list(csv.DictReader(open(LIVE, encoding='utf-8')))))
