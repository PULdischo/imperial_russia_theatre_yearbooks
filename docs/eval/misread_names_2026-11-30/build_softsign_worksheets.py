"""Every remaining occurrence of the ъ/ь name spellings (round 2: RG "Read the rest first"), blind, word masked.
Occurrences are found in the reflowed text of every review block (all genres), so names split across a printed
line are included; the 28 read in round 1 are left out.

    uv run python docs/eval/misread_names_2026-11-30/build_softsign_worksheets.py --key-out <path>
"""
import argparse, csv, re, random, sys, collections
sys.path.insert(0, "pipeline")
from pathlib import Path
import match_review_mentions as M
csv.field_size_limit(10**9)
D = Path("docs/eval/misread_names_2026-11-30")
FORMS = """Легать Галать Аслинь Шолларь Мендесь Вельсь Гиллерть Кустерерь Кякшть Рощь Аспергерь Биберь Валининь
Гейтень Николаидесь Борегарь Мордкинь Литавкинь""".split()
ap = argparse.ArgumentParser(); ap.add_argument("--key-out", required=True); ap.add_argument("--sheets", type=int, default=5)
a = ap.parse_args()
done = {(r["block_id"], int(r["char_start"])) for r in csv.DictReader(open(D / "answer_key.csv", encoding="utf-8")) if r["kind"] == "soft-sign"}
pages = {r["page_id"]: r for r in csv.DictReader(open("outputs/reviews/merged_full/review_page.csv", encoding="utf-8"))}
pat = re.compile(r"(?<![А-Яа-яЀ-ЏёЁѢѣІіѲѳ])(" + "|".join(FORMS) + r")(?![А-Яа-яЀ-ЏёЁѢѣІіѲѳ])")
items = []
for b in csv.DictReader(open("outputs/reviews/merged_full/review_block.csv", encoding="utf-8")):
    for field in ("text", "caption_text"):
        t = M.reflow(b[field] or "")
        for m in pat.finditer(t):
            if (b["block_id"], m.start()) in done: continue
            pg = pages[b["page_id"]]
            items.append({"printed": m.group(1), "page_id": b["page_id"], "block_id": b["block_id"], "field": field,
                          "char_start": m.start(), "season": pg["season"], "city": pg["city"], "genre": pg["genre"],
                          "printed_folio": pg.get("printed_folio", ""),
                          "context": t[max(0, m.start() - 90):m.start()] + "⟦ ? ⟧" + t[m.end():m.end() + 40]})
rng = random.Random(202611302); rng.shuffle(items)
key, sheets = [], collections.defaultdict(list)
for i, it in enumerate(items, 1):
    code = f"S{i:03d}"
    key.append({"item": code, "kind": "soft-sign", **{k: it[k] for k in ("printed", "season", "city", "page_id", "block_id", "field", "char_start")}})
    sheets[(i - 1) % a.sheets].append(f"### {code}\nScan: outputs/reviews/images/{it['page_id']}.jpg (printed page {it['printed_folio'] or '?'})"
                                     f"\nSeason {it['season']}, {it['city']} ({it['genre']}{', caption' if it['field'] == 'caption_text' else ''}).\n\n> …{it['context']}…\n")
for k, chunk in sheets.items():
    (D / f"worksheet_softsign_{k + 1}.md").write_text(f"# Scan reading, ъ/ь round, worksheet {k + 1} ({len(chunk)} items)\n\n" + "\n---\n\n".join(chunk), encoding="utf-8")
with open(a.key_out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(key[0])); w.writeheader(); w.writerows(key)
print(len(items), "items on", len({i["page_id"] for i in items}), "pages:", collections.Counter(i["printed"] for i in items).most_common())
