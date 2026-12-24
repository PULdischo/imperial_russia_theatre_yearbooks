#!/bin/sh
# Diff one season's two blind reads against the database and print the non-minor rows.
# Usage: sh docs/eval/full_reread_audit_2026-12-24/show_list_diff.sh 1901-02
O=outputs/full_reread_audit_2026-12-24/lists; mkdir -p $O/diff
uv run python docs/eval/full_reread_audit_2026-12-24/diff_list_reads.py --reads $O/reads --season $1 --out $O/diff/$1.csv | tail -6
uv run python -c "
import csv
for r in csv.DictReader(open('$O/diff/$1.csv')):
    if 'minor' in r['cls']: continue
    print(r['page'][-10:], r['entry'], r['field'], r['cls'], r['db_fragment'], '\n  DB:', r['db'], '\n  A :', r['A'], '\n  B :', r['B'])
"
