#!/usr/bin/env python3
"""Draft page-scoped rules collapsing each repeated span to one copy, from the blind readings.

A spot is drafted only when the reading of the masked place equals the repeated unit (compared as in the
captions audit: surrounding punctuation and line breaks ignored). The replacement is production's OWN first
copy of the unit, character for character, so nothing but the repetition changes. Anything else (the reader
saw other letters, nothing, or more) goes to review.csv. The find string must occur once on its page (body
and captions); collapsing removes it, so a rule cannot apply twice.

Writes proposed_corrections.csv (format of docs/eval/review_text_corrections.csv) and review.csv.
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "docs/eval/captions_audit_2026-11-30"))
import compare as C  # noqa: E402

csv.field_size_limit(10 ** 9)
key = lambda s: " ".join(C.norm_tok(t) for t in C.toks(C.UNC.sub(lambda m: m.group(1) or "?", s or "")) if C.norm_tok(t))


# Read by the same reader as part of the context of a spot (not blind) and checked by Claude on the crops.
# Doubles: «X X» printed once. Letters: R010 «1-я» (an old-style figure one, looks like «ı»), R027
# «Карльхенъ—мальч.», R029 «Грунертъ». Not drafted: R015 «Аксэна» (the crop cuts the line).
EXTRA = [
    ("review_1892-93_SP_opera_p054", "Цунига— Цунига—", "Цунига—", "R003", "double; printed once"),
    ("review_1892-93_SP_opera_p054", "Моралесъ Моралесъ—", "Моралесъ—", "R003, R004", "double; printed once"),
    ("review_1899-00_MSK_all_p008", "Г-жа Журденъ Журдень—", "Г-жа Журдень—", "R036", "double; printed «Г-жа Журдень—»"),
    ("review_1900-01_SP_ballet_p029", "иней— иней—", "иней—", "R040-R046", "double; printed once"),
    ("review_1894-95_SP_ballet_p019", "г-я, Тата-", "1-я, Тата-", "R010", "an old-style figure one, read as «г»"),
    ("review_1899-00_MSK_all_p002", "Карлхень — малъч.", "Карльхенъ — мальч.", "R027, R028", "letters only (the print sets «—» close)"),
    ("review_1899-00_MSK_all_p002", "Грунерть", "Грунертъ", "R029", ""),
]
# Held by the automatic check, settled by inspection: the reader typed the list number and title with the
# spot (R006, R025, R026), or spaced the hyphen (R060); the words are the unit, printed once. R015 and R021
# are two different «солдатъ—г.» runs on one page: one rule, expected 2.
MANUAL_ITEMS = {"R006", "R025", "R026", "R060"}
PAIR = ("R015", "R021")


def main() -> None:
    spots = {r["item"]: r for r in csv.DictReader(open(HERE / "spots.csv", encoding="utf-8"))}
    ans = {r["item"]: r for r in csv.DictReader(open(HERE / "answers.csv", encoding="utf-8"))}
    blocks = {b["block_id"]: b for b in csv.DictReader(open(ROOT / "outputs/reviews/merged_full/review_block.csv", encoding="utf-8"))}
    by_page = {}
    for b in blocks.values():
        by_page.setdefault(b["page_id"], []).append(b)
    rules, review = [], []
    for it, s in spots.items():
        a = ans.get(it)
        printed = (a or {}).get("printed", "")
        if it in PAIR:
            continue
        settled = it in MANUAL_ITEMS
        if not settled and (not a or a.get("confidence") == "low" or key(printed) != key(s["unit"]) or "[?" in printed):
            review.append(dict(item=it, page_id=s["page_id"], unit=s["unit"], times=s["times"], printed=printed,
                               confidence=(a or {}).get("confidence", ""), note=(a or {}).get("note", ""),
                               why="reading differs from the repeated unit, or low/uncertain"))
            continue
        raw = blocks[s["block_id"]][s["field"]]
        words = s["unit"].split()
        unit_pat = r"\s+".join(re.escape(w) for w in words)
        m = re.search(rf"({unit_pat})((?:\s+{unit_pat}){{{int(s['times']) - 1}}})", raw)
        if not m:
            review.append(dict(item=it, page_id=s["page_id"], unit=s["unit"], times=s["times"], printed=printed,
                               confidence=a["confidence"], note=a["note"], why="run not found in the raw text"))
            continue
        find, repl = m.group(0), m.group(1)
        n = sum((b[f] or "").count(find) for b in by_page[s["page_id"]] for f in ("text", "caption_text"))
        if n != 1:
            review.append(dict(item=it, page_id=s["page_id"], unit=s["unit"], times=s["times"], printed=printed,
                               confidence=a["confidence"], note=a["note"], why=f"run occurs {n} times on the page"))
            continue
        rules.append(dict(find=find, replace=repl, scope_page_prefix=s["page_id"], expected=1,
                          evidence=f"Repeated-span sweep 2026-11-30, item {it}: the extraction repeated «{s['unit']}» "
                                   f"{s['times']} times; a blind reading of the scan (printed page {s['folio']}) has it once "
                                   f"(«{printed}», {a['confidence']}); crop outputs/reviews/repeated_spans/crops/{it}.png. "
                                   f"{a['note']}".strip()))
    # the two «солдатъ—г.» runs (R015, R021): one rule for both
    s = spots[PAIR[0]]
    raw = blocks[s["block_id"]][s["field"]]
    m = re.search(r"(солдатъ—г\.)((?:\s+солдатъ—г\.){2})", raw)
    n = sum((b[f] or "").count(m.group(0)) for b in by_page[s["page_id"]] for f in ("text", "caption_text"))
    assert n == 2, n
    rules.append(dict(find=m.group(0), replace=m.group(1), scope_page_prefix=s["page_id"], expected=2,
                      evidence="Repeated-span sweep 2026-11-30, items R015, R021: «солдатъ—г.» repeated three times at "
                               "both soldier roles (Марсель, Буа-Розе); the blind reading has each once; crops "
                               "outputs/reviews/repeated_spans/crops/R015.png, R021.png."))
    for pid, find, repl, items, note in EXTRA:
        n = sum((b[f] or "").count(find) for b in by_page[pid] for f in ("text", "caption_text"))
        assert n == 1 and find not in repl, (pid, find, n)
        rules.append(dict(find=find, replace=repl, scope_page_prefix=pid, expected=1,
                          evidence=f"Repeated-span sweep 2026-11-30, context of items {items}: read on the scan by the "
                                   f"sweep reader and checked by Claude on the crop ({note})."))
    with open(HERE / "proposed_corrections.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["find", "replace", "scope_page_prefix", "expected", "evidence"])
        w.writeheader()
        w.writerows(rules)
    with open(HERE / "review.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["item", "page_id", "unit", "times", "printed", "confidence", "note", "why"])
        w.writeheader()
        w.writerows(review)
    print(len(rules), "rules;", len(review), "to review")


if __name__ == "__main__":
    main()
