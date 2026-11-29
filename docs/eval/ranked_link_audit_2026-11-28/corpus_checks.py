"""Corpus-wide checks for the two faults the ranked-link sample exposed (2026-11-28).

A. city: the linked person never stands on any staff list in the review's city (any season),
   while some other candidate does.
B. ordinal: the print puts an ordinal right after the name («Иванова 3», «Токарева 2-я») and the
   linked person did not carry that ordinal in that season, while another candidate did.

    uv run python docs/eval/ranked_link_audit_2026-11-28/corpus_checks.py [--out flags.csv]
"""
import argparse, csv, re, sys
from collections import defaultdict
sys.path.insert(0, "pipeline")
import duckdb
from match_review_mentions import reflow

ap = argparse.ArgumentParser(); ap.add_argument("--out"); ap.add_argument("--methods", default="%ranked")
a = ap.parse_args()
con = duckdb.connect("outputs/full_run/imperial_theaters.duckdb", read_only=True)

cities = defaultdict(set); ords = defaultdict(set)
for pid, season, city, name in con.execute(
        "select person_id::varchar, season, city, printed_family_name from research.person_appearance").fetchall():
    if city in ("SP", "MSK", "Moscow"): cities[pid].add("MSK" if city == "Moscow" else city)
    m = re.search(r"\s(\d+)-[йяе]$", name or "")
    if m: ords[(pid, season)].add(m.group(1))
ORD_AFTER = re.compile(r"^\s*(\d+)(?:-?[йяеи]{1,2})?(?![\d.])")

rows = con.execute(
    "select m.mention_id, m.link_method, m.season, m.city, m.surface, m.char_end, m.person_id::varchar, m.candidate_ids, "
    "coalesce(b.text, b.caption_text, '') from research.review_mention m join research.review_passage b using(block_id) "
    "where m.mention_type='person' and m.link_method like ?", [a.methods]).fetchall()
flags, n_by = [], defaultdict(int)
for mid, meth, season, city, surface, e, pid, cands, text in rows:
    n_by[meth] += 1
    cands = [c for c in (cands or "").split("|") if c]
    city = "MSK" if city in ("MSK", "Moscow") else city
    others = [c for c in cands if c != pid]
    # A
    if cities[pid] and city not in cities[pid] and any(city in cities[c] for c in others):
        flags.append((mid, meth, season, city, surface, "A_city", ""))
    # B
    if not re.search(r"\d", surface):
        m = ORD_AFTER.match(reflow(text)[e:e + 8])
        if m:
            o = m.group(1)
            if o not in ords[(pid, season)] and any(o in ords[(c, season)] for c in others):
                flags.append((mid, meth, season, city, surface, "B_ordinal", o))
by = defaultdict(lambda: defaultdict(int))
for f in flags: by[f[1]][f[5]] += 1
ids = {f[0] for f in flags}
print("mentions checked:", dict(n_by))
for meth, c in by.items(): print(f"  {meth:32} {dict(c)}")
print("distinct flagged mentions:", len(ids))
if a.out:
    with open(a.out, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["mention_id", "method", "season", "city", "surface", "check", "printed_ordinal"]); w.writerows(flags)
