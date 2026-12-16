#!/usr/bin/env python3
"""Find solid-colour caption bars on a flyer page and render them numbered.

A caption bar is a rounded rectangle of one flat colour carrying the product's
printed name; it marks the horizontal span and the bottom edge of that card.
Detection is colour-agnostic: flat runs at least --minw of the page wide.

python3 tools/bars.py PAGE OUT.png [--width 1000]
"""
import argparse, json
import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('out')
ap.add_argument('--width', type=int, default=1000)
ap.add_argument('--minw', type=float, default=0.06)
ap.add_argument('--minh', type=float, default=0.012)
ap.add_argument('--maxh', type=float, default=0.09)
ap.add_argument('--tol', type=int, default=14)
a = ap.parse_args()

im = Image.open(a.page).convert('RGB')
W, H = im.size
arr = np.asarray(im).astype(np.int16)

segs = {}
for y in range(H):
    row = arr[y]
    ch = (np.abs(np.diff(row, axis=0)).max(1) > a.tol)
    idx = np.concatenate(([0], np.where(ch)[0] + 1, [W]))
    for s, e in zip(idx[:-1], idx[1:]):
        if e - s >= a.minw * W:
            segs.setdefault((s, e), []).append(y)

bars = []
for (s, e), ys in segs.items():
    ys = sorted(ys)
    g0 = ys[0]; prev = ys[0]
    for y in ys[1:] + [10 ** 9]:
        if y != prev + 1:
            if prev - g0 >= a.minh * H and prev - g0 <= a.maxh * H:
                bars.append([s, g0, e, prev + 1])
            g0 = y
        prev = y
bars.sort(key=lambda b: (b[1], b[0]))

sc = a.width / W
out = im.resize((a.width, int(H * sc)), Image.LANCZOS)
d = ImageDraw.Draw(out)
res = []
for i, (x0, y0, x1, y1) in enumerate(bars):
    d.rectangle([x0 * sc, y0 * sc, x1 * sc, y1 * sc], outline=(255, 0, 0), width=2)
    d.text((x0 * sc + 2, y0 * sc - 10), str(i), fill=(255, 0, 0))
    res.append({'i': i, 'x': round(x0 / W * 100, 2), 'y': round(y0 / H * 100, 2),
                'w': round((x1 - x0) / W * 100, 2), 'h': round((y1 - y0) / H * 100, 2)})
out.save(a.out)
print(json.dumps(res, ensure_ascii=False))
