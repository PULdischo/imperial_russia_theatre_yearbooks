#!/usr/bin/env python3
"""Re-key rows of the keyed rulings files whose text MOVED to another block of the same page
(round-2 structural moves). rekey_by_overlap.py maps rulings within a block; a moved mention has
to change block_id, and its occurrence is recounted in the block it lands in.

For each row whose surface no longer occurs (as often) in its old block: the target is the block on
the same page that gained an occurrence of the surface; the new occurrence is the number of earlier
occurrences of the surface in the target's reflowed text before the gained one. A row whose target
is not unique is refused.

    uv run python <this> OLD_BLOCKS NEW_BLOCKS IN_DIR OUT_DIR
reads IN_DIR/<file> (default the docs/eval file) and writes OUT_DIR/<file> for each keyed file.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, "pipeline")
import match_review_mentions as M  # noqa: E402

csv.field_size_limit(10 ** 9)
FILES = {  # file: (surface column, occurrence column)
    "review_mention_links.csv": ("surface", "occurrence"),
    "review_work_mention_links.csv": ("surface", "occurrence"),
    "review_credit_overrides.csv": ("name_surface", "occurrence"),
    "review_credit_flags.csv": ("name_surface", "occurrence"),
    "review_dance_named.csv": ("surface", "occurrence"),
    "review_work_unlinked_reasons.csv": ("surface", "occurrence"),
}


def blocks(p):
    return {b["block_id"]: (b["page_id"], M.reflow(b["text"] or b["caption_text"] or ""))
            for b in csv.DictReader(open(p, encoding="utf-8"))}


def main() -> None:
    ob, nb, ind, outd = sys.argv[1:5]
    O, N = blocks(ob), blocks(nb)
    problems = 0
    for name, (scol, ocol) in FILES.items():
        src = Path(ind) / name
        if not src.exists():
            src = Path("docs/eval") / name
        raw = src.read_bytes().decode("utf-8")
        lines = raw.splitlines(keepends=True)
        header = next(csv.reader([lines[0]]))
        changed = 0
        for i, ln in enumerate(lines[1:], 1):
            if not ln.strip():
                continue
            row = dict(zip(header, next(csv.reader([ln]))))
            bid, surf = row["block_id"], row[scol]
            if bid not in O or not surf:
                continue
            oldc, newc = O[bid][1].count(surf), N.get(bid, ("", ""))[1].count(surf)
            if newc >= oldc:
                continue
            page = O[bid][0]
            gained = [b for b, (p, t) in N.items() if p == page and b != bid
                      and t.count(surf) > O.get(b, (p, ""))[1].count(surf)]
            if len(gained) != 1:
                print(f"  PROBLEM {name}: {bid} «{surf}»: {len(gained)} candidate target blocks")
                problems += 1
                continue
            tgt = gained[0]
            old_t, new_t = O.get(tgt, (page, ""))[1], N[tgt][1]
            # the gained occurrence: the first position in the new text not accounted for by the old text
            pos, k, starts = 0, 0, []
            while (j := new_t.find(surf, pos)) >= 0:
                starts.append(j)
                pos = j + 1
            old_starts = []
            pos = 0
            while (j := old_t.find(surf, pos)) >= 0:
                old_starts.append(j)
                pos = j + 1
            # occurrences keep their order; the gained one is where the sequences first differ by context
            ctx = lambda t, j: t[max(0, j - 15):j + len(surf) + 15]
            old_ctx = [ctx(old_t, j) for j in old_starts]
            new_occ = next((n for n, j in enumerate(starts) if ctx(new_t, j) not in old_ctx), None)
            if new_occ is None:
                print(f"  PROBLEM {name}: {bid} «{surf}»: cannot locate the moved occurrence in {tgt}")
                problems += 1
                continue
            pre_old = f"{bid},{surf},{row[ocol]},"
            if not ln.startswith(pre_old):   # quoted surface: rewrite through csv
                print(f"  PROBLEM {name}: {bid} «{surf}»: key prefix not plain; fix by hand")
                problems += 1
                continue
            lines[i] = f"{tgt},{surf},{new_occ}," + ln[len(pre_old):]
            changed += 1
            print(f"  {name}: {bid} «{surf}» {row[ocol]} -> {tgt} {new_occ}")
        Path(outd, name).write_bytes("".join(lines).encode("utf-8"))
        if changed:
            print(f"{name}: {changed} moved")
    print("problems:", problems)


if __name__ == "__main__":
    main()
