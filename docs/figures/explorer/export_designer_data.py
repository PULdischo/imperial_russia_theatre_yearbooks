"""Export designers and craftspeople credited with ballets for the Designers explorer artifact.
Reads outputs/full_run/imperial_theaters.duckdb read-only.

Rules (RG, 2026-12-22):
- Credits come only from the Season Reviews (research.review_credit); the productions lists print no designers.
- Two tabs: Designers (scenery, costume_design) and Craftspeople (every other design/craft role).
- Ballet only (research.work.art_form = 'ballet'); a credit filed under an excerpt counts under the ballet it comes from.
- Performances are events (one theatre, date and session) from the Repertoire:
  * credited = events giving the ballet in full in the season and city the review credits;
  * excerpt = events in that season and city that gave only an excerpt of it (their own column);
  * possible later = full events in later seasons in that city, until a review credits that role on that ballet in that
    city again (a reading aid, not a claim that the design was still in use).
- Shared productions: every co-credited person gets the full count; the scenes each did and the co-credited people are shown.
- Credits from earlier stagings recalled in a review (any recall_scope: 'before coverage', 'covered season' or
  'undated'; 'undated' is the old 'historical?') are shown and marked, and never counted. Since 2026-12-22 the coverage
  labels replace context_flag 'historical', which is now empty for every design/craft credit (switched 2026-12-24). Names in them stay unlinked by RG's rule; an unlinked name is shown under its printed form(s).
- Wikidata: a link in the person's detail only.

usage: uv run python docs/figures/explorer/export_designer_data.py  ->  docs/figures/explorer/designers.json"""
import datetime, json, sys
from collections import Counter, defaultdict
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parents[3]
DB = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'outputs/full_run/imperial_theaters.duckdb'
con = duckdb.connect(str(DB), read_only=True)
q = lambda s, *a: con.execute(s, a).fetchall()

DESIGN = ('scenery', 'costume_design')
CRAFT = ('machinery', 'props', 'costume_making', 'costumes', 'footwear', 'headwear', 'wigs')
TAB = {r: 'design' for r in DESIGN} | {r: 'craft' for r in CRAFT}

# Unlinked printed forms that are plainly one surname in two cases, grouped for display only (no person record is made).
# Everything else unlinked is shown under its own printed form.
FORM_GROUPS = [('Вагнера', 'Вагнеромъ'), ('Шангина', 'Шангинымъ'), ('Шеньяна', 'Шеньяномъ')]
group_of = {f: ' / '.join(g) for g in FORM_GROUPS for f in g}

title = dict(q("SELECT work_id::VARCHAR, canonical_title FROM research.work"))
genre = dict(q("SELECT work_id::VARCHAR, canonical_genre FROM research.work"))
art = dict(q("SELECT work_id::VARCHAR, art_form FROM research.work"))
parent_of = dict(q("SELECT work_id::VARCHAR, excerpt_of_work_id::VARCHAR FROM research.work WHERE excerpt_of_work_id IS NOT NULL"))
top_ballets = {w for w, a in art.items() if a == 'ballet' and w not in parent_of}
first_of = dict(q("""SELECT coalesce(w.excerpt_of_work_id, w.work_id)::VARCHAR, min(e.season) FROM research.performance p
                     JOIN research.work w USING (work_id) JOIN research.event e USING (event_id) GROUP BY 1"""))
dup = Counter(title[w] for w in top_ballets)   # two ballets sharing a title get a genre + first-season tag
tag = {w: ', '.join(x for x in (genre.get(w), (first_of.get(w) or '').replace('-', '/')) if x) for w in top_ballets if dup[title[w]] > 1}

# Repertoire: events per (season, city, ballet), full vs excerpt-only
full_ev, any_ev, ev_info = defaultdict(set), defaultdict(set), {}
for top, is_x, s, c, ev, d, dv, tod in q(
        """SELECT coalesce(w.excerpt_of_work_id, w.work_id)::VARCHAR, w.excerpt_of_work_id IS NOT NULL, e.season, e.city,
                  e.event_id::VARCHAR, e.date::VARCHAR, e.date_verbatim, e.time_of_day
           FROM research.performance p JOIN research.work w USING (work_id) JOIN research.event e USING (event_id)
           WHERE w.art_form = 'ballet'"""):
    any_ev[(s, c, top)].add(ev)
    if not is_x: full_ev[(s, c, top)].add(ev)
    ev_info[ev] = (d or dv or '', tod)
