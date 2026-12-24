"""Пахомова, Ольга Сергѣевна, 1904-05 SP dancers' list p. 19 no. 78: the print sets «въ 11 операхъ—5'» with the second
digit printed badly (a short stroke at the top of the line, no foot); 38 + 51 = the printed «Всего—89». RG 2026-12-24:
"it's actually a poorly printed number. I can't tell if it's 1 or not, but the arithmetic tells us." Poorly printed
type is stored as the intended character (as for the broken sorts in the ballet lists and RG's Дельдевеза ruling), so
credit_summary_text «5¹» -> «51» and the credit count 5 -> 51. Read on the full-res scan by Claude 2026-12-24 (crops
outputs/fiveitems_2026-12-24/pakhomova*.png); confirmed_credit_corrections.csv row 41 read 51 in September.
RG 2026-12-24: "take care of these", "Yes, draft them".
Usage: apply_pakhomova.py <raw_dir>   (edits <raw_dir>/balletartists_1904-05_SP_p003.raw.json in place, text-level)"""
import json, sys
from pathlib import Path
f = Path(sys.argv[1]) / 'balletartists_1904-05_SP_p003.raw.json'
s = f.read_text(encoding='utf-8')
d = json.loads(s)
hits = [(i, e) for i, e in enumerate(d['entries']) if e.get('family_name') == 'Пахомова' and e.get('list_number') == '78.']
assert len(hits) == 1
i, e = hits[0]
cr = [c for c in e['credits'] if c['label'] == 'операхъ']
assert len(cr) == 1
TXT_OLD = 'Въ 12 балетахъ—38; въ 11 операхъ—5¹. Всего—89 разъ.'
TXT_NEW = 'Въ 12 балетахъ—38; въ 11 операхъ—51. Всего—89 разъ.'
if cr[0]['count'] == 51 and e['credit_summary_text'] == TXT_NEW:
    print('already 51'); sys.exit(0)
assert cr[0]['count'] == 5 and e['credit_summary_text'] == TXT_OLD
# text-level: the one '"label": "операхъ",\n ... "count": 5' inside this entry
start = s.index('"family_name": "Пахомова"')
end = s.index('"Всего"', start)
seg = s[start:end]
old = '"label": "операхъ",'
k = seg.index(old); c0 = seg.index('"count": 5', k)
assert seg[c0 + len('"count": 5')] in '\n\r ,}'
seg2 = seg[:c0] + '"count": 51' + seg[c0 + len('"count": 5'):]
assert seg2.count(TXT_OLD) == 1
seg2 = seg2.replace(TXT_OLD, TXT_NEW)
s2 = s[:start] + seg2 + s[end:]
d2 = json.loads(s2)
assert [c['count'] for c in d2['entries'][i]['credits']] == [38, 51, 89]
d['entries'][i]['credits'][[c['label'] for c in e['credits']].index('операхъ')]['count'] = 51
d['entries'][i]['credit_summary_text'] = TXT_NEW
assert d2 == d
f.write_text(s2, encoding='utf-8')
print('51 written to', f)
