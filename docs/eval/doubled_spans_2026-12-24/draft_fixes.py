"""Draft corrections for the 13 doubled-span slips and the 4 verse blocks (RG 2026-12-24 "Yes, draft them").
Text rules: the stored double collapses to the printed form; where the print hyphenates the word at a line end
(«кинжала-⏎ми»), the hyphen and line break are restored as printed, as elsewhere in the stored text.
Verse blocks: block field edits replacing the text with the printed lines; the new text must carry exactly the stored
letters once the repeated line-start words are dropped (checked below). Every rule matches once and does not survive
its own replace. Writes proposed_text_corrections.csv and proposed_field_edits.csv here. RG approval pending."""
import csv, re
from pathlib import Path
HERE = Path(__file__).parent
B = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
EV = 'Doubles sweep {c} (docs/eval/doubled_spans_2026-12-24/README.md): {w}; read blind on the scan by a Claude helper, checked by Claude on the crop. RG approval pending.'
RULES = [  # cand, find, replace, page, what
    ('D005', 'отвергла!»—восклицаетъ\nотвергла!»—восклицаетъ', 'отвер-\nгла!»—восклицаетъ', 'review_1892-93_SP_opera_p006', 'prints «отвер-⏎гла!»—» once'),
    ('D011', 'сосѣдка—воспитанница\nсосѣдка—воспитанница', 'сосѣдка—воспитан-\nница', 'review_1893-94_SP_ballet_p014', 'prints «сосѣдка—воспитан-⏎ница» once'),
    ('D017', '«Подвязки»— «Подвязки»— лицо', '«Подвязки»—\nлицо', 'review_1893-94_SP_opera_p034', 'prints «„Подвязки» —⏎лицо» once'),
    ('D019', '1894—1895 1894—1895 1894—1895', '1894—1895', 'review_1894-95_SP_ballet_p000', 'prints «сезона 1894 — 1895 гг.» once'),
    ('D025', 'писаря» писаря»', 'писаря»', 'review_1894-95_SP_opera_p006', 'p. 172 opens «писаря» (декорація…» once'),
    ('D049', 'Глоккера!\nГлоккера!', 'Глок-\nкера!', 'review_1901-02_MSK_ballet_p000', 'prints «Глок-⏎кера!» once'),
    ('D050', 'пера“.—„Да пера“.—„Да', 'пера“.—„Да', 'review_1901-02_MSK_ballet_p000', 'prints «пера“.—„Да развѣ» once'),
    ('D052', 'кинжалами—г-жа\nкинжалами—г-жа', 'кинжала-\nми—г-жа', 'review_1901-02_SP_ballet_p027', 'prints «к и н ж а л а -⏎ми—г-жа» once (letterspaced)'),
    ('D055', '(Сквозникъ-Дмухановскій)\n(Сквозникъ-Дмухановскій)', '(Сквозникъ-\nДмухановскій)', 'review_1902-03_MSK_opera_p015', 'prints «(Сквозникъ-⏎Дмухановскій)» once'),
    ('D056', '(пост. г. Горскимъ)\nГорскимъ) г-жа', '(пост. г. Гор-\nскимъ) г-жа', 'review_1902-03_MSK_opera_p015', 'prints «(пост. г. Гор-⏎скимъ)» once (Танецъ Анитры)'),
    ('D057', '(пост. г. Горскимъ)—г-жа\nГорскимъ)—г-жа', '(пост. г. Гор-\nскимъ)—г-жа', 'review_1902-03_MSK_opera_p015', 'prints «(пост. г. Гор-⏎скимъ)—г-жа» once (Танецъ маріонетокъ)'),
    ('D063-64', 'Ураковой(фея) Ураковой(фея) и г-жей Виль(бабочка), Виль(бабочка),', 'Ураковой (фея) и г-жей Виль (бабочка),', 'review_1903-04_SP_ballet_p002', 'prints «Ураковой (фея) и г-жей Виль (бабочка),» once each, a space before each bracket'),
]
with open(HERE / 'proposed_text_corrections.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['find', 'replace', 'scope_page_prefix', 'expected', 'evidence'])
    for c, find, rep, pg, what in RULES:
        n = sum(b['text'].count(find) for b in B.values() if b['page_id'] == pg)
        assert n == 1, (c, n)
        assert find not in rep, c
        w.writerow([find, rep, pg, 1, EV.format(c=c, w=what)])
# verse: printed lines from readings.csv (⏎ = line break); the side-find rule «мукою» -> «мукой» runs first
read = {r['block_id']: r for r in csv.DictReader(open(HERE / 'readings.csv', encoding='utf-8')) if r['cand_id'].startswith('VERSE')}
letters = lambda s: re.sub(r'[^\w]', '', s)
with open(HERE / 'proposed_field_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['block_id', 'field', 'old_value', 'new_value', 'evidence'])
    for bid, r in read.items():
        old = B[bid]['text'].replace('страшною мукою....', 'страшною мукой....')
        new = r['printed'].replace('⏎', '\n')
        lines = old.split('\n'); dedup = lines[0]
        for prev, ln in zip(lines, lines[1:]):
            tail = prev.split(' ')[-1]
            dedup += ' ' + (ln[len(tail):] if tail and ln.startswith(tail) and re.search(r'.[А-ЯѢІѲ]', tail) else ln)
        assert letters(dedup) == letters(new), (bid, letters(dedup)[:80], letters(new)[:80])
        w.writerow([bid, 'text', old, new, EV.format(c='verse ' + bid.split('__')[0][7:],
                    w='each printed line stood glued to the line before and repeated at its own start; the print has plain lines')])
print(len(RULES), 'rules;', len(read), 'verse field edits')

# keyed rows in docs/eval/review_work_unlinked_reasons.csv: «Да пера» was a quote made by the D050 repetition (removed);
# the «На вершину Глоккера…» quote loses its repeated «Глоккера!» (re-keyed; reason unchanged)
reasons = list(csv.DictReader(open('docs/eval/review_work_unlinked_reasons.csv', encoding='utf-8')))
BID = 'review_1901-02_MSK_ballet_p000__b004'
EDITS = [(BID, 'Да пера', '', 'remove: the quote existed only through the D050 repetition («пера“.—„Да пера“.—„Да»)'),
         (BID, 'На вершину Глоккера! Глоккера! отвѣчаетъ Францъ: — на моей шляпѣ нѣтъ еще ни одного орлинаго пера',
          'На вершину Глоккера! отвѣчаетъ Францъ: — на моей шляпѣ нѣтъ еще ни одного орлинаго пера', 're-key: surface after D049')]
with open(HERE / 'proposed_reason_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['block_id', 'surface_old', 'surface_new', 'what'])
    for bid, old, new, what in EDITS:
        assert sum(r['block_id'] == bid and r['surface'] == old for r in reasons) == 1, old
        w.writerow([bid, old, new, what])
print(len(EDITS), 'unlinked-reason edits (new empty = remove)')
