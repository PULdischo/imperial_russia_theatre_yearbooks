"""Compare blind scan readings with the transcription and with the known name forms.

    uv run python docs/eval/misread_names_2026-11-30/classify.py --key <key.csv> --answers a1.csv ... --db <copy> --out classified.csv
Outcomes:
  transcription-error   print differs from the transcription (the text is wrong at this spot)
  printed-as-transcribed  print = transcription (a printed variant, a printer's slip, or a different person)
For each, whether the PRINTED form is a name form the matcher already knows (would match as is).
"""
import argparse, csv, sys, collections, unicodedata
sys.path.insert(0, "pipeline")
from pathlib import Path
import match_review_mentions as M
csv.field_size_limit(10**9)
ap = argparse.ArgumentParser()
ap.add_argument("--key", required=True); ap.add_argument("--answers", nargs="+", required=True)
ap.add_argument("--db", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()
lex = M.build_lexicon(Path(a.db))
key = {r["item"]: r for r in csv.DictReader(open(a.key, encoding="utf-8"))}
ans = {}
for f in a.answers:
    for r in csv.DictReader(open(f, encoding="utf-8")): ans[r["item"].strip()] = r
nf = lambda s: unicodedata.normalize("NFC", (s or "").strip().strip(".,;:"))
out = []
for item, k in sorted(key.items()):
    r = ans.get(item)
    if not r:
        out.append({**k, "read": "", "confidence": "", "note": "NO ANSWER", "outcome": "missing", "read_is_known_form": ""}); continue
    read = nf(r["printed"]).replace("-\n", "").replace(" ", "")
    tr = nf(k["printed"])
    outcome = "printed-as-transcribed" if read == tr else "transcription-error"
    known = bool(lex.person.get(M.key_of(read)))
    out.append({**k, "read": read, "confidence": r["confidence"], "note": r.get("note", ""), "outcome": outcome,
                "read_is_known_form": known})
with open(a.out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
c = collections.Counter((o["kind"], o["outcome"], o["read_is_known_form"]) for o in out)
for x, n in sorted(c.items()): print(f"  {x}: {n}")
