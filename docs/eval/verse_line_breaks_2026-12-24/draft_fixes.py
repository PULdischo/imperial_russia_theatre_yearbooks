"""Verse line breaks (2026-12-24): field edits giving six verse blocks their printed lines.
Readings: readings.csv (read blind on the scans by a Claude helper), every line checked by Claude on the crops.
Letters may change only where the crop shows a stored slip (LETTER_FIXES); the helper's «вдосталь» is kept as
printed «вдостоль». Writes proposed_field_edits.csv. RG 2026-12-24: "and then fix these"."""
import csv, re, pathlib
csv.field_size_limit(10**9)
HERE = pathlib.Path(__file__).parent
B = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
READ = {r['block_id']: r for r in csv.DictReader(open(HERE / 'readings.csv', encoding='utf-8'))}
KEEP = {'review_1894-95_MSK_opera_p017__b002': [('вдосталь', 'вдостоль')]}   # print has «вдостоль»
# stored slip -> printed, all checked by Claude on the crops
LETTER_FIXES = {
 'review_1894-95_MSK_opera_p017__b002': [('воеводъ', 'воеводѣ'), ('Ростовъ свижусь', 'Ростовѣ свижусь')],
 'review_1894-95_SP_opera_p008__b002': [('Придеть', 'Придетъ'), ('Соединить', 'Соединитъ'), ('Осеній', 'Осенній')],
 'review_1894-95_SP_opera_p011__b005': [('кровь!', 'кровъ!')],
 'review_1903-04_MSK_ballet_p008__b001': [('простофилья', 'простофиля'), ('Помутилось ', 'Помутилося '),
     ('Смилуясь', 'Смилуйся'), ('просить', 'проситъ'), ('свѣть', 'свѣтъ')],
}
L = lambda s: re.sub(r'[^\wѣіѳъ]', '', s.lower())
rows = []
for bid, r in READ.items():
    old = B[bid]['text']
    new = r['printed'].replace('⏎', '\n')
    for a, b in KEEP.get(bid, []): new = new.replace(a, b)
    exp = old
    for a, b in LETTER_FIXES.get(bid, []):
        assert a in exp, (bid, a); exp = exp.replace(a, b)
    assert L(exp) == L(new), (bid, L(exp), L(new))         # letters = stored + checked slips only
    assert new != old and '\n' in new
    fixes = '; '.join(f'«{a.strip()}» -> «{b.strip()}»' for a, b in LETTER_FIXES.get(bid, []))
    ev = (f'Verse line breaks 2026-12-24 (docs/eval/verse_line_breaks_2026-12-24/): {r["n_lines"]} printed lines stood '
          'glued without breaks; read blind on the scan by a Claude helper, checked by Claude on the crop'
          + (f'; stored slips corrected on the crop: {fixes}' if fixes else '') + '. RG 2026-12-24: "and then fix these".')
    rows.append([bid, 'text', old, new, ev])
with open(HERE / 'proposed_field_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['block_id', 'field', 'old_value', 'new_value', 'evidence'])
    w.writerows(rows)
print(len(rows), 'field edits')
# keyed rows that quote these blocks
for fn in ['docs/eval/review_work_mention_links.csv', 'docs/eval/review_work_unlinked_reasons.csv']:
    t = open(fn, encoding='utf-8').read()
    for bid in READ:
        for frag in [ln for ln in READ[bid]['printed'].split('⏎') if len(ln) > 12]:
            if frag[:12] in t: print('KEYED?', fn, bid, frag[:30])

# reason rows whose surface quotes the glued «рыбка» text: re-key to the surface the fixed text yields (\n -> space)
REKEY = {
 'Не печалься, ступай себѣ съ Богомъ!Такъ и быть: изба вамъ ужъ будетъ':
   'Не печалься, ступай себѣ съ Богомъ! Такъ и быть: изба вамъ ужъ будетъ',
 'Смилуясь, государыня рыбка!Еще пуще старуха бранится,Не даетъ старику мнѣ покою:Избу просить сварливая баба':
   'Смилуйся, государыня рыбка! Еще пуще старуха бранится, Не даетъ старику мнѣ покою: Избу проситъ сварливая баба',
 'Не печалься, ступай себѣ съ Богомъ!Будетъ вамъ новое корыто':
   'Не печалься, ступай себѣ съ Богомъ! Будетъ вамъ новое корыто',
}
new8 = {r[0]: r[3] for r in rows}['review_1903-04_MSK_ballet_p008__b001'].replace('\n', ' ')
with open(HERE / 'proposed_reason_rekeys.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['block_id', 'old_surface', 'new_surface'])
    for a, b in REKEY.items():
        assert new8.count(b) == 1, b
        w.writerow(['review_1903-04_MSK_ballet_p008__b001', a, b])
print(len(REKEY), 'reason re-keys')
