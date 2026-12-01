#!/usr/bin/env python3
"""Settle each disputed caption spot from the two blind readings, and draft corrections.

Inputs: second_read/answer_key.csv (production span, first reading, context) and
second_read/answers_NN.csv (the second reader's blind answer).

Verdicts
  production_wrong   second reading = first reading, both high/medium confidence:
                     the print says what the readers say; production misread it.
  production_right   second reading = production: the first reader slipped.
  rg                 the two readings disagree, or either is low confidence.

Writes resolved.csv (every item) and proposed_corrections.csv in the format of
docs/eval/review_text_corrections.csv (find, replace, scope_page_prefix, expected,
evidence), one row per production_wrong item whose span can be located exactly once in
the raw caption text of its page. Items that cannot be located go to resolved.csv with
locate='not found' for hand drafting. Nothing is applied.
"""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import compare as C  # noqa: E402

EMPTY = {"∅", "", "nan"}


def key(s) -> str:
    s = "" if s is None or (isinstance(s, float)) else str(s)
    if s.strip() in EMPTY:
        return ""
    s = C.UNC.sub(lambda m: m.group(1) or "?", s)
    return " ".join(C.norm_tok(t) for t in C.toks(s) if C.norm_tok(t))


SEP = r"(?:\s*[—–]\s*|-\n|\s+|(?<=[.»)]))"


def locate(raw: str, span: str) -> list[re.Match]:
    """Find the production span in the raw caption. The comparison smoothed over dashes,
    line-end hyphens and labels glued without a space; the pattern allows for each."""
    words = C.toks(span)
    if not words:
        return []
    return list(re.finditer(SEP.join(re.escape(w) for w in words), raw))


def page_count(fields: list[str], s: str) -> int:
    return sum(v.count(s) for v in fields)


def letters_only(core: str, production: str, reading: str) -> str | None:
    """Change only the letters of each misread word; every other character of the
    production span (dashes, quotes, brackets, spacing, line breaks) stays as it is.
    The comparison stripped punctuation, so punctuation was never verified and is never
    changed here. None when the two sides do not have the same number of words."""
    pw, rw = C.toks(production), C.toks(reading)
    if len(pw) != len(rw) or not pw:
        return None
    out, cur = [], 0
    for p, r in zip(pw, rw):
        cp, cr = C.norm_tok(p), C.norm_tok(r)
        i = core.find(cp, cur)
        if i < 0:
            return None
        out.append(core[cur:i] + cr)
        cur = i + len(cp)
    out.append(core[cur:])
    new = "".join(out)
    # guard: only letters may differ (glued, repeated spans can misalign the word walk)
    nonletters = lambda x: [c for c in x if not c.isalnum()]
    return new if nonletters(new) == nonletters(core) else None


def draft(cap: str, fields: list[str], m: re.Match, reading: str, left: str, production: str = ""):
    """Widen the matched span word by word until it occurs once on the page (body and
    captions); the replacement changes letters only (letters_only)."""
    s, e = m.start(), m.end()
    new = letters_only(cap[s:e], production, reading)
    if new is None or new == cap[s:e]:
        return None
    for _ in range(8):
        if page_count(fields, cap[s:e]) == 1:
            break
        ls = re.search(r"\S+\s*$", cap[:s])      # previous word
        re_ = re.match(r"\s*\S+", cap[e:])      # next word
        if ls:
            s = ls.start()
        elif re_:
            e = e + re_.end()
        else:
            break
        if page_count(fields, cap[s:e]) != 1 and re_:
            e = e + re_.end()
    else:
        return None
    if page_count(fields, cap[s:e]) != 1:
        return None
    find = cap[s:e]
    return find, find[: m.start() - s] + new + find[m.end() - s:]


