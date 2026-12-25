#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Detect the white product cards on a dense-grid flyer page and cut proof crops.

Why: a dense flyer page (Hyper Eagle, Raneen grids) has 8-16 cards per page and the
card rectangle is what srcBox must hold. Reading a box off the page by eye drifts by
a percent or two and a wrong box puts another card's price inside the row.

Usage
  python3 tools/card-boxes.py PAGE.jpg                # print boxes as JSON
  python3 tools/card-boxes.py PAGE.jpg --proof OUT.jpg # one sheet: price badge + name line per card

Boxes are (x, y, w, h) in percent of the page, ordered top-to-bottom, left-to-right.
"""
import json
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage


def detect(path, min_area_frac=0.02, max_y=88.0):
    im = Image.open(path).convert('RGB')
    a = np.asarray(im).astype(np.int16)
    H, W = a.shape[:2]
    mx = a.max(axis=2)
    mn = a.min(axis=2)
    white = (mx > 200) & ((mx - mn) < 28)
    white = ndimage.binary_closing(white, np.ones((5, 5)))
    lab, _ = ndimage.label(white)
    cand = []
    for sl in ndimage.find_objects(lab):
        h = sl[0].stop - sl[0].start
        w = sl[1].stop - sl[1].start
        if w * h < min_area_frac * W * H:
            continue
        if w < W * 0.15 or h < H * 0.06:
            continue
        x, y = sl[1].start / W * 100, sl[0].start / H * 100
        ww, hh = w / W * 100, h / H * 100
        if y > max_y:
            continue
        cand.append([x, y, ww, hh])
    # drop a box nested inside a bigger one (a white logo inside a card)
    keep = []
    for b in sorted(cand, key=lambda b: -(b[2] * b[3])):
        inside = False
        for k in keep:
            ix = max(0, min(b[0] + b[2], k[0] + k[2]) - max(b[0], k[0]))
            iy = max(0, min(b[1] + b[3], k[1] + k[3]) - max(b[1], k[1]))
            if ix * iy > 0.75 * b[2] * b[3]:
                inside = True
                break
        if not inside:
            keep.append(b)
    keep.sort(key=lambda b: (round(b[1] / 6), b[0]))
    return [[round(v, 1) for v in b] for b in keep], (W, H)


def proof(path, out, boxes, zoom=3.2):
    im = Image.open(path).convert('RGB')
    W, H = im.size
    rows = []
    for i, (x, y, w, h) in enumerate(boxes, 1):
        px, py, pw, ph = int(x / 100 * W), int(y / 100 * H), int(w / 100 * W), int(h / 100 * H)
        badge = im.crop((px, py, px + int(pw * 0.62), py + int(ph * 0.26)))
        name = im.crop((px, py + int(ph * 0.79), px + pw, py + ph))
        bw = int(badge.size[0] * zoom)
        badge = badge.resize((bw, int(badge.size[1] * zoom)), Image.LANCZOS)
        nw = int(name.size[0] * zoom)
        name = name.resize((nw, int(name.size[1] * zoom)), Image.LANCZOS)
        r = Image.new('RGB', (bw + nw + 40, max(badge.size[1], name.size[1]) + 22), 'white')
        d = ImageDraw.Draw(r)
        d.text((4, 4), '#%d' % i, fill='red')
        r.paste(badge, (0, 20))
        r.paste(name, (bw + 40, 20))
        rows.append(r)
    wid = max(r.size[0] for r in rows)
    tot = sum(r.size[1] for r in rows)
    sheet = Image.new('RGB', (wid, tot), 'white')
    y = 0
    for r in rows:
        sheet.paste(r, (0, y))
        y += r.size[1]
    sheet.save(out, quality=93)
    return sheet.size


if __name__ == '__main__':
    p = sys.argv[1]
    bs, size = detect(p)
    if '--proof' in sys.argv:
        out = sys.argv[sys.argv.index('--proof') + 1]
        print(json.dumps({'page': p, 'page_size': size, 'boxes': bs, 'proof': proof(p, out, bs)}))
    else:
        print(json.dumps({'page': p, 'page_size': size, 'boxes': bs}))
