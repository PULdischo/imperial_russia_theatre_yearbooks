"""Score the PRODUCTION review text (research.review_passage, corrections applied)
against the 12 hand-typed gold pages: body text, captions, and fact-bearing tokens.

Run from the repo root:  uv run python <this> [--dump errors.csv]
"""
import csv, difflib, re, sys, argparse
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, "pipeline")
import duckdb
from gold_reviews import parse_gold_file
from schemas.review import spans_plain_text

ap = argparse.ArgumentParser(); ap.add_argument("--dump"); args = ap.parse_args()
con = duckdb.connect("outputs/full_run/imperial_theaters.duckdb", read_only=True)

MONTHS = re.compile(r"^(января|февраля|марта|апрѣля|мая|іюня|іюля|августа|сентября|октября|ноября|декабря)$")
QOPEN, QCLOSE = "«„“", "»“\""

def flat(s):
    # scoring normalisation only: line-end hyphenation removed (both sides break lines
    # differently), dashes become their own token, apostrophe variants unified,
    # caption items glued without a space ("Тарасенко.Восп-ца") separated.
    s = re.sub(r"-\s*\n\s*", "", s)
    s = re.sub(r"\s*([—–])\s*", r" \1 ", s)
    s = s.replace("’", "'").replace("‘", "'")
    s = re.sub(r"([.»)])(?=[«(А-ЯЁѢІѲA-Z])", r"\1 ", s)
    return " ".join(s.split())

def norm_tok(t):
    return t.strip(".,;:!?()[]«»„“\"'—–…*")

def tokens(text):
    return flat(text).split(" ") if text.strip() else []

def classify(toks):
    """category per gold token: number / month / title / name / other"""
    cats, in_q, prev_end = [], False, True
    for t in toks:
        opens = any(t.startswith(q) for q in QOPEN)
        if opens: in_q = True
        core = norm_tok(t)
        if re.search(r"\d", core): c = "number"
        elif MONTHS.match(core.lower()): c = "month"
        elif in_q: c = "title"
        elif core[:1].isupper() and not prev_end: c = "name"
        else: c = "other"
        cats.append(c)
        if any(t.rstrip(".,;:").endswith(q) for q in "»“") : in_q = False
        prev_end = bool(re.search(r"[.!?]$", t)) and not re.search(r"(^|\b)(г|гг|см|соч|бал|оп|т|д|ст)\.$", core + ".") if t else True
    return cats

def match_order(gold_parts, pred_parts):
    """put predicted parts into gold order by best content match (greedy)"""
    pairs = []
    for pi, p in enumerate(pred_parts):
        for gi, g in enumerate(gold_parts):
            r = difflib.SequenceMatcher(None, flat(g), flat(p), autojunk=False).ratio()
            pairs.append((r, pi, gi))
    pairs.sort(reverse=True)
    pos, used = {}, set()
    for r, pi, gi in pairs:
        if pi not in pos and gi not in used and r > 0.3:
            pos[pi] = gi; used.add(gi)
    last, keys = -1.0, []
    for pi in range(len(pred_parts)):
        last = float(pos[pi]) if pi in pos else last + 1e-3
        keys.append((last, pi))
    return [pred_parts[pi] for _, pi in sorted(keys)]

def cer(g, p):
    g, p = flat(g), flat(p)
    sm = difflib.SequenceMatcher(None, g, p, autojunk=False)
    same = sum(b.size for b in sm.get_matching_blocks())
    return max(len(g), len(p)) - same, len(g)   # approx edits (upper-bound-ish)

def word_align(gtoks, ptoks):
    """per gold token: (ok, predicted reading or '' if dropped)"""
    gn = [norm_tok(t) for t in gtoks]; pn = [norm_tok(t) for t in ptoks]
    res = [None] * len(gtoks)
    sm = difflib.SequenceMatcher(None, gn, pn, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        for k in range(i1, i2):
            if tag == "equal": res[k] = (True, ptoks[j1 + k - i1])
            elif tag == "replace":
                j = j1 + (k - i1)
                res[k] = (False, ptoks[j] if j < j2 else "")
            else: res[k] = (False, "")
    return res

rows, errs = [], []
tot = defaultdict(Counter)
for g in sorted(Path("docs/eval/gold_reviews").glob("*.txt")):
    page_id = g.stem.split("_", 1)[1]
    gold = parse_gold_file(g)
    g_body = [spans_plain_text(b.spans) for b in gold.blocks if spans_plain_text(b.spans)]
    g_cap = [spans_plain_text(b.caption) for b in gold.blocks if spans_plain_text(b.caption)]
    prod = con.execute("select coalesce(text,''), coalesce(caption_text,'') from research.review_passage "
                       "where page_id=? order by block_index", [page_id]).fetchall()
    p_body = [t for t, _ in prod if t.strip()]
    p_cap = [c for _, c in prod if c.strip()]
    for part, gp, pp in (("body", g_body, p_body), ("caption", g_cap, p_cap)):
        if not gp and not pp: continue
        pp = match_order(gp, pp)
        gtext, ptext = "\n\n".join(gp), "\n\n".join(pp)
        e, n = cer(gtext, ptext)
        gt, pt = tokens(gtext), tokens(ptext)
        al = word_align(gt, pt)
        cats = classify(gt)
        bad = sum(1 for ok, _ in al if not ok)
        rows.append((page_id, part, n, e, len(gt), bad))
        tot[part]["chars"] += n; tot[part]["edits"] += e
        tot[part]["words"] += len(gt); tot[part]["bad"] += bad
        tot[part]["extra_pred_words"] += max(0, len(pt) - len(gt))
        for (ok, pr), c, t in zip(al, cats, gt):
            if part == "body":
                tot["cat_" + c]["n"] += 1; tot["cat_" + c]["bad"] += (not ok)
            if not ok:
                errs.append((page_id, part, c, t, pr))

print(f"{'page':40} part     g_chars edits  CER    words bad  word_acc")
for r in rows:
    pid, part, n, e, w, b = r
    print(f"{pid:40} {part:8} {n:7} {e:5} {e/n if n else 0:6.3f} {w:6} {b:4} {1-b/w if w else 0:7.2%}")
for part in ("body", "caption"):
    t = tot[part]
    print(f"\nTOTAL {part}: chars {t['chars']} edits {t['edits']} CER {t['edits']/t['chars']:.3%}; "
          f"words {t['words']} misread {t['bad']} word accuracy {1-t['bad']/t['words']:.2%}")
print("\nBody tokens by category (gold side):")
for c in ("name", "title", "number", "month", "other"):
    t = tot["cat_" + c]
    if t["n"]: print(f"  {c:7} {t['n']:5} tokens, {t['bad']:4} misread  -> {1-t['bad']/t['n']:.2%} correct")
if args.dump:
    with open(args.dump, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["page_id", "part", "category", "gold", "production"]); w.writerows(errs)
    print("errors ->", args.dump)
