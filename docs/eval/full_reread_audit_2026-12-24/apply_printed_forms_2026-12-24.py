"""Full re-read audit, ballet lists: correct printed forms (and one misreading) that the raw transcription had changed,
restored as printed, one RG ruling per row (raw = the verbatim source; RG 2026-12-24). Each edit must match exactly once
in its field, or the script stops before writing. Originals in outputs/full_reread_audit_2026-12-24/backup_raw_verified_2026-12-24/.
Usage: uv run python docs/eval/full_reread_audit_2026-12-24/apply_printed_forms_2026-12-24.py [--write]
"""
import json, sys
EDITS = [  # file, list_number, field, old, new, ruling
    ('outputs/ballet_productions_1911-12/raw_verified/balletproductions_1911-12_MSK_p000.raw.json', '1', 'title',
     'Аленький цвѣточекъ', 'Аленькій цвѣточекъ', 'RG 2026-12-24 "Yes, as printed"'),
    ('outputs/ballet_productions_1908-11/raw_verified/balletproductions_1908-09_SP_p001.raw.json', '16', 'description_text',
     'нѣкоторые номера сочинены', 'нѣкоторые нумера сочинены', 'RG 2026-12-24 "Yes, as printed"'),
    ('outputs/ballet_productions_1908-11/raw_verified/balletproductions_1909-10_SP_p000.raw.json', '9', 'description_text',
     'сюжетъ взять изъ', 'сюжетъ взятъ изъ', 'RG 2026-12-24 "Yes, as printed"'),
]
docs = {}
for f, n, fld, old, new, why in EDITS:
    d = docs.setdefault(f, json.load(open(f, encoding='utf-8')))
    es = [e for e in d['entries'] if str(e.get('list_number')) == n]
    assert len(es) == 1, (f, n, len(es))
    e = es[0]
    if e.get(fld) and e[fld].count(new) == 1 and e[fld].count(old) == 0:
        print('already', f.split('/')[-1], n, fld, new); continue
    assert (e.get(fld) or '').count(old) == 1, (f, n, fld, old, e.get(fld))
    e[fld] = e[fld].replace(old, new)
    print('ok', f.split('/')[-1], n, fld, old, '->', new, '|', why)
if '--write' in sys.argv:
    for f, d in docs.items():
        nl = '\n' if open(f, encoding='utf-8').read().endswith('\n') else ''
        open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + nl); print('wrote', f)
