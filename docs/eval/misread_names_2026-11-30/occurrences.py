"""Every occurrence of the distance-1/2 candidates (candidates.csv), with context and a plausibility
test: is a near-match person on a staff list in the review's city that season, of a gender compatible
with the word's form and the honorific/list that introduces it?

    uv run python docs/eval/misread_names_2026-11-30/occurrences.py --db <copy.duckdb>
"""
import argparse, csv, sys, collections
sys.path.insert(0, "pipeline")
from pathlib import Path
import match_review_mentions as M
csv.field_size_limit(10**9)
ap = argparse.ArgumentParser(); ap.add_argument("--db", required=True); a = ap.parse_args()
D = Path("docs/eval/misread_names_2026-11-30")
lex = M.build_lexicon(Path(a.db))
cands = {r["normalised"]: r for r in csv.DictReader(open(D / "candidates.csv", encoding="utf-8")) if r["distance"] != "0"}
spans = collections.defaultdict(list)
for r in csv.DictReader(open("outputs/reviews/mentions/review_mention.csv", encoding="utf-8")):
    spans[r["block_id"]].append((int(r["char_start"]), int(r["char_end"])))
pages = {r["page_id"]: r for r in csv.DictReader(open("outputs/reviews/merged_full/review_page.csv", encoding="utf-8"))}
foreign = M.foreign_block_ids(Path("outputs/reviews/merged_full"))
out = []
for b in csv.DictReader(open("outputs/reviews/merged_full/review_block.csv", encoding="utf-8")):
    pg = pages.get(b["page_id"])
    if not pg or pg["genre"] != "Ballet" or b["block_id"] in foreign: continue
    text = M.reflow(b["text"] or b["caption_text"] or "")
    for t in M.TOKEN.finditer(text):
        k = M.key_of(t.group())
        if k not in cands: continue
        s0, e0 = t.start(), t.end()
        if any(not (e0 <= s or s0 >= e) for s, e in spans[b["block_id"]]): continue
        c = cands[k]
        near = [f.strip() for f in c["nearest_forms"].split("|")]
        pids = sorted({p for f in near for p in lex.person.get(f, [])})
        intro = M.pupil_list_intro(text, s0)
        hon = intro or (M.HONORIFIC.search(text[max(0, s0 - 12):s0]) or [None, ""])[1] or ""
        want = M.surface_gender(t.group(), hon) or M.canon_gender(t.group())
        city = pg["city"]
        plaus = []
        for p in pids:
            here = city in (lex.city_by_season.get((p, pg["season"])) or ())
            g = lex.person_meta.get(p, {}).get("gender")
            if here and not (want and g and want != g):
                plaus.append(lex.person_meta[p]["display"])
        out.append({"printed": t.group(), "normalised": k, "distance": c["distance"], "season": pg["season"],
                    "city": city, "page_id": b["page_id"], "block_id": b["block_id"], "char_start": s0,
                    "printed_folio": pg.get("printed_folio", ""), "introducer": hon,
                    "plausible_here": " | ".join(plaus), "near_people": c["people"],
                    "context": text[max(0, s0 - 90):s0] + "⟦" + t.group() + "⟧" + text[e0:e0 + 40]})
out.sort(key=lambda r: (not r["plausible_here"], r["season"], r["page_id"]))
with open(D / "occurrences.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
n = collections.Counter(bool(r["plausible_here"]) for r in out)
print(len(out), "occurrences;", n[True], "with a plausible near-match on that city's list that season;",
      len({r["normalised"] for r in out if r["plausible_here"]}), "forms")
