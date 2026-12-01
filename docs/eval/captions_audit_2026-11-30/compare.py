#!/usr/bin/env python3
"""Compare blind caption readings with the production captions, word by word.

Reads readings/batch_*.jsonl (one reader per batch; a second reader's file is
readings2/batch_*.jsonl) and writes:

  diffs.csv        one row per disagreement between a reading and production,
                   attributed to the production block, with a class
  pages.csv        per page: captions in production / read, words, disagreements
  gold_score.csv   on the gold pages: reader vs gold and production vs gold

Scoring normalisation is the one used in review_text_measurement_2026-11-28:
line-end hyphenation removed, dashes their own token, glued caption items split,
surrounding punctuation stripped. Line breaks and layout are not compared.

Run from the repo root:  uv run python docs/eval/captions_audit_2026-11-30/compare.py [--readings DIR]
"""
from __future__ import annotations
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

import duckdb
import pandas as pd

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))
from gold_reviews import parse_gold_file          # noqa: E402
from schemas.review import spans_plain_text       # noqa: E402

UNC = re.compile(r"\[\?([^\]]*)\]")


def flat(s: str) -> str:
    s = re.sub(r"-\s*\n\s*", "", s)
    s = re.sub(r"\s*([—–])\s*", r" \1 ", s)
    s = s.replace("’", "'").replace("‘", "'")
    s = re.sub(r"([.»)])(?=[«(А-ЯЁѢІѲA-Z])", r"\1 ", s)
    return " ".join(s.split())


def norm_tok(t: str) -> str:
    return t.strip(".,;:!?()[]«»„“\"'—–…*")


def toks(s: str) -> list[str]:
    s = UNC.sub(lambda m: m.group(1) or "?", s or "")
    return [t for t in flat(s).split(" ") if norm_tok(t)]


def match(a: list[str], b: list[str]) -> list[tuple[int | None, int | None]]:
    """Pair items of a and b by best content match (greedy); unpaired get None."""
    pairs = sorted(((difflib.SequenceMatcher(None, flat(x), flat(y), autojunk=False).ratio(), i, j)
                    for i, x in enumerate(a) for j, y in enumerate(b)), reverse=True)
    ai, bj, out = set(), set(), []
    for r, i, j in pairs:
        if r > 0.3 and i not in ai and j not in bj:
            ai.add(i); bj.add(j); out.append((i, j))
    out += [(i, None) for i in range(len(a)) if i not in ai]
    out += [(None, j) for j in range(len(b)) if j not in bj]
    return out


def classify(p: str, r: str) -> str:
    pn, rn = norm_tok(p), norm_tok(r)
    if not pn:
        return "missing_in_production"
    if not rn:
        return "extra_in_production"
    if pn.lower() == rn.lower():
        return "case"
    tr = str.maketrans("ьеиоѲ", "ъѣііѳ")
    if pn.translate(tr).lower() == rn.translate(tr).lower():
        return "letter_ъь_ѣе_іи_ѳ"
    if re.fullmatch(r"(?:\d|[а-яѣі])-ж[аи]|[1іl]", pn, re.I) or re.search(r"\d-ж", pn):
        return "honorific"
    if difflib.SequenceMatcher(None, pn, rn).ratio() >= 0.6:
        return "letters"
    return "word"


