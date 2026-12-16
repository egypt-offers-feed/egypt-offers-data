#!/usr/bin/env python3
"""Find the teal caption bars that close each product panel, and derive panels.

Every panel on these flyers ends with a solid teal bar carrying a printed name.
Panel = (bar x-range) x (previous bar bottom + gap .. bar bottom).

python3 tools/panels.py PAGE OUT.png [--width 1000]
"""
import argparse, json
import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('out')
ap.add_argument('--width', type=int, default=1000)
ap.add_argument('--minw', type=float, default=0.08)
ap.add_argument('--minh', type=float, default=0.008)
ap.add_argument('--gap', type=float, default=0.012)
a = ap.parse_args()

im = Image.open(a.page).convert('RGB')
W, H = im.size
arr = np.asarray(im).astype(int)
m = (arr[:, :, 0] < 150) & (arr[:, :, 1] > 140) & (arr[:, :, 2] > 170)


def runs(v, minlen):
    out, s = [], None
    for i, x in enumerate(v):
        if x and s is None:
            s = i
        elif not x and s is not None:
            out.append((s, i)); s = None
    if s is not None:
        out.append((s, len(v)))
    return [(x, y) for x, y in out if y - x >= minlen]


bars = []
for (y0, y1) in runs(m.mean(1) > 0.10, int(a.minh * H)):
    for (x0, x1) in runs(m[y0:y1].mean(0) > 0.45, int(a.minw * W)):
        bars.append([x0, y0, x1, y1])
bars.sort(key=lambda b: (b[0], b[1]))
# panels: for each bar, top = previous bar bottom in the same column, else page top
panels = []
for b in bars:
    x0, y0, x1, y1 = b
    prev = [p for p in panels if abs(p[0] - x0) < 0.02 * W and p[2] > y0 - 0.30 * H and p[3] <= y0]
    top = max((p[3] for p in prev), default=int(0.10 * H)) + int(a.gap * H)
    if y1 - top < int(0.04 * H):
        top = y1 - int(0.04 * H)
    panels.append([x0, top, x1, y1])
panels.sort(key=lambda p: (p[1], p[0]))

sc = a.width / W
out = im.resize((a.width, int(H * sc)), Image.LANCZOS)
d = ImageDraw.Draw(out)
res = []
for i, (x0, y0, x1, y1) in enumerate(panels):
    d.rectangle([x0 * sc, y0 * sc, x1 * sc, y1 * sc], outline=(255, 0, 0), width=2)
    d.text((x0 * sc + 2, y0 * sc + 2), str(i), fill=(255, 0, 0))
    res.append({'i': i, 'box': [round(x0 / W * 100, 2), round(y0 / H * 100, 2),
                                round((x1 - x0) / W * 100, 2), round((y1 - y0) / H * 100, 2)]})
out.save(a.out)
print(json.dumps(res, ensure_ascii=False))
