"""Coverage of the full re-read: every rendered image must have a valid JSON read from each reader (A, B).
Lists images with a missing or unparsable read. Counts files against the rendered set, never against batch counts.
Usage: uv run python docs/eval/full_reread_audit_2026-12-24/coverage.py lists|repertoire
"""
import sys, pathlib, json
kind = sys.argv[1]
base = pathlib.Path('outputs/full_reread_audit_2026-12-24') / kind
imgs = sorted(p.stem for p in (base / 'images').glob('*.png'))
missing = []
for s in imgs:
    for r in 'AB':
        f = base / 'reads' / f'{s}__{r}.json'
        try:
            j = json.load(open(f)); assert isinstance(j.get('entries' if kind == 'lists' else 'cells'), list)
        except Exception as e:
            missing.append(f'{s}__{r} ({type(e).__name__})')
print(f'{kind}: {len(imgs)} images, {2*len(imgs)-len(missing)}/{2*len(imgs)} reads present')
for m in missing: print('  missing', m)