def word_diffs(prod: str, read: str):
    pt, rt = toks(prod), toks(read)
    pn, rn = [norm_tok(t) for t in pt], [norm_tok(t) for t in rt]
    sm = difflib.SequenceMatcher(None, pn, rn, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        n = max(i2 - i1, j2 - j1)
        if tag == "replace" and (i2 - i1) != (j2 - j1):
            out.append((" ".join(pt[i1:i2]), " ".join(rt[j1:j2]), "word" if n > 1 else None))
            continue
        for k in range(n):
            p = pt[i1 + k] if i1 + k < i2 else ""
            r = rt[j1 + k] if j1 + k < j2 else ""
            out.append((p, r, None))
    return [(p, r, c or classify(p, r)) for p, r, c in out], len(pn)


def load_readings(d: Path) -> dict[str, dict]:
    out = {}
    for f in sorted(p for p in d.glob("batch_*.jsonl") if " " not in p.name):  # skip sync-conflict copies («batch_01 2.jsonl»)
        for line in f.read_text().splitlines():
            if line.strip():
                o = json.loads(line)
                out[o["page_id"]] = o
    return out


def neighbours(pid: str) -> list[str]:
    stem, n = pid.rsplit("_p", 1)
    return [f"{stem}_p{int(n) + d:03d}" for d in (-1, 1)]


def classify_structural(c, prod, reads, diffs) -> None:
    """Re-class word-level extras and gaps that are not misreadings.

    misfiled           a caption word missing here is in production's captions on the
                       neighbouring page (or an extra word here is in the reader's
                       captions there): the caption is filed under the wrong page.
    running_text       four or more words on a page that production has in a caption and
                       the reader does not: review text stored as a caption. The column
                       also_in_body says whether production ALSO has it in the body; if
                       not, dropping it from the caption would lose it.
    """
    body = c.sql("""select page_id, string_agg(coalesce(text,''), ' ') t from raw.review_block
                    where block_type <> 'figure' group by 1""").df().set_index("page_id").t.to_dict()
    pcap = prod.groupby("page_id").caption_text.apply(lambda s: " ".join(s.fillna(""))).to_dict()
    rcap = {p: " ".join(x.get("text", "") for x in o["captions"]) for p, o in reads.items()}
    bag = lambda s: {norm_tok(t) for t in toks(s or "")}
    by_page: dict[str, list[dict]] = {}
    for d in diffs:
        by_page.setdefault(d["page_id"], []).append(d)
    for pid, ds in by_page.items():
        nb_p = set().union(*(bag(pcap.get(n)) for n in neighbours(pid)))
        nb_r = set().union(*(bag(rcap.get(n)) for n in neighbours(pid)))
        # Judged per page, not per word: common words («балетъ», «г-жа») are on every page.
        for cls, side, nb in (("missing_in_production", "reading", nb_p),
                              ("extra_in_production", "production", nb_r)):
            run = [d for d in ds if d["cls"] == cls]
            if len(run) >= 3 and sum(norm_tok(d[side]) in nb for d in run) >= 0.7 * len(run):
                for d in run:
                    d["cls"] = "misfiled"
        extra = [d for d in ds if d["cls"] == "extra_in_production"]
        if len(extra) >= 4:
            btoks = bag(body.get(pid))
            for d in extra:
                d["cls"] = "running_text"
                d["also_in_body"] = norm_tok(d["production"]) in btoks


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--readings", default=str(HERE / "readings"))
    ap.add_argument("--out", default=str(HERE))
    ap.add_argument("--blocks", help="read captions from a review_block.csv (e.g. a corrected copy) instead of production")
    a = ap.parse_args()
    out = Path(a.out)
    reads = load_readings(Path(a.readings))
    c = duckdb.connect(str(ROOT / "outputs/full_run/imperial_theaters.duckdb"), read_only=True)
    prod = c.sql("""select page_id, block_id, block_index, caption_text from raw.review_block
                    where block_type='figure' order by page_id, block_index""").df()
    if a.blocks:
        b = pd.read_csv(a.blocks, dtype=str, keep_default_na=False).set_index("block_id").caption_text
        prod["caption_text"] = prod.block_id.map(b)
    diffs, pages = [], []
    for pid, g in prod.groupby("page_id"):
        if pid not in reads:
            continue
        rc = [x for x in reads[pid]["captions"] if (x.get("text") or "").strip()]
        ptexts, rtexts = list(g.caption_text.fillna("")), [x["text"] for x in rc]
        # A production block may hold several printed labels and vice versa. With the
        # same count on both sides, pair caption by caption; otherwise compare the
        # page's captions as one text (word alignment copes with the regrouping).
        units = []
        if len(ptexts) != len(rtexts) or len(ptexts) == 1:
            units.append((list(g.block_id), "\n".join(ptexts), "\n".join(rtexts), rc))
        else:
            for i, j in match(ptexts, rtexts):
                units.append(([g.block_id.iloc[i]] if i is not None else [],
                              ptexts[i] if i is not None else "",
                              rtexts[j] if j is not None else "",
                              [rc[j]] if j is not None else []))
        n_words = 0
        page_diffs = []
        for bids, ptxt, rtxt, rmeta in units:
            ds, nw = word_diffs(ptxt, rtxt)
            n_words += nw
            unc = {norm_tok(w) for m in rmeta for u in m.get("uncertain", []) for w in toks(u)}
            sig = " ".join(m.get("signature", "") for m in rmeta)
            conf = ",".join(sorted({m.get("confidence", "") for m in rmeta}))
            for p, r, cl in ds:
                if cl == "extra_in_production" and norm_tok(p) and norm_tok(p) in {norm_tok(t) for t in toks(sig)}:
                    cl = "signature"
                page_diffs.append(dict(page_id=pid, block_ids=" ".join(bids), production=p, reading=r, cls=cl,
                                  reader_uncertain=any(norm_tok(w) in unc for w in r.split()),
                                  reader_confidence=conf,
                                  context_production=ptxt.replace("\n", " / ")[:240],
                                  context_reading=rtxt.replace("\n", " / ")[:240]))
        # A word dropped in one place and present in another on the same page is a
        # reordering (photo labels read in a different order), not a misreading.
        extra = [d for d in page_diffs if d["cls"] == "extra_in_production"]
        for d in page_diffs:
            if d["cls"] == "missing_in_production":
                hit = next((e for e in extra if norm_tok(e["production"]) == norm_tok(d["reading"])), None)
                if hit:
                    extra.remove(hit)
                    d["cls"] = hit["cls"] = "order"
        diffs += page_diffs
        n_bad = sum(d["cls"] not in ("case", "signature", "order") for d in page_diffs)
        pages.append(dict(page_id=pid, prod_captions=len(ptexts), read_captions=len(rtexts),
                          words=n_words, disagreements=n_bad,
                          confidence=",".join(sorted({x.get("confidence", "") for x in rc})),
                          page_note=reads[pid].get("page_note", "")))
    classify_structural(c, prod, reads, diffs)
    for p in pages:
        p["disagreements"] = sum(d["cls"] not in ("case", "signature", "order")
                                 for d in diffs if d["page_id"] == p["page_id"])
    pd.DataFrame(diffs).to_csv(out / "diffs.csv", index=False)
    pg = pd.DataFrame(pages)
    pg.to_csv(out / "pages.csv", index=False)

    gold_rows = []
    for gf in sorted((ROOT / "docs/eval/gold_reviews").glob("*.txt")):
        pid = gf.stem.split("_", 1)[1]
        if pid not in reads:
            continue
        gold = parse_gold_file(gf)
        gparts = [t for t in (spans_plain_text(b.caption) for b in gold.blocks) if t]
        if not gparts:
            continue
        gcap = "\n".join(gparts)

        def in_gold_order(parts: list[str]) -> str:
            pos = {j: i for i, j in match(gparts, parts) if i is not None and j is not None}
            return "\n".join(p for _, p in sorted(((pos.get(j, len(gparts) + j), p) for j, p in enumerate(parts))))

        rtxt = in_gold_order([x["text"] for x in reads[pid]["captions"] if x.get("text")])
        ptxt = in_gold_order(list(prod[prod.page_id == pid].caption_text.fillna("")))
        for who, txt in (("reader", rtxt), ("production", ptxt)):
            ds, nw = word_diffs(gcap, txt)
            # per gold word, as in the 11-28 measurement: extra words in the reading are not
            # counted, and a gold word found elsewhere on the page (order only) is not wrong
            spare = [norm_tok(r) for p, r, _ in ds if norm_tok(r)]
            bad = []
            for d in ds:
                if d[2] == "case" or not norm_tok(d[0]):
                    continue
                if not norm_tok(d[1]) and norm_tok(d[0]) in spare:
                    spare.remove(norm_tok(d[0]))
                    continue
                bad.append(d)
            gold_rows.append(dict(page_id=pid, who=who, gold_words=nw, wrong=len(bad),
                                  examples=" | ".join(f"{p}→{r}" for p, r, _ in bad[:12])))
    gs = pd.DataFrame(gold_rows)
    gs.to_csv(out / "gold_score.csv", index=False)
    if len(pg):
        print(f"pages {len(pg)}, words {pg.words.sum()}, disagreements {pg.disagreements.sum()}")
        if diffs:
            print(pd.DataFrame(diffs).cls.value_counts().to_string())
    if len(gs):
        t = gs.groupby("who")[["gold_words", "wrong"]].sum()
        t["accuracy"] = (1 - t.wrong / t.gold_words).round(4)
        print(t)


if __name__ == "__main__":
    main()
