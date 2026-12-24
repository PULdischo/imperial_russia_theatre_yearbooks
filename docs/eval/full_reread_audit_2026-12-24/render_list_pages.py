"""Render every page of every ballet-list PDF at the scan's native resolution (embedded image), for blind reading.

Renders ALL pages of each PDF, not only pages the database knows, so a page with no stored entries is still read.
Usage: uv run python docs/eval/full_reread_audit_2026-12-24/render_list_pages.py [--season 1891-92]
"""
import argparse, pathlib, re, pymupdf

ap = argparse.ArgumentParser()
ap.add_argument('--season'); ap.add_argument('--pdf-dir', default='pdf/Spiski_BalletProductions')
ap.add_argument('--out', default='outputs/full_reread_audit_2026-12-24/lists/images')
a = ap.parse_args()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
for pdf in sorted(pathlib.Path(a.pdf_dir).glob('ForUpload_*_Spisok_BalletProductions*.pdf')):
    m = re.match(r'ForUpload_(\d{4}-\d{2})_Spisok_BalletProductions(Moscow|SP)\.pdf', pdf.name)
    season, city = m.group(1), {'Moscow': 'MSK', 'SP': 'SP'}[m.group(2)]
    if a.season and season != a.season: continue
    d = pymupdf.open(pdf)
    for i, page in enumerate(d):
        imgs = page.get_images(full=True)
        # native resolution of the largest embedded image; fall back to 400 dpi
        if imgs:
            w = max(d.extract_image(x[0])['width'] for x in imgs)
            zoom = max(w / page.rect.width, 300 / 72)
        else:
            zoom = 400 / 72
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
        f = out / f'balletproductions_{season}_{city}_p{i:03d}.png'
        pix.save(f); print(f, pix.width, pix.height)
