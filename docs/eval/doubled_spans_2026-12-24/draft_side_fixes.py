"""Side finds of the doubles sweep (README "Side finds"), RG 2026-12-24 "then fix these": text rules plus one re-keyed
unlinked-reason row. Every rule must match its expected count on its page now and must not survive its own replace.
Writes proposed_side_text_corrections.csv and proposed_side_reason_rekeys.csv here."""
import csv
from pathlib import Path
HERE = Path(__file__).parent
B = list(csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8')))
EV = ('Doubles sweep side find (docs/eval/doubled_spans_2026-12-24/README.md): {w}; read on the scan by a Claude helper and '
      'checked by Claude on the crop. RG 2026-12-24: ""then fix these"".')
RULES = [  # find, replace, scope page, expected, what
    ('Легатъ 5-й', 'Легатъ 3-й', 'review_1900-01_SP_ballet_p021', 2, 'f. 174 prints «Легатъ 3-й» twice (де-Бріенъ, рыбакъ), flat-topped old-style 3'),
    ('Легатъ 5-й', 'Легатъ 3-й', 'review_1900-01_SP_ballet_p030', 1, 'prints «Вестрисъ—г. Легатъ 3-й», flat-topped 3'),
    ('Легатъ 5-й', 'Легатъ 3-й', 'review_1900-01_SP_ballet_p031', 1, 'prints «Тритонъ — г. Легатъ 3-й», same figure as the page\'s «Въ 3-й картинѣ»'),
    ('Легатъ\n5-й', 'Легатъ\n3-й', 'review_1900-01_SP_ballet_p031', 1, 'prints «сильфъ — г. Легатъ⏎3-й», flat-topped 3'),
    ('шляпѣ нѣть еще', 'шляпѣ нѣтъ еще', 'review_1901-02_MSK_ballet_p000', 1, 'f. 285 prints «нѣтъ»'),
    ('забылъ, говорить ему', 'забылъ, говоритъ ему', 'review_1901-02_MSK_ballet_p000', 1, 'f. 285 prints «говоритъ»'),
    ('«Пожарь, пожарь!', '«Пожаръ, пожаръ!', 'review_1902-03_SP_opera_p006', 1, 'prints «Пожаръ, пожаръ!»'),
    ('Ледь—г-жа Вилль', 'Ледъ—г-жа Вилль', 'review_1906-07_SP_ballet_p006', 1, 'prints «Ледъ—г-жа Вилль»'),
    ('страшною мукою....', 'страшною мукой....', 'review_1894-95_SP_opera_p010', 1, 'p. 176 verse prints «Истерзанъ я страшною мукой....»'),
]
with open(HERE / 'proposed_side_text_corrections.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['find', 'replace', 'scope_page_prefix', 'expected', 'evidence'])
    for find, rep, scope, exp, what in RULES:
        n = sum(b['text'].count(find) for b in B if b['page_id'].startswith(scope))
        assert n == exp, (find, scope, n)
        assert find not in rep, find          # idempotent: a second run finds nothing
        w.writerow([find, rep, scope, exp, EV.replace('{w}', what).replace('""', '"')])
RK = [('review_1901-02_MSK_ballet_p000__b004', 'нѣть', 'нѣтъ')]
reasons = list(csv.DictReader(open('docs/eval/review_work_unlinked_reasons.csv', encoding='utf-8')))
with open(HERE / 'proposed_side_reason_rekeys.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['block_id', 'surface_old', 'surface_new', 'evidence'])
    for bid, old, new in RK:
        hit = [r for r in reasons if r['block_id'] == bid and old in r['surface']]
        assert len(hit) == 1, hit
        w.writerow([bid, hit[0]['surface'], hit[0]['surface'].replace(old, new), 'surface follows the «нѣтъ» correction; reason unchanged'])
print(len(RULES), 'rules;', len(RK), 're-key')
