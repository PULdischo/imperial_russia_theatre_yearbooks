"""Labelled evidence sheet from audit page images. Thumbnail coordinates (x0,y0,x1,y1) are given at width tw.
uv run python evidence_sheet.py OUT.png 'label|image|tw|x0,y0,x1,y1' ..."""
import sys
from PIL import Image, ImageDraw, ImageFont
font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 26)
tiles = []
for spec in sys.argv[2:]:
    lab, img, tw, box = spec.split('|'); x0, y0, x1, y1 = map(float, box.split(','))
    im = Image.open(img); s = im.width / float(tw)
    c = im.crop((int(x0*s), int(y0*s), int(x1*s), int(y1*s))).convert('RGB')
    c = c.resize((900, int(900 * c.height / c.width)), Image.LANCZOS)
    if c.height > 450: c.thumbnail((900, 450))
    t = Image.new('RGB', (900, c.height + 40), 'white'); ImageDraw.Draw(t).text((6, 6), lab, fill='red', font=font); t.paste(c, (0, 40)); tiles.append(t)
rows = [tiles[i:i+2] for i in range(0, len(tiles), 2)]
o = Image.new('RGB', (1810, sum(max(t.height for t in r) + 10 for r in rows)), 'white'); y = 0
for r in rows:
    for j, t in enumerate(r): o.paste(t, (j * 910, y))
    y += max(t.height for t in r) + 10
o.save(sys.argv[1]); print(o.size)