rep_seasons = sorted({k[0] for k in any_ev})

def events(s, c, w):
    f = full_ev[(s, c, w)]
    x = any_ev[(s, c, w)] - f
    fmt = lambda evs: sorted((ev_info[e][0] + (' ' + ev_info[e][1] if ev_info[e][1] not in (None, 'unspecified') else '')) for e in evs)
    return fmt(f), fmt(x)

people = {r[0]: r for r in q("""SELECT person_id::VARCHAR, display_name, wikidata_qid, wikidata_label, wikidata_description,
                                       first_attested_season, last_attested_season, person_source FROM research.person""")}

rows = q("""SELECT credit_id::VARCHAR, page_id, season, city, printed_folio, work_id::VARCHAR, work_surface, part_surface,
                   role_category, role_text, printed_phrase, name_surface, initials, person_id::VARCHAR, recall_scope
            FROM research.review_credit
            WHERE role_category IN ('scenery','costume_design','machinery','props','costume_making','costumes','footwear','headwear','wigs')
            ORDER BY season, city, page_id, char_start""")

def person_key(pid, surface, initials):
    if pid: return pid
    form = group_of.get(surface, surface)
    return 'u:' + (f'{initials}. ' if initials else '') + form

credits = []
for cid, page, s, c, folio, wid, wsurf, part, role, rtext, phrase, surf, ini, pid, flag in rows:
    top = parent_of.get(wid, wid) if wid else None
    if top is not None and art.get(top) != 'ballet':
        continue   # the one drama credit; the explorer is ballet only
    hist = flag is not None   # flag = recall_scope
    credits.append(dict(id=cid, key=person_key(pid, surf, ini), pid=pid, surface=surf, initials=ini, season=s, city=c,
                        folio=folio, page=page, work=top, work_surface=wsurf, excerpt_title=title.get(wid) if wid in parent_of else None,
                        part=part, role=role, role_text=rtext, tab=TAB[role], phrase=phrase, hist=hist, hist_uncertain=flag == 'undated'))

# who did what on each production (season, city, ballet, tab): for co-credits and for ending possible-later windows
by_prod = defaultdict(list)
for cr in credits:
    if not cr['hist'] and cr['work']:
        by_prod[(cr['season'], cr['city'], cr['work'], cr['tab'])].append(cr)
role_seasons = defaultdict(set)   # (ballet, city, role) -> seasons a review credits that role (not quoted earlier stagings)
for cr in credits:
    if not cr['hist'] and cr['work']:
        role_seasons[(cr['work'], cr['city'], cr['role'])].add(cr['season'])

def later_window(w, c, role, s):
    """Seasons after s, up to (not incl.) the next season a review credits this role on this ballet in this city."""
    nxt = min((x for x in role_seasons[(w, c, role)] if x > s), default=None)
    return [x for x in rep_seasons if x > s and (nxt is None or x < nxt)]

def name_of(key):
    if key in people: return people[key][1]
    return key[2:]

