"""Turn the scan readings into page-scoped rows for docs/eval/review_text_corrections.csv.

Every occurrence a reader read as different from the transcription (round 1: misread names + ъ/ь sample; round 2:
the remaining ъ/ь) becomes part of a rule scoped to its page. A rule's find string is the RAW text (a name split across
a printed line keeps its «-\\n»), its expected count is the number of raw occurrences on that page, and the rule is only
written when that count equals the number of occurrences READ there as an error -- so no unread occurrence is changed.
Pages where some occurrences are genuine (1905-06 SP p014 «Шолларь») get rules with surrounding text.

    uv run python docs/eval/misread_names_2026-11-30/build_corrections.py --out rules.csv
"""
import argparse, csv, re, sys, collections, unicodedata
sys.path.insert(0, "pipeline")
from pathlib import Path
import match_review_mentions as M
csv.field_size_limit(10**9)
D = Path("docs/eval/misread_names_2026-11-30")
ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); a = ap.parse_args()
nf = lambda s: unicodedata.normalize("NFC", (s or "").strip().strip(".,;:()")).replace(" ", "").replace("-\n", "")

# (page_id, transcribed) -> list of (print, kind, item); and genuine occurrences
err = collections.defaultdict(list); genuine = collections.defaultdict(list)
for r in csv.DictReader(open(D / "classified.csv", encoding="utf-8")):
    if r["outcome"] == "transcription-error":
        err[(r["page_id"], r["printed"])].append((r["read"], r["kind"], r["item"]))
k2 = {r["item"]: r for r in csv.DictReader(open(D / "answer_key_softsign.csv", encoding="utf-8"))}
for f in sorted((D / "readers_softsign").glob("soft_answers_*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        k = k2[r["item"].strip()]; rd = nf(r["printed"])
        if rd == k["printed"]:
            genuine[(k["page_id"], k["printed"])].append(r["item"])
        else:
            err[(k["page_id"], k["printed"])].append((rd, "soft-sign", r["item"]))

blocks = list(csv.DictReader(open("outputs/reviews/merged_full/review_block.csv", encoding="utf-8")))
page_text = collections.defaultdict(list)
for b in blocks:
    for fld in ("text", "caption_text"):
        if b[fld]: page_text[b["page_id"]].append(b[fld])
BREAK = r"(?:-[ \t]*\n[ \t]*)?"

def raw_pattern(word):
    return re.compile(r"(?<![А-Яа-яЀ-ЏёЁѢѣІіѲѳ])" + BREAK.join(re.escape(c) for c in word) + r"(?![А-Яа-яЀ-ЏёЁѢѣІіѲѳ])")

def carry_break(raw, word, fix):
    """Apply word -> fix to a raw occurrence that may contain a line-break hyphen."""
    m = re.search(r"-[ \t]*\n[ \t]*", raw)
    if not m: return fix
    i = m.start()                       # break sits before word[i]
    sm = [op for op in __import__("difflib").SequenceMatcher(None, word, fix).get_opcodes() if op[0] != "equal"]
    first, last = sm[0][1], sm[-1][2]
    if i <= first: j = i
    elif i >= last: j = i + (len(fix) - len(word))
    else: return None                    # break inside the edit: leave for hand
    return fix[:j] + m.group() + fix[j:]

rules, held = [], []
for (page, word), reads in sorted(err.items()):
    prints = {p for p, _, _ in reads}
    if len(prints) != 1:
        held.append((page, word, "readers disagree: " + ", ".join(sorted(prints)))); continue
    fix = prints.pop()
    txt = "\n\x00\n".join(page_text[page])
    occ = [m.group() for m in raw_pattern(word).finditer(txt)]
    if (page, word) in genuine:
        held.append((page, word, f"{len(genuine[(page, word)])} genuine occurrence(s) on the page: contextual rules needed")); continue
    if len(occ) != len(reads):
        held.append((page, word, f"{len(occ)} raw occurrence(s) on the page, {len(reads)} read")); continue
    for raw, n in collections.Counter(occ).items():
        rep = carry_break(raw, word, fix)
        if rep is None:
            held.append((page, word, f"line break inside the edit: {raw!r}")); continue
        # substring count must equal the word-bounded count (no hits inside other words)
        sub = sum(t.count(raw) for t in page_text[page])
        if sub != n:
            held.append((page, word, f"{raw!r}: {sub} substring hits vs {n} words")); continue
        kinds = sorted({k for _, k, _ in reads}); items = sorted(i for _, _, i in reads)
        rules.append({"find": raw, "replace": rep, "scope_page_prefix": page, "expected": n,
                      "evidence": f"Scan-read 2026-11-30 (blind, word masked; docs/eval/misread_names_2026-11-30, items {' '.join(items)}): "
                                  f"printed «{fix}», transcribed «{word}» ({'/'.join(kinds)})."})
with open(a.out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["find", "replace", "scope_page_prefix", "expected", "evidence"]); w.writeheader(); w.writerows(rules)
print(len(rules), "rules covering", sum(r["expected"] for r in rules), "occurrences;", len(held), "held:")
for h in held: print("  HELD", h)
