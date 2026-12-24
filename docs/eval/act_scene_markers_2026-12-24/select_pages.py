"""Pages for the act/scene marker count (2026-12-24, RG "count the dropped act and scene markers").

Selects every ballet / «all» review page whose stored text carries at least 3 numbered items («N)» in any block, or an
enumerated_list block): 143 pages on production 5d649084. Writes each page's stored blocks to
outputs/act_scene_markers_2026-12-24/text/<page_id>.txt and splits the pages round-robin into pages_A..D.csv for four
blind scan readers. Read-only on the database."""
import csv, re, duckdb
from pathlib import Path
W = Path('outputs/act_scene_markers_2026-12-24'); (W / 'text').mkdir(parents=True, exist_ok=True)
c = duckdb.connect('outputs/full_run/imperial_theaters.duckdb', read_only=True)
rows = c.execute("""select page_id, block_index, block_type, enumerator, coalesce(text,''), coalesce(caption_text,'')
    from raw.review_block where page_id like 'review_%_ballet_%' or page_id like 'review_%_all_%'
    order by page_id, block_index""").fetchall()
fol = dict(c.execute("select page_id, printed_folio from raw.review_page").fetchall())
ITEM = re.compile(r'(?:^|[\s(])(\d{1,2})\)\s')
pages = {}
for p, bi, bt, en, t, cp in rows:
    k = len(ITEM.findall(t)) + (1 if bt == 'enumerated_list' else 0)
    if k: pages[p] = pages.get(p, 0) + k
prog = sorted(p for p, k in pages.items() if k >= 3)
for p in prog:
    with open(W / 'text' / f'{p}.txt', 'w', encoding='utf-8') as f:
        for pp, bi, bt, en, t, cp in rows:
            if pp == p:
                f.write(f'[b{bi:03d} {bt}{" " + en if en else ""}]\n{t}\n' + (f'[caption] {cp}\n' if cp else '') + '\n')
for i, x in enumerate('ABCD'):
    with open(W / f'pages_{x}.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['page_id', 'printed_folio']); [w.writerow([p, fol.get(p, '')]) for p in prog[i::4]]
print(len(prog), 'pages')
