import duckdb,csv
c=duckdb.connect('outputs/full_run/imperial_theaters.duckdb',read_only=True)
DES="('scenery','costume_design','machinery','costume_making','props','costumes','wigs','footwear','headwear')"
q=f"""
with cr as (select * from research.review_credit where role_category not in {DES}),
g as (select cr.*,
  case when work_id is null then 'no_ballet' when work_source in ('page','page-earlier','previous-page') then 'guessed_ballet' end g_work,
  case when person_id is null and not coalesce(is_anonymous,false) and coalesce(context_flag,'') <> 'historical' then 'unresolved_person' end g_person
  from cr)
select g.credit_id,g.season,g.city,g.printed_folio,g.page_id,g.block_id,g.char_start,g.name_surface,g.initials,g.role_category,
 p.display_name,g.link_method,g.person_candidate_ids,w.canonical_title,g.work_source,g.work_surface,g.part_surface,g.printed_phrase,g.context_flag,
 g.g_work,g.g_person,
 (select string_agg(p2.display_name,' | ') from unnest(string_split(coalesce(g.person_candidate_ids,''),'|')) t(pid) join research.person p2 on p2.person_id::varchar=t.pid) candidate_names
from g left join research.person p on p.person_id::varchar=g.person_id left join research.work w on w.work_id::varchar=g.work_id
where g_work is not null or g_person is not null order by credit_id"""
rows=c.sql(q).fetchall(); cols=[d[0] for d in c.sql(q).description]
with open('docs/eval/nondesign_ballet_audit_2026-12-22/worksheet.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(cols+['scan_ballet','scan_person','scan_note','proposal']); [w.writerow(list(r)+['']*4) for r in rows]
import collections
print(len(rows), len({r[5] for r in rows}), len({r[4] for r in rows}))
print(collections.Counter((r[19],r[20]) for r in rows))
print(collections.Counter(r[9] for r in rows))
