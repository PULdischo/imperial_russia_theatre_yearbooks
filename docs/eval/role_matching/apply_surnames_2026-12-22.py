"""Apply the 39 surname fixes (RG 2026-12-22 'Fix and promote') to the trial raw: family_name only, one line per entry."""
import csv, json, difflib
T='outputs/faliony_2026-12-22/trial/raw'
n=0
for r in csv.DictReader(open('outputs/surname_check_2026-12-22/surname_checks.csv')):
    if not r['action'].startswith('fix'): continue
    p=f"{T}/{r['page_id']}.raw.json"; s=open(p).read(); d=json.loads(s)
    e=d['entries'][int(r['entry_index'])]
    assert e['family_name'].startswith(r['ours']), (r, e['family_name'])
    e['family_name']=r['printed']+e['family_name'][len(r['ours']):]
    new=json.dumps(d,ensure_ascii=False,indent=2)+('\n' if s.endswith('\n') else '')
    diff=[l for l in difflib.unified_diff(s.split('\n'),new.split('\n'),lineterm='',n=0) if l[:1] in '+-' and l[:3] not in ('+++','---')]
    assert len(diff)==2 and 'family_name' in diff[0], (p, diff[:6])
    open(p,'w').write(new); n+=1; print(r['key'], diff[0].strip(), '->', diff[1].strip())
print('applied', n)
