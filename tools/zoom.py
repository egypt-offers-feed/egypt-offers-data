#!/usr/bin/env python3
"""Zoom a page region with a fine percent grid so box edges can be read by eye.

python3 tools/zoom.py PAGE OUT.png --region x,y,w,h [--width 900] [--step 1] [--label 5] [--box x,y,w,h]
Percent coordinates are of the whole page; the region is cropped and upscaled.
"""
import argparse
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('out')
ap.add_argument('--region', required=True)
ap.add_argument('--width', type=int, default=900)
ap.add_argument('--step', type=float, default=1)
ap.add_argument('--label', type=float, default=5)
ap.add_argument('--box', action='append', default=[])
a = ap.parse_args()

im = Image.open(a.page).convert('RGB')
W, H = im.size
rx, ry, rw, rh = [float(v) for v in a.region.split(',')]
x0, y0 = rx / 100 * W, ry / 100 * H
x1, y1 = (rx + rw) / 100 * W, (ry + rh) / 100 * H
c = im.crop((int(x0), int(y0), int(x1), int(y1)))
sc = a.width / c.width
c = c.resize((a.width, int(c.height * sc)), Image.LANCZOS)
d = ImageDraw.Draw(c)
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 13)
except Exception:
    font = ImageFont.load_default()
q = 0.0
while q <= 100.0001:
    if q >= rx and q <= rx + rw:
        x = (q - rx) / rw * c.width
        d.line([(x, 0), (x, c.height)], fill=(255, 0, 255), width=1)
        if abs(q / a.label - round(q / a.label)) < 1e-6:
            d.text((x + 1, 1), '%g' % q, fill=(255, 0, 255), font=font)
    if q >= ry and q <= ry + rh:
        y = (q - ry) / rh * c.height
        d.line([(0, y), (c.width, y)], fill=(0, 190, 255), width=1)
        if abs(q / a.label - round(q / a.label)) < 1e-6:
            d.text((2, y + 1), '%g' % q, fill=(0, 90, 255), font=font)
    q += a.step
for b in a.box:
    bx, by, bw, bh = [float(v) for v in b.split(',')]
    d.rectangle([(bx - rx) / rw * c.width, (by - ry) / rh * c.height,
                 (bx + bw - rx) / rw * c.width, (by + bh - ry) / rh * c.height],
                outline=(255, 0, 0), width=3)
c.save(a.out)
print(a.out, c.size)
