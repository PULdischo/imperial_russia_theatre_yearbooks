"""Zoom-check raw fixes (RG 2026-12-22): our misread (Бекефи) + worn/un-inked type stored as the intended letter.
Usage: apply.py SRC_RAW DST_RAW (DST must already hold a full copy)."""
import csv,json,sys,pathlib
src,dst=map(pathlib.Path,sys.argv[1:3]); n=0
for r in csv.DictReader(open(pathlib.Path(__file__).parent/'zoom_fixes_2026-12-22.csv',encoding='utf-8')):
    if r['old']==r['new']: continue
    f=src/f"{r['page_id']}.raw.json"; txt=f.read_text(encoding='utf-8'); d=json.loads(txt)
    hits=[e for e in d['entries'] if e.get('family_name')==r['family_name']]; assert len(hits)==1,(r['page_id'],r['family_name'])
    e=hits[0]; t=e['credit_summary_text']; assert t.count(r['old'])==1,(r['family_name'],t.count(r['old']))
    e['credit_summary_text']=t.replace(r['old'],r['new'])
    lab=[c for c in e['credits'] if c['credit_type']=='named_work' and c['label']==r['old']]; assert lab,(r['family_name'],'no credit label')
    for c in lab: c['label']=r['new']
    (dst/f.name).write_text(json.dumps(d,ensure_ascii=False,indent=2)+('\n' if txt.endswith('\n') else ''),encoding='utf-8'); n+=1
    src_for_next=dst
print('entries fixed',n)
