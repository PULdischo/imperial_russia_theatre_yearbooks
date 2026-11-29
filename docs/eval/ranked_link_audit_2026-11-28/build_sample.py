"""Ranked-link audit (2026-11-28): draw a stratified random sample of review person
mentions linked by a "+ranked" method, and write BLIND worksheets -- context plus every
candidate's roster facts, in shuffled order, without saying which one the matcher chose.

    uv run python docs/eval/ranked_link_audit_2026-11-28/build_sample.py --key-out <path outside the readers' view>

Writes worksheets_<n>.md next to this script; the answer key (matcher's choice) goes to --key-out.
"""
import argparse, csv, random, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, "pipeline")
import duckdb
from match_review_mentions import reflow

HERE = Path(__file__).parent
STRATA = [("honorific-list+ranked", 120), ("bare+ranked", 60), ("bare-sentence-initial+ranked", 20)]
SEED = 20261128
N_SHEETS = 4
CITY = {"SP": "St Petersburg", "MSK": "Moscow"}

ap = argparse.ArgumentParser(); ap.add_argument("--key-out", required=True); args = ap.parse_args()
con = duckdb.connect("outputs/full_run/imperial_theaters.duckdb", read_only=True)
rng = random.Random(SEED)

sample = []
for method, n in STRATA:
    ids = [r[0] for r in con.execute(
        "select mention_id from research.review_mention where mention_type='person' and link_method=? order by mention_id",
        [method]).fetchall()]
    sample += [(method, m) for m in rng.sample(ids, n)]
rng.shuffle(sample)

def gender(display):
    parts = [p.strip() for p in display.split(",")]
    rest = parts[1] if len(parts) > 1 else ""
    if rest.endswith(("вна", "чна", "ична")): return "female"
    if rest.endswith(("вичъ", "ичъ", "вич")): return "male"
    fam = parts[0].split(" ")[0]
    if fam.endswith(("а", "ая", "я")): return "female (by surname)"
    if fam.endswith(("ъ", "й", "ь")): return "male (by surname)"
    return "unknown"

def ranges(seasons):
    ss = sorted(set(seasons)); out = []; start = prev = None
    for s in ss:
        y = int(s[:4])
        if start is None: start = prev = s
        elif y == int(prev[:4]) + 1: prev = s
        else: out.append((start, prev)); start = prev = s
    if start: out.append((start, prev))
    return ", ".join(a if a == b else f"{a}–{b}" for a, b in out)

def facts(pid):
    p = con.execute("select display_name, person_source, first_attested_season, last_attested_season, wikidata_label, wikidata_description "
                    "from research.person where person_id=?", [pid]).fetchone()
    if not p: return f"[no person record {pid}]"
    disp, src, f, l, wl, wd = p
    groups = defaultdict(list)
    for name, first, season, city, et, head in con.execute(
            "select printed_family_name, printed_first_name, season, city, entity_type, heading_path "
            "from research.person_appearance where person_id=?", [pid]).fetchall():
        groups[(et, city, name)].append((season, head))
    lines = [f"{disp} — {gender(disp)}; attested {f or '?'}–{l or '?'}; source: {src}"]
    if wl: lines.append(f"    Wikidata: {wl} ({wd or ''})")
    for (et, city, name), rows in sorted(groups.items(), key=lambda kv: min(s for s, _ in kv[1])):
        heads = sorted({(h or "").split(" / ")[-1] for _, h in rows if h})[:3]
        lines.append(f"    {et} {city or ''}: printed «{name}» in {ranges([s for s, _ in rows])}"
                     + (f" (heading: {'; '.join(heads)})" if heads else ""))
    if not groups:
        lines.append("    (no staff-list appearance; known from other sources only)")
    return "\n".join(lines)

key_rows, items = [], []
for i, (method, mid) in enumerate(sample, 1):
    m = con.execute("select m.page_id, m.season, m.city, m.surface, m.char_start, m.char_end, m.candidate_ids, m.person_id, "
                    "coalesce(b.text, b.caption_text, ''), b.block_type, p.genre, p.printed_folio "
                    "from research.review_mention m join research.review_passage b using(block_id) "
                    "join research.review_page p on p.page_id=m.page_id where m.mention_id=?", [mid]).fetchone()
    page, season, city, surface, a, e, cands, chosen, text, btype, genre, folio = m
    t = reflow(text)
    ctx = t[max(0, a - 450):a] + "⟦" + t[a:e] + "⟧" + t[e:e + 300]
    cand_ids = [c for c in (cands or "").replace(";", ",").replace("|", ",").split(",") if c.strip()]
    cand_ids = [c.strip() for c in cand_ids]
    if str(chosen) not in cand_ids: cand_ids.append(str(chosen))
    rng.shuffle(cand_ids)
    letters = [chr(ord("a") + k) if k < 26 else f"z{k}" for k in range(len(cand_ids))]
    code = f"L{i:03d}"
    key_rows.append({"item": code, "mention_id": mid, "method": method, "page_id": page, "season": season, "city": city,
                     "surface": surface, "n_candidates": len(cand_ids),
                     "matcher_letter": letters[cand_ids.index(str(chosen))], "matcher_person_id": chosen,
                     "letters": ";".join(f"{l}={c}" for l, c in zip(letters, cand_ids))})
    body = [f"### {code}",
            f"Season {season}, {CITY.get(city, city)}, {genre} review, printed page {folio or '?'}, block type {btype}. "
            f"Scan: outputs/reviews/images/{page}.jpg",
            f"Name to identify: **{surface}**", "", "Text (line breaks joined):", "", f"> …{ctx}…", "", "Candidates:"]
    for l, c in zip(letters, cand_ids):
        body.append(f"({l}) " + facts(c))
    items.append("\n".join(body))

for k in range(N_SHEETS):
    chunk = items[k::N_SHEETS]
    (HERE / f"worksheets_{k + 1}.md").write_text(
        f"# Ranked-link audit, worksheet {k + 1} of {N_SHEETS} ({len(chunk)} items)\n\n" + "\n\n---\n\n".join(chunk) + "\n")
with open(args.key_out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(key_rows[0])); w.writeheader(); w.writerows(key_rows)
print(len(items), "items;", N_SHEETS, "worksheets; key ->", args.key_out)
