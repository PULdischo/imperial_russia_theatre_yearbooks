"""Draft the corrections for the 10 act/scene markers (RG 2026-12-24 "Yes, draft them").

Six dropped headings: the list item that follows becomes a paragraph headed by the marker, with its number written in the
text («Въ 1-мъ дѣйствіи: 1) «Entrée»…»), the inline form the surviving headings already have (1893-94 SP p016 b009-b011).
Done with block field edits (text, enumerator, block_type), each checked against the block's current value.
Two run-on markers and two 3/5 misreads: find/replace rules.
Writes proposed_field_edits.csv and proposed_text_corrections.csv here; touches nothing else."""
import csv
from pathlib import Path
HERE = Path(__file__).parent
rows = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
EV = ("Act/scene marker count 2026-12-24 (docs/eval/act_scene_markers_2026-12-24/README.md): printed «{m}» {where} is "
      "missing from the stored text; read on the scan by a Claude helper and checked on a crop by Claude. RG approval pending.")
HEAD = [  # block_id, heading as printed (line breaks as printed), joiner between heading and number, where
    ('review_1893-94_MSK_ballet_p010__b007', 'Въ 1-мъ дѣйствіи:', ' ', 'p. 374, before item 1'),
    ('review_1893-94_SP_ballet_p016__b005', 'Въ 1-мъ дѣйствіи, въ 1-й картинѣ:', ' ', 'p. 246, before item 1'),
    ('review_1894-95_SP_ballet_p003__b004', 'Въ 1-й картинѣ 1-го дѣйствія:', '\n', 'p. 197, own line before item 1'),
    ('review_1899-00_SP_ballet_p004__b004', 'Въ первомъ\nдѣйствіи:', '\n', 'p. 90, own lines before item 1 (narrow column)'),
    ('review_1899-00_SP_ballet_p035__b002', 'Во 2-мъ актѣ:', '\n', 'p. 113, own line between items 5 and 6 (narrow column)'),
    ('review_1902-03_SP_ballet_p009__b001', 'Театральнаго училища.—Дѣйствіе II, картина 2-я.', '\n',
     'p. 151, page-top line ending the previous page\'s sentence, before item 12 (with the two words «Театральнаго училища.» that the marker runs on from)'),
]
fe = []
for bid, head, join, where in HEAD:
    r = rows[bid]
    assert r['block_type'] == 'enumerated_list' and r['enumerator'], bid
    new_text = f"{head}{join}{r['enumerator']} {r['text']}"
    ev = EV.format(m=head.replace('\n', ' '), where=where)
    fe += [{'block_id': bid, 'field': 'text', 'old_value': r['text'], 'new_value': new_text, 'evidence': ev},
           {'block_id': bid, 'field': 'enumerator', 'old_value': r['enumerator'], 'new_value': '', 'evidence': ev},
           {'block_id': bid, 'field': 'block_type', 'old_value': 'enumerated_list', 'new_value': 'paragraph', 'evidence': ev}]
with open(HERE / 'proposed_field_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['block_id', 'field', 'old_value', 'new_value', 'evidence']); w.writeheader(); w.writerows(fe)
TC = [
    ('О. Преображенская и всѣ участвующіе.', 'О. Преображенская и всѣ участвующіе.—Дѣйствіе III, картина 3-я.',
     'review_1902-03_SP_ballet_p009', '—Дѣйствіе III, картина 3-я.', 'p. 151, ending item 26 (gold page 02)'),
    ('Прѣсниковъ и Киселевъ.', 'Прѣсниковъ и Киселевъ.—Картина 4-я.', 'review_1902-03_SP_ballet_p009', '—Картина 4-я.',
     'p. 151, ending item 27 (gold page 02)'),
    ('5-я картина. „Мельницы“', '3-я картина. „Мельницы“', 'review_1901-02_SP_ballet_p028', '3-я картина',
     'p. 194 (stored «5-я»: the flat-topped 3 of this face; a true «5-я» on the same page shows the flag)'),
    ('Дѣйствіе 5-е. Картина 4-я', 'Дѣйствіе 3-е. Картина 4-я', 'review_1901-02_SP_ballet_p028', 'Дѣйствіе 3-е',
     'p. 194 (stored «5-е»: the flat-topped 3 of this face)'),
]
blocks_on = lambda pg: [r for r in rows.values() if r['page_id'] == pg]
with open(HERE / 'proposed_text_corrections.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['find', 'replace', 'scope_page_prefix', 'expected', 'evidence'])
    for find, repl, pg, m, where in TC:
        n = sum((r['text'] or '').count(find) + (r['caption_text'] or '').count(find) for r in blocks_on(pg))
        assert n == 1 and find not in repl.replace(find, '', 1), (find, n)
        ev = (EV.format(m=m, where=where) if 'Дѣйствіе III' in repl or 'Картина 4-я.' in repl and 'Киселевъ' in repl
              else f"Act/scene marker count 2026-12-24 (docs/eval/act_scene_markers_2026-12-24/README.md): printed «{m}» {where}; read on the scan by a Claude helper and checked on a zoomed crop by Claude. RG approval pending.")
        w.writerow([find, repl, pg, n, ev])
print(len(fe), 'field edits;', len(TC), 'text rules')
for e in fe[::3]: print(repr(e['new_value'][:90]))
