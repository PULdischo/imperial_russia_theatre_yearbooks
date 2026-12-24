"""Render every page of each season's Repertoire PDF at native scan resolution, for blind reading.

Mapping (same as docs/eval/title_check_2026-10-10/align/render_align_crops.py): a spread page id ..._pairNNN is PDF page
NNN/2-1 (rotated clockwise so the text is upright); a single page id uses outputs/full_run/manifest.csv source_page_index.
EVERY PDF page is written: one the database does not map is saved as repertoire_<season>_pdfNNN_UNMAPPED.jpg, so it is
read too. Grayscale JPEG q92 (full size) to keep disk use sane.
Usage: uv run python docs/eval/full_reread_audit_2026-12-24/render_repertoire_pages.py 1902-03 [1903-04 ...]
"""
import csv, io, re, sys, pathlib, collections
import pymupdf
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
OUT = pathlib.Path('outputs/full_reread_audit_2026-12-24/repertoire/images'); OUT.mkdir(parents=True, exist_ok=True)
EXTRA_JPEGS = {'1890-91': {'repertoire_1890-91_pair008': 'ForUpload_1890-91_Repertoire_002a.jpg'}}
man = {r['page_id']: r for r in csv.DictReader(open('outputs/full_run/manifest.csv', encoding='utf-8')) if r['page_id'].startswith('repertoire_')}
for season in sys.argv[1:]:
    by_idx = collections.defaultdict(list)
    for pid, r in man.items():
        m = re.match(r'repertoire_(\d{4}-\d{2})_(p|pair)(\d+)$', pid)
        if not m or m.group(1) != season: continue
        if m.group(2) == 'pair': by_idx[int(m.group(3)) // 2 - 1].append((pid, True))
        elif r.get('source_page_index'): by_idx[int(r['source_page_index'])].append((pid, False))
        else: print('NO INDEX for', pid)
    doc = pymupdf.open(f'pdf/RepertoireTables/ForUpload_{season}_Repertoire.pdf')
    for i, page in enumerate(doc):
        imgs = page.get_images(full=True)
        if not imgs: print('no image on pdf page', i); continue
        best = max(imgs, key=lambda t: t[2] * t[3])
        im = Image.open(io.BytesIO(doc.extract_image(best[0])['image'])).convert('L')
        targets = by_idx.get(i) or [(f'repertoire_{season}_pdf{i:03d}_UNMAPPED', None)]
        for pid, spread in targets:
            out = im.rotate(-90, expand=True) if spread else im
            out.save(OUT / f'{pid}.jpg', quality=92); print(pid, 'pdf', i, out.size)
    print(season, 'pdf pages', doc.page_count, 'mapped', sum(len(v) for v in by_idx.values()))
    # Pages photographed later and never added to the PDF (found 2026-12-24): the PDF's page for this id is another photo
    # of a different spread, so the separate JPEG replaces it. 1890-91: PDF pages 3 and 4 are both pp. 10-11; pp. 8-9
    # (12-31 Oct 1890) are RG's 2026-09-28 photo ForUpload_1890-91_Repertoire_002a.jpg (issues #48, #97).
    for pid, jpg in EXTRA_JPEGS.get(season, {}).items():
        Image.open(f'pdf/RepertoireTables/{jpg}').convert('L').save(OUT / f'{pid}.jpg', quality=92); print(pid, 'from', jpg)
