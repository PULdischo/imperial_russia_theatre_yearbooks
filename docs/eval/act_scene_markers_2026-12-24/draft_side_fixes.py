"""Draft corrections for the ten side finds S1-S10 (RG 2026-12-24 "Yes, draft them"; readings in README.md, "Side finds").

- S1, S4: lost page-top lines become their own paragraph block 0 at the top of the page (block additions). Readers order a
  page's blocks by block_index and every page starts at 1, so block 0 reads first, as on the gold pages. No existing block is
  renumbered (mentions and rulings key on block_id).
- S2, S5, S6, S7: a misread item number in `enumerator` (block field edits, checked against the current value).
- S8, S9, S10: find/replace; each find occurs once on its page and does NOT occur in the text after the replacement
  (the check the 123efbb marker rules lacked).
Writes proposed_side_block_additions.csv, proposed_side_field_edits.csv, proposed_side_text_corrections.csv here."""
import csv
from pathlib import Path
HERE = Path(__file__).parent
rows = {r['block_id']: r for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8'))}
SRC = "Side find of the act/scene marker count (docs/eval/act_scene_markers_2026-12-24/README.md, {s}): {what}; read on a crop by Claude. RG approval pending."

ADD = [  # side, page_id, text (printed line breaks), what
    ('S1', 'review_1899-00_SP_ballet_p035', 'Кякштъ, Легатъ\n1-й, Горскій,\nСергѣевъ, Фо-\nкинъ, Осиповъ.',
     'p. 113 opens with these lines, the end of item 4 «Le rendez-vous des amoureux» (p. 112 ends «гг.»); missing from the stored text'),
    # S3 (1895-96 MSK f. 360) dropped: the #168 session restored the same four lines as p010 b000 (530153e).
    ('S4', 'review_1894-95_SP_ballet_p007', 'Въ танцахъ, расположенныхъ въ слѣдующемъ порядкѣ, участвовали:',
     'p. 201 opens with this lead-in to the numbered dances; missing from the stored text'),
]
COLS = ['block_id', 'page_id', 'block_index', 'block_type', 'enumerator', 'figure_subtype', 'caption_vertical',
        'footnote_marker', 'manuscript', 'column', 'text', 'caption_text', 'evidence']
with open(HERE / 'proposed_side_block_additions.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader()
    for s, pg, text, what in ADD:
        bid = f'{pg}__b000'
        assert bid not in rows and any(r['page_id'] == pg for r in rows.values())
        w.writerow({'block_id': bid, 'page_id': pg, 'block_index': 0, 'block_type': 'paragraph', 'enumerator': '',
                    'figure_subtype': '', 'caption_vertical': 'False', 'footnote_marker': '', 'manuscript': 'False',
                    'column': '', 'text': text, 'caption_text': '', 'evidence': SRC.format(s=s, what=what)})
FE = [  # side, block_id, old, new, what
    ('S2', 'review_1899-00_SP_ballet_p031__b004', '5)', '3)', 'p. 112 prints «3) La sérénade» (flat-topped 3), before «4) Le rendez-vous»'),
    ('S5', 'review_1901-02_SP_ballet_p028__b006', '5)', '3)', 'p. 194 prints «3) Гигантскій паукъ» (flat-topped 3; a true «5-я» on the same line)'),
    ('S6', 'review_1900-01_SP_ballet_p039__b007', '5)', '3)', 'p. 192 prints «3) 1-е дѣйствіе „Наяда и…“» (flat-topped 3), the third item on the bill after «2) 2-е дѣйствіе балета „Пахита“»'),
    ('S7', 'review_1899-00_SP_ballet_p024__b001', 'б)', '6)', 'p. 105 prints «6) Странствующая труппа», followed by items 7)-9)'),
]
with open(HERE / 'proposed_side_field_edits.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['block_id', 'field', 'old_value', 'new_value', 'evidence']); w.writeheader()
    for s, bid, old, new, what in FE:
        assert rows[bid]['enumerator'] == old, (bid, rows[bid]['enumerator'])
        w.writerow({'block_id': bid, 'field': 'enumerator', 'old_value': old, 'new_value': new, 'evidence': SRC.format(s=s, what=what)})
TC = [  # side, find, replace, page, what
    ('S8', '7-якарт.)—академикомъ 7-якарт.)—академикомъ', '7-якарт.)—академикомъ', 'review_1890-91_SP_all_p002',
     'p. 121 prints «(4-е дѣйств., 7-якарт.)—академикомъ М. И. Бочаровымъ» once; the stored text repeats «7-якарт.)—академикомъ»'),
    ('S9', 'проч.6) проч.6)', 'проч. 6)', 'review_1901-02_SP_ballet_p038',
     'p. 204 prints «и проч. 6) Entrée des Seigneurs» once; the stored text repeats «проч.6)»'),
    ('S9', 'проч.7) проч.7)', 'проч. 7)', 'review_1901-02_SP_ballet_p038',
     'p. 204 prints «и проч. 7) Grand pas de deux» once; the stored text repeats «проч.7)»'),
    ('S10', 'Картина 1-я, „Площадь Варцелонъ“', 'Картина 1-я. „Площадь Барцелоны“', 'review_1901-02_SP_ballet_p025',
     'p. 191 prints «Картина 1-я. „Площадь Бар-|целоны“» (genitive of Барцелона; period after «1-я»)'),
]
on = lambda pg: [r for r in rows.values() if r['page_id'] == pg]
with open(HERE / 'proposed_side_text_corrections.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['find', 'replace', 'scope_page_prefix', 'expected', 'evidence'])
    for s, find, repl, pg, what in TC:
        n = sum((r['text'] or '').count(find) + (r['caption_text'] or '').count(find) for r in on(pg))
        after = [((r['text'] or '').replace(find, repl), (r['caption_text'] or '').replace(find, repl)) for r in on(pg)]
        assert n == 1, (find, n)
        assert not any(find in t or find in c for t, c in after), ('find survives the replace', find)
        w.writerow([find, repl, pg, n, SRC.format(s=s, what=what)])
print(len(ADD), 'block additions;', len(FE), 'field edits;', len(TC), 'text rules')

# S10 follow-on: the RG-ruled work link (2026-10-26, «Донъ-Кихотъ») is keyed on the misread surface; re-key it to the corrected text.
WL = [('S10', 'review_1901-02_SP_ballet_p025__b005', 'Площадь Варцелонъ', 'Площадь Барцелоны')]
links = list(csv.DictReader(open('docs/eval/review_work_mention_links.csv', encoding='utf-8')))
with open(HERE / 'proposed_side_work_link_rekeys.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['block_id', 'surface_old', 'surface_new', 'evidence']); w.writeheader()
    for s, bid, old, new in WL:
        assert sum(r['block_id'] == bid and r['surface'] == old for r in links) == 1
        w.writerow({'block_id': bid, 'surface_old': old, 'surface_new': new,
                    'evidence': f'{s}: surface follows the corrected text; work_id and RG 2026-10-26 ruling unchanged. RG approval pending.'})
print(f'{len(WL)} work-link re-key')
