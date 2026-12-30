import json,re,csv,glob,os,sys
B='outputs/full_reread_audit_2026-12-24/repertoire/'
def day(t): m=re.match(r'\s*(\d+)',t or ''); return m.group(1) if m else None
def thr(t): return re.sub(r'[^а-яёѣіa-z]','',(t or '').lower())[:4]
def wk(ws,k1,k2): return [((w.get(k1) or '').strip(),(w.get(k2) or '').strip()) for w in ws or []]
out=[]
for f in sorted(glob.glob(B+(sys.argv[1] if len(sys.argv)>1 else 'diff_1[89]*-*.csv'))):
    season=re.search(r'diff_(\d{4}-\d{2})\.csv',f)
    if not season: continue
    season=season.group(1)
    for r in csv.DictReader(open(f,encoding='utf-8')):
        if r['field']!='(cell)' or r['db']!='True' or (r['A']=='True' and r['B']=='True'): continue
        pg,i=r['event_id'].split('__s'); pg=pg.split('_')[-1]; i=int(i)
        rawf=f'outputs/full_run/raw/repertoire_{season}_{pg}.raw.json'
        S=json.load(open(rawf))['sessions']
        if i>len(S): out.append((season,pg,i,'INDEX GONE','')); continue
        s=S[i-1]
        dbw=wk(s.get('works'),'work_title','genre'); dbr=(s.get('receipts_text') or '').strip()
        res=[]
        for rd in 'AB':
            p=B+f'reads/repertoire_{season}_{pg}__{rd}.json'
            if not os.path.exists(p): res.append(rd+':noread'); continue
            cells=[x for x in json.load(open(p))['cells'] if thr(x.get('theater'))==thr(s['theater']) and day(x.get('date_text'))==day(s['date_text'])]
            ok=any(wk(x.get('works'),'title','genre')==dbw and (x.get('receipts_text') or '').strip()==dbr for x in cells)
            if not ok:
                res.append(rd+': '+' // '.join(f"{wk(x.get('works'),'title','genre')} {x.get('receipts_text')!r}" for x in cells))
        if res: out.append((season,pg,i,f"{s['date_text']} {s['theater'][:10]} {s['session']} db={dbw} {dbr!r}",' || '.join(res)))
for o in out: print(*o,sep=' | ')
print(len(out),file=sys.stderr)
