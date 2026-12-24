"""RG 2026-12-24: "Keep misprints in the raw layer. We're treating that as the verbatim source."
Restores the 7 printer's slips the ballet-list transcription had silently corrected (full re-read audit, findings.md),
in the scan-verified raw JSON. Each edit must match exactly once in its field, or the script stops before writing.
A misprinted month is also restored in that date's month_text (raw stays verbatim; its date then does not parse, and the
intended date goes to LIST_DATE_PRINT_TYPOS in build_research_model.py, as for «феваля»).
"""
import json, sys
P = 'outputs/ballet_productions_pilot/raw_verified/'
EDITS = [  # file, list_number, field, old, new, (month date index or None)
    (P + 'balletproductions_1893-94_SP_p000.raw.json', '2', 'total_text', 'Всего—6 разъ', 'Всго—6 разъ', None),
    (P + 'balletproductions_1902-03_SP_p001.raw.json', '24', 'performed_text', 'апрѣля 13', 'апрѣлн 13', ('апрѣля', 'апрѣлн', '13')),
    (P + 'balletproductions_1902-03_SP_p001.raw.json', '29', 'performed_text', 'октября 6', 'октабря 6', ('октября', 'октабря', '6')),
    (P + 'balletproductions_1902-03_SP_p001.raw.json', '29', 'total_text', 'Всего—3 раза', 'Ввего—3 раза', None),
    (P + 'balletproductions_1904-05_SP_p001.raw.json', '14', 'performed_text', 'февраля 25', 'феграля 25', ('февраля', 'феграля', '25')),
    ('outputs/ballet_productions_1912-13/raw_verified/balletproductions_1912-13_SP_p000.raw.json', '3', 'description_text',
     'Императорскихъ Московскихъ театровъ', 'Императорскихъ Москвоскихъ театровъ', None),
    ('outputs/ballet_productions_1912-13/raw_verified/balletproductions_1912-13_SP_p000.raw.json', '11', 'description_text',
     'Фантастическій балетъ', 'Фантастическій балатъ', None),
]
docs = {}
for f, n, fld, old, new, mon in EDITS:
    d = docs.setdefault(f, json.load(open(f, encoding='utf-8')))
    es = [e for e in d['entries'] if str(e.get('list_number')) == n]
    assert len(es) == 1, (f, n, len(es))
    e = es[0]
    assert (e.get(fld) or '').count(old) == 1, (f, n, fld, old, e.get(fld))
    e[fld] = e[fld].replace(old, new)
    if mon:
        ds = [x for x in e['dates'] if x['month_text'] == mon[0] and x['day_text'] == mon[2]]
        assert len(ds) == 1, (f, n, mon, e['dates'])
        ds[0]['month_text'] = mon[1]
    print('ok', f.split('/')[-1], n, fld, old, '->', new, '(+ month_text)' if mon else '')
if '--write' in sys.argv:
    for f, d in docs.items():
        nl = '\n' if open(f, encoding='utf-8').read().endswith('\n') else ''   # keep each file's own ending
        open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + nl); print('wrote', f)
