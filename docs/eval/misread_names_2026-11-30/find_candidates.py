"""Misread names that never became mentions: unknown capitalised names the matcher reports
(after an honorific or initials, outputs/reviews/mentions/review_mention_unknown.csv) that sit within
one or two letters of a name form the matcher knows (its generated person lexicon).

    uv run python docs/eval/misread_names_2026-11-30/find_candidates.py --db <copy.duckdb> --out candidates.csv
"""
import argparse, csv, sys, collections
sys.path.insert(0, "pipeline")
from pathlib import Path
import match_review_mentions as M
csv.field_size_limit(10**9)

def lev(a, b, cap=3):
    if abs(len(a) - len(b)) > cap: return cap + 1
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

ap = argparse.ArgumentParser(); ap.add_argument("--db", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()
lex = M.build_lexicon(Path(a.db))
keys = list(lex.person)
by_len = collections.defaultdict(list)
for k in keys: by_len[len(k)].append(k)
# source 1: the matcher's own unknown names (after an honorific or initials)
unknown = {r["normalised"]: dict(r, source="matcher-unknown")
           for r in csv.DictReader(open("outputs/reviews/mentions/review_mention_unknown.csv", encoding="utf-8"))}
# source 2: capitalised words inside a name list (pupil_list_intro reads plural honorifics and
# pupil words) that did not become a mention -- e.g. «…Эрлеръ 2, Сирышинская», where the
# honorific pass stopped at the bare digit and the bare pass records no unknowns
spans = collections.defaultdict(list)
for r in csv.DictReader(open("outputs/reviews/mentions/review_mention.csv", encoding="utf-8")):
    spans[r["block_id"]].append((int(r["char_start"]), int(r["char_end"])))
pages = {r["page_id"]: r for r in csv.DictReader(open("outputs/reviews/merged_full/review_page.csv", encoding="utf-8"))}
foreign = M.foreign_block_ids(Path("outputs/reviews/merged_full"))
listed = collections.defaultdict(lambda: {"n": 0, "seasons": set(), "ex": set()})
for b in csv.DictReader(open("outputs/reviews/merged_full/review_block.csv", encoding="utf-8")):
    pg = pages.get(b["page_id"])
    if not pg or pg["genre"] != "Ballet" or b["block_id"] in foreign: continue
    text = M.reflow(b["text"] or b["caption_text"] or "")
    for t in M.TOKEN.finditer(text):
        s0, e0 = t.start(), t.end()
        if not M.CAP.search(t.group()) or any(not (e0 <= s or s0 >= e) for s, e in spans[b["block_id"]]):
            continue
        k = M.key_of(t.group())
        if len(k) < 5 or k in M.STOP_CAPS or M.is_sentence_initial(text, s0): continue
        if not M.pupil_list_intro(text, s0): continue
        d = listed[k]; d["n"] += 1; d["seasons"].add(pg["season"]); d["ex"].add(t.group())
for k, d in listed.items():
    if k in unknown: continue
    unknown[k] = {"normalised": k, "occurrences": str(d["n"]), "seasons": " ".join(sorted(d["seasons"])),
                  "rules": "in-list", "surface_examples": " | ".join(sorted(d["ex"])), "source": "in-list"}
out = []
for r in unknown.values():
    u = r["normalised"]
    if len(u) < 5: continue
    cap = 1 if len(u) < 9 else 2
    hits = []
    for L in range(len(u) - cap, len(u) + cap + 1):
        for k in by_len.get(L, ()):
            d = lev(u, k, cap)
            if d <= cap: hits.append((d, k))
    if not hits: continue
    hits.sort()
    best = hits[0][0]
    near = sorted({k for d, k in hits if d == best})
    people = sorted({lex.person_meta[p]["display"] for k in near for p in lex.person[k]})
    out.append({"printed": r["surface_examples"], "normalised": u, "occurrences": r["occurrences"],
                "seasons": r["seasons"], "rules": r["rules"], "source": r["source"], "distance": best,
                "nearest_forms": " | ".join(near), "people": " | ".join(people[:6]), "n_people": len(people)})
out.sort(key=lambda x: (x["distance"], -int(x["occurrences"])))
with open(a.out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out), "unknown forms near a known name;", collections.Counter(x["distance"] for x in out),
      "| occurrences:", sum(int(x["occurrences"]) for x in out))
