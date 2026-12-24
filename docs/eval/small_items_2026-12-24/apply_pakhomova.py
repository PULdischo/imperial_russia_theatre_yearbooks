"""Пахомова, Ольга Сергѣевна, 1904-05 SP dancers' list p. 19 no. 78: the print sets «въ 11 операхъ—5'» with the second
digit 1 small and raised; 38 + 51 = the printed «Всего—89». The raw JSON's credit count was 5 (our reading); set it to
51. credit_summary_text keeps «5¹» as printed. Read on the full-res scan by Claude 2026-12-24 (crop
outputs/fiveitems_2026-12-24/pakhomova.png); confirmed_credit_corrections.csv row 41 read the same in September.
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
assert e['credit_summary_text'] == 'Въ 12 балетахъ—38; въ 11 операхъ—5¹. Всего—89 разъ.'
cr = [c for c in e['credits'] if c['label'] == 'операхъ']
assert len(cr) == 1
if cr[0]['count'] == 51:
    print('already 51'); sys.exit(0)
assert cr[0]['count'] == 5
# text-level: the one '"label": "операхъ",\n ... "count": 5' inside this entry
start = s.index('"family_name": "Пахомова"')
end = s.index('"Всего"', start)
seg = s[start:end]
old = '"label": "операхъ",'
k = seg.index(old); c0 = seg.index('"count": 5', k)
assert seg[c0 + len('"count": 5')] in '\n\r ,}'
seg2 = seg[:c0] + '"count": 51' + seg[c0 + len('"count": 5'):]
s2 = s[:start] + seg2 + s[end:]
d2 = json.loads(s2)
assert [c['count'] for c in d2['entries'][i]['credits']] == [38, 51, 89]
d['entries'][i]['credits'][[c['label'] for c in e['credits']].index('операхъ')]['count'] = 51
assert d2 == d
f.write_text(s2, encoding='utf-8')
print('51 written to', f)
