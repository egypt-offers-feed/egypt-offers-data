#!/usr/bin/env python3
"""Render a flyer page at a readable width with a labelled percent grid.

python3 tools/pagegrid.py PAGE OUT.png [--width 1000] [--step 5] [--box x,y,w,h ...]
"""
import argparse
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('out')
ap.add_argument('--width', type=int, default=1000)
ap.add_argument('--step', type=int, default=5)
ap.add_argument('--box', action='append', default=[])
a = ap.parse_args()

im = Image.open(a.page).convert('RGB')
W, H = im.size
sc = a.width / W
im = im.resize((a.width, int(H * sc)), Image.LANCZOS)
d = ImageDraw.Draw(im)
for q in range(0, 101, a.step):
    x = q / 100 * im.width
    y = q / 100 * im.height
    d.line([(x, 0), (x, im.height)], fill=(255, 0, 255), width=1)
    d.line([(0, y), (im.width, y)], fill=(0, 190, 255), width=1)
    d.text((x + 1, 1), str(q), fill=(255, 0, 255))
    d.text((2, y + 1), str(q), fill=(0, 120, 255))
for b in a.box:
    x0, y0, w, h = [float(v) for v in b.split(',')]
    d.rectangle([x0 / 100 * im.width, y0 / 100 * im.height,
                 (x0 + w) / 100 * im.width, (y0 + h) / 100 * im.height],
                outline=(255, 0, 0), width=2)
im.save(a.out)
print(a.out, im.size)