out = {'design': {}, 'craft': {}}
for tab in out:
    mine = defaultdict(list)
    for cr in credits:
        if cr['tab'] == tab: mine[cr['key']].append(cr)
    for key, crs in mine.items():
        p = people.get(key)
        # one row per production the person is credited on (season, city, ballet); quoted earlier stagings kept apart
        prods = defaultdict(list)
        for cr in crs:
            prods[(cr['season'], cr['city'], cr['work'] or 'surface:' + (cr['work_surface'] or ''), cr['hist'])].append(cr)
        timeline, credited_keys, later = [], set(), defaultdict(set)
        for (s, c, w, hist), group in sorted(prods.items(), key=lambda kv: (kv[0][0], kv[0][1], title.get(kv[0][2], kv[0][2]))):
            real = not hist and not w.startswith('surface:')
            row = dict(season=s, city=c, work=w if real or w in title else None,
                       title=title.get(w) or w.removeprefix('surface:'), tag=tag.get(w), hist=hist,
                       hist_uncertain=any(g['hist_uncertain'] for g in group),
                       roles=sorted({g['role'] for g in group}),
                       parts=[g['part'] for g in group if g['part']],
                       excerpts=sorted({g['excerpt_title'] for g in group if g['excerpt_title']}),
                       printed=[dict(phrase=g['phrase'], role_text=g['role_text'], surface=g['surface'], folio=g['folio'],
                                     page=g['page']) for g in group])
            if real:
                f, x = events(s, c, w)
                row['full'], row['excerpt'] = len(f), len(x)
                row['dates'], row['excerpt_dates'] = f, x
                co = defaultdict(lambda: {'parts': [], 'roles': set()})
                for o in by_prod[(s, c, w, tab)]:
                    if o['key'] != key:
                        co[o['key']]['parts'] += [o['part']] if o['part'] else []
                        co[o['key']]['roles'].add(o['role'])
                row['co'] = [dict(key=k, name=name_of(k), roles=sorted(v['roles']), parts=v['parts']) for k, v in
                             sorted(co.items(), key=lambda kv: name_of(kv[0]))]
                credited_keys.add((s, c, w))
                for role in row['roles']:
                    for x2 in later_window(w, c, role, s):
                        later[(w, c)].add(x2)
            timeline.append(row)
        # possible later: union of windows per ballet+city, minus seasons the person is credited for it anyway
        later_rows = []
        for (w, c), ss in later.items():
            for s in sorted(ss):
                if (s, c, w) in credited_keys: continue
                n = len(full_ev[(s, c, w)])
                if n: later_rows.append(dict(season=s, city=c, work=w, title=title[w], tag=tag.get(w), full=n))
        counted = [r for r in timeline if 'full' in r]
        city_perf = Counter()
        for r in counted: city_perf[r['city']] += r['full']
        entry = dict(
            key=key, name=name_of(key), linked=p is not None,
            printed_forms=sorted({cr['surface'] for cr in crs}),
            qid=p[2] if p else None, wd_label=p[3] if p else None, wd_desc=p[4] if p else None,
            roles=sorted({r for row in counted for r in row['roles']}) or sorted({cr['role'] for cr in crs}),
            works=len({r['work'] for r in counted}),
            credited=sum(r['full'] for r in counted),
            excerpt=sum(r['excerpt'] for r in counted),
            later=sum(r['full'] for r in later_rows),
            cities=sorted({r['city'] for r in counted}, key=lambda x: x != 'SP'),
            city_perf=dict(city_perf),
            first=min((r['season'] for r in counted), default=None),
            last=max((r['season'] for r in counted), default=None),
            n_seasons=len({r['season'] for r in counted}),
            hist_only=not counted,
            n_hist=sum(1 for r in timeline if r['hist']),
            timeline=timeline, later_rows=sorted(later_rows, key=lambda r: (r['season'], r['city'], r['title'])))
        out[tab][key] = entry

data = dict(exported=datetime.date.today().strftime('%-d %b %Y'), rep_first=rep_seasons[0], rep_last=rep_seasons[-1],
            review_first=min(cr['season'] for cr in credits), review_last=max(cr['season'] for cr in credits),
            tabs={t: sorted(v.values(), key=lambda e: (-e['works'], -e['credited'], e['name'])) for t, v in out.items()})
path = Path(__file__).with_name('designers.json')
path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
for t, v in data['tabs'].items():
    print(t, len(v), 'people;', sum(not e['hist_only'] for e in v), 'with counted credits;',
          sum(not e['linked'] for e in v), 'unlinked;', sum(e['credited'] for e in v), 'credited perfs (summed over people)')
print(len(credits), 'credits;', sum(c['hist'] for c in credits), 'from earlier stagings;', path.stat().st_size // 1024, 'KB')
