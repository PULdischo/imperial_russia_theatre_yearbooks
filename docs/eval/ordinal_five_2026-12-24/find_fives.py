"""Review performer ordinals printed «5» (RG 2026-12-24 "search the other 5-й ordinals"). In this typeface an old-style 3
(flat top) is easily read as 5: the 1899-00 and 1900-01 «Легатъ 5-й» were all «3-й» on the scan. Each review «X 5-я» is
checked against the rosters: is a fifth of that surname printed in the same season and city (or the season either side)?
Writes candidates.csv here. Reads production review_block.csv and raw.person_entry."""
import csv, re, duckdb
from pathlib import Path
HERE = Path(__file__).parent
SKIP = {'Въ', 'Картина', 'Сего', 'Дѣйствіе', 'Акт', 'Актъ', 'Сцена'}
pat = re.compile(r'([А-ЯѢІѲ][а-яѣіѳъь]+)[ \n]+5(?:-(й|я|мъ|ой|ю|ей|го|му|ая))?(?=[\s,;.:)—])')
con = duckdb.connect('outputs/full_run/imperial_theaters.duckdb', read_only=True)
roster = con.execute("""select s.season, case when s.page_id like '%MSK%' or s.page_id ilike '%moscow%' then 'Moscow' else 'SP' end city,
       p.family_name from raw.person_entry p join raw.source_pages s using(page_id)
       where regexp_matches(p.family_name, ' [0-9]-')""").fetchall()
def shift(season, d):
    a = int(season[:4]) + d; return f'{a}-{str(a + 1)[2:]}'
out = []
for r in csv.DictReader(open('outputs/reviews/merged_full/review_block.csv', encoding='utf-8')):
    m0 = re.match(r'review_(\d{4}-\d{2})_(SP|MSK)', r['page_id'])
    if not m0: continue
    season, city = m0.group(1), 'Moscow' if m0.group(2) == 'MSK' else 'SP'
    for fld in ('text', 'caption_text'):
        t = r.get(fld) or ''
        for m in pat.finditer(t):
            name = m.group(1)
            if name in SKIP: continue
            stem = name[:max(4, len(name) - 3)]
            fives = sorted({f for s, c, f in roster if c == city and s in (shift(season, -1), season, shift(season, 1))
                            and f.startswith(stem) and re.search(r' 5-', f)})
            out.append({'page_id': r['page_id'], 'block_id': r['block_id'], 'field': fld, 'season': season, 'city': city,
                        'printed': m.group(0).replace('\n', '⏎'), 'roster_fives': '|'.join(fives),
                        'supported': 'yes' if fives else 'no',
                        'context': t[max(0, m.start() - 50):m.end() + 25].replace('\n', '⏎')})
with open(HERE / 'candidates.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(len(out), 'hits;', sum(o['supported'] == 'no' for o in out), 'with no fifth of the name on the rosters')
