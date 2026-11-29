"""Fault: an honorific list carried past «;» into names of the other gender (ranked-link audit L100,
«…Павлова 1-я; Легатъ 1-й, Легатъ 3-й» read as women). Walks every honorific list as
match_review_mentions.scan_block does and reports, for each name reached only by crossing «;»,
whether the name itself points to the other gender, and what production linked it to.

    uv run python docs/eval/link_faults_2026-11-29/measure_semicolon.py [--out rows.csv]
"""
import argparse, csv, re, sys, collections
sys.path.insert(0, "pipeline")
import duckdb
from match_review_mentions import (HONORIFIC, TOKEN, ORDINAL, CAP, reflow, canon_gender,
                                   SURFACE_ORDINAL, FEM_HON, MASC_HON, PUPIL_HON, person_gender)
csv.field_size_limit(10**9)
ap = argparse.ArgumentParser(); ap.add_argument("--out"); a = ap.parse_args()
con = duckdb.connect("outputs/full_run/imperial_theaters.duckdb", read_only=True)
pers = {str(r[0]): (r[1], r[2]) for r in con.execute("select person_id, display_name, canonical_family_name from research.person").fetchall()}
prod = {(r["block_id"], int(r["char_start"])): r for r in csv.DictReader(open("outputs/reviews/mentions/review_mention.csv", encoding="utf-8")) if r["mention_type"] == "person"}
blocks = {r[0]: reflow(r[1] or r[2] or "") for r in con.execute("select block_id, text, caption_text from research.review_passage").fetchall()}

def name_gender(surface):
    s = surface.strip()
    m = re.search(r"\d+-([яй])$", s)
    g = canon_gender(SURFACE_ORDINAL.sub("", s).strip().split()[0] if s else "")
    if g: return g
    if m and m.group(1) == "я": return "f"
    return None

out = []
for bid, text in blocks.items():
    for h in HONORIFIC.finditer(text):
        hon = h.group(1).strip().lower()
        hg = "f" if hon in FEM_HON else ("m" if hon in MASC_HON else None)
        pos, consumed, crossed = h.end(), 0, False
        while pos < len(text) and consumed < 40:
            t = TOKEN.match(text, pos)
            if not t or not CAP.search(t.group()):
                break
            s, b = t.start(), t.end()
            o = ORDINAL.match(text, b)
            if o: b = o.end()
            if crossed and (bid, s) in prod:
                r = prod[(bid, s)]
                ng = name_gender(r["surface"])
                pid = r["entity_id"]
                lg = person_gender(*pers[pid]) if pid in pers else None
                out.append({"block_id": bid, "char_start": s, "honorific": hon, "hon_gender": hg or "",
                            "surface": r["surface"], "name_gender": ng or "", "linked": pers.get(pid, ("",))[0],
                            "linked_gender": lg or "", "method": r["link_method"],
                            "conflict": bool(hg and ng and hg != ng),
                            "linked_against_name": bool(ng and lg and ng != lg),
                            "context": text[max(0, s - 90):s] + "⟦" + text[s:b] + "⟧"})
            consumed += 1; pos = b
            glue = re.match(r"\s*(?:,|и|;)\s*", text[pos:])
            if not glue: break
            if ";" in glue.group(): crossed = True
            pos += glue.end()
c = collections.Counter((r["hon_gender"], r["conflict"], r["linked_against_name"]) for r in out)
print("names reached only across «;»:", len(out))
for k, n in sorted(c.items(), key=lambda x: -x[1]): print(f"  honorific={k[0] or '?'} name-conflict={k[1]} linked-against-name={k[2]}: {n}")
print("by method among conflicts:", collections.Counter(r["method"] for r in out if r["conflict"]))
if a.out:
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
