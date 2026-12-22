"""Repair 2026-12-22: (a) 5 entries where the 12-21 role fix appended the corrected
role paragraph instead of replacing the old one (text + named_work credits doubled);
(b) parse leftovers in named_work labels ('· ' from «числѣ·», a «Въ томъ числѣ:» prefix,
two non-work rows «С.-Петербургъ» / «1 оперѣ» parsed from total lines).
Usage: apply_dup_fix.py SRC_RAW_DIR DST_RAW_DIR"""
import json,re,sys,pathlib
src,dst=map(pathlib.Path,sys.argv[1:3]); dst.mkdir(parents=True,exist_ok=True)
DOUBLED={'balletartists_1905-06_SP_p005':['Эрлеръ 1-я','Яковлева 1-я'],'balletartists_1911-12_MSK_p005':['Гавриловъ'],'balletartists_1911-12_SP_p007':['Ивановъ 3-й','Кусовъ']}
LABEL_FIX={'balletartists_1891-92_SP_p002':['Оголейтъ 1-я'],'balletartists_1911-12_SP_p006':['Баклановъ'],'balletartists_1912-13_SP_p004':['Шолларъ']}
# a role printed after «;» inside the brackets (or after a late-closed bracket) was parsed as a title: (family, label) -> work
ROLE_AS_TITLE={'balletartists_1902-03_MSK_p008':[('Тихоміровъ 2-й','Генріе Кузенъ','Эсмеральда')],
 'balletartists_1903-04_SP_p005':[('Баклановъ','Нефезъ','Конекъ-Горбунокъ'),('Баклановъ','Шаджа','Конекъ-Горбунокъ')],
 'balletartists_1905-06_MSK_p006':[('Мордкинъ','Хитарисъ','Дочь фараона')],
 'balletartists_1904-05_MSK_p004':[('Федорова 2-я','Мерседесъ','Донъ-Кихотъ')],
 'balletartists_1909-10_MSK_p006':[('Дьякъ','Старѣйшина','Саламбо')]}
DROP_NW={'balletartists_1897-98_MSK_p003':('Рославлева','С.-Петербургъ'),'balletartists_1901-02_MSK_p008':('Ширяевъ','1 оперѣ')}
PFX=re.compile(r'^(?:Въ томъ ч[иі][се]л[ѣе][:;·]?\s*|·\s*)')
pages=set(DOUBLED)|set(LABEL_FIX)|set(DROP_NW)|set(ROLE_AS_TITLE); n=0
for pid in sorted(pages):
    f=src/f'{pid}.raw.json'; txt=f.read_text(encoding='utf-8'); d=json.loads(txt)
    for e in d['entries']:
        fam=e['family_name']; cr=e.get('credits') or []
        if fam in DOUBLED.get(pid,[]):
            t=e['credit_summary_text']; idx=[m.start() for m in re.finditer('Въ томъ ч',t)]; assert len(idx)==2,(pid,fam)
            e['credit_summary_text']=t[:idx[0]]+t[idx[1]:]
            nw=[i for i,c in enumerate(cr) if c['credit_type']=='named_work']; h=len(nw)//2
            assert len(nw)%2==0 and nw==list(range(nw[0],nw[0]+len(nw)))
            keep=[dict(c) for c in (cr[i] for i in nw[h:])]
            for c in keep: c['label']=PFX.sub('',c['label'])
            e['credits']=cr[:nw[0]]+keep+cr[nw[-1]+1:]; n+=1
        if fam in LABEL_FIX.get(pid,[]):
            for c in cr:
                if c['credit_type']=='named_work' and c['label'].startswith('·'): c['label']=PFX.sub('',c['label']); n+=1
        for f_,lab,work in ROLE_AS_TITLE.get(pid,[]):
            if fam!=f_: continue
            hit=[c for c in cr if c['credit_type']=='named_work' and c['label']==lab and not c.get('role_name')]; assert len(hit)==1,(pid,lab)
            assert any(c['credit_type']=='named_work' and c['label']==work for c in cr),(pid,work)
            hit[0]['label'],hit[0]['role_name']=work,lab; n+=1
        if pid in DROP_NW and fam==DROP_NW[pid][0]:
            before=len(cr); e['credits']=[c for c in cr if not (c['credit_type']=='named_work' and c['label']==DROP_NW[pid][1])]; assert len(e['credits'])==before-1; n+=1
    (dst/f.name).write_text(json.dumps(d,ensure_ascii=False,indent=2)+('\n' if txt.endswith('\n') else ''),encoding='utf-8')
print('changes',n,'pages',len(pages))
