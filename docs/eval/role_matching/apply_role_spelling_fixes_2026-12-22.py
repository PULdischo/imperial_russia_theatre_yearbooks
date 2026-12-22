"""Role spelling zoom check, our own errors (RG 2026-12-22: "Fix on a trial"): 4 misreads, 5 parse slips, 2 kept
line-end hyphens, from docs/eval/role_matching/role_spelling_zoom_check_2026-12-22.csv.
Usage: apply.py SRC_RAW DST_RAW [FIXES_CSV] (DST must already hold a full copy of SRC; FIXES_CSV defaults to
role_spelling_fixes_2026-12-22.csv; role_rg_rulings_fixes_2026-12-22.csv holds RG's rulings on the 18 unclear cases). Edits only the named entry's
credit_summary_text (when text_old is given) and the named credit's role_name (and count, when new_count is given).
Entries are found by family name AND the stored credit, never by position (issue #131)."""
import csv, json, sys, pathlib
src, dst = map(pathlib.Path, sys.argv[1:3]); n = 0
fixes = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else pathlib.Path(__file__).parent / 'role_spelling_fixes_2026-12-22.csv'
for r in csv.DictReader(open(fixes, encoding='utf-8')):
    f = dst / f"{r['page_id']}.raw.json"; txt = f.read_text(encoding='utf-8'); d = json.loads(txt)
    hits = [e for e in d['entries'] if e.get('family_name') == r['family_name']
            and any(c.get('credit_type') == 'named_work' and (c.get('role_name') or '').strip() == r['old_role'] for c in e.get('credits', []))]
    assert len(hits) == 1, (r['item'], len(hits))
    e = hits[0]
    if r['text_old']:
        t = e['credit_summary_text']; assert t.count(r['text_old']) == 1, (r['item'], t.count(r['text_old']))
        e['credit_summary_text'] = t.replace(r['text_old'], r['text_new'])
    cs = [c for c in e['credits'] if c.get('credit_type') == 'named_work' and c.get('label') == r['label']
          and (c.get('role_name') or '').strip() == r['old_role']]
    c = cs[int(r['credit_occurrence']) - 1]
    c['role_name'] = r['new_role']
    if r['new_count']:
        assert c.get('count') in (None, ''), (r['item'], c.get('count')); c['count'] = int(r['new_count'])
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + ('\n' if txt.endswith('\n') else ''), encoding='utf-8'); n += 1
print('credits fixed', n)