def already_applied() -> bool:
    """True once round 1 is in review_text_corrections.csv: from then on production's text no longer
    holds the spans this script was written against, and a rerun would overwrite the round-1 record
    (proposed_corrections.csv, resolved.csv) with almost nothing. Round 2 lives in draft_round2.py."""
    applied = {(r["find"], r["scope_page_prefix"]) for r in csv.DictReader(
        open(C.ROOT / "docs/eval/review_text_corrections.csv", encoding="utf-8"))}
    ours = [(r["find"], r["scope_page_prefix"]) for r in csv.DictReader(
        open(HERE / "proposed_corrections.csv", encoding="utf-8"))]
    return bool(ours) and all(k in applied for k in ours)


def main() -> None:
    if already_applied():
        sys.exit("resolve.py: round 1 is already applied (its rules are in review_text_corrections.csv); "
                 "not overwriting proposed_corrections.csv / resolved.csv. Round 2: draft_round2.py.")
    sr = HERE / "second_read"
    k = pd.read_csv(sr / "answer_key.csv", dtype=str).fillna("")
    a = pd.concat([pd.read_csv(f, dtype=str) for f in sorted(sr.glob("answers_*.csv")) if " " not in f.name]).fillna("")
    a = a.drop_duplicates("item", keep="last")
    df = k.merge(a, on="item", how="left")
    blocks = pd.read_csv(C.ROOT / "outputs/reviews/merged_full/review_block.csv", dtype=str,
                         keep_default_na=False)
    fields_by_page = {p: list(g.text) + list(g.caption_text) for p, g in blocks.groupby("page_id")}
    caps_by_page = {p: [c for c in g.caption_text if c] for p, g in blocks.groupby("page_id")}
    reads = C.load_readings(HERE / "readings")
    conf1, unc1 = {}, {}
    for pid, o in reads.items():
        for x in o["captions"]:
            conf1[(pid, str(x.get("k")))] = x.get("confidence", "")
            u = {C.norm_tok(w) for t in x.get("uncertain", []) for w in C.toks(t)}
            u |= {C.norm_tok(w) for m in C.UNC.finditer(x.get("text", "")) for w in C.toks(m.group(1) or "?")}
            unc1[(pid, str(x.get("k")))] = u

    rows, corr = [], []
    for r in df.itertuples():
        first_conf = {conf1.get((r.page_id, k_), "") for k_ in r.captions.split(",") if k_}
        low = (r.confidence == "low") or ("low" in first_conf) or not r.printed
        s2, s1, sp = key(r.printed), key(r.first_reading), key(r.production)
        if not r.printed:
            v = "unanswered"
        elif s2 == s1 and ("[?" in r.printed or "[gap]" in r.printed or
                           any(C.norm_tok(w) in set().union(*[unc1.get((r.page_id, k_), set())
                                                              for k_ in r.captions.split(",") if k_] or [set()])
                               for w in C.toks(r.first_reading))):
            v = "rg"  # agreed, but a reader marked the letters as uncertain
        elif s2 == s1 and not low and not s1:
            # both readers see nothing here: a deletion. Never drafted automatically --
            # in the pilot runs most were words printed elsewhere in the same caption.
            v = "rg_deletion"
        elif s2 == s1 and not low:
            v = "production_wrong"
        elif s2 == sp:
            v = "production_right"
        else:
            v = "rg"
        loc = ""
        if v == "production_wrong" and r.production.strip():
            fields = fields_by_page.get(r.page_id, [])
            hits = [(cap, m) for cap in caps_by_page.get(r.page_id, []) for m in locate(cap, r.production)]
            if len(hits) > 1 and r.left:
                # several places: keep the one whose preceding words match the context
                lk = key(r.left)[-40:]
                best = [h for h in hits if key(h[0][:h[1].start()]).endswith(lk)] or hits
                hits = best if len(best) == 1 else hits
            res = draft(hits[0][0], fields, hits[0][1], r.first_reading, r.left, r.production) \
                if len(hits) == 1 else None
            if res:
                loc = "ok"
            elif not hits:
                loc = "not found"
            elif len(hits) > 1:
                loc = f"{len(hits)} places"
            else:
                core = hits[0][0][hits[0][1].start():hits[0][1].end()]
                lo = letters_only(core, r.production, r.first_reading)
                loc = ("word count differs (spacing or punctuation change)" if lo is None
                       else "no letter change (punctuation or spacing only)" if lo == core
                       else "not unique on page")
            if res:
                corr.append(dict(find=res[0], replace=res[1], scope_page_prefix=r.page_id, expected=1,
                                 evidence=f"Captions audit 2026-11-30, item {r.item}: two blind readings of the scan "
                                          f"(printed page {r.folio}) agree on «{r.first_reading}» where production has "
                                          f"«{r.production}»; crops outputs/reviews/caption_audit/crops/{r.page_id}__c*.png "
                                          f"and second/{r.item}.png. {r.note}".strip()))
        elif v == "production_wrong":
            loc = "insertion (production has nothing here)"
        rows.append(dict(item=r.item, page_id=r.page_id, folio=r.folio, captions=r.captions,
                         production=r.production, first_reading=r.first_reading, second_reading=r.printed,
                         second_confidence=r.confidence, first_confidence=",".join(sorted(first_conf)),
                         verdict=v, locate=loc, note=r.note, left=r.left, right=r.right))
    out = pd.DataFrame(rows)
    out.to_csv(HERE / "resolved.csv", index=False)
    with open(HERE / "proposed_corrections.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["find", "replace", "scope_page_prefix", "expected", "evidence"])
        w.writeheader()
        w.writerows(corr)
    print(out.verdict.value_counts().to_string())
    print(out[out.verdict == "production_wrong"].locate.value_counts().to_string())
    print(len(corr), "draft corrections")


if __name__ == "__main__" and "--fold" not in sys.argv:
    main()


def fold_repeats() -> None:
    """A span found in several places on a page becomes one rule with expected = n, but
    only when every place is its own confirmed item with the same reading and the span
    occurs nowhere else on the page (body included)."""
    res = pd.read_csv(HERE / "resolved.csv", dtype=str).fillna("")
    blocks = pd.read_csv(C.ROOT / "outputs/reviews/merged_full/review_block.csv", dtype=str, keep_default_na=False)
    fields = {p: list(g.text) + list(g.caption_text) for p, g in blocks.groupby("page_id")}
    corr = pd.read_csv(HERE / "proposed_corrections.csv", dtype=str)
    add = []
    multi = res[res.locate.str.endswith("places")]
    for (pid, p, r), g in multi.groupby(["page_id", "production", "first_reading"]):
        n_places = int(g.locate.iloc[0].split()[0])
        caps = [c for c in fields.get(pid, [])]
        found = sum(len(locate(c, p)) for c in caps)
        exact = [m.group(0) for c in caps for m in locate(c, p)]
        new = letters_only(exact[0], p, r) if exact else None
        if (new and new != exact[0] and len(g) == n_places == found and len(set(exact)) == 1
                and page_count(caps, exact[0]) == n_places):
            add.append(dict(find=exact[0], replace=new, scope_page_prefix=pid,
                            expected=n_places,
                            evidence=f"Captions audit 2026-11-30, items {', '.join(g['item'])}: two blind readings agree "
                                     f"on «{r}» at all {n_places} places on the page; crops in "
                                     f"outputs/reviews/caption_audit/second/."))
            res.loc[g.index, "locate"] = "ok (folded)"
    pd.concat([corr, pd.DataFrame(add)]).to_csv(HERE / "proposed_corrections.csv", index=False)
    res.to_csv(HERE / "resolved.csv", index=False)
    print(len(add), "folded rules;", (res.locate.str.startswith("ok")).sum(), "items covered")


if __name__ == "__main__" and "--fold" in sys.argv:
    if already_applied():
        sys.exit("resolve.py --fold: round 1 is already applied; not rewriting its files.")
    fold_repeats()
