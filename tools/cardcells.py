#!/usr/bin/env python3
"""Find the printed card cells of a flyer page as percent rectangles.

The page background is a flat colour; every card sits on it as a block of
content. Project the page onto rows and columns, cut at the runs that are
mostly background, and intersect the two to get cells. Cells are returned as
[x, y, w, h] in percent, ready for srcBox.

Usage:
  python3 tools/cardcells.py PAGE.jpg [--json OUT] [--min-w 8] [--min-h 6]
"""
import argparse
import json
import sys

import numpy as np
from PIL import Image

BG_TOL = 40      # a pixel is background when it is within this of the page corner colour
BG_FRAC = 0.90   # a row/column is a gap when at least this share of it is background


def cells(img, min_w=8.0, min_h=6.0):
    W, H = img.size
    a = np.asarray(img.convert('RGB')).astype(int)
    bg = a[2, 2]
    fg = (np.abs(a - bg).sum(2) >= BG_TOL)

    def runs(frac):
        out, start = [], None
        for i, v in enumerate(frac):
            if v >= BG_FRAC:
                if start is not None:
                    out.append((start, i)); start = None
            else:
                if start is None:
                    start = i
        if start is not None:
            out.append((start, len(frac)))
        return out

    rb = runs(fg.mean(1))
    out = []
    for y0, y1 in rb:
        band = fg[y0:y1]
        cb = runs(band.mean(0))
        for x0, x1 in cb:
            w = (x1 - x0) / W * 100
            h = (y1 - y0) / H * 100
            if w >= min_w and h >= min_h:
                out.append([round(x0 / W * 100, 2), round(y0 / H * 100, 2),
                            round(w, 2), round(h, 2)])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('page')
    ap.add_argument('--json')
    ap.add_argument('--min-w', type=float, default=8.0)
    ap.add_argument('--min-h', type=float, default=6.0)
    args = ap.parse_args()
    cs = cells(Image.open(args.page), args.min_w, args.min_h)
    if args.json:
        with open(args.json, 'w', encoding='utf-8') as f:
            json.dump(cs, f, ensure_ascii=False, indent=1)
    print(args.page, len(cs), 'cells')
    for c in cs:
        print(' ', c)
    return 0


if __name__ == '__main__':
    sys.exit(main())
