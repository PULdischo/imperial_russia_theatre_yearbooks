"""Blind scan-reading worksheets: each item is one printed word (a suspected misread name, or a sample of the
ъ/ь name spellings) with its context MASKED, so the reader reads the print rather than confirming the transcription.

    uv run python docs/eval/misread_names_2026-11-30/build_worksheets.py --key-out <path>
"""
import argparse, csv, random, sys, collections, re
sys.path.insert(0, "pipeline")
from pathlib import Path
import duckdb
import match_review_mentions as M
csv.field_size_limit(10**9)
D = Path("docs/eval/misread_names_2026-11-30")
ap = argparse.ArgumentParser(); ap.add_argument("--key-out", required=True); a = ap.parse_args()
rng = random.Random(20261130)

SUSPECT = """Іѳедорова Іѳедоровъ Оедорова Осоктистова Іѳомичевъ Іокинымъ Леватъ Летать Летатъ Левать Левате
Тимовеева Сидова Петина Букина Шеламытова Шеламытовъ Молаховъ Андерсенъ Сирышинская Сирышшинская Спрышмнская
Стукалкинъ Бекефіи Армсеймера Аванасьева Аоянасьева Шарпантє Друганова Драгушева Барышштовъ Лстафьева Ас-1тафьева
Пукарева Пршебылецкая Никитана Порохникова Пороховника Туцицына Кувшинская Курминская Рявцевъ Тихомимировъ Чичелова
Можицкая Кочетковская Гращіенко Шсбергъ Лёняни Дріио Лангамера Ваильевъ Валиничь Калининъ Прѣсникова Миленскій
Цѣлибѣева Барковой Розановичъ Салинъ Поллинскій""".split()
items = []
for r in csv.DictReader(open(D / "occurrences.csv", encoding="utf-8")):
    if r["printed"] in SUSPECT:
        items.append(dict(r, kind="suspect"))
# ъ/ь: person-mention surfaces ending consonant+ь whose ъ form also occurs; two per form
con = duckdb.connect("outputs/full_run/imperial_theaters.duckdb", read_only=True)
rows = con.execute("""
    with s as (select surface, count(*) n from research.review_mention where mention_type='person' group by 1)
    select m.surface, m.block_id, m.page_id, m.season, m.city, m.char_start, p.printed_folio
    from research.review_mention m join research.review_page p on p.page_id = m.page_id
    join s a on a.surface = m.surface join s b on b.surface = regexp_replace(a.surface, 'ь$', 'ъ')
    where m.mention_type='person' and regexp_matches(m.surface, '[бвгджзклмнпрстфхцчшщ]ь$')""").fetchall()
by = collections.defaultdict(list)
for r in rows: by[r[0]].append(r)
text = {r[0]: M.reflow(r[1] or r[2] or "") for r in con.execute("select block_id, text, caption_text from research.review_passage").fetchall()}
for surf, rs in by.items():
    for s, bid, pid, season, city, cs, folio in rng.sample(rs, min(2, len(rs))):
        t = text[bid]; e = cs + len(s)
        items.append({"printed": s, "normalised": M.key_of(s), "season": season, "city": city, "page_id": pid,
                      "block_id": bid, "char_start": cs, "printed_folio": folio or "", "kind": "soft-sign",
                      "context": t[max(0, cs - 90):cs] + "⟦" + s + "⟧" + t[e:e + 40]})
rng.shuffle(items)
key, sheets = [], collections.defaultdict(list)
for i, it in enumerate(items, 1):
    code = f"N{i:03d}"
    masked = re.sub(r"⟦[^⟧]*⟧", "⟦ ? ⟧", it["context"])
    key.append({"item": code, **{k: it[k] for k in ("kind", "printed", "season", "city", "page_id", "block_id", "char_start")}})
    sheets[(i - 1) % 4].append(f"### {code}\nScan: outputs/reviews/images/{it['page_id']}.jpg (printed page {it['printed_folio'] or '?'})"
                               f"\nSeason {it['season']}, {it['city']}.\n\n> …{masked}…\n")
for k, chunk in sheets.items():
    (D / f"worksheet_{k + 1}.md").write_text(f"# Scan reading, worksheet {k + 1} ({len(chunk)} items)\n\n" + "\n---\n\n".join(chunk), encoding="utf-8")
with open(a.key_out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(key[0])); w.writeheader(); w.writerows(key)
print(len(items), "items:", collections.Counter(i["kind"] for i in items), "| pages:", len({i["page_id"] for i in items}))
