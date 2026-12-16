#!/usr/bin/env python3
"""Audit srcBox values that are far larger than their page's median cell.

A box that covers 2-6 products is not a data error (see data-rules.md item 46);
it is only cropped down when the box holds exactly one product card. This tool
proposes a tightened box and builds a contact sheet so a human can decide.

Usage:
  python3 tools/oversize.py list [--json OUT] [--factor 2.2]
  python3 tools/oversize.py sheet --batch N [--size 50] [--per-sheet 12] [--outdir DIR]
"""
import argparse
import collections
import json
import os
import statistics
import sys

import numpy as np
from PIL import Image, ImageDraw

STORE_ORDER = ['العثيم', 'زهران ماركت', 'سبينس', 'هايبر بنده', 'مترو ماركت', 'هايبر وان',
               'كارفور', 'خير زمان', 'الراية ماركت', 'فتح الله ماركت', 'رويال هاوس',
               'الفرجاني', 'باسم ماركت', 'كازيون', 'لولو']


def load(path='offers.json'):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def flagged(rows, factor=2.2):
    pages = collections.defaultdict(list)
    for r in rows:
        b = r.get('srcBox')
        if isinstance(b, list) and len(b) == 4 and b[2] > 0 and b[3] > 0 and r.get('srcPage'):
            pages[r['srcPage']].append(r)
    out = []
    for p, prs in pages.items():
        if len(prs) < 3:
            continue
        med = statistics.median([r['srcBox'][2] * r['srcBox'][3] for r in prs])
        for r in prs:
            a = r['srcBox'][2] * r['srcBox'][3]
            if a > factor * med:
                out.append({'id': r['id'], 'store': r.get('store', ''), 'name': r.get('name', ''),
                            'page': p, 'flyer': r.get('flyerFile', ''), 'box': r['srcBox'],
                            'area': round(a, 1), 'med': round(med, 1), 'ratio': round(a / med, 2)})
    order = {s: i for i, s in enumerate(STORE_ORDER)}
    out.sort(key=lambda x: (order.get(x['store'], 99), x['page'], x['id']))
    return out


def bands(frac, thresh, minlen):
    """Contiguous runs where frac < thresh (content), ignoring runs shorter than minlen."""
    res = []
    s = None
    for i, v in enumerate(frac):
        if v < thresh and s is None:
            s = i
        elif v >= thresh and s is not None:
            res.append((s, i))
            s = None
    if s is not None:
        res.append((s, len(frac)))
    return [(a, b) for a, b in res if b - a >= minlen]


def propose(img, box):
    """Return (n_products, tight_box) for the region `box` (x, y, w, h in percent)."""
    W, H = img.size
    a = np.asarray(img.convert('RGB')).astype(int)
    bg = a[3, 3]
    bgm = np.abs(a - bg).sum(2) < 70
    x0, y0 = int(box[0] / 100 * W), int(box[1] / 100 * H)
    x1, y1 = int((box[0] + box[2]) / 100 * W), int((box[1] + box[3]) / 100 * H)
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(W, x1), min(H, y1)
    if x1 - x0 < 20 or y1 - y0 < 20:
        return 0, None
    reg = bgm[y0:y1, x0:x1]
    rb = bands(reg.mean(1), 0.85, max(6, int(0.012 * H)))
    cb = bands(reg.mean(0), 0.85, max(6, int(0.012 * W)))
    n = len(rb) * len(cb)
    if n != 1:
        return n, None
    ry0, ry1 = y0 + rb[0][0], y0 + rb[0][1]
    rx0, rx1 = x0 + cb[0][0], x0 + cb[0][1]
    return 1, [round(rx0 / W * 100, 1), round(ry0 / H * 100, 1),
               round((rx1 - rx0) / W * 100, 1), round((ry1 - ry0) / H * 100, 1)]


def crop(img, box, size):
    W, H = img.size
    c = img.crop((int(box[0] / 100 * W), int(box[1] / 100 * H),
                  int((box[0] + box[2]) / 100 * W), int((box[1] + box[3]) / 100 * H))).convert('RGB')
    c.thumbnail((size, size))
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['list', 'sheet'])
    ap.add_argument('--batch', type=int, default=1)
    ap.add_argument('--size', type=int, default=50)
    ap.add_argument('--per-sheet', type=int, default=12)
    ap.add_argument('--factor', type=float, default=2.2)
    ap.add_argument('--outdir', default='/downloads/sb')
    ap.add_argument('--json', default='/tmp/over244.json')
    args = ap.parse_args()

    rows = load()
    fl = flagged(rows, args.factor)
    with open(args.json, 'w', encoding='utf-8') as f:
        json.dump(fl, f, ensure_ascii=False, indent=1)

    if args.cmd == 'list':
        print('rows', len(fl), 'pages', len({x['page'] for x in fl}))
        print(collections.Counter(x['store'] for x in fl).most_common())
        return

    part = fl[(args.batch - 1) * args.size: args.batch * args.size]
    print('batch', args.batch, 'rows', len(part))
    os.makedirs(args.outdir, exist_ok=True)
    cache = {}
    per = args.per_sheet
    for i in range(0, len(part), per):
        chunk = part[i:i + per]
        tw, th = 230, 250
        sheet = Image.new('RGB', (2 * tw + 24, len(chunk) * (th + 22) + 8), 'white')
        dr = ImageDraw.Draw(sheet)
        for j, r in enumerate(chunk):
            if r['flyer'] not in cache:
                cache[r['flyer']] = Image.open(r['flyer'])
            img = cache[r['flyer']]
            n, tight = propose(img, r['box'])
            y = 4 + j * (th + 22)
            sheet.paste(crop(img, r['box'], th - 8), (6, y + 18))
            if tight:
                sheet.paste(crop(img, tight, th - 8), (tw + 12, y + 18))
            dr.text((6, y + 4), f"{r['id']} {r['store']} {r['page'].split('/')[-1]} x{r['ratio']} old={r['box']} n={n}", fill='black')
            dr.text((tw + 12, y + 4), f"tight={tight}", fill=(180, 0, 0) if tight else (120, 120, 120))
            print(r['id'], r['store'], r['page'].split('/')[-1], 'n=', n, 'old=', r['box'], 'tight=', tight, r['name'][:34])
        p = f'{args.outdir}/ov-b{args.batch}-{i // per + 1}.png'
        sheet.save(p)
        print('sheet', p, sheet.size)


if __name__ == '__main__':
    sys.exit(main())
