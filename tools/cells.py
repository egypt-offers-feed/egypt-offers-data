#!/usr/bin/env python3
"""Detect the card grid on a flyer page and render it with numbered cells.

python3 tools/cells.py PAGE OUT.png [--minfrac 0.02] [--width 1000]
Prints each cell's box as x,y,w,h in percent.
"""
import argparse, json
import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('page')
ap.add_argument('out')
ap.add_argument('--width', type=int, default=1000)
ap.add_argument('--minfrac', type=float, default=0.02)
a = ap.parse_args()

im = Image.open(a.page).convert('RGB')
W, H = im.size
arr = np.asarray(im).astype(int)
bg = arr[3, 3]
bgm = np.abs(arr - bg).sum(2) < 70


def bands(prof, thresh, minlen):
    out, s = [], None
    for i, v in enumerate(prof):
        if v < thresh and s is None:
            s = i
        elif v >= thresh and s is not None:
            out.append((s, i)); s = None
    if s is not None:
        out.append((s, len(prof)))
    return [(x, y) for x, y in out if y - x >= minlen]


cells = []
for (y0, y1) in bands(bgm.mean(1), 0.88, max(8, int(0.008 * H))):
    for (x0, x1) in bands(bgm[y0:y1].mean(0), 0.90, max(8, int(0.008 * W))):
        reg = ~bgm[y0:y1, x0:x1]
        ys = np.where(reg.any(1))[0]; xs = np.where(reg.any(0))[0]
        if len(ys) == 0 or len(xs) == 0:
            continue
        bx0, bx1 = x0 + xs[0], x0 + xs[-1] + 1
        by0, by1 = y0 + ys[0], y0 + ys[-1] + 1
        if (bx1 - bx0) * (by1 - by0) < a.minfrac * W * H:
            continue
        cells.append([bx0, by0, bx1, by1])

sc = a.width / W
out = im.resize((a.width, int(H * sc)), Image.LANCZOS)
d = ImageDraw.Draw(out)
res = []
for i, (x0, y0, x1, y1) in enumerate(cells):
    d.rectangle([x0 * sc, y0 * sc, x1 * sc, y1 * sc], outline=(255, 0, 255), width=2)
    d.text((x0 * sc + 3, y0 * sc + 2), str(i), fill=(255, 255, 0))
    res.append({'i': i, 'box': [round(x0 / W * 100, 2), round(y0 / H * 100, 2),
                                round((x1 - x0) / W * 100, 2), round((y1 - y0) / H * 100, 2)]})
out.save(a.out)
print(json.dumps(res, ensure_ascii=False))
