#!/usr/bin/env python3
"""Rank the 897 Season Review figure captions by how likely they are to be misread.

Read-only. Writes triage.csv next to this file. The signals are cheap and partial:
machine agreement does NOT clear a caption (the three views share misreads such as
Камаріо for Камарго, docs/eval/review_caption_quality.md), so a low score means
"no mechanical flag", never "correct".

Signals
  hon      impossible honorific (1-жа, в-жа, «(1. Name»)  -- certain error
  mix      Latin letter or digit inside a Cyrillic word     -- near-certain error
  unl_p    person mention in the caption that did not link
  unl_w    work mention in the caption that did not link
  views    how many of the three independent views differ from production
           after whitespace normalisation (0-3); words the views disagree on
  glued    label run into the next with no space («Павлова.Восп-ца»)  -- layout only
"""
from __future__ import annotations
import re
from pathlib import Path
import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).with_name("triage.csv")

HON = re.compile(r"(?<![\wѣіѳѵ])(?:\d|[а-вд-яёѣіѳ])-ж[аи]\b|\((?:1|і|l)\.\s*[А-ЯЁѢІѲ]", re.I)
CYR = "а-яёѣіѳѵА-ЯЁѢІѲѴ"
MIX = re.compile(rf"\b(?=\w*[{CYR}])(?=\w*[A-Za-z0-9])[\w{CYR}]+\b")
GLUED = re.compile(rf"[{CYR}]\.(?:Г-ж|Г\.|Восп|«)")
ORD = re.compile(r"^\d+-[яйе]$")
norm = lambda s: re.sub(r"\s+", " ", str(s or "")).strip()


def main() -> None:
    c = duckdb.connect(str(ROOT / "outputs/full_run/imperial_theaters.duckdb"), read_only=True)
    prod = c.sql("""
        select p.season, p.city, p.genre, b.page_id, b.block_id, b.block_index,
               b.figure_subtype, b.caption_text
        from raw.review_block b join raw.review_page p using (page_id)
        where b.block_type = 'figure' order by b.page_id, b.block_index""").df()
    men = c.sql("""
        select block_id,
          count(*) filter (where mention_type='person') n_person,
          count(*) filter (where mention_type='person' and person_id is null) unl_p,
          count(*) filter (where mention_type='work' and work_id is null) unl_w,
          string_agg(surface, ' | ') filter (where mention_type in ('person','work')
                     and person_id is null and work_id is null) unl_surfaces
        from research.review_mention where block_id in
          (select block_id from raw.review_block where block_type='figure')
        group by 1""").df()
    prod = prod.merge(men, on="block_id", how="left").fillna(
        {"n_person": 0, "unl_p": 0, "unl_w": 0, "unl_surfaces": ""})
    prod["k"] = prod.groupby("page_id").cumcount()

    views = {}
    for v in ("full", "2band", "4band"):
        d = pd.read_csv(ROOT / f"outputs/reviews/view_{v}_parsed_new/review_block.csv", dtype=str)
        d = d[d.block_type == "figure"].copy()
        d["block_index"] = d.block_index.astype(int)
        d = d.sort_values(["page_id", "block_index"])
        d["k"] = d.groupby("page_id").cumcount()
        views[v] = d.set_index(["page_id", "k"]).caption_text.to_dict()

    rows = []
    for r in prod.itertuples():
        t = r.caption_text or ""
        words = set(re.findall(r"\S+", norm(t)))
        n_diff, alt = 0, set()
        for v in views.values():
            x = v.get((r.page_id, r.k))
            if not isinstance(x, str):
                n_diff += 1
                continue
            if norm(x) != norm(t):
                n_diff += 1
                alt |= set(re.findall(r"\S+", norm(x))) ^ words
        hon = HON.findall(t)
        mix = [w for w in MIX.findall(t) if not ORD.match(w)]
        glued = len(GLUED.findall(t))
        score = (5 * len(hon) + 4 * len(mix) + 3 * r.unl_p + 2 * r.unl_w
                 + n_diff + min(len(alt), 6) / 2)
        rows.append(dict(
            season=r.season, city=r.city, genre=r.genre, page_id=r.page_id,
            block_id=r.block_id, subtype=r.figure_subtype, chars=len(t),
            n_person=int(r.n_person), hon=len(hon), hon_tokens=" ".join(hon),
            mix=len(mix), mix_tokens=" ".join(mix), unl_p=int(r.unl_p), unl_w=int(r.unl_w),
            unl_surfaces=r.unl_surfaces, views_differ=n_diff,
            disputed_words=" ".join(sorted(alt))[:300], glued=glued,
            score=round(score, 1), caption_text=t))
    df = pd.DataFrame(rows)
    df["tier"] = pd.cut(df.score, [-1, 0, 2.99, 1e9], labels=["C", "B", "A"])
    df.loc[(df.hon > 0) | (df.mix > 0) | (df.unl_p > 0), "tier"] = "A"
    df.sort_values(["tier", "score"], ascending=[True, False]).to_csv(OUT, index=False)
    print(df.tier.value_counts().sort_index().to_string())
    print(df.groupby("tier", observed=True)[["chars", "n_person", "hon", "mix", "unl_p", "unl_w", "glued"]].sum())
    print("captions with any certain/near-certain flag (hon or mix):", ((df.hon > 0) | (df.mix > 0)).sum())
    print("views_differ distribution:", df.views_differ.value_counts().sort_index().to_dict())


if __name__ == "__main__":
    main()
