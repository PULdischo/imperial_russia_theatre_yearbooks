#!/usr/bin/env python3
"""Apply scan-verified transcription corrections to the merged review text.

Why this exists as a re-runnable step rather than a hand-edit
-------------------------------------------------------------
The 2026-10-07 mixed-script repairs were applied directly to
`merged_full/review_block.csv` after the merge, which meant a re-merge
silently discarded them -- the lesson recorded at the time was "a re-merge
will NOT reproduce it, always diff a rebuild". This script closes that gap:
the corrections live in a CSV under docs/eval/, and rebuilding the review
text layer is `merge, then run this`. Running it twice is a no-op.

These are NOT rules and NOT a character mapping. Every row was taken by
looking at the page -- see the `evidence` column, and
docs/eval/review_caption_quality.md for why the caption layer needs them.
A correction here restores what the volume actually prints; it never
normalises away a spelling the print really carries. (`Талорачва` in a
p005 caption against `Толорагва` in the p020 body is genuine source
variation and is deliberately absent from the table.)

It also restores the hand-verified `printed_folio` values, for the same
reason and from the same kind of table. `parse_reviews.py` already applies
docs/review_folio_corrections.csv at parse time, but the merged page table
is assembled from several views after that, and the view that can actually
see the folio is not always the one the selector keeps -- so the correction
has to be re-asserted here too.

    uv run python pipeline/apply_review_text_corrections.py \
        --blocks outputs/reviews/merged_full/review_block.csv \
        --pages  outputs/reviews/merged_full/review_page.csv
"""
from __future__ import annotations

import argparse
import csv
import shutil
import sys
from pathlib import Path

csv.field_size_limit(10 ** 9)
sys.path.insert(0, str(Path(__file__).resolve().parent))
from review_sections import block_body, is_short_marker  # noqa: E402

CORRECTIONS = Path("docs/eval/review_text_corrections.csv")
# Same file parse_reviews.py reads, so a folio is stated in exactly one place.
FOLIOS = Path("docs/review_folio_corrections.csv")
BLOCK_ADDITIONS = Path("docs/eval/review_block_additions.csv")
BLOCK_FIELD_EDITS = Path("docs/eval/review_block_field_edits.csv")
FIELDS = ("text", "caption_text")
# THE MARKER RULE (RG 2026-11-25, replacing a six-row hand-repair table):
# extraction sometimes puts the first words of a printed line in a list
# item's `enumerator` (a dance title, «Дѣйствіе I.», a cut-off «и» or «г-жи»)
# and the rest in `text`; six 1894-95 Moscow opera paragraphs went wholly into
# `enumerator`. Whenever `enumerator` holds more than a plain marker («1)»,
# «а)», «I.»), the two pieces are rejoined in `text` with the same join the
# reading files use (review_sections.block_body) and `enumerator` is cleared;
# a block whose `text` was empty is a plain paragraph. Plain markers are left
# alone. Every reader slices `text` by character offset, so the words must
# live there. Running it twice is a no-op.


