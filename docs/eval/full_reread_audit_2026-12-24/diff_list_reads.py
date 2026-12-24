"""Compare two blind reads (A, B) of each ballet-list page with raw.production_entry, field by field.

Writes one CSV row per (entry, field) where any of DB / A / B differ, with a class:
  both_readers_differ_from_db  A == B != DB   (strongest lead)
  one_reader_differs           A != B, one equals DB (likely a reader slip; still re-read)
  all_differ                   A, B, DB all different
  missing_in_db / missing_in_read  entry presence
Differences that vanish after normalising spaces, dash shapes and «ё»-free punctuation spacing get class *_minor.
Usage: uv run python docs/eval/full_reread_audit_2026-12-24/diff_list_reads.py --reads outputs/.../lists/reads --out X.csv
"""
import argparse, csv, glob, hashlib, json, os, re, collections, duckdb

FIELDS = ['premiere', 'title', 'description_text', 'performed_text', 'total_text', 'post_total_text']
ap = argparse.ArgumentParser()
ap.add_argument('--reads', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--db', default='outputs/full_run/imperial_theaters.duckdb')
ap.add_argument('--season', help='only pages of this season, e.g. 1901-02')
a = ap.parse_args()

def norm(s):
    if s is None: return ''
    s = str(s)
    s = s.replace('\u00ad', '')
    return re.sub(r'\s+', ' ', s).strip()

def minor(s):
    s = norm(s).replace('—', '-').replace('–', '-').replace('−', '-')
    s = re.sub(r'\s*([-.,:;()])\s*', r'\1', s)
    return s.rstrip('.')

con = duckdb.connect(a.db, read_only=True)
db_id = con.execute("select md5(string_agg(production_entry_id||coalesce(title,'')||coalesce(description_text,'')||coalesce(performed_text,'')||coalesce(total_text,''), '|' order by production_entry_id)) from raw.production_entry").fetchone()[0]
reads = collections.defaultdict(dict)
for f in sorted(glob.glob(os.path.join(a.reads, f'balletproductions_{a.season}_*__[AB].json' if a.season else '*__[AB].json'))):
    page, reader = os.path.basename(f)[:-5].rsplit('__', 1)
    reads[page][reader] = json.load(open(f))

# Join an entry cut at a page foot with its continuation at the head of the next page of the same list, the way the
# database stores it (fragment='merged' on the first page). Continuation = first entry of the next page flagged
# continues_from_previous_page, or carrying the same list number as the cut entry.
def join_fragments(reads):
    for r in 'AB':
        pages = sorted(p for p in reads if r in reads[p])
        for p1, p2 in zip(pages, pages[1:]):
            if p1.rsplit('_p', 1)[0] != p2.rsplit('_p', 1)[0]: continue
            e1, e2 = reads[p1][r].get('entries', []), reads[p2][r].get('entries', [])
            if not e1 or not e2: continue
            a, b = e1[-1], e2[0]
            if not (a.get('continues_on_next_page') or b.get('continues_from_previous_page')): continue
            if norm(b.get('list_number')) not in ('', norm(a.get('list_number'))) and not b.get('continues_from_previous_page'): continue
            for f in ['title', 'description_text', 'performed_text', 'total_text', 'post_total_text']:
                x, y = norm(a.get(f)), norm(b.get(f))
                a[f] = (x + ' ' + y).strip() if x and y else (x or y or None)
            e2.pop(0)
join_fragments(reads)

rows, summary = [], []
for page, rr in sorted(reads.items()):
    db = con.execute("select entry_order, list_number, is_premiere, title, description_text, performed_text, total_text, post_total_text, fragment from raw.production_entry where page_id=? order by entry_order", [page]).fetchall()
    dbe = {}
    for r in db:
        key = norm(r[1]) or f'#ord{r[0]}'
        dbe[key] = dict(premiere=str(bool(r[2])).lower(), title=r[3], description_text=r[4], performed_text=r[5], total_text=r[6], post_total_text=r[7], fragment=r[8])
    rd = {}
    for k, j in rr.items():
        d = {}
        for i, e in enumerate(j.get('entries', [])):
            key = norm(e.get('list_number')) or f'#ord{i+1}'
            e = dict(e); e['premiere'] = str(bool(e.get('premiere'))).lower()
            d[key] = e
        rd[k] = d
    keys = list(dict.fromkeys(list(dbe) + [x for d in rd.values() for x in d]))
    for key in keys:
        present = {'DB': key in dbe, **{k: key in rd[k] for k in rd}}
        if not all(present.values()):
            rows.append(dict(page=page, entry=key, field='(entry)', cls='missing_in_db' if not present['DB'] else 'missing_in_read',
                             db=str(present['DB']), A=str(present.get('A')), B=str(present.get('B')), db_fragment=dbe.get(key, {}).get('fragment')))
            continue
        # A bracketed alternative title may sit at the end of `title` or the start of `description_text`; when title +
        # description read the same either way, the placement is a convention, not a reading difference.
        def td(src):
            return minor(src.get('title', '') + ' ' + (src.get('description_text') or '')).replace('.', '')
        srcs = [dbe[key]] + [rd[k].get(key, {}) for k in rd]
        same_td = len({td({f: norm(x.get(f)).rstrip('.') if f == 'title' else norm(x.get(f)) for f in ('title', 'description_text')}) for x in srcs}) == 1
        for fld in FIELDS:
            vdb = norm(dbe[key].get(fld)); vA = norm(rd.get('A', {}).get(key, {}).get(fld)); vB = norm(rd.get('B', {}).get(key, {}).get(fld))
            if fld == 'title': vA, vB = vA.rstrip('.'), vB.rstrip('.'); vdb = vdb.rstrip('.')
            if vdb == vA == vB: continue
            if vA == vB: cls = 'both_readers_differ_from_db'
            elif vdb in (vA, vB): cls = 'one_reader_differs'
            else: cls = 'all_differ'
            if minor(vdb) == minor(vA) == minor(vB): cls += '_minor'
            elif fld in ('title', 'description_text') and same_td: cls += '_bracket_placement_minor'
            rows.append(dict(page=page, entry=key, field=fld, cls=cls, db=vdb, A=vA, B=vB, db_fragment=dbe[key].get('fragment')))
    summary.append((page, len(dbe), {k: len(v) for k, v in rd.items()}))

with open(a.out, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['page', 'entry', 'field', 'cls', 'db', 'A', 'B', 'db_fragment']); w.writeheader(); w.writerows(rows)
print('production_entry content md5:', db_id)
for s in summary: print(s)
print(collections.Counter(r['cls'] for r in rows))
