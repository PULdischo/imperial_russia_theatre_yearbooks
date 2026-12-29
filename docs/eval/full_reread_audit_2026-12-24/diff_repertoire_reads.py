"""Compare blind reads of Repertoire pages with raw.event_entry / raw.event_entry_performance, cell by cell.

Cells are keyed by (theatre, month, day number, session) across every page given (so spreads and cells split
over pages line up). Database month: date_undate, else month_text. Reader month: the cell's `month`, else the page
header (left month for days >= the left header's day, right month otherwise). Reads are files <page_id>__<reader>.json; any number of readers.
For each key and field (presence, status, date_text, works, receipts_text, note) one CSV row is written when the
database and the readers do not all agree. Class: readers_agree_differ_db (every reader agrees with each other, not DB),
readers_split (readers disagree, one matches DB), all_differ, and *_minor where only spacing/dash/period shape differs.
Usage: uv run python docs/eval/full_reread_audit_2026-12-24/diff_repertoire_reads.py --reads DIR --out X.csv [--pages p1,p2]
"""
import argparse, csv, glob, json, os, re, collections, duckdb

ap = argparse.ArgumentParser()
ap.add_argument('--reads', required=True); ap.add_argument('--out', required=True); ap.add_argument('--pages'); ap.add_argument('--season')
ap.add_argument('--db', default='outputs/full_run/imperial_theaters.duckdb')
a = ap.parse_args()

def norm(s): return re.sub(r'\s+', ' ', str(s or '').replace('\u00ad', '')).strip()
def minor(s): return re.sub(r'\s*([-.,:;()])\s*', r'\1', norm(s).replace('—', '-').replace('–', '-')).strip('.').lower()
def thkey(s): return re.sub(r'[^а-яёіѣѳѵa-z]', '', norm(s).lower().replace('театръ', '').replace('театр', ''))[:8]
def day(s):
    m = re.match(r'\s*(\d+)', norm(s)); return m.group(1) if m else norm(s)
MON = ['янв', 'фев', 'мар', 'апр', 'мая', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек']
MON2 = {'май': 5, 'мае': 5, 'феграл': 2, 'апрѣл': 4}
def month_no(s):
    t = norm(s).lower()
    for k, v in MON2.items():
        if k in t: return v
    for i, m in enumerate(MON):
        if re.search(m.replace('мая', 'ма[яй]'), t): return i + 1
    return None
SESS = {'утро': 'morning', 'утр': 'morning', 'веч': 'evening', 'вечер': 'evening', 'утромъ': 'morning', 'вечеръ': 'evening', 'вечеромъ': 'evening', None: 'unspecified', '': 'unspecified'}
def works_str(ws): return ' | '.join(norm(t) + (', ' + norm(g) if g else '') for t, g in ws)

con = duckdb.connect(a.db, read_only=True)
reads = collections.defaultdict(dict)
for f in sorted(glob.glob(os.path.join(a.reads, '*__*.json'))):
    page, reader = os.path.basename(f)[:-5].rsplit('__', 1)
    if a.pages and page not in a.pages.split(','): continue
    if a.season and f'_{a.season}_' not in page: continue
    reads[page][reader] = json.load(open(f))

rows = []
cells, rd = {}, collections.defaultdict(dict)
# With --season, the database side is every page of the season (spread images feed several page ids, and some page ids
# draw on several images), so cells are matched season-wide; without it, only the pages that were read.
db_pages = ([p for (p,) in con.execute("select distinct page_id from raw.event_entry where season=? order by 1", [a.season]).fetchall()]
            if a.season else sorted(reads))
for page in db_pages:
    for (eid, dt, mt, du, tod, th, st, rc, ann) in con.execute("select event_id, date_text, month_text, date_undate::varchar, time_of_day, theater, event_status, receipts_text, annotation from raw.event_entry where page_id=? order by event_id", [page]).fetchall():
        ws = con.execute("select performance_title, genre from raw.event_entry_performance where event_id=? order by performance_order::int", [eid]).fetchall()
        mo = int(du[5:7]) if du else month_no(mt)
        k = (thkey(th), mo, day(dt), tod or 'unspecified')
        if k in cells: k = k + (eid,)
        cells[k] = dict(page=page, id=eid, date_text=norm(dt), status=st, receipts_text=norm(rc), works=works_str(ws), note=norm(ann))
for page, rr in sorted(reads.items()):
    for r, j in rr.items():
        d = rd[r]; ph = j.get('page_header') or {}
        if not isinstance(ph, dict): ph = {}  # some reads give the header as free text; cells carry their own month
        hl, hr = ph.get('left') or '', ph.get('right') or ''
        ml, mr = month_no(hl), month_no(hr)
        dl = int(day(hl)) if day(hl).isdigit() else 0
        for c in j.get('cells', []):
            dd = day(c.get('date_text'))
            mo = month_no(c.get('month'))
            if mo is None:
                mo = ml if (ml and (not mr or (dd.isdigit() and int(dd) >= dl))) else (mr or ml)
            k = (thkey(c.get('theater')), mo, dd, SESS.get(norm(c.get('session')).lower().strip('.'), norm(c.get('session'))))
            if k in d: k = k + (len(d),)
            empty = bool(c.get('empty_or_dash')) and not c.get('works')
            d[k] = dict(page=page, date_text=norm(c.get('date_text')), status='no_performance' if empty else 'performed',
                        receipts_text=norm(c.get('receipts_text')),
                        works=works_str([(w.get('title'), w.get('genre')) for w in c.get('works') or []]),
                        note=norm(' / '.join(x for x in [c.get('banner'), c.get('cell_note')] if x)))
R = sorted(rd)
for k in dict.fromkeys(list(cells) + [x for d in rd.values() for x in d]):
    pres = {'DB': k in cells, **{r: k in rd[r] for r in R}}
    src = cells.get(k) or next(rd[r][k] for r in R if k in rd[r])
    base = dict(page=src['page'], key='/'.join(map(str, k)), event_id=cells.get(k, {}).get('id'))
    if not all(pres.values()):
        rows.append(dict(base, field='(cell)', cls='presence', db=pres['DB'], **{r: pres[r] for r in R})); continue
    for fld in ['status', 'date_text', 'works', 'receipts_text', 'note']:
        vals = {'DB': cells[k][fld], **{r: rd[r][k][fld] for r in R}}
        if len(set(vals.values())) == 1: continue
        rv = [vals[r] for r in R]
        cls = 'readers_agree_differ_db' if len(set(rv)) == 1 else ('readers_split' if vals['DB'] in rv else 'all_differ')
        if len({minor(v) for v in vals.values()}) == 1: cls += '_minor'
        rows.append(dict(base, field=fld, cls=cls, db=vals['DB'], **{r: vals[r] for r in R}))
print('db cells', len(cells), {r: len(d) for r, d in rd.items()})

keys = ['page', 'key', 'event_id', 'field', 'cls', 'db'] + sorted({r for rr in reads.values() for r in rr})
with open(a.out, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=keys, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
print(collections.Counter((r['field'], r['cls']) for r in rows))