def load(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def apply_folios(pages: Path, corrections: Path, dry_run: bool) -> int:
    """Re-assert scan-verified printed_folio values on the merged page table.

    An empty `printed_folio` in the CSV is a real value meaning "this leaf
    carries no printed folio", so it is applied like any other -- that is the
    correction for a plate whose number the model invented from a caption.
    """
    rules = {r["page_id"]: r["printed_folio"].strip() for r in load(corrections)}
    with open(pages, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        cols, rows = reader.fieldnames, list(reader)

    changed, already, missing = 0, 0, sorted(rules)
    for r in rows:
        want = rules.get(r["page_id"])
        if want is None:
            continue
        missing.remove(r["page_id"])
        have = (r.get("printed_folio") or "").strip()
        if have == want:
            already += 1
            continue
        print(f"  {r['page_id']}  {have or '(blank)'!r} -> {want or '(blank)'!r}")
        if not dry_run:
            r["printed_folio"] = want
        changed += 1

    for page_id in missing:
        print(f"  WARNING: {page_id} is not in {pages} -- correction unused")

    print(f"  folios: {changed} changed, {already} already correct, "
          f"{len(missing)} unmatched")
    if changed and not dry_run:
        shutil.copy2(pages, pages.with_suffix(".csv.bak"))
        with open(pages, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"  written to {pages} (previous copy at {pages.with_suffix('.csv.bak')})")
    return changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--blocks", type=Path)
    ap.add_argument("--pages", type=Path,
                    help="merged review_page.csv; re-asserts printed_folio")
    ap.add_argument("--corrections", default=CORRECTIONS, type=Path)
    ap.add_argument("--folio-corrections", default=FOLIOS, type=Path)
    ap.add_argument("--block-additions", default=BLOCK_ADDITIONS, type=Path)
    ap.add_argument("--block-field-edits", default=BLOCK_FIELD_EDITS, type=Path)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    if not a.blocks and not a.pages:
        ap.error("pass --blocks, --pages, or both")

    if a.pages:
        print(f"folio corrections -> {a.pages}")
        apply_folios(a.pages, a.folio_corrections, a.dry_run)
        if not a.blocks:
            return 0
        print()

    rules = load(a.corrections)
    with open(a.blocks, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        cols = reader.fieldnames
        rows = list(reader)

    total, failures = 0, []
    for rule in rules:
        find, repl = rule["find"], rule["replace"]
        prefix, expected = rule["scope_page_prefix"], int(rule["expected"])
        n, pages = 0, set()
        for r in rows:
            if not r["page_id"].startswith(prefix):
                continue
            for fld in FIELDS:
                v = r.get(fld) or ""
                if find in v:
                    n += v.count(find)
                    pages.add(r["page_id"])
                    if not a.dry_run:
                        r[fld] = v.replace(find, repl)
        total += n
        status = "ok" if n == expected else ("ALREADY APPLIED" if n == 0 else "COUNT MISMATCH")
        # A mismatch means the text moved under the correction: re-check the
        # scan before forcing it through, never just update `expected`.
        if n not in (expected, 0):
            failures.append((find, repl, expected, n))
        print(f"  {find!r} -> {repl!r}  [{prefix}]  {n}/{expected} on "
              f"{len(pages)} page(s)  {status}")

    if failures:
        print("\nCOUNT MISMATCH -- nothing written. Re-check the scan:", file=sys.stderr)
        for find, repl, exp, got in failures:
            print(f"  {find!r} -> {repl!r}: expected {exp}, found {got}", file=sys.stderr)
        return 1

    # BLOCK ADDITIONS (captions audit 2026-11-30): a page whose extraction put several printed
    # items into ONE block (1893-94 SP ballet p009: two captions and the running text, all in one
    # figure caption) cannot be repaired by find/replace. The missing blocks are listed in
    # docs/eval/review_block_additions.csv with their full text and evidence, and are inserted
    # after the page's last block. A block_id already present is left alone, so this is a no-op
    # on a second run; nothing existing is renumbered (mentions and rulings key on block_id).
    n_added = 0
    if a.block_additions.exists():
        have = {r["block_id"] for r in rows}
        for add in load(a.block_additions):
            if add["block_id"] in have:
                continue
            last = max((i for i, r in enumerate(rows) if r["page_id"] == add["page_id"]), default=None)
            if last is None:
                print(f"  WARNING: block addition {add['block_id']}: page not in {a.blocks}", file=sys.stderr)
                return 1
            new = {c: add.get(c, "") for c in cols}
            if not a.dry_run:
                rows.insert(last + 1, new)
            n_added += 1
            print(f"  block added: {add['block_id']} ({add['block_type']})")
        total += n_added
    print(f"  block additions: {n_added} added" + ("" if n_added else " (ALREADY APPLIED or none)"))

    # BLOCK FIELD EDITS (captions audit 2026-11-30): changes find/replace cannot express -- a whole
    # block emptied, a list marker cleared, a block's text replaced by a scan-verified reading of the
    # page. Each row names the block, the field, the value it must have now and the new value. A row
    # whose block already holds the new value is skipped (re-runs are no-ops); any other value stops
    # the run, like a COUNT MISMATCH: the text moved under the edit, so re-check the scan.
    # CHAINS (glued joins round 2, 2026-12-24, RG "Change the applier"): a later audit may edit a block
    # an earlier row already edited. Rows for one block+field form a chain in file order; each row's
    # old_value must be the previous row's new_value. Because the block file is edited in place, the
    # current value may be any link of the chain: the rows after the last link it matches are applied,
    # so a re-run is still a no-op and an earlier row never has to be rewritten.
    n_edits, edit_fail = 0, []
    if a.block_field_edits.exists():
        by_id = {r["block_id"]: r for r in rows}
        chains = {}
        for e in load(a.block_field_edits):
            chains.setdefault((e["block_id"], e["field"]), []).append(e)
        for (bid, fld), chain in chains.items():
            r = by_id.get(bid)
            if r is None or fld not in cols or fld in ("block_id", "page_id", "block_index"):
                edit_fail.append((bid, fld, "no such block or field"))
                continue
            broken = [i for i in range(1, len(chain)) if chain[i]["old_value"] != chain[i - 1]["new_value"]]
            if broken:
                edit_fail.append((bid, fld, f"chain broken: row {broken[0] + 1}'s old_value is not row {broken[0]}'s new_value"))
                continue
            cur = r.get(fld) or ""
            done = max((i + 1 for i, e in enumerate(chain) if e["new_value"] == cur), default=0)
            if done == 0 and cur != chain[0]["old_value"]:
                edit_fail.append((bid, fld, "current value is neither old_value nor any new_value"))
                continue
            if done == len(chain):
                continue
            if not a.dry_run:
                r[fld] = chain[-1]["new_value"]
            n_edits += len(chain) - done
        total += n_edits
    print(f"  block field edits: {n_edits} applied" + ("" if n_edits else " (ALREADY APPLIED or none)"))
    if edit_fail:
        print("\nBLOCK FIELD EDIT MISMATCH -- nothing written. Re-check the scan:", file=sys.stderr)
        for f_ in edit_fail:
            print("  ", *f_, file=sys.stderr)
        return 1

    n_marker = 0
    for r in rows:
        e = (r.get("enumerator") or "").strip()
        if r.get("block_type") != "enumerated_list" or not e or is_short_marker(e):
            continue
        was_empty = not (r.get("text") or "").strip()
        n_marker += 1
        if not a.dry_run:
            r["text"] = block_body(r)
            r["enumerator"] = ""
            if was_empty:
                r["block_type"] = "paragraph"
    total += n_marker
    print(f"  marker rule: {n_marker} block(s) rejoined"
          f"{'' if n_marker else ' (ALREADY APPLIED)'}")
    if failures:
        print("\nCOUNT MISMATCH -- nothing written. Re-check the scan:", file=sys.stderr)
        for find, repl, exp, got in failures:
            print(f"  {find!r} -> {repl!r}: expected {exp}, found {got}", file=sys.stderr)
        return 1

    if a.dry_run:
        print(f"\ndry run: {total} replacement(s) would be made")
        return 0

    if total:
        shutil.copy2(a.blocks, a.blocks.with_suffix(".csv.bak"))
        with open(a.blocks, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"\n{total} replacement(s) written to {a.blocks} "
              f"(previous copy at {a.blocks.with_suffix('.csv.bak')})")
    else:
        print("\nnothing to do -- every correction is already applied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
